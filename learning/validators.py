"""Savol va dars eslatmalari JSON shakllarini tekshirish (admin, seed va AI generatsiya uchun yagona joy).

Shakllar DATA_REQUIREMENTS.md §3 bo'yicha.
"""
import re

FILL_GAP = "fill_gap"
MULTIPLE_CHOICE = "multiple_choice"

KIND_FOR_TASK = {
    "fill_gaps": FILL_GAP,
    "multiple_choice": MULTIPLE_CHOICE,
    "lesson_review": MULTIPLE_CHOICE,
}

FILL_GAP_TEXT_FIELDS = [
    "hint_uz", "correct_feedback_uz", "full_sentence", "wrong_feedback_uz", "reveal_title_uz", "reveal_explanation_uz",
]

QUESTION_HELP = """
Bo'sh joy (Fill in the Gaps topshirig'i):
{"topic_tag": "Present Simple", "before": "She ", "after": " to school every morning.",
 "accepted_answers": ["goes"], "match": "case_insensitive_trim",
 "hint_uz": "...", "correct_feedback_uz": "...", "full_sentence": "She goes to school every morning.",
 "full_sentence_bold": ["goes"], "wrong_feedback_uz": "...", "reveal_title_uz": "To‘g‘ri javob: goes",
 "reveal_explanation_uz": "..."}
Test (Multiple Choice va Lesson Review topshiriqlari):
{"prompt": "Which sentence is grammatically correct?", "options": ["A", "B", "C", "D"],
 "correct_index": 1, "explanation_uz": "..."}
correct_index 0 dan boshlanadi (0 = A). Javoblar ilovaga yuborilmaydi — server tekshiradi.
""".strip()

NOTES_HELP = """
{"rules": [{"label": "I / You / We / They", "rule_uz": "+ fe’l", "example": {"text": "They work here.", "bold": ["work"]}},
           {"label": "He / She / It", "rule_uz": "+ fe’l-s/-es", "accent": "-s/-es", "example": {"text": "She works here.", "bold": ["works"]}},
           {"label": "Inkor", "rule_uz": "don’t / doesn’t + fe’l"}],
 "examples": [{"text": "My morning routine starts at seven.", "tokens": [{"start": 11, "end": 18, "text": "routine", "sense_id": null}]}]}
"accent" va "example" ixtiyoriy. tokens — bosiladigan so'zlar (start/end belgilar indeksi, end kirmaydi).
""".strip()


def _require_str(data, key, allow_empty=False):
    value = data.get(key)
    if not isinstance(value, str):
        raise ValueError(f"'{key}' matn bo'lishi kerak.")
    if not allow_empty and not value.strip():
        raise ValueError(f"'{key}' bo'sh bo'lmasligi kerak.")
    return value


def _require_str_list(data, key, allow_empty_list=False):
    value = data.get(key)
    if not isinstance(value, list) or not all(isinstance(v, str) and v.strip() for v in value):
        raise ValueError(f"'{key}' bo'sh bo'lmagan matnlar ro'yxati bo'lishi kerak.")
    if not value and not allow_empty_list:
        raise ValueError(f"'{key}' kamida bitta qiymatga ega bo'lishi kerak.")
    return value


def detect_kind(content):
    if isinstance(content, dict):
        if "options" in content or "correct_index" in content:
            return MULTIPLE_CHOICE
        if "accepted_answers" in content or "before" in content:
            return FILL_GAP
    return None


def validate_question_content(content, task_type=None):
    """Tekshiradi va (ortiqcha bo'shliqlarsiz) toza nusxasini qaytaradi. Xato bo'lsa ValueError."""
    if not isinstance(content, dict):
        raise ValueError("Savol mazmuni JSON obyekt bo'lishi kerak.")
    expected = KIND_FOR_TASK.get(task_type) if task_type else None
    kind = detect_kind(content)
    if expected and kind and kind != expected:
        raise ValueError(f"Bu topshiriq turi uchun '{expected}' shaklidagi savol kerak.")
    kind = expected or kind
    if kind == FILL_GAP:
        return _validate_fill_gap(content)
    if kind == MULTIPLE_CHOICE:
        return _validate_mc(content)
    raise ValueError("Savol shakli aniqlanmadi: 'accepted_answers' (bo'sh joy) yoki 'options' (test) bo'lishi kerak.")


