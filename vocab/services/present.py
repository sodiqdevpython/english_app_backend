"""API javob shakllari (DATA_REQUIREMENTS §9.3/§9.4 + DECISIONS)."""
from vocab.models import Scenario, Sense, UserWord, VocabSettings

from . import memory
from .ai.prompts import INTERESTS, LEVEL_ENUM

SCENARIO_ORDER = {"general": 0, "personal": 1, "funny": 2}


def abs_url(request, path):
    if not path:
        return None
    return request.build_absolute_uri(path) if request is not None else path


def ill_url(request, illustration):
    if illustration is None or not illustration.file:
        return None
    return abs_url(request, illustration.file.url)


def absolutize(obj, request):
    """Saqlangan payload ichidagi nisbiy rasm manzillarini to'liq URL'ga aylantiradi."""
    if isinstance(obj, dict):
        return {k: (abs_url(request, v) if k.endswith("image_url") and isinstance(v, str) else absolutize(v, request))
                for k, v in obj.items()}
    if isinstance(obj, list):
        return [absolutize(v, request) for v in obj]
    return obj


# --- foydalanuvchi profili (learning ilovasi; himoyalangan holda o'qiladi) --------------------------------

def _profile(user):
    try:
        return user.profile
    except Exception:
        return None


def user_interests(user) -> list[str]:
    raw = getattr(_profile(user), "interests", None)
    if raw is None:
        return []
    if hasattr(raw, "all"):
        try:
            raw = [str(x) for x in raw.all()]
        except Exception:
            return []
    if isinstance(raw, str):
        raw = [x.strip() for x in raw.split(",")]
    try:
        return [x for x in raw if x in INTERESTS]
    except TypeError:
        return []


def user_level(user) -> str:
    level = str(getattr(_profile(user), "level", "") or "").upper()[:2]
    return level if level in LEVEL_ENUM else "A2"


# --- lug'at ---------------------------------------------------------------------------------------------------

def capitalize(text):
    return text[:1].upper() + text[1:] if text else text


def sense_image(sense: Sense):
    if sense.thumbnail_id:
        return sense.thumbnail
    by_kind = {s.kind: s for s in sense.scenarios.all() if s.illustration_id and s.kind != "personal"}
    for kind in ("funny", "general"):
        if kind in by_kind:
            return by_kind[kind].illustration
    return None


def gloss(entry) -> str:
    senses = list(entry.senses.all())
    if len(senses) == 1:
        return senses[0].meaning_uz_short.split(",")[0].strip()
    return f"{len(senses)} ta ma’no"


def entry_json(entry, user, request) -> dict:
    senses = list(entry.senses.all())
    saved = dict(UserWord.objects.filter(user=user, sense__in=senses).values_list("sense_id", "id"))
    items = []
    for s in senses:
        ex = (s.examples or [None])[0]
        items.append({
            "id": s.id, "pos": s.pos, "pos_short": memory.POS_SHORT.get(s.pos, s.pos), "word": s.word_display,
            "level": s.level, "meaning_uz": s.meaning_uz_short, "meaning_uz_full": s.meaning_uz_full or s.meaning_uz_short,
            "example": {"text": ex.get("text", ""), "highlight": ex.get("highlight", ""),
                        "translation_uz": ex.get("translation_uz", "")} if ex else None,
            "image_url": ill_url(request, sense_image(s)),
            "saved": s.id in saved, "user_word_id": saved.get(s.id),
        })
    return {"id": entry.id, "headword": entry.headword, "ipa": entry.ipa, "audio_url": None,
            "frequency_rank": entry.frequency_rank, "frequency_band": entry.frequency_band,
            "senses_count": len(items), "senses": items}


def browse_row(entry, saved: dict, request) -> dict:
    """Lug'at ro'yxatidagi bitta so'z: asosiy ma'nosi va rasmi bilan."""
    senses = list(entry.senses.all())
    first = senses[0]
    return {
        "id": entry.id, "headword": entry.headword, "word": first.word_display, "ipa": entry.ipa,
        "frequency_rank": entry.frequency_rank, "frequency_band": entry.frequency_band, "level": first.level,
        "sense_id": first.id, "pos": first.pos, "pos_short": memory.POS_SHORT.get(first.pos, first.pos),
        "meaning_uz": first.meaning_uz_short, "image_url": ill_url(request, sense_image(first)),
        "senses_count": len(senses), "saved": any(s.id in saved for s in senses),
    }


