"""Noutbukdagi STT ishchisi: Whisper large-v3-turbo (GPU), faqat ikki ish qiladi:
  POST /transcribe  — audioni matnga aylantiradi (mode=chat | verbatim)
  GET  /health      — "ishlayapman" holati

Tunnel orqali ochiq internetda turadi, shuning uchun:
  * faqat X-API-Key sarlavhasida to'g'ri maxfiy kalit bilan kelgan so'rovlarga javob beradi;
  * daqiqasiga so'rovlar soni va fayl hajmi cheklangan;
  * jarayon past ustuvorlikda ishlaydi (noutbuk egasi o'z ishini bemalol qila oladi).
"""
import hmac
import logging
import os
import sys
import tempfile
import threading
import time
from collections import deque
from pathlib import Path

from dotenv_loader import load_env

load_env(Path(__file__).with_name(".env"))

API_KEY = os.environ.get("STT_API_KEY", "")
MODEL_NAME = os.environ.get("STT_MODEL", "large-v3-turbo")
DEVICE = os.environ.get("STT_DEVICE", "cuda")
COMPUTE_TYPE = os.environ.get("STT_COMPUTE_TYPE", "float16")
MAX_FILE_BYTES = int(os.environ.get("STT_MAX_FILE_BYTES", str(5 * 1024 * 1024)))
RATE_LIMIT_PER_MIN = int(os.environ.get("STT_RATE_LIMIT_PER_MIN", "60"))
MAX_AUDIO_SECONDS = float(os.environ.get("STT_MAX_AUDIO_SECONDS", "75"))

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("stt_worker")

if not API_KEY or len(API_KEY) < 24:
    sys.exit("STT_API_KEY .env faylida o'rnatilmagan yoki juda qisqa (kamida 24 belgi).")


def _add_cuda_dll_dirs():
    """Windows: pip orqali o'rnatilgan cuBLAS/cuDNN DLL'larini topish."""
    if os.name != "nt":
        return
    import site

    for base in site.getsitepackages():
        for sub in ("nvidia/cublas/bin", "nvidia/cudnn/bin", "nvidia/cuda_nvrtc/bin"):
            path = Path(base) / sub
            if path.is_dir():
                os.add_dll_directory(str(path))
                os.environ["PATH"] = str(path) + os.pathsep + os.environ.get("PATH", "")


def _lower_priority():
    try:
        import psutil

        proc = psutil.Process()
        if os.name == "nt":
            proc.nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
        else:
            proc.nice(10)
    except Exception as exc:  # pragma: no cover
        log.warning("Ustuvorlikni pasaytirib bo'lmadi: %s", exc)


_add_cuda_dll_dirs()
_lower_priority()

from fastapi import Depends, FastAPI, File, Form, Header, HTTPException, UploadFile  # noqa: E402
from faster_whisper import WhisperModel  # noqa: E402

log.info("Model yuklanmoqda: %s (%s, %s)", MODEL_NAME, DEVICE, COMPUTE_TYPE)
model = WhisperModel(MODEL_NAME, device=DEVICE, compute_type=COMPUTE_TYPE)


def _warmup():
    """Birinchi so'rov sekin bo'lmasligi uchun CUDA/cuDNN'ni oldindan ishga tushiramiz."""
    import numpy as np

    started = time.monotonic()
    silence = (np.random.default_rng(0).standard_normal(16000 * 2) * 0.001).astype("float32")
    for kwargs in ({"beam_size": 1}, {"beam_size": 5, "word_timestamps": True}):
        list(model.transcribe(silence, language="en", **kwargs)[0])
    log.info("Isitish tugadi: %.1f s", time.monotonic() - started)


_warmup()
log.info("Model tayyor")

# Bitta GPU: so'rovlarni ketma-ket bajaramiz (video xotira 4 GB)
gpu_lock = threading.Lock()
_busy = threading.Event()
_requests = deque()
_rate_lock = threading.Lock()
_stats = {"started_at": time.time(), "requests": 0, "errors": 0, "last_ms": None}

