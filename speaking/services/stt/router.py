"""Serverdagi STT: faqat noutbukdagi Whisper (bepul). Pullik bulut zaxirasi yo'q.

Yangi ilovada nutq telefonning o'zida matnga aylanadi; bu yo'l ovozni serverga yuboradigan eski ilovalar uchun.
"""
import logging
import time

from django.core.cache import cache
from django.utils import timezone

from speaking import errors
from speaking.models import AISettings, ServiceStatus
from speaking.services import costs

from .base import STTError, STTResult
from .laptop import LaptopWhisperProvider

logger = logging.getLogger(__name__)

LAPTOP = LaptopWhisperProvider()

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


def transcribe(audio_path: str, mode: str = "chat", *, conversation=None, user=None) -> STTResult:
    cfg = AISettings.load()
    if not laptop_available(cfg):
        raise errors.STTUnavailable()
    try:
        result = LAPTOP.transcribe(audio_path, mode, cfg)
    except Exception as exc:  # kutilmagan xato ham 500 emas, tushunarli javob bo'lib qaytsin
        if isinstance(exc, STTError):
            logger.warning("Noutbuk STT xatosi: %s", exc)
        else:
            logger.exception("Noutbuk STT'da kutilmagan xato")
        mark_laptop_failed(cfg, str(exc))
        costs.log_stt(provider="laptop", purpose=mode, success=False, error=str(exc),
                      conversation=conversation, user=user)
        raise errors.STTUnavailable() from exc
    costs.log_stt(result, purpose=mode, conversation=conversation, user=user)
    return result
