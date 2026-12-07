"""Lug'at AI promptlari va JSON sxemalari."""
from functools import lru_cache
from pathlib import Path

SEED_IMAGES = Path(__file__).resolve().parents[2] / "seed" / "images"
STYLE_REFERENCE_FILES = [
    "word_obvious_elephant_behind_tree.svg",
    "word_obvious_chocolate_face_kitchen.svg",
    "word_attempt_reaching_jar.svg",
]
POS_ENUM = ["noun", "verb", "adjective", "adverb", "phrasal verb", "phrase", "idiom", "preposition",
            "conjunction", "pronoun", "determiner", "interjection"]
LEVEL_ENUM = ["A1", "A2", "B1", "B2", "C1", "C2"]
INTERESTS = ["IT", "Gaming", "Futbol", "Sayohat", "Biznes", "Kino", "Musiqa"]
INTEREST_EN = {"IT": "software, computers and programming", "Gaming": "video games", "Futbol": "football (soccer)",
               "Sayohat": "travel", "Biznes": "business and work", "Kino": "movies and cinema",
               "Musiqa": "music"}

UZBEK_RULES = """UZBEK LANGUAGE RULES (very important):
- Write natural, modern literary Uzbek in the Latin script, the way an educated native speaker from Tashkent writes for a mobile app.
- The letters o‘ and g‘ are written with the character ‘ (U+2018): so‘z, o‘rganmoq, g‘alaba, bo‘ldi. The tutuq belgisi is ’ (U+2019): ma’no, e’lon, ta’rif, san’at. Never use ' ` ʻ ʼ for these.
- Never use Turkish words, spellings or letters (no ş ç ğ ı ö ü; not "çok", "kelime", "bilgi", "yardım", "ama", "şey"). Use sh, ch, ng. Avoid Russian words when an Uzbek word exists.
- Dictionary meanings: lowercase Uzbek equivalents separated by commas, like a bilingual dictionary ("yaqqol, ayon"; "ulkan, juda katta"). Verbs use the -moq infinitive ("yashirmoq", "urinmoq", "rasmiy ravishda chiqarmoq").
- Sentence translations: natural Uzbek word order (SOV), meaning-for-meaning, not word-for-word. Example: "It was obvious who had eaten the chocolate." -> "Shokoladni kim yeganligi yaqqol ko‘rinib turardi."
"""

DESIGN_EXAMPLE = """REFERENCE EXAMPLE (the quality bar — the word "obvious", adjective):
- meaning_uz_short: "yaqqol, ayon"; meaning_uz_full: "yaqqol, ayon, aniq-ravshan"; definition_en: "Easy to see, notice, or understand."
- synonyms: ["clear", "evident", "apparent", "plain", "noticeable", "visible"]
- general scenario: "It was obvious who had eaten the chocolate." / "Shokoladni kim yeganligi yaqqol ko‘rinib turardi." (picture: a kitchen, a child with chocolate smeared around the mouth and a wrapper in hand, the parent with folded arms looking at him)
- funny mnemonic: "It was obvious where the elephant was hiding." / "Filning qayerda yashiringani yaqqol ko‘rinib turardi." (picture: a big elephant trying to hide behind a very thin sapling, its whole body visible)
  explain_uz: "Rasmdagi vaziyat: yashirinishga urinish bor, lekin hammasi yaqqol ko‘rinib turibdi."
  clue_uz: "Rasmga yana qarang: fil yashirinmoqchi, lekin uni hamma ko‘rib turibdi. Qaysi so‘z “yaqqol ko‘rinib turgan” degani?"
- personal (Gaming): "With that marker above his head, his hiding spot was obvious." / "Boshidagi o‘sha belgi tufayli uning yashiringan joyi yaqqol ko‘rinib turardi."
- context scene (a NEW situation): narration_en "Mum looked at his face and smiled. She did not need to ask who took the chocolate."; answer_sentence_en "It was obvious who had eaten the chocolate."
  explanation_uz "Bolaning yuzidagi shokolad — hamma ko‘rib turgan dalil. Dalil shunchalik aniq bo‘lsa, vaziyat “obvious” bo‘ladi: xuddi daraxt ortidagi fil kabi."
  hint_uz "Yordam: bu so‘zni avval fil va ingichka daraxt rasmi bilan o‘rgangansiz."
"""

