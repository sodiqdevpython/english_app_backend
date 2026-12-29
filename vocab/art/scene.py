"""Sahna tavsifini (qatorlar ro'yxati) o'qib, 800x600 SVG yig'adi. Til qoidalari: GUIDE.md"""
import hashlib
import math
import random
import re

from . import beasts
from .core import INK, ArtError, color, load_library, n, shade
from .people import ARMS, COMBO, HAIR, HAIRS, HATS, LEGS, MOODS, OUTFITS, ROLES, TRAITS, Figure

W, H = 800, 600
LOOKS = {"left", "right", "up", "down", "upleft", "upright", "downleft", "downright"}
FLAGS = {"flip", "back", "ns", "noglasses", "noitem"}
# Qo'l pozasi buyum bilan berilganda standart joylashuv
BOTH_ARMS = {"hold", "carry", "lift", "read", "both", "offer"}
SCALE_KIND = {"teen": .9}
BIPED_ONLY = {k for k in beasts.ANIMALS if k not in beasts.QUADS}
PANELS = {"left": (0, 0, 396, 600), "right": (404, 0, 396, 600), "top": (0, 0, 800, 296), "bottom": (0, 304, 800, 296),
          "tl": (0, 0, 396, 296), "tr": (404, 0, 396, 296), "bl": (0, 304, 396, 296), "br": (404, 304, 396, 296),
          "l3": (0, 0, 261, 600), "m3": (269, 0, 262, 600), "r3": (539, 0, 261, 600)}


def _num(tok):
    try:
        return float(tok)
    except ValueError:
        return None


def _parse(line):
    toks = line.split()
    name, rest = toks[0].lower(), toks[1:]
    nums, opts, words = [], {}, []
    for t in rest:
        v = _num(t)
        if v is not None:
            nums.append(v)
        elif "=" in t:
            k, _, val = t.partition("=")
            opts[k] = val
        else:
            words.append(t.lower())
    return name, nums, opts, words


