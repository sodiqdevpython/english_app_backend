"""Kokoro TTS dvigateli alohida jarayonda (`python -m speaking.live.kokoro_engine`).

Nega alohida jarayon: Kokoro CPU'ni to'liq band qiladi (torch/OpenMP oqimlari + Python qismi GIL'ni ushlaydi).
Agent jarayonida ishlaganda audio sikli, Silero VAD va WebRTC bilan to'qnashib sintez ~2 barobar sekinlashardi
(VPS: RTF ~2.0, alohida ~1.1), VAD esa "slower than realtime" bo'lardi. Endi agent jarayonida torch umuman
yuklanmaydi; Kokoro bolа jarayonda, kamroq oqim va past ustuvorlik (nice) bilan ishlaydi.

Protokol: stdin/stdout orqali uzunlik-prefiksli pickle xabarlar (Windows va Linux'da bir xil ishlaydi).
  ota -> bola: ("synth", rid, text, voice, speed) | ("cancel", rid) | ("voice", rid, voice)
  bola -> ota: ("ready", info) | ("audio", rid, pcm_bytes) | ("done", rid, stats) | ("error", rid, msg)
               | ("voice", rid, voice_or_None)
Ota jarayon o'lsa (stdin EOF) bola ham chiqadi. Bola o'lsa keyingi so'rovda qayta ishga tushiriladi.
"""
import collections
import gc
import itertools
import logging
import os
import pickle
import queue
import struct
import subprocess
import sys
import threading
import time
from collections.abc import Iterator

import numpy as np

logger = logging.getLogger("speaking.live.tts")

SAMPLE_RATE = 24000
REPO_ID = "hexgrad/Kokoro-82M"
DEFAULT_VOICE = "af_heart"
START_TIMEOUT = 300.0  # birinchi ishga tushishda model yuklab olinadi
REQUEST_TIMEOUT = 60.0


def lang_for_voice(voice: str) -> str:
    """Kokoro ovoz nomining birinchi harfi tilni bildiradi: a — en-US, b — en-GB."""
    return "b" if (voice or "").lower().startswith("b") else "a"


def parse_cpus(spec: str | None) -> set[int]:
    """"1-3" yoki "0,2,3" -> {1, 2, 3}; bo'sh/noto'g'ri -> set()."""
    cpus: set[int] = set()
    for part in (spec or "").replace(" ", "").split(","):
        if not part:
            continue
        try:
            if "-" in part:
                lo, hi = part.split("-", 1)
                cpus.update(range(int(lo), int(hi) + 1))
            else:
                cpus.add(int(part))
        except ValueError:
            return set()
    return cpus


def pin_to_cpus(env_name: str) -> set[int]:
    """Jarayonni (va keyin yaratiladigan oqimlarini) berilgan yadrolarga bog'laydi (faqat Linux)."""
    cpus = parse_cpus(os.environ.get(env_name))
    if cpus and hasattr(os, "sched_setaffinity"):
        try:
            os.sched_setaffinity(0, cpus & os.sched_getaffinity(0) or cpus)
            return cpus
        except OSError:
            logger.warning("%s=%s yadrolarga bog'lab bo'lmadi", env_name, os.environ.get(env_name))
    return set()


def float_to_int16(samples) -> np.ndarray:
    return (np.clip(np.asarray(samples, dtype=np.float32), -1.0, 1.0) * 32767.0).astype(np.int16)


def release_memory() -> None:
    """Bo'shatilgan xotirani OS'ga qaytaradi (glibc malloc_trim)."""
    gc.collect()
    try:
        import ctypes

        ctypes.CDLL("libc.so.6").malloc_trim(0)
    except (OSError, AttributeError):  # glibc emas (Windows/macOS)
        pass


def fold_weight_norm(model) -> int:
    """weight_norm'ni bitta og'irlikka birlashtiradi: natija aynan bir xil, ~10-20% tezroq, xotira kamroq."""
    import warnings

    import torch

    count = 0
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for module in model.modules():
            if hasattr(module, "weight_g") and hasattr(module, "weight_v"):
                try:
                    torch.nn.utils.remove_weight_norm(module)
                    count += 1
                except ValueError:
                    pass
    return count


