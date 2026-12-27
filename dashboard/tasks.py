import time

from celery import shared_task

from dashboard.models import Message
from dashboard.services import messaging

PAUSE = 0.05  # Telegram botga sekundiga ~30 tagacha xabarga ruxsat beradi


@shared_task(ignore_result=True)
def deliver_messages(ids):
    """Ommaviy xabar. Faqat hali navbatda turganlari yuboriladi: vazifa qayta ishga tushsa takrorlanmaydi."""
    for pk in ids:
        message = Message.objects.select_related("user").filter(pk=pk, status=Message.Status.QUEUED).first()
        if message:
            messaging.deliver(message, attempts=messaging.ATTEMPTS)
            time.sleep(PAUSE)
