"""Kokoro TTS (hexgrad/Kokoro-82M, 24 kHz) — LiveKit TTS adapteri.

Sintez alohida jarayonda (`kokoro_engine.KokoroProcess`): agent jarayoni torch'ni yuklamaydi va audio sikli,
VAD, WebRTC bilan CPU/GIL uchun to'qnashmaydi. Javob `TutorAgent.llm_node`da bo'laklarga bo'linadi
(FlushSentinel), framework (StreamAdapter) har bo'lakni alohida sintez qiladi: birinchi bo'lak tayyor bo'lishi
bilan eshittiriladi, keyingisi u o'ynalayotganda tayyorlanadi.
"""
import asyncio
import logging
import threading
import time
from concurrent.futures import ThreadPoolExecutor

from livekit.agents import APIError, tts, utils
from livekit.agents.types import DEFAULT_API_CONNECT_OPTIONS, APIConnectOptions

from .kokoro_engine import (  # noqa: F401 — eski importlar uchun qayta eksport
    DEFAULT_VOICE,
    REPO_ID,
    SAMPLE_RATE,
    KokoroEngine,
    KokoroProcess,
    fold_weight_norm,
    lang_for_voice,
    release_memory,
)

logger = logging.getLogger(__name__)

# oqimlar faqat bola jarayon javobini kutadi (CPU ishlatmaydi)
_EXECUTOR = ThreadPoolExecutor(max_workers=8, thread_name_prefix="kokoro")


class KokoroTTS(tts.TTS):
    def __init__(self, *, voice: str = DEFAULT_VOICE, speed: float = 1.0, engine=None):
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
    def engine(self):
        if self._engine is None:
            self._engine = KokoroProcess.get()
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
                for pcm in tts_.engine.iter_synthesize(text, tts_._voice, tts_._speed, cancelled, stats):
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
    """Har bo'lak: navbatda kutish (bola jarayonda), birinchi audio (so'rovdan), sof sintez, RTF."""
    if stats["end"] is None:
        return
    audio_s = stats["samples"] / SAMPLE_RATE
    eng = stats.get("engine") or {}
    synth = eng.get("synth", stats["end"] - (stats["start"] or t0))
    logger.info("TTS: %s so'z, navbat %.0f ms, birinchi audio %.0f ms, sintez %.0f ms, audio %.2f s, RTF %.2f: %s",
                len(text.split()), eng.get("wait", 0.0) * 1000, ((stats["first"] or stats["end"]) - t0) * 1000,
                synth * 1000, audio_s, synth / audio_s if audio_s else 0.0, text[:60])