# ---------------------------------------------------------------- dvigatel (bola jarayonda ishlaydi)
class KokoroEngine:
    """Kokoro modeli (bitta jarayonda bitta). Faqat bola jarayonda (yoki sinov/benchmark uchun) yaratiladi."""

    _instance = None
    _instance_lock = threading.Lock()

    def __init__(self, threads: int | None = None):
        import torch
        from kokoro import KModel

        threads = threads or int(os.environ.get("LIVE_TTS_THREADS", "3"))
        torch.set_num_threads(max(1, threads))
        try:
            torch.set_num_interop_threads(1)
        except RuntimeError:  # allaqachon parallel ish bajarilgan bo'lsa
            pass
        started = time.perf_counter()
        self._torch = torch
        self.model = KModel(repo_id=REPO_ID).to("cpu").eval()
        folded = fold_weight_norm(self.model)
        self._pipelines = {}
        self._pipelines_lock = threading.Lock()
        self._synth_lock = threading.Lock()
        release_memory()
        logger.info("Kokoro modeli yuklandi (%.1f s, torch threads=%s, weight norm: %s qatlam)",
                    time.perf_counter() - started, threads, folded)

    @classmethod
    def get(cls) -> "KokoroEngine":
        if cls._instance is None:
            with cls._instance_lock:
                if cls._instance is None:
                    cls._instance = cls()
        return cls._instance

    def pipeline(self, lang: str):
        with self._pipelines_lock:
            if lang not in self._pipelines:
                from kokoro import KPipeline

                self._pipelines[lang] = KPipeline(lang_code=lang, repo_id=REPO_ID, model=self.model)
            return self._pipelines[lang]

    def check_voice(self, voice: str) -> bool:
        try:
            self.pipeline(lang_for_voice(voice)).load_voice(voice)
            return True
        except Exception:
            return False

    def iter_synthesize(self, text: str, voice: str, speed: float = 1.0,
                        cancelled: threading.Event | None = None, stats: dict | None = None) -> Iterator[np.ndarray]:
        voice = voice or DEFAULT_VOICE
        pipe = self.pipeline(lang_for_voice(voice))
        with self._synth_lock, self._torch.inference_mode():
            for result in pipe(text, voice=voice, speed=speed, split_pattern=r"\n+"):
                if cancelled is not None and cancelled.is_set():
                    return
                if result.audio is None:
                    continue
                yield float_to_int16(result.audio.numpy())

    def synthesize(self, text: str, voice: str, speed: float = 1.0) -> np.ndarray:
        chunks = list(self.iter_synthesize(text, voice, speed))
        return np.concatenate(chunks) if chunks else np.zeros(0, dtype=np.int16)

    def warmup(self, voice: str) -> float:
        started = time.perf_counter()
        self.synthesize("Hello! How are you today?", voice)
        return time.perf_counter() - started


class FakeEngine:
    """Sinovlar uchun (LIVE_TTS_FAKE=1): modelsiz, so'z boshiga 0.2 s sinus."""

    def check_voice(self, voice: str) -> bool:
        return not voice.startswith("zz")

    def iter_synthesize(self, text, voice, speed=1.0, cancelled=None, stats=None):
        delay = float(os.environ.get("LIVE_TTS_FAKE_DELAY", "0"))
        for word in text.split():
            if cancelled is not None and cancelled.is_set():
                return
            if delay:
                time.sleep(delay)
            if word == "CRASH":
                os._exit(3)
            if word == "FAIL":
                raise RuntimeError("fake failure")
            n = int(SAMPLE_RATE * 0.2)
            yield float_to_int16(0.2 * np.sin(np.arange(n) * 2 * np.pi * 440 / SAMPLE_RATE))

    def warmup(self, voice):
        return 0.0


# ---------------------------------------------------------------- freymlash
def _write_msg(fh, lock: threading.Lock, msg) -> None:
    data = pickle.dumps(msg, protocol=pickle.HIGHEST_PROTOCOL)
    with lock:
        fh.write(struct.pack(">I", len(data)) + data)
        fh.flush()


def _read_exact(fh, n: int) -> bytes | None:
    buf = bytearray()
    while len(buf) < n:
        chunk = fh.read(n - len(buf))
        if not chunk:
            return None
        buf += chunk
    return bytes(buf)


def _read_msg(fh):
    head = _read_exact(fh, 4)
    if head is None:
        return None
    body = _read_exact(fh, struct.unpack(">I", head)[0])
    return None if body is None else pickle.loads(body)


