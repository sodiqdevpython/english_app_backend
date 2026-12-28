"""Kunlik lug'at eslatmasi: «takrorlash vaqti keldi» bildirishnomasi (learning.tasks har 10 daqiqada chaqiradi).

Eslatma kuniga bir marta, o'quvchi tanlagan vaqtdan (`vocab_reminder_time`, o'z vaqt mintaqasida) keyin ketadi — faqat
qurilmasi bor, eslatmani o'chirmagan, bugun takrorlanadigan so'zi bor va bugun hali lug'at mashqini tugatmaganlarga.
"""
import logging

from django.db.models import Count, Exists, OuterRef, Subquery
from django.utils import timezone

from learning.models import UserProfile

logger = logging.getLogger(__name__)
RETRY_LATER = ("fcm_not_configured", "fcm_error")  # bunda eslatma «yuborilgan» deb belgilanmaydi


def _candidates():
    from speaking.models import Device

    return UserProfile.objects.filter(vocab_reminder_enabled=True, user__is_active=True).filter(
        Exists(Device.objects.filter(user=OuterRef("user_id"))))


def due_now(now=None):
    """Hozir eslatma ketishi kerak bo'lgan profillar: [(profil, mahalliy sana)]; profilda `due_count`, `due_word`.

    Vaqt mintaqasi bo'yicha guruhlab so'raladi: har mintaqa uchun bitta so'rov, foydalanuvchilar bittalab o'qilmaydi.
    """
    from vocab.models import ReviewSession, UserWord
    from vocab.services import memory

    now = now or timezone.now()
    found = []
    base = _candidates()
    for zone in base.order_by().values_list("timezone", flat=True).distinct():
        sample = base.filter(timezone=zone).select_related("user").first()
        if sample is None:
            continue
        user = sample.user  # shu mintaqadagi hamma uchun «bugun» chegaralari bir xil
        local = now.astimezone(memory.user_tz(user))
        today = local.date()
        due = UserWord.objects.filter(memory.q_due(user, now), user=OuterRef("user_id")).order_by()
        done_today = ReviewSession.objects.filter(
            user=OuterRef("user_id"), status=ReviewSession.Status.COMPLETED,
            finished_at__gte=memory.start_of_today(user, now))
        profiles = (
            base.filter(timezone=zone, vocab_reminder_time__lte=local.time())
            .exclude(vocab_reminded_on=today)
            .annotate(due_count=Subquery(due.values("user").annotate(n=Count("id")).values("n")),
                      due_word=Subquery(due.order_by("?").values("sense__word_display")[:1]))
            .filter(due_count__gt=0).filter(~Exists(done_today)).select_related("user")
        )
        found.extend((profile, today) for profile in profiles)
    return found


def send_vocab_reminders(now=None) -> int:
    """Vaqti kelgan eslatmalarni yuboradi. Qaytaradi: nechta o'quvchiga yetib bordi."""
    from speaking.services import notify

    if not notify.is_configured():
        return 0
    delivered = 0
    for profile, today in due_now(now):
        # Avval belgilanadi: ustma-ust ishga tushgan ikki vazifa bitta o'quvchiga ikki marta yubormaydi
        claimed = (UserProfile.objects.filter(pk=profile.pk).exclude(vocab_reminded_on=today)
                   .update(vocab_reminded_on=today))
        if not claimed:
            continue
        try:
            result = notify.send(profile.user, notify.VOCAB_DUE,
                                 {"count": profile.due_count, "word": profile.due_word or ""})
        except Exception:
            logger.exception("Lug'at eslatmasi yuborilmadi (user=%s)", profile.user_id)
            result = {"sent": 0, "reason": "fcm_error"}
        if result["sent"]:
            delivered += 1
        elif result["reason"] in RETRY_LATER:  # keyingi ishga tushishda yana urinib ko'riladi
            UserProfile.objects.filter(pk=profile.pk).update(vocab_reminded_on=profile.vocab_reminded_on)
    if delivered:
        logger.info("Lug'at eslatmasi %s ta o'quvchiga yuborildi", delivered)
    return delivered
