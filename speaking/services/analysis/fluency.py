"""Ravonlik ko'rsatkichlari: so'zlarning vaqtlaridan hisoblanadi."""
import re
from collections import Counter

LONG_PAUSE = 0.5  # soniya
FILLERS = {"um", "umm", "uh", "uhh", "er", "erm", "ah", "eh", "hmm", "hm", "mm", "mhm"}
DISCOURSE_FILLERS = {"like"}  # faqat pauza bilan yonma-yon kelsa to'ldiruvchi deb hisoblanadi
FILLER_BIGRAMS = {("you", "know"), ("i", "mean")}

_STRIP = re.compile(r"[^\w']+")


def norm(word: str) -> str:
    return _STRIP.sub("", word.lower())


def turn_metrics(words):
    """Bitta navbat uchun xom ko'rsatkichlar."""
    tokens = [(norm(w["word"]), float(w["start"]), float(w["end"])) for w in words]
    tokens = [t for t in tokens if t[0]]
    if not tokens:
        return None
    fillers = Counter()
    pauses = 0
    runs = []
    run = 0
    for i, (word, start, end) in enumerate(tokens):
        gap_before = start - tokens[i - 1][2] if i else 0.0
        gap_after = tokens[i + 1][1] - end if i + 1 < len(tokens) else 0.0
        if i and gap_before > LONG_PAUSE:
            pauses += 1
            if run:
                runs.append(run)
            run = 0
        is_filler = word in FILLERS
        if word in DISCOURSE_FILLERS and (gap_before > 0.3 or gap_after > 0.3):
            is_filler = True
        if i + 1 < len(tokens) and (word, tokens[i + 1][0]) in FILLER_BIGRAMS:
            fillers[f"{word} {tokens[i + 1][0]}"] += 1
        if is_filler:
            fillers[word] += 1
        else:
            run += 1
    if run:
        runs.append(run)
    speaking = max(tokens[-1][2] - tokens[0][1], 0.0)
    content_words = sum(1 for t in tokens if t[0] not in FILLERS)
    return {"speaking_seconds": speaking, "words": content_words, "pauses": pauses, "fillers": fillers, "runs": runs}


def compute(turn_words_list):
    """turn_words_list: har bir o'quvchi navbati uchun so'zlar ro'yxati."""
    speaking = 0.0
    words = 0
    pauses = 0
    fillers = Counter()
    runs = []
    for words_of_turn in turn_words_list:
        m = turn_metrics(words_of_turn or [])
        if not m:
            continue
        speaking += m["speaking_seconds"]
        words += m["words"]
        pauses += m["pauses"]
        fillers.update(m["fillers"])
        runs.extend(m["runs"])
    minutes = speaking / 60 if speaking else 0
    wpm = words / minutes if minutes else 0.0
    filler_count = sum(fillers.values())
    mlr = sum(runs) / len(runs) if runs else 0.0
    metrics = {
        "words_per_minute": round(wpm, 1),
        "long_pauses": pauses,
        "filler_count": filler_count,
        "fillers": dict(fillers.most_common()),
        "mean_length_of_run": round(mlr, 1),
        "speaking_seconds": round(speaking, 1),
        "total_words": words,
    }
    metrics["score"] = score(metrics, minutes)
    return metrics


def score(m, minutes):
    """0-100 ball. Maqsad: ~110-150 so'z/daqiqa, kam pauza va to'ldiruvchi, uzun 'run'lar."""
    if not m["total_words"] or minutes <= 0:
        return 0
    wpm = m["words_per_minute"]
    if wpm >= 110:
        rate = 100 - max(0.0, wpm - 170) * 0.8
    else:
        rate = max(0.0, 100 - (110 - wpm) * 1.1)
    pauses_pm = m["long_pauses"] / minutes
    fillers_pm = m["filler_count"] / minutes
    pause_score = max(0.0, 100 - max(0.0, pauses_pm - 3) * 7)
    filler_score = max(0.0, 100 - max(0.0, fillers_pm - 2) * 8)
    mlr_score = min(100.0, m["mean_length_of_run"] / 8 * 100)
    total = 0.35 * rate + 0.25 * pause_score + 0.2 * filler_score + 0.2 * mlr_score
    return int(round(max(0.0, min(100.0, total))))
