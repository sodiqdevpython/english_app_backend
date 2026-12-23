"""Shadowing API xatolari: `{"code", "detail"}` (speaking.errors.api_exception_handler orqali)."""
from rest_framework import status

from speaking.errors import AppError


class SessionFinished(AppError):
    code = "session_finished"
    status_code = status.HTTP_409_CONFLICT
    message = "Bu mashg'ulot allaqachon yakunlangan. Yangi mashg'ulot boshlang."
    message_en = "This session has already finished. Start a new one."


class InvalidLevel(AppError):
    code = "invalid_level"
    message = "Daraja noto'g'ri. Beginner, Intermediate yoki Advanced bo'lishi kerak."
    message_en = "Invalid level. It must be Beginner, Intermediate or Advanced."
