"""Hisobni o'chirish (Google Play talabi): foydalanuvchi va unga tegishli hamma narsa butunlay o'chadi.

Bazadagi yozuvlar User'ga CASCADE bilan bog'langan (profil, Telegram, suhbatlar va natijalari, lug'at, darslardagi
o'sish, qurilmalar). Yagona istisno — xarajat yozuvlari: ular egasiz (user = NULL) qoladi, ichida matn yo'q.
"""
from django.db import transaction

from speaking.models import Turn


def delete_account(user) -> None:
    with transaction.atomic():
        # Fayllar bazadagi yozuv bilan birga o'chmaydi: eski ilovalar yuborgan ovozlar.
        for turn in Turn.objects.filter(conversation__user=user).exclude(audio="").exclude(audio__isnull=True):
            turn.audio.delete(save=False)
        user.delete()
