"""Tabiat: osmon, ob-havo, tog', suv, daraxt, gul, o'simlik va yer."""
import math

from ..core import prop


def _at(svg, x, y, s=1, r=0, sx=1):
    """Bo'lakni (x, y) ga ko'chiradi; s — o'lcham, r — burilish, sx=-1 — ko'zgu."""
    t = f"translate({x} {y})" + (f" rotate({r})" if r else "")
    if s != 1 or sx != 1:
        t += f" scale({round(s * sx, 2)} {s})"
    return f'<g transform="{t}">{svg}</g>'


def _spin(svg, angles, cx=0, cy=0):
    return "".join(f'<g transform="rotate({a} {cx} {cy})">{svg}</g>' for a in angles)


def _cres(cx, cy, r, fill, a0=-70, a1=130, k=1.1):
    """Doiraning o'ng-past soyasi (yarim oy shaklida)."""
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    return (f'<path d="M{x0:.0f} {y0:.0f}A{r} {r} 0 {int(a1 - a0 > 180)} 1 {x1:.0f} {y1:.0f}'
            f'A{r * k:.0f} {r * k:.0f} 0 0 0 {x0:.0f} {y0:.0f}Z" fill="{fill}"/>')


def _star(cx, cy, big, small, fill, shade):
    pt = [(round(cx + (small if i % 2 else big) * math.sin(math.pi * i / 5)),
           round(cy - (small if i % 2 else big) * math.cos(math.pi * i / 5))) for i in range(10)]
    pts = " ".join(f"{x} {y}" for x, y in pt)
    facets = "".join(f"M{cx} {cy}L{pt[i][0]} {pt[i][1]}L{pt[i + 1][0]} {pt[i + 1][1]}Z" for i in range(0, 10, 2))
    return (f'<polygon points="{pts}" fill="{fill}" stroke="{fill}" stroke-width="{max(3, round(big / 5))}" '
            f'stroke-linejoin="round"/><path d="{facets}" fill="{shade}" opacity=".55"/>')


def _dots(points, fill, r=3, op=1):
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<g fill="{fill}"{o}>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y in points) + "</g>"


# --- osmon jismlari ---------------------------------------------------------------------------------------------

_RAY = '<path d="M-9 -122C-5 -130 -4 -142 0 -149C4 -142 5 -130 9 -122C4 -125 -4 -125 -9 -122Z" fill="{c2}"/>'
prop("sun", 150, 150, _spin(_RAY, range(0, 360, 30), 0, -75) + """
<circle cx="0" cy="-75" r="42" fill="{c}"/>""" + _cres(0, -75, 42, "{c2}") + """
<ellipse cx="-16" cy="-93" rx="11" ry="7" fill="{c++}" opacity=".8" transform="rotate(-35 -16 -93)"/>
""", c="yellow", c2="amber")

_RAY = '<rect x="-6" y="-153" width="12" height="22" rx="6" fill="{c2}"/>'
_RAY2 = '<rect x="-4" y="-146" width="8" height="14" rx="4" fill="{c}"/>'
prop("sun-smile", 154, 154, _spin(_RAY, range(0, 360, 45), 0, -77) + _spin(_RAY2, range(22, 360, 45), 0, -77) + """
<circle cx="0" cy="-77" r="46" fill="{c}"/>""" + _cres(0, -77, 46, "{c2}", k=1.02) + """
<ellipse cx="-20" cy="-101" rx="11" ry="6" fill="{c++}" opacity=".8" transform="rotate(-35 -20 -101)"/>
<g fill="#5A3A2E"><ellipse cx="-15" cy="-83" rx="4" ry="6"/><ellipse cx="15" cy="-83" rx="4" ry="6"/></g>
<g fill="#FF8A73" opacity=".7"><circle cx="-26" cy="-69" r="7"/><circle cx="26" cy="-69" r="7"/></g>
<path d="M-15 -69C-10 -55 10 -55 15 -69C6 -65 -6 -65 -15 -69Z" fill="#5A3A2E"/>
""", c="yellow", c2="amber")

prop("moon", 94, 112, """
<path d="M29 -108A55 55 0 1 0 46 -14A49 49 0 0 1 29 -108Z" fill="{c}"/>
<path d="M29 -108A49 49 0 0 0 46 -14A48 48 0 1 1 29 -108Z" fill="{c2}"/>
<circle cx="-20" cy="-70" r="8" fill="{c2}" opacity=".7"/><circle cx="-28" cy="-42" r="5" fill="{c2}" opacity=".7"/>
<circle cx="-10" cy="-22" r="5" fill="{c2}" opacity=".7"/><circle cx="-12" cy="-90" r="4" fill="{c2}" opacity=".7"/>
<path d="M-39 -62C-38 -76 -32 -88 -22 -96" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", c="#FFE08A", c2="#F4BE5C")

prop("moon-full", 108, 108, """
<circle cx="0" cy="-54" r="54" fill="{c}"/>""" + _cres(0, -54, 54, "{c2}", k=1.02) + """
<g fill="{c3}" opacity=".75"><circle cx="-18" cy="-74" r="12"/><circle cx="16" cy="-56" r="9"/>
<circle cx="-12" cy="-32" r="14"/><circle cx="24" cy="-84" r="6"/><circle cx="-38" cy="-50" r="5"/><circle cx="26" cy="-26" r="7"/></g>
<g fill="{c}" opacity=".6"><circle cx="-16" cy="-72" r="8"/><circle cx="-10" cy="-29" r="10"/><circle cx="18" cy="-54" r="6"/></g>
<path d="M-46 -62C-44 -78 -36 -90 -24 -97" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" fill="none" opacity=".8"/>
""", c="#FBF0CC", c2="#EBD9A4", c3="#DCC68E")

prop("star", 92, 88, _star(0, -42, 42, 21, "{c}", "{c2}") + """
<path d="M-6 -66L-11 -53" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
""", c="yellow", c2="amber")

prop("stars", 156, 116, _star(-28, -60, 40, 20, "{c}", "{c2}") + _star(44, -88, 23, 11, "{c}", "{c2}")
     + _star(42, -24, 18, 9, "{c}", "{c2}") + """
<path d="M-34 -83L-39 -70" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
<g fill="{c+}"><path d="M8 -112Q9 -104 16 -103Q9 -102 8 -94Q7 -102 0 -103Q7 -104 8 -112Z"/>
<path d="M70 -62Q71 -55 77 -54Q71 -53 70 -46Q69 -53 63 -54Q69 -55 70 -62Z"/><circle cx="-68" cy="-104" r="4"/><circle cx="6" cy="-8" r="4"/></g>
""", c="yellow", c2="amber")

# --- bulut va yog'in ---------------------------------------------------------------------------------------------

_CLOUD = """
<path d="M-62 0C-78 0 -85 -11 -85 -23C-85 -37 -74 -46 -61 -45C-60 -62 -45 -72 -30 -69C-22 -86 -4 -94 14 -91C34 -88 46 -74 47 -58C68 -62 85 -48 85 -28C85 -11 74 0 58 0Z" fill="{c}"/>
<path d="M-62 0C-74 0 -82 -7 -84 -17C-58 -8 -12 -9 20 -15C52 -21 68 -36 68 -54C78 -49 85 -40 85 -28C85 -11 74 0 58 0Z" fill="{c-}"/>
<path d="M-30 -69C-20 -67 -13 -61 -11 -52M47 -58C40 -57 34 -53 31 -47" stroke="{c-}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-12 -78C-4 -85 6 -87 16 -84M-72 -34C-70 -37 -66 -39 -62 -39" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
"""
_CLOUD2 = """
<path d="M-70 0C-88 0 -94 -14 -92 -26C-90 -40 -78 -46 -66 -44C-68 -66 -48 -82 -28 -76C-16 -98 22 -100 34 -76C52 -84 70 -70 68 -52C84 -52 94 -40 93 -25C92 -10 82 0 66 0Z" fill="{c}"/>
<path d="M-70 0C-84 0 -91 -9 -92 -19C-66 -6 -34 -20 -10 -14C20 -6 60 -18 68 -52C84 -52 94 -40 93 -25C92 -10 82 0 66 0Z" fill="{c-}"/>
<path d="M-28 -76C-18 -74 -10 -67 -8 -57M34 -76C27 -73 22 -67 21 -60M-66 -44C-58 -43 -53 -39 -50 -34" stroke="{c-}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-8 -85C0 -90 8 -90 16 -87M-54 -62C-52 -66 -48 -69 -42 -70" stroke="{c+}" stroke-width="5" stroke-linecap="round" fill="none"/>
"""
_DROP = '<path d="M4 -13C8 -5 10 0 6 5C3 9 -4 9 -6 4C-8 -1 -2 -7 4 -13Z"/>'
prop("cloud", 172, 93, _CLOUD, c="white")
prop("cloud-dark", 188, 94, _CLOUD2, c="#8C92B2")
prop("rain-cloud", 172, 156, '<g fill="{c2}">' + "".join(_at(_DROP, x, y) for x, y in (
    (-52, -44), (-22, -48), (10, -44), (42, -48), (-62, -14), (-32, -18), (0, -14), (30, -18), (58, -20))) + "</g>"
     + _at(_CLOUD, 0, -62), c="#B4BEDA", c2="blue")
prop("storm-cloud", 188, 176, """
<polygon points="12 -86 -26 -40 -4 -40 -16 -4 32 -54 10 -54 26 -86" fill="{c2}" stroke="{c2}" stroke-width="6" stroke-linejoin="round"/>
<polygon points="16 -54 32 -54 -16 -4 -2 -40 10 -46" fill="{c3}"/>
<g fill="#7FA6EE">""" + "".join(_at(_DROP, x, y) for x, y in ((-62, -56), (-46, -24), (60, -58), (46, -22), (-74, -14), (70, -20)))
     + "</g>" + _at(_CLOUD2, 0, -80), c="#737A9E", c2="yellow", c3="amber", desc="momaqaldiroq buluti, chaqmoq bilan")
_FLAKE = ('<path d="M0 -10V10M-9 -5L9 5M-9 5L9 -5" stroke="{c2}" stroke-width="4" stroke-linecap="round"/>')
prop("snow-cloud", 172, 160, "".join(_at(_FLAKE, *p) for p in (
    (-52, -46), (-14, -42, 1.1), (26, -48), (60, -40, .8), (-36, -14, .8), (6, -13), (44, -15, 1.1))) + _at(_CLOUD, 0, -66),
     c="#CDD8EE", c2="#7DB9EC")

prop("rainbow", 344, 178, '<g fill="none" stroke-width="15">' + "".join(
    f'<path d="M-{r} -18A{r} {r} 0 0 1 {r} -18" stroke="{col}"/>' for r, col in zip(
        range(151, 72, -14), ("#F27680", "#FFA765", "#FFDB70", "#7FCB9B", "#7FB4F2", "#A892F0"))) + "</g>"
     + _at(_CLOUD, -124, 0, .56) + _at(_CLOUD, 126, 0, .54, sx=-1), c="white", desc="kamalak, ikki uchi bulutda; c — bulut")

prop("snowflake", 100, 112, '<g stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none">'
     + _spin('<path d="M0 -56V-108M-12 -102L0 -90L12 -102M-10 -84L0 -74L10 -84"/>', range(0, 360, 60), 0, -56)
     + '</g><circle cx="0" cy="-56" r="8" fill="{c+}"/><circle cx="0" cy="-56" r="4" fill="{c-}"/>', c="#79B8EE")

prop("wind", 170, 112, """
<g fill="none" stroke-linecap="round" stroke-width="9"><path d="M-80 -74H32C56 -74 58 -107 34 -107C20 -107 14 -94 22 -86" stroke="{c}"/>
<path d="M-62 -50H58C86 -50 88 -83 66 -84C54 -84 49 -74 55 -67" stroke="{c-}"/>
<path d="M-76 -28H14C36 -28 38 -5 18 -5C8 -5 4 -13 8 -19" stroke="{c}"/></g>
<g stroke="{c+}" stroke-width="6" stroke-linecap="round"><path d="M-54 -94H-14M36 -28H60M-38 -8H-22"/></g>
""", c="#8FC4EE")

prop("lightning", 76, 130, """
<polygon points="6 -124 -32 -58 -6 -58 -18 -5 33 -78 8 -78 26 -124" fill="{c}" stroke="{c}" stroke-width="8" stroke-linejoin="round"/>
<polygon points="17 -78 34 -78 -18 -4 -3 -54 8 -68" fill="{c2}"/>
<path d="M4 -114L-19 -74" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
""", c="yellow", c2="amber")

prop("tornado", 176, 226, """
<ellipse cx="0" cy="-10" rx="46" ry="10" fill="{c2}" opacity=".7"/><circle cx="-34" cy="-16" r="11" fill="{c2}"/><circle cx="30" cy="-18" r="13" fill="{c2}"/>
<path d="M-84 -206C-74 -166 -40 -138 -28 -106C-18 -78 -24 -46 -8 -12C-4 -4 6 -4 8 -12C4 -44 30 -62 38 -98C46 -134 80 -162 86 -206Z" fill="{c}"/>
<path d="M30 -192C40 -150 16 -128 18 -96C20 -66 -2 -46 2 -7C6 -8 8 -10 8 -12C4 -44 30 -62 38 -98C46 -134 80 -162 86 -206Z" fill="{c-}"/>
<ellipse cx="1" cy="-207" rx="86" ry="18" fill="{c+}"/><ellipse cx="4" cy="-206" rx="64" ry="11" fill="{c--}"/>
<g fill="none" stroke="{c++}" stroke-linecap="round" opacity=".85"><path d="M-60 -170C-30 -154 28 -156 54 -168" stroke-width="7"/>
<path d="M-36 -134C-16 -124 20 -126 38 -136" stroke-width="6"/><path d="M-25 -98C-8 -88 18 -90 32 -98" stroke-width="5"/><path d="M-19 -62C-8 -56 8 -58 18 -64" stroke-width="5"/><path d="M-13 -32C-6 -28 0 -28 6 -32" stroke-width="4"/></g>
<g fill="#8A6A55"><rect x="54" y="-112" width="12" height="7" rx="2" transform="rotate(24 60 -108)"/><rect x="-62" y="-92" width="14" height="6" rx="2" transform="rotate(-30 -55 -89)"/></g>
<path d="M-42 -58C-50 -62 -56 -58 -58 -52C-50 -48 -44 -52 -42 -58ZM48 -62C56 -68 64 -64 66 -58C58 -54 50 -56 48 -62Z" fill="#46AB79"/>
""", c="#9AA6C6", c2="#CDB89C")

prop("smoke", 116, 176, """
<g fill="{c-}"><circle cx="-2" cy="-16" r="15"/><circle cx="14" cy="-38" r="21"/><circle cx="-10" cy="-66" r="27"/><circle cx="20" cy="-98" r="32"/><circle cx="-20" cy="-124" r="34"/><circle cx="16" cy="-140" r="30"/></g>
<g fill="{c}"><circle cx="-5" cy="-19" r="12"/><circle cx="9" cy="-42" r="17"/><circle cx="-16" cy="-71" r="22"/><circle cx="13" cy="-104" r="27"/><circle cx="-25" cy="-130" r="29"/><circle cx="12" cy="-147" r="27"/></g>
<g fill="{c+}"><ellipse cx="-34" cy="-142" rx="11" ry="8" transform="rotate(-35 -34 -142)"/><ellipse cx="4" cy="-160" rx="12" ry="7" transform="rotate(-20 4 -160)"/><ellipse cx="-23" cy="-79" rx="8" ry="6"/></g>
""", c="#B4B7CC")

prop("fire", 100, 130, """
<path d="M0 0C-30 0 -48 -20 -48 -46C-48 -66 -36 -76 -34 -93C-26 -88 -22 -80 -21 -72C-10 -86 -10 -108 -18 -129C10 -118 24 -94 24 -74C28 -78 30 -84 30 -91C42 -78 48 -62 48 -46C48 -20 30 0 0 0Z" fill="{c}"/>
<path d="M0 0C30 0 48 -20 48 -46C48 -62 42 -78 30 -91C30 -84 28 -78 24 -74C24 -94 10 -118 -18 -129C4 -108 12 -86 12 -62C32 -46 34 -18 0 0Z" fill="{c-}"/>
<path d="M2 0C-20 0 -33 -14 -33 -34C-33 -50 -22 -56 -18 -70C-10 -66 -8 -58 -8 -52C2 -62 4 -76 2 -88C20 -74 24 -58 22 -46C26 -48 28 -52 29 -58C34 -50 36 -42 36 -34C36 -14 22 0 2 0Z" fill="{c2}"/>
<path d="M2 0C-12 0 -19 -9 -19 -21C-19 -34 -4 -38 0 -54C12 -44 22 -34 22 -21C22 -9 14 0 2 0Z" fill="{c3}"/>
<path d="M-40 -48C-39 -58 -34 -66 -31 -74" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="#F8694A", c2="amber", c3="#FFF0A8")

# --- tog' va yer shakllari ---------------------------------------------------------------------------------------

