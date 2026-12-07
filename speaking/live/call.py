"""Bitta jonli qo'ng'iroq (bitta LiveKit xonasi = bitta Conversation) boshqaruvchisi.

Quvur: o'quvchi audiosi -> Silero VAD (navbat va AI'ni bo'lish) -> RouterSTT (noutbuk/Groq) -> Claude (A rejimdagi
prompt va xulq) -> Kokoro TTS -> o'quvchiga. Har bir gap/javob Turn sifatida bazaga yoziladi (alohida oqimda,
ketma-ket navbat orqali), shuning uchun hisobot A rejimdagidek ishlaydi.
"""
import asyncio
import hashlib
import logging
import os
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from livekit import rtc
from livekit.agents import AgentSession, JobContext, llm, room_io

from . import persistence, protocol
from .llm import TutorAgent, TutorLLM, split_for_tts
from .stt import RouterSTT
from .tts import DEFAULT_VOICE, SAMPLE_RATE, KokoroProcess, KokoroTTS

logger = logging.getLogger("speaking.live")

_IO_EXECUTOR = ThreadPoolExecutor(max_workers=8, thread_name_prefix="live-io")

FALLBACK_REPLY = "Sorry, I lost my train of thought for a second. Could you say that again?"
MAX_LLM_FAILURES = 3
LIMIT_WARNING_SECONDS = 60
LIVE_SECONDS_FLUSH_EVERY = 15
TICK = 0.5
OPENING_FRAME = SAMPLE_RATE // 10  # 100 ms

TURN_HANDLING = {
    "turn_detection": "vad",
    # o'quvchilar gap orasida o'ylab qoladi — juda tez "navbat tugadi" demaymiz
    "endpointing": {"mode": "fixed", "min_delay": 0.5, "max_delay": 3.0},
    # STT oqimsiz (gap tugagach ~1-3 s): matn kelguncha bo'lish "yolg'on" deb hisoblanib AI qayta gapirib
    # yubormasligi uchun kutish vaqti STT kechikishidan uzunroq
    "interruption": {"enabled": True, "mode": "vad", "min_duration": 0.5, "resume_false_interruption": True,
                     "false_interruption_timeout": 4.0},
    # Claude'ni oldindan chaqirmaymiz: ortiqcha xarajat va takroriy jurnallar bo'lmasin
    "preemptive_generation": {"enabled": False},
}


def load_vad():
    from livekit.plugins import silero

    return silero.VAD.load(min_speech_duration=0.15, min_silence_duration=0.6, prefix_padding_duration=0.4,
                           max_buffered_speech=65.0, activation_threshold=0.5)


async def run_blocking(fn, *args):
    return await asyncio.get_running_loop().run_in_executor(_IO_EXECUTOR, persistence.with_db(fn), *args)


