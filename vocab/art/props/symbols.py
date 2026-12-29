"""Belgi va mavhum tushunchalar: strelkalar, yulduzlar, yo'l, soat, juftliklar (matnsiz belgilar)."""
import math

from ..core import prop


# --- yordamchilar ---------------------------------------------------------------------------------------------

def _deep(svg, key="c", dy=6):
    """KK o'rniga rang qo'yadi va ostiga to'qroq nusxa (qalinlik) beradi."""
    return f'<g transform="translate(0 {dy})">' + svg.replace("KK", "{" + key + "-}") + "</g>" + svg.replace("KK", "{" + key + "}")


def _ln(d, w, stroke="KK", extra=""):
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"{extra}/>'


def _poly(pts, sw=8, fill="KK"):
    p = " ".join(f"{round(x)} {round(y)}" for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{fill}" stroke-width="{sw}" stroke-linejoin="round"/>'


def _head(x, y, a, s, sw=7, fill="KK"):
    """Strelka uchi: (x, y) — asos markazi, a — yo'nalish (gradus, 0 — o'ngga, 90 — pastga)."""
    t = math.radians(a)
    c, q = math.cos(t), math.sin(t)
    h = s * .82
    return _poly([(x + c * s, y + q * s), (x - q * h, y + c * h), (x + q * h, y - c * h)], sw, fill)


def _arc(cx, cy, r, a1, a2):
    p = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in (a1, a2)]
    return f"M{p[0][0]:.0f} {p[0][1]:.0f}A{r} {r} 0 {int(abs(a2 - a1) > 180)} {int(a2 > a1)} {p[1][0]:.0f} {p[1][1]:.0f}"


def _arcarrow(cx, cy, r, a1, a2, w, s):
    """Aylana bo'ylab a1 dan a2 gacha strelka."""
    x, y = cx + r * math.cos(math.radians(a2)), cy + r * math.sin(math.radians(a2))
    return _ln(_arc(cx, cy, r, a1, a2), w) + _head(x, y, a2 + (90 if a2 > a1 else -90) + (8 if a2 > a1 else -8), s)


def _star(cx, cy, r, key="c", k=.5, rot=0, deep=True):
    pts = []
    for i in range(10):
        a, q = math.radians(-90 + rot + i * 36), r if i % 2 == 0 else r * k
        pts.append((cx + q * math.cos(a), cy + q * math.sin(a)))
    s = _poly(pts, max(2, round(r * .2)))
    return _deep(s, key, max(2, round(r * .1))) if deep else s.replace("KK", "{" + key + "}")


def _ball(cx, cy, r, key="c", hi=True):
    """Hajmli doira: yorug' chap tepa, soyali o'ng past."""
    dx, dy = r * .5, r * .866
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{{{key}}}"/>'
    out += f'<path d="M{cx + dx:.0f} {cy - dy:.0f}A{r} {r} 0 0 1 {cx - dx:.0f} {cy + dy:.0f}A{r * 1.2:.0f} {r * 1.2:.0f} 0 0 0 {cx + dx:.0f} {cy - dy:.0f}Z" fill="{{{key}-}}"/>'
    if hi:
        out += f'<ellipse cx="{cx - r * .42:.0f}" cy="{cy - r * .46:.0f}" rx="{r * .22:.0f}" ry="{r * .15:.0f}" fill="#FFFFFF" opacity=".55" transform="rotate(-40 {cx - r * .42:.0f} {cy - r * .46:.0f})"/>'
    return out


def _tick(cx, cy, s, fill="#FFFFFF", w=None):
    return _ln(f"M{cx - s:.0f} {cy:.0f}L{cx - s * .3:.0f} {cy + s * .7:.0f}L{cx + s:.0f} {cy - s * .7:.0f}", w or round(s * .5), fill)


def _x(cx, cy, s, fill="#FFFFFF", w=None):
    return _ln(f"M{cx - s} {cy - s}L{cx + s} {cy + s}M{cx + s} {cy - s}L{cx - s} {cy + s}", w or round(s * .55), fill)


def _mv(svg, dx, dy=0):
    return f'<g transform="translate({dx} {dy})">{svg}</g>'


# --- oddiy belgilar -------------------------------------------------------------------------------------------

prop("check", 104, 84, _deep(_ln("M-40 -44L-13 -18L40 -72", 22)) + _ln("M-14 -23L37 -74", 5, "{c+}"), c="green",
     desc="to'g'ri, ha, tayyor")

prop("cross", 88, 88, _deep(_ln("M-32 -76L32 -17M32 -76L-32 -17", 22)) + _ln("M-33 -79L-14 -61M33 -79L16 -63", 5, "{c+}"), c="red",
     desc="noto'g'ri, yo'q")

prop("check-circle", 100, 100, _ball(0, -50, 50, hi=False) + _tick(2, -47, 27, "{c--}", 13) + _tick(0, -50, 27, "{c2}", 13), c="green", c2="white")

prop("cross-circle", 100, 100, _ball(0, -50, 50, hi=False) + _x(2, -47, 19, "{c--}", 13) + _x(0, -50, 19, "{c2}", 13), c="red", c2="white")

prop("plus", 88, 90, _deep(_ln("M0 -76V-19M-30 -47H30", 26)) + _ln("M-30 -54H-10M-7 -76V-60", 5, "{c+}"), c="green")

prop("minus", 90, 34, _deep(_ln("M-31 -20H31", 26)) + _ln("M-31 -27H14", 5, "{c+}"), c="coral")

prop("equals", 90, 74, _deep(_ln("M-34 -62H34M-34 -17H34", 21)) + _ln("M-34 -68H16M-34 -23H16", 4, "{c+}"), c="blue",
     desc="teng, bir xil")

prop("not-equal", 92, 100, _deep(_ln("M-34 -72H34M-34 -30H34", 20)) + _deep(_ln("M-20 -14L20 -91", 13), "c2", 4),
     c="blue", c2="red", desc="teng emas, farqli")

prop("question", 72, 116, _deep(_ln("M-24 -80C-24 -110 25 -112 25 -80C25 -60 0 -62 0 -49", 18) + '<circle cx="0" cy="-17" r="11" fill="KK"/>')
     + _ln("M-25 -84C-22 -103 -4 -108 8 -104", 5, "{c+}"), c="violet", desc="savol, noma'lum")

prop("exclamation", 40, 116, _deep(_poly([(-10, -104), (10, -104), (5, -46), (-5, -46)], 14) + '<circle cx="0" cy="-18" r="12" fill="KK"/>')
     + _ln("M-9 -104L-5 -62", 5, "{c+}"), c="orange", desc="muhim, diqqat")

prop("more-dots", 124, 32, _ball(-44, -16, 16) + _ball(0, -16, 16) + _ball(44, -16, 16), c="violet", desc="davomi bor, va hokazo")

prop("percent-pie", 100, 100, """
<circle cx="0" cy="-50" r="50" fill="{c2}"/>
<path d="M0 -50V-100A50 50 0 1 1 -50 -50Z" fill="{c}"/>
<path d="M0 -50H50A50 50 0 0 1 0 0A50 50 0 0 1 -50 -50Z" fill="{c-}"/>
<circle cx="0" cy="-50" r="19" fill="#FFFFFF"/>
""", c="violet", c2="silver", desc="to'rtdan uch qismi to'lgan doira diagramma")

prop("sparkles", 120, 110, """
<path d="M-12 -96C-8 -66 0 -56 30 -50C0 -44 -8 -34 -12 -4C-16 -34 -24 -44 -54 -50C-24 -56 -16 -66 -12 -96Z" fill="{c}"/>
<path d="M-12 -96C-8 -66 0 -56 30 -50C0 -44 -8 -34 -12 -4V-50Z" fill="{c-}" opacity=".55"/>
<path d="M38 -110C40 -96 44 -92 58 -88C44 -84 40 -80 38 -66C36 -80 32 -84 18 -88C32 -92 36 -96 38 -110Z" fill="{c+}"/>
<path d="M42 -34C43 -24 46 -21 56 -18C46 -15 43 -12 42 -2C41 -12 38 -15 28 -18C38 -21 41 -24 42 -34Z" fill="{c}"/>
""", c="gold", desc="yangi, toza, sehrli yaltirash")


# --- strelkalar -----------------------------------------------------------------------------------------------

def _block(a, cy):
    base = [(50, 0), (8, -40), (8, -17), (-48, -17), (-48, 17), (8, 17), (8, 40)]
    t = math.radians(a)
    return _deep(_poly([(x * math.cos(t) - y * math.sin(t), cy + x * math.sin(t) + y * math.cos(t)) for x, y in base], 10))


prop("arrow-up", 90, 116, _block(-90, -60) + _ln("M-15 -14V-66M-32 -72L-4 -102", 5, "{c+}"), c="green")
prop("arrow-down", 90, 116, _block(90, -62) + _ln("M-15 -108V-58", 5, "{c+}"), c="coral")
prop("arrow-left", 112, 98, _block(180, -51) + _ln("M-46 -56L-13 -88M-4 -67H46", 5, "{c+}"), c="blue")
prop("arrow-right", 112, 98, _block(0, -51) + _ln("M-47 -67H6M14 -85L44 -57", 5, "{c+}"), c="blue")
prop("arrow-up-right", 98, 98, _mv(_block(-42, -55) + _ln("M-44 -34L-6 -68", 5, "{c+}"), 5, -1), c="green", desc="o'sish, yaxshilanish")

prop("arrow-curved", 122, 100, _deep(_ln("M-50 -17C-50 -58 -26 -66 14 -66", 18) + _head(18, -66, 0, 36)) + _ln("M-54 -28C-50 -60 -28 -71 6 -71", 4, "{c+}"), c="violet")

prop("arrow-back", 112, 104, _deep(_ln("M-40 -17H18A28 28 0 0 0 18 -73H-14", 18) + _head(-16, -73, 180, 34))
     + _ln("M-10 -78H18C30 -78 38 -72 42 -64", 4, "{c+}"), c="orange", desc="orqaga qaytish, bekor qilish")

prop("arrows-two-way", 128, 114, _mv(_deep(_ln("M-54 -80H20", 16) + _head(24, -80, 0, 32)) + _deep(_ln("M54 -33H-20", 16) + _head(-24, -33, 180, 32), "c2"), 0, -3),
     c="blue", c2="coral", desc="ikki tomonlama, almashish")

prop("arrows-circle", 106, 124, _deep(_arcarrow(0, -64, 43, 185, 300, 16, 27)) + _deep(_arcarrow(0, -64, 43, 5, 120, 16, 27), "c2"),
     c="green", c2="teal", desc="takror, yangilash, aylanish")

prop("arrows-split", 140, 132, _deep(_ln("M-60 -66H-34C-4 -66 -6 -104 26 -104", 16) + _head(32, -104, 0, 29))
     + _deep(_ln("M-60 -66H-34C-4 -66 -6 -32 26 -32", 16) + _head(32, -32, 0, 29), "c2") + '<circle cx="-56" cy="-66" r="13" fill="{c3}"/>',
     c="blue", c2="orange", c3="navy", desc="bo'linish, ajralish")

prop("arrows-merge", 140, 108, _mv(_deep(_ln("M-58 -104C-22 -104 -26 -62 6 -62H22", 16), "c2") + _deep(_ln("M-58 -20C-22 -20 -26 -62 6 -62H22", 16))
     + _deep(_ln("M4 -62H24", 16) + _head(28, -62, 0, 34), "c3"), 0, 5), c="blue", c2="orange", c3="green", desc="birlashish, qo'shilish")

prop("arrows-in", 146, 150, "".join(_deep(_ln(f"M{-math.cos(math.radians(a)) * 62:.0f} {-76 - math.sin(math.radians(a)) * 62:.0f}L{-math.cos(math.radians(a)) * 48:.0f} {-76 - math.sin(math.radians(a)) * 48:.0f}", 14)
     + _head(-math.cos(math.radians(a)) * 45, -76 - math.sin(math.radians(a)) * 45, a, 22), k, 4) for a, k in ((0, "c"), (90, "c"), (180, "c"), (270, "c")))
     + _ball(0, -76, 11, "c2"), c="blue", c2="orange", desc="markazga, ichkariga")

prop("arrows-out", 146, 150, "".join(_deep(_ln(f"M{math.cos(math.radians(a)) * 26:.0f} {-76 + math.sin(math.radians(a)) * 26:.0f}L{math.cos(math.radians(a)) * 42:.0f} {-76 + math.sin(math.radians(a)) * 42:.0f}", 14)
     + _head(math.cos(math.radians(a)) * 45, -76 + math.sin(math.radians(a)) * 45, a, 22), k, 4) for a, k in ((0, "c"), (90, "c"), (180, "c"), (270, "c")))
     + _ball(0, -76, 11, "c2"), c="coral", c2="navy", desc="markazdan tashqariga, tarqalish")


# --- yurak, yulduz, pufak -------------------------------------------------------------------------------------

prop("heart", 100, 92, """
<path d="M0 0C-20 -14 -50 -34 -50 -62C-50 -80 -38 -92 -24 -92C-12 -92 -4 -86 0 -76C4 -86 12 -92 24 -92C38 -92 50 -80 50 -62C50 -34 20 -14 0 0Z" fill="{c}"/>
<path d="M0 0C20 -14 50 -34 50 -62C50 -78 41 -89 30 -91C42 -62 24 -28 -10 -7C-6 -4 -3 -2 0 0Z" fill="{c-}"/>
<ellipse cx="-29" cy="-72" rx="7" ry="11" fill="{c++}" opacity=".8" transform="rotate(38 -29 -72)"/>
""", c="red")

