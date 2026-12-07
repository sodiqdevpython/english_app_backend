"""Suhbatdan keyingi hisobot: verbatim transkript -> ravonlik -> talaffuz -> grammatika/so'z boyligi (Claude)."""
import json
import logging
from collections import Counter

from django.db import transaction
from django.utils import timezone

from speaking.models import AISettings, Conversation, Report, Turn
from speaking.services.llm.claude import get_llm
from speaking.services.stt import router as stt_router

from . import fluency, pronunciation

logger = logging.getLogger(__name__)

DISCLAIMER_UZ = (
    "Talaffuz bahosi taxminiy: nutqni tanish tizimi so'zni noto'g'ri eshitsa, solishtiruv ham xato bo'lishi mumkin. "
    "Uni aniq baho emas, maslahat sifatida qabul qiling."
)

REPORT_SCHEMA = {
    "type": "object",
    "properties": {
        "grammar_score": {"type": "integer", "description": "0-100"},
        "vocabulary_score": {"type": "integer", "description": "0-100"},
        "estimated_level": {"type": "string", "description": "CEFR, e.g. B1, B1+, B2"},
        "errors": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "type": {"type": "string", "enum": ["grammar", "vocabulary", "word_choice"]},
                    "turn_order": {"type": "integer"},
                    "original": {"type": "string"},
                    "corrected": {"type": "string"},
                    "explanation_uz": {"type": "string"},
                },
                "required": ["type", "turn_order", "original", "corrected", "explanation_uz"],
                "additionalProperties": False,
            },
        },
        "new_vocabulary": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "word": {"type": "string"},
                    "meaning_uz": {"type": "string"},
                    "example": {"type": "string"},
                },
                "required": ["word", "meaning_uz", "example"],
                "additionalProperties": False,
            },
        },
        "pronunciation_tips": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {"word": {"type": "string"}, "tip_uz": {"type": "string"}},
                "required": ["word", "tip_uz"],
                "additionalProperties": False,
            },
        },
        "strengths_uz": {"type": "array", "items": {"type": "string"}},
        "next_steps_uz": {"type": "array", "items": {"type": "string"}},
        "summary_uz": {"type": "string"},
    },
    "required": [
        "grammar_score", "vocabulary_score", "estimated_level", "errors", "new_vocabulary",
        "pronunciation_tips", "strengths_uz", "next_steps_uz", "summary_uz",
    ],
    "additionalProperties": False,
}


def _clamp(value, lo=0, hi=100):
    try:
        return int(max(lo, min(hi, int(value))))
    except (TypeError, ValueError):
        return 0


def ensure_verbatim(conversation, turns):
    """Har bir o'quvchi gapini verbatim rejimda qayta o'tkazadi (suhbat paytidagi tez transkript baholashga yaramaydi)."""
    for turn in turns:
        if turn.role != Turn.Role.USER or turn.verbatim_text or not turn.audio:
            continue
        try:
            result = stt_router.transcribe(turn.audio.path, "verbatim", conversation=conversation,
                                           user=conversation.user)
        except Exception as exc:  # STT ishlamasa tez transkript bilan davom etamiz
            logger.warning("Navbat #%s verbatim transkripti olinmadi: %s", turn.order, exc)
            continue
        turn.verbatim_text = result.text
        turn.verbatim_words = result.words_as_dicts()
        turn.verbatim_provider = result.provider
        turn.save(update_fields=["verbatim_text", "verbatim_words", "verbatim_provider"])


def build_transcript(turns):
    lines = []
    for turn in turns:
        if turn.role == Turn.Role.AI:
            lines.append(f"[{turn.order}] AI: {turn.text}")
        else:
            lines.append(f"[{turn.order}] LEARNER: {turn.verbatim_text or turn.text}")
    return "\n".join(lines)


def build_prompt(conversation, turns, fluency_metrics, pron_items):
    pron_lines = [
        f"- {p['word']} (turn {p['turn_order']}): expected /{p['expected_ipa']}/, heard /{p['heard_ipa']}/"
        + (" [low recognition confidence]" if p.get("low_confidence") else "")
        for p in pron_items
    ]
    return (
        f"Topic: {conversation.topic.title_en} (level {conversation.topic.level})\n\n"
        "Transcript (learner lines are verbatim speech recognition; the number in brackets is turn_order):\n"
        f"{build_transcript(turns)}\n\n"
        "Fluency metrics (computed from timestamps, for context only):\n"
        f"{json.dumps({k: v for k, v in fluency_metrics.items() if k != 'score'}, ensure_ascii=False)}\n\n"
        "Pronunciation issues detected automatically (write one Uzbek tip for each, same order):\n"
        + ("\n".join(pron_lines) if pron_lines else "(none)")
        + "\n\nReturn the analysis as JSON matching the schema. Use turn_order numbers from the transcript."
    )


