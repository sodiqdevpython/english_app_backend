"""Telefonga bildirishnoma (Firebase Cloud Messaging). FCM_CREDENTIALS_FILE sozlanmagan bo'lsa jim o'tadi.

Matnlar bazada (`NotificationTemplate`, panelda tahrirlanadi): har tur uchun bir nechta variant, yuborishda faollaridan
tasodifiy bittasi tanlanadi. Bildirishnoma so'rovdan tashqarida ketadi, shuning uchun til qurilmada saqlanadi
(`Device.lang`): o'zbekcha ilovaga `_uz`, inglizchasiga `_en` matn boradi.

FCM `data`: `type` = `vocab_due` | `word_ready` | `report_ready`. `word_ready` da yana `entry_id` va `word`,
`report_ready` da `conversation_id` bor (ilova shu ikki maydonga qarab hisobotni ochadi).
"""
import logging
import random
import re
from collections import namedtuple

from django.conf import settings

from speaking.lang import EN, UZ
from speaking.seed import notifications as seed

logger = logging.getLogger(__name__)
_app = None

VOCAB_DUE, WORD_READY = "vocab_due", "word_ready"
REPORT_FIRST, REPORT_UP, REPORT_SAME, REPORT_DOWN = "report_first", "report_up", "report_same", "report_down"
REPORT_READY = "report_ready"  # ball qo'yilmagan hisobot: bazada varianti yo'q, umumiy matn ketadi
DATA_TYPE = {VOCAB_DUE: "vocab_due", WORD_READY: "word_ready"}  # qolgan hammasi — "report_ready"

REPORT_HISTORY = 5  # yangi ball o'quvchining oxirgi shuncha natijasi o'rtachasi bilan solishtiriladi
REPORT_STEP = 0.5   # shuncha va undan ko'p farq — «oshdi» / «pasaydi»

Text = namedtuple("Text", "id title_uz title_en body_uz body_en")
PLACEHOLDER = re.compile(r"\{(\w+)\}")


def is_configured() -> bool:
    return bool(settings.FCM_CREDENTIALS_FILE)


def _get_app():
    global _app
    if _app is None and settings.FCM_CREDENTIALS_FILE:
        import firebase_admin
        from firebase_admin import credentials

        _app = firebase_admin.initialize_app(credentials.Certificate(settings.FCM_CREDENTIALS_FILE))
    return _app


def _deliver(tokens, title, body, data):
    """FCM'ga bitta so'rov. Har token uchun (yuborildi, token eskirgan) juftligini qaytaradi."""
    from firebase_admin import messaging

    message = messaging.MulticastMessage(
        tokens=tokens, notification=messaging.Notification(title=title, body=body), data=data,
    )
    response = messaging.send_each_for_multicast(message, app=_get_app())
    outcome = []
    for r in response.responses:
        gone = not r.success and r.exception is not None and (
            isinstance(r.exception, messaging.UnregisteredError)
            or "registration-token-not-registered" in str(getattr(r.exception, "code", ""))
        )
        outcome.append((bool(r.success), gone))
    return outcome


# ---------------------------------------------------------------- matn


def _tidy(text: str) -> str:
    """Bo'sh qolgan o'rindan keyingi ortiqcha tinish belgilarini tozalaydi: «, so‘zlar kutyapti» -> «So‘zlar kutyapti»."""
    text = re.sub(r"[ \t]+", " ", text).strip()
    text = re.sub(r" ([,.!?;:])", r"\1", text)
    text = re.sub(r",([.!?])", r"\1", text)
    text = text.rstrip(", ")
    head = text.lstrip(", ")
    return head[:1].upper() + head[1:] if head != text else text


def fill(text, context, lang) -> str:
    """{name} kabi o'rinlarni to'ldiradi. Noma'lum yoki qiymati yo'q o'rin bo'sh qoladi — hech qachon xato bermaydi."""
    def value(match):
        found = (context or {}).get(match.group(1))
        if isinstance(found, dict):  # tilga qarab: {"uz": ..., "en": ...}
            found = found.get(lang)
        return "" if found is None else str(found)

    return _tidy(PLACEHOLDER.sub(value, str(text or "")))


def pick(kind) -> Text:
    """Shu turning faol variantlaridan tasodifiy bittasi; bazada yo'q bo'lsa — boshlang'ich matn."""
    from speaking.models import NotificationTemplate

    rows = list(NotificationTemplate.objects.filter(kind=kind, is_active=True)
                .values_list("id", "title_uz", "title_en", "body_uz", "body_en"))
    if rows:
        return Text(*random.choice(rows))
    return Text(None, *(seed.TEMPLATES[kind][0] if kind in seed.TEMPLATES else seed.GENERIC))


def render(user, kind, context=None, lang=EN, template=None):
    """(sarlavha, matn) — berilgan tilda. `template` berilmasa tasodifiy variant tanlanadi."""
    template = template or pick(kind)
    lang = UZ if lang == UZ else EN
    context = {"name": (getattr(user, "first_name", "") or "").strip(), **(context or {})}
    title, body = (template.title_uz, template.body_uz) if lang == UZ else (template.title_en, template.body_en)
    return fill(title, context, lang), fill(body, context, lang)


