"""Telegram akkaunt bo'yicha kirish, ro'yxatdan o'tish va eski akkauntga ulash."""
from django.contrib.auth import get_user_model
from django.core import signing
from django.db import IntegrityError, transaction
from rest_framework.exceptions import PermissionDenied
from rest_framework_simplejwt.tokens import RefreshToken

from accounts import errors
from accounts.models import TelegramAccount
from accounts.services import names
from learning.services.profile import get_profile

User = get_user_model()

REGISTER_SALT = "accounts.telegram.register"
REGISTER_MAX_AGE = 30 * 60
TEST_TELEGRAM_ID = -1
PROFILE_FIELDS = ("level", "daily_goal_minutes", "interests", "timezone", "vocab_new_per_day",
                  "vocab_reminder_enabled", "vocab_reminder_time")


class UsernameTaken(Exception):
    """Username tekshiruvdan keyin, saqlashdan oldin band bo'lib qoldi."""


def tokens_for(user) -> dict:
    if not user.is_active:  # admin o'chirib qo'ygan akkaunt
        raise PermissionDenied
    refresh = RefreshToken.for_user(user)
    return {"access": str(refresh.access_token), "refresh": str(refresh)}


def account_for(telegram_id):
    return TelegramAccount.objects.select_related("user").filter(telegram_id=telegram_id).first()


def make_register_token(login_code) -> str:
    return signing.dumps({"id": login_code.telegram_id, "username": login_code.username,
                          "first_name": login_code.first_name}, salt=REGISTER_SALT)


def read_register_token(token) -> dict:
    if not isinstance(token, str):
        raise errors.RegisterExpired
    try:
        return signing.loads(token, salt=REGISTER_SALT, max_age=REGISTER_MAX_AGE)
    except signing.BadSignature:  # muddati o'tgani (SignatureExpired) ham shu yerda
        raise errors.RegisterExpired from None


def test_user():
    """TEST_LOGIN_CODE bilan kiriladigan doimiy sinov akkaunti (birinchi kirishda yaratiladi)."""
    account = account_for(TEST_TELEGRAM_ID)
    if account is None:
        try:
            with transaction.atomic():
                user = _create_user(names.free_username("tester"), "Tester")
                account = TelegramAccount.objects.create(user=user, telegram_id=TEST_TELEGRAM_ID)
        except IntegrityError:  # ayni paytda boshqa so'rov yaratdi
            account = TelegramAccount.objects.select_related("user").get(telegram_id=TEST_TELEGRAM_ID)
    return account.user


def _create_user(username, first_name):
    # parol berilmaydi -> yaroqsiz parol: bu akkauntga faqat Telegram orqali kiriladi
    return User.objects.create_user(username=username, first_name=first_name)


def register(telegram: dict, data: dict):
    """User + profil + TelegramAccount bitta tranzaksiyada. Bu yerdagi daraja 24 soatlik qulfni boshlamaydi."""
    try:
        with transaction.atomic():
            user = _create_user(data["username"], data["first_name"])
            profile = get_profile(user)  # signal yaratgan
            changed = [f for f in PROFILE_FIELDS if f in data]
            for field in changed:
                setattr(profile, field, data[field])
            if changed:
                profile.save(update_fields=changed + ["updated_at"])
            TelegramAccount.objects.create(user=user, telegram_id=telegram["id"], username=telegram["username"],
                                           first_name=telegram["first_name"])
            return user
    except IntegrityError:
        account = account_for(telegram["id"])
        if account:  # tugma ikki marta bosilgan
            return account.user
        raise UsernameTaken from None


def ensure_not_linked(user):
    if TelegramAccount.objects.filter(user=user).exists():
        raise errors.AlreadyLinked


def link(user, login_code):
    """Eski (parolli) akkauntga Telegram ulash."""
    try:
        with transaction.atomic():
            TelegramAccount.objects.create(user=user, telegram_id=login_code.telegram_id,
                                           username=login_code.username, first_name=login_code.first_name)
    except IntegrityError:
        ensure_not_linked(user)
        raise errors.TelegramTaken from None
