"""Lug'at mashqi: qadamlar rejasi, natija → takrorlash zinapoyasi, qayta berish, tekshirish va yakuniy hisobot.

Yangi so'z birinchi kuni to'rt qadamdan o'tadi: tanishuv → ma'nosini tanlash → so'zni yozish/aytish → gap tuzish
(ixtiyoriy). Keyingi kunlarda har so'zga bitta savol beriladi: «Eslayman» / «Eslay olmadim».
"""
import logging
import math
from datetime import timedelta

from django.db import transaction
from django.db.models import Q
from django.utils import timezone

from speaking.lang import tr
from vocab import errors
from vocab.models import ReviewSession, ReviewStep, Story, UserWord, VocabSettings

from . import matching, memory, present, suggest

logger = logging.getLogger(__name__)

T = ReviewStep.Type
RECALL_TYPES = (T.REVERSE_RECALL, T.CONTEXT_TRANSFER)
RATED_TYPES = (T.ACTIVE_RECALL, *RECALL_TYPES)
OUTCOME_RATING = {"exact": 3, "assisted": 2, "synonym": 1, "wrong": 1, "no_recall": 1}
REVERSE_OUTCOMES = {"exact", "synonym", "wrong", "assisted", "no_recall", "recognition_failed"}
TRANSFER_OUTCOMES = {"exact", "synonym", "assisted", "no_recall", "wrong", "recognition_failed"}
HARD_OUTCOMES = {"assisted", "no_recall", "synonym", "wrong", "shown"}
STEP_CAP_SECONDS = 180
SESSION_CAP_SECONDS = 3600
MAX_REQUEUES = 15
SENTENCE_MIN_WORDS = 5
# Savol qanday beriladi (payload["ask"]): variant tanlash, yozish/aytish yoki «Eslayman» / «Eslay olmadim».
ASK_CHOICE, ASK_INPUT, ASK_SELF = "choice", "input", "self"
# Takror kunlari savol turi pog'onama-pog'ona almashadi: so'z → ma'no, rasm → so'z, yangi vaziyat.
REVIEW_CYCLE = (T.ACTIVE_RECALL, T.REVERSE_RECALL, T.CONTEXT_TRANSFER)


# --- payload quruvchilar -------------------------------------------------------------------------------------

def _scenarios(sense):
    return {s.kind: s for s in sense.scenarios.select_related("illustration").all() if s.kind != "personal"}


def _url(ill):
    return ill.file.url if ill is not None and ill.file else None


def _scenario_payload(sc):
    return {"kind": sc.kind, "image_url": _url(sc.illustration),
            "image_alt": sc.illustration.alt_uz if sc.illustration else "",
            "example_en": sc.example_en, "highlight": sc.highlight, "translation_uz": sc.translation_uz}


def _pick_scenario(sense, prefer=("funny", "general"), exclude_kind=None, rotate=0):
    """rotate — so'zning pog'onasi: har safar navbatdagi ssenariy (boshqa rasm va misol) chiqadi."""
    by_kind = _scenarios(sense)
    ordered = [by_kind[k] for k in prefer if k in by_kind]
    with_image = [s for s in ordered if s.illustration_id]
    pool = with_image or ordered
    if pool and rotate:
        k = rotate % len(pool)
        pool = pool[k:] + pool[:k]
    for sc in pool:
        if sc.kind != exclude_kind:
            return sc
    return pool[0] if pool else None


def _scene_for(sense, avoid_id=None):
    scenes = list(sense.context_scenes.select_related("illustration").exclude(illustration=None))
    for sc in scenes:
        if sc.id != avoid_id:
            return sc
    return scenes[0] if scenes else None


def has_scene(sense) -> bool:
    return sense.context_scenes.exclude(illustration=None).exists()