class Scene:
    def __init__(self, items, seed=""):
        self.items, self.seed = items, seed
        self.props, self.places = load_library()
        self.uid = 0
        self.defs = []
        self.warnings = []  # chizildi, lekin rasmda xunuk chiqishi mumkin (tekshiruvchi ko'rsatadi)

    def _bounds(self, what, x0, y0, x1, y1, cut=.3):
        """Narsa rasm chetidan ko'p chiqib ketsa ogohlantiradi (cut — chiqib ketishi mumkin bo'lgan ulush)."""
        w, h = max(1, x1 - x0), max(1, y1 - y0)
        out = [side for side, v in (("chapdan", -x0 / w), ("o'ngdan", (x1 - W) / w), ("tepadan", -y0 / h), ("pastdan", (y1 - H) / h)) if v > cut]
        if out:
            self.warnings.append(f"{what}: rasmdan {', '.join(out)} chiqib ketgan")

    # --- buyum -------------------------------------------------------------------------------------------------
    def prop_svg(self, name, opts):
        p = self.props.get(name)
        if p is None:
            raise ArtError(f"noma'lum nom: {name!r}{self._hint(name)}")
        return p, p.render(**{k: v for k, v in opts.items() if re.fullmatch(r"c\d?", k)})

    def _hint(self, name):
        import difflib

        pool = list(self.props) + list(self.places) + list(ROLES) + list(beasts.ANIMALS) + ["mr-" + a for a in beasts.ANIMALS] + list(FX)
        close = difflib.get_close_matches(name, pool, 5, .6) + [x for x in pool if name in x.split("-")][:5]
        return f" (o'xshashlari: {', '.join(dict.fromkeys(close))})" if close else ""

    def held(self, value, scale=1.0, rot=0.0):
        """`umbrella`, `cup:red`, `book*1.4` ko'rinishidagi ushlangan buyum: ushlash nuqtasi (0,0) da."""
        m = re.fullmatch(r"([a-z0-9\-]+)(?::([#\w]+))?(?:\*([\d.]+))?(?:@(-?[\d.]+))?", value)
        if not m:
            raise ArtError(f"hold/item yozuvi noto'g'ri: {value}")
        name, col, k, r = m.groups()
        if name in beasts.ANIMALS:
            svg, _h, _m, _l = beasts.quad(name, "happy", (0, 0), "sit") if name in beasts.QUADS else (self._biped_mini(name), 0, 0, 0)
            grip, s = (0, -40), .8
        else:
            p, svg = self.prop_svg(name, {"c": col} if col else {})
            grip, s = p.hold, 1.0
        s *= float(k or 1) * scale
        rot = float(r or 0) + rot
        t = (f"rotate({n(rot)}) " if rot else "") + (f"scale({round(s, 2)}) " if s != 1 else "") + f"translate({n(-grip[0])} {n(-grip[1])})"
        return f'<g transform="{t}">{svg}</g>'

    def _biped_mini(self, name):
        spec = self._person_spec("mr-" + name, {}, ["happy"])
        return Figure(spec, random.Random(1)).svg

    # --- odam --------------------------------------------------------------------------------------------------
    def _person_spec(self, name, opts, words):
        spec = {"legs": "stand", "arms": None, "mood": None, "traits": set(), "flags": set()}
        beast = None
        if name.startswith("mr-"):
            beast = name[3:]
            if beast not in beasts.ANIMALS:
                raise ArtError(f"noma'lum hayvon: {name}. Bor: {', '.join('mr-' + a for a in beasts.ANIMALS)}")
            base = ["man"]
            spec["beast"] = beasts.beast_info(beast, color(opts["c"]) if opts.get("c") else None)
        else:
            base = ROLES[name] or [name]
        kind = "man"
        tokens = []
        for t in list(base) + list(words):
            if t in ("man", "woman", "boy", "girl", "grandpa", "grandma", "baby"):
                kind = t
            elif t in ("person", "teen"):
                kind = random.Random(self.seed + name + str(opts)).choice(["man", "woman"] if t == "person" else ["boy", "girl"])
                spec["scale"] = SCALE_KIND.get(t, 1)
                if t == "teen":
                    kind = {"boy": "man", "girl": "woman"}[kind]
            elif "=" in t:
                k, _, v = t.partition("=")
                opts.setdefault(k, v)
            else:
                tokens.append(t)
        if spec.get("beast"):
            kind = "man"
        spec["kind"] = kind
        for t in tokens:
            if t in COMBO:
                spec["legs"], spec["arms"] = COMBO[t][0], COMBO[t][1] or spec["arms"]
            elif t in LEGS:
                spec["legs"] = t
            elif t in ARMS:
                spec["arms"] = t
            elif t in MOODS:
                spec["mood"] = t
            elif t in HAIRS:
                spec["hair"] = t
            elif t in OUTFITS:
                spec["outfit"] = t
            elif t in TRAITS:
                spec["traits"].add(t)
            elif t in FLAGS:
                spec["flags"].add(t)
            elif t in HATS:
                spec["hat"] = t
            elif t in LOOKS:
                spec["look"] = t
            else:
                raise ArtError(f"{name}: tushunarsiz so'z {t!r}. Poza: {' '.join(sorted(set(LEGS) | set(COMBO)))}; qo'l: {' '.join(sorted(ARMS))}; "
                               f"kayfiyat: {' '.join(MOODS)}; kiyim: {' '.join(sorted(OUTFITS))}; belgi: {' '.join(sorted(TRAITS))}")
        for k in ("top", "bottom", "hat", "look", "skin", "hc", "shoes", "rh", "lh", "seat", "lean", "tilt", "up", "tie"):
            if opts.get(k):
                spec[k] = opts[k]
        for k in ("bag", "cape"):
            if opts.get(k):
                spec[k] = opts[k]
                spec["traits"].add(k)
        if opts.get("hair"):
            h, _, hc = opts["hair"].partition(":")
            if h in HAIRS:
                spec["hair"] = h
                if hc:
                    spec["hc"] = hc
            elif h in HAIR or h.startswith("#"):
                spec["hc"] = h
            else:
                raise ArtError(f"noma'lum soch: {h}. Bor: {' '.join(HAIRS)}")
        known = {"top", "bottom", "hat", "look", "skin", "hc", "shoes", "rh", "lh", "seat", "lean", "tilt", "up", "tie", "bag", "cape", "hair",
                 "hold", "hold2", "s", "r", "o", "n", "dx", "dy", "c", "hs", "hr", "key"}
        bad = set(opts) - known
        if bad:
            raise ArtError(f"{name}: noma'lum parametr {', '.join(sorted(bad))}")
        if spec["mood"] is None:
            spec["mood"] = LEGS[spec["legs"]].get("mood") or "happy"
        if opts.get("hold") and spec["arms"] is None:
            spec["arms"] = "side"
        if spec["arms"] is None:
            spec["arms"] = LEGS[spec["legs"]]["arms"]
        return spec

    def person(self, name, nums, opts, words, index):
        x, y = (nums + [400, 530])[:2] if len(nums) >= 2 else (nums[0] if nums else 400, 530)
        spec = self._person_spec(name, opts, words)
        rng = random.Random(hashlib.md5(f"{self.seed}|{name}|{opts.get('key') or index}".encode()).hexdigest())
        held = {}
        hs, hr = float(opts.get("hs", 1)), float(opts.get("hr", 0))
        flip = "flip" in spec["flags"]
        turn = LEGS[spec["legs"]].get("turn") or 0
        if opts.get("hold"):
            key = "both" if spec["arms"] in BOTH_ARMS or "+both" in opts["hold"] else "r"
            held[key] = self.held(opts["hold"], hs, hr - turn)
        elif spec["arms"] == "read":
            held["both"] = self.held("book-open", hs, hr) if "book-open" in self.props and "noitem" not in spec["flags"] else ""
        if opts.get("hold2"):
            held["l"] = self.held(opts["hold2"], hs, -turn)
        fig = Figure(spec, rng, held)
        s = float(opts.get("s", 1)) * spec.get("scale", 1)
        tall, half = (fig.height * s, 60 * s) if not turn else (110 * s, fig.height * s * .5)
        self._bounds(name, x - half, y - fig.lift * s - tall, x + half, y, .16)
        shadow = ""
        if "ns" not in spec["flags"]:
            w = 58 if not turn else fig.height * .5
            if LEGS[spec["legs"]].get("sit") == "floor":
                w = 80
            k = max(.45, 1 - fig.lift / 220)
            shadow = f'<ellipse cx="{n(x + (20 * s if LEGS[spec["legs"]].get("sit") in ("side", "floor") else 0) * (-1 if flip else 1))}" cy="{n(y)}" rx="{n(w * s * k)}" ry="{n(9 * s)}" fill="{INK}" opacity=".13"/>'
        return shadow + self._wrap(fig.svg, x, y, s, flip, float(opts.get("r", 0)), opts.get("o"))

    def quad(self, name, nums, opts, words, index):
        x, y = (nums + [400, 530])[:2] if len(nums) >= 2 else (nums[0] if nums else 400, 530)
        pose, mood, look, flags, hat = "stand", "happy", (0, 0), set(), ""
        table = {"left": (-9, 0), "right": (9, 0), "up": (0, -8), "down": (0, 7), "upleft": (-8, -7), "upright": (8, -7), "downleft": (-8, 6), "downright": (8, 6)}
        for t in words:
            if t in ("stand", "walk", "run", "sit", "sleep", "lie", "jump", "eat"):
                pose = t
            elif t in MOODS:
                mood = t
            elif t in LOOKS:
                look = table[t]
            elif t in FLAGS:
                flags.add(t)
            elif t in HATS:
                opts.setdefault("hat", t)
            else:
                raise ArtError(f"{name}: tushunarsiz so'z {t!r}. To'rt oyoqli holatlar: stand walk run sit sleep lie jump eat; qo'l kerak bo'lsa mr-{name} ishlating")
        if opts.get("look"):
            look = table.get(opts["look"], look)
        if opts.get("hat"):
            from .people import _hat

            kind, _, hc = opts["hat"].partition(":")
            if kind not in HATS:
                raise ArtError(f"noma'lum bosh kiyim: {kind}")
            hat = _hat(kind, color(hc or HATS[kind]))
        flip = "flip" in flags
        lk = (-look[0], look[1]) if flip else look
        svg, _hh, mouth, L = beasts.quad(name, mood, lk, pose, color(opts["c"]) if opts.get("c") else None, hat)
        if opts.get("hold"):
            svg += f'<g transform="translate({n(mouth[0])} {n(mouth[1])})">{self.held(opts["hold"], float(opts.get("hs", 1)), float(opts.get("hr", 0)))}</g>'
        s = float(opts.get("s", 1))
        self._bounds(name, x - L * 1.2 * s, y - _hh * s, x + L * 1.3 * s, y, .2)
        shadow = "" if "ns" in flags else f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(L * 1.15 * s)}" ry="{n(max(7, L * .1) * s)}" fill="{INK}" opacity=".13"/>'
        return shadow + self._wrap(svg, x, y, s, flip, float(opts.get("r", 0)), opts.get("o"))

    @staticmethod
    def _wrap(svg, x, y, s=1.0, flip=False, r=0.0, o=None, sy=None):
        t = f"translate({n(x)} {n(y)})"
        if r:
            t += f" rotate({n(r)})"
        if flip or s != 1 or sy:
            a, b = round(-s if flip else s, 3), round(sy or s, 3)
            t += f" scale({a} {b})" if a != b else f" scale({a})"
        op = f' opacity="{o}"' if o else ""
        return f'<g transform="{t}"{op}>{svg}</g>'

    def prop(self, name, nums, opts, words):
        if len(nums) < 2:
            raise ArtError(f"{name}: x y kerak")
        p, svg = self.prop_svg(name, opts)
        bad = set(words) - {"flip", "ns", "sh"}
        if bad:
            raise ArtError(f"{name}: tushunarsiz so'z {', '.join(bad)} (buyumga faqat flip, ns, sh; parametrlar s= r= o= n= dx= dy= c= c2=)")
        bad = {k for k in opts if not re.fullmatch(r"c\d?|s|sx|sy|r|o|n|dx|dy|w|h", k)}
        if bad:
            raise ArtError(f"{name}: noma'lum parametr {', '.join(bad)}")
        s = float(opts.get("s", 1))
        if opts.get("w"):
            s = float(opts["w"]) / p.w
        elif opts.get("h"):
            s = float(opts["h"]) / p.h
        sx, sy = float(opts.get("sx", s)), float(opts.get("sy", s))
        count, dx, dy = int(float(opts.get("n", 1))), float(opts.get("dx", p.w * s * 1.1)), float(opts.get("dy", 0))
        out = []
        if not opts.get("r"):
            self._bounds(name, nums[0] - p.w * sx / 2, nums[1] - p.h * sy, nums[0] + p.w * sx / 2 + dx * (count - 1), nums[1], .45)
        for i in range(min(count, 40)):
            x, y = nums[0] + i * dx, nums[1] + i * dy
            if ("sh" in words or (p.shadow and "ns" not in words)) and not opts.get("r"):
                out.append(f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(p.w * sx * .52)}" ry="{n(min(14, max(5, p.w * sx * .05)))}" fill="{INK}" opacity=".12"/>')
            out.append(self._wrap(svg, x, y, sx, "flip" in words, float(opts.get("r", 0)), opts.get("o"), sy if sy != sx else None))
        return "".join(out)

    # --- fon ---------------------------------------------------------------------------------------------------
    def background(self, name, opts):
        if re.fullmatch(r"#[0-9a-fA-F]{6}", name):
            return f'<rect width="{W}" height="{H}" fill="{name}"/>'
        p = self.places.get(name)
        if p is None:
            raise ArtError(f"noma'lum joy: {name!r}. Bor: {', '.join(sorted(self.places))}")
        svg = p.render(**{k: v for k, v in opts.items() if re.fullmatch(r"c\d?", k)})
        self.uid += 1
        ids = re.findall(r'id="(bg\w*)"', svg)
        for i in sorted(ids, key=len, reverse=True):
            svg = re.sub(rf'(id="|url\(#){i}(?=["\)])', rf"\g<1>{i}{self.uid}", svg)
        return svg

    # --- yig'ish -----------------------------------------------------------------------------------------------
    def line(self, item, index):
        if isinstance(item, dict):
            return self.panel(item, index)
        text = item.strip()
        if not text:
            return ""
        if text.startswith("<"):
            return text
        name, nums, opts, words = _parse(text)
        if name == "bg":
            if not words and not opts:
                raise ArtError("bg: joy nomi kerak")
            return self.background(words[0] if words else next(iter(opts)), opts)
        if name in FX:
            return FX[name](self, nums, opts, words)
        if name in ROLES or name.startswith("mr-"):
            return self.person(name, nums, opts, words, index)
        if name in beasts.QUADS and name not in ("monkey",):
            return self.quad(name, nums, opts, words, index)
        if name in BIPED_ONLY and name not in self.props:
            return self.person("mr-" + name, nums, opts, words, index)
        return self.prop(name, nums, opts, words)

    def panel(self, item, index):
        key = item.get("panel")
        if key not in PANELS:
            raise ArtError(f"panel: {', '.join(PANELS)}")
        x, y, w, h = PANELS[key]
        self.uid += 1
        cid = f"pn{self.uid}"
        inner = "".join(self.line(it, f"{index}.{i}") for i, it in enumerate(item["items"]))
        # panel ichi doim 800x600; bo'yi bo'yicha sig'diriladi va markazidan qirqiladi
        k = max(w / W, h / H)
        tx, ty = x + (w - W * k) / 2, y + (h - H * k) / 2
        clip = f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18"/></clipPath>'
        self.defs.append(clip)
        return f'<g clip-path="url(#{cid})"><g transform="translate({n(tx)} {n(ty)}) scale({round(k, 3)})">{inner}</g></g>'

    def render(self):
        if not isinstance(self.items, list) or not self.items:
            raise ArtError("sahna bo'sh")
        body = []
        for i, item in enumerate(self.items):
            try:
                body.append(self.line(item, i))
            except ArtError as exc:
                raise ArtError(f"{i + 1}-qator ({str(item)[:60]}): {exc}") from None
            except (ValueError, KeyError, IndexError, TypeError) as exc:
                raise ArtError(f"{i + 1}-qator ({str(item)[:60]}): {exc.__class__.__name__}: {exc}") from exc
        first = self.items[0]
        if not (isinstance(first, dict) or str(first).startswith("bg")):
            raise ArtError("birinchi qator fon bo'lsin: \"bg <joy>\"")
        base = f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>' if isinstance(first, dict) else ""
        defs = f'<defs>{"".join(self.defs)}</defs>' if self.defs else ""
        svg = "".join(body)
        svg = re.sub(r">\s+<", "><", svg)
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{defs}{base}{svg}</svg>'


