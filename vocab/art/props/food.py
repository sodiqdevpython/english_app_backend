"""Taomlar: meva, sabzavot, non, issiq ovqat, shirinliklar."""
import math

from ..core import prop


def _dots(points, r, fill, extra=""):
    """"x,y x,y" nuqtalariga bir xil doiralar."""
    return "".join(
        '<circle cx="{}" cy="{}" r="{}" fill="{}"{}/>'.format(*p.split(","), r, fill, extra) for p in points.split()
    )


def _bits(points, rx, ry, fill):
    """"x,y,burchak" nuqtalariga bir xil qiya ellipslar (urug', kunjut, sepma)."""
    out = ""
    for p in points.split():
        x, y, a = p.split(",")
        out += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" transform="rotate({a} {x} {y})"/>'
    return out


def _scallop(cx, cy, rx, ry, count, r):
    """To'lqinsimon chetli halqa (pirog qirrasi, glazur) — bitta path "d" qiymati."""
    pts = [(cx + rx * math.cos(2 * math.pi * i / count), cy + ry * math.sin(2 * math.pi * i / count))
           for i in range(count)]
    return "M{:.0f} {:.0f}".format(*pts[0]) + "".join(
        "A{0} {0} 0 0 1 {1:.0f} {2:.0f}".format(r, *q) for q in pts[1:] + pts[:1]) + "Z"


def _plate(rx, ry=12, key="c2"):
    """Yassi likopcha: pastki cheti y=0, yuzasi markazi y=-(ry+4)."""
    y = ry + 4
    return (
        f'<ellipse cx="0" cy="{-ry}" rx="{rx - 2}" ry="{ry}" fill="{{{key}--}}" opacity=".55"/>'
        f'<ellipse cx="0" cy="{-y}" rx="{rx}" ry="{ry}" fill="{{{key}}}"/>'
        f'<ellipse cx="0" cy="{-y}" rx="{round(rx * .76)}" ry="{round(ry * .7)}" fill="{{{key}-}}" opacity=".6"/>'
    )


# --- mevalar ---------------------------------------------------------------------------------------------------

prop("banana", 70, 60, """
<g transform="translate(6 0)">
<path d="M9 -47L12 -58Q17 -61 22 -57L23 -46Z" fill="#8C9A4B"/>
<path d="M9 -48C8 -28 -10 -15 -36 -16C-41 -11 -39 -4 -32 -2C-4 6 34 -12 23 -47Q16 -51 9 -48Z" fill="{c}"/>
<path d="M23 -47C34 -12 -4 6 -32 -2C-36 -3 -39 -6 -39 -9C-10 -4 20 -16 17 -49Q20 -49 23 -47Z" fill="{c-}"/>
<path d="M-36 -16C-41 -11 -39 -4 -32 -2C-31 -7 -32 -12 -36 -16Z" fill="#7A4D33"/>
<path d="M10 -38C6 -24 -6 -16 -20 -14" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
</g>
""", c="yellow")

prop("orange", 58, 64, """
<circle cx="0" cy="-28" r="28" fill="{c}"/>
<path d="M12 -53A28 28 0 0 1 28 -28A28 28 0 0 1 -13 -3C14 -4 26 -30 12 -53Z" fill="{c-}"/>
<ellipse cx="-13" cy="-40" rx="5" ry="8" fill="{c++}" opacity=".7" transform="rotate(35 -13 -40)"/>
""" + _dots("-16,-20 -6,-28 -8,-12 4,-20 4,-38", 1.5, "{c-}") + """
<path d="M-6 -53L0 -49L6 -53L3 -57H-3Z" fill="#2F7D5B"/>
<path d="M0 -55C4 -65 17 -67 25 -61C19 -51 7 -50 0 -55Z" fill="#46AB79"/>
<path d="M2 -56Q12 -60 21 -61" stroke="#2F7D5B" stroke-width="2" stroke-linecap="round" fill="none"/>
""", c="orange")

prop("orange-slice", 60, 60, """
<circle cx="0" cy="-30" r="30" fill="{c}"/>
<circle cx="0" cy="-30" r="25" fill="#FFF1D6"/>
<g fill="{c}">
<path d="M-2 -33L-9 -51Q0 -55 9 -51L2 -33Q0 -32 -2 -33Z"/>
<path d="M4 -32L12 -50Q20 -45 22 -36L5 -30Q4 -30 4 -32Z"/>
<path d="M4 -28L22 -31Q22 -20 14 -13L3 -26Q3 -28 4 -28Z"/>
<path d="M1 -26L10 -10Q0 -5 -10 -10L-1 -26Q0 -27 1 -26Z"/>
<path d="M-4 -28L-22 -31Q-22 -20 -14 -13L-3 -26Q-3 -28 -4 -28Z"/>
<path d="M-4 -32L-12 -50Q-20 -45 -22 -36L-5 -30Q-4 -30 -4 -32Z"/></g>
<path d="M-6 -48Q0 -51 6 -48M-19 -38Q-17 -43 -13 -46" stroke="{c+}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="orange", desc="kesilgan apelsin yuzi")

prop("lemon", 70, 50, """
<g transform="rotate(-10 0 -24)">
<path d="M-34 -22C-29 -24 -27 -28 -23 -33C-14 -45 12 -46 22 -34C26 -30 28 -25 34 -23C32 -18 28 -16 24 -11C13 1 -13 1 -23 -10C-27 -14 -31 -17 -34 -22Z" fill="{c}"/>
<path d="M22 -34C26 -30 28 -25 34 -23C32 -18 28 -16 24 -11C13 1 -13 1 -23 -10C2 -8 22 -14 22 -34Z" fill="{c-}"/>
<ellipse cx="-9" cy="-34" rx="9" ry="4" fill="{c++}" opacity=".8" transform="rotate(-14 -9 -34)"/>
""" + _dots("-14,-20 -4,-16 -2,-25 8,-21 10,-31", 1.5, "{c-}") + """</g>
<path d="M31 -30C24 -34 21 -43 25 -50C33 -47 36 -38 31 -30Z" fill="#46AB79"/>
""", c="yellow")

prop("grapes", 68, 82, """
<path d="M1 -58C0 -68 2 -74 7 -80" stroke="#7A4D33" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M2 -66C-4 -78 -18 -80 -27 -73C-24 -70 -26 -66 -28 -63C-18 -58 -6 -58 2 -66Z" fill="#46AB79"/>
<path d="M0 -66Q-12 -68 -22 -69" stroke="#2F7D5B" stroke-width="2" stroke-linecap="round" fill="none"/>
""" + _dots("18,-54 24,-41 17,-28 9,-16", 10, "{c-}") + _dots("0,-56 8,-42 1,-28 1,-10", 10, "{c}")
     + _dots("-17,-54 -22,-41 -7,-42 -14,-28 -7,-17", 10, "{c}")
     + _bits("-20,-58,35 -10,-46,35 -17,-32,35 -3,-60,35 14,-57,35 5,-46,35", 2, 3.5, "{c++}"), c="violet")

prop("strawberry", 54, 64, """
<path d="M0 0C-11 -2 -27 -22 -27 -37C-27 -49 -14 -53 0 -48C14 -53 27 -49 27 -37C27 -22 11 -2 0 0Z" fill="{c}"/>
<path d="M0 0C11 -2 27 -22 27 -37C27 -46 20 -50 12 -50C20 -34 12 -12 0 0Z" fill="{c-}"/>
<ellipse cx="-18" cy="-35" rx="3" ry="6" fill="{c++}" opacity=".7" transform="rotate(10 -18 -35)"/>
""" + _bits("-9,-29,10 3,-28,0 15,-30,-10 -14,-19,15 -3,-16,0 9,-18,-12 1,-7,0", 1.7, 2.8, "#FFE08A") + """
<path d="M-22 -42C-17 -53 -8 -54 0 -53C8 -54 17 -53 22 -42C16 -41 11 -43 8 -45C7 -40 4 -36 0 -34C-4 -36 -7 -40 -8 -45C-11 -43 -16 -41 -22 -42Z" fill="#46AB79"/>
<path d="M0 -51Q0 -58 5 -62" stroke="#2F7D5B" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="red")

prop("watermelon", 90, 48, """
<path d="M-45 -46H45A45 45 0 0 1 -45 -46Z" fill="#2F9A67"/>
<path d="M45 -46A45 45 0 0 1 0 -1C22 -8 36 -24 38 -46Z" fill="#2F7D5B"/>
<path d="M-39 -46H39A39 39 0 0 1 -39 -46Z" fill="#E4F3C8"/>
<path d="M-35 -46H35A35 35 0 0 1 -35 -46Z" fill="{c}"/>
<path d="M35 -46A35 35 0 0 1 2 -11C18 -18 26 -32 26 -46Z" fill="{c-}"/>
<rect x="-32" y="-46" width="54" height="4" rx="2" fill="{c+}"/>
""" + _bits("-22,-34,20 -9,-31,8 5,-33,-6 18,-34,-20 -13,-20,14 1,-20,0 13,-22,-16", 2.2, 3.8, "#35314F"),
     hold=(0, -8), c="#F2636F", desc="tarvuz bo'lagi")

prop("pear", 54, 74, """
<path d="M0 -62C-10 -62 -13 -53 -14 -43C-15 -34 -27 -31 -27 -17C-27 -5 -14 0 0 0C14 0 27 -5 27 -17C27 -31 15 -34 14 -43C13 -53 10 -62 0 -62Z" fill="{c}"/>
<path d="M3 -62C10 -61 13 -53 14 -43C15 -34 27 -31 27 -17C27 -5 14 0 0 0C16 -8 14 -26 7 -36C2 -44 7 -54 3 -62Z" fill="{c-}"/>
<ellipse cx="-15" cy="-22" rx="5" ry="9" fill="{c++}" opacity=".7" transform="rotate(18 -15 -22)"/>
<path d="M0 -61Q0 -69 -4 -73" stroke="#7A4D33" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M1 -64C6 -73 17 -74 23 -69C18 -60 7 -59 1 -64Z" fill="#46AB79"/>
""", c="#BFD45E")

prop("cherry", 62, 66, """
<path d="M-15 -26C-13 -42 -4 -54 9 -62M15 -28C18 -42 15 -54 9 -62" stroke="#5C8A4A" stroke-width="3.5" stroke-linecap="round" fill="none"/>
<path d="M8 -61C-2 -68 -17 -65 -23 -57C-13 -49 1 -51 8 -61Z" fill="#46AB79"/>
<path d="M4 -60Q-8 -60 -18 -57" stroke="#2F7D5B" stroke-width="2" stroke-linecap="round" fill="none"/>
<path d="M-15 -27C-6 -32 1 -24 1 -15C1 -6 -6 0 -15 0C-24 0 -31 -6 -31 -15C-31 -24 -24 -32 -15 -27Z" fill="{c}"/>
<path d="M-4 -26C-1 -24 1 -19 1 -15C1 -6 -6 0 -15 0C-5 -6 -2 -16 -4 -26Z" fill="{c-}"/>
<path d="M15 -29C24 -34 31 -26 31 -17C31 -8 24 -2 15 -2C6 -2 -1 -8 -1 -17C-1 -26 6 -34 15 -29Z" fill="{c}"/>
<path d="M26 -28C29 -26 31 -21 31 -17C31 -8 24 -2 15 -2C25 -8 28 -18 26 -28Z" fill="{c-}"/>
<ellipse cx="-23" cy="-17" rx="3" ry="5" fill="{c++}" opacity=".8" transform="rotate(20 -23 -17)"/>
<ellipse cx="7" cy="-19" rx="3" ry="5" fill="{c++}" opacity=".8" transform="rotate(20 7 -19)"/>
""", c="#D93F55")

prop("pineapple", 60, 104, """
<path d="M-6 -56C-18 -64 -26 -74 -29 -86C-18 -82 -10 -76 -6 -68C-10 -80 -8 -92 -1 -104C6 -94 9 -82 6 -68C10 -78 18 -84 29 -87C26 -74 18 -64 6 -56Z" fill="#2F9A67"/>
<path d="M-4 -56C-14 -66 -18 -76 -18 -90C-6 -82 -1 -70 0 -58C2 -70 8 -82 19 -90C18 -76 14 -66 4 -56Z" fill="#5CBF86"/>
<ellipse cx="0" cy="-30" rx="25" ry="30" fill="{c}"/>
<path d="M9 -58C19 -54 25 -43 25 -30C25 -13 14 0 0 0C16 -10 20 -36 9 -58Z" fill="{c-}"/>
<path d="M-23 -42L12 -5M-14 -54L21 -15M-24 -23L-6 -2M2 -60L24 -36M23 -42L-12 -5M14 -54L-21 -15M24 -23L6 -2M-2 -60L-24 -36" stroke="{c--}" stroke-width="2" opacity=".55"/>
""" + _dots("-17,-38 -9,-30 0,-49 0,-31 0,-14 -9,-46", 2, "{c++}"), hold=(0, -30), c="amber")

prop("peach", 62, 66, """
<path d="M2 -54C-14 -62 -31 -50 -31 -29C-31 -10 -14 0 0 0C14 0 31 -10 31 -29C31 -50 16 -62 2 -54Z" fill="{c}"/>
<path d="M2 -54C16 -62 31 -50 31 -29C31 -10 14 0 0 0C12 -12 20 -36 2 -54Z" fill="{c2}"/>
<path d="M2 -54C16 -40 14 -16 2 -4" stroke="{c2-}" stroke-width="2.5" stroke-linecap="round" fill="none"/>
<ellipse cx="-18" cy="-40" rx="5" ry="8" fill="{c++}" opacity=".7" transform="rotate(30 -18 -40)"/>
<path d="M2 -52Q1 -59 -2 -63" stroke="#7A4D33" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M2 -57C8 -67 21 -67 28 -60C21 -51 9 -50 2 -57Z" fill="#46AB79"/>
""", c="#FFBE8A", c2="#FF9478", desc="shaftoli; c2 — qizargan tomoni")

