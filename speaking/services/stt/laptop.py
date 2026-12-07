"""Noutbukdagi Whisper ishchisi (stt_worker/) bilan aloqa."""
import os
import time

import httpx
from django.conf import settings

from .base import STTError, STTProvider, STTResult, Word


class LaptopWhisperProvider(STTProvider):
    name = "laptop"

    def _headers(self):
        return {"X-API-Key": settings.LAPTOP_STT_SECRET}

    def transcribe(self, audio_path, mode, cfg):
        read_timeout = cfg.laptop_verbatim_timeout if mode == "verbatim" else cfg.laptop_chat_timeout
        timeout = httpx.Timeout(connect=cfg.laptop_connect_timeout, read=read_timeout, write=10.0, pool=2.0)
        data = {"mode": mode}
        if mode == "verbatim" and cfg.verbatim_prompt:
            data["prompt"] = cfg.verbatim_prompt
        started = time.monotonic()
        try:
            with open(audio_path, "rb") as fh:
                resp = httpx.post(
                    f"{cfg.laptop_url.rstrip('/')}/transcribe",
                    headers=self._headers(),
                    data=data,
                    files={"file": (os.path.basename(audio_path), fh, "application/octet-stream")},
                    timeout=timeout,
                )
        except httpx.HTTPError as exc:
            raise STTError(f"laptop: {exc.__class__.__name__}: {exc}") from exc
        if resp.status_code != 200:
            raise STTError(f"laptop: HTTP {resp.status_code}: {resp.text[:200]}")
        try:
            payload = resp.json()
        except ValueError as exc:
            raise STTError("laptop: JSON emas javob") from exc
        words = [
            Word(word=w["word"].strip(), start=float(w["start"]), end=float(w["end"]), probability=w.get("probability"))
            for w in payload.get("words") or []
            if w.get("word", "").strip()
        ]
        return STTResult(
            text=(payload.get("text") or "").strip(),
            words=words,
            duration=float(payload.get("duration") or 0),
            provider=self.name,
            model=payload.get("model", "whisper-large-v3-turbo"),
            elapsed_ms=int((time.monotonic() - started) * 1000),
        )

    def health(self, cfg):
        try:
            resp = httpx.get(
                f"{cfg.laptop_url.rstrip('/')}/health",
                headers=self._headers(),
                timeout=httpx.Timeout(cfg.laptop_connect_timeout + 1.0, connect=cfg.laptop_connect_timeout),
            )
        except httpx.HTTPError as exc:
            return False, {"error": f"{exc.__class__.__name__}"}
        if resp.status_code != 200:
            return False, {"error": f"HTTP {resp.status_code}"}
        try:
            info = resp.json()
        except ValueError:
            return False, {"error": "JSON emas javob"}
        return info.get("status") == "ok", info