prop("broken-heart", 128, 94, """
<g transform="translate(-4 -2) rotate(-8)"><path d="M0 0C-20 -14 -50 -34 -50 -62C-50 -80 -38 -92 -24 -92C-12 -92 -4 -86 0 -76L-11 -60L6 -44L-9 -26Z" fill="{c}"/>
<ellipse cx="-31" cy="-72" rx="6" ry="10" fill="{c++}" opacity=".8" transform="rotate(38 -31 -72)"/></g>
<g transform="translate(5 -2) rotate(8)"><path d="M0 0L-9 -26L6 -44L-11 -60L0 -76C4 -86 12 -92 24 -92C38 -92 50 -80 50 -62C50 -34 20 -14 0 0Z" fill="{c}"/>
<path d="M0 0C20 -14 50 -34 50 -62C50 -78 41 -89 30 -91C42 -62 28 -32 -5 -14Z" fill="{c-}"/></g>
""", c="red", desc="singan yurak, xafalik")

prop("star-gold", 104, 106, _star(0, -51, 49) + _ln("M-32 -59L-14 -62L-6 -79", 5, "{c++}"), c="gold")

prop("star-empty", 104, 102, _star(0, -48, 46, "c", deep=False).replace('stroke-width="9"', 'stroke-width="14"')
     + _star(0, -48, 40, "c2", deep=False).replace('stroke-width="8"', 'stroke-width="3"'), c="#B9B7CF", c2="ivory", desc="bo'sh yulduz")

prop("stars-five", 292, 58, "".join(_star(x, -27, 26) for x in (-116, -58, 0, 58, 116)), c="gold", desc="a'lo baho")

prop("stars-three-of-five", 292, 58, "".join(_star(x, -27, 26, k) for x, k in ((-116, "c"), (-58, "c"), (0, "c"), (58, "c2"), (116, "c2"))),
     c="gold", c2="silver", desc="o'rtacha baho")

_SPEECH = "M-64 -{t}H64A26 26 0 0 1 90 -{a}V-{b}A26 26 0 0 1 64 -36H-18C-28 -20 -42 -10 -58 -6C-52 -16 -50 -26 -50 -36H-64A26 26 0 0 1 -90 -{b}V-{a}A26 26 0 0 1 -64 -{t}Z".replace("{t}", "136").replace("{a}", "110").replace("{b}", "62")

prop("speech-empty", 180, 136, _deep(f'<path d="{_SPEECH}" fill="KK"/>') + _ln("M-72 -122H-30", 5, "{c2}", ' opacity=".5"'), c="white", c2="lilac",
     desc="bo'sh gap pufagi; ichiga buyum qo'yish mumkin")

prop("speech-two", 210, 160, _deep('<path d="M-82 -160H26A22 22 0 0 1 48 -138V-108A22 22 0 0 1 26 -86H-44C-52 -74 -64 -66 -76 -64C-72 -72 -70 -78 -70 -86H-82A22 22 0 0 1 -104 -108V-138A22 22 0 0 1 -82 -160Z" fill="KK"/>')
     + "".join(f'<circle cx="{x}" cy="-123" r="7" fill="#FFFFFF"/>' for x in (-52, -28, -4))
     + _deep('<path d="M-14 -102H82A22 22 0 0 1 104 -80V-52A22 22 0 0 1 82 -30H72C72 -22 76 -12 82 -6C68 -8 54 -18 46 -30H-14A22 22 0 0 1 -36 -52V-80A22 22 0 0 1 -14 -102Z" fill="KK"/>', "c2")
     + _ln("M-12 -76H78M-12 -56H46", 8, "{c3}"), c="violet", c2="white", c3="lilac", desc="suhbat, muhokama")

prop("thought-empty", 190, 156, _deep('<path d="M-58 -46C-86 -44 -98 -72 -78 -88C-90 -112 -64 -134 -42 -124C-30 -152 18 -158 32 -132C62 -144 92 -118 78 -92C102 -76 88 -42 60 -48C44 -28 8 -30 0 -44C-14 -28 -46 -30 -58 -46Z" fill="KK"/><circle cx="-62" cy="-26" r="11" fill="KK"/>')
     + '<circle cx="-80" cy="-7" r="6" fill="{c-}"/>' + _ln("M-34 -120C-26 -136 -8 -140 4 -138", 5, "{c2}", ' opacity=".5"'), c="white", c2="lilac",
     desc="bo'sh o'y pufagi; ichiga buyum qo'yish mumkin")

prop("shield-check", 100, 118, """
<path d="M0 -118C16 -107 34 -101 50 -101V-58C50 -28 28 -8 0 0C-28 -8 -50 -28 -50 -58V-101C-34 -101 -16 -107 0 -118Z" fill="{c-}"/>
<path d="M0 -106C14 -97 28 -92 40 -91V-58C40 -34 22 -18 0 -11C-22 -18 -40 -34 -40 -58V-91C-28 -92 -14 -97 0 -106Z" fill="{c}"/>
<path d="M0 -106C-14 -97 -28 -92 -40 -91V-58C-40 -34 -22 -18 0 -11Z" fill="{c+}"/>
""" + _tick(1, -56, 23, "#FFFFFF", 12), c="blue", desc="himoya, xavfsiz, ishonchli")


# --- pazl, zanjir, labirint -----------------------------------------------------------------------------------

def _piece(x, y, s, t, r, b, l, fill="KK"):
    """Pazl bo'lagi: (x, y) — chap tepa burchak; t, r, b, l: 1 — tish, -1 — o'yiq, 0 — tekis."""
    n, q, m = round(s * .13), round(s * .155), s / 2
    d = f"M{x} {y}"
    for side, (ux, uy) in zip((t, r, b, l), ((1, 0), (0, 1), (-1, 0), (0, -1))):
        if side:
            d += f"l{ux * (m - n):.0f} {uy * (m - n):.0f}a{q} {q} 0 1 {1 if side > 0 else 0} {ux * n * 2} {uy * n * 2}l{ux * (m - n):.0f} {uy * (m - n):.0f}"
        else:
            d += f"l{ux * s} {uy * s}"
    return f'<path d="{d}Z" fill="{fill}" stroke="{fill}" stroke-width="2" stroke-linejoin="round"/>'


prop("puzzle-join", 210, 110, _deep(_piece(-102, -88, 80, 1, 1, -1, 0), dy=5) + '<g transform="rotate(7 60 -50)">' + _deep(_piece(18, -92, 80, -1, 0, 0, -1), "c2", 5) + "</g>"
     + _ln("M-94 -81H-76", 5, "{c+}") + _ln("M30 -85H42", 5, "{c2+}"), c="blue", c2="orange", desc="mos keladi, birlashtirish")

prop("puzzle-missing", 192, 196, _deep(_piece(-90, -190, 88, 0, 1, -1, 0)) + _deep(_piece(-90, -98, 88, 1, -1, 0, 0), "c3") + _deep(_piece(2, -98, 88, -1, 0, 0, 1), "c2")
     + '<path d="M6 -186H88V-104" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-dasharray="3 12" fill="none"/>', c="blue", c2="green", c3="yellow",
     desc="bitta bo'lagi yo'q pazl: yetishmaydi")

prop("link", 148, 74, """
<g fill="none" stroke-linecap="round">
<g transform="rotate(-24 30 -36)"><rect x="-10" y="-54" width="76" height="40" rx="20" stroke="{c2-}" stroke-width="14"/><rect x="-10" y="-57" width="76" height="40" rx="20" stroke="{c2}" stroke-width="12"/></g>
<g transform="rotate(-24 -30 -32)"><rect x="-66" y="-54" width="76" height="40" rx="20" stroke="{c-}" stroke-width="14"/><rect x="-66" y="-57" width="76" height="40" rx="20" stroke="{c}" stroke-width="12"/></g>
<g transform="rotate(-24 30 -36)"><path d="M10 -17A20 20 0 0 1 -10 -37" stroke="{c2}" stroke-width="12"/></g>
</g>
""", c="blue", c2="violet", desc="bog'lanish, zanjir halqalari")

prop("maze", 208, 208, """
<rect x="-104" y="-208" width="208" height="208" rx="18" fill="{c-}"/>
<rect x="-104" y="-208" width="208" height="202" rx="18" fill="{c}"/>
<rect x="-92" y="-196" width="184" height="180" rx="8" fill="{c2}"/>
<path d="M-54 -160H-18M18 -160H90M-90 -124H-54M18 -124H54M-18 -88H18M-54 -52H54M-54 -196V-160M-54 -124V-52M-18 -160V-88M18 -124V-88M54 -88V-52" stroke="{c}" stroke-width="9" stroke-linecap="round" fill="none"/>
<circle cx="-72" cy="-178" r="10" fill="{c3}"/>
""" + _star(72, -34, 13, "c3"), c="violet", c2="cream", c3="coral", desc="labirint, murakkab")


# --- yo'llar, zinapoya, ko'prik -------------------------------------------------------------------------------

prop("road-fork", 330, 250, """
<path d="M-62 0C-58 -80 -72 -120 -164 -232L-106 -250C-64 -196 -22 -164 2 -140C24 -166 62 -200 100 -250L160 -234C78 -120 62 -80 66 0Z" fill="{c2}"/>
<path d="M-52 0C-48 -84 -64 -126 -152 -234L-110 -247C-68 -192 -24 -154 2 -124C26 -156 66 -196 104 -247L148 -236C68 -126 52 -84 56 0Z" fill="{c}"/>
<path d="M56 0C52 -84 68 -126 148 -236L128 -241C56 -140 34 -90 36 0Z" fill="{c-}"/>
<path d="M2 -8V-34M2 -54V-78M-26 -122L-44 -146M-60 -164L-78 -187M-92 -204L-106 -222M30 -124L48 -148M62 -166L78 -188M92 -206L104 -224" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" fill="none"/>
""", c="charcoal", c2="silver", desc="ayri yo'l, tanlov")

prop("road-straight", 260, 240, """
<path d="M-130 0L-22 -240H22L130 0Z" fill="{c2}"/>
<path d="M-112 0L-18 -240H18L112 0Z" fill="{c}"/>
<path d="M112 0L18 -240H8L62 0Z" fill="{c-}"/>
<path d="M-9 -2L-7 -44H7L9 -2ZM-6 -72L-5 -104H5L6 -72ZM-4 -128L-3 -154H3L4 -128ZM-3 -174L-2 -194H2L3 -174ZM-2 -210L-1 -226H1L2 -210Z" fill="#FFFFFF"/>
""", c="charcoal", c2="silver", desc="ufqqa ketgan to'g'ri yo'l")

prop("road-winding", 252, 260, _mv("""
<path d="M-100 0C-70 -50 120 -60 118 -108C116 -150 -92 -140 -88 -184C-86 -214 20 -220 26 -260H52C62 -214 -24 -204 -22 -186C-20 -158 150 -166 150 -104C150 -50 70 -40 60 0Z" fill="{c2}"/>
<path d="M-86 0C-56 -48 130 -56 128 -107C126 -154 -80 -146 -78 -184C-76 -208 26 -216 31 -258H48C54 -210 -34 -206 -32 -185C-30 -152 140 -160 140 -105C140 -54 54 -44 46 0Z" fill="{c}"/>
<path d="M-18 -4C-8 -22 14 -34 40 -44M66 -54C94 -66 126 -82 134 -100M126 -126C108 -144 74 -150 44 -155M18 -160C-12 -166 -48 -172 -56 -182M-46 -198C-28 -210 6 -218 24 -230" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" stroke-dasharray="20 12" fill="none"/>
""", -25, 0), c="charcoal", c2="silver", desc="egri-bugri yo'l")

prop("road-blocked", 280, 230, """
<path d="M-132 0L-30 -230H30L132 0Z" fill="{c2}"/>
<path d="M-114 0L-25 -230H25L114 0Z" fill="{c3}"/>
<path d="M-6 -150L-4 -176H4L6 -150ZM-4 -194L-3 -214H3L4 -194ZM-9 -4L-8 -30H8L9 -4Z" fill="#FFFFFF"/>
<path d="M-104 -30L-94 -130H-80L-88 -30ZM104 -30L94 -130H80L88 -30Z" fill="#8A86A3"/>
<rect x="-116" y="-36" width="44" height="10" rx="5" fill="#6C6888"/><rect x="72" y="-36" width="44" height="10" rx="5" fill="#6C6888"/>
<rect x="-130" y="-122" width="260" height="34" rx="8" fill="#FFFFFF"/>
<path d="M-122 -122H-92L-110 -88H-122A8 8 0 0 1 -130 -96V-114A8 8 0 0 1 -122 -122ZM-58 -122H-24L-42 -88H-76ZM10 -122H44L26 -88H-8ZM78 -122H112L94 -88H60ZM130 -106V-96A8 8 0 0 1 122 -88H120Z" fill="{c}"/>
<rect x="-116" y="-76" width="232" height="18" rx="6" fill="#FFFFFF"/>
<path d="M-90 -76H-60L-70 -58H-100ZM-26 -76H4L-6 -58H-36ZM38 -76H68L58 -58H28Z" fill="{c}"/>
<circle cx="-87" cy="-136" r="12" fill="#FFB347"/><circle cx="87" cy="-136" r="12" fill="#FFB347"/>
<circle cx="-90" cy="-139" r="4" fill="#FFF1D6"/><circle cx="84" cy="-139" r="4" fill="#FFF1D6"/>
""", c="red", c2="silver", c3="charcoal", desc="yopiq yo'l, to'siq")


def _domino(x, a, key):
    return (f'<g transform="translate({x} 0) rotate({a})"><rect x="-17" y="-104" width="18" height="104" rx="5" fill="{{{key}-}}"/>'
            f'<rect x="-17" y="-104" width="11" height="104" rx="5" fill="{{{key}}}"/></g>')


prop("domino-falling", 264, 124, _mv("".join(_domino(x, a, k) for x, a, k in ((-136, 68, "c"), (-88, 60, "c"), (-40, 48, "c"), (8, 26, "c2"), (66, 0, "c"), (116, 0, "c")))
     + _ln("M-112 -100C-88 -116 -56 -118 -28 -110", 7, "{c2}") + _head(-26, -109, 24, 16, 4, "{c2}"), 12, 0), c="blue", c2="coral", desc="birin-ketin qulash: sabab va oqibat")

