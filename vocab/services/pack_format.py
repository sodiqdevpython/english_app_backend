"""Tayyor so'zlar to'plami (vocab/seed/packs/*.json) shakli: tuzatish va tekshirish. Django'siz ham ishlaydi.

To'plamda rasm fayli emas, sahna tavsifi ("pic" — vocab.art qatorlari) turadi; SVG yuklash paytida chiziladi.
"""
import re

from vocab.art import ArtError, render

from . import matching
from .svg import SVGRejected, sanitize_svg

POS = {"noun", "verb", "adjective", "adverb", "phrasal verb", "phrase", "idiom", "preposition", "conjunction", "pronoun",
       "determiner", "interjection"}
LEVELS = {"A1", "A2", "B1", "B2", "C1", "C2"}
EXPLAIN, CLUE, HINT = "Rasmdagi vaziyat: ", "Rasmga yana qarang: ", "Yordam: bu so‘zni avval "
MAX_WORDS = 14
MAX_SVG = 28_000
UZ_KEYS = {"short", "full", "alt", "uz", "explain", "clue", "hint"}
EN_KEYS = {"def", "en", "story", "answer", "hl"}

_OG = re.compile(r"([oOgG])['`ʻʼ’´](?=\w|$|[^\w])")
_APOS = re.compile(r"['`ʻʼ´]")
_FOREIGN = re.compile(r"[şçğıöüŞÇĞİÖÜа-яА-ЯёЁ]")
_QUOTED = re.compile(r"“[^”]*”|\([^)]*\)")
_NOT_UZ = re.compile(r"\b\w*(?:w|c(?!h)|C(?!h))\w*\b")
_BANNED = re.compile(r"\b(funny|general|personal|mnemonik\w*|ssenariy\w*|scenario|lekin-ki)\b", re.I)


def fix_uz(text):
    """O‘/g‘ uchun ‘ (U+2018), tutuq belgisi uchun ’ (U+2019)."""
    text = _OG.sub(lambda m: m.group(1) + "‘", (text or "").strip())
    return _APOS.sub("’", text)


def fix_en(text):
    return re.sub(r"['`ʻʼ´]", "’", (text or "").strip())


def normalize_word(word: dict) -> dict:
    """Apostroflarni bir xil qiladi (joyida o'zgartiradi)."""
    for s in word.get("senses", []):
        for block in (s, s.get("general"), s.get("funny"), s.get("scene")):
            if not isinstance(block, dict):
                continue
            in_scene = block is s.get("scene")
            for key, value in block.items():
                if isinstance(value, str):
                    if key in UZ_KEYS or (key == "explain" and in_scene):
                        block[key] = fix_uz(value)
                    elif key in EN_KEYS:
                        block[key] = fix_en(value)
        s["examples"] = [[fix_en(e[0]), fix_en(e[1]), fix_uz(e[2])] for e in s.get("examples", []) if len(e) == 3]
        s["synonyms"] = [fix_en(x) for x in s.get("synonyms", [])]
    return word


def _uz(errors, where, text, limit, max_words=0, quoted_ok=False):
    if not isinstance(text, str) or not text.strip():
        errors.append(f"{where}: bo'sh")
        return
    if len(text) > limit:
        errors.append(f"{where}: {len(text)} belgi (ko'pi bilan {limit})")
    if max_words and len(text.split()) > max_words:
        errors.append(f"{where}: {len(text.split())} so'z (ko'pi bilan {max_words})")
    if _FOREIGN.search(text):
        errors.append(f"{where}: turkcha/kirill harf: {_FOREIGN.search(text).group(0)!r}")
    if _BANNED.search(text):
        errors.append(f"{where}: ishlatilmaydigan so'z: {_BANNED.search(text).group(0)!r}")
    bare = _QUOTED.sub(" ", text) if quoted_ok else text
    odd = _NOT_UZ.search(bare)
    if odd:
        errors.append(f"{where}: o'zbekcha bo'lmagan so'z: {odd.group(0)!r} (ism bo'lsa o'zbekcha yozing: Jek, Viktor)")


def _has(text, hl):
    return re.search(r"(?<!\w)" + re.escape(hl) + r"(?!\w)", text) is not None