prop("volcano", 420, 336, """
<g fill="{c3}"><circle cx="-44" cy="-276" r="30"/><circle cx="46" cy="-274" r="32"/><circle cx="2" cy="-298" r="38"/></g>
<g fill="{c3+}"><circle cx="-50" cy="-283" r="20"/><circle cx="-6" cy="-308" r="24"/><circle cx="40" cy="-284" r="18"/></g>
<path d="M-34 -196C-40 -226 -30 -240 -30 -258C-20 -252 -16 -244 -14 -236C-8 -250 -6 -264 4 -278C10 -262 14 -250 16 -236C22 -242 26 -248 32 -252C30 -234 40 -222 34 -196Z" fill="{c2}"/>
<path d="M-18 -196C-20 -214 -8 -226 2 -244C8 -226 20 -216 18 -196Z" fill="#FFD25E"/>
<path d="M-210 0C-150 -34 -112 -116 -62 -196C-40 -186 40 -186 62 -196C112 -116 150 -34 210 0Z" fill="{c}"/>
<path d="M210 0C150 -34 112 -116 62 -196C50 -191 36 -189 24 -189C42 -156 38 -118 66 -92C90 -68 72 -36 96 0Z" fill="{c-}"/>
<path d="M-140 -72C-120 -98 -100 -132 -82 -162C-86 -128 -104 -92 -140 -72Z" fill="{c+}"/>
<ellipse cx="0" cy="-196" rx="62" ry="11" fill="{c--}"/><ellipse cx="0" cy="-195" rx="50" ry="7" fill="#FFD25E"/>
<path d="M-46 -194C-42 -170 -52 -150 -48 -128C-45 -116 -33 -116 -30 -128C-28 -142 -30 -154 -22 -155C-12 -156 -14 -120 -12 -86C-10 -70 8 -70 9 -86C10 -118 4 -150 14 -156C24 -158 22 -144 26 -138C32 -130 40 -134 41 -144C42 -160 44 -176 46 -194C20 -186 -20 -186 -46 -194Z" fill="{c2}"/>
<path d="M-3 -180C-1 -150 -4 -120 -2 -92M-38 -180C-36 -164 -40 -150 -39 -134" stroke="#FFD25E" stroke-width="5" stroke-linecap="round" fill="none"/>
<g fill="{c2}"><circle cx="-76" cy="-226" r="6"/><circle cx="80" cy="-218" r="7"/><circle cx="62" cy="-240" r="4"/></g>
""", c="#94727A", c2="#FF7A45", c3="#A9A6BE", hold=(0, -196))

prop("mountain", 400, 268, """
<path d="M-200 0L-94 -138C-88 -146 -80 -148 -74 -157L-15 -256C-6 -270 8 -270 16 -256L84 -150C90 -141 98 -140 105 -131L200 0Z" fill="{c}"/>
<path d="M2 -266C8 -266 13 -262 16 -256L84 -150C90 -141 98 -140 105 -131L200 0H44C60 -46 16 -84 34 -126C46 -158 0 -200 2 -266Z" fill="{c-}"/>
<path d="M-118 -48C-104 -74 -80 -84 -70 -112C-60 -86 -78 -62 -92 -40ZM94 -58C104 -76 100 -92 92 -108C114 -92 124 -74 128 -52Z" fill="{c+}" opacity=".5"/>
<path d="M-52 -194L-15 -256C-6 -270 8 -270 16 -256L54 -197C46 -186 38 -184 31 -194C24 -204 16 -172 5 -174C-6 -176 -8 -202 -19 -196C-29 -188 -40 -178 -52 -194Z" fill="{c2}"/>
<path d="M2 -266C8 -266 13 -262 16 -256L54 -197C46 -186 38 -184 31 -194C24 -204 18 -182 10 -176C14 -206 -2 -230 2 -266Z" fill="{c2-}"/>
<path d="M-200 0C-150 -26 -104 -14 -60 -20C0 -30 60 -10 110 -22C150 -30 180 -16 200 0Z" fill="{c3}"/>
""", c="#8492BE", c2="white", c3="#6DBB8C", desc="bitta cho'qqi, qorli")

prop("mountains", 580, 264, """
<path d="M-290 0L-178 -150C-170 -162 -158 -162 -150 -150L-40 0Z" fill="{c+}"/><path d="M-164 -159C-158 -159 -154 -156 -150 -150L-40 0H-120C-104 -50 -160 -100 -164 -159Z" fill="{c}"/>
<path d="M-196 -126L-178 -150C-170 -162 -158 -162 -150 -150L-132 -126C-142 -118 -150 -132 -160 -120C-172 -110 -180 -128 -196 -126Z" fill="{c2}"/>
<path d="M30 0L156 -186C164 -199 178 -199 186 -186L290 0Z" fill="{c+}"/><path d="M171 -196C177 -196 182 -192 186 -186L290 0H206C222 -60 168 -110 171 -196Z" fill="{c}"/>
<path d="M132 -150L156 -186C164 -199 178 -199 186 -186L206 -150C196 -138 188 -156 176 -142C164 -130 152 -154 132 -150Z" fill="{c2}"/>
<path d="M-176 0L-16 -248C-6 -264 8 -264 18 -248L176 0Z" fill="{c}"/>
<path d="M1 -260C8 -260 13 -256 18 -248L176 0H44C66 -54 10 -96 30 -140C44 -174 -4 -200 1 -260Z" fill="{c-}"/>
<path d="M-54 -189L-16 -248C-6 -264 8 -264 18 -248L56 -189C46 -178 38 -198 28 -186C20 -174 12 -166 2 -172C-10 -180 -12 -198 -24 -188C-34 -180 -42 -178 -54 -189Z" fill="{c2}"/>
<path d="M1 -260C8 -260 13 -256 18 -248L56 -189C46 -178 38 -198 28 -186C20 -174 16 -170 8 -170C14 -200 -2 -226 1 -260Z" fill="{c2-}"/>
<path d="M-290 0C-240 -40 -170 -36 -110 -20C-40 -44 50 -40 110 -18C170 -38 250 -34 290 0Z" fill="{c3}"/>
<path d="M-110 -20C-40 -44 50 -40 110 -18C50 -14 -50 -10 -110 -20Z" fill="{c3+}" opacity=".6"/>
""", c="#8492BE", c2="white", c3="#6DBB8C")

prop("hill", 480, 134, """
<path d="M-240 0C-196 -58 -120 -132 -16 -132C92 -132 176 -66 240 0Z" fill="{c}"/>
<path d="M240 0C176 -66 92 -132 -16 -132C60 -122 92 -84 100 -48C104 -24 60 -8 20 0Z" fill="{c-}"/>
<path d="M-196 -28C-150 -78 -90 -112 -30 -118C-80 -96 -130 -64 -160 -24Z" fill="{c+}" opacity=".6"/>
<path d="M-70 -62C-70 -70 -74 -74 -78 -78M-70 -62C-69 -72 -66 -78 -64 -82M-70 -62C-66 -68 -62 -70 -56 -72M20 -34C20 -42 16 -46 12 -50M20 -34C21 -44 24 -50 26 -54M20 -34C24 -40 28 -42 34 -44" stroke="{c-}" stroke-width="5" stroke-linecap="round" fill="none"/>
<circle cx="-24" cy="-88" r="4" fill="#FFD25E"/><circle cx="-116" cy="-36" r="4" fill="#FFFFFF"/><circle cx="-38" cy="-26" r="4" fill="#F59CBB"/>
""", c="#6DBB8C")

prop("rock", 124, 82, """
<path d="M-58 -6C-64 -26 -52 -40 -42 -56C-32 -74 -6 -82 14 -78C36 -72 46 -54 54 -38C64 -20 60 0 44 0H-46C-54 0 -57 -2 -58 -6Z" fill="{c}"/>
<path d="M14 -78C36 -72 46 -54 54 -38C64 -20 60 0 44 0H-10C8 -10 22 -22 20 -40C18 -54 4 -62 14 -78Z" fill="{c-}"/>
<path d="M-42 -56C-32 -74 -6 -82 14 -78C6 -66 14 -58 18 -48C0 -52 -22 -44 -42 -56Z" fill="{c+}"/>
<path d="M-26 -44L-32 -30L-22 -20M40 -44L34 -32" stroke="{c--}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity=".6"/>
<path d="M-60 0C-58 -10 -48 -12 -42 -6C-36 -14 -24 -10 -22 0Z" fill="#6DBB8C"/>
""", shadow=1, c="#A6A8BC")

prop("stones", 168, 62, """
<path d="M-26 -4C-32 -24 -18 -52 6 -58C30 -62 46 -42 46 -22C48 -6 40 0 28 0H-16C-22 0 -25 -1 -26 -4Z" fill="{c}"/>
<path d="M6 -58C30 -62 46 -42 46 -22C48 -6 40 0 28 0H2C24 -12 28 -38 6 -58Z" fill="{c-}"/><path d="M-14 -36C-10 -44 -4 -49 3 -51" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-82 -6C-84 -22 -66 -38 -46 -36C-26 -34 -14 -18 -16 -6C-17 -1 -20 0 -26 0H-72C-78 0 -81 -2 -82 -6Z" fill="{c2}"/>
<path d="M-46 -36C-26 -34 -14 -18 -16 -6C-17 -1 -20 0 -26 0H-46C-34 -8 -34 -24 -46 -36Z" fill="{c2-}"/><path d="M-70 -20C-67 -25 -62 -28 -57 -29" stroke="{c2++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M34 -4C32 -18 46 -30 62 -28C78 -26 84 -14 83 -5C82 -1 79 0 74 0H40C36 0 34 -1 34 -4Z" fill="{c3}"/>
<path d="M62 -28C78 -26 84 -14 83 -5C82 -1 79 0 74 0H60C68 -8 70 -18 62 -28Z" fill="{c3-}"/>
""", shadow=1, c="#A6A8BC", c2="#C3BBB4", c3="#8E95B2")

# --- daraxtlar ---------------------------------------------------------------------------------------------------

_FROND = '<path d="M0 0C16 -28 64 -34 88 16C79 8 72 5 66 7L64 18C56 3 49 1 43 1L38 12C32 -1 20 -4 0 0Z"/>'
_PALM = """
<path d="M-34 0C-28 -76 -24 -134 -2 -206L16 -202C2 -132 -4 -72 2 0Z" fill="{c2}"/>
<path d="M-12 0C-8 -72 -4 -134 10 -204L16 -202C2 -132 -4 -72 2 0Z" fill="{c2-}"/>
<path d="M-32 -26C-22 -20 -12 -20 -1 -26M-29 -58C-20 -52 -10 -52 -1 -58M-26 -90C-18 -84 -8 -84 0 -90M-22 -122C-14 -117 -6 -117 3 -122M-16 -154C-10 -149 0 -149 7 -154M-8 -182C-2 -178 6 -178 12 -182" stroke="{c2-}" stroke-width="4" stroke-linecap="round" fill="none"/>
<g fill="{c-}">""" + _at(_FROND, 8, -208, 1, -52) + _at(_FROND, 6, -208, 1, 48, -1) + _at(_FROND, 8, -206, .9, 38) + _at(_FROND, 6, -206, .9, -38, -1) + """</g>
<g fill="#8A5A3C"><circle cx="-4" cy="-196" r="10"/><circle cx="18" cy="-196" r="10"/><circle cx="7" cy="-188" r="10"/></g>
<g fill="{c}">""" + _at(_FROND, 8, -208, 1, -12) + _at(_FROND, 6, -208, 1, 14, -1) + """</g>
<path d="M22 -220C40 -234 64 -230 80 -214M-8 -220C-26 -234 -50 -230 -66 -214" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
"""
prop("palm", 190, 292, _PALM, shadow=1, c="green", c2="#C08F62")

prop("island", 360, 250, """
<ellipse cx="0" cy="-26" rx="180" ry="26" fill="{c3}"/><ellipse cx="0" cy="-30" rx="152" ry="20" fill="{c3++}"/>
<path d="M-138 -30C-110 -58 -60 -76 0 -76C62 -76 112 -56 138 -30C100 -16 -100 -16 -138 -30Z" fill="{c2}"/>
<path d="M138 -30C112 -56 62 -76 0 -76C44 -68 70 -48 40 -20C80 -20 118 -23 138 -30Z" fill="{c2-}" opacity=".6"/>
<path d="M-70 -62C-52 -82 20 -86 48 -66C24 -56 -48 -54 -70 -62Z" fill="{c}"/>
""" + _at(_PALM.replace("{c2", "{c4"), -6, -64, .63) + """
<path d="M66 -40C70 -52 82 -54 90 -48C98 -44 100 -38 98 -34C88 -32 74 -32 66 -40Z" fill="#A6A8BC"/><path d="M-96 -40L-88 -52L-80 -40Z" fill="#FF8A73"/>
<path d="M-158 -14C-146 -20 -136 -8 -124 -14M96 -10C108 -16 118 -4 130 -10M-20 -7C-10 -12 0 -2 12 -7" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none" opacity=".8"/>
""", c="green", c2="#F6DDA8", c3="#6DB9E8", c4="#C08F62", desc="palmali orolcha, atrofi suv; c3 — dengiz")

prop("pine", 164, 296, """
<path d="M-12 0V-60H12V0Z" fill="{c2}"/><path d="M2 0V-60H12V0Z" fill="{c2-}"/>
<path d="M0 -176C-18 -122 -46 -78 -82 -46C-64 -30 -44 -40 -34 -34C-18 -26 12 -26 28 -34C44 -40 66 -30 82 -46C46 -78 18 -122 0 -176Z" fill="{c--}"/>
<path d="M0 -176C-18 -122 -46 -78 -82 -46C-64 -30 -44 -40 -34 -34C-24 -29 -12 -28 0 -28C24 -60 20 -120 0 -176Z" fill="{c-}"/>
<path d="M0 -238C-16 -186 -38 -148 -66 -118C-52 -104 -36 -112 -26 -106C-10 -100 10 -100 26 -106C36 -112 52 -104 66 -118C38 -148 16 -186 0 -238Z" fill="{c-}"/>
<path d="M0 -238C-16 -186 -38 -148 -66 -118C-52 -104 -36 -112 -26 -106C-18 -102 -8 -101 0 -101C18 -130 16 -190 0 -238Z" fill="{c}"/>
<path d="M0 -294C-12 -250 -28 -218 -50 -190C-40 -178 -28 -184 -18 -179C-6 -175 6 -175 18 -179C28 -184 40 -178 50 -190C28 -218 12 -250 0 -294Z" fill="{c-}"/>
<path d="M0 -294C-12 -250 -28 -218 -50 -190C-40 -178 -28 -184 -18 -179C-12 -177 -6 -176 0 -176C14 -200 12 -250 0 -294Z" fill="{c}"/>
<path d="M0 -294C-12 -250 -28 -218 -50 -190C-40 -178 -28 -184 -18 -179C-12 -177 -6 -176 0 -176C14 -200 12 -250 0 -294Z" fill="{c+}" opacity=".4"/>
""", shadow=1, c="forest", c2="wood")

_CROWN = "M-88 -112C-112 -122 -108 -162 -84 -166C-92 -198 -62 -218 -42 -210C-34 -244 24 -252 38 -222C64 -232 92 -208 82 -180C108 -172 110 -130 84 -118C72 -98 44 -98 32 -106C16 -92 -18 -92 -30 -106C-46 -94 -76 -96 -88 -112Z"
_CROWN_SH = "M38 -222C64 -232 92 -208 82 -180C108 -172 110 -130 84 -118C72 -98 44 -98 32 -106C16 -92 -18 -92 -30 -106C-46 -94 -76 -96 -88 -112C-60 -108 -46 -122 -22 -118C10 -112 60 -126 62 -156C64 -180 40 -190 38 -222Z"
_TRUNK = ('<path d="M-18 0C-10 -30 -10 -70 -34 -112L-24 -116C-12 -98 -4 -96 -2 -120H8C8 -98 16 -100 30 -118L38 -112C14 -72 12 -30 22 0Z" fill="{c3}"/>'
          '<path d="M6 0C10 -40 6 -70 14 -102C20 -106 24 -110 30 -118L38 -112C14 -72 12 -30 22 0Z" fill="{c3-}"/>')
_LEAF = '<path d="M0 0C-9 -7 -9 -20 0 -28C9 -20 9 -7 0 0Z"/>'
prop("autumn-tree", 212, 246, _TRUNK + f'<path d="{_CROWN}" fill="{{c}}"/><path d="{_CROWN_SH}" fill="{{c2}}"/>' + """
<g fill="{c+}" opacity=".7"><circle cx="-36" cy="-184" r="20"/><circle cx="8" cy="-210" r="16"/><circle cx="-66" cy="-144" r="12"/></g>
<g fill="#FFD25E">""" + "".join(_at(_LEAF, *p) for p in ((-10, -150, .6, 40), (40, -166, .6, -30), (-56, -120, .6, 70), (18, -118, .6, 20), (60, -200, .5, 60))) + """</g>
<g fill="{c2}">""" + "".join(_at(_LEAF, *p) for p in ((-64, -60, .6, 60), (58, -46, .7, -50), (-74, 0, .6, 80), (60, -2, .6, 100), (-34, -3, .5, -80))) + "</g>",
     shadow=1, c="orange", c2="#EC7A48", c3="wood")

