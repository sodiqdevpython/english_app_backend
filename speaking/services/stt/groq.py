"""Groq'dagi Whisper (zaxira STT)."""
import os
import time

import httpx
from django.conf import settings

from .base import STTError, STTProvider, STTResult, Word

GROQ_URL = "https://api.groq.com/openai/v1/audio/transcriptions"


def form_data(mode, cfg):
    """Groq so'rovining forma maydonlari (httpx: takrorlanuvchi kalit uchun ro'yxat qiymat)."""
    model = cfg.groq_verbatim_model if mode == "verbatim" else cfg.groq_chat_model
    data = {
        "model": model,
        "response_format": "verbose_json",
        "language": "en",
        "temperature": "0",
        "timestamp_granularities[]": ["segment"],
    }
    if mode == "verbatim":
        data["timestamp_granularities[]"] = ["segment", "word"]
        if cfg.verbatim_prompt:
            data["prompt"] = cfg.verbatim_prompt
    return model, data


class GroqWhisperProvider(STTProvider):
    name = "groq"

    def transcribe(self, audio_path, mode, cfg):
        if not settings.GROQ_API_KEY:
            raise STTError("groq: GROQ_API_KEY sozlanmagan")
        model, data = form_data(mode, cfg)
        timeout = httpx.Timeout(connect=5.0, read=60.0 if mode == "verbatim" else 15.0, write=20.0, pool=5.0)
        started = time.monotonic()
        try:
            with open(audio_path, "rb") as fh:
                resp = httpx.post(
                    GROQ_URL,
                    headers={"Authorization": f"Bearer {settings.GROQ_API_KEY}"},
                    data=data,
                    files={"file": (os.path.basename(audio_path), fh, "application/octet-stream")},
                    timeout=timeout,
                )
        except httpx.HTTPError as exc:
            raise STTError(f"groq: {exc.__class__.__name__}: {exc}") from exc
        if resp.status_code != 200:
            raise STTError(f"groq: HTTP {resp.status_code}: {resp.text[:200]}")
        payload = resp.json()
        # Groq so'zlar uchun ishonch darajasini bermaydi -> probability=None
        words = [
            Word(word=w["word"].strip(), start=float(w["start"]), end=float(w["end"]), probability=None)
            for w in payload.get("words") or []
            if w.get("word", "").strip()
        ]
        return STTResult(
            text=(payload.get("text") or "").strip(),
            words=words,
            duration=float(payload.get("duration") or 0),
            provider=self.name,
            model=model,
            elapsed_ms=int((time.monotonic() - started) * 1000),
        )