prop("steps-up", 250, 270, """
<path d="M-124 0V-32A6 6 0 0 1 -118 -38H-62V-70A6 6 0 0 1 -56 -76H0V-108A6 6 0 0 1 6 -114H62V-146A6 6 0 0 1 68 -152H118A6 6 0 0 1 124 -146V0Z" fill="{c}"/>
<path d="M124 0V-146A6 6 0 0 0 118 -152H96V0Z" fill="{c-}"/>
<path d="M-124 -30V-32A6 6 0 0 1 -118 -38H-62V-28H-122ZM-62 -68V-70A6 6 0 0 1 -56 -76H0V-66H-60ZM0 -106V-108A6 6 0 0 1 6 -114H62V-104H2ZM62 -144V-146A6 6 0 0 1 68 -152H118A6 6 0 0 1 124 -146V-142H64Z" fill="{c++}"/>
<rect x="85" y="-266" width="7" height="116" rx="3" fill="#7A4D33"/><circle cx="88" cy="-265" r="5" fill="#F2B632"/>
<path d="M85 -258C64 -268 48 -248 22 -256L31 -233L22 -210C48 -202 64 -222 85 -212Z" fill="{c2}"/>
<path d="M85 -226C64 -236 48 -216 26 -222L22 -210C48 -202 64 -222 85 -212Z" fill="{c2-}"/>
""", shadow=1, c="lilac", c2="coral", desc="cho'qqisida bayroqli zinapoya: maqsad, muvaffaqiyat")

prop("steps", 240, 150, """
<path d="M-120 0V-30H120V0Z" fill="{c}"/><path d="M-120 -30L-108 -42H108L120 -30Z" fill="{c++}"/>
<path d="M-100 -42V-70H100V-42Z" fill="{c}"/><path d="M-100 -70L-90 -80H90L100 -70Z" fill="{c++}"/>
<path d="M-82 -80V-106H82V-80Z" fill="{c}"/><path d="M-82 -106L-74 -115H74L82 -106Z" fill="{c++}"/>
<path d="M-66 -115V-140H66V-115Z" fill="{c}"/><path d="M-66 -140L-58 -148H58L66 -140Z" fill="{c++}"/>
<path d="M60 0V-30H120V0ZM50 -42V-70H100V-42ZM41 -80V-106H82V-80ZM33 -115V-140H66V-115Z" fill="{c-}"/>
""", shadow=1, c="periwinkle", desc="old tomondan ko'ringan zinapoya, bosqichlar")

prop("bridge-gap", 380, 190, """
<path d="M-190 -110H-104C-96 -84 -112 -62 -102 -36C-98 -22 -108 -10 -106 0H-190Z" fill="{c2}"/>
<path d="M190 -110H104C96 -84 112 -62 102 -36C98 -22 108 -10 106 0H190Z" fill="{c2-}"/>
<path d="M-190 -122H-104A7 7 0 0 1 -98 -112C-104 -100 -116 -108 -126 -100C-140 -92 -152 -106 -166 -98C-176 -92 -184 -98 -190 -98ZM190 -122H104A7 7 0 0 0 98 -112C104 -100 116 -108 126 -100C140 -92 152 -106 166 -98C176 -92 184 -98 190 -98Z" fill="#46AB79"/>
<path d="M-118 -118C-60 -156 60 -156 118 -118V-104C60 -142 -60 -142 -118 -104Z" fill="{c-}"/>
<path d="M-118 -124C-60 -162 60 -162 118 -124V-114C60 -152 -60 -152 -118 -114Z" fill="{c}"/>
<path d="M-108 -124V-164M-64 -144V-180M0 -152V-187M64 -144V-180M108 -124V-164" stroke="{c-}" stroke-width="8" stroke-linecap="round"/>
<path d="M-108 -164C-56 -194 56 -194 108 -164" stroke="{c+}" stroke-width="8" stroke-linecap="round" fill="none"/>
""", c="#C98F62", c2="#B8A08E", desc="jarlik ustidagi ko'prik, bog'lovchi")

prop("broken-bridge", 380, 182, """
<path d="M-190 -110H-124C-116 -84 -132 -62 -122 -36C-118 -22 -128 -10 -126 0H-190Z" fill="{c2}"/>
<path d="M190 -110H124C116 -84 132 -62 122 -36C118 -22 128 -10 126 0H190Z" fill="{c2-}"/>
<path d="M-190 -122H-124A7 7 0 0 1 -118 -112C-124 -100 -136 -108 -146 -100C-160 -92 -172 -106 -190 -98ZM190 -122H124A7 7 0 0 0 118 -112C124 -100 136 -108 146 -100C160 -92 172 -106 190 -98Z" fill="#46AB79"/>
<path d="M-138 -132H-46L-54 -122L-38 -118L-50 -108H-138ZM138 -132H44L56 -124L38 -116L52 -108H138Z" fill="{c}"/>
<path d="M-138 -116H-42L-50 -108H-138ZM138 -116H40L52 -108H138Z" fill="{c-}"/>
<path d="M-128 -130V-176M-84 -130V-174M128 -130V-176M88 -130V-174" stroke="{c-}" stroke-width="8" stroke-linecap="round"/>
<path d="M-132 -176H-84L-58 -162M132 -176H88L70 -156" stroke="{c+}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="-36" y="-78" width="44" height="13" rx="3" fill="{c}" transform="rotate(34 -14 -72)"/>
<rect x="6" y="-40" width="34" height="12" rx="3" fill="{c-}" transform="rotate(-48 23 -34)"/>
<rect x="-30" y="-24" width="24" height="10" rx="3" fill="{c}" transform="rotate(-14 -18 -19)"/>
""", c="#C98F62", c2="#B8A08E", desc="o'rtasi uzilgan ko'prik")


# --- tarmoq, diagramma ----------------------------------------------------------------------------------------

_NET = ((-92, -150), (0, -188), (96, -142), (84, -44), (-8, -18), (-96, -52))
prop("network", 236, 208, '<path d="' + "".join(f"M0 -102L{x} {y}" for x, y in _NET) + 'M-92 -150L0 -188L96 -142M84 -44L-8 -18L-96 -52" stroke="{c3}" stroke-width="7" stroke-linecap="round" fill="none"/>'
     + "".join(_ball(x, y, 18, "c2" if i % 2 else "c") for i, (x, y) in enumerate(_NET)) + _ball(0, -102, 30), c="blue", c2="coral", c3="lilac", desc="tarmoq, aloqa")


def _card(x, y, w, h, key="c", r=10, dy=6):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h + dy}" rx="{r}" fill="{{{key}-}}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{{{key}}}"/>')


prop("hierarchy", 280, 210, '<path d="M0 -160V-128M-96 -92V-112A8 8 0 0 1 -88 -120H88A8 8 0 0 1 96 -112V-92M0 -120V-92M-96 -52V-28M0 -52V-28M96 -52V-28" stroke="{c3}" stroke-width="7" stroke-linecap="round" fill="none"/>'
     + _card(-44, -210, 88, 48) + "".join(_card(x - 38, -98, 76, 38, "c2") for x in (-96, 0, 96)) + "".join(_card(x - 28, -34, 56, 28, "c3", 8) for x in (-96, 0, 96))
     + '<circle cx="-22" cy="-186" r="9" fill="#FFFFFF"/>' + _ln("M-4 -186H26", 8, "#FFFFFF") + _ln("M-112 -79H-80M-16 -79H16M80 -79H112", 7, "#FFFFFF"),
     c="violet", c2="blue", c3="#A9B4DA", desc="tashkilot tuzilmasi, daraja")

prop("venn", 200, 130, """
<circle cx="-35" cy="-65" r="65" fill="{c}"/><circle cx="35" cy="-65" r="65" fill="{c2}"/>
<path d="M0 -120A65 65 0 0 1 0 -10A65 65 0 0 1 0 -120Z" fill="{c3}"/>
<path d="M-84 -86A54 54 0 0 1 -52 -116" stroke="{c++}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M50 -117A54 54 0 0 1 85 -84" stroke="{c2++}" stroke-width="6" stroke-linecap="round" fill="none"/>
""", c="periwinkle", c2="#FF9FA8", c3="violet", desc="umumiy qism, o'xshashlik")

prop("pie-slice", 134, 126, """
<path d="M-10 -54V-108A54 54 0 1 0 44 -54Z" fill="{c2-}"/>
<path d="M-10 -60V-114A54 54 0 1 0 44 -60Z" fill="{c2}"/>
<path d="M-50 -76A44 44 0 0 1 -30 -100" stroke="{c2++}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M6 -70V-114A54 54 0 0 1 60 -70Z" fill="{c-}" transform="translate(5 0)"/>
<path d="M6 -70V-124A54 54 0 0 1 60 -70Z" fill="{c}" transform="translate(5 -2)"/>
""", c="orange", c2="blue", desc="umumiydan bir ulush, qism")

prop("dotted-circle", 116, 116, """
<circle cx="0" cy="-58" r="52" fill="{c++}" opacity=".45"/>
<circle cx="0" cy="-58" r="52" stroke="{c}" stroke-width="9" stroke-linecap="round" stroke-dasharray="14 18.7" fill="none"/>
""", c="violet", desc="bo'sh joy, yo'q narsa o'rni")

prop("dotted-box", 140, 120, """
<rect x="-65" y="-115" width="130" height="110" rx="16" fill="{c++}" opacity=".45"/>
<rect x="-65" y="-115" width="130" height="110" rx="16" stroke="{c}" stroke-width="9" stroke-linecap="round" stroke-dasharray="14 18.9" fill="none"/>
""", c="violet", desc="bo'sh joy, yo'q narsa o'rni")

prop("dotted-person", 124, 290, """
<circle cx="0" cy="-248" r="36" fill="{c++}" opacity=".45"/>
<path d="M-24 -200H24C46 -200 56 -186 56 -166V-104C56 -92 40 -92 38 -104V-20C38 0 6 0 5 -20V-84H-5V-20C-6 0 -38 0 -38 -20V-104C-40 -92 -56 -92 -56 -104V-166C-56 -186 -46 -200 -24 -200Z" fill="{c++}" opacity=".45"/>
<circle cx="0" cy="-248" r="36" stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-dasharray="10 12.6" fill="none"/>
<path d="M-24 -200H24C46 -200 56 -186 56 -166V-104C56 -92 40 -92 38 -104V-20C38 0 6 0 5 -20V-84H-5V-20C-6 0 -38 0 -38 -20V-104C-40 -92 -56 -92 -56 -104V-166C-56 -186 -46 -200 -24 -200Z" stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-dasharray="11 13" fill="none"/>
""", c="violet", desc="yo'q odam o'rni (punktir), qatnashmagan kishi")

prop("spotlight", 240, 340, """
<path d="M-22 -286L-116 -20H116L22 -286Z" fill="{c}" opacity=".32"/>
<path d="M-13 -286L-66 -20H66L13 -286Z" fill="{c}" opacity=".32"/>
<ellipse cx="0" cy="-20" rx="116" ry="20" fill="{c}" opacity=".6"/><ellipse cx="0" cy="-20" rx="70" ry="11" fill="{c++}" opacity=".8"/>
<rect x="-5" y="-340" width="10" height="24" fill="{c2-}"/><rect x="-30" y="-340" width="60" height="9" rx="4" fill="{c2-}"/>
<path d="M-16 -322H16L30 -284H-30Z" fill="{c2}" stroke="{c2}" stroke-width="6" stroke-linejoin="round"/>
<path d="M4 -322H16L30 -284H10Z" fill="{c2-}"/><rect x="-32" y="-288" width="64" height="9" rx="4" fill="{c++}"/>
""", c="yellow", c2="charcoal", desc="projektor nuri; ichiga odam/buyum qo'ying (o'lcham kattaroq bo'lsa scale)")

prop("magnifier-dot", 120, 126, """
<path d="M22 -42L48 -13" stroke="{c-}" stroke-width="20" stroke-linecap="round"/><path d="M20 -47L46 -18" stroke="{c}" stroke-width="16" stroke-linecap="round"/>
<path d="M14 -52L22 -43" stroke="#8A86A3" stroke-width="12"/>
<circle cx="-14" cy="-80" r="42" fill="#DDF1FD"/><circle cx="-14" cy="-80" r="40" stroke="{c2}" stroke-width="10" fill="none"/>
<path d="M20 -101A40 40 0 0 1 -34 -45" stroke="{c2-}" stroke-width="10" fill="none"/>
<path d="M-42 -88A29 29 0 0 1 -24 -107" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" fill="none"/>
""" + _ball(-10, -76, 11, "c3"), hold=(38, -27), c="wood", c2="charcoal", c3="red", desc="mayda narsani izlash, aniqlash")


# --- o'lcham, tartib, shakllar --------------------------------------------------------------------------------

def _bar(x, h, w, key="c"):
    return (f'<rect x="{x}" y="-{h}" width="{w}" height="{h}" rx="7" fill="{{{key}}}"/><path d="M{x + w * .62:.0f} -{h}H{x + w - 7}A7 7 0 0 1 {x + w} -{h - 7}V-7A7 7 0 0 1 {x + w - 7} 0H{x + w * .62:.0f}Z" fill="{{{key}-}}"/>'
            f'<rect x="{x + 6}" y="-{h - 7}" width="5" height="{max(8, round(h * .4))}" rx="2" fill="{{{key}++}}" opacity=".8"/>')


prop("bars-growing", 200, 202, _mv(_bar(-104, 44, 40) + _bar(-52, 74, 40) + _bar(0, 108, 40) + _bar(52, 148, 40)
     + _deep(_ln("M-100 -88C-50 -98 0 -124 50 -176", 10) + _head(52, -178, -47, 24, 5), "c2", 4), 6, 0), c="blue", c2="orange", desc="o'sish, ko'payish")

