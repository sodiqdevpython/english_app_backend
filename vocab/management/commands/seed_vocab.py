"""Lug'at seed: vocab/seed/entries.json + images/*.svg dan bazaga yuklash (API chaqiruvisiz, takror ishlatsa bo'ladi).

    python manage.py seed_vocab            # yo'qlarini yaratadi, mavjudlariga tegmaydi
    python manage.py seed_vocab --update   # seed matnlarini ham yangilaydi (admin tahrirlarini ustidan yozadi!)
"""
import json
from pathlib import Path

from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from vocab.models import ContextScene, DictionaryEntry, Illustration, Scenario, Sense, Source, VocabSettings
from vocab.services import frequency
from vocab.services.svg import SVGRejected, sanitize_svg

SEED_DIR = Path(__file__).resolve().parents[2] / "seed"
MEDIA_PREFIX = "vocab/img/seed/"


class Command(BaseCommand):
    help = "Lug'at seed kontentini (dizayn so'zlari + ~40 ta A2–B1 so'z, SVG rasmlari bilan) bazaga yuklaydi."

    def add_arguments(self, parser):
        parser.add_argument("--update", action="store_true", help="Mavjud seed yozuvlarining matnini yangilash")

    def handle(self, *args, **opts):
        path = SEED_DIR / "entries.json"
        if not path.exists():
            raise CommandError(f"{path} topilmadi")
        data = json.loads(path.read_text(encoding="utf-8"))
        design = {e["headword"] for e in json.loads((SEED_DIR / "design_words.json")
                                                    .read_text(encoding="utf-8"))["entries"]}
        self.update = opts["update"]
        self.stats = {k: 0 for k in ("entries", "senses", "scenarios", "scenes", "images")}
        self._images = {}
        VocabSettings.load()
        for item in data["entries"]:
            with transaction.atomic():
                self.load_entry(item, Source.CURATED if item["headword"] in design else Source.AI)
        frequency.fill_missing()
        s = self.stats
        self.stdout.write(self.style.SUCCESS(
            f"Seed tayyor: {len(data['entries'])} ta so'z. Yangi: {s['entries']} yozuv, {s['senses']} ma'no, "
            f"{s['scenarios']} ssenariy, {s['scenes']} sahna, {s['images']} rasm."))

    # --- rasmlar -------------------------------------------------------------------------------------------

    def image(self, spec, kind, sense):
        if not spec or not spec.get("file"):
            return None
        name = spec["file"]
        if name in self._images:
            return self._images[name]
        media_name = MEDIA_PREFIX + name
        ill = Illustration.objects.filter(file=media_name).first()
        if ill is None:
            src = SEED_DIR / "images" / name
            if not src.exists():
                raise CommandError(f"Rasm topilmadi: {src}")
            try:
                svg = sanitize_svg(src.read_bytes())
            except SVGRejected as exc:
                raise CommandError(f"{name}: {exc}") from exc
            if not default_storage.exists(media_name):
                default_storage.save(media_name, ContentFile(svg.encode("utf-8")))
            ill = Illustration.objects.create(file=media_name, kind=kind, sense=sense,
                                              alt_uz=(spec.get("alt_uz") or "")[:300], prompt=spec.get("prompt", ""),
                                              source=Source.CURATED if name.startswith(("word_", "story_"))
                                              else Source.AI)
            self.stats["images"] += 1
        elif not default_storage.exists(media_name):  # baza bor, fayl yo'qolgan (yangi server) — qayta yozamiz
            default_storage.save(media_name, ContentFile(sanitize_svg((SEED_DIR / "images" / name).read_bytes())
                                                         .encode("utf-8")))
        self._images[name] = ill
        return ill

    # --- yozuvlar ------------------------------------------------------------------------------------------

    def load_entry(self, item, source):
        entry, created = DictionaryEntry.objects.get_or_create(
            headword=item["headword"],
            defaults={"ipa": item.get("ipa", ""), "source": source, "status": DictionaryEntry.Status.PUBLISHED})
        if created:
            self.stats["entries"] += 1
        elif self.update:
            entry.ipa = item.get("ipa", entry.ipa)
            entry.save(update_fields=["ipa", "updated_at"])
        for order, s in enumerate(item["senses"]):
            self.load_sense(entry, order, s)

    def load_sense(self, entry, order, s):
        fields = {
            "entry": entry, "order": order, "pos": s["pos"], "word_display": s["word_display"][:64],
            "level": s.get("level", "")[:4], "meaning_uz_short": s["meaning_uz_short"][:120],
            "meaning_uz_full": s.get("meaning_uz_full", "")[:255], "definition_en": s.get("definition_en", "")[:255],
            "examples": s.get("examples", []), "synonyms": s.get("synonyms", []),
        }
        sense = Sense.objects.filter(seed_key=s["key"]).first()
        if sense is None:
            # Seed kaliti yo'q, lekin xuddi shu ma'no oldin (masalan AI orqali) yaratilgan bo'lishi mumkin
            sense = Sense.objects.filter(entry=entry, pos=s["pos"], meaning_uz_short=s["meaning_uz_short"],
                                         seed_key__isnull=True).first()
            if sense is not None:
                sense.seed_key = s["key"]
                sense.save(update_fields=["seed_key"])
        if sense is None:
            sense = Sense.objects.create(seed_key=s["key"], **fields)
            self.stats["senses"] += 1
        elif self.update:
            for k, v in fields.items():
                setattr(sense, k, v)
            sense.save()

        for sc in s.get("scenarios", []):
            ill = self.image(sc.get("image"), Illustration.Kind.SCENARIO, sense)
            values = {"illustration": ill, "example_en": sc["example_en"][:255], "highlight": sc["highlight"][:64],
                      "translation_uz": sc["translation_uz"][:300], "explain_uz": sc.get("explain_uz", "")[:300],
                      "clue_uz": sc.get("clue_uz", "")[:300],
                      "source": Source.CURATED if entry.source == Source.CURATED else Source.AI}
            obj, created = Scenario.objects.get_or_create(sense=sense, kind=sc["kind"], interest=sc.get("interest", ""),
                                                          defaults=values)
            if created:
                self.stats["scenarios"] += 1
            elif self.update:
                Scenario.objects.filter(pk=obj.pk).update(**values)

        for cs in s.get("context_scenes", []):
            ill = self.image(cs.get("image"), Illustration.Kind.SCENE, sense)
            values = {"illustration": ill, "answer_sentence_en": cs["answer_sentence_en"][:255],
                      "highlight": cs.get("highlight", "")[:64], "explanation_uz": cs.get("explanation_uz", "")[:400],
                      "hint_uz": cs.get("hint_uz", "")[:300], "image_alt_uz": cs.get("image_alt_uz", "")[:300],
                      "source": Source.CURATED if entry.source == Source.CURATED else Source.AI}
            obj = ContextScene.objects.filter(sense=sense, narration_en=cs["narration_en"][:400]).first()
            if obj is None:
                ContextScene.objects.create(sense=sense, narration_en=cs["narration_en"][:400], **values)
                self.stats["scenes"] += 1
            elif self.update:
                ContextScene.objects.filter(pk=obj.pk).update(**values)

        for extra in s.get("extra_images", []):
            self.image(extra, extra.get("kind", Illustration.Kind.STORY), sense)

        thumb = self.image(s.get("thumbnail"), Illustration.Kind.THUMBNAIL, sense)
        if thumb is not None and (sense.thumbnail_id is None or self.update):
            Sense.objects.filter(pk=sense.pk).update(thumbnail=thumb)
