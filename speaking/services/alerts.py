"""Ogohlantirishlar (Telegram bot orqali). Token sozlanmagan bo'lsa faqat logga yoziladi."""
import logging

import httpx
from django.conf import settings

logger = logging.getLogger(__name__)


def send_alert(text: str) -> bool:
    logger.warning("ALERT: %s", text)
    token, chat_id = settings.TELEGRAM_BOT_TOKEN, settings.TELEGRAM_CHAT_ID
    if not token or not chat_id:
        return False
    try:
        resp = httpx.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            json={"chat_id": chat_id, "text": f"⚠️ Speaking AI\n{text}"},
            timeout=10,
        )
        return resp.status_code == 200
    except httpx.HTTPError:
        logger.exception("Telegram ogohlantirishini yuborib bo'lmadi")
        return False
