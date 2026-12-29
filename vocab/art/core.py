"""Umumiy yordamchilar: ranglar, geometriya va buyumlar (prop) ro'yxati."""
import importlib
import math
import pkgutil
import re

INK = "#2C2844"

COLORS = {
    "red": "#E8596A", "coral": "#FF8A73", "orange": "#FFA24A", "amber": "#FFB347", "yellow": "#FFD25E",
    "gold": "#F2B632", "cream": "#FFF1D6", "peach": "#FFCF96", "lime": "#B5D86A", "green": "#46AB79",
    "mint": "#A3D5B3", "forest": "#2F7D5B", "teal": "#3FA7A3", "sky": "#9FD3F5", "blue": "#5B8DEF",
    "navy": "#33417E", "periwinkle": "#8FA3FF", "purple": "#6542F5", "violet": "#8A6BF7", "lilac": "#B9A7FF",
    "pink": "#F59CBB", "magenta": "#D65BA6", "brown": "#9A6244", "wood": "#7A4D33", "tan": "#D9AE82",
    "beige": "#EBD3B4", "grey": "#A9A9BD", "gray": "#A9A9BD", "silver": "#CFD2E0", "charcoal": "#4A4763",
    "black": "#35314F", "white": "#FFFFFF", "ivory": "#FBF6EC", "maroon": "#8E3B52", "olive": "#8C9A4B",
    "ink": INK,
}


class ArtError(ValueError):
    """Sahna tavsifidagi xato: matni qaysi qator noto'g'ri ekanini aytadi."""


def color(value, default="#8FA3FF"):
    if not value:
        return default
    value = str(value)
    if value in COLORS:
        return COLORS[value]
    if re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        return value.upper()
    if re.fullmatch(r"#[0-9a-fA-F]{3}", value):
        return "#" + "".join(ch * 2 for ch in value[1:]).upper()
    raise ArtError(f"noma'lum rang: {value}")


def _rgb(hex_):
    return tuple(int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5))


def _hex(rgb):
    return "#" + "".join(f"{round(max(0, min(1, v)) * 255):02X}" for v in rgb)


def shade(hex_, amount):
    """amount < 0 — soya (iliq binafsha tomonga), > 0 — yorug'lik (oqqa)."""
    return mix(hex_, "#2B1F5C", -amount * 0.9) if amount < 0 else mix(hex_, "#FFFFFF", amount)


def mix(a, b, t):
    x, y = _rgb(color(a)), _rgb(color(b))
    return _hex(tuple(p + (q - p) * t for p, q in zip(x, y)))


def n(value):
    """Raqamni qisqa yozadi: 12.0 -> 12, 3.14159 -> 3.1"""
    out = f"{value:.1f}"
    return out[:-2] if out.endswith(".0") else out


def ik(ax, ay, bx, by, l1, l2, sign):
    """Ikki bo'g'inli qo'l/oyoq: (tirsak/tizza, qo'l uchi). Yetmasa cho'ziladi, sign — bukilish tomoni."""
    dx, dy = bx - ax, by - ay
    dist = math.hypot(dx, dy) or 0.001
    reach = (l1 + l2) * 0.995
    if dist > reach:
        bx, by = ax + dx / dist * reach, ay + dy / dist * reach
        dx, dy, dist = bx - ax, by - ay, reach
    d = max(abs(l1 - l2) + 0.1, dist)
    a = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    h = math.sqrt(max(0, l1 * l1 - a * a))
    mx, my = ax + dx / dist * a, ay + dy / dist * a
    return (mx - dy / dist * h * sign, my + dx / dist * h * sign), (bx, by)


# --- buyumlar --------------------------------------------------------------------------------------------------

PROPS = {}
_TONES = {"": 0, "-": -0.16, "--": -0.32, "+": 0.3, "++": 0.6}


class Prop:
    __slots__ = ("name", "w", "h", "svg", "colors", "hold", "shadow", "desc", "category")

    def __init__(self, name, w, h, svg, colors, hold, shadow, desc, category):
        self.name, self.w, self.h, self.svg, self.colors = name, w, h, svg, colors
        self.hold, self.shadow, self.desc, self.category = hold, shadow, desc, category

    def render(self, **over):
        colors = {k: color(over.get(k), color(v)) for k, v in self.colors.items()}

        def sub(m):
            key, tone = m.group(1), m.group(2)
            if key not in colors:
                raise ArtError(f"{self.name}: {{{key}}} rangi berilmagan")
            return shade(colors[key], _TONES[tone]) if tone else colors[key]

        return re.sub(r"\{(c\d?)(\+\+|--|\+|-|)\}", sub, self.svg)


def prop(name, w, h, svg, hold=None, shadow=0, desc="", **colors):
    """Buyumni ro'yxatga qo'shadi. (0,0) — pastki markaz, yuqoriga y manfiy. `{c}`, `{c-}`, `{c+}` — rang va soyalari."""
    svg = re.sub(r">\s+<", "><", svg.strip())
    category = __import__("inspect").currentframe().f_back.f_globals["__name__"].rsplit(".", 1)[-1]
    PROPS[name] = Prop(name, w, h, svg, colors, hold if hold is not None else (0, -h / 2), shadow, desc, category)


# --- joylar (fonlar) -------------------------------------------------------------------------------------------

PLACES = {}


def place(name, svg, desc="", **colors):
    """800x600 fon. `<defs>` ichida gradient bo'lsa id'si "bg" bilan boshlansin. {c}, {c-}, {c+} — rang va soyalari."""
    svg = re.sub(r">\s+<", "><", svg.strip())
    PLACES[name] = Prop(name, 800, 600, svg, colors, None, 0, desc, "places")


_loaded = False


def load_library():
    """Barcha buyum va joylarni bir marta yuklaydi."""
    global _loaded
    if not _loaded:
        from . import places, props

        for pkg in (props, places):
            for mod in sorted(m.name for m in pkgutil.iter_modules(pkg.__path__)):
                importlib.import_module(f"{pkg.__name__}.{mod}")
        _loaded = True
    return PROPS, PLACES
