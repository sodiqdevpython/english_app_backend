"""Suhbat paytidagi maslahat so'zlar.

- Mavzu bo'yicha mashqda: shu mavzuning so'zlari va collocation'lari (PracticePhrase);
- imtihonda: tushgan har bir mavzuning so'zlari, `topic` (mashq mavzusi id'si) belgisi bilan — ilova hozirgi
  savol mavzusinikini ko'rsatadi (`ielts.state()["topic"]`);
- har qanday suhbatda: o'quvchi lug'at bo'limida yodlayotgan so'zlardan bir nechtasi (`mine`).
  Erkin suhbatda AI shu so'zlarni vaqti-vaqti bilan o'zi ishlatadi (prompts.LEARNER_WORDS_BLOCK).

Ro'yxat suhbat boshida bir marta tanlanadi va `Conversation.hints`da saqlanadi — suhbat davomida o'zgarmaydi:

    {"words": [{"text": "bustling", "meaning_uz": "gavjum"}, ...], "collocations": [...], "mine": [...]}

`find_used` gapda shu so'zlardan qaysilari ishlatilganini topadi: ilova AI gapidagi so'zni ajratib, tarjimasini
ko'rsatadi, o'quvchi o'zi ishlatgan so'zni esa belgilab qo'yadi.
"""
import random
import re

MINE_LIMIT = 8
MINE_POOL = 40  # eng zaif (eslash barqarorligi past) shuncha so'z ichidan tasodifiy tanlanadi
MAX_GAP = 3     # ibora so'zlari orasida ko'pi bilan shuncha boshqa so'z bo'lishi mumkin ("have a REALLY hectic ...")

GROUPS = ("words", "collocations", "mine")

_WORD = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)?")
# Iboradagi o'rin egallovchi va artikllar gapda bo'lishi shart emas
_SKIP = {
    "a", "an", "the", "one's", "ones", "someone", "somebody", "something", "somewhere", "sb", "sth",
    "my", "your", "his", "her", "their", "our", "oneself", "yourself", "myself",
}
_IRREGULAR = {
    "had": "have", "has": "have", "was": "be", "were": "be", "is": "be", "am": "be", "are": "be", "been": "be",
    "being": "be", "did": "do", "done": "do", "does": "do", "doing": "do", "went": "go", "gone": "go",
    "goes": "go", "going": "go", "got": "get",
    "gotten": "get", "made": "make", "took": "take", "taken": "take", "gave": "give", "given": "give",
    "came": "come", "kept": "keep", "felt": "feel", "spent": "spend", "caught": "catch", "brought": "bring",
    "bought": "buy", "thought": "think", "ran": "run", "met": "meet", "left": "leave", "lost": "lose",
    "held": "hold", "grew": "grow", "grown": "grow", "broke": "break", "broken": "break", "fell": "fall",
    "fallen": "fall", "told": "tell", "found": "find", "paid": "pay", "saw": "see", "seen": "see", "ate": "eat",
    "eaten": "eat", "drew": "draw", "drawn": "draw", "stood": "stand", "built": "build", "sent": "send",
    "won": "win", "wore": "wear", "worn": "wear", "stuck": "stick", "led": "lead", "rose": "rise",
    "risen": "rise", "chose": "choose", "chosen": "choose", "drove": "drive", "driven": "drive",
    "wrote": "write", "written": "write", "spoke": "speak", "spoken": "speak", "knew": "know", "known": "know",
    "threw": "throw", "thrown": "throw", "flew": "fly", "flown": "fly", "began": "begin", "begun": "begin",
    "sold": "sell", "taught": "teach", "slept": "sleep", "meant": "mean", "sat": "sit", "heard": "hear",
    "understood": "understand", "became": "become", "said": "say", "children": "child", "people": "person",
    "men": "man", "women": "woman", "better": "good", "best": "good", "worse": "bad", "worst": "bad",
}
_VOWELS = set("aeiou")