prop("bare-tree", 216, 262, """
<path d="M-20 0C-10 -40 -12 -80 -12 -124H12C10 -80 12 -40 22 0Z" fill="{c}"/><path d="M4 0C8 -40 2 -84 4 -124H12C10 -80 12 -40 22 0Z" fill="{c-}"/>
<g fill="none" stroke="{c}" stroke-linecap="round" stroke-linejoin="round"><path d="M-4 -112C-8 -140 -28 -152 -48 -168M2 -112C4 -150 -4 -176 6 -204" stroke-width="14"/>
<path d="M-48 -168C-62 -178 -70 -192 -74 -212M-34 -158C-56 -158 -74 -152 -92 -158M6 -204C4 -222 -4 -236 -8 -254M4 -184C16 -200 28 -212 30 -236" stroke-width="7"/>
<path d="M-60 -178C-46 -190 -42 -204 -42 -222M-72 -196C-82 -204 -90 -206 -98 -206M-72 -155C-82 -146 -92 -140 -102 -138M-1 -232C-10 -236 -18 -238 -24 -246M26 -214C34 -218 40 -222 44 -230M-92 -158L-104 -166" stroke-width="4"/></g>
<g fill="none" stroke="{c-}" stroke-linecap="round" stroke-linejoin="round"><path d="M4 -96C14 -126 40 -136 58 -154" stroke-width="13"/>
<path d="M58 -154C72 -168 74 -190 80 -212M42 -142C62 -138 80 -138 96 -146" stroke-width="7"/><path d="M70 -172C56 -184 54 -196 54 -208M76 -190C86 -198 94 -200 102 -202M74 -139C86 -130 96 -128 104 -120M96 -146L104 -156" stroke-width="4"/></g>
""", shadow=1, c="#8A6350")

_APPLE = '<circle r="9" fill="#E8596A"/><path d="M4 -8A9 9 0 0 1 -4 8C4 6 7 -2 4 -8Z" fill="#CC4F6A"/><circle cx="-3" cy="-3" r="2" fill="#FFFFFF" opacity=".7"/><path d="M0 -8L2 -13" stroke="#7A4D33" stroke-width="2"/>'
prop("apple-tree", 212, 246, _TRUNK + f'<path d="{_CROWN}" fill="{{c}}"/><path d="{_CROWN_SH}" fill="{{c-}}"/>' + """
<g fill="{c+}" opacity=".5"><circle cx="-36" cy="-184" r="20"/><circle cx="6" cy="-212" r="15"/><circle cx="-68" cy="-144" r="11"/></g>
""" + "".join(_at(_APPLE, x, y) for x, y in ((-58, -168), (-14, -190), (36, -196), (-26, -140), (22, -152), (66, -160), (-72, -122), (52, -122), (4, -112))) + _at(_APPLE, 54, -9),
     shadow=1, c="#5DB77F", c3="wood")

prop("bush", 156, 94, """
<path d="M-62 0C-84 -6 -82 -38 -62 -42C-64 -66 -38 -78 -22 -68C-14 -96 32 -98 38 -68C60 -74 76 -52 68 -36C84 -26 80 -4 62 0Z" fill="{c}"/>
<path d="M38 -68C60 -74 76 -52 68 -36C84 -26 80 -4 62 0H-62C-72 -3 -77 -11 -77 -19C-50 -2 -30 -22 0 -16C30 -12 52 -24 38 -68Z" fill="{c-}"/>
<g fill="{c+}" opacity=".7"><ellipse cx="-44" cy="-52" rx="11" ry="8" transform="rotate(-30 -44 -52)"/><ellipse cx="2" cy="-76" rx="14" ry="8" transform="rotate(-10 2 -76)"/></g>
<g fill="{c-}">""" + "".join(_at(_LEAF, *p) for p in ((-26, -34, .5, 30), (12, -44, .5, -20), (-50, -24, .4, -40), (22, -62, .4, 40))) + """</g>
""", shadow=1, c="green")

prop("sapling", 84, 164, """
<path d="M-30 0C-24 -14 20 -16 32 0Z" fill="{c2}"/><path d="M4 -11C16 -10 28 -8 32 0H8Z" fill="{c2-}"/>
<path d="M0 -8C2 -50 -4 -90 2 -138" stroke="#A8794F" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-1 -62C-10 -72 -16 -76 -22 -80M0 -82C10 -92 14 -96 22 -100M0 -106C-8 -114 -12 -118 -16 -122" stroke="#A8794F" stroke-width="4" stroke-linecap="round" fill="none"/>
<g fill="{c}">""" + _at(_LEAF, -20, -78, 1, -50) + _at(_LEAF, -14, -120, .9, -40) + _at(_LEAF, 2, -134, 1, -8) + _at(_LEAF, -12, -72, .7, -100) + """</g>
<g fill="{c-}">""" + _at(_LEAF, 20, -98, 1, 48) + _at(_LEAF, 3, -128, .8, 50) + _at(_LEAF, 12, -92, .7, 100) + "</g>",
     shadow=1, c="#6DBB6C", c2="#8A6350", desc="yosh nihol daraxt")

# --- gullar ------------------------------------------------------------------------------------------------------

_BLADE = '<path d="M0 0C-26 -2 -36 -20 -38 -40C-18 -38 -4 -24 0 0Z"/>'
_DAISY = '<path d="M0 -24V24M-24 0H24M-17 -17L17 17M-17 17L17 -17" stroke="{K}" stroke-width="15" stroke-linecap="round"/>'
_DAISY_C = '<circle r="11" fill="#FFC44D"/><path d="M4 -10A11 11 0 0 1 -6 9C4 8 8 -2 4 -10Z" fill="#F09E3A"/><circle cx="-4" cy="-4" r="2" fill="#FFF1D6"/>'
prop("flower", 72, 118, """
<path d="M0 0C4 -30 -4 -50 0 -80" stroke="{c2}" stroke-width="6" stroke-linecap="round" fill="none"/>
<g fill="{c2}">""" + _at(_BLADE, 1, -8, .8) + "</g>" + '<g fill="{c2-}">' + _at(_BLADE, 1, -22, .8, 0, -1) + """</g>
""" + _at(_DAISY.replace("K", "c-"), 0, -85, 1, 22) + _at(_DAISY.replace("K", "c"), 0, -85) + _at(_DAISY_C, 0, -85),
     hold=(0, -26), c="pink", c2="green")

prop("flowers", 170, 122, """
<g stroke="{c4}" stroke-width="6" stroke-linecap="round" fill="none"><path d="M-6 0C0 -30 -6 -56 0 -88M-28 0C-34 -20 -46 -34 -52 -60M20 0C28 -20 44 -34 52 -52"/></g>
<g fill="{c4}">""" + _at(_BLADE, -28, -2, .8) + _at(_BLADE, 22, -2, .9, 0, -1) + '</g><g fill="{c4-}">' + _at(_BLADE, -4, 0, .9) + _at(_BLADE, -2, 0, .9, 0, -1) + "</g>"
     + "".join(_at(_DAISY.replace("K", k), x, y, s, r) + _at(_DAISY_C, x, y, s) for k, x, y, s, r in (
         ("c", -52, -64, .9, 10), ("c3", 53, -56, .85, 0), ("c2", 0, -88, 1, 22))),
     hold=(0, -20), c="pink", c2="lilac", c3="#FF9C80", c4="green")

prop("rose", 64, 126, """
<path d="M0 0C-4 -30 2 -50 0 -72" stroke="{c2}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-1 -14L-8 -19L-2 -23ZM1 -48L8 -53L1 -57Z" fill="{c2}"/>
<g fill="{c2}">""" + _at(_BLADE, 0, -22, .74) + '</g><g fill="{c2-}">' + _at(_BLADE, 0, -30, .74, 0, -1) + """</g>
<path d="M-24 -100C-28 -116 -14 -126 0 -122C14 -126 28 -116 24 -100C26 -78 14 -68 0 -68C-14 -68 -26 -78 -24 -100Z" fill="{c-}"/>
<path d="M-14 -112C-10 -122 12 -122 15 -112C18 -98 10 -86 0 -84C-12 -86 -18 -98 -14 -112Z" fill="{c}"/>
<path d="M-6 -108C-4 -115 9 -114 9 -106C9 -98 -3 -98 -4 -104M-13 -106C-12 -92 6 -88 14 -100" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-26 -106C-34 -88 -24 -66 0 -66C10 -66 14 -70 16 -72C-2 -76 -10 -92 -26 -106Z" fill="{c}"/>
<path d="M26 -106C34 -88 24 -66 0 -66C-8 -66 -12 -69 -14 -71C6 -74 10 -92 26 -106Z" fill="{c-}"/>
<path d="M-24 -96C-24 -86 -18 -78 -10 -74" stroke="{c+}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M0 -60C-8 -58 -16 -62 -20 -70C-10 -68 -6 -70 0 -66C6 -70 10 -68 20 -70C16 -62 8 -58 0 -60Z" fill="{c2}"/>
""", hold=(0, -14), c="red", c2="forest")

