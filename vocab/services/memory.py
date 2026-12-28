"""Takrorlash zinapoyasi, so'z holati, darajasi va vaqt yorliqlari.

So'z birinchi marta o'rganilgan kuni mashq ichida bir necha marta uchraydi, keyin unutish egri chizig'iga mos
qat'iy oraliqlarda qaytadi: 1 → 2 → 4 → 7 → 15 → 30 → 60 kun. To'g'ri javob — bir pog'ona yuqoriga, xato — yana
1 kunga. `UserWord.recall_stability` — so'zning hozirgi oralig'i (kun); 0 — hali o'rganilmagan.
"""
import math
import zoneinfo
from datetime import datetime, time, timedelta

from django.core.cache import cache
from django.db.models import Q
from django.utils import timezone

from speaking.lang import plural, tr
from vocab.models import UserWord, VocabSettings

LADDER = (1, 2, 4, 7, 15, 30, 60)

STATUS_LEARNING, STATUS_DUE, STATUS_MASTERED = "learning", "due", "mastered"
POS_SHORT = {
    "noun": "noun", "verb": "verb", "adjective": "adj.", "adverb": "adv.", "phrasal verb": "phr. v.",
    "phrase": "phrase", "idiom": "idiom", "preposition": "prep.", "conjunction": "conj.", "pronoun": "pron.",
    "determiner": "det.", "interjection": "interj.",
}


# --- vaqt mintaqasi -----------------------------------------------------------------------------------------

def user_tz(user):
    name = None
    for attr in ("profile", "settings"):
        try:
            name = getattr(getattr(user, attr), "timezone", None)
        except Exception:
            name = None
        if name:
            break
    try:
        return zoneinfo.ZoneInfo(name) if name else timezone.get_default_timezone()
    except Exception:
        return timezone.get_default_timezone()


def end_of_today(user, now=None):
    tz = user_tz(user)
    now = now or timezone.now()
    local = now.astimezone(tz)
    return datetime.combine(local.date(), time.max).replace(tzinfo=tz)


def start_of_today(user, now=None):
    tz = user_tz(user)
    now = now or timezone.now()
    return datetime.combine(now.astimezone(tz).date(), time.min).replace(tzinfo=tz)


# --- zinapoya -----------------------------------------------------------------------------------------------

def next_interval(current: float) -> int:
    """Hozirgi oraliqdan keyingi pog'ona (kun); eng yuqorisida o'sha yerda qoladi."""
    for days in LADDER:
        if days > (current or 0):
            return days
    return LADDER[-1]


def stage(user_word: UserWord) -> int:
    """So'z zinapoyaning nechanchi pog'onasida: 0 — o'rganilmagan, 1 — «1 kun», ... 7 — «60 kun»."""
    current = user_word.recall_stability or 0
    return sum(1 for days in LADDER if days <= current)


def _save(user_word: UserWord, interval: float, due):
    user_word.recall_stability, user_word.next_due_at = float(interval), due
    UserWord.objects.filter(pk=user_word.pk).update(recall_stability=user_word.recall_stability,
                                                    next_due_at=user_word.next_due_at)


def mark_learned(user_word: UserWord, now=None) -> bool:
    """So'z bilan tanishildi: ertaga birinchi takror. Allaqachon rejada bo'lsa, tegilmaydi."""
    if user_word.next_due_at is not None:
        return False
    now = now or timezone.now()
    _save(user_word, LADDER[0], now + timedelta(days=LADDER[0]))
    return True


def apply_review(user_word: UserWord, ok: bool, now=None) -> int:
    """Takror natijasi: to'g'ri — keyingi pog'ona, xato — yana 1 kun. Yangi oraliqni (kun) qaytaradi."""
    now = now or timezone.now()
    interval = next_interval(user_word.recall_stability) if ok else LADDER[0]
    _save(user_word, interval, now + timedelta(days=interval))
    return interval


def credit_use(user_word: UserWord, now=None) -> bool:
    """So'z jonli nutqda (suhbatda) to'g'ri ishlatildi — bu ham eslash.

    Muddati kelgan so'z bir pog'ona ko'tariladi; muddati kelmagani joyida qoladi, faqat sanog'i bugundan qayta
    boshlanadi. Bir so'z kuniga bir marta hisobga olinadi; hali o'rganilmagan so'zga ta'sir qilmaydi.
    """
    if user_word.next_due_at is None:
        return False
    now = now or timezone.now()
    day = now.astimezone(user_tz(user_word.user)).date().isoformat()
    if not cache.add(f"vocab:used:{user_word.pk}:{day}", 1, timeout=36 * 3600):
        return False
    if user_word.next_due_at <= end_of_today(user_word.user, now):
        apply_review(user_word, True, now)
    else:
        interval = user_word.recall_stability or LADDER[0]
        _save(user_word, interval, max(user_word.next_due_at, now + timedelta(days=interval)))
    return True