# --- effektlar va belgilar -----------------------------------------------------------------------------------------

def _xy(nums, k=2):
    if len(nums) < k:
        raise ArtError(f"kamida {k} ta son kerak")
    return nums


def _arrow(sc, nums, o, words):
    x1, y1, x2, y2 = _xy(nums, 4)[:4]
    c, w, bend = color(o.get("c", "purple")), float(o.get("w", 12)), float(o.get("bend", 0))
    d = math.hypot(x2 - x1, y2 - y1) or 1
    nx, ny = -(y2 - y1) / d, (x2 - x1) / d
    cx, cy = (x1 + x2) / 2 + nx * bend, (y1 + y2) / 2 + ny * bend
    a = math.atan2(y2 - cy, x2 - cx)
    hs = w * 2.4
    bx, by = x2 - math.cos(a) * hs * .8, y2 - math.sin(a) * hs * .8
    p = [(x2 + math.cos(a) * w * .4, y2 + math.sin(a) * w * .4)] + [(bx - math.sin(a) * hs * .75 * q - math.cos(a) * hs * .3, by + math.cos(a) * hs * .75 * q - math.sin(a) * hs * .3) for q in (1, -1)]
    dash = f' stroke-dasharray="{n(w * 1.4)} {n(w * 1.7)}"' if "dash" in words else ""
    return (f'<path d="M{n(x1)} {n(y1)}Q{n(cx)} {n(cy)} {n(bx)} {n(by)}" stroke="{c}" stroke-width="{n(w)}" stroke-linecap="round" fill="none"{dash}/>'
            f'<path d="M{n(p[0][0])} {n(p[0][1])}L{n(p[1][0])} {n(p[1][1])}L{n(p[2][0])} {n(p[2][1])}Z" fill="{c}" stroke="{c}" stroke-width="{n(w * .5)}" stroke-linejoin="round"/>')


