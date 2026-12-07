"""Mashq oxiridagi hikoya: sessiya so'zlaridan 3 sahnali hikoya, 2-sahnada eslash bo'shlig'i (§5 shakli)."""
import logging
import re

from vocab.models import ReviewStep, Sense, Story, UserWord

from . import present
from .ai import generate
from .ai.client import AIError

logger = logging.getLogger(__name__)
MAX_TARGETS = 5


def _session_words(session) -> list[UserWord]:
    words, seen = [], set()
    steps = (session.steps.filter(counted=True, requeue_of__isnull=True).exclude(user_word=None)
             .select_related("user_word__sense__entry").order_by("index"))
    for st in steps:
        if st.user_word_id not in seen:
            seen.add(st.user_word_id)
            words.append(st.user_word)
    return words[:MAX_TARGETS]


def _recall_word(session, words):
    """Bo'shliq uchun: avval mashqda mustaqil eslash bo'lgan so'z, keyin yangi bo'lmagan so'z."""
    recall_ids = set(session.steps.filter(type__in=[ReviewStep.Type.REVERSE_RECALL, ReviewStep.Type.CONTEXT_TRANSFER])
                     .values_list("user_word_id", flat=True))
    for uw in words:
        if uw.id in recall_ids:
            return uw
    new_ids = set(session.steps.filter(type=ReviewStep.Type.ENCODING).values_list("user_word_id", flat=True))
    for uw in words:
        if uw.id not in new_ids:
            return uw
    return words[0]


def _image_for(sense, used: set):
    by_kind = {s.kind: s for s in sense.scenarios.all() if s.illustration_id and s.kind != "personal"}
    options = [by_kind[k].illustration for k in ("funny", "general") if k in by_kind]
    options += [i for i in sense.illustrations.filter(kind="story")]
    for ill in options:
        if ill.id not in used:
            return ill
    return options[0] if options else None


def _segments(sentence: str, targets: list, key_to_sense: dict) -> list:
    """Gapni [{t}, {t, sense_id}] bo'laklarga ajratadi (maqsad so'zlar bosiladigan)."""
    marks = []
    for t in targets:
        sense = key_to_sense.get(t.get("key"))
        surface = (t.get("surface") or "").strip()
        if not sense or not surface:
            continue
        m = re.search(r"\b" + re.escape(surface) + r"\b", sentence, re.I)
        if m and not any(a < m.end() and m.start() < b for a, b, _ in marks):
            marks.append((m.start(), m.end(), sense.id))
    marks.sort()
    out, pos = [], 0
    for a, b, sid in marks:
        if a > pos:
            out.append({"t": sentence[pos:a]})
        out.append({"t": sentence[a:b], "sense_id": sid})
        pos = b
    if pos < len(sentence):
        out.append({"t": sentence[pos:]})
    return out


def _sense_for_usage(sense: Sense, pos: str | None) -> Sense:
    """Hikoyada so'z boshqa turkumda ishlatilgan bo'lsa (attempt: verb → noun), mos ma'noni bog'laymiz."""
    if not pos or pos == sense.pos:
        return sense
    other = sense.entry.senses.filter(pos=pos).order_by("order").first()
    return other or sense


def _word_card(sense, saved_ids):
    return {"word": sense.word_display, "ipa": sense.ipa_display, "pos": sense.pos,
            "meaning_uz": sense.meaning_uz_short, "in_library": sense.id in saved_ids}


