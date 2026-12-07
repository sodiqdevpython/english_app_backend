"""record_activity implementatsiyasi: hodisalarni foydalanuvchining mahalliy sanasi bo'yicha DailyActivity'ga yig'adi."""
import logging

from django.db import IntegrityError, transaction
from django.db.models import F

from learning.services.profile import local_date

logger = logging.getLogger(__name__)

# Bitta chaqiruvdagi vaqt uchun xavfsizlik chegarasi (chaqiruvchilar o'zlari aniqroq cheklaydi).
MAX_SECONDS_PER_CALL = 3 * 60 * 60

KIND_SECONDS_FIELD = {
    "lesson_video": "lesson_video_seconds",
    "task": "task_seconds",
    "vocab_review": "vocab_seconds",
    "shadowing": "shadowing_seconds",
    "speaking_ai": "speaking_seconds",
    "lesson_completed": None,
}
KIND_COUNT_FIELD = {
    "lesson_completed": "lessons_completed",
    "vocab_review": "words_reviewed",
    "shadowing": "shadowing_sessions",
}


def record_activity(user, kind, seconds=0, count=0, at=None):
    from learning.models import DailyActivity

    if user is None or not getattr(user, "pk", None):
        return
    if kind not in KIND_SECONDS_FIELD:
        logger.warning("Noma'lum faollik turi: %s", kind)
    try:
        seconds = float(seconds or 0)
    except (TypeError, ValueError):
        seconds = 0.0
    seconds = min(max(seconds, 0.0), MAX_SECONDS_PER_CALL)
    try:
        count = max(int(count or 0), 0)
    except (TypeError, ValueError):
        count = 0
    if kind == "lesson_completed" and count == 0:
        count = 1
    if seconds == 0 and count == 0:
        return

    day = local_date(user, at)
    updates = {}
    if seconds:
        updates["seconds"] = F("seconds") + seconds
        field = KIND_SECONDS_FIELD.get(kind)
        if field:
            updates[field] = F(field) + seconds
    count_field = KIND_COUNT_FIELD.get(kind)
    if count and count_field:
        updates[count_field] = F(count_field) + count
    if not updates:
        return

    for _ in range(2):
        if DailyActivity.objects.filter(user=user, date=day).update(**updates):
            return
        try:
            with transaction.atomic():
                DailyActivity.objects.create(user=user, date=day)
        except IntegrityError:
            pass  # parallel so'rov yaratib ulgurdi — qayta update qilamiz
    logger.error("DailyActivity yozib bo'lmadi: user=%s date=%s", user.pk, day)