def _items_in(sc, value, cx, cy, w, h):
    names = value.split("+")
    cell = w / len(names)
    out = []
    for i, name in enumerate(names):
        m = re.fullmatch(r"([a-z0-9\-]+)(?::([#\w]+))?", name)
        if not m:
            raise ArtError(f"item yozuvi noto'g'ri: {name}")
        x = cx - w / 2 + cell * (i + .5)
        base, col = m.group(1), m.group(2)
        if base in ROLES or base in beasts.ANIMALS or base.startswith("mr-"):
            spec_name = base if base in ROLES or base.startswith("mr-") else "mr-" + base
            words = [col] if col and not col.startswith("#") and col in (set(MOODS) | set(ARMS) | set(LEGS) | set(COMBO)) else []
            fig = Figure(sc._person_spec(spec_name, {}, words), random.Random(name))
            k = min(h / 300, cell / 150)
            out.append(sc._wrap(fig.svg, x, cy + h / 2, k))
            continue
        p, svg = sc.prop_svg(base, {"c": col} if col else {})
        k = min(h / p.h, cell * .9 / p.w)
        out.append(sc._wrap(svg, x, cy + p.h * k / 2, k))
    return "".join(out)


def _say(sc, nums, o, words):
    x, y = _xy(nums)[:2]
    w, h = float(o.get("w", 170)), float(o.get("h", 0)) or float(o.get("w", 170)) * .72
    c = color(o.get("c", "#EFE8FF"))
    to = o.get("to")
    tx, ty = (float(v) for v in to.split(",")) if to else (x - w * .3, y + h * .8)
    ang = math.atan2(ty - y, tx - x)
    ex, ey = x + math.cos(ang) * w * .36, y + math.sin(ang) * h * .36
    px, py = -math.sin(ang) * 16, math.cos(ang) * 16
    lim = math.hypot(tx - x, ty - y)
    far = min(lim, max(w, h) * .5 + 46)
    tx, ty = x + math.cos(ang) * far, y + math.sin(ang) * far
    tail = f'M{n(ex + px)} {n(ey + py)}L{n(tx)} {n(ty)}L{n(ex - px)} {n(ey - py)}Z'
    box = f'<rect x="{n(x - w / 2)}" y="{n(y - h / 2)}" width="{n(w)}" height="{n(h)}" rx="{n(min(h * .42, 40))}"'
    out = (f'<g fill="{c}" stroke="#fff" stroke-width="9" stroke-linejoin="round"><path d="{tail}"/>{box}/></g><path d="{tail}" fill="{c}"/>')
    if o.get("item"):
        out += _items_in(sc, o["item"], x, y, w * .78, h * .68)
    elif "lines" in words:
        out += f'<path d="M{n(x - w * .3)} {n(y - h * .16)}H{n(x + w * .3)}M{n(x - w * .3)} {n(y + h * .08)}H{n(x + w * .12)}" stroke="#C9BFEA" stroke-width="9" stroke-linecap="round"/>'
    elif "dots" in words:
        out += "".join(f'<circle cx="{n(x + d * w * .2)}" cy="{n(y)}" r="9" fill="#B9A7FF"/>' for d in (-1, 0, 1))
    return out