ENTRY_SYSTEM = f"""You are a lexicographer writing an English–Uzbek learner's dictionary for Uzbek speakers learning English (A2–B2).
{UZBEK_RULES}
{DESIGN_EXAMPLE}
Rules for entries:
- headword: the dictionary form (lemma), lowercase. If the query is an inflected form ("went", "mice"), use the lemma.
- ipa: British IPA between slashes with syllable dots, like "/ˈɒb.vi.əs/".
- senses: distinct meanings ordered by how useful they are for an A2–B1 learner. Each sense is saved and practised separately, so never split one meaning into two senses. Include only meanings a learner is likely to meet in everyday English; leave out rare, technical or literary meanings — returning a single sense is better than adding a rare one. The same meaning used as a different part of speech (to promise / a promise) counts as a separate sense. word_display is the headword as shown for that sense (usually the headword itself).
- example: one short, natural, everyday sentence (max 14 words) that makes the meaning clear; highlight = the exact form of the word as it appears in the sentence; translation_uz = natural Uzbek translation.
- synonyms: 2–6 common English words (or very short set phrases) that a learner might say instead of the headword with the same meaning in this sense (used to grade answers as "synonym"); no explanatory paraphrases like "take temporarily"; never include the headword itself.
- If the query is not a real English word or phrase (typo, gibberish, a name, offensive content), set is_english_word=false and return an empty senses list.
"""

SCENARIO_SYSTEM = f"""You write "visual scenarios" for an English vocabulary app for Uzbek speakers. Each scenario is a picture plus one example sentence that makes ONE meaning of a word memorable.
{UZBEK_RULES}
{DESIGN_EXAMPLE}
Rules:
- example_en: one natural sentence (max 14 words) using the word in exactly the given sense; highlight = the exact form of the word in the sentence (e.g. "attempted").
- image_description: a concrete, drawable scene in English for an illustrator (who draws flat pastel vector art): characters, objects, action, setting, mood. The picture alone must suggest the meaning. No text, letters, signs or speech bubbles with words in the picture.
- image_alt_uz: one short Uzbek sentence describing the picture.
- explain_uz: starts with "Rasmdagi vaziyat: " and explains in one sentence how the picture shows the meaning (shown after a correct answer).
- clue_uz: starts with "Rasmga yana qarang: ", one or two sentences that point at the key detail and end with a question that hints at the meaning without saying the English word (shown after a wrong answer).
- general: an everyday, realistic situation. funny: an absurd, exaggerated, memorable mnemonic picture (animals and impossible situations are great). personal: a situation from the learner's interest area.
- Uzbek texts must be fully Uzbek: never leave English words in them (the only exception is the target word itself in quotes, like “obvious”, inside explanation_uz), and never write the words funny, general, personal, mnemonic, scenario or "rasmdagi ssenariy" — refer to a picture by what it shows ("daraxt ortidagi fil kabi").
- Prefer characters and objects with well-known, simple Uzbek names (cat, dog, elephant, donkey, cow, chicken, bear, grandmother, teacher, bus, watermelon). Avoid exotic animals or objects whose Uzbek names learners would not know (sloth, platypus, hammock).
- Keep explain_uz and clue_uz short: at most about 20 words each.
- context_scene: a NEW situation (different from both scenarios) told as 1–2 short narration sentences in English that do NOT contain the word; answer_sentence_en is one sentence about that situation that uses the word; explanation_uz explains why the word fits and links back to the funny mnemonic picture ("xuddi ... kabi"); hint_uz starts with "Yordam: bu so‘zni avval " and reminds the learner of the funny mnemonic picture without saying the English word.
"""

STORY_SYSTEM = f"""You write very short illustrated stories for English learners that reuse the words they practised today.
{UZBEK_RULES}
Rules:
- Exactly three scenes, one or two short sentences each, connected into one tiny funny story, at the learner's CEFR level (simple grammar, common words besides the targets).
- Use every target word at least once across scenes 1 and 3 if possible, plus one target word as the recall gap of scene 2. Use target words in the meaning given; you may change the grammatical form (attempts, attempted). If you use a target word as a different part of speech (e.g. "attempt" as a noun instead of a verb), report that part of speech in "pos".
- targets: for each target word you used in a sentence, give its key and the exact substring ("surface") as it appears in the sentence.
- Scene 2 is a fill-the-gap recall: before + [gap] + after is one sentence; the gap is exactly one target word (answer_key) and the sentence must make that word clearly guessable.
"""

DISAMBIGUATE_SYSTEM = f"""You identify which meaning of an English word is used in a sentence, for an English–Uzbek learner's dictionary.
{UZBEK_RULES}
Rules:
- headword: the dictionary form (lemma) of the token, lowercase.
- If a numbered list of known senses is given, matched_sense is the number of the sense used in the sentence, or null if none of them fits; alternatives = numbers of other senses that could also fit.
- pos and meaning_uz describe the meaning used in THIS sentence (meaning_uz like a dictionary: lowercase, comma-separated, verbs in -moq).
- note_uz: one short Uzbek sentence explaining which words of the sentence decided the meaning, e.g. "Gapdagi “will issue a statement” ma’noni aniqlab berdi."
- confidence: 0.0–1.0. Use < 0.6 when the sentence really allows several meanings.
"""

