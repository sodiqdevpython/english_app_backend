"""Subtitr bo'laklari yoki STT so'zlarini shadowing uchun qulay gaplarga aylantiradi.

Kirish: YouTube subtitr bo'laklari `[{"text", "start", "duration"}]` (soniya) yoki STT so'zlari
`[{"word", "start", "end"}]` (soniya). Chiqish: `[{"text", "start_ms", "end_ms"}]`.

Qoidalar:
- shovqin tozalanadi: `[Music]`, `(laughs)`, `♪`, `>>`, `TK:` kabi so'zlovchi belgilari, dialog tirelari, qator ko'chishlari;
- bo'laklar to'liq gaplarga birlashtiriladi (tinish belgilari bo'yicha; tinish belgisi yo'q avto-subtitrlarda pauzalar bo'yicha);
- uzun gaplar (> max_words) vergul / bog'lovchi / pauza joyida, imkon qadar o'rtadan bo'linadi;
- qisqa gaplar (< min_words) yaqin qo'shnisi bilan qo'shiladi;
- harflar katta-kichikligi tuzatiladi, vaqt belgilari start −150 ms / end +250 ms bilan kengaytiriladi (qo'shni segmentga kirmasdan).
"""
import re
from dataclasses import dataclass

MIN_WORDS = 4
MAX_WORDS = 14
PAD_START_MS = 150
PAD_END_MS = 250
MERGE_MAX_GAP = 1.5  # soniya: bundan uzun pauza bo'lsa qisqa gap qo'shilmaydi
PAUSE_SPLIT = 0.5  # tinish belgisiz matnda gap chegarasi bo'ladigan pauza

_NOISE_RE = re.compile(r"\[[^\]]*\]|\([^)]*\)|♪[^♪]*♪|[♪♫]|<[^>]+>|&gt;&gt;|>>+")
_LABEL_RE = re.compile(r"(?:(?<=^)|(?<=\s))[A-Z][A-Z0-9.'\-]{0,20}(?: [A-Z][A-Z0-9.'\-]{0,20}){0,2}:(?=\s|$)")
_DASH_RE = re.compile(r"(?:(?<=^)|(?<=\s))[-–—]{1,2}(?=\s)")
_TERMINAL_RE = re.compile(r"[.!?…]+[\"'”’)\]]*$")
_SOFT_BREAK_RE = re.compile(r"[,;:—–]+[\"'”’)\]]*$|\s-$")
_STRONG_BREAK_RE = re.compile(r"[;:—–][\"'”’)\]]*$")
_TITLES = {"mr.", "mrs.", "ms.", "dr.", "st.", "prof.", "sr.", "jr.", "vs.", "mt.", "no."}
_CONJUNCTIONS = {"and", "but", "because", "so", "or", "which", "who", "when", "where", "while", "if",
                 "that", "then", "until", "although", "though", "as", "before", "after", "since"}
# bo'lak shu so'z bilan tugamasligi kerak ("...what to say next or" / "...for me to be")
_WEAK_ENDINGS = {"a", "an", "the", "to", "of", "for", "with", "in", "on", "at", "by", "from", "into", "and", "or",
                 "but", "my", "your", "our", "their", "his", "her", "its", "be", "is", "are", "was", "were", "am",
                 "will", "would", "can", "could", "should", "have", "has", "had", "very", "not", "i", "we", "you"}
_PRONOUN_I_RE = re.compile(r"\bi(?=\b|'(?:m|ve|ll|d|s)\b)")


@dataclass
class Word:
    text: str
    start: float  # soniya
    end: float


def clean_text(text: str) -> str:
    """Bitta subtitr bo'lagini tozalaydi (shovqin, so'zlovchi belgilari, qator ko'chishlari)."""
    if not text:
        return ""
    text = text.replace("\xa0", " ").replace("​", "")
    text = _NOISE_RE.sub(" ", text)
    lines = []
    for line in re.split(r"[\r\n]+", text):
        line = _LABEL_RE.sub(" ", line)
        line = _DASH_RE.sub(" ", line)
        lines.append(line)
    text = " ".join(lines)
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"\s+([,.!?;:])", r"\1", text)
    return text.strip(" -–—")


