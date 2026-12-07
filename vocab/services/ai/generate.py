"""AI kontent generatorlari. Hammasi sof funksiyalar: dict/SVG matn qaytaradi, bazaga yozmaydi."""
import logging
import re
from concurrent.futures import ThreadPoolExecutor

from django.db import close_old_connections

from vocab.services import matching
from vocab.services.svg import SVGRejected, sanitize_svg

from . import prompts
from .client import AIError, call, log_result

logger = logging.getLogger(__name__)

_OG = re.compile(r"([oOgG])['`ʻʼ’‘]")
_APOS = re.compile(r"(?<=\w)(?<![oOgG])['`ʻʼ‘](?=\w)")


def fix_uz(text: str) -> str:
    """O‘zbekcha apostroflarni to'g'rilaydi: o‘/g‘ uchun ‘ (U+2018), tutuq belgisi uchun ’ (U+2019)."""
    if not text:
        return ""
    text = _OG.sub(lambda m: m.group(1) + "‘", text.strip())
    return _APOS.sub("’", text)


def fix_highlight(sentence: str, highlight: str, word: str) -> str:
    """highlight gapda aynan uchrashi kerak; aks holda gapdan mos shaklni topamiz."""
    sentence = sentence or ""
    for cand in (highlight, word):
        if cand:
            m = re.search(r"\b" + re.escape(cand) + r"[\w’'-]*", sentence, re.I)
            if m:
                return m.group(0)
    target = matching.lemma(matching.normalize(word).split(" ")[0]) if word else ""
    for raw in re.findall(r"[A-Za-z’'\-]+", sentence):
        if target and matching._same(raw.lower(), target):
            return raw
    return highlight or word


def _uz_fields(d: dict) -> dict:
    return {k: (fix_uz(v) if k.endswith("_uz") and isinstance(v, str) else v) for k, v in d.items()}


def _clean_list(items, limit=8):
    out = []
    for item in items or []:
        item = (item or "").strip()
        if item and item.lower() not in {x.lower() for x in out}:
            out.append(item)
    return out[:limit]


# --- lug'at yozuvi -------------------------------------------------------------------------------------------

def generate_entry(query: str, context_sentence: str = "", max_senses: int = 4, user=None) -> dict:
    prompt = f"Query: {query!r}\nMaximum number of senses: {max_senses}\n"
    if context_sentence:
        prompt += (f"The learner met the word in this sentence: {context_sentence!r}. The meaning used in this "
                   "sentence MUST be one of the senses; give its index (0-based) as context_sense_index.\n")
    else:
        prompt += "No context sentence: context_sense_index = null.\n"
    res = call(purpose="vocab_entry", system=prompts.ENTRY_SYSTEM, prompt=prompt, schema=prompts.ENTRY_SCHEMA,
               max_tokens=6000, timeout=90, user=user)
    data = res.data
    if not data.get("is_english_word") or not data.get("senses"):
        raise AIError("So'z topilmadi", "not_a_word")
    headword = matching.normalize(data.get("headword") or query) or matching.normalize(query)
    senses = []
    for s in data["senses"][:max_senses]:
        word = (s.get("word_display") or headword).strip()
        ex = s.get("example") or {}
        text = (ex.get("text") or "").strip()
        senses.append({
            "pos": s["pos"], "word_display": word, "level": s.get("level", ""),
            "meaning_uz_short": fix_uz(s["meaning_uz_short"]).rstrip("."),
            "meaning_uz_full": fix_uz(s.get("meaning_uz_full") or s["meaning_uz_short"]).rstrip("."),
            "definition_en": (s.get("definition_en") or "").strip(),
            "examples": [{"text": text, "highlight": fix_highlight(text, ex.get("highlight", ""), word),
                          "translation_uz": fix_uz(ex.get("translation_uz", ""))}] if text else [],
            "synonyms": [x for x in _clean_list(s.get("synonyms"), 6) if x.lower() != word.lower()],
        })
    idx = data.get("context_sense_index")
    return {"headword": headword[:64], "ipa": (data.get("ipa") or "").strip()[:64], "senses": senses,
            "context_sense_index": idx if isinstance(idx, int) and 0 <= idx < len(senses) else None}


def _sense_block(sense: dict) -> str:
    lines = [f"Word: {sense['word']}", f"Part of speech: {sense['pos']}", f"Meaning (Uzbek): {sense['meaning_uz']}"]
    if sense.get("definition_en"):
        lines.append(f"Definition: {sense['definition_en']}")
    if sense.get("avoid"):
        lines.append("Do not reuse these existing situations: " + "; ".join(sense["avoid"]))
    fixed = sense.get("funny_fixed")
    if fixed:
        lines.append(
            "The funny mnemonic is already drawn and fixed — picture: " + fixed["image_description"]
            + f" Use exactly this sentence for it: {fixed['example_en']!r}. Write its translation_uz, explain_uz and "
            "clue_uz for this picture, and make the context scene's explanation_uz and hint_uz refer to this picture."
        )
    return "\n".join(lines)


def _clean_scenario(d: dict, word: str) -> dict:
    d = _uz_fields(d)
    d["example_en"] = d["example_en"].strip()
    d["highlight"] = fix_highlight(d["example_en"], d.get("highlight", ""), word)
    return d


