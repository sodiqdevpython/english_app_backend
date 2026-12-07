"""Ilovaga qaytariladigan xatolar: har biri uchun kod va tushunarli o'zbekcha xabar."""
from rest_framework import exceptions, status
from rest_framework.response import Response
from rest_framework.views import exception_handler


class AppError(exceptions.APIException):
    code = "error"
    status_code = status.HTTP_400_BAD_REQUEST
    message = "Xatolik yuz berdi."

    def __init__(self, detail=None):
        super().__init__(detail or self.message, self.code)


class AudioTooLong(AppError):
    code = "audio_too_long"
    status_code = status.HTTP_413_REQUEST_ENTITY_TOO_LARGE
    message = "Audio juda uzun. Bitta gap {seconds} soniyadan oshmasligi kerak."

    def __init__(self, seconds=60):
        super().__init__(self.message.format(seconds=seconds))


class AudioTooShort(AppError):
    code = "audio_too_short"
    message = "Audio juda qisqa yoki bo'sh. Tugmani bosib turib gapiring."


class DailyLimitReached(AppError):
    code = "daily_limit_reached"
    status_code = status.HTTP_429_TOO_MANY_REQUESTS
    message = "Bugungi {minutes} daqiqalik limit tugadi. Ertaga yana davom ettiramiz!"

    def __init__(self, minutes=30):
        super().__init__(self.message.format(minutes=minutes))


class STTUnavailable(AppError):
    code = "stt_unavailable"
    status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    message = "Nutqni tanib olish xizmati vaqtincha ishlamayapti. Birozdan so'ng qayta yuboring."


class AIUnavailable(AppError):
    code = "ai_unavailable"
    status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    message = "AI suhbatdosh vaqtincha javob bera olmayapti. Birozdan so'ng qayta yuboring."


class ConversationClosed(AppError):
    code = "conversation_closed"
    status_code = status.HTTP_409_CONFLICT
    message = "Bu suhbat allaqachon tugagan."


class LiveUnavailable(AppError):
    code = "live_unavailable"
    status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    message = "Jonli suhbat rejimi hali ishga tushirilmagan."


class LiveNotAllowed(AppError):
    code = "live_not_allowed"
    status_code = status.HTTP_403_FORBIDDEN
    message = "Jonli suhbat rejimi faqat premium foydalanuvchilar uchun."


class LiveWrongMode(AppError):
    code = "live_wrong_mode"
    status_code = status.HTTP_400_BAD_REQUEST
    message = "Bu suhbat jonli (B) rejimda emas."


_DEFAULT_MESSAGES = {
    exceptions.NotAuthenticated: ("not_authenticated", "Iltimos, avval tizimga kiring."),
    exceptions.AuthenticationFailed: ("not_authenticated", "Kirish ma'lumotlari noto'g'ri yoki muddati o'tgan."),
    exceptions.PermissionDenied: ("permission_denied", "Bu amalga ruxsatingiz yo'q."),
    exceptions.NotFound: ("not_found", "So'ralgan ma'lumot topilmadi."),
    exceptions.Throttled: ("throttled", "Juda ko'p so'rov yuborildi. Biroz kuting."),
    exceptions.MethodNotAllowed: ("method_not_allowed", "Bu usul qo'llab-quvvatlanmaydi."),
    exceptions.UnsupportedMediaType: ("unsupported_media_type", "Fayl turi qo'llab-quvvatlanmaydi."),
    exceptions.ParseError: ("validation_error", "So'rov ma'lumotlari noto'g'ri."),
}


def api_exception_handler(exc, context):
    from django.http import Http404

    if isinstance(exc, Http404):
        exc = exceptions.NotFound()
    response = exception_handler(exc, context)
    if response is None:
        return None

    if isinstance(exc, AppError):
        response.data = {"code": exc.code, "detail": str(exc.detail)}
        return response

    for exc_class, (code, message) in _DEFAULT_MESSAGES.items():
        if isinstance(exc, exc_class):
            # simplejwt InvalidToken -> AuthenticationFailed
            response.data = {"code": code, "detail": message}
            return response

    if isinstance(exc, exceptions.ValidationError):
        response.data = {
            "code": "validation_error",
            "detail": "Ma'lumotlar noto'g'ri. Iltimos, tekshirib qayta yuboring.",
            "fields": exc.detail,
        }
        return response

    response.data = {"code": getattr(exc, "default_code", "error"), "detail": "Xatolik yuz berdi."}
    return response


def error_response(err: AppError):
    return Response({"code": err.code, "detail": str(err.detail)}, status=err.status_code)