def _think(sc, nums, o, words):
    x, y = _xy(nums)[:2]
    w, h = float(o.get("w", 190)), float(o.get("h", 0)) or float(o.get("w", 190)) * .7
    c = color(o.get("c", "#EFE8FF"))
    to = o.get("to")
    tx, ty = (float(v) for v in to.split(",")) if to else (x - w * .4, y + h * .95)
    puffs = "".join(f'<ellipse cx="{n(x + a * w)}" cy="{n(y + b * h)}" rx="{n(r * w)}" ry="{n(r * w * .86)}" fill="{c}"/>' for a, b, r in
                    ((0, 0, .38), (-.3, .02, .24), (.3, .02, .24), (-.14, -.24, .22), (.17, -.22, .23), (-.16, .24, .2), (.16, .24, .2)))
    dots = "".join(f'<circle cx="{n(x + (tx - x) * t)}" cy="{n(y + (ty - y) * t)}" r="{r}" fill="{c}"/>' for t, r in ((.72, 12), (.88, 8), (1, 5)))
    out = f'<g stroke="#fff" stroke-width="9">{dots}{puffs}</g>{puffs}'
    if o.get("item"):
        out += _items_in(sc, o["item"], x, y, w * .72, h * .66)
    elif "dots" in words:
        out += "".join(f'<circle cx="{n(x + d * w * .18)}" cy="{n(y)}" r="9" fill="#B9A7FF"/>' for d in (-1, 0, 1))
    return out


