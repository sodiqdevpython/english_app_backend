"""Umumiy ko'rsatkichlar: bosh sahifa va xarajatlar tahlili."""
from datetime import datetime, time, timedelta

from django.contrib.auth import get_user_model
from django.db.models import Avg, Count, Q, Sum
from django.db.models.functions import TruncDate
from django.utils import timezone

from dashboard.models import UserPresence
from learning.models import DailyActivity, Lesson
from speaking.models import Conversation, CostLog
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


def _llm(since, until=None):
    """Pul faqat Claude'ga ketadi: nutq telefonning o'zida, bepul matnga aylanadi."""
    logs = CostLog.objects.filter(kind=CostLog.Kind.LLM, created_at__gte=since)
    return logs.filter(created_at__lt=until) if until else logs


def _usd(logs):
    return float(logs.aggregate(s=Sum("cost_usd"))["s"] or 0)


def overview(days):
    today = timezone.localdate()
    first = today - timedelta(days=days - 1)
    before = first - timedelta(days=days)
    start, prev_start = start_of(first), start_of(before)

    activity = DailyActivity.objects.filter(date__gte=first, date__lte=today)
    prev_activity = DailyActivity.objects.filter(date__gte=before, date__lt=first)
    talks = Conversation.objects.filter(started_at__gte=start, total_audio_seconds__gt=0)
    prev_talks = Conversation.objects.filter(started_at__gte=prev_start, started_at__lt=start,
                                             total_audio_seconds__gt=0)

    def active(qs):
        return qs.filter(seconds__gt=0).values("user").distinct().count()

    def talk(qs):
        agg = qs.aggregate(s=Sum("total_audio_seconds"), n=Count("id"), users=Count("user", distinct=True),
                           band=Avg("report__overall_band"))
        return {"speaking_minutes": round((agg["s"] or 0) / 60, 1), "conversations": agg["n"],
                "speakers": agg["users"], "band": round(agg["band"], 1) if agg["band"] is not None else None}

    now, previous = talk(talks), talk(prev_talks)
    kinds = Conversation.Kind.values
    by_day = _by_day(talks, "started_at", n=Count("id"), users=Count("user", distinct=True),
                     **{f"sum_{k}": Sum("total_audio_seconds", filter=Q(kind=k)) for k in kinds})
    activity_days = {r["date"]: r for r in activity.values("date").annotate(
        users=Count("user", filter=Q(seconds__gt=0), distinct=True), **{f"sum_{m}": Sum(m) for m in MODULES})}
    signups = _by_day(User.objects.filter(date_joined__gte=start), "date_joined", n=Count("id"))
    series = []
    for i in range(days):
        day = first + timedelta(days=i)
        row, spoken = activity_days.get(day, {}), by_day.get(day, {})
        series.append({
            "date": day.isoformat(), "active": row.get("users", 0), "signups": signups.get(day, {}).get("n", 0),
            "conversations": spoken.get("n", 0), "speakers": spoken.get("users", 0),
            "talk": {k: round((spoken.get(f"sum_{k}") or 0) / 60, 1) for k in kinds},
            **{m.removesuffix("_seconds"): round((row.get(f"sum_{m}") or 0) / 60, 1) for m in MODULES},
        })
    recent = DailyActivity.objects.filter(date__lte=today, seconds__gt=0)
    return {
        "days": days,
        "kpi": {
            **{k: _metric(now[k], previous[k]) for k in now},
            "users": _metric(User.objects.count()),
            "signups": _metric(User.objects.filter(date_joined__gte=start).count(),
                               User.objects.filter(date_joined__gte=prev_start, date_joined__lt=start).count()),
            "active_users": _metric(active(activity), active(prev_activity)),
            "cost": _metric(_usd(_llm(start)), _usd(_llm(prev_start, start))),
        },
        "online": online_users().count(),
        "audience": {
            "dau": active(recent.filter(date=today)),
            "wau": active(recent.filter(date__gt=today - timedelta(days=7))),
            "mau": active(recent.filter(date__gt=today - timedelta(days=30))),
        },
        "series": series,
        "kinds": [{"value": k.value, "label": k.label} for k in Conversation.Kind],
        "attention": {
            "failed_reports": Conversation.objects.filter(status=Conversation.Status.FAILED).count(),
            "pending_reports": Conversation.objects.filter(status=Conversation.Status.REPORT_PENDING).count(),
            "draft_words": DictionaryEntry.objects.filter(status=DictionaryEntry.Status.DRAFT).count(),
            "lessons_without_video": Lesson.objects.filter(youtube_id="", course__is_published=True).count(),
        },
    }