def build_content(session, ai_data: dict | None, words, recall_uw) -> dict:
    user = session.user
    keys = {f"w{i}": uw.sense for i, uw in enumerate(words, 1)}
    saved_ids = set(UserWord.objects.filter(user=user).values_list("sense_id", flat=True))
    used_imgs, cards, scenes = set(), {}, []

    def link(targets):
        mapping = {}
        for t in targets:
            base = keys.get(t.get("key"))
            if base:
                mapping[t["key"]] = _sense_for_usage(base, t.get("pos"))
        return mapping

    def text_scene(index, sentence, targets):
        mapping = link(targets)
        segs = _segments(sentence, targets, mapping)
        first = next((mapping[t["key"]] for t in targets if t.get("key") in mapping), None) or words[0].sense
        ill = _image_for(keys.get(next((t["key"] for t in targets if t.get("key") in keys), "w1"), first), used_imgs)
        if ill:
            used_imgs.add(ill.id)
        for s in mapping.values():
            cards[str(s.id)] = _word_card(s, saved_ids)
        return {"index": index, "image_url": ill.file.url if ill else None, "image_focus": "50% 50%",
                "segments": segs, "narration_en": sentence}

    recall_sense = recall_uw.sense
    s1, s2, s3 = ai_data["scene1"], ai_data["scene2"], ai_data["scene3"]
    scenes.append(text_scene(1, s1["sentence"].strip(), s1.get("targets", [])))
    ill = _image_for(recall_sense, used_imgs)
    if ill:
        used_imgs.add(ill.id)
    before, after = s2["before"].strip(), s2["after"].strip()
    answer_word = (s2.get("answer_surface") or recall_sense.word_display).strip()
    if answer_word.lower() not in {recall_sense.word_display.lower()} and not answer_word.lower().startswith(
            recall_sense.word_display.lower()[:3]):
        answer_word = recall_sense.word_display
    scenes.append({"index": 2, "image_url": ill.file.url if ill else None, "image_focus": "50% 50%",
                   "recall": {"before": before, "after": after, "answer_sense_id": recall_sense.id,
                              "answer_word": answer_word, "meaning_uz": recall_sense.meaning_uz_short,
                              "synonyms": recall_sense.synonyms or []},
                   "narration_en": f"{before} ... {after}".strip()})
    cards[str(recall_sense.id)] = _word_card(recall_sense, saved_ids)
    scenes.append(text_scene(3, s3["sentence"].strip(), s3.get("targets", [])))
    return {"target_words": [uw.sense.word_display for uw in words], "scenes": scenes, "word_cards": cards}


def template_story(words, recall_uw) -> dict:
    """AI ishlamasa: ssenariy misollaridan oddiy hikoya (xarajatsiz zaxira)."""
    others = [uw for uw in words if uw.id != recall_uw.id] or [recall_uw]

    def example(uw):
        sc = uw.sense.scenarios.filter(kind__in=["funny", "general"]).order_by("-kind").first()
        if sc:
            return sc.example_en, sc.highlight
        ex = (uw.sense.examples or [{}])[0]
        return ex.get("text") or uw.sense.word_display, ex.get("highlight") or uw.sense.word_display

    def scene_from(uw, key):
        sentence, hl = example(uw)
        return {"sentence": sentence, "targets": [{"key": key, "surface": hl, "pos": uw.sense.pos}]}

    keys = {uw.id: f"w{i}" for i, uw in enumerate(words, 1)}
    rec_sentence, rec_hl = example(recall_uw)
    m = re.search(re.escape(rec_hl), rec_sentence, re.I)
    if m:
        before, after, surface = rec_sentence[:m.start()], rec_sentence[m.end():], m.group(0)
    else:
        before, after, surface = rec_sentence, "", recall_uw.sense.word_display
    last = others[-1] if len(others) > 1 else others[0]
    return {"scene1": scene_from(others[0], keys[others[0].id]),
            "scene2": {"before": before, "after": after, "answer_key": keys[recall_uw.id], "answer_surface": surface},
            "scene3": scene_from(last, keys[last.id])}


def generate_for(story: Story) -> Story:
    session = story.session
    words = _session_words(session)
    if not words:
        story.status, story.error = Story.Status.FAILED, "so'zlar yo'q"
        story.save(update_fields=["status", "error"])
        return story
    recall_uw = _recall_word(session, words)
    targets = [{"key": f"w{i}", "word": uw.sense.word_display, "pos": uw.sense.pos,
                "meaning_uz": uw.sense.meaning_uz_short} for i, uw in enumerate(words, 1)]
    recall_key = f"w{words.index(recall_uw) + 1}"
    generated_by = "ai"
    try:
        ai_data = generate.generate_story(targets, story.level, recall_key, user=session.user)
        ai_data["scene2"]["answer_key"] = recall_key
        content = build_content(session, ai_data, words, recall_uw)
    except (AIError, KeyError, TypeError, AttributeError) as exc:
        logger.warning("Hikoya AI bilan yaratilmadi (story=%s): %s — shablon ishlatiladi", story.pk, exc)
        generated_by = "template"
        content = build_content(session, template_story(words, recall_uw), words, recall_uw)
    story.content = content
    story.generated_by = generated_by
    story.status = Story.Status.READY
    story.save(update_fields=["content", "generated_by", "status"])
    return story


def story_json(story: Story, request) -> dict:
    step = story.session.steps.filter(type=ReviewStep.Type.STORY).first()
    data = {"id": story.id, "status": story.status, "level": story.level, "session_id": story.session_id,
            "step_id": step.id if step else None, "generated_by": story.generated_by or None}
    if story.status == Story.Status.READY:
        data.update(present.absolutize(story.content, request))
    else:
        data.update({"target_words": [uw.sense.word_display for uw in _session_words(story.session)],
                     "scenes": [], "word_cards": {}})
    return data


