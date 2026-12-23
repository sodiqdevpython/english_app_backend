"""Suhbatdan keyingi hisobot — IELTS formatida (band 1-9, yarim ballar bilan).

Baho faqat o'quvchi AYTGAN GAPLAR mazmuniga qarab qo'yiladi (Claude Haiku): fikrning ochilishi va bog'lanishi,
so'z boyligi, grammatika. Tezlik, pauza va to'ldiruvchi so'zlar hisoblanmaydi. Talaffuz ham baholanmaydi: matnga
aylantirilgan nutqdan uni bilib bo'lmaydi.

IELTS imtihonida har bir topshirilgan qism (Part 1/2/3) alohida baholanadi, umumiy ball shulardan chiqadi.
"""
import logging
import math
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

from django.db import connections, transaction
from django.utils import timezone

from speaking import prompts
from speaking.lang import tr
from speaking.models import AISettings, Conversation, Report, Turn
from speaking.services import hints, ielts
from speaking.services.llm.claude import get_llm, learner_name
from speaking.services.stt import router as stt_router

logger = logging.getLogger(__name__)

DISCLAIMER_UZ = (
    "Ball taxminiy: u faqat aytgan gaplaringiz matniga qarab qo'yiladi. Talaffuz baholanmaydi, chunki uni matndan "
    "bilib bo'lmaydi. Ba'zi so'zlar noto'g'ri eshitilgan bo'lishi ham mumkin — bunday so'zlar xato deb hisoblanmaydi."
)
DISCLAIMER_EN = (
    "The band is an estimate: it is based only on the text of what you said. Pronunciation is not assessed, because "
    "it can’t be judged from text. Some words may also have been misheard — such words are not counted as mistakes."
)


# Umumiy ballga qo'shimcha berilgan hisobotlarda izohga shu gap qo'shiladi (pastda: `allowance_of`).
ALLOWANCE_NOTE_UZ = " Shu sababli umumiy ball biroz foydangizga yaxlitlanadi."
ALLOWANCE_NOTE_EN = " For the same reason the overall band is rounded slightly in your favour."


def disclaimer(allowance: float, english: bool = False) -> str:
    if english:
        return DISCLAIMER_EN + (ALLOWANCE_NOTE_EN if allowance else "")
    return DISCLAIMER_UZ + (ALLOWANCE_NOTE_UZ if allowance else "")


def localized(content):
    """Saqlangan hisobot — so'rov tilida: doimiy izoh (`disclaimer_uz`) inglizcha so'rovda inglizcha qaytadi.

    AI yozgan izohlar (xulosa, kuchli tomonlar, maslahatlar) o'zbekcha saqlanadi va shundayligicha qoladi.
    """
    if not isinstance(content, dict) or not content.get("disclaimer_uz"):
        return content
    english = disclaimer(content.get("band_allowance") or 0, english=True)
    return {**content, "disclaimer_uz": tr(content["disclaimer_uz"], english)}


CRITERIA = ["coherence", "lexical", "grammar"]
MIN_BAND, MAX_BAND = 1.0, 9.0
BAND_HINT = "IELTS band from 1 to 9, in steps of 0.5"

ERROR_SHARES = ["none or almost none", "a few", "about a third", "about half", "most"]

# Model ball qo'yishdan OLDIN yozadigan kuzatuvlar. Sxemada ballardan oldin turadi: javob shu tartibda yoziladi,
# ya'ni ball dalilga tayanadi. (Shusiz kuchli javoblar ham 7 atrofida qolib ketar edi.)
EVIDENCE_SCHEMA = {
    "type": "object",
    "description": "What you observed in this section, noted before you choose its bands.",
    "properties": {
        "less_common_items": {
            "type": "array", "items": {"type": "string"},
            "description": "Up to 8 less common or idiomatic items the learner used correctly, in their exact words.",
        },
        "complex_structures": {
            "type": "array", "items": {"type": "string"},
            "description": "Kinds of complex structure the learner produced correctly.",
        },
        "error_sentences": {
            "type": "string", "enum": ERROR_SHARES,
            "description": "How many of the learner's sentences contain a real language error.",
        },
    },
    "required": ["less_common_items", "complex_structures", "error_sentences"],
    "additionalProperties": False,
}