prop("big-small-circles", 190, 124, _ball(-33, -62, 62) + _ball(72, -22, 22, "c2"), c="violet", c2="orange", desc="katta va kichik")

prop("nested-boxes", 180, 180, """
<rect x="-90" y="-180" width="180" height="180" rx="22" fill="{c-}"/><rect x="-90" y="-180" width="180" height="172" rx="22" fill="{c}"/>
<rect x="-70" y="-160" width="140" height="132" rx="16" fill="{c--}"/>
<rect x="-60" y="-144" width="120" height="116" rx="14" fill="{c2-}"/><rect x="-60" y="-144" width="120" height="109" rx="14" fill="{c2}"/>
<rect x="-44" y="-128" width="88" height="78" rx="10" fill="{c2--}"/>
<rect x="-36" y="-114" width="72" height="64" rx="10" fill="{c3-}"/><rect x="-36" y="-114" width="72" height="57" rx="10" fill="{c3}"/>
<path d="M-24 -102H4M-46 -134H-10M-74 -169H-30" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".6"/>
""", c="blue", c2="teal", c3="yellow", desc="bir-birining ichidagi qutilar (tepadan): ichida, qism")

prop("odd-one-out", 290, 74, "".join(_ball(x, -24, 24) for x in (-120, -60, 60, 120)) + _ball(0, -46, 26, "c2"), c="periwinkle", c2="orange",
     desc="bittasi boshqacha, istisno")

prop("row-of-dots", 280, 40, "".join(_ball(x, -20, 20) for x in (-120, -60, 0, 60, 120)), c="periwinkle", desc="bir xil doiralar qatori")

prop("half-circle", 108, 108, """
<circle cx="0" cy="-54" r="54" fill="{c}"/><circle cx="0" cy="-54" r="44" fill="#FFFFFF"/>
<path d="M0 -98A44 44 0 0 0 0 -10Z" fill="{c}"/>
<path d="M27 -101A54 54 0 0 1 -27 -7L-22 -16A44 44 0 0 0 22 -92Z" fill="{c-}"/>
<path d="M-32 -66A36 36 0 0 1 -16 -86" stroke="{c++}" stroke-width="6" stroke-linecap="round" fill="none"/>
""", c="violet", desc="yarmi to'la doira: yarim")

prop("circle-full", 108, 108, _ball(0, -54, 54), c="violet", desc="to'la doira")

prop("circle-empty", 108, 108, """
<circle cx="0" cy="-54" r="48" stroke="{c}" stroke-width="12" fill="#FFFFFF" fill-opacity=".45"/>
<path d="M24 -96A48 48 0 0 1 -24 -12" stroke="{c-}" stroke-width="12" fill="none"/>
""", c="violet", desc="bo'sh doira")

prop("square", 104, 104, _card(-52, -104, 104, 97, "c", 14, 7) + _ln("M-38 -91H-4", 6, "{c++}", ' opacity=".7"'), c="blue")

prop("triangle", 116, 104, _deep(_poly([(0, -92), (49, -15), (-49, -15)], 16)) + _ln("M-39 -26L-6 -78", 6, "{c++}", ' opacity=".7"'), c="orange")

prop("cube", 110, 122, """
<path d="M0 -122L53 -92L0 -62L-53 -92Z" fill="{c+}" stroke="{c+}" stroke-width="3" stroke-linejoin="round"/>
<path d="M-53 -90L0 -60V-1L-53 -31Z" fill="{c}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>
<path d="M53 -90L0 -60V-1L53 -31Z" fill="{c-}" stroke="{c-}" stroke-width="3" stroke-linejoin="round"/>
<path d="M-28 -92L0 -108" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".6"/>
""", c="teal")

prop("sphere", 110, 114, """
<ellipse cx="0" cy="-6" rx="40" ry="6" fill="#2B1F5C" opacity=".14"/>
<circle cx="0" cy="-60" r="54" fill="{c-}"/><circle cx="-7" cy="-66" r="46" fill="{c}"/>
<circle cx="-15" cy="-75" r="28" fill="{c+}" opacity=".6"/><ellipse cx="-21" cy="-85" rx="12" ry="8" fill="#FFFFFF" opacity=".75" transform="rotate(-35 -21 -85)"/>
""", c="coral")

prop("cylinder", 96, 124, """
<path d="M-48 -106V-18C-48 6 48 6 48 -18V-106Z" fill="{c}"/>
<path d="M18 -90V-2C36 -5 48 -10 48 -18V-106Z" fill="{c-}"/><rect x="-36" y="-84" width="9" height="66" rx="4" fill="{c++}" opacity=".7"/>
<ellipse cx="0" cy="-106" rx="48" ry="17" fill="{c+}"/>
""", c="green")

prop("layers", 170, 134, """
<path d="M0 -76L82 -40L0 -4L-82 -40Z" fill="{c3-}" stroke="{c3-}" stroke-width="6" stroke-linejoin="round" transform="translate(0 1)"/>
<path d="M0 -76L82 -40L0 -4L-82 -40Z" fill="{c3}" stroke="{c3}" stroke-width="6" stroke-linejoin="round" transform="translate(0 -5)"/>
<path d="M0 -76L82 -40L0 -4L-82 -40Z" fill="{c2-}" stroke="{c2-}" stroke-width="6" stroke-linejoin="round" transform="translate(0 -26)"/>
<path d="M0 -76L82 -40L0 -4L-82 -40Z" fill="{c2}" stroke="{c2}" stroke-width="6" stroke-linejoin="round" transform="translate(0 -32)"/>
<path d="M0 -76L82 -40L0 -4L-82 -40Z" fill="{c-}" stroke="{c-}" stroke-width="6" stroke-linejoin="round" transform="translate(0 -49)"/>
<path d="M0 -76L82 -40L0 -4L-82 -40Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round" transform="translate(0 -55)"/>
<path d="M-54 -96L-4 -118" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
""", c="violet", c2="blue", c3="teal", desc="qatlamlar, ustma-ust")

prop("line-straight", 250, 20, _deep(_ln("M-118 -12H118", 12), dy=4) + _ln("M-114 -15H40", 3, "{c+}"), c="blue")
prop("line-curvy", 250, 62, _deep(_ln("M-118 -32C-98 -62 -78 -62 -59 -32S-20 -2 0 -32S40 -62 59 -32S98 -2 118 -32", 12), dy=3), c="blue")
prop("line-dotted", 250, 20, _deep(_ln("M-118 -12H118", 12, extra=' stroke-dasharray="0.1 23.4"'), dy=4), c="blue")


# --- vaqt, taqvim, holat --------------------------------------------------------------------------------------

prop("timeline", 330, 130, _deep(_ln("M-156 -62H136", 9) + _head(138, -62, 0, 20, 5), "c3", 4)
     + '<path d="M-112 -62V-92M-38 -62V-32M36 -62V-92M106 -62V-32" stroke="{c3-}" stroke-width="5"/>'
     + "".join(_card(x - 30, y, 60, 30, k, 7, 4) + _ln(f"M{x - 18} {y + 11}H{x + 18}M{x - 18} {y + 20}H{x + 4}", 4, "#FFFFFF") for x, y, k in ((-112, -128, "c"), (-38, -36, "c2"), (36, -128, "c"), (106, -36, "c2")))
     + "".join(f'<circle cx="{x}" cy="-61" r="12" fill="#FFFFFF"/><circle cx="{x}" cy="-61" r="7" fill="{{{k}}}"/>' for x, k in ((-112, "c"), (-38, "c2"), (36, "c"), (106, "c2"))),
     c="violet", c2="coral", c3="#A9B4DA", desc="vaqt chizig'i, tarix, voqealar ketma-ketligi")

_CAL = """
<rect x="-62" y="-118" width="124" height="118" rx="14" fill="#D5D2E6"/><rect x="-62" y="-118" width="124" height="112" rx="14" fill="{c2}"/>
<path d="M-48 -122H48A14 14 0 0 1 62 -108V-88H-62V-108A14 14 0 0 1 -48 -122Z" fill="{c}"/><path d="M-62 -94H62V-86H-62Z" fill="{c-}"/>
<rect x="-38" y="-134" width="10" height="26" rx="5" fill="{c--}"/><rect x="28" y="-134" width="10" height="26" rx="5" fill="{c--}"/>
"""


def _cells(skip=(), n=4, fill="#DAD6EC"):
    return "".join(f'<rect x="{-50 + i * 26}" y="{-77 + j * 23}" width="20" height="16" rx="4" fill="{fill}"/>' for j in range(3) for i in range(n) if (i, j) not in skip)


prop("calendar-day", 128, 136, _CAL + _cells(((2, 1),)) + '<rect x="-3" y="-60" width="30" height="28" rx="8" fill="{c3-}"/><rect x="-3" y="-61" width="30" height="26" rx="8" fill="{c3}"/>' + _star(12, -48, 7, "c2", deep=False),
     c="red", c2="white", c3="orange", desc="taqvimda belgilangan bir kun")

prop("calendar-check", 128, 136, _CAL + _cells(((3, 2), (2, 2), (3, 1))) + _ball(32, -26, 26, "c3", False) + _tick(32, -26, 13),
     c="blue", c2="white", c3="green", desc="rejalashtirilgan kun, bajarildi")

prop("start-line", 360, 210, """
<path d="M-180 0L-108 -150H108L180 0Z" fill="{c}"/><path d="M180 0L108 -150H66L110 0Z" fill="{c-}"/>
<path d="M-60 0L-36 -150M60 0L36 -150" stroke="#FFFFFF" stroke-width="5" opacity=".8"/>
<path d="M-176 0L-106 -150M176 0L106 -150" stroke="#FFFFFF" stroke-width="7"/>
<path d="M-160 -42L-150 -62H150L160 -42Z" fill="#FFFFFF"/>
<path d="M-102 -84L-90 -100L-78 -84M-12 -84L0 -100L12 -84M78 -84L90 -100L102 -84" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="150" y="-208" width="7" height="160" rx="3" fill="#7A4D33"/>
<path d="M152 -204C130 -214 112 -194 84 -202V-150C112 -142 130 -162 152 -152Z" fill="{c2}"/>
<path d="M152 -170C130 -180 112 -160 84 -168V-150C112 -142 130 -162 152 -152Z" fill="{c2-}"/>
""", c="#E08A6B", c2="green", desc="yugurish yo'lagidagi start chizig'i, yashil bayroq")


def _checks(x, y, s, nx, ny, fill="#35314F"):
    return '<path d="' + "".join(f"M{x + i * s} {y + j * s}h{s}v{s}h-{s}Z" for j in range(ny) for i in range(nx) if (i + j) % 2 == 0) + f'" fill="{fill}"/>'


prop("finish-line", 360, 290, '<path d="M-180 0L-122 -110H122L180 0Z" fill="{c}"/><path d="M180 0L122 -110H80L112 0Z" fill="{c-}"/><path d="M-58 0L-40 -110M58 0L40 -110" stroke="#FFFFFF" stroke-width="5" opacity=".8"/>'
     '<path d="M-166 -26H166L154 -50H-154Z" fill="#FFFFFF"/><path d="' + "".join(f"M{-166 + i * 332 / 14:.0f} -26H{-166 + (i + 1) * 332 / 14:.0f}L{-160 + (i + 1) * 320 / 14:.0f} -38H{-160 + i * 320 / 14:.0f}Z" if i % 2 == 0 else f"M{-160 + i * 320 / 14:.0f} -38H{-160 + (i + 1) * 320 / 14:.0f}L{-154 + (i + 1) * 308 / 14:.0f} -50H{-154 + i * 308 / 14:.0f}Z" for i in range(14)) + '" fill="#35314F"/>'
     '<rect x="-150" y="-280" width="14" height="250" rx="6" fill="{c2}"/><rect x="136" y="-280" width="14" height="250" rx="6" fill="{c2-}"/>'
     '<rect x="-143" y="-272" width="286" height="66" rx="4" fill="#FFFFFF"/>' + _checks(-143, -272, 22, 13, 3) + '<circle cx="-143" cy="-282" r="10" fill="#F2B632"/><circle cx="143" cy="-282" r="10" fill="#F2B632"/>',
     c="#E08A6B", c2="red", desc="marra: katakli bayroqli darvoza")


def _progress(w):
    return ('<rect x="-120" y="-44" width="240" height="44" rx="22" fill="{c2-}"/><rect x="-120" y="-44" width="240" height="40" rx="20" fill="{c2}"/>'
            f'<rect x="-112" y="-36" width="{w}" height="25" rx="12" fill="{{c-}}"/><rect x="-112" y="-36" width="{w}" height="21" rx="10" fill="{{c}}"/>' + _ln(f"M-100 -30H{w - 130}", 4, "{c++}", ' opacity=".8"'))


prop("progress-bar-half", 240, 44, _progress(112), c="green", c2="silver", desc="yarmi bajarilgan")
prop("progress-bar-full", 240, 44, _progress(224), c="green", c2="silver", desc="to'liq bajarilgan")

_BAT = ('<rect x="62" y="-50" width="14" height="26" rx="5" fill="{c2-}"/><rect x="-74" y="-74" width="140" height="74" rx="16" fill="{c2-}"/><rect x="-74" y="-74" width="140" height="69" rx="16" fill="{c2}"/>'
        '<rect x="-63" y="-63" width="118" height="48" rx="8" fill="#FFFFFF"/>')

prop("battery-half", 152, 74, _BAT + "".join(f'<rect x="{x}" y="-57" width="22" height="36" rx="5" fill="{{c}}"/><rect x="{x + 14}" y="-57" width="8" height="36" rx="4" fill="{{c-}}"/>' for x in (-57, -31)),
     c="amber", c2="charcoal", desc="yarim quvvatli batareya")
prop("battery-empty", 152, 74, _BAT + '<rect x="-57" y="-57" width="10" height="36" rx="5" fill="{c}"/>' + _ln("M4 -53L-10 -37H12L0 -23", 6, "{c}"),
     c="red", c2="charcoal", desc="quvvati tugagan batareya, charchoq")

