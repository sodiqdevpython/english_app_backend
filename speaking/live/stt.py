"""Oqimsiz (non-streaming) STT adapteri: Silero VAD ajratgan har bir gap mavjud STT tanlovchiga beriladi
(noutbukdagi Whisper -> Groq zaxira). Framework uni VAD bilan `stt.StreamAdapter` ichiga o'raydi.

Har bir tanilgan gap `on_utterance(pcm, sample_rate, result)` orqali qo'ng'iroq boshqaruvchisiga beriladi
(u tartib raqamini beradi, ilovaga transcript yuboradi va bazaga yozadi).
"""
import asyncio
import logging
from collections.abc import Awaitable, Callable

import numpy as np
from livekit import rtc
from livekit.agents import stt, utils
from livekit.agents.types import DEFAULT_API_CONNECT_OPTIONS, NOT_GIVEN, APIConnectOptions, NotGivenOr

from . import audio

logger = logging.getLogger(__name__)

UtteranceCallback = Callable[[np.ndarray, int, object], Awaitable[str]]
TranscribeFn = Callable[[np.ndarray, int], Awaitable[object]]


class RouterSTT(stt.STT):
    def __init__(self, *, transcribe: TranscribeFn, on_utterance: UtteranceCallback,
                 max_utterance_seconds: float = 60.0):
        super().__init__(capabilities=stt.STTCapabilities(streaming=False, interim_results=False))
        self._transcribe = transcribe
        self._on_utterance = on_utterance
        self._max_seconds = max_utterance_seconds
        self._pending: set[asyncio.Task] = set()

    @property
    def model(self) -> str:
        return "stt-router"

    @property
    def provider(self) -> str:
        return "laptop/groq"

    @property
    def pending(self) -> set[asyncio.Task]:
        return self._pending

    async def wait_pending(self, timeout: float = 20.0) -> None:
        """Qo'ng'iroq tugaganda: hali tanilayotgan gaplar bazaga yozilishini kutadi."""
        if self._pending:
            await asyncio.wait(set(self._pending), timeout=timeout)

    async def _recognize_impl(self, buffer: utils.AudioBuffer, *, language: NotGivenOr[str] = NOT_GIVEN,
                              conn_options: APIConnectOptions = DEFAULT_API_CONNECT_OPTIONS) -> stt.SpeechEvent:
        frame = rtc.combine_audio_frames(buffer) if isinstance(buffer, list) else buffer
        pcm = audio.to_mono_int16(bytes(frame.data), frame.num_channels)
        # sessiya yopilsa ham (bekor qilinsa ham) gap oxirigacha tanilib, saqlansin
        task = asyncio.ensure_future(self._process(pcm, frame.sample_rate))
        self._pending.add(task)
        task.add_done_callback(self._pending.discard)
        text = await asyncio.shield(task)
        return stt.SpeechEvent(
            type=stt.SpeechEventType.FINAL_TRANSCRIPT,
            request_id=utils.shortuuid(),
            alternatives=[stt.SpeechData(language="en", text=text)],
        )

    async def _process(self, pcm: np.ndarray, sample_rate: int) -> str:
        if audio.pcm_seconds(pcm, sample_rate) < audio.MIN_UTTERANCE_SECONDS:
            return ""
        texts = []
        for chunk in audio.split_pcm(pcm, sample_rate, self._max_seconds):
            try:
                result = await self._transcribe(chunk, sample_rate)
            except Exception as exc:  # STT ishlamasa bu gap tashlab ketiladi, qo'ng'iroq davom etadi
                logger.warning("Jonli STT xatosi: %s", exc)
                continue
            text = audio.clean_transcript(getattr(result, "text", ""), audio.pcm_seconds(chunk, sample_rate))
            if not text:
                continue
            result.text = text
            try:
                await self._on_utterance(chunk, sample_rate, result)
            except Exception:
                logger.exception("Gapni saqlashda xato")
            texts.append(text)
        return " ".join(texts)