prop("melon", 104, 62, """
<g transform="translate(2 0)">
<ellipse cx="-8" cy="-32" rx="42" ry="29" fill="{c}"/>
<path d="M16 -56C28 -51 34 -42 34 -32C34 -16 15 -3 -8 -3C-20 -3 -31 -6 -38 -12C-4 -8 24 -26 16 -56Z" fill="{c-}"/>
<path d="M-44 -39C-28 -52 12 -52 28 -42M-47 -30C-30 -36 12 -36 31 -31M-42 -19C-28 -17 -14 -17 -4 -19" stroke="{c-}" stroke-width="2.5" stroke-linecap="round" fill="none"/>
<ellipse cx="-24" cy="-50" rx="10" ry="4" fill="{c++}" opacity=".8" transform="rotate(-18 -24 -50)"/>
<path d="M-49 -33Q-54 -36 -52 -42" stroke="#8C9A4B" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-4 -24C-2 6 46 8 50 -24C40 -10 8 -8 -4 -24Z" fill="{c-}"/>
<path d="M-4 -24C2 0 44 2 50 -24C40 -10 8 -8 -4 -24Z" fill="{c2}"/>
<path d="M-4 -24C8 -10 40 -10 50 -24C40 -5 8 -4 -4 -24Z" fill="{c2+}"/></g>
""", c="#F3C54B", c2="#FFB877", desc="qovun, oldida tilimi")

prop("coconut", 88, 54, """
<circle cx="-18" cy="-27" r="26" fill="{c}"/>
<path d="M-6 -50A26 26 0 0 1 -30 -4C-8 -8 2 -30 -6 -50Z" fill="{c-}"/>
<path d="M-38 -30Q-34 -44 -22 -47M-36 -20Q-34 -30 -26 -36M-32 -12Q-30 -18 -24 -22" stroke="{c+}" stroke-width="2.5" stroke-linecap="round" fill="none"/>
<g fill="{c--}"><circle cx="-14" cy="-42" r="3"/><circle cx="-5" cy="-38" r="3"/><circle cx="-13" cy="-34" r="3"/></g>
<ellipse cx="19" cy="-23" rx="24" ry="23" fill="{c-}"/>
<ellipse cx="18" cy="-24" rx="21" ry="20" fill="#FFFFFF"/>
<ellipse cx="18" cy="-23" rx="14" ry="13" fill="#DCDCEC"/>
<path d="M4 -21C6 -30 30 -30 32 -21C31 -14 25 -10 18 -10C11 -10 5 -14 4 -21Z" fill="#F1F2FA"/>
""", c="brown", desc="butun va yarimta kokos")

prop("avocado", 60, 72, """
<path d="M0 -72C-11 -72 -14 -60 -17 -48C-20 -38 -30 -34 -30 -20C-30 -6 -16 0 0 0C16 0 30 -6 30 -20C30 -34 20 -38 17 -48C14 -60 11 -72 0 -72Z" fill="{c}"/>
<path d="M0 -66C-8 -66 -10 -56 -13 -46C-16 -36 -25 -32 -25 -20C-25 -9 -13 -5 0 -5C13 -5 25 -9 25 -20C25 -32 16 -36 13 -46C10 -56 8 -66 0 -66Z" fill="{c2}"/>
<path d="M0 -58C-5 -58 -6 -50 -8 -42C-11 -33 -19 -30 -19 -20C-19 -12 -10 -10 0 -10C10 -10 19 -12 19 -20C19 -30 11 -33 8 -42C6 -50 5 -58 0 -58Z" fill="{c2+}"/>
<circle cx="0" cy="-24" r="13" fill="#9A6244"/>
<path d="M5 -36A13 13 0 0 1 -4 -12C6 -16 9 -26 5 -36Z" fill="#7A4D33"/>
<ellipse cx="-5" cy="-29" rx="3" ry="4" fill="#D9AE82"/>
""", c="forest", c2="#C9DC78")

prop("half-apple", 58, 64, """
<path d="M0 -50C-10 -58 -29 -54 -29 -30C-29 -10 -14 0 -6 0C-3 0 -2 -2 0 -2C2 -2 3 0 6 0C14 0 29 -10 29 -30C29 -54 10 -58 0 -50Z" fill="{c}"/>
<path d="M0 -45C-10 -52 -24 -49 -24 -30C-24 -13 -12 -5 -6 -5C-3 -5 -2 -7 0 -7C2 -7 3 -5 6 -5C12 -5 24 -13 24 -30C24 -49 10 -52 0 -45Z" fill="#FFF3D2"/>
<path d="M0 -40C-10 -38 -13 -30 -10 -21C-8 -15 -3 -13 0 -13C3 -13 8 -15 10 -21C13 -30 10 -38 0 -40Z" fill="#F1DBA3"/>
<path d="M-4 -33C-9 -30 -9 -22 -5 -19C-2 -23 -2 -29 -4 -33ZM4 -33C9 -30 9 -22 5 -19C2 -23 2 -29 4 -33Z" fill="#7A4D33"/>
<path d="M0 -46C0 -54 2 -58 5 -61" stroke="#7A4D33" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M5 -55C10 -64 20 -65 25 -61C21 -52 11 -51 5 -55Z" fill="#46AB79"/>
""", c="red")

prop("bitten-apple", 58, 64, """
<path d="M0 -50C-10 -58 -28 -54 -28 -30C-28 -10 -14 0 -6 0C-3 0 -2 -2 0 -2C2 -2 3 0 6 0C12 0 21 -6 25 -16C17 -15 12 -20 14 -26C7 -29 8 -38 14 -40C13 -46 16 -51 20 -52C12 -56 5 -54 0 -50Z" fill="{c}"/>
<path d="M20 -52C24 -50 26 -46 27 -41C24 -42 20 -41 19 -38C15 -36 15 -30 19 -29C18 -24 21 -21 27 -21C27 -19 26 -17 25 -16C17 -15 12 -20 14 -26C7 -29 8 -38 14 -40C13 -46 16 -51 20 -52Z" fill="#FFF3D2"/>
<path d="M6 0C12 0 21 -6 25 -16C17 -15 12 -20 14 -26C10 -14 6 -6 0 -2C2 -2 3 0 6 0Z" fill="{c-}"/>
<ellipse cx="-15" cy="-38" rx="5" ry="8" fill="{c++}" opacity=".7" transform="rotate(20 -15 -38)"/>
<path d="M0 -50C0 -56 2 -60 5 -62" stroke="#7A4D33" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M4 -56C-1 -64 -12 -65 -17 -60C-12 -52 -2 -51 4 -56Z" fill="#46AB79"/>
""", hold=(-10, -26), c="red", desc="tishlangan olma")


# --- sabzavotlar -----------------------------------------------------------------------------------------------

prop("tomato", 62, 58, """
<path d="M0 -46C-14 -52 -31 -45 -31 -25C-31 -8 -16 0 0 0C16 0 31 -8 31 -25C31 -45 14 -52 0 -46Z" fill="{c}"/>
<path d="M16 -48C26 -45 31 -37 31 -25C31 -8 16 0 0 0C16 -8 26 -28 16 -48Z" fill="{c-}"/>
<ellipse cx="-19" cy="-33" rx="4" ry="8" fill="{c++}" opacity=".7" transform="rotate(28 -19 -33)"/>
<path d="M0 -50C5 -53 13 -53 19 -48C13 -47 9 -45 6 -44C6 -39 4 -35 1 -32C-2 -35 -4 -39 -5 -43C-10 -41 -15 -40 -20 -41C-17 -47 -10 -52 0 -50Z" fill="#2F9A67"/>
<path d="M0 -47Q0 -54 5 -57" stroke="#2F7D5B" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="#EE5246")

prop("potato", 86, 50, """
<path d="M-4 -30C-4 -44 12 -51 24 -49C38 -47 45 -34 42 -21C40 -9 26 -5 14 -8C2 -11 -4 -20 -4 -30Z" fill="{c-}"/>
<path d="M-43 -20C-44 -33 -30 -40 -16 -37C-4 -34 4 -38 14 -32C26 -25 24 -7 10 -2C-2 2 -12 -1 -22 -1C-34 -1 -42 -9 -43 -20Z" fill="{c}"/>
<path d="M14 -32C26 -25 24 -7 10 -2C-2 2 -12 -1 -22 -1C-31 -1 -38 -5 -41 -12C-24 -6 14 -8 14 -32Z" fill="{c-}"/>
<ellipse cx="-24" cy="-29" rx="9" ry="4" fill="{c++}" opacity=".7" transform="rotate(-8 -24 -29)"/>
<path d="M-30 -18Q-27 -15 -23 -17M-10 -24Q-7 -21 -3 -23M-10 -11Q-7 -8 -3 -10M24 -38Q27 -35 31 -37" stroke="{c--}" stroke-width="2.5" stroke-linecap="round" fill="none"/>
""", c="#D6A565")

prop("carrot", 84, 82, """
<g transform="translate(-39 -3) rotate(46)">
<path d="M-3 -62C-14 -70 -20 -80 -17 -91C-7 -88 -3 -80 -2 -70C-6 -82 -4 -94 3 -101C10 -92 9 -80 4 -70C8 -79 14 -84 22 -84C22 -74 14 -66 5 -61Z" fill="#46AB79"/>
<path d="M0 -62Q-1 -80 3 -92M2 -62Q10 -70 17 -79" stroke="#2F7D5B" stroke-width="2" stroke-linecap="round" fill="none"/>
<path d="M-13 -55C-14 -67 14 -67 13 -55C12 -34 7 -14 3 -2Q0 3 -3 -2C-7 -14 -12 -34 -13 -55Z" fill="{c}"/>
<path d="M7 -64C11 -62 13 -59 13 -55C12 -34 7 -14 3 -2Q1 1 -1 0C5 -18 9 -44 7 -64Z" fill="{c-}"/>
<path d="M-12 -48H-4M-10 -34H-1M2 -42H11M0 -24H7M-6 -20H-2" stroke="{c--}" stroke-width="2.5" stroke-linecap="round"/>
<ellipse cx="-6" cy="-56" rx="2.5" ry="5" fill="{c++}" opacity=".8"/></g>
""", hold=(0, -40), c="#FF8F3D")

prop("onion", 60, 74, """
<path d="M-8 -4Q-10 -3 -11 -1M-2 -4V-1M4 -4Q5 -3 6 -1M9 -5Q11 -3 13 -2" stroke="#D9AE82" stroke-width="2.5" stroke-linecap="round"/>
<path d="M-3 -74C-6 -66 -4 -58 -10 -52C-17 -46 -30 -41 -30 -23C-30 -8 -15 -2 0 -2C15 -2 30 -8 30 -23C30 -41 17 -46 10 -52C5 -58 9 -65 7 -73C4 -69 0 -69 -3 -74Z" fill="{c}"/>
<path d="M7 -73C9 -65 5 -58 10 -52C17 -46 30 -41 30 -23C30 -8 15 -2 0 -2C18 -10 18 -36 8 -46C0 -54 3 -64 7 -73Z" fill="{c-}"/>
<path d="M-4 -52C-14 -44 -20 -34 -18 -22C-17 -13 -11 -6 -5 -3M1 -52C-2 -42 -5 -32 -4 -22C-3 -13 -1 -7 1 -3" stroke="{c-}" stroke-width="2.5" stroke-linecap="round" fill="none"/>
<path d="M-24 -28Q-22 -36 -16 -40" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="#DE9450", desc="piyoz; qizil piyoz uchun c=magenta")