def build_payload(step_type: str, uw: UserWord, user, *, ask=ASK_SELF, practice=False, options=None,
                  exclude_kind=None, avoid_scene=None) -> dict:
    """Qadam kontenti. practice=True — mashq uchun savol: javobi takrorlash sanasini o'zgartirmaydi."""
    sense = uw.sense
    word = sense.word_display
    rotate = memory.stage(uw)
    if step_type == T.ENCODING:
        by_kind = _scenarios(sense)
        order = [k for k in ("general", "funny") if k in by_kind]
        return {"word": word, "ipa": sense.ipa_display, "pos": sense.pos,
                "meaning_uz": present.capitalize(sense.meaning_uz_short), "audio_url": None,
                "definition_en": sense.definition_en, "synonyms": (sense.synonyms or [])[:4],
                "scenarios": [_scenario_payload(by_kind[k]) for k in order]}
    if step_type == T.SENTENCE:
        sc = _pick_scenario(sense, prefer=("general", "funny"))
        return {"word": word, "ipa": sense.ipa_display, "pos": sense.pos,
                "meaning_uz": present.capitalize(sense.meaning_uz_short), "min_words": SENTENCE_MIN_WORDS,
                "example_en": sc.example_en if sc else "", "highlight": sc.highlight if sc else word}
    base = {"ask": ask, "practice": practice}
    if step_type == T.ACTIVE_RECALL:
        sc = _pick_scenario(sense, rotate=rotate)
        data = {"word": word, "ipa": sense.ipa_display, "pos": sense.pos, "audio_url": None,
                "reveal": {"image_url": _url(sc.illustration) if sc else None,
                           "image_alt": sc.illustration.alt_uz if sc and sc.illustration else "",
                           "meaning_uz": present.capitalize(sense.meaning_uz_short),
                           "example_en": sc.example_en if sc else "", "highlight": sc.highlight if sc else word}}
        if ask == ASK_CHOICE:
            data["options"] = options or []
        return {**base, **data}
    if step_type == T.REVERSE_RECALL:
        sc = _pick_scenario(sense, exclude_kind=exclude_kind, rotate=rotate)
        return {**base, "image_url": _url(sc.illustration) if sc else None,
                "image_alt": sc.illustration.alt_uz if sc and sc.illustration else "",
                "scenario_kind": sc.kind if sc else None,
                "answer": {"word": word, "meaning_uz": sense.meaning_uz_short},
                "letters": len(word.replace(" ", "")), "max_hints": 2, "synonyms": sense.synonyms or [],
                "feedback": {"exact_uz": sc.explain_uz if sc else "", "wrong_uz": sc.clue_uz if sc else "",
                             "synonym_prefix_hint": word[:2] + "…"}}
    if step_type == T.CONTEXT_TRANSFER:
        scene = _scene_for(sense, avoid_scene)
        return {**base, "scene_id": scene.id, "image_url": _url(scene.illustration),
                "image_alt": scene.image_alt_uz or scene.illustration.alt_uz, "chip_uz": "Yangi vaziyat",
                "narration_en": scene.narration_en, "narration_audio_url": None, "hint_uz": scene.hint_uz,
                "answer": {"word": word, "meaning_uz": sense.meaning_uz_short, "sentence_en": scene.answer_sentence_en,
                           "highlight": scene.highlight or word, "explanation_uz": scene.explanation_uz},
                "synonyms": sense.synonyms or []}
    raise ValueError(step_type)


# --- reja --------------------------------------------------------------------------------------------------
# Reja bandi: (qadam turi, so'z, build_payload uchun qo'shimcha parametrlar).

def review_step_type(uw) -> str:
    """Takror kuni beriladigan bitta savol turi (pog'onaga qarab almashadi)."""
    step_type = REVIEW_CYCLE[(max(memory.stage(uw), 1) - 1) % len(REVIEW_CYCLE)]
    if step_type == T.CONTEXT_TRANSFER and not has_scene(uw.sense):
        return T.ACTIVE_RECALL
    return step_type


def _words_qs(user):
    return (UserWord.objects.filter(user=user)
            .select_related("user", "sense__entry", "sense__thumbnail")
            .prefetch_related("sense__scenarios__illustration"))


