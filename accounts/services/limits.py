"""Cache'dagi daqiqalik hisoblagichlar: kod so'rash va noto'g'ri kodlar."""
from django.conf import settings
from django.core.cache import cache
from rest_framework.exceptions import Throttled

WINDOW_SECONDS = 60
FAILURES_KEY = "tg-login:failures"


def bump(key: str) -> int:
    """Hisoblagichni bittaga oshiradi; birinchi oshirishdan 60 soniya o'tgach u noldan boshlanadi."""
    cache.add(key, 0, WINDOW_SECONDS)
    try:
        return cache.incr(key)
    except ValueError:  # add va incr orasida muddati tugab qoldi
        cache.set(key, 1, WINDOW_SECONDS)
        return 1


def code_request_allowed(telegram_id: int) -> bool:
    return bump(f"tg-login:requests:{telegram_id}") <= settings.LOGIN_CODE_REQUESTS_PER_MINUTE


def check_failure_cap():
    """Hammaning noto'g'ri kodlari birgalikda ko'payib ketsa (kod terish hujumi) — daqiqa o'tguncha 429."""
    if (cache.get(FAILURES_KEY) or 0) > settings.LOGIN_FAILURES_PER_MINUTE:
        raise Throttled(wait=WINDOW_SECONDS)


def record_failure():
    bump(FAILURES_KEY)