prop("no-sign", 120, 124, _deep('<circle cx="0" cy="-64" r="51" stroke="KK" stroke-width="16" fill="none"/>' + _ln("M-35 -99L35 -29", 16)) + _ln(_arc(0, -64, 53, 195, 250), 5, "{c+}"), c="red",
     desc="taqiq belgisi, ichi shaffof: ostiga buyum qo'ying")

prop("warning", 134, 120, _deep(_poly([(0, -104), (55, -16), (-55, -16)], 20)) + _poly([(-7, -80), (7, -80), (4, -48), (-4, -48)], 6, "{c2}") + '<circle cx="0" cy="-28" r="8" fill="{c2}"/>'
     + _ln("M-50 -26L-9 -92", 5, "{c++}", ' opacity=".8"'), c="yellow", c2="black", desc="ogohlantirish, xavf")

prop("recycle", 136, 130, "".join(f'<g transform="rotate({a} 0 -56)"><path d="M-24 -82L-11 -104Q0 -118 11 -104L19 -90" stroke="{{{k}}}" stroke-width="22" stroke-linejoin="round" fill="none"/>' + _head(17, -93, 60, 27, 5, "{" + k + "}") + "</g>"
     for a, k in ((0, "c"), (120, "c-"), (240, "c+"))), c="green", desc="qayta ishlash")

_SPK = '<path d="M-60 -72H-40L-8 -98A5 5 0 0 1 0 -94V-16A5 5 0 0 1 -8 -12L-40 -38H-60A6 6 0 0 1 -66 -44V-66A6 6 0 0 1 -60 -72Z" fill="{c}"/><path d="M-66 -55H0V-16A5 5 0 0 1 -8 -12L-40 -38H-60A6 6 0 0 1 -66 -44Z" fill="{c-}"/>'

prop("sound-waves", 140, 112, _SPK + _ln(_arc(0, -55, 24, -42, 42) + _arc(0, -55, 43, -44, 44) + _arc(0, -55, 62, -46, 46), 10, "{c2}"), c="navy", c2="sky", desc="ovoz, tovush to'lqinlari")
prop("sound-off", 140, 112, _SPK + _x(38, -53, 17, "{c2-}", 13) + _x(38, -56, 17, "{c2}", 13), c="navy", c2="red", desc="ovozsiz, jim")

prop("cursor", 76, 106, _mv("""
<path d="M-32 -98L32 -44L6 -40L22 -10L4 -2L-10 -32L-30 -14Z" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="10" stroke-linejoin="round"/>
<path d="M-32 -98L32 -44L6 -40L22 -10L4 -2L-10 -32L-30 -14Z" fill="{c}" transform="translate(0 -2)"/>
<path d="M-32 -98L32 -44L6 -40L22 -10L13 -6L-6 -46Z" fill="{c-}" transform="translate(0 -2)"/>
""", 0, -3), c="violet", desc="kompyuter ko'rsatkichi, tanlash, bosish")

prop("eye-crossed", 150, 110, """
<path d="M-70 -55C-38 -98 38 -98 70 -55C38 -12 -38 -12 -70 -55Z" fill="#FFFFFF"/>
<path d="M-70 -55C-38 -98 38 -98 70 -55C38 -86 -38 -86 -70 -55Z" fill="{c-}"/>
<circle cx="0" cy="-54" r="25" fill="{c}"/><circle cx="0" cy="-54" r="13" fill="#35314F"/><circle cx="-7" cy="-62" r="5" fill="#FFFFFF"/>
<path d="M-50 -14L50 -98" stroke="#FFFFFF" stroke-width="23" stroke-linecap="round"/>
""" + _deep(_ln("M-52 -13L52 -101", 12), "c2", 5), c="blue", c2="red", desc="ko'rinmaydi, yashirin")


# --- soatlar --------------------------------------------------------------------------------------------------

def _hand(cx, cy, a, n, w, fill="#35314F"):
    t = math.radians(a - 90)
    return f'<path d="M{cx} {cy}L{cx + n * math.cos(t):.0f} {cy + n * math.sin(t):.0f}" stroke="{fill}" stroke-width="{w}" stroke-linecap="round"/>'


def _wedge(cx, cy, r, a1, a2, fill):
    p = [(cx + r * math.cos(math.radians(a - 90)), cy + r * math.sin(math.radians(a - 90))) for a in (a1, a2)]
    return f'<path d="M{cx} {cy}L{p[0][0]:.0f} {p[0][1]:.0f}A{r} {r} 0 {int(a2 - a1 > 180)} 1 {p[1][0]:.0f} {p[1][1]:.0f}Z" fill="{fill}"/>'


def _clock(cx, cy, r, h, m, extra=""):
    ticks = "".join(f"M{cx + (r - 17) * math.cos(math.radians(a)):.0f} {cy + (r - 17) * math.sin(math.radians(a)):.0f}L{cx + (r - 13) * math.cos(math.radians(a)):.0f} {cy + (r - 13) * math.sin(math.radians(a)):.0f}" for a in range(0, 360, 30))
    return (_ball(cx, cy, r, hi=False) + f'<circle cx="{cx}" cy="{cy}" r="{r - 9}" fill="{{c2}}"/>' + extra + _ln(ticks, 4, "#A9A9BD")
            + _hand(cx, cy, h, round(r * .42), 8) + _hand(cx, cy, m, round(r * .64), 6) + f'<circle cx="{cx}" cy="{cy}" r="6" fill="{{c}}"/>')


prop("clock-early", 134, 126, _clock(-5, -64, 60, 265, 300, _wedge(-5, -64, 51, 300, 360, "{c3+}") + '<path d="M-5 -124V-104" stroke="{c3}" stroke-width="8"/>') + _ball(43, -24, 23, "c3", False) + _tick(43, -24, 11),
     c="blue", c2="white", c3="green", desc="belgilangan vaqtdan erta: strelka chiziqqa yetmagan")

prop("clock-late", 134, 126, _clock(-5, -64, 60, 276, 72, _wedge(-5, -64, 51, 0, 72, "{c3+}") + '<path d="M-5 -124V-104" stroke="{c3}" stroke-width="8"/>') + _ball(43, -24, 23, "c3", False)
     + _ln("M43 -36V-24", 8, "#FFFFFF") + '<circle cx="43" cy="-12" r="4" fill="#FFFFFF"/>', c="navy", c2="white", c3="red", desc="kechikish: strelka belgilangan vaqtdan o'tib ketgan")

prop("clock-half", 122, 122, _clock(0, -61, 61, 105, 180, _wedge(0, -61, 52, 0, 180, "{c3}")), c="violet", c2="white", c3="#D9D0FB", desc="yarim soat, o'ttiz daqiqa")

prop("clock-arrow", 160, 160, _deep(_ln(_arc(0, -80, 66, -135, 145), 13) + _head(-54, -42, 243, 25), "c3", 4)
     + _clock(0, -80, 49, 300, 60), c="blue", c2="white", c3="orange", desc="vaqt o'tishi, davomiylik")

prop("day-night", 210, 210, """
<path d="M0 -210A105 105 0 0 0 0 0Z" fill="{c}"/><path d="M0 -210A105 105 0 0 1 0 0Z" fill="{c2}"/>
<path d="M-60 -168V-180M-60 -96V-84M-96 -132H-84M-36 -132H-24M-85 -157L-77 -149M-43 -115L-35 -107M-85 -107L-77 -115M-43 -149L-35 -157" stroke="#FFB347" stroke-width="6" stroke-linecap="round" transform="translate(8 0)"/>
<circle cx="-52" cy="-132" r="21" fill="#FFD25E"/>
<path d="M56 -166A28 28 0 1 0 82 -128A24 24 0 0 1 56 -166Z" fill="#FFF1D6"/>
<circle cx="24" cy="-176" r="3" fill="#FFFFFF"/><circle cx="20" cy="-116" r="3" fill="#FFFFFF"/><circle cx="84" cy="-92" r="3" fill="#FFFFFF"/><circle cx="36" cy="-90" r="2" fill="#FFFFFF"/>
<path d="M0 -58C-30 -76 -60 -72 -97 -66A105 105 0 0 0 0 0Z" fill="#7CC68D"/><path d="M0 -58C30 -44 60 -52 99 -70A105 105 0 0 1 0 0Z" fill="#2D5A63"/>
<path d="M0 -26C-26 -40 -54 -36 -84 -42A105 105 0 0 0 0 0Z" fill="#5BB276"/><path d="M0 -26C28 -16 56 -24 86 -44A105 105 0 0 1 0 0Z" fill="#23474F"/>
""", c="sky", c2="navy", desc="kun va tun")


def _season(x, y, bg, ground, crown, extra):
    return (f'<rect x="{x}" y="{y}" width="106" height="106" rx="16" fill="{bg}"/><path d="M{x} {y + 82}C{x + 30} {y + 74} {x + 70} {y + 74} {x + 106} {y + 82}V{y + 90}A16 16 0 0 1 {x + 90} {y + 106}H{x + 16}A16 16 0 0 1 {x} {y + 90}Z" fill="{ground}"/>'
            f'<path d="M{x + 53} {y + 88}V{y + 46}M{x + 53} {y + 64}L{x + 38} {y + 48}M{x + 53} {y + 58}L{x + 68} {y + 42}" stroke="#7A4D33" stroke-width="7" stroke-linecap="round"/>' + crown.replace("X", str(x)) + extra)


def _crown(x, y, a, b):
    return f'<circle cx="{x + 38}" cy="{y + 48}" r="19" fill="{b}"/><circle cx="{x + 69}" cy="{y + 47}" r="18" fill="{b}"/><circle cx="{x + 53}" cy="{y + 34}" r="23" fill="{a}"/>'


prop("seasons-four", 220, 220, _season(-110, -220, "#DDF1FD", "#A3D5B3", _crown(-110, -220, "#F9B8CF", "#F59CBB"), '<circle cx="-92" cy="-136" r="4" fill="#F59CBB"/><circle cx="-24" cy="-142" r="4" fill="#F59CBB"/><circle cx="-34" cy="-130" r="3" fill="#FFFFFF"/>')
     + _season(4, -220, "#9FD3F5", "#7CC68D", _crown(4, -220, "#46AB79", "#37906B"), '<circle cx="96" cy="-206" r="12" fill="#FFD25E"/>')
     + _season(-110, -106, "#FFE7C7", "#E3B878", _crown(-110, -106, "#FFA24A", "#E8794F"), '<ellipse cx="-90" cy="-26" rx="6" ry="3" fill="#E8794F"/><ellipse cx="-26" cy="-30" rx="6" ry="3" fill="#FFA24A"/><ellipse cx="-22" cy="-54" rx="5" ry="3" fill="#E8794F" transform="rotate(40 -22 -54)"/>')
     + _season(4, -106, "#8FA9DC", "#FFFFFF", "", '<path d="M36 -60L42 -62M66 -68L74 -66M52 -64H62" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#FFFFFF"/>' for x, y in ((20, -88), (40, -80), (76, -90), (98, -76), (88, -48), (22, -44)))),
     desc="to'rt fasl: bahor, yoz, kuz, qish")


# --- tugun, muz, tosh, uyum -----------------------------------------------------------------------------------

def _rope(d, key="c", w=20):
    return _ln(d, w + 5, "{" + key + "--}") + _ln(d, w, "{" + key + "}") + _ln(d, round(w * .3), "{" + key + "+}", ' stroke-dasharray="2 13"')


prop("knot", 270, 110, _rope("M-122 -50C-90 -40 -62 -30 -34 -32") + _rope("M122 -58C90 -68 62 -78 34 -76")
     + _rope("M-38 -34C6 -22 50 -40 42 -70C34 -96 -6 -98 -14 -74") + _rope("M38 -74C-6 -86 -52 -70 -44 -40C-36 -10 6 -10 14 -34") + _rope("M-14 -78C-14 -60 14 -48 14 -30"),
     c="#D9A05B", desc="arqon tuguni: bog'langan, qiyin masala")

_TANGLE = "M42 -66C49 -56 75 -21 78 -12C80 -3 70 -7 55 -18C40 -29 15 -55 -4 -72C-23 -89 -39 -106 -47 -111C-55 -115 -53 -108 -47 -98C-42 -89 -30 -70 -18 -58C-7 -46 4 -36 13 -34C23 -31 29 -37 33 -44C37 -52 39 -66 35 -76C30 -86 21 -97 8 -99C-6 -101 -25 -98 -39 -88C-54 -79 -68 -61 -70 -48C-72 -36 -64 -20 -49 -18C-34 -17 -8 -24 13 -39C34 -53 54 -80 64 -96C73 -112 70 -127 62 -127C54 -126 35 -110 20 -92C5 -74 -11 -44 -21 -29C-32 -14 -35 -5 -36 -9"

prop("tangle", 176, 136, _ln(_TANGLE, 13, "{c-}") + _ln(_TANGLE, 8, "{c}") + _ln("M-38 -12C-38 -12 -34 -32 -27 -49C-21 -65 -13 -89 -2 -99C9 -110 22 -112 32 -107C42 -103 53 -86 54 -74C54 -62 49 -47 36 -40C23 -34 0 -33 -20 -37C-39 -41 -61 -52 -71 -63C-80 -73 -79 -87 -70 -93", 13, "{c2-}")
     + _ln("M-38 -12C-38 -12 -34 -32 -27 -49C-21 -65 -13 -89 -2 -99C9 -110 22 -112 32 -107C42 -103 53 -86 54 -74C54 -62 49 -47 36 -40C23 -34 0 -33 -20 -37C-39 -41 -61 -52 -71 -63C-80 -73 -79 -87 -70 -93", 8, "{c2}"),
     c="violet", c2="coral", desc="chalkashgan ip: chalkashlik, tartibsizlik")

