"""Telegram bot kodi orqali kirish va ro'yxatdan o'tish (docs/API_auth.md)."""
import hmac
import logging
import re

from django.conf import settings
from rest_framework import serializers as drf_serializers
from rest_framework import status
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle, SimpleRateThrottle
from rest_framework.views import APIView

from accounts import errors
from accounts.serializers import NameSerializer, TelegramRegisterSerializer, username_taken_text
from accounts.services import bot, codes, limits, names, removal, signup
from learning.serializers import me_data

logger = logging.getLogger(__name__)


class CodeAttemptThrottle(SimpleRateThrottle):
    """Kod kiritish urinishlari: kirgan foydalanuvchi — id bo'yicha, qolganlar — IP bo'yicha (o'z hisoblagichi)."""

    scope = "telegram_code"

    def get_rate(self):
        return f"{settings.LOGIN_CODE_ATTEMPTS_PER_MINUTE}/min"

    def get_cache_key(self, request, view):
        user = request.user
        ident = f"user-{user.pk}" if user and user.is_authenticated else f"ip-{self.get_ident(request)}"
        return self.cache_format % {"scope": self.scope, "ident": ident}


class PublicView(APIView):
    """Kirishdan oldingi so'rovlar: ilovada qolib ketgan eski token (sarlavhada) xalaqit bermasin."""

    authentication_classes = []
    permission_classes = [AllowAny]


class TelegramWebhookView(PublicView):
    throttle_classes = []

    def post(self, request):
        expected = settings.TELEGRAM_WEBHOOK_SECRET
        given = request.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
        if not expected or not hmac.compare_digest(given.encode(), expected.encode()):
            raise PermissionDenied
        try:
            reply = bot.handle_update(request.data)
        except Exception:  # 200 bo'lmasa Telegram shu xabarni qayta-qayta yuboraveradi
            logger.exception("Telegram webhook xatosi")
            reply = None
        # Javob matni webhook javobining o'zida ketadi — Telegram'ga alohida so'rov kerak emas
        return Response({"method": "sendMessage", **reply} if reply else None)


def _submitted_code(request) -> str:
    """Yuborilgan 6 xonali kod (bo'shliqlarsiz); boshqa ko'rinishdagi qiymat — `invalid_code`."""
    raw = request.data.get("code") if hasattr(request.data, "get") else None
    code = re.sub(r"\s+", "", raw) if isinstance(raw, str) else ""
    if not re.fullmatch(r"[0-9]{6}", code):
        raise errors.InvalidCode
    return code


def _redeem_or_fail(code):
    row = codes.redeem(code)
    if row is None:
        limits.record_failure()
        raise errors.InvalidCode
    return row


class TelegramVerifyView(PublicView):
    throttle_classes = [CodeAttemptThrottle]

    def post(self, request):
        limits.check_failure_cap()
        code = _submitted_code(request)
        if codes.is_test_code(code):
            return Response({"status": "ok", **signup.tokens_for(signup.test_user())})
        row = _redeem_or_fail(code)
        account = signup.account_for(row.telegram_id)
        if account:
            return Response({"status": "ok", **signup.tokens_for(account.user)})
        return Response({
            "status": "register",
            "register_token": signup.make_register_token(row),
            "first_name": names.suggest_first_name(row.first_name),
            "username": names.suggest_username(row.username, row.first_name),
        })


def _register_token(request) -> dict:
    return signup.read_register_token(request.data.get("register_token") if hasattr(request.data, "get") else None)


class TelegramCheckView(PublicView):
    """Ro'yxatdan o'tishning birinchi qadami: faqat ism va username'ni tekshiradi, hech narsa yaratmaydi."""

    throttle_classes = [AnonRateThrottle]

    def post(self, request):
        _register_token(request)
        NameSerializer(data=request.data).is_valid(raise_exception=True)
        return Response({"ok": True})


class TelegramRegisterView(PublicView):
    throttle_classes = [AnonRateThrottle]

    def post(self, request):
        telegram = _register_token(request)
        account = signup.account_for(telegram["id"])
        if account:  # qayta yuborilgan so'rov: username endi «band», shuning uchun validatsiyadan oldin
            user = account.user
        else:
            serializer = TelegramRegisterSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            try:
                user = signup.register(telegram, serializer.validated_data)
            except signup.UsernameTaken:
                raise drf_serializers.ValidationError({"username": [username_taken_text()]}) from None
        return Response(signup.tokens_for(user), status=status.HTTP_201_CREATED)


class TelegramLinkView(APIView):
    """Eski parolli akkauntga Telegram ulash (kirgan foydalanuvchi uchun)."""

    throttle_classes = [CodeAttemptThrottle]

    def post(self, request):
        limits.check_failure_cap()
        signup.ensure_not_linked(request.user)
        code = _submitted_code(request)
        if codes.is_test_code(code):  # sinov kodi hech kimning Telegrami emas
            limits.record_failure()
            raise errors.InvalidCode
        signup.link(request.user, _redeem_or_fail(code))
        return Response(me_data(request.user))


class AccountView(APIView):
    """Kirgan foydalanuvchi o'z hisobini butunlay o'chiradi (ilova: Profil → Hisobni o'chirish)."""

    def delete(self, request):
        if request.user.is_staff or request.user.is_superuser:
            raise errors.StaffAccount
        removal.delete_account(request.user)
        return Response(status=status.HTTP_204_NO_CONTENT)