prop("garlic", 60, 66, """
<path d="M-8 -4Q-9 -3 -10 -1M0 -4V-1M8 -4Q9 -3 10 -1" stroke="#D9AE82" stroke-width="2.5" stroke-linecap="round"/>
<path d="M-4 -66C-2 -56 -6 -48 -14 -42C-24 -36 -30 -30 -30 -20C-30 -8 -20 -2 -11 -3C-6 0 6 0 11 -3C20 -2 30 -8 30 -20C30 -30 24 -36 14 -42C7 -47 6 -56 8 -65Q2 -62 -4 -66Z" fill="{c}"/>
<path d="M8 -65C6 -56 7 -47 14 -42C24 -36 30 -30 30 -20C30 -8 20 -2 11 -3C18 -12 18 -28 8 -40C2 -48 4 -58 8 -65Z" fill="{c-}"/>
<path d="M-3 -46C-14 -36 -18 -16 -11 -4M4 -46C10 -36 16 -16 11 -4M0 -40V-8" stroke="#C9B3D4" stroke-width="2.5" stroke-linecap="round" fill="none"/>
<path d="M-24 -22Q-23 -29 -17 -33" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="#F6EDE4")

prop("corn", 60, 98, """
<path d="M-15 -40C-16 -66 -11 -98 0 -98C11 -98 16 -66 15 -40L10 -8H-10Z" fill="{c}"/>
<path d="M4 -97C12 -90 16 -64 15 -40L10 -8H2C8 -34 10 -70 4 -97Z" fill="{c-}"/>
<path d="M-5 -95C-8 -76 -7 -40 -5 -20M5 -95C8 -76 7 -40 5 -20M-9 -86Q0 -83 9 -86M-13 -75Q0 -72 13 -75M-14 -64Q0 -61 14 -64M-15 -53Q0 -50 15 -53M-15 -42Q0 -39 15 -42M-14 -31Q0 -28 14 -31" stroke="#D99A2B" stroke-width="1.8" fill="none"/>
""" + _dots("-10,-69 -10,-58 0,-78 0,-67", 1.8, "{c++}") + """
<path d="M-4 0C-24 -4 -32 -34 -27 -66C-20 -48 -4 -30 2 -2Z" fill="{c2}"/>
<path d="M4 0C24 -4 32 -32 26 -60C18 -44 2 -30 -2 -2Z" fill="{c2-}"/>
<path d="M-6 0C-14 -12 -12 -30 -4 -42C6 -30 12 -12 6 0Z" fill="{c2+}"/>
<path d="M-23 -52C-21 -32 -14 -14 -6 -4M-3 -34Q-1 -18 0 -4" stroke="{c2-}" stroke-width="2" stroke-linecap="round" fill="none"/>
""", hold=(0, -14), c="yellow", c2="#6DBB7C")

prop("bell-pepper", 62, 74, """
<path d="M-6 -56C-16 -62 -31 -56 -31 -38C-31 -22 -26 -4 -14 -1C-9 1 -6 -1 -3 -2C-1 0 3 1 6 -1C10 1 16 0 19 -3C28 -9 31 -24 31 -38C31 -56 16 -62 6 -56Z" fill="{c}"/>
<path d="M12 -58C23 -58 31 -50 31 -38C31 -24 28 -9 19 -3C16 0 10 1 6 -1C18 -14 22 -40 12 -58Z" fill="{c-}"/>
<path d="M-9 -54C-19 -44 -18 -16 -6 -2M8 -52C14 -38 13 -16 5 -2" stroke="{c-}" stroke-width="3" stroke-linecap="round" fill="none"/>
<ellipse cx="-22" cy="-37" rx="4" ry="10" fill="{c++}" opacity=".7" transform="rotate(8 -22 -37)"/>
<ellipse cx="1" cy="-39" rx="4" ry="8" fill="{c+}" opacity=".7"/>
<path d="M-14 -56C-10 -63 10 -63 14 -56C9 -51 5 -54 1 -51C-3 -54 -9 -51 -14 -56Z" fill="#2F9A67"/>
<path d="M-3 -57C-2 -64 0 -70 7 -74L13 -69C7 -66 5 -62 5 -57Z" fill="#46AB79"/>
""", c="red")

prop("chili", 80, 58, """
<path d="M-29 -46C-33 -53 -38 -56 -40 -56L-37 -58C-32 -58 -27 -54 -23 -47Z" fill="#46AB79"/>
<path d="M-34 -38C-36 -49 -14 -52 -11 -41C-5 -22 12 -11 39 -14Q41 -13 39 -11C30 -2 16 1 3 -1C-18 -5 -31 -20 -34 -38Z" fill="{c}"/>
<path d="M-11 -41C-5 -22 12 -11 39 -14Q41 -13 39 -11C30 -2 16 1 3 -1C-6 -3 -14 -7 -20 -13C-2 -6 14 -6 22 -9C2 -12 -14 -24 -16 -45Q-12 -45 -11 -41Z" fill="{c-}"/>
<path d="M-27 -36C-24 -26 -18 -19 -10 -14" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".8"/>
<path d="M-37 -37C-39 -51 -13 -55 -8 -42C-13 -38 -15 -42 -19 -38C-23 -42 -28 -35 -30 -38C-32 -35 -35 -34 -37 -37Z" fill="#2F9A67"/>
""", hold=(-20, -30), c="red")

prop("cucumber", 100, 52, """
<g transform="rotate(-14 0 -28)">
<path d="M-46 -30C-46 -42 -34 -45 -20 -45C0 -46 22 -46 36 -42C46 -39 48 -24 37 -20C22 -15 -4 -14 -24 -15C-38 -16 -46 -20 -46 -30Z" fill="{c}"/>
<path d="M44 -31C44 -25 41 -21 37 -20C22 -15 -4 -14 -24 -15C-34 -16 -41 -18 -44 -23C-20 -20 24 -20 44 -31Z" fill="{c-}"/>
<path d="M-34 -39C-20 -41 -8 -41 2 -41M10 -41Q20 -41 30 -38M-30 -31H-14M-4 -32H14" stroke="{c+}" stroke-width="2.5" stroke-linecap="round" fill="none"/>
""" + _dots("-24,-25 -8,-24 24,-31 30,-26", 2, "{c--}") + """
<path d="M41 -36Q48 -38 50 -35" stroke="#8C9A4B" stroke-width="4" stroke-linecap="round" fill="none"/></g>
<circle cx="8" cy="-14" r="14" fill="{c-}"/><circle cx="8" cy="-14" r="11" fill="#DDF0B8"/>
<circle cx="32" cy="-13" r="13" fill="{c-}"/><circle cx="32" cy="-13" r="10" fill="#DDF0B8"/>
""" + _bits("8,-20,0 3,-12,60 13,-12,-60 32,-18,0 28,-11,60 36,-11,-60", 1.5, 3, "#A9CF7C"), c="#4FA85E")

prop("mushroom", 68, 64, """
<path d="M-11 -30C-10 -20 -12 -14 -15 -7C-17 -1 -10 0 0 0C10 0 17 -1 15 -7C12 -14 10 -20 11 -30Z" fill="{c2}"/>
<path d="M3 -30H11C10 -20 12 -14 15 -7C17 -1 10 0 0 0C8 -8 6 -20 3 -30Z" fill="{c2-}"/>
<path d="M-32 -30C-26 -20 26 -20 32 -30Z" fill="{c--}"/>
<path d="M-34 -33C-34 -53 -17 -64 0 -64C17 -64 34 -53 34 -33C34 -25 -34 -25 -34 -33Z" fill="{c}"/>
<path d="M14 -62C26 -57 34 -47 34 -33C34 -28 14 -27 -4 -27C18 -32 24 -48 14 -62Z" fill="{c-}"/>
<ellipse cx="-17" cy="-48" rx="8" ry="5" fill="{c++}" opacity=".8" transform="rotate(-32 -17 -48)"/>
<ellipse cx="4" cy="-55" rx="5" ry="3" fill="{c+}"/><ellipse cx="2" cy="-39" rx="6" ry="4" fill="{c+}"/>
<ellipse cx="-23" cy="-36" rx="4" ry="3" fill="{c+}"/><ellipse cx="22" cy="-43" rx="4" ry="5" fill="{c}"/>
""", c="#C98A5B", c2="#F8E9D2", desc="qo'ziqorin; pashshaxo'r uchun c=red")

prop("cabbage", 84, 70, """
<path d="M-8 -2C-30 0 -44 -14 -41 -32C-45 -48 -30 -62 -16 -58C-4 -70 14 -70 20 -60C36 -62 46 -46 41 -32C45 -14 28 0 8 -2Z" fill="{c-}"/>
<circle cx="1" cy="-36" r="29" fill="{c+}"/>
<path d="M0 -4C-12 -14 -14 -38 -2 -64M-7 -44Q-16 -48 -20 -54M-9 -28Q-20 -32 -25 -40M-5 -52Q4 -56 8 -62M-8 -34Q8 -44 22 -52" stroke="#F4FBE2" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M4 0C-14 -8 -30 -20 -41 -34C-46 -14 -32 0 -10 0Z" fill="{c}"/>
<path d="M-6 0C8 -24 26 -36 42 -36C46 -16 32 0 8 0Z" fill="{c}"/>
<path d="M8 0C20 -4 36 -16 42 -34C46 -16 32 0 8 0Z" fill="{c-}"/>
<path d="M-4 -2C-16 -8 -28 -18 -35 -26M-22 -14Q-28 -13 -33 -15M2 -3C10 -16 22 -26 34 -31M14 -17Q14 -24 17 -28M20 -22Q28 -20 34 -22" stroke="{c++}" stroke-width="2.5" stroke-linecap="round" fill="none"/>
""", c="#8CC96B")

prop("broccoli", 78, 78, """
<path d="M-11 -44C-9 -28 -12 -14 -14 -4Q-14 0 -8 0H9Q15 0 14 -5C11 -16 11 -28 14 -44Z" fill="{c2}"/>
<path d="M4 -44H14C11 -28 11 -16 14 -5Q15 0 9 0H2C6 -14 6 -30 4 -44Z" fill="{c2-}"/>
<path d="M-11 -26C-20 -28 -26 -34 -28 -42L-18 -46C-16 -40 -12 -36 -6 -34ZM12 -26C22 -28 27 -34 29 -42L20 -46C18 -40 14 -36 8 -34Z" fill="{c2}"/>
""" + _dots("-25,-47 25,-47 6,-44", 14, "{c-}") + _dots("-14,-60 15,-60 -7,-46", 15, "{c}")
     + _dots("1,-65", 13, "{c}") + _dots("28,-52", 8, "{c}") + _dots("-30,-52", 7, "{c}") + """
<path d="M-24 -66Q-20 -71 -14 -71M-4 -74Q0 -76 5 -74M11 -58Q14 -62 19 -61M-13 -52Q-10 -56 -5 -55M-35 -52Q-33 -56 -29 -56" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
""" + _dots("-16,-60 2,-64 20,-51 -26,-46 6,-47", 1.8, "{c--}"), hold=(0, -14), c="#3E9E62", c2="#B9D98A")

prop("pumpkin", 96, 80, """
<ellipse cx="-28" cy="-32" rx="20" ry="28" fill="{c-}"/><ellipse cx="28" cy="-32" rx="20" ry="28" fill="{c--}"/>
<ellipse cx="-15" cy="-32" rx="20" ry="31" fill="{c}"/><ellipse cx="16" cy="-32" rx="20" ry="31" fill="{c-}"/>
<ellipse cx="0" cy="-32" rx="17" ry="32" fill="{c}"/>
<path d="M4 -63C12 -60 17 -47 17 -32C17 -14 10 0 0 0C10 -14 12 -44 4 -63Z" fill="{c-}" opacity=".6"/>
<path d="M-27 -44Q-25 -54 -18 -57M-7 -46Q-6 -54 -2 -58" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".8"/>
<path d="M-9 -61C-4 -65 -4 -70 -7 -78Q0 -82 6 -78C5 -70 6 -65 11 -61Q1 -56 -9 -61Z" fill="#6E8B4A"/>
<path d="M4 -66C12 -78 28 -78 36 -70C30 -60 14 -58 4 -66Z" fill="#46AB79"/>
""", c="orange")

prop("peas", 92, 42, """
<g transform="translate(5 0) scale(.96) rotate(-12 0 -22)">
<path d="M-44 -24C-26 -46 26 -46 44 -24C26 -4 -26 -4 -44 -24Z" fill="{c-}"/>
<g fill="{c2}"><circle cx="-26" cy="-26" r="8"/><circle cx="-11" cy="-27" r="10"/><circle cx="7" cy="-27" r="10"/><circle cx="23" cy="-26" r="9"/></g>
<g fill="{c2++}"><circle cx="-28" cy="-29" r="2.5"/><circle cx="-14" cy="-31" r="3"/><circle cx="4" cy="-31" r="3"/><circle cx="20" cy="-29" r="2.5"/></g>
<path d="M-44 -24C-26 -16 26 -16 44 -24C28 6 -28 6 -44 -24Z" fill="{c}"/>
<path d="M-30 -14C-14 -8 10 -8 24 -12" stroke="{c+}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-44 -24Q-50 -26 -50 -32" stroke="#2F7D5B" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-46 -26C-46 -34 -40 -38 -32 -37C-32 -30 -38 -24 -46 -26Z" fill="#2F9A67"/></g>
<circle cx="34" cy="-7" r="7" fill="{c2}"/><circle cx="32" cy="-9" r="2" fill="{c2++}"/>
""", c="#4FAE68", c2="#A6D65C")


def _bean(x, y, a, key):
    return (
        f'<g transform="translate({x} {y}) rotate({a})">'
        f'<path d="M-15 2C-17 -9 -8 -13 0 -9C5 -7 10 -12 15 -7C20 0 13 11 0 10C-8 10 -14 9 -15 2Z" fill="{{{key}}}"/>'
        f'<path d="M17 -3C18 5 10 11 0 10C-7 10 -13 8 -15 3C-4 7 10 6 17 -3Z" fill="{{{key}-}}"/>'
        f'<ellipse cx="-8" cy="-5" rx="4" ry="2" fill="{{{key}++}}" opacity=".7" transform="rotate(-15 -8 -5)"/></g>'
    )


prop("beans", 86, 48, _bean(-6, -34, 12, "c2") + _bean(17, -29, -28, "c") + _bean(-24, -17, -14, "c")
     + _bean(4, -13, 8, "c") + _bean(26, -11, -10, "c2"), c="#A8433F", c2="#E3C39A", desc="loviya donalari")

prop("nuts", 92, 54, """
<path d="M-44 -24C-44 -40 -30 -50 -17 -50C-3 -50 8 -40 8 -24C8 -8 -4 0 -18 0C-32 0 -44 -8 -44 -24Z" fill="{c}"/>
<path d="M-6 -47C3 -42 8 -34 8 -24C8 -8 -4 0 -18 0C-2 -8 4 -30 -6 -47Z" fill="{c-}"/>
<path d="M-18 -49C-23 -34 -13 -18 -18 -1M-30 -42C-38 -36 -30 -28 -36 -20C-38 -14 -32 -10 -29 -7M-24 -34C-28 -28 -24 -22 -27 -14M-8 -42C-2 -36 -10 -30 -4 -22C-2 -16 -8 -12 -8 -7" stroke="{c--}" stroke-width="2.5" stroke-linecap="round" fill="none"/>
<path d="M29 -54C39 -46 44 -36 40 -27C37 -20 24 -20 20 -27C16 -36 20 -46 29 -54Z" fill="{c2}"/>
<path d="M29 -54C39 -46 44 -36 40 -27C38 -23 33 -21 29 -22C34 -32 34 -44 29 -54Z" fill="{c2-}"/>
<path d="M28 -46Q25 -38 26 -29M34 -40Q36 -34 34 -28" stroke="{c2--}" stroke-width="2" stroke-linecap="round" fill="none"/>
<path d="M6 -10C6 -20 15 -22 21 -18C26 -15 29 -21 36 -20C46 -18 47 -4 38 -1C31 1 27 -3 22 -1C15 2 6 0 6 -10Z" fill="#E9C48B"/>
<path d="M44 -11C44 -7 42 -3 38 -1C31 1 27 -3 22 -1C16 1 9 0 7 -5C20 -4 36 -4 44 -11Z" fill="#CFA36B"/>
<path d="M13 -15V-8M19 -14V-8M31 -15V-8M37 -16V-9" stroke="#CFA36B" stroke-width="2" stroke-linecap="round"/>
""", c="#C9935E", c2="#A9683F", desc="yong'oq, bodom, yeryong'oq")

prop("eggplant", 82, 70, """
<g transform="translate(-3 0)">
<path d="M19 -56C8 -50 0 -42 -14 -40C-32 -37 -40 -26 -37 -15C-34 -2 -18 2 -2 -1C20 -5 36 -22 37 -42C37 -50 28 -60 19 -56Z" fill="{c}"/>
<path d="M37 -42C36 -22 20 -5 -2 -1C-14 1 -26 0 -33 -7C-10 -4 24 -20 29 -53C34 -50 37 -46 37 -42Z" fill="{c-}"/>
<path d="M-29 -22Q-26 -30 -15 -32" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none" opacity=".8"/>
<path d="M12 -53C14 -60 24 -65 32 -60C40 -56 43 -46 39 -38C35 -39 34 -43 34 -47C29 -44 25 -46 25 -51C20 -48 15 -49 12 -53Z" fill="#46AB79"/>
<path d="M30 -60Q33 -66 40 -67" stroke="#2F7D5B" stroke-width="6" stroke-linecap="round" fill="none"/></g>
""", c="#7450A8")


# --- non va fastfud --------------------------------------------------------------------------------------------

prop("bread", 112, 62, """
<path d="M-56 -25C-58 -48 -32 -62 0 -62C32 -62 58 -48 56 -25C56 -8 47 0 35 0H-35C-47 0 -56 -8 -56 -25Z" fill="{c}"/>
<path d="M56 -25C56 -8 47 0 35 0H-35C-46 0 -54 -7 -56 -20C-36 -8 46 -4 46 -46C53 -41 56 -34 56 -25Z" fill="{c-}"/>
<path d="M-38 -48C-26 -48 -18 -36 -20 -20C-30 -22 -39 -34 -38 -48ZM-11 -55C2 -54 10 -40 7 -22C-4 -26 -13 -40 -11 -55ZM18 -54C30 -51 36 -38 32 -23C22 -28 15 -41 18 -54Z" fill="{c2}"/>
<path d="M-38 -48C-32 -40 -26 -30 -20 -20C-30 -22 -39 -34 -38 -48ZM-11 -55C-6 -44 0 -32 7 -22C-4 -26 -13 -40 -11 -55ZM18 -54C22 -44 26 -32 32 -23C22 -28 15 -41 18 -54Z" fill="{c2-}"/>
<path d="M-49 -30Q-48 -39 -42 -45M-24 -56Q-20 -58 -16 -58" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".7"/>
""", c="#D98E4F", c2="#FBE3B8", desc="buxanka non")

prop("uzbek-bread", 108, 78, """
<ellipse cx="0" cy="-34" rx="53" ry="34" fill="{c--}"/>
<ellipse cx="0" cy="-42" rx="54" ry="36" fill="{c}"/>
<path d="M30 -72C46 -66 54 -54 54 -42C54 -22 30 -6 0 -6C-16 -6 -30 -10 -40 -18C-8 -10 46 -26 30 -72Z" fill="{c-}"/>
<ellipse cx="0" cy="-43" rx="36" ry="23" fill="{c-}"/>
<ellipse cx="0" cy="-41" rx="34" ry="21" fill="{c2}"/>
<path d="M-43 -56C-37 -66 -24 -73 -9 -74" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none" opacity=".75"/>
<path d="M0 -44C-5 -50 -4 -55 0 -58C4 -55 5 -50 0 -44ZM0 -38C-5 -33 -4 -27 0 -24C4 -27 5 -33 0 -38ZM-4 -41C-11 -45 -19 -44 -24 -41C-19 -38 -11 -37 -4 -41ZM4 -41C11 -45 19 -44 24 -41C19 -38 11 -37 4 -41Z" fill="{c-}"/>
<g stroke="{c--}" stroke-width="2.6" stroke-linecap="round"><path d="M-14 -52h1M14 -52h1M-14 -30h1M14 -30h1M-9 -47h1M9 -47h1M-9 -35h1M9 -35h1M-22 -50h1M22 -50h1M-22 -32h1M22 -32h1M-10 -57h1M10 -57h1M-10 -25h1M10 -25h1M-29 -45h1M29 -45h1M-29 -37h1M29 -37h1M0 -41h1"/></g>
""" + _bits("-46,-42,80 -42,-28,50 -26,-16,25 -6,-11,5 16,-13,-15 35,-22,-40 45,-36,80 42,-54,60 27,-67,30 7,-71,5 -30,-61,-30", 2.6, 1.5, "#FFF1D6"),
     c="#E09A4C", c2="#F2C075", desc="dumaloq non, chekich naqshi bilan")

prop("toast", 68, 64, """
<path d="M-23 0C-28 0 -30 -3 -30 -7V-34C-38 -41 -34 -64 -14 -64H14C34 -64 38 -41 30 -34V-7C30 -3 28 0 23 0Z" fill="{c-}"/>
<path d="M-23 -3C-27 -3 -28 -5 -28 -8V-35C-35 -41 -32 -62 -14 -62H12C31 -62 33 -41 26 -35V-8C26 -5 25 -3 21 -3Z" fill="{c}"/>
<path d="M-19 -8C-22 -8 -23 -9 -23 -12V-37C-30 -42 -26 -57 -13 -57H11C25 -57 28 -42 21 -37V-12C21 -9 20 -8 17 -8Z" fill="{c2}"/>
<path d="M-16 -34C-18 -44 -4 -48 4 -45C14 -44 18 -34 14 -27C12 -20 9 -22 8 -16C6 -12 2 -14 2 -20C-4 -20 -15 -22 -16 -34Z" fill="#FFE08A"/>
<g transform="rotate(-10 0 -34)"><rect x="-9" y="-40" width="18" height="15" rx="3" fill="#F2B93E"/><rect x="-9" y="-43" width="18" height="14" rx="3" fill="#FFD25E"/><rect x="-6" y="-40" width="8" height="3" rx="1" fill="#FFF1D6"/></g>
""" + _dots("-18,-50 -14,-14 16,-50 14,-12 -19,-22", 1.6, "{c2-}"), c="#C9803F", c2="#F4D29A")

prop("croissant", 100, 58, """
<path d="M-48 -4C-54 -18 -46 -34 -32 -38L-26 -15C-31 -12 -35 -8 -37 -2Q-43 3 -48 -4Z" fill="{c-}"/>
<path d="M48 -4C54 -18 46 -34 32 -38L26 -15C31 -12 35 -8 37 -2Q43 3 48 -4Z" fill="{c--}"/>
<path d="M-40 -34C-38 -48 -24 -54 -14 -50L-9 -19C-16 -20 -22 -18 -27 -14C-34 -18 -40 -26 -40 -34Z" fill="{c}"/>
<path d="M40 -34C38 -48 24 -54 14 -50L9 -19C16 -20 22 -18 27 -14C34 -18 40 -26 40 -34Z" fill="{c-}"/>
<path d="M-20 -48C-14 -60 14 -60 20 -48C20 -36 16 -24 11 -18Q0 -23 -11 -18C-16 -24 -20 -36 -20 -48Z" fill="{c}"/>
<path d="M8 -57C14 -56 18 -53 20 -48C20 -36 16 -24 11 -18L5 -20C10 -32 11 -46 8 -57Z" fill="{c-}"/>
<path d="M-12 -49C-6 -53 -2 -53 2 -52M-33 -36C-32 -41 -29 -44 -25 -45M-44 -16C-44 -22 -41 -27 -37 -30" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".8"/>
<path d="M-10 -40Q-9 -32 -6 -26M1 -42V-28" stroke="{c-}" stroke-width="2.5" stroke-linecap="round" fill="none"/>
""", c="#E8A24F")

prop("sandwich", 100, 68, """
<path d="M-48 -42C-50 -44 -48 -46 -46 -47L8 -67Q12 -69 16 -66L47 -46Q50 -43 47 -42Z" fill="{c-}"/>
<path d="M-38 -43L9 -61Q12 -62 14 -60L40 -43Z" fill="{c+}"/>
<path d="M-46 -12H46V-5C46 -1 44 0 41 0H-41C-44 0 -46 -1 -46 -5Z" fill="{c}"/><rect x="-46" y="-4" width="92" height="4" rx="2" fill="{c2}"/>
<rect x="-45" y="-19" width="90" height="8" rx="4" fill="#F59CA6"/>
<path d="M-46 -23H46L30 -23L20 -12L8 -23Z" fill="#FFC93F"/><rect x="-46" y="-24" width="92" height="5" rx="2" fill="#FFD25E"/>
<rect x="-42" y="-30" width="38" height="7" rx="3" fill="#EE5246"/><rect x="0" y="-30" width="40" height="7" rx="3" fill="#EE5246"/>
<path d="M-47 -34H47C51 -28 42 -24 37 -29C32 -23 25 -24 20 -29C15 -23 7 -24 3 -29C-2 -23 -10 -24 -14 -29C-19 -23 -27 -24 -31 -29C-37 -23 -51 -26 -47 -34Z" fill="#6DBB5E"/>
<rect x="-48" y="-45" width="96" height="12" rx="4" fill="{c}"/>
<path d="M32 -45H44Q48 -45 48 -41V-37Q48 -33 44 -33H32ZM32 -12H46V-5Q46 0 41 0H32Z" fill="{c-}" opacity=".6"/>
""", c="#F8DDA8", c2="#D9A05B")

prop("burger", 92, 74, """
<path d="M-40 -14H40V-9C40 -3 34 0 28 0H-28C-34 0 -40 -3 -40 -9Z" fill="{c}"/>
<path d="M26 -14H40V-9C40 -3 34 0 28 0H-28C-33 0 -37 -2 -39 -5C-16 -5 22 -4 26 -14Z" fill="{c-}"/>
<rect x="-44" y="-28" width="88" height="16" rx="8" fill="#7A4433"/><rect x="-38" y="-26" width="50" height="4" rx="2" fill="#9A5B45"/>
<path d="M-42 -32H42L28 -30L16 -18L2 -30L-18 -30L-28 -22L-38 -30Z" fill="#FFC93F"/>
<rect x="-40" y="-39" width="80" height="8" rx="4" fill="#EE5246"/>
<path d="M-44 -44H44C49 -38 40 -32 34 -38C29 -31 21 -32 16 -38C11 -31 3 -32 -2 -38C-7 -31 -15 -32 -20 -38C-25 -31 -33 -32 -36 -38C-43 -33 -49 -38 -44 -44Z" fill="#7CC667"/>
<path d="M-44 -46C-44 -64 -24 -74 0 -74C24 -74 44 -64 44 -46C44 -43 42 -42 39 -42H-39C-42 -42 -44 -43 -44 -46Z" fill="{c}"/>
<path d="M22 -71C36 -67 44 -58 44 -46C44 -43 42 -42 39 -42H-10C22 -44 34 -54 22 -71Z" fill="{c-}"/>
<path d="M-35 -52Q-32 -61 -21 -65" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".7"/>
""" + _bits("-12,-64,-20 -16,-54,20 -1,-58,0 5,-67,20 14,-57,30 24,-62,40 29,-51,30", 2.8, 1.7, "#FFF1D6"), c="#E09A4C")

prop("hot-dog", 108, 50, """
<path d="M-48 -24C-50 -42 -30 -48 0 -48C30 -48 50 -42 48 -24Z" fill="{c-}"/>
<path d="M-41 -29C-20 -34 20 -34 41 -29" stroke="{c2-}" stroke-width="22" stroke-linecap="round" fill="none"/>
<path d="M-41 -31C-20 -36 20 -36 41 -31" stroke="{c2}" stroke-width="18" stroke-linecap="round" fill="none"/>
<path d="M-38 -36C-34 -44 -28 -44 -24 -37C-20 -30 -14 -30 -10 -38C-6 -45 0 -45 4 -38C8 -31 14 -31 18 -38C22 -44 28 -44 32 -36" stroke="#FFD25E" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-50 -22C-50 -30 -42 -28 -34 -26C-14 -22 14 -22 34 -26C42 -28 50 -30 50 -22C50 -6 34 0 0 0C-34 0 -50 -6 -50 -22Z" fill="{c}"/>
<path d="M44 -28C48 -28 50 -26 50 -22C50 -6 34 0 0 0C-24 0 -40 -3 -46 -11C-14 -4 38 -4 44 -28Z" fill="{c-}"/>
<path d="M-42 -20C-32 -17 -20 -15 -8 -15" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".7"/>
""", c="#E5A75C", c2="#D2603F")

prop("pizza", 128, 66, """
<ellipse cx="0" cy="-28" rx="62" ry="28" fill="{c--}"/>
<ellipse cx="0" cy="-36" rx="64" ry="29" fill="{c}"/>
<ellipse cx="0" cy="-36" rx="55" ry="24" fill="#D9503F"/>
<ellipse cx="0" cy="-37" rx="52" ry="22" fill="{c2}"/>
<path d="M-50 -43C-36 -58 20 -64 44 -50C20 -56 -26 -54 -50 -43Z" fill="{c2++}" opacity=".8"/>
<path d="M-51 -34L51 -40M-28 -18L28 -55M-24 -56L26 -18" stroke="{c-}" stroke-width="2.5"/>
<g fill="#D9503F"><ellipse cx="-32" cy="-43" rx="9" ry="5"/><ellipse cx="3" cy="-50" rx="9" ry="5"/><ellipse cx="34" cy="-46" rx="8" ry="4"/><ellipse cx="-27" cy="-28" rx="9" ry="5"/><ellipse cx="4" cy="-24" rx="10" ry="5"/><ellipse cx="33" cy="-31" rx="9" ry="5"/></g>
<g fill="#EE7A62"><ellipse cx="-33" cy="-44" rx="5" ry="2"/><ellipse cx="2" cy="-51" rx="5" ry="2"/><ellipse cx="-28" cy="-29" rx="5" ry="2"/><ellipse cx="3" cy="-25" rx="6" ry="2"/><ellipse cx="32" cy="-32" rx="5" ry="2"/></g>
<path d="M-14 -40C-10 -46 -2 -45 1 -41C-3 -36 -10 -36 -14 -40ZM12 -35C15 -40 22 -39 24 -36C21 -32 15 -31 12 -35ZM-45 -36C-42 -40 -36 -39 -34 -36C-37 -33 -42 -33 -45 -36Z" fill="#46AB79"/>
""", c="#DD9A52", c2="#FFD06B")

prop("pizza-slice", 70, 88, """
<path d="M-29 -70L-3 -3Q0 2 3 -3L29 -70Z" fill="{c-}"/>
<path d="M-28 -74L-3 -9Q0 -4 3 -9L28 -74Z" fill="{c2}"/>
<path d="M14 -74H28L3 -9Q1 -6 -1 -7Z" fill="{c2-}" opacity=".7"/>
<path d="M-22 -58C-20 -52 -20 -44 -17 -42C-14 -41 -14 -48 -14 -52ZM10 -26C10 -20 9 -14 12 -13C15 -13 14 -22 15 -39Z" fill="{c2}"/>
<circle cx="-10" cy="-58" r="9" fill="#D9503F"/><circle cx="12" cy="-50" r="8" fill="#C8483C"/><circle cx="-1" cy="-30" r="8" fill="#D9503F"/>
<circle cx="-12" cy="-60" r="4" fill="#EE7A62"/><circle cx="10" cy="-52" r="3" fill="#EE7A62"/><circle cx="-3" cy="-32" r="3" fill="#EE7A62"/>
<path d="M2 -66C6 -71 13 -69 15 -65C11 -61 5 -61 2 -66ZM-9 -43C-7 -48 -1 -48 2 -44C-1 -40 -6 -39 -9 -43Z" fill="#46AB79"/>
<path d="M-35 -78C-35 -90 -18 -87 0 -87C18 -87 35 -90 35 -78C35 -67 18 -70 0 -70C-18 -70 -35 -67 -35 -78Z" fill="{c}"/>
<path d="M22 -87C30 -87 35 -85 35 -78C35 -67 18 -70 0 -70C-10 -70 -20 -69 -27 -70C-10 -76 22 -72 22 -87Z" fill="{c-}"/>
<path d="M-28 -81Q-18 -83 -6 -83" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".7"/>
""", hold=(0, -80), c="#DD9A52", c2="#FFD06B")

prop("fries", 76, 88, """
<g fill="{c-}"><rect x="-22" y="-80" width="10" height="50" rx="3" transform="rotate(-10 -17 -40)"/><rect x="-3" y="-86" width="10" height="50" rx="3" transform="rotate(5 2 -40)"/><rect x="14" y="-80" width="10" height="50" rx="3" transform="rotate(13 19 -40)"/></g>
<g fill="{c}"><rect x="-27" y="-66" width="10" height="40" rx="3" transform="rotate(-14 -22 -30)"/><rect x="-14" y="-86" width="10" height="56" rx="3" transform="rotate(-3 -9 -40)"/><rect x="5" y="-78" width="10" height="50" rx="3" transform="rotate(8 10 -40)"/><rect x="19" y="-66" width="10" height="40" rx="3" transform="rotate(17 24 -30)"/><rect x="-5" y="-68" width="10" height="40" rx="3"/></g>
<path d="M-12 -82L-10 -58M10 -74L8 -56M-3 -64V-52M-26 -62L-22 -50M29 -62L26 -52" stroke="{c++}" stroke-width="2.5" stroke-linecap="round"/>
<path d="M-30 -52C-18 -40 18 -40 30 -52L24 -4Q23 0 19 0H-19Q-23 0 -24 -4Z" fill="{c2}"/>
<path d="M30 -52L24 -4Q23 0 19 0H4C14 -10 18 -28 17 -45Q24 -47 30 -52Z" fill="{c2-}"/>
<circle cx="-2" cy="-22" r="10" fill="{c2++}"/><path d="M-7 -21Q-2 -15 3 -21" stroke="{c2}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", hold=(0, -22), c="yellow", c2="red", desc="qizil qutichada; c2 — quti")

