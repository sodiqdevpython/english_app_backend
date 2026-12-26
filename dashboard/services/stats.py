"""Umumiy ko'rsatkichlar: bosh sahifa va xarajatlar tahlili."""
from datetime import datetime, time, timedelta

from django.contrib.auth import get_user_model
from django.db.models import Avg, Count, F, Q, Sum
from django.db.models.functions import TruncDate
from django.utils import timezone

from dashboard.models import UserPresence
from learning.models import Course, DailyActivity, Lesson, UserProfile
from shadowing.models import ShadowingVideo
from speaking.models import Conversation, CostLog, Report, ServiceStatus
from vocab.models import DictionaryEntry

User = get_user_model()
ONLINE_MINUTES = 5
MODULES = ["speaking_seconds", "lesson_video_seconds", "task_seconds", "vocab_seconds", "shadowing_seconds"]


def start_of(day):
    return timezone.make_aware(datetime.combine(day, time.min))


def _by_day(qs, field, **aggregates):
    tz = timezone.get_current_timezone()
    rows = qs.annotate(_day=TruncDate(field, tzinfo=tz)).values("_day").annotate(**aggregates).order_by("_day")
    return {r["_day"]: r for r in rows}


def _metric(value, previous=None):
    return {"value": value, "previous": previous}


def online_users():
    return UserPresence.objects.filter(last_seen__gte=timezone.now() - timedelta(minutes=ONLINE_MINUTES))


def overview(days):
    today = timezone.localdate()
    first = today - timedelta(days=days - 1)
    before = first - timedelta(days=days)
    start, prev_start = start_of(first), start_of(before)

    activity = DailyActivity.objects.filter(date__gte=first, date__lte=today)
    prev_activity = DailyActivity.objects.filter(date__gte=before, date__lt=first)
    conversations = Conversation.objects.filter(started_at__gte=start)
    prev_conversations = Conversation.objects.filter(started_at__gte=prev_start, started_at__lt=start)
    costs = CostLog.objects.filter(created_at__gte=start)
    prev_costs = CostLog.objects.filter(created_at__gte=prev_start, created_at__lt=start)

    def active(qs):
        return qs.filter(seconds__gt=0).values("user").distinct().count()

    def minutes(qs):
        return round((qs.aggregate(s=Sum("seconds"))["s"] or 0) / 60)

    def usd(qs):
        return float(qs.aggregate(s=Sum("cost_usd"))["s"] or 0)

    def band(since, until=None):
        qs = Report.objects.filter(created_at__gte=since, overall_band__isnull=False)
        if until:
            qs = qs.filter(created_at__lt=until)
        value = qs.aggregate(a=Avg("overall_band"))["a"]
        return round(value, 1) if value is not None else None

    activity_days = {r["date"]: r for r in activity.values("date").annotate(
        users=Count("user", filter=Q(seconds__gt=0), distinct=True), **{f"sum_{m}": Sum(m) for m in MODULES})}
    signups = _by_day(User.objects.filter(date_joined__gte=start), "date_joined", n=Count("id"))
    talks = _by_day(conversations, "started_at", n=Count("id"))
    series = []
    for i in range(days):
        day = first + timedelta(days=i)
        row = activity_days.get(day, {})
        series.append({
            "date": day.isoformat(), "active": row.get("users", 0), "signups": signups.get(day, {}).get("n", 0),
            "conversations": talks.get(day, {}).get("n", 0),
            **{m.removesuffix("_seconds"): round((row.get(f"sum_{m}") or 0) / 60, 1) for m in MODULES},
        })

    top = (activity.values("user", "user__username", "user__first_name")
           .annotate(total=Sum("seconds"), active_days=Count("id", filter=Q(seconds__gt=0)))
           .filter(total__gt=0).order_by("-total")[:7])
    recent = DailyActivity.objects.filter(date__lte=today, seconds__gt=0)
    return {
        "days": days,
        "kpi": {
            "users": _metric(User.objects.count()),
            "signups": _metric(User.objects.filter(date_joined__gte=start).count(),
                               User.objects.filter(date_joined__gte=prev_start, date_joined__lt=start).count()),
            "active_users": _metric(active(activity), active(prev_activity)),
            "minutes": _metric(minutes(activity), minutes(prev_activity)),
            "conversations": _metric(conversations.count(), prev_conversations.count()),
            "band": _metric(band(start), band(prev_start, start)),
            "cost": _metric(usd(costs), usd(prev_costs)),
        },
        "online": online_users().count(),
        "audience": {
            "dau": active(recent.filter(date=today)),
            "wau": active(recent.filter(date__gt=today - timedelta(days=7))),
            "mau": active(recent.filter(date__gt=today - timedelta(days=30))),
        },
        "series": series,
        "levels": list(UserProfile.objects.values("level").annotate(n=Count("id")).order_by("level")),
        "kinds": [{"kind": r["kind"], "label": Conversation.Kind(r["kind"]).label, "n": r["n"]}
                  for r in conversations.values("kind").annotate(n=Count("id")).order_by("-n")],
        "top_users": [{"id": r["user"], "username": r["user__username"],
                       "name": r["user__first_name"] or r["user__username"],
                       "minutes": round(r["total"] / 60), "active_days": r["active_days"]} for r in top],
        "content": {"courses": Course.objects.count(), "lessons": Lesson.objects.count(),
                    "words": DictionaryEntry.objects.count(), "videos": ShadowingVideo.objects.count()},
        "attention": {
            "failed_reports": Conversation.objects.filter(status=Conversation.Status.FAILED).count(),
            "pending_reports": Conversation.objects.filter(status=Conversation.Status.REPORT_PENDING).count(),
            "draft_words": DictionaryEntry.objects.filter(status=DictionaryEntry.Status.DRAFT).count(),
            "lessons_without_video": Lesson.objects.filter(youtube_id="", course__is_published=True).count(),
        },
        "services": list(ServiceStatus.objects.order_by("name").values(
            "name", "is_up", "last_check", "down_since", "last_error")),
    }


