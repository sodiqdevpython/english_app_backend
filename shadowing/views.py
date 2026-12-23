import logging

from django.db import transaction
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView

from speaking.lang import tr

from . import errors
from .models import LEVEL_ORDER, ProgressStatus, ShadowingSession, ShadowingVideo
from .serializers import CompleteSerializer, EventsSerializer, ProgressSerializer, SessionCreateSerializer
from .services import catalog

logger = logging.getLogger(__name__)

SESSION_MAX_SECONDS = 60 * 60  # bitta mashg'ulot faollikka ko'pi bilan 60 daqiqa yoziladi
MOST_REPLAYED_LIMIT = 3


def _published_video(pk):
    return get_object_or_404(catalog.published_videos(), pk=pk)


def _parse_level(raw):
    if not raw:
        return None
    for level in LEVEL_ORDER:
        if raw.strip().lower() == level.lower():
            return level
    raise errors.InvalidLevel()


class VideoListView(APIView):
    """GET /shadowing/videos?level= — Speaking ekrani: resume + portrait + landscape + daraja chiplari."""

    def get(self, request):
        level = _parse_level(request.query_params.get("level"))
        videos = list(catalog.published_videos())
        progress = catalog.progress_map(request.user, videos)

        resume = None
        picked = catalog.resume_or_featured(request.user)
        if picked is not None:
            video, prog, kind = picked
            resume = {**catalog.video_card(video, prog, request), "resume_kind": kind}

        filtered = [v for v in videos if level is None or v.level == level]
        cards = [catalog.video_card(v, progress.get(v.id), request) for v in filtered]
        return Response({
            "resume": resume,
            "portrait": [c for c in cards if c["orientation"] == "portrait"],
            "landscape": [c for c in cards if c["orientation"] == "landscape"],
            "levels": [{"level": lv.value, "count": sum(1 for v in videos if v.level == lv)} for lv in LEVEL_ORDER],
        })


class VideoDetailView(APIView):
    """GET /shadowing/videos/{id} — pleer: manba, segmentlar va foydalanuvchi pozitsiyasi."""

    def get(self, request, pk):
        video = _published_video(pk)
        progress = catalog.progress_map(request.user, [video]).get(video.id)
        segments = list(video.segments.order_by("index").values("index", "text", "start_ms", "end_ms"))
        card = catalog.video_card(video, progress, request)
        first = segments[0]["start_ms"] if segments else 0
        last = segments[-1]["end_ms"] if segments else 0
        return Response({
            **{k: card[k] for k in ("id", "title", "category", "level", "duration_sec", "orientation", "cover_url",
                                    "segments_count", "estimated_minutes")},
            "source": {
                "provider": "youtube",
                "video_id": video.youtube_id,
                "start_ms": video.clip_start_ms if video.clip_start_ms is not None else first,
                "end_ms": video.clip_end_ms if video.clip_end_ms is not None else last,
                "video_duration_sec": video.duration_sec,
            },
            "segments": segments,
            "user": card["user"],
        })


class VideoProgressView(APIView):
    """PUT /shadowing/videos/{id}/progress — orqaga chiqishda va segment yakunida yuboriladi."""

    def put(self, request, pk):
        video = _published_video(pk)
        data = ProgressSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        total = catalog.segments_count(video)
        with transaction.atomic():
            progress = catalog.get_or_create_progress(request.user, video, lock=True)
            catalog.apply_progress(progress, current=data.validated_data["current_segment_index"],
                                   completed=data.validated_data["completed_segments"], total=total)
            progress.save()
        return Response({"ok": True, "user": catalog.user_block(progress, total)})


class SessionCreateView(APIView):
    """POST /shadowing/sessions {video_id} — mashg'ulot boshlanishi."""

    def post(self, request):
        data = SessionCreateSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        video = _published_video(data.validated_data["video_id"])
        total = catalog.segments_count(video)
        with transaction.atomic():
            progress = catalog.get_or_create_progress(request.user, video, lock=True)
            if catalog.user_block(progress, total)["status"] == ProgressStatus.COMPLETED:
                # tugatilgan videoni qayta mashq qilish — yangi aylanish 1-segmentdan
                progress.current_segment_index = 1
                progress.completed_segments = 0
            progress.status = ProgressStatus.IN_PROGRESS
            progress.last_session_at = timezone.now()
            progress.save()
            session = ShadowingSession.objects.create(user=request.user, video=video)
        return Response(
            {"session_id": session.id, "video_id": video.id, "user": catalog.user_block(progress, total)},
            status=status.HTTP_201_CREATED,
        )


def _user_session(request, pk, *, lock=False):
    qs = ShadowingSession.objects.select_related("video")
    if lock:
        qs = qs.select_for_update()
    return get_object_or_404(qs, pk=pk, user=request.user)


def _stats(session, index):
    return session.segments.setdefault(str(index), {"listened": 0, "replay": 0, "repeated": False, "recorded": False})