# --- issiq ovqatlar --------------------------------------------------------------------------------------------

prop("salad", 104, 74, """
<path d="M-44 -40C-52 -52 -42 -62 -32 -58C-30 -70 -12 -72 -8 -64C0 -76 18 -74 20 -64C32 -70 44 -62 40 -52C50 -50 50 -42 44 -38Z" fill="#46AB79"/>
<path d="M-38 -38C-42 -50 -30 -56 -22 -50C-18 -62 0 -62 4 -52C12 -62 30 -58 28 -48C38 -52 44 -44 40 -36Z" fill="#8FD07A"/>
<path d="M-28 -42Q-26 -50 -24 -54M-4 -44Q-6 -54 -8 -58M24 -42Q26 -50 28 -54" stroke="#DDF0B8" stroke-width="2.5" stroke-linecap="round" fill="none"/>
<circle cx="-16" cy="-50" r="9" fill="#EE5246"/><path d="M-22 -52Q-20 -57 -15 -57" stroke="#FFB3A8" stroke-width="3" stroke-linecap="round" fill="none"/>
<circle cx="35" cy="-48" r="8" fill="#EE5246"/>
<circle cx="11" cy="-52" r="10" fill="#4FA85E"/><circle cx="11" cy="-52" r="8" fill="#E4F3C8"/><path d="M11 -57V-54M7 -50L9 -51M15 -50L13 -51" stroke="#A9CF7C" stroke-width="2.5" stroke-linecap="round"/>
<path d="M-50 -42H50C50 -18 32 -5 18 -4V0H-18V-4C-32 -5 -50 -18 -50 -42Z" fill="{c}"/>
<path d="M50 -42C50 -18 32 -5 18 -4V0H0C22 -8 34 -22 35 -42Z" fill="{c-}"/>
<rect x="-52" y="-45" width="104" height="8" rx="4" fill="{c+}"/>
<path d="M-40 -30Q-36 -20 -28 -14" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".8"/>
""", hold=(0, -10), c="sky")

