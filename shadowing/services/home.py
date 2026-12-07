"""Bosh sahifa va Speaking uchun "davom ettirish" shadowing kartasi. shadowing ilovasi to'ldiradi.

Qaytaradi: None (video yo'q) yoki
  {"video_id": int, "title": str, "level": str, "completed_segments": int, "segments_count": int,
   "estimated_minutes": int, "cover_url": absolute_url, "orientation": "portrait"|"landscape"}

Tanlov: foydalanuvchining eng oxirgi davom etayotgan videosi, bo'lmasa tavsiya etilgan (is_featured) video,
u ham bo'lmasa birinchi e'lon qilingan video.
"""
from . import catalog


def home_card(user, request=None):
    picked = catalog.resume_or_featured(user)
    if picked is None:
        return None
    video, progress, _kind = picked
    total = catalog.segments_count(video)
    block = catalog.user_block(progress, total)
    return {
        "video_id": video.id,
        "title": video.title,
        "level": video.level,
        "completed_segments": block["completed_segments"],
        "segments_count": total,
        "estimated_minutes": video.computed_estimated_minutes(total),
        "cover_url": catalog.cover_url(video, request),
        "orientation": video.orientation,
    }