_TL = "M31 0C36 8 55 36 57 43C59 50 52 46 43 37C33 28 16 7 4 -5C-8 -18 -18 -29 -24 -32C-30 -35 -29 -28 -28 -21C-27 -14 -23 -1 -18 7C-12 15 -7 23 2 25C10 26 20 24 29 17C37 10 47 -3 47 -12C48 -22 43 -35 33 -37C22 -38 3 -33 -11 -22C-25 -11 -40 11 -46 24C-52 38 -50 50 -44 50C-39 49 -27 34 -17 20C-7 5 2 -19 9 -30C16 -41 20 -45 23 -42C27 -38 29 -22 27 -10C25 2 22 16 13 23C4 30 -9 29 -21 26C-33 22 -48 12 -53 3C-58 -5 -58 -16 -50 -21C-42 -26 -26 -29 -12 -26C2 -22 20 -8 44 -8H224"

prop("tangle-to-line", 318, 112, '<g transform="translate(-97 -58)">' + _deep(_ln(_TL, 8) + _head(224, -8, 0, 26, 6), dy=4) + "</g>", c="violet", desc="chalkashlikdan aniqlikka: soddalashtirish, yechish")

prop("iceberg-whole", 320, 320, """
<path d="M-160 -210H160V-20A20 20 0 0 1 140 0H-140A20 20 0 0 1 -160 -20Z" fill="{c2}"/>
<path d="M-160 -90H160V-20A20 20 0 0 1 140 0H-140A20 20 0 0 1 -160 -20Z" fill="{c2-}"/>
<path d="M-108 -206H112L128 -160L92 -100L58 -64L18 -22L-26 -50L-70 -84L-122 -148Z" fill="{c2+}"/>
<path d="M20 -206H112L128 -160L92 -100L58 -64L18 -22L-4 -96L34 -140Z" fill="{c2-}" opacity=".35"/>
<path d="M-108 -206L-122 -148L-70 -84L-54 -140L-20 -170Z" fill="{c2++}" opacity=".7"/>
<path d="M-76 -206L-58 -252L-30 -266L-8 -314L22 -290L38 -248L66 -234L84 -206Z" fill="{c}"/>
<path d="M-8 -314L22 -290L38 -248L66 -234L84 -206H18L30 -238L4 -262Z" fill="{c--}" opacity=".45"/>
<path d="M-160 -204C-140 -216 -120 -216 -100 -204S-60 -192 -40 -204S0 -216 20 -204S60 -192 80 -204S130 -216 160 -204V-190H-160Z" fill="{c2}" opacity=".75"/>
<path d="M-140 -178H-122M134 -186H150M-146 -60H-120M112 -40H140" stroke="{c2++}" stroke-width="5" stroke-linecap="round"/>
""", c="#F4FAFF", c2="#5FA9E6", desc="suv ostida katta qismi bilan aysberg: yashirin sabab")

prop("tip", 280, 150, """
<path d="M-92 -26L-70 -78L-36 -92L-8 -148L28 -120L46 -74L78 -58L98 -26Z" fill="{c}"/>
<path d="M-8 -148L28 -120L46 -74L78 -58L98 -26H20L36 -66L6 -92Z" fill="{c--}" opacity=".45"/>
<path d="M-70 -78L-36 -92L-46 -62L-60 -44Z" fill="{c-}" opacity=".5"/>
<path d="M-140 -24C-120 -38 -100 -38 -80 -26S-40 -14 -20 -26S20 -38 40 -26S80 -14 100 -26S130 -34 140 -26V-12A12 12 0 0 1 128 0H-128A12 12 0 0 1 -140 -12Z" fill="{c2}"/>
<path d="M-140 -14C-100 -20 -60 -4 0 -12S100 -4 140 -14V-12A12 12 0 0 1 128 0H-128A12 12 0 0 1 -140 -12Z" fill="{c2-}"/>
<path d="M-118 -20H-96M-6 -18H18M104 -18H122" stroke="{c2++}" stroke-width="4" stroke-linecap="round"/>
""", c="#F4FAFF", c2="#5FA9E6", desc="aysbergning suv ustidagi uchi: faqat bir qismi ko'rinadi")


def _stone(x, y, rx, ry, key):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{{{key}-}}"/><ellipse cx="{x - rx * .05:.0f}" cy="{y - ry * .16:.0f}" rx="{rx * .93:.0f}" ry="{ry * .82:.0f}" fill="{{{key}}}"/>'
            f'<ellipse cx="{x - rx * .4:.0f}" cy="{y - ry * .5:.0f}" rx="{rx * .28:.0f}" ry="{max(2, round(ry * .16))}" fill="{{{key}++}}" opacity=".8" transform="rotate(-8 {x - rx * .4:.0f} {y - ry * .5:.0f})"/>')


prop("balance-stones", 150, 184, _stone(0, -22, 74, 22, "c") + _stone(6, -60, 54, 18, "c2") + _stone(-6, -92, 42, 16, "c3") + _stone(4, -121, 31, 14, "c") + _stone(-2, -146, 21, 12, "c2") + _stone(2, -169, 12, 11, "c3"),
     shadow=1, c="#8E8BA8", c2="#C2B5A6", c3="#7FA9A5", desc="muvozanat, xotirjamlik")

prop("pile-many", 214, 144, "".join(_ball(round((i - (n - 1) / 2) * 42 + (j % 2) * 3 - 1), -21 - j * 33, 21, ("c", "c2", "c3")[(i * 2 + j) % 3], hi=(i + j) % 2 == 0) for j, n in enumerate((5, 4, 3, 1)) for i in range(n)),
     shadow=1, c="violet", c2="coral", c3="yellow", desc="katta uyum: ko'p")
prop("pile-few", 92, 46, _mv(_ball(-32, -21, 21, "c") + _ball(14, -21, 21, "c2"), 9, 0), shadow=1, c="violet", c2="coral", desc="oz: ikkitagina")

prop("target-far", 330, 200, """
<ellipse cx="110" cy="-50" rx="54" ry="10" fill="#A3D5B3"/><path d="M96 -100L74 -52M124 -100L146 -52" stroke="#7A4D33" stroke-width="9" stroke-linecap="round"/>
<circle cx="116" cy="-148" r="46" fill="{c-}"/><circle cx="110" cy="-150" r="46" fill="{c}"/><circle cx="110" cy="-150" r="34" fill="#FFFFFF"/><circle cx="110" cy="-150" r="22" fill="{c}"/><circle cx="110" cy="-150" r="10" fill="#FFFFFF"/>
<path d="M-140 -58C-124 -140 -40 -186 34 -162" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-dasharray="1 23" fill="none"/>
""" + _ball(-142, -28, 22, "c2") + _head(42, -160, 18, 18, 4, "{c2}"), c="red", c2="blue", desc="uzoqdagi nishon: maqsad, kelajak")


# --- narvon, kalit, eshik, mukofot ----------------------------------------------------------------------------

def _rung(x1, y1, x2, y2):
    return f'<path d="M{x1} {y1 + 3}L{x2} {y2 + 3}" stroke="{{c--}}" stroke-width="10" stroke-linecap="round"/><path d="M{x1} {y1}L{x2} {y2}" stroke="{{c+}}" stroke-width="9" stroke-linecap="round"/>'


prop("ladder-broken", 100, 280, _rung(-38, -248, 38, -248) + _rung(-38, -206, 38, -206) + _rung(-38, -164, -12, -152) + _rung(38, -164, 18, -146) + _rung(-38, -122, -22, -110) + _rung(-38, -80, 38, -80) + _rung(-38, -38, 38, -38)
     + '<rect x="-48" y="-280" width="15" height="280" rx="6" fill="{c}"/><path d="M33 -274A6 6 0 0 1 39 -280H42A6 6 0 0 1 48 -274V-130L42 -122L40 -134L33 -124Z" fill="{c-}"/><path d="M33 -108L38 -118L42 -106L48 -114V-6A6 6 0 0 1 42 0H39A6 6 0 0 1 33 -6Z" fill="{c-}"/>'
     '<rect x="-44" y="-272" width="4" height="120" rx="2" fill="{c+}"/><path d="M-4 -8L22 0L18 -10L-2 -17Z" fill="{c+}"/>', c="#C98F62", desc="pog'onalari singan narvon: xavfli, to'siq")

prop("ladder-to-star", 112, 342, _mv("".join(_rung(-w, y, w, y) for y, w in ((-30, 42), (-68, 39), (-106, 36), (-142, 33), (-176, 30), (-208, 27)))
     + '<path d="M-46 -5L-25 -232" stroke="{c}" stroke-width="13" stroke-linecap="round"/><path d="M46 -5L25 -232" stroke="{c-}" stroke-width="13" stroke-linecap="round"/>'
     + '<circle cx="0" cy="-284" r="54" fill="{c2}" opacity=".22"/>' + _star(0, -284, 42, "c2") + _ln("M-27 -291L-12 -293L-5 -308", 4, "{c2++}"), 0, -2), c="#C98F62", c2="gold", desc="yulduzga narvon: orzu, intilish")

prop("key-and-lock", 180, 126, """
<path d="M-72 -70V-88A28 28 0 0 1 -16 -88V-70" stroke="{c2}" stroke-width="14" fill="none"/><path d="M-22 -104A28 28 0 0 1 -16 -88V-70" stroke="{c2-}" stroke-width="14" fill="none"/>
<rect x="-90" y="-76" width="92" height="76" rx="14" fill="{c-}"/><rect x="-90" y="-76" width="92" height="69" rx="14" fill="{c}"/><rect x="-80" y="-67" width="40" height="6" rx="3" fill="{c++}"/>
<circle cx="-44" cy="-46" r="10" fill="#35314F"/><path d="M-48 -42H-40L-36 -20H-52Z" fill="#35314F"/>
<g transform="rotate(-62 54 -54)"><path d="M54 -54H8M20 -54V-38M34 -54V-42" stroke="{c3-}" stroke-width="11" stroke-linecap="round" transform="translate(-2 2)"/><path d="M54 -54H8M20 -54V-38M34 -54V-42" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>
<circle cx="70" cy="-54" r="19" stroke="{c3}" stroke-width="12" fill="none"/><path d="M57 -40A19 19 0 0 0 87 -46" stroke="{c3-}" stroke-width="12" fill="none"/></g>
""", c="gold", c2="silver", c3="violet", desc="qulf va kalit: yechim, ruxsat, xavfsizlik")

prop("key-hole", 90, 126, """
<rect x="-45" y="-126" width="90" height="126" rx="42" fill="{c-}"/><rect x="-45" y="-126" width="90" height="120" rx="42" fill="{c}"/>
<rect x="-35" y="-116" width="70" height="100" rx="33" fill="{c+}"/>
<path d="M8 -61A20 20 0 1 0 -8 -61L-16 -30H16Z" fill="{c2}"/><path d="M8 -61A20 20 0 0 0 6 -98A26 26 0 0 1 0 -62L6 -30H16Z" fill="#6C6888"/>
<circle cx="0" cy="-109" r="3" fill="{c--}"/><circle cx="0" cy="-22" r="3" fill="{c--}"/>
""", c="gold", c2="black", desc="kalit teshigi: sir, imkoniyat")

prop("door-in-wall", 330, 330, '<rect x="-165" y="-330" width="330" height="330" rx="10" fill="{c}"/><path d="'
     + "".join(f"M{x} {y}h50v24h-50Z" for x, y in ((-150, -308), (-92, -308), (96, -308), (-150, -244), (102, -244), (-140, -180), (96, -180), (-152, -116), (104, -116), (-138, -52), (94, -52), (30, -308), (-134, -276), (-150, -84), (110, -148)))
     + '" fill="{c-}" opacity=".55"/><rect x="-78" y="-256" width="156" height="256" rx="8" fill="#FFFFFF"/><rect x="-64" y="-242" width="128" height="242" fill="{c2-}"/><rect x="-62" y="-240" width="118" height="240" rx="4" fill="{c2}"/>'
     '<path d="M-48 -224H-10V-134H-48ZM4 -224H42V-134H4ZM-48 -116H-10V-24H-48ZM4 -116H42V-24H4Z" fill="{c2-}"/><path d="M-44 -218H-10V-134H-44ZM8 -218H42V-134H8ZM-44 -110H-10V-24H-44ZM8 -110H42V-24H8Z" fill="{c2+}"/>'
     '<circle cx="46" cy="-122" r="7" fill="#F2B632"/><rect x="-90" y="-10" width="180" height="10" rx="4" fill="{c--}"/>', c="#E3A98F", c2="teal", shadow=1, desc="g'ishtli devordagi eshik: imkoniyat, kirish")

prop("crown-star", 126, 136, """
<path d="M-52 -14L-62 -76L-30 -50L0 -92L30 -50L62 -76L52 -14Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round" transform="translate(0 2) scale(.95 1)"/>
<path d="M0 -14V-92L30 -50L62 -76L52 -14Z" fill="{c-}" opacity=".6" transform="translate(0 2) scale(.95 1)"/>
<rect x="-54" y="-20" width="108" height="20" rx="8" fill="{c-}"/><rect x="-54" y="-20" width="108" height="15" rx="7" fill="{c+}"/>
<circle cx="-58" cy="-78" r="7" fill="{c2}"/><circle cx="58" cy="-78" r="7" fill="{c2}"/><ellipse cx="0" cy="-40" rx="9" ry="11" fill="{c2}"/><circle cx="-30" cy="-34" r="6" fill="#FFFFFF"/><circle cx="30" cy="-34" r="6" fill="#FFFFFF"/>
""" + _star(0, -111, 23, "c3"), c="gold", c2="red", c3="amber", desc="yulduzli toj: eng zo'r, birinchi")