# ---------------------------------------------------------------- bola jarayon
def serve() -> None:
    # protokol uchun haqiqiy stdout; tasodifiy print()/kutubxona chiqishi stderr'ga ketsin (freymlar buzilmasin)
    out = os.fdopen(os.dup(sys.stdout.fileno()), "wb", buffering=0)
    os.dup2(sys.stderr.fileno(), sys.stdout.fileno())
    sys.stdout = sys.stderr
    inp = sys.stdin.buffer
    logging.basicConfig(level=logging.INFO, stream=sys.stderr,
                        format="%(asctime)s %(levelname)s kokoro-proc: %(message)s")
    pin_to_cpus("LIVE_TTS_CPUS")  # torch/OpenMP oqimlari yaratilishidan oldin
    nice = int(os.environ.get("LIVE_TTS_NICE", "5"))
    if nice and hasattr(os, "nice"):
        try:
            os.nice(nice)
        except OSError:
            pass
    write_lock = threading.Lock()
    started = time.perf_counter()
    engine = FakeEngine() if os.environ.get("LIVE_TTS_FAKE") == "1" else KokoroEngine.get()
    for voice in filter(None, os.environ.get("LIVE_TTS_WARM_VOICES", "").split(",")):
        try:
            logger.info("isitildi (%s): %.2f s", voice, engine.warmup(voice))
        except Exception:
            logger.exception("ovozni isitib bo'lmadi: %s", voice)
    _write_msg(out, write_lock, ("ready", {"pid": os.getpid(), "load_s": round(time.perf_counter() - started, 2)}))

    jobs: collections.deque = collections.deque()
    cancelled: set = set()
    cond = threading.Condition()
    alive = [True]

    def reader():
        while True:
            msg = _read_msg(inp)
            with cond:
                if msg is None:
                    alive[0] = False
                    cond.notify()
                    return
                if msg[0] == "cancel":
                    cancelled.add(msg[1])
                else:
                    jobs.append((time.perf_counter(), msg))
                cond.notify()

    threading.Thread(target=reader, name="kokoro-reader", daemon=True).start()
    while True:
        with cond:
            while not jobs and alive[0]:
                cond.wait()
            if not jobs:
                return
            received, msg = jobs.popleft()
        kind, rid = msg[0], msg[1]
        if kind == "voice":
            ok = engine.check_voice(msg[2])
            _write_msg(out, write_lock, ("voice", rid, msg[2] if ok else None))
            continue
        if kind != "synth":
            continue
        _, _, text, voice, speed = msg
        if rid in cancelled:
            cancelled.discard(rid)
            _write_msg(out, write_lock, ("done", rid, {"cancelled": True}))
            continue
        flag = _CancelFlag(rid, cancelled)
        t0 = time.perf_counter()
        first = None
        samples = 0
        try:
            for pcm in engine.iter_synthesize(text, voice, speed, flag):
                first = first or time.perf_counter()
                samples += len(pcm)
                _write_msg(out, write_lock, ("audio", rid, pcm.tobytes()))
            end = time.perf_counter()
            _write_msg(out, write_lock, ("done", rid, {
                "wait": t0 - received, "first": (first or end) - t0, "synth": end - t0, "samples": samples,
                "cancelled": flag.is_set()}))
        except Exception as exc:  # noqa: BLE001
            logger.warning("sintez xatosi: %s: %s", type(exc).__name__, exc)
            _write_msg(out, write_lock, ("error", rid, f"{type(exc).__name__}: {exc}"))
        cancelled.discard(rid)
        with cond:
            idle = not jobs
        if idle and samples:
            release_memory()


class _CancelFlag:
    """threading.Event o'rnida: bekor qilingan rid'lar to'plamini tekshiradi."""

    def __init__(self, rid, cancelled: set):
        self._rid = rid
        self._cancelled = cancelled

    def is_set(self) -> bool:
        return self._rid in self._cancelled


