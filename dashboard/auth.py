"""JWT autentifikatsiya + "oxirgi faollik" belgisi. Belgi yozilmay qolsa ham so'rov hech qachon buzilmaydi."""
import logging

from django.core.cache import cache
from django.db import transaction
from django.utils import timezone
from rest_framework_simplejwt.authentication import JWTAuthentication

logger = logging.getLogger(__name__)
STAMP_SECONDS = 60


def touch(user):
    from dashboard.models import UserPresence

    try:
        if cache.add(f"presence:{user.pk}", 1, STAMP_SECONDS):
            with transaction.atomic():
                UserPresence.objects.update_or_create(user_id=user.pk, defaults={"last_seen": timezone.now()})
    except Exception:
        logger.exception("Oxirgi faollik yozilmadi: user=%s", user.pk)


class PresenceJWTAuthentication(JWTAuthentication):
    def authenticate(self, request):
        result = super().authenticate(request)
        if result is not None:
            touch(result[0])
        return result