prop("ribbon-first", 114, 160, """
<path d="M-26 -70L-44 -6L-24 -18L-12 0L8 -62Z" fill="{c-}"/><path d="M26 -70L44 -6L24 -18L12 0L-8 -62Z" fill="{c--}"/>
""" + '<g fill="{c}">' + "".join(f'<circle cx="{44 * math.cos(math.radians(a)):.0f}" cy="{-106 + 42 * math.sin(math.radians(a)):.0f}" r="12"/>' for a in range(0, 360, 30)) + "</g>"
     + '<circle cx="0" cy="-106" r="42" fill="{c}"/><circle cx="0" cy="-106" r="35" fill="{c+}"/>' + _ball(0, -106, 29, "c2", False) + _star(0, -106, 17, "c3", deep=False),
     c="blue", c2="gold", c3="white", desc="birinchi o'rin rozetkasi, mukofot")

prop("medal-second", 100, 160, """
<path d="M-44 -160H-14L14 -84H-10Z" fill="{c2}"/><path d="M44 -160H14L-14 -84H10Z" fill="{c2-}"/><path d="M-34 -160H-24L4 -84H-6Z" fill="#FFFFFF" opacity=".7"/>
<rect x="-12" y="-94" width="24" height="14" rx="5" fill="{c--}"/>
""" + _ball(0, -42, 42, "c", False) + '<circle cx="0" cy="-42" r="31" fill="{c+}"/>' + _star(-14, -40, 11, "c--", deep=False) + _star(14, -40, 11, "c--", deep=False)
     + _ln(_arc(0, -42, 36, 190, 240), 4, "#FFFFFF"), hold=(0, -150), c="#C3C7DA", c2="red", desc="ikkinchi o'rin, kumush medal")

prop("ranking-list", 180, 210, _card(-90, -210, 180, 202, "c", 18, 8) + "".join(
     f'<rect x="-76" y="{y}" width="152" height="52" rx="12" fill="{{c2}}"/>' + _ball(-48, y + 26, 18, k, False) + _ln(f"M-14 {y + 26}H{w}", 13, "{" + k + "}") for y, k, w in ((-196, "c3", 60), (-135, "c4", 34), (-74, "c5", 10)))
     + _star(-48, -169, 9, "c", deep=False), c="white", c2="#F0EDFA", c3="gold", c4="#B4B9CF", c5="#CF8A5B", desc="reyting ro'yxati: birinchi, ikkinchi, uchinchi")


# --- boshqarish, saralash, ko'chirish -------------------------------------------------------------------------

prop("slider", 240, 50, '<rect x="-120" y="-34" width="240" height="18" rx="9" fill="{c2-}"/><rect x="-120" y="-34" width="240" height="14" rx="7" fill="{c2}"/><rect x="-120" y="-34" width="160" height="14" rx="7" fill="{c}"/>'
     '<circle cx="40" cy="-24" r="24" fill="{c-}"/><circle cx="40" cy="-27" r="23" fill="#FFFFFF"/><circle cx="40" cy="-27" r="10" fill="{c}"/>', hold=(40, -27), c="violet", c2="silver", desc="sozlash dastagi, daraja")

prop("volume-knob", 146, 130, _mv('<path d="' + "".join(f"M{58 * math.cos(math.radians(a)):.0f} {-68 + 58 * math.sin(math.radians(a)):.0f}L{69 * math.cos(math.radians(a)):.0f} {-68 + 69 * math.sin(math.radians(a)):.0f}" for a in range(140, 321, 26)) + '" stroke="{c}" stroke-width="8" stroke-linecap="round"/><path d="'
     + "".join(f"M{58 * math.cos(math.radians(a)):.0f} {-68 + 58 * math.sin(math.radians(a)):.0f}L{69 * math.cos(math.radians(a)):.0f} {-68 + 69 * math.sin(math.radians(a)):.0f}" for a in (348, 374, 400)) + '" stroke="#CFCBE3" stroke-width="8" stroke-linecap="round"/>'
     '<circle cx="0" cy="-62" r="46" fill="{c2--}"/><circle cx="0" cy="-68" r="46" fill="{c2}"/><circle cx="0" cy="-68" r="34" fill="{c2+}"/><path d="M17 -97A34 34 0 0 1 -17 -39A40 40 0 0 0 17 -97Z" fill="{c2}" opacity=".6"/>' + _ln("M14 -80L27 -91", 9, "{c}"), 0, 14),
     c="orange", c2="charcoal", desc="ovoz/daraja burama tugmasi")

prop("filter-funnel", 150, 220, "".join(_ball(x, y, 11, k) for x, y, k in ((-44, -190, "c2"), (-14, -206, "c3"), (18, -188, "c2"), (46, -204, "c3"), (-28, -166, "c3"), (2, -168, "c2"), (34, -164, "c3")))
     + '<path d="M-70 -146L-14 -84V-46L14 -34V-84L70 -146Z" fill="{c}" stroke="{c}" stroke-width="8" stroke-linejoin="round"/><path d="M34 -146L2 -84V-40L14 -34V-84L70 -146Z" fill="{c-}"/><ellipse cx="0" cy="-148" rx="73" ry="13" fill="{c+}"/><ellipse cx="0" cy="-147" rx="62" ry="8" fill="{c--}"/>'
     + _ln("M-44 -122L-18 -94", 5, "{c++}", ' opacity=".7"') + _ball(0, -12, 11, "c2"), c="blue", c2="gold", c3="grey", desc="saralash: ko'pidan keraklisi o'tadi")

prop("sieve", 200, 130, """
<path d="M62 -112L92 -120" stroke="{c2-}" stroke-width="15" stroke-linecap="round"/><path d="M62 -115L92 -123" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>
<path d="M-88 -104C-86 -52 -50 -40 -18 -40S50 -52 52 -104Z" fill="{c+}"/>
<path d="M-74 -72C-40 -58 6 -58 40 -72M-58 -54C-34 -46 0 -46 22 -54M-58 -96L-46 -48M-32 -92L-28 -41M-4 -92L-8 -41M24 -96L12 -48" stroke="{c-}" stroke-width="4" stroke-linecap="round" fill="none"/>
<ellipse cx="-18" cy="-106" rx="74" ry="17" fill="{c-}"/><ellipse cx="-18" cy="-108" rx="74" ry="16" fill="{c}"/><ellipse cx="-18" cy="-107" rx="62" ry="10" fill="{c++}"/>
<path d="M-62 -106C-46 -124 -26 -112 -16 -122C0 -124 12 -112 26 -106C0 -98 -36 -98 -62 -106Z" fill="{c3}"/>
<circle cx="-48" cy="-26" r="4" fill="{c3}"/><circle cx="-30" cy="-14" r="4" fill="{c3}"/><circle cx="-18" cy="-30" r="4" fill="{c3}"/><circle cx="-4" cy="-10" r="4" fill="{c3}"/><circle cx="10" cy="-26" r="4" fill="{c3}"/><circle cx="-14" cy="-5" r="3" fill="{c3}"/><circle cx="-40" cy="-5" r="3" fill="{c3}"/>
""", hold=(84, -119), c="#B4B9CF", c2="wood", c3="#E9C48F", desc="elak: elash, tanlab olish")

prop("scissors-cut-line", 272, 128, _mv("""
<rect x="-84" y="-126" width="224" height="122" rx="8" fill="{c2-}"/><rect x="-84" y="-126" width="224" height="116" rx="8" fill="{c2}"/>
<path d="M-84 -73L-10 -68L-84 -63Z" fill="{c2-}"/><path d="M8 -68H132" stroke="{c3}" stroke-width="6" stroke-linecap="round" stroke-dasharray="12 14"/>
<path d="M-74 -56L8 -92L-2 -76L-62 -42Z" fill="#B4B9CF"/><path d="M-74 -80L8 -44L-2 -60L-62 -94Z" fill="#DADDE9"/>
<circle cx="-102" cy="-100" r="21" stroke="{c-}" stroke-width="13" fill="none"/><circle cx="-102" cy="-36" r="21" stroke="{c}" stroke-width="13" fill="none"/>
<path d="M-86 -89L-62 -78M-86 -47L-62 -58" stroke="{c}" stroke-width="13" stroke-linecap="round"/><circle cx="-46" cy="-68" r="6" fill="#6C6888"/>
""", -5, 0), hold=(-107, -68), c="red", c2="ivory", c3="#A9A9BD", desc="chiziq bo'ylab kesish")

prop("copy-pages", 144, 164, """
<rect x="-26" y="-164" width="98" height="126" rx="12" fill="{c-}"/><rect x="-26" y="-164" width="98" height="120" rx="12" fill="{c}"/>
<path d="M-6 -142H52M-6 -122H52M-6 -102H52M-6 -82H52" stroke="{c++}" stroke-width="8" stroke-linecap="round"/>
<rect x="-72" y="-126" width="98" height="126" rx="12" fill="{c2-}"/><rect x="-72" y="-126" width="98" height="120" rx="12" fill="{c2}"/>
<path d="M-52 -102H6M-52 -82H6M-52 -62H6M-52 -42H-22" stroke="{c}" stroke-width="8" stroke-linecap="round"/>
""", c="blue", c2="white", desc="nusxa olish: bir xil ikki varaq")

_BOXBACK = '<path d="M-54 -112H54L64 -134H-64Z" fill="{c-}"/><path d="M-72 -84L-54 -112H54L72 -84V-60H-72Z" fill="{c--}"/>'
_BOXFRONT = """
<rect x="-72" y="-84" width="144" height="84" rx="4" fill="{c}"/><path d="M34 -84H72V-4A4 4 0 0 1 68 0H34Z" fill="{c-}"/>
<path d="M-72 -84L-54 -112L-88 -126L-104 -98Z" fill="{c+}"/><path d="M72 -84L54 -112L88 -126L104 -98Z" fill="{c}"/>
<path d="M-72 -84H72L80 -60H-80Z" fill="{c+}"/><rect x="-56" y="-26" width="34" height="14" rx="3" fill="{c++}"/>
"""

def _box(x, key):
    return (f'<g transform="translate({x} -52)"><path d="M-44 -62L-32 -84H44L44 -62Z" fill="{{{key}+}}"/><path d="M28 -62L44 -84L56 -78V-12L40 0H28Z" fill="{{{key}-}}"/><rect x="-44" y="-62" width="76" height="62" rx="4" fill="{{{key}}}"/>'
            f'<path d="M-14 -62L-4 -84H12L4 -62V-42H-14Z" fill="{{{key}++}}"/><rect x="-34" y="-18" width="22" height="9" rx="3" fill="{{{key}++}}"/></g>')


prop("swap-boxes", 280, 208, _box(-88, "c") + _box(84, "c2") + _deep(_ln("M-84 -154C-60 -202 40 -212 70 -172", 13) + _head(72, -170, 56, 25, 6), "c3", 5) + _deep(_ln("M84 -38C60 -8 -40 -2 -72 -32", 13) + _head(-74, -34, 232, 25, 6), "c3", 5),
     c="#D3A26C", c2="blue", c3="violet", desc="ikki qutini almashtirish: almashuv, o'rniga")

prop("box-in", 210, 220, _BOXBACK + _deep(_poly([(-15, -206), (15, -206), (15, -142), (36, -142), (0, -98), (-36, -142), (-15, -142)], 10), "c2") + _BOXFRONT, shadow=1, c="#D3A26C", c2="blue",
     desc="quti ichiga: solish, ichkariga")
prop("box-out", 210, 220, _BOXBACK + _deep(_poly([(-15, -80), (15, -80), (15, -170), (36, -170), (0, -214), (-36, -170), (-15, -170)], 10), "c2") + _BOXFRONT, shadow=1, c="#D3A26C", c2="coral",
     desc="qutidan tashqariga: chiqarish")

prop("box-empty", 230, 170, """
<path d="M-60 -136H60L72 -168H-72Z" fill="{c-}"/><path d="M-80 -84L-60 -136H60L80 -84Z" fill="{c-}"/>
<path d="M-80 -84L-60 -136V-84ZM80 -84L60 -136V-84Z" fill="{c--}"/><path d="M-60 -136H60V-112H-60Z" fill="{c--}" opacity=".7"/>
<path d="M-30 -96H-8M12 -102H22" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
<path d="M-80 -84L-60 -136L-98 -148L-114 -96Z" fill="{c+}"/><path d="M80 -84L60 -136L98 -148L114 -96Z" fill="{c}"/>
<rect x="-80" y="-84" width="160" height="84" rx="4" fill="{c}"/><path d="M38 -84H80V-4A4 4 0 0 1 76 0H38Z" fill="{c-}"/>
<path d="M-80 -84H80L90 -56H-90Z" fill="{c+}"/><rect x="-62" y="-26" width="36" height="14" rx="3" fill="{c++}"/>
""", shadow=1, c="#D3A26C", desc="ichi bo'sh ochiq quti")

prop("container-full", 190, 170, "".join(_ball(x, y, 20, k) for x, y, k in ((-22, -142, "c2"), (18, -146, "c3"), (-52, -122, "c3"), (52, -124, "c2"), (0, -118, "c4")))
     + '<path d="M-82 -112H82L68 -10A12 12 0 0 1 56 0H-56A12 12 0 0 1 -68 -10Z" fill="{c++}"/>'
     + "".join(f'<circle cx="{x}" cy="{y}" r="20" fill="{{{k}}}"/>' for x, y, k in ((-54, -84, "c2"), (-18, -86, "c3"), (20, -84, "c2"), (56, -86, "c4"), (-38, -52, "c4"), (2, -52, "c2"), (42, -52, "c3"), (-46, -22, "c3"), (-14, -20, "c4"), (22, -21, "c3"), (50, -22, "c2")))
     + '<path d="M-82 -112H82L68 -10A12 12 0 0 1 56 0H-56A12 12 0 0 1 -68 -10Z" fill="{c}" opacity=".32"/><path d="M44 -112H82L68 -10A12 12 0 0 1 56 0H34Z" fill="{c-}" opacity=".3"/>'
     + '<rect x="-92" y="-118" width="184" height="16" rx="8" fill="{c}"/><path d="M-60 -92L-54 -40" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" opacity=".6"/>',
     shadow=1, c="sky", c2="violet", c3="coral", c4="yellow", desc="to'lib ketgan idish: to'la")


