"""Tayyor lug'atdan so'z berish: foydalanuvchining o'z navbati bo'shaganda darajasiga mos so'zlar,
va «ma'nosini tanlang» savoli uchun noto'g'ri variantlar. AI chaqirilmaydi — faqat bazadagi tayyor kontent."""
from django.db.models import Case, F, IntegerField, Value, When

from vocab.models import DictionaryEntry, Sense, UserWord

from . import present

LEVELS = ("A1", "A2", "B1", "B2", "C1", "C2")
# "the", "of", "and" kabi yordamchi so'zlar eng ko'p uchraydi, lekin yangi so'z sifatida oxirida beriladi
GRAMMAR = ("determiner", "preposition", "conjunction", "pronoun")


def _ready():
    """Mashq uchun hamma narsasi tayyor (seed bilan kelgan), e'lon qilingan so'zlar."""
    return Sense.objects.filter(seed_key__isnull=False, entry__status=DictionaryEntry.Status.PUBLISHED)


def _by_level(qs, level):
    """Foydalanuvchi darajasiga yaqinlari birinchi (teng uzoqlikda osonrog'i oldin), ular ichida — eng ko'p uchraydigani."""
    at = LEVELS.index(level) if level in LEVELS else 1
    whens = [When(level=name, then=Value(abs(i - at) * 2 + (1 if i > at else 0))) for i, name in enumerate(LEVELS)]
    return qs.annotate(
        distance=Case(*whens, default=Value(99), output_field=IntegerField()),
        grammar=Case(When(pos__in=GRAMMAR, then=Value(1)), default=Value(0), output_field=IntegerField()),
    ).order_by("distance", "grammar", F("entry__frequency_rank").asc(nulls_last=True), "order", "id")


def _candidates(user):
    owned_entries = UserWord.objects.filter(user=user).values("sense__entry_id")
    return _ready().exclude(entry_id__in=owned_entries)


def available(user, limit=50) -> int:
    """Yana nechta tayyor so'z berish mumkin (limitgacha sanaydi)."""
    return len(set(_candidates(user).values_list("entry_id", flat=True)[:limit * 3]))


def top_up(user, need: int) -> list:
    """Foydalanuvchiga `need` ta tayyor so'z qo'shadi (har so'zdan bitta ma'no) va ularni qaytaradi."""
    if need <= 0:
        return []
    added, seen = [], set()
    for sense in _by_level(_candidates(user), present.user_level(user))[:need * 4]:
        if sense.entry_id in seen:
            continue
        seen.add(sense.entry_id)
        uw, created = UserWord.objects.get_or_create(user=user, sense=sense,
                                                     defaults={"source": UserWord.WordSource.SUGGESTED})
        if created:
            added.append(uw)
        if len(added) >= need:
            break
    return added


def distractors(sense: Sense, user, count=2) -> list:
    """Noto'g'ri variantlar: ma'nosi boshqa so'zlar — avval shu turkumdagi tayyor so'zlar, yetmasa foydalanuvchining
    o'z so'zlari. `count` tadan kam topilsa, bo'sh ro'yxat (savol berilmaydi)."""
    banned_words = {sense.word_display.lower(), *(str(s).lower() for s in (sense.synonyms or []))}
    meanings = {sense.meaning_uz_short.strip().lower()}
    picked = []

    def take(qs):
        for other in qs.select_related("thumbnail").prefetch_related("scenarios__illustration")[:count * 6]:
            meaning = other.meaning_uz_short.strip().lower()
            if other.word_display.lower() in banned_words or meaning in meanings:
                continue
            meanings.add(meaning)
            banned_words.add(other.word_display.lower())
            picked.append(other)
            if len(picked) >= count:
                return True
        return False

    base = _ready().exclude(entry_id=sense.entry_id)
    own = Sense.objects.filter(user_words__user=user).exclude(entry_id=sense.entry_id)
    for qs in (base.filter(pos=sense.pos), base.exclude(pos=sense.pos), own):
        if take(qs.order_by("?")):
            break
    if len(picked) < count:
        return []
    return [{"word": s.word_display, "meaning_uz": s.meaning_uz_short,
             "image_url": present.ill_url(None, present.sense_image(s))} for s in picked]
