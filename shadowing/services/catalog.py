"""Video kartalari, foydalanuvchi progressi va tavsiyalar — API va Bosh sahifa kartasi uchun umumiy mantiq."""
from django.db.models import Count
from django.utils import timezone

from shadowing.models import LEVEL_ORDER, ProgressStatus, ShadowingVideo, UserShadowingProgress


def published_videos():
    """E'lon qilingan va kamida bitta segmenti bor videolar (segmentsiz video ilovada ochilmaydi)."""
    return (
        ShadowingVideo.objects.filter(is_published=True)
        .annotate(n_segments=Count("segments"))
        .filter(n_segments__gt=0)
        .order_by("order", "id")
    )


def absolute(request, url):
    if not url:
        return None
    return request.build_absolute_uri(url) if request is not None else url


def cover_url(video, request=None):
    return absolute(request, video.cover.url) if video.cover else None


def segments_count(video):
    n = getattr(video, "n_segments", None)
    return video.segments.count() if n is None else n


def practice_duration_sec(video):
    """Mashq oynasi davomiyligi (clip bo'lsa — clip uzunligi, aks holda butun video)."""
    start = video.clip_start_ms or 0
    end = video.clip_end_ms or (video.duration_sec * 1000 if video.duration_sec else 0)
    if end > start:
        return round((end - start) / 1000)
    return video.duration_sec


def level_rank(level):
    return LEVEL_ORDER.index(level) if level in LEVEL_ORDER else 1


def progress_map(user, videos):
    if not user or not user.is_authenticated:
        return {}
    ids = [v.id for v in videos]
    return {p.video_id: p for p in UserShadowingProgress.objects.filter(user=user, video_id__in=ids)}


def user_block(progress, total):
    if progress is None:
        return {"current_segment_index": 1, "completed_segments": 0, "percent": 0,
                "status": ProgressStatus.NOT_STARTED.value}
    completed = min(progress.completed_segments, total)
    current = min(max(progress.current_segment_index, 1), max(total, 1))
    if total and completed >= total:
        status = ProgressStatus.COMPLETED.value
    elif completed == 0 and progress.status == ProgressStatus.NOT_STARTED:
        status = ProgressStatus.NOT_STARTED.value
    else:
        status = ProgressStatus.IN_PROGRESS.value
    return {
        "current_segment_index": current,
        "completed_segments": completed,
        "percent": round(completed * 100 / total) if total else 0,
        "status": status,
    }


def video_card(video, progress, request=None):
    total = segments_count(video)
    return {
        "id": video.id,
        "title": video.title,
        "level": video.level,
        "category": video.category,
        "duration_sec": practice_duration_sec(video),
        "orientation": video.orientation,
        "cover_url": cover_url(video, request),
        "segments_count": total,
        "estimated_minutes": video.computed_estimated_minutes(total),
        "user": user_block(progress, total),
    }


def resume_progress(user):
    """Eng oxirgi davom etayotgan video progressi (e'lon qilingan va segmentli videolar orasidan)."""
    if not user or not user.is_authenticated:
        return None
    published_ids = published_videos().values("id")
    return (
        UserShadowingProgress.objects.filter(user=user, status=ProgressStatus.IN_PROGRESS, video_id__in=published_ids)
        .select_related("video")
        .order_by("-last_session_at", "-updated_at")
        .first()
    )


def featured_video():
    qs = published_videos()
    return qs.filter(is_featured=True).first() or qs.first()


def resume_or_featured(user):
    """(video, progress, kind) — kind: "continue" (davom ettirish) yoki "featured" (tavsiya). Video yo'q — None."""
    progress = resume_progress(user)
    if progress is not None:
        video = published_videos().get(pk=progress.video_id)
        return video, progress, "continue"
    video = featured_video()
    if video is None:
        return None
    progress = None
    if user and user.is_authenticated:
        progress = UserShadowingProgress.objects.filter(user=user, video=video).first()
    return video, progress, "featured"


def recommendation(user, current_video):
    """Keyingi tavsiya: tugatilmagan videolar avval, so'ng darajasi yaqinroq, so'ng admin tartibi."""
    candidates = list(published_videos().exclude(pk=current_video.pk))
    if not candidates:
        return None, None
    progress = progress_map(user, candidates)
    current_rank = level_rank(current_video.level)

    def key(video):
        block = user_block(progress.get(video.id), segments_count(video))
        return (block["status"] == ProgressStatus.COMPLETED, abs(level_rank(video.level) - current_rank),
                video.order, video.id)

    best = min(candidates, key=key)
    return best, progress.get(best.id)


def get_or_create_progress(user, video, *, lock=False):
    qs = UserShadowingProgress.objects
    if lock:
        qs = qs.select_for_update()
    progress, _ = qs.get_or_create(user=user, video=video)
    return progress


def apply_progress(progress, *, current=None, completed=None, total):
    """Progressni yangilaydi va holatni (in_progress / completed) qayta hisoblaydi. save() chaqirmaydi."""
    if current is not None:
        progress.current_segment_index = min(max(int(current), 1), max(total, 1))
    if completed is not None:
        progress.completed_segments = min(max(int(completed), 0), total)
    was_completed = progress.status == ProgressStatus.COMPLETED
    if total and progress.completed_segments >= total:
        progress.status = ProgressStatus.COMPLETED
        if not was_completed:
            progress.times_completed += 1
    else:
        progress.status = ProgressStatus.IN_PROGRESS
    progress.last_session_at = timezone.now()
    return progress