def words_from_snippets(snippets) -> list[Word]:
    """Subtitr bo'laklarini so'zlarga ajratadi; bo'lak vaqti so'zlarga harf soniga mutanosib taqsimlanadi."""
    items = sorted(
        ({"text": s.get("text", ""), "start": float(s.get("start", 0)), "duration": float(s.get("duration", 0))}
         for s in snippets),
        key=lambda s: s["start"],
    )
    words: list[Word] = []
    for i, snip in enumerate(items):
        tokens = clean_text(snip["text"]).split()
        if not tokens:
            continue
        start = snip["start"]
        end = start + max(snip["duration"], 0.3)
        if i + 1 < len(items) and start < items[i + 1]["start"] < end:
            end = items[i + 1]["start"]  # avto-subtitrlarda bo'laklar ustma-ust tushadi
        weights = [len(t) + 1 for t in tokens]
        total = sum(weights)
        cursor = start
        for token, weight in zip(tokens, weights):
            span = (end - start) * weight / total
            words.append(Word(token, cursor, cursor + span))
            cursor += span
    return words


def words_from_stt(stt_words) -> list[Word]:
    words = []
    for w in stt_words:
        text = w.get("word") if isinstance(w, dict) else getattr(w, "word", "")
        start = w.get("start") if isinstance(w, dict) else getattr(w, "start", 0)
        end = w.get("end") if isinstance(w, dict) else getattr(w, "end", 0)
        for token in clean_text(text or "").split():
            words.append(Word(token, float(start), float(max(end, start))))
    return words


def _is_terminal(word: Word, nxt: Word | None) -> bool:
    if not _TERMINAL_RE.search(word.text):
        return False
    if word.text.lower() in _TITLES:
        return False
    if nxt is not None and nxt.text[:1].islower():
        return False  # "a.m. until", "e.g. this", "..." davomi
    return True


def _has_punctuation(words: list[Word]) -> bool:
    if len(words) < 25:
        return True
    marks = sum(1 for w in words if _TERMINAL_RE.search(w.text) or _SOFT_BREAK_RE.search(w.text))
    return marks * 20 >= len(words)


def split_sentences(words: list[Word]) -> list[list[Word]]:
    punctuated = _has_punctuation(words)
    sentences, current = [], []
    for i, word in enumerate(words):
        nxt = words[i + 1] if i + 1 < len(words) else None
        current.append(word)
        boundary = _is_terminal(word, nxt)
        if not punctuated and nxt is not None and nxt.start - word.end >= PAUSE_SPLIT:
            boundary = True
        if boundary:
            sentences.append(current)
            current = []
    if current:
        sentences.append(current)
    return sentences


