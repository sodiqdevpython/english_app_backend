"""Seed kontentini AI bilan BIR MARTA lokal yaratish va vocab/seed/ ga eksport qilish (prod'da ishlatilmaydi).

    SQLITE_PATH=... python manage.py build_vocab_seed [--only obvious,lazy] [--words 10] [--max-senses 2]

Natija: vocab/seed/entries.json + vocab/seed/images/*.svg. Allaqachon tayyor so'zlar qayta yaratilmaydi.
Keyin `python manage.py seed_vocab` shu fayllarni API chaqiruvisiz bazaga yuklaydi.
"""
import copy
import json
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from decimal import Decimal
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import close_old_connections

from speaking.services import costs
from vocab.services.ai import generate

SEED_DIR = Path(__file__).resolve().parents[2] / "seed"
IMAGES = SEED_DIR / "images"
OUT = SEED_DIR / "entries.json"

COMMON_WORDS = [
    "borrow", "crowded", "delicious", "exhausted", "forgive", "invite", "lazy", "noisy", "promise", "protect",
    "rescue", "share", "surprise", "scared", "careful", "messy", "brave", "hurry", "complain", "celebrate",
    "explore", "ancient", "expensive", "recipe", "luggage", "neighbour", "queue", "receipt", "forecast", "deliver",
    "repair", "spill", "shy", "jealous", "proud", "confused", "achieve", "avoid", "habit", "opportunity",
]


class CostMeter:
    def __init__(self):
        self.lock = threading.Lock()
        self.usd = Decimal("0")
        self.calls = 0
        self._orig = costs.log_llm

    def __enter__(self):
        meter = self

        def patched(*, model, purpose, usage=None, **kw):
            cost = costs.llm_cost(model, getattr(usage, "input_tokens", 0) or 0, getattr(usage, "output_tokens", 0) or 0,
                                  getattr(usage, "cache_read_input_tokens", 0) or 0,
                                  getattr(usage, "cache_creation_input_tokens", 0) or 0)
            with meter.lock:
                meter.usd += cost
                meter.calls += 1
            try:
                meter._orig(model=model, purpose=purpose, usage=usage, **kw)
            finally:
                close_old_connections()

        costs.log_llm = patched
        return self

    def __exit__(self, *exc):
        costs.log_llm = self._orig