prop("tulip", 62, 118, """
<path d="M0 0C3 -26 -2 -46 0 -72" stroke="{c2}" stroke-width="7" stroke-linecap="round" fill="none"/>
<path d="M0 0C-20 -10 -32 -36 -28 -62C-12 -46 -2 -26 0 0Z" fill="{c2}"/><path d="M0 0C16 -8 30 -28 28 -50C12 -38 2 -22 0 0Z" fill="{c2-}"/>
<path d="M0 -118C10 -110 16 -98 14 -84H-14C-16 -98 -10 -110 0 -118Z" fill="{c--}"/>
<path d="M-23 -112C-12 -108 0 -98 2 -66C-16 -64 -26 -76 -25 -92C-25 -100 -24 -106 -23 -112Z" fill="{c}"/>
<path d="M23 -112C12 -108 -4 -96 -4 -66C14 -62 26 -74 25 -92C25 -100 24 -106 23 -112Z" fill="{c-}"/>
<path d="M-18 -98C-19 -88 -15 -79 -9 -74" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", hold=(0, -14), c="coral", c2="green")

_PETAL = '<path d="M0 -20C-11 -30 -9 -44 0 -52C9 -44 11 -30 0 -20Z"/>'
prop("sunflower", 116, 208, """
<path d="M0 0C6 -50 -4 -100 0 -150" stroke="{c2}" stroke-width="10" stroke-linecap="round" fill="none"/>
<path d="M2 0C8 -50 0 -100 4 -150" stroke="{c2-}" stroke-width="4" fill="none"/>
<g fill="{c2}">""" + _at(_BLADE, 1, -34, 1.2) + '</g><g fill="{c2-}">' + _at(_BLADE, 2, -58, 1.2, 0, -1) + '</g><g fill="{c-}">'
     + _at(_spin(_PETAL, range(15, 360, 30)), 0, -154) + '</g><g fill="{c}">' + _at(_spin(_PETAL, range(0, 360, 30)), 0, -154) + """</g>
<circle cx="0" cy="-154" r="26" fill="#7A4D33"/>""" + _cres(0, -154, 26, "#5F3A2C") + '<circle cx="-2" cy="-156" r="14" fill="#93603F"/>'
     + _dots([(-8, -162), (3, -164), (-2, -155), (7, -154), (-10, -152), (1, -146), (-16, -166), (12, -168), (-17, -143), (14, -140), (0, -174)], "#4A2E26", 2),
     hold=(0, -40), c="#FFC83D", c2="green")

prop("wilted-flower", 92, 104, """
<path d="M-18 0C-20 -34 -22 -84 4 -92C20 -96 28 -82 28 -66" stroke="{c2}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-20 -26C-32 -34 -42 -24 -44 -6C-30 -4 -22 -14 -20 -26Z" fill="{c2}"/><path d="M-20 -42C-6 -44 4 -32 2 -14C-12 -16 -20 -26 -20 -42Z" fill="{c2-}"/>
<g fill="{c-}"><path d="M22 -58C8 -56 6 -38 10 -26C20 -30 26 -44 26 -56Z"/><path d="M34 -58C46 -56 48 -40 44 -28C34 -32 28 -46 30 -56Z"/></g>
<g fill="{c}"><path d="M26 -60C14 -52 14 -34 20 -20C28 -28 30 -46 30 -58Z"/><path d="M30 -60C40 -52 40 -36 34 -22C26 -30 26 -48 27 -58Z"/></g>
<path d="M18 -58C16 -70 38 -72 38 -58C34 -50 22 -50 18 -58Z" fill="#B98A3E"/>
<path d="M4 -2C6 -10 18 -10 22 -3C16 2 8 2 4 -2ZM30 -4C36 -9 44 -7 46 -1C40 1 34 0 30 -4Z" fill="{c}"/>
""", c="#C99AAE", c2="#9B9A5C")

prop("bouquet", 124, 158, """
<g fill="{c4}">""" + "".join(_at(_LEAF, *p) for p in ((-40, -96, 1.2, -50), (40, -96, 1.2, 50), (-20, -128, 1.1, -20), (22, -126, 1.1, 22), (0, -120, 1.2))) + "</g>"
     + "".join(_at(_DAISY.replace("K", k + "-"), x, y, .85, 22) + _at(_DAISY.replace("K", k), x, y, .85) + _at(_DAISY_C, x, y, .8) for k, x, y in (
         ("c2", -34, -98), ("c2", 34, -96), ("c", 0, -118), ("c", 0, -84))) + """
<path d="M-50 -80C-34 -62 -18 -72 0 -62C18 -72 34 -62 50 -80L12 -26H-12Z" fill="{c3}"/>
<path d="M50 -80C34 -62 18 -72 0 -62L4 -26H12Z" fill="{c3-}"/><path d="M-12 -26L-24 0H24L12 -26Z" fill="{c3}"/><path d="M4 -26L8 0H24L12 -26Z" fill="{c3-}"/>
<path d="M0 -27C-10 -40 -28 -36 -26 -26C-24 -16 -8 -18 0 -27C8 -18 24 -16 26 -26C28 -36 10 -40 0 -27Z" fill="{c}"/><rect x="-15" y="-32" width="30" height="10" rx="5" fill="{c-}"/>
""", hold=(0, -24), c="coral", c2="lilac", c3="#FFE9CC", c4="green")

# --- barg, urug', nihol ------------------------------------------------------------------------------------------

prop("grass", 134, 52, """
<path d="M-62 0C-62 -16 -66 -24 -67 -32C-54 -26 -48 -14 -46 0ZM-34 0C-36 -22 -42 -36 -48 -46C-30 -40 -20 -22 -18 0ZM8 0C6 -22 -2 -36 -2 -52C12 -40 24 -20 24 0ZM42 0C44 -18 52 -32 62 -40C62 -26 62 -12 58 0Z" fill="{c-}"/>
<path d="M-50 0C-50 -18 -46 -30 -42 -36C-34 -24 -32 -12 -32 0ZM-24 0C-24 -20 -18 -36 -12 -46C-4 -34 -2 -14 -4 0ZM-8 0C-4 -18 4 -28 14 -36C14 -24 12 -10 10 0ZM22 0C22 -20 30 -34 38 -44C44 -30 44 -12 42 0ZM52 0C54 -10 60 -18 67 -24C68 -14 66 -6 64 0Z" fill="{c}"/>
<path d="M-15 -34C-17 -26 -18 -18 -18 -10M35 -32C32 -24 30 -18 30 -10" stroke="{c+}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="#6DBB6C")

prop("leaf", 68, 98, """
<path d="M4 -24C2 -14 -2 -6 -8 0" stroke="{c-}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M4 -20C-28 -24 -36 -54 -26 -74C-18 -88 2 -88 18 -98C34 -74 40 -38 4 -20Z" fill="{c}"/>
<path d="M4 -20C40 -38 34 -74 18 -98C14 -74 8 -46 4 -20Z" fill="{c-}"/>
<path d="M4 -22C8 -46 12 -66 16 -84M7 -42C0 -46 -10 -48 -16 -46M10 -58C4 -64 -6 -68 -14 -66M8 -42C14 -48 20 -52 26 -52M11 -58C16 -64 20 -68 24 -70" stroke="{c+}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", hold=(-6, -6), c="green")

_MAPLE = """<path d="M0 0V-20" stroke="{K-}" stroke-width="5" stroke-linecap="round"/>
<path d="M0 -18C-12 -16 -18 -12 -26 -14L-22 -24C-32 -28 -40 -36 -45 -44L-35 -48L-40 -64L-24 -58L-20 -66L-10 -52L-14 -78L-6 -74L0 -92L6 -74L14 -78L10 -52L20 -66L24 -58L40 -64L35 -48L45 -44C40 -36 32 -28 22 -24L26 -14C18 -12 12 -16 0 -18Z" fill="{K}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>
<path d="M0 -92L6 -74L14 -78L10 -52L20 -66L24 -58L40 -64L35 -48L45 -44C40 -36 32 -28 22 -24L26 -14C18 -12 12 -16 0 -18Z" fill="{K-}" opacity=".8"/>
<path d="M0 -20V-72M0 -24L-28 -46M0 -24L28 -46" stroke="{K+}" stroke-width="3" stroke-linecap="round" fill="none"/>"""
prop("autumn-leaf", 94, 96, _MAPLE.replace("{K", "{c"), hold=(0, -4), c="#F47B4A", desc="zarang bargi")

_BIG = ('<path d="M0 0C-24 -4 -30 -28 0 -54C30 -28 24 -4 0 0Z" fill="{K}"/><path d="M0 0C24 -4 30 -28 0 -54Z" fill="{K-}"/>'
        '<path d="M0 8V-40M0 -16L-9 -24M0 -16L9 -24" stroke="{K-}" stroke-width="3" stroke-linecap="round" fill="none"/>')
prop("leaves-falling", 190, 184, _at(_MAPLE.replace("{K", "{c"), -46, -104, .72, -24) + _at(_BIG.replace("{K", "{c2"), 38, -128, .9, 58)
     + _at(_MAPLE.replace("{K", "{c3"), 58, -36, .6, 30) + _at(_BIG.replace("{K", "{c"), 4, -76, .7, -120) + _at(_BIG.replace("{K", "{c2"), -52, -14, .8, -70) + """
<path d="M-78 -132C-86 -118 -80 -106 -88 -92M28 -168C40 -174 48 -166 60 -174M74 -128C84 -118 76 -108 86 -96M-6 -34C2 -26 10 -34 18 -26M-20 -160C-12 -166 -8 -160 0 -166" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".35"/>
""", c="#F47B4A", c2="#FFC04D", c3="#D9534F")

prop("seed", 76, 58, """
<path d="M-6 -57C16 -52 24 -28 14 -10C6 4 -14 4 -21 -9C-30 -27 -20 -46 -6 -57Z" fill="{c}"/>
<path d="M-6 -57C16 -52 24 -28 14 -10C6 4 -14 4 -21 -9C0 -6 10 -24 -6 -57Z" fill="{c-}"/>
<path d="M-6 -48C-2 -34 -2 -20 -7 -8M4 -44C11 -34 12 -20 7 -10" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".6"/><path d="M-17 -26C-17 -34 -15 -39 -12 -43" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M22 -2C16 -10 22 -22 34 -24C40 -14 36 -2 22 -2Z" fill="{c}"/><path d="M34 -24C40 -14 36 -2 22 -2C32 -6 34 -14 34 -24Z" fill="{c-}"/>
<path d="M-28 0C-37 -3 -39 -13 -34 -22C-24 -18 -21 -6 -28 0Z" fill="{c+}"/>
""", c="#B07A4C")

_MOUND = '<path d="M-38 0C-32 -10 -24 -18 -12 -19C-2 -22 14 -21 22 -16C32 -12 36 -6 40 0Z" fill="{K}"/><path d="M14 -20C28 -16 36 -8 40 0H10C20 -6 22 -12 14 -20Z" fill="{K-}"/><g fill="{K+}"><circle cx="-16" cy="-9" r="3"/><circle cx="4" cy="-6" r="2"/><circle cx="-4" cy="-14" r="2"/></g>'
_SPROUT = ('<path d="M0 0C2 -12 -2 -22 0 -34" stroke="{c-}" stroke-width="6" stroke-linecap="round" fill="none"/>'
           '<path d="M0 -30C-6 -48 -22 -54 -38 -52C-36 -36 -20 -26 0 -30Z" fill="{c}"/><path d="M0 -30C2 -50 18 -60 36 -60C36 -42 20 -28 0 -30Z" fill="{c-}"/>'
           '<path d="M-4 -33C-14 -38 -20 -42 -28 -46" stroke="{c+}" stroke-width="3" stroke-linecap="round" fill="none"/>')
prop("seedling", 82, 84, _at(_SPROUT, 0, -18, 1.08) + _MOUND.replace("{K", "{c2"), c="#6DBB6C", c2="#8A6350")

prop("plant-stages", 460, 196, "".join(_at(_MOUND.replace("{K", "{c2"), x, 0, s) for x, s in ((-184, 1),)) + """
<path d="M-190 -30C-182 -38 -170 -34 -168 -24C-176 -16 -188 -20 -190 -30Z" fill="#D9A066"/><path d="M-168 -24C-176 -16 -188 -20 -190 -30C-184 -26 -176 -24 -168 -24Z" fill="#B98050"/>
""" + _at(_SPROUT, -78, -16, .9) + _at(_MOUND.replace("{K", "{c2"), -78, 0) + """
<path d="M36 -14C40 -46 32 -72 36 -104" stroke="{c-}" stroke-width="7" stroke-linecap="round" fill="none"/>
<g fill="{c}">""" + _at(_BLADE, 36, -28, .9) + _at(_BLADE, 35, -66, .8) + _at(_LEAF, 36, -96, 1, -20) + '</g><g fill="{c-}">' + _at(_BLADE, 37, -42, .9, 0, -1)
     + _at(_BLADE, 35, -78, .7, 0, -1) + _at(_LEAF, 36, -96, .9, 34) + "</g>" + _at(_MOUND.replace("{K", "{c2"), 36, 0) + """
<path d="M158 -10C162 -40 160 -60 160 -90H172C172 -60 170 -40 176 -10Z" fill="#7A4D33"/>
<circle cx="138" cy="-110" r="27" fill="{c-}"/><circle cx="194" cy="-108" r="27" fill="{c-}"/><circle cx="166" cy="-150" r="42" fill="{c}"/><circle cx="148" cy="-118" r="25" fill="{c}"/><circle cx="184" cy="-120" r="24" fill="{c}"/><circle cx="152" cy="-166" r="12" fill="{c+}" opacity=".6"/>
""" + _at(_MOUND.replace("{K", "{c2"), 167, 0, 1.2) + '<g fill="{c3}">' + "".join(
         f'<path d="M{x} -34H{x + 16}V-41L{x + 28} -30L{x + 16} -19V-26H{x}Z"/>' for x in (-144, -34, 82)) + "</g>",
     c="#5DB77F", c2="#8A6350", c3="lilac", desc="o'sish bosqichlari: urug', nihol, o'simlik, daraxt")

# --- yog'och, butoq, o'rmon --------------------------------------------------------------------------------------

prop("log", 196, 66, """
<path d="M-70 -60H76C100 -60 100 0 76 0H-70Z" fill="{c}"/><path d="M-70 -20C-20 -14 40 -24 93 -18C90 -7 84 0 76 0H-70Z" fill="{c-}"/>
<path d="M20 -56C16 -66 22 -72 32 -70C40 -72 46 -66 42 -54Z" fill="{c-}"/><ellipse cx="32" cy="-69" rx="10" ry="4" fill="{c2}" transform="rotate(6 32 -69)"/>
<path d="M-34 -48H0M54 -46H72M-26 -32H20M42 -30H84M-30 -12H-4M18 -10H60" stroke="{c--}" stroke-width="4" stroke-linecap="round" opacity=".55"/>
<ellipse cx="-70" cy="-30" rx="26" ry="30" fill="{c-}"/><ellipse cx="-71" cy="-30" rx="21" ry="25" fill="{c2}"/>
<g fill="none" stroke="{c2-}" stroke-width="3"><ellipse cx="-71" cy="-30" rx="14" ry="17"/><ellipse cx="-71" cy="-30" rx="7" ry="9"/></g>
""", shadow=1, c="brown", c2="#E9C08F")

prop("stump", 150, 88, """
<path d="M-50 -70C-48 -40 -52 -20 -74 -4C-60 2 -44 -6 -34 0C-22 4 -8 -4 6 0C20 4 34 -6 46 0C56 4 66 2 74 -4C54 -16 50 -40 50 -70Z" fill="{c}"/>
<path d="M16 -58C20 -30 12 -14 18 0C28 2 36 -4 46 0C56 4 66 2 74 -4C54 -16 50 -40 50 -70Z" fill="{c-}"/>
<path d="M-34 -46C-32 -34 -34 -24 -38 -16M-12 -40V-20M34 -44C32 -34 34 -26 38 -18" stroke="{c--}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".6"/>
<ellipse cx="0" cy="-70" rx="51" ry="18" fill="{c-}"/><ellipse cx="0" cy="-72" rx="46" ry="15" fill="{c2}"/>
<g fill="none" stroke="{c2-}" stroke-width="3"><ellipse cx="0" cy="-72" rx="32" ry="10"/><ellipse cx="0" cy="-72" rx="17" ry="5"/></g>
<path d="M-60 -8C-66 -24 -76 -22 -72 0H-50C-46 -14 -54 -20 -60 -8Z" fill="#6DBB6C"/>
""", shadow=1, c="brown", c2="#E9C08F")

prop("branch", 196, 92, """
<path d="M-94 -30C-50 -34 -10 -28 30 -42C54 -50 74 -54 94 -70" stroke="{c}" stroke-width="10" stroke-linecap="round" fill="none"/>
<path d="M-40 -31C-22 -44 -16 -54 -6 -70M16 -37C34 -26 46 -22 62 -20" stroke="{c}" stroke-width="7" stroke-linecap="round" fill="none"/>
<path d="M-94 -27C-50 -30 -10 -24 32 -38" stroke="{c-}" stroke-width="4" stroke-linecap="round" fill="none"/><ellipse cx="-95" cy="-30" rx="3" ry="5" fill="#E9C08F"/>
<g fill="{c2}">""" + "".join(_at(_LEAF, *p) for p in ((-6, -66, .8, 20), (-26, -44, .9, -62), (52, -52, 1, -12), (88, -66, .8, -10), (26, -42, .8, -40))) + '</g><g fill="{c2-}">'
     + "".join(_at(_LEAF, *p) for p in ((-16, -54, .9, 84), (62, -20, 1, 84), (38, -28, .9, 160), (76, -58, .9, 118), (-62, -30, .8, 150))) + "</g>",
     hold=(-72, -31), c="brown", c2="green")

_PINE_S = ('<path d="M-6 0V-40H6V0Z" fill="#7A4D33"/><path d="M0 -110L-40 -22H40ZM0 -148L-30 -76H30Z" fill="{K-}" stroke="{K-}" stroke-width="6" stroke-linejoin="round"/>'
           '<path d="M0 -110L-40 -22H4L10 -76ZM0 -148L-30 -76H6Z" fill="{K}" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>')
_ROUND_S = ('<path d="M-6 0V-70H7V0Z" fill="#7A4D33"/><path d="M-44 -86C-48 -122 -24 -148 0 -148C26 -148 48 -122 44 -88C42 -54 24 -44 0 -44C-24 -44 -42 -56 -44 -86Z" fill="{K}"/>'
            '<path d="M0 -148C26 -148 48 -122 44 -88C42 -54 24 -44 0 -44C-12 -44 -22 -47 -30 -52C10 -60 22 -96 0 -148Z" fill="{K-}"/>')
prop("forest-row", 580, 234, "".join(_at(t.replace("{K", "{c2"), x, y, s) for t, x, y, s in (
    (_PINE_S, -196, -14, 1.4), (_ROUND_S, -92, -14, 1.35), (_PINE_S, 14, -14, 1.44), (_ROUND_S, 116, -14, 1.3), (_PINE_S, 214, -14, 1.35)))
     + "".join(_at(t.replace("{K", "{c"), x, y, s) for t, x, y, s in (
         (_ROUND_S, -238, -8, 1.05), (_PINE_S, -142, -4, 1.2), (_ROUND_S, -36, -6, 1.15), (_PINE_S, 66, -4, 1.12), (_ROUND_S, 164, -6, 1.1), (_PINE_S, 244, -6, .98)))
     + '<path d="M-290 0C-270 -20 -220 -12 -180 -14C-100 -22 -40 -8 40 -14C120 -20 200 -10 250 -14C274 -16 286 -8 290 0Z" fill="{c+}"/>',
     c="green", c2="forest", desc="o'rmon qatori — fonga")

prop("cactus", 134, 196, """
<path d="M-60 -124C-60 -140 -36 -140 -36 -124V-96C-36 -86 -30 -84 -20 -84V-60C-46 -60 -60 -72 -60 -92Z" fill="{c}"/>
<path d="M64 -146C64 -162 40 -162 40 -146V-112C40 -102 34 -100 22 -100V-76C50 -76 64 -88 64 -108Z" fill="{c-}"/>
<path d="M-24 0V-164C-24 -196 24 -196 24 -164V0Z" fill="{c}"/><path d="M6 0V-187C16 -185 24 -178 24 -164V0Z" fill="{c-}"/>
<path d="M-12 -164V-14M-48 -122V-92C-48 -84 -42 -76 -34 -74M52 -144V-112" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-4 -146L2 -140M-4 -140L2 -146M10 -112L16 -106M10 -106L16 -112M-4 -84L2 -78M-4 -78L2 -84M10 -48L16 -42M10 -42L16 -48M-4 -24L2 -18M-4 -18L2 -24" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity=".85"/>
<g fill="{c2}"><path d="M0 -184C-14 -184 -18 -194 -14 -200C-8 -196 -6 -196 0 -204C6 -196 8 -196 14 -200C18 -194 14 -184 0 -184Z" transform="translate(0 8)"/><circle cx="52" cy="-160" r="6"/></g>
<path d="M-44 0C-36 -14 34 -14 46 0Z" fill="#E2BE86"/>
""", shadow=1, c="#58B07C", c2="pink")

# --- suv ---------------------------------------------------------------------------------------------------------

prop("wave", 264, 154, """
<path d="M-132 0V-34C-98 -40 -72 -66 -46 -100C-20 -136 20 -154 58 -148C94 -142 114 -112 106 -82C96 -100 80 -108 62 -100C34 -88 24 -50 56 -32C80 -20 108 -22 132 -26V0Z" fill="{c}"/>
<path d="M-132 0V-14C-80 -14 -50 -50 -30 -84C-10 -112 30 -124 62 -100C34 -88 24 -50 56 -32C80 -20 108 -22 132 -26V0Z" fill="{c-}"/>
<path d="M-96 -8C-50 -24 -30 -62 -8 -88C6 -104 24 -108 40 -104M-44 -6C-10 -22 -10 -56 14 -82" stroke="{c+}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-52 -92C-24 -134 18 -154 58 -148C94 -142 114 -112 106 -80C100 -90 94 -94 87 -92C82 -106 70 -112 60 -106C52 -120 38 -120 30 -112C20 -124 4 -118 0 -106C-12 -112 -24 -104 -28 -92C-36 -98 -46 -96 -52 -92Z" fill="{c2}"/>
<g fill="{c2}"><circle cx="117" cy="-94" r="6"/><circle cx="122" cy="-116" r="4"/><circle cx="104" cy="-62" r="5"/><circle cx="108" cy="-138" r="5"/>
<path d="M40 -26C44 -42 58 -42 64 -34C72 -44 86 -40 88 -30C98 -38 110 -34 112 -24C120 -28 128 -28 132 -26V-14C100 -10 64 -12 40 -26Z"/></g>
""", c="#4FA3E3", c2="white")


def _swell(y, step, start, end, amp, down=0):
    """Uchli cho'qqili to'lqin chizig'i (chapdan o'ngga), pastgacha yopiq shakl."""
    n = round((end - start) / step)
    return f"M{start} {down}V{y}" + "".join(f"q{step // 2} {amp} {step} 0" for _ in range(n)) + f"V{down}Z"


prop("waves", 440, 84, f"""
<path d="{_swell(-76, 88, -220, 220, 30)}" fill="{{c-}}"/><path d="M-220 0V-46q28 22 48 -4{"q44 32 88 0" * 4}q16 16 40 6V0Z" fill="{{c}}"/>
<path d="{_swell(-28, 88, -220, 220, 26)}" fill="{{c+}}"/>
<path d="M-126 -70q-12 6 -22 6M50 -70q-12 6 -22 6M138 -70q-12 6 -22 6M-166 -44q12 8 22 8M10 -44q12 8 22 8M98 -44q12 8 22 8M-126 -22q-14 7 -26 7M-38 -22q-14 7 -26 7M138 -22q-14 7 -26 7" stroke="{{c2}}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".9"/>
""", c="#4FA3E3", c2="white")

prop("waterfall", 350, 344, """
<path d="M-172 -6V-286C-172 -306 -150 -314 -110 -312H110C150 -314 172 -304 172 -286V-6Z" fill="{c2-}"/>
<path d="M-172 -6V-286C-150 -300 -96 -296 -70 -290C-62 -240 -80 -200 -66 -150C-58 -100 -76 -60 -66 -6Z" fill="{c2}"/>
<path d="M172 -6V-286C150 -300 96 -296 70 -290C62 -240 80 -200 66 -150C58 -100 76 -60 66 -6Z" fill="{c2}"/>
<path d="M-150 -236L-122 -254L-98 -232L-106 -204L-140 -198ZM-156 -116L-132 -146L-98 -128L-92 -98L-134 -84ZM104 -226L126 -252L154 -232L148 -198L114 -196ZM96 -122L120 -146L148 -124L140 -86L106 -88ZM-108 -52L-90 -60L-84 -40L-100 -36ZM98 -50L112 -62L128 -46L114 -38Z" fill="{c2+}" opacity=".5" stroke="{c2+}" stroke-width="8" stroke-linejoin="round"/>
<path d="M-70 -314H70C74 -260 66 -200 74 -140C78 -90 76 -50 84 -14H-84C-76 -50 -78 -90 -74 -140C-66 -200 -74 -260 -70 -314Z" fill="{c}"/>
<path d="M36 -314H70C74 -260 66 -200 74 -140C78 -90 76 -50 84 -14H44C52 -110 30 -200 36 -314Z" fill="{c-}"/>
<path d="M-48 -292V-220M-52 -180V-70M-20 -300V-250M-24 -214V-130M-16 -96V-50M10 -290V-190M14 -150V-60M46 -270V-220M52 -170V-90" stroke="{c++}" stroke-width="7" stroke-linecap="round"/>
<path d="M-175 -290C-180 -318 -150 -326 -136 -318C-124 -334 -100 -330 -94 -318C-76 -324 -58 -310 -64 -292C-84 -278 -90 -294 -104 -284C-120 -274 -130 -292 -146 -282C-160 -274 -172 -280 -175 -290ZM175 -290C180 -318 150 -326 136 -318C124 -334 100 -330 94 -318C76 -324 58 -310 64 -292C84 -278 90 -294 104 -284C120 -274 130 -292 146 -282C160 -274 172 -280 175 -290Z" fill="#6DBB8C"/>
<ellipse cx="0" cy="-22" rx="175" ry="22" fill="{c}"/><path d="M-140 -14H-100M96 -10H140M-30 -6H20" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
<path d="M-104 -22C-112 -40 -90 -54 -76 -44C-70 -62 -44 -62 -38 -48C-26 -64 0 -62 4 -48C16 -62 40 -60 44 -46C58 -58 78 -52 80 -40C98 -44 110 -32 102 -22C60 -14 -60 -14 -104 -22Z" fill="#FFFFFF"/>
<path d="M-104 -22C-60 -30 40 -26 102 -22C60 -14 -60 -14 -104 -22Z" fill="{c++}"/>
""", c="#6DB9E8", c2="#9A8E9E")

prop("river-piece", 480, 152, """
<path d="M-240 0C-236 -60 -180 -122 -60 -140C40 -154 160 -142 210 -92C232 -66 240 -30 240 0Z" fill="{c2}"/>
<path d="M240 0C240 -30 232 -66 210 -92C196 -106 178 -117 158 -125C190 -80 170 -30 130 0Z" fill="{c2-}"/>
<path d="M44 -144C24 -130 -58 -126 -62 -104C-66 -80 14 -82 4 -62C-6 -42 -108 -34 -132 0H92C100 -26 124 -40 120 -66C114 -98 12 -94 14 -106C18 -118 72 -126 82 -141Z" fill="#E8D3A2"/>
<path d="M50 -144C30 -130 -50 -124 -56 -104C-62 -84 20 -84 10 -62C0 -40 -100 -32 -124 0H84C92 -26 118 -40 114 -66C108 -94 2 -90 6 -106C10 -120 66 -128 76 -142Z" fill="{c}"/>
<path d="M10 -62C0 -40 -100 -32 -124 0H-84C-50 -30 30 -36 34 -62C36 -84 -40 -84 -34 -104C-30 -118 30 -124 56 -144L50 -144C30 -130 -50 -124 -56 -104C-62 -84 20 -84 10 -62Z" fill="{c-}" opacity=".6"/>
<path d="M44 -48C54 -52 62 -48 72 -54M-20 -16C0 -22 10 -12 30 -18M46 -78C56 -80 62 -76 72 -76M-22 -104C-16 -108 -10 -108 -4 -110M34 -8H60" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-160 -42C-162 -56 -166 -62 -172 -68M-160 -42C-159 -58 -156 -66 -152 -74M-160 -42C-154 -52 -148 -56 -142 -58M164 -52C162 -64 158 -70 154 -74M164 -52C165 -66 168 -74 172 -80M164 -52C170 -60 176 -64 182 -64" stroke="{c2--}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M112 -18C114 -32 136 -32 138 -18Z M-96 -60C-94 -72 -74 -72 -72 -60Z" fill="#A6A8BC"/><circle cx="-190" cy="-22" r="5" fill="#FFD25E"/><circle cx="-108" cy="-98" r="4" fill="#FFFFFF"/><circle cx="196" cy="-24" r="5" fill="#F59CBB"/>
""", c="#6DB9E8", c2="#7CC58C", desc="burilib oqayotgan daryo bo'lagi")

prop("pond", 350, 124, """
<path d="M-174 -38C-178 -66 -120 -82 -40 -84C50 -88 170 -74 174 -40C176 -10 100 0 0 0C-90 0 -172 -8 -174 -38Z" fill="{c2}"/>
<path d="M-150 -42C-152 -62 -100 -72 -36 -74C40 -76 148 -66 150 -42C150 -18 84 -10 0 -10C-80 -10 -148 -18 -150 -42Z" fill="{c-}"/>
<path d="M-142 -38C-140 -56 -96 -64 -34 -66C40 -68 140 -60 142 -38C140 -18 84 -10 0 -10C-80 -10 -140 -18 -142 -38Z" fill="{c}"/>
<path d="M-60 -50H-10M-90 -28H-64M34 -54H64M20 -20H70" stroke="{c++}" stroke-width="4" stroke-linecap="round" opacity=".9"/>
<g fill="#4FAE78"><path d="M-22 -34L-44 -40C-34 -48 -2 -46 0 -36C0 -26 -40 -24 -46 -32Z"/><path d="M78 -34L100 -40C92 -48 60 -46 58 -36C58 -26 94 -26 102 -34Z"/></g>
<path d="M-20 -40C-32 -46 -30 -54 -26 -56C-22 -54 -22 -58 -18 -62C-14 -58 -14 -54 -10 -56C-6 -52 -8 -46 -20 -40Z" fill="#F59CBB"/>
<path d="M118 -56C120 -80 116 -90 118 -104M132 -54C136 -76 134 -86 138 -98M144 -52C148 -70 154 -78 160 -84M-146 -46C-150 -66 -156 -74 -162 -80M-136 -50C-138 -72 -136 -80 -136 -90" stroke="#3E9A6B" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M118 -96V-116M138 -90L140 -108" stroke="#8A5A3C" stroke-width="9" stroke-linecap="round"/>
""", c="#6DB9E8", c2="#7CC58C")

prop("ice", 156, 108, """
<ellipse cx="0" cy="-6" rx="78" ry="7" fill="{c++}"/>
<path d="M-28 -84L10 -106L44 -92L40 -40L4 -30L-26 -46Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round"/><path d="M-28 -84L10 -106L44 -92L8 -72Z" fill="{c++}" stroke="{c++}" stroke-width="6" stroke-linejoin="round"/><path d="M8 -72L44 -92L40 -40L4 -30Z" fill="{c-}"/>
<path d="M-68 -54L-38 -66L-6 -56L-8 -14L-34 -6L-66 -16Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round"/><path d="M-68 -54L-38 -66L-6 -56L-34 -44Z" fill="{c++}" stroke="{c++}" stroke-width="6" stroke-linejoin="round"/><path d="M-34 -44L-6 -56L-8 -14L-34 -6Z" fill="{c-}"/>
<path d="M4 -48L36 -58L68 -46L66 -12L32 -4L6 -12Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round"/><path d="M4 -48L36 -58L68 -46L34 -36Z" fill="{c++}" stroke="{c++}" stroke-width="6" stroke-linejoin="round"/><path d="M34 -36L68 -46L66 -12L32 -4Z" fill="{c-}"/>
<path d="M-56 -40L-54 -24M14 -36L16 -20M-14 -70L-12 -60M50 -32L44 -24L50 -16M-18 -40L-24 -32" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity=".9"/>
""", c="#A5D8F3", desc="muz bo'laklari")

prop("iceberg", 350, 300, """
<path d="M-174 -170H174V-24C174 -10 164 0 150 0H-150C-164 0 -174 -10 -174 -24Z" fill="{c2}" opacity=".85"/>
<path d="M-122 -166H118L132 -120L100 -90L84 -44L34 -14L-20 -26L-70 -52L-92 -100L-134 -130Z" fill="{c2+}" stroke="{c2+}" stroke-width="8" stroke-linejoin="round"/>
<path d="M20 -166H118L132 -120L100 -90L84 -44L34 -14L48 -80L16 -118Z" fill="{c2}" opacity=".7"/><path d="M-90 -140L-60 -110M-46 -70L-10 -50" stroke="{c2++}" stroke-width="6" stroke-linecap="round"/>
<path d="M-108 -170L-92 -214L-58 -228L-30 -276L4 -294L36 -254L58 -240L78 -200L106 -170Z" fill="{c}" stroke="{c}" stroke-width="8" stroke-linejoin="round"/>
<path d="M4 -294L36 -254L58 -240L78 -200L106 -170H24L40 -206L12 -236Z" fill="{c-}" stroke="{c-}" stroke-width="6" stroke-linejoin="round"/>
<path d="M-58 -228L-30 -276L-14 -232L-40 -204L-30 -170H-56L-66 -200Z" fill="#CFE7F7"/>
<path d="M-174 -176q22 14 44 0q22 14 43 0q22 14 44 0q22 14 43 0q22 14 44 0q22 14 43 0q22 14 44 0q22 14 43 0V-160H-174Z" fill="{c2-}"/>
<path d="M-150 -146H-128M136 -90H156M-156 -60H-132M112 -28H140" stroke="{c2++}" stroke-width="4" stroke-linecap="round" opacity=".7"/>
""", c="#F4FAFF", c2="#58A9DE", desc="ustki qismi suvdan chiqqan, pastkisi suv ostida")

prop("cave", 390, 270, """
<path d="M-194 0C-196 -50 -176 -84 -152 -110C-146 -160 -104 -200 -62 -214C-30 -262 40 -278 76 -246C120 -240 146 -200 150 -160C180 -130 198 -60 194 0Z" fill="{c}"/>
<path d="M76 -246C120 -240 146 -200 150 -160C180 -130 198 -60 194 0H104C120 -60 100 -130 70 -160C90 -190 92 -220 76 -246Z" fill="{c-}"/>
<path d="M-152 -110C-146 -160 -104 -200 -62 -214C-60 -190 -84 -170 -96 -144C-110 -120 -132 -112 -152 -110ZM-30 -240C0 -264 40 -270 66 -252C50 -232 4 -222 -30 -240Z" fill="{c+}" opacity=".7"/>
<path d="M-108 0C-114 -60 -96 -120 -54 -148C-20 -170 36 -168 66 -142C104 -110 114 -56 106 0Z" fill="{c--}"/>
<path d="M-90 0C-94 -54 -78 -106 -44 -130C-16 -148 28 -148 54 -126C86 -98 94 -50 88 0Z" fill="#332B4A"/>
<path d="M-48 0C-50 -40 -36 -72 0 -76C36 -74 50 -40 46 0Z" fill="#241D38"/>
<path d="M-58 -118L-48 -84L-38 -133ZM-22 -139L-14 -98L-4 -143ZM20 -142L28 -108L38 -136ZM54 -126L60 -94L70 -108Z" fill="{c--}"/>
<path d="M-190 0C-190 -30 -160 -44 -138 -30C-120 -40 -100 -24 -100 0ZM112 0C110 -24 132 -36 148 -24C166 -34 188 -20 188 0Z" fill="{c-}"/><path d="M-170 -22C-162 -30 -152 -30 -144 -24M130 -18C136 -24 142 -24 148 -20" stroke="{c+}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-70 -212C-64 -230 -50 -226 -44 -234C-36 -244 -24 -240 -22 -230C-36 -220 -52 -212 -70 -212ZM-195 0C-196 -14 -186 -18 -180 -12C-174 -20 -162 -16 -160 0ZM156 0C156 -14 168 -20 176 -12C184 -18 194 -12 194 0Z" fill="#6DBB8C"/>
""", c="#9A94AC")

prop("drop", 54, 76, """
<path d="M0 -76C10 -54 27 -42 27 -25C27 -10 15 0 0 0C-15 0 -27 -10 -27 -25C-27 -42 -10 -54 0 -76Z" fill="{c}"/>
<path d="M0 -76C10 -54 27 -42 27 -25C27 -10 15 0 0 0C-6 0 -12 -2 -17 -5C16 -8 18 -38 0 -76Z" fill="{c-}"/>
<path d="M-17 -26C-17 -34 -13 -40 -9 -45" stroke="{c++}" stroke-width="6" stroke-linecap="round" fill="none"/>
""", c="#5CB1EC")

prop("puddle", 196, 48, """
<path d="M-96 -18C-98 -34 -70 -36 -52 -36C-36 -50 10 -48 26 -40C52 -46 74 -40 76 -30C92 -30 100 -20 92 -12C78 0 48 -4 30 -2C0 4 -30 0 -48 -4C-74 -2 -94 -6 -96 -18Z" fill="{c}"/>
<path d="M-96 -18C-60 -10 -40 -16 0 -12C40 -8 70 -14 94 -22C98 -18 96 -15 92 -12C78 0 48 -4 30 -2C0 4 -30 0 -48 -4C-74 -2 -94 -6 -96 -18Z" fill="{c-}"/>
<path d="M-60 -28C-46 -36 -20 -40 0 -38M14 -34H26" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/><ellipse cx="44" cy="-24" rx="18" ry="5" fill="none" stroke="{c++}" stroke-width="3"/>
""", c="#6DB9E8")

prop("shell", 92, 82, """
<path d="M-20 -14L-24 -2C-10 2 10 2 24 -2L20 -14Z" fill="{c-}"/>
<path d="M0 -8C-30 -12 -48 -36 -45 -52C-44 -60 -36 -62 -32 -60C-32 -70 -22 -76 -15 -72C-12 -82 12 -82 15 -72C22 -76 32 -70 32 -60C36 -62 44 -60 45 -52C48 -36 30 -12 0 -8Z" fill="{c}"/>
<path d="M0 -8C12 -30 18 -50 15 -72C22 -76 32 -70 32 -60C36 -62 44 -60 45 -52C48 -36 30 -12 0 -8Z" fill="{c-}"/>
<path d="M0 -12L-32 -58M0 -12L-15 -70M0 -12L15 -70M0 -12L32 -58" stroke="{c--}" stroke-width="3" stroke-linecap="round" opacity=".6"/>
<path d="M-38 -48C-37 -40 -32 -32 -27 -27M-22 -64L-17 -48M-4 -73H4" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="#FFAF9C")