def costs(days):
    today = timezone.localdate()
    first = today - timedelta(days=days - 1)
    start, prev_start = start_of(first), start_of(first - timedelta(days=days))
    logs = CostLog.objects.filter(created_at__gte=start)
    by_day = _by_day(logs, "created_at", stt=Sum("cost_usd", filter=Q(kind="stt")),
                     llm=Sum("cost_usd", filter=Q(kind="llm")), n=Count("id"))
    totals = logs.aggregate(
        usd=Sum("cost_usd"), stt=Sum("cost_usd", filter=Q(kind="stt")), llm=Sum("cost_usd", filter=Q(kind="llm")),
        calls=Count("id"), failed=Count("id", filter=Q(success=False)), audio=Sum("audio_seconds"),
        stt_ms=Avg("latency_ms", filter=Q(kind="stt", success=True)),
        llm_ms=Avg("latency_ms", filter=Q(kind="llm", success=True, purpose="chat")))

    def split(*fields):
        rows = logs.values(*fields).annotate(usd=Sum("cost_usd"), calls=Count("id")).order_by("-usd", "-calls")[:12]
        return [{**r, "usd": float(r["usd"] or 0)} for r in rows]

    return {
        "days": days,
        "total": float(totals["usd"] or 0), "stt": float(totals["stt"] or 0), "llm": float(totals["llm"] or 0),
        "previous": float(CostLog.objects.filter(created_at__gte=prev_start, created_at__lt=start)
                          .aggregate(s=Sum("cost_usd"))["s"] or 0),
        "calls": totals["calls"], "failed": totals["failed"], "audio_minutes": round((totals["audio"] or 0) / 60),
        "stt_ms": round(totals["stt_ms"] or 0), "llm_ms": round(totals["llm_ms"] or 0),
        "series": [{"date": (day := first + timedelta(days=i)).isoformat(),
                    "stt": float(by_day.get(day, {}).get("stt") or 0),
                    "llm": float(by_day.get(day, {}).get("llm") or 0),
                    "calls": by_day.get(day, {}).get("n", 0)} for i in range(days)],
        "purposes": split("purpose", "kind"),
        "models": split("provider", "model"),
        "users": [{"id": r["user"], "username": r["user__username"],
                   "name": r["user__first_name"] or r["user__username"], "usd": float(r["usd"] or 0), "calls": r["calls"]}
                  for r in logs.filter(user__isnull=False).values("user", "user__username", "user__first_name")
                  .annotate(usd=Sum("cost_usd"), calls=Count("id")).order_by("-usd")[:10]],
    }


def user_totals(user):
    # Nomlar maydonlardan farqli: Django shu so'rovdagi keyingi ifodalarda maydon o'rniga yig'indini olmasin
    agg = user.daily_activity.aggregate(
        total=Sum("seconds"), days=Count("id", filter=Q(seconds__gt=0)), lessons=Sum("lessons_completed"),
        words=Sum("words_reviewed"), **{f"sum_{m}": Sum(m) for m in MODULES})
    reports = Report.objects.filter(conversation__user=user, overall_band__isnull=False)
    attempts = user.task_attempts.filter(finished_at__isnull=False).aggregate(
        n=Count("id"), passed=Count("id", filter=Q(passed=True)))
    return {
        "minutes": round((agg["total"] or 0) / 60), "active_days": agg["days"],
        "lessons": agg["lessons"] or 0, "words_reviewed": agg["words"] or 0,
        "modules": {m.removesuffix("_seconds"): round((agg[f"sum_{m}"] or 0) / 60, 1) for m in MODULES},
        "conversations": user.conversations.count(),
        "band_avg": round(v, 1) if (v := reports.aggregate(a=Avg("overall_band"))["a"]) is not None else None,
        "bands": list(reports.order_by("-conversation__started_at").annotate(at=F("conversation__started_at"))
                      .values("conversation_id", "overall_band", "at")[:20])[::-1],
        "words": user.vocab_words.count(), "attempts": attempts["n"], "attempts_passed": attempts["passed"],
        "shadowing_sessions": user.shadowing_sessions.count(),
        "cost_usd": float(CostLog.objects.filter(user=user).aggregate(s=Sum("cost_usd"))["s"] or 0),
    }
