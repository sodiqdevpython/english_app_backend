import logging
import os
import tempfile

from django.conf import settings
from django.core.cache import cache
from django.db import IntegrityError, transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle
from rest_framework.views import APIView

from speaking.lang import tr

from speaking import errors as speaking_errors
from speaking.services.stt import router as stt_router

from . import errors
from .models import ReviewSession, ReviewStep, Sense, Story, UserWord, VocabSettings
from .services import dictionary, home, memory, present, sessions
from .services import story as story_service
from .services.content import sense_needs_content

logger = logging.getLogger(__name__)

MAX_SPEECH_SECONDS = 15
MAX_SPEECH_BYTES = 5 * 1024 * 1024
CONTEXT_REF_TYPES = {"lesson", "shadowing_segment", "user_paste", "story"}


class DisambiguateThrottle(UserRateThrottle):
    rate = "30/min"


class SpeechThrottle(UserRateThrottle):
    rate = "40/min"


def _enqueue_once(key, func, *args):
    if cache.add(key, 1, timeout=600):
        transaction.on_commit(lambda: func.delay(*args))


def _ensure_content_async(sense, user):
    from .tasks import ensure_sense_content

    if sense_needs_content(sense):
        _enqueue_once(f"vocab:enqueue:content:{sense.pk}", ensure_sense_content, sense.pk, user.pk)


def _sense_qs():
    return Sense.objects.select_related("entry", "thumbnail").prefetch_related("scenarios__illustration")


def _visible_sense(user, sense_id):
    entries = dictionary.visible_entries(user)
    return get_object_or_404(_sense_qs(), pk=sense_id, entry__in=entries)


def _detail_response(request, sense, uw):
    interest = request.query_params.get("interest")
    data = present.word_detail(sense, uw, request.user, request, interest=interest)
    if data["personal"]["status"] == "generating":
        from .tasks import generate_personal_scenario

        _enqueue_once(f"vocab:enqueue:personal:{sense.pk}:{data['personal']['interest']}",
                      generate_personal_scenario, sense.pk, data["personal"]["interest"], request.user.pk)
    _ensure_content_async(sense, request.user)
    return Response(data)


# --- lug'at -------------------------------------------------------------------------------------------------

class DictionarySearchView(APIView):
    def get(self, request):
        return Response(dictionary.search(request.user, request.query_params.get("q", ""), request))


class DictionaryWordsView(APIView):
    """Lug'at ro'yxati: ?band=500,1000&level=A1&pos=noun&saved=false&q=&ordering=frequency|alphabet&page=&page_size="""

    def get(self, request):
        return Response(dictionary.browse(request.user, request.query_params, request))


class DictionaryBandsView(APIView):
    def get(self, request):
        return Response(dictionary.bands(request.user))


class RecentSearchesView(APIView):
    def get(self, request):
        try:
            limit = min(max(int(request.query_params.get("limit", 4)), 1), 20)
        except ValueError:
            limit = 4
        return Response(dictionary.recent(request.user, limit))


class DisambiguateView(APIView):
    throttle_classes = [DisambiguateThrottle]

    def post(self, request):
        data = dictionary.disambiguate(request.user, str(request.data.get("sentence", "")),
                                       str(request.data.get("token", "")))
        return Response(data)


class GenerateView(APIView):
    def post(self, request):
        job = dictionary.start_generation(request.user, str(request.data.get("query", "")),
                                          str(request.data.get("context_sentence", "") or ""))
        job.refresh_from_db()
        return Response({"job_id": job.id, "status": job.status}, status=status.HTTP_202_ACCEPTED)


class GenerateJobView(APIView):
    def get(self, request, job_id):
        from .models import GenerationJob

        job = get_object_or_404(GenerationJob, pk=job_id, user=request.user)
        return Response(dictionary.job_json(job, request.user, request))


# --- mening lug'atim -----------------------------------------------------------------------------------------