prop("pasta", 116, 62, _plate(58, 13) + """
<path d="M-40 -19C-44 -38 -22 -50 0 -50C22 -50 44 -38 40 -19C32 -8 -32 -8 -40 -19Z" fill="{c}"/>
<path d="M26 -44C38 -38 42 -30 40 -19C32 -8 -20 -8 -34 -15C0 -12 34 -20 26 -44Z" fill="{c-}"/>
<path d="M-36 -22C-34 -34 -20 -36 -14 -28C-10 -20 -20 -14 -26 -18M-8 -14C-14 -26 0 -34 8 -26C14 -20 8 -13 2 -14M36 -22C34 -34 20 -36 14 -28M-30 -32C-20 -44 -6 -42 -2 -34M8 -36C16 -44 28 -40 32 -32M14 -14C20 -22 28 -22 32 -16" stroke="{c--}" stroke-width="2.5" stroke-linecap="round" fill="none" opacity=".6"/>
<path d="M-24 -40C-26 -52 -8 -58 2 -56C16 -58 28 -48 22 -39C18 -33 14 -40 9 -36C5 -28 -2 -30 -5 -37C-11 -32 -22 -32 -24 -40Z" fill="#DE4E3E"/>
<circle cx="-9" cy="-49" r="7" fill="#8A4B36"/><circle cx="9" cy="-47" r="7" fill="#7A4030"/><circle cx="-11" cy="-51" r="2.5" fill="#B87659"/><circle cx="7" cy="-49" r="2.5" fill="#B87659"/>
<path d="M-2 -52C-6 -60 2 -64 8 -62C8 -55 4 -51 -2 -52Z" fill="#46AB79"/>
""", c="#FFD777", c2="white", desc="c2 — likopcha")

prop("rice-bowl", 94, 75, """
<path d="M-38 -40C-40 -50 -30 -58 -22 -57C-16 -67 4 -69 12 -61C24 -63 38 -52 38 -40Z" fill="#FFFFFF"/>
<path d="M12 -61C24 -63 38 -52 38 -40H4C18 -44 20 -54 12 -61Z" fill="#E3E1F0"/>
""" + _bits("-26,-47,30 -16,-53,-20 -10,-44,40 -2,-58,10 4,-48,-30 14,-54,30 26,-49,-20 -20,-60,0 22,-43,20", 3.4, 1.6, "#CFCBE2") + """
<path d="M4 -46L41 -73M10 -44L45 -68" stroke="#B5714A" stroke-width="3.5" stroke-linecap="round"/>
<path d="M-42 -41H42C42 -18 28 -7 16 -5V0H-16V-5C-28 -7 -42 -18 -42 -41Z" fill="{c}"/>
<path d="M42 -41C42 -18 28 -7 16 -5V0H2C20 -10 28 -24 28 -41Z" fill="{c-}"/>
<rect x="-44" y="-45" width="88" height="7" rx="3" fill="{c+}"/>
<path d="M-37 -26C-28 -20 -20 -28 -12 -24C-4 -19 6 -28 14 -24C22 -19 30 -26 38 -25" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", hold=(0, -12), c="blue")

prop("plov", 140, 72, """
<ellipse cx="0" cy="-14" rx="66" ry="14" fill="{c2--}"/>
<ellipse cx="0" cy="-19" rx="70" ry="16" fill="{c}"/>
<ellipse cx="0" cy="-19" rx="63" ry="13" fill="none" stroke="{c2}" stroke-width="4" stroke-dasharray="7 4"/>
<path d="M-50 -21C-46 -38 -24 -60 0 -60C24 -60 46 -38 50 -21C38 -10 -38 -10 -50 -21Z" fill="{c3}"/>
<path d="M22 -54C36 -46 47 -32 50 -21C38 -10 -26 -10 -42 -17C0 -14 34 -24 22 -54Z" fill="{c3-}"/>
<path d="M-38 -24L-28 -28M-26 -38L-18 -44M-20 -20L-8 -22M-4 -34L6 -30M10 -18L22 -22M30 -34L22 -40M30 -24L40 -20M-14 -32L-22 -30M14 -30L22 -28" stroke="#F07F2E" stroke-width="4" stroke-linecap="round"/>
<path d="M-34 -32L-31 -35M-32 -19L-28 -18M-12 -27L-8 -29M2 -22L6 -20M16 -36L19 -33M-2 -16L3 -15M34 -28L37 -31M-14 -38L-11 -36M24 -16L28 -15" stroke="#FFF1CF" stroke-width="2.5" stroke-linecap="round"/>
<circle cx="-30" cy="-23" r="3" fill="#F3D9A0"/><circle cx="8" cy="-25" r="3" fill="#F3D9A0"/><circle cx="34" cy="-17" r="3" fill="#E5C486"/>
<path d="M-24 -46C-26 -56 -14 -62 -6 -57C0 -52 -2 -42 -10 -41C-16 -40 -23 -40 -24 -46ZM4 -44C2 -52 10 -58 18 -54C26 -50 24 -40 16 -39C10 -38 5 -39 4 -44Z" fill="#8A4B36"/>
<path d="M-20 -50C-18 -55 -12 -57 -8 -54M8 -48Q11 -53 17 -51" stroke="#B87659" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-1 -72C-1 -68 -3 -66 -7 -64C-14 -60 -13 -51 -6 -50C-2 -49 4 -49 8 -50C15 -51 15 -60 8 -64C5 -66 3 -68 4 -72Z" fill="#F6EDE4"/>
<path d="M0 -65C-6 -62 -7 -54 -4 -50M3 -65C8 -62 8 -54 5 -50" stroke="#CDB9CF" stroke-width="2" stroke-linecap="round" fill="none"/>
""", c="white", c2="blue", c3="#F4B44E", desc="laganda osh; c — lagan, c2 — naqshi")

prop("soup", 108, 88, """
<path d="M-20 -62C-27 -69 -13 -76 -20 -84M0 -64C-7 -71 7 -79 0 -87M20 -62C13 -69 27 -76 20 -84" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none" opacity=".9"/>
<path d="M-48 -42C-48 -18 -32 -6 -18 -5V0H18V-5C32 -6 48 -18 48 -42Z" fill="{c}"/>
<path d="M48 -42C48 -18 32 -6 18 -5V0H2C22 -8 32 -22 33 -36Z" fill="{c-}"/>
<ellipse cx="0" cy="-42" rx="50" ry="14" fill="{c+}"/>
<ellipse cx="0" cy="-41" rx="43" ry="10" fill="{c2}"/>
<path d="M43 -41C43 -35 24 -31 0 -31C-14 -31 -26 -32 -34 -35C-4 -33 30 -36 36 -46C41 -45 43 -43 43 -41Z" fill="{c2-}"/>
<g fill="#FF8F3D"><ellipse cx="-22" cy="-43" rx="6" ry="3"/><ellipse cx="4" cy="-37" rx="6" ry="3"/><ellipse cx="13" cy="-46" rx="5" ry="2.5"/></g>
<path d="M-10 -46C-7 -50 -1 -49 1 -46C-2 -43 -7 -43 -10 -46ZM-15 -37L-9 -36M22 -39L28 -40" fill="#46AB79" stroke="#46AB79" stroke-width="2" stroke-linecap="round"/>
<path d="M24 -42L49 -72" stroke="#A9A9BD" stroke-width="5" stroke-linecap="round"/><path d="M34 -56L48 -73" stroke="#CFD2E0" stroke-width="3" stroke-linecap="round"/>
<path d="M-39 -26Q-34 -17 -26 -12" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".8"/>
""", hold=(0, -12), c="coral", c2="#F7B84B")

prop("steak", 116, 60, """
<path d="M-56 -12C-56 -4 -50 0 -42 0H42C50 0 56 -4 56 -12Z" fill="{c2--}"/>
<ellipse cx="0" cy="-16" rx="58" ry="15" fill="{c2}"/>
<path d="M-46 -20C-30 -28 30 -28 48 -18M-44 -11Q-36 -8 -24 -6" stroke="{c2-}" stroke-width="2.5" stroke-linecap="round" fill="none"/>
<path d="M-42 -32C-44 -20 -34 -10 -16 -11C-2 -11 8 -16 20 -16C34 -16 44 -20 44 -34Z" fill="{c--}"/>
<path d="M-42 -34C-44 -50 -24 -60 -4 -57C14 -56 42 -56 44 -38C45 -24 28 -24 14 -22C-2 -18 -10 -16 -22 -17C-34 -18 -41 -24 -42 -34Z" fill="#F0CFA6"/>
<path d="M-37 -35C-38 -47 -22 -56 -4 -53C14 -52 37 -52 39 -38C39 -28 26 -28 13 -26C-1 -23 -10 -20 -22 -21C-32 -22 -36 -27 -37 -35Z" fill="{c}"/>
<path d="M-28 -26L-14 -51M-14 -23L2 -51M1 -25L16 -50M16 -28L29 -48" stroke="{c--}" stroke-width="4.5" stroke-linecap="round"/>
<path d="M-32 -38Q-30 -44 -25 -47" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".6"/>
<path d="M30 -16C38 -20 46 -28 50 -36M37 -20L36 -28M42 -25L42 -33M38 -20L46 -21M44 -27L52 -28" stroke="#46AB79" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="#A9573F", c2="#D9A877", desc="taxtachada qovurilgan steyk; c2 — taxta")