def stem(word: str) -> str:
    """So'zning qo'pol o'zagi: "commuting", "commutes", "commuted" va "commute" bitta o'zakka tushadi."""
    word = word.lower().replace("’", "'")
    if word.endswith("'s"):
        word = word[:-2]
    word = word.replace("'", "")
    word = _IRREGULAR.get(word, word)
    for suffix in ("ing", "ed", "es", "s"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3 and not word.endswith("ss"):
            word = word[: -len(suffix)]
            break
    if word.endswith("i") and len(word) > 3:  # studies -> studi -> study
        word = word[:-1] + "y"
    if len(word) > 3 and word.endswith("e"):
        word = word[:-1]
    if len(word) > 3 and word[-1] == word[-2] and word[-1] not in _VOWELS:  # stopp -> stop
        word = word[:-1]
    return word


def _tokens(text: str) -> list:
    """Matndagi so'zlar: (o'zak, boshlanishi, oxiri). Defis so'zni ikkiga bo'ladi ("close-knit" = close + knit)."""
    return [(stem(m.group()), m.start(), m.end()) for m in _WORD.finditer(text or "")]


def _needed(phrase: str) -> list:
    """Iborada gapda albatta uchrashi kerak bo'lgan so'zlarning o'zaklari."""
    words = [m.group().lower().replace("’", "'") for m in _WORD.finditer(phrase or "")]
    kept = [w for w in words if w not in _SKIP]
    if len(kept) > 1 and kept[0] == "to":  # "to unwind" -> unwind
        kept = kept[1:]
    return [stem(w) for w in (kept or words)]


def _find(tokens, needed):
    """Iboraning matndagi birinchi o'rni: (boshlanishi, oxiri) yoki None. So'zlar tartibi saqlanishi kerak."""
    if not needed:
        return None
    for start, (first, begin, end) in enumerate(tokens):
        if first != needed[0]:
            continue
        position, last_end, ok = start, end, True
        for want in needed[1:]:
            window = range(position + 1, min(position + 2 + MAX_GAP, len(tokens)))
            found = next((i for i in window if tokens[i][0] == want), None)
            if found is None:
                ok = False
                break
            position, last_end = found, tokens[found][2]
        if ok:
            return begin, last_end
    return None


def find_used(text: str, hints) -> list:
    """Gapda ishlatilgan maslahat so'zlar, uchrash tartibida: [{"text", "meaning_uz", "match"}].

    `match` — so'zning gapdagi aynan ko'rinishi ("hectic schedules"): ilova shu bo'lakni ajratib ko'rsatadi.
    """
    if not text or not isinstance(hints, dict):
        return []
    tokens = _tokens(text)
    found, seen = [], set()
    for group in GROUPS:
        for item in hints.get(group) or []:
            phrase = str(item.get("text") or "")
            key = phrase.lower()
            if not phrase or key in seen:
                continue
            span = _find(tokens, _needed(phrase))
            if span is None:
                continue
            seen.add(key)
            found.append((span[0], {"text": phrase, "meaning_uz": item.get("meaning_uz", ""),
                                    "match": text[span[0]:span[1]]}))
    return [item for _, item in sorted(found, key=lambda pair: pair[0])]


def used_in_turns(turns, hints) -> list:
    """O'quvchi butun suhbat davomida ishlatgan maslahat so'zlar (hisobot uchun), takrorsiz."""
    used, seen = [], set()
    for turn in turns:
        if turn.role != "user":
            continue
        for item in find_used(turn.verbatim_text or turn.text, hints):
            if item["text"].lower() not in seen:
                seen.add(item["text"].lower())
                used.append({"text": item["text"], "meaning_uz": item["meaning_uz"]})
    return used


def credit_mine(user, text, hints) -> list:
    """O'quvchi javobida o'z lug'atidagi so'zni ishlatgan bo'lsa, bu lug'at bo'limida bitta to'g'ri takror
    hisoblanadi (`vocab.services.memory.credit_use`: so'z boshiga kuniga bir marta, faqat o'rganilgan so'z).
    Hisoblangan so'zlar ro'yxatini qaytaradi."""
    used = find_used(text, {"mine": (hints or {}).get("mine") or []} if isinstance(hints, dict) else None)
    if not used:
        return []
    try:
        from vocab.models import UserWord
        from vocab.services import memory
    except Exception:  # lug'at bo'limi o'chirilgan bo'lsa suhbat buzilmasin
        return []
    credited = []
    for item in used:
        words = UserWord.objects.filter(user=user, sense__word_display__iexact=item["text"],
                                        next_due_at__isnull=False).order_by("next_due_at")[:1]
        if any(memory.credit_use(user_word) for user_word in words):
            credited.append(item["text"])
    return credited


def total(hints) -> int:
    return sum(len((hints or {}).get(group) or []) for group in GROUPS)


def learner_words(user, limit=MINE_LIMIT, rng=None) -> list:
    """O'quvchi hozir yodlayotgan so'zlar: mashqda tanishgan, lekin hali o'zlashtirmagan. Yetmasa — saqlab qo'ygan
    (hali boshlamagan) so'zlaridan qo'shiladi."""
    try:
        from vocab.models import UserWord, VocabSettings
    except Exception:  # lug'at bo'limi o'chirilgan bo'lsa suhbat buzilmasin
        return []
    rng = rng or random
    threshold = VocabSettings.load().mastered_threshold_days
    base = UserWord.objects.filter(user=user).select_related("sense")
    learning = list(
        base.filter(introduced_at__isnull=False, recall_stability__lt=threshold)
        .order_by("recall_stability", "-id")[:MINE_POOL]
    )
    chosen = rng.sample(learning, min(limit, len(learning)))
    if len(chosen) < limit:
        chosen += list(base.filter(introduced_at__isnull=True).order_by("-id")[: limit - len(chosen)])
    result, seen = [], set()
    for user_word in chosen:
        text = (user_word.sense.word_display or "").strip()
        if not text or text.lower() in seen:
            continue
        seen.add(text.lower())
        result.append({"text": text, "meaning_uz": user_word.sense.meaning_uz_short})
    return result


def topic_phrases(practice_topic) -> dict:
    words, collocations = [], []
    for phrase in practice_topic.phrases.all():
        item = {"text": phrase.text, "meaning_uz": phrase.meaning_uz}
        (collocations if phrase.kind == phrase.Kind.COLLOCATION else words).append(item)
    return {"words": words, "collocations": collocations}


def build_exam(user, practice_topic_ids) -> dict:
    """Imtihon uchun: tushgan mavzularning so'zlari (har birida `topic` — mashq mavzusi id'si) + o'quvchining o'z
    so'zlari."""
    from speaking.models import PracticeTopic

    found = {t.id: t for t in PracticeTopic.objects.filter(pk__in=list(practice_topic_ids)).prefetch_related("phrases")}
    hints = {"words": [], "collocations": []}
    for topic_id in practice_topic_ids:  # imtihondagi tartibda
        topic = found.get(topic_id)
        if topic is None:
            continue
        phrases = topic_phrases(topic)
        for group in ("words", "collocations"):
            hints[group] += [{**item, "topic": topic.id} for item in phrases[group]]
    taken = {item["text"].lower() for item in hints["words"] + hints["collocations"]}
    hints["mine"] = [word for word in learner_words(user) if word["text"].lower() not in taken]
    return hints


def build(user, practice_topic=None) -> dict:
    """Yangi suhbat uchun maslahat so'zlar: mavzu so'zlari (bo'lsa) + o'quvchining o'z so'zlari."""
    hints = topic_phrases(practice_topic) if practice_topic is not None else {"words": [], "collocations": []}
    taken = {item["text"].lower() for item in hints["words"] + hints["collocations"]}
    hints["mine"] = [word for word in learner_words(user) if word["text"].lower() not in taken]
    return hints