class MyWordsView(APIView):
    def get(self, request):
        user = request.user
        cfg = VocabSettings.load()
        base = UserWord.objects.filter(user=user)
        saved = base.count()
        mastered = base.filter(memory.q_mastered(cfg)).count()
        counts = {"saved": saved, "mastered": mastered, "learning": saved - mastered,
                  "due": base.filter(memory.q_due(user)).count(),
                  "mastered_ratio": round(mastered / saved, 3) if saved else 0.0}
        qs = base
        state = request.query_params.get("state")
        if state == "mastered":
            qs = qs.filter(memory.q_mastered(cfg))
        elif state == "learning":
            qs = qs.exclude(memory.q_mastered(cfg))
        elif state == "due":
            qs = qs.filter(memory.q_due(user))
        q = (request.query_params.get("q") or "").strip()
        if q:
            qs = qs.filter(Q(sense__word_display__icontains=q) | Q(sense__meaning_uz_short__icontains=q)
                           | Q(sense__meaning_uz_full__icontains=q))
        cursor = request.query_params.get("cursor")
        if cursor:
            if not cursor.isdigit():
                raise ValidationError({"cursor": [tr("Noto‘g‘ri cursor.", "Invalid cursor.")]})
            qs = qs.filter(id__lt=int(cursor))
        try:
            limit = min(max(int(request.query_params.get("limit", 20)), 1), 100)
        except ValueError:
            limit = 20
        page = list(qs.select_related("sense__entry", "sense__thumbnail")
                    .prefetch_related("sense__scenarios__illustration").order_by("-id")[:limit + 1])
        has_more = len(page) > limit
        page = page[:limit]
        remaining = qs.filter(id__lt=page[-1].id).count() if page and has_more else 0
        return Response({
            "counts": counts,
            "items": [present.word_row(uw, user, request, cfg) for uw in page],
            "next_cursor": str(page[-1].id) if has_more else None,
            "remaining": remaining,
        })

    def post(self, request):
        user = request.user
        try:
            sense_id = int(request.data.get("sense_id"))
        except (TypeError, ValueError):
            raise ValidationError({"sense_id": [tr("Ma’no tanlanmagan.", "No meaning was chosen.")]})
        sense = _visible_sense(user, sense_id)
        source = request.data.get("source") or UserWord.WordSource.DICTIONARY
        if source not in UserWord.WordSource.values:
            raise ValidationError({"source": [tr("Noma’lum manba.", "Unknown source.")]})
        ref = request.data.get("context_ref")
        if ref is not None and (not isinstance(ref, dict) or ref.get("type") not in CONTEXT_REF_TYPES):
            raise ValidationError({"context_ref": ["type: " + " | ".join(sorted(CONTEXT_REF_TYPES))]})
        if ref is not None:
            ref = {k: ref[k] for k in ("type", "id", "segment_index", "title") if k in ref}
        context = str(request.data.get("context_sentence") or "")[:500]
        created = False
        uw = UserWord.objects.filter(user=user, sense=sense).first()
        if uw is None:
            try:
                with transaction.atomic():
                    uw = UserWord.objects.create(user=user, sense=sense, source=source, context_sentence=context,
                                                 context_ref=ref)
                    memory.ensure_tracks(uw)
                    created = True
            except IntegrityError:
                uw = UserWord.objects.get(user=user, sense=sense)
        _ensure_content_async(sense, user)
        uw = UserWord.objects.select_related("sense__entry", "sense__thumbnail").get(pk=uw.pk)
        return Response({"user_word": present.word_row(uw, user, request), "created": created},
                        status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)


class MyWordsSummaryView(APIView):
    def get(self, request):
        return Response(home.words_summary(request.user, request))


class MyWordDetailView(APIView):
    def get(self, request, pk):
        uw = get_object_or_404(UserWord.objects.select_related("sense"), pk=pk, user=request.user)
        sense = _sense_qs().get(pk=uw.sense_id)
        return _detail_response(request, sense, uw)

    def delete(self, request, pk):
        uw = get_object_or_404(UserWord, pk=pk, user=request.user)
        uw.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class SenseDetailView(APIView):
    def get(self, request, pk):
        sense = _visible_sense(request.user, pk)
        uw = UserWord.objects.filter(user=request.user, sense=sense).first()
        return _detail_response(request, sense, uw)


