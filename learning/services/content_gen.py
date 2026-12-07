"""Dars kontentini (eslatmalar, topshiriq savollari) Claude bilan bir marta generatsiya qilish.

Natija DB'ga yoziladi (admin tahrirlay oladi) va `export_lesson_content` bilan seed JSON'ga eksport qilinadi —
production seed API chaqiruvlarisiz deterministik bo'ladi (DECISIONS.md: Courses).
"""
import json
import logging
import re
import time
from dataclasses import dataclass

import anthropic
from django.conf import settings

from learning import validators
from learning.seed import catalog

logger = logging.getLogger(__name__)

QUESTION_COUNTS = {name: spec["questions"] for name, spec in catalog.TASK_TEMPLATES.items()}
NUMBER_WORDS_UZ = {1: "bitta", 2: "ikkita", 3: "uchta", 4: "to‘rtta"}

SYSTEM_PROMPT = """You are an experienced EFL teacher and materials writer. You write lesson content for a mobile English course whose learners are native Uzbek speakers. Learners see English sentences (the target language) and all explanations in Uzbek.

UZBEK LANGUAGE RULES (very important):
- Write modern standard Uzbek in the Latin alphabet. Letters o‘ and g‘ are written with the turned comma ‘ (U+2018): o‘, g‘, O‘, G‘ (e.g. to‘g‘ri, so‘z, bo‘ladi, o‘tgan). The glottal stop (tutuq belgisi) is ’ (U+2019): fe’l, ma’no, ta’kid, sur’at. Never use the ASCII apostrophe ' in Uzbek words.
- Never use Turkish words or letters. The letters ç ş ğ ı ö ü İ must never appear. Use Uzbek words: "va" (not "ve"), "fe’l" (not "fiil"), "gap" (not "cümle"), "misol" (not "örnek"), "uchun" (not "için"), "emas" (not "değil"), "ko‘p" (not "çok"), "javob", "savol", "so‘z", "ega" (grammatical subject), "kesim" (predicate), "ot" (noun), "sifat" (adjective), "ravish" (adverb), "olmosh" (pronoun), "predlog" (preposition), "artikl", "zamon" (tense), "inkor" (negative form), "so‘roq" (question form), "birlik" / "ko‘plik" (singular / plural), "uchinchi shaxs" (third person), "qoida", "qo‘shimcha" (suffix).
- Use the polite "siz" form. Keep explanations short, clear and friendly, like a good teacher talking to an A1–B1 learner.
- Inside Uzbek text, quote English words and examples with “ ” (e.g. Ega “she” bo‘lganda ...). Grammar labels may stay in English (Present Simple, -s/-es, don’t / doesn’t).

ENGLISH CONTENT RULES:
- Natural, correct, everyday English at the stated CEFR level. Short sentences (5–12 words). Only test what this lesson teaches (plus earlier lessons). Use a mix of names and places (Aziz, Malika, Tashkent, Samarkand, Tom, Anna, London...). No sentence may repeat across questions.
- Fill-gap questions: exactly one gap. "before" + answer + "after" must form the full sentence (watch spaces: before usually ends with a space, after usually starts with a space or punctuation). When the missing word could be ambiguous (verb forms, comparatives, pronouns, articles...), put the base word in parentheses right after the gap at the start of "after", e.g. before "My brother ", after " (play) football every Saturday.", answer "plays". "full_sentence" is the complete sentence WITHOUT the parentheses hint. The answer REPLACES the word in parentheses, so it must contain that word in its correct form (e.g. "(buy)" → "is going to buy", "(swim)" → "can swim"); never leave the parenthesised word out of the answer. accepted_answers lists every correct answer (include both contracted and full forms, e.g. ["don't like", "do not like"]); answers are 1–3 words. hint_uz guides the learner without giving the answer. correct_feedback_uz states the rule in one sentence. wrong_feedback_uz tells what to check without revealing the answer. reveal_title_uz is exactly "To‘g‘ri javob: <first accepted answer>". reveal_explanation_uz explains why (e.g. "go → goes. ...").
- Multiple-choice questions: exactly 4 options, exactly one correct; distractors are typical learner mistakes. Use ___ for a gap in the prompt. Spread correct_index over 0–3 (do not always use the same position). explanation_uz explains why the answer is right and why the main distractors are wrong.
- lesson_review questions are 2 harder multiple-choice questions that check the key rule of the lesson.

NOTES ("Dars eslatmalari"):
- 2–4 rules. label is short (English like "He / She / It" or Uzbek like "Inkor", "So‘roq"); rule_uz is a short formula in Uzbek (e.g. "+ fe’l-s/-es", "don’t / doesn’t + fe’l"); accent is the key fragment of rule_uz to highlight (or "" if none); example_text is one short English sentence (or "" if none) and example_bold lists the words in it to bold.
- example: one natural English sentence using the lesson grammar and containing one useful word a learner may not know; token is that word exactly as written in the sentence.

Also write description_uz (1–2 sentences: what the learner will learn, ending with how many tasks to do after the video) and review_tip_uz (one short rule reminder in Uzbek plus one English example sentence).

Follow the style of this hand-written example lesson exactly (same tone, length and level of detail):
{example}
"""