def _related(hl, show):
    a, b = matching.normalize(hl).split(), matching.normalize(show).split()
    if not a or not b:
        return False
    return any(matching._same(x, b[0]) or x[:3] == b[0][:3] for x in a) or a[0] in _FORMS.get(b[0], ())


_FORMS = {"be": ("am", "is", "are", "was", "were", "been", "being", "’m", "’s", "’re"), "go": ("went", "gone"), "i": ("i", "me"),
          "a": ("an", "a"), "good": ("better", "best"), "bad": ("worse", "worst"), "have": ("has", "had", "having"),
          "person": ("people",), "will": ("won’t", "would"), "can": ("could",), "buy": ("bought",), "eat": ("ate",)}


def _sentence(errors, where, text, hl, show):
    if not isinstance(text, str) or not text.strip():
        errors.append(f"{where}: gap bo'sh")
        return
    if len(text.split()) > MAX_WORDS:
        errors.append(f"{where}: {len(text.split())} so'z (ko'pi bilan {MAX_WORDS}): {text}")
    if text.strip()[-1] not in ".!?”":
        errors.append(f"{where}: gap oxirida tinish belgisi yo'q")
    if not hl or not _has(text, hl):
        errors.append(f"{where}: hl {hl!r} gapda aynan uchramaydi: {text}")


def check_pic(errors, warnings, where, pic, seed, svgs=None):
    if not isinstance(pic, list) or len(pic) < 1:
        errors.append(f"{where}: pic ro'yxat bo'lsin")
        return
    notes = []
    try:
        svg = sanitize_svg(render(pic, seed, notes))
    except (ArtError, SVGRejected) as exc:
        errors.append(f"{where}: {exc}")
        return
    warnings += [f"{where}: {x}" for x in notes]
    n_items = sum(len(p["items"]) - 1 if isinstance(p, dict) else 1 for p in pic) - (0 if isinstance(pic[0], dict) else 1)
    if n_items < 2:
        errors.append(f"{where}: rasm juda bo'sh ({n_items} ta narsa)")
    if len(svg) > MAX_SVG:
        errors.append(f"{where}: SVG {len(svg)} bayt (ko'pi bilan {MAX_SVG}), narsalarni kamaytiring")
    if svgs is not None:
        svgs.append((where, svg))


def pic_seed(word, i, kind):
    return f"{word}|{i}|{kind}"