def learning_chain(words, user) -> list:
    """Yangi so'zlar uchun birinchi kun qadamlari. Tanishuvlar orasiga oldingi so'zning savoli qo'yiladi, keyin
    hamma so'z yoziladi/aytiladi, oxirida — gap tuzish. Bular mashq: takrorlash sanasini tanishuv belgilaydi."""
    plan, choices = [], {}
    for uw in words:
        options = suggest.distractors(uw.sense, user)
        if options:
            choices[uw.id] = (T.ACTIVE_RECALL, uw, {"ask": ASK_CHOICE, "practice": True, "options": options})
    previous = None
    for uw in words:
        if uw.next_due_at is None:
            plan.append((T.ENCODING, uw, {}))
        if previous is not None and previous.id in choices:
            plan.append(choices[previous.id])
        previous = uw
    if previous is not None and previous.id in choices:
        plan.append(choices[previous.id])
    plan += [(T.REVERSE_RECALL, uw, {"ask": ASK_INPUT, "practice": True}) for uw in words]
    plan += [(T.SENTENCE, uw, {}) for uw in words]
    return plan


def new_words(user, cfg, now, limit) -> list:
    """Bugun o'rganiladigan yangi so'zlar: avval o'zi saqlaganlari, yetmasa — darajasiga mos tayyor so'zlar."""
    limit = min(limit, memory.new_quota_left(user, cfg, now))
    if limit <= 0:
        return []
    own = list(_words_qs(user).filter(memory.q_new()).order_by("saved_at", "id")[:limit])
    if len(own) < limit:
        added = [uw.id for uw in suggest.top_up(user, limit - len(own))]
        own += list(_words_qs(user).filter(id__in=added).order_by("id"))
    return own


def plan_daily(user, cfg, now) -> list:
    """Avval muddati kelgan takrorlar (bittadan savol), keyin yangi so'zlar. Takrorlar bir mashqqa sig'masa,
    yangi so'z berilmaydi — avval qarz yopiladi."""
    due = _words_qs(user).filter(memory.q_due(user, now)).order_by("next_due_at", "id")
    reviews = list(due[:cfg.session_max_reviews + 1])
    backlog = len(reviews) > cfg.session_max_reviews
    reviews = reviews[:cfg.session_max_reviews]
    plan = [(review_step_type(uw), uw, {"ask": ASK_SELF}) for uw in reviews]
    if not backlog:
        plan += learning_chain(new_words(user, cfg, now, cfg.session_new_words), user)
    return plan


def hard_word_ids(user, now, days=7) -> list[int]:
    since = now - timedelta(days=days)
    steps = (ReviewStep.objects.filter(session__user=user, answered_at__gte=since, user_word__isnull=False)
             .filter(Q(rating__in=[1, 2]) | Q(outcome__in=HARD_OUTCOMES))
             .order_by("-answered_at").values_list("user_word_id", flat=True))
    seen = []
    for uid in steps:
        if uid not in seen:
            seen.append(uid)
    return seen


def plan_hard(user, cfg, now) -> list:
    """Oxirgi kunlarda qiynagan so'zlar bilan qo'shimcha mashq (takrorlash sanasi o'zgarmaydi)."""
    ids = hard_word_ids(user, now)
    words = {uw.id: uw for uw in _words_qs(user).filter(id__in=ids)}
    ordered = [words[i] for i in ids if i in words][:cfg.session_max_reviews]
    return [(T.REVERSE_RECALL, uw, {"ask": ASK_INPUT, "practice": True}) for uw in ordered]


def plan_single(uw, user) -> list:
    """Bitta so'z bilan mashq: yangi bo'lsa — tanishuv ham."""
    return learning_chain([uw], user)