def _gold_example():
    from learning.seed import lesson9

    data = {
        "lesson": "General English — A2 · Lesson 9 · Present Simple",
        "description_uz": lesson9.DESCRIPTION_UZ,
        "review_tip_uz": lesson9.REVIEW_TIP_UZ,
        "notes": lesson9.NOTES,
        "fill_gaps": lesson9.FILL_GAPS[:3],
        "multiple_choice": lesson9.MULTIPLE_CHOICE[3:5],
        "lesson_review": lesson9.LESSON_REVIEW[:1],
    }
    return json.dumps(data, ensure_ascii=False, indent=1)


def _str():
    return {"type": "string"}


def _str_list():
    return {"type": "array", "items": {"type": "string"}}


def _obj(props):
    return {"type": "object", "properties": props, "required": list(props), "additionalProperties": False}


FILL_GAP_SCHEMA = _obj({
    "topic_tag": _str(), "before": _str(), "after": _str(), "accepted_answers": _str_list(), "hint_uz": _str(),
    "correct_feedback_uz": _str(), "full_sentence": _str(), "full_sentence_bold": _str_list(),
    "wrong_feedback_uz": _str(), "reveal_title_uz": _str(), "reveal_explanation_uz": _str(),
})
MC_SCHEMA = _obj({"topic_tag": _str(), "prompt": _str(), "options": _str_list(), "correct_index": {"type": "integer"},
                  "explanation_uz": _str()})
NOTES_SCHEMA = _obj({
    "rules": {"type": "array", "items": _obj({"label": _str(), "rule_uz": _str(), "accent": _str(),
                                              "example_text": _str(), "example_bold": _str_list()})},
    "example": _obj({"text": _str(), "token": _str()}),
})


def output_schema(plan):
    props = {"description_uz": _str(), "review_tip_uz": _str(), "notes": NOTES_SCHEMA}
    for task_type in plan:
        item = FILL_GAP_SCHEMA if task_type == "fill_gaps" else MC_SCHEMA
        props[task_type] = {"type": "array", "items": item}
    return _obj(props)


def build_user_prompt(course, lesson, plan, all_titles, feedback=None):
    titles = "\n".join(f"{n}. {t}" + ("   <- THIS LESSON" if n == lesson.number else "") for n, t in all_titles)
    counts = ", ".join(f"{t}: exactly {QUESTION_COUNTS[t]} questions" for t in plan)
    text = (
        f"Course: {course.title} (CEFR {course.cefr}, level label {course.level_label}).\n"
        f"Course syllabus:\n{titles}\n\n"
        f"Write the content for lesson {lesson.number}: \"{lesson.title}\".\n"
        f"Tasks of this lesson, in order: {counts}.\n"
        f"The description must end with: \"Videodan so‘ng {NUMBER_WORDS_UZ.get(len(plan), len(plan))} topshiriqni bajaring.\"\n"
        f"Use topic_tag \"{lesson.title}\" (or a short sub-topic of it) for every question."
    )
    if feedback:
        text += "\n\nYour previous answer was rejected for these reasons — fix all of them:\n- " + "\n- ".join(feedback)
    return text


