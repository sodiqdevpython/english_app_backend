"""learning ilovasi xatolari: {"code", "detail"} (speaking.errors.api_exception_handler formatlaydi)."""
from rest_framework import status

from speaking.errors import AppError


class LessonLocked(AppError):
    code = "lesson_locked"
    status_code = status.HTTP_403_FORBIDDEN
    message = "Bu dars hozircha yopiq. Avval oldingi darsdagi barcha majburiy topshiriqlarni bajaring."


class AttemptFinished(AppError):
    code = "attempt_finished"
    status_code = status.HTTP_409_CONFLICT
    message = "Bu urinish allaqachon yakunlangan. Yangi urinish boshlang."


class InvalidQuestion(AppError):
    code = "invalid_question"
    message = "Bu savol ushbu topshiriqqa tegishli emas."


class RevealNotAllowed(AppError):
    code = "reveal_not_allowed"
    message = "Javobni ko‘rsatish faqat bo‘sh joyni to‘ldirish savollarida mavjud."


class AlreadyAnswered(AppError):
    code = "already_answered"
    status_code = status.HTTP_409_CONFLICT
    message = "Bu savolga allaqachon to‘g‘ri javob berilgan."


class TasksRequired(AppError):
    code = "tasks_required"
    message = "Bu darsni yakunlash uchun uning majburiy topshiriqlarini bajaring."