def create_session(user, mode, user_word_id=None) -> tuple[ReviewSession, bool]:
    """(session, created). Bugungi tugallanmagan kunlik mashq bo'lsa, o'shani qaytaradi."""
    cfg = VocabSettings.load()
    now = timezone.now()
    target = None
    if mode == ReviewSession.Mode.DAILY:
        existing = (ReviewSession.objects.filter(user=user, mode=mode, status=ReviewSession.Status.ACTIVE,
                                                 created_at__gte=memory.start_of_today(user, now))
                    .filter(steps__counted=True, steps__result__isnull=True).distinct().order_by("-id").first())
        if existing:
            return existing, False
        plan = plan_daily(user, cfg, now)
    elif mode == ReviewSession.Mode.HARD:
        plan = plan_hard(user, cfg, now)
    else:
        target = _words_qs(user).filter(pk=user_word_id).first()
        if target is None:
            raise errors.WordNotFound()
        plan = plan_single(target, user)
    if not plan:
        raise errors.NothingToReview()

    with transaction.atomic():
        session = ReviewSession.objects.create(user=user, mode=mode, target_word=target, total_steps=len(plan))
        for i, (step_type, uw, extra) in enumerate(plan, 1):
            ReviewStep.objects.create(session=session, index=i, type=step_type, user_word=uw,
                                      payload=build_payload(step_type, uw, user, **extra))
        story = None
        if cfg.story_enabled and mode != ReviewSession.Mode.SINGLE:
            story = Story.objects.create(session=session, level=present.user_level(user))
            ReviewStep.objects.create(session=session, index=0, type=T.STORY, counted=False,
                                      payload={"story_id": story.id})
    if story is not None:
        from vocab.tasks import generate_story

        transaction.on_commit(lambda: generate_story.delay(story.id))
    return session, True


# --- serializatsiya ------------------------------------------------------------------------------------------

def step_json(step: ReviewStep, request) -> dict:
    session = step.session
    payload = present.absolutize({k: v for k, v in step.payload.items() if k not in {"scene_id"}}, request)
    uw = step.user_word
    return {
        "id": step.id, "index": step.index if step.counted else None, "total": session.total_steps,
        "type": step.type, "user_word_id": step.user_word_id, "sense_id": uw.sense_id if uw else None,
        "requeued_from": step.requeue_of_id, "payload": payload, "result": step.result,
        "progress": word_progress(uw) if uw is not None else None,
    }


def word_progress(uw) -> dict:
    """Mashq ekranidagi «N marta eslandi», daraja nuqtalari va «keyingi takrorlash» qatori uchun."""
    return {"remembered": ReviewStep.objects.filter(user_word=uw, rating__gte=3).count(),
            "level": memory.mastery_level(uw),
            "next_if_correct_uz": memory.interval_label(memory.next_interval(uw.recall_stability))}


def session_json(session: ReviewSession, request) -> dict:
    steps = list(session.steps.select_related("user_word", "session").order_by("index", "id"))
    counted = [s for s in steps if s.counted]
    story_step = next((s for s in steps if s.type == T.STORY), None)
    story = getattr(session, "story", None) if story_step else None
    answered = sum(1 for s in counted if s.result is not None)
    return {
        "session_id": session.id, "mode": session.mode, "status": session.status,
        "total_steps": session.total_steps, "answered_steps": answered,
        "next_step_id": next((s.id for s in counted if s.result is None), None),
        "steps": [step_json(s, request) for s in counted],
        "story": {"id": story.id, "status": story.status, "step_id": story_step.id} if story else None,
        "created_at": memory.utc_iso(session.created_at), "finished_at": memory.utc_iso(session.finished_at),
    }


# --- natija ------------------------------------------------------------------------------------------------