# ---------------------------------------------------------------- ota jarayon tomoni
class KokoroProcess:
    """Agent jarayonidagi mijoz: bola jarayonni ishga tushiradi va so'rovlarni unga yuboradi.

    `iter_synthesize` bloklovchi generator (KokoroEngine bilan bir xil interfeys) — oqimda (thread) chaqiriladi;
    u faqat navbatdan kutadi, CPU va GIL'ni band qilmaydi.
    """

    _instance = None
    _instance_lock = threading.Lock()

    def __init__(self, warm_voices: tuple[str, ...] = (), command: list[str] | None = None, env: dict | None = None):
        self._warm_voices = tuple(warm_voices)
        self._command = command or [sys.executable, "-m", "speaking.live.kokoro_engine"]
        self._env = env
        self._lock = threading.Lock()
        self._write_lock = threading.Lock()
        self._proc: subprocess.Popen | None = None
        self._dead: set[int] = set()  # pipe'i yopilgan (o'lgan) jarayonlar pid'lari
        self._ready = threading.Event()
        self._queues: dict[int, queue.Queue] = {}
        self._ids = itertools.count(1)
        self.info: dict = {}
        self.restarts = -1

    @classmethod
    def get(cls, warm_voices: tuple[str, ...] = ()) -> "KokoroProcess":
        if cls._instance is None:
            with cls._instance_lock:
                if cls._instance is None:
                    cls._instance = cls(warm_voices=warm_voices)
        return cls._instance

    # --- hayot sikli
    @property
    def alive(self) -> bool:
        proc = self._proc
        return proc is not None and proc.pid not in self._dead and proc.poll() is None

    def start(self) -> None:
        with self._lock:
            if self.alive:
                return
            env = dict(self._env if self._env is not None else os.environ)
            if self._warm_voices:
                env["LIVE_TTS_WARM_VOICES"] = ",".join(dict.fromkeys(self._warm_voices))
            self._ready.clear()
            self._proc = subprocess.Popen(self._command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, env=env,
                                          bufsize=0)
            self.restarts += 1
            threading.Thread(target=self._reader, args=(self._proc,), name="kokoro-client", daemon=True).start()
            logger.info("Kokoro jarayoni ishga tushirildi (pid %s)", self._proc.pid)

    def wait_ready(self, timeout: float = START_TIMEOUT) -> bool:
        self.start()
        return self._ready.wait(timeout)

    def stop(self) -> None:
        with self._lock:
            proc, self._proc = self._proc, None
        if proc is None:
            return
        try:
            proc.stdin.close()
            proc.wait(timeout=5)
        except Exception:
            proc.kill()

    def _reader(self, proc: subprocess.Popen) -> None:
        while True:
            try:
                msg = _read_msg(proc.stdout)
            except Exception:
                msg = None
            if msg is None:
                break
            if msg[0] == "ready":
                self.info = msg[1]
                self._ready.set()
                logger.info("Kokoro jarayoni tayyor: %s", msg[1])
                continue
            q = self._queues.get(msg[1])
            if q is not None:
                q.put(msg)
        self._dead.add(proc.pid)
        if self._proc is proc:
            self._ready.clear()
        code = proc.poll()
        logger.warning("Kokoro jarayoni to'xtadi (kod %s)", code)
        for q in list(self._queues.values()):
            q.put(("error", None, "Kokoro jarayoni to'xtadi"))

    def _send(self, msg) -> None:
        proc = self._proc
        if proc is None or not self.alive:
            raise RuntimeError("Kokoro jarayoni ishlamayapti")
        try:
            _write_msg(proc.stdin, self._write_lock, msg)
        except OSError as exc:  # pipe yopilgan — jarayon o'lgan
            self._dead.add(proc.pid)
            raise RuntimeError(f"Kokoro jarayoniga yozib bo'lmadi: {exc}") from exc

    def _request(self, msg_without_rid: tuple) -> tuple[int, queue.Queue]:
        for attempt in range(2):
            if not self.alive:
                self.start()
            if not self._ready.wait(START_TIMEOUT):
                raise RuntimeError("Kokoro jarayoni tayyor bo'lmadi")
            rid = next(self._ids)
            q: queue.Queue = queue.Queue()
            self._queues[rid] = q
            try:
                self._send((msg_without_rid[0], rid, *msg_without_rid[1:]))
                return rid, q
            except RuntimeError:
                self._queues.pop(rid, None)
                if attempt:
                    raise
        raise RuntimeError("unreachable")

    # --- API
    def check_voice(self, voice: str, timeout: float = 30.0) -> bool:
        rid, q = self._request(("voice", voice))
        try:
            msg = q.get(timeout=timeout)
            return msg[0] == "voice" and msg[2] == voice
        except queue.Empty:
            return False
        finally:
            self._queues.pop(rid, None)

    def iter_synthesize(self, text: str, voice: str, speed: float = 1.0, cancelled=None,
                        stats: dict | None = None) -> Iterator[np.ndarray]:
        rid, q = self._request(("synth", text, voice or DEFAULT_VOICE, speed))
        deadline = time.monotonic() + REQUEST_TIMEOUT
        try:
            while True:
                if cancelled is not None and cancelled.is_set():
                    self._cancel(rid)
                    return
                try:
                    msg = q.get(timeout=0.05)
                except queue.Empty:
                    if time.monotonic() > deadline:
                        self._cancel(rid)
                        raise TimeoutError("Kokoro sintezi juda uzoq davom etdi")
                    continue
                kind = msg[0]
                if kind == "audio":
                    yield np.frombuffer(msg[2], dtype=np.int16)
                elif kind == "done":
                    if stats is not None:
                        stats["engine"] = msg[2]
                    return
                elif kind == "error":
                    raise RuntimeError(msg[2])
        finally:
            self._queues.pop(rid, None)

    def _cancel(self, rid: int) -> None:
        try:
            self._send(("cancel", rid))
        except Exception:
            pass

    def synthesize(self, text: str, voice: str, speed: float = 1.0) -> np.ndarray:
        chunks = list(self.iter_synthesize(text, voice, speed))
        return np.concatenate(chunks) if chunks else np.zeros(0, dtype=np.int16)

    def warmup(self, voice: str) -> float:
        started = time.perf_counter()
        self.synthesize("Hello! How are you today?", voice)
        return time.perf_counter() - started


if __name__ == "__main__":
    serve()