def _norm_sentence(text):
    return " ".join("".join(ch for ch in (text or "").lower() if ch.isalnum() or ch.isspace() or ch == "'").split())


def filter_errors(errors_list):
    """Model ba'zan to'g'ri gapni ham 'xato' deb qaytaradi: original == corrected bo'lsa olib tashlaymiz."""
    result, seen = [], set()
    for err in errors_list:
        original, corrected = _norm_sentence(err.get("original")), _norm_sentence(err.get("corrected"))
        if not original or not corrected or original == corrected or (original, corrected) in seen:
            continue
        seen.add((original, corrected))
        result.append(err)
    return result


def recurring_focus_notes(user, limit=5):
    """Oxirgi hisobotlardan eng ko'p takrorlangan xatolar (keyingi suhbatda AI shularni mashq qildiradi)."""
    reports = Report.objects.filter(conversation__user=user).order_by("-created_at")[:5]
    counter = Counter()
    examples = {}
    for report in reports:
        for err in report.content.get("errors", []):
            key = (err.get("explanation_uz") or "")[:60]
            corrected = err.get("corrected", "")
            original = err.get("original", "")
            if not corrected:
                continue
            counter[key] += 1
            examples.setdefault(key, f"'{original}' -> '{corrected}'")
    common = [examples[k] for k, _ in counter.most_common(limit)]
    return "; ".join(common)


def generate(conversation_id):
    conversation = Conversation.objects.select_related("topic", "user").get(pk=conversation_id)
    cfg = AISettings.load()
    turns = list(conversation.turns.order_by("order"))
    user_turns = [t for t in turns if t.role == Turn.Role.USER]

    ensure_verbatim(conversation, turns)
    turns = list(conversation.turns.order_by("order"))
    user_turns = [t for t in turns if t.role == Turn.Role.USER]

    fluency_metrics = fluency.compute([t.verbatim_words for t in user_turns])
    pron_score, pron_items, pron_available = pronunciation.analyze_conversation(
        [(t.order, t.audio.path if t.audio else None, t.verbatim_words) for t in user_turns]
    )

    if not user_turns:
        analysis = {
            "grammar_score": 0, "vocabulary_score": 0, "estimated_level": "", "errors": [], "new_vocabulary": [],
            "pronunciation_tips": [], "strengths_uz": [], "next_steps_uz": ["Keyingi safar ko'proq gapirib ko'ring."],
            "summary_uz": "Bu suhbatda o'quvchi gapirmadi, shuning uchun tahlil qilinadigan ma'lumot yo'q.",
        }
    else:
        prompt = build_prompt(conversation, turns, fluency_metrics, pron_items)
        analysis = get_llm().analyze_transcript(conversation, prompt, REPORT_SCHEMA, cfg)

    analysis["errors"] = filter_errors(analysis.get("errors", []))
    tips = {t.get("word", "").lower(): t.get("tip_uz", "") for t in analysis.get("pronunciation_tips", [])}
    for item in pron_items:
        item["tip_uz"] = tips.get(item["word"].lower(), "")

    scores = {
        "grammar": _clamp(analysis.get("grammar_score")),
        "vocabulary": _clamp(analysis.get("vocabulary_score")),
        "pronunciation": _clamp(pron_score) if pron_score is not None else 0,
        "fluency": _clamp(fluency_metrics.get("score")),
    }
    content = {
        "scores": scores,
        "estimated_level": analysis.get("estimated_level", ""),
        "fluency": {k: v for k, v in fluency_metrics.items() if k != "score"},
        "errors": analysis.get("errors", []),
        "pronunciation": pron_items,
        "pronunciation_model_used": pron_available,
        "new_vocabulary": analysis.get("new_vocabulary", []),
        "strengths_uz": analysis.get("strengths_uz", []),
        "next_steps_uz": analysis.get("next_steps_uz", []),
        "summary_uz": analysis.get("summary_uz", ""),
        "disclaimer_uz": DISCLAIMER_UZ,
    }
    with transaction.atomic():
        Report.objects.update_or_create(
            conversation=conversation,
            defaults=dict(
                grammar_score=scores["grammar"],
                vocabulary_score=scores["vocabulary"],
                pronunciation_score=scores["pronunciation"],
                fluency_score=scores["fluency"],
                estimated_level=content["estimated_level"][:8],
                content=content,
                model=cfg.report_model,
            ),
        )
        conversation.status = Conversation.Status.READY
        conversation.error_message = ""
        if not conversation.ended_at:
            conversation.ended_at = timezone.now()
        conversation.save(update_fields=["status", "error_message", "ended_at"])
    return content
