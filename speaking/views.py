import logging
import mimetypes
import os
import random
import tempfile
from datetime import timedelta

from django.conf import settings
from django.core.files import File
from django.db import transaction
from django.db.models import Max
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.utils._os import safe_join
from rest_framework import generics, status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle
from rest_framework.views import APIView

from . import errors, lang, prompts
from .lang import tr
from .models import AISettings, Conversation, Device, PracticeTopic, Report, Topic, Turn
from .serializers import (
    ConversationCreateSerializer,
    ConversationDetailSerializer,
    ConversationListSerializer,
    LiveTokenSerializer,
    PracticeTopicSerializer,
    TopicSerializer,
    TurnSerializer,
    UserTurnSerializer,
)
from .services import hints, ielts, live
from .services.analysis import report as report_service
from .services.llm.claude import get_llm
from .services.stt import router as stt_router
from .services import usage
from .services.usage import used_seconds_today

logger = logging.getLogger(__name__)
MIN_AUDIO_SECONDS = 0.5
DEVICE_STT = "device"  # nutq telefonning o'zida matnga aylantirilgan (TinyASR)
MAX_TURN_TEXT = 4000  # belgi (IELTS Part 2: ikki daqiqagacha uzluksiz nutq)
MAX_HISTORY_DAYS = 365
MAX_TURN_WORDS = 600
MAX_DEVICE_SECONDS = 300.0
NOT_HEARD = "Ovozingiz eshitilmadi. Mikrofonga yaqinroq gapirib, qayta urinib ko'ring."
NOT_HEARD_EN = "We couldn’t hear you. Speak closer to the microphone and try again."
mimetypes.add_type("audio/mp4", ".m4a")


def audio_duration(path):
    try:
        import mutagen

        info = mutagen.File(path)
        if info is not None and info.info is not None:
            return float(info.info.length)
    except Exception:
        logger.debug("mutagen davomiylikni aniqlay olmadi: %s", path)
    return None


def device_words(raw) -> list:
    """Telefon yuborgan so'zlar ({"text", "start", "end"}) -> Turn.verbatim_words formati. Yaroqsizlari tashlanadi."""
    words = []
    if not isinstance(raw, list):
        return words
    for item in raw[:MAX_TURN_WORDS]:
        if not isinstance(item, dict):
            continue
        try:
            word = str(item.get("text") or item.get("word") or "").strip()
            start, end = float(item["start"]), float(item["end"])
        except (KeyError, TypeError, ValueError):
            continue
        if word and 0 <= start <= end < 36000:  # NaN bu shartdan o'tmaydi
            words.append({"word": word[:64], "start": round(start, 2), "end": round(end, 2)})
    return words


def device_seconds(raw, text: str, words: list) -> float:
    """Gapirilgan vaqt: telefon yuborgani; bo'lmasa so'zlar vaqtidan yoki so'zlar sonidan taxmin (~2.5 so'z/s)."""
    try:
        seconds = float(raw)
    except (TypeError, ValueError):
        seconds = 0.0
    if not 0 < seconds < 36000:  # NaN ham shu yerga tushadi
        seconds = (words[-1]["end"] - words[0]["start"]) if words else len(text.split()) / 2.5
    return min(max(seconds, MIN_AUDIO_SECONDS), MAX_DEVICE_SECONDS)


class TopicListView(generics.ListAPIView):
    serializer_class = TopicSerializer
    pagination_class = None

    def get_queryset(self):
        return Topic.objects.filter(is_active=True).order_by("order", "id")