app = FastAPI(title="Speaking AI STT worker", docs_url=None, redoc_url=None, openapi_url=None)


def require_key(x_api_key: str = Header(default="")):
    if not x_api_key or not hmac.compare_digest(x_api_key, API_KEY):
        raise HTTPException(status_code=401, detail="unauthorized")


def rate_limit():
    now = time.monotonic()
    with _rate_lock:
        while _requests and now - _requests[0] > 60:
            _requests.popleft()
        if len(_requests) >= RATE_LIMIT_PER_MIN:
            raise HTTPException(status_code=429, detail="rate limit")
        _requests.append(now)


@app.get("/health", dependencies=[Depends(require_key)])
def health():
    return {
        "status": "ok",
        "model": f"whisper-{MODEL_NAME}",
        "device": DEVICE,
        "busy": _busy.is_set(),
        "uptime_s": int(time.time() - _stats["started_at"]),
        "requests": _stats["requests"],
        "errors": _stats["errors"],
        "last_ms": _stats["last_ms"],
    }


@app.post("/transcribe", dependencies=[Depends(require_key), Depends(rate_limit)])
def transcribe(file: UploadFile = File(...), mode: str = Form("chat"), prompt: str = Form("")):
    if mode not in ("chat", "verbatim"):
        raise HTTPException(status_code=400, detail="mode must be chat or verbatim")
    data = file.file.read(MAX_FILE_BYTES + 1)
    if len(data) > MAX_FILE_BYTES:
        raise HTTPException(status_code=413, detail="file too large")
    if not data:
        raise HTTPException(status_code=400, detail="empty file")

    suffix = Path(file.filename or "audio.m4a").suffix[:6] or ".m4a"
    started = time.monotonic()
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
    try:
        tmp.write(data)
        tmp.close()
        with gpu_lock:
            _busy.set()
            try:
                result = _run(tmp.name, mode, prompt)
            finally:
                _busy.clear()
    except HTTPException:
        raise
    except Exception as exc:
        _stats["errors"] += 1
        log.exception("Transkripsiya xatosi")
        raise HTTPException(status_code=500, detail=f"transcription failed: {exc.__class__.__name__}")
    finally:
        try:
            os.unlink(tmp.name)
        except OSError:
            pass
    elapsed = int((time.monotonic() - started) * 1000)
    _stats["requests"] += 1
    _stats["last_ms"] = elapsed
    result["elapsed_ms"] = elapsed
    log.info("%s: %.1fs audio -> %d ms", mode, result["duration"], elapsed)
    return result


def _run(path, mode, prompt):
    verbatim = mode == "verbatim"
    segments, info = model.transcribe(
        path,
        language="en",
        task="transcribe",
        beam_size=5 if verbatim else 1,
        best_of=5 if verbatim else 1,
        temperature=0.0,
        word_timestamps=verbatim,
        initial_prompt=(prompt or None) if verbatim else None,
        condition_on_previous_text=False,
        vad_filter=False,  # VAD CPU vaqtini oladi va verbatim rejimida "um/uh"larni kesib yuborishi mumkin
        without_timestamps=not verbatim,
    )
    if info.duration > MAX_AUDIO_SECONDS:
        raise HTTPException(status_code=413, detail="audio too long")
    texts, words = [], []
    for seg in segments:
        texts.append(seg.text.strip())
        for w in seg.words or []:
            words.append({"word": w.word.strip(), "start": round(w.start, 2), "end": round(w.end, 2),
                          "probability": round(w.probability, 3)})
    return {
        "text": " ".join(t for t in texts if t).strip(),
        "words": words,
        "duration": round(info.duration, 2),
        "model": f"whisper-{MODEL_NAME}",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host=os.environ.get("STT_HOST", "127.0.0.1"), port=int(os.environ.get("STT_PORT", "8000")),
                log_level="info", access_log=False)
