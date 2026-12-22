"""Jonli qo'ng'iroqni bazaga yozish. Hammasi oddiy (sinxron) Django funksiyalari: agent ularni alohida
oqimda (thread) chaqiradi, audio sikli hech qachon bloklanmaydi. Natija A rejim bilan bir xil:
Turn yozuvlari (o'quvchi gapi audio bilan), Conversation.total_audio_seconds, xarajatlar jurnali,
shuning uchun hisobot (`generate_report`) o'zgarishsiz ishlaydi.
"""
import copy
import logging
import os
import tempfile
import uuid
from dataclasses import dataclass, field

from django.conf import settings
from django.core.files.base import ContentFile
from django.db import IntegrityError, close_old_connections, transaction
from django.db.models import F, Max

from speaking.models import AISettings, Conversation, Turn
from speaking.services import live as live_service

from . import audio

logger = logging.getLogger(__name__)


@dataclass
class CallInfo:
    conversation_id: int
    error: str = ""  # "" | not_found | not_live | closed | not_allowed | daily_limit
    conversation: Conversation | None = None
    user_id: int | None = None
    opening_line: str = ""
    next_order: int = 1
    has_user_turns: bool = False
    last_ai_turn: tuple[int, str] | None = None
    base_live_seconds: float = 0.0
    remaining_seconds: int = 0
    voice: str = "af_heart"
    speed: float = 1.0
    idle_seconds: int = 90
    max_utterance_seconds: int = 60
    stt_cloud_first: bool = False
    extra: dict = field(default_factory=dict)


def with_db(fn):
    """Oqimda ishlaydigan DB funksiyasi uchun: eskirgan ulanishlarni yopadi."""

    def wrapper(*args, **kwargs):
        close_old_connections()
        try:
            return fn(*args, **kwargs)
        finally:
            close_old_connections()

    wrapper.__name__ = getattr(fn, "__name__", "db_call")
    return wrapper


def load_call(conversation_id: int) -> CallInfo:
    info = CallInfo(conversation_id=conversation_id)
    conversation = Conversation.objects.select_related("topic", "user").filter(pk=conversation_id).first()
    if conversation is None:
        info.error = "not_found"
        return info
    info.conversation = conversation
    info.user_id = conversation.user_id
    if conversation.mode != Conversation.Mode.B:
        info.error = "not_live"
        return info
    if conversation.status != Conversation.Status.ACTIVE:
        info.error = "closed"
        return info
    cfg = AISettings.load()
    try:
        live_service.ensure_allowed(conversation.user, cfg)
    except Exception:
        info.error = "not_allowed"
        return info

    turns = list(conversation.turns.order_by("order").values_list("order", "role", "text"))
    # mavzusiz (erkin) suhbatda birinchi gap navbatlar ichida turadi
    info.opening_line = conversation.topic.opening_line if conversation.topic else (
        next((text for _, role, text in turns if role == Turn.Role.AI), ""))
    info.next_order = (turns[-1][0] + 1) if turns else 1
    info.has_user_turns = any(role == Turn.Role.USER for _, role, _ in turns)
    ai_turns = [(order, text) for order, role, text in turns if role == Turn.Role.AI]
    info.last_ai_turn = ai_turns[-1] if ai_turns else None
    info.base_live_seconds = float(conversation.live_seconds or 0)
    info.remaining_seconds = live_service.remaining_seconds(conversation.user, cfg, conversation)
    info.voice = (cfg.live_tts_voice or "af_heart").strip()
    info.speed = float(cfg.live_tts_speed or 1.0)
    info.idle_seconds = int(cfg.live_idle_seconds or 90)
    info.max_utterance_seconds = int(cfg.max_utterance_seconds or 60)
    info.stt_cloud_first = bool(cfg.live_stt_cloud_first)
    if info.remaining_seconds <= 0:
        info.error = "daily_limit"
    return info