def _scatter(shape, count=5, spread=70):
    def fx(sc, nums, o, words):
        x, y = _xy(nums)[:2]
        s, k = float(o.get("s", 1)), int(float(o.get("n", count)))
        rng = random.Random(f"{shape}{x}{y}")
        out = []
        for i in range(k):
            a = i / k * 6.28 + rng.random() * .6
            d = (.35 + .65 * ((i * 7) % 5) / 4) * spread
            q = .7 + .6 * rng.random()
            out.append(f'<g transform="translate({n(math.cos(a) * d)} {n(math.sin(a) * d * .8)}) scale({round(q, 2)})">{SHAPES[shape](color(o["c"]) if o.get("c") else None, i)}</g>')
        return sc._wrap("".join(out), x, y, s)
    return fx


_PARTY = ["#FFD25E", "#F59CBB", "#8FA3FF", "#46AB79", "#FF8A73", "#B9A7FF"]
SHAPES = {
    "sparkle": lambda c, i: f'<path d="M0 -15C2 -4 4 -2 15 0C4 2 2 4 0 15C-2 4 -4 2 -15 0C-4 -2 -2 -4 0 -15Z" fill="{c or ("#FFD25E", "#FFB347", "#FFFFFF")[i % 3]}"/>',
    "heart": lambda c, i: f'<path d="M0 12C-22 -4 -11 -18 0 -7C11 -18 22 -4 0 12Z" fill="{c or ("#E8596A", "#F59CBB")[i % 2]}"/>',
    "note": lambda c, i: (f'<path d="M-4 12V-14L12 -18V8" stroke="{c or ("#6542F5", "#F59CBB")[i % 2]}" stroke-width="4" fill="none"/><ellipse cx="-9" cy="12" rx="6" ry="5" fill="{c or ("#6542F5", "#F59CBB")[i % 2]}"/><ellipse cx="7" cy="8" rx="6" ry="5" fill="{c or ("#6542F5", "#F59CBB")[i % 2]}"/>'),
    "confetti": lambda c, i: f'<rect x="-6" y="-4" width="12" height="7" rx="2" fill="{c or _PARTY[i % 6]}" transform="rotate({i * 47 % 180})"/>',
    "drop": lambda c, i: f'<path d="M0 -13C8 -2 9 3 9 6C9 11 5 14 0 14C-5 14 -9 11 -9 6C-9 3 -8 -2 0 -13Z" fill="{c or "#7CC4F5"}"/>',
    "leaf": lambda c, i: f'<path d="M-12 8C-10 -10 6 -12 13 -10C13 4 2 12 -12 8Z" fill="{c or ("#FFA24A", "#E8596A", "#FFD25E")[i % 3]}" transform="rotate({i * 71 % 360})"/>',
    "star": lambda c, i: f'<path d="M0 -13L4 -4L13 -4L6 3L8 12L0 7L-8 12L-6 3L-13 -4L-4 -4Z" fill="{c or "#FFD25E"}"/>',
    "dust": lambda c, i: f'<circle r="13" fill="{c or "#E4DCF5"}" opacity=".85"/>',
    "bill": lambda c, i: f'<g transform="rotate({i * 53 % 90 - 45})"><rect x="-19" y="-11" width="38" height="22" rx="4" fill="{c or "#8CCB9B"}"/><circle r="6" fill="#C9E6D3"/></g>',
}


