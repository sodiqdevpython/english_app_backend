"""Faollik lentasi: barcha modullardagi voqealar bitta vaqt o'qida (yangidan eskiga)."""
from dataclasses import dataclass
from typing import Callable

from django.contrib.auth import get_user_model

from learning.models import Enrollment, LessonProgress, TaskAttempt
from shadowing.models import ShadowingSession
from speaking.models import Conversation
from vocab.models import GenerationJob, RecentSearch, ReviewSession, UserWord

User = get_user_model()


@dataclass
class Source:
    label: str
    model: type
    time_field: str
    user_field: str
    select: list
    render: Callable  # obj -> (sarlavha, tafsilot)


def _minutes(seconds):
    seconds = int(seconds or 0)
    return f"{seconds // 60} daq {seconds % 60} s" if seconds >= 60 else f"{seconds} s"


def _conversation(c):
    band = c.report.overall_band if hasattr(c, "report") else None
    parts = [c.get_status_display(), _minutes(c.total_audio_seconds or c.live_seconds)]
    if band is not None:
        parts.append(f"band {band}")
    return c.title_uz, " · ".join(parts)


def _attempt(a):
    result = {True: "o'tdi", False: "o'tmadi", None: "tugatilmagan"}[a.passed]
    return str(a.task), f"{a.correct}/{a.total} · {result}"


def _review(s):
    return f"{s.get_mode_display()} takrorlash", f"{s.get_status_display()} · {s.total_steps} qadam · " \
                                                 f"{_minutes(s.active_seconds)}"


SOURCES = {
    "signup": Source("Ro'yxatdan o'tdi", User, "date_joined", "pk", [],
                     lambda u: ("Ilovaga qo'shildi", f"@{u.username}")),
    "speaking": Source("Speaking", Conversation, "started_at", "user", ["user", "topic", "practice_topic", "report"],
                       _conversation),
    "course": Source("Kursga yozildi", Enrollment, "started_at", "user", ["user", "course"],
                     lambda e: (e.course.title, e.get_status_display())),
    "lesson": Source("Dars", LessonProgress, "last_opened_at", "user", ["user", "lesson__course"],
                     lambda p: (str(p.lesson), p.get_status_display())),
    "task": Source("Topshiriq", TaskAttempt, "started_at", "user", ["user", "task__lesson__course"], _attempt),
    "word": Source("So'z saqladi", UserWord, "saved_at", "user", ["user", "sense"],
                   lambda w: (w.sense.word_display, w.sense.meaning_uz_short)),
    "review": Source("Lug'at mashqi", ReviewSession, "created_at", "user", ["user"], _review),
    "search": Source("Qidirdi", RecentSearch, "searched_at", "user", ["user"], lambda s: (s.query, s.gloss_uz)),
    "ai_word": Source("AI bilan so'z yaratdi", GenerationJob, "created_at", "user", ["user"],
                      lambda j: (j.query, j.get_status_display())),
    "shadowing": Source("Shadowing", ShadowingSession, "started_at", "user", ["user", "video"],
                        lambda s: (str(s.video), _minutes(s.seconds))),
}


def feed(*, kinds=None, user_id=None, before=None, since=None, limit=30):
    """Har manbadan `limit` tadan olib birlashtiradi. `before` — sahifalash (oxirgi ko'rilgan voqea vaqti)."""
    items = []
    for kind in kinds or SOURCES:
        source = SOURCES[kind]
        qs = source.model.objects.select_related(*source.select)
        if user_id:
            qs = qs.filter(**{source.user_field: user_id})
        if before:
            qs = qs.filter(**{f"{source.time_field}__lt": before})
        if since:
            qs = qs.filter(**{f"{source.time_field}__gte": since})
        for obj in qs.order_by(f"-{source.time_field}")[:limit]:
            user = obj if isinstance(obj, User) else obj.user
            title, info = source.render(obj)
            items.append({
                "key": f"{kind}-{obj.pk}", "kind": kind, "label": source.label, "object_id": obj.pk,
                "at": getattr(obj, source.time_field), "title": title, "info": info,
                "user": {"id": user.pk, "username": user.username, "name": user.first_name or user.username},
            })
    items.sort(key=lambda i: i["at"], reverse=True)
    return items[:limit]
