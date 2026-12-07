"""Lug'at moduli xatolari ({"code", "detail"} — speaking.errors.api_exception_handler formatida)."""
from rest_framework import status

from speaking.errors import AppError


class WordNotFound(AppError):
    code = "word_not_found"
    status_code = status.HTTP_404_NOT_FOUND
    message = "Bu so‘z lug‘atingizda topilmadi."


class NothingToReview(AppError):
    code = "nothing_to_review"
    status_code = status.HTTP_409_CONFLICT
    message = "Hozircha takrorlash uchun so‘z yo‘q. Yangi so‘z qo‘shing yoki keyinroq qayting."


class InvalidResult(AppError):
    code = "invalid_result"
    message = "Natija ma’lumotlari noto‘g‘ri."


class SessionClosed(AppError):
    code = "session_closed"
    status_code = status.HTTP_409_CONFLICT
    message = "Bu mashq allaqachon yakunlangan."


class CheckNotSupported(AppError):
    code = "check_not_supported"
    message = "Bu qadam uchun javobni tekshirib bo‘lmaydi."


class InvalidQuery(AppError):
    code = "invalid_query"
    message = "Inglizcha so‘z yoki qisqa ibora kiriting (lotin harflarida, 40 belgigacha)."


class GenerationLimit(AppError):
    code = "generation_limit"
    status_code = status.HTTP_429_TOO_MANY_REQUESTS
    message = "Bugun AI bilan yaratish limiti tugadi. Ertaga yana urinib ko‘ring."


class DisambiguationUnavailable(AppError):
    code = "ai_unavailable"
    status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    message = "Ma’noni hozir aniqlab bo‘lmadi. Lug‘atdan ma’noni o‘zingiz tanlang yoki birozdan so‘ng qayta urining."


class NoSpeech(AppError):
    code = "no_speech"
    status_code = status.HTTP_422_UNPROCESSABLE_ENTITY
    message = "Ovozingiz eshitilmadi. Mikrofonga yaqinroq gapirib, qayta urinib ko‘ring."


# Generatsiya vazifasi xatolari: kod -> o'zbekcha xabar (GET /dictionary/generate/{id} -> error.message_uz)
GENERATION_ERRORS = {
    "not_a_word": "Bunday inglizcha so‘z topilmadi. Yozilishini tekshirib, qayta urinib ko‘ring.",
    "ai_unavailable": "AI xizmati vaqtincha javob bermayapti. Kiritgan so‘zingiz va kontekst saqlanib qoldi — "
                      "birozdan so‘ng qayta urinib ko‘ring.",
    "ai_timeout": "AI javobi juda uzoq cho‘zildi. Kiritgan so‘zingiz va kontekst saqlanib qoldi — qayta urinib "
                  "ko‘ring.",
    "ai_refused": "Bu so‘z uchun kontent yaratib bo‘lmadi.",
    "failed": "Yaratib bo‘lmadi. Kiritgan so‘zingiz va kontekst saqlanib qoldi — qayta urinib ko‘ring.",
}