class Command(BaseCommand):
    help = "Seed so'zlari uchun kontent va SVG rasmlarni AI bilan bir marta yaratib, vocab/seed/ ga yozadi."

    def add_arguments(self, parser):
        parser.add_argument("--only", default="", help="Vergul bilan ajratilgan so'zlar")
        parser.add_argument("--words", type=int, default=0, help="Faqat birinchi N ta so'z")
        parser.add_argument("--max-senses", type=int, default=2)
        parser.add_argument("--parallel", type=int, default=4, help="Bir vaqtda nechta so'z")
        parser.add_argument("--redo", default="", help="Shu so'zlarni qaytadan yaratish (vergul bilan)")

    def handle(self, *args, **opts):
        IMAGES.mkdir(parents=True, exist_ok=True)
        data = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {"version": 1, "entries": []}
        done = {e["headword"]: e for e in data["entries"]}
        for w in filter(None, opts["redo"].split(",")):
            done.pop(w.strip(), None)
        design = json.loads((SEED_DIR / "design_words.json").read_text(encoding="utf-8"))["entries"]
        todo = [("design", e) for e in design] + [("common", w) for w in COMMON_WORDS]
        only = {w.strip() for w in opts["only"].split(",") if w.strip()}
        if only:
            todo = [t for t in todo if (t[1]["headword"] if t[0] == "design" else t[1]) in only]
        todo = [t for t in todo if (t[1]["headword"] if t[0] == "design" else t[1]) not in done]
        if opts["words"]:
            todo = todo[:opts["words"]]
        self.stdout.write(f"Yaratiladi: {len(todo)} ta so'z")
        order = [e["headword"] for e in design] + COMMON_WORDS
        lock = threading.Lock()

        def work(item):
            kind, spec = item
            try:
                return self.build_design(spec) if kind == "design" else self.build_common(spec, opts["max_senses"])
            finally:
                close_old_connections()

        with CostMeter() as meter, ThreadPoolExecutor(max_workers=opts["parallel"]) as pool:
            futures = {pool.submit(work, t): t for t in todo}
            for fut in as_completed(futures):
                kind, spec = futures[fut]
                name = spec["headword"] if kind == "design" else spec
                try:
                    entry = fut.result()
                except Exception as exc:  # noqa: BLE001 — bitta so'z xatosi qolganini to'xtatmasin
                    self.stderr.write(f"  ✗ {name}: {exc.__class__.__name__}: {exc}")
                    continue
                with lock:
                    done[entry["headword"]] = entry
                    data["entries"] = sorted(done.values(), key=lambda e: order.index(e["headword"])
                                             if e["headword"] in order else 999)
                    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
                n_img = sum(1 for s in entry["senses"] for sc in s.get("scenarios", []) + s.get("context_scenes", [])
                            if sc.get("image"))
                self.stdout.write(f"  ✓ {entry['headword']}: {len(entry['senses'])} ma'no, {n_img} rasm "
                                  f"(jami ${meter.usd:.4f}, {meter.calls} chaqiruv)")
        self.stdout.write(self.style.SUCCESS(f"Tayyor. AI xarajati: ${meter.usd:.4f} ({meter.calls} chaqiruv)."))

    # --- qurish ---------------------------------------------------------------------------------------------

    def build_common(self, word, max_senses):
        data = generate.generate_entry(word, max_senses=max_senses)
        entry = {"headword": data["headword"], "ipa": data["ipa"], "senses": []}
        used = set()
        for s in data["senses"]:
            key = f"{data['headword']}-{s['pos'].replace(' ', '-')}"
            n = 2
            while key in used:
                key, n = f"{data['headword']}-{s['pos'].replace(' ', '-')}-{n}", n + 1
            used.add(key)
            entry["senses"].append({"key": key, **s})
        for sense in entry["senses"]:
            self.fill_sense(sense)
        return entry

    def build_design(self, spec):
        entry = copy.deepcopy(spec)
        for sense in entry["senses"]:
            self.fill_sense(sense)
        return entry

    def fill_sense(self, sense):
        scenarios = {(s["kind"], s.get("interest", "")): s for s in sense.get("scenarios", [])}
        need = [k for k in ("general", "funny") if (k, "") not in scenarios]
        need_scene = not sense.get("context_scenes")
        fixed = sense.pop("funny_fixed", None)
        if not need and not need_scene:
            return
        info = {"word": sense["word_display"], "pos": sense["pos"], "meaning_uz": sense["meaning_uz_short"],
                "definition_en": sense.get("definition_en", ""), "funny_fixed": fixed}
        content = generate.generate_sense_content(info)
        if fixed:
            funny = content["funny"]
            funny.update(example_en=fixed["example_en"], highlight=fixed["highlight"],
                         image_alt_uz=fixed["image_alt_uz"], image_description=fixed["image_description"])
        jobs, slots = [], []
        for kind in need:
            if kind == "funny" and fixed:
                continue
            jobs.append((content[kind]["image_description"], sense["word_display"]))
            slots.append(("scenario", kind))
        if need_scene:
            jobs.append((content["context_scene"]["image_description"], sense["word_display"]))
            slots.append(("scene", None))
        svgs = generate.generate_svgs(jobs, workers=3)
        images = {}
        for (slot, kind), svg in zip(slots, svgs):
            if not svg:
                continue
            name = f"{sense['key']}-{kind or 'scene'}.svg"
            (IMAGES / name).write_text(svg, encoding="utf-8")
            images[(slot, kind)] = name
        out = list(sense.get("scenarios", []))
        for kind in need:
            block = content[kind]
            file = fixed["image"] if kind == "funny" and fixed else images.get(("scenario", kind))
            out.append({"kind": kind, "interest": "",
                        "image": {"file": file, "alt_uz": block["image_alt_uz"],
                                  "prompt": block["image_description"]} if file else None,
                        "example_en": block["example_en"], "highlight": block["highlight"],
                        "translation_uz": block["translation_uz"], "explain_uz": block["explain_uz"],
                        "clue_uz": block["clue_uz"]})
        sense["scenarios"] = sorted(out, key=lambda s: {"general": 0, "personal": 1, "funny": 2}[s["kind"]])
        if need_scene:
            sc = content["context_scene"]
            file = images.get(("scene", None))
            sense["context_scenes"] = [{
                "image": {"file": file, "alt_uz": sc["image_alt_uz"], "prompt": sc["image_description"]}
                if file else None,
                "narration_en": sc["narration_en"], "answer_sentence_en": sc["answer_sentence_en"],
                "highlight": sc["highlight"], "explanation_uz": sc["explanation_uz"], "hint_uz": sc["hint_uz"],
                "image_alt_uz": sc["image_alt_uz"],
            }]
        if not sense.get("thumbnail"):
            funny = next((s for s in sense["scenarios"] if s["kind"] == "funny" and s.get("image")), None)
            if funny:
                sense["thumbnail"] = {"file": funny["image"]["file"], "alt_uz": funny["image"]["alt_uz"]}
        if not any(s.get("image") for s in sense["scenarios"]):
            raise CommandError(f"{sense['key']}: birorta ham rasm yaratilmadi")