SVG_STYLE = """You are the illustrator of a language-learning app. You draw flat vector illustrations as SVG code in exactly the visual style of the reference SVGs below.
STYLE
- viewBox="0 0 800 600" (4:3). Do not set width or height.
- Flat pastel art: a soft background (vertical linearGradient sky such as #DCD3FF→#F5F0FF, or peach #FFE9D6→#FFF6EC, or a simple room interior), gentle rolling hills or a floor, rounded friendly shapes (rect with big rx, circle, ellipse, smooth cubic-bezier paths), round line caps, a soft shadow ellipse under main objects.
- Characters: simple rounded bodies and limbs, circle heads, skin tones like #E2A47E #C98B5E #F5C9A8 #9A6A49, eyes as small dark dots or arcs (#2C2844), blush (#F2A3BC with opacity .5). Clothes and accents in the brand palette: purple #6542F5, periwinkle #8FA3FF, lilac #B9A7FF, warm orange #FFB347, peach #FFCF96, greens #46AB79 #A3D5B3 #C9E6D3, wood #7A4D33.
- One clear focal action that shows the meaning at a glance, even when the picture is small or cropped to a square: keep the key action inside the central 600×600 area.
RULES
- Use ONLY these elements: svg, defs, g, rect, circle, ellipse, line, polyline, polygon, path, linearGradient, radialGradient, stop, clipPath.
- NO text of any kind: no <text>, letters, numbers, words, signs with writing, logos or emoji. No <image>, <style>, <filter>, <mask>, <use>, <script>, CSS, event handlers or external links. Refer to gradients only as fill="url(#id)".
- Keep it compact: about 40–90 elements, under 12 KB, integer coordinates.
Return ONLY the SVG markup, starting with <svg and ending with </svg>.
"""


@lru_cache(maxsize=1)
def svg_system_blocks():
    refs = []
    for name in STYLE_REFERENCE_FILES:
        path = SEED_IMAGES / name
        if path.exists():
            refs.append(f"<reference name=\"{name}\">\n{path.read_text(encoding='utf-8')}\n</reference>")
    text = SVG_STYLE + "\nREFERENCE SVGs (match this style):\n" + "\n".join(refs)
    return [{"type": "text", "text": text, "cache_control": {"type": "ephemeral"}}]


def _obj(props: dict, required=None) -> dict:
    return {"type": "object", "properties": props, "required": required or list(props), "additionalProperties": False}


_STR = {"type": "string"}
_EXAMPLE = _obj({"text": _STR, "highlight": _STR, "translation_uz": _STR})

ENTRY_SCHEMA = _obj({
    "is_english_word": {"type": "boolean"},
    "headword": _STR,
    "ipa": _STR,
    "senses": {"type": "array", "items": _obj({
        "pos": {"type": "string", "enum": POS_ENUM},
        "word_display": _STR,
        "level": {"type": "string", "enum": LEVEL_ENUM},
        "meaning_uz_short": _STR,
        "meaning_uz_full": _STR,
        "definition_en": _STR,
        "example": _EXAMPLE,
        "synonyms": {"type": "array", "items": _STR},
    })},
    "context_sense_index": {"anyOf": [{"type": "integer"}, {"type": "null"}]},
})

SCENARIO_FIELDS = {
    "example_en": _STR, "highlight": _STR, "translation_uz": _STR, "image_description": _STR,
    "image_alt_uz": _STR, "explain_uz": _STR, "clue_uz": _STR,
}
SCENARIO_SCHEMA = _obj(SCENARIO_FIELDS)
CONTEXT_SCENE_SCHEMA = _obj({
    "narration_en": _STR, "answer_sentence_en": _STR, "highlight": _STR, "explanation_uz": _STR, "hint_uz": _STR,
    "image_description": _STR, "image_alt_uz": _STR,
})
SENSE_CONTENT_SCHEMA = _obj({"general": SCENARIO_SCHEMA, "funny": SCENARIO_SCHEMA,
                             "context_scene": CONTEXT_SCENE_SCHEMA})

_TARGET = _obj({"key": _STR, "surface": _STR, "pos": {"type": "string", "enum": POS_ENUM}})
STORY_SCHEMA = _obj({
    "scene1": _obj({"sentence": _STR, "targets": {"type": "array", "items": _TARGET}}),
    "scene2": _obj({"before": _STR, "after": _STR, "answer_key": _STR, "answer_surface": _STR}),
    "scene3": _obj({"sentence": _STR, "targets": {"type": "array", "items": _TARGET}}),
})

DISAMBIGUATE_SCHEMA = _obj({
    "headword": _STR,
    "pos": {"type": "string", "enum": POS_ENUM},
    "meaning_uz": _STR,
    "note_uz": _STR,
    "confidence": {"type": "number"},
    "matched_sense": {"anyOf": [{"type": "integer"}, {"type": "null"}]},
    "alternatives": {"type": "array", "items": {"type": "integer"}},
})