def check_word(word: dict, svgs=None):
    """(xatolar, ogohlantirishlar). svgs ro'yxati berilsa, chizilgan rasmlar unga qo'shiladi: [(joy, svg)]."""
    errors, warnings = [], []
    head = word.get("word") or "?"
    if not re.fullmatch(r"[a-z][a-z’' \-]{0,39}", head):
        errors.append(f"{head}: word noto'g'ri")
    if not re.fullmatch(r"/[^/]{1,60}/", word.get("ipa") or ""):
        errors.append(f"{head}: ipa /.../ ko'rinishida bo'lsin")
    senses = word.get("senses") or []
    if not 1 <= len(senses) <= 3:
        errors.append(f"{head}: 1–3 ta ma'no bo'lsin")
    if len({(s.get("pos"), s.get("short")) for s in senses}) != len(senses):
        errors.append(f"{head}: bir xil ma'no takrorlangan")
    for i, s in enumerate(senses):
        w = f"{head}#{i + 1}"
        show = s.get("show") or ""
        if s.get("pos") not in POS:
            errors.append(f"{w}: pos {s.get('pos')!r} — {', '.join(sorted(POS))}")
        if s.get("level") not in LEVELS:
            errors.append(f"{w}: level {s.get('level')!r}")
        if not show or show.lower().replace("’", "'") != head.replace("’", "'"):
            errors.append(f"{w}: show {show!r} so'zning o'zi bo'lsin (bosh harf farqi mumkin)")
        _uz(errors, f"{w} short", s.get("short"), 60)
        _uz(errors, f"{w} full", s.get("full"), 200)
        if s.get("pos") in ("verb", "phrasal verb") and head not in _MODALS:
            for part in (s.get("short") or "").split(","):
                if not re.search(r"(moq|moq\)|bo‘lmoq)$", part.strip()):
                    errors.append(f"{w} short: fe'l -moq bilan tugasin: {part.strip()!r}")
        d = s.get("def") or ""
        if not 8 <= len(d) <= 200:
            errors.append(f"{w} def: 8–200 belgi bo'lsin")
        if len(s.get("examples") or []) != 2:
            errors.append(f"{w}: 2 ta misol kerak")
        for j, e in enumerate(s.get("examples") or []):
            _sentence(errors, f"{w} misol {j + 1}", e[0], e[1], show)
            _uz(errors, f"{w} misol {j + 1} tarjima", e[2], 200)
        syn = s.get("synonyms")
        if not isinstance(syn, list) or len(syn) > 6 or any(not isinstance(x, str) or len(x.split()) > 3 for x in syn):
            errors.append(f"{w}: synonyms 0–6 ta qisqa inglizcha so'z")
        elif any(x.lower() == head for x in syn):
            errors.append(f"{w}: synonyms ichida so'zning o'zi bor")
        texts = [e[0] for e in s.get("examples") or []]
        for kind in ("general", "funny"):
            b = s.get(kind) or {}
            ww = f"{w} {kind}"
            _sentence(errors, ww, b.get("en"), b.get("hl"), show)
            _uz(errors, f"{ww} uz", b.get("uz"), 220)
            _uz(errors, f"{ww} alt", b.get("alt"), 200)
            _uz(errors, f"{ww} explain", b.get("explain"), 260, 26)
            _uz(errors, f"{ww} clue", b.get("clue"), 260, 28)
            if not (b.get("explain") or "").startswith(EXPLAIN):
                errors.append(f"{ww} explain: {EXPLAIN!r} bilan boshlansin")
            if not (b.get("clue") or "").startswith(CLUE) or not (b.get("clue") or "").endswith("?"):
                errors.append(f"{ww} clue: {CLUE!r} bilan boshlanib, savol bilan tugasin")
            if _has((b.get("clue") or "").lower(), head):
                errors.append(f"{ww} clue: inglizcha so'zning o'zi aytib qo'yilgan")
            texts.append(b.get("en") or "")
            check_pic(errors, warnings, ww, b.get("pic"), pic_seed(head, i, kind), svgs)
        b = s.get("scene") or {}
        ww = f"{w} scene"
        story = b.get("story") or ""
        if not 20 <= len(story) <= 320:
            errors.append(f"{ww} story: 1–2 qisqa gap (20–320 belgi)")
        # yordamchi so'zlar (the, to, be...) matnda uchramasligi mumkin emas
        if len(head) > 3 and head not in _COMMON and matching.contains(matching.tokens(story), head):
            errors.append(f"{ww} story: so'zning o'zi ({head}) uchrab qolgan")
        _sentence(errors, f"{ww} answer", b.get("answer"), b.get("hl"), show)
        _uz(errors, f"{ww} alt", b.get("alt"), 200)
        _uz(errors, f"{ww} explain", b.get("explain"), 380, quoted_ok=True)
        _uz(errors, f"{ww} hint", b.get("hint"), 260)
        if not (b.get("hint") or "").startswith(HINT):
            errors.append(f"{ww} hint: {HINT!r} bilan boshlansin")
        texts.append(b.get("answer") or "")
        check_pic(errors, warnings, ww, b.get("pic"), pic_seed(head, i, "scene"), svgs)
        if len({t.lower() for t in texts}) != len(texts):
            errors.append(f"{w}: gaplar takrorlangan")
        pics = [str((s.get(k) or {}).get("pic")) for k in ("general", "funny", "scene")]
        if len(set(pics)) != 3:
            errors.append(f"{w}: rasmlar bir xil")
        unknown = set(s) - {"pos", "show", "level", "short", "full", "def", "examples", "synonyms", "general", "funny", "scene"}
        if unknown:
            errors.append(f"{w}: ortiqcha maydon {unknown}")
    return errors, warnings


_MODALS = {"can", "could", "may", "might", "must", "shall", "should", "will", "would", "ought", "do", "have", "be", "used"}
_COMMON = {"that", "this", "with", "from", "have", "they", "them", "their", "there", "then", "than", "what", "when", "where", "which",
           "were", "your", "will", "would", "could", "about", "into", "over", "some", "she", "her", "his", "him", "and", "but", "not",
           "for", "are", "was", "you", "out", "one", "its", "who", "all", "very", "just", "more", "each", "other"}
