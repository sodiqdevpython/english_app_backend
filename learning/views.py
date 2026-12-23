"""learning API: profil, bosh sahifa, faollik, kurslar, darslar, topshiriqlar (docs/API_learning.md)."""
import logging
from datetime import date, timedelta

from django.db.models import Prefetch, Q
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import serializers as drf_serializers
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from learning import errors
from speaking.lang import tr
from learning import serializers as s
from learning.models import Category, Course, DailyActivity, Lesson, LessonProgress, Task, TaskAttempt
from learning.services import attempts as attempt_service
from learning.services import progress, stats
from learning.services.activity import record_activity
from learning.services.profile import change_level, get_profile, is_valid_timezone, local_date

logger = logging.getLogger(__name__)

MAX_EVENT_SECONDS = 600            # bitta hodisa (mijoz odatda har 30–60 s da yuboradi)
DAILY_CLIENT_SECONDS_CAP = 4 * 3600  # mijoz xabar qiladigan vaqt: tur bo'yicha kuniga 4 soat
MAX_EVENT_AGE = timedelta(days=7)
CLIENT_KIND_FIELD = {"lesson_video": "lesson_video_seconds", "shadowing": "shadowing_seconds"}


# ---------------------------------------------------------------- Profil


class MeView(APIView):
    def get(self, request):
        return Response(s.me_data(request.user))

    def patch(self, request):
        serializer = s.MeUpdateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        user = request.user
        profile = get_profile(user)
        if "level" in data:  # birinchi: qulflangan bo'lsa (409) boshqa maydonlar ham o'zgarmaydi
            change_level(profile, data["level"])
        if "first_name" in data:
            user.first_name = data["first_name"][:150]
            user.save(update_fields=["first_name"])
        if "timezone" in data:
            profile.timezone = data["timezone"]
            profile.save(update_fields=["timezone", "updated_at"])
        return Response(s.me_data(user))


class SettingsView(APIView):
    def get(self, request):
        return Response(s.settings_data(get_profile(request.user)))

    def patch(self, request):
        serializer = s.SettingsUpdateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        profile = get_profile(request.user)
        fields = list(serializer.validated_data)
        for key, value in serializer.validated_data.items():
            setattr(profile, key, value)
        if fields:
            profile.save(update_fields=fields + ["updated_at"])
        return Response(s.settings_data(profile))


def unread_notifications(user):
    """Oxirgi 24 soatda tayyor bo'lgan Speaking AI hisobotlari soni."""
    try:
        from speaking.models import Conversation, Report
    except ImportError:  # pragma: no cover
        return 0
    since = timezone.now() - timedelta(hours=24)
    return Report.objects.filter(
        conversation__user=user, conversation__status=Conversation.Status.READY, created_at__gte=since
    ).count()


class UnreadCountView(APIView):
    def get(self, request):
        return Response({"count": unread_notifications(request.user)})


# ---------------------------------------------------------------- Bosh sahifa va faollik


def _vocab_card(user, request):
    default = {"due_count": 0, "new_count": 0, "review_count": 0, "estimated_minutes": 0, "preview_images": []}
    try:
        from vocab.services.home import home_summary

        data = home_summary(user, request=request)
        return {**default, **(data or {})}
    except Exception:  # boshqa modul xatosi bosh sahifani buzmasin
        logger.exception("vocab home_summary xatosi")
        return default


def _speaking_card(user, request):
    try:
        from shadowing.services.home import home_card

        return home_card(user, request=request)
    except Exception:
        logger.exception("shadowing home_card xatosi")
        return None


class HomeView(APIView):
    def get(self, request):
        user = request.user
        tz = request.query_params.get("tz")
        profile = get_profile(user)
        if tz and tz != profile.timezone and is_valid_timezone(tz):
            profile.timezone = tz
            profile.save(update_fields=["timezone", "updated_at"])
        name = s.display_name(user)
        state = progress.continue_lesson(user)
        vocab = _vocab_card(user, request)
        speaking = _speaking_card(user, request)
        return Response({
            "today": local_date(user).isoformat(),
            "timezone": profile.timezone,
            "user": {
                "first_name": name,
                "initial": s.initial_of(name),
                "level": profile.level,
                "unread_notifications": unread_notifications(user),
            },
            "goal": stats.goal(user),
            "streak_days": stats.streak_days(user),
            "continue_lesson": s.continue_data(state, request) if state else None,
            "today_practice": {
                "estimated_minutes": int(vocab.get("estimated_minutes") or 0)
                + int((speaking or {}).get("estimated_minutes") or 0),
                "vocab": vocab,
                "speaking": speaking,
            },
            "week": stats.week(user),
        })