def generate_sense_content(sense: dict, user=None) -> dict:
    """general + funny ssenariylar va bitta yangi vaziyat sahnasi (matn + rasm tavsifi)."""
    prompt = _sense_block(sense) + "\nWrite the general scenario, the funny mnemonic and the context scene."
    res = call(purpose="vocab_scenarios", system=prompts.SCENARIO_SYSTEM, prompt=prompt,
               schema=prompts.SENSE_CONTENT_SCHEMA, max_tokens=6000, timeout=90, user=user)
    data = res.data
    scene = _uz_fields(data["context_scene"])
    scene["answer_sentence_en"] = scene["answer_sentence_en"].strip()
    scene["highlight"] = fix_highlight(scene["answer_sentence_en"], scene.get("highlight", ""), sense["word"])
    return {"general": _clean_scenario(data["general"], sense["word"]),
            "funny": _clean_scenario(data["funny"], sense["word"]),
            "context_scene": scene}


def generate_personal_scenario(sense: dict, interest: str, user=None) -> dict:
    area = prompts.INTEREST_EN.get(interest, interest)
    prompt = (_sense_block(sense) + f"\nWrite ONE personal scenario for a learner interested in {area}. "
              "Return it in the same format as a general scenario.")
    res = call(purpose="vocab_personal", system=prompts.SCENARIO_SYSTEM, prompt=prompt,
               schema=prompts.SCENARIO_SCHEMA, max_tokens=4000, timeout=90, user=user)
    return _clean_scenario(res.data, sense["word"])


# --- SVG rasmlar ---------------------------------------------------------------------------------------------

def generate_svg(description: str, word: str = "", user=None, attempts: int = 2, defer_log=False):
    """(svg, [AIResult]) — tozalangan SVG. Muvaffaqiyatsiz bo'lsa AIError."""
    results, last = [], None
    for attempt in range(attempts):
        prompt = (f"Draw this scene: {description}\n"
                  f"(It illustrates the English word \"{word}\" — never write the word or any text in the picture.)")
        if last:
            prompt += f"\nYour previous SVG was rejected ({last}). Follow the RULES strictly and keep it compact."
        res = call(purpose="vocab_image", system=prompts.svg_system_blocks(), prompt=prompt, max_tokens=12000,
                   timeout=150, user=user, defer_log=defer_log)
        results.append(res)
        try:
            return sanitize_svg(res.data), results
        except SVGRejected as exc:
            last = str(exc)
            logger.warning("SVG rad etildi (%s, urinish %s): %s", word, attempt + 1, exc)
    raise AIError(f"SVG yaroqsiz: {last}", "svg_rejected")


def generate_svgs(jobs: list[tuple[str, str]], user=None, workers: int = 4) -> list:
    """[(description, word)] -> [svg | None], parallel. Xarajat asosiy oqimda yoziladi."""

    def one(job):
        try:
            return generate_svg(job[0], job[1], user=None, defer_log=True)
        except AIError as exc:
            logger.warning("Rasm yaratilmadi (%s): %s", job[1], exc)
            return None, []
        finally:
            close_old_connections()

    if not jobs:
        return []
    with ThreadPoolExecutor(max_workers=min(workers, len(jobs))) as pool:
        outcomes = list(pool.map(one, jobs))
    svgs = []
    for svg, results in outcomes:
        for r in results:
            log_result(r, user)
        svgs.append(svg)
    return svgs


# --- hikoya --------------------------------------------------------------------------------------------------

def generate_story(targets: list[dict], level: str, recall_key: str, user=None) -> dict:
    """targets: [{key, word, pos, meaning_uz}]; recall_key: 2-sahnadagi bo'shliq uchun so'z kaliti."""
    lines = [f"Learner level: {level}", "Target words:"]
    for t in targets:
        lines.append(f"- key {t['key']}: \"{t['word']}\" ({t['pos']}) = {t['meaning_uz']}")
    lines.append(f"Use key {recall_key} as the recall gap in scene 2.")
    res = call(purpose="vocab_story", system=prompts.STORY_SYSTEM, prompt="\n".join(lines),
               schema=prompts.STORY_SCHEMA, max_tokens=5000, timeout=90, user=user)
    return res.data


# --- kontekstdan ma'noni aniqlash ----------------------------------------------------------------------------

def disambiguate(sentence: str, token: str, senses: list[dict], user=None, timeout: float = 9.0) -> dict:
    lines = [f"Sentence: {sentence!r}", f"Token: {token!r}"]
    if senses:
        lines.append("Known senses:")
        for i, s in enumerate(senses, 1):
            lines.append(f"{i}. ({s['pos']}) {s['meaning_uz']} — {s.get('definition_en', '')}")
    else:
        lines.append("No known senses: matched_sense = null, alternatives = [].")
    res = call(purpose="vocab_disambiguate", system=prompts.DISAMBIGUATE_SYSTEM, prompt="\n".join(lines),
               schema=prompts.DISAMBIGUATE_SCHEMA, max_tokens=2000, timeout=timeout, effort="low", user=user,
               max_retries=0)
    data = _uz_fields(res.data)
    data["meaning_uz"] = fix_uz(data.get("meaning_uz", "")).rstrip(".")
    return data