class LiveCall:
    def __init__(self, ctx: JobContext, conversation_id: int, vad=None):
        self.ctx = ctx
        self.room: rtc.Room = ctx.room
        self.cid = conversation_id
        self.vad = vad
        self.info: persistence.CallInfo | None = None
        self.session: AgentSession | None = None
        self.stt: RouterSTT | None = None
        self.user_identity = ""

        self._db_queue: asyncio.Queue = asyncio.Queue()
        self._db_task: asyncio.Task | None = None
        self._tasks: set[asyncio.Task] = set()
        self._next_order = 1
        self._pending_reply: dict | None = None  # Claude javobi, hali eshittirilmagan
        self._pending_opening: dict | None = None  # birinchi gap (Turn #0 allaqachon bazada)
        self._current_ai: dict | None = None  # hozir eshittirilayotgan javob
        self._llm_failures = 0
        self._ending = False
        self._done = asyncio.Event()

        self._started_at: float | None = None
        self._final_elapsed: float | None = None
        self._last_voice = time.monotonic()
        self._agent_state = "initializing"
        self._user_state = "listening"
        self._limit_sent = False
        self._user_stopped_at: float | None = None
        self.latencies: list[float] = []
        self._opening_audio: asyncio.Queue | None = None

    # ---------- yordamchilar ----------
    def _spawn(self, coro):
        task = asyncio.ensure_future(coro)
        self._tasks.add(task)
        task.add_done_callback(self._tasks.discard)
        return task

    async def send(self, payload: bytes) -> None:
        try:
            if self.room.isconnected():
                await self.room.local_participant.publish_data(payload, reliable=True, topic=protocol.TOPIC)
        except Exception as exc:
            logger.debug("data xabar yuborilmadi: %s", exc)

    def _alloc_order(self) -> int:
        order = self._next_order
        self._next_order += 1
        return order

    def _enqueue_db(self, fn, *args) -> None:
        self._db_queue.put_nowait((fn, args))

    async def _db_worker(self) -> None:
        while True:
            fn, args = await self._db_queue.get()
            try:
                await run_blocking(fn, *args)
            except Exception:
                logger.exception("Suhbat #%s: bazaga yozishda xato (%s)", self.cid, getattr(fn, "__name__", fn))
            finally:
                self._db_queue.task_done()

    def elapsed(self) -> float:
        if self._final_elapsed is not None:
            return self._final_elapsed
        return time.monotonic() - self._started_at if self._started_at else 0.0

    # ---------- asosiy oqim ----------
    async def run(self) -> None:
        self._db_task = asyncio.ensure_future(self._db_worker())
        try:
            await self._run()
        finally:
            if self._db_task:
                self._db_task.cancel()

    async def _run(self) -> None:
        self.info = info = await run_blocking(persistence.load_call, self.cid)
        if info.user_id is None:
            logger.warning("Suhbat #%s topilmadi — agent chiqib ketadi", self.cid)
            return
        self.user_identity = f"user-{info.user_id}"
        voice = DEFAULT_VOICE
        if not info.error:
            # birinchi gapni oldindan sintez qilamiz (xonaga kirish va sessiya ishga tushishi bilan parallel)
            voice = await run_blocking(_ensure_voice, info.voice)
            self._opening_audio = asyncio.Queue()
            self._spawn(self._prepare_opening(self._opening_text(), voice, info.speed, self._opening_audio))

        # boshqa agent allaqachon shu xonada bo'lsa (ikki marta dispatch) — chiqamiz
        for p in self.room.remote_participants.values():
            if p.kind == rtc.ParticipantKind.PARTICIPANT_KIND_AGENT:
                logger.warning("conv-%s xonasida boshqa agent bor (%s) — chiqib ketamiz", self.cid, p.identity)
                return

        try:
            await asyncio.wait_for(self.ctx.wait_for_participant(identity=self.user_identity), timeout=60)
        except asyncio.TimeoutError:
            logger.warning("Suhbat #%s: o'quvchi 60 s ichida xonaga kirmadi", self.cid)
            return

        await self.send(protocol.state("connecting"))
        if info.error:
            logger.warning("Suhbat #%s jonli qo'ng'iroqqa yaroqsiz: %s", self.cid, info.error)
            await self.send(protocol.ended("daily_limit" if info.error == "daily_limit" else "error"))
            await asyncio.sleep(0.5)
            return

        self._next_order = info.next_order
        self.stt = RouterSTT(transcribe=self._transcribe, on_utterance=self._on_utterance,
                             max_utterance_seconds=info.max_utterance_seconds)
        self.session = session = AgentSession(
            stt=self.stt,
            vad=self.vad or load_vad(),
            llm=TutorLLM(self._reply),
            tts=KokoroTTS(voice=voice, speed=info.speed),
            turn_handling=TURN_HANDLING,
            user_away_timeout=None,
        )
        session.on("agent_state_changed", self._on_agent_state)
        session.on("user_state_changed", self._on_user_state)
        session.on("conversation_item_added", self._on_item_added)
        session.on("close", self._on_session_close)
        session.on("error", lambda ev: logger.warning("Suhbat #%s: sessiya xatosi: %s", self.cid, ev.error))
        self.room.on("data_received", self._on_data)
        self.room.on("participant_disconnected", self._on_participant_disconnected)
        self.ctx.add_shutdown_callback(self._on_job_shutdown)

        await session.start(
            agent=TutorAgent(instructions="English conversation partner (replies come from the Claude tutor)."),
            room=self.room,
            room_options=room_io.RoomOptions(
                participant_identity=self.user_identity,
                text_input=False,
                audio_input=room_io.AudioInputOptions(sample_rate=16000),
                close_on_disconnect=True,
            ),
            record=False,
        )
        self._started_at = time.monotonic()
        self._last_voice = time.monotonic()
        logger.info("Suhbat #%s: jonli qo'ng'iroq boshlandi (qolgan %s s, ovoz %s)", self.cid,
                    info.remaining_seconds, voice)

        # AI birinchi gapiradi: mavzuning opening_line (Turn #0) yoki qayta ulanishda oxirgi savol
        order, text = info.last_ai_turn or (0, info.opening_line)
        self._pending_opening = {"order": order, "text": text}
        audio = await self._opening_frames()
        if audio is None:
            session.say(text, allow_interruptions=True)
        else:
            session.say(text, audio=audio, allow_interruptions=True)

        await self._watchdog()

    async def _watchdog(self) -> None:
        info = self.info
        last_flush = time.monotonic()
        while not self._done.is_set():
            try:
                await asyncio.wait_for(self._done.wait(), timeout=TICK)
                break
            except asyncio.TimeoutError:
                pass
            if self._ending:
                continue
            now = time.monotonic()
            elapsed = self.elapsed()
            remaining = info.remaining_seconds - elapsed
            if remaining <= LIMIT_WARNING_SECONDS and not self._limit_sent:
                self._limit_sent = True
                await self.send(protocol.limit(remaining))
            if remaining <= 0:
                self._spawn(self.end("daily_limit"))
                continue
            idle = (self._agent_state in ("listening", "idle") and self._user_state != "speaking"
                    and not (self.stt and self.stt.pending))
            if idle and now - self._last_voice > info.idle_seconds:
                self._spawn(self.end("idle"))
                continue
            if now - last_flush >= LIVE_SECONDS_FLUSH_EVERY:
                last_flush = now
                self._enqueue_db(persistence.update_live_seconds, self.cid, info.base_live_seconds + elapsed)

    async def end(self, reason: str) -> None:
        """Qo'ng'iroqni tugatish: ended -> ovozni to'xtatish -> hammasini saqlash -> saved -> chiqish."""
        if self._ending:
            return
        self._ending = True
        self._final_elapsed = self.elapsed()
        logger.info("Suhbat #%s: qo'ng'iroq tugamoqda (%s), %.0f s", self.cid, reason, self._final_elapsed)
        await self.send(protocol.ended(reason))
        session = self.session
        if session is not None:
            try:
                session.input.set_audio_enabled(False)
            except Exception:
                pass
            try:
                await asyncio.wait_for(session.interrupt(force=True), timeout=3)
            except Exception:
                pass
        await asyncio.sleep(0.3)  # bo'lingan javob chat tarixiga tushsin
        if self.stt is not None:
            await self.stt.wait_pending(timeout=25)
        try:
            await asyncio.wait_for(self._db_queue.join(), timeout=30)
        except asyncio.TimeoutError:
            logger.error("Suhbat #%s: bazaga yozish 30 s da tugamadi", self.cid)
        if self.info is not None and self._started_at is not None:
            try:
                await run_blocking(persistence.finish_call, self.cid,
                                   self.info.base_live_seconds + self._final_elapsed, self._final_elapsed)
            except Exception:
                logger.exception("Suhbat #%s: yakuniy vaqtni yozib bo'lmadi", self.cid)
        await self.send(protocol.saved())
        if self.latencies:
            avg = sum(self.latencies) / len(self.latencies)
            logger.info("Suhbat #%s: o'rtacha kechikish (gap tugashi -> AI ovozi) %.2f s, max %.2f s",
                        self.cid, avg, max(self.latencies))
        self._done.set()
        if session is not None:
            try:
                await asyncio.wait_for(session.aclose(), timeout=10)
            except Exception:
                logger.debug("sessiyani yopishda xato", exc_info=True)
        self.ctx.shutdown(reason=f"call ended: {reason}")

    # ---------- birinchi gap (oldindan sintez + disk keshi) ----------
    def _opening_text(self) -> str:
        return (self.info.last_ai_turn or (0, self.info.opening_line))[1]

    async def _prepare_opening(self, text: str, voice: str, speed: float, out: asyncio.Queue) -> None:
        """Mavzuning birinchi gapi har safar bir xil — keshdan olinadi yoki bo'lakma-bo'lak sintez qilinib
        navbatga qo'yiladi (birinchi bo'lak tayyor bo'lishi bilan eshittirish mumkin)."""
        loop = asyncio.get_running_loop()
        path = _opening_cache_path(text, voice, speed)
        try:
            cached = await loop.run_in_executor(_IO_EXECUTOR, _read_pcm, path)
            if cached is not None:
                out.put_nowait(cached)
                return
            engine = KokoroProcess.get()
            chunks = []
            for piece in split_for_tts(text):
                pcm = await loop.run_in_executor(_IO_EXECUTOR, engine.synthesize, piece, voice, speed)
                chunks.append(pcm)
                out.put_nowait(pcm)
            await loop.run_in_executor(_IO_EXECUTOR, _write_pcm, path, np.concatenate(chunks) if chunks else None)
        except Exception as exc:
            logger.warning("Suhbat #%s: birinchi gapni oldindan sintez qilib bo'lmadi: %s", self.cid, exc)
            out.put_nowait(exc)
        finally:
            out.put_nowait(None)

    async def _opening_frames(self):
        """Birinchi audio bo'lagini kutadi; tayyor bo'lsa AudioFrame oqimini qaytaradi, xato bo'lsa None
        (unda oddiy TTS ishlatiladi)."""
        q = self._opening_audio
        if q is None:
            return None
        try:
            first = await asyncio.wait_for(q.get(), timeout=45)
        except asyncio.TimeoutError:
            return None
        if first is None or isinstance(first, Exception):
            return None

        async def frames():
            item = first
            while item is not None and not isinstance(item, Exception):
                for i in range(0, len(item), OPENING_FRAME):
                    chunk = item[i:i + OPENING_FRAME]
                    yield rtc.AudioFrame(chunk.tobytes(), SAMPLE_RATE, 1, len(chunk))
                item = await q.get()

        return frames()

    # ---------- STT / LLM ----------
    async def _transcribe(self, pcm, sample_rate):
        return await run_blocking(persistence.transcribe_pcm, pcm, sample_rate, self.info.conversation,
                                  self.info.stt_cloud_first)

    async def _on_utterance(self, pcm, sample_rate, result) -> None:
        order = self._alloc_order()
        self._last_voice = time.monotonic()
        logger.info("Suhbat #%s: o'quvchi #%s (%s, %s ms): %s", self.cid, order, result.provider,
                    result.elapsed_ms, result.text)
        await self.send(protocol.transcript("user", order, result.text))
        self._enqueue_db(persistence.save_user_turn, self.cid, order, result.text, pcm, sample_rate,
                         result.provider, result.elapsed_ms)

    async def _reply(self, turns) -> str:
        if self._ending or not turns or turns[-1].role != "user":
            return ""
        started = time.monotonic()
        if self._user_stopped_at is not None:
            logger.info("Suhbat #%s: Claude chaqirilmoqda (o'quvchi jim bo'lganiga %.2f s)", self.cid,
                        started - self._user_stopped_at)
        try:
            text, ai_ms = await run_blocking(persistence.generate_reply, self.info.conversation, turns)
            self._llm_failures = 0
        except Exception as exc:
            self._llm_failures += 1
            logger.warning("Suhbat #%s: Claude javob bermadi (%s/%s): %s", self.cid, self._llm_failures,
                           MAX_LLM_FAILURES, exc)
            if self._llm_failures >= MAX_LLM_FAILURES:
                self._spawn(self.end("error"))
                return ""
            text, ai_ms = FALLBACK_REPLY, None
        if self._ending:
            return ""
        self._pending_reply = {"text": text, "ai_ms": ai_ms}
        logger.info("Suhbat #%s: AI javobi (Claude %s ms, jami %.0f ms): %s", self.cid, ai_ms,
                    (time.monotonic() - started) * 1000, text)
        return text

    # ---------- hodisalar ----------
    def _on_agent_state(self, ev) -> None:
        self._agent_state = ev.new_state
        state = protocol.map_agent_state(ev.new_state)
        if state:
            self._spawn(self.send(protocol.state(state)))
        if ev.new_state == "speaking" or ev.old_state == "speaking":
            self._last_voice = time.monotonic()
        if ev.new_state == "speaking":
            if self._user_stopped_at is not None:
                self.latencies.append(time.monotonic() - self._user_stopped_at)
                logger.info("Suhbat #%s: kechikish (o'quvchi jim bo'ldi -> AI ovozi) %.2f s", self.cid,
                            self.latencies[-1])
                self._user_stopped_at = None
            self._on_ai_speaking()

    def _on_ai_speaking(self) -> None:
        if self._current_ai is not None:  # o'sha javob davom etmoqda (noto'g'ri bo'lish/pauza)
            return
        if self._pending_opening is not None:
            cur = {**self._pending_opening, "save": False, "ai_ms": None}
            self._pending_opening = None
        elif self._pending_reply is not None:
            cur = {"order": self._alloc_order(), "text": self._pending_reply["text"],
                   "ai_ms": self._pending_reply["ai_ms"], "save": True}
            self._pending_reply = None
        else:
            return
        self._current_ai = cur
        self._spawn(self.send(protocol.transcript("ai", cur["order"], cur["text"])))

    def _on_user_state(self, ev) -> None:
        self._user_state = ev.new_state
        self._last_voice = time.monotonic()
        if ev.old_state == "speaking" and ev.new_state != "speaking":
            self._user_stopped_at = time.monotonic()

    def _on_item_added(self, ev) -> None:
        item = ev.item
        if not isinstance(item, llm.ChatMessage) or item.role != "assistant":
            return
        text = (item.text_content or "").strip()
        cur, self._current_ai = self._current_ai, None
        if cur is None:
            if not text:
                return
            pending = self._pending_reply or {}
            self._pending_reply = None
            cur = {"order": self._alloc_order(), "text": text, "ai_ms": pending.get("ai_ms"), "save": True}
            self._spawn(self.send(protocol.transcript("ai", cur["order"], text)))
        elif text and text != cur["text"]:
            # o'quvchi AI'ni bo'ldi — aslida aytilgan qism (ilova shu raqamdagi matnni almashtiradi)
            self._spawn(self.send(protocol.transcript("ai", cur["order"], text)))
        if cur["save"] and text:
            self._enqueue_db(persistence.save_ai_turn, self.cid, cur["order"], text, cur["ai_ms"])
        metrics = getattr(item, "metrics", None) or {}
        if metrics.get("e2e_latency") is not None:
            logger.info("Suhbat #%s: framework e2e_latency %.2f s", self.cid, metrics["e2e_latency"])

    def _on_data(self, packet: rtc.DataPacket) -> None:
        if packet.topic != protocol.TOPIC:
            return
        if packet.participant is not None and packet.participant.identity != self.user_identity:
            return
        if protocol.is_end_request(packet.data):
            self._spawn(self.end("client"))

    def _on_participant_disconnected(self, participant: rtc.RemoteParticipant) -> None:
        if participant.identity == self.user_identity:
            self._spawn(self.end("client"))

    def _on_session_close(self, ev) -> None:
        if not self._ending:
            reason = "error" if getattr(ev, "error", None) is not None else "client"
            self._spawn(self.end(reason))

    async def _on_job_shutdown(self, reason: str = "") -> None:
        if not self._ending:
            await self.end("error")


