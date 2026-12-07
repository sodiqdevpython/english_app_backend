"""Xarajatlarni hisoblash va jurnalga yozish."""
import logging
from decimal import Decimal

logger = logging.getLogger(__name__)

# $ / 1M token: (input, output). Kesh: o'qish 0.1x, yozish (5 daqiqa) 1.25x.
LLM_PRICES = {
    "claude-haiku-5-5": (Decimal("0.10"), Decimal("0.50")),
    "claude-haiku-4-5": (Decimal("1.00"), Decimal("5.00")),
    "claude-sonnet-5-5": (Decimal("2.00"), Decimal("10.00")),
    "claude-opus-5-5": (Decimal("4.00"), Decimal("20.00")),
}

# $ / soat audio. Groq har bir so'rovni kamida 10 soniya deb hisoblaydi.
STT_PRICES_PER_HOUR = {
    "whisper-large-v3": Decimal("0.111"),
    "whisper-large-v3-turbo": Decimal("0.04"),
}
GROQ_MIN_BILLED_SECONDS = 10


def llm_cost(model, input_tokens, output_tokens, cache_read=0, cache_write=0):
    price_in, price_out = LLM_PRICES.get(model, LLM_PRICES["claude-haiku-5-5"])
    million = Decimal(1_000_000)
    cost = (
        Decimal(input_tokens) * price_in
        + Decimal(cache_read) * price_in * Decimal("0.1")
        + Decimal(cache_write) * price_in * Decimal("1.25")
        + Decimal(output_tokens) * price_out
    ) / million
    return cost.quantize(Decimal("0.000001"))


def stt_cost(provider, model, audio_seconds):
    if provider != "groq":
        return Decimal("0")
    per_hour = STT_PRICES_PER_HOUR.get(model, STT_PRICES_PER_HOUR["whisper-large-v3"])
    billed = max(float(audio_seconds or 0), GROQ_MIN_BILLED_SECONDS)
    return (per_hour * Decimal(str(billed)) / Decimal(3600)).quantize(Decimal("0.000001"))


def log_stt(result=None, *, provider=None, model="", purpose="", audio_seconds=0, latency_ms=None,
            success=True, error="", conversation=None, user=None):
    from speaking.models import CostLog

    if result is not None:
        provider = result.provider
        model = result.model
        audio_seconds = result.duration
        latency_ms = result.elapsed_ms
    try:
        CostLog.objects.create(
            kind=CostLog.Kind.STT,
            provider=provider or "",
            model=model or "",
            purpose=purpose,
            audio_seconds=audio_seconds or 0,
            cost_usd=stt_cost(provider, model, audio_seconds) if success else Decimal("0"),
            latency_ms=latency_ms,
            success=success,
            error=(error or "")[:255],
            conversation=conversation,
            user=user,
        )
    except Exception:  # jurnal hech qachon asosiy oqimni buzmasin
        logger.exception("STT xarajatini yozib bo'lmadi")


def log_llm(*, model, purpose, usage=None, latency_ms=None, success=True, error="", conversation=None, user=None):
    from speaking.models import CostLog

    input_tokens = getattr(usage, "input_tokens", 0) or 0
    output_tokens = getattr(usage, "output_tokens", 0) or 0
    cache_read = getattr(usage, "cache_read_input_tokens", 0) or 0
    cache_write = getattr(usage, "cache_creation_input_tokens", 0) or 0
    try:
        CostLog.objects.create(
            kind=CostLog.Kind.LLM,
            provider="anthropic",
            model=model,
            purpose=purpose,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            cache_read_tokens=cache_read,
            cache_write_tokens=cache_write,
            cost_usd=llm_cost(model, input_tokens, output_tokens, cache_read, cache_write),
            latency_ms=latency_ms,
            success=success,
            error=(error or "")[:255],
            conversation=conversation,
            user=user,
        )
    except Exception:
        logger.exception("AI xarajatini yozib bo'lmadi")


def compute_daily_cost(day):
    """Berilgan kun (mahalliy vaqt) uchun DailyCost yozuvini qayta hisoblaydi."""
    from datetime import datetime, time, timedelta

    from django.db.models import Avg, Count, Q, Sum
    from django.utils import timezone

    from speaking.models import Conversation, CostLog, DailyCost

    tz = timezone.get_current_timezone()
    start = timezone.make_aware(datetime.combine(day, time.min), tz)
    end = start + timedelta(days=1)
    logs = CostLog.objects.filter(created_at__gte=start, created_at__lt=end)
    stt = logs.filter(kind=CostLog.Kind.STT)
    llm = logs.filter(kind=CostLog.Kind.LLM)
    stt_ok = stt.filter(success=True)

    agg = stt_ok.aggregate(
        laptop_n=Count("id", filter=Q(provider="laptop")),
        groq_n=Count("id", filter=Q(provider="groq")),
        laptop_s=Sum("audio_seconds", filter=Q(provider="laptop")),
        groq_s=Sum("audio_seconds", filter=Q(provider="groq")),
        avg_ms=Avg("latency_ms", filter=Q(purpose="chat")),
    )
    llm_agg = llm.filter(success=True).aggregate(n=Count("id"), avg_ms=Avg("latency_ms", filter=Q(purpose="chat")))
    stt_usd = stt.aggregate(s=Sum("cost_usd"))["s"] or Decimal("0")
    llm_usd = llm.aggregate(s=Sum("cost_usd"))["s"] or Decimal("0")

    obj, _ = DailyCost.objects.update_or_create(
        date=day,
        defaults=dict(
            total_usd=stt_usd + llm_usd,
            stt_usd=stt_usd,
            llm_usd=llm_usd,
            laptop_requests=agg["laptop_n"] or 0,
            groq_requests=agg["groq_n"] or 0,
            laptop_audio_seconds=agg["laptop_s"] or 0,
            groq_audio_seconds=agg["groq_s"] or 0,
            llm_calls=llm_agg["n"] or 0,
            avg_stt_ms=int(agg["avg_ms"] or 0),
            avg_ai_ms=int(llm_agg["avg_ms"] or 0),
            conversations=Conversation.objects.filter(started_at__gte=start, started_at__lt=end).count(),
        ),
    )
    return obj