def _validate(step, data) -> dict:
    t = step.type
    clean = {}
    if t == T.ENCODING:
        clean = {"seen": True, "scenario_kinds_viewed": [str(k) for k in (data.get("scenario_kinds_viewed") or [])][:5]}
    elif t == T.ACTIVE_RECALL:
        try:
            rating = int(data.get("rating"))
        except (TypeError, ValueError):
            rating = None
        if rating not in (1, 2, 3, 4):
            raise errors.InvalidResult(tr("rating 1..4 bo‘lishi kerak.", "rating must be 1..4."))
        clean = {"rating": rating}
    elif t in RECALL_TYPES:
        outcome = data.get("outcome")
        allowed = REVERSE_OUTCOMES if t == T.REVERSE_RECALL else TRANSFER_OUTCOMES
        if outcome not in allowed:
            raise errors.InvalidResult(tr("outcome noto‘g‘ri: ", "invalid outcome: ") + ", ".join(sorted(allowed)))
        try:
            hints = max(int(data.get("hints_used") or 0), 0)
        except (TypeError, ValueError):
            hints = 0
        if outcome == "exact" and hints > 0:
            outcome = "assisted"
        clean = {"outcome": outcome, "hints_used": hints,
                 "input_mode": data.get("input_mode") if data.get("input_mode") in ("voice", "keyboard") else None,
                 "heard_text": str(data.get("heard_text") or "")[:200],
                 "attempts": int(data.get("attempts") or 1) if str(data.get("attempts") or "1").isdigit() else 1}
    elif t == T.SENTENCE:
        # Gapning o'zi saqlanmaydi: faqat tuzildimi yoki o'tkazib yuborildimi.
        clean = {"done": bool(data.get("done")),
                 "input_mode": data.get("input_mode") if data.get("input_mode") in ("voice", "keyboard") else None}
    elif t == T.STORY:
        outcome = data.get("recall_outcome")
        if outcome not in ("exact", "shown"):
            raise errors.InvalidResult("recall_outcome: exact | shown")
        clean = {"recall_outcome": outcome, "words_opened": [int(x) for x in (data.get("words_opened") or [])
                                                             if str(x).isdigit()][:20]}
    return clean


def _elapsed_ms(data):
    try:
        value = int(data.get("elapsed_ms"))
    except (TypeError, ValueError):
        return None
    return min(max(value, 0), STEP_CAP_SECONDS * 1000)


def submit_result(session: ReviewSession, step: ReviewStep, data: dict) -> dict:
    if session.status != ReviewSession.Status.ACTIVE:
        raise errors.SessionClosed()
    if step.result is not None:
        requeued = step.requeues.first()
        return {"accepted": True, "requeued": requeued is not None, "duplicate": True,
                "next_due_at": memory.utc_iso(step.user_word.next_due_at) if step.user_word else None,
                "requeued_step_id": requeued.id if requeued else None, "total_steps": session.total_steps}
    clean = _validate(step, data)
    now = timezone.now()
    uw = step.user_word
    ok = None  # None — baholanmaydigan qadam (tanishuv, gap, tanib bo'lmagan ovoz)
    with transaction.atomic():
        step.result = clean
        step.answered_at = now
        step.elapsed_ms = _elapsed_ms(data)
        if step.type == T.ENCODING and uw is not None:
            if uw.introduced_at is None:
                uw.introduced_at = now
                uw.save(update_fields=["introduced_at"])
            memory.mark_learned(uw, now)
        elif step.type == T.ACTIVE_RECALL and uw is not None:
            step.rating = clean["rating"]
            ok = step.rating >= 3
        elif step.type in RECALL_TYPES and uw is not None:
            step.outcome = clean["outcome"]
            if step.outcome != "recognition_failed":  # ASR xatosi xotira xatosi emas
                step.rating = OUTCOME_RATING[step.outcome]
                ok = step.outcome == "exact"
        elif step.type == T.STORY:
            step.outcome = "shown" if clean["recall_outcome"] == "shown" else "exact"
            step.user_word = _story_answer_word(session)
        if ok is not None and not step.payload.get("practice") and step.requeue_of_id is None:
            memory.apply_review(uw, ok, now)
        step.save()

        new_step = None
        extra = session.steps.filter(requeue_of__isnull=False).count()
        if ok is False and step.requeue_of_id is None and extra < MAX_REQUEUES:
            new_step = _requeue(session, step)
    if uw is not None:
        uw.refresh_from_db(fields=["next_due_at"])
    return {"accepted": True, "requeued": new_step is not None, "duplicate": False,
            "next_due_at": memory.utc_iso(uw.next_due_at) if uw else None,
            "requeued_step_id": new_step.id if new_step else None, "total_steps": session.total_steps}