REPORT_SCHEMA = {
    "type": "object",
    "properties": {
        "sections": {
            "type": "array",
            "description": "One item for each section named in the request, in the same order.",
            "items": {
                "type": "object",
                "properties": {
                    "part": {"type": "integer", "description": "1, 2 or 3 for an IELTS part; 0 for a free conversation"},
                    "evidence": EVIDENCE_SCHEMA,
                    "coherence": {"type": "number", "description": BAND_HINT},
                    "lexical": {"type": "number", "description": BAND_HINT},
                    "grammar": {"type": "number", "description": BAND_HINT},
                    "comment_uz": {"type": "string", "description": "1-2 sentences in Uzbek about this section"},
                },
                "required": ["part", "evidence", "coherence", "lexical", "grammar", "comment_uz"],
                "additionalProperties": False,
            },
        },
        "coherence_uz": {"type": "string", "description": "Uzbek comment on coherence across the whole session"},
        "lexical_uz": {"type": "string", "description": "Uzbek comment on vocabulary across the whole session"},
        "grammar_uz": {"type": "string", "description": "Uzbek comment on grammar across the whole session"},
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
        "strengths_uz": {"type": "array", "items": {"type": "string"}},
        "next_steps_uz": {"type": "array", "items": {"type": "string"}},
        "summary_uz": {"type": "string"},
    },
    "required": [
        "sections", "coherence_uz", "lexical_uz", "grammar_uz", "errors", "new_vocabulary",
        "strengths_uz", "next_steps_uz", "summary_uz",
    ],
    "additionalProperties": False,
}

PART_NAMES = {
    1: "Part 1 (introduction and interview)",
    2: "Part 2 (long turn on a cue card)",
    3: "Part 3 (discussion)",
}


def half_band(value) -> float:
    """IELTS yaxlitlashi: eng yaqin yarim ballga, .25 va .75 yuqoriga (6.25 -> 6.5, 6.75 -> 7.0)."""
    try:
        number = float(value)
    except (TypeError, ValueError):
        return MIN_BAND
    if math.isnan(number):
        return MIN_BAND
    return max(MIN_BAND, min(MAX_BAND, math.floor(number * 2 + 0.5) / 2))


def mean_band(values, allowance: float = 0.0) -> float:
    """O'rtacha ball, yarim ballga yaxlitlangan. `allowance` yaxlitlashdan oldin qo'shiladi (pastda: `allowance_of`)."""
    values = list(values)
    return half_band(sum(values) / len(values) + allowance) if values else MIN_BAND


MAX_ALLOWANCE = 1.0


def allowance_of(cfg) -> float:
    """Yakuniy ballga qo'shimcha (AISettings.report_band_allowance, standart 0.25).

    Nutqni telefon matnga aylantiradi va ba'zi so'zlarni noto'g'ri yozadi yoki tushirib qoldiradi, shuning uchun
    matn o'quvchi aslida aytganidan biroz yomonroq ko'rinadi. Buni qoplash uchun umumiy ball va qism bali
    o'rtachaga shu son qo'shilib yaxlitlanadi. Ballar 0.5 qadamda bo'lgani uchun natija yo o'zgarmaydi, yo yarim
    ballga ko'tariladi (o'rtacha 6.0 yoki 6.17 -> 6.5; 6.33 -> 6.5 — o'zi ham shunday edi). Mezon ballari
    (coherence, lexical, grammar) qo'shimchasiz, baholovchi qanday qo'ygan bo'lsa shunday qoladi.
    """
    try:
        value = float(getattr(cfg, "report_band_allowance", 0) or 0)
    except (TypeError, ValueError):
        return 0.0
    if math.isnan(value):
        return 0.0
    return max(0.0, min(MAX_ALLOWANCE, value))


