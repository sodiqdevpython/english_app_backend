"""So'z to'plamlari bilan ishlash (faqat ishlab chiqishda; serverda kerak emas):

    python vocab/seed/packs_tool.py check vocab/seed/packs/0001.json [so'z ...]      # xatolar va ogohlantirishlar
    python vocab/seed/packs_tool.py sheet vocab/seed/packs/0001.json OUT [so'z ...]  # rasmlar jadvali: OUT-1.png, OUT-2.png …
                                                    # faqat bitta rasm: 'site#2.funny' yoki 'site#2'
    python vocab/seed/packs_tool.py catalog                                          # vocab/art/CATALOG.md ni yangilash
    python vocab/seed/packs_tool.py manifest [--complete]                            # packs/manifest.json ni yangilash

`sheet` uchun cairosvg va pillow kerak.
"""
import hashlib
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from vocab.art.core import load_library  # noqa: E402
from vocab.services.pack_format import check_word, normalize_word  # noqa: E402

PACKS = ROOT / "vocab/seed/packs"


def lint(w):
    """Agentlar ko'p adashadigan joylar — xato emas, qarab chiqish uchun eslatma."""
    n_words = lambda s: len(re.findall(r"[\w’‘'-]+", s or ""))  # noqa: E731
    word = w.get("word", "").lower()
    for i, s in enumerate(w.get("senses", []), 1):
        name = f"{word}#{i}"
        uz = [re.sub(r"moq$", "", x.strip().lower()) for x in re.split(r"[,;()]", s.get("short", ""))]
        uz = [x for x in uz if len(x) > 3]
        parts = [(k, s.get(k) or {}, (s.get(k) or {}).get("en", ""), 20) for k in ("general", "funny")]
        parts.append(("scene", s.get("scene") or {}, (s.get("scene") or {}).get("answer", ""), 26))
        for k, b, en, limit in parts:
            hl = b.get("hl") or word
            if len(re.findall(rf"(?<!\w){re.escape(hl)}(?!\w)", en, re.I)) > 1:
                yield f"{name} {k}: «{hl}» gapda ikki marta: {en}"
            tip = (b.get("clue") or "") + (b.get("hint") or "")
            for x in uz:
                if re.search(rf"\b{re.escape(x)}", re.sub("^(Yordam: bu so‘zni avval|Rasmga yana qarang:)", "", tip).lower()):
                    yield f"{name} {k}: ko'rsatmada tarjima bor («{x}»): {tip}"
            if n_words(b.get("explain")) - 2 > limit + 3:
                yield f"{name} {k}: explain uzun ({n_words(b['explain']) - 2} so'z)"
        if n_words((s.get("scene") or {}).get("story")) > 27:
            yield f"{name} scene: story uzun"


def words_of(path, only):
    only = {o.split("#")[0].split(".")[0] for o in only}
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return [normalize_word(w) for w in data["words"] if not only or w.get("word") in only]


def check(path, only=()):
    total = 0
    words = words_of(path, only)
    for w in words:
        errors, warnings = check_word(w)
        total += len(errors)
        for e in errors:
            print("XATO ", e)
        for e in warnings:
            print("diqqat", e)
        for e in lint(w):
            print("diqqat", e)
    senses = sum(len(w.get("senses", [])) for w in words)
    print(f"{len(words)} so'z, {senses} ma'no, {total} xato")
    return total


def sheet(path, out, only=(), cols=3, width=480, per=15):
    import cairosvg
    from PIL import Image, ImageDraw

    pick = {o for o in only if "#" in o}  # "site#2.funny" yoki "site#2" — faqat shu rasm(lar)
    svgs = []
    for w in words_of(path, only):
        texts = []
        for s in w["senses"]:
            texts += [s["general"].get("en", ""), s["funny"].get("en", ""), s["scene"].get("answer", "")]
        pics = []
        check_word(w, pics)
        svgs += [(name, svg, text) for (name, svg), text in zip(pics, texts if len(pics) == len(texts) else [""] * len(pics))]
    if pick:
        whole = {o for o in only if "#" not in o}
        svgs = [x for x in svgs if x[0].split("#")[0] in whole or x[0].replace(" ", ".") in pick or x[0].split(" ")[0] in pick]
    h = width * 3 // 4
    for page in range(0, len(svgs), per):
        part = svgs[page:page + per]
        rows = -(-len(part) // cols)
        img = Image.new("RGB", (cols * width, rows * (h + 30)), "white")
        draw = ImageDraw.Draw(img)
        for i, (name, svg, text) in enumerate(part):
            x, y = i % cols * width, i // cols * (h + 30)
            png = cairosvg.svg2png(svg.encode(), output_width=width - 6, output_height=h - 4)
            img.paste(Image.open(io.BytesIO(png)).convert("RGB"), (x, y + 28))
            draw.text((x + 4, y + 2), name, fill="#6542F5")
            draw.text((x + 4, y + 14), text.replace("’", "'").replace("‘", "'")[:78], fill="black")
        name = f"{out}-{page // per + 1}.png"
        img.save(name)
        print(name)


def catalog():
    import importlib
    import pkgutil

    import vocab.art.places as places_pkg
    import vocab.art.props as props_pkg

    props, places = load_library()
    lines = ["# Buyumlar va joylar ro'yxati", "", "`packs_tool.py catalog` yaratadi, qo'lda tahrirlamang.", "",
             "## PLACES: `bg <name>`", ""]
    owner = {}
    for pkg, pool in ((places_pkg, places), (props_pkg, props)):
        for m in pkgutil.iter_modules(pkg.__path__):
            src = Path(importlib.import_module(f"{pkg.__name__}.{m.name}").__file__).read_text(encoding="utf-8")
            for name in pool:
                if f'"{name}"' in src and name not in owner:
                    owner[name] = (pkg.__name__.rsplit(".", 1)[1], m.name)
    for m in dict.fromkeys(o[1] for o in owner.values() if o[0] == "places"):
        lines += [f"### {m}"] + [f"- {k}: {v.desc}" for k, v in places.items() if owner.get(k) == ("places", m)] + [""]
    lines += ["## PROPS: name widthxheight (shu o'lcham s=1 da)", ""]
    for m in dict.fromkeys(o[1] for o in owner.values() if o[0] == "props"):
        lines += [f"### {m}", ", ".join(f"{k} {v.w:g}x{v.h:g}" + (f" ({v.desc})" if v.desc else "") for k, v in props.items() if owner.get(k) == ("props", m)), ""]
    (ROOT / "vocab/art/CATALOG.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"{len(places)} joy, {len(props)} buyum")


def manifest(complete=False):
    packs, n = {}, 0
    for p in sorted(PACKS.glob("[0-9]*.json")):
        raw = p.read_bytes()
        words = len(json.loads(raw)["words"])
        n += words
        packs[p.name] = {"sha1": hashlib.sha1(raw).hexdigest(), "words": words}
    data = {"version": 1, "words": n, "complete": complete, "packs": packs}
    (PACKS / "manifest.json").write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
    print(f"{len(packs)} to'plam, {n} so'z")


if __name__ == "__main__":
    cmd, *args = sys.argv[1:] or ["help"]
    if cmd == "check":
        sys.exit(1 if check(args[0], args[1:]) else 0)
    elif cmd == "sheet":
        sheet(args[0], args[1], args[2:])
    elif cmd == "catalog":
        catalog()
    elif cmd == "manifest":
        manifest("--complete" in args)
    else:
        print(__doc__)
