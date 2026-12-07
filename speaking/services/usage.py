"""Kunlik limit hisobi: A rejimda o'quvchi gapirgan vaqt, B rejimda jonli qo'ng'iroq vaqti."""
from datetime import datetime, time

from django.db.models import Sum
from django.utils import timezone


def today_start():
    tz = timezone.get_current_timezone()
    return timezone.make_aware(datetime.combine(timezone.localdate(), time.min), tz)


def used_seconds_today(user) -> float:
    from speaking.models import Conversation, Turn

    start = today_start()
    spoken = (
        Turn.objects.filter(conversation__user=user, role=Turn.Role.USER, created_at__gte=start)
        .exclude(conversation__mode=Conversation.Mode.B)
        .aggregate(s=Sum("audio_seconds"))["s"]
        or 0.0
    )
    live = (
        Conversation.objects.filter(user=user, mode=Conversation.Mode.B, started_at__gte=start)
        .aggregate(s=Sum("live_seconds"))["s"]
        or 0.0
    )
    return float(spoken) + float(live)
