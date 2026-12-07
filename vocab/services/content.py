"""AI natijalarini bazaga yozish: yozuvlar, ma'nolar, ssenariylar, sahnalar va rasmlar."""
import hashlib
import logging
import re

from django.core.cache import cache
from django.core.files.base import ContentFile
from django.db import IntegrityError, transaction

from vocab.models import ContextScene, DictionaryEntry, Illustration, Scenario, Sense, Source, VocabSettings

from .ai import generate
from .ai.client import AIError

logger = logging.getLogger(__name__)


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")[:40] or "img"


def save_illustration(svg_text: str, *, kind: str, sense=None, alt_uz="", prompt="", source=Source.AI,
                      name_hint="") -> Illustration:
    """Tozalangan SVG'ni media/vocab/img/ ostiga yozadi. Bir xil fayl qayta yozilmaydi."""
    digest = hashlib.sha1(svg_text.encode()).hexdigest()[:10]
    filename = f"{_slug(name_hint or (sense.word_display if sense else kind))}-{kind}-{digest}.svg"
    existing = Illustration.objects.filter(file=f"vocab/img/{filename}").first()
    if existing:
        return existing
    ill = Illustration(kind=kind, sense=sense, alt_uz=(alt_uz or "")[:300], prompt=prompt or "", source=source)
    ill.file.save(filename, ContentFile(svg_text.encode("utf-8")), save=False)
    ill.save()
    return ill


def sense_info(sense: Sense, avoid=None) -> dict:
    return {"word": sense.word_display, "pos": sense.pos, "meaning_uz": sense.meaning_uz_short,
            "definition_en": sense.definition_en, "avoid": avoid or []}


@transaction.atomic
def create_entry(data: dict, *, source=Source.AI, status=None, user=None) -> DictionaryEntry:
    """generate_entry() natijasidan yozuv va ma'nolar yaratadi (shu so'z bo'lsa, mavjudini qaytaradi)."""
    status = status or (DictionaryEntry.Status.PUBLISHED if VocabSettings.load().auto_publish_ai
                        else DictionaryEntry.Status.DRAFT)
    entry, created = DictionaryEntry.objects.get_or_create(
        headword=data["headword"], defaults={"ipa": data.get("ipa", ""), "source": source, "status": status,
                                             "created_by": user})
    if not created and entry.senses.exists():
        return entry
    for order, s in enumerate(data["senses"]):
        Sense.objects.create(entry=entry, order=order, pos=s["pos"], word_display=s["word_display"][:64],
                             level=s.get("level", "")[:4], meaning_uz_short=s["meaning_uz_short"][:120],
                             meaning_uz_full=s.get("meaning_uz_full", "")[:255],
                             definition_en=s.get("definition_en", "")[:255], examples=s.get("examples", []),
                             synonyms=s.get("synonyms", []))
    return entry


def _scenario_defaults(d: dict, illustration=None, source=Source.AI) -> dict:
    return {"illustration": illustration, "example_en": d["example_en"][:255], "highlight": d["highlight"][:64],
            "translation_uz": d["translation_uz"][:300], "explain_uz": d.get("explain_uz", "")[:300],
            "clue_uz": d.get("clue_uz", "")[:300], "source": source}


def sense_needs_content(sense: Sense) -> bool:
    kinds = set(sense.scenarios.exclude(illustration=None).values_list("kind", flat=True))
    return not {"general", "funny"} <= kinds or not sense.context_scenes.exclude(illustration=None).exists()


def prepare_sense_content(sense: Sense, user=None) -> list:
    """Yetishmayotgan general/funny ssenariy va yangi vaziyat sahnasi matnlarini yaratadi (rasmsiz).

    Qaytaradi: [(type, kind, block)] — type "scenario" | "scene"; block ichida image_description bor."""
    existing = {s.kind: s for s in sense.scenarios.filter(kind__in=["general", "funny"])}
    has_scene = sense.context_scenes.exists()
    if {"general", "funny"} <= set(existing) and has_scene:
        return []
    avoid = [s.example_en for s in existing.values()]
    data = generate.generate_sense_content(sense_info(sense, avoid), user=user)
    plan = [("scenario", kind, data[kind]) for kind in ("funny", "general") if kind not in existing]
    if not has_scene:
        plan.append(("scene", None, data["context_scene"]))
    return plan


