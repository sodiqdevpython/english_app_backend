"""Lug'atdan qidirish, so'nggi qidiruvlar, kontekstdan ma'noni aniqlash va AI bilan yaratish vazifalari."""
import hashlib
import logging
import re

from django.core.cache import cache
from django.db import IntegrityError, transaction
from django.db.models import Count, F, Q
from django.db.models.functions import Length
from django.utils import timezone
from rest_framework.exceptions import ValidationError

from vocab import errors
from vocab.models import DictionaryEntry, GenerationJob, RecentSearch, Sense, Source, UserWord, VocabSettings

from . import content, matching, memory, present
from .ai import generate
from .ai.client import AIError

logger = logging.getLogger(__name__)

QUERY_RE = re.compile(r"^[a-z][a-z' \-]{0,39}$")
RECENT_KEEP = 20
DISAMBIGUATION_CACHE_SECONDS = 24 * 3600


def clean_query(raw: str) -> str:
    q = matching.normalize(raw or "")
    if not q or not QUERY_RE.match(q) or len(q.split()) > 4:
        raise errors.InvalidQuery()
    return q


def visible_entries(user):
    """E'lon qilinganlar + foydalanuvchining o'zi yaratgan yoki saqlagan qoralamalar."""
    return DictionaryEntry.objects.filter(
        Q(status=DictionaryEntry.Status.PUBLISHED) | Q(jobs__user=user) | Q(senses__user_words__user=user)
    ).distinct()


def find_entry(user, query: str):
    qs = visible_entries(user)
    for cand in matching.lemma_candidates(query):
        entry = qs.filter(headword=cand).first()
        if entry and entry.senses.exists():
            return entry
    return None


def _prefetch(entry):
    return (DictionaryEntry.objects.prefetch_related("senses__scenarios__illustration", "senses__thumbnail")
            .get(pk=entry.pk))


def search(user, raw_query: str, request) -> dict:
    q = clean_query(raw_query)
    entry = find_entry(user, q)
    suggestions = []
    if len(q) >= 2:
        prefix = list(visible_entries(user).filter(headword__startswith=q).exclude(senses=None)
                      .order_by(Length("headword"), "headword").values_list("headword", flat=True)[:6])
        if entry is None and prefix:
            entry = find_entry(user, prefix[0])
        suggestions = [h for h in prefix if not entry or h != entry.headword][:5]
    if entry is None:
        return {"status": "not_found", "query": q, "entry": None, "user_word_id": None, "suggestions": suggestions}
    entry = _prefetch(entry)
    data = present.entry_json(entry, user, request)
    saved = [s for s in data["senses"] if s["saved"]]
    status = "in_library" if saved and len(saved) == len(data["senses"]) else "found"
    record_recent(user, entry.headword, entry)
    return {"status": status, "query": q, "entry": data, "user_word_id": saved[0]["user_word_id"] if saved else None,
            "suggestions": suggestions}


# --- chastota bo'yicha ko'rish --------------------------------------------------------------------------------

def _published():
    return DictionaryEntry.objects.filter(status=DictionaryEntry.Status.PUBLISHED, senses__isnull=False).distinct()


def _choices(raw, allowed, name):
    values = [v.strip() for v in (raw or "").split(",") if v.strip()]
    if any(v not in allowed for v in values):
        raise ValidationError({name: [", ".join(allowed)]})
    return values


def browse(user, params, request) -> dict:
    """Lug'at ro'yxati: chastota guruhi, daraja, turkum, saqlangan-saqlanmagani bo'yicha filtr va sahifalash."""
    senses = Sense.objects.all()
    qs = _published()
    bands = _choices(params.get("band"), [str(b) for b in DictionaryEntry.Band.values], "band")
    levels = _choices(params.get("level"), ["A1", "A2", "B1", "B2", "C1", "C2"], "level")
    pos = _choices(params.get("pos"), [p for p, _ in Sense.POS_CHOICES], "pos")
    ordering = params.get("ordering") or "frequency"
    if ordering not in ("frequency", "alphabet"):
        raise ValidationError({"ordering": ["frequency, alphabet"]})
    if bands:
        qs = qs.filter(frequency_band__in=bands)
    if levels:
        qs = qs.filter(pk__in=senses.filter(level__in=levels).values("entry"))
    if pos:
        qs = qs.filter(pk__in=senses.filter(pos__in=pos).values("entry"))
    mine = UserWord.objects.filter(user=user).values("sense__entry")
    if params.get("saved") in ("true", "false"):
        qs = qs.filter(pk__in=mine) if params["saved"] == "true" else qs.exclude(pk__in=mine)
    q = matching.normalize(params.get("q") or "")
    if q:
        qs = qs.filter(Q(headword__startswith=q) | Q(pk__in=senses.filter(meaning_uz_short__icontains=q).values("entry")))

    def number(name, default, high):
        try:
            return min(max(int(params.get(name, default)), 1), high)
        except (TypeError, ValueError):
            return default

    size, page = number("page_size", 20, 100), number("page", 1, 100000)
    order = [F("frequency_rank").asc(nulls_last=True), "headword"] if ordering == "frequency" else ["headword"]
    count = qs.count()
    rows = list(qs.order_by(*order).prefetch_related("senses__thumbnail", "senses__scenarios__illustration")
                [(page - 1) * size:page * size])
    saved = set(UserWord.objects.filter(user=user, sense__entry__in=rows).values_list("sense_id", flat=True))
    return {"count": count, "page": page, "page_size": size, "has_next": page * size < count,
            "items": [present.browse_row(e, saved, request) for e in rows]}


