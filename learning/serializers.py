"""Kirish validatsiyasi (DRF serializers) va javob JSON'larini quruvchi funksiyalar."""
from django.utils import timezone
from rest_framework import serializers

from accounts.models import TelegramAccount
from learning import validators
from speaking.lang import tr
from learning.models import CEFR, INTERESTS, PLAYBACK_SPEEDS, VOCAB_NEW_PER_DAY, Task
from learning.services.profile import get_profile, is_valid_timezone, level_locked_until


def abs_url(request, field):
    if not field:
        return None
    try:
        url = field.url
    except ValueError:
        return None
    return request.build_absolute_uri(url) if request is not None else url


def initial_of(name):
    name = (name or "").strip()
    return name[:1].upper() if name else ""


def display_name(user):
    return (user.first_name or "").strip() or user.username


# ---------------------------------------------------------------- Profil


def settings_data(profile):
    return {
        "daily_goal_minutes": profile.daily_goal_minutes,
        "interests": list(profile.interests or []),
        "playback_speed_default": float(profile.playback_speed_default),
        "subtitles_default": profile.subtitles_default,
        "vocab_new_per_day": profile.vocab_new_per_day,
        "vocab_reminder_enabled": profile.vocab_reminder_enabled,
        "vocab_reminder_time": profile.vocab_reminder_time.strftime("%H:%M"),
    }


def me_data(user):
    profile = get_profile(user)
    name = display_name(user)
    locked_until = level_locked_until(profile)
    return {
        "id": user.id,
        "username": user.username,
        "first_name": name,
        "initial": initial_of(name),
        "avatar_url": None,
        "level": profile.level,
        "level_locked_until": timezone.localtime(locked_until).isoformat() if locked_until else None,
        "timezone": profile.timezone,
        "telegram_linked": TelegramAccount.objects.filter(user=user).exists(),
        "settings": settings_data(profile),
    }


class MeUpdateSerializer(serializers.Serializer):
    first_name = serializers.CharField(max_length=150, required=False, allow_blank=False, trim_whitespace=True)
    level = serializers.ChoiceField(choices=CEFR.values, required=False)
    timezone = serializers.CharField(max_length=64, required=False)

    def validate_timezone(self, value):
        if not is_valid_timezone(value):
            raise serializers.ValidationError(tr(
                "Noma'lum vaqt mintaqasi (IANA nomi kerak, masalan Asia/Tashkent).",
                "Unknown time zone (an IANA name is needed, for example Asia/Tashkent)."))
        return value


class SettingsUpdateSerializer(serializers.Serializer):
    daily_goal_minutes = serializers.IntegerField(min_value=5, max_value=120, required=False)
    interests = serializers.ListField(child=serializers.ChoiceField(choices=INTERESTS), required=False,
                                      allow_empty=True, max_length=len(INTERESTS))
    playback_speed_default = serializers.FloatField(required=False)
    subtitles_default = serializers.BooleanField(required=False)
    vocab_new_per_day = serializers.IntegerField(required=False)
    vocab_reminder_enabled = serializers.BooleanField(required=False)
    vocab_reminder_time = serializers.TimeField(required=False, input_formats=["%H:%M", "%H:%M:%S"])

    def validate_interests(self, value):
        seen = []
        for item in value:
            if item not in seen:
                seen.append(item)
        return seen

    def validate_playback_speed_default(self, value):
        if value not in PLAYBACK_SPEEDS:
            raise serializers.ValidationError(tr("Faqat 0.75 yoki 1 bo'lishi mumkin.", "Only 0.75 or 1 is allowed."))
        return value

    def validate_vocab_new_per_day(self, value):
        if value not in VOCAB_NEW_PER_DAY:
            raise serializers.ValidationError(tr("Faqat 5, 10 yoki 15 bo'lishi mumkin.", "Only 5, 10 or 15 is allowed."))
        return value

    def validate_vocab_reminder_time(self, value):
        return value.replace(second=0, microsecond=0)


class ActivityEventSerializer(serializers.Serializer):
    type = serializers.ChoiceField(choices=["lesson_video", "shadowing"])
    ref_id = serializers.IntegerField(required=False, allow_null=True)
    seconds = serializers.FloatField(min_value=0)
    at = serializers.DateTimeField(required=False, allow_null=True)


class ActivityEventsSerializer(serializers.Serializer):
    events = ActivityEventSerializer(many=True, allow_empty=False, max_length=50)


# ---------------------------------------------------------------- Kurslar


def category_data(category):
    return {"id": category.id, "name": category.name, "slug": category.slug}


def course_user_data(state):
    return {
        "status": state.status,
        "completed": state.completed,
        "total": state.total,
        "percent": state.percent,
        "current_lesson_id": state.current.id if state.current else None,
    }


