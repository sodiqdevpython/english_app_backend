import logging
import mimetypes
import os
import tempfile
from django.conf import settings
from django.core.files import File
from django.db import transaction
from django.db.models import Max
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.utils._os import safe_join
from rest_framework import generics, status
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle
from rest_framework.views import APIView

from . import errors
from .models import AISettings, Conversation, Device, Report, Topic, Turn
from .serializers import (
    ConversationCreateSerializer,
    ConversationDetailSerializer,
    ConversationListSerializer,
    LiveTokenSerializer,
    TopicSerializer,
    TurnSerializer,
    UserTurnSerializer,
)
from .services import live
from .services.llm.claude import get_llm
from .services.stt import router as stt_router
from .services.usage import used_seconds_today

logger = logging.getLogger(__name__)
MIN_AUDIO_SECONDS = 0.5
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


class TopicListView(generics.ListAPIView):
    serializer_class = TopicSerializer
    pagination_class = None

    def get_queryset(self):
        return Topic.objects.filter(is_active=True).order_by("order", "id")


class ConversationListCreateView(APIView):
    def get(self, request):
        qs = (
            Conversation.objects.filter(user=request.user)
            .select_related("topic", "report")
            .order_by("-started_at")[:100]
        )
        return Response(ConversationListSerializer(qs, many=True, context={"request": request}).data)

    def post(self, request):
        from .services.analysis.report import recurring_focus_notes

        serializer = ConversationCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        cfg = AISettings.load()
        topic = Topic.objects.get(pk=serializer.validated_data["topic_id"])
        if used_seconds_today(request.user) >= cfg.daily_limit_minutes * 60:
            raise errors.DailyLimitReached(cfg.daily_limit_minutes)
        with transaction.atomic():
            conversation = Conversation.objects.create(
                user=request.user,
                topic=topic,
                mode=serializer.validated_data["mode"],
                focus_notes=recurring_focus_notes(request.user),
            )
            Turn.objects.create(conversation=conversation, order=0, role=Turn.Role.AI, text=topic.opening_line)
        data = ConversationDetailSerializer(conversation, context={"request": request}).data
        return Response(data, status=status.HTTP_201_CREATED)


class ConversationDetailView(APIView):
    def get(self, request, pk):
        conversation = get_object_or_404(
            Conversation.objects.select_related("topic").prefetch_related("turns"), pk=pk, user=request.user
        )
        return Response(ConversationDetailSerializer(conversation, context={"request": request}).data)


class TurnThrottle(UserRateThrottle):
    rate = "30/min"


class TurnCreateView(APIView):
    """Bitta gap: audio -> STT (Groq/noutbuk) -> Claude javobi. A (bosib gapirish) va B (qo'llarsiz) rejimlar uchun."""

    parser_classes = [MultiPartParser, FormParser]
    throttle_classes = [TurnThrottle]

    def post(self, request, pk):
        conversation = get_object_or_404(Conversation.objects.select_related("topic", "user"), pk=pk,
                                         user=request.user)
        if conversation.status != Conversation.Status.ACTIVE:
            raise errors.ConversationClosed()
        upload = request.FILES.get("audio")
        if upload is None or upload.size == 0:
            raise errors.AudioTooShort()
        cfg = AISettings.load()
        if upload.size > settings.MAX_AUDIO_UPLOAD_BYTES:
            raise errors.AudioTooLong(cfg.max_utterance_seconds)

        used = used_seconds_today(request.user)
        limit_seconds = cfg.daily_limit_minutes * 60
        if used >= limit_seconds:
            raise errors.DailyLimitReached(cfg.daily_limit_minutes)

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

            result = stt_router.transcribe(tmp_path, "chat", conversation=conversation, user=request.user,
                                           prefer_cloud=cfg.chat_stt_cloud_first)
            duration = duration or result.duration
            if duration > cfg.max_utterance_seconds + 1:
                raise errors.AudioTooLong(cfg.max_utterance_seconds)
            if not result.text.strip():
                raise errors.AudioTooShort("Ovozingiz eshitilmadi. Mikrofonga yaqinroq gapirib, qayta urinib ko'ring.")

            history = list(conversation.turns.order_by("order"))
            pending = Turn(conversation=conversation, role=Turn.Role.USER, text=result.text,
                           order=(history[-1].order + 1) if history else 1)
            reply, ai_ms = get_llm().chat_reply(conversation, history + [pending], cfg)

            with transaction.atomic():
                locked = Conversation.objects.select_for_update().get(pk=conversation.pk)
                if locked.status != Conversation.Status.ACTIVE:
                    raise errors.ConversationClosed()
                next_order = (locked.turns.aggregate(m=Max("order"))["m"] or 0) + 1
                user_turn = Turn(
                    conversation=locked,
                    order=next_order,
                    role=Turn.Role.USER,
                    text=result.text,
                    audio_seconds=round(duration, 2),
                    stt_provider=result.provider,
                    stt_ms=result.elapsed_ms,
                )
                with open(tmp_path, "rb") as fh:
                    user_turn.audio.save(f"turn{ext}", File(fh), save=False)
                user_turn.save()
                ai_turn = Turn.objects.create(conversation=locked, order=next_order + 1, role=Turn.Role.AI,
                                              text=reply, ai_ms=ai_ms)
                locked.total_audio_seconds = round(locked.total_audio_seconds + duration, 2)
                locked.save(update_fields=["total_audio_seconds"])
        finally:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass

        # Kunlik faollik: o'quvchi gapirgan vaqt + AI javobini tinglash (~2.5 so'z/soniya)
        try:
            from learning.services.activity import record_activity

            record_activity(request.user, "speaking_ai", seconds=duration + len(reply.split()) / 2.5)
        except Exception:  # faollik hisobi suhbatni hech qachon buzmasin
            logger.exception("speaking_ai faolligini yozib bo'lmadi")

        return Response(
            {
                "user_turn": UserTurnSerializer(user_turn).data,
                "ai_turn": TurnSerializer(ai_turn).data,
                "usage": {"used_seconds_today": round(used + duration), "daily_limit_seconds": limit_seconds},
            },
            status=status.HTTP_201_CREATED,
        )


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
                body["detail"] = "Hisobotni tayyorlashda xatolik yuz berdi. Birozdan so'ng qayta urinib ko'ramiz."
            return Response(body, status=status.HTTP_202_ACCEPTED)
        return Response(
            {"status": "ready", "report": report.content, "model": report.model, "created_at": report.created_at}
        )


class DeviceView(APIView):
    def post(self, request):
        token = (request.data.get("token") or "").strip()
        if not token:
            raise errors.AppError("Qurilma tokeni yuborilmadi.")
        Device.objects.update_or_create(
            token=token, defaults={"user": request.user, "platform": request.data.get("platform", "android")[:16]}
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
    return FileResponse(open(full, "rb"), content_type=content_type)