def _validate_fill_gap(content):
    before = _require_str(content, "before", allow_empty=True)
    after = _require_str(content, "after", allow_empty=True)
    if not (before.strip() or after.strip()):
        raise ValueError("'before' yoki 'after' dan kamida bittasi to'ldirilishi kerak.")
    answers = _require_str_list(content, "accepted_answers")
    for key in FILL_GAP_TEXT_FIELDS:
        _require_str(content, key)
    bold = _require_str_list(content, "full_sentence_bold", allow_empty_list=True)
    match = content.get("match", "case_insensitive_trim")
    if match != "case_insensitive_trim":
        raise ValueError("'match' faqat 'case_insensitive_trim' bo'lishi mumkin.")
    topic = content.get("topic_tag", "")
    if not isinstance(topic, str):
        raise ValueError("'topic_tag' matn bo'lishi kerak.")
    allowed = {"before", "after", "accepted_answers", "match", "topic_tag", "full_sentence_bold", *FILL_GAP_TEXT_FIELDS}
    extra = set(content) - allowed - {"id", "order"}
    if extra:
        raise ValueError("Noma'lum maydonlar: " + ", ".join(sorted(extra)))
    clean = {key: content[key] for key in FILL_GAP_TEXT_FIELDS}
    clean.update({
        "topic_tag": topic.strip(), "before": before, "after": after,
        "accepted_answers": [a.strip() for a in answers], "match": match, "full_sentence_bold": bold,
    })
    return clean


def _validate_mc(content):
    prompt = _require_str(content, "prompt")
    options = _require_str_list(content, "options")
    if not 2 <= len(options) <= 6:
        raise ValueError("'options' 2 tadan 6 tagacha variantdan iborat bo'lishi kerak (dizaynda 4 ta).")
    if len({o.strip().lower() for o in options}) != len(options):
        raise ValueError("Variantlar takrorlanmasligi kerak.")
    index = content.get("correct_index")
    if not isinstance(index, int) or isinstance(index, bool) or not 0 <= index < len(options):
        raise ValueError("'correct_index' 0 dan boshlanadigan to'g'ri variant raqami bo'lishi kerak.")
    explanation = _require_str(content, "explanation_uz")
    topic = content.get("topic_tag", "")
    if not isinstance(topic, str):
        raise ValueError("'topic_tag' matn bo'lishi kerak.")
    extra = set(content) - {"prompt", "options", "correct_index", "explanation_uz", "topic_tag", "id", "order"}
    if extra:
        raise ValueError("Noma'lum maydonlar: " + ", ".join(sorted(extra)))
    clean = {"prompt": prompt.strip(), "options": [o.strip() for o in options], "correct_index": index,
             "explanation_uz": explanation.strip()}
    if topic.strip():
        clean["topic_tag"] = topic.strip()
    return clean


def question_prompt(content):
    """Natija ekrani uchun savol matni: bo'sh joy «___» bilan."""
    if not isinstance(content, dict):
        return ""
    if detect_kind(content) == FILL_GAP:
        return re.sub(r"\s+", " ", f"{content.get('before', '')}___{content.get('after', '')}").strip()
    return content.get("prompt", "")


def validate_notes(notes):
    if notes in (None, {}):
        return {}
    if not isinstance(notes, dict):
        raise ValueError("Eslatmalar JSON obyekt bo'lishi kerak.")
    extra = set(notes) - {"rules", "examples"}
    if extra:
        raise ValueError("Noma'lum maydonlar: " + ", ".join(sorted(extra)))
    rules = notes.get("rules", [])
    if not isinstance(rules, list):
        raise ValueError("'rules' ro'yxat bo'lishi kerak.")
    for i, rule in enumerate(rules, 1):
        if not isinstance(rule, dict):
            raise ValueError(f"rules[{i}] obyekt bo'lishi kerak.")
        _require_str(rule, "label")
        _require_str(rule, "rule_uz")
        if "accent" in rule and not isinstance(rule["accent"], str):
            raise ValueError(f"rules[{i}].accent matn bo'lishi kerak.")
        example = rule.get("example")
        if example is not None:
            if not isinstance(example, dict):
                raise ValueError(f"rules[{i}].example obyekt bo'lishi kerak.")
            _require_str(example, "text")
            _require_str_list(example, "bold", allow_empty_list=True)
    examples = notes.get("examples", [])
    if not isinstance(examples, list):
        raise ValueError("'examples' ro'yxat bo'lishi kerak.")
    for i, example in enumerate(examples, 1):
        if not isinstance(example, dict):
            raise ValueError(f"examples[{i}] obyekt bo'lishi kerak.")
        text = _require_str(example, "text")
        tokens = example.get("tokens", [])
        if not isinstance(tokens, list):
            raise ValueError(f"examples[{i}].tokens ro'yxat bo'lishi kerak.")
        for token in tokens:
            start, end = token.get("start") if isinstance(token, dict) else None, token.get("end") if isinstance(token, dict) else None
            if not (isinstance(start, int) and isinstance(end, int) and 0 <= start < end <= len(text)):
                raise ValueError(f"examples[{i}].tokens: start/end matn chegarasida bo'lishi kerak.")
    return notes


def token_for(text, word):
    """Misol gapidagi so'z uchun {start, end, text, sense_id} (topilmasa None)."""
    match = re.search(r"\b" + re.escape(word) + r"\b", text, flags=re.IGNORECASE)
    if not match:
        return None
    return {"start": match.start(), "end": match.end(), "text": text[match.start():match.end()], "sense_id": None}
