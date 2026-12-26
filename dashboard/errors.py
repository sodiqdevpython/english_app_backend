from rest_framework import status

from speaking.errors import AppError


class LoginFailed(AppError):
    code = "login_failed"
    status_code = status.HTTP_400_BAD_REQUEST
    message = "Login yoki parol noto'g'ri."
    message_en = "Wrong username or password."


class NotStaff(AppError):
    code = "not_staff"
    status_code = status.HTTP_403_FORBIDDEN
    message = "Bu akkauntda boshqaruv paneliga kirish huquqi yo'q."
    message_en = "This account has no access to the dashboard."


class Conflict(AppError):
    code = "conflict"
    status_code = status.HTTP_409_CONFLICT
    message = "Bu yozuvga boshqa ma'lumotlar bog'langan, shuning uchun o'chirib bo'lmaydi."
    message_en = "Other records depend on this one, so it cannot be deleted."


class BadAction(AppError):
    code = "bad_action"
    message = "Bu amalni bajarib bo'lmadi."
    message_en = "This action could not be completed."