def apply_sense_content(sense: Sense, plan: list, svgs: list):
    for (kind_type, kind, block), svg in zip(plan, svgs):
        ill = None
        if svg:
            ill = save_illustration(svg, kind=Illustration.Kind.SCENARIO if kind_type == "scenario"
                                    else Illustration.Kind.SCENE, sense=sense,
                                    alt_uz=block.get("image_alt_uz", ""), prompt=block["image_description"])
        if kind_type == "scenario":
            Scenario.objects.update_or_create(sense=sense, kind=kind, interest="",
                                              defaults=_scenario_defaults(block, ill))
        else:
            ContextScene.objects.create(
                sense=sense, illustration=ill, narration_en=block["narration_en"][:400],
                answer_sentence_en=block["answer_sentence_en"][:255], highlight=block["highlight"][:64],
                explanation_uz=block["explanation_uz"][:400], hint_uz=block["hint_uz"][:300],
                image_alt_uz=block.get("image_alt_uz", "")[:300], source=Source.AI)
    if sense.thumbnail_id is None:
        funny = sense.scenarios.filter(kind="funny").exclude(illustration=None).first()
        if funny:
            Sense.objects.filter(pk=sense.pk).update(thumbnail=funny.illustration)
            sense.thumbnail = funny.illustration


def image_jobs(sense: Sense, plan: list) -> list:
    return [(block["image_description"], sense.word_display) for _t, _k, block in plan]


def ensure_sense_content(sense: Sense, user=None) -> bool:
    """Ma'no uchun barcha mashq kontentini (matn + rasmlar) yetkazib beradi. Lock bilan, takror chaqirsa bo'ladi."""
    lock = f"vocab:sense-content:{sense.pk}"
    if not cache.add(lock, 1, timeout=600):
        return False
    try:
        plan = prepare_sense_content(sense, user)
        if plan:
            apply_sense_content(sense, plan, generate.generate_svgs(image_jobs(sense, plan), user=user))
        _fill_missing_images(sense, user)
        return True
    finally:
        cache.delete(lock)


def _fill_missing_images(sense: Sense, user=None):
    """Matni bor, lekin rasmi chiqmay qolgan ssenariy/sahnalar uchun rasmni qayta yaratadi."""
    todo = [(s, s.example_en) for s in sense.scenarios.filter(illustration=None)]
    todo += [(c, c.narration_en) for c in sense.context_scenes.filter(illustration=None)]
    if not todo:
        return
    jobs = [(f"A scene that shows: {text}", sense.word_display) for _obj, text in todo]
    for (obj, text), svg in zip(todo, generate.generate_svgs(jobs, user=user)):
        if svg:
            kind = Illustration.Kind.SCENE if isinstance(obj, ContextScene) else Illustration.Kind.SCENARIO
            obj.illustration = save_illustration(svg, kind=kind, sense=sense, prompt=text,
                                                 alt_uz=getattr(obj, "image_alt_uz", ""))
            obj.save(update_fields=["illustration"])


def ensure_personal_scenario(sense: Sense, interest: str, user=None):
    if Scenario.objects.filter(sense=sense, kind="personal", interest=interest).exists():
        return None
    lock = f"vocab:personal:{sense.pk}:{interest}"
    if not cache.add(lock, 1, timeout=600):
        return None
    try:
        data = generate.generate_personal_scenario(sense_info(sense), interest, user=user)
        svg = generate.generate_svgs([(data["image_description"], sense.word_display)], user=user)[0]
        ill = None
        if svg:
            ill = save_illustration(svg, kind=Illustration.Kind.SCENARIO, sense=sense,
                                    alt_uz=data.get("image_alt_uz", ""), prompt=data["image_description"],
                                    name_hint=f"{sense.word_display}-{interest}")
        try:
            scenario, _ = Scenario.objects.get_or_create(sense=sense, kind="personal", interest=interest,
                                                         defaults=_scenario_defaults(data, ill))
        except IntegrityError:
            scenario = Scenario.objects.get(sense=sense, kind="personal", interest=interest)
        return scenario
    except AIError as exc:
        logger.warning("Shaxsiy ssenariy yaratilmadi (%s, %s): %s", sense.pk, interest, exc)
        return None
    finally:
        cache.delete(lock)
