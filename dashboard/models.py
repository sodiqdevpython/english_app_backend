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
