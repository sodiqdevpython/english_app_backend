"""Telefonga bildirishnoma (Firebase Cloud Messaging). FCM_CREDENTIALS_FILE sozlanmagan bo'lsa jim o'tadi."""
import logging

from django.conf import settings

logger = logging.getLogger(__name__)
_app = None


def _get_app():
    global _app
    if _app is None and settings.FCM_CREDENTIALS_FILE:
        import firebase_admin
        from firebase_admin import credentials

        _app = firebase_admin.initialize_app(credentials.Certificate(settings.FCM_CREDENTIALS_FILE))
    return _app


def notify_report_ready(conversation):
    from speaking.models import Device

    tokens = list(Device.objects.filter(user=conversation.user).values_list("token", flat=True))
    if not tokens:
        return 0
    try:
        app = _get_app()
    except Exception:
        logger.exception("Firebase'ni ishga tushirib bo'lmadi")
        return 0
    if app is None:
        logger.info("FCM sozlanmagan: suhbat #%s hisobot bildirishnomasi yuborilmadi", conversation.pk)
        return 0
    from firebase_admin import messaging

    message = messaging.MulticastMessage(
        tokens=tokens,
        notification=messaging.Notification(
            title="Hisobot tayyor!",
            body=f"\"{conversation.topic.title_uz}\" suhbati bo'yicha natijalaringizni ko'ring.",
        ),
        data={"type": "report_ready", "conversation_id": str(conversation.pk)},
    )
    try:
        response = messaging.send_each_for_multicast(message, app=app)
    except Exception:
        logger.exception("Bildirishnoma yuborilmadi")
        return 0
    stale = [tokens[i] for i, r in enumerate(response.responses) if not r.success and
             r.exception is not None and "registration-token-not-registered" in str(getattr(r.exception, "code", ""))]
    if stale:
        Device.objects.filter(token__in=stale).delete()
    return response.success_count