# ---------------------------------------------------------------- Normalizatsiya va tekshiruv

TURKISH_CHARS = re.compile(r"[çşğıöüÇŞĞİÖÜ]")
_OG_APOS = re.compile(r"([oOgG])['ʻ’`ʼ](?!s\b)")
_OTHER_APOS = re.compile(r"(?<=[A-Za-z])['ʼ`](?=[A-Za-z])")


def fix_uz(text):
    text = _OG_APOS.sub(lambda m: m.group(1) + "‘", text or "")
    return _OTHER_APOS.sub("’", text).strip()


def fix_en(text):
    return (text or "").replace("'", "’")


def _norm_sentence(text):
    text = re.sub(r"\s*\([^)]*\)", "", text or "")
    text = text.replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", " ", text).strip().lower()


def convert(raw, plan):
    """Claude javobini saqlanadigan shaklga keltiradi. Qaytaradi: (data, errors)."""
    errors = []
    uz_check = []

    rules = []
    for rule in raw["notes"]["rules"]:
        item = {"label": fix_uz(rule["label"]), "rule_uz": fix_uz(rule["rule_uz"])}
        accent = fix_uz(rule.get("accent", ""))
        if accent and accent in item["rule_uz"]:
            item["accent"] = accent
        if rule.get("example_text", "").strip():
            ex_text = fix_en(rule["example_text"].strip())
            item["example"] = {"text": ex_text, "bold": [fix_en(b) for b in rule.get("example_bold", []) if b.strip()]}
        uz_check += [item["label"], item["rule_uz"]]
        rules.append(item)
    if not 1 <= len(rules) <= 5:
        errors.append("notes.rules must have 2–4 rules")
    example_text = fix_en(raw["notes"]["example"]["text"].strip())
    token = validators.token_for(example_text, fix_en(raw["notes"]["example"]["token"].strip()))
    examples = []
    if example_text:
        examples.append({"text": example_text, "tokens": [token] if token else []})
        if not token:
            errors.append("notes.example.token must appear exactly in notes.example.text")
    notes = {"rules": rules, "examples": examples}

    data = {
        "description_uz": fix_uz(raw["description_uz"]),
        "review_tip_uz": fix_uz(raw["review_tip_uz"]),
        "notes": notes,
        "tasks": [],
    }
    uz_check += [data["description_uz"], data["review_tip_uz"]]

    for order, task_type in enumerate(plan, start=1):
        items = raw.get(task_type) or []
        expected = QUESTION_COUNTS[task_type]
        if len(items) < expected:
            errors.append(f"{task_type} must contain exactly {expected} questions (got {len(items)})")
        questions = []
        for i, q in enumerate(items[:expected], start=1):
            if task_type == "fill_gaps":
                q = {
                    "topic_tag": q["topic_tag"].strip(),
                    "before": fix_en(q["before"]), "after": fix_en(q["after"]),
                    "accepted_answers": [a.strip() for a in q["accepted_answers"] if a.strip()],
                    "match": "case_insensitive_trim",
                    "hint_uz": fix_uz(q["hint_uz"]),
                    "correct_feedback_uz": fix_uz(q["correct_feedback_uz"]),
                    "full_sentence": fix_en(q["full_sentence"].strip()),
                    "full_sentence_bold": [fix_en(b.strip()) for b in q["full_sentence_bold"] if b.strip()],
                    "wrong_feedback_uz": fix_uz(q["wrong_feedback_uz"]),
                    "reveal_title_uz": fix_uz(q["reveal_title_uz"]),
                    "reveal_explanation_uz": fix_uz(q["reveal_explanation_uz"]),
                }
                if q["accepted_answers"]:
                    rebuilt = _norm_sentence(q["before"] + q["accepted_answers"][0] + q["after"])
                    if rebuilt != _norm_sentence(q["full_sentence"]):
                        errors.append(f"fill_gaps #{i}: before + accepted_answers[0] + after ≠ full_sentence "
                                      f"(\"{q['before']}{q['accepted_answers'][0]}{q['after']}\" vs \"{q['full_sentence']}\")")
                    q["reveal_title_uz"] = f"To‘g‘ri javob: {fix_en(q['accepted_answers'][0])}"
                if not q["full_sentence_bold"] and q["accepted_answers"]:
                    q["full_sentence_bold"] = [fix_en(q["accepted_answers"][0])]
                uz_check += [q[k] for k in validators.FILL_GAP_TEXT_FIELDS if k.endswith("_uz")]
            else:
                q = {
                    "topic_tag": q["topic_tag"].strip(),
                    "prompt": fix_en(q["prompt"].strip()),
                    "options": [fix_en(o.strip()) for o in q["options"]],
                    "correct_index": q["correct_index"],
                    "explanation_uz": fix_uz(q["explanation_uz"]),
                }
                if len(q["options"]) != 4:
                    errors.append(f"{task_type} #{i}: exactly 4 options required")
                uz_check.append(q["explanation_uz"])
            try:
                q = validators.validate_question_content(q, task_type=task_type)
            except ValueError as exc:
                errors.append(f"{task_type} #{i}: {exc}")
            questions.append(q)
        data["tasks"].append({"order": order, "type": task_type, "questions": questions})

    for text in uz_check:
        if TURKISH_CHARS.search(text or ""):
            errors.append(f"Turkish letters are not allowed in Uzbek text: \"{text[:80]}\"")
    try:
        validators.validate_notes(notes)
    except ValueError as exc:
        errors.append(f"notes: {exc}")
    return data, errors


