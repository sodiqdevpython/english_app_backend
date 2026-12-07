"""Profil, vaqt mintaqasi va mahalliy sana yordamchilari."""
from datetime import timedelta
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from django.conf import settings
from django.utils import timezone


def get_profile(user):
    from learning.models import UserProfile

    profile = getattr(user, "_learning_profile", None)
    if profile is None:
        profile, _ = UserProfile.objects.get_or_create(user=user)
        user._learning_profile = profile
    return profile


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