def _zzz(sc, nums, o, words):
    x, y = _xy(nums)[:2]
    c = color(o.get("c", "violet"))
    z = "".join(f'<path d="M{a} {b}h{k}l{-k} {k}h{k}" stroke="{c}" stroke-width="{n(k * .24)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for a, b, k in ((0, 0, 14), (18, -30, 20), (44, -68, 28)))
    return sc._wrap(z, x, y, float(o.get("s", 1)))


def _speed(sc, nums, o, words):
    x, y = _xy(nums)[:2]
    c = color(o.get("c", "white"))
    ln = "".join(f'<path d="M0 {dy}h{-l}" stroke="{c}" stroke-width="7" stroke-linecap="round" opacity=".85"/>' for dy, l in ((-46, 60), (-16, 96), (14, 72), (44, 48)))
    return sc._wrap(ln, x, y, float(o.get("s", 1)), "flip" in words, float(o.get("r", 0)))


def _impact(sc, nums, o, words):
    x, y = _xy(nums)[:2]
    c = color(o.get("c", "yellow"))
    pts = []
    for i in range(20):
        r = 60 if i % 2 == 0 else 32
        a = i / 20 * 6.283
        pts.append(f"{n(math.cos(a) * r)} {n(math.sin(a) * r)}")
    return sc._wrap(f'<polygon points="{" ".join(pts)}" fill="{c}"/>', x, y, float(o.get("s", 1)), o=o.get("o"))


def _rays(sc, nums, o, words):
    x, y = _xy(nums)[:2]
    c = color(o.get("c", "yellow"))
    r0, r1 = float(o.get("r0", 60)), float(o.get("r1", 90))
    k = int(float(o.get("n", 12)))
    d = "".join(f"M{n(math.cos(i / k * 6.283) * r0)} {n(math.sin(i / k * 6.283) * r0)}L{n(math.cos(i / k * 6.283) * r1)} {n(math.sin(i / k * 6.283) * r1)}" for i in range(k))
    return sc._wrap(f'<path d="{d}" stroke="{c}" stroke-width="8" stroke-linecap="round"/>', x, y, float(o.get("s", 1)))


def _glow(sc, nums, o, words):
    x, y = _xy(nums)[:2]
    c, r = color(o.get("c", "yellow")), float(o.get("w", 220)) / 2
    return "".join(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r * k)}" fill="{c}" opacity="{a}"/>' for k, a in ((1, .16), (.72, .2), (.45, .26)))


def _weather(kind):
    def fx(sc, nums, o, words):
        rng = random.Random(kind)
        x0, y0, w, h = (nums + [0, 0, 800, 600][len(nums):])[:4]
        k = int(float(o.get("n", 44 if kind == "rain" else 40)))
        out = []
        for i in range(k):
            x, y = x0 + (i % 11 + rng.random()) / 11 * w, y0 + rng.random() * h
            out.append(f"M{n(x)} {n(y)}l-7 24" if kind == "rain" else f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(3 + rng.random() * 4)}"/>')
        if kind == "rain":
            return f'<path d="{"".join(out)}" stroke="{color(o.get("c", "#7CB6F0"))}" stroke-width="4" stroke-linecap="round" opacity=".75"/>'
        return f'<g fill="{color(o.get("c", "white"))}" opacity=".9">{"".join(out)}</g>'
    return fx


def _anger(sc, nums, o, words):
    x, y = _xy(nums)[:2]
    d = "M-6 -18V-8Q-6 -6 -8 -6H-18M6 -18V-8Q6 -6 8 -6H18M-6 18V8Q-6 6 -8 6H-18M6 18V8Q6 6 8 6H18"
    return sc._wrap(f'<path d="{d}" stroke="#E8596A" stroke-width="6" stroke-linecap="round" fill="none"/>', x, y, float(o.get("s", 1)))


def _steam(sc, nums, o, words):
    x, y = _xy(nums)[:2]
    d = "".join(f"M{a} 0C{a - 14} -18 {a + 14} -32 {a} -54" for a in (-20, 0, 20))
    return sc._wrap(f'<path d="{d}" stroke="{color(o.get("c", "white"))}" stroke-width="7" stroke-linecap="round" fill="none" opacity=".8"/>', x, y, float(o.get("s", 1)))


def _crowd(sc, nums, o, words):
    x, y = _xy(nums)[:2]
    k, w, s = int(float(o.get("n", 6))), float(o.get("w", 420)), float(o.get("s", .75))
    kinds = o.get("who", "man+woman+girl+man+boy+woman+grandpa+woman").split("+")
    out = []
    for i in range(min(k, 14)):
        px = x - w / 2 + (w / max(1, k - 1) * i if k > 1 else w / 2)
        out.append((y - (i % 2) * 16, sc.person(kinds[i % len(kinds)], [px, y - (i % 2) * 16], {"s": str(s), "key": f"crowd{i}{x}"}, [t for t in words if t != "ns"], i)))
    return "".join(svg for _y, svg in sorted(out, key=lambda p: p[0]))