# ---------------------------------------------------------------- Claude chaqiruvi


@dataclass
class GenerationResult:
    lesson_id: int
    data: dict = None
    errors: list = None
    usages: list = None
    latency_ms: int = 0
    model: str = ""


_client = None


def get_client():
    global _client
    if _client is None:
        _client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY or None, max_retries=2, timeout=300.0)
    return _client


def call_claude(system, user_prompt, schema, model, effort):
    """Bitta so'rov. Qaytaradi: (parsed_json, usage). Xato bo'lsa RuntimeError."""
    with get_client().messages.stream(
        model=model,
        max_tokens=32000,
        system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": user_prompt}],
        output_config={"effort": effort, "format": {"type": "json_schema", "schema": schema}},
    ) as stream:
        response = stream.get_final_message()
    if response.stop_reason == "refusal":
        raise RuntimeError("Claude so'rovni rad etdi (refusal)")
    if response.stop_reason == "max_tokens":
        raise RuntimeError("Claude javobi max_tokens'da kesildi")
    text = "".join(b.text for b in response.content if getattr(b, "type", "") == "text").strip()
    return json.loads(text), response.usage


def generate_lesson(course, lesson, plan, all_titles, model, effort, max_rounds=3):
    """Thread ichida chaqirish mumkin: DB'ga murojaat qilmaydi."""
    system = SYSTEM_PROMPT.replace("{example}", _gold_example())
    schema = output_schema(plan)
    result = GenerationResult(lesson_id=lesson.id, usages=[], model=model)
    feedback = None
    started = time.monotonic()
    for _ in range(max_rounds):
        try:
            raw, usage = call_claude(system, build_user_prompt(course, lesson, plan, all_titles, feedback),
                                     schema, model, effort)
            result.usages.append(usage)
        except (anthropic.APIError, RuntimeError, json.JSONDecodeError) as exc:
            logger.warning("Dars %s generatsiyasida xato: %s", lesson.id, exc)
            result.errors = [str(exc)]
            continue
        data, errors = convert(raw, plan)
        if not errors:
            result.data, result.errors = data, []
            break
        logger.info("Dars %s javobi rad etildi: %s", lesson.number, "; ".join(errors))
        result.errors = feedback = errors
    result.latency_ms = int((time.monotonic() - started) * 1000)
    return result
