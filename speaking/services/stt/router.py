"""STT tanlovchi: avval noutbuk, ishlamasa darhol Groq (bir marta qayta urinish bilan).

Provayderlar ro'yxati kengaytiriladigan: kelajakda uchinchi zaxira (masalan, OpenAI) FALLBACK_PROVIDERS'ga qo'shiladi.
"""
import logging
import time

from django.core.cache import cache
from django.utils import timezone

from speaking import errors
from speaking.models import AISettings, ServiceStatus
from speaking.services import costs
from speaking.services.alerts import send_alert

from .base import STTError, STTResult
from .groq import GroqWhisperProvider
from .laptop import LaptopWhisperProvider

logger = logging.getLogger(__name__)

LAPTOP = LaptopWhisperProvider()
FALLBACK_PROVIDERS = [GroqWhisperProvider()]
GROQ_RETRIES = 2  # 1 urinish + 1 qayta urinish
GROQ_ALERT_AFTER = 5

KEY_FAILED_UNTIL = "stt:laptop:failed_until"  # so'rov xatosidan keyin 30 soniya
KEY_HEALTH_DOWN = "stt:laptop:health_down"  # 15 soniyalik tekshiruv natijasi


def laptop_available(cfg) -> bool:
    if not cfg.laptop_enabled:
        return False
    failed_until = cache.get(KEY_FAILED_UNTIL)
    if failed_until and failed_until > time.time():
        return False
    return not cache.get(KEY_HEALTH_DOWN, False)


def mark_laptop_failed(cfg, error: str):
    cache.set(KEY_FAILED_UNTIL, time.time() + cfg.laptop_offline_seconds, timeout=cfg.laptop_offline_seconds + 5)
    _update_status("laptop", ok=False, error=error)


def _update_status(name, ok, error="", info=None):
    now = timezone.now()
    status, _ = ServiceStatus.objects.get_or_create(name=name)
    status.last_check = now
    if ok:
        status.is_up = True
        status.last_up = now
        status.down_since = None
        status.consecutive_failures = 0
        status.alert_sent = False
        status.last_error = ""
    else:
        if status.is_up or status.down_since is None:
            status.down_since = now
        status.is_up = False
        status.consecutive_failures += 1
        status.last_error = (error or "")[:255]
    if info is not None:
        status.info = info
    status.save()
    return status


def check_laptop_health():
    cfg = AISettings.load()
    if not cfg.laptop_enabled:
        cache.set(KEY_HEALTH_DOWN, True, timeout=60)
        return False
    ok, info = LAPTOP.health(cfg)
    # keyingi tekshiruvgacha (15 s) amal qiladi, biroz zaxira bilan
    cache.set(KEY_HEALTH_DOWN, not ok, timeout=40)
    _update_status("laptop", ok=ok, error=info.get("error", "") if not ok else "", info=info)
    return ok


def _call(provider, audio_path, mode, cfg):
    """Provayderdagi kutilmagan xato ham 500 emas, keyingi provayderga o'tishga olib kelsin."""
    try:
        return provider.transcribe(audio_path, mode, cfg)
    except STTError:
        raise
    except Exception as exc:
        logger.exception("%s provayderida kutilmagan xato", provider.name)
        raise STTError(f"{provider.name}: {exc.__class__.__name__}: {exc}") from exc


def transcribe(audio_path: str, mode: str = "chat", *, conversation=None, user=None,
               prefer_cloud: bool = False) -> STTResult:
    """prefer_cloud=True (jonli rejim sozlamasi): avval Groq, u ishlamasa noutbuk."""
    cfg = AISettings.load()
    purpose = mode
    if prefer_cloud:
        try:
            return _transcribe_fallbacks(audio_path, mode, cfg, conversation, user)
        except errors.STTUnavailable:
            if not laptop_available(cfg):
                raise
            logger.warning("Groq ishlamadi, noutbukka o'tilmoqda")
    if laptop_available(cfg):
        try:
            result = _call(LAPTOP, audio_path, mode, cfg)
            costs.log_stt(result, purpose=purpose, conversation=conversation, user=user)
            return result
        except STTError as exc:
            logger.warning("Noutbuk STT xatosi, Groq'ga o'tilmoqda: %s", exc)
            mark_laptop_failed(cfg, str(exc))
            costs.log_stt(provider="laptop", purpose=purpose, success=False, error=str(exc),
                          conversation=conversation, user=user)
            if prefer_cloud:
                raise errors.STTUnavailable() from exc
    if prefer_cloud:
        raise errors.STTUnavailable()
    return _transcribe_fallbacks(audio_path, mode, cfg, conversation, user)


def _transcribe_fallbacks(audio_path, mode, cfg, conversation, user) -> STTResult:
    purpose = mode
    last_error = None
    for provider in FALLBACK_PROVIDERS:
        for attempt in range(GROQ_RETRIES):
            try:
                result = _call(provider, audio_path, mode, cfg)
                _update_status(provider.name, ok=True)
                costs.log_stt(result, purpose=purpose, conversation=conversation, user=user)
                return result
            except STTError as exc:
                last_error = exc
                logger.warning("%s STT xatosi (urinish %s): %s", provider.name, attempt + 1, exc)
                status = _update_status(provider.name, ok=False, error=str(exc))
                costs.log_stt(provider=provider.name, purpose=purpose, success=False, error=str(exc),
                              conversation=conversation, user=user)
                if status.consecutive_failures >= GROQ_ALERT_AFTER and not status.alert_sent:
                    send_alert(f"{provider.name} ketma-ket {status.consecutive_failures} marta xato qaytardi: {exc}")
                    ServiceStatus.objects.filter(pk=status.pk).update(alert_sent=True)
    logger.error("Barcha STT provayderlari ishlamadi: %s", last_error)
    raise errors.STTUnavailable()
