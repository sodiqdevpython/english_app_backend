"""Javobni tekshirish: yengil normallashtirish + taxminiy lemma (attempts → attempt, hiding → hide)."""
import re
import unicodedata

_APOSTROPHES = str.maketrans({"’": "'", "‘": "'", "`": "'", "ʼ": "'"})
_NON_WORD = re.compile(r"[^a-z0-9' -]+")
_LEADING = {"a", "an", "the", "to"}
IRREGULAR = {
    "went": "go", "gone": "go", "saw": "see", "seen": "see", "took": "take", "taken": "take", "ate": "eat",
    "eaten": "eat", "made": "make", "did": "do", "done": "do", "had": "have", "has": "have", "was": "be",
    "were": "be", "been": "be", "is": "be", "are": "be", "am": "be", "children": "child", "men": "man",
    "women": "woman", "people": "person", "mice": "mouse", "feet": "foot", "teeth": "tooth", "hid": "hide",
    "hidden": "hide", "forgot": "forget", "forgotten": "forget", "forgave": "forgive", "forgiven": "forgive",
    "brought": "bring", "bought": "buy", "thought": "think", "caught": "catch", "taught": "teach",
    "spilt": "spill", "shook": "shake", "broke": "break", "broken": "break", "chose": "choose", "chosen": "choose",
    "gave": "give", "given": "give", "ran": "run", "got": "get", "said": "say", "told": "tell", "found": "find",
    "left": "leave", "felt": "feel", "kept": "keep", "lent": "lend", "sent": "send", "spent": "spend",
    "built": "build", "held": "hold", "won": "win", "wrote": "write", "written": "write", "drove": "drive",
    "grew": "grow", "knew": "know", "threw": "throw", "flew": "fly", "began": "begin", "came": "come",
    "became": "become", "sat": "sit", "stood": "stand", "understood": "understand", "paid": "pay", "met": "meet",
    "lost": "lose", "fell": "fall", "fallen": "fall", "rode": "ride", "sang": "sing", "swam": "swim",
    "wore": "wear", "stole": "steal", "hung": "hang", "fought": "fight", "sought": "seek",
    "better": "good", "best": "good", "worse": "bad", "worst": "bad",
}

# Amerikacha yozuv -> lug'atdagi (britancha) shakl: javob tekshirishda ham, qidiruvda ham bir xil so'z
SPELLING = {
    "color": "colour", "center": "centre", "favorite": "favourite", "behavior": "behaviour", "defense": "defence",
    "program": "programme", "labor": "labour", "theater": "theatre", "neighbor": "neighbour", "honor": "honour",
    "favor": "favour", "gray": "grey", "rumor": "rumour", "offense": "offence", "catalog": "catalogue",
    "dialog": "dialogue", "meter": "metre", "jewelry": "jewellery", "traveler": "traveller", "license": "licence",
    "skeptical": "sceptical", "organise": "organize", "organisation": "organization", "realise": "realize",
    "recognise": "recognize", "analyse": "analyze", "apologise": "apologize", "criticise": "criticize",
    "practise": "practice", "neighborhood": "neighbourhood", "judgement": "judgment", "advisor": "adviser",
    "ok": "okay", "airplane": "plane", "yogurt": "yoghurt", "pajamas": "pyjamas", "flavor": "flavour", "humor": "humour",
}
# Qidiruvda yozilishi mumkin bo'lgan boshqa nomlar (javob tekshirishda emas: ular boshqa so'z)
ALIASES = {
    "telephone": "phone", "photograph": "photo", "television": "tv", "examination": "exam", "laboratory": "lab",
    "bicycle": "bike", "advertisement": "ad", "toward": "towards", "mom": "mum", "math": "maths", "amongst": "among",
    "whilst": "while", "grandma": "grandmother", "grandpa": "grandfather",
}


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text or "").translate(_APOSTROPHES).lower()
    text = _NON_WORD.sub(" ", text)
    return re.sub(r"\s+", " ", text).strip(" -'")


def tokens(text: str) -> list[str]:
    return [t.strip("'-") for t in normalize(text).split() if t.strip("'-")]


def lemma(word: str) -> str:
    """Juda yengil lemmatizatsiya: ingliz qo'shimchalari va noto'g'ri fe'llar."""
    w = word.lower()
    if w in IRREGULAR:
        return IRREGULAR[w]
    if w.endswith("'s"):
        w = w[:-2]
    for suffix, repl in (("ies", "y"), ("ied", "y"), ("iest", "y"), ("ier", "y")):
        if w.endswith(suffix) and len(w) > len(suffix) + 2:
            return w[: -len(suffix)] + repl
    for suffix in ("ing", "ed", "es", "s"):
        if w.endswith(suffix) and len(w) > len(suffix) + 2:
            stem = w[: -len(suffix)]
            if suffix == "s" and w.endswith("ss"):
                return w
            if suffix == "es" and not stem.endswith(("s", "x", "z", "ch", "sh", "o")):
                stem = w[:-1]  # "hides" -> "hide"
            if len(stem) > 2 and stem[-1] == stem[-2] and stem[-1] not in "ls":
                stem = stem[:-1]  # "stopped" -> "stop"
            return stem
    return w


def _same(a: str, b: str) -> bool:
    a, b = SPELLING.get(a, a), SPELLING.get(b, b)
    if a == b:
        return True
    la, lb = lemma(a), lemma(b)
    if la == lb:
        return True
    # "hiding" -> "hid" vs "hide": tushib qolgan e-ni hisobga olamiz
    if a.endswith(("ing", "ed")) and la + "e" == lb:
        return True
    if b.endswith(("ing", "ed")) and lb + "e" == la:
        return True
    return False


def _edit_distance_le1(a: str, b: str) -> bool:
    if abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) <= 1
    if len(a) > len(b):
        a, b = b, a
    for i in range(len(b)):
        if a == b[:i] + b[i + 1:]:
            return True
    return False


def _strip_leading(seq: list[str]) -> list[str]:
    while len(seq) > 1 and seq[0] in _LEADING:
        seq = seq[1:]
    return seq


def contains(text_tokens: list[str], phrase: str, typo=False) -> bool:
    target = _strip_leading(tokens(phrase))
    if not target or not text_tokens:
        return False
    n = len(target)
    for i in range(len(text_tokens) - n + 1):
        window = text_tokens[i:i + n]
        if all(_same(a, b) for a, b in zip(window, target)):
            return True
        if typo and n == 1 and len(target[0]) >= 6 and _edit_distance_le1(window[0], target[0]):
            return True
    return False


def grade(text: str, answer: str, synonyms=()) -> tuple[str, str | None]:
    """(outcome, matched_synonym): exact | synonym | wrong."""
    toks = tokens(text)
    if not toks:
        return "wrong", None
    if contains(toks, answer, typo=True):
        return "exact", None
    for syn in synonyms or ():
        if syn and normalize(syn) != normalize(answer) and contains(toks, syn):
            return "synonym", syn
    return "wrong", None


def lemma_candidates(query: str) -> list[str]:
    q = normalize(query)
    out = [q]
    if " " not in q:
        lem = lemma(q)
        for cand in (SPELLING.get(q) or ALIASES.get(q), lem, lem + "e", SPELLING.get(lem) or ALIASES.get(lem), q.rstrip("s")):
            if cand and cand not in out:
                out.append(cand)
    return out
