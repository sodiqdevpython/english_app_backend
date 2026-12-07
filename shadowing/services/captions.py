"""Video matnini olish: YouTube subtitrlari (youtube-transcript-api 1.x) va zaxira — yt-dlp + STT.

Barcha tarmoq chaqiruvlari shu modulda: testlarda aynan shu funksiyalar mock qilinadi.
"""
import logging
import os
import shutil
import tempfile
from dataclasses import dataclass, field

import httpx

logger = logging.getLogger(__name__)


class TranscriptUnavailable(Exception):
    """Bu manbadan matn olib bo'lmadi (sababi xabarda, o'zbekcha)."""


@dataclass
class RawTranscript:
    source: str  # "youtube_manual" | "youtube_auto" | "stt"
    language: str = "en"
    snippets: list = field(default_factory=list)  # [{"text", "start", "duration"}] soniyada
    words: list | None = None  # STT: [{"word", "start", "end"}] soniyada


def fetch_youtube_captions(video_id: str, *, generated: bool) -> RawTranscript:
    """Inglizcha subtitr: generated=False — faqat qo'lda yozilgan, True — faqat avto-subtitr."""
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except ImportError as exc:  # pragma: no cover
        raise TranscriptUnavailable("youtube-transcript-api o'rnatilmagan.") from exc

    try:
        transcript_list = YouTubeTranscriptApi().list(video_id)
    except Exception as exc:
        raise TranscriptUnavailable(f"YouTube subtitrlar ro'yxatini bermadi: {exc.__class__.__name__}") from exc

    candidates = [t for t in transcript_list if t.language_code.lower().startswith("en") and t.is_generated == generated]
    if not candidates:
        kind = "avto-subtitr" if generated else "qo'lda yozilgan inglizcha subtitr"
        raise TranscriptUnavailable(f"Videoda {kind} yo'q.")
    # en / en-US birinchi, keyin en-GB va boshqalar
    candidates.sort(key=lambda t: (t.language_code.lower() not in ("en", "en-us"), t.language_code))
    transcript = candidates[0]
    try:
        fetched = transcript.fetch()
    except Exception as exc:
        raise TranscriptUnavailable(f"Subtitrni yuklab bo'lmadi: {exc.__class__.__name__}") from exc
    snippets = [{"text": s.text, "start": float(s.start), "duration": float(s.duration)} for s in fetched]
    if not snippets:
        raise TranscriptUnavailable("Subtitr bo'sh.")
    return RawTranscript(source="youtube_auto" if generated else "youtube_manual",
                         language=transcript.language_code, snippets=snippets)


def _yt_dlp():
    try:
        import yt_dlp
    except ImportError as exc:
        raise TranscriptUnavailable("yt-dlp o'rnatilmagan.") from exc
    return yt_dlp


def transcribe_with_stt(video_id: str, clip_start_ms=None, clip_end_ms=None) -> RawTranscript:
    """Audioni yt-dlp bilan yuklab, speaking STT routeri (noutbuk Whisper → Groq) orqali so'zma-so'z matnga aylantiradi."""
    yt_dlp = _yt_dlp()
    from speaking.services.stt import router as stt_router

    tmpdir = tempfile.mkdtemp(prefix="shadowing_")
    offset = 0.0
    try:
        opts = {
            # 139 = m4a 48 kbit/s: 30 daqiqalik video ham Groq'ning 25 MB chegarasiga sig'adi (ffmpeg shart emas)
            "format": "139/bestaudio[abr<=80]/worstaudio/bestaudio",
            "outtmpl": os.path.join(tmpdir, "audio.%(ext)s"),
            "quiet": True,
            "no_warnings": True,
            "noplaylist": True,
        }
        if (clip_start_ms or clip_end_ms) and shutil.which("ffmpeg"):
            from yt_dlp.utils import download_range_func

            start = (clip_start_ms or 0) / 1000
            end = clip_end_ms / 1000 if clip_end_ms else float("inf")
            opts["download_ranges"] = download_range_func(None, [(max(start - 2, 0), end + 2)])
            opts["force_keyframes_at_cuts"] = True
            offset = max(start - 2, 0)
        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                ydl.download([f"https://www.youtube.com/watch?v={video_id}"])
        except Exception as exc:
            raise TranscriptUnavailable(f"Audioni yuklab bo'lmadi (yt-dlp): {exc.__class__.__name__}") from exc
        files = [os.path.join(tmpdir, f) for f in os.listdir(tmpdir)]
        if not files:
            raise TranscriptUnavailable("yt-dlp audio fayl qaytarmadi.")
        try:
            result = stt_router.transcribe(files[0], "verbatim")
        except Exception as exc:
            raise TranscriptUnavailable(f"Nutqni tanish ishlamadi: {exc}") from exc
        words = [
            {"word": w["word"], "start": float(w["start"]) + offset, "end": float(w["end"]) + offset}
            for w in result.words_as_dicts()
        ]
        if not words:
            raise TranscriptUnavailable("STT so'z vaqtlarini qaytarmadi.")
        return RawTranscript(source="stt", words=words)
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def fetch_metadata(video_id: str) -> dict:
    """{"title", "duration_sec"} — avval yt-dlp (davomiylik bilan), bo'lmasa oEmbed (faqat nom)."""
    meta = {"title": "", "duration_sec": 0}
    try:
        yt_dlp = _yt_dlp()
        with yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "skip_download": True, "noplaylist": True}) as ydl:
            info = ydl.extract_info(f"https://www.youtube.com/watch?v={video_id}", download=False)
        meta["title"] = info.get("title") or ""
        meta["duration_sec"] = int(info.get("duration") or 0)
        if meta["title"] and meta["duration_sec"]:
            return meta
    except Exception as exc:
        logger.info("yt-dlp metadata olinmadi (%s): %s", video_id, exc)
    try:
        resp = httpx.get(
            "https://www.youtube.com/oembed",
            params={"url": f"https://www.youtube.com/watch?v={video_id}", "format": "json"},
            timeout=10,
        )
        if resp.is_success:
            meta["title"] = meta["title"] or resp.json().get("title", "")
    except Exception as exc:
        logger.info("oEmbed ishlamadi (%s): %s", video_id, exc)
    return meta
