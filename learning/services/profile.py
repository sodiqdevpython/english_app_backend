"""Profil, vaqt mintaqasi va mahalliy sana yordamchilari."""
from datetime import timedelta
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from django.conf import settings
from django.db.models import Q
from django.utils import timezone

LEVEL_LOCK = timedelta(hours=24)


def get_profile(user):
    from learning.models import UserProfile

    profile = getattr(user, "_learning_profile", None)
    if profile is None:
        profile, _ = UserProfile.objects.get_or_create(user=user)
        user._learning_profile = profile
    return profile


def level_locked_until(profile):
    """Daraja qachongacha qulflangan; hozir o'zgartirish mumkin bo'lsa — None."""
    if profile.level_changed_at is None:
        return None
    until = profile.level_changed_at + LEVEL_LOCK
    return until if until > timezone.now() else None


def change_level(profile, level):
    """Darajani o'zgartiradi (24 soatda bir marta). O'sha darajaning o'zi yuborilsa — hech narsa qilmaydi."""
    from learning.errors import LevelLocked
    from learning.models import UserProfile

    if level == profile.level:
        return
    now = timezone.now()
    # Shart bazada tekshiriladi: bir vaqtda kelgan ikki so'rovdan faqat bittasi o'tadi
    changed = UserProfile.objects.filter(
        Q(level_changed_at__isnull=True) | Q(level_changed_at__lte=now - LEVEL_LOCK), pk=profile.pk
    ).update(level=level, level_changed_at=now, updated_at=now)
    if not changed:
        raise LevelLocked
    profile.level, profile.level_changed_at = level, now


def is_valid_timezone(name):
    if not name or not isinstance(name, str) or len(name) > 64:
        return False
    try:
        ZoneInfo(name)
    except (ZoneInfoNotFoundError, ValueError):
        return False
    return True


def user_tz(user):
    name = get_profile(user).timezone
    try:
        return ZoneInfo(name)
    except (ZoneInfoNotFoundError, ValueError):
        return ZoneInfo(settings.TIME_ZONE)


def local_date(user, at=None):
    at = at or timezone.now()
    if timezone.is_naive(at):
        at = timezone.make_aware(at, user_tz(user))
    return at.astimezone(user_tz(user)).date()


def local_today(user):
    return local_date(user)


def week_monday(day):
    return day - timedelta(days=day.weekday())
