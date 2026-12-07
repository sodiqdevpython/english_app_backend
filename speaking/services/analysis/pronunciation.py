"""Talaffuz tahlili.

1. wav2vec2 fonema modeli (facebook/wav2vec2-lv-60-espeak-cv-ft) audiodan aslida aytilgan tovushlarni (IPA) taniydi.
   Ichida til modeli yo'q, shuning uchun o'quvchi xatosini "tuzatib" yubormaydi.
2. espeak-ng (phonemizer orqali) transkriptdagi so'zlarning kutilgan talaffuzini (IPA) beradi.
3. Butun gap bo'yicha kutilgan va eshitilgan tovushlar Levenshtein bilan tekislanadi va har bir
   almashgan / tushib qolgan / ortiqcha tovush tegishli so'zga biriktiriladi. Bu Whisper so'z vaqtlarining
   noaniqligiga bog'liq bo'lmaydi.

Og'ir kutubxonalar (torch, transformers) faqat kerak bo'lganda yuklanadi.
"""
import logging
import re
import subprocess
import threading

from django.conf import settings

logger = logging.getLogger(__name__)

SAMPLE_RATE = 16000
LOW_CONFIDENCE = 0.5

FUNCTION_WORDS = {
    "a", "an", "the", "to", "of", "and", "for", "in", "on", "at", "is", "are", "was", "were", "am", "be", "been",
    "i", "you", "it", "that", "he", "she", "we", "they", "my", "your", "his", "its", "our", "their", "me", "him",
    "her", "them", "us", "have", "has", "had", "do", "does", "did", "can", "could", "will", "would", "should",
    "but", "or", "so", "as", "with", "from", "by", "this", "there", "than", "then", "just", "not", "no", "yes",
    "oh", "okay", "ok", "um", "uh", "er", "erm", "ah", "hmm", "mm", "like", "yeah", "i'm", "it's", "don't",
}

# Taqqoslashda farq deb hisoblanmaydigan variantlar (aksent/notatsiya farqlari)
_EQUIV = {
    "ɐ": "ə", "ʌ": "ə", "ᵻ": "ɪ", "ɾ": "t", "ɫ": "l", "r": "ɹ", "əʊ": "oʊ", "o": "oʊ", "ɒ": "ɑ", "e": "ɛ",
    "ɑː": "ɑ", "g": "ɡ",
    "ɔ": "ɑ",  # AQSh talaffuzida cot/caught birlashuvi: xato deb hisoblanmaydi
}
_EXPAND = {"ɚ": ["ə", "ɹ"], "ɝ": ["ɜ", "ɹ"], "ɔɹ": ["ɔ", "ɹ"], "ɑɹ": ["ɑ", "ɹ"], "ɪɹ": ["ɪ", "ɹ"], "ɛɹ": ["ɛ", "ɹ"],
           "ʊɹ": ["ʊ", "ɹ"], "aɪɚ": ["aɪ", "ə", "ɹ"], "aɪə": ["aɪ", "ə"], "iə": ["i", "ə"]}
_DROP = {"ʔ", "ˈ", "ˌ", "|", "", " "}


def normalize_phones(phones, collapse_repeats=False):
    out = []
    for p in phones:
        p = p.replace("ː", "").replace("ˈ", "").replace("ˌ", "").strip()
        if p in _DROP:
            continue
        for q in _EXPAND.get(p, [p]):
            q = _EQUIV.get(q, q)
            if q in _DROP or (collapse_repeats and out and out[-1] == q):
                continue
            out.append(q)
    return out