class PracticeTopicListView(APIView):
    """Mavzu bo'yicha mashq: har bir qism uchun tayyor mavzular, so'z va collocation'lari bilan (bitta so'rovda)."""

    def get(self, request):
        topics = (
            PracticeTopic.objects.filter(is_active=True, bank__is_active=True)
            .select_related("bank").prefetch_related("phrases", "bank__questions").order_by("part", "order", "id")
        )
        # O'quvchining shu mavzulardagi natijalari: necha marta yakunlagan va oxirgi bali
        results = {}
        done = (
            Conversation.objects.filter(user=request.user, kind=Conversation.Kind.TOPIC,
                                        practice_topic__isnull=False, status=Conversation.Status.READY)
            .order_by("started_at").values_list("practice_topic_id", "report__overall_band")
        )
        for topic_id, band in done:
            entry = results.setdefault(topic_id, {"times": 0, "band": None})
            entry["times"] += 1
            if band is not None:
                entry["band"] = band
        data = PracticeTopicSerializer(topics, many=True, context={"request": request, "results": results}).data
        return Response([item for item in data if item["questions"]])


class ConversationListCreateView(APIView):
    def get(self, request):
        """Suhbatlar tarixi. `?days=30` — faqat oxirgi 30 kun."""
        qs = Conversation.objects.filter(user=request.user).select_related("topic", "practice_topic", "report")
        try:
            days = int(request.query_params.get("days") or 0)
        except ValueError:
            days = 0
        if days > 0:
            qs = qs.filter(started_at__gte=timezone.now() - timedelta(days=min(days, MAX_HISTORY_DAYS)))
        qs = qs.order_by("-started_at")[:100]
        return Response(ConversationListSerializer(qs, many=True, context={"request": request}).data)

    def post(self, request):
        """Yangi suhbat. `kind`: "free" (erkin suhbat), "ielts" (imtihon) yoki "topic" (tanlangan mavzu bo'yicha
        mashq, `practice_topic_id` bilan); eski ilovalar `topic_id` yuboradi."""
        from .services.analysis.report import recurring_focus_notes

        serializer = ConversationCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        cfg = AISettings.load()
        if used_seconds_today(request.user) >= cfg.daily_limit_minutes * 60:
            raise errors.DailyLimitReached(cfg.daily_limit_minutes)

        fields = dict(user=request.user, mode=data["mode"], kind=Conversation.Kind.FREE)
        part = 0
        if data.get("kind") == Conversation.Kind.TOPIC:
            practice = data["practice_topic"]
            plan = ielts.build_topic_plan(practice)
            fields.update(kind=Conversation.Kind.TOPIC, practice_topic=practice, plan=plan,
                          hints=hints.build(request.user, practice))
            first_line, part = ielts.opening(plan), plan["steps"][0]["part"]
        elif data.get("kind") == Conversation.Kind.IELTS:  # savollar ham, so'zlar ham «Mavzular»dagi mavzulardan
            plan = ielts.build_plan(request.user)
            fields.update(kind=Conversation.Kind.IELTS, plan=plan,
                          hints=hints.build_exam(request.user, plan.get("practice") or []))
            first_line, part = ielts.opening(plan), plan["steps"][0]["part"]
        elif data.get("topic_id"):
            topic = Topic.objects.get(pk=data["topic_id"])
            fields.update(topic=topic, focus_notes=recurring_focus_notes(request.user),
                          hints=hints.build(request.user))
            first_line = topic.opening_line
        else:
            fields.update(focus_notes=recurring_focus_notes(request.user), hints=hints.build(request.user))
            first_line = random.choice(prompts.FREE_OPENERS)
        with transaction.atomic():
            conversation = Conversation.objects.create(**fields)
            Turn.objects.create(conversation=conversation, order=0, role=Turn.Role.AI, text=first_line, part=part)
        data = ConversationDetailSerializer(conversation, context={"request": request}).data
        return Response(data, status=status.HTTP_201_CREATED)


class ConversationDetailView(APIView):
    def get(self, request, pk):
        conversation = get_object_or_404(
            Conversation.objects.select_related("topic", "practice_topic").prefetch_related("turns"),
            pk=pk, user=request.user,
        )
        return Response(ConversationDetailSerializer(conversation, context={"request": request}).data)

    def delete(self, request, pk):
        """O'quvchi o'z suhbatini (hisoboti bilan) butunlay o'chiradi. Bugungi gaplar vaqti kunlik limitda qoladi."""
        with transaction.atomic():
            conversation = get_object_or_404(Conversation.objects.select_for_update(), pk=pk, user=request.user)
            usage.carry(request.user, conversation=conversation)
            for turn in conversation.turns.all():
                if turn.audio:
                    turn.audio.delete(save=False)
            conversation.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class TurnThrottle(UserRateThrottle):
    rate = "30/min"