def course_card(course, state, request):
    return {
        "id": course.id,
        "slug": course.slug,
        "title": course.title,
        "level_label": course.level_label,
        "cefr": course.cefr,
        "lessons_count": course.lessons_count,
        "estimated_hours": course.estimated_hours,
        "cover_url": abs_url(request, course.cover),
        "tagline_uz": course.tagline_uz or None,
        "badge_uz": course.badge_uz or None,
        "is_featured": course.is_featured,
        "is_highlight": course.is_highlight,
        "categories": [category_data(c) for c in course.categories.all()],
        "user": course_user_data(state),
    }


def lesson_thumbnail_url(lesson, request):
    return abs_url(request, lesson.thumbnail) or abs_url(request, lesson.course.cover)


def tasks_count(lesson):
    count = getattr(lesson, "_tasks_count", None)
    return count if count is not None else lesson.tasks.count()


def lesson_brief(lesson, request, state=None):
    data = {
        "id": lesson.id,
        "number": lesson.number,
        "title": lesson.title,
        "duration_minutes": lesson.duration_minutes,
        "tasks_count": tasks_count(lesson),
        "thumbnail_url": lesson_thumbnail_url(lesson, request),
    }
    if state is not None:
        data["status"] = state.lesson_status(lesson)
        data["unlocked"] = state.is_unlocked(lesson)
    return data


def course_detail(course, state, request):
    return {
        "id": course.id,
        "slug": course.slug,
        "title": course.title,
        "level_label": course.level_label,
        "cefr": course.cefr,
        "lessons_count": state.total,
        "estimated_hours": course.estimated_hours,
        "description_uz": course.description_uz,
        "tagline_uz": course.tagline_uz or None,
        "badge_uz": course.badge_uz or None,
        "cover_url": abs_url(request, course.cover),
        "categories": [category_data(c) for c in course.categories.all()],
        "user": course_user_data(state),
        "lessons": [
            {
                "id": lesson.id,
                "number": lesson.number,
                "title": lesson.title,
                "duration_minutes": lesson.duration_minutes,
                "tasks_count": tasks_count(lesson),
                "has_video": bool(lesson.youtube_id),
                "status": state.lesson_status(lesson),
            }
            for lesson in state.lessons
        ],
    }


def continue_data(state, request):
    lesson = state.current
    course = state.course
    return {
        "course": {"id": course.id, "title": course.title},
        "lesson": {
            "id": lesson.id,
            "number": lesson.number,
            "title": lesson.title,
            "duration_minutes": lesson.duration_minutes,
            "tasks_count": tasks_count(lesson),
            "thumbnail_url": lesson_thumbnail_url(lesson, request),
        },
        "progress": {"completed": state.completed, "total": state.total, "percent": state.percent},
        "is_started": state.enrollment is not None,
    }


# ---------------------------------------------------------------- Dars va topshiriqlar


def video_data(lesson, request):
    return {
        "provider": "youtube",
        "video_id": lesson.youtube_id or None,
        "duration_sec": lesson.video_duration_sec or None,
        "thumbnail_url": lesson_thumbnail_url(lesson, request),
    }


def task_brief(task, status):
    return {
        "id": task.id,
        "order": task.order,
        "type": task.type,
        "title": task.title,
        "subtitle_uz": task.subtitle_uz,
        "question_count": getattr(task, "_question_count", None) if getattr(task, "_question_count", None) is not None else task.questions.count(),
        "required": task.required,
        "status": status,
    }


def public_question(question, number):
    c = question.content
    if validators.detect_kind(c) == validators.FILL_GAP:
        return {
            "id": question.id,
            "number": number,
            "kind": validators.FILL_GAP,
            "topic_tag": c.get("topic_tag", ""),
            "before": c["before"],
            "after": c["after"],
            "hint_uz": c["hint_uz"],
        }
    return {
        "id": question.id,
        "number": number,
        "kind": validators.MULTIPLE_CHOICE,
        "topic_tag": c.get("topic_tag", ""),
        "prompt": c["prompt"],
        "options": c["options"],
    }


def task_detail(task, status):
    questions = list(task.questions.order_by("order", "id"))
    data = task_brief(task, status)
    data.update({
        "lesson_id": task.lesson_id,
        "question_count": len(questions),
        "pass_percent": task.pass_percent,
        "allows_reveal": task.type == Task.Type.FILL_GAPS,
        "questions": [public_question(q, i) for i, q in enumerate(questions, start=1)],
    })
    return data


class AnswerSerializer(serializers.Serializer):
    question_id = serializers.IntegerField()
    answer = serializers.CharField(required=False, allow_blank=True, max_length=200, trim_whitespace=False)
    option_index = serializers.IntegerField(required=False, allow_null=True)
    hint_used = serializers.BooleanField(required=False, default=False)


class RevealSerializer(serializers.Serializer):
    question_id = serializers.IntegerField()


class LessonProgressSerializer(serializers.Serializer):
    video_watched_sec = serializers.IntegerField(min_value=0, required=False)
    completed = serializers.BooleanField(required=False)
