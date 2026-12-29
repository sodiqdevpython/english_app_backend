"""So'z chastotasi: ingliz tilida nechanchi o'rinda turishi (vocab/seed/frequency.json)."""
import json
from functools import lru_cache
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "seed" / "frequency.json"
BANDS = (500, 1000, 2000, 3000, 5000, 10000)


@lru_cache(maxsize=1)
def _data() -> dict:
    return json.loads(PATH.read_text(encoding="utf-8"))


def lookup(word: str):
    """(o'rni, 1 mln so'zda necha marta) yoki (None, None)."""
    return tuple(_data()["words"].get(word) or (None, None))


def target() -> list[str]:
    """Oldindan tayyorlanadigan 3000 ta so'z (chastota tartibida)."""
    return _data()["target"]


def band(rank):
    return next((b for b in BANDS if rank <= b), None) if rank else None


def fill_missing() -> int:
    """Chastotasi yozilmagan yozuvlarga o'rnini qo'yadi (maydon qo'shilishidan oldin yaratilganlar)."""
    from vocab.models import DictionaryEntry

    todo = []
    for entry in DictionaryEntry.objects.filter(frequency_rank=None).only("id", "headword"):
        rank, per_million = lookup(entry.headword)
        if rank:
            entry.frequency_rank, entry.frequency_pm, entry.frequency_band = rank, per_million, band(rank)
            todo.append(entry)
    DictionaryEntry.objects.bulk_update(todo, ["frequency_rank", "frequency_pm", "frequency_band"], batch_size=500)
    return len(todo)
