"""Kunlik limit hisobi: o'quvchi gapirgan vaqt; eski jonli qo'ng'iroqlarda (B rejim) qo'ng'iroq vaqti."""
from datetime import datetime, time

from django.db.models import Q, Sum
from django.utils import timezone


def today_start():
    tz = timezone.get_current_timezone()
    return timezone.make_aware(datetime.combine(timezone.localdate(), time.min), tz)


def used_seconds_today(user) -> float:
    from speaking.models import Conversation, Turn

    start = today_start()
    spoken = (
        Turn.objects.filter(conversation__user=user, role=Turn.Role.USER, created_at__gte=start)
        # B rejimdagi jonli qo'ng'iroq gaplari live_seconds orqali hisoblanadi; telefonda matnga aylangan
        # gaplar (stt_provider="device") esa qaysi rejimda bo'lsa ham shu yerda sanaladi
        .exclude(Q(conversation__mode=Conversation.Mode.B) & ~Q(stt_provider="device"))
        .aggregate(s=Sum("audio_seconds"))["s"]
        or 0.0
    )
    live = (
        Conversation.objects.filter(user=user, mode=Conversation.Mode.B, started_at__gte=start)
        .aggregate(s=Sum("live_seconds"))["s"]
        or 0.0
    )
    from speaking.models import UsageCarry

    carried = UsageCarry.objects.filter(user=user, day=timezone.localdate()).aggregate(s=Sum("seconds"))["s"] or 0.0
    return float(spoken) + float(live) + float(carried)


def carry(user, turns=(), conversation=None):
    """O'chirilayotgan gaplarning (yoki butun suhbatning) BUGUNGI vaqtini kunlik limitda qoldiradi.

    O'chirishdan OLDIN chaqiriladi. Faqat `used_seconds_today` sanaydigan vaqt olinadi.
    """
    from speaking.models import Conversation, Turn, UsageCarry

    start = today_start()
    seconds = 0.0
    if conversation is not None:
        turns = conversation.turns.all()
        if conversation.mode == Conversation.Mode.B and conversation.started_at >= start:
            seconds += float(conversation.live_seconds or 0)
    for turn in turns:
        if turn.role != Turn.Role.USER or turn.created_at is None or turn.created_at < start:
            continue
        if turn.conversation.mode == Conversation.Mode.B and turn.stt_provider != "device":
            continue
        seconds += float(turn.audio_seconds or 0)
    if seconds <= 0:
        return 0.0
    row, _ = UsageCarry.objects.get_or_create(user=user, day=timezone.localdate())
    row.seconds = round(row.seconds + seconds, 2)
    row.save(update_fields=["seconds"])
    return seconds