# --- takrorlash mashqlari -----------------------------------------------------------------------------------

class SessionCreateView(APIView):
    def post(self, request):
        mode = request.data.get("mode")
        if mode not in ReviewSession.Mode.values:
            raise ValidationError({"mode": ["daily | hard_words | single_word"]})
        uw_id = request.data.get("user_word_id")
        if mode == ReviewSession.Mode.SINGLE:
            try:
                uw_id = int(uw_id)
            except (TypeError, ValueError):
                raise ValidationError({"user_word_id": [tr("single_word uchun majburiy.",
                                                           "Required for single_word.")]})
        session, created = sessions.create_session(request.user, mode, uw_id)
        session = ReviewSession.objects.get(pk=session.pk)
        return Response(sessions.session_json(session, request),
                        status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)


class SessionDetailView(APIView):
    def get(self, request, pk):
        session = get_object_or_404(ReviewSession, pk=pk, user=request.user)
        return Response(sessions.session_json(session, request))


class StepResultView(APIView):
    def post(self, request, pk, step_id):
        session = get_object_or_404(ReviewSession, pk=pk, user=request.user)
        step = get_object_or_404(ReviewStep.objects.select_related("user_word__sense"), pk=step_id, session=session)
        data = sessions.submit_result(session, step, request.data)
        if data.get("requeued_step_id"):
            new_step = ReviewStep.objects.select_related("session", "user_word").get(pk=data["requeued_step_id"])
            data["requeued_step"] = sessions.step_json(new_step, request)
        else:
            data["requeued_step"] = None
        return Response(data)


class StepCheckView(APIView):
    throttle_classes = [SpeechThrottle]

    def post(self, request, step_id):
        step = get_object_or_404(ReviewStep.objects.select_related("session"), pk=step_id,
                                 session__user=request.user)
        text = str(request.data.get("text") or "")[:200]
        if not text.strip():
            raise ValidationError({"text": [tr("Javob bo‘sh.", "The answer is empty.")]})
        return Response(sessions.check_answer(step, text))


class SessionCompleteView(APIView):
    def post(self, request, pk):
        session = get_object_or_404(ReviewSession, pk=pk, user=request.user)
        return Response(sessions.complete(session, request))


class StoryDetailView(APIView):
    def get(self, request, pk):
        story = get_object_or_404(Story.objects.select_related("session"), pk=pk, session__user=request.user)
        return Response(story_service.story_json(story, request))


# --- nutqni matnga aylantirish ----------------------------------------------------------------------------

class SpeechTranscribeView(APIView):
    parser_classes = [MultiPartParser, FormParser]
    throttle_classes = [SpeechThrottle]

    def post(self, request):
        from speaking.views import audio_duration

        upload = request.FILES.get("audio")
        if upload is None or upload.size == 0:
            raise speaking_errors.AudioTooShort()
        if upload.size > MAX_SPEECH_BYTES:
            raise speaking_errors.AudioTooLong(MAX_SPEECH_SECONDS)
        ext = os.path.splitext(upload.name or "")[1].lower()[:6] or ".m4a"
        tmp_dir = os.path.join(settings.MEDIA_ROOT, "tmp")
        os.makedirs(tmp_dir, exist_ok=True)
        fd, tmp_path = tempfile.mkstemp(suffix=ext, dir=tmp_dir)
        try:
            with os.fdopen(fd, "wb") as fh:
                for chunk in upload.chunks():
                    fh.write(chunk)
            duration = audio_duration(tmp_path)
            if duration is not None and duration > MAX_SPEECH_SECONDS + 1:
                raise speaking_errors.AudioTooLong(MAX_SPEECH_SECONDS)
            if duration is not None and duration < 0.3:
                raise speaking_errors.AudioTooShort()
            result = stt_router.transcribe(tmp_path, "chat", user=request.user)
        finally:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass
        text = (result.text or "").strip()
        if not text:
            raise errors.NoSpeech()
        return Response({"text": text, "duration": round(float(result.duration or duration or 0), 2)})