def band_to_cefr(band: float) -> str:
    """Taxminiy CEFR darajasi (IELTS'ning rasmiy moslik jadvali bo'yicha)."""
    for floor, level in ((8.5, "C2"), (7.0, "C1"), (5.5, "B2"), (4.0, "B1"), (3.0, "A2")):
        if band >= floor:
            return level
    return "A1"


def band_to_percent(band: float) -> int:
    return int(round(band / MAX_BAND * 100))


VERBATIM_WORKERS = 4


def _transcribe_verbatim(conversation, turn, prefer_cloud, in_thread=False):
    try:
        return stt_router.transcribe(turn.audio.path, "verbatim", conversation=conversation, user=conversation.user,
                                     prefer_cloud=prefer_cloud)
    except Exception as exc:  # STT ishlamasa tez transkript bilan davom etamiz
        logger.warning("Navbat #%s verbatim transkripti olinmadi: %s", turn.order, exc)
        return None
    finally:
        if in_thread:  # oqim o'z DB ulanishini yopadi (ulanishlar oqimga bog'liq)
            connections.close_all()


def ensure_verbatim(conversation, turns):
    """Eski ilovalar (ovoz serverga keladi) uchun: har bir gapni verbatim rejimda qayta matnga aylantiradi.

    Yangi ilovada nutq telefonning o'zida matnga aylanadi (verbatim_text darhol to'ldiriladi), bu yerda ish qolmaydi.
    """
    todo = [t for t in turns if t.role == Turn.Role.USER and not t.verbatim_text and t.audio]
    cloud = AISettings.load().report_stt_cloud_first
    if len(todo) > 1:
        with ThreadPoolExecutor(max_workers=min(VERBATIM_WORKERS, len(todo))) as pool:
            results = list(pool.map(lambda t: _transcribe_verbatim(conversation, t, cloud, in_thread=True), todo))
    else:
        results = [_transcribe_verbatim(conversation, t, cloud) for t in todo]
    for turn, result in zip(todo, results):
        if result is None:
            continue
        turn.verbatim_text = result.text
        turn.verbatim_words = result.words_as_dicts()
        turn.verbatim_provider = result.provider
        turn.save(update_fields=["verbatim_text", "verbatim_words", "verbatim_provider"])


def build_transcript(turns, by_part=False, cue=None):
    """Transkript. IELTS'da qismlar sarlavha bilan ajratiladi, Part 2 sarlavhasida kartochka matni turadi."""
    lines, current = [], None
    for turn in turns:
        if by_part and turn.part and turn.part != current:
            current = turn.part
            lines.append(f"\n=== {PART_NAMES.get(current, f'Part {current}')} ===")
            if current == 2 and cue:
                points = "; ".join(cue.get("points") or [])
                lines.append(f"Cue card: {cue.get('prompt', '')} You should say: {points}.")
        if turn.role == Turn.Role.AI:
            lines.append(f"[{turn.order}] {'EXAMINER' if by_part else 'AI'}: {turn.text}")
        else:
            lines.append(f"[{turn.order}] LEARNER: {turn.verbatim_text or turn.text}")
    return "\n".join(lines).strip()


def sections_for(conversation, turns) -> list:
    """Baholanadigan bo'limlar: imtihon va mavzu bo'yicha mashqda o'quvchi gapirgan qismlar ([1, 2, 3]), erkin
    suhbatda bitta ([0])."""
    if conversation.is_scripted:
        return ielts.parts_spoken(turns) or [0]
    return [0]


