"""Bir martalik kirish kodlari: yaratish va ishlatish."""
import hmac
import secrets
from datetime import timedelta

from django.conf import settings
from django.db import IntegrityError, transaction
from django.utils import timezone

from accounts.models import LoginCode
from accounts.services import limits

MAX_TRIES = 50


class TooManyRequests(Exception):
    """Bitta Telegram foydalanuvchisi daqiqasiga ruxsat etilganidan ko'p kod so'radi."""


def _random_code() -> str:
    return str(secrets.randbelow(900_000) + 100_000)


def is_test_code(code: str) -> bool:
    """Sinov kodi (.env: TEST_LOGIN_CODE; vergul bilan bir nechta bo'lishi mumkin). 6 ta raqam bo'lmagani hisobga olinmaydi."""
    matched = False
    for test in settings.TEST_LOGIN_CODE.split(","):
        test = test.strip()
        if len(test) == 6 and test.isascii() and test.isdigit():
            matched |= hmac.compare_digest(code.encode(), test.encode())
    return matched


def issue_code(telegram_id: int, username: str = "", first_name: str = "") -> LoginCode:
    """Yangi kod. Shu Telegram foydalanuvchisining oldingi kodi shu zahoti ishlamay qoladi."""
    if not limits.code_request_allowed(telegram_id):
        raise TooManyRequests
    now = timezone.now()
    LoginCode.objects.filter(expires_at__lte=now).delete()
    for _ in range(MAX_TRIES):
        code = _random_code()
        if is_test_code(code) or LoginCode.objects.filter(code=code).exists():
            continue
        try:
            with transaction.atomic():
                row, _created = LoginCode.objects.update_or_create(telegram_id=telegram_id, defaults={
                    "code": code,
                    "username": (username or "")[:64],
                    "first_name": (first_name or "")[:128],
                    "created_at": now,
                    "expires_at": now + timedelta(seconds=settings.LOGIN_CODE_TTL_SECONDS),
                })
            return row
        except IntegrityError:  # xuddi shu kodni ayni paytda boshqa so'rov oldi
            continue
    raise RuntimeError("Bo'sh kirish kodi topilmadi")


def redeem(code: str) -> LoginCode | None:
    """Kodni ishlatadi (qator o'chadi). Bir vaqtda kelgan ikki so'rovdan faqat bittasi muvaffaqiyatli bo'ladi."""
    row = LoginCode.objects.filter(code=code, expires_at__gt=timezone.now()).first()
    if row is None:
        return None
    deleted, _ = LoginCode.objects.filter(pk=row.pk, code=code).delete()
    return row if deleted else None