prop("meat", 98, 66, """
<path d="M-47 -34C-48 -12 -28 2 -4 0C20 0 47 -4 48 -34Z" fill="{c--}"/>
<path d="M-48 -38C-50 -56 -28 -68 -6 -65C20 -64 48 -60 48 -38C48 -20 26 -20 8 -14C-8 -8 -46 -10 -48 -38Z" fill="#FBE6DC"/>
<path d="M-42 -39C-43 -53 -25 -62 -6 -59C18 -58 42 -55 42 -39C42 -26 22 -26 6 -20C-10 -14 -40 -17 -42 -39Z" fill="{c}"/>
<path d="M42 -39C42 -26 22 -26 6 -20C-6 -16 -22 -16 -32 -22C-6 -20 28 -30 30 -53C37 -50 42 -46 42 -39Z" fill="{c-}"/>
<path d="M4 -52C10 -46 8 -38 14 -34M-2 -30C4 -32 10 -30 16 -28M18 -48C24 -46 26 -42 32 -42" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
<ellipse cx="-19" cy="-40" rx="12" ry="9" fill="#FFF6E9"/><ellipse cx="-19" cy="-40" rx="6" ry="4" fill="#E8B9A6"/>
<path d="M-40 -14C-32 -6 -18 -3 -4 -4" stroke="{c}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="#E4576A", desc="xom go'sht bo'lagi")

prop("chicken-leg", 76, 88, """
<g transform="translate(-25 -7) rotate(30)">
<path d="M-5 -34V-8C-13 -9 -14 2 -6 3C-3 8 5 8 6 2C14 0 12 -10 5 -8V-34Z" fill="#FFF3E0"/>
<path d="M1 -34H5V-8C12 -10 14 0 6 2C5 6 2 7 0 6C4 0 0 -6 1 -12Z" fill="#E2CDBE"/>
<path d="M0 -88C-20 -88 -30 -73 -28 -57C-26 -42 -13 -36 -9 -25Q0 -20 9 -25C13 -36 26 -42 28 -57C30 -73 20 -88 0 -88Z" fill="{c}"/>
<path d="M12 -86C24 -81 30 -70 28 -57C26 -42 13 -36 9 -25Q3 -22 -2 -23C2 -40 22 -54 12 -86Z" fill="{c-}"/>
<path d="M-20 -60C-20 -70 -14 -77 -6 -79" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none" opacity=".8"/>
<path d="M-11 -48Q-8 -46 -5 -48M0 -60Q3 -58 6 -60M-2 -36Q1 -34 4 -36" stroke="{c--}" stroke-width="2.5" stroke-linecap="round" fill="none"/></g>
""", hold=(-16, -16), c="#D9833F")

prop("sausage", 104, 52, """
<path d="M-44 -34Q-50 -38 -51 -44M44 -34Q50 -38 51 -44" stroke="{c--}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-36 -30C-20 -8 20 -8 36 -30" stroke="{c-}" stroke-width="26" stroke-linecap="round" fill="none"/>
<path d="M-37 -32C-20 -11 20 -11 37 -32" stroke="{c}" stroke-width="20" stroke-linecap="round" fill="none"/>
<path d="M-27 -30L-21 -16M-9 -22L-5 -7M10 -22L13 -7M27 -29L29 -15" stroke="{c--}" stroke-width="4" stroke-linecap="round"/>
<path d="M-38 -37Q-35 -33 -31 -29M-20 -23Q-16 -21 -12 -20M-2 -19H5" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".8"/>
""", hold=(0, -14), c="#C9593F")

prop("egg", 44, 56, """
<path d="M0 -56C13 -56 22 -36 22 -22C22 -8 13 0 0 0C-13 0 -22 -8 -22 -22C-22 -36 -13 -56 0 -56Z" fill="{c}"/>
<path d="M5 -55C15 -51 22 -34 22 -22C22 -8 13 0 0 0C-6 0 -11 -2 -15 -5C10 -4 18 -30 5 -55Z" fill="{c-}"/>
<ellipse cx="-9" cy="-35" rx="4" ry="8" fill="{c++}" opacity=".9" transform="rotate(16 -9 -35)"/>
""", c="#F7D9B8", desc="oq tuxum uchun c=ivory")

prop("fried-egg", 88, 44, """
<path d="M-42 -20C-46 -32 -30 -34 -22 -36C-12 -46 10 -40 20 -38C34 -38 48 -28 42 -18C40 -8 28 -8 20 -4C8 2 -8 0 -18 -2C-28 0 -40 -8 -42 -20Z" fill="#D9D5E8"/>
<path d="M-42 -23C-45 -34 -30 -36 -22 -38C-12 -47 10 -43 20 -40C34 -40 47 -31 42 -22C40 -12 28 -12 20 -8C8 -3 -8 -4 -18 -6C-28 -4 -40 -12 -42 -23Z" fill="{c2}"/>
<path d="M-15 -22C-15 -34 -6 -38 2 -38C12 -38 19 -32 19 -22C19 -13 -15 -13 -15 -22Z" fill="{c}"/>
<path d="M10 -36C16 -34 19 -29 19 -22C19 -15 0 -14 -9 -17C6 -17 14 -24 10 -36Z" fill="{c-}"/>
<ellipse cx="-6" cy="-31" rx="5" ry="3" fill="{c++}" transform="rotate(-28 -6 -31)"/>
""", c="#FFB52E", c2="white")

prop("omelette", 116, 56, _plate(58, 13) + """
<path d="M-42 -22C-44 -42 -22 -54 2 -54C28 -54 46 -40 43 -23C32 -10 -32 -10 -42 -22Z" fill="{c-}"/>
<path d="M-42 -25C-42 -43 -22 -54 2 -54C28 -54 45 -42 43 -27C24 -20 -22 -18 -42 -25Z" fill="{c}"/>
<path d="M-24 -40C-20 -47 -8 -50 0 -47C-4 -40 -16 -36 -24 -40ZM12 -44C20 -46 30 -42 32 -36C24 -34 14 -38 12 -44ZM-8 -30C0 -34 12 -32 16 -28C8 -25 -4 -25 -8 -30Z" fill="#E9A23B" opacity=".75"/>
<path d="M-36 -19C-16 -13 18 -14 36 -21" stroke="#FFF1D6" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-24 -31L-20 -33M-4 -42L0 -41M20 -30L24 -32M6 -37L9 -39M-32 -29L-29 -28M27 -45L30 -43" stroke="#46AB79" stroke-width="3.5" stroke-linecap="round"/>
<circle cx="-30" cy="-13" r="8" fill="#EE5246"/><path d="M-35 -14Q-34 -18 -30 -18" stroke="#FFB3A8" stroke-width="2.5" stroke-linecap="round" fill="none"/>
<path d="M-20 -8C-18 -16 -8 -17 -4 -12C-7 -6 -15 -4 -20 -8Z" fill="#46AB79"/>
""", c="yellow", c2="white", desc="likopchada; c2 — likopcha")

prop("plate-of-food", 140, 66, _plate(70, 16) + """
<g transform="translate(0 4) scale(1.2)">
<path d="M-50 -22C-52 -36 -38 -44 -28 -42C-18 -46 -6 -38 -6 -24C-14 -14 -42 -14 -50 -22Z" fill="#FFF6DD"/>
<path d="M-40 -34L-37 -32M-30 -38L-27 -39M-22 -30L-19 -32M-34 -25L-30 -24M-14 -28L-12 -25M-24 -20L-20 -19M-44 -25L-42 -28" stroke="#E3CB98" stroke-width="2.5" stroke-linecap="round"/>
<path d="M12 -46C8 -52 14 -58 20 -56C24 -60 32 -56 30 -50C36 -46 32 -38 26 -40H14C8 -40 8 -45 12 -46Z" fill="#3E9E62"/><path d="M17 -42H25V-32H17Z" fill="#B9D98A"/>
<circle cx="44" cy="-34" r="8" fill="#EE5246"/><path d="M39 -36Q40 -39 44 -39" stroke="#FFB3A8" stroke-width="2.5" stroke-linecap="round" fill="none"/>
<path d="M-8 -20C-10 -34 6 -40 20 -38C36 -38 50 -30 46 -20C40 -10 -2 -8 -8 -20Z" fill="{c-}"/>
<path d="M-8 -23C-8 -35 8 -41 20 -39C36 -38 48 -32 46 -24C36 -16 0 -14 -8 -23Z" fill="{c}"/>
<path d="M4 -21L12 -36M16 -20L24 -36M28 -21L35 -34" stroke="{c--}" stroke-width="3.5" stroke-linecap="round"/></g>
""", c="#C07048", c2="white", desc="guruch, go'sht va sabzavotli likopcha")

prop("cheese", 98, 64, """
<path d="M-48 -36H48V-6Q48 0 42 0H-42Q-48 0 -48 -6Z" fill="{c}"/>
<path d="M30 -36H48V-6Q48 0 42 0H22C28 -10 31 -22 30 -36Z" fill="{c-}"/>
<path d="M-48 -36C-46 -40 20 -62 26 -64C40 -62 48 -52 48 -36Z" fill="{c+}"/>
<path d="M-48 -36C-46 -40 20 -62 26 -64Q30 -63 33 -62L-34 -36Z" fill="{c++}"/>
<ellipse cx="-22" cy="-17" rx="10" ry="9" fill="{c-}"/><path d="M-32 -16A10 9 0 0 1 -13 -21C-20 -23 -28 -22 -32 -16Z" fill="{c--}"/>
<ellipse cx="10" cy="-24" rx="6" ry="5" fill="{c-}"/><ellipse cx="8" cy="-7" rx="4" ry="3" fill="{c-}"/><ellipse cx="38" cy="-14" rx="6" ry="7" fill="{c--}" opacity=".7"/>
<ellipse cx="20" cy="-49" rx="8" ry="4" fill="{c-}"/><ellipse cx="-6" cy="-42" rx="5" ry="2.5" fill="{c-}"/>
<path d="M-42 -30H-14" stroke="{c++}" stroke-width="3" stroke-linecap="round"/>
""", c="#FFC94A")

prop("butter", 108, 54, """
<ellipse cx="0" cy="-9" rx="50" ry="9" fill="{c2--}" opacity=".6"/><ellipse cx="0" cy="-13" rx="54" ry="11" fill="{c2}"/><ellipse cx="0" cy="-13" rx="44" ry="7" fill="{c2-}" opacity=".6"/>
<path d="M-14 -42H28V-12H-14Q-16 -12 -16 -14V-40Q-16 -42 -14 -42Z" fill="{c}"/>
<path d="M28 -42L42 -52V-23L28 -12Z" fill="{c-}"/>
<path d="M-16 -42L-2 -53H42L28 -42Z" fill="{c++}"/>
<path d="M-46 -14L-38 -22H-20L-24 -14Z" fill="{c++}"/><path d="M-46 -14H-24V-8H-44Q-46 -8 -46 -10Z" fill="{c}"/><path d="M-24 -14L-20 -22V-16L-24 -8Z" fill="{c-}"/>
<path d="M-10 -36H10M-10 -30H-2" stroke="{c++}" stroke-width="3" stroke-linecap="round"/>
<path d="M4 -42V-12M16 -42V-12" stroke="{c-}" stroke-width="1.5" opacity=".7"/>
""", c="yellow", c2="white", desc="c2 — likopcha")

# --- shirinliklar ----------------------------------------------------------------------------------------------

prop("cake", 124, 100, _plate(62, 13, "c3") + """
<path d="M-46 -62V-22C-46 -6 46 -6 46 -22V-62Z" fill="{c2}"/>
<path d="M24 -62H46V-22C46 -12 20 -10 -4 -10C20 -14 26 -36 24 -62Z" fill="{c2-}"/>
<path d="M-46 -30C-40 -20 40 -20 46 -30" stroke="{c-}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".6"/>
<path d="M-48 -64C-48 -50 -44 -44 -40 -44C-34 -44 -36 -54 -31 -53C-25 -52 -28 -34 -21 -34C-14 -34 -17 -50 -10 -50C-4 -50 -6 -40 1 -40C8 -40 5 -50 11 -50C18 -50 14 -32 21 -32C28 -32 25 -52 31 -53C36 -54 34 -42 40 -42C45 -42 48 -50 48 -64Z" fill="{c}"/>
<path d="M24 -64C24 -50 20 -38 23 -33C28 -34 25 -52 31 -53C36 -54 34 -42 40 -42C45 -42 48 -50 48 -64Z" fill="{c-}"/>
<ellipse cx="0" cy="-65" rx="48" ry="15" fill="{c+}"/>
<g fill="#FFFFFF"><circle cx="-34" cy="-69" r="7"/><circle cx="-12" cy="-62" r="8"/><circle cx="14" cy="-62" r="8"/><circle cx="35" cy="-69" r="7"/><circle cx="0" cy="-77" r="7"/></g>
""" + _dots("-34,-78 -12,-73 35,-78 0,-87", 7, "#E8485C") + _dots("14,-73", 7, "#D93F55") + _dots("-36,-80 -14,-75 12,-75 33,-80 -2,-89", 2, "#FFC2CA")
     + """<path d="M0 -93Q1 -97 4 -98M-34 -84Q-33 -88 -30 -89M35 -84Q36 -88 39 -89" stroke="#5C8A4A" stroke-width="2" stroke-linecap="round" fill="none"/>
""", hold=(0, -4), c="pink", c2="#FFF1D6", c3="white", desc="butun tort; c — krem, c2 — yon tomoni")

prop("cake-slice", 88, 76, """
<path d="M-42 -40L42 -46V-6Q42 0 36 0H-38Q-42 0 -42 -4Z" fill="{c2}"/>
<path d="M-42 -28L42 -32V-25L-42 -21ZM-42 -12L42 -14V-7L-42 -5Z" fill="{c+}"/>
<path d="M28 -46H42V-6Q42 0 36 0H24C29 -14 30 -30 28 -46Z" fill="{c2-}"/><path d="M29 -32L42 -32V-25L29 -24ZM28 -13L42 -14V-7L27 -6Z" fill="{c}"/>
<path d="M-44 -41C-42 -46 20 -62 26 -63C36 -63 44 -56 44 -48V-40C44 -32 36 -32 36 -38C36 -43 30 -43 29 -38C28 -30 19 -30 18 -37C17 -41 11 -41 10 -36C9 -30 1 -30 0 -36C-1 -39 -6 -39 -8 -35C-10 -31 -17 -31 -18 -35C-20 -38 -25 -37 -27 -34C-30 -30 -35 -32 -35 -35C-37 -38 -45 -36 -44 -41Z" fill="{c-}"/>
<path d="M-44 -41C-42 -46 20 -62 26 -63C36 -63 44 -56 44 -47C20 -47 -20 -43 -44 -41Z" fill="{c}"/>
<path d="M-26 -46C-10 -51 6 -55 16 -57" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
<ellipse cx="23" cy="-55" rx="12" ry="5" fill="#FFFFFF"/>
<path d="M23 -53C17 -55 11 -62 13 -68C15 -73 20 -72 23 -70C26 -72 32 -73 33 -68C35 -62 29 -55 23 -53Z" fill="#E8485C"/>
<path d="M14 -70C17 -75 29 -76 32 -70C28 -69 26 -68 23 -66C20 -68 18 -69 14 -70Z" fill="#46AB79"/>
""" + _dots("19,-63 25,-62 22,-58", 1.2, "#FFE08A"), hold=(0, -4), c="pink", c2="#F6CF8E", desc="c — krem, c2 — biskvit")


def _candle(x, y, fill):
    return (
        f'<rect x="{x - 3}" y="{y - 24}" width="6" height="26" rx="2" fill="{fill}"/>'
        f'<path d="M{x - 3} {y - 15}L{x + 3} {y - 19}M{x - 3} {y - 7}L{x + 3} {y - 11}" stroke="#FFFFFF" stroke-width="2.5"/>'
        f'<path d="M{x} {y - 42}C{x + 7} {y - 34} {x + 5} {y - 26} {x} {y - 26}C{x - 5} {y - 26} {x - 7} {y - 34} {x} {y - 42}Z" fill="#FFA24A"/>'
        f'<path d="M{x} {y - 35}C{x + 3} {y - 31} {x + 2} {y - 27} {x} {y - 27}C{x - 2} {y - 27} {x - 3} {y - 31} {x} {y - 35}Z" fill="#FFE9A8"/>'
    )


prop("birthday-cake", 134, 136, _plate(67, 13, "c3") + """
<path d="M-52 -54V-22C-52 -5 52 -5 52 -22V-54Z" fill="{c2}"/>
<path d="M30 -54H52V-22C52 -12 26 -9 0 -9C26 -14 32 -32 30 -54Z" fill="{c2-}"/>
<path d="M-54 -56C-54 -42 -48 -36 -43 -38C-37 -40 -38 -46 -32 -45C-25 -44 -27 -28 -19 -28C-11 -28 -14 -42 -6 -42C1 -42 0 -33 7 -33C14 -33 12 -43 19 -43C26 -43 24 -29 31 -30C38 -31 34 -46 41 -45C47 -44 54 -44 54 -56Z" fill="{c}"/>
<ellipse cx="0" cy="-57" rx="54" ry="14" fill="{c+}"/>
<path d="M-34 -90V-60C-34 -48 34 -48 34 -60V-90Z" fill="{c2}"/>
<path d="M18 -90H34V-60C34 -53 18 -51 0 -51C16 -56 20 -72 18 -90Z" fill="{c2-}"/>
<path d="M-36 -92C-36 -80 -30 -76 -26 -78C-22 -80 -22 -84 -17 -83C-11 -82 -14 -70 -7 -70C0 -70 -2 -82 5 -82C12 -82 9 -73 15 -73C21 -73 19 -83 24 -82C30 -81 36 -80 36 -92Z" fill="{c}"/>
<ellipse cx="0" cy="-93" rx="36" ry="10" fill="{c+}"/>
""" + _dots("-44,-20 -22,-14 0,-12 22,-14 44,-20", 5, "{c}") + _dots("-24,-62 -9,-58 9,-58 24,-62", 4, "{c}")
     + _bits("-40,-30,30 -5,-24,-30 14,-21,40 38,-28,-20 -22,-69,40 2,-63,-20 25,-71,30", 3.4, 1.6, "#FFB347")
     + _candle(-20, -94, "#5B8DEF") + _candle(20, -94, "#46AB79") + _candle(0, -90, "#E8596A"),
     hold=(0, -4), c="pink", c2="#FFF6E4", c3="white", desc="shamli tug'ilgan kun torti")

prop("cupcake", 60, 78, """
<path d="M-24 -34H24L18 -4Q17 0 13 0H-13Q-17 0 -18 -4Z" fill="{c2}"/>
<path d="M10 -34H24L18 -4Q17 0 13 0H4Z" fill="{c2-}"/>
<path d="M-15 -30L-11 -3M-5 -30L-4 -3M5 -30L4 -3M15 -30L11 -3" stroke="{c2--}" stroke-width="2" stroke-linecap="round" opacity=".6"/>
<path d="M-30 -36C-31 -46 -22 -50 -22 -50C-23 -58 -14 -61 -12 -61C-9 -66 -5 -68 0 -68C5 -68 9 -66 12 -61C14 -61 23 -58 22 -50C22 -50 31 -46 30 -36C28 -27 -28 -27 -30 -36Z" fill="{c}"/>
<path d="M12 -61C14 -61 23 -58 22 -50C22 -50 31 -46 30 -36C28 -28 -10 -28 -24 -31C6 -31 18 -44 12 -61Z" fill="{c-}"/>
<path d="M-22 -49C-8 -42 12 -44 21 -50M-12 -60C-4 -56 6 -57 11 -61" stroke="{c-}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-24 -38Q-24 -42 -20 -44" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<circle cx="0" cy="-70" r="7" fill="#E8485C"/><circle cx="-2" cy="-72" r="2" fill="#FFC2CA"/>
""" + _bits("-11,-39,40 3,-37,-30 17,-41,30 -10,-52,-30 7,-51,40", 3, 1.5, "#FFD25E"), hold=(0, -16), c="pink", c2="periwinkle")

prop("pie", 116, 69, """
<path d="M-54 -30L-42 -6C-36 2 36 2 42 -6L54 -30Z" fill="{c2}"/>
<path d="M30 -20L54 -30L42 -6C38 0 16 1 -6 0C14 -2 26 -8 30 -20Z" fill="{c2-}"/>
<path d="M-38 -14L-34 -6M-20 -8L-18 -3M0 -6V-2M20 -8L18 -3M38 -14L34 -6" stroke="{c2-}" stroke-width="2.5" stroke-linecap="round"/>
""" + f'<path d="{_scallop(0, -35, 57, 24, 26, 7)}" fill="{{c-}}"/><path d="{_scallop(0, -39, 57, 23, 26, 7)}" fill="{{c}}"/>' + """
<ellipse cx="0" cy="-40" rx="47" ry="16" fill="{c3}"/>
<path d="M-32 -29L-14 -55M-12 -26L10 -56M10 -25L30 -53M-45 -42L-6 -25M-32 -51L26 -27M-8 -55L44 -36" stroke="{c-}" stroke-width="7" stroke-linecap="round"/>
<path d="M-33 -31L-15 -56M-13 -28L9 -57M9 -27L29 -54M-45 -44L-6 -27M-32 -52L26 -29M-8 -56L44 -38" stroke="{c+}" stroke-width="5" stroke-linecap="round"/>
""", c="#E3A254", c2="silver", c3="#C93F4E", desc="katakli pirog; c2 — qolip, c3 — ichi")

prop("cookie", 62, 60, """
<path d="M0 -60C9 -61 18 -58 23 -51C30 -46 32 -36 30 -28C31 -18 26 -9 18 -5C11 1 1 1 -7 -1C-16 -1 -25 -8 -28 -16C-32 -24 -31 -35 -26 -42C-21 -52 -11 -60 0 -60Z" fill="{c}"/>
<path d="M12 -58C17 -57 20 -55 23 -51C30 -46 32 -36 30 -28C31 -18 26 -9 18 -5C11 1 1 1 -7 -1C-12 -1 -17 -3 -20 -6C6 -2 26 -26 12 -58Z" fill="{c-}"/>
<path d="M-24 -32C-23 -42 -16 -50 -7 -53" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".7"/>
<g fill="#6B3F2C"><ellipse cx="-11" cy="-40" rx="5" ry="4"/><ellipse cx="8" cy="-46" rx="5" ry="4"/><ellipse cx="-17" cy="-22" rx="5" ry="4"/><ellipse cx="1" cy="-28" rx="6" ry="5"/><ellipse cx="18" cy="-30" rx="5" ry="4"/><ellipse cx="-2" cy="-11" rx="5" ry="4"/><ellipse cx="14" cy="-14" rx="5" ry="4"/></g>
""" + _dots("-12,-41 7,-47 -18,-23 -1,-30 17,-31 -3,-12 13,-15", 1.5, "#A9745B") + """
<path d="M-4 -20L0 -18M19 -42L21 -39M-22 -30L-20 -33" stroke="{c--}" stroke-width="2" stroke-linecap="round"/>
""", c="#DDA15E")

prop("candy", 92, 44, """
<path d="M-20 -22L-42 -40C-46 -34 -42 -30 -46 -26C-42 -22 -46 -16 -43 -12C-44 -8 -42 -4 -38 -2Z" fill="{c-}"/>
<path d="M20 -22L42 -42C46 -36 42 -32 46 -28C42 -22 46 -18 43 -14C44 -10 42 -6 38 -4Z" fill="{c-}"/>
<path d="M-20 -22L-38 -34M-20 -22L-41 -20M-20 -22L-38 -9M20 -22L38 -36M20 -22L41 -23M20 -22L38 -10" stroke="{c+}" stroke-width="2.5" stroke-linecap="round"/>
<ellipse cx="0" cy="-22" rx="25" ry="20" fill="{c}"/>
<path d="M-4 -42C4 -34 6 -14 -2 -2L-13 -5C-6 -14 -7 -32 -15 -38ZM12 -40C18 -32 18 -14 11 -4L19 -9C26 -16 27 -28 19 -35Z" fill="{c2}"/>
<path d="M14 -39C21 -35 25 -29 25 -22C25 -11 14 -2 0 -2C-6 -2 -11 -4 -15 -6C8 -6 18 -20 14 -39Z" fill="{c--}" opacity=".25"/>
<ellipse cx="-11" cy="-32" rx="7" ry="3" fill="#FFFFFF" opacity=".8" transform="rotate(-30 -11 -32)"/>
""", c="magenta", c2="#FFE3F0")

prop("lollipop", 52, 104, """
<rect x="-3" y="-56" width="6" height="56" rx="3" fill="#FFFFFF"/><rect x="0" y="-56" width="3" height="56" rx="1" fill="#CFD2E0"/>
<circle cx="0" cy="-78" r="26" fill="{c}"/>
<path d="M0 -78C4 -82 9 -76 5 -72C-1 -66 -11 -72 -10 -80C-9 -91 5 -95 13 -87C22 -77 15 -62 1 -60C-13 -59 -22 -72 -19 -84" stroke="{c2}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M12 -101C21 -97 26 -88 26 -78C26 -64 14 -52 0 -52C-7 -52 -13 -54 -17 -58C10 -58 24 -80 12 -101Z" fill="{c--}" opacity=".3"/>
<path d="M-16 -92Q-11 -98 -4 -99" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none" opacity=".8"/>
<path d="M0 -44C-8 -52 -17 -50 -16 -44C-17 -38 -8 -36 0 -44C8 -36 17 -38 16 -44C17 -50 8 -52 0 -44Z" fill="{c3}"/><circle cx="0" cy="-44" r="4" fill="{c3-}"/>
""", hold=(0, -14), c="red", c2="#FFE3E6", c3="violet")

prop("chocolate", 70, 92, """
<g transform="rotate(8 0 -46)">
<rect x="-27" y="-89" width="54" height="80" rx="5" fill="{c-}"/>
<g fill="{c}"><rect x="-23" y="-86" width="22" height="16" rx="3"/><rect x="2" y="-86" width="22" height="16" rx="3"/><rect x="-23" y="-67" width="22" height="16" rx="3"/><rect x="2" y="-67" width="22" height="16" rx="3"/><rect x="-23" y="-48" width="22" height="16" rx="3"/><rect x="2" y="-48" width="22" height="16" rx="3"/></g>
<path d="M-19 -82H-8M6 -82H17M-19 -63H-8M6 -63H17" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
<path d="M-30 -42L-20 -49L-11 -40L0 -48L10 -39L20 -47L30 -40V-30H-30Z" fill="#E3E4EE"/>
<path d="M-30 -36L-20 -42L-11 -34L0 -41L10 -33L20 -40L30 -34V-6Q30 -3 27 -3H-27Q-30 -3 -30 -6Z" fill="{c2}"/>
<path d="M20 -40L30 -34V-6Q30 -3 27 -3H14C19 -14 21 -28 20 -40Z" fill="{c2-}"/>
<path d="M-23 -23H16M-23 -14H4" stroke="{c2++}" stroke-width="4" stroke-linecap="round"/></g>
""", hold=(-4, -18), c="#7A4836", c2="purple", desc="ochilgan shokolad; c2 — o'rami")

prop("ice-cream", 60, 108, """
<path d="M-21 -52H21L4 -4Q0 3 -4 -4Z" fill="{c3}"/>
<path d="M10 -52H21L4 -4Q0 2 -3 -2C4 -18 9 -34 10 -52Z" fill="{c3-}"/>
<path d="M-18 -44L6 -10M-8 -50L11 -24M6 -50L17 -38M18 -44L-6 -10M8 -50L-11 -24M-6 -50L-17 -38" stroke="{c3--}" stroke-width="2" opacity=".6"/>
<circle cx="-12" cy="-64" r="17" fill="{c}"/><circle cx="13" cy="-64" r="16" fill="{c2}"/>
<path d="M22 -77C27 -74 29 -69 29 -64C29 -55 22 -48 13 -48C10 -48 7 -49 5 -50C20 -52 26 -64 22 -77Z" fill="{c2-}"/>
<circle cx="1" cy="-84" r="17" fill="#FFF6E4"/><path d="M9 -99C15 -96 18 -90 18 -84C18 -75 10 -67 1 -67C-3 -67 -6 -68 -9 -70C8 -72 14 -86 9 -99Z" fill="#E6DAD6"/>
<path d="M-28 -58C-26 -52 -24 -46 -20 -47C-16 -47 -16 -52 -12 -51C-8 -50 -8 -42 -4 -42C1 -42 0 -50 4 -51C9 -52 8 -46 13 -46C18 -46 26 -50 28 -58Z" fill="{c}"/>
<path d="M4 -51C9 -52 8 -46 13 -46C18 -46 26 -50 28 -58H6Z" fill="{c2}"/>
<path d="M-24 -66Q-23 -72 -17 -75M-9 -88Q-7 -95 -1 -96" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none" opacity=".8"/>
<circle cx="2" cy="-101" r="6" fill="#E8485C"/><circle cx="0" cy="-103" r="2" fill="#FFC2CA"/>
""", hold=(0, -26), c="pink", c2="mint", c3="#E8AE62", desc="vafli stakanchada; c, c2 — sharlar rangi")

prop("donut", 70, 68, """
<circle cx="0" cy="-34" r="22" fill="none" stroke="{c2}" stroke-width="24"/>
<path d="M31 -46C38 -20 20 0 0 0C-14 0 -26 -8 -31 -19C-12 4 24 -8 31 -46Z" fill="{c2-}"/>
""" + f'<path d="{_scallop(0, -35, 29, 29, 11, 9)}M14 -35A14 14 0 0 0 -14 -35A14 14 0 0 0 14 -35Z" fill="{{c}}" fill-rule="evenodd"/>' + """
<path d="M-11 -34C-11 -42 -6 -46 0 -46C6 -46 11 -42 11 -34" stroke="{c2-}" stroke-width="3" fill="none"/>
<path d="M-23 -44Q-19 -53 -9 -57" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M6 -58L10 -55M20 -48L23 -44M-22 -30L-20 -25M-12 -16L-7 -15M5 -13L9 -16M20 -26L24 -29" stroke="#FFD25E" stroke-width="3.5" stroke-linecap="round"/>
<path d="M-4 -56L-1 -60M15 -54L16 -51M25 -38H21M-26 -36L-22 -37M-18 -22L-14 -23M-2 -10L0 -14M14 -20L16 -16" stroke="#8A6BF7" stroke-width="3.5" stroke-linecap="round"/>
""", hold=(-22, -30), c="pink", c2="#E2A45B", desc="c — glazur, c2 — xamiri")

prop("honey", 74, 104, """
<path d="M-24 -56H24C32 -52 35 -46 35 -38V-12C35 -4 30 0 23 0H-23C-30 0 -35 -4 -35 -12V-38C-35 -46 -32 -52 -24 -56Z" fill="{c}"/>
<path d="M18 -56H24C32 -52 35 -46 35 -38V-12C35 -4 30 0 23 0H6C22 -8 26 -34 18 -56Z" fill="{c-}"/>
<ellipse cx="0" cy="-60" rx="26" ry="7" fill="#F4F4FB"/><ellipse cx="0" cy="-60" rx="21" ry="4.5" fill="{c-}"/>
<path d="M-26 -60C-22 -52 22 -52 26 -60V-55C24 -48 -24 -48 -26 -55Z" fill="#DADBEA"/>
<path d="M14 -78L32 -101" stroke="#B5784C" stroke-width="5" stroke-linecap="round"/>
<path d="M3 -60C-3 -66 -1 -78 8 -83C16 -87 23 -80 20 -72C17 -64 10 -59 3 -60Z" fill="#C98A58"/>
<path d="M0 -72L13 -62M4 -79L18 -68" stroke="#96603C" stroke-width="3" stroke-linecap="round"/>
<path d="M-1 -66C2 -70 14 -62 12 -60C10 -56 4 -57 2 -58C0 -60 -2 -62 -1 -66Z" fill="{c+}"/>
<path d="M-18 -58C-20 -50 -20 -44 -16 -42C-12 -41 -12 -46 -11 -50C-10 -54 -6 -54 -5 -50C-4 -46 -5 -36 0 -36C5 -36 4 -46 4 -57Z" fill="{c+}"/>
<path d="M-20 -33H20Q23 -33 23 -30V-11Q23 -8 20 -8H-20Q-23 -8 -23 -11V-30Q-23 -33 -20 -33Z" fill="#FFF6E4"/>
<ellipse cx="0" cy="-19" rx="10" ry="7" fill="#FFC93F"/><path d="M-3 -25V-13M3 -25V-13" stroke="#4A4763" stroke-width="3"/>
<ellipse cx="-3" cy="-28" rx="6" ry="3" fill="#CFE6FA" transform="rotate(20 -3 -28)"/><circle cx="10" cy="-20" r="4" fill="#4A4763"/>
<path d="M-29 -18V-36Q-29 -42 -26 -46" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", hold=(0, -24), c="amber", desc="asal bankasi")

prop("jam", 64, 78, """
<path d="M-24 -56H24C29 -52 31 -48 31 -42V-10C31 -3 27 0 21 0H-21C-27 0 -31 -3 -31 -10V-42C-31 -48 -29 -52 -24 -56Z" fill="{c}"/>
<path d="M16 -56H24C29 -52 31 -48 31 -42V-10C31 -3 27 0 21 0H6C20 -8 24 -34 16 -56Z" fill="{c-}"/>
<path d="M-25 -12V-38Q-25 -43 -22 -46" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".8"/>
<rect x="-19" y="-38" width="38" height="28" rx="5" fill="#FFF6E4"/>
<path d="M0 -13C-5 -14 -10 -21 -9 -27C-7 -31 -2 -30 0 -28C2 -30 7 -31 9 -27C10 -21 5 -14 0 -13Z" fill="#E8485C"/>
<path d="M-8 -30C-5 -34 5 -34 8 -30C5 -28 3 -28 0 -25C-3 -28 -5 -28 -8 -30Z" fill="#46AB79"/>
<path d="M-25 -74C-24 -79 24 -79 25 -74L31 -54C26 -50 22 -56 16 -52C10 -49 6 -55 0 -52C-6 -49 -10 -55 -16 -52C-22 -49 -26 -56 -31 -54Z" fill="{c2}"/>
<path d="M25 -74L31 -54C26 -50 22 -56 16 -52C15 -60 14 -68 11 -77C18 -77 24 -76 25 -74Z" fill="{c2-}"/>
<path d="M-28 -64H28M-14 -76L-18 -52M0 -77V-52M14 -76L18 -52" stroke="{c2++}" stroke-width="3" opacity=".7"/>
<rect x="-26" y="-63" width="52" height="5" rx="2" fill="#FFF1D6"/>
""", c="#C8374B", c2="sky", desc="murabbo bankasi; c — murabbo rangi")

prop("popcorn", 78, 96, _dots("-24,-62 24,-62 0,-60", 12, "#F0DDB4") + """
<g fill="#FFF3D6"><circle cx="-16" cy="-70" r="11"/><circle cx="-28" cy="-56" r="9"/><circle cx="-2" cy="-68" r="11"/><circle cx="13" cy="-72" r="11"/><circle cx="28" cy="-58" r="9"/><circle cx="-8" cy="-82" r="10"/><circle cx="7" cy="-84" r="9"/><circle cx="-16" cy="-56" r="9"/><circle cx="14" cy="-56" r="10"/></g>
<path d="M-20 -72Q-17 -66 -11 -69M-6 -66Q-2 -61 3 -65M9 -72Q13 -67 18 -71M-10 -82Q-6 -78 -2 -82M5 -86Q9 -82 12 -86M-29 -58Q-26 -53 -22 -57M20 -57Q25 -53 29 -57" stroke="#EDBF62" stroke-width="3.5" stroke-linecap="round" fill="none"/>
<path d="M-34 -52Q-28 -46 -22 -51Q-16 -46 -11 -51Q-5 -46 0 -51Q5 -46 11 -51Q16 -46 22 -51Q28 -46 34 -52L25 -4Q24 0 20 0H-20Q-24 0 -25 -4Z" fill="{c2}"/>
<path d="M-34 -52Q-28 -46 -22 -51L-16 0H-20Q-24 0 -25 -4ZM-11 -51Q-5 -46 0 -51Q5 -46 11 -51L7 0H-7ZM22 -51Q28 -46 34 -52L25 -4Q24 0 20 0H16Z" fill="{c}"/>
<path d="M17 -49L22 -51Q28 -46 34 -52L25 -4Q24 0 20 0H6C13 -14 17 -32 17 -49Z" fill="{c--}" opacity=".25"/>
""", hold=(0, -24), c="red", c2="white", desc="yo'l-yo'l chelakda; c, c2 — yo'llari")

prop("yogurt", 70, 80, """
<path d="M10 -52L27 -78" stroke="#A9A9BD" stroke-width="5" stroke-linecap="round"/><path d="M17 -60L28 -77" stroke="#E3E4EE" stroke-width="2.5" stroke-linecap="round"/>
<path d="M-28 -50C-26 -62 -14 -60 -10 -64C-4 -72 6 -64 8 -60C16 -62 26 -60 28 -50Z" fill="#FFFFFF"/>
<path d="M-20 -53C-10 -58 0 -52 12 -56" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-28 -49H28L22 -5Q21 0 16 0H-16Q-21 0 -22 -5Z" fill="{c2}"/>
<path d="M-27 -40H27L23 -10H-23Z" fill="{c}"/>
<path d="M15 -49H28L22 -5Q21 0 16 0H4C12 -14 16 -32 15 -49Z" fill="{c--}" opacity=".25"/>
<path d="M-4 -12C-10 -13 -16 -21 -15 -28C-13 -33 -7 -32 -4 -30C-1 -32 5 -33 7 -28C8 -21 2 -13 -4 -12Z" fill="#E8485C"/>
<path d="M-14 -31C-10 -36 2 -36 6 -31C2 -29 -1 -29 -4 -26C-7 -29 -10 -29 -14 -31Z" fill="#46AB79"/>
""" + _dots("-8,-23 0,-23 -4,-18", 1.2, "#FFE08A") + """
<rect x="-31" y="-54" width="62" height="7" rx="3" fill="{c2}"/><path d="M14 -54H28Q31 -54 31 -51V-50Q31 -47 28 -47H14Z" fill="{c2-}"/>
<path d="M-30 -52C-37 -58 -38 -70 -30 -78C-18 -78 -9 -70 -11 -60C-16 -58 -23 -56 -30 -52Z" fill="{c}"/><path d="M-30 -52C-37 -58 -38 -70 -30 -78C-26 -70 -24 -62 -25 -55Z" fill="#CFD2E0"/><path d="M-21 -72Q-17 -69 -15 -64" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", hold=(0, -24), c="#FFB3CB", c2="white")

prop("pancakes", 112, 74, _plate(56, 13, "c2") + """
<rect x="-42" y="-28" width="84" height="13" rx="6" fill="{c-}"/><rect x="-42" y="-30" width="84" height="8" rx="4" fill="{c+}"/>
<rect x="-40" y="-39" width="84" height="13" rx="6" fill="{c-}"/><rect x="-40" y="-41" width="84" height="8" rx="4" fill="{c+}"/>
<rect x="-43" y="-50" width="84" height="13" rx="6" fill="{c-}"/>
<ellipse cx="-1" cy="-52" rx="43" ry="12" fill="{c}"/>
<path d="M-31 -54C-28 -62 28 -63 32 -53C33 -46 34 -34 29 -33C24 -33 27 -42 21 -43C15 -43 18 -28 12 -27C5 -27 9 -43 1 -43C-6 -43 -4 -36 -10 -36C-15 -36 -12 -44 -19 -45C-26 -46 -32 -48 -31 -54Z" fill="#A9562B"/>
<path d="M-22 -55C-14 -59 -6 -59 0 -59" stroke="#DB9660" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-9 -60L6 -64L15 -58L0 -53Z" fill="#FFF0B8"/><path d="M-9 -60L0 -53V-47L-9 -54Z" fill="#FFD25E"/><path d="M0 -53L15 -58V-52L0 -47Z" fill="#EDB945"/>
<circle cx="-22" cy="-62" r="5" fill="#5569B8"/><circle cx="-14" cy="-66" r="5" fill="#46589F"/><circle cx="-24" cy="-64" r="1.5" fill="#AFC0F5"/>
""", c="#E8AE62", c2="white")