class SessionEventsView(APIView):
    """POST /shadowing/sessions/{id}/events — tinglash / takrorlash / qayta tinglash / yozib olish hodisalari."""

    def post(self, request, pk):
        data = EventsSerializer(data=request.data)
        data.is_valid(raise_exception=True)
        with transaction.atomic():
            session = _user_session(request, pk, lock=True)
            if session.finished_at:
                raise errors.SessionFinished()
            video = session.video
            total = catalog.segments_count(video)
            events = sorted(data.validated_data["events"], key=lambda e: e.get("at") or timezone.now())
            bad = [e["segment_index"] for e in events if e["segment_index"] > total]
            if bad:
                raise ValidationError({"events": [tr(f"segment_index 1..{total} oralig'ida bo'lishi kerak.",
                                                     f"segment_index must be within 1..{total}.")]})

            progress = catalog.get_or_create_progress(request.user, video, lock=True)
            completed = progress.completed_segments
            current = None
            for event in events:
                idx = event["segment_index"]
                stats = _stats(session, idx)
                kind = event["type"]
                if kind == "segment_listened":
                    stats["listened"] += 1
                elif kind == "replay":
                    stats["replay"] += 1
                elif kind == "segment_repeated":
                    stats["repeated"] = True
                    completed = max(completed, idx)
                elif kind == "recorded":
                    stats["recorded"] = True
                current = idx
            if "speed" in data.validated_data:
                session.speed = data.validated_data["speed"]
            session.save(update_fields=["segments", "speed"])
            catalog.apply_progress(progress, current=current, completed=completed, total=total)
            progress.save()
        block = catalog.user_block(progress, total)
        return Response({
            "completed_segments": block["completed_segments"],
            "current_segment_index": block["current_segment_index"],
            "segments_total": total,
        })


class SessionCompleteView(APIView):
    """POST /shadowing/sessions/{id}/complete — ShadowDone ekrani ma'lumotlari. Takroriy chaqiruv xavfsiz."""

    def post(self, request, pk):
        data = CompleteSerializer(data=request.data or {})
        data.is_valid(raise_exception=True)
        record_seconds = None
        with transaction.atomic():
            session = _user_session(request, pk, lock=True)
            video = session.video
            if not session.finished_at:
                now = timezone.now()
                elapsed = max(int((now - session.started_at).total_seconds()), 0)
                seconds = data.validated_data.get("seconds")
                seconds = min(seconds, elapsed + 60) if seconds is not None else elapsed
                session.seconds = min(seconds, SESSION_MAX_SECONDS)
                session.finished_at = now
                session.summary = self._summary(session, video)
                session.save(update_fields=["seconds", "finished_at", "summary"])
                record_seconds = session.seconds

                progress = catalog.get_or_create_progress(request.user, video, lock=True)
                progress.last_session_at = now
                progress.save(update_fields=["last_session_at", "updated_at"])

        if record_seconds is not None:
            self._record_activity(request.user, record_seconds)

        rec_video, rec_progress = catalog.recommendation(request.user, video)
        return Response({
            "session_id": session.id,
            **session.summary,
            "video": {
                "id": video.id,
                "title": video.title,
                "level": video.level,
                "category": video.category,
                "orientation": video.orientation,
                "cover_url": catalog.cover_url(video, request),
            },
            "recommendation": catalog.video_card(rec_video, rec_progress, request) if rec_video else None,
        })

    @staticmethod
    def _summary(session, video):
        total = catalog.segments_count(video)
        progress = catalog.progress_map(session.user, [video]).get(video.id)
        completed = catalog.user_block(progress, total)["completed_segments"]
        stats = session.segments or {}
        replayed = [(int(k), v.get("replay", 0)) for k, v in stats.items() if v.get("replay", 0) > 0]
        replayed.sort(key=lambda item: (-item[1], item[0]))
        top = dict(replayed[:MOST_REPLAYED_LIMIT])
        texts = {s.index: s for s in video.segments.filter(index__in=top.keys())}
        seconds = session.seconds
        return {
            "segments_completed": completed,
            "segments_total": total,
            "segments_practiced": sum(1 for v in stats.values() if v.get("repeated")),
            "minutes": max(1, round(seconds / 60)) if seconds else 0,
            "seconds": seconds,
            "speed": session.speed,
            "replayed_count": len(replayed),
            "recorded_count": sum(1 for v in stats.values() if v.get("recorded")),
            "most_replayed": [
                {"index": idx, "text": texts[idx].text, "start_ms": texts[idx].start_ms,
                 "end_ms": texts[idx].end_ms, "replay_count": count}
                for idx, count in top.items() if idx in texts
            ],
        }

    @staticmethod
    def _record_activity(user, seconds):
        try:
            from learning.services.activity import record_activity

            record_activity(user, "shadowing", seconds=seconds, count=1)
        except Exception:
            # faollik hisobi ShadowDone ekranini buzmasligi kerak
            logger.exception("Shadowing faolligini yozib bo'lmadi")
