from django.conf import settings
from django.db import models


class UserPresence(models.Model):
    """Foydalanuvchi ilovadan oxirgi marta qachon foydalangani (dashboard.auth yozadi, daqiqasiga ko'pi bilan 1 marta)."""

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="presence",
                                verbose_name="Foydalanuvchi")
    last_seen = models.DateTimeField("Oxirgi faollik", db_index=True)

    class Meta:
        verbose_name = "Oxirgi faollik"
        verbose_name_plural = "Oxirgi faolliklar"

    def __str__(self):
        return f"{self.user_id}: {self.last_seen}"


class Message(models.Model):
    """Xodim ↔ o'quvchi yozishmasi. Xodim paneldan yozadi, o'quvchi Telegram botda javob beradi."""

    class Channel(models.TextChoices):
        BOT = "bot", "Telegram bot"
        APP = "app", "Ilova"

    class Direction(models.TextChoices):
        OUT = "out", "Xodimdan"
        IN = "in", "O'quvchidan"

    class Status(models.TextChoices):
        QUEUED = "queued", "Navbatda"
        SENT = "sent", "Yetkazildi"
        FAILED = "failed", "Yuborilmadi"
        RECEIVED = "received", "Keldi"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="messages",
                             verbose_name="Foydalanuvchi")
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
                               related_name="+", verbose_name="Yuborgan xodim")
    channel = models.CharField("Kanal", max_length=8, choices=Channel.choices, default=Channel.BOT)
    direction = models.CharField("Yo'nalish", max_length=3, choices=Direction.choices)
    text = models.TextField("Matn")
    status = models.CharField("Holat", max_length=8, choices=Status.choices, default=Status.QUEUED)
    error = models.CharField("Xato", max_length=255, blank=True)
    telegram_message_id = models.BigIntegerField("Telegram xabar ID", null=True, blank=True)
    created_at = models.DateTimeField("Vaqti", auto_now_add=True)
    read_at = models.DateTimeField("Xodim o'qigan vaqti", null=True, blank=True)

    class Meta:
        verbose_name = "Xabar"
        verbose_name_plural = "Xabarlar"
        ordering = ["-id"]
        indexes = [models.Index(fields=["user", "-id"]),
                   models.Index(fields=["user"], name="dashboard_message_unread",
                                condition=models.Q(direction="in", read_at__isnull=True))]
        constraints = [  # Telegram webhook'ni takror yuborsa, xabar ikki marta yozilmaydi
            models.UniqueConstraint(fields=["user", "telegram_message_id"], name="uniq_message_telegram_id",
                                    condition=models.Q(direction="in")),
        ]

    def __str__(self):
        return f"{self.user_id} {self.direction}: {self.text[:40]}"