class TurnCreateView(APIView):
    """Bitta gap -> Claude javobi. A (bosib gapirish) va B (qo'llarsiz) rejimlar uchun. Ikki xil kirish:

    - `text` (JSON): nutq telefonning o'zida matnga aylantirilgan (TinyASR) — serverga ovoz kelmaydi, STT ishlamaydi;
    - `audio` (multipart): eski ilovalar uchun — STT serverda (noutbuk).
    """

    parser_classes = [MultiPartParser, FormParser, JSONParser]
    throttle_classes = [TurnThrottle]

    def post(self, request, pk):
        conversation = get_object_or_404(Conversation.objects.select_related("topic", "user"), pk=pk,
                                         user=request.user)
        if conversation.status != Conversation.Status.ACTIVE:
            raise errors.ConversationClosed()
        cfg = AISettings.load()
        upload = request.FILES.get("audio")
        if upload is None and "text" in request.data:
            return self._text_turn(request, conversation, cfg)
        return self._audio_turn(request, conversation, cfg, upload)

    @staticmethod
    def _usage(user, cfg):
        used = used_seconds_today(user)
        limit_seconds = cfg.daily_limit_minutes * 60
        if used >= limit_seconds:
            raise errors.DailyLimitReached(cfg.daily_limit_minutes)
        return used, limit_seconds

    def _text_turn(self, request, conversation, cfg):
        text = " ".join(str(request.data.get("text") or "").split())[:MAX_TURN_TEXT]
        if not text:
            raise errors.AudioTooShort(tr(NOT_HEARD, NOT_HEARD_EN))
        used, limit_seconds = self._usage(request.user, cfg)
        words = device_words(request.data.get("words"))
        duration = device_seconds(request.data.get("audio_seconds"), text, words)
        # Telefondagi transkript vaqtlari bilan keladi: hisobot uchun qayta STT kerak emas (verbatim_* to'ldiriladi).
        fields = dict(text=text, audio_seconds=round(duration, 2), stt_provider=DEVICE_STT,
                      verbatim_text=text, verbatim_words=words, verbatim_provider=DEVICE_STT)
        user_turn, ai_turn = self._reply(conversation, cfg, fields)
        return self._respond(request, user_turn, ai_turn, used, limit_seconds, duration)

    def _audio_turn(self, request, conversation, cfg, upload):
        if upload is None or upload.size == 0:
            raise errors.AudioTooShort()
        if upload.size > settings.MAX_AUDIO_UPLOAD_BYTES:
            raise errors.AudioTooLong(cfg.max_utterance_seconds)
        used, limit_seconds = self._usage(request.user, cfg)

        ext = os.path.splitext(upload.name or "")[1].lower()[:6] or ".m4a"
        tmp_dir = os.path.join(settings.MEDIA_ROOT, "tmp")
        os.makedirs(tmp_dir, exist_ok=True)
        fd, tmp_path = tempfile.mkstemp(suffix=ext, dir=tmp_dir)
        try:
            with os.fdopen(fd, "wb") as fh:
                for chunk in upload.chunks():
                    fh.write(chunk)
            duration = audio_duration(tmp_path)
            if duration is not None:
                if duration > cfg.max_utterance_seconds + 1:
                    raise errors.AudioTooLong(cfg.max_utterance_seconds)
                if duration < MIN_AUDIO_SECONDS:
                    raise errors.AudioTooShort()

            result = stt_router.transcribe(tmp_path, "chat", conversation=conversation, user=request.user)
            duration = duration or result.duration
            if duration > cfg.max_utterance_seconds + 1:
                raise errors.AudioTooLong(cfg.max_utterance_seconds)
            if not result.text.strip():
                raise errors.AudioTooShort(tr(NOT_HEARD, NOT_HEARD_EN))

            fields = dict(text=result.text, audio_seconds=round(duration, 2), stt_provider=result.provider,
                          stt_ms=result.elapsed_ms)
            user_turn, ai_turn = self._reply(conversation, cfg, fields, audio_path=tmp_path, ext=ext)
        finally:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass
        return self._respond(request, user_turn, ai_turn, used, limit_seconds, duration)

    @staticmethod
    def _reply(conversation, cfg, fields, audio_path=None, ext=""):
        """Javobni oladi, so'ng o'quvchi va AI navbatlarini bitta tranzaksiyada saqlaydi.

        Erkin suhbatda javobni Claude yozadi. Imtihon va mavzu bo'yicha mashqda savollar tayyor rejadan olinadi,
        lekin gap javobmi yoki "savolni qaytaring/tushuntiring" so'rovimi — buni AI hal qiladi (ielts.decide):
        so'rov bo'lsa o'sha savolda qolinadi.
        """
        is_ielts = conversation.is_scripted
        reply, ai_ms, decision = None, None, None
        if is_ielts:
            decision = ielts.decide(conversation, fields["text"], cfg)
            ai_ms = (decision or {}).get("ms")
        else:
            history = list(conversation.turns.order_by("order"))
            pending = Turn(conversation=conversation, role=Turn.Role.USER, text=fields["text"],
                           order=(history[-1].order + 1) if history else 1)
            reply, ai_ms = get_llm().chat_reply(conversation, history + [pending], cfg)

        with transaction.atomic():
            locked = Conversation.objects.select_for_update().get(pk=conversation.pk)
            if locked.status != Conversation.Status.ACTIVE:
                raise errors.ConversationClosed()
            part = ai_part = 0
            update = ["total_audio_seconds", "plan"]
            before = ielts.before_answer(locked)  # «qayta javob berish» shu holatga qaytaradi
            if is_ielts:
                part, reply, ai_part, finished = ielts.answer(locked, fields["text"], decision=decision)
                update += ["step"]
                if finished:  # oxirgi savolga javob berildi: baholash darhol boshlanadi
                    from .tasks import generate_report

                    locked.status = Conversation.Status.REPORT_PENDING
                    locked.ended_at = timezone.now()
                    update += ["status", "ended_at"]
                    transaction.on_commit(lambda: generate_report.delay(locked.pk))
            next_order = (locked.turns.aggregate(m=Max("order"))["m"] or 0) + 1
            ielts.remember_answer(locked, before, next_order)
            user_turn = Turn(conversation=locked, order=next_order, role=Turn.Role.USER, part=part, **fields)
            if audio_path:
                with open(audio_path, "rb") as fh:
                    user_turn.audio.save(f"turn{ext}", File(fh), save=False)
            user_turn.save()
            ai_turn = Turn.objects.create(conversation=locked, order=next_order + 1, role=Turn.Role.AI,
                                          text=reply, ai_ms=ai_ms, part=ai_part)
            locked.total_audio_seconds = round(locked.total_audio_seconds + fields["audio_seconds"], 2)
            locked.save(update_fields=update)
        return user_turn, ai_turn

    @staticmethod
    def _respond(request, user_turn, ai_turn, used, limit_seconds, duration):
        # Kunlik faollik: o'quvchi gapirgan vaqt + AI javobini tinglash (~2.5 so'z/soniya)
        try:
            from learning.services.activity import record_activity

            record_activity(request.user, "speaking_ai", seconds=duration + len(ai_turn.text.split()) / 2.5)
        except Exception:  # faollik hisobi suhbatni hech qachon buzmasin
            logger.exception("speaking_ai faolligini yozib bo'lmadi")
        # Javobda o'z lug'atidagi so'z ishlatilgan bo'lsa — lug'atdagi takror sifatida hisoblanadi
        try:
            hints.credit_mine(request.user, user_turn.verbatim_text or user_turn.text,
                              user_turn.conversation.hints)
        except Exception:
            logger.exception("lug'at so'zini suhbatda hisoblab bo'lmadi")

        return Response(
            {
                "user_turn": UserTurnSerializer(user_turn, context={"hints": ai_turn.conversation.hints}).data,
                "ai_turn": TurnSerializer(ai_turn, context={"hints": ai_turn.conversation.hints}).data,
                "usage": {"used_seconds_today": round(used + duration), "daily_limit_seconds": limit_seconds},
                "status": ai_turn.conversation.status,
                "ielts": ielts.state(ai_turn.conversation),
            },
            status=status.HTTP_201_CREATED,
        )


