"""Jonli qo'ng'iroq audiosi uchun yordamchi funksiyalar (faqat numpy/soundfile; livekit'ga bog'liq emas)."""
import io
import logging
import re
import wave

import numpy as np

logger = logging.getLogger(__name__)

MIN_UTTERANCE_SECONDS = 0.5
OPUS_RATES = (8000, 12000, 16000, 24000, 48000)

# Whisper jimlik/shovqinda ba'zan shunday "gap" to'qib chiqaradi — qisqa audioda bularni tashlab yuboramiz.
_HALLUCINATIONS = {
    "you", "thank you", "thank you.", "thanks for watching", "thanks for watching!", "bye", "bye.",
    "thank you for watching", "subtitles by the amara.org community", ".", "...", "uh", "um", "hmm",
}


def pcm_seconds(pcm: np.ndarray, sample_rate: int) -> float:
    return float(len(pcm)) / float(sample_rate) if sample_rate else 0.0


def to_mono_int16(data: bytes | np.ndarray, num_channels: int = 1) -> np.ndarray:
    pcm = np.frombuffer(data, dtype=np.int16) if isinstance(data, (bytes, bytearray, memoryview)) else data
    pcm = np.asarray(pcm, dtype=np.int16)
    if num_channels > 1:
        pcm = pcm.reshape(-1, num_channels).mean(axis=1).astype(np.int16)
    return pcm


def float_to_int16(audio) -> np.ndarray:
    arr = np.asarray(audio, dtype=np.float32).reshape(-1)
    return (np.clip(arr, -1.0, 1.0) * 32767.0).astype(np.int16)


def split_pcm(pcm: np.ndarray, sample_rate: int, max_seconds: float,
              min_seconds: float = MIN_UTTERANCE_SECONDS) -> list[np.ndarray]:
    """Uzun gapni max_seconds dan oshmaydigan bo'laklarga ajratadi. Juda qisqa oxirgi bo'lak tashlanadi."""
    if len(pcm) == 0:
        return []
    size = max(1, int(max_seconds * sample_rate))
    chunks = [pcm[i:i + size] for i in range(0, len(pcm), size)]
    if len(chunks) > 1 and pcm_seconds(chunks[-1], sample_rate) < min_seconds:
        chunks.pop()
    return chunks


def wav_bytes(pcm: np.ndarray, sample_rate: int) -> bytes:
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(np.asarray(pcm, dtype=np.int16).tobytes())
    return buf.getvalue()


def write_wav(path: str, pcm: np.ndarray, sample_rate: int) -> None:
    with open(path, "wb") as fh:
        fh.write(wav_bytes(pcm, sample_rate))


def encode_for_storage(pcm: np.ndarray, sample_rate: int) -> tuple[bytes, str]:
    """Saqlash uchun: OGG/Opus (WAV'dan ~10 barobar kichik), bo'lmasa WAV. -> (bytes, kengaytma)."""
    if sample_rate in OPUS_RATES:
        try:
            import soundfile as sf

            buf = io.BytesIO()
            sf.write(buf, np.asarray(pcm, dtype=np.int16), sample_rate, format="OGG", subtype="OPUS")
            data = buf.getvalue()
            if data:
                return data, "ogg"
        except Exception:  # libsndfile Opus'ni qo'llamasa — WAV
            logger.warning("OGG/Opus yozib bo'lmadi, WAV saqlanadi", exc_info=True)
    return wav_bytes(pcm, sample_rate), "wav"


def clean_transcript(text: str, seconds: float) -> str:
    """STT natijasini tozalaydi; shovqin/gallyutsinatsiya bo'lsa bo'sh satr qaytaradi."""
    text = re.sub(r"\s+", " ", text or "").strip()
    if not re.search(r"[A-Za-z]", text):
        return ""
    if seconds < 2.0 and text.lower().strip(" .!?,") in {h.strip(" .!?,") for h in _HALLUCINATIONS}:
        return ""
    return text
