import logging
from datetime import timedelta

from celery import shared_task
from django.db.models import Max
from django.db.models.functions import Coalesce
from django.utils import timezone

from speaking.models import AISettings, Conversation, ServiceStatus, Turn
from speaking.services import costs
from speaking.services.alerts import send_alert

logger = logging.getLogger(__name__)


@shared_task(bind=True, max_retries=2, default_retry_delay=60, acks_late=True)
def generate_report(self, conversation_id):
    from speaking.services.analysis import report
    from speaking.services.notify import notify_report_ready

    try:
        report.generate(conversation_id)
    except Conversation.DoesNotExist:
        return
    except Exception as exc:
        logger.exception("Suhbat #%s hisobotida xato", conversation_id)
        if self.request.retries < self.max_retries:
            raise self.retry(exc=exc)
        Conversation.objects.filter(pk=conversation_id).update(
            status=Conversation.Status.FAILED, error_message=str(exc)[:1000]
        )
        return
    conversation = Conversation.objects.select_related("topic", "user").get(pk=conversation_id)
    notify_report_ready(conversation)


STALE_CONVERSATION_MINUTES = 20


@shared_task(ignore_result=True)
def close_stale_conversations():
    """Tashlab ketilgan suhbatlarni yakunlaydi: o'tgan suhbat davom ettirilmaydi, faqat hisoboti ko'riladi.

    Ilova yopilib qolsa yoki internet uzilsa ham suhbat "davom etmoqda" holatida osilib qolmaydi:
    o'quvchi gapirgan bo'lsa hisobot tayyorlanadi, umuman gapirmagan bo'lsa bo'sh suhbat o'chiriladi.
    """
    cutoff = timezone.now() - timedelta(minutes=STALE_CONVERSATION_MINUTES)
    stale = (
        Conversation.objects.filter(status=Conversation.Status.ACTIVE)
        .annotate(last_activity=Coalesce(Max("turns__created_at"), "started_at"))
        .filter(last_activity__lt=cutoff)
    )
    closed = removed = 0
    for conv in stale:
        if not conv.turns.filter(role=Turn.Role.USER).exists():
            conv.delete()
            removed += 1
            continue
        updated = Conversation.objects.filter(pk=conv.pk, status=Conversation.Status.ACTIVE).update(
            status=Conversation.Status.REPORT_PENDING, ended_at=conv.last_activity
        )
        if updated:
            generate_report.delay(conv.pk)
            closed += 1
    if closed or removed:
        logger.info("Tashlab ketilgan suhbatlar: %s tasi yakunlandi, %s ta bo'sh suhbat o'chirildi", closed, removed)
    return closed, removed


@shared_task(ignore_result=True)
def check_laptop_health():
    from speaking.services.stt.router import check_laptop_health as _check

    return _check()


@shared_task(ignore_result=True)
def cleanup_old_audio():
    """Muddati o'tgan audiolarni o'chiradi. Transkript va hisobotlar qoladi."""
    cfg = AISettings.load()
    cutoff = timezone.now() - timedelta(days=cfg.audio_retention_days)
    removed = 0
    for turn in Turn.objects.filter(created_at__lt=cutoff).exclude(audio="").exclude(audio__isnull=True).iterator():
        try:
            turn.audio.delete(save=False)
        except OSError:
            logger.warning("Audio o'chirilmadi: %s", turn.audio.name)
        turn.audio = None
        turn.save(update_fields=["audio"])
        removed += 1
    logger.info("%s ta eski audio o'chirildi", removed)
    return removed


@shared_task(ignore_result=True)
def compute_daily_costs():
    yesterday = timezone.localdate() - timedelta(days=1)
    costs.compute_daily_cost(yesterday)
    return str(yesterday)


@shared_task(ignore_result=True)
def compute_today_costs():
    obj = costs.compute_daily_cost(timezone.localdate())
    return str(obj.total_usd)


@shared_task(ignore_result=True)
def check_alerts():
    cfg = AISettings.load()
    now = timezone.now()

    # 1) noutbuk 1 soatdan ko'p o'chiq
    laptop = ServiceStatus.objects.filter(name="laptop").first()
    if cfg.laptop_enabled and laptop and not laptop.is_up and laptop.down_since:
        if now - laptop.down_since > timedelta(hours=1) and not laptop.alert_sent:
            hours = (now - laptop.down_since).total_seconds() / 3600
            send_alert(f"Noutbuk STT {hours:.1f} soatdan beri o'chiq. Hamma so'rovlar Groq'ga ketmoqda.")
            ServiceStatus.objects.filter(pk=laptop.pk).update(alert_sent=True)

    # 2) kunlik xarajat chegarasi
    today = costs.compute_daily_cost(timezone.localdate())
    if today.total_usd > cfg.daily_cost_alert_usd:
        from django.core.cache import cache

        key = f"alert:cost:{today.date}"
        if cache.add(key, 1, timeout=60 * 60 * 24):
            send_alert(f"Bugungi xarajat ${today.total_usd:.2f} — chegara ${cfg.daily_cost_alert_usd} dan oshdi.")

    # 3) hisobot navbati tiqilib qolgan bo'lsa
    stuck = Conversation.objects.filter(
        status=Conversation.Status.REPORT_PENDING, ended_at__lt=now - timedelta(minutes=20)
    ).count()
    if stuck:
        from django.core.cache import cache

        if cache.add("alert:stuck_reports", 1, timeout=60 * 60):
            send_alert(f"{stuck} ta hisobot 20 daqiqadan beri tayyorlanmoqda.")
    return True