class ConversationRetryView(APIView):
    """«Qayta javob berish»: oxirgi javob (va undan keyingi AI gaplari) o'chiriladi, suhbat o'sha savolga qaytadi.

    O'quvchi adashgan yoki gapi yarmida yuborilib ketgan bo'lsa shu savolga qaytadan javob beradi — AI va baho faqat
    yangi javobni ko'radi. Faqat eng oxirgi javob qayta beriladi; qayta beradigan javob bo'lmasa hech narsa
    o'zgarmaydi (`removed: false`) — ilova hozirgi savolni qayta o'qib beradi. O'chirilgan gap vaqti kunlik limitda
    qoladi.
    """

    throttle_classes = [TurnThrottle]

    def post(self, request, pk):
        with transaction.atomic():
            conversation = get_object_or_404(Conversation.objects.select_for_update(), pk=pk, user=request.user)
            if conversation.status != Conversation.Status.ACTIVE:
                raise errors.ConversationClosed()
            order = ielts.undo_answer(conversation)
            turns = list(conversation.turns.filter(order__gte=order).order_by("order")) if order else []
            removed = bool(turns) and turns[0].role == Turn.Role.USER
            if removed:
                usage.carry(request.user, turns)
                spoken = sum(t.audio_seconds for t in turns if t.role == Turn.Role.USER)
                for turn in turns:
                    if turn.audio:
                        turn.audio.delete(save=False)
                Turn.objects.filter(pk__in=[t.pk for t in turns]).delete()
                conversation.total_audio_seconds = max(0.0, round(conversation.total_audio_seconds - spoken, 2))
                conversation.save(update_fields=["plan", "step", "total_audio_seconds"])
            else:  # eslab qolingan javob yo'q (yoki mos kelmadi): holatga tegilmaydi
                conversation.refresh_from_db(fields=["plan", "step"])
                plan = dict(conversation.plan or {})
                if plan.pop("undo", None) is not None:
                    conversation.plan = plan
                    conversation.save(update_fields=["plan"])
        conversation = (Conversation.objects.select_related("topic", "practice_topic").prefetch_related("turns")
                        .get(pk=pk))
        return Response({
            "removed": removed,
            "conversation": ConversationDetailSerializer(conversation, context={"request": request}).data,
            "usage": {"used_seconds_today": round(used_seconds_today(request.user)),
                      "daily_limit_seconds": AISettings.load().daily_limit_minutes * 60},
        })


