"""Telegram bot: /start ga kirish kodini beradi, o'quvchining oddiy xabarlarini esa panelga (dashboard) yetkazadi.
Webhook va `telegram_bot poll` shu yerga keladi."""
from django.conf import settings

from accounts.services import codes

CODE_TEXT = (
    "🔑 ShokhAcademy — kirish kodi / login code\n\n"
    "<code>{code}</code>\n\n"
    "{seconds} soniya amal qiladi. Ilovadagi kirish oynasiga kiriting. Kodni hech kimga bermang.\n"
    "Valid for {seconds} seconds. Type it into the app. Don't share it with anyone."
)
LIMIT_TEXT = (
    "Juda ko'p so'rov yuborildi. Bir daqiqadan so'ng qayta urinib ko'ring.\n"
    "Too many requests. Try again in a minute."
)
HINT_TEXT = "Kirish kodini olish uchun /start yuboring. / Send /start to get a login code."


def _forward(telegram_id, message) -> str:
    """Ro'yxatdan o'tgan o'quvchi yozgan xabar xodimlarga boradi; notanish odamga faqat yo'riqnoma."""
    from dashboard.services import messaging

    reply = messaging.receive(telegram_id, message)
    return HINT_TEXT if reply is None else reply


def handle_update(update) -> dict | None:
    """Telegram update -> javob (`sendMessage` parametrlari) yoki None (javob kerak emas)."""
    message = update.get("message") if isinstance(update, dict) else None
    if not isinstance(message, dict):
        return None
    chat, sender = message.get("chat") or {}, message.get("from") or {}
    if chat.get("type") != "private" or not sender.get("id") or sender.get("is_bot"):
        return None
    text = message.get("text") or ""
    if not text.startswith("/start"):
        reply = _forward(sender["id"], message) if not text.startswith("/") else HINT_TEXT
        if not reply:
            return None
    else:
        try:
            row = codes.issue_code(sender["id"], sender.get("username") or "", sender.get("first_name") or "")
            reply = CODE_TEXT.format(code=row.code, seconds=settings.LOGIN_CODE_TTL_SECONDS)
        except codes.TooManyRequests:
            reply = LIMIT_TEXT
    return {"chat_id": chat["id"], "text": reply, "parse_mode": "HTML"}
