"""SVG tozalovchi: faqat ruxsat etilgan elementlar/atributlar qoladi (flutter_svg mos, skript va tashqi havolasiz)."""
import re
import xml.etree.ElementTree as ET

MAX_BYTES = 30 * 1024
MAX_ELEMENTS = 900
SVG_NS = "http://www.w3.org/2000/svg"
XLINK_NS = "http://www.w3.org/1999/xlink"

ALLOWED_ELEMENTS = {
    "svg", "g", "defs", "rect", "circle", "ellipse", "line", "polyline", "polygon", "path",
    "linearGradient", "radialGradient", "stop", "clipPath",
}
GEOMETRY = {"x", "y", "x1", "y1", "x2", "y2", "cx", "cy", "r", "rx", "ry", "fx", "fy", "fr", "d", "points",
            "width", "height", "offset"}
PRESENTATION = {
    "fill", "fill-opacity", "fill-rule", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin",
    "stroke-dasharray", "stroke-dashoffset", "stroke-opacity", "stroke-miterlimit", "opacity", "clip-rule",
    "stop-color", "stop-opacity", "transform", "clip-path",
}
SPECIAL = {"id", "viewBox", "preserveAspectRatio", "gradientUnits", "gradientTransform", "spreadMethod",
           "clipPathUnits", "href"}
ALLOWED_ATTRS = GEOMETRY | PRESENTATION | SPECIAL

_SAFE_VALUE = re.compile(r"^[#a-zA-Z0-9 .,%()\-+eE]*$")
_URL = re.compile(r"url\(\s*#([A-Za-z_][\w\-.]*)\s*\)")
_ID = re.compile(r"^[A-Za-z_][\w\-.]{0,40}$")
_VIEWBOX = re.compile(r"^\s*-?[\d.]+[ ,]+-?[\d.]+[ ,]+[\d.]+[ ,]+[\d.]+\s*$")


class SVGRejected(ValueError):
    pass


def _local(name: str) -> str:
    return name.rsplit("}", 1)[-1] if "}" in name else name


def _clean_value(attr: str, value: str):
    value = (value or "").strip()
    if not value or len(value) > 8000:
        return None
    low = value.lower()
    if any(bad in low for bad in ("javascript", "data:", "http", "expression", "@import", "//", "\\")):
        return None
    if attr == "href":
        return value if re.fullmatch(r"#[A-Za-z_][\w\-.]*", value) else None
    if attr == "id":
        return value if _ID.match(value) else None
    if "url(" in low:
        # faqat ichki havola: url(#id)
        return value if _URL.fullmatch(value) else None
    if attr == "d" or attr == "points":
        return value if re.fullmatch(r"[\d\s.,\-+eEMmLlHhVvCcSsQqTtAaZz]*", value) else None
    if not _SAFE_VALUE.match(value):
        return None
    return value


def _style_to_attrs(style: str) -> dict:
    out = {}
    for part in (style or "").split(";"):
        if ":" in part:
            key, val = part.split(":", 1)
            key = key.strip()
            if key in PRESENTATION:
                out[key] = val.strip()
    return out


def _escape(value: str) -> str:
    return value.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


def sanitize_svg(data, max_bytes: int = MAX_BYTES) -> str:
    """Xom SVG matnidan xavfsiz SVG qaytaradi yoki SVGRejected ko'taradi."""
    if isinstance(data, bytes):
        data = data.decode("utf-8", errors="replace")
    text = (data or "").strip()
    if re.search(r"<!(DOCTYPE|ENTITY)", text, re.I):
        raise SVGRejected("DOCTYPE/ENTITY taqiqlangan")
    match = re.search(r"<svg[\s>].*</svg>", text, re.S)
    if not match:
        raise SVGRejected("SVG topilmadi")
    text = match.group(0)
    if len(text.encode()) > max_bytes * 4:
        raise SVGRejected("SVG juda katta")
    try:
        root = ET.fromstring(text)
    except ET.ParseError as exc:
        raise SVGRejected(f"XML xato: {exc}") from exc
    if _local(root.tag) != "svg":
        raise SVGRejected("Ildiz element svg emas")

    ids = set()
    count = 0

    def walk(el, depth):
        nonlocal count
        tag = _local(el.tag)
        if tag not in ALLOWED_ELEMENTS or depth > 12:
            return None
        count += 1
        if count > MAX_ELEMENTS:
            raise SVGRejected("Elementlar juda ko'p")
        attrs = {}
        raw = {_local(k): v for k, v in el.attrib.items()}
        style = raw.pop("style", None)
        for key, val in {**_style_to_attrs(style), **raw}.items():
            if key not in ALLOWED_ATTRS or key.lower().startswith("on"):
                continue
            if tag == "svg" and key in {"width", "height", "x", "y"}:
                continue
            if key == "href" and tag not in {"linearGradient", "radialGradient"}:
                continue
            clean = _clean_value(key, val)
            if clean is not None:
                attrs[key] = clean
        if "id" in attrs:
            ids.add(attrs["id"])
        children = [c for c in (walk(child, depth + 1) for child in list(el)) if c]
        return tag, attrs, children

    tree = walk(root, 0)
    viewbox = tree[1].get("viewBox", "")
    if not _VIEWBOX.match(viewbox):
        raise SVGRejected("viewBox yo'q yoki noto'g'ri")
    if count < 3:
        raise SVGRejected("SVG deyarli bo'sh")

    def fix_refs(node):
        tag, attrs, children = node
        for key in list(attrs):
            val = attrs[key]
            ref = _URL.fullmatch(val)
            if ref and ref.group(1) not in ids:
                attrs.pop(key)
            if key == "href" and val[1:] not in ids:
                attrs.pop(key)
        for c in children:
            fix_refs(c)

    fix_refs(tree)

    def render(node):
        tag, attrs, children = node
        attr_text = "".join(f' {k}="{_escape(v)}"' for k, v in attrs.items())
        if tag == "svg":
            attr_text = f' xmlns="{SVG_NS}"' + attr_text
        if not children:
            return f"<{tag}{attr_text}/>"
        return f"<{tag}{attr_text}>" + "".join(render(c) for c in children) + f"</{tag}>"

    out = render(tree)
    if len(out.encode()) > max_bytes:
        raise SVGRejected(f"SVG {len(out.encode())} bayt — ruxsat etilgani {max_bytes}")
    return out


def viewbox_of(svg_text: str) -> str:
    m = re.search(r'viewBox="([^"]+)"', svg_text or "")
    return m.group(1) if m else ""