class ConversationNextPartView(APIView):
    """IELTS: qism tugagach o'quvchi "keyingi qism"ni bosadi — imtihonchi navbatdagi qismni boshlaydi."""

    def post(self, request, pk):
        with transaction.atomic():
            conversation = get_object_or_404(Conversation.objects.select_for_update(), pk=pk, user=request.user)
            if conversation.status != Conversation.Status.ACTIVE:
                raise errors.ConversationClosed()
            if conversation.kind != Conversation.Kind.IELTS:
                raise ielts.IeltsNotExpected(tr("Bu suhbat IELTS imtihoni emas.",
                                                "This conversation is not an IELTS test."))
            text, part = ielts.next_part(conversation)
            next_order = (conversation.turns.aggregate(m=Max("order"))["m"] or 0) + 1
            ai_turn = Turn.objects.create(conversation=conversation, order=next_order, role=Turn.Role.AI,
                                          text=text, part=part)
            conversation.save(update_fields=["plan"])
        return Response({"ai_turn": TurnSerializer(ai_turn).data, "status": conversation.status,
                         "ielts": ielts.state(conversation)}, status=status.HTTP_201_CREATED)


class ConversationFinishView(APIView):
    def post(self, request, pk):
        from .tasks import generate_report

        with transaction.atomic():
            conversation = get_object_or_404(
                Conversation.objects.select_for_update(), pk=pk, user=request.user
            )
            if conversation.status == Conversation.Status.ACTIVE:
                if not conversation.turns.filter(role=Turn.Role.USER).exists():
                    # o'quvchi hech narsa demagan: baholanadigan narsa yo'q, tarixda bo'sh yozuv qolmasin
                    conversation.delete()
                    return Response({"id": pk, "status": "discarded"})
                conversation.status = Conversation.Status.REPORT_PENDING
                conversation.ended_at = timezone.now()
                conversation.save(update_fields=["status", "ended_at"])
                transaction.on_commit(lambda: generate_report.delay(conversation.pk))
        return Response({"id": conversation.pk, "status": conversation.status}, status=status.HTTP_202_ACCEPTED)