def _ensure_voice(voice: str) -> str:
    """Admin'da noto'g'ri ovoz yozilgan bo'lsa ham qo'ng'iroq buzilmasin."""
    try:
        if voice and KokoroProcess.get().check_voice(voice):
            return voice
    except Exception:
        logger.warning("Kokoro ovozini tekshirib bo'lmadi", exc_info=True)
    logger.warning("Kokoro ovozi '%s' topilmadi, %s ishlatiladi", voice, DEFAULT_VOICE)
    return DEFAULT_VOICE


def _opening_cache_dir() -> str:
    from django.conf import settings

    base = os.environ.get("HF_HOME") or os.path.join(str(settings.MEDIA_ROOT), "cache")
    return os.path.join(base, "live_tts_cache")


def _opening_cache_path(text: str, voice: str, speed: float) -> str:
    key = hashlib.sha1(f"kokoro-82m|{voice}|{speed:.3f}|{text}".encode()).hexdigest()
    return os.path.join(_opening_cache_dir(), f"{key}.pcm")


def _read_pcm(path: str):
    try:
        with open(path, "rb") as fh:
            data = fh.read()
    except OSError:
        return None
    return np.frombuffer(data, dtype=np.int16) if data else None


def _write_pcm(path: str, pcm) -> None:
    if pcm is None or not len(pcm):
        return
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = f"{path}.{os.getpid()}.tmp"
        with open(tmp, "wb") as fh:
            fh.write(np.asarray(pcm, dtype=np.int16).tobytes())
        os.replace(tmp, path)
    except OSError:
        logger.warning("TTS keshiga yozib bo'lmadi: %s", path, exc_info=True)
