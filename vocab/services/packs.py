"""Tayyor so'zlar to'plamlarini (vocab/seed/packs/*.json) bazaga yuklash: rasmlar shu yerda, API chaqiruvisiz chiziladi.

To'plamlar koddan alohida ham yetib keladi: GitHub'dagi manifest.json tekshirib turiladi, yangi to'plam chiqsa serverni
qayta yig'masdan yuklanadi (settings.VOCAB_PACKS_URL; bo'sh bo'lsa faqat kod bilan kelgan fayllar). Bir so'z faqat matni
yoki rasm tavsifi o'zgarganda qayta yoziladi, shuning uchun takror ishga tushirish xavfsiz va tez.
"""
import hashlib
import json
import logging
import re
import time
from pathlib import Path

import httpx
from django.conf import settings
from django.core.cache import cache
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.db import transaction

from vocab.art import ArtError, render
from vocab.models import ContextScene, DictionaryEntry, Illustration, Scenario, Sense, Source, VocabPack

from .pack_format import normalize_word, pic_seed
from .svg import SVGRejected, sanitize_svg

logger = logging.getLogger(__name__)

PACK_DIR = Path(__file__).resolve().parents[1] / "seed" / "packs"
MEDIA_PREFIX = "vocab/img/packs/"
MAX_PACK_BYTES = 3 * 1024 * 1024
NAME = re.compile(r"^\d{4}[a-z0-9-]*\.json$")
LOCK, PAUSE = "vocab:packs:lock", "vocab:packs:remote-pause"
CHECK_SECONDS, IDLE_SECONDS, RETRY_SECONDS = 290, 6 * 3600, 3600


class PackError(Exception):
    pass


# --- to'plamlar qayerdan olinadi ------------------------------------------------------------------------------