# --- sayyoralar --------------------------------------------------------------------------------------------------


def _band(cy, r, y1, y2, fill, bend=8, op=1):
    """Doira ichidagi ko'ndalang yo'l (y1..y2 — markazga nisbatan)."""
    x1, y1a = round(math.sqrt(r * r - y1 * y1)), cy + y1
    x2, y2a = round(math.sqrt(r * r - y2 * y2)), cy + y2
    o = f' opacity="{op}"' if op != 1 else ""
    return (f'<path d="M-{x1} {y1a}Q0 {y1a + bend * 2} {x1} {y1a}A{r} {r} 0 0 1 {x2} {y2a}'
            f'Q0 {y2a + bend * 2} -{x2} {y2a}A{r} {r} 0 0 1 -{x1} {y1a}Z" fill="{fill}"{o}/>')


_NIGHT = '<g opacity=".2">%s</g>'
prop("planet", 128, 128, '<circle cx="0" cy="-64" r="64" fill="{c}"/>' + _band(-64, 64, -46, -30, "{c+}") + _band(-64, 64, -14, 8, "{c2}")
     + _band(-64, 64, 26, 38, "{c+}") + """
<circle cx="-24" cy="-88" r="9" fill="{c-}"/><circle cx="20" cy="-36" r="11" fill="{c-}"/><circle cx="24" cy="-34" r="7" fill="{c--}"/><circle cx="-32" cy="-38" r="6" fill="{c-}"/><circle cx="26" cy="-92" r="6" fill="{c-}"/>
""" + _NIGHT % _cres(0, -64, 64, "#2B1F5C", k=1.02) + '<path d="M-52 -76C-49 -92 -40 -104 -28 -111" stroke="{c++}" stroke-width="6" stroke-linecap="round" fill="none"/>',
     c="violet", c2="pink")

prop("earth", 136, 136, """
<circle cx="0" cy="-68" r="68" fill="{c}"/>
<g fill="{c2}"><path d="M-14 -88C-6 -94 12 -94 22 -87C28 -80 30 -73 38 -71C42 -66 34 -60 30 -54C26 -46 26 -36 20 -28C13 -20 5 -22 2 -32C0 -42 -2 -48 -4 -55C-15 -54 -27 -59 -27 -69C-27 -78 -20 -84 -14 -88Z"/>
<path d="M-15 -98C-20 -106 -10 -110 -8 -118C0 -124 14 -130 27 -130A68 68 0 0 1 62 -96C56 -86 48 -94 42 -88C36 -82 26 -92 16 -95C6 -97 -8 -92 -15 -98Z"/>
<path d="M-65 -88C-54 -87 -45 -77 -40 -69C-37 -58 -47 -50 -50 -40C-52 -36 -54 -34 -58 -32A68 68 0 0 1 -65 -88ZM-48 -114C-42 -122 -32 -128 -24 -130C-24 -122 -34 -116 -40 -108Z"/><ellipse cx="42" cy="-40" rx="5" ry="8" transform="rotate(20 42 -40)"/></g>
<path d="M-35 -10C-16 -18 16 -18 35 -10A68 68 0 0 1 -35 -10ZM-20 -133C-8 -128 8 -128 20 -133A68 68 0 0 0 -20 -133Z" fill="#FFFFFF"/>
<path d="M-48 -62H-26M-36 -54H-14M14 -112H40M26 -104H50M30 -28H48" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity=".85"/>
""" + _NIGHT % _cres(0, -68, 68, "#2B1F5C", k=1.02) + '<path d="M-58 -92C-54 -104 -46 -114 -36 -121" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none" opacity=".8"/>',
     c="#5AA9EC", c2="#62BF84")

prop("saturn", 212, 128, '<g transform="translate(0 -64) rotate(-16)"><path d="M-106 0A106 28 0 0 1 106 0H80A80 16 0 0 0 -80 0Z" fill="{c2-}"/></g>'
     '<circle cx="0" cy="-64" r="54" fill="{c}"/><g transform="rotate(-16 0 -64)">' + _band(-64, 54, -36, -24, "{c+}", 5) + _band(-64, 54, -10, 4, "{c-}", 5) + _band(-64, 54, 28, 36, "{c-}", 5) + "</g>"
     + _NIGHT % _cres(0, -64, 54, "#2B1F5C") + """
<path d="M-42 -80C-39 -92 -31 -100 -22 -105" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<g transform="translate(0 -64) rotate(-16)"><path d="M-106 0A106 28 0 0 0 106 0H80A80 16 0 0 1 -80 0Z" fill="{c2}"/><path d="M-95 1A94 22 0 0 0 95 1" stroke="{c2+}" stroke-width="4" fill="none"/></g>
""", c="#F3C27A", c2="#C99ADF")

