"""Segment import: subtitr (qo'lda → avto) → zaxira STT → gaplarga normallashtirish → bazaga yozish."""
import logging
from dataclasses import dataclass

from django.db import transaction
from django.utils import timezone

from shadowing.models import CaptionSource, Segment, ShadowingVideo

from . import captions
from .normalize import build_segments

logger = logging.getLogger(__name__)


@dataclass
class ImportResult:
    video: ShadowingVideo
    status: str  # "imported" | "skipped" | "failed"
    count: int = 0
    source: str = ""
    message: str = ""

    @property
    def ok(self):
        return self.status != "failed"


def _fill_metadata(video, log):
    if video.title and video.duration_sec:
        return
    meta = captions.fetch_metadata(video.youtube_id)
    changed = []
    if not video.title and meta.get("title"):
        video.title = meta["title"][:200]
        changed.append("title")
    if not video.duration_sec and meta.get("duration_sec"):
        video.duration_sec = meta["duration_sec"]
        changed.append("duration_sec")
    if changed:
        video.save(update_fields=changed + ["updated_at"])
        log.append("Ma'lumot to'ldirildi: " + ", ".join(changed))


def _sources(video):
    yield "youtube_manual", lambda: captions.fetch_youtube_captions(video.youtube_id, generated=False)
    yield "youtube_auto", lambda: captions.fetch_youtube_captions(video.youtube_id, generated=True)
    yield "stt", lambda: captions.transcribe_with_stt(video.youtube_id, video.clip_start_ms, video.clip_end_ms)


def import_segments(video: ShadowingVideo, *, force: bool = False) -> ImportResult:
    if not force and video.segments.exists():
        return ImportResult(video, "skipped", video.segments.count(),
                            message="Segmentlar allaqachon bor (qayta import uchun --force).")

    log = []
    try:
        _fill_metadata(video, log)
    except Exception as exc:  # metadata ixtiyoriy
        log.append(f"Ma'lumot olinmadi: {exc}")

    segments, source = [], ""
    for name, fetch in _sources(video):
        try:
            raw = fetch()
        except captions.TranscriptUnavailable as exc:
            log.append(f"{name}: {exc}")
            continue
        except Exception as exc:
            logger.exception("Import manbasi %s kutilmagan xato berdi", name)
            log.append(f"{name}: kutilmagan xato {exc.__class__.__name__}: {exc}")
            continue
        segments = build_segments(
            snippets=raw.snippets if raw.words is None else None,
            words=raw.words,
            clip_start_ms=video.clip_start_ms,
            clip_end_ms=video.clip_end_ms,
            duration_ms=video.duration_sec * 1000 if video.duration_sec else None,
        )
        if segments:
            source = raw.source
            break
        log.append(f"{name}: mashq oynasida gap topilmadi.")

    if not segments:
        video.import_log = "\n".join(log)
        video.save(update_fields=["import_log", "updated_at"])
        return ImportResult(video, "failed", message="; ".join(log) or "Matn topilmadi.")

    with transaction.atomic():
        video.segments.all().delete()
        Segment.objects.bulk_create(
            Segment(video=video, index=i, text=s["text"], start_ms=s["start_ms"], end_ms=s["end_ms"])
            for i, s in enumerate(segments, start=1)
        )
        video.caption_source = source
        video.imported_at = timezone.now()
        log.append(f"{len(segments)} ta segment yaratildi ({CaptionSource(source).label}).")
        video.import_log = "\n".join(log)
        video.save(update_fields=["caption_source", "imported_at", "import_log", "updated_at"])
    return ImportResult(video, "imported", len(segments), source, log[-1])
