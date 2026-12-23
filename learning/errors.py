"""learning ilovasi xatolari: {"code", "detail"} (speaking.errors.api_exception_handler formatlaydi)."""
from rest_framework import status

from speaking.errors import AppError


class LevelLocked(AppError):
    code = "level_locked"
    status_code = status.HTTP_409_CONFLICT
    message = "Darajani 24 soatda bir marta o'zgartirish mumkin."
    message_en = "You can change your level once every 24 hours."


class LessonLocked(AppError):
    code = "lesson_locked"
    status_code = status.HTTP_403_FORBIDDEN
    message = "Bu dars hozircha yopiq. Avval oldingi darsdagi barcha majburiy topshiriqlarni bajaring."
    message_en = "This lesson is still locked. First complete all the required tasks of the previous lesson."


class AttemptFinished(AppError):
    code = "attempt_finished"
    status_code = status.HTTP_409_CONFLICT
    message = "Bu urinish allaqachon yakunlangan. Yangi urinish boshlang."
    message_en = "This attempt has already finished. Start a new one."


class InvalidQuestion(AppError):
    code = "invalid_question"
    message = "Bu savol ushbu topshiriqqa tegishli emas."
    message_en = "This question doesn’t belong to this task."


class RevealNotAllowed(AppError):
    code = "reveal_not_allowed"
    message = "Javobni ko‘rsatish faqat bo‘sh joyni to‘ldirish savollarida mavjud."
    message_en = "Showing the answer is only available for fill-in-the-gap questions."


class AlreadyAnswered(AppError):
    code = "already_answered"
    status_code = status.HTTP_409_CONFLICT
    message = "Bu savolga allaqachon to‘g‘ri javob berilgan."
    message_en = "This question has already been answered correctly."


class TasksRequired(AppError):
    code = "tasks_required"
    message = "Bu darsni yakunlash uchun uning majburiy topshiriqlarini bajaring."
    message_en = "Complete this lesson’s required tasks to finish it."