def _shown_words(conversation) -> str:
    """Suhbat paytida ekranda turgan mavzu so'zlari (baholovchi ularni o'quvchi ishlatganini aytib o'tishi uchun)."""
    saved = conversation.hints or {}
    shown = [str(item.get("text") or "") for group in ("words", "collocations") for item in saved.get(group) or []]
    shown = [text for text in shown if text]
    if not shown:
        return ""
    return (
        "\nDuring the session the app showed the learner these useful words and phrases for the topic: "
        + "; ".join(shown) + ".\n"
        "If the learner used some of them correctly, say so in the vocabulary comment. Do not lower any band because "
        "they were not used."
    )


HOLD_NOTE = (
    "\nWhen the learner asked to hear a question again or to have it explained, the examiner did so. That is a normal "
    "part of the test: do not list such a request as a mistake and do not lower a band for it."
)


def build_prompt(conversation, turns, sections):
    if conversation.kind == Conversation.Kind.TOPIC:
        names = ", ".join(PART_NAMES.get(p, f"Part {p}") for p in sections)
        practice = conversation.practice_topic
        topic = f" on the topic \"{practice.title}\"" if practice else ""
        intro = (
            f"Session type: IELTS Speaking practice{topic}: only {names}. The examiner's lines are a fixed script.\n"
            f"Return one item in `sections` for it, with part = {', '.join(str(p) for p in sections)}."
            + _shown_words(conversation)
        )
        intro += HOLD_NOTE if (conversation.plan or {}).get("holds") else ""
        transcript = build_transcript(turns, by_part=True, cue=(conversation.plan or {}).get("cue"))
    elif conversation.kind == Conversation.Kind.IELTS:
        names = ", ".join(PART_NAMES.get(p, f"Part {p}") for p in sections)
        intro = (
            "Session type: mock IELTS Speaking test. The examiner's lines are a fixed script.\n"
            f"Sections the learner completed: {names}.\n"
            f"Return one item in `sections` for each of them, with part = {', '.join(str(p) for p in sections)}."
        )
        intro += HOLD_NOTE if (conversation.plan or {}).get("holds") else ""
        transcript = build_transcript(turns, by_part=True, cue=(conversation.plan or {}).get("cue"))
    else:
        topic = f" on the topic \"{conversation.topic.title_en}\"" if conversation.topic else ""
        intro = (
            f"Session type: free conversation with an AI partner{topic}.\n"
            "Return exactly one item in `sections`, with part = 0, for the whole conversation."
        )
        transcript = build_transcript(turns)
    name = learner_name(conversation.user)
    if name:
        intro += "\n" + prompts.LEARNER_NAME_REPORT.format(name=name)
    return (
        f"{intro}\n\n"
        "Transcript (the number in brackets is turn_order; LEARNER lines are automatic speech recognition):\n"
        f"{transcript}\n\n"
        "Assess the learner and return the result as JSON matching the schema. Use turn_order numbers from the "
        "transcript for the mistakes."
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


def _evidence(raw) -> dict:
    """Bo'lim bo'yicha model yozgan kuzatuvlar — hisobotda saqlanadi (ball nega shunday chiqqanini ko'rish uchun)."""
    raw = raw if isinstance(raw, dict) else {}
    share = raw.get("error_sentences")

    def texts(key):
        return [str(item)[:120] for item in raw.get(key) or [] if isinstance(item, str) and item.strip()][:8]

    return {
        "less_common_items": texts("less_common_items"),
        "complex_structures": texts("complex_structures"),
        "error_sentences": share if share in ERROR_SHARES else "",
    }


def score(analysis, sections, allowance: float = 0.0) -> dict:
    """Model bergan bo'lim ballaridan yakuniy ballar: qism bali, mezon bali va umumiy ball.

    `allowance` — umumiy ball va qism baliga yaxlitlashdan oldin qo'shiladigan son (`allowance_of`).
    """
    given = [s for s in analysis.get("sections", []) if isinstance(s, dict)]
    by_part = {s.get("part"): s for s in given}
    parts, evidence = [], []
    for index, part in enumerate(sections):
        raw = by_part.get(part) or (given[index] if index < len(given) else None)
        if raw is None:
            continue
        bands = {key: half_band(raw.get(key)) for key in CRITERIA}
        parts.append({"part": part, "band": mean_band(bands.values(), allowance), **bands,
                      "comment_uz": raw.get("comment_uz", "")})
        evidence.append({"part": part, **_evidence(raw.get("evidence"))})
    criteria = [
        {"key": key, "band": mean_band(p[key] for p in parts), "comment_uz": analysis.get(f"{key}_uz", "")}
        for key in CRITERIA
    ] if parts else []
    overall = mean_band((c["band"] for c in criteria), allowance) if criteria else None
    return {"overall_band": overall, "criteria": criteria, "parts": parts, "evidence": evidence}


def generate(conversation_id):
    conversation = Conversation.objects.select_related("topic", "practice_topic", "user").get(pk=conversation_id)
    cfg = AISettings.load()
    turns = list(conversation.turns.order_by("order"))

    ensure_verbatim(conversation, turns)
    turns = list(conversation.turns.order_by("order"))
    user_turns = [t for t in turns if t.role == Turn.Role.USER]
    sections = sections_for(conversation, turns)

    if not user_turns:
        analysis = {
            "sections": [], "errors": [], "new_vocabulary": [],
            "strengths_uz": [], "next_steps_uz": ["Keyingi safar ko'proq gapirib ko'ring."],
            "summary_uz": "Bu suhbatda o'quvchi gapirmadi, shuning uchun baholanadigan narsa yo'q.",
        }
    else:
        prompt = build_prompt(conversation, turns, sections)
        analysis = get_llm().analyze_transcript(conversation, prompt, REPORT_SCHEMA, cfg)

    allowance = allowance_of(cfg)
    scored = score(analysis, sections, allowance)
    overall = scored["overall_band"]
    band_of = {c["key"]: c["band"] for c in scored["criteria"]}
    is_ielts = conversation.kind == Conversation.Kind.IELTS
    content = {
        "format": "ielts",
        "kind": conversation.kind,
        "overall_band": overall,
        "criteria": scored["criteria"],
        # Qismlar bo'yicha baho faqat imtihonda ko'rsatiladi (erkin suhbat bitta bo'lim)
        "parts": scored["parts"] if is_ielts else [],
        # Ballar tayangan kuzatuvlar, bo'lim bo'yicha: [{"part", "less_common_items", "complex_structures",
        # "error_sentences"}] — ball nega shunday chiqqanini tekshirish uchun (ilova hozircha ko'rsatmaydi)
        "evidence": scored["evidence"],
        "estimated_level": band_to_cefr(overall) if overall else "",
        "errors": filter_errors(analysis.get("errors", [])),
        "new_vocabulary": analysis.get("new_vocabulary", []),
        "strengths_uz": analysis.get("strengths_uz", []),
        "next_steps_uz": analysis.get("next_steps_uz", []),
        "summary_uz": analysis.get("summary_uz", ""),
        "disclaimer_uz": disclaimer(allowance),
        # Umumiy ball va qism baliga yaxlitlashdan oldin qo'shilgan son (0 — qo'shilmagan)
        "band_allowance": allowance,
        # Suhbat paytida ko'rsatilgan so'zlardan o'quvchi o'zi ishlatganlari (matndan topiladi, AI baholamaydi)
        "used_phrases": hints.used_in_turns(turns, conversation.hints),
        "shown_phrases": hints.total(conversation.hints),
    }
    with transaction.atomic():
        Report.objects.update_or_create(
            conversation=conversation,
            defaults=dict(
                overall_band=overall,
                # 0-100 baholar eski ilovalar uchun band'dan hisoblab qo'yiladi
                grammar_score=band_to_percent(band_of.get("grammar", 0)),
                vocabulary_score=band_to_percent(band_of.get("lexical", 0)),
                fluency_score=band_to_percent(band_of.get("coherence", 0)),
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
