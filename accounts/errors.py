"""accounts ilovasi xatolari: {"code", "detail"} (speaking.errors.api_exception_handler formatlaydi)."""
from rest_framework import status

from speaking.errors import AppError


class InvalidCode(AppError):
    code = "invalid_code"
    message = "Kod noto'g'ri yoki muddati o'tgan. Botdan yangi kod oling."
    message_en = "The code is wrong or has expired. Get a new one from the bot."


class RegisterExpired(AppError):
    code = "register_expired"
    message = "Ro'yxatdan o'tish vaqti tugadi. Botdan yangi kod oling."
    message_en = "Sign-up timed out. Get a new code from the bot."


class TelegramTaken(AppError):
    code = "telegram_taken"
    status_code = status.HTTP_409_CONFLICT
    message = "Bu Telegram boshqa akkauntga ulangan."
    message_en = "This Telegram is already connected to another account."


class AlreadyLinked(AppError):
    code = "already_linked"
    status_code = status.HTTP_409_CONFLICT
    message = "Akkauntingizga Telegram allaqachon ulangan."
    message_en = "Your account already has a Telegram connected."


class StaffAccount(AppError):
    code = "staff_account"
    status_code = status.HTTP_403_FORBIDDEN
    message = "Boshqaruvchi hisobi ilovadan o'chirilmaydi."
    message_en = "An administrator account cannot be deleted from the app."
