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
    return float(spoken) + float(live)