prop("comet", 216, 134, """
<path d="M60 -72C20 -96 -40 -114 -106 -132C-70 -92 -20 -40 44 -8Z" fill="{c2}" opacity=".55"/>
<path d="M66 -66C30 -84 -10 -96 -56 -106C-30 -76 4 -44 50 -14Z" fill="{c2}"/><path d="M70 -60C44 -72 22 -78 -8 -84C10 -62 28 -40 54 -20Z" fill="{c+}"/>
<circle cx="70" cy="-37" r="36" fill="{c}"/>""" + _cres(70, -37, 36, "{c-}") + """
<circle cx="60" cy="-44" r="7" fill="{c-}"/><circle cx="76" cy="-22" r="5" fill="{c--}"/><circle cx="58" cy="-22" r="4" fill="{c-}"/><path d="M42 -44C44 -54 50 -61 58 -65" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<g fill="{c2}"><circle cx="-60" cy="-66" r="5"/><circle cx="-20" cy="-30" r="4"/><circle cx="16" cy="-112" r="5"/><circle cx="-84" cy="-90" r="3"/></g>
""", c="#FFB65C", c2="#FFDD94")


def _ball(x, y, r, col, sh):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>' + _cres(x, y, r, sh)


prop("solar-system", 500, 250, '<g fill="none" stroke="{c}" stroke-width="3" opacity=".7">' + "".join(
    f'<ellipse cx="0" cy="-125" rx="{a}" ry="{b}"/>' for a, b in ((84, 36), (132, 62), (184, 90), (234, 117))) + "</g>"
     + _spin('<path d="M-6 -170L0 -181L6 -170Z" fill="{c2}"/>', range(0, 360, 30), 0, -125)
     + _ball(0, -125, 40, "#FFD25E", "{c2}") + _ball(-78, -112, 9, "#B9AFC4", "#9A90AC") + _ball(76, -174, 13, "#F2A46B", "#D98452")
     + _ball(94, -80, 15, "#5AA9EC", "#4489CE") + '<path d="M84 -88C90 -94 98 -90 96 -84C94 -78 88 -78 84 -88ZM96 -74L104 -78L102 -70Z" fill="#62BF84"/>'
     + _ball(-120, -193, 12, "#E8705C", "#C95450") + _ball(-128, -60, 24, "#E9B98B", "#CB9268") + '<path d="M-151 -66Q-128 -58 -105 -66M-150 -52Q-128 -44 -106 -52" stroke="#C98C64" stroke-width="4" fill="none"/>'
     + '<ellipse cx="212" cy="-172" rx="33" ry="9" fill="none" stroke="#C99ADF" stroke-width="5" transform="rotate(-16 212 -172)"/>' + _ball(212, -172, 18, "#F3D08A", "#DDAE66")
     + '<path d="M181 -163A33 9 -16 0 0 243 -181" fill="none" stroke="#C99ADF" stroke-width="5"/>' + _ball(160, -26, 17, "#7FD0D6", "#5BB0C2"),
     c="lilac", c2="amber", desc="quyosh va orbitalardagi sayyoralar")

# --- jonzot izlari va mayda narsalar -----------------------------------------------------------------------------

prop("nest", 168, 92, """
<g fill="{c2}"><ellipse cx="-30" cy="-60" rx="17" ry="23" transform="rotate(-14 -30 -60)"/><ellipse cx="32" cy="-60" rx="17" ry="23" transform="rotate(14 32 -60)"/><ellipse cx="0" cy="-66" rx="18" ry="25"/></g>
<path d="M4 -90C20 -84 22 -60 14 -46H4C14 -60 14 -78 4 -90ZM40 -82C52 -72 50 -52 42 -42H34C44 -56 44 -72 40 -82Z" fill="{c2-}"/>""" + _dots([(-6, -78), (3, -70), (-36, -68), (-26, -74), (30, -70), (-8, -64)], "{c2--}", 2, .7) + """
<path d="M-74 -46C-70 -14 -40 0 0 0C40 0 70 -14 74 -46C40 -34 -40 -34 -74 -46Z" fill="{c}"/><path d="M74 -46C70 -14 40 0 0 0C20 -8 40 -20 42 -39C54 -40 66 -43 74 -46Z" fill="{c-}"/>
<g fill="none" stroke-linecap="round" stroke-width="5"><path d="M-82 -48C-40 -30 40 -32 82 -50M-66 -28C-30 -12 20 -14 60 -32M-46 -12C-10 -2 30 -6 58 -18" stroke="{c+}"/>
<path d="M-78 -36C-50 -44 -20 -24 20 -30M-40 -24C0 -32 40 -16 70 -30M-60 -20C-30 -18 0 -6 40 -8M76 -56L58 -38M-72 -58L-54 -40M-20 -40L-8 -28M36 -40L22 -26" stroke="{c--}"/></g>
""", c="#A9764A", c2="#A9DDE8")


def _web(cx, cy, big):
    ang = [math.radians(a) for a in (0, 42, 90, 137, 180, 222, 270, 318)]
    pt = lambda r, a: (round(cx + r * math.cos(a)), round(cy + r * math.sin(a)))  # noqa: E731
    d = "".join(f"M{cx} {cy}L{pt(big, a)[0]} {pt(big, a)[1]}" for a in ang)
    for r in (0.25, 0.45, 0.67, 0.9):
        d += "M%d %d" % pt(big * r, ang[0])
        for i in range(8):
            a, b = ang[i], ang[(i + 1) % 8] + (2 * math.pi if i == 7 else 0)
            d += "Q%d %d %d %d" % (*pt(big * r * .78, (a + b) / 2), *pt(big * r, b))
    return d


prop("web", 180, 180, f'<path d="{_web(0, -90, 88)}" stroke="{{c}}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
     + _dots([(-26, -122), (34, -64), (46, -118), (-52, -72), (6, -36)], "{c2}", 4), c="#B3B3CB", c2="#8FC4EE", desc="o'rgimchak to'ri")

