"""O'quvchilarga xabar yuborish (kirish boti orqali) va ularning javoblarini qabul qilish."""
import logging
import time
from datetime import timedelta

import httpx
from django.conf import settings
from django.db import IntegrityError, transaction
from django.utils import timezone

from accounts.models import TelegramAccount
from dashboard.models import Message

logger = logging.getLogger(__name__)
MAX_TEXT = 4000  # Telegram chegarasi 4096: {ism} o'rniga ism qo'yilganda ham sig'sin
NAME = "{ism}"
ATTEMPTS = 3
INBOX_PER_MINUTE = 20  # bitta foydalanuvchidan: bazani to'ldirib yubormasin
ACK_EVERY = timedelta(hours=12)
ACK_TEXT = (
    "✅ Xabaringiz ShokhAcademy jamoasiga yetib bordi. Javobni shu yerda olasiz.\n"
    "Your message has reached the ShokhAcademy team."
)
MEDIA = {"photo": "rasm", "voice": "ovozli xabar", "video": "video", "video_note": "video xabar", "audio": "audio",
         "document": "fayl", "sticker": "stiker", "location": "joylashuv", "contact": "kontakt"}


class DeliveryError(Exception):
    def __init__(self, text, retry_after=0):
        super().__init__(text)
        self.retry_after = retry_after


def telegram_id_of(user):
    """Bot yoza oladigan Telegram id (sinov akkauntida -1, unga yozib bo'lmaydi)."""
    account = TelegramAccount.objects.filter(user=user, telegram_id__gt=0).first()
    return account.telegram_id if account else None


def _call(chat_id, text) -> int:
    """sendMessage -> Telegram xabar id'si. Xato matnlariga so'rov manzili (unda token bor) hech qachon tushmaydi."""
    if not settings.TELEGRAM_LOGIN_BOT_TOKEN:
        raise DeliveryError("Bot tokeni serverda sozlanmagan (TELEGRAM_LOGIN_BOT_TOKEN).")
    try:
        data = httpx.post(f"https://api.telegram.org/bot{settings.TELEGRAM_LOGIN_BOT_TOKEN}/sendMessage",
                          json={"chat_id": chat_id, "text": text}, timeout=10).json()
    except (httpx.HTTPError, ValueError) as exc:
        raise DeliveryError(f"Telegram bilan bog'lanib bo'lmadi ({type(exc).__name__}).") from None
    if data.get("ok"):
        return data["result"]["message_id"]
    code, description = data.get("error_code"), str(data.get("description") or "")
    if code == 429:
        raise DeliveryError("Telegram juda ko'p xabar deb to'xtatdi.",
                            retry_after=int((data.get("parameters") or {}).get("retry_after") or 1))
    if code == 403:
        raise DeliveryError("Foydalanuvchi botni bloklagan yoki to'xtatgan.")
    if code == 400 and "chat not found" in description.lower():
        raise DeliveryError("Foydalanuvchi bot bilan suhbatni ochmagan.")
    raise DeliveryError(f"Telegram xatosi: {description[:150] or code}")


def personalize(text, user):
    return text.replace(NAME, user.first_name or user.username)


def create(user, text, sender, channel=Message.Channel.BOT):
    return Message.objects.create(user=user, sender=sender, channel=channel, direction=Message.Direction.OUT,
                                  text=personalize(text, user), status=Message.Status.QUEUED)


def deliver(message, attempts=1):
    """Navbatdagi xabarni yuboradi va natijasini yozadi."""
    chat_id, error = telegram_id_of(message.user), "Foydalanuvchiga Telegram ulanmagan."
    for attempt in range(attempts if chat_id else 0):
        try:
            message.telegram_message_id = _call(chat_id, message.text)
            error = ""
            break
        except DeliveryError as exc:
            error = str(exc)
            if not exc.retry_after or attempt == attempts - 1:
                break
            time.sleep(min(exc.retry_after, 60))
    message.status = Message.Status.FAILED if error else Message.Status.SENT
    message.error = error
    message.save(update_fields=["status", "error", "telegram_message_id"])
    return message


def _content(update_message) -> str:
    text = (update_message.get("text") or update_message.get("caption") or "").strip()
    kind = next((label for key, label in MEDIA.items() if update_message.get(key)), None)
    return f"[{kind}] {text}".strip() if kind else text


def receive(telegram_id, update_message) -> str | None:
    """Botga kelgan oddiy xabar -> o'quvchi yozishmasi. Qaytaradi: botning javobi; "" — javob kerak emas; None —
    bu Telegram hech kimga ulanmagan yoki xabar bo'sh (bot odatdagi yo'riqnomasini beradi)."""
    account = TelegramAccount.objects.select_related("user").filter(telegram_id=telegram_id).first()
    text = _content(update_message)
    if account is None or not text:
        return None
    now = timezone.now()
    inbox = Message.objects.filter(user=account.user, direction=Message.Direction.IN)
    if inbox.filter(created_at__gt=now - timedelta(minutes=1)).count() >= INBOX_PER_MINUTE:
        return ""
    acknowledged = inbox.filter(created_at__gt=now - ACK_EVERY).exists()
    try:
        with transaction.atomic():
            Message.objects.create(user=account.user, channel=Message.Channel.BOT, direction=Message.Direction.IN,
                                   text=text, status=Message.Status.RECEIVED,
                                   telegram_message_id=update_message.get("message_id"))
    except IntegrityError:  # Telegram shu xabarni takror yubordi
        return ""
    return "" if acknowledged else ACK_TEXT


def unread():
    return Message.objects.filter(direction=Message.Direction.IN, read_at__isnull=True)