# --- qarama-qarshi juftliklar ---------------------------------------------------------------------------------

def _dbl(x1, x2, y, fill="#6C6888", s=11):
    return _ln(f"M{x1 + s} {y}H{x2 - s}", 6, fill) + _head(x2 - s, y, 0, s, 3, fill) + _head(x1 + s, y, 180, s, 3, fill)


def _ruler(x, y, w, key):
    t = "".join(f"M{x + 12 + i * 12} {y}v{15 if i % 5 == 0 else 9}" for i in range((w - 14) // 12 + 1))
    return _card(x, y, w, 34, key, 6, 5) + f'<path d="{t}" stroke="{{{key}--}}" stroke-width="3" stroke-linecap="round"/>'


prop("ruler-long-short", 280, 98, _ruler(-140, -98, 280, "c") + _ruler(-140, -40, 110, "c2"), c="yellow", c2="mint", desc="uzun va qisqa")

prop("tall-short-bars", 140, 220, _bar(-68, 220, 58) + _bar(10, 84, 58, "c2"), shadow=1, c="blue", c2="orange", desc="baland va past")

prop("wide-narrow", 274, 142, _bar(-135, 104, 180) + _bar(87, 104, 34, "c2") + _dbl(-135, 45, -127) + _ln("M88 -138V-116M120 -138V-116", 6, "#6C6888"), c="blue", c2="orange", desc="keng va tor")


def _book(x, h, w, key):
    """Yotgan kitob: h — qalinligi."""
    b = max(4, round(h * .13))
    return (f'<rect x="{x + 6}" y="-{h - b + 1}" width="{w - 14}" height="{h - 2 * b + 2}" fill="#FBF6EC"/>'
            + "".join(f'<rect x="{x + 6}" y="-{b + 5 + i * 9}" width="{w - 14}" height="3" fill="#E0D8C6"/>' for i in range(max(1, (h - 2 * b) // 9)))
            + f'<path d="M{x + w} -{h}H{x + 12}C{x - 4} -{h} {x - 4} 0 {x + 12} 0H{x + w}V-{b}H{x + 15}C{x + 8} -{b} {x + 8} -{h - b} {x + 15} -{h - b}H{x + w}Z" fill="{{{key}}}"/><rect x="{x + 13}" y="-{b}" width="{w - 13}" height="{b}" fill="{{{key}-}}"/>')


prop("thick-thin", 300, 84, _book(-148, 80, 140, "c") + _book(14, 20, 134, "c2"), c="violet", c2="coral", desc="qalin va yupqa (kitoblar)")

prop("heavy-light", 270, 174, """
<path d="M0 -50L34 0H-34Z" fill="{c3-}" stroke="{c3-}" stroke-width="6" stroke-linejoin="round" transform="translate(0 -3)"/>
<g transform="rotate(-14 0 -52)"><rect x="-136" y="-60" width="272" height="14" rx="7" fill="{c3}"/><rect x="-130" y="-59" width="260" height="4" rx="2" fill="{c3+}"/>
<circle cx="-92" cy="-134" r="13" stroke="{c-}" stroke-width="10" fill="none"/><path d="M-116 -122H-68L-54 -61H-130Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round"/><path d="M-82 -122H-68L-54 -61H-74Z" fill="{c-}" stroke="{c-}" stroke-width="6" stroke-linejoin="round"/>
<path d="M-110 -112L-117 -84" stroke="{c++}" stroke-width="6" stroke-linecap="round" opacity=".7"/></g>
<path d="M70 -86C62 -120 84 -154 128 -170C136 -134 118 -98 82 -92Z" fill="{c2}"/><path d="M76 -90C82 -118 98 -146 128 -170C136 -134 118 -98 82 -92Z" fill="{c2-}"/>
<path d="M58 -76C78 -96 98 -126 124 -164" stroke="{c2++}" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M71 -118L88 -112M124 -124L104 -122" stroke="{c2--}" stroke-width="4" stroke-linecap="round"/>
<circle cx="0" cy="-52" r="7" fill="{c3--}"/>
""", c="charcoal", c2="sky", c3="wood", desc="og'ir tosh va yengil pat")

prop("fast-slow", 270, 232, """
<path d="M-132 -186H-70M-118 -164H-62M-128 -142H-78" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>
<path d="M4 -160C-10 -146 -24 -136 -44 -132M70 -156C84 -144 98 -138 114 -138" stroke="{c-}" stroke-width="11" stroke-linecap="round" fill="none"/>
<path d="M12 -158C2 -140 -10 -130 -28 -122M60 -154C72 -138 86 -128 100 -126" stroke="{c}" stroke-width="11" stroke-linecap="round" fill="none"/>
<circle cx="-14" cy="-180" r="10" fill="#FFFFFF"/>
<path d="M-8 -172C-4 -198 34 -194 56 -192C70 -194 84 -186 82 -170C78 -150 50 -146 24 -146C2 -146 -10 -156 -8 -172Z" fill="{c}"/>
<path d="M-6 -162C10 -154 50 -152 80 -164C72 -148 46 -146 24 -146C6 -146 -4 -152 -6 -162Z" fill="{c++}"/>
<path d="M88 -200C74 -224 52 -228 42 -220C44 -206 66 -198 84 -192Z" fill="{c-}"/><path d="M92 -202C84 -226 64 -236 54 -230C54 -214 72 -202 88 -194Z" fill="{c}"/><path d="M84 -204C78 -218 68 -224 62 -224C64 -214 74 -206 84 -200Z" fill="#F9B8CF"/>
<ellipse cx="94" cy="-188" rx="20" ry="16" fill="{c}"/><circle cx="101" cy="-193" r="3" fill="#35314F"/><circle cx="114" cy="-187" r="3" fill="#F59CBB"/>
<path d="M-132 -112H132" stroke="{c3}" stroke-width="5" stroke-linecap="round" opacity=".6"/>
<path d="M-40 -22L-44 -4M34 -22L38 -4" stroke="{c2-}" stroke-width="16" stroke-linecap="round" transform="translate(0 -4)"/><path d="M-52 -26L-66 -18" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>
<path d="M44 -26C62 -22 68 -36 74 -46" stroke="{c2}" stroke-width="16" stroke-linecap="round" fill="none"/><ellipse cx="80" cy="-52" rx="17" ry="14" fill="{c2}"/><circle cx="86" cy="-56" r="3" fill="#35314F"/>
<path d="M-54 -26C-54 -96 50 -96 50 -26Z" fill="#8C9A4B"/><path d="M-20 -26L-28 -50L-6 -66L18 -50L12 -26M-28 -50L-46 -52M18 -50L38 -54M-6 -66V-78" stroke="#6F7C3A" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="-60" y="-32" width="116" height="12" rx="6" fill="#B9C46F"/>
""", c="#D7A77C", c2="#7CC68D", c3="#B9B2DD", desc="tez quyon va sekin toshbaqa")


def _thermo(x, top, key):
    return (f'<rect x="{x - 17}" y="-184" width="34" height="150" rx="17" fill="#FFFFFF"/><circle cx="{x}" cy="-28" r="28" fill="#FFFFFF"/><path d="M{x + 6} -183A17 17 0 0 1 {x + 17} -167V-50A28 28 0 0 1 {x + 14} -4C{x + 22} -30 {x + 6} -44 {x + 6} -56Z" fill="#DCD9EA"/>'
            f'<path d="M{x} {top}V-28" stroke="{{{key}}}" stroke-width="13" stroke-linecap="round"/><circle cx="{x}" cy="-28" r="19" fill="{{{key}}}"/><circle cx="{x - 7}" cy="-34" r="5" fill="{{{key}++}}"/>'
            f'<path d="M{x + 11} -160H{x + 24}M{x + 11} -136H{x + 24}M{x + 11} -112H{x + 24}M{x + 11} -88H{x + 24}" stroke="#A9A9BD" stroke-width="4" stroke-linecap="round"/>')


prop("hot-cold", 238, 196, _mv(_thermo(-34, -156, "c") + _thermo(48, -72, "c2")
     + '<circle cx="-86" cy="-160" r="14" fill="{c3}"/><path d="' + "".join(f"M{-86 + 20 * math.cos(math.radians(a)):.0f} {-160 + 20 * math.sin(math.radians(a)):.0f}L{-86 + 27 * math.cos(math.radians(a)):.0f} {-160 + 27 * math.sin(math.radians(a)):.0f}" for a in range(0, 360, 45)) + '" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>'
     + '<path d="M93 -190V-134M69 -176L117 -148M117 -176L69 -148M86 -184L93 -177L100 -184M86 -140L93 -147L100 -140" stroke="{c2}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>', -2),
     c="red", c2="blue", c3="amber", desc="issiq va sovuq")

prop("new-old", 270, 130, """
<path d="M-48 -68C-22 -74 -18 -28 -50 -30" stroke="{c-}" stroke-width="11" stroke-linecap="round" fill="none"/>
<path d="M-118 -88H-44L-50 -12C-51 -4 -56 0 -62 0H-100C-106 0 -111 -4 -112 -12Z" fill="{c}"/><path d="M-62 -88H-44L-50 -12C-51 -4 -56 0 -62 0H-78C-62 -20 -58 -50 -62 -88Z" fill="{c-}"/>
<ellipse cx="-81" cy="-88" rx="37" ry="8" fill="{c+}"/><ellipse cx="-81" cy="-87" rx="30" ry="5" fill="{c--}"/><path d="M-104 -70L-100 -30" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" opacity=".7"/>
<path d="M-24 -130C-22 -116 -18 -112 -6 -109C-18 -106 -22 -102 -24 -88C-26 -102 -30 -106 -42 -109C-30 -112 -26 -116 -24 -130ZM-122 -122C-121 -114 -118 -111 -110 -109C-118 -107 -121 -104 -122 -96C-123 -104 -126 -107 -134 -109C-126 -111 -123 -114 -122 -122Z" fill="#F2B632"/>
<path d="M108 -70C122 -72 126 -64 126 -56M108 -30L116 -32" stroke="{c2-}" stroke-width="11" stroke-linecap="round" fill="none"/>
<path d="M36 -88L56 -84L64 -66L76 -80L86 -82L110 -88L104 -12C103 -4 98 0 92 0H54C48 0 43 -4 42 -12Z" fill="{c2}"/><path d="M92 -84L110 -88L104 -12C103 -4 98 0 92 0H76C92 -20 96 -50 92 -84Z" fill="{c2-}"/>
<path d="M64 -66L58 -50L70 -40L60 -22L66 -10M58 -50L48 -46M70 -40L82 -34" stroke="{c2--}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M76 -62L98 -56L96 -46L74 -52Z" fill="#EBD3B4"/><ellipse cx="50" cy="-22" rx="7" ry="5" fill="{c2-}"/><path d="M126 -10L134 0H120Z" fill="{c2}"/>
""", c="coral", c2="#A89C93", desc="yangi (yaltiroq) va eski (yorilgan) piyola")

_TEE = "M-22 -110C-14 -98 14 -98 22 -110L42 -104L60 -70L40 -58L33 -68V-6A6 6 0 0 1 27 0H-27A6 6 0 0 1 -33 -6V-68L-40 -58L-60 -70L-42 -104Z"


def _tee(x, key):
    return (f'<g transform="translate({x} 0)"><path d="{_TEE}" fill="{{{key}}}"/><path d="M22 -110L42 -104L60 -70L40 -58L33 -68V-6A6 6 0 0 1 27 0H8C22 -30 24 -70 22 -110Z" fill="{{{key}-}}"/>'
            f'<path d="M-22 -110C-14 -98 14 -98 22 -110L15 -112C8 -106 -8 -106 -15 -112Z" fill="{{{key}--}}"/>')


prop("clean-dirty", 280, 134, _tee(-76, "c") + "</g>" + _tee(76, "c") + """
<path d="M-26 -40C-30 -56 -12 -62 -6 -52C4 -58 14 -46 6 -38C10 -26 -6 -22 -12 -30C-20 -26 -28 -32 -26 -40Z" fill="{c2}"/><path d="M8 -84C14 -92 28 -86 24 -76C28 -68 14 -64 10 -70C2 -72 2 -80 8 -84Z" fill="{c2}"/>
<circle cx="18" cy="-26" r="6" fill="{c2}"/><circle cx="-20" cy="-80" r="5" fill="{c2}"/><circle cx="22" cy="-52" r="4" fill="{c2}"/><circle cx="-24" cy="-14" r="5" fill="{c2}"/><path d="M-50 -76L-44 -66" stroke="{c2}" stroke-width="8" stroke-linecap="round"/><ellipse cx="-12" cy="-46" rx="7" ry="5" fill="{c2-}"/></g>
<path d="M-18 -132C-16 -120 -12 -116 0 -113C-12 -110 -16 -106 -18 -94C-20 -106 -24 -110 -36 -113C-24 -116 -20 -120 -18 -132ZM-132 -48C-131 -40 -128 -37 -120 -35C-128 -33 -131 -30 -132 -22C-133 -30 -136 -33 -140 -35C-136 -37 -133 -40 -132 -48Z" fill="#F2B632"/>
""", c="#D6EBFA", c2="#9A6B4A", desc="toza va iflos ko'ylak")

prop("zero-one-many", 344, 108, "".join(_card(x - 52, -108, 104, 100, "c2", 18, 8) for x in (-118, 0, 118))
     + '<circle cx="-118" cy="-58" r="22" stroke="#C6C1DC" stroke-width="6" stroke-linecap="round" stroke-dasharray="7 10.3" fill="none"/>' + _ball(0, -58, 19)
     + "".join(_ball(118 + x, -58 + y, 13) for x, y in ((-14, -27), (14, -27), (-28, 0), (0, 0), (28, 0), (-14, 27), (14, 27))), c="coral", c2="white", desc="hech narsa, bitta, ko'p")
