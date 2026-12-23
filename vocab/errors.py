"""Lug'at moduli xatolari ({"code", "detail"} — speaking.errors.api_exception_handler formatida)."""
from rest_framework import status

from speaking.errors import AppError
from speaking.lang import tr


class WordNotFound(AppError):
    code = "word_not_found"
    status_code = status.HTTP_404_NOT_FOUND
    message = "Bu so‘z lug‘atingizda topilmadi."
    message_en = "This word was not found in your vocabulary."


class NothingToReview(AppError):
    code = "nothing_to_review"
    status_code = status.HTTP_409_CONFLICT
    message = "Hozircha takrorlash uchun so‘z yo‘q. Yangi so‘z qo‘shing yoki keyinroq qayting."
    message_en = "There are no words to review right now. Add new words or come back later."


class InvalidResult(AppError):
    code = "invalid_result"
    message = "Natija ma’lumotlari noto‘g‘ri."
    message_en = "The result data is invalid."


class SessionClosed(AppError):
    code = "session_closed"
    status_code = status.HTTP_409_CONFLICT
    message = "Bu mashq allaqachon yakunlangan."
    message_en = "This practice has already finished."


class CheckNotSupported(AppError):
    code = "check_not_supported"
    message = "Bu qadam uchun javobni tekshirib bo‘lmaydi."
    message_en = "The answer can’t be checked for this step."


class InvalidQuery(AppError):
    code = "invalid_query"
    message = "Inglizcha so‘z yoki qisqa ibora kiriting (lotin harflarida, 40 belgigacha)."
    message_en = "Enter an English word or a short phrase (Latin letters, up to 40 characters)."


class GenerationLimit(AppError):
    code = "generation_limit"
    status_code = status.HTTP_429_TOO_MANY_REQUESTS
    message = "Bugun AI bilan yaratish limiti tugadi. Ertaga yana urinib ko‘ring."
    message_en = "You’ve reached today’s limit for creating with AI. Try again tomorrow."


class DisambiguationUnavailable(AppError):
    code = "ai_unavailable"
    status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    message = "Ma’noni hozir aniqlab bo‘lmadi. Lug‘atdan ma’noni o‘zingiz tanlang yoki birozdan so‘ng qayta urining."
    message_en = ("The meaning couldn’t be worked out right now. Choose the meaning from the dictionary yourself or "
                  "try again in a moment.")


class NoSpeech(AppError):
    code = "no_speech"
    status_code = status.HTTP_422_UNPROCESSABLE_ENTITY
    message = "Ovozingiz eshitilmadi. Mikrofonga yaqinroq gapirib, qayta urinib ko‘ring."
    message_en = "We couldn’t hear you. Speak closer to the microphone and try again."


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
GENERATION_ERRORS_EN = {
    "not_a_word": "No such English word was found. Check the spelling and try again.",
    "ai_unavailable": "The AI service isn’t responding right now. Your word and context are saved — try again in "
                      "a moment.",
    "ai_timeout": "The AI took too long to answer. Your word and context are saved — try again.",
    "ai_refused": "Content couldn’t be created for this word.",
    "failed": "It couldn’t be created. Your word and context are saved — try again.",
}


def generation_error(code) -> str:
    """Generatsiya xatosi matni so'rov tilida (noma'lum kod — umumiy «failed»)."""
    code = code if code in GENERATION_ERRORS else "failed"
    return tr(GENERATION_ERRORS[code], GENERATION_ERRORS_EN[code])