prop("hole", 200, 68, """
<path d="M-98 -28C-100 -48 -60 -66 0 -67C60 -66 100 -50 98 -28C96 -8 60 0 0 0C-60 0 -96 -8 -98 -28Z" fill="{c}"/><path d="M-98 -28C-60 -14 60 -14 98 -28C96 -8 60 0 0 0C-60 0 -96 -8 -98 -28Z" fill="{c-}"/>
<ellipse cx="0" cy="-36" rx="78" ry="23" fill="{c--}"/><path d="M-76 -31C-66 -46 -36 -50 0 -50C36 -50 66 -46 76 -31C66 -18 36 -13 0 -13C-36 -13 -66 -18 -76 -31Z" fill="{c2}"/>
<g fill="{c+}"><ellipse cx="-72" cy="-14" rx="9" ry="6"/><ellipse cx="-50" cy="-8" rx="6" ry="4"/><ellipse cx="66" cy="-12" rx="10" ry="6"/><ellipse cx="82" cy="-42" rx="7" ry="5"/><ellipse cx="-80" cy="-44" rx="6" ry="4"/></g>
<path d="M-40 -60C-20 -63 10 -63 30 -61" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="#A9764A", c2="#2E2440")

_FOOT = ('<path d="M-3 -52C10 -54 15 -42 13 -30C12 -22 9 -20 -7 -20C-13 -22 -15 -30 -15 -38C-14 -47 -10 -51 -3 -52Z" fill="{c}"/><path d="M-8 -15C0 -14 6 -14 9 -15C11 -4 8 0 1 0C-6 0 -10 -5 -8 -15Z" fill="{c}"/>'
         '<path d="M-7 -44H6M-9 -36H8M-7 -28H7" stroke="{c-}" stroke-width="3" stroke-linecap="round"/>')
prop("footprints", 96, 224, _at(_FOOT, -28, -2, 1, -4) + _at(_FOOT, 28, -54, 1, 5, -1) + _at(_FOOT, -26, -112, 1, -4) + _at(_FOOT, 30, -166, 1, 5, -1),
     c="#B79A80", desc="poyabzal izlari, yuqoriga qarab")

prop("mud", 204, 66, """
<path d="M-100 -16C-104 -34 -78 -38 -62 -36C-52 -52 -20 -54 -4 -46C14 -58 50 -54 56 -40C80 -42 104 -32 100 -14C94 2 60 -2 40 -2C10 4 -30 2 -50 -2C-76 2 -96 -2 -100 -16Z" fill="{c}"/>
<path d="M-100 -16C-70 -6 -50 -14 -20 -10C20 -6 60 -8 82 -34C96 -30 102 -24 100 -14C94 2 60 -2 40 -2C10 4 -30 2 -50 -2C-76 2 -96 -2 -100 -16Z" fill="{c-}"/>
<path d="M-70 -28C-58 -36 -40 -38 -28 -37M20 -42C28 -44 36 -43 42 -40" stroke="{c+}" stroke-width="6" stroke-linecap="round" fill="none"/>
<ellipse cx="-14" cy="-26" rx="15" ry="7" fill="{c--}"/><ellipse cx="36" cy="-24" rx="10" ry="5" fill="{c--}"/><circle cx="4" cy="-34" r="5" fill="{c-}"/><circle cx="2" cy="-36" r="2" fill="{c++}"/>
<g fill="{c}"><path d="M-70 -46C-66 -56 -58 -60 -52 -66C-52 -56 -56 -46 -64 -42Z"/><path d="M66 -46C68 -54 74 -60 82 -62C80 -52 76 -46 70 -42Z"/><circle cx="-84" cy="-50" r="4"/><circle cx="92" cy="-46" r="4"/><circle cx="4" cy="-62" r="4"/></g>
""", c="#8A6245")

# --- dala --------------------------------------------------------------------------------------------------------

_GRAIN = '<path d="M0 0C-9 -6 -8 -18 0 -24C8 -18 9 -6 0 0Z"/>'
prop("wheat", 68, 168, """
<path d="M0 0C4 -40 -2 -70 0 -100" stroke="{c-}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M1 -28C-6 -48 -18 -60 -32 -62C-28 -44 -14 -30 1 -28Z" fill="{c2}"/><path d="M1 -46C6 -64 16 -74 28 -78C28 -62 16 -48 1 -46Z" fill="{c2-}"/>
<path d="M-6 -118L-26 -148M-4 -132L-16 -164M0 -140V-168M4 -132L16 -164M6 -118L26 -148M-6 -102L-30 -128M6 -102L30 -128" stroke="{c-}" stroke-width="2" stroke-linecap="round"/>
<g fill="{c}">""" + "".join(_at(_GRAIN, -1, y, 1, -36) for y in (-84, -100, -116)) + _at(_GRAIN, 0, -124, 1.1) + '</g><g fill="{c3}">'
     + "".join(_at(_GRAIN, 1, y, 1, 36) for y in (-84, -100, -116)) + "</g>",
     hold=(0, -16), c="gold", c2="#A9B95A", c3="#DD9A34")


def _ears(points):
    """Bug'doy boshoqlari: bitta yo'lda ko'p dona."""
    return "".join(f"M{x} {y}q-10 -14 0 -34q10 20 0 34z" for x, y in points)


def _stalks(points):
    return "".join(f"M{x} {y}V-6" for x, y in points)


_B = [(-212 + i * 30, -78 - (i * 7) % 13) for i in range(15)]
_F = [(-226 + i * 30, -52 - (i * 5) % 11) for i in range(16)]
_AWN = "".join(f"M{x} {y - 30}v-14M{x - 3} {y - 24}l-7 -14M{x + 3} {y - 24}l7 -14" for x, y in _F)
_LINES = "".join(f"M{x} {y}V0" for x, y in ((-233 + i * 15, -30 + (i * 11) % 17) for i in range(32)))
prop("wheat-field", 480, 134, '<path d="M-240 0V-60C-160 -72 160 -72 240 -60V0Z" fill="{c-}"/>'
     f'<path d="{_stalks(_B)}" stroke="{{c2}}" stroke-width="4"/><path d="{_ears(_B)}" fill="{{c2}}" stroke="{{c2}}" stroke-width="4" stroke-linejoin="round"/>'
     '<path d="M-240 0V-34C-180 -42 -100 -30 0 -36C100 -42 180 -30 240 -34V0Z" fill="{c2}"/>'
     f'<path d="{_LINES}" stroke="{{c2-}}" stroke-width="4" stroke-linecap="round"/><path d="{_stalks(_F)}" stroke="{{c}}" stroke-width="5" stroke-linecap="round"/>'
     f'<path d="{_AWN}" stroke="{{c}}" stroke-width="2" stroke-linecap="round" fill="none"/><path d="{_ears(_F)}" fill="{{c}}" stroke="{{c}}" stroke-width="5" stroke-linejoin="round"/>'
     f'<path d="{"".join(f"M{x} {y - 8}l5 -5M{x} {y - 8}l-5 -5M{x} {y - 17}l5 -5M{x} {y - 17}l-5 -5" for x, y in _F)}" stroke="{{c2}}" stroke-width="2" stroke-linecap="round"/>',
     c="#F6CB5B", c2="#DDA143", desc="bug'doyzor — fonga yoki oldinga")

prop("hay", 190, 124, """
<path d="M-86 -94L-60 -120H88L66 -94Z" fill="{c+}"/><path d="M66 -94L88 -120V-26L66 0Z" fill="{c--}"/>
<path d="M-88 -92C-88 -96 -86 -98 -82 -98H62C66 -98 68 -96 68 -92V-6C68 -2 66 0 62 0H-82C-86 0 -88 -2 -88 -6Z" fill="{c}"/>
<path d="M-88 -26C-40 -18 20 -30 68 -22V-6C68 -2 66 0 62 0H-82C-86 0 -88 -2 -88 -6Z" fill="{c-}"/>
<path d="M-74 -82L-58 -74M-20 -86L0 -78M-72 -46L-56 -54M-22 -36L0 -44M-14 -60L10 -64M46 -80L58 -70M44 -40L58 -48M-70 -14L-54 -20M-10 -12L10 -18M46 -14L60 -10M-40 -112L-24 -106M10 -110L30 -114" stroke="{c-}" stroke-width="4" stroke-linecap="round"/>
<path d="M-24 -66L-6 -56M-74 -64L-60 -66M2 -26L12 -30M48 -60L58 -62" stroke="{c++}" stroke-width="4" stroke-linecap="round"/>
<path d="M-42 0V-98L-16 -120M24 0V-98L48 -120" stroke="{c2}" stroke-width="6" fill="none" stroke-linejoin="round"/>
<path d="M-88 -70L-95 -76M-88 -30L-95 -28M88 -60L95 -66M-60 -119L-66 -124M20 -120L24 -124M-70 0H-80" stroke="{c}" stroke-width="4" stroke-linecap="round"/>
""", shadow=1, c="#F0C359", c2="#B5703C", desc="pichan bog'lami")

prop("feather", 80, 156, """
<path d="M-30 0C-22 -34 -10 -60 -2 -76" stroke="{c--}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-18 -32C-30 -28 -36 -34 -38 -40C-32 -40 -30 -42 -28 -46M-18 -32C-10 -24 -2 -26 4 -32C-2 -34 -4 -38 -4 -42" stroke="{c+}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-18 -32C-28 -38 -34 -46 -36 -56L-25 -55C-36 -64 -40 -78 -39 -90L-27 -84C-34 -100 -30 -118 -18 -130C-6 -144 14 -154 34 -156C40 -142 41 -124 37 -110L27 -108L34 -99C31 -86 25 -74 17 -64L9 -67L11 -57C3 -46 -7 -38 -18 -32Z" fill="{c}"/>
<path d="M-18 -32C-4 -78 10 -116 34 -156C40 -142 41 -124 37 -110L27 -108L34 -99C31 -86 25 -74 17 -64L9 -67L11 -57C3 -46 -7 -38 -18 -32Z" fill="{c-}"/>
<path d="M-18 -32C-4 -78 8 -110 28 -146" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-6 -72L-22 -86M4 -98L-14 -112M0 -80L16 -90M10 -104L26 -112" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
""", hold=(-26, -14), c="periwinkle")

prop("crystal", 132, 136, """
<path d="M-62 -6L-56 -54L-40 -70L-26 -52L-24 -4Z" fill="{c}"/><path d="M-40 -70L-26 -52L-24 -4H-42Z" fill="{c-}"/><path d="M-56 -54L-40 -70L-42 -4H-62Z" fill="{c+}"/>
<path d="M62 -6L58 -66L44 -84L28 -64L24 -4Z" fill="{c}"/><path d="M44 -84L58 -66L62 -4H46Z" fill="{c--}"/>
<path d="M-28 -2L-26 -106L0 -136L26 -104L28 -2Z" fill="{c}"/><path d="M0 -136L26 -104L28 -2H8L10 -100Z" fill="{c-}"/><path d="M-26 -106L0 -136L10 -100L-8 -92Z" fill="{c++}"/><path d="M-28 -2L-26 -106L-8 -92V-2Z" fill="{c+}"/>
<path d="M-46 -2L-38 -34L-24 -44L-10 -28L-6 -2Z" fill="{c2}"/><path d="M-24 -44L-10 -28L-6 -2H-22Z" fill="{c2-}"/><path d="M8 -2L14 -30L28 -40L42 -24L46 -2Z" fill="{c2}"/><path d="M28 -40L42 -24L46 -2H30Z" fill="{c2-}"/>
<path d="M-66 0C-62 -10 -40 -12 -28 -8C-10 -14 20 -12 34 -8C50 -12 64 -8 66 0Z" fill="#8E8AA3"/><path d="M-18 -86V-50" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".8"/>
""", c="#A78BF5", c2="#7FC4F0")

prop("coal", 150, 80, """
<g stroke-width="5" stroke-linejoin="round"><path d="M-34 -36L-22 -66L8 -76L34 -62L38 -34L6 -22Z" fill="{c}" stroke="{c}"/><path d="M-22 -66L8 -76L34 -62L8 -54Z" fill="{c+}"/><path d="M8 -54L34 -62L38 -34L6 -22Z" fill="{c-}"/>
<path d="M-72 -6L-66 -34L-42 -46L-14 -34L-10 -4Z" fill="{c}" stroke="{c}"/><path d="M-66 -34L-42 -46L-14 -34L-38 -24Z" fill="{c+}"/><path d="M-38 -24L-14 -34L-10 -4H-34Z" fill="{c-}"/>
<path d="M12 -4L18 -34L46 -42L70 -26L72 -4Z" fill="{c}" stroke="{c}"/><path d="M18 -34L46 -42L70 -26L44 -20Z" fill="{c+}"/><path d="M44 -20L70 -26L72 -4H42Z" fill="{c-}"/>
<path d="M-18 -3L-12 -22L8 -28L22 -16L24 -3Z" fill="{c}" stroke="{c}"/><path d="M-12 -22L8 -28L22 -16L4 -12Z" fill="{c++}" opacity=".7"/></g>
<path d="M-8 -64L4 -68M-54 -36L-44 -40M34 -34L44 -37" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".55"/>
""", shadow=1, c="#4B4860")

prop("sand-pile", 196, 92, """
<path d="M-98 0C-70 -10 -48 -44 -30 -68C-16 -88 2 -96 18 -84C44 -64 56 -20 98 0Z" fill="{c}"/>
<path d="M98 0C56 -20 44 -64 18 -84C12 -88 6 -90 0 -90C26 -66 4 -40 30 -22C40 -14 36 -6 30 0Z" fill="{c-}" opacity=".8"/>
<path d="M-60 -16C-44 -30 -32 -52 -18 -66M-26 -14C-18 -24 -12 -34 -8 -44" stroke="{c+}" stroke-width="6" stroke-linecap="round" fill="none"/>""" + _dots(
    [(-70, -6), (-44, -12), (-4, -22), (-10, -58), (4, -74), (12, -8), (24, -56), (50, -20), (66, -8), (40, -36), (-24, -4)], "{c--}", 2, .5), shadow=1, c="#F0CE8E")

prop("snowman", 172, 236, """
<path d="M-42 -112C-58 -118 -66 -130 -76 -142M-64 -128L-80 -126M-68 -133L-68 -148M42 -112C58 -116 66 -126 78 -134M64 -124L78 -118M67 -127L70 -142" stroke="#7A4D33" stroke-width="5" stroke-linecap="round" fill="none"/>
<circle cx="0" cy="-54" r="55" fill="{c}"/>""" + _cres(0, -54, 55, "{c-}", k=1.05) + '<circle cx="0" cy="-114" r="42" fill="{c}"/>' + _cres(0, -114, 42, "{c-}", k=1.05) + '<circle cx="0" cy="-168" r="32" fill="{c}"/>' + _cres(0, -168, 32, "{c-}", k=1.05) + """
<g fill="#35314F"><circle cx="-11" cy="-174" r="4"/><circle cx="11" cy="-174" r="4"/><circle cx="0" cy="-112" r="4"/><circle cx="0" cy="-94" r="4"/><circle cx="0" cy="-66" r="4"/></g>
<path d="M-2 -170L26 -162L-2 -159Z" fill="#FF9A3D"/><path d="M-12 -153C-6 -148 4 -147 10 -151" stroke="#35314F" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-32 -148C-20 -138 20 -138 32 -148L34 -134C20 -124 -20 -124 -34 -134Z" fill="{c2}"/><path d="M12 -130L28 -132L32 -96L16 -94Z" fill="{c2-}"/><path d="M17 -101L31 -103" stroke="{c2+}" stroke-width="4"/>
<path d="M-20 -194L-18 -234H18L20 -194Z" fill="#4A4763"/><path d="M6 -234H18L20 -194H8Z" fill="#35314F"/><path d="M-20 -204H20V-195H-20Z" fill="{c2}"/><rect x="-34" y="-198" width="68" height="9" rx="4" fill="#4A4763"/>
<path d="M-70 0C-60 -14 60 -14 72 0Z" fill="{c}"/>
""", shadow=1, c="#F7FAFF", c2="red")

prop("snow-pile", 196, 76, """
<path d="M-98 0C-94 -20 -74 -26 -62 -26C-54 -56 -24 -66 -6 -58C10 -82 52 -78 58 -46C76 -46 94 -28 98 0Z" fill="{c}"/>
<path d="M98 0C94 -28 76 -46 58 -46C56 -58 48 -66 38 -70C52 -44 30 -20 -8 -20C-40 -20 -70 -12 -98 0Z" fill="{c-}"/>
<path d="M-46 -38C-40 -46 -32 -50 -24 -50M10 -62C16 -67 24 -68 30 -66" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" fill="none"/>
<g fill="{c2}" opacity=".8"><circle cx="-10" cy="-38" r="3"/><circle cx="22" cy="-46" r="3"/><circle cx="-60" cy="-12" r="3"/><circle cx="66" cy="-26" r="3"/><circle cx="28" cy="-10" r="3"/></g>
""", c="#EAF3FD", c2="#9CC9EE")

# --- manzara bo'laklari ------------------------------------------------------------------------------------------

_RAY = '<path d="M-10 -146L-4 -178C-2 -184 2 -184 4 -178L10 -146Z"/>'
prop("sunrise", 420, 232, '<g fill="{c2}" opacity=".85">' + _spin(_RAY, (-75, -25, 25, 75), 0, -56) + '</g><g fill="{c}">' + _spin(_RAY.replace("178", "196").replace("184", "202"), (-50, 0, 50), 0, -56) + """</g>
<path d="M-76 -56A76 76 0 0 1 76 -56Z" fill="{c}"/><path d="M34 -124A76 76 0 0 1 76 -56H30C48 -78 46 -104 34 -124Z" fill="{c2}"/>
<path d="M-54 -78C-48 -94 -38 -104 -26 -110" stroke="{c++}" stroke-width="7" stroke-linecap="round" fill="none"/>
<path d="M-210 -58H210V-20C210 -8 202 0 190 0H-190C-202 0 -210 -8 -210 -20Z" fill="{c3}"/><path d="M-210 -28C-140 -34 -60 -20 20 -28C100 -36 160 -24 210 -30V-20C210 -8 202 0 190 0H-190C-202 0 -210 -8 -210 -20Z" fill="{c3-}"/>
<path d="M-60 -48H58M-40 -34H-6M14 -34H46M-26 -20H28M-10 -8H12" stroke="{c}" stroke-width="7" stroke-linecap="round"/>
<path d="M-184 -44H-140M112 -46H164M-130 -16H-92M96 -14H140" stroke="{c3++}" stroke-width="4" stroke-linecap="round" opacity=".8"/>
""", c="yellow", c2="#FFAE5C", c3="#6DB9E8", desc="dengiz ustida chiqayotgan quyosh")

prop("sunset-hill", 460, 236, """
<circle cx="20" cy="-134" r="100" fill="{c+}" opacity=".45"/><circle cx="20" cy="-134" r="74" fill="{c}"/>
<path d="M56 -199A74 74 0 0 1 60 -72L30 -76C70 -110 76 -160 56 -199Z" fill="{c-}" opacity=".5"/>
<g fill="{c3}"><path d="M-130 -178H-46C-32 -178 -32 -164 -46 -164H-100C-86 -164 -86 -150 -100 -150H-160C-174 -150 -174 -164 -160 -164H-130C-144 -164 -144 -178 -130 -178Z"/><path d="M64 -154H150C164 -154 164 -140 150 -140H176C188 -140 188 -128 176 -128H92C80 -128 80 -140 92 -140H64C50 -140 50 -154 64 -154Z"/></g>
<path d="M-108 -206q10 -10 16 0q6 -10 16 0M-76 -222q8 -8 13 0q5 -8 13 0M120 -196q9 -9 14 0q5 -9 14 0" stroke="{c2--}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-230 -40C-190 -90 -140 -112 -96 -96C-40 -76 0 -60 60 -84C120 -110 190 -90 230 -46V0H-230Z" fill="{c2+}"/>
<path d="M-230 -20C-160 -44 -90 -80 -20 -62C50 -44 120 -20 230 -56V-14C230 -4 224 0 216 0H-216C-224 0 -230 -6 -230 -14Z" fill="{c2}"/>
<path d="M-230 -14C-150 -34 -80 -10 0 -24C90 -38 160 -8 230 -26V-14C230 -4 224 0 216 0H-216C-224 0 -230 -6 -230 -14Z" fill="{c2-}"/>
""", c="#FF8F5E", c2="#7A6BB5", c3="#FFC4A3", desc="tepalik ortiga botayotgan quyosh")

prop("valley", 580, 280, """
<path d="M-150 -90L-40 -238C-32 -248 -20 -248 -12 -238L30 -186L64 -222C72 -230 82 -230 90 -222L190 -90Z" fill="{c2}"/>
<path d="M-26 -246C-20 -246 -16 -243 -12 -238L30 -186L64 -222C72 -230 82 -230 90 -222L190 -90H110C116 -130 70 -160 78 -196C54 -160 40 -130 44 -90H0C10 -140 -26 -190 -26 -246Z" fill="{c2-}"/>
<path d="M-68 -200L-40 -238C-32 -248 -20 -248 -12 -238L12 -208C2 -196 -8 -212 -20 -200C-34 -188 -48 -212 -68 -200ZM46 -204L64 -222C72 -230 82 -230 90 -222L108 -200C96 -190 86 -206 76 -198C66 -190 56 -206 46 -204Z" fill="#FFFFFF"/>
<path d="M-150 -92C-80 -112 120 -112 190 -92V0H-150Z" fill="{c+}"/>
<path d="M12 -102C-10 -92 40 -84 30 -70C16 -52 -50 -44 -56 0H60C60 -34 90 -50 78 -72C70 -86 22 -92 28 -102Z" fill="{c3}"/><path d="M12 -12H34M22 -40H46M40 -64H54" stroke="{c3++}" stroke-width="4" stroke-linecap="round"/>
<path d="M-290 -276C-250 -268 -214 -200 -170 -140C-130 -86 -80 -60 -56 0H-290Z" fill="{c}"/><path d="M-290 -150C-240 -140 -190 -70 -130 0H-290Z" fill="{c-}"/>
<path d="M290 -262C250 -250 226 -190 184 -136C140 -84 80 -60 60 0H290Z" fill="{c-}"/><path d="M290 -140C240 -130 190 -60 140 0H290Z" fill="{c--}" opacity=".7"/>
<path d="M-262 -240C-230 -200 -200 -150 -168 -110" stroke="{c+}" stroke-width="8" stroke-linecap="round" fill="none" opacity=".7"/>
""" + "".join(_at(_PINE_S.replace("{K", "{c4"), *p) for p in ((-224, -96, .42), (-190, -62, .5), (-140, -20, .56), (214, -82, .44), (176, -30, .54))),
     c="#6DBB8C", c2="#93A0CB", c3="#6DB9E8", c4="forest", desc="vodiy: ikki yonbag'ir, daryo va tog'lar")

_STARFISH = '<path d="M0 -12L3 -4L12 -4L5 2L8 10L0 6L-8 10L-5 2L-12 -4L-3 -4Z" fill="#FF8A73" stroke="#FF8A73" stroke-width="4" stroke-linejoin="round"/>'
prop("beach-piece", 500, 134, """
<path d="M-250 -130H250V-20C250 -8 242 0 230 0H-230C-242 0 -250 -8 -250 -20Z" fill="{c}"/>
<path d="M-250 -130H250V-86C200 -60 150 -92 90 -74C30 -56 -20 -84 -90 -66C-150 -50 -190 -74 -250 -56Z" fill="{c-}"/>
<path d="M-250 -130H250V-94C200 -70 150 -100 90 -82C30 -64 -20 -92 -90 -74C-150 -58 -190 -82 -250 -64Z" fill="#FFFFFF"/>
<path d="M-250 -130H250V-104C200 -82 150 -110 90 -92C30 -76 -20 -102 -90 -84C-150 -70 -190 -92 -250 -76Z" fill="{c2}"/><path d="M-250 -134H250V-116C150 -108 80 -120 0 -114C-90 -106 -170 -118 -250 -108Z" fill="{c2-}"/>
<path d="M-190 -98H-150M-40 -108H0M110 -104H160M190 -124H226M-120 -122H-84" stroke="{c2++}" stroke-width="4" stroke-linecap="round"/>
""" + _at(_STARFISH, -130, -26, 1.2, 12) + _at("""<path d="M0 0C-14 -2 -20 -12 -18 -20C-10 -30 10 -30 18 -20C20 -12 14 -2 0 0Z" fill="#FFF1D6"/><path d="M0 -2L-9 -22M0 -2V-25M0 -2L9 -22" stroke="#E3BFA0" stroke-width="3" stroke-linecap="round"/>""", 96, -22, 1.1, -14)
     + _dots([(-210, -30), (-180, -14), (-70, -40), (-40, -14), (10, -34), (40, -12), (150, -46), (180, -20), (220, -40), (-226, -46), (60, -48)], "{c--}", 2, .55)
     + '<path d="M-20 -50C0 -56 24 -52 40 -58M130 -10C150 -14 170 -8 190 -12M-220 -8C-200 -12 -184 -6 -168 -8" stroke="{c-}" stroke-width="4" stroke-linecap="round" fill="none"/>',
     c="#F7DDA6", c2="#6DC4E8", desc="qirg'oq: suv, ko'pik, qum")

prop("soil", 250, 124, """
<path d="M-124 -88C-110 -104 -80 -96 -60 -104C-30 -114 0 -98 30 -106C60 -114 90 -96 124 -100V-14C124 -5 118 0 110 0H-110C-118 0 -124 -5 -124 -14Z" fill="{c-}"/>
<path d="M-124 -72C-80 -62 -40 -78 0 -68C44 -58 84 -74 124 -66V-14C124 -5 118 0 110 0H-110C-118 0 -124 -5 -124 -14Z" fill="{c}"/>
<path d="M-124 -34C-84 -44 -40 -26 10 -34C56 -42 84 -26 124 -34V-14C124 -5 118 0 110 0H-110C-118 0 -124 -5 -124 -14Z" fill="{c+}"/>
<path d="M-124 -88C-128 -98 -118 -104 -112 -104C-110 -110 -114 -116 -116 -120C-106 -118 -100 -110 -100 -104C-96 -112 -92 -116 -86 -122C-84 -114 -86 -108 -86 -104C-60 -110 -50 -106 -30 -110C-32 -116 -34 -118 -38 -122C-28 -122 -22 -116 -20 -110C-16 -116 -10 -120 -4 -122C-4 -116 -6 -112 -8 -108C20 -112 46 -112 66 -110C66 -116 62 -120 60 -124C70 -122 76 -114 78 -108C82 -116 88 -118 94 -120C92 -114 92 -110 92 -106C108 -106 128 -108 124 -94C90 -92 60 -104 30 -96C0 -90 -30 -102 -60 -94C-84 -90 -108 -90 -124 -88Z" fill="{c2}"/>
<g fill="#C9B7A6"><ellipse cx="-78" cy="-52" rx="11" ry="7"/><ellipse cx="58" cy="-46" rx="9" ry="6"/><ellipse cx="-20" cy="-14" rx="13" ry="7"/><ellipse cx="94" cy="-16" rx="10" ry="6"/><circle cx="20" cy="-84" r="4"/><circle cx="-100" cy="-18" r="5"/></g>
<path d="M-40 -58C-32 -68 -24 -48 -14 -56C-6 -64 2 -48 10 -52" stroke="#F29C9C" stroke-width="7" stroke-linecap="round" fill="none"/>""" + _dots(
    [(-48, -84), (56, -86), (92, -80), (-92, -78), (80, -56), (-52, -34), (38, -20), (62, -12), (-64, -12), (-112, -54), (30, -58)], "{c--}", 3, .7),
     c="#94694A", c2="#6DBB6C", desc="tuproq kesimi: qatlam, tosh, chuvalchang")

prop("root-plant", 200, 250, """
<path d="M-98 -110C-60 -118 -30 -106 0 -112C40 -118 70 -106 98 -112V-14C98 -5 92 0 84 0H-84C-92 0 -98 -5 -98 -14Z" fill="{c2}"/><path d="M-98 -110C-60 -118 -30 -106 0 -112C40 -118 70 -106 98 -112V-96C60 -90 30 -100 0 -94C-40 -88 -60 -98 -98 -92Z" fill="{c2-}"/>
<g fill="none" stroke="{c3}" stroke-linecap="round" stroke-linejoin="round"><path d="M0 -112C2 -80 -4 -50 2 -14M-1 -96C-20 -84 -40 -80 -54 -58M1 -90C22 -78 44 -76 58 -50" stroke-width="7"/>
<path d="M-54 -58C-62 -46 -66 -40 -78 -36M58 -50C64 -38 74 -34 80 -26M-1 -66C-16 -56 -28 -46 -32 -26M0 -58C14 -48 28 -40 32 -20" stroke-width="5"/>
<path d="M-44 -70C-56 -72 -66 -72 -78 -66M42 -70C56 -74 68 -72 78 -66M-26 -46C-36 -42 -42 -36 -48 -26M24 -42C36 -38 44 -34 50 -22M-2 -34C-8 -26 -12 -20 -14 -12M2 -30C8 -24 12 -18 14 -12" stroke-width="3"/></g>
<path d="M0 -110C4 -150 -4 -180 0 -214" stroke="{c-}" stroke-width="8" stroke-linecap="round" fill="none"/>
<g fill="{c}">""" + _at(_BLADE, 1, -124, 1.3) + _at(_BLADE, 0, -166, 1.1) + _at(_LEAF, 0, -208, 1.5, -18) + '</g><g fill="{c-}">' + _at(_BLADE, 1, -142, 1.3, 0, -1) + _at(_BLADE, 0, -182, 1.1, 0, -1) + _at(_LEAF, 0, -208, 1.3, 34) + "</g>"
     + '<path d="M-10 -132C-22 -138 -32 -146 -40 -160M12 -150C24 -156 34 -164 42 -178" stroke="{c+}" stroke-width="3" stroke-linecap="round" fill="none"/>'
     + _dots([(-84, -78), (30, -98), (84, -84), (-60, -20), (66, -10), (-24, -84), (-88, -16)], "{c2+}", 4, .7),
     c="#5DB77F", c2="#94694A", c3="#EFD9B4", desc="ildizi ko'rinib turgan o'simlik (yer kesimi)")

_CABB = '<path d="M-34 0C-46 -14 -40 -36 -24 -38C-16 -50 16 -50 24 -38C40 -36 46 -14 34 0Z" fill="#6DBB6C"/><path d="M-22 0C-30 -20 -14 -38 2 -38C20 -36 28 -16 20 0Z" fill="#A9DB8C"/><path d="M0 0C-4 -14 0 -26 6 -34M0 -8C-8 -14 -12 -20 -12 -26M2 -10C10 -14 14 -18 16 -24" stroke="#DDF3C4" stroke-width="3" stroke-linecap="round" fill="none"/>'
_CARR = '<path d="M-3 -10C-12 -20 -20 -30 -20 -44C-10 -40 -4 -30 -2 -18C-6 -34 -2 -48 4 -56C10 -46 8 -30 4 -18C8 -30 14 -36 24 -40C22 -26 14 -16 5 -10Z" fill="#46AB79"/><path d="M-11 0C-14 -12 -6 -16 0 -15C8 -16 14 -10 11 0Z" fill="#FF9A3D"/><path d="M3 -15C10 -15 14 -9 11 0H3C7 -6 7 -11 3 -15Z" fill="#E57F35"/>'
_TOM = '<path d="M0 0V-84" stroke="#B98A5E" stroke-width="5" stroke-linecap="round"/><path d="M2 0C6 -24 -6 -44 2 -68" stroke="#3E9A6B" stroke-width="5" stroke-linecap="round" fill="none"/><g fill="#46AB79"><ellipse cx="-14" cy="-62" rx="15" ry="9" transform="rotate(24 -14 -62)"/><ellipse cx="17" cy="-54" rx="15" ry="9" transform="rotate(-24 17 -54)"/><ellipse cx="4" cy="-76" rx="12" ry="9"/><ellipse cx="-16" cy="-26" rx="13" ry="8" transform="rotate(-20 -16 -26)"/></g><circle cx="-13" cy="-44" r="9" fill="#E8596A"/><circle cx="16" cy="-34" r="10" fill="#E8596A"/><circle cx="13" cy="-37" r="3" fill="#F6A6AE"/>'
prop("vegetable-bed", 400, 140, '<path d="M-190 -40C-150 -62 -100 -50 -50 -58C0 -64 60 -50 110 -58C150 -64 180 -50 190 -40V-20H-190Z" fill="{c2}"/><path d="M-190 -40C-120 -48 -60 -34 0 -42C70 -50 130 -34 190 -40V-20H-190Z" fill="{c2-}"/>'
     + "".join(_at(_TOM, x, -48) for x in (118, 164)) + "".join(_at(_CARR, x, y) for x, y in ((-24, -46), (18, -50), (60, -46))) + _at(_CABB, -140, -40) + _at(_CABB, -74, -38, .9) + """
<rect x="-200" y="-40" width="400" height="38" rx="5" fill="{c}"/><path d="M-200 -20H200V-7C200 -4 198 -2 195 -2H-195C-198 -2 -200 -4 -200 -7Z" fill="{c-}"/>
<path d="M-160 -31H-90M-40 -29H40M80 -31H140M-120 -11H-60M20 -10H110" stroke="{c--}" stroke-width="3" stroke-linecap="round" opacity=".5"/>
<g fill="{c--}"><rect x="-196" y="-46" width="16" height="46" rx="4"/><rect x="-8" y="-44" width="14" height="44" rx="4"/><rect x="180" y="-46" width="16" height="46" rx="4"/></g>
""", c="tan", c2="#8A6350", desc="sabzavot egati: karam, sabzi, pomidor")

prop("trail", 340, 220, """
<path d="M-168 -10C-172 -70 -130 -120 -70 -140C-20 -160 60 -166 104 -138C150 -112 172 -60 168 -10C166 -3 160 0 152 0H-152C-160 0 -166 -3 -168 -10Z" fill="{c2}"/>
<path d="M104 -138C150 -112 172 -60 168 -10C166 -3 160 0 152 0H90C120 -40 130 -100 104 -138Z" fill="{c2-}"/>
<path d="M4 -154C30 -140 66 -136 58 -118C48 -98 -50 -102 -52 -76C-54 -48 40 -52 20 0H-104C-108 -40 -98 -60 -92 -84C-84 -112 20 -112 26 -126C30 -136 -10 -140 -14 -153Z" fill="{c}"/>
<path d="M-52 -76C-54 -48 40 -52 20 0H-14C0 -40 -76 -44 -72 -78C-66 -106 38 -104 42 -124C44 -136 10 -142 -2 -154H4C30 -140 66 -136 58 -118C48 -98 -50 -102 -52 -76Z" fill="{c-}" opacity=".8"/>
<g fill="{c--}" opacity=".5"><ellipse cx="-70" cy="-14" rx="8" ry="4"/><ellipse cx="-44" cy="-28" rx="7" ry="4"/><ellipse cx="-74" cy="-46" rx="6" ry="3"/><ellipse cx="-62" cy="-64" rx="5" ry="3"/></g>
<path d="M92 -36V-112" stroke="#8A6350" stroke-width="9" stroke-linecap="round"/><path d="M66 -112H112L128 -98L112 -84H66Z" fill="#C98F62" stroke="#C98F62" stroke-width="5" stroke-linejoin="round"/><path d="M80 -98H108M100 -105L108 -98L100 -91" stroke="#7A4D33" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""" + _at(_PINE_S.replace("{K", "{c3"), -124, -64, .92) + _at(_PINE_S.replace("{K", "{c3"), -76, -112, .7) + _at(_PINE_S.replace("{K", "{c3"), 138, -106, .5) + """
<path d="M52 -14C52 -26 48 -32 44 -36M52 -14C53 -28 56 -34 60 -38M52 -14C58 -22 62 -24 68 -26" stroke="{c2--}" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M116 -8C116 -24 142 -26 146 -8Z" fill="#A6A8BC"/>
""", c="#EBCF9E", c2="#7CC58C", c3="forest", desc="o'rmon so'qmog'i, yo'l ko'rsatkichi bilan")

prop("stone-path", 340, 136, """
<path d="M-168 -30C-172 -76 -110 -126 0 -134C100 -138 168 -92 168 -38C168 -10 120 0 0 0C-110 0 -164 -6 -168 -30Z" fill="{c2}"/><path d="M120 -112C150 -94 168 -66 168 -38C168 -10 120 0 0 0H-10C90 -10 140 -50 120 -112Z" fill="{c2-}"/>
<g fill="{c-}"><ellipse cx="-66" cy="-18" rx="54" ry="15"/><ellipse cx="28" cy="-34" rx="44" ry="13"/><ellipse cx="-34" cy="-60" rx="36" ry="11"/><ellipse cx="40" cy="-80" rx="30" ry="9"/><ellipse cx="-8" cy="-100" rx="23" ry="7"/><ellipse cx="38" cy="-115" rx="17" ry="5"/></g>
<g fill="{c}"><ellipse cx="-67" cy="-22" rx="52" ry="13"/><ellipse cx="27" cy="-38" rx="42" ry="11"/><ellipse cx="-35" cy="-63" rx="34" ry="9"/><ellipse cx="39" cy="-83" rx="28" ry="8"/><ellipse cx="-9" cy="-102" rx="21" ry="6"/><ellipse cx="37" cy="-117" rx="15" ry="4"/></g>
<path d="M-98 -26C-90 -30 -78 -32 -66 -32M4 -42C10 -45 18 -46 26 -46M-54 -66C-50 -69 -42 -70 -36 -70M24 -86C28 -88 34 -89 40 -89" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-122 -58C-122 -70 -126 -76 -130 -80M-122 -58C-121 -72 -118 -78 -114 -82M-122 -58C-116 -66 -112 -68 -106 -70M108 -52C108 -64 104 -70 100 -74M108 -52C109 -66 112 -72 116 -76M108 -52C114 -60 118 -62 124 -64" stroke="{c2--}" stroke-width="4" stroke-linecap="round" fill="none"/>
<circle cx="84" cy="-20" r="4" fill="#FFD25E"/><circle cx="-84" cy="-88" r="4" fill="#FFFFFF"/><circle cx="96" cy="-96" r="4" fill="#F59CBB"/>
""", c="#C2C3D0", c2="#7CC58C")

prop("cliff", 320, 310, """
<path d="M-160 0V-272H96C124 -272 134 -250 116 -232C96 -214 106 -190 84 -172C64 -150 84 -120 62 -96C44 -70 60 -30 44 0Z" fill="{c}"/>
<path d="M96 -272C124 -272 134 -250 116 -232C96 -214 106 -190 84 -172C64 -150 84 -120 62 -96C44 -70 60 -30 44 0H0C20 -40 0 -80 20 -110C40 -140 24 -170 44 -200C56 -220 50 -250 60 -272Z" fill="{c-}"/>
<path d="M-160 -210C-120 -200 -90 -216 -50 -206C-30 -202 -20 -208 -6 -206M-160 -140C-130 -146 -100 -130 -60 -138M-120 -70C-90 -78 -60 -62 -24 -70M52 -180L76 -186M34 -110L58 -106M22 -50L44 -54" stroke="{c--}" stroke-width="5" stroke-linecap="round" fill="none" opacity=".45"/>
<path d="M-140 -182L-112 -196L-92 -178L-104 -164L-132 -160ZM-62 -108L-34 -124L-12 -106L-30 -90L-56 -94ZM-128 -36L-108 -52L-84 -40L-88 -22L-118 -20ZM-34 -176L-14 -184L-2 -170L-22 -162Z" fill="{c+}" opacity=".6" stroke="{c+}" stroke-width="6" stroke-linejoin="round"/>
<path d="M-160 -258V-292C-160 -302 -152 -308 -142 -308H104C136 -308 146 -274 124 -260C114 -254 108 -264 98 -254C88 -246 78 -262 66 -252C50 -240 38 -260 22 -250C6 -240 -10 -262 -28 -250C-46 -238 -60 -262 -78 -250C-96 -240 -110 -260 -126 -252C-140 -246 -150 -250 -160 -258Z" fill="{c2}"/>
<path d="M-140 -296H80" stroke="{c2+}" stroke-width="7" stroke-linecap="round"/>
""", hold=(80, -308), c="#B08E7E", c2="#6DBB8C", desc="jarlik; usti y=-308, chekkasi o'ngda")

prop("crack-ground", 350, 112, """
<path d="M-172 -40L-120 -98C-116 -104 -110 -106 -102 -106H106C114 -106 120 -104 124 -98L172 -40V-18C172 -8 164 0 154 0H-154C-164 0 -172 -8 -172 -18Z" fill="{c-}"/>
<path d="M-172 -40L-120 -98C-116 -104 -110 -106 -102 -106H106C114 -106 120 -104 124 -98L172 -40C176 -34 172 -30 166 -30H-166C-172 -30 -176 -34 -172 -40Z" fill="{c}"/>
<path d="M-24 -106L-10 -88L-34 -74L-2 -58L-22 -44L-8 -30L-14 -8L4 -30L22 -46L8 -60L30 -76L2 -88L-6 -106Z" fill="{c2}"/>
<path d="M-34 -74L-84 -82L-104 -106M-84 -82L-112 -60L-156 -58M-112 -60L-92 -30V-12M-22 -44L-70 -46L-84 -30M30 -76L78 -84L92 -106M78 -84L108 -66L150 -68M108 -66L96 -44L114 -30V-14M22 -46L64 -44L74 -30M96 -44L64 -44" stroke="{c2}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-90 -98H-50M34 -98H74M-150 -44H-126M126 -46H146M-56 -62H-30M44 -60H76" stroke="{c+}" stroke-width="4" stroke-linecap="round"/>
""", c="#DDB288", c2="#7A5442", desc="qurib yorilgan yer")

prop("dust", 180, 90, """
<g fill="{c2}" opacity=".75"><circle cx="-54" cy="-20" r="20"/><circle cx="54" cy="-22" r="22"/><circle cx="0" cy="-30" r="30"/><rect x="-74" y="-22" width="150" height="22" rx="11"/></g>
<g fill="{c}" opacity=".9"><circle cx="-34" cy="-34" r="22"/><circle cx="26" cy="-40" r="24"/><circle cx="-8" cy="-22" r="18"/><circle cx="62" cy="-20" r="14"/><circle cx="-66" cy="-14" r="11"/></g>
<path d="M-46 -42C-42 -48 -36 -50 -30 -50M14 -52C20 -58 28 -59 34 -57" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<g fill="{c2-}" opacity=".7"><circle cx="-82" cy="-38" r="4"/><circle cx="-62" cy="-58" r="3"/><circle cx="-20" cy="-72" r="4"/><circle cx="16" cy="-82" r="3"/><circle cx="58" cy="-66" r="4"/><circle cx="84" cy="-46" r="4"/><circle cx="74" cy="-78" r="2"/><circle cx="-44" cy="-80" r="2"/></g>
""", c="#E3CEA9", c2="#CDB288")

_BUB = """<circle r="36" fill="{c}" opacity=".35"/><circle r="34" fill="none" stroke="{c}" stroke-width="4"/>
<path d="M-6 25A26 26 0 0 0 25 -4" stroke="#F7B3DD" stroke-width="5" stroke-linecap="round" fill="none" opacity=".8"/><ellipse cx="-14" cy="-15" rx="9" ry="6" fill="#FFFFFF" transform="rotate(-42 -14 -15)"/><circle cx="-22" cy="-2" r="3" fill="#FFFFFF"/>"""
prop("bubble", 74, 74, _at(_BUB, 0, -37), c="#8CC8F2")
prop("bubbles", 164, 158, "".join(_at(_BUB, *p) for p in ((-32, -50, 1.24), (40, -92, .92), (50, -26, .62), (-18, -122, .56), (-66, -106, .36), (8, -146, .3), (74, -132, .24))), c="#8CC8F2")

prop("icicles", 190, 108, """
<path d="M-88 -78L-74 -20L-58 -78ZM-60 -78L-44 -2L-24 -78ZM-28 -78L-14 -38L0 -78ZM-2 -78L16 -10L36 -78ZM32 -78L46 -34L58 -78ZM56 -78L72 -14L88 -78Z" fill="{c}" stroke="{c}" stroke-width="5" stroke-linejoin="round"/>
<path d="M-72 -78H-58L-74 -20ZM-38 -78H-24L-44 -2ZM-10 -78H0L-14 -38ZM22 -78H36L16 -10ZM48 -78H58L46 -34ZM76 -78H88L72 -14Z" fill="{c-}"/>
<path d="M-78 -70L-74 -46M-50 -70L-46 -36M8 -70L14 -40M64 -70L70 -42" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
<path d="M-94 -84C-96 -102 -76 -108 -62 -102C-44 -112 -20 -108 -8 -102C10 -112 34 -108 46 -102C64 -110 96 -106 94 -84C94 -70 80 -70 72 -76C62 -66 46 -68 38 -76C24 -62 4 -66 -6 -76C-18 -66 -34 -66 -42 -76C-54 -66 -92 -64 -94 -84Z" fill="{c2}"/>
<path d="M-94 -84C-60 -78 60 -78 94 -84C94 -70 80 -70 72 -76C62 -66 46 -68 38 -76C24 -62 4 -66 -6 -76C-18 -66 -34 -66 -42 -76C-54 -66 -92 -64 -94 -84Z" fill="{c2-}"/>
""", hold=(0, -100), c="#A5D8F3", c2="#F4F9FF", desc="sumalaklar; tomga osiladi")