def _requeue(session, step):
    """Xato javob: o'sha savol mashq oxirida yana bir marta beriladi (bu safar faqat mashq uchun)."""
    session.refresh_from_db(fields=["total_steps"])
    session.total_steps += 1
    session.save(update_fields=["total_steps"])
    extra = {"ask": step.payload.get("ask") or ASK_SELF, "practice": True}
    if step.type == T.ACTIVE_RECALL and extra["ask"] == ASK_CHOICE:
        extra["options"] = step.payload.get("options") or []
    elif step.type == T.REVERSE_RECALL:
        extra["exclude_kind"] = step.payload.get("scenario_kind")
    payload = build_payload(step.type, step.user_word, session.user, **extra)
    return ReviewStep.objects.create(session=session, index=session.total_steps, type=step.type,
                                     user_word=step.user_word, payload=payload, requeue_of=step)


def _story_answer_word(session):
    story = getattr(session, "story", None)
    if not story or story.status != Story.Status.READY:
        return None
    for scene in story.content.get("scenes", []):
        recall = scene.get("recall")
        if recall:
            return UserWord.objects.filter(user=session.user, sense_id=recall.get("answer_sense_id")).first()
    return None


# --- tekshirish -------------------------------------------------------------------------------------------

def check_answer(step: ReviewStep, text: str) -> dict:
    if step.type in RECALL_TYPES:
        answer = step.payload.get("answer", {}).get("word", "")
        synonyms = step.payload.get("synonyms", [])
    elif step.type == T.STORY:
        story = getattr(step.session, "story", None)
        recall = next((s.get("recall") for s in (story.content.get("scenes", []) if story else []) if s.get("recall")),
                      None)
        if not recall:
            raise errors.CheckNotSupported()
        answer = recall.get("answer_word", "")
        synonyms = recall.get("synonyms", [])
    else:
        raise errors.CheckNotSupported()
    outcome, matched = matching.grade(text, answer, synonyms)
    step.checks = (step.checks or []) + [{"text": text[:200], "outcome": outcome, "at": memory.utc_iso(timezone.now())}]
    step.save(update_fields=["checks"])
    data = {"outcome": outcome}
    if matched:
        data["matched_synonym"] = matched
    return data


# --- yakun -------------------------------------------------------------------------------------------------

def _active_seconds(session, steps):
    total, prev = 0.0, session.created_at
    for s in sorted([s for s in steps if s.answered_at], key=lambda s: s.answered_at):
        if s.elapsed_ms is not None:
            sec = s.elapsed_ms / 1000
        else:
            sec = (s.answered_at - prev).total_seconds()
        total += min(max(sec, 0), STEP_CAP_SECONDS)
        prev = s.answered_at
    return int(min(total, SESSION_CAP_SECONDS))


