"""Telegram orqali ro'yxatdan o'tish validatsiyasi."""
import unicodedata

from rest_framework import serializers

from accounts.services import names
from learning.serializers import MeUpdateSerializer, SettingsUpdateSerializer
from speaking.lang import tr


def username_taken_text():
    return tr("Bu foydalanuvchi nomi band.", "This username is taken.")


class NameSerializer(serializers.Serializer):
    # Bo'sh / berilmagan qiymat ham validate_* ga tushadi — xabar bir xil va ikki tilda bo'lishi uchun
    first_name = serializers.CharField(required=False, allow_blank=True, allow_null=True, default="")
    username = serializers.CharField(required=False, allow_blank=True, allow_null=True, default="")

    def validate_first_name(self, value):
        name = unicodedata.normalize("NFC", value or "").strip()
        if name and not names.is_letters_only(name):
            raise serializers.ValidationError(tr("Ism faqat harflardan iborat bo'lishi kerak.",
                                                 "A name can contain letters only."))
        if not names.FIRST_NAME_MIN <= len(name) <= names.FIRST_NAME_MAX:
            raise serializers.ValidationError(tr("Ism 2–30 ta harfdan iborat bo'lishi kerak.",
                                                 "A name must be 2–30 letters long."))
        return name

    def validate_username(self, value):
        username = (value or "").strip().removeprefix("@")
        if not names.is_valid_username(username):
            raise serializers.ValidationError(tr(
                "Foydalanuvchi nomi 3–30 belgi: lotin harflari, raqamlar va _; harf bilan boshlanadi.",
                "A username is 3–30 characters: Latin letters, digits and _, starting with a letter."))
        if names.username_taken(username):
            raise serializers.ValidationError(username_taken_text())
        return username


class TelegramRegisterSerializer(NameSerializer, MeUpdateSerializer, SettingsUpdateSerializer):
    """Ism/username + profil maydonlari (`/me` va `/me/settings` dagi qoidalarning o'zi)."""

    playback_speed_default = None  # ro'yxatdan o'tishda so'ralmaydi
    subtitles_default = None