# --- yorliqlar ----------------------------------------------------------------------------------------------

TODAY = ("bugun", "today")
TOMORROW = ("ertaga", "tomorrow")
TOMORROW_MORNING = ("ertaga ertalab", "tomorrow morning")


def _in_days(days: int) -> str:
    """«3 kundan so‘ng» / «in 3 days» — so'rov tilida (hafta, oy, yilga yaxlitlab)."""
    if days < 7:
        return tr(f"{days} kundan so‘ng", f"in {days} {plural(days, 'day')}")
    if days < 30:
        n = round(days / 7)
        return tr(f"{n} haftadan so‘ng", f"in {n} {plural(n, 'week')}")
    if days < 365:
        n = round(days / 30)
        return tr(f"{n} oydan so‘ng", f"in {n} {plural(n, 'month')}")
    n = round(days / 365)
    return tr(f"{n} yildan so‘ng", f"in {n} {plural(n, 'year')}")


def interval_label(days: float) -> str:
    """Oraliq (kun) → «ertaga», «4 kundan so‘ng», «2 haftadan so‘ng» ... (so'rov tilida)."""
    days = round(days)
    return tr(*TOMORROW) if days <= 1 else _in_days(days)


def due_label(due_at, user, now=None) -> str | None:
    """Keyingi takrorlash sanasi: «bugun», «ertaga», «2 kundan so‘ng» ..."""
    if due_at is None:
        return None
    now = now or timezone.now()
    tz = user_tz(user)
    days = (due_at.astimezone(tz).date() - now.astimezone(tz).date()).days
    if days <= 0:
        return tr(*TODAY)
    if days == 1:
        return tr(*TOMORROW)
    return _in_days(days)


# --- holat / daraja -----------------------------------------------------------------------------------------

def mastery_level(user_word: UserWord) -> int:
    """Ro'yxatdagi 4 ta nuqta: 0 — boshlanmagan, 1 — 1 kun, 2 — 2–4 kun, 3 — 7–15 kun, 4 — 30 kun va undan ko'p."""
    s = user_word.recall_stability or 0
    if s <= 0:
        return 0
    if s < 2:
        return 1
    if s < 7:
        return 2
    if s < 30:
        return 3
    return 4


def is_mastered(user_word: UserWord, cfg=None) -> bool:
    cfg = cfg or VocabSettings.load()
    return (user_word.recall_stability or 0) >= cfg.mastered_threshold_days


def word_status(user_word: UserWord, user, now=None, cfg=None) -> str:
    """due (takrorlash kerak) > mastered (o'zlashtirilgan) > learning (o'rganilmoqda)."""
    if user_word.next_due_at and user_word.next_due_at <= end_of_today(user, now):
        return STATUS_DUE
    if is_mastered(user_word, cfg):
        return STATUS_MASTERED
    return STATUS_LEARNING


def q_due(user, now=None):
    return Q(next_due_at__isnull=False, next_due_at__lte=end_of_today(user, now))


def q_mastered(cfg):
    return Q(recall_stability__gte=cfg.mastered_threshold_days)


def q_new():
    """Hali o'rganilmagan so'zlar (saqlangan, lekin takrorlash rejasiga kirmagan)."""
    return Q(next_due_at__isnull=True)


def introduced_today(user, now=None) -> int:
    return UserWord.objects.filter(user=user, introduced_at__gte=start_of_today(user, now)).count()


def daily_new_words(user, cfg=None) -> int:
    """Kuniga nechta yangi so'z: foydalanuvchi profilda tanlagani, bo'lmasa umumiy sozlama."""
    try:
        own = getattr(user.profile, "vocab_new_per_day", None)
    except Exception:
        own = None
    return own or (cfg or VocabSettings.load()).new_words_per_day


def new_quota_left(user, cfg=None, now=None) -> int:
    return max(daily_new_words(user, cfg) - introduced_today(user, now), 0)


def estimate_minutes(words: int, cfg=None) -> int:
    cfg = cfg or VocabSettings.load()
    return math.ceil(words * cfg.seconds_per_word / 60) if words else 0


def utc_iso(dt):
    if dt is None:
        return None
    return dt.astimezone(zoneinfo.ZoneInfo("UTC")).isoformat().replace("+00:00", "Z")