class ActivityWeekView(APIView):
    def get(self, request):
        week_start = None
        raw = request.query_params.get("week_start")
        if raw:
            try:
                week_start = date.fromisoformat(raw)
            except ValueError:
                raise drf_serializers.ValidationError({"week_start": [tr(
                    "Sana YYYY-MM-DD formatida bo'lishi kerak.", "The date must be in YYYY-MM-DD format.")]})
        return Response(stats.week(request.user, week_start))


class ActivityEventsView(APIView):
    def post(self, request):
        serializer = s.ActivityEventsSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = request.user
        now = timezone.now()
        accepted = ignored = 0
        used = {}  # (sana, tur) -> shu so'rovda qo'shilgan soniyalar
        for event in serializer.validated_data["events"]:
            kind = event["type"]
            seconds = min(float(event["seconds"]), MAX_EVENT_SECONDS)
            at = event.get("at") or now
            if at > now + timedelta(minutes=5):
                at = now
            if at < now - MAX_EVENT_AGE or seconds <= 0:
                ignored += 1
                continue
            day = local_date(user, at)
            key = (day, kind)
            if key not in used:
                row = DailyActivity.objects.filter(user=user, date=day).values(CLIENT_KIND_FIELD[kind]).first()
                used[key] = row[CLIENT_KIND_FIELD[kind]] if row else 0.0
            allowed = DAILY_CLIENT_SECONDS_CAP - used[key]
            seconds = min(seconds, allowed)
            if seconds <= 0:
                ignored += 1
                continue
            used[key] += seconds
            record_activity(user, kind, seconds=seconds, at=at)
            accepted += 1
        goal = stats.goal(user)
        return Response({
            "accepted": accepted,
            "ignored": ignored,
            "today_minutes": goal["today_minutes"],
            "goal_percent": goal["percent"],
            "streak_days": stats.streak_days(user),
        })


# ---------------------------------------------------------------- Kurslar


def _cards_queryset():
    return progress.published_courses().prefetch_related(Prefetch("categories", queryset=Category.objects.order_by("order")))


def _cards(user, courses, request):
    courses = list(courses)
    states = progress.course_states(user, courses)
    return [s.course_card(c, states[c.id], request) for c in courses]


class CategoryListView(APIView):
    def get(self, request):
        return Response([s.category_data(c) for c in Category.objects.order_by("order", "id")])


class CatalogView(APIView):
    def get(self, request):
        user = request.user
        courses = list(_cards_queryset().order_by("order", "id"))
        states = progress.course_states(user, courses)
        cards = {c.id: s.course_card(c, states[c.id], request) for c in courses}
        featured = next((c for c in courses if c.is_featured), None)
        highlight = next((c for c in courses if c.is_highlight), None)
        resume = None
        state = progress.continue_lesson(user, fallback_to_featured=False)
        if state is not None:
            lesson = state.current
            resume = {
                "course_id": state.course.id,
                "title": state.course.title,
                "lesson_id": lesson.id,
                "lesson_number": lesson.number,
                "lesson_title": lesson.title,
                "thumbnail_url": s.lesson_thumbnail_url(lesson, request),
                "completed": state.completed,
                "total": state.total,
                "percent": state.percent,
            }
        return Response({
            "resume": resume,
            "featured": cards[featured.id] if featured else None,
            "highlight": cards[highlight.id] if highlight else None,
            "all": [cards[c.id] for c in courses],
        })


class CourseListView(APIView):
    def get(self, request):
        qs = _cards_queryset()
        category = (request.query_params.get("category") or "").strip()
        if category:
            if category.isdigit():
                qs = qs.filter(categories__id=int(category))
            else:
                qs = qs.filter(categories__slug=category)
        query = (request.query_params.get("q") or "").strip()
        if query:
            qs = qs.filter(Q(title__icontains=query) | Q(categories__name__icontains=query))
        ids = list(qs.values_list("id", flat=True).distinct())
        courses = _cards_queryset().filter(id__in=ids).order_by("order", "id")
        items = _cards(request.user, courses, request)
        return Response({"total": len(items), "items": items})


def _get_course(pk):
    return get_object_or_404(_cards_queryset(), pk=pk)


class CourseDetailView(APIView):
    def get(self, request, pk):
        course = _get_course(pk)
        state = progress.course_state(request.user, course)
        return Response(s.course_detail(course, state, request))


class EnrollView(APIView):
    def post(self, request, pk):
        course = _get_course(pk)
        enrollment, created = progress.touch_enrollment(request.user, course)
        state = progress.sync_enrollment(request.user, course)
        return Response(
            {"enrollment": {"course_id": course.id, **s.course_user_data(state),
                            "started_at": enrollment.started_at, "last_opened_at": enrollment.last_opened_at}},
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK,
        )


# ---------------------------------------------------------------- Darslar


def _unlocked_lesson(user, pk):
    lesson = get_object_or_404(Lesson.objects.select_related("course").filter(course__is_published=True), pk=pk)
    state = progress.course_state(user, lesson.course)
    if not state.is_unlocked(lesson):
        raise errors.LessonLocked()
    return lesson, state