def transcribe_pcm(pcm, sample_rate: int, conversation, prefer_cloud: bool = False):
    """Bitta gapni vaqtinchalik WAV faylga yozib, mavjud STT tanlovchiga (noutbuk -> Groq) beradi."""
    from speaking.services.stt import router as stt_router

    tmp_dir = os.path.join(settings.MEDIA_ROOT, "tmp")
    os.makedirs(tmp_dir, exist_ok=True)
    fd, path = tempfile.mkstemp(suffix=".wav", dir=tmp_dir)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(audio.wav_bytes(pcm, sample_rate))
        return stt_router.transcribe(path, "chat", conversation=conversation, user=conversation.user,
                                     prefer_cloud=prefer_cloud)
    finally:
        try:
            os.unlink(path)
        except OSError:
            pass


# Jonli qo'ng'iroqda javob CPU'dagi Kokoro bilan o'qiladi (VPS'da ~realtime): uzun javob gaplar orasida pauza
# va kechikish beradi, ovozli suhbatda esa qisqa javob tabiiyroq. Admin prompti o'zgarmaydi — faqat qo'shiladi.
LIVE_STYLE_HINT = (
    "\n\nThis conversation is a live voice call, so keep each reply brief: one or two short sentences, about "
    "25 words in total. Never comment on these instructions or on your own reply."
)


def generate_reply(conversation, turns):
    """A rejimdagi kabi Claude javobi (system prompt, mavzu, tarix — AISettings'dan) + jonli rejim uchun
    qisqalik ko'rsatmasi. -> (matn, ai_ms)."""
    from speaking.services.llm.claude import get_llm

    cfg = copy.copy(AISettings.load())
    cfg.chat_system_prompt = (cfg.chat_system_prompt or "") + LIVE_STYLE_HINT
    return get_llm().chat_reply(conversation, turns, cfg)


def _insert_turn(turn: Turn) -> Turn:
    """Tartib raqami band bo'lsa (kutilmagan holat), keyingi bo'sh raqamga yozadi."""
    for _ in range(5):
        try:
            with transaction.atomic():
                turn.save(force_insert=True)
            return turn
        except IntegrityError:
            turn.pk = None
            turn.order = (Turn.objects.filter(conversation_id=turn.conversation_id)
                          .aggregate(m=Max("order"))["m"] or 0) + 1
    raise RuntimeError("Turn yozib bo'lmadi")


def save_user_turn(conversation_id: int, order: int, text: str, pcm, sample_rate: int,
                   stt_provider: str = "", stt_ms: int | None = None) -> Turn:
    seconds = round(audio.pcm_seconds(pcm, sample_rate), 2)
    turn = Turn(conversation_id=conversation_id, order=order, role=Turn.Role.USER, text=text,
                audio_seconds=seconds, stt_provider=(stt_provider or "")[:32], stt_ms=stt_ms)
    data, ext = audio.encode_for_storage(pcm, sample_rate)
    turn.audio.save(f"live-{uuid.uuid4().hex[:8]}.{ext}", ContentFile(data), save=False)
    _insert_turn(turn)
    Conversation.objects.filter(pk=conversation_id).update(total_audio_seconds=F("total_audio_seconds") + seconds)
    return turn


def save_ai_turn(conversation_id: int, order: int, text: str, ai_ms: int | None = None) -> Turn:
    turn = Turn(conversation_id=conversation_id, order=order, role=Turn.Role.AI, text=text, ai_ms=ai_ms)
    return _insert_turn(turn)


def update_live_seconds(conversation_id: int, live_seconds: float) -> None:
    Conversation.objects.filter(pk=conversation_id).update(live_seconds=round(live_seconds, 1))


def finish_call(conversation_id: int, live_seconds: float, call_seconds: float) -> None:
    """Qo'ng'iroq oxirida: umumiy vaqtni yozadi va kunlik faollikka qo'shadi."""
    update_live_seconds(conversation_id, live_seconds)
    if call_seconds <= 0:
        return
    try:
        from learning.services.activity import record_activity

        conversation = Conversation.objects.select_related("user").get(pk=conversation_id)
        record_activity(conversation.user, "speaking_ai", seconds=call_seconds)
    except Exception:  # faollik hisobi suhbatni hech qachon buzmasin
        logger.exception("speaking_ai faolligini yozib bo'lmadi")
