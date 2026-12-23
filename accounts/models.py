"""Telegram orqali kirish: foydalanuvchining Telegram akkaunti va bir martalik kirish kodlari."""
from django.conf import settings
from django.db import models
from django.utils import timezone


class TelegramAccount(models.Model):
    """Foydalanuvchi ↔ Telegram id. Sinov akkauntida `telegram_id = -1` (haqiqiy odamda bunday bo'lmaydi)."""

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="telegram",
                                verbose_name="Foydalanuvchi")
    telegram_id = models.BigIntegerField("Telegram ID", unique=True)
    username = models.CharField("Telegram username", max_length=64, blank=True)
    first_name = models.CharField("Telegramdagi ism", max_length=128, blank=True)
    created_at = models.DateTimeField("Ulangan vaqti", auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Telegram akkaunt"
        verbose_name_plural = "Telegram akkauntlar"

    def __str__(self):
        return f"{self.user} ({self.telegram_id})"


class LoginCode(models.Model):
    """Bot bergan kod. Har bir Telegram foydalanuvchisiga BITTA qator: yangi kod eskisini almashtiradi."""

    telegram_id = models.BigIntegerField("Telegram ID", unique=True)
    code = models.CharField("Kod", max_length=6, unique=True)
    username = models.CharField("Telegram username", max_length=64, blank=True)
    first_name = models.CharField("Telegramdagi ism", max_length=128, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    expires_at = models.DateTimeField(db_index=True)

    class Meta:
        verbose_name = "Kirish kodi"
        verbose_name_plural = "Kirish kodlari"

    def __str__(self):
        return f"{self.telegram_id}"  # kodning o'zi hech qayerda (log, admin) ko'rinmasin