def _next_lesson_data(lesson, state, request):
    data = s.lesson_brief(lesson, request, state)
    return data


class LessonDetailView(APIView):
    def get(self, request, pk):
        user = request.user
        lesson, state = _unlocked_lesson(user, pk)
        progress.touch_enrollment(user, lesson.course)
        now = timezone.now()
        lp, created = LessonProgress.objects.get_or_create(user=user, lesson=lesson, defaults={"last_opened_at": now})
        if not created:
            lp.last_opened_at = now
            lp.save(update_fields=["last_opened_at"])
        tasks = progress.lesson_tasks(lesson)
        statuses = progress.task_statuses(user, lesson, tasks)
        required = [t for t in tasks if t.required]
        next_lesson = state.next_after(lesson)
        done = state.lesson_status(lesson) == "done"
        return Response({
            "id": lesson.id,
            "course": {"id": lesson.course_id, "title": lesson.course.title, "lessons_count": state.total},
            "number": lesson.number,
            "title": lesson.title,
            "description_uz": lesson.description_uz,
            "duration_minutes": lesson.duration_minutes,
            "video": s.video_data(lesson, request),
            "notes": lesson.notes or {"rules": [], "examples": []},
            "tasks": [s.task_brief(t, statuses[t.id]) for t in tasks],
            "tasks_done": sum(1 for t in required if statuses[t.id] == "passed"),
            "tasks_total": len(required),
            "status": state.lesson_status(lesson),
            "next_lesson_unlocked": bool(done and next_lesson),
            "next_lesson": _next_lesson_data(next_lesson, state, request) if next_lesson else None,
            "user": {"video_watched_sec": lp.video_watched_sec, "completed_at": lp.completed_at},
        })


class LessonProgressView(APIView):
    def patch(self, request, pk):
        user = request.user
        lesson, _ = _unlocked_lesson(user, pk)
        serializer = s.LessonProgressSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        lp, _ = LessonProgress.objects.get_or_create(user=user, lesson=lesson)
        if "video_watched_sec" in data:
            value = data["video_watched_sec"]
            if lesson.video_duration_sec:
                value = min(value, lesson.video_duration_sec)
            if value > lp.video_watched_sec:
                lp.video_watched_sec = value
                lp.save(update_fields=["video_watched_sec"])
        completed = lp.status == LessonProgress.Status.DONE
        if data.get("completed") and not completed:
            if lesson.tasks.filter(required=True).exists():
                raise errors.TasksRequired()
            progress.mark_lesson_done(user, lesson)
            completed = True
        return Response({"ok": True, "video_watched_sec": lp.video_watched_sec, "completed": completed})


class LessonResultView(APIView):
    def get(self, request, pk):
        user = request.user
        lesson, _ = _unlocked_lesson(user, pk)
        return Response(attempt_service.lesson_result(
            user, lesson, request, serialize_next=lambda nxt, st: _next_lesson_data(nxt, st, request)))


# ---------------------------------------------------------------- Topshiriqlar va urinishlar


def _unlocked_task(user, pk):
    task = get_object_or_404(Task.objects.select_related("lesson__course").filter(lesson__course__is_published=True), pk=pk)
    _unlocked_lesson(user, task.lesson_id)
    return task


class TaskDetailView(APIView):
    def get(self, request, pk):
        task = _unlocked_task(request.user, pk)
        statuses = progress.task_statuses(request.user, task.lesson, [task])
        return Response(s.task_detail(task, statuses[task.id]))


class TaskAttemptCreateView(APIView):
    def post(self, request, pk):
        task = _unlocked_task(request.user, pk)
        progress.touch_enrollment(request.user, task.lesson.course)
        attempt = TaskAttempt.objects.create(user=request.user, task=task, total=task.questions.count())
        return Response(
            {"attempt_id": attempt.id, "task_id": task.id, "started_at": attempt.started_at,
             "question_count": attempt.total},
            status=status.HTTP_201_CREATED,
        )


def _attempt(user, pk):
    return get_object_or_404(TaskAttempt.objects.select_related("task__lesson__course"), pk=pk, user=user)


class AttemptAnswerView(APIView):
    def post(self, request, pk):
        attempt = _attempt(request.user, pk)
        serializer = s.AnswerSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        return Response(attempt_service.answer(
            attempt, data["question_id"], answer_text=data.get("answer"), option_index=data.get("option_index"),
            hint_used=data.get("hint_used", False)))


class AttemptRevealView(APIView):
    def post(self, request, pk):
        attempt = _attempt(request.user, pk)
        serializer = s.RevealSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(attempt_service.reveal(attempt, serializer.validated_data["question_id"]))


class AttemptCompleteView(APIView):
    def post(self, request, pk):
        attempt = _attempt(request.user, pk)
        return Response(attempt_service.complete(attempt))

