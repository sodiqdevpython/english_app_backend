"""Ikki FSRS yo'nalishi (recognition / recall), so'z holati, darajasi va o'zbekcha vaqt yorliqlari."""
import math
import zoneinfo
from datetime import datetime, time, timedelta

from django.db.models import Q
from django.utils import timezone

from speaking.lang import plural, tr
from vocab.models import MemoryTrack, UserWord, VocabSettings

from . import fsrs

# Mashq ichida qayta berish (requeue) qisqa muddatli takror vazifasini bajaradi, shuning uchun FSRS daqiqalik
# o'rganish qadamlarisiz ishlatiladi: birinchi bahodan keyin so'z kamida ertaga qaytadi.
APP_STEPS = dict(learning_steps=(), relearning_steps=())

RECOGNITION = MemoryTrack.Track.RECOGNITION
RECALL = MemoryTrack.Track.RECALL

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


# --- FSRS <-> model -----------------------------------------------------------------------------------------

def to_card(track: MemoryTrack) -> fsrs.CardState:
    return fsrs.CardState(state=track.state, step=track.step, stability=track.stability, difficulty=track.difficulty,
                          due=track.due_at, last_review=track.last_review_at, reps=track.reps, lapses=track.lapses)


def ensure_tracks(user_word: UserWord) -> dict:
    tracks = {t.track: t for t in user_word.tracks.all()}
    for name in (RECOGNITION, RECALL):
        if name not in tracks:
            tracks[name], _ = MemoryTrack.objects.get_or_create(user_word=user_word, track=name)
    return tracks


def refresh_denormalized(user_word: UserWord, tracks: dict | None = None):
    tracks = tracks or ensure_tracks(user_word)
    dues = [t.due_at for t in tracks.values() if t.due_at]
    user_word.next_due_at = min(dues) if dues else None
    user_word.recall_stability = (tracks[RECALL].stability or 0) if tracks[RECALL].reps else 0
    UserWord.objects.filter(pk=user_word.pk).update(next_due_at=user_word.next_due_at,
                                                    recall_stability=user_word.recall_stability)


def apply_rating(user_word: UserWord, track_name: str, rating: int, now=None, cfg=None) -> MemoryTrack:
    """Bahoni yo'nalishga qo'llaydi. Birinchi recognition bahosidan keyin recall yo'nalishi ham rejalashtiriladi."""
    now = now or timezone.now()
    cfg = cfg or VocabSettings.load()
    tracks = ensure_tracks(user_word)
    track = tracks[track_name]
    card, _interval = fsrs.review(to_card(track), rating, now, cfg.desired_retention, **APP_STEPS)
    track.state, track.step = card.state, card.step
    track.stability, track.difficulty = card.stability, card.difficulty
    track.due_at, track.last_review_at = card.due, card.last_review
    track.reps, track.lapses = card.reps, card.lapses
    track.save()
    other = tracks[RECALL]
    if track_name == RECOGNITION and other.reps == 0 and other.due_at is None:
        # Mustaqil eslashga birinchi urinish so'z keyingi safar qaytganda bo'ladi.
        other.due_at = max(card.due, now + timedelta(hours=1))
        other.save(update_fields=["due_at"])
    refresh_denormalized(user_word, tracks)
    return track


def override_interval(user_word: UserWord, track_name: str, days: int, now=None) -> None:
    """Foydalanuvchi «keyingi takrorlash»ni o'zi tanladi: so'z aynan shu kundan keyin qaytadi.

    Baholangan yo'nalishning barqarorligi ham shu muddatga tenglashtiriladi (90% eslash ehtimolida oraliq ≈
    barqarorlik), shunda FSRS keyingi oraliqlarni shu nuqtadan davom ettiradi. Ikkinchi yo'nalish so'zni bundan
    oldin qaytarmasligi uchun kamida shu kunga suriladi.
    """
    now = now or timezone.now()
    tracks = ensure_tracks(user_word)
    due = now + timedelta(days=days)
    track = tracks[track_name]
    track.due_at, track.stability = due, float(days)
    track.save(update_fields=["due_at", "stability"])
    other = tracks[RECALL if track_name == RECOGNITION else RECOGNITION]
    if other.due_at is None or other.reps == 0 or other.due_at < due:
        other.due_at = due
        other.save(update_fields=["due_at"])
    refresh_denormalized(user_word, tracks)


def rating_preview(track: MemoryTrack, now=None, cfg=None) -> dict:
    now = now or timezone.now()
    cfg = cfg or VocabSettings.load()
    return fsrs.preview(to_card(track), now, cfg.desired_retention, **APP_STEPS)


SOON_AGAIN = ("tez orada yana", "again soon")
TODAY_AGAIN = ("bugun yana", "again today")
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


def interval_label(delta: timedelta) -> str:
    """FSRS oralig'ini ActiveRecall tugmasi ostidagi yorliqqa aylantiradi (so'rov tilida)."""
    seconds = delta.total_seconds()
    if seconds < 15 * 60:
        return tr(*SOON_AGAIN)
    if seconds < 20 * 3600:
        return tr(*TODAY_AGAIN)
    days = round(seconds / 86400)
    if days <= 1:
        return tr(*TOMORROW)
    return _in_days(days)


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
    s = user_word.recall_stability or 0
    if s <= 0:
        return 0
    if s < 1:
        return 1
    if s < 7:
        return 2
    if s < 21:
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
    return Q(introduced_at__isnull=True, next_due_at__isnull=True)


def introduced_today(user, now=None) -> int:
    return UserWord.objects.filter(user=user, introduced_at__gte=start_of_today(user, now)).count()


def new_quota_left(user, cfg=None, now=None) -> int:
    cfg = cfg or VocabSettings.load()
    return max(cfg.new_words_per_day - introduced_today(user, now), 0)


def estimate_minutes(words: int, cfg=None) -> int:
    cfg = cfg or VocabSettings.load()
    return math.ceil(words * cfg.seconds_per_word / 60) if words else 0


def utc_iso(dt):
    if dt is None:
        return None
    return dt.astimezone(zoneinfo.ZoneInfo("UTC")).isoformat().replace("+00:00", "Z")