def _digits(sc, nums, o, words):
    """number 400 300 v=100 s=2 — raqamlar (faqat son o'rgatadigan so'zlar uchun)."""
    x, y = _xy(nums)[:2]
    seg = {"0": "M4 6C4 -2 26 -2 26 6V34C26 42 4 42 4 34Z", "1": "M8 8L17 0V40", "2": "M4 8C4 -4 26 -4 26 9C26 18 4 30 4 40H26", "3": "M4 4C12 -4 26 -1 25 9C24 18 16 19 12 19C18 19 27 21 26 31C25 42 9 43 4 35",
           "4": "M20 40V0L3 28H28", "5": "M25 0H7L5 18C14 12 27 16 26 28C25 41 10 42 4 36", "6": "M23 2C10 2 4 14 4 27C4 44 26 43 26 28C26 14 8 14 4 26", "7": "M4 0H26L12 40",
           "8": "M15 19C4 19 4 0 15 0C26 0 26 19 15 19C1 19 1 40 15 40C29 40 29 19 15 19Z", "9": "M7 38C20 38 26 26 26 13C26 -4 4 -3 4 12C4 26 22 26 26 14", "+": "M15 8V32M3 20H27", "-": "M4 20H26", "=": "M4 13H26M4 27H26",
           "%": "M24 2L6 38M9 4a4 4 0 1 0 .1 0M22 30a4 4 0 1 0 .1 0", ".": "M15 38V39", ":": "M15 12V13M15 30V31", "/": "M24 0L6 40"}
    v = o.get("v", "1")
    out = []
    for i, ch in enumerate(v):
        if ch not in seg:
            raise ArtError("number: faqat raqam va + - = % . : /")
        out.append(f'<path d="{seg[ch]}" transform="translate({n(i * 36 - len(v) * 18 + 3)} -20)"/>')
    return sc._wrap(f'<g stroke="{color(o.get("c", "purple"))}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none">{"".join(out)}</g>', x, y, float(o.get("s", 1)), False, float(o.get("r", 0)))


def _dim(sc, nums, o, words):
    return f'<rect width="{W}" height="{H}" fill="{color(o.get("c", "#2C2844"))}" opacity="{o.get("o", ".35")}"/>'


def _circle(sc, nums, o, words):
    x, y = _xy(nums)[:2]
    r, w = float(o.get("w", 120)) / 2, float(o.get("line", 10))
    if "fill" in words:
        return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{color(o.get("c", "lilac"))}" opacity="{o.get("o", "1")}"/>'
    dash = ' stroke-dasharray="4 20"' if "dash" in words else ""
    return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="none" stroke="{color(o.get("c", "red"))}" stroke-width="{n(w)}" stroke-linecap="round"{dash}/>'


def _box(sc, nums, o, words):
    x, y, w, h = _xy(nums, 4)[:4]
    return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{o.get("rx", "16")}" fill="{color(o.get("c", "white"))}" opacity="{o.get("o", "1")}"/>'


def _line(sc, nums, o, words):
    x1, y1, x2, y2 = _xy(nums, 4)[:4]
    dash = ' stroke-dasharray="18 18"' if "dash" in words else ""
    return f'<path d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}" stroke="{color(o.get("c", "ink"))}" stroke-width="{o.get("w", "6")}" stroke-linecap="round"{dash}/>'


FX = {"arrow": _arrow, "say": _say, "think": _think, "zzz": _zzz, "sparkles": _scatter("sparkle"), "hearts": _scatter("heart"),
      "notes": _scatter("note", 4, 60), "confetti": _scatter("confetti", 22, 190), "drops": _scatter("drop", 5, 50), "leaves": _scatter("leaf", 7, 110),
      "stars-fx": _scatter("star", 5, 60), "dustcloud": _scatter("dust", 8, 46), "bills": _scatter("bill", 8, 110), "speed": _speed, "impact": _impact, "rays": _rays,
      "glow": _glow, "rain": _weather("rain"), "snowing": _weather("snow"), "anger": _anger, "steam": _steam, "crowd": _crowd, "number": _digits,
      "dim": _dim, "circle": _circle, "rect": _box, "line": _line}


def render(items, seed="", warnings=None):
    """Sahna (qatorlar ro'yxati) -> SVG matni. Xato bo'lsa ArtError (qaysi qatorda ekanini aytadi)."""
    scene = Scene(items, seed)
    svg = scene.render()
    if warnings is not None:
        warnings += scene.warnings
    return svg