def bands(user) -> list:
    """Chastota guruhlari: nechta so'z bor va foydalanuvchi nechtasini saqlagan."""
    totals = dict(_published().order_by().values_list("frequency_band").annotate(n=Count("id", distinct=True)))
    mine = dict(DictionaryEntry.objects.filter(senses__user_words__user=user).order_by()
                .values_list("frequency_band").annotate(n=Count("id", distinct=True)))
    low, out = 1, []
    for value in DictionaryEntry.Band.values:
        out.append({"band": value, "from": low, "to": value, "words": totals.get(value, 0), "saved": mine.get(value, 0)})
        low = value + 1
    return out


def record_recent(user, query: str, entry=None):
    gloss = present.gloss(entry) if entry else ""
    RecentSearch.objects.update_or_create(user=user, query=query, defaults={"gloss_uz": gloss, "entry": entry})
    stale = list(RecentSearch.objects.filter(user=user).order_by("-searched_at").values_list("id", flat=True)
                 [RECENT_KEEP:])
    if stale:
        RecentSearch.objects.filter(id__in=stale).delete()


def recent(user, limit=4) -> list:
    rows = RecentSearch.objects.filter(user=user).order_by("-searched_at")[:limit]
    return [{"query": r.query, "gloss_uz": r.gloss_uz, "entry_id": r.entry_id,
             "searched_at": memory.utc_iso(r.searched_at)} for r in rows]


# --- kontekstdan aniqlash ------------------------------------------------------------------------------------

def _sense_brief(s: Sense) -> dict:
    return {"sense_id": s.id, "pos": s.pos, "meaning_uz": s.meaning_uz_short}


def disambiguate(user, sentence: str, token: str) -> dict:
    sentence = (sentence or "").strip()[:500]
    token = matching.normalize(token or "")
    if not sentence or not token or not QUERY_RE.match(token):
        raise errors.InvalidQuery()
    entry = find_entry(user, token)
    senses = list(entry.senses.all()) if entry else []
    key = "vocab:dis:" + hashlib.sha1(f"{sentence.lower()}|{token}|{[s.id for s in senses]}".encode()).hexdigest()
    ai = cache.get(key)
    if ai is None:
        try:
            ai = generate.disambiguate(sentence, token, [{"pos": s.pos, "meaning_uz": s.meaning_uz_short,
                                                          "definition_en": s.definition_en} for s in senses],
                                       user=user)
        except AIError as exc:
            logger.warning("Disambiguatsiya xatosi: %s", exc)
            raise errors.DisambiguationUnavailable() from exc
        cache.set(key, ai, DISAMBIGUATION_CACHE_SECONDS)

    headword = matching.normalize(ai.get("headword") or token) or token
    chosen, alternatives = None, []
    if entry is None and headword != token:
        entry = find_entry(user, headword)
        senses = list(entry.senses.all()) if entry else []
        same_pos = [s for s in senses if s.pos == ai.get("pos")]
        if len(same_pos) == 1:
            chosen = same_pos[0]
        alternatives = [s for s in (same_pos if len(same_pos) > 1 else senses) if s != chosen]
    elif senses:
        idx = ai.get("matched_sense")
        if isinstance(idx, int) and 1 <= idx <= len(senses):
            chosen = senses[idx - 1]
        alt_idx = [i for i in ai.get("alternatives") or [] if isinstance(i, int) and 1 <= i <= len(senses)]
        alternatives = [senses[i - 1] for i in alt_idx if senses[i - 1] != chosen]
        if chosen is None:
            alternatives = [s for s in senses]
    try:
        confidence = round(min(max(float(ai.get("confidence") or 0), 0.0), 1.0), 2)
    except (TypeError, ValueError):
        confidence = 0.0
    needs_choice = bool(senses) and (chosen is None or (confidence < 0.6 and bool(alternatives)))
    saved = dict(UserWord.objects.filter(user=user, sense__in=senses).values_list("sense_id", "id")) if senses else {}
    return {
        "sense_id": chosen.id if chosen else None,
        "entry_id": entry.id if entry else None,
        "headword": entry.headword if entry else headword,
        "pos": chosen.pos if chosen else ai.get("pos"),
        "meaning_uz": chosen.meaning_uz_short if chosen and confidence >= 0.6 else ai.get("meaning_uz", ""),
        "note_uz": ai.get("note_uz", ""),
        "confidence": confidence,
        "needs_choice": needs_choice,
        "alternatives": [_sense_brief(s) for s in alternatives],
        "in_library": bool(chosen and chosen.id in saved),
        "user_word_id": saved.get(chosen.id) if chosen else None,
        "can_generate": entry is None or chosen is None,
    }