def costs(days):
    today = timezone.localdate()
    first = today - timedelta(days=days - 1)
    start, prev_start = start_of(first), start_of(first - timedelta(days=days))
    logs = _llm(start)
    by_day = _by_day(logs, "created_at", usd=Sum("cost_usd"), n=Count("id"))
    totals = logs.aggregate(usd=Sum("cost_usd"), calls=Count("id"), failed=Count("id", filter=Q(success=False)),
                            fresh=Sum("input_tokens"), cached=Sum("cache_read_tokens"), written=Sum("cache_write_tokens"),
                            output=Sum("output_tokens"), ms=Avg("latency_ms", filter=Q(success=True, purpose="chat")))
    talks = Conversation.objects.filter(started_at__gte=start, total_audio_seconds__gt=0).aggregate(
        s=Sum("total_audio_seconds"), n=Count("id"), users=Count("user", distinct=True))
    spent = float(logs.filter(conversation__isnull=False).aggregate(s=Sum("cost_usd"))["s"] or 0)
    # Nutq telefonda taniladi; eski ilova yoki lug'at mashqi serverga ovoz yuborsagina pullik xizmat ishlaydi
    other = CostLog.objects.filter(created_at__gte=start_of(today - timedelta(days=6)), cost_usd__gt=0).exclude(
        kind=CostLog.Kind.LLM).aggregate(usd=Sum("cost_usd"), calls=Count("id"))

    def split(field):
        rows = logs.order_by().values(field).annotate(usd=Sum("cost_usd"), calls=Count("id")).order_by("-usd")[:12]
        return [{"key": r[field], "usd": float(r["usd"] or 0), "calls": r["calls"]} for r in rows]

    read = totals["cached"] or 0
    incoming = (totals["fresh"] or 0) + read + (totals["written"] or 0)
    return {
        "days": days, "total": float(totals["usd"] or 0), "previous": _usd(_llm(prev_start, start)),
        "calls": totals["calls"], "failed": totals["failed"], "chat_ms": round(totals["ms"] or 0),
        "tokens": {"input": incoming, "output": totals["output"] or 0,
                   "cached_percent": round(100 * read / incoming) if incoming else None},
        "per_minute": spent / (talks["s"] / 60) if talks["s"] else None,
        "per_conversation": spent / talks["n"] if talks["n"] else None,
        "per_learner": spent / talks["users"] if talks["users"] else None,
        "speech_api": {"usd": float(other["usd"]), "calls": other["calls"]} if other["calls"] else None,
        "series": [{"date": (day := first + timedelta(days=i)).isoformat(),
                    "usd": float(by_day.get(day, {}).get("usd") or 0),
                    "calls": by_day.get(day, {}).get("n", 0)} for i in range(days)],
        "purposes": split("purpose"), "models": split("model"),
        "users": [{"id": r["user"], "username": r["user__username"],
                   "name": r["user__first_name"] or r["user__username"], "usd": float(r["usd"] or 0), "calls": r["calls"]}
                  for r in logs.filter(user__isnull=False).order_by().values("user", "user__username", "user__first_name")
                  .annotate(usd=Sum("cost_usd"), calls=Count("id")).order_by("-usd")[:10]],
    }


def user_totals(user):
    # Nomlar maydonlardan farqli: Django shu so'rovdagi keyingi ifodalarda maydon o'rniga yig'indini olmasin
    agg = user.daily_activity.aggregate(
        total=Sum("seconds"), days=Count("id", filter=Q(seconds__gt=0)), lessons=Sum("lessons_completed"),
        words=Sum("words_reviewed"), **{f"sum_{m}": Sum(m) for m in MODULES})
    attempts = user.task_attempts.filter(finished_at__isnull=False).aggregate(
        n=Count("id"), passed=Count("id", filter=Q(passed=True)))
    return {
        "minutes": round((agg["total"] or 0) / 60), "active_days": agg["days"],
        "lessons": agg["lessons"] or 0, "words_reviewed": agg["words"] or 0,
        "modules": {m.removesuffix("_seconds"): round((agg[f"sum_{m}"] or 0) / 60, 1) for m in MODULES},
        "conversations": user.conversations.count(),
        "words": user.vocab_words.count(), "attempts": attempts["n"], "attempts_passed": attempts["passed"],
        "shadowing_sessions": user.shadowing_sessions.count(),
        "cost_usd": _usd(CostLog.objects.filter(user=user, kind=CostLog.Kind.LLM)),
    }
