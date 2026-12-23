"""Ilovaga qaytariladigan xatolar: har biri uchun kod va tushunarli xabar — so'rov tilida (speaking.lang):
o'zbekcha (`message`) yoki inglizcha (`message_en`)."""
from rest_framework import exceptions, status
from rest_framework.response import Response
from rest_framework.views import exception_handler

from .lang import tr


class AppError(exceptions.APIException):
    code = "error"
    status_code = status.HTTP_400_BAD_REQUEST
    message = "Xatolik yuz berdi."
    message_en = "Something went wrong."

    def __init__(self, detail=None):
        super().__init__(detail or self.text(), self.code)

    @classmethod
    def text(cls) -> str:
        """Xabar so'rov tilida."""
        return tr(cls.message, cls.message_en)


class AudioTooLong(AppError):
    code = "audio_too_long"
    status_code = status.HTTP_413_REQUEST_ENTITY_TOO_LARGE
    message = "Audio juda uzun. Bitta gap {seconds} soniyadan oshmasligi kerak."
    message_en = "The audio is too long. One answer can be at most {seconds} seconds."

    def __init__(self, seconds=60):
        super().__init__(self.text().format(seconds=seconds))


class AudioTooShort(AppError):
    code = "audio_too_short"
    message = "Audio juda qisqa yoki bo'sh. Tugmani bosib turib gapiring."
    message_en = "The audio is too short or empty. Hold the button while you speak."


class DailyLimitReached(AppError):
    code = "daily_limit_reached"
    status_code = status.HTTP_429_TOO_MANY_REQUESTS
    message = "Bugungi {minutes} daqiqalik limit tugadi. Ertaga yana davom ettiramiz!"
    message_en = "You’ve used today’s {minutes}-minute limit. Let’s continue tomorrow!"

    def __init__(self, minutes=30):
        super().__init__(self.text().format(minutes=minutes))


class STTUnavailable(AppError):
    code = "stt_unavailable"
    status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    message = "Nutqni tanib olish xizmati vaqtincha ishlamayapti. Birozdan so'ng qayta yuboring."
    message_en = "Speech recognition is temporarily unavailable. Please send it again in a moment."


class AIUnavailable(AppError):
    code = "ai_unavailable"
    status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    message = "AI suhbatdosh vaqtincha javob bera olmayapti. Birozdan so'ng qayta yuboring."
    message_en = "The AI can’t answer right now. Please send it again in a moment."


class ConversationClosed(AppError):
    code = "conversation_closed"
    status_code = status.HTTP_409_CONFLICT
    message = "Bu suhbat allaqachon tugagan."
    message_en = "This conversation has already ended."


class LiveUnavailable(AppError):
    code = "live_unavailable"
    status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    message = "Jonli suhbat rejimi hali ishga tushirilmagan."
    message_en = "Live conversation mode is not available yet."


class LiveNotAllowed(AppError):
    code = "live_not_allowed"
    status_code = status.HTTP_403_FORBIDDEN
    message = "Jonli suhbat rejimi faqat premium foydalanuvchilar uchun."
    message_en = "Live conversation mode is for premium users only."


class LiveWrongMode(AppError):
    code = "live_wrong_mode"
    status_code = status.HTTP_400_BAD_REQUEST
    message = "Bu suhbat jonli (B) rejimda emas."
    message_en = "This conversation is not in live (B) mode."


# xato turi -> (kod, o'zbekcha xabar, inglizcha xabar)
_DEFAULT_MESSAGES = {
    exceptions.NotAuthenticated: ("not_authenticated", "Iltimos, avval tizimga kiring.", "Please log in first."),
    exceptions.AuthenticationFailed: ("not_authenticated", "Kirish ma'lumotlari noto'g'ri yoki muddati o'tgan.",
                                      "Your login details are wrong or have expired."),
    exceptions.PermissionDenied: ("permission_denied", "Bu amalga ruxsatingiz yo'q.",
                                  "You don’t have permission to do this."),
    exceptions.NotFound: ("not_found", "So'ralgan ma'lumot topilmadi.", "The requested item was not found."),
    exceptions.Throttled: ("throttled", "Juda ko'p so'rov yuborildi. Biroz kuting.",
                           "Too many requests. Please wait a moment."),
    exceptions.MethodNotAllowed: ("method_not_allowed", "Bu usul qo'llab-quvvatlanmaydi.",
                                  "This method is not supported."),
    exceptions.UnsupportedMediaType: ("unsupported_media_type", "Fayl turi qo'llab-quvvatlanmaydi.",
                                      "This file type is not supported."),
    exceptions.ParseError: ("validation_error", "So'rov ma'lumotlari noto'g'ri.", "The request data is invalid."),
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

    for exc_class, (code, message, message_en) in _DEFAULT_MESSAGES.items():
        if isinstance(exc, exc_class):
            # simplejwt InvalidToken -> AuthenticationFailed
            response.data = {"code": code, "detail": tr(message, message_en)}
            return response

    if isinstance(exc, exceptions.ValidationError):
        response.data = {
            "code": "validation_error",
            "detail": tr("Ma'lumotlar noto'g'ri. Iltimos, tekshirib qayta yuboring.",
                         "The data is invalid. Please check it and send again."),
            "fields": exc.detail,
        }
        return response

    response.data = {"code": getattr(exc, "default_code", "error"), "detail": AppError.text()}
    return response


def error_response(err: AppError):
    return Response({"code": err.code, "detail": str(err.detail)}, status=err.status_code)