def local_manifest() -> dict:
    try:
        return json.loads((PACK_DIR / "manifest.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {"packs": {}, "complete": False}


def _download(name) -> bytes:
    with httpx.stream("GET", settings.VOCAB_PACKS_URL.rstrip("/") + "/" + name, timeout=20) as r:
        r.raise_for_status()
        raw = b""
        for chunk in r.iter_bytes():
            raw += chunk
            if len(raw) > MAX_PACK_BYTES:
                raise PackError(f"{name}: fayl juda katta")
    return raw


def remote_manifest() -> dict | None:
    """GitHub'dagi eng yangi ro'yxat. None — hozir tekshirilmaydi (sozlanmagan, yaqinda tekshirilgan yoki aloqa yo'q)."""
    if not settings.VOCAB_PACKS_URL or not cache.add(PAUSE, 1, timeout=CHECK_SECONDS):
        return None
    try:
        data = json.loads(_download("manifest.json"))
        packs = {n: p for n, p in data["packs"].items() if NAME.match(n) and re.fullmatch(r"[0-9a-f]{40}", p["sha1"])}
        return {"packs": packs, "complete": bool(data.get("complete"))}
    except (httpx.HTTPError, PackError, ValueError, KeyError, TypeError, AttributeError) as exc:
        logger.warning("So'z to'plamlari ro'yxati olinmadi: %s", exc)
        return None


def _read(name, sha1) -> bytes | None:
    path = PACK_DIR / name
    if path.is_file():
        raw = path.read_bytes()
        if hashlib.sha1(raw).hexdigest() == sha1:
            return raw
    if not settings.VOCAB_PACKS_URL:
        return None
    raw = _download(name)
    if hashlib.sha1(raw).hexdigest() != sha1:  # GitHub keshi ro'yxatdan orqada qolgan bo'lishi mumkin: keyinroq
        raise PackError(f"{name}: tarkibi ro'yxatdagiga mos emas")
    return raw


# --- so'zni yozish --------------------------------------------------------------------------------------------

def _gloss(text) -> set:
    return {w for w in re.findall(r"[^\W\d_][\w‘’'-]{2,}", (text or "").lower())}


def _find_sense(entry, key, data, taken):
    """Shu to'plamdan yozilgan ma'no yoki xuddi shu ma'noning ilgari AI bilan yaratilgani."""
    pool = [s for s in entry.senses.all() if s.pk not in taken]
    for s in pool:
        if s.seed_key == key:
            return s
    words = _gloss(data["short"]) | _gloss(data["full"])
    for s in pool:
        if s.seed_key is None and s.pos == data["pos"] and words & _gloss(s.meaning_uz_short):
            return s
    return None


def _draw(word, i, kind, pic):
    svg = sanitize_svg(render(pic, pic_seed(word, i, kind)))
    slug = re.sub(r"[^a-z0-9]+", "-", word.lower()).strip("-")
    digest = hashlib.sha1(svg.encode()).hexdigest()[:10]
    return f"{MEDIA_PREFIX}{slug}-{i + 1}-{kind}-{digest}.svg", svg


def _illustration(current, sense, kind, drawn, block):
    name, _svg = drawn
    values = {"file": name, "kind": kind, "sense": sense, "alt_uz": block["alt"][:300], "source": Source.PACK,
              "prompt": json.dumps(block["pic"], ensure_ascii=False)}
    if current is not None and current.file.name.startswith(MEDIA_PREFIX):
        for k, v in values.items():
            setattr(current, k, v)
        current.save()
        return current
    return Illustration.objects.create(**values)


def load_word(data: dict) -> DictionaryEntry:
    """Bitta so'zni barcha ma'no, misol va rasmlari bilan yozadi yoki yangilaydi."""
    data = normalize_word(data)
    word = data["word"].replace("’", "'").lower()
    drawn = [{kind: _draw(word, i, kind, s[kind]["pic"]) for kind in ("general", "funny", "scene")}
             for i, s in enumerate(data["senses"])]
    for pics in drawn:
        for name, svg in pics.values():
            if not default_storage.exists(name):
                default_storage.save(name, ContentFile(svg.encode("utf-8")))
    with transaction.atomic():
        entry, created = DictionaryEntry.objects.get_or_create(
            headword=word, defaults={"ipa": data["ipa"], "source": Source.PACK,
                                     "status": DictionaryEntry.Status.PUBLISHED})
        if not created and (entry.source == Source.AI or entry.ipa != data["ipa"]):
            entry.ipa, entry.source, entry.status = data["ipa"], Source.PACK, DictionaryEntry.Status.PUBLISHED
            entry.save()
        taken, counts = set(), {}
        for i, (s, pics) in enumerate(zip(data["senses"], drawn)):
            counts[s["pos"]] = counts.get(s["pos"], 0) + 1
            key = f"{word}-{s['pos']}" + (f"-{counts[s['pos']]}" if counts[s["pos"]] > 1 else "")
            sense = None if created else _find_sense(entry, key, s, taken)
            sense = _save_sense(entry, sense, key, i, s, pics)
            taken.add(sense.pk)
        if not created:  # ilgari yaratilgan boshqa ma'nolar oxiriga suriladi
            for n, other in enumerate(entry.senses.exclude(pk__in=taken).order_by("order", "id")):
                Sense.objects.filter(pk=other.pk).update(order=len(taken) + n)
    return entry


def _save_sense(entry, sense, key, order, s, pics):
    fields = {
        "seed_key": key, "order": order, "pos": s["pos"], "word_display": s["show"][:64], "level": s["level"],
        "meaning_uz_short": s["short"][:120], "meaning_uz_full": s["full"][:255], "definition_en": s["def"][:255],
        "examples": [{"text": e[0], "highlight": e[1], "translation_uz": e[2]} for e in s["examples"]],
        "synonyms": s["synonyms"],
    }
    if sense is None:
        sense = Sense.objects.create(entry=entry, **fields)
        old, old_scene = {}, None
    else:
        for k, v in fields.items():
            setattr(sense, k, v)
        sense.save()
        old = {x.kind: x for x in sense.scenarios.select_related("illustration").exclude(kind="personal")}
        old_scene = sense.context_scenes.select_related("illustration").filter(source=Source.PACK).first()
    for kind in ("general", "funny"):
        b, current = s[kind], old.get(kind)
        ill = _illustration(current and current.illustration, sense, Illustration.Kind.SCENARIO, pics[kind], b)
        Scenario.objects.update_or_create(sense=sense, kind=kind, interest="", defaults={
            "illustration": ill, "example_en": b["en"][:255], "highlight": b["hl"][:64],
            "translation_uz": b["uz"][:300], "explain_uz": b["explain"][:300], "clue_uz": b["clue"][:300],
            "source": Source.PACK})
    thumbnail = ill  # kulgili rasm eslab qolishga eng qulayi: ro'yxatlarda ham shu turadi
    b = s["scene"]
    values = {"illustration": _illustration(old_scene and old_scene.illustration, sense, Illustration.Kind.SCENE,
                                            pics["scene"], b),
              "narration_en": b["story"][:400], "answer_sentence_en": b["answer"][:255], "highlight": b["hl"][:64],
              "explanation_uz": b["explain"][:400], "hint_uz": b["hint"][:300], "image_alt_uz": b["alt"][:300],
              "source": Source.PACK}
    if old_scene is None:
        ContextScene.objects.create(sense=sense, **values)
    else:
        ContextScene.objects.filter(pk=old_scene.pk).update(**values)
    if sense.thumbnail_id != thumbnail.pk:
        Sense.objects.filter(pk=sense.pk).update(thumbnail=thumbnail)
    return sense


# --- to'plamni yuklash ----------------------------------------------------------------------------------------

def word_hash(word: dict) -> str:
    return hashlib.sha1(json.dumps(word, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:12]


def load_pack(name, raw: bytes, deadline=None, redraw=False) -> bool:
    """To'plamni yuklaydi. False — vaqt tugadi, davomi keyingi chaqiruvda (yuklangan so'zlar saqlanib boradi)."""
    pack, _ = VocabPack.objects.get_or_create(name=name)
    loaded = {} if redraw else dict(pack.words)
    errors = []
    for data in json.loads(raw)["words"]:
        word = str(data.get("word", "?"))
        digest = word_hash(data)
        if loaded.get(word) == digest:
            continue
        if deadline is not None and time.monotonic() > deadline:
            pack.words = loaded
            pack.save()
            return False
        try:
            load_word(data)
        except (ArtError, SVGRejected, KeyError, ValueError, TypeError, IndexError) as exc:
            # masalan, rasmda serverdagi kodda hali yo'q buyum ishlatilgan: kod yangilangach yuklanadi
            errors.append(f"{word}: {exc.__class__.__name__}: {exc}"[:300])
            logger.warning("%s: %s yuklanmadi: %s", name, word, exc)
            continue
        loaded[word] = digest
        VocabPack.objects.filter(pk=pack.pk).update(words=loaded)  # jonli hisoblagich va uzilish uchun
    pack.words, pack.error, pack.sha1 = loaded, "\n".join(errors), hashlib.sha1(raw).hexdigest()
    pack.save()
    if errors:
        cache.set(f"vocab:packs:retry:{name}", 1, timeout=RETRY_SECONDS)
    return True


def sync(budget=45.0, remote=True) -> dict:
    """Yangi yoki o'zgargan to'plamlarni yuklaydi; `budget` soniyadan oshsa to'xtaydi (navbat band bo'lib qolmasin)."""
    if not cache.add(LOCK, 1, timeout=600):
        return {"busy": True}
    try:
        deadline = time.monotonic() + budget
        manifest = local_manifest()
        fresh = remote_manifest() if remote else None
        if fresh:
            cache.set("vocab:packs:manifest", fresh, timeout=7 * 24 * 3600)
        manifest = (cache.get("vocab:packs:manifest") if remote and settings.VOCAB_PACKS_URL else None) or manifest
        state = {p.name: p for p in VocabPack.objects.only("name", "sha1", "error")}
        done, pending = 0, 0
        for name, info in sorted(manifest["packs"].items()):
            known = state.get(name)
            if known and known.sha1 == info["sha1"] and (
                    not known.error or cache.get(f"vocab:packs:retry:{name}")):
                continue
            if time.monotonic() > deadline:
                pending += 1
                continue
            try:
                raw = _read(name, info["sha1"])
                if raw is None:
                    continue
                if load_pack(name, raw, deadline):
                    done += 1
                else:
                    pending += 1
            except (httpx.HTTPError, PackError) as exc:
                logger.warning("So'z to'plami olinmadi: %s", exc)
                pending += 1
        if manifest.get("complete") and not pending:  # hammasi yuklangan: GitHub'ni bezovta qilmaymiz
            cache.set(PAUSE, 1, timeout=IDLE_SECONDS)
        return {"loaded": done, "pending": pending}
    finally:
        cache.delete(LOCK)