def build_summary(session: ReviewSession, request=None) -> dict:
    user = session.user
    now = timezone.now()
    steps = list(session.steps.select_related("user_word__sense__thumbnail").order_by("index", "id"))
    graded = [s for s in steps if s.result is not None and s.counted and s.type in RATED_TYPES]
    words = {}
    for s in graded:
        if s.user_word_id is None:
            continue
        w = words.setdefault(s.user_word_id, {"uw": s.user_word, "ar": [], "rc": []})
        (w["ar"] if s.type == T.ACTIVE_RECALL else w["rc"]).append(s)
    story_step = next((s for s in steps if s.type == T.STORY and s.result is not None), None)

    meaning_ok = recall_ok = recall_total = independent = 0
    hard = {}
    for uid, w in words.items():
        first_ar = w["ar"][0] if w["ar"] else None
        rc_attempts = [s for s in w["rc"] if s.outcome != "recognition_failed"]
        first_rc = rc_attempts[0] if rc_attempts else None
        if (first_ar and first_ar.rating >= 2) or (first_rc and first_rc.outcome in ("exact", "assisted", "synonym")):
            meaning_ok += 1
        if first_rc:
            recall_total += 1
            if first_rc.outcome == "exact":
                recall_ok += 1
        if (first_rc and first_rc.outcome == "exact") or (not first_rc and first_ar and first_ar.rating >= 3):
            independent += 1
        for s in w["ar"] + w["rc"]:
            if (s.rating in (1, 2)) or s.outcome in HARD_OUTCOMES:
                hard[uid] = w["uw"]
    if story_step and story_step.user_word_id and story_step.outcome == "shown":
        uw = story_step.user_word
        if uw:
            hard[uw.id] = uw

    hard_items = []
    for uw in hard.values():
        uw.refresh_from_db(fields=["next_due_at", "recall_stability"])
        sense = uw.sense
        hard_items.append({
            "user_word_id": uw.id, "word": sense.word_display, "meaning_uz_short": sense.meaning_uz_short,
            "image_url": present.ill_url(request, present.sense_image(sense)),
            "next_review_at": memory.utc_iso(uw.next_due_at),
            "next_review_label": memory.due_label(uw.next_due_at, user, now),
        })
    hard_items.sort(key=lambda x: x["next_review_at"] or "")

    upcoming = (UserWord.objects.filter(user=user, next_due_at__gt=memory.end_of_today(user, now))
                .order_by("next_due_at").first())
    next_review = None
    if upcoming:
        tz = memory.user_tz(user)
        day = upcoming.next_due_at.astimezone(tz).date()
        end_day = memory.end_of_today(user, upcoming.next_due_at)
        label = memory.due_label(upcoming.next_due_at, user, now)
        next_review = {
            "at": memory.utc_iso(upcoming.next_due_at), "date": day.isoformat(),
            "label_uz": tr(*memory.TOMORROW_MORNING) if label == tr(*memory.TOMORROW) else label,
            "approx_count": UserWord.objects.filter(user=user, next_due_at__lte=end_day).count(),
        }
    seconds = _active_seconds(session, steps)
    return {
        "session_id": session.id,
        "independently_recalled": independent,
        "total": len(words),
        "reviewed": len(words),
        "extra_practice": sum(1 for s in steps if s.requeue_of_id),
        "minutes": max(1, math.ceil(seconds / 60)) if words else 0,
        "dimensions": {"meaning": {"correct": meaning_ok, "total": len(words)},
                       "recall": {"correct": recall_ok, "total": recall_total}},
        "hard_words": {"total": len(hard_items), "items": hard_items},
        "next_review": next_review,
        "story_recall": story_step.result.get("recall_outcome") if story_step else None,
    }


def complete(session: ReviewSession, request=None) -> dict:
    if session.status == ReviewSession.Status.COMPLETED and session.summary:
        return present.absolutize(session.summary, request)
    summary = build_summary(session, None)
    steps = list(session.steps.all())
    seconds = _active_seconds(session, steps)
    with transaction.atomic():
        locked = ReviewSession.objects.select_for_update().get(pk=session.pk)
        if locked.status == ReviewSession.Status.COMPLETED and locked.summary:
            return present.absolutize(locked.summary, request)
        locked.status = ReviewSession.Status.COMPLETED
        locked.finished_at = timezone.now()
        locked.summary = summary
        locked.active_seconds = seconds
        locked.save(update_fields=["status", "finished_at", "summary", "active_seconds"])
    if summary["reviewed"]:
        try:
            from learning.services.activity import record_activity

            record_activity(session.user, "vocab_review", seconds=seconds, count=summary["reviewed"])
        except Exception:
            logger.exception("Lug'at faolligini yozib bo'lmadi (session=%s)", session.pk)
    return present.absolutize(summary, request)