def word_row(uw: UserWord, user, request, cfg=None, now=None) -> dict:
    cfg = cfg or VocabSettings.load()
    s = uw.sense
    return {
        "id": uw.id, "sense_id": s.id, "word": s.word_display, "pos": s.pos,
        "pos_short": memory.POS_SHORT.get(s.pos, s.pos), "meaning_uz_short": s.meaning_uz_short,
        "image_url": ill_url(request, sense_image(s)),
        "status": memory.word_status(uw, user, now, cfg), "mastery_level": memory.mastery_level(uw),
        "next_review_at": memory.utc_iso(uw.next_due_at),
        "next_review_label": memory.due_label(uw.next_due_at, user, now),
        "saved_at": memory.utc_iso(uw.saved_at),
    }


def scenario_json(sc: Scenario, request) -> dict:
    data = {"kind": sc.kind}
    if sc.kind == "personal":
        data["interest"] = sc.interest
    data.update({"image_url": ill_url(request, sc.illustration),
                 "image_alt_uz": sc.illustration.alt_uz if sc.illustration_id else "",
                 "example_en": sc.example_en, "highlight": sc.highlight, "translation_uz": sc.translation_uz})
    return data


def pick_personal(sense: Sense, user, interest=None):
    """(scenario | None, info): foydalanuvchi qiziqishlari bo'yicha shaxsiy ssenariy."""
    interests = user_interests(user)
    order = ([interest] if interest in INTERESTS else []) + [i for i in interests if i != interest]
    existing = {s.interest: s for s in sense.scenarios.all() if s.kind == "personal"}
    info = {"interest": None, "status": "no_interest", "interests": interests}
    if not order:
        return None, info
    for name in order:
        if name in existing:
            info.update(interest=name, status="ready")
            return existing[name], info
    info.update(interest=order[0], status="generating")
    return None, info


def word_detail(sense: Sense, uw: UserWord | None, user, request, interest=None, cfg=None) -> dict:
    cfg = cfg or VocabSettings.load()
    scenarios = [s for s in sense.scenarios.all() if s.kind != "personal"]
    personal, personal_info = pick_personal(sense, user, interest)
    if personal:
        scenarios.append(personal)
    scenarios.sort(key=lambda s: SCENARIO_ORDER.get(s.kind, 9))
    data = {
        "user_word_id": uw.id if uw else None, "sense_id": sense.id, "entry_id": sense.entry_id,
        "word": sense.word_display, "ipa": sense.ipa_display, "pos": sense.pos, "level": sense.level,
        "frequency_rank": sense.entry.frequency_rank, "frequency_band": sense.entry.frequency_band,
        "pos_short": memory.POS_SHORT.get(sense.pos, sense.pos), "audio_url": None,
        "meaning_uz": sense.meaning_uz_full or sense.meaning_uz_short, "meaning_uz_short": sense.meaning_uz_short,
        "definition_en": sense.definition_en, "examples": sense.examples or [], "synonyms": sense.synonyms or [],
        "image_url": ill_url(request, sense_image(sense)),
        "scenarios": [scenario_json(s, request) for s in scenarios],
        "personal": personal_info,
        "saved": uw is not None,
        "status": None, "mastery_level": 0, "next_review_at": None, "next_review_label": None, "context": None,
    }
    if uw is not None:
        data.update(status=memory.word_status(uw, user, cfg=cfg), mastery_level=memory.mastery_level(uw),
                    next_review_at=memory.utc_iso(uw.next_due_at),
                    next_review_label=memory.due_label(uw.next_due_at, user))
        if uw.context_sentence or uw.context_ref:
            data["context"] = {"sentence": uw.context_sentence, "source": uw.source, "ref": uw.context_ref}
    return data
