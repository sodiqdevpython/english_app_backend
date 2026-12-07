"""Kokoro TTS (hexgrad/Kokoro-82M, 24 kHz) — serverda CPU'da, alohida oqimda.

Model jarayon bo'yicha bitta (singleton) va worker ishga tushganda oldindan yuklanadi. Framework TTS'ni
`tts.StreamAdapter` bilan o'raydi: javob gaplarga bo'linadi va birinchi gap tayyor bo'lishi bilan eshittiriladi,
qolganlari esa u o'ynalayotgan paytda sintez qilinadi.
"""
import asyncio
import gc
import logging
import os
import threading
import time
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from livekit.agents import APIError, tts, utils
from livekit.agents.types import DEFAULT_API_CONNECT_OPTIONS, APIConnectOptions

from . import audio

logger = logging.getLogger(__name__)

SAMPLE_RATE = 24000
REPO_ID = "hexgrad/Kokoro-82M"
DEFAULT_VOICE = "af_heart"
_EXECUTOR = ThreadPoolExecutor(max_workers=2, thread_name_prefix="kokoro")


def release_memory() -> None:
    """Bo'shatilgan xotirani OS'ga qaytaradi (glibc malloc_trim). Model yuklangach va qo'ng'iroq tugagach chaqiriladi."""
    gc.collect()
    try:
        import ctypes

        ctypes.CDLL("libc.so.6").malloc_trim(0)
    except (OSError, AttributeError):  # glibc emas (Windows/macOS)
        pass


def fold_weight_norm(model) -> int:
    """Kokoro qatlamlaridagi weight_norm'ni bitta og'irlikka birlashtiradi: natija aynan bir xil, lekin har
    so'rovda og'irlik qayta hisoblanmaydi (~10-20% tezroq) va xotirada ortiqcha nusxa turmaydi."""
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


def lang_for_voice(voice: str) -> str:
    """Kokoro ovoz nomining birinchi harfi tilni bildiradi: a — en-US, b — en-GB."""
    return "b" if (voice or "").lower().startswith("b") else "a"


class KokoroEngine:
    _instance = None
    _instance_lock = threading.Lock()

    def __init__(self):
        import torch
        from kokoro import KModel

        threads = int(os.environ.get("LIVE_TTS_THREADS", "2"))
        torch.set_num_threads(max(1, threads))
        started = time.perf_counter()
        self._torch = torch
        self.model = KModel(repo_id=REPO_ID).to("cpu").eval()
        folded = fold_weight_norm(self.model)
        self._pipelines = {}
        self._pipelines_lock = threading.Lock()
        self._synth_lock = threading.Lock()  # CPU'ni bo'lishmaslik uchun sintez navbat bilan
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

    def iter_synthesize(self, text: str, voice: str, speed: float = 1.0,
                        cancelled: threading.Event | None = None) -> Iterator[np.ndarray]:
        """Matnni int16 PCM bo'laklariga aylantiradi (Kokoro uzun gapni o'zi bo'ladi)."""
        voice = voice or DEFAULT_VOICE
        pipe = self.pipeline(lang_for_voice(voice))
        with self._synth_lock, self._torch.inference_mode():
            for result in pipe(text, voice=voice, speed=speed, split_pattern=r"\n+"):
                if cancelled is not None and cancelled.is_set():
                    return
                if result.audio is None:
                    continue
                yield audio.float_to_int16(result.audio.numpy())

    def synthesize(self, text: str, voice: str, speed: float = 1.0) -> np.ndarray:
        chunks = list(self.iter_synthesize(text, voice, speed))
        return np.concatenate(chunks) if chunks else np.zeros(0, dtype=np.int16)

    def warmup(self, voice: str) -> float:
        started = time.perf_counter()
        self.synthesize("Hello! How are you today?", voice)
        return time.perf_counter() - started


class KokoroTTS(tts.TTS):
    def __init__(self, *, voice: str = DEFAULT_VOICE, speed: float = 1.0, engine: KokoroEngine | None = None):
        super().__init__(capabilities=tts.TTSCapabilities(streaming=False), sample_rate=SAMPLE_RATE,
                         num_channels=1)
        self._voice = voice or DEFAULT_VOICE
        self._speed = speed
        self._engine = engine

    @property
    def model(self) -> str:
        return "kokoro-82m"

    @property
    def provider(self) -> str:
        return "kokoro"

    @property
    def engine(self) -> KokoroEngine:
        if self._engine is None:
            self._engine = KokoroEngine.get()
        return self._engine

    def synthesize(self, text: str, *, conn_options: APIConnectOptions = DEFAULT_API_CONNECT_OPTIONS
                   ) -> "KokoroChunkedStream":
        return KokoroChunkedStream(tts=self, input_text=text, conn_options=conn_options)


class KokoroChunkedStream(tts.ChunkedStream):
    async def _run(self, output_emitter: tts.AudioEmitter) -> None:
        tts_: KokoroTTS = self._tts
        output_emitter.initialize(request_id=utils.shortuuid(), sample_rate=SAMPLE_RATE, num_channels=1,
                                  mime_type="audio/pcm")
        text = self._input_text.strip()
        if not text:
            output_emitter.flush()
            return
        loop = asyncio.get_running_loop()
        queue: asyncio.Queue = asyncio.Queue()
        cancelled = threading.Event()
        t0 = time.perf_counter()
        stats = {"start": None, "first": None, "end": None, "samples": 0}

        def put(item):
            try:
                loop.call_soon_threadsafe(queue.put_nowait, item)
            except RuntimeError:  # loop yopilgan
                cancelled.set()

        def work():
            stats["start"] = time.perf_counter()
            try:
                for pcm in tts_.engine.iter_synthesize(text, tts_._voice, tts_._speed, cancelled):
                    if stats["first"] is None:
                        stats["first"] = time.perf_counter()
                    stats["samples"] += len(pcm)
                    put(pcm)
                stats["end"] = time.perf_counter()
            except BaseException as exc:  # noqa: BLE001 — xatoni asosiy oqimga uzatamiz
                put(exc)
            finally:
                put(None)

        loop.run_in_executor(_EXECUTOR, work)
        try:
            while True:
                item = await queue.get()
                if item is None:
                    break
                if isinstance(item, BaseException):
                    raise APIError(f"Kokoro sintezi xatosi: {item}", retryable=False) from item
                output_emitter.push(item.tobytes())
            output_emitter.flush()
            _log_timing(text, t0, stats)
        finally:
            cancelled.set()


def _log_timing(text: str, t0: float, stats: dict) -> None:
    if stats["start"] is None or stats["end"] is None:
        return
    audio_s = stats["samples"] / SAMPLE_RATE
    synth = stats["end"] - stats["start"]
    logger.info("TTS: %s so'z, navbat %.0f ms, birinchi audio %.0f ms, sintez %.0f ms, audio %.2f s, RTF %.2f: %s",
                len(text.split()), (stats["start"] - t0) * 1000, ((stats["first"] or stats["end"]) - t0) * 1000,
                synth * 1000, audio_s, synth / audio_s if audio_s else 0.0, text[:60])