def _split_long(words: list[Word], min_words: int, max_words: int) -> list[list[Word]]:
    n = len(words)
    if n <= max_words:
        return [words]
    lo = min(min_words, n // 2)
    punct_lo = max(3, lo - 1)  # tinish belgisida 3 so'zlik bo'lak ham tabiiy ("Droughts are intensifying,")
    best_i, best_score = n // 2, float("-inf")
    for i in range(1, n):
        prev, nxt = words[i - 1], words[i]
        at_punct = bool(_SOFT_BREAK_RE.search(prev.text) or _TERMINAL_RE.search(prev.text))
        need = punct_lo if at_punct else lo
        if i < need or n - i < need:
            continue
        if _STRONG_BREAK_RE.search(prev.text):
            score = 3.5
        elif _SOFT_BREAK_RE.search(prev.text) or _TERMINAL_RE.search(prev.text):
            score = 3.0
        elif nxt.text.lower().strip(",.;:!?\"'") in _CONJUNCTIONS:
            score = 2.0
        else:
            score = 0.0
        if prev.text.lower().strip(",.;:!?\"'") in _WEAK_ENDINGS and not at_punct:
            score -= 3.0
        if nxt.start - prev.end >= 0.35:
            score += 1.0
        balance = 1 - abs(i - n / 2) / (n / 2)
        score += 2.0 * balance
        if score > best_score:
            best_i, best_score = i, score
    return _split_long(words[:best_i], min_words, max_words) + _split_long(words[best_i:], min_words, max_words)


def _merge_short(groups: list[list[Word]], min_words: int, max_words: int, locked: set | None = None):
    """Qisqa gaplarni qo'shnisiga qo'shadi. `locked` — uzun gapdan bo'lingan bo'laklar (id), ular o'zi qo'shilmaydi."""
    groups = [g for g in groups if g]
    locked = locked or set()
    changed = True
    while changed:
        changed = False
        for i, group in enumerate(groups):
            if len(group) >= min_words or id(group) in locked:
                continue
            options = []
            if i + 1 < len(groups):
                nxt = groups[i + 1]
                gap = nxt[0].start - group[-1].end
                if gap <= MERGE_MAX_GAP and len(group) + len(nxt) <= max_words:
                    options.append((len(group) + len(nxt), 0, i))
            if i > 0:
                prev = groups[i - 1]
                gap = group[0].start - prev[-1].end
                if gap <= MERGE_MAX_GAP and len(group) + len(prev) <= max_words:
                    options.append((len(group) + len(prev) + 1, 1, i - 1))  # keyingisi bilan qo'shish afzal
            if not options:
                continue
            _, _, left = min(options)
            merged = groups[left] + groups[left + 1]
            if id(groups[left]) in locked and id(groups[left + 1]) in locked:
                locked.add(id(merged))
            groups[left:left + 2] = [merged]
            changed = True
            break
    return groups


def fix_casing(text: str, capitalize: bool = True) -> str:
    letters = [c for c in text if c.isalpha()]
    if len(letters) > 10 and sum(c.isupper() for c in letters) / len(letters) > 0.7:
        text = text.lower()
        text = re.sub(r"([.!?]\s+)([a-z])", lambda m: m.group(1) + m.group(2).upper(), text)
    text = _PRONOUN_I_RE.sub("I", text)
    if not capitalize:
        return text
    for i, ch in enumerate(text):
        if ch.isalpha():
            return text[:i] + ch.upper() + text[i + 1:]
        if ch.isdigit():
            break
    return text


def build_segments(snippets=None, words=None, *, clip_start_ms=None, clip_end_ms=None, duration_ms=None,
                   min_words=MIN_WORDS, max_words=MAX_WORDS):
    """Asosiy kirish nuqtasi. `snippets` (subtitr) yoki `words` (STT) beriladi."""
    tokens = words_from_stt(words) if words is not None else words_from_snippets(snippets or [])
    if not tokens:
        return []
    punctuated = _has_punctuation(tokens)
    sentences = split_sentences(tokens)

    lo = (clip_start_ms or 0) / 1000 - 0.5
    hi = clip_end_ms / 1000 + 1.5 if clip_end_ms else None
    sentences = [s for s in sentences if s[0].start >= lo and (hi is None or s[-1].end <= hi)]

    pieces, locked, starts = [], set(), set()
    for sentence in sentences:
        parts = _split_long(sentence, min_words, max_words)
        starts.add(id(sentence[0]))
        if len(parts) > 1:
            locked.update(id(p) for p in parts)
        pieces.extend(parts)
    pieces = _merge_short(pieces, min_words, max_words, locked)

    raw = []
    for group in pieces:
        # davom etayotgan bo'lak ("as the hottest year...") kichik harf bilan qoladi
        sentence_start = id(group[0]) in starts or not punctuated
        text = fix_casing(" ".join(w.text for w in group), capitalize=sentence_start)
        if not any(c.isalpha() for c in text):
            continue
        if not punctuated and not re.search(r"[.!?,;:…][\"'”’)]*$", text):
            text += "."
        raw.append({"text": text, "start_ms": round(group[0].start * 1000), "end_ms": round(group[-1].end * 1000)})

    return _pad(raw, duration_ms)


def _pad(raw, duration_ms=None):
    """start −150 / end +250 ms; qo'shni segmentlar orasidagi bo'shliq yetmasa, u 150:250 nisbatda bo'linadi."""
    total_pad = PAD_START_MS + PAD_END_MS
    segments = []
    for i, seg in enumerate(raw):
        start, end = seg["start_ms"], seg["end_ms"]
        pad_start, pad_end = PAD_START_MS, PAD_END_MS
        if i > 0:
            gap = max(start - raw[i - 1]["end_ms"], 0)
            pad_start = min(PAD_START_MS, gap * PAD_START_MS // total_pad)
        if i + 1 < len(raw):
            gap = max(raw[i + 1]["start_ms"] - end, 0)
            pad_end = min(PAD_END_MS, gap * PAD_END_MS // total_pad)
        new_start = max(start - pad_start, 0)
        if i > 0:
            new_start = max(new_start, segments[-1]["end_ms"])
        new_end = end + pad_end
        if duration_ms:
            new_end = min(new_end, duration_ms)
        if new_end <= new_start:
            new_end = new_start + 500
        segments.append({"text": seg["text"], "start_ms": int(new_start), "end_ms": int(new_end)})
    return segments
