"""Seed (shadowing/seed/videos.json) yuklash va eksport qilish. Yuklash tarmoqsiz ishlaydi."""
import json
import os
import shutil
from pathlib import Path

from django.core.files import File
from django.core.files.storage import default_storage
from django.db import transaction

from shadowing.models import CaptionSource, Segment, ShadowingVideo

SEED_DIR = Path(__file__).resolve().parent.parent / "seed"
SEED_FILE = SEED_DIR / "videos.json"
IMAGES_DIR = SEED_DIR / "images"
UPLOAD_DIR = "shadowing"

VIDEO_FIELDS = ["title", "level", "category", "orientation", "duration_sec", "clip_start_ms", "clip_end_ms",
                "estimated_minutes", "order"]


def _attach_cover(video, filename, images_dir=IMAGES_DIR):
    """Muqovani MEDIA/shadowing/ ga nusxalaydi (fayl allaqachon bo'lsa, qayta yozmaydi)."""
    if not filename:
        return False
    source = Path(images_dir) / filename
    if not source.is_file():
        return False
    name = f"{UPLOAD_DIR}/{filename}"
    if default_storage.exists(name):
        video.cover.name = name
    else:
        with open(source, "rb") as fh:
            video.cover.save(filename, File(fh), save=False)
    return True


def _write_segments(video, segments):
    video.segments.all().delete()
    Segment.objects.bulk_create(
        Segment(video=video, index=s["index"], text=s["text"], start_ms=s["start_ms"], end_ms=s["end_ms"])
        for s in segments
    )
    return len(segments)


def load_seed(path=SEED_FILE, images_dir=IMAGES_DIR, *, update=False):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    stats = {"created": 0, "updated": 0, "unchanged": 0, "segments": 0, "covers": 0}
    for item in data["videos"]:
        with transaction.atomic():
            video = ShadowingVideo.objects.filter(youtube_id=item["youtube_id"]).first()
            fields = {f: item.get(f) for f in VIDEO_FIELDS if f in item}
            if video is None:
                video = ShadowingVideo(youtube_id=item["youtube_id"], is_published=True,
                                       is_featured=bool(item.get("is_featured")),
                                       caption_source=item.get("caption_source") or CaptionSource.SEED, **fields)
                stats["covers"] += _attach_cover(video, item.get("cover"), images_dir)
                video.save()
                stats["segments"] += _write_segments(video, item["segments"])
                stats["created"] += 1
                continue

            changed = False
            if update:
                for f, value in fields.items():
                    setattr(video, f, value)
                video.caption_source = item.get("caption_source") or CaptionSource.SEED
                changed = True
            if not video.cover or (update and item.get("cover")):
                if _attach_cover(video, item.get("cover"), images_dir):
                    stats["covers"] += 1
                    changed = True
            if changed:
                video.save()
            if update or not video.segments.exists():
                stats["segments"] += _write_segments(video, item["segments"])
                changed = True
            stats["updated" if changed else "unchanged"] += 1
    return stats


def export_seed(video_ids=None, output=None):
    """Bazadagi videolarni seed formatiga yozadi. Mavjud seed'dagi `source` ma'lumotlari saqlanadi."""
    output = Path(output) if output else SEED_FILE
    previous = {}
    if output.is_file():
        previous = {v["youtube_id"]: v for v in json.loads(output.read_text(encoding="utf-8")).get("videos", [])}
    qs = ShadowingVideo.objects.order_by("order", "id").prefetch_related("segments")
    if video_ids:
        qs = qs.filter(pk__in=video_ids)
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    videos = []
    for video in qs:
        cover = previous.get(video.youtube_id, {}).get("cover", "")
        if video.cover:
            cover = os.path.basename(video.cover.name)
            target = IMAGES_DIR / cover
            if not target.exists():
                with video.cover.open("rb") as src, open(target, "wb") as dst:
                    shutil.copyfileobj(src, dst)
        item = {
            "youtube_id": video.youtube_id,
            **{f: getattr(video, f) for f in VIDEO_FIELDS},
            "is_featured": video.is_featured,
            "cover": cover,
            "caption_source": video.caption_source,
            "source": previous.get(video.youtube_id, {}).get("source", {}),
            "segments": [
                {"index": s.index, "text": s.text, "start_ms": s.start_ms, "end_ms": s.end_ms}
                for s in sorted(video.segments.all(), key=lambda s: s.index)
            ],
        }
        videos.append(item)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({"version": 1, "videos": videos}, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    return output, len(videos)
