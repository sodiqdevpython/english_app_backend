"""Bildirishnoma sinovi: xodim o'quvchini va turni tanlaydi, matnni ko'radi (kerak bo'lsa tahrirlaydi) va yuboradi.

Matnga imkon qadar o'quvchining haqiqiy ma'lumoti qo'yiladi (bugungi takror so'zlari, oxirgi hisoboti); u yo'q bo'lsa —
namuna qiymatlar (`sample: true`).
"""
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from rest_framework.exceptions import ParseError, ValidationError
from rest_framework.response import Response

from speaking.lang import EN, UZ
from speaking.models import Conversation, Device, NotificationTemplate
from speaking.services import notify

from .crud import StaffView, label_of
from .permissions import require
from .services import audit

User = get_user_model()
KINDS = dict(NotificationTemplate.Kind.choices)
MAX_TITLE, MAX_BODY = 120, 300
SAMPLE_COUNT, SAMPLE_WORD, SAMPLE_NEW_WORD, SAMPLE_BAND, SAMPLE_DIFF = 7, "resilient", "serendipity", 6.5, 0.5
SAMPLE_TITLE = {UZ: "Erkin suhbat", EN: "Free talk"}


def _vocab_due(user):
    from vocab.models import UserWord
    from vocab.services import memory

    due = UserWord.objects.filter(memory.q_due(user), user=user)
    count = due.count()
    words = (due if count else UserWord.objects.filter(user=user)).order_by("?")
    word = words.values_list("sense__word_display", flat=True).first()
    return {"count": count or SAMPLE_COUNT, "word": word or SAMPLE_WORD}, {}, not count


def _word_ready(user):
    from vocab.models import GenerationJob

    job = (GenerationJob.objects.filter(user=user, status=GenerationJob.Status.SUCCEEDED, result_entry__isnull=False)
           .select_related("result_entry").order_by("-id").first())
    if job is None:
        return {"word": SAMPLE_NEW_WORD}, {"word": SAMPLE_NEW_WORD}, True
    word = job.result_entry.headword
    return {"word": word}, {"entry_id": job.result_entry_id, "word": word}, False


def _report(user, kind):
    """Oxirgi baholangan suhbat; farq haqiqiy natija shu turga to'g'ri kelsagina haqiqiy, aks holda namuna."""
    conversation = (Conversation.objects.filter(user=user, status=Conversation.Status.READY, report__overall_band__gt=0)
                    .select_related("report", "topic", "practice_topic").order_by("-report__created_at").first())
    if conversation is None:
        context = {"title": SAMPLE_TITLE, "band": notify.band_text(SAMPLE_BAND), "diff": notify.band_text(SAMPLE_DIFF)}
        return context, {}, True
    real_kind, context = notify.report_message(conversation)
    if real_kind != kind:
        context["diff"] = notify.band_text(SAMPLE_DIFF)
    return context, {"conversation_id": conversation.pk}, False


def message_for(user, kind):
    """(matn o'rinlari, FCM data, namunami) — shu o'quvchi va tur uchun."""
    if kind == notify.VOCAB_DUE:
        return _vocab_due(user)
    if kind == notify.WORD_READY:
        return _word_ready(user)
    return _report(user, kind)


def _target(params):
    """So'rovdagi {user_id, kind} -> (foydalanuvchi, tur)."""
    if not hasattr(params, "get"):
        raise ParseError
    user_id, kind = params.get("user_id"), params.get("kind")
    if isinstance(user_id, bool) or not str(user_id or "").isdigit():
        raise ValidationError({"user_id": ["Foydalanuvchini tanlang."]})
    if kind not in KINDS:
        raise ValidationError({"kind": ["Bildirishnoma turini tanlang."]})
    return get_object_or_404(User, pk=int(user_id)), kind


def _text(data, name, limit):
    value = data.get(name)
    if value is None:
        return None
    if not isinstance(value, str):
        raise ValidationError({name: ["Matn bo'lishi kerak."]})
    value = value.strip()
    if len(value) > limit:
        raise ValidationError({name: [f"{limit} belgidan oshmasin."]})
    return value or None


class PreviewView(StaffView):
    """GET ?user_id=&kind= — ikki tildagi tayyor matn (tasodifiy variant) va o'quvchining qurilmalari."""

    def get(self, request):
        require(request.user, "view", User, NotificationTemplate)
        user, kind = _target(request.query_params)
        context, data, sample = message_for(user, kind)
        template = notify.pick(kind)
        texts = {lang: dict(zip(("title", "body"), notify.render(user, kind, context, lang, template)))
                 for lang in (UZ, EN)}
        langs = list(Device.objects.filter(user=user).values_list("lang", flat=True))
        return Response({
            "user": {"id": user.pk, "label": label_of(user)}, "kind": kind, "kind_label": KINDS[kind],
            "template_id": template.id, **texts, "sample": sample, "data": notify.payload(kind, data),
            "devices": {"count": len(langs), "langs": sorted(set(langs))},
            "fcm_configured": notify.is_configured(),
        })


class TestView(StaffView):
    """POST {user_id, kind, title?, body?} — o'quvchining qurilmalariga yuboradi.

    `title` / `body` berilsa o'sha matn ketadi; berilmasa har qurilmaga o'z tilidagi tasodifiy variant.
    """

    def post(self, request):
        require(request.user, "view", User)
        require(request.user, "change", NotificationTemplate)
        user, kind = _target(request.data)
        title, body = _text(request.data, "title", MAX_TITLE), _text(request.data, "body", MAX_BODY)
        context, data, _ = message_for(user, kind)
        result = notify.send(user, kind, context, title=title, body=body, data=data)
        audit.log(request.user, user, "change",
                  f"Sinov bildirishnomasi ({KINDS[kind]}): {result['sent']}/{result['devices']} qurilmaga yuborildi"
                  + (f" [{result['reason']}]" if result["reason"] else ""))
        return Response(result)
