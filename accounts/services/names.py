"""Ism va username qoidalari hamda Telegram ma'lumotidan taklif tayyorlash."""
import re
import secrets
import unicodedata

from django.contrib.auth import get_user_model

FIRST_NAME_MIN, FIRST_NAME_MAX = 2, 30
USERNAME_MAX = 30
APOSTROPHES = "'’ʻʼ`"
USERNAME_RE = re.compile(r"[A-Za-z][A-Za-z0-9_]{2,29}")


def is_letters_only(name: str) -> bool:
    """Faqat harflar (istalgan alifbo); o'zbekcha tutuq belgilari — faqat so'z ichida."""
    if not name or name[0] in APOSTROPHES or name[-1] in APOSTROPHES:
        return False
    return all(ch.isalpha() or ch in APOSTROPHES for ch in name)


def is_valid_username(username: str) -> bool:
    return bool(USERNAME_RE.fullmatch(username))


def username_taken(username: str) -> bool:
    return get_user_model().objects.filter(username__iexact=username).exists()


def suggest_first_name(raw: str) -> str:
    """Telegramdagi ismning birinchi yaroqli so'zi: «🔥 Ali77 Valiyev» -> «Ali». Yaroqlisi bo'lmasa — bo'sh."""
    for word in unicodedata.normalize("NFC", raw or "").split():
        letters = "".join(ch for ch in word if ch.isalpha() or ch in APOSTROPHES)
        name = letters.strip(APOSTROPHES)[:FIRST_NAME_MAX].strip(APOSTROPHES)
        if len(name) >= FIRST_NAME_MIN:
            return name
    return ""


def free_username(base: str) -> str:
    """`base` band bo'lsa — birinchi bo'sh variant: base2, base3, … (30 belgidan oshmaydi)."""
    if not username_taken(base):
        return base
    n = 2
    while True:
        candidate = f"{base[:USERNAME_MAX - len(str(n))]}{n}"
        if not username_taken(candidate):
            return candidate
        n += 1


def suggest_username(telegram_username: str, first_name: str) -> str:
    base = (telegram_username or "").strip().lstrip("@")[:USERNAME_MAX]
    if is_valid_username(base):
        return free_username(base)
    plain = unicodedata.normalize("NFKD", first_name or "")
    base = "".join(ch for ch in plain if ch.isascii() and ch.isalpha()).lower()[:USERNAME_MAX]
    if is_valid_username(base):
        return free_username(base)
    return free_username(f"user{secrets.randbelow(900_000) + 100_000}")
