"""Lug'atning to'lib borishi: 3000 ta eng zarur so'zdan nechtasi qo'shilgani (panelda jonli ko'rinadi)."""
from datetime import timedelta

from django.core.cache import cache
from django.utils import timezone

from vocab.models import DictionaryEntry, Illustration, Sense, Source
from vocab.services import frequency, packs
from vocab.services.present import sense_image


def progress() -> dict:
    data = cache.get("dashboard:dictionary-progress")
    if data is None:
        data = _progress()
        cache.set("dashboard:dictionary-progress", data, timeout=3)
    return data


def _progress() -> dict:
    ready = set(DictionaryEntry.objects.filter(status=DictionaryEntry.Status.PUBLISHED, senses__isnull=False)
                .values_list("headword", flat=True))
    target = frequency.target()
    bands = {b.value: {"band": b.value, "label": b.label, "target": 0, "added": 0} for b in DictionaryEntry.Band}
    for word in target:
        row = bands[frequency.band(frequency.lookup(word)[0])]
        row["target"] += 1
        row["added"] += word in ready
    added = sum(b["added"] for b in bands.values())
    made = DictionaryEntry.objects.filter(source=Source.PACK)
    latest = list(made.order_by("-id").prefetch_related("senses__thumbnail", "senses__scenarios__illustration")[:8])
    hour = timezone.now() - timedelta(hours=1)
    return {
        "target": len(target), "added": added, "total": len(ready), "complete": added >= len(target),
        "last_hour": made.filter(created_at__gte=hour).count(),
        "senses": Sense.objects.filter(entry__source=Source.PACK).count(),
        "images": Illustration.objects.filter(file__startswith=packs.MEDIA_PREFIX).count(),
        "bands": [b for b in bands.values() if b["target"]],
        "latest": [{"id": e.pk, "word": s.word_display, "meaning": s.meaning_uz_short,
                    "image": ill.file.url if (ill := sense_image(s)) else None}
                   for e in latest for s in list(e.senses.all())[:1]],
    }