def align(expected, heard):
    """Levenshtein tekislash. Natija: [(op, exp_index|None, expected, heard)], op: match/substitute/delete/insert."""
    n, m = len(expected), len(heard)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        dp[i][0] = i
    for j in range(1, m + 1):
        dp[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cost = 0 if expected[i - 1] == heard[j - 1] else 1
            dp[i][j] = min(dp[i - 1][j - 1] + cost, dp[i - 1][j] + 1, dp[i][j - 1] + 1)
    ops = []
    i, j = n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and dp[i][j] == dp[i - 1][j - 1] + (0 if expected[i - 1] == heard[j - 1] else 1):
            op = "match" if expected[i - 1] == heard[j - 1] else "substitute"
            ops.append((op, i - 1, expected[i - 1], heard[j - 1]))
            i, j = i - 1, j - 1
        elif i > 0 and dp[i][j] == dp[i - 1][j] + 1:
            ops.append(("delete", i - 1, expected[i - 1], None))
            i -= 1
        else:
            ops.append(("insert", i - 1 if i > 0 else None, None, heard[j - 1]))
            j -= 1
    ops.reverse()
    return ops


def load_audio(path):
    """ffmpeg orqali 16 kHz mono float32 massivga o'qish."""
    import numpy as np

    proc = subprocess.run(
        ["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(path), "-ac", "1", "-ar", str(SAMPLE_RATE),
         "-f", "f32le", "-"],
        capture_output=True,
        timeout=120,
        check=True,
    )
    return np.frombuffer(proc.stdout, dtype=np.float32)


class PhonemeRecognizer:
    _lock = threading.Lock()
    _instance = None

    def __init__(self, model_name):
        import torch
        from transformers import AutoProcessor, Wav2Vec2ForCTC

        torch.set_num_threads(max(1, int(getattr(settings, "PRONUNCIATION_THREADS", 2))))
        self.torch = torch
        self.processor = AutoProcessor.from_pretrained(model_name)
        self.model = Wav2Vec2ForCTC.from_pretrained(model_name)
        self.model.eval()
        tok = self.processor.tokenizer
        self.vocab = set(tok.get_vocab().keys())
        self.special_ids = set(tok.all_special_ids)
        self.id_to_token = {v: k for k, v in tok.get_vocab().items()}

    @classmethod
    def get(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = cls(settings.PRONUNCIATION_MODEL)
            return cls._instance

    def recognize(self, audio):
        """Audiodagi tovushlar ketma-ketligi (CTC greedy)."""
        if len(audio) < SAMPLE_RATE * 0.3:
            return []
        inputs = self.processor(audio, sampling_rate=SAMPLE_RATE, return_tensors="pt")
        with self.torch.inference_mode():
            logits = self.model(inputs.input_values).logits[0]
        ids = logits.argmax(dim=-1).tolist()
        phones = []
        prev = None
        for idx in ids:
            if idx != prev and idx not in self.special_ids:
                token = self.id_to_token.get(idx, "")
                if token.strip():
                    phones.append(token)
            prev = idx
        return phones


_WORD_CLEAN = re.compile(r"[^a-z']+")


def clean_word(word):
    return _WORD_CLEAN.sub("", word.lower()).strip("'")


def expected_phones(words):
    """espeak-ng orqali har bir so'zning kutilgan IPA tovushlari."""
    from phonemizer import phonemize
    from phonemizer.separator import Separator

    unique = sorted({w for w in words if w})
    if not unique:
        return {}
    result = phonemize(
        unique,
        language="en-us",
        backend="espeak",
        separator=Separator(phone=" ", word="|", syllable=""),
        strip=True,
        preserve_punctuation=False,
        with_stress=False,
        njobs=1,
    )
    mapping = {}
    for word, ipa in zip(unique, result):
        phones = [p for p in ipa.replace("|", " ").split(" ") if p]
        mapping[word] = phones
    return mapping


def analyze_turn(audio_path, words, recognizer, ipa_cache):
    """Bitta o'quvchi navbati uchun so'zma-so'z talaffuz natijasi."""
    audio = load_audio(audio_path)
    heard_raw = recognizer.recognize(audio)
    heard = normalize_phones(heard_raw, collapse_repeats=True)  # CTC ba'zan bitta tovushni ikki marta beradi

    word_items = []  # (word_text, clean, probability, [normalized phones])
    flat_expected = []
    owner = []  # flat_expected indeksi -> word_items indeksi
    for w in words:
        cw = clean_word(w["word"])
        if not cw:
            continue
        phones = normalize_phones(ipa_cache.get(cw, []))
        word_items.append({"word": cw, "probability": w.get("probability"), "phones": phones,
                           "raw_ipa": "".join(ipa_cache.get(cw, []))})
        for p in phones:
            flat_expected.append(p)
            owner.append(len(word_items) - 1)

    per_word = [{"errors": 0, "issues": [], "heard": []} for _ in word_items]
    for op, exp_idx, exp, hrd in align(flat_expected, heard):
        if exp_idx is None:
            w_idx = 0 if word_items else None
        else:
            w_idx = owner[exp_idx]
        if w_idx is None:
            continue
        slot = per_word[w_idx]
        if hrd is not None:
            slot["heard"].append(hrd)
        if op != "match":
            slot["errors"] += 1
            slot["issues"].append({"op": op, "expected": exp, "heard": hrd})

    results = []
    for item, slot in zip(word_items, per_word):
        results.append({
            "word": item["word"],
            "expected_ipa": "".join(item["phones"]),
            "heard_ipa": "".join(slot["heard"]),
            "expected_len": len(item["phones"]),
            "errors": slot["errors"],
            "issues": slot["issues"],
            "probability": item["probability"],
        })
    return results, heard_raw


def summarize(per_turn_results, max_items=15):
    """Hamma navbatlardan talaffuz bahosi va eng muhim xatolar ro'yxati."""
    total_phones = 0
    total_errors = 0
    candidates = {}
    for turn_order, results in per_turn_results:
        for r in results:
            if r["word"] in FUNCTION_WORDS or r["expected_len"] == 0:
                continue
            total_phones += r["expected_len"]
            total_errors += min(r["errors"], r["expected_len"])
            ratio = r["errors"] / max(r["expected_len"], 1)
            low_conf = r["probability"] is not None and r["probability"] < LOW_CONFIDENCE
            flagged = (r["errors"] >= 1 and r["expected_len"] >= 2 and ratio >= 0.34) or r["errors"] >= 2
            if not (flagged or low_conf):
                continue
            severity = ratio + (0.3 if low_conf else 0)
            prev = candidates.get(r["word"])
            if prev is None or severity > prev["_severity"]:
                candidates[r["word"]] = {
                    "word": r["word"],
                    "turn_order": turn_order,
                    "expected_ipa": r["expected_ipa"],
                    "heard_ipa": r["heard_ipa"],
                    "issues": r["issues"][:6],
                    "low_confidence": bool(low_conf),
                    "_severity": severity,
                }
    items = sorted(candidates.values(), key=lambda x: -x["_severity"])[:max_items]
    for item in items:
        item.pop("_severity", None)
    if total_phones == 0:
        return None, items
    accuracy = 1 - total_errors / total_phones
    # Model shovqini sabab ona tilida so'zlashuvchilarda ham ~90% atrofida bo'ladi: 0.55 -> 0, 0.93+ -> 100
    score = int(round(max(0.0, min(1.0, (accuracy - 0.55) / 0.38)) * 100))
    return score, items


def confidence_only_summary(per_turn_words, max_items=15):
    """wav2vec2 ishlamasa: faqat Whisper ishonch darajasi bo'yicha 'noaniq talaffuz' ro'yxati."""
    probs = []
    items = {}
    for turn_order, words in per_turn_words:
        for w in words:
            cw = clean_word(w["word"])
            p = w.get("probability")
            if not cw or p is None or cw in FUNCTION_WORDS:
                continue
            probs.append(p)
            if p < LOW_CONFIDENCE and cw not in items:
                items[cw] = {"word": cw, "turn_order": turn_order, "expected_ipa": "", "heard_ipa": "",
                             "issues": [], "low_confidence": True}
    score = int(round(sum(probs) / len(probs) * 100)) if probs else None
    return score, list(items.values())[:max_items]


def analyze_conversation(user_turns):
    """user_turns: [(turn_order, audio_path, verbatim_words)]. Natija: (score|None, items, available: bool)."""
    if not settings.PRONUNCIATION_ENABLED:
        score, items = confidence_only_summary([(o, w) for o, _, w in user_turns])
        return score, items, False
    try:
        recognizer = PhonemeRecognizer.get()
        all_words = [clean_word(w["word"]) for _, _, words in user_turns for w in words]
        ipa_cache = expected_phones(all_words)
    except Exception:
        logger.exception("Talaffuz modeli yuklanmadi, faqat Whisper ishonch darajasidan foydalaniladi")
        score, items = confidence_only_summary([(o, w) for o, _, w in user_turns])
        return score, items, False

    per_turn = []
    for order, path, words in user_turns:
        if not path or not words:
            continue
        try:
            results, _ = analyze_turn(path, words, recognizer, ipa_cache)
            per_turn.append((order, results))
        except Exception:
            logger.exception("Navbat #%s talaffuz tahlilida xato", order)
    score, items = summarize(per_turn)
    return score, items, True