# --- AI bilan yaratish ---------------------------------------------------------------------------------------

STEP_KEYS = ("meaning", "example", "scenario")


def start_generation(user, raw_query: str, context_sentence: str = "") -> GenerationJob:
    q = clean_query(raw_query)
    context_sentence = (context_sentence or "").strip()[:500]
    inflight = GenerationJob.objects.filter(user=user, query=q, status__in=[GenerationJob.Status.QUEUED,
                                                                            GenerationJob.Status.RUNNING]).first()
    if inflight:
        return inflight
    cfg = VocabSettings.load()
    today = GenerationJob.objects.filter(user=user, created_at__gte=memory.start_of_today(user)).count()
    if today >= cfg.ai_generations_per_day:
        raise errors.GenerationLimit()
    job = GenerationJob.objects.create(user=user, query=q, context_sentence=context_sentence,
                                       steps={k: "pending" for k in STEP_KEYS})
    from vocab.tasks import run_generation_job

    transaction.on_commit(lambda: run_generation_job.delay(job.id))
    return job


def _set_steps(job, **values):
    job.steps = {**job.steps, **values}
    job.save(update_fields=["steps", "status", "started_at", "finished_at", "error_code", "error_message",
                            "result_entry", "context_sense"])


def run_job(job: GenerationJob, max_content_senses: int = 3):
    """Celery vazifasi ichida chaqiriladi: ma'no → misol/ssenariy matni → rasmlar."""
    if job.status in (GenerationJob.Status.SUCCEEDED, GenerationJob.Status.FAILED):
        return job
    job.status = GenerationJob.Status.RUNNING
    job.started_at = timezone.now()
    _set_steps(job, meaning="running")
    try:
        entry = find_entry(job.user, job.query)
        ctx_sense = None
        if entry is None:
            data = generate.generate_entry(job.query, job.context_sentence, user=job.user)
            try:
                entry = content.create_entry(data, source=Source.AI, user=job.user)
            except IntegrityError:
                entry = DictionaryEntry.objects.get(headword=data["headword"])
            idx = data.get("context_sense_index")
            senses = list(entry.senses.all())
            if idx is not None and idx < len(senses):
                ctx_sense = senses[idx]
        job.result_entry, job.context_sense = entry, ctx_sense
        _set_steps(job, meaning="done", example="running")
    except AIError as exc:
        return _fail(job, exc.code)
    except Exception:
        logger.exception("Generatsiya xatosi (job=%s)", job.pk)
        return _fail(job, "failed")

    senses = list(entry.senses.all())
    if ctx_sense is not None:
        senses.sort(key=lambda s: s.pk != ctx_sense.pk)
    senses = senses[:max_content_senses]
    plans = []
    try:
        for s in senses:
            plans.append((s, content.prepare_sense_content(s, user=job.user)))
        _set_steps(job, example="done", scenario="running")
    except AIError as exc:
        logger.warning("Ssenariy matni yaratilmadi (job=%s): %s", job.pk, exc)
        _set_steps(job, example="failed", scenario="failed")
        return _succeed(job)

    jobs, owners = [], []
    for s, plan in plans:
        for item in content.image_jobs(s, plan):
            jobs.append(item)
            owners.append(s.pk)
    svgs = generate.generate_svgs(jobs, user=job.user, workers=6)
    pos = 0
    for s, plan in plans:
        content.apply_sense_content(s, plan, svgs[pos:pos + len(plan)])
        pos += len(plan)
    _set_steps(job, scenario="done" if all(svgs) else "partial")
    return _succeed(job)


def _succeed(job):
    job.status = GenerationJob.Status.SUCCEEDED
    job.finished_at = timezone.now()
    _set_steps(job)
    try:  # telefonga «so'z tayyor» bildirishnomasi; uning xatosi tayyor bo'lgan vazifani buzmasin
        from speaking.services.notify import notify_word_ready

        notify_word_ready(job)
    except Exception:
        logger.exception("So'z tayyor bildirishnomasi yuborilmadi (job=%s)", job.pk)
    return job


def _fail(job, code):
    job.status = GenerationJob.Status.FAILED
    job.error_code = code if code in errors.GENERATION_ERRORS else "failed"
    job.error_message = errors.GENERATION_ERRORS[job.error_code]
    job.finished_at = timezone.now()
    _set_steps(job, **{k: ("failed" if v in ("running", "pending") else v) for k, v in job.steps.items()})
    return job


def job_json(job: GenerationJob, user, request) -> dict:
    entry = None
    if job.status == GenerationJob.Status.SUCCEEDED and job.result_entry_id:
        entry = present.entry_json(_prefetch(job.result_entry), user, request)
    return {
        "job_id": job.id, "status": job.status, "query": job.query, "context_sentence": job.context_sentence,
        "steps": job.steps, "entry": entry, "context_sense_id": job.context_sense_id,
        # matn so'rov tilida (maydon nomi tarixiy); saqlangan `error_message` — admin uchun, o'zbekcha
        "error": ({"code": job.error_code, "message_uz": errors.generation_error(job.error_code)}
                  if job.status == "failed" else None),
    }
