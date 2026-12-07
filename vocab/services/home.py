"""Bosh sahifa uchun lug'at kartasi (learning ilovasining GET /home ishlatadi).

Qaytaradi: {"due_count": int, "new_count": int, "review_count": int, "estimated_minutes": int,
            "preview_images": [absolute_url, ... (<=3)]}
"""
from vocab.models import UserWord, VocabSettings

from . import memory, present


def home_summary(user, request=None) -> dict:
    cfg = VocabSettings.load()
    words = (UserWord.objects.filter(user=user).select_related("sense__thumbnail")
             .prefetch_related("sense__scenarios__illustration"))
    due = list(words.filter(memory.q_due(user)).order_by("next_due_at", "id"))
    new_quota = memory.new_quota_left(user, cfg)
    new = list(words.filter(memory.q_new()).order_by("saved_at", "id")[:new_quota]) if new_quota else []
    images = []
    for uw in due + new:
        url = present.ill_url(request, present.sense_image(uw.sense))
        if url and url not in images:
            images.append(url)
        if len(images) == 3:
            break
    total = len(due) + len(new)
    return {"due_count": total, "new_count": len(new), "review_count": len(due),
            "estimated_minutes": memory.estimate_minutes(total, cfg), "preview_images": images}


def words_summary(user, request=None) -> dict:
    """GET /me/words/summary: home_summary + kutubxona sonlari."""
    cfg = VocabSettings.load()
    data = home_summary(user, request)
    base = UserWord.objects.filter(user=user)
    saved = base.count()
    mastered = base.filter(memory.q_mastered(cfg)).count()
    data["counts"] = {"saved": saved, "mastered": mastered, "learning": saved - mastered,
                      "due": base.filter(memory.q_due(user)).count()}
    return data