# ---------------------------------------------------------------- yuborish


def payload(kind, data=None) -> dict:
    """FCM `data`: tur va qo'shimcha maydonlar (FCM faqat matn qabul qiladi; bo'sh qiymatlar tashlab ketiladi)."""
    return {"type": DATA_TYPE.get(kind, REPORT_READY),
            **{name: str(value) for name, value in (data or {}).items() if value not in (None, "")}}


def send(user, kind, context=None, title=None, body=None, data=None) -> dict:
    """Foydalanuvchining hamma qurilmalariga yuboradi, har biriga o'z tilida.

    `title` / `body` berilsa, o'sha matn o'zgarishsiz ketadi (paneldagi sinov uchun). Qaytaradi:
    {"sent", "failed", "devices", "reason"}; `reason`: "" | no_devices | fcm_not_configured | fcm_error | send_failed.
    """
    from speaking.models import Device

    result = {"sent": 0, "failed": 0, "devices": 0, "reason": ""}
    devices = list(Device.objects.filter(user=user).values_list("token", "lang"))
    result["devices"] = len(devices)
    if not devices:
        return {**result, "reason": "no_devices"}
    try:
        app = _get_app()
    except Exception:
        logger.exception("Firebase'ni ishga tushirib bo'lmadi")
        return {**result, "failed": len(devices), "reason": "fcm_error"}
    if app is None:
        logger.info("FCM sozlanmagan: %s bildirishnomasi yuborilmadi (user=%s)", kind, user.pk)
        return {**result, "reason": "fcm_not_configured"}

    template = None if title and body else pick(kind)  # hamma tilga bitta variant
    extra = payload(kind, data)
    by_lang = {}
    for token, lang in devices:
        by_lang.setdefault(UZ if lang == UZ else EN, []).append(token)
    stale, broken = [], False
    for lang, tokens in by_lang.items():
        text = render(user, kind, context, lang, template) if template else ("", "")
        try:
            outcome = _deliver(tokens, title or text[0], body or text[1], extra)
        except Exception:
            logger.exception("Bildirishnoma yuborilmadi (%s, user=%s)", kind, user.pk)
            result["failed"] += len(tokens)
            broken = True
            continue
        for token, (ok, gone) in zip(tokens, outcome):
            result["sent" if ok else "failed"] += 1
            if gone:
                stale.append(token)
    if stale:
        Device.objects.filter(token__in=stale).delete()
    if not result["sent"]:
        result["reason"] = "fcm_error" if broken else "send_failed"
    return result


# ---------------------------------------------------------------- hisobot


def band_text(value) -> str:
    return f"{value:.1f}"


def report_kind(band, previous):
    """(tur, farq): yangi ball oldingi natijalar o'rtachasi bilan solishtiriladi.

    Oldingi natija yo'q — `report_first`; farq +0.5 va undan ko'p — `report_up`; −0.5 va undan past —
    `report_down`; qolgani — `report_same`.
    """
    previous = [b for b in previous if b]
    if not previous:
        return REPORT_FIRST, 0.0
    diff = round(band - sum(previous) / len(previous), 2)
    if diff >= REPORT_STEP:
        return REPORT_UP, diff
    if diff <= -REPORT_STEP:
        return REPORT_DOWN, diff
    return REPORT_SAME, diff


def previous_bands(report) -> list:
    """Shu o'quvchining bundan oldingi (ko'pi bilan 5 ta) ball qo'yilgan hisobotlari."""
    from speaking.models import Report

    return list(
        Report.objects.filter(conversation__user_id=report.conversation.user_id, overall_band__gt=0,
                              created_at__lt=report.created_at)
        .exclude(pk=report.pk).order_by("-created_at").values_list("overall_band", flat=True)[:REPORT_HISTORY]
    )


def report_message(conversation):
    """Hisobot bildirishnomasining (turi, o'rinlari): matn o'quvchining oldingi natijalariga qarab tanlanadi."""
    from speaking.models import Report

    context = {"title": {UZ: conversation.title_uz, EN: conversation.title_en}}
    report = Report.objects.select_related("conversation").filter(conversation=conversation).first()
    if report is None or not report.overall_band:
        return REPORT_READY, context
    kind, diff = report_kind(report.overall_band, previous_bands(report))
    return kind, {**context, "band": band_text(report.overall_band), "diff": band_text(abs(diff))}


def notify_report_ready(conversation):
    kind, context = report_message(conversation)
    return send(conversation.user, kind, context, data={"conversation_id": conversation.pk})


# ---------------------------------------------------------------- lug'at


def notify_word_ready(job):
    """AI so'zni yaratib bo'ldi (vocab GenerationJob muvaffaqiyatli tugadi)."""
    entry = job.result_entry
    word = (entry.headword if entry else "") or job.query
    return send(job.user, WORD_READY, {"word": word}, data={"entry_id": entry.pk if entry else "", "word": word})
