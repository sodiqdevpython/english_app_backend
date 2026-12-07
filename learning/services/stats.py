"""Hisoblanadigan qiymatlar: kunlik maqsad, streak, hafta grafigi (DECISIONS.md: Activity, streak)."""
from datetime import timedelta

from django.db.models import Sum

from learning.services.profile import get_profile, local_today, week_monday

WEEK_LABELS = ["Du", "Se", "Ch", "Pa", "Ju", "Sh", "Ya"]
ACTIVE_DAY_SECONDS = 60  # streak uchun kun kamida 1 daqiqa faollikka ega bo'lishi kerak


def _minutes(seconds):
    return int((seconds or 0) // 60)


def goal(user):
    from learning.models import DailyActivity

    today = local_today(user)
    row = DailyActivity.objects.filter(user=user, date=today).only("seconds").first()
    today_minutes = _minutes(row.seconds if row else 0)
    goal_minutes = get_profile(user).daily_goal_minutes or 20
    return {
        "today_minutes": today_minutes,
        "goal_minutes": goal_minutes,
        "percent": min(100, round(today_minutes / goal_minutes * 100)) if goal_minutes else 0,
        "remaining_minutes": max(0, goal_minutes - today_minutes),
    }


def streak_days(user):
    from learning.models import DailyActivity

    today = local_today(user)
    dates = list(
        DailyActivity.objects.filter(user=user, seconds__gte=ACTIVE_DAY_SECONDS, date__lte=today)
        .order_by("-date").values_list("date", flat=True)[:1000]
    )
    if not dates:
        return 0
    expected = today if dates[0] == today else today - timedelta(days=1)
    streak = 0
    for day in dates:
        if day != expected:
            break
        streak += 1
        expected -= timedelta(days=1)
    return streak


def week(user, week_start=None):
    from learning.models import DailyActivity

    today = local_today(user)
    monday = week_monday(week_start or today)
    sunday = monday + timedelta(days=6)
    rows = {row.date: row for row in DailyActivity.objects.filter(user=user, date__range=(monday, sunday))}
    days = []
    for i in range(7):
        day = monday + timedelta(days=i)
        row = rows.get(day)
        days.append({
            "date": day.isoformat(),
            "label": WEEK_LABELS[i],
            "minutes": _minutes(row.seconds if row else 0),
            "is_today": day == today,
            "is_future": day > today,
        })
    totals = DailyActivity.objects.filter(user=user, date__range=(monday, sunday)).aggregate(
        lessons=Sum("lessons_completed"), words=Sum("words_reviewed"), shadowing=Sum("shadowing_sessions"))
    return {
        "week_start": monday.isoformat(),
        "days": days,
        "total_minutes": sum(d["minutes"] for d in days),
        "max_minutes": max(d["minutes"] for d in days),
        "lessons": totals["lessons"] or 0,
        "words_reviewed": totals["words"] or 0,
        "shadowing_sessions": totals["shadowing"] or 0,
    }