class ReportView(APIView):
    def get(self, request, pk):
        conversation = get_object_or_404(Conversation, pk=pk, user=request.user)
        report = Report.objects.filter(conversation=conversation).first()
        if conversation.status != Conversation.Status.READY or report is None:
            body = {"status": conversation.status}
            if conversation.status == Conversation.Status.FAILED:
                body["detail"] = tr(
                    "Hisobotni tayyorlashda xatolik yuz berdi. Birozdan so'ng qayta urinib ko'ramiz.",
                    "Something went wrong while preparing the report. We’ll try again in a moment.")
            return Response(body, status=status.HTTP_202_ACCEPTED)
        return Response(
            {"status": "ready", "report": report_service.localized(report.content), "model": report.model,
             "created_at": report.created_at}
        )


class DeviceView(APIView):
    def post(self, request):
        token = (request.data.get("token") or "").strip()
        if not token:
            raise errors.AppError("Qurilma tokeni yuborilmadi.")
        # Til so'rovdan (Accept-Language) olinadi: bildirishnoma keyin shu tilda yuboriladi.
        Device.objects.update_or_create(
            token=token, defaults={"user": request.user, "platform": request.data.get("platform", "android")[:16],
                                   "lang": lang.current()}
        )
        return Response({"status": "ok"}, status=status.HTTP_201_CREATED)


class LiveTokenView(APIView):
    def post(self, request):
        serializer = LiveTokenSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        conversation = get_object_or_404(Conversation, pk=serializer.validated_data["conversation_id"],
                                         user=request.user)
        if conversation.mode != Conversation.Mode.B:
            raise errors.LiveWrongMode()
        if conversation.status != Conversation.Status.ACTIVE:
            raise errors.ConversationClosed()
        cfg = AISettings.load()
        live.ensure_allowed(request.user, cfg)
        max_seconds = live.remaining_seconds(request.user, cfg, conversation)
        if max_seconds <= 0:
            raise errors.DailyLimitReached(cfg.daily_limit_minutes)
        return Response(live.create_token(request.user, conversation, max_seconds))


# Hammaga ochiq kontent papkalari (mavzu, kurs, dars, lug'at, shadowing rasmlari)
PUBLIC_MEDIA_PREFIXES = ("topics/", "courses/", "lessons/", "vocab/", "shadowing/")


def protected_media(request, path):
    """Media fayllar: o'quvchi audiolari faqat admin uchun, kontent rasmlari hammaga ochiq."""
    if not path.startswith(PUBLIC_MEDIA_PREFIXES) and not (request.user.is_authenticated and request.user.is_staff):
        raise Http404
    try:
        full = safe_join(str(settings.MEDIA_ROOT), path)
    except Exception:
        raise Http404
    if not os.path.isfile(full):
        raise Http404
    content_type = mimetypes.guess_type(full)[0] or "application/octet-stream"
    response = FileResponse(open(full, "rb"), content_type=content_type)
    if content_type == "image/svg+xml":  # alohida oynada ochilsa ham ichidagi skript ishlamasin
        response["Content-Security-Policy"] = "default-src 'none'; style-src 'unsafe-inline'; img-src data:; sandbox"
    return response
