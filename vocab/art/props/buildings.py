"""Binolar va inshootlar: uylar, shahar binolari, obidalar, maydoncha va sahna."""
from ..core import prop

GLASS = "#A9D8F2"
LIT = "#FFE39A"


# --- yordamchilar: takrorlanadigan detallarni bitta path'ga yig'adi -----------------------------------------------

def _r(x, y, w, h):
    return f"M{x} {y}h{w}v{h}h-{w}Z"


def _grid(x, y, w, h, nx, ny, dx, dy):
    return "".join(_r(x + i * dx, y + j * dy, w, h) for j in range(ny) for i in range(nx))


def _path(d, fill, extra=""):
    return f'<path d="{d}" fill="{fill}"{extra}/>'


def _line(d, stroke, w=4, extra=""):
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"{extra}/>'


def _wins(pts, w, h, frame="#FFFFFF", glass=GLASS, f=5, bars=True):
    """Bir xil derazalar: rom, oyna, yaltiroq burchak, xoch panjara."""
    out = _path("".join(_r(x - f, y - f, w + 2 * f, h + 2 * f) for x, y in pts), frame)
    out += _path("".join(_r(x, y, w, h) for x, y in pts), glass)
    a, b = round(w * .7), round(h * .6)
    out += _path("".join(f"M{x} {y}h{a}L{x} {y + b}Z" for x, y in pts), "#FFFFFF", ' opacity=".4"')
    if bars:
        out += _path("".join(_r(x + w // 2 - 2, y, 4, h) + _r(x, y + h // 2 - 2, w, 4) for x, y in pts), frame)
    return out


def _arch(x, y, w, h):
    """(x, y) — chap yuqori burchak; tepasi yarim doira."""
    r = w // 2
    return f"M{x} {y + h}V{y + r}a{r} {r} 0 0 1 {w} 0V{y + h}Z"


def _arches(pts, w, h, frame="#FFFFFF", glass=GLASS, f=5):
    out = _path("".join(_arch(x - f, y - f, w + 2 * f, h + f) for x, y in pts), frame)
    out += _path("".join(_arch(x, y, w, h) for x, y in pts), glass)
    return out + _path("".join(_r(x + w // 2 - 2, y, 4, h) + _r(x, y + h // 2, w, 4) for x, y in pts), frame)


def _cols(xs, top, bot, w, light="{c+}", dark="{c-}", cap="{c++}"):
    """Ustunlar qatori: tanasi, soyasi, bosh va tag qismi."""
    a, b = round(w * .62), round(w * .38)
    out = _path("".join(_r(x - w // 2, top, w, bot - top) for x in xs), light)
    out += _path("".join(_r(x - w // 2 + a, top, b, bot - top) for x in xs), dark)
    return out + _path("".join(_r(x - w // 2 - 4, y, w + 8, 9) for x in xs for y in (top, bot - 9)), cap)


def _bush(x, s=1.0, c="#46AB79", d="#37906B"):
    p = lambda v: round(x + v * s)
    q = lambda v: round(v * s)
    return (f'<path d="M{p(-28)} 0C{p(-46)} -4 {p(-42)} {q(-27)} {p(-26)} {q(-26)}C{p(-24)} {q(-46)} {p(6)} {q(-48)} {p(12)} {q(-32)}'
            f'C{p(28)} {q(-38)} {p(46)} {q(-18)} {p(34)} {q(-6)}Q{p(32)} 0 {p(26)} 0Z" fill="{c}"/>'
            f'<path d="M{p(12)} {q(-32)}C{p(28)} {q(-38)} {p(46)} {q(-18)} {p(34)} {q(-6)}Q{p(32)} 0 {p(26)} 0H{p(-6)}C{p(12)} {q(-6)} {p(18)} {q(-18)} {p(12)} {q(-32)}Z" fill="{d}"/>')


def _flame(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-14 0C-34 -14 -24 -36 -12 -52C-8 -40 -4 -40 2 -72C22 -50 32 -18 14 0Z" fill="#FF8A3D"/>'
            '<path d="M-8 0C-20 -10 -12 -24 -6 -32C-2 -26 0 -28 4 -44C16 -28 18 -10 8 0Z" fill="#FFD25E"/></g>')


# --- uylar -----------------------------------------------------------------------------------------------------

prop("house", 360, 290, """
<path d="M72 -220V-278H104V-200Z" fill="{c2--}"/><rect x="66" y="-290" width="44" height="14" rx="4" fill="{c2-}"/>
<path d="M-120 -160H154V0H-120Z" fill="{c}"/><path d="M8 -150H154V-128H8Z" fill="{c-}"/><path d="M132 -150H154V0H132Z" fill="{c-}"/>
<path d="M-40 -238H132Q140 -238 144 -230L178 -156Q182 -144 170 -144H-40Z" fill="{c2}"/>
<path d="M-40 -158H177Q182 -144 170 -144H-40Z" fill="{c2-}"/>
<path d="M44 -216H88M100 -190H140M50 -178H84" stroke="{c2+}" stroke-width="5" stroke-linecap="round"/>
<path d="M-134 0V-172L-62 -248L10 -172V0Z" fill="{c+}"/><path d="M10 -172V0H-10V-190Z" fill="{c-}" opacity=".6"/>
<path d="M-152 -154L-62 -250L28 -154" stroke="{c2}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-62 -250L28 -154" stroke="{c2-}" stroke-width="20" stroke-linecap="round"/>
<circle cx="-62" cy="-190" r="15" fill="#FFFFFF"/><circle cx="-62" cy="-190" r="10" fill="#A9D8F2"/>
""" + _wins([(-98, -128)], 72, 62) + _wins([(94, -108)], 38, 44) + """
<path d="M-108 -56H-16L-22 -40H-102Z" fill="#7A4D33"/><path d="M-102 -58Q-94 -76 -84 -60Q-74 -78 -62 -60Q-52 -76 -42 -60Q-32 -74 -22 -58Z" fill="#46AB79"/>
<path d="M-88 -64h1M-62 -66h1M-38 -64h1" stroke="#F59CBB" stroke-width="10" stroke-linecap="round"/>
<path d="M24 0V-96Q24 -104 32 -104H66Q74 -104 74 -96V0Z" fill="#FFFFFF"/><path d="M30 0V-98H68V0Z" fill="{c3}"/><path d="M38 -88H60V-60H38Z" fill="{c3+}"/><circle cx="61" cy="-46" r="3" fill="#FFD25E"/>
<path d="M14 -10H84V0H14Z" fill="#CFC9DD"/>
""" + _bush(-146, .8) + _bush(136, .9), shadow=1, c="cream", c2="coral", c3="teal", desc="oddiy oilaviy uy; c — devor, c2 — tom, c3 — eshik")

prop("small-house", 240, 230, """
<path d="M46 -160V-216H74V-140Z" fill="{c2--}"/><rect x="41" y="-226" width="38" height="13" rx="4" fill="{c2-}"/>
<path d="M-88 0V-130L0 -206L88 -130V0Z" fill="{c}"/><path d="M88 0V-130L60 -154V0Z" fill="{c-}"/>
<path d="M-106 -112L0 -210L106 -112" stroke="{c2}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M0 -210L106 -112" stroke="{c2-}" stroke-width="22" stroke-linecap="round"/>
<path d="M-92 -130L-8 -208" stroke="{c2+}" stroke-width="5" stroke-linecap="round"/>
<circle cx="0" cy="-150" r="17" fill="#FFFFFF"/><circle cx="0" cy="-150" r="12" fill="#A9D8F2"/><path d="M0 -162V-138M-12 -150H12" stroke="#FFFFFF" stroke-width="3"/>
""" + _wins([(24, -92)], 40, 40) + """
<path d="M-60 0V-92Q-60 -100 -52 -100H-18Q-10 -100 -10 -92V0Z" fill="#FFFFFF"/><path d="M-54 0V-94H-16V0Z" fill="{c3}"/><path d="M-46 -84H-24V-52H-46Z" fill="{c3-}"/><circle cx="-22" cy="-42" r="3" fill="#FFD25E"/>
<path d="M-68 -8H-2V0H-68Z" fill="#CFC9DD"/>
""" + _bush(72, .8), shadow=1, c="mint", c2="orange", c3="brown", desc="kichkina bir xonali uy")

prop("house-old", 326, 262, """
<path d="M62 -196L58 -250L92 -256L98 -180Z" fill="#8A6A66"/><path d="M52 -248L94 -258L96 -246L54 -238Z" fill="#6F5358"/>
<path d="M-126 0L-134 -146L128 -152L122 0Z" fill="{c}"/><path d="M92 -150L128 -152L122 0H94Z" fill="{c-}"/>
<path d="M-128 -36H92M-130 -70H94M-131 -104H94" stroke="{c-}" stroke-width="4"/>
<path d="M-162 -132L-100 -232Q-40 -218 20 -226T112 -222L156 -140Q80 -134 0 -140T-162 -132Z" fill="{c2}"/>
<path d="M-162 -132L-155 -144Q-60 -156 0 -152T150 -152L156 -140Q80 -134 0 -140T-162 -132Z" fill="{c2-}"/>
<path d="M-64 -206L-30 -212L-14 -188L-34 -174L-58 -182ZM62 -186L88 -196L104 -172L78 -164Z" fill="#3E3550"/>
<path d="M-60 -196L-16 -190M66 -184L98 -178" stroke="{c2-}" stroke-width="5"/>
<path d="M-108 -118H-50V-62H-108ZM42 -112H92V-62H42Z" fill="#3E3550"/>
<path d="M-116 -74L-42 -110M-114 -108L-44 -72M34 -92L100 -84" stroke="#C49A74" stroke-width="13"/>
<path d="M-26 0L-30 -98L20 -100L22 0Z" fill="#3E3550"/><path d="M-14 0L-20 -96L22 -98L24 0Z" fill="#9A7258"/><path d="M2 0L-2 -96M-16 -34L23 -42" stroke="#7A5644" stroke-width="4"/>
<path d="M104 -146L98 -122L108 -106L100 -84M-126 -60L-116 -44L-122 -24" stroke="{c--}" stroke-width="4" fill="none"/>
<path d="M-156 0L-150 -26L-142 -6L-134 -36L-124 -4L-114 -22L-106 0ZM40 0L48 -24L56 -4L66 -32L76 -4L84 -20L92 0ZM112 0L122 -30L132 -4L142 -22L150 0Z" fill="#8C9A4B"/>
""", shadow=1, c="#C9B8AE", c2="#8B7280", desc="eski, tashlandiq, buzilgan uy")

prop("house-on-fire", 360, 390, """
<path d="M-70 -260C-120 -270 -118 -326 -70 -324C-66 -372 6 -386 26 -348C70 -366 104 -318 70 -292C76 -262 30 -244 6 -262C-16 -244 -50 -244 -70 -260Z" fill="#7C7890" opacity=".75"/>
<path d="M-46 -280C-70 -290 -60 -316 -36 -310C-26 -334 14 -334 20 -310" stroke="#A9A6BA" stroke-width="10" stroke-linecap="round" fill="none" opacity=".7"/>
""" + _flame(-86, -190, 1.3) + _flame(8, -210, 1.8) + _flame(94, -186, 1.3) + """
<path d="M-134 0V-150H134V0Z" fill="{c}"/><path d="M104 -150H134V0H104Z" fill="{c-}"/>
<path d="M-168 -138L-118 -218L-84 -200L-52 -224L-14 -196L30 -226L66 -198L116 -218L168 -138Z" fill="{c2}"/><path d="M-168 -138L-160 -152H159L168 -138Z" fill="{c2-}"/>
<path d="M-60 -224L-14 -190L26 -226L-10 -160Z" fill="#4A3346"/>
<path d="M-106 -112H-46V-54H-106ZM46 -112H106V-54H46Z" fill="#FFFFFF"/><path d="M-100 -106H-52V-60H-100ZM52 -106H100V-60H52Z" fill="#6B2F3C"/>
<path d="M-26 0V-98H26V0Z" fill="#FFFFFF"/><path d="M-20 0V-92H20V0Z" fill="#6B2F3C"/>
<path d="M-112 -118Q-76 -140 -40 -118ZM40 -118Q76 -142 112 -118Z" fill="#4A3346" opacity=".55"/>
""" + _flame(-76, -58, 1.1) + _flame(76, -58, 1.2) + _flame(0, 0, 1.1) + _flame(-146, 0, .7) + _flame(146, 0, .9),
     shadow=1, c="cream", c2="#B2584F", desc="yonayotgan uy: alanga va tutun")

prop("cottage", 360, 290, """
<path d="M84 -196V-262H118V-170Z" fill="#B7A79C"/><path d="M78 -272H124V-256H78Z" fill="#9C8A86"/><path d="M96 -228H118M84 -206H104" stroke="#9C8A86" stroke-width="5"/>
<path d="M-136 0V-120H140V0Z" fill="{c}"/><path d="M110 -120H140V0H110Z" fill="{c-}"/>
<path d="M-120 -26h18M-92 -12h22M64 -14h22M84 -30h16M-122 -88h14M82 -100h18M-30 -98h-14" stroke="{c-}" stroke-width="10" stroke-linecap="round"/>
<path d="M-168 -98C-150 -140 -122 -190 -104 -216C-98 -230 -84 -234 -70 -234H84C100 -234 110 -228 118 -214C136 -184 156 -140 170 -98C174 -86 160 -82 150 -88C120 -98 100 -92 80 -88C60 -84 56 -122 24 -126C-8 -122 -12 -84 -34 -88C-70 -98 -110 -88 -148 -86C-160 -84 -172 -88 -168 -98Z" fill="{c2}"/>
<path d="M170 -98C174 -86 160 -82 150 -88C120 -98 100 -92 80 -88C110 -110 116 -170 100 -230Q112 -226 118 -214C136 -184 156 -140 170 -98Z" fill="{c2-}"/>
<path d="M-70 -234H84Q96 -234 104 -228L96 -212L78 -220L60 -210L42 -220L24 -210L6 -220L-12 -210L-30 -220L-48 -210L-66 -220L-84 -210L-94 -226Q-84 -234 -70 -234Z" fill="{c2--}"/>
<path d="M-122 -150L-136 -118M-90 -176L-104 -138M-52 -184L-60 -150M-60 -124L-64 -108M88 -184L98 -148M126 -148L136 -120" stroke="{c2+}" stroke-width="5" stroke-linecap="round"/>
<path d="M0 0V-76C0 -106 50 -106 50 -76V0Z" fill="#FFFFFF"/><path d="M6 0V-74C6 -98 44 -98 44 -74V0Z" fill="{c3}"/><path d="M19 -4V-88M31 -4V-88" stroke="{c3-}" stroke-width="3"/><circle cx="38" cy="-40" r="3" fill="#FFD25E"/>
""" + _wins([(-90, -74)], 48, 40) + _wins([(80, -72)], 34, 36) + """
<path d="M-98 -30H-34V-18H-98Z" fill="#7A4D33"/><path d="M-96 -30Q-88 -46 -78 -32Q-68 -48 -58 -32Q-46 -46 -36 -30Z" fill="#46AB79"/>
<path d="M-84 -36h1M-66 -39h1M-48 -36h1" stroke="#E8596A" stroke-width="10" stroke-linecap="round"/>
""" + _bush(-138, .9) + _bush(136, 1.0) + """
<path d="M-150 -26h1M-130 -20h1M122 -24h1M146 -20h1" stroke="#F59CBB" stroke-width="9" stroke-linecap="round"/>
""", shadow=1, c="ivory", c2="#D2A25F", c3="blue", desc="qishloqdagi somon tomli shinam uycha")

prop("hut", 240, 230, """
<path d="M-78 0V-104H78V0Z" fill="{c}"/><path d="M36 -104H78V0H50Q34 -40 36 -104Z" fill="{c-}"/>
<path d="M-62 -10V-90M-44 -4V-90M46 -6V-90M64 -8V-90" stroke="{c-}" stroke-width="4" stroke-linecap="round"/>
<path d="M-24 0V-66C-24 -94 24 -94 24 -66V0Z" fill="#4B3442"/><path d="M-24 0V-66C-24 -94 24 -94 24 -66V0" stroke="#7A4D33" stroke-width="6" fill="none"/>
<path d="M0 -226C24 -180 78 -130 114 -92L102 -80L88 -92L74 -76L58 -90L42 -74L18 -88L-6 -74L-24 -88L-42 -74L-58 -90L-74 -76L-88 -92L-100 -80L-114 -92C-78 -130 -24 -180 0 -226Z" fill="{c2}"/>
<path d="M0 -226C24 -180 78 -130 114 -92L102 -80L88 -92L74 -76L58 -90L43 -75C44 -140 20 -190 0 -226Z" fill="{c2-}"/>
<path d="M-12 -186L-30 -150M-44 -142L-68 -112M-16 -140L-24 -106M12 -170L16 -134M46 -140L60 -112" stroke="{c2+}" stroke-width="5" stroke-linecap="round"/>
<path d="M-20 -190Q0 -178 20 -190L0 -230Z" fill="{c2--}"/>
""", shadow=1, c="#D9A877", c2="#E0B458", desc="somon tomli kulba")

prop("igloo", 300, 170, """
<path d="M-148 0C-148 -90 -92 -166 -14 -166C64 -166 116 -90 116 0Z" fill="{c}"/>
<path d="M116 0C116 -90 64 -166 -14 -166C40 -140 66 -70 62 0Z" fill="{c-}"/>
<path d="M-140 -44H40M-122 -86H30M-88 -126H50M-96 -4V-42M-44 -4V-42M-112 -48V-80M-70 -48V-84M-18 -48V-84M-60 -90V-122M-10 -90V-124M32 -92V-122M-34 -130V-160M8 -130V-160" stroke="{c--}" stroke-width="4" stroke-linecap="round" opacity=".55"/>
<path d="M22 0V-46C22 -108 146 -108 146 -46V0Z" fill="{c+}"/><path d="M22 0V-46C22 -108 146 -108 146 -46V0H124V-44C124 -80 44 -80 44 -44V0Z" fill="{c-}" opacity=".7"/>
<path d="M44 0V-44C44 -80 124 -80 124 -44V0Z" fill="#4A6390"/><path d="M64 0V-34C64 -58 106 -58 108 -36V0Z" fill="#33417E"/>
<path d="M-118 -70C-106 -106 -84 -130 -62 -142" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round" fill="none"/>
<path d="M-150 0Q-140 -18 -118 -14Q-100 -24 -84 -10Q-70 -10 -66 0Z" fill="#FFFFFF"/>
""", shadow=1, c="#DDEFFA", desc="muz uy (eskimoslar uyi)")

prop("garage", 330, 250, """
<path d="M-144 0V-170H144V0Z" fill="{c}"/><path d="M114 -170H144V0H114Z" fill="{c-}"/>
<path d="M-164 -162L-8 -244Q0 -248 8 -244L164 -162Q168 -150 156 -150H-156Q-168 -150 -164 -162Z" fill="{c2}"/>
<path d="M0 -246Q4 -246 8 -244L164 -162Q168 -150 156 -150H90Z" fill="{c2-}"/>
<path d="M-118 -160L0 -222L118 -160Z" fill="{c+}"/><path d="M-18 -172H18V-192H-18Z" fill="#A9D8F2"/><path d="M0 -172V-192" stroke="#FFFFFF" stroke-width="4"/>
<path d="M-108 0V-124Q-108 -132 -100 -132H100Q108 -132 108 -124V0Z" fill="#FFFFFF"/>
<path d="M-98 0V-122H98V0Z" fill="{c3}"/><path d="M-98 -122H98V-112H-98Z" fill="{c3--}"/>
<path d="M-98 -84H98M-98 -56H98M-98 -28H98" stroke="{c3-}" stroke-width="5"/>
""" + _path(_grid(-88, -108, 38, 18, 4, 1, 46, 0), GLASS) + """
<path d="M-14 -16H14" stroke="#4A4763" stroke-width="6" stroke-linecap="round"/>
<path d="M-128 -110V-94" stroke="#FFB347" stroke-width="10" stroke-linecap="round"/><path d="M128 -110V-94" stroke="#FFB347" stroke-width="10" stroke-linecap="round"/>
""", shadow=1, c="beige", c2="navy", c3="silver", desc="mashina garaji, yopiq darvoza")

prop("shed", 248, 214, """
<path d="M-98 0V-150H98V0Z" fill="{c}"/><path d="M70 -150H98V0H70Z" fill="{c-}"/>
<path d="M-98 0V-150L0 -196L98 -150V0" fill="{c}"/><path d="M98 0V-150L68 -164V0Z" fill="{c-}"/>
<path d="M-74 -6V-150M-50 -6V-164M50 -6V-164M74 -6V-150" stroke="{c-}" stroke-width="4"/>
<path d="M-112 -140L0 -200L112 -140" stroke="{c2}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M0 -200L112 -140" stroke="{c2-}" stroke-width="20" stroke-linecap="round"/>
<path d="M-44 0V-118H34V0Z" fill="{c--}"/><path d="M-40 0V-114H-6V0ZM-2 0V-114H30V0Z" fill="{c+}"/>
<path d="M-38 -90L-8 -22M0 -90L28 -22M-40 -92H30M-40 -20H30" stroke="{c-}" stroke-width="7"/><path d="M-12 -54V-42M5 -54V-42" stroke="#4A4763" stroke-width="6" stroke-linecap="round"/>
<path d="M-14 -138H10V-162H-14Z" fill="#FFFFFF"/><path d="M-10 -142H6V-158H-10Z" fill="#A9D8F2"/>
<path d="M88 -4L62 -128" stroke="#7A4D33" stroke-width="6" stroke-linecap="round"/><path d="M76 -30L98 -34L106 -4Q94 4 84 0Z" fill="#8D8AA3"/><path d="M76 -30L86 -32L94 2Q88 2 84 0Z" fill="#B9B7CB"/>
""" + _bush(-92, .7), shadow=1, c="#C98F62", c2="teal", desc="bog'dagi yog'och omborcha")

prop("greenhouse", 360, 250, """
<path d="M-160 0V-140L0 -240L160 -140V0Z" fill="{c}"/><path d="M160 0V-140L104 -175V0Z" fill="{c-}" opacity=".6"/>
<path d="M-146 -28C-164 -60 -130 -84 -118 -60C-116 -104 -84 -100 -86 -62C-70 -80 -48 -56 -62 -28Z" fill="#46AB79"/>
<path d="M62 -28C50 -64 70 -84 86 -66C90 -110 120 -100 116 -64C136 -76 150 -50 140 -28Z" fill="#46AB79"/><path d="M104 -28C112 -50 118 -56 116 -64C136 -76 150 -50 140 -28Z" fill="#37906B"/>
<path d="M-102 -30V-84M88 -30V-84" stroke="#2F7D5B" stroke-width="5" stroke-linecap="round"/>
<path d="M-128 -52h1M-108 -72h1M-84 -50h1M76 -48h1M98 -76h1M122 -50h1" stroke="#E8596A" stroke-width="13" stroke-linecap="round"/>
<path d="M-156 -30H-48V-4H-156ZM52 -30H156V-4H52Z" fill="#C98F62"/><path d="M-156 -30H-48V-22H-156ZM52 -30H156V-22H52Z" fill="#DDAA7D"/>
<path d="M-136 -96L-88 -170M-116 -92L-94 -126M40 -186L20 -210M60 -130L88 -160" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" opacity=".75"/>
<path d="M-160 -3V-140L0 -240L160 -140V-3Z" stroke="{c2}" stroke-width="10" stroke-linejoin="round" fill="none"/>
<path d="M-160 -140H160M-104 -174V-2M104 -174V-2M-44 -210V-2M44 -210V-2" stroke="{c2}" stroke-width="7"/>
<path d="M-40 -2V-120H40V-2" stroke="{c2-}" stroke-width="7" fill="none"/><path d="M0 -4V-120" stroke="{c2-}" stroke-width="5"/><path d="M-9 -64V-50M9 -64V-50" stroke="#4A4763" stroke-width="5" stroke-linecap="round"/>
""", shadow=1, c="#CBEBEE", c2="white", desc="issiqxona, ichida pomidor")

prop("construction-house", 420, 320, """
<path d="M-140 0V-150H-96V-176H-40V-120H16V-198H80V-150H128V0Z" fill="{c}"/><path d="M96 -150H128V0H96Z" fill="{c-}"/>
<path d="M-140 -26H128M-140 -52H128M-140 -78H128M-140 -104H128M-140 -130H-40M16 -130H128M-96 -152H-40M16 -152H80M16 -176H80" stroke="{c-}" stroke-width="3"/>
<path d="M-120 0V-26M-70 0V-26M30 0V-26M96 -26V-52M-104 -26V-52M-128 -52V-78M100 -52V-78M-110 -78V-104M18 -78V-104M-84 -104V-130M50 -104V-130M-70 -130V-152M34 -130V-152M62 -152V-176" stroke="{c-}" stroke-width="3"/>
<path d="M-112 -40V-96H-60V-40ZM42 -40V-96H92V-40Z" fill="#5A4A66"/><path d="M-28 0V-100H16V0Z" fill="#5A4A66"/><path d="M-36 -110H24V-98H-36ZM-118 -106H-54V-94H-118ZM36 -106H98V-94H36Z" fill="#CFC9DD"/>
<path d="M-140 -196L0 -300L140 -196M-104 -222H104M0 -300V-120M-70 -248V-176M70 -248V-198" stroke="#DDAA7D" stroke-width="12" stroke-linejoin="round" stroke-linecap="round" fill="none"/><path d="M0 -300L140 -196" stroke="#C98F62" stroke-width="12" stroke-linecap="round"/>
<path d="M140 -3V-226M198 -3V-226M140 -106L198 -4M198 -106L140 -4M140 -212L198 -124M198 -212L140 -124" stroke="#8D8AA3" stroke-width="6" stroke-linecap="round"/><path d="M130 -122H208V-110H130ZM130 -226H208V-214H130Z" fill="{c2}"/>
<path d="M150 -226H178V-240H150ZM164 -240H192V-254H164Z" fill="{c}"/>
<path d="M-206 0V-14H-150V0ZM-198 -14V-28H-156V-14ZM-190 -28V-42H-166V-28Z" fill="{c}"/><path d="M-206 -14H-150M-198 -28H-156M-178 0V-14M-178 -14V-28" stroke="{c-}" stroke-width="3"/>
""", shadow=1, c="#E58C6C", c2="amber", desc="qurilayotgan g'isht uy va havoza")

prop("tree-house", 320, 380, """
<path d="M-34 0C-22 -60 -26 -120 -40 -190H40C26 -120 24 -60 44 0C24 -8 10 -4 2 0C-10 -6 -22 -6 -34 0Z" fill="#8A5A3F"/><path d="M10 -2C22 -60 14 -130 16 -190H40C26 -120 24 -60 44 0C30 -6 18 -6 10 -2Z" fill="#6B4231"/>
<circle cx="-96" cy="-250" r="60" fill="{c2-}"/><circle cx="100" cy="-246" r="58" fill="{c2-}"/><circle cx="0" cy="-306" r="74" fill="{c2}"/><circle cx="-62" cy="-290" r="50" fill="{c2}"/><circle cx="66" cy="-288" r="48" fill="{c2}"/>
<path d="M-94 -130L-30 -80M94 -130L30 -80" stroke="#6B4231" stroke-width="11" stroke-linecap="round"/>
<path d="M-74 -148V-238H74V-148Z" fill="{c}"/><path d="M48 -148V-238H74V-148Z" fill="{c-}"/><path d="M-74 -170H74M-74 -192H74M-74 -214H74" stroke="{c-}" stroke-width="4"/>
<path d="M-98 -226L-8 -294Q0 -300 8 -294L98 -226Q92 -214 82 -220L0 -278L-82 -220Q-92 -214 -98 -226Z" fill="{c3}"/><path d="M-74 -224L0 -280L74 -224V-216H-74Z" fill="{c+}"/><path d="M0 -300Q4 -298 8 -294L98 -226Q92 -214 82 -220L0 -278Z" fill="{c3-}"/>
<path d="M-54 -148V-206H-14V-148Z" fill="#5A3B3A"/>""" + _wins([(12, -200)], 34, 30) + """
<path d="M-112 -150H112V-134H-112Z" fill="#C98F62"/><path d="M-112 -140H112V-134H-112Z" fill="#9A6244"/>
<path d="M-106 -150V-186M-84 -150V-186M106 -150V-186M90 -150V-186M-112 -184H-78M84 -184H112" stroke="#9A6244" stroke-width="6" stroke-linecap="round"/>
<path d="M-62 -2V-136M-94 -2V-136M-94 -20H-62M-94 -44H-62M-94 -68H-62M-94 -92H-62M-94 -116H-62" stroke="#DDAA7D" stroke-width="7" stroke-linecap="round"/>
<path d="M-60 -330C-44 -350 -24 -360 -8 -360" stroke="{c2+}" stroke-width="10" stroke-linecap="round" fill="none"/><circle cx="-126" cy="-206" r="26" fill="{c2}"/><circle cx="132" cy="-202" r="24" fill="{c2}"/>
""", shadow=1, c="tan", c2="green", c3="coral", desc="daraxt ustidagi uycha, narvon bilan")

prop("dog-house", 170, 160, """
<path d="M-62 0V-90L0 -140L62 -90V0Z" fill="{c}"/><path d="M62 0V-90L40 -108V0Z" fill="{c-}"/><path d="M-62 -28H62M-62 -56H62M-62 -84H62" stroke="{c-}" stroke-width="3"/>
<path d="M-32 0V-48C-32 -92 32 -92 32 -48V0Z" fill="{c++}"/><path d="M-25 0V-47C-25 -82 25 -82 25 -47V0Z" fill="#4B3442"/>
<path d="M-74 -78L0 -142L74 -78" stroke="{c2}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M0 -142L74 -78" stroke="{c2-}" stroke-width="20" stroke-linecap="round"/><path d="M-66 -92L-8 -142" stroke="{c2+}" stroke-width="5" stroke-linecap="round"/>
<path d="M-7 -104H7" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round"/><path d="M-8 -108h1M-8 -100h1M8 -108h1M8 -100h1" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round"/>
<path d="M40 0L46 -18H76L82 0Z" fill="{c3}"/><ellipse cx="61" cy="-18" rx="15" ry="4" fill="#9A6244"/>
""", shadow=1, c="#DDAA7D", c2="red", c3="blue", desc="it uychasi, suyak belgisi va kosacha")

prop("bird-house", 110, 240, """
<path d="M-6 0L-5 -120H7L8 0Z" fill="#9A6244"/><path d="M2 0V-120H7L8 0Z" fill="#7A4D33"/>
<path d="M-38 -118V-190L0 -222L38 -190V-118Z" fill="{c}"/><path d="M38 -118V-190L20 -205V-118Z" fill="{c-}"/>
<path d="M-48 -182L0 -226L48 -182" stroke="{c2}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M0 -226L48 -182" stroke="{c2-}" stroke-width="13" stroke-linecap="round"/>
<path d="M-44 -122H44V-112H-44Z" fill="{c2-}"/>
<circle cx="0" cy="-172" r="15" fill="{c+}"/><circle cx="0" cy="-172" r="11" fill="#4B3442"/>
<path d="M-2 -145H18" stroke="#7A4D33" stroke-width="5" stroke-linecap="round"/>
<path d="M-30 -160V-134" stroke="{c+}" stroke-width="5" stroke-linecap="round"/>
""", shadow=1, c="sky", c2="coral", desc="ustundagi qush uychasi (skvorechnik)")

prop("barn", 380, 310, """
<path d="M118 0V-216C118 -250 180 -250 180 -216V0Z" fill="#CFD2E0"/><path d="M156 0V-240Q180 -238 180 -216V0Z" fill="#A9A9BD"/><path d="M118 -60H180M118 -120H180M118 -180H180" stroke="#A9A9BD" stroke-width="5"/>
<path d="M-168 0V-150L-126 -238L-22 -290L82 -238L124 -150V0Z" fill="{c}"/><path d="M124 0V-150L82 -238V0Z" fill="{c-}"/>
<path d="M-136 -8V-206M-106 -8V-240M64 -8V-240M-76 -160V-256M34 -160V-256M-46 -160V-268M4 -160V-268" stroke="{c-}" stroke-width="4"/>
<path d="M-178 -140L-130 -242L-22 -296L86 -242L134 -140" stroke="{c2}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M-22 -296L86 -242L134 -140" stroke="{c2-}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-46 -176V-226H2V-176Z" fill="#FFFFFF"/><path d="M-39 -182V-219H-5V-182Z" fill="#5A2D3E"/><path d="M-40 -182Q-32 -204 -22 -200Q-10 -206 -4 -182Z" fill="#F2C94C"/>
<path d="M-92 0V-136H48V0Z" fill="#FFFFFF"/><path d="M-84 0V-128H-26V0ZM-18 0V-128H40V0Z" fill="{c-}"/>
<path d="M-80 -4L-30 -124M-80 -124L-30 -4M-14 -4L36 -124M-14 -124L36 -4" stroke="#FFFFFF" stroke-width="8"/>
<path d="M66 0V-34Q66 -40 72 -40H118Q124 -40 124 -34V0Z" fill="#F2C94C"/><path d="M66 -26H124M66 -12H124" stroke="#D9A62E" stroke-width="4"/><path d="M106 0V-40H118Q124 -40 124 -34V0Z" fill="#D9A62E" opacity=".6"/>
""", shadow=1, c="#D9545F", c2="charcoal", desc="qizil fermer ombori, don minorasi bilan")

prop("windmill", 304, 394, """
<path d="M-54 0L-34 -236H46L66 0Z" fill="{c}"/><path d="M66 0L46 -236H20L30 0Z" fill="{c-}"/><path d="M-50 -46L22 -46M-46 -100H22M-42 -154H20" stroke="{c-}" stroke-width="4" opacity=".6"/>
<path d="M-44 -228C-44 -276 -20 -296 6 -296C32 -296 56 -276 56 -228Z" fill="{c2}"/><path d="M56 -228C56 -276 32 -296 6 -296C28 -280 34 -256 32 -228Z" fill="{c2-}"/><path d="M-50 -236H62V-222H-50Z" fill="{c2--}"/>
<path d="M-18 0V-54C-18 -78 24 -78 24 -54V0Z" fill="#7A4D33"/><circle cx="16" cy="-30" r="3" fill="#FFD25E"/>
""" + _arches([(-8, -140), (-6, -198)], 20, 30) + """
<g transform="rotate(20 6 -248)"><path d="M6 -248V-396M6 -248V-100M6 -248H-142M6 -248H154" stroke="#7A4D33" stroke-width="8" stroke-linecap="round"/>
<path d="M10 -392H38V-286H10ZM2 -104H-26V-210H2ZM-138 -252V-280H-32V-252ZM150 -244V-216H44V-244Z" fill="{c3}"/>
<path d="M24 -392V-286M10 -366H38M10 -340H38M10 -312H38M-12 -104V-210M2 -130H-26M2 -156H-26M2 -184H-26M-138 -266H-32M-112 -252V-280M-86 -252V-280M-58 -252V-280M150 -230H44M124 -244V-216M98 -244V-216M70 -244V-216" stroke="#C98F62" stroke-width="4"/></g>
<circle cx="6" cy="-248" r="12" fill="#5B3A2E"/><circle cx="4" cy="-250" r="5" fill="#C98F62"/>
""" + _bush(-64, .7), shadow=1, c="ivory", c2="coral", c3="cream", desc="shamol tegirmoni")

prop("village-houses", 544, 216, """
<circle cx="-96" cy="-150" r="42" fill="#46AB79"/><circle cx="112" cy="-146" r="46" fill="#46AB79"/><path d="M-96 -20V-140M112 -20V-140" stroke="#7A4D33" stroke-width="9"/><circle cx="-108" cy="-164" r="14" fill="#7CC59F"/><circle cx="98" cy="-162" r="14" fill="#7CC59F"/>
<path d="M-250 0V-104L-184 -160L-118 -104V0Z" fill="{c}"/><path d="M-118 0V-104L-140 -122V0Z" fill="{c-}"/>
<path d="M-264 -92L-184 -162L-104 -92" stroke="{c2}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M-184 -162L-104 -92" stroke="{c2-}" stroke-width="16" stroke-linecap="round"/>
<path d="M42 -170V-212H66V-160Z" fill="#8E5A5A"/><path d="M-74 0V-124H78V0Z" fill="{c+}"/><path d="M54 -124H78V0H54Z" fill="{c-}"/>
<path d="M-94 -114L-62 -190H66L98 -114Z" fill="{c3}"/><path d="M-94 -114L-88 -128H92L98 -114Z" fill="{c3-}"/>
<path d="M144 0V-98L202 -148L260 -98V0Z" fill="#CDE7D6"/><path d="M260 0V-98L240 -115V0Z" fill="#A9CDBB"/>
<path d="M132 -86L202 -150L262 -94" stroke="{c2}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M202 -150L262 -94" stroke="{c2-}" stroke-width="16" stroke-linecap="round"/>
""" + _wins([(-234, -80), (-52, -92), (22, -92), (212, -72)], 30, 32, f=4) + """
<path d="M-188 0V-76H-152V0ZM-16 0V-82H18V0ZM162 0V-70H194V0Z" fill="#8A5A3F"/><path d="M-160 -34h1M10 -38h1M186 -32h1" stroke="#FFD25E" stroke-width="6" stroke-linecap="round"/>
""" + _bush(-104, .7) + _bush(110, .8), shadow=1, c="#F6DDB4", c2="coral", c3="#8C78C9", desc="qishloq uylari qatori")


# --- shahar binolari -------------------------------------------------------------------------------------------

def _awning(x, y, w, h, n, a, b="#FFFFFF"):
    """Yo'l-yo'l soyabon: n ta bo'lak, pastki cheti to'lqinsimon."""
    s = w // n
    d = [f"M{x + i * s} {y}h{s}v{h}a{s // 2} {s // 2} 0 0 1 -{s} 0Z" for i in range(n)]
    return (_path("".join(d[::2]), a) + _path("".join(d[1::2]), b)
            + _path(_r(x, y + h - 6, s * n, 6), "#2B1F5C", ' opacity=".12"'))


def _pediment(hw, y, h, light="{c+}", dark="{c-}", cap="{c++}"):
    """Uchburchak peshtoq: hw — yarim eni, y — asosi."""
    return (f'<path d="M-{hw} {y}L0 {y - h}L{hw} {y}Z" fill="{cap}"/><path d="M0 {y - h}L{hw} {y}H{hw - 30}L0 {y - h + 14}Z" fill="{dark}"/>'
            f'<path d="M-{hw - 36} {y - 6}L0 {y - h + 16}L{hw - 36} {y - 6}Z" fill="{light}"/>')


def _steps(hw, n=3, h=9, d=12, a="{c++}", b="{c-}"):
    """Zinapoya: eng pastki pog'ona yarim eni hw."""
    out = _path("".join(_r(-hw + i * d, -(i + 1) * h, 2 * (hw - i * d), h) for i in range(n)), a)
    return out + _path("".join(_r(-hw + i * d, -(i + 1) * h + h - 3, 2 * (hw - i * d), 3) for i in range(n)), b)


prop("apartment", 320, 420, """
<path d="M60 -396V-416H100V-396ZM-104 -396V-420M-118 -414H-90M-114 -406H-94" stroke="#8D8AA3" stroke-width="5" fill="#CFC9DD"/>
<path d="M-140 0V-388H140V0Z" fill="{c}"/><path d="M112 -388H140V0H112Z" fill="{c-}"/><path d="M-150 -400H150V-384H-150Z" fill="{c+}"/><path d="M-150 -388H150V-382H-150Z" fill="{c-}"/>
<path d="M-32 0V-384H32V0Z" fill="{c+}"/><path d="M-140 -82H140V0H-140Z" fill="{c--}" opacity=".45"/>
""" + _wins([(-18, y) for y in (-364, -292, -220, -148)], 36, 40, bars=False) + _wins([(x, y) for x in (-120, 58) for y in (-366, -294, -222, -150)], 56, 52, frame="{c++}", f=4) + """
<path d="M-120 -294h56v52h-56ZM58 -222h56v52h-56Z" fill="#FFE39A"/><path d="M-94 -294h4v52h-4ZM84 -222h4v52h-4Z" fill="{c++}"/>
""" + _path(_grid(-130, -334, 76, 24, 2, 4, 178, 72), "{c2}") + _path(_grid(-130, -334, 76, 6, 2, 4, 178, 72), "{c2+}") + _path(_grid(-134, -312, 84, 6, 2, 4, 178, 72), "{c2-}") + """
<path d="M-122 -334C-130 -352 -108 -356 -104 -334ZM92 -262C90 -282 114 -282 110 -262ZM-84 -190C-88 -208 -64 -210 -66 -190Z" fill="#46AB79"/>
""" + _wins([(-122, -58), (64, -58)], 50, 34, f=4) + """
<path d="M-40 -84H40V-70H-40Z" fill="{c2}"/><path d="M-26 0V-66H26V0Z" fill="#FFFFFF"/><path d="M-21 0V-61H-2V0ZM2 0V-61H21V0Z" fill="#6E8FC9"/><path d="M-6 -34V-24M6 -34V-24" stroke="#FFD25E" stroke-width="4" stroke-linecap="round"/>
""" + _bush(-94, .6) + _bush(92, .6), shadow=1, c="peach", c2="teal", desc="balkonli ko'p qavatli uy")

prop("skyscraper", 230, 520, """
<path d="M0 -462V-516" stroke="#8D8AA3" stroke-width="6" stroke-linecap="round"/><circle cx="0" cy="-514" r="5" fill="#E8596A"/>
<path d="M-34 -440V-466L20 -478V-440Z" fill="{c-}"/>
<path d="M-108 0V-262H-50V0Z" fill="{c-}"/><path d="M50 0V-318L108 -300V0Z" fill="{c--}"/>
<path d="M-62 0V-428L62 -452V0Z" fill="{c}"/><path d="M30 0V-446L62 -452V0Z" fill="{c-}"/>
""" + _path(_grid(-50, -410, 16, 20, 3, 13, 26, 29), "{c++}", ' opacity=".8"') + _path(_grid(37, -410, 16, 20, 1, 13, 26, 29), "{c+}", ' opacity=".6"') + _path(_grid(-98, -244, 14, 18, 2, 7, 22, 29), "{c+}", ' opacity=".7"') + _path(_grid(70, -280, 12, 18, 2, 8, 18, 29), "{c}") + """
<path d="M-50 -352h16v20h-16ZM2 -294h16v20h-16ZM-24 -207h16v20h-16ZM37 -178h16v20h-16ZM-98 -186h14v18h-14ZM88 -222h12v18h-12Z" fill="#FFE39A"/>
<path d="M-56 -404L-20 -412L-56 -300Z" fill="#FFFFFF" opacity=".35"/>
<path d="M-68 -34H68V0H-68Z" fill="{c2}"/><path d="M-74 -42H74V-32H-74Z" fill="{c2+}"/><path d="M-22 0V-28H-2V0ZM2 0V-28H22V0Z" fill="#CDEBFA"/><path d="M-56 -24H-34V0H-56ZM34 -24H56V0H34Z" fill="#CDEBFA" opacity=".7"/>
""", shadow=1, c="blue", c2="navy", desc="osmono'par oynali bino")

prop("tower-block", 240, 474, """
<path d="M-70 -440V-462H-26V-440Z" fill="{c-}"/><path d="M34 -440V-470M20 -464H48M24 -456H44" stroke="#8D8AA3" stroke-width="5" stroke-linecap="round"/>
<path d="M-112 0V-440H74V0Z" fill="{c}"/><path d="M74 0V-440L114 -424V0Z" fill="{c--}"/><path d="M-118 -448H78V-436H-118Z" fill="{c+}"/><path d="M78 -448L118 -430V-418L78 -436Z" fill="{c-}"/>
<path d="M-32 -436H-6V0H-32Z" fill="{c2}"/>
<path d="M-112 -392H74M-112 -346H74M-112 -300H74M-112 -254H74M-112 -208H74M-112 -162H74M-112 -116H74M-112 -70H74" stroke="{c-}" stroke-width="3"/>
""" + _path(_grid(-102, -426, 26, 26, 2, 8, 34, 46) + _grid(4, -426, 26, 26, 2, 8, 34, 46), "#FFFFFF") + _path(_grid(-99, -423, 20, 20, 2, 8, 34, 46) + _grid(7, -423, 20, 20, 2, 8, 34, 46), "#8FC3E6") + """
<path d="M-99 -377h20v20h-20ZM41 -331h20v20h-20ZM7 -239h20v20h-20ZM-65 -193h20v20h-20ZM41 -147h20v20h-20ZM-99 -101h20v20h-20Z" fill="#FFE39A"/>
""" + _path(_grid(-26, -420, 14, 14, 1, 8, 0, 46), "{c2++}") + _path(_grid(86, -404, 14, 22, 1, 8, 0, 46), "#6F8FBF") + """
<path d="M-50 -58H12V-46H-50Z" fill="{c2-}"/><path d="M-40 0V-46H2V0Z" fill="#4A4763"/><path d="M-35 0V-40H-21V0ZM-17 0V-40H-3V0Z" fill="#A9D8F2"/><path d="M-102 -46h26v24h-26ZM34 -46h26v24h-26Z" fill="#8FC3E6"/>
""", shadow=1, c="#D8D3E3", c2="coral", desc="baland panel uy")

prop("office-building", 380, 420, """
<path d="M30 0V-250H184V0Z" fill="{c-}"/><path d="M156 -250H184V0H156Z" fill="{c--}"/><path d="M24 -258H190V-246H24Z" fill="{c+}"/>
""" + _path(_grid(54, -232, 128, 22, 1, 5, 0, 38), "#8FC3E6") + _path(_grid(84, -232, 5, 22, 3, 5, 34, 38), "{c-}") + """
<path d="M-176 0V-398H50V0Z" fill="{c}"/><path d="M14 -398H50V0H14Z" fill="{c-}"/><path d="M-184 -410H58V-394H-184Z" fill="{c+}"/><path d="M-120 -410V-420H-70V-410Z" fill="{c-}"/>
""" + _path(_grid(-164, -378, 202, 28, 1, 7, 0, 44), GLASS) + _path("M-164 -378h60l-26 28h-34ZM-164 -290h60l-26 28h-34ZM-70 -246h60l-26 28h-60ZM-164 -158h60l-26 28h-34Z", "#FFFFFF", ' opacity=".5"') + _path("M-100 -334h46v28h-46ZM-6 -202h44v28h-44ZM-6 -378h44v28h-44Z", LIT) + _path(_grid(-106, -378, 6, 292, 1, 1, 0, 0) + _grid(-56, -378, 6, 292, 1, 1, 0, 0) + _grid(-6, -378, 6, 292, 1, 1, 0, 0), "{c}") + """
<path d="M-176 -68H50V0H-176Z" fill="{c2}"/><path d="M-160 -56H-110V-8H-160ZM-14 -56H36V-8H-14Z" fill="#CDEBFA"/><path d="M-100 0V-60H-24V0Z" fill="#FFFFFF"/><path d="M-94 0V-54H-64V0ZM-60 0V-54H-30V0Z" fill="#8FC3E6"/><path d="M-110 -76H-14V-62H-110Z" fill="{c2+}"/>
""" + _bush(150, .8) + _bush(88, .6), shadow=1, c="#BAC6E8", c2="navy", desc="ofis binosi")

prop("school", 520, 310, """
<path d="M0 -262V-308" stroke="#8D8AA3" stroke-width="5" stroke-linecap="round"/><path d="M3 -306Q18 -314 30 -304T54 -304V-280Q42 -274 30 -281T3 -282Z" fill="{c3}"/>
<path d="M-246 0V-160H246V0Z" fill="{c}"/><path d="M214 -160H246V0H214Z" fill="{c-}"/><path d="M-246 -78H246V-70H-246Z" fill="{c+}"/>
<path d="M-258 -158L-232 -200H232L258 -158Z" fill="{c2}"/><path d="M-258 -158L-252 -168H252L258 -158Z" fill="{c2-}"/>
<path d="M-84 0V-200L0 -258L84 -200V0Z" fill="{c+}"/><path d="M84 0V-200L58 -218V0Z" fill="{c-}" opacity=".7"/>
<path d="M-98 -190L0 -260L98 -190" stroke="{c2}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M0 -260L98 -190" stroke="{c2-}" stroke-width="17" stroke-linecap="round"/>
<circle cx="0" cy="-192" r="27" fill="{c2-}"/><circle cx="0" cy="-192" r="21" fill="#FFFFFF"/><path d="M0 -206V-192L10 -185" stroke="#4A4763" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""" + _wins([(x, y) for x in (-226, -168, -124, 90, 134, 178) for y in (-144, -58)], 32, 42, f=4) + _wins([(-64, -146), (-16, -146), (32, -146)], 32, 34, f=4) + """
<path d="M-54 -100H54V-86H-54Z" fill="{c2}"/><path d="M-42 0V-86H42V0Z" fill="#FFFFFF"/><path d="M-36 -12V-80H-2V-12ZM2 -12V-80H36V-12Z" fill="{c3}"/><path d="M-28 -72H-10V-46H-28ZM10 -72H28V-46H10Z" fill="#CDEBFA"/>
<path d="M-7 -36V-26M7 -36V-26" stroke="#FFD25E" stroke-width="4" stroke-linecap="round"/><path d="M-56 -12H56V-6H-56ZM-66 -6H66V0H-66Z" fill="#CFC9DD"/>
""" + _bush(-90, .55) + _bush(94, .55) + _bush(-236, .6), shadow=1, c="#F7C46C", c2="#D9545F", c3="blue", desc="maktab: soat, bayroq")

prop("university", 540, 370, """
<path d="M-258 0V-150H258V0Z" fill="{c}"/><path d="M226 -150H258V0H226Z" fill="{c-}"/><path d="M-270 -150L-240 -190H240L270 -150Z" fill="{c2}"/><path d="M-270 -150L-262 -160H262L270 -150Z" fill="{c2-}"/>
<path d="M-58 -180V-268H58V-180Z" fill="{c}"/><path d="M32 -268H58V-180H32Z" fill="{c-}"/><path d="M-68 -278H68V-264H-68Z" fill="{c3}"/>
<path d="M-56 -278C-56 -330 -20 -342 0 -346C20 -342 56 -330 56 -278Z" fill="{c2}"/><path d="M56 -278C56 -330 20 -342 0 -346C26 -326 30 -300 28 -278Z" fill="{c2-}"/><path d="M0 -346V-366" stroke="#F2B632" stroke-width="6" stroke-linecap="round"/>
<circle cx="0" cy="-226" r="24" fill="{c3}"/><circle cx="0" cy="-226" r="18" fill="#FFFFFF"/><path d="M0 -238V-226H9" stroke="#4A4763" stroke-width="4" stroke-linecap="round" fill="none"/>
""" + _arches([(-236, -128), (-186, -128), (-136, -128), (104, -128), (154, -128), (204, -128)], 30, 46, frame="{c3}", f=4) + _arches([(-236, -60), (-186, -60), (-136, -60), (104, -60), (154, -60), (204, -60)], 30, 42, frame="{c3}", f=4) + """
<path d="M-92 -24V-140H92V-24Z" fill="{c-}"/><path d="M-22 -24V-86C-22 -112 22 -112 22 -86V-24Z" fill="#7A4D33"/><path d="M0 -24V-104" stroke="#5B3A2E" stroke-width="4"/>
""" + _cols([-78, -40, 40, 78], -140, -24, 18, "{c3}", "{c3-}", "{c3}") + """
<path d="M-104 -138L0 -196L104 -138Z" fill="{c3}"/><path d="M0 -196L104 -138H76L0 -182Z" fill="{c3-}"/>
<path d="M0 -180L34 -166L0 -152L-34 -166Z" fill="#33417E"/><path d="M-17 -160V-150Q0 -140 17 -150V-160L0 -152Z" fill="#4A5AA5"/><path d="M28 -166V-148" stroke="#F2B632" stroke-width="4" stroke-linecap="round"/>
""" + _steps(116, 3, 8, 8, "{c3}", "{c3-}") + _bush(-244, .7) + _bush(240, .8), shadow=1, c="#C96F5C", c2="#5F9C95", c3="cream", desc="universitet: gumbaz, ustunlar, bitiruvchi shapkasi")

prop("hospital", 500, 350, """
<path d="M-240 0V-190H240V0Z" fill="{c-}"/><path d="M204 -190H240V0H204Z" fill="{c--}" opacity=".7"/><path d="M-248 -200H248V-186H-248Z" fill="{c3}"/>
<path d="M-104 0V-320H104V0Z" fill="{c}"/><path d="M74 -320H104V0H74Z" fill="{c-}"/><path d="M-114 -334H114V-316H-114Z" fill="{c3}"/><path d="M74 -334H114V-316H74Z" fill="{c3-}"/>
<circle cx="0" cy="-256" r="46" fill="{c2}"/><path d="M-10 -286H10V-266H30V-246H10V-226H-10V-246H-30V-266H-10Z" fill="#FFFFFF"/>
""" + _wins([(x, y) for x in (-226, -178, 118, 166) for y in (-164, -104)], 34, 34, frame="#FFFFFF", f=4) + _wins([(-84, -186), (-18, -186), (48, -186), (-84, -134), (-18, -134), (48, -134)], 36, 32, frame="{c3++}", f=4, bars=False) + """
<path d="M-240 -48H-104V0H-240ZM104 -48H240V0H104Z" fill="{c3}" opacity=".35"/>
<path d="M-84 -92H84V-74H-84Z" fill="{c2}"/><path d="M-76 -74H-66V0H-76ZM66 -74H76V0H66Z" fill="#CFC9DD"/><path d="M-46 0V-68H46V0Z" fill="#FFFFFF"/><path d="M-40 0V-62H-3V0ZM3 0V-62H40V0Z" fill="#8FC3E6"/><path d="M-40 -62h20l-20 34ZM3 -62h20l-20 34Z" fill="#FFFFFF" opacity=".5"/>
""" + _bush(-196, .8) + _bush(-134, .6) + _bush(180, .9), shadow=1, c="#F6F5FC", c2="red", c3="teal", desc="kasalxona, qizil xoch belgisi")

prop("shop", 340, 280, """
<path d="M-150 0V-252H150V0Z" fill="{c}"/><path d="M122 -252H150V0H122Z" fill="{c-}"/><path d="M-160 -266H160V-248H-160Z" fill="{c+}"/><path d="M-160 -252H160V-246H-160Z" fill="{c-}"/>
<path d="M-60 -238H60V-200H-60Z" fill="{c2--}"/><path d="M-18 -224H18L14 -206H-14Z" fill="#FFFFFF"/><path d="M-9 -224C-9 -238 9 -238 9 -224" stroke="#FFFFFF" stroke-width="4" fill="none"/><path d="M-46 -219h12M34 -219h12" stroke="#FFD25E" stroke-width="7" stroke-linecap="round"/>
<path d="M-134 -140H30V-24H-134Z" fill="#FFFFFF"/><path d="M-126 -140H22V-32H-126Z" fill="#CDEBFA"/>
<path d="M-126 -48H22V-32H-126Z" fill="#C98F62"/><path d="M-112 -48V-92L-98 -100H-88L-74 -92V-48Z" fill="#F59CBB"/><path d="M-60 -48V-78H-30V-48Z" fill="#FFD25E"/><path d="M-45 -78V-48M-60 -66H-30" stroke="#E8596A" stroke-width="5"/><path d="M-16 -48C-20 -82 14 -82 10 -48Z" fill="#8A6BF7"/><path d="M-10 -76C-10 -92 4 -92 4 -76" stroke="#6542F5" stroke-width="4" fill="none"/>
<path d="M-122 -116L-92 -116L-122 -64Z" fill="#FFFFFF" opacity=".6"/>
<path d="M46 0V-140H118V0Z" fill="#FFFFFF"/><path d="M53 0V-140H111V0Z" fill="{c2-}"/><path d="M62 -126H102V-46H62Z" fill="#CDEBFA"/><path d="M62 -126h24L62 -84Z" fill="#FFFFFF" opacity=".6"/><path d="M58 -36V-22" stroke="#FFD25E" stroke-width="5" stroke-linecap="round"/>
""" + _awning(-160, -186, 320, 36, 10, "{c2}") + """
<path d="M-160 -192H160V-184H-160Z" fill="{c2-}"/><path d="M-140 -24H36V0H-140Z" fill="{c-}"/><path d="M40 -6H124V0H40Z" fill="#CFC9DD"/>
""", shadow=1, c="beige", c2="coral", desc="do'kon, yo'l-yo'l soyabon va vitrina")

prop("supermarket", 500, 250, """
<path d="M-240 0V-190H240V0Z" fill="{c}"/><path d="M206 -190H240V0H206Z" fill="{c-}"/><path d="M-250 -204H250V-160H-250Z" fill="{c2}"/><path d="M-250 -170H250V-160H-250Z" fill="{c2-}"/>
<path d="M-74 -160V-232Q-74 -246 -60 -246H60Q74 -246 74 -232V-160Z" fill="{c2}"/><path d="M44 -160V-246H60Q74 -246 74 -232V-160Z" fill="{c2-}"/>
<path d="M-42 -224H-28L-18 -192H22L30 -216H-24" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M-20 -210H26" stroke="#FFFFFF" stroke-width="6"/><circle cx="-12" cy="-178" r="6" fill="#FFFFFF"/><circle cx="16" cy="-178" r="6" fill="#FFFFFF"/>
<path d="M-222 -136H-74V-24H-222ZM74 -136H222V-24H74Z" fill="#FFFFFF"/><path d="M-215 -129H-81V-31H-215ZM81 -129H215V-31H81Z" fill="#CDEBFA"/>
<path d="M-215 -84H-81M81 -84H215" stroke="#C98F62" stroke-width="6"/><path d="M-215 -44H-81V-31H-215ZM81 -44H215V-31H81Z" fill="#C98F62"/>
<path d="M-204 -88v-22h14v22ZM-170 -88v-26h16v26ZM100 -88v-24h16v24ZM162 -88v-18h20v18ZM-206 -44v-24h24v24ZM126 -44v-26h18v26Z" fill="#F59CBB"/><path d="M-186 -88v-28h12v28ZM-120 -88v-20h22v20ZM122 -88v-28h12v28ZM-138 -44v-22h30v22ZM90 -44v-20h28v20ZM170 -44v-26h16v26Z" fill="#46AB79"/><path d="M-148 -88v-18h20v18ZM140 -88v-22h16v22ZM190 -88v-26h12v26ZM-174 -44v-28h18v28ZM150 -44v-18h14v18Z" fill="#FFB347"/>
<path d="M-58 0V-134H58V0Z" fill="#FFFFFF"/><path d="M-50 0V-126H-3V0ZM3 0V-126H50V0Z" fill="#8FC3E6"/><path d="M-50 -126h28l-28 60ZM3 -126h28l-28 60Z" fill="#FFFFFF" opacity=".5"/>
""", shadow=1, c="ivory", c2="green", desc="supermarket, aravacha belgisi")

prop("market-stall", 280, 260, """
<path d="M-116 0V-210H-104V0ZM104 0V-210H116V0Z" fill="#9A6244"/><path d="M-104 -176H104V-90H-104Z" fill="{c--}" opacity=".28"/>
<path d="M-122 0V-86H122V0Z" fill="#C98F62"/><path d="M94 -86H122V0H94Z" fill="#B07A54"/><path d="M-122 -58H122M-122 -30H122" stroke="#B07A54" stroke-width="4"/>
<path d="M-128 -98L-118 -78H-44L-40 -98ZM-40 -98L-36 -78H38L42 -98ZM42 -98L46 -78H120L128 -98Z" fill="#DDAA7D"/><path d="M-118 -78H-44L-43 -84H-121ZM-36 -78H38L39 -84H-37ZM46 -78H120L122 -84H44Z" fill="#9A6244"/>
<path d="M-108 -100h1M-88 -100h1M-68 -100h1M-98 -114h1M-78 -114h1" stroke="#E8596A" stroke-width="22" stroke-linecap="round"/><path d="M-22 -100h1M0 -100h1M22 -100h1M-11 -114h1M11 -114h1" stroke="#FFA24A" stroke-width="22" stroke-linecap="round"/>
<path d="M52 -98C48 -120 68 -126 74 -112C80 -130 100 -126 98 -112C110 -122 126 -112 118 -98Z" fill="#46AB79"/><path d="M62 -104C60 -112 70 -116 74 -108M92 -104C94 -114 106 -114 108 -106" stroke="#7CC59F" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-112 -106h1M-92 -106h1M-102 -119h1M-26 -106h1M-4 -106h1M-15 -119h1" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".6"/>
<path d="M-118 -250H118L138 -196H-138Z" fill="{c}"/><path d="M-84 -250H-50L-59 -196H-99ZM-17 -250H17L20 -196H-20ZM50 -250H84L99 -196H59Z" fill="#FFFFFF"/>
""" + _awning(-140, -198, 280, 14, 7, "{c}") + """
<path d="M-122 -258H122V-246H-122Z" fill="{c-}"/>
""", shadow=1, c="green", desc="bozor rastasi: meva-sabzavot, peshtaxta usti y=-86")

prop("bank", 420, 310, """
<path d="M-186 -24V-196H186V-24Z" fill="{c}"/><path d="M150 -196H186V-24H150Z" fill="{c-}"/>
<path d="M-52 -24V-150H52V-24Z" fill="{c--}"/><path d="M-44 -24V-142H44V-24Z" fill="{c2}"/><path d="M0 -24V-142" stroke="{c2--}" stroke-width="4"/><path d="M-36 -130H-9V-90H-36ZM9 -130H36V-90H9ZM-36 -76H-9V-36H-36ZM9 -76H36V-36H9Z" fill="{c2-}"/><circle cx="-7" cy="-82" r="4" fill="#FFD25E"/><circle cx="7" cy="-82" r="4" fill="#FFD25E"/>
""" + _wins([(-126, -142), (92, -142)], 34, 66, frame="{c++}") + _cols([-162, -76, 76, 162], -190, -24, 26) + """
<path d="M-198 -212H198V-188H-198Z" fill="{c++}"/><path d="M-198 -194H198V-188H-198Z" fill="{c-}"/>
""" + _pediment(204, -212, 92) + """
<circle cx="0" cy="-248" r="27" fill="#D9952B"/><circle cx="0" cy="-250" r="25" fill="#FFD25E"/><circle cx="0" cy="-250" r="17" fill="#F2B632"/><path d="M0 -262L4 -254L12 -250L4 -246L0 -238L-4 -246L-12 -250L-4 -254Z" fill="#FFF1D6"/>
""" + _steps(208), shadow=1, c="#BFC9E2", c2="#4E7F73", desc="bank: ustunlar, tanga belgisi")

prop("courthouse", 480, 340, """
<path d="M-216 -36V-200H216V-36Z" fill="{c}"/><path d="M180 -200H216V-36H180Z" fill="{c-}"/><path d="M-140 -200H140V-36H-140Z" fill="{c--}" opacity=".55"/>
<path d="M-30 -36V-128C-30 -160 30 -160 30 -128V-36Z" fill="#7A4D33"/><path d="M0 -36V-150M-20 -120H-8V-84H-20ZM8 -120H20V-84H8Z" stroke="#5B3A2E" stroke-width="4" fill="#9A6244"/>
""" + _wins([(-202, -160), (166, -160)], 36, 72, frame="{c++}") + _cols([-122, -74, 74, 122], -198, -36, 24) + """
<path d="M-226 -220H226V-196H-226Z" fill="{c++}"/><path d="M-226 -202H226V-196H-226Z" fill="{c-}"/>
""" + _pediment(172, -220, 110) + """
<path d="M0 -290V-236M-38 -278H38M-16 -234H16" stroke="{c2}" stroke-width="6" stroke-linecap="round"/><path d="M-38 -278L-52 -252M-38 -278L-24 -252M38 -278L24 -252M38 -278L52 -252" stroke="{c2}" stroke-width="3"/><path d="M-56 -254H-20Q-24 -240 -38 -240T-56 -254ZM20 -254H56Q52 -240 38 -240T20 -254Z" fill="{c2}"/><circle cx="0" cy="-292" r="6" fill="{c2}"/>
""" + _steps(236, 4, 9, 16) + """
<path d="M-168 -36V-62H-138V-36ZM138 -36V-62H168V-36Z" fill="{c+}"/><circle cx="-153" cy="-74" r="13" fill="#FFE39A"/><circle cx="153" cy="-74" r="13" fill="#FFE39A"/>
""", shadow=1, c="#E3D8C8", c2="#C2872B", desc="sud binosi: adolat tarozisi, keng zinapoya")

prop("parliament", 560, 380, """
<path d="M0 -348V-378" stroke="#8D8AA3" stroke-width="5" stroke-linecap="round"/><path d="M3 -376H40L32 -366L40 -356H3Z" fill="{c2}"/>
<path d="M-264 0V-140H264V0Z" fill="{c}"/><path d="M232 -140H264V0H232Z" fill="{c-}"/><path d="M-272 -152H272V-136H-272Z" fill="{c++}"/><path d="M-272 -140H272V-134H-272Z" fill="{c-}"/>
""" + _arches([(x, y) for x in (-244, -204, -164, 142, 182, 222) for y in (-116, -56)], 22, 38, frame="{c++}", f=4) + """
<path d="M-82 -190V-250H82V-190Z" fill="{c}"/><path d="M50 -250H82V-190H50Z" fill="{c-}"/>""" + _path("".join(_arch(x, -240, 16, 44) for x in (-66, -37, -8, 21, 50)), "#8FC3E6") + """
<path d="M-92 -262H92V-248H-92Z" fill="{c++}"/><path d="M-84 -262C-84 -318 -36 -336 0 -338C36 -336 84 -318 84 -262Z" fill="{c3}"/><path d="M84 -262C84 -318 36 -336 0 -338C42 -320 52 -290 50 -262Z" fill="{c3-}"/><path d="M-50 -262C-50 -300 -28 -326 0 -338M0 -262V-338M50 -262C50 -300 28 -326 0 -338" stroke="{c3-}" stroke-width="4" fill="none"/><path d="M-70 -276C-66 -300 -52 -314 -38 -322" stroke="{c3++}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-12 -336V-352H12V-336Z" fill="{c++}"/>
<path d="M-122 -24V-160H122V-24Z" fill="{c-}"/><path d="M-20 -24V-104H20V-24Z" fill="#7A4D33"/><path d="M0 -24V-104" stroke="#5B3A2E" stroke-width="4"/>
""" + _cols([-104, -68, -34, 34, 68, 104], -152, -24, 16) + """
<path d="M-134 -166H134V-150H-134Z" fill="{c++}"/>
""" + _pediment(136, -166, 44) + _steps(146, 3, 8, 10) + """
<path d="M-262 -152V-204M264 -152V-204" stroke="#8D8AA3" stroke-width="5" stroke-linecap="round"/><path d="M-259 -202Q-248 -208 -238 -201T-218 -201V-180Q-228 -174 -238 -181T-259 -181ZM261 -202Q250 -208 240 -201T220 -201V-180Q230 -174 240 -181T261 -181Z" fill="{c2}"/>
""", shadow=1, c="ivory", c2="blue", c3="#7FB8B0", desc="parlament: katta gumbaz va bayroqlar")

prop("hotel", 340, 460, """
<path d="M-150 0V-392H150V0Z" fill="{c}"/><path d="M118 -392H150V0H118Z" fill="{c-}"/><path d="M-162 -406H162V-388H-162Z" fill="{c+}"/><path d="M-162 -392H162V-386H-162Z" fill="{c-}"/>
<path d="M-74 -406V-442Q-74 -456 -60 -456H60Q74 -456 74 -442V-406Z" fill="{c2}"/>
<path d="M-40 -416V-444M-40 -424H40V-416M40 -424V-432Q40 -436 34 -436H-14V-426" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/><circle cx="-26" cy="-434" r="6" fill="#FFFFFF"/>
<path d="M-56 -370l4 8 9 1 -7 6 2 9 -8 -4 -8 4 2 -9 -7 -6 9 -1ZM-28 -370l4 8 9 1 -7 6 2 9 -8 -4 -8 4 2 -9 -7 -6 9 -1ZM0 -370l4 8 9 1 -7 6 2 9 -8 -4 -8 4 2 -9 -7 -6 9 -1ZM28 -370l4 8 9 1 -7 6 2 9 -8 -4 -8 4 2 -9 -7 -6 9 -1ZM56 -370l4 8 9 1 -7 6 2 9 -8 -4 -8 4 2 -9 -7 -6 9 -1Z" fill="#F2B632"/>
""" + _wins([(x, y) for x in (-126, -60, 24, 90) for y in (-324, -264, -204, -144)], 36, 38, frame="{c++}", f=4, bars=False) + """
<path d="M-126 -264h36v38h-36ZM90 -324h36v38h-36ZM24 -204h36v38h-36ZM-60 -144h36v38h-36Z" fill="#FFE39A"/>
""" + _path("".join(f"M{x} {y}h12q0 26 -12 38ZM{x + 36} {y}h-12q0 26 12 38Z" for x in (-126, -60, 24, 90) for y in (-324, -264, -204, -144)), "{c2+}") + """
<path d="M-150 -92H150V-82H-150Z" fill="{c-}"/><path d="M-130 -66H-84V-14H-130ZM84 -66H130V-14H84Z" fill="#FFE39A"/><path d="M-107 -66V-14M107 -66V-14" stroke="{c++}" stroke-width="4"/>
<path d="M-48 -8V-74H48V-8Z" fill="#7A4D33"/><path d="M-42 -8V-68H-3V-8ZM3 -8V-68H42V-8Z" fill="#CDEBFA"/><path d="M-9 -44V-30M9 -44V-30" stroke="#F2B632" stroke-width="5" stroke-linecap="round"/>
<path d="M-64 -100H64L80 -72H-80Z" fill="{c2}"/><path d="M30 -100H64L80 -72H40Z" fill="{c2-}"/><path d="M-80 -72H80V-66H-80Z" fill="#F2B632"/>
<path d="M-30 0L-26 -8H26L30 0Z" fill="#E8596A"/><path d="M-72 0V-22H-56V0ZM56 0V-22H72V0Z" fill="#C98F62"/><circle cx="-64" cy="-32" r="14" fill="#46AB79"/><circle cx="64" cy="-32" r="14" fill="#46AB79"/>
""", shadow=1, c="#F3CDA6", c2="maroon", desc="mehmonxona: karavot belgisi, besh yulduz")

prop("restaurant-building", 420, 300, """
<path d="M-190 0V-226H190V0Z" fill="{c}"/><path d="M158 -226H190V0H158Z" fill="{c-}"/><path d="M-200 -240H200V-222H-200Z" fill="{c--}"/><path d="M-190 -34H190V0H-190Z" fill="{c--}"/>
<circle cx="0" cy="-242" r="48" fill="{c2--}"/><circle cx="0" cy="-244" r="44" fill="#FFF1D6"/>
<path d="M-24 -268V-252Q-24 -244 -17 -243V-216M-10 -268V-252Q-10 -244 -17 -243M-17 -268V-246" stroke="{c2-}" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M18 -216V-268C32 -262 32 -244 26 -238H18" stroke="{c2-}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="{c2-}"/>
<path d="M-172 -140H-56V-34H-172ZM56 -140H172V-34H56Z" fill="#7A4D33"/><path d="M-164 -140H-64V-42H-164ZM64 -140H164V-42H64Z" fill="#FFE9B0"/>
<path d="M-114 -140V-116M114 -140V-116" stroke="#7A4D33" stroke-width="3"/><path d="M-128 -106Q-126 -120 -114 -120T-100 -106ZM100 -106Q102 -120 114 -120T128 -106Z" fill="{c2}"/>
<path d="M-146 -66H-82L-88 -42H-140ZM82 -66H146L140 -42H88Z" fill="#FFFFFF"/><path d="M-146 -66H-82V-60H-146ZM82 -66H146V-60H82Z" fill="#DCDAEA"/><path d="M-126 -66V-80M-102 -66V-76M126 -66V-80M102 -66V-76" stroke="#5B8DEF" stroke-width="6" stroke-linecap="round"/><circle cx="-114" cy="-74" r="6" fill="#E8596A"/><circle cx="114" cy="-74" r="6" fill="#E8596A"/>
<path d="M-40 0V-140H40V0Z" fill="#7A4D33"/><path d="M-33 0V-134H33V0Z" fill="{c2-}"/><path d="M-22 -122H22V-46H-22Z" fill="#FFE9B0"/><path d="M24 -36V-20" stroke="#F2B632" stroke-width="5" stroke-linecap="round"/>
""" + _awning(-184, -176, 128, 26, 4, "{c2}", "#FFF1D6") + _awning(56, -176, 128, 26, 4, "{c2}", "#FFF1D6") + _awning(-48, -176, 96, 26, 3, "{c2}", "#FFF1D6") + """
<path d="M-206 0V-26H-176V0ZM176 0V-26H206V0Z" fill="#C98F62"/><circle cx="-191" cy="-40" r="19" fill="#46AB79"/><circle cx="191" cy="-40" r="19" fill="#46AB79"/>
""", shadow=1, c="#A8674F", c2="red", desc="restoran binosi: qoshiq-vilka belgisi, ichida stollar")

prop("cafe", 440, 290, """
<path d="M-200 0V-210H90V0Z" fill="{c}"/><path d="M62 -210H90V0H62Z" fill="{c-}"/><path d="M-210 -224H100V-206H-210Z" fill="{c2}"/><path d="M62 -224H100V-206H62Z" fill="{c2-}"/>
<circle cx="-54" cy="-232" r="46" fill="{c2}"/><circle cx="-54" cy="-232" r="38" fill="#FFF1D6"/><path d="M-32 -234C-20 -236 -20 -218 -36 -220" stroke="{c2}" stroke-width="5" fill="none"/><path d="M-78 -238H-32C-32 -218 -40 -210 -55 -210S-78 -218 -78 -238Z" fill="{c2}"/><path d="M-64 -246Q-68 -252 -62 -258M-48 -246Q-52 -252 -46 -258" stroke="{c2}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-184 -132H-46V-26H-184Z" fill="#7A4D33"/><path d="M-176 -132H-54V-34H-176Z" fill="#FFE9B0"/><path d="M-176 -58H-54V-34H-176Z" fill="#C98F62"/><path d="M-160 -58V-74H-138V-58ZM-90 -58Q-90 -78 -76 -78T-62 -58Z" fill="{c2}"/><path d="M-128 -58C-128 -76 -100 -76 -100 -58Z" fill="#F59CBB"/><circle cx="-114" cy="-76" r="5" fill="#E8596A"/><path d="M-176 -116h30l-30 44Z" fill="#FFFFFF" opacity=".5"/>
<path d="M-26 0V-154H50V0Z" fill="#7A4D33"/><path d="M-18 0V-154H42V0Z" fill="{c3-}"/><path d="M-8 -116H32V-40H-8Z" fill="#FFE9B0"/><path d="M34 -34V-20" stroke="#F2B632" stroke-width="5" stroke-linecap="round"/>
""" + _awning(-196, -166, 276, 24, 6, "{c3}", "#FFF1D6") + """
<path d="M152 -4V-196" stroke="#7A4D33" stroke-width="7" stroke-linecap="round"/><path d="M76 -146Q92 -200 152 -204Q212 -200 218 -146L198 -154L176 -146L152 -154L128 -146L104 -154Z" fill="{c3}"/><path d="M152 -204Q180 -186 176 -146L152 -154L128 -146Q124 -186 152 -204Z" fill="#FFF1D6"/><path d="M152 -204Q212 -200 218 -146L198 -154Q196 -188 152 -204Z" fill="{c3-}"/>
<path d="M112 -74H192V-64H112Z" fill="#DDAA7D"/><path d="M136 -4H168" stroke="#7A4D33" stroke-width="7" stroke-linecap="round"/><path d="M122 -74V-88H140V-74Z" fill="#FFFFFF"/><path d="M140 -84q8 0 6 6h-6" stroke="#DCDAEA" stroke-width="3" fill="none"/>
<path d="M98 -4V-82M98 -42H122V-4M206 -4V-82M206 -42H182V-4" stroke="{c2}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", shadow=1, c="#F1D3B0", c2="#8A5A44", c3="teal", desc="kafe: kofe belgisi, tashqarida stol va soyabon")

prop("bakery", 360, 300, """
<path d="M-160 0V-226H160V0Z" fill="{c}"/><path d="M130 -226H160V0H130Z" fill="{c-}"/><path d="M-170 -240H170V-222H-170Z" fill="{c2}"/><path d="M130 -240H170V-222H130Z" fill="{c2-}"/>
<path d="M-74 -198C-74 -240 -112 -262 -72 -282C-40 -302 40 -302 72 -282C112 -262 74 -240 74 -198Z" fill="#B9743F"/><path d="M-64 -204C-66 -240 -98 -258 -64 -274C-36 -290 36 -290 64 -274C98 -258 66 -240 64 -204Z" fill="#F0BE7C"/><path d="M-34 -268L-22 -244M-4 -272L8 -248M26 -268L38 -244" stroke="#C98545" stroke-width="7" stroke-linecap="round"/>
<path d="M-146 -138H28V-24H-146Z" fill="#7A4D33"/><path d="M-138 -138H20V-32H-138Z" fill="#FFF1D6"/><path d="M-138 -84H20V-76H-138ZM-138 -40H20V-32H-138Z" fill="#C98F62"/>
<path d="M-130 -84C-134 -106 -86 -106 -90 -84ZM-80 -84C-84 -106 -36 -106 -40 -84ZM-30 -84C-34 -106 14 -106 10 -84Z" fill="#D9924E"/><path d="M-118 -96l6 8M-104 -97l6 8M-68 -96l6 8M-54 -97l6 8M-18 -96l6 8M-4 -97l6 8" stroke="#F6D3A0" stroke-width="4" stroke-linecap="round"/>
<path d="M-132 -40C-130 -62 -96 -64 -90 -40C-100 -48 -122 -48 -132 -40Z" fill="#E0A052"/><path d="M-78 -40V-52H-42V-40Z" fill="#A8674F"/><path d="M-78 -52Q-72 -64 -60 -62T-42 -52Q-48 -46 -54 -51T-66 -50T-78 -52Z" fill="#F59CBB"/><path d="M-26 -40L-30 -56H-8L-12 -40ZM-4 -40L-8 -56H14L10 -40Z" fill="#8A6BF7"/><path d="M-32 -55C-30 -72 -8 -72 -6 -55ZM-10 -55C-8 -72 14 -72 16 -55Z" fill="#E0A052"/>
<path d="M48 0V-164H122V0Z" fill="#7A4D33"/><path d="M55 0V-164H115V0Z" fill="{c2}"/><path d="M66 -120H104V-46H66Z" fill="#FFF1D6"/><path d="M62 -36V-22" stroke="#FFD25E" stroke-width="5" stroke-linecap="round"/>
""" + _awning(-168, -178, 336, 32, 8, "{c2}") + """
<path d="M-168 -184H168V-176H-168Z" fill="{c2-}"/>
""", shadow=1, c="#FBE3C0", c2="#E98BA5", desc="nonvoyxona: non belgisi, vitrinada pishiriqlar")

prop("pharmacy", 340, 280, """
<path d="M-150 0V-214H150V0Z" fill="{c}"/><path d="M120 -214H150V0H120Z" fill="{c-}"/><path d="M-160 -228H160V-176H-160Z" fill="{c2}"/><path d="M120 -228H160V-176H120Z" fill="{c2-}"/><path d="M-160 -184H160V-176H-160Z" fill="{c2-}"/>
<path d="M-18 -278H18V-248H48V-212H18V-182H-18V-212H-48V-248H-18Z" fill="#FFFFFF"/><path d="M-10 -270H10V-240H40V-220H10V-190H-10V-220H-40V-240H-10Z" fill="{c2}"/>
<path d="M-136 -152H20V-26H-136Z" fill="{c2--}"/><path d="M-129 -145H13V-33H-129Z" fill="#E3F4FA"/><path d="M-129 -94H13V-88H-129ZM-129 -44H13V-33H-129Z" fill="#B9D9D0"/>
<path d="M-118 -94V-122H-98V-94ZM-62 -94V-116H-34V-94Z" fill="#FFFFFF"/><path d="M-116 -128H-100V-122H-116ZM-62 -108H-34V-100H-62Z" fill="#E8596A"/><path d="M-88 -94V-116Q-88 -122 -80 -122T-72 -116V-94Z" fill="#FFA24A"/><path d="M-86 -130H-74V-122H-86Z" fill="#FFFFFF"/><path d="M-24 -94V-120H-6V-94Z" fill="#5B8DEF"/><path d="M-22 -128H-8V-120H-22Z" fill="#33417E"/>
<path d="M-112 -44V-68H-78V-44Z" fill="#8FA3FF"/><path d="M-98 -64h6v5h5v6h-5v5h-6v-5h-5v-6h5Z" fill="#FFFFFF"/><path d="M-60 -52L-36 -62" stroke="#E8596A" stroke-width="13" stroke-linecap="round"/><path d="M-48 -57L-36 -62" stroke="#FFD25E" stroke-width="13" stroke-linecap="round"/><path d="M-22 -44V-70H2V-44Z" fill="#46AB79"/>
<path d="M42 0V-152H112V0Z" fill="{c2--}"/><path d="M49 0V-145H105V0Z" fill="#CDEBFA"/><path d="M49 -145H86L49 -70Z" fill="#FFFFFF" opacity=".6"/><path d="M58 -72V-50" stroke="{c2--}" stroke-width="6" stroke-linecap="round"/><path d="M34 -6H120V0H34Z" fill="#CFC9DD"/>
""", shadow=1, c="#F4F1FB", c2="#3FAF7A", desc="dorixona: yashil xoch")

prop("cinema", 460, 330, """
<path d="M-210 0V-236H210V0Z" fill="{c}"/><path d="M176 -236H210V0H176Z" fill="{c-}"/><path d="M-220 -248H220V-232H-220Z" fill="{c--}"/>
<path d="M-96 -190V-306Q-96 -320 -82 -320H82Q96 -320 96 -306V-190Z" fill="{c2}"/><path d="M66 -190V-320H82Q96 -320 96 -306V-190Z" fill="{c2-}"/>
<path d="M-50 -250H36V-198H-50Z" fill="#FFFFFF"/><path d="M36 -234L62 -248V-200L36 -214Z" fill="#FFFFFF"/><circle cx="-28" cy="-274" r="22" fill="#FFFFFF"/><circle cx="18" cy="-272" r="19" fill="#FFFFFF"/><circle cx="-28" cy="-274" r="8" fill="{c2}"/><circle cx="18" cy="-272" r="7" fill="{c2}"/>
<path d="M-180 -196H180L200 -146H-200Z" fill="#FFF1D6"/><path d="M-200 -146H200V-132H-200Z" fill="{c2--}"/>
<path d="M-180 -196H180L200 -146H-200Z" stroke="#F2B632" stroke-width="7" stroke-linejoin="round" fill="none"/><path d="M-130 -178H-40M-150 -162H-70M-24 -178H24M-48 -162H70M44 -178H130M92 -162H150" stroke="{c--}" stroke-width="7" stroke-linecap="round"/>
<path d="M-184 -139H190" stroke="#FFE39A" stroke-width="8" stroke-linecap="round" stroke-dasharray="1 22"/>
<path d="M-190 -112H-126V-24H-190ZM126 -112H190V-24H126Z" fill="#F2B632"/><path d="M-184 -106H-132V-30H-184Z" fill="#5B8DEF"/><path d="M132 -106H184V-30H132Z" fill="#46AB79"/>
<circle cx="-158" cy="-78" r="12" fill="#FFE39A"/><path d="M-184 -30V-48L-168 -62L-154 -46L-144 -56L-132 -42V-30Z" fill="#33417E"/><path d="M158 -52C138 -66 142 -84 158 -74C174 -84 178 -66 158 -52Z" fill="#E8596A"/><path d="M140 -42H176" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>
<path d="M-100 0V-118H100V0Z" fill="{c--}"/><path d="M-92 0V-110H-49V0ZM-45 0V-110H-2V0ZM2 0V-110H45V0ZM49 0V-110H92V0Z" fill="#FFE39A"/><path d="M-54 -62V-44M-40 -62V-44M40 -62V-44M54 -62V-44" stroke="{c2-}" stroke-width="5" stroke-linecap="round"/><path d="M-92 -110h30l-30 60ZM2 -110h30l-30 60Z" fill="#FFFFFF" opacity=".45"/>
""", shadow=1, c="#7A66C9", c2="red", desc="kinoteatr: kamera belgisi, afishalar, chiroqlar")

prop("police-station", 460, 310, """
<path d="M-210 0V-186H210V0Z" fill="{c}"/><path d="M178 -186H210V0H178Z" fill="{c-}"/><path d="M-220 -200H220V-182H-220Z" fill="{c2}"/><path d="M-210 -34H210V0H-210Z" fill="{c2+}"/>
<path d="M-92 0V-244H92V0Z" fill="{c2}"/><path d="M62 -244H92V0H62Z" fill="{c2-}"/><path d="M-102 -258H102V-240H-102Z" fill="{c2--}"/>
<path d="M-24 -258V-278H24V-258Z" fill="{c2--}"/><path d="M-20 -276V-290Q-20 -304 -6 -304H0V-276Z" fill="#E8596A"/><path d="M0 -276V-304H6Q20 -304 20 -290V-276Z" fill="#5BA8F5"/>
<path d="M0 -230C14 -220 30 -218 42 -220C46 -180 30 -156 0 -142C-30 -156 -46 -180 -42 -220C-30 -218 -14 -220 0 -230Z" fill="#F2B632"/><path d="M0 -230C14 -220 30 -218 42 -220C46 -180 30 -156 0 -142Z" fill="#D9952B"/><path d="M0 -212L7 -195L25 -194L11 -182L16 -164L0 -174L-16 -164L-11 -182L-25 -194L-7 -195Z" fill="#FFFFFF"/>
""" + _wins([(x, y) for x in (-194, -144, 110) for y in (-162, -92)] + [(156, -162), (156, -92)], 36, 44, f=4) + """
<path d="M-54 -116H54V-100H-54Z" fill="#FFFFFF"/><path d="M-44 0V-100H44V0Z" fill="#FFFFFF"/><path d="M-38 -14V-94H-3V-14ZM3 -14V-94H38V-14Z" fill="#A9D8F2"/><path d="M-38 -94h22l-22 44ZM3 -94h22l-22 44Z" fill="#FFFFFF" opacity=".5"/><path d="M-9 -56V-40M9 -56V-40" stroke="{c2--}" stroke-width="5" stroke-linecap="round"/>
<path d="M-60 -14H60V-7H-60ZM-70 -7H70V0H-70Z" fill="#CFC9DD"/><circle cx="-70" cy="-94" r="10" fill="#8FD0FF"/><circle cx="70" cy="-94" r="10" fill="#8FD0FF"/><path d="M-70 -84V-76M70 -84V-76" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/>
""", shadow=1, c="#E4E8F6", c2="#4467B8", desc="politsiya bo'limi: nishon va mayoq")

prop("fire-station", 480, 340, """
<path d="M112 0V-300H206V0Z" fill="{c-}"/><path d="M182 -300H206V0H182Z" fill="{c--}"/><path d="M100 -296L159 -338L218 -296Z" fill="#4A4763"/><path d="M136 -278H182V-226H136Z" fill="#FFFFFF"/><path d="M142 -272H176V-232H142Z" fill="#5A2D3E"/><path d="M146 -240C148 -262 170 -262 172 -240Z" fill="#F2B632"/><circle cx="159" cy="-237" r="4" fill="#D9952B"/>
<path d="M-226 0V-204H128V0Z" fill="{c}"/><path d="M100 -204H128V0H100Z" fill="{c-}"/><path d="M-236 -218H138V-200H-236Z" fill="#FFFFFF"/><path d="M-236 -206H138V-200H-236Z" fill="#DCDAEA"/>
<path d="M-49 -196C-20 -184 -20 -152 -49 -142C-78 -152 -78 -184 -49 -196Z" fill="#F2B632"/><path d="M-50 -188C-34 -176 -34 -152 -49 -150C-66 -152 -64 -168 -56 -172C-56 -168 -52 -170 -50 -188Z" fill="{c}"/>
<path d="M-214 0V-122Q-214 -132 -204 -132H-74Q-64 -132 -64 -122V0Z" fill="#FFFFFF"/><path d="M-206 0V-124H-72V0Z" fill="#4B3442"/>
<path d="M-192 -14V-84Q-192 -92 -184 -92H-94Q-86 -92 -86 -84V-14Z" fill="#E8596A"/><path d="M-182 -82H-96V-52H-182Z" fill="#A9D8F2"/><path d="M-182 -82h40l-20 30h-20Z" fill="#FFFFFF" opacity=".5"/><path d="M-192 -36H-86V-28H-192Z" fill="#FFFFFF"/><path d="M-160 -100H-118V-92H-160Z" fill="#5BA8F5"/><circle cx="-178" cy="-42" r="7" fill="#FFE39A"/><circle cx="-100" cy="-42" r="7" fill="#FFE39A"/><path d="M-184 0V-14H-160V0ZM-118 0V-14H-94V0Z" fill="#35314F"/>
<path d="M-34 0V-122Q-34 -132 -24 -132H84Q94 -132 94 -122V0Z" fill="#FFFFFF"/><path d="M-26 0V-124H86V0Z" fill="#CFD2E0"/><path d="M-26 -34H86M-26 -62H86" stroke="#A9A9BD" stroke-width="4"/><path d="M-16 -114H8V-78H-16ZM18 -114H42V-78H18ZM52 -114H76V-78H52Z" fill="#8FC3E6"/>
<path d="M136 0V-90H182V0Z" fill="#FFFFFF"/><path d="M142 0V-84H176V0Z" fill="#4A4763"/><path d="M148 -76H170V-46H148Z" fill="#A9D8F2"/><path d="M144 -196h30v40h-30Z" fill="#FFFFFF"/><path d="M149 -191h20v30h-20Z" fill="#8FC3E6"/>
""", shadow=1, c="#D9505A", desc="o't o'chirish bo'limi: minora, qo'ng'iroq, mashina")

prop("post-office", 440, 290, """
<path d="M-196 0V-196H140V0Z" fill="{c}"/><path d="M110 -196H140V0H110Z" fill="{c-}"/><path d="M-208 -210H152V-168H-208Z" fill="{c2}"/><path d="M110 -210H152V-168H110Z" fill="{c2-}"/>
<path d="M-86 -188V-268Q-86 -276 -78 -276H22Q30 -276 30 -268V-188Q30 -180 22 -180H-78Q-86 -180 -86 -188Z" fill="#FFFFFF"/><path d="M-86 -188L-40 -232L-28 -222L-16 -232L30 -188Q30 -180 22 -180H-78Q-86 -180 -86 -188Z" fill="#E7E4F2"/><path d="M-84 -272L-36 -226Q-28 -219 -20 -226L28 -272" stroke="{c2-}" stroke-width="7" stroke-linecap="round" fill="none"/>
""" + _wins([(-178, -138), (52, -138)], 56, 74) + """
<path d="M-186 -58H-114V-48H-186ZM44 -58H116V-48H44Z" fill="#CFC9DD"/>
<path d="M-86 0V-150H30V0Z" fill="#FFFFFF"/><path d="M-78 -8V-120H-31V-8ZM-25 -8V-120H22V-8Z" fill="{c2}"/><path d="M-78 -143H22V-126H-78Z" fill="#A9D8F2"/><path d="M-70 -110H-39V-50H-70ZM-17 -110H14V-50H-17Z" fill="#CDEBFA"/><path d="M-37 -40V-26M-19 -40V-26" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/><path d="M-94 -8H38V0H-94Z" fill="#CFC9DD"/>
<path d="M168 0V-34H200V0Z" fill="#4A4763"/><path d="M156 -28V-86Q156 -112 184 -112T212 -86V-28Z" fill="{c3}"/><path d="M194 -28V-111Q212 -108 212 -86V-28Z" fill="{c3-}"/><path d="M168 -84H200" stroke="#5A2D3E" stroke-width="7" stroke-linecap="round"/><path d="M172 -66H196V-48H172Z" fill="#FFFFFF"/><path d="M173 -65L184 -56L195 -65" stroke="{c3-}" stroke-width="3" fill="none"/>
""" + _bush(-190, .6), shadow=1, c="#FBE7B8", c2="blue", c3="red", desc="pochta: konvert belgisi va pochta qutisi")

prop("library", 480, 330, """
<path d="M-220 -24V-206H220V-24Z" fill="{c}"/><path d="M186 -206H220V-24H186Z" fill="{c-}"/><path d="M-232 -222H232V-202H-232Z" fill="{c2}"/><path d="M-232 -208H232V-202H-232Z" fill="{c2-}"/>
<path d="M-84 -24V-222H84V-24Z" fill="{c+}"/><path d="M56 -222H84V-24H56Z" fill="{c-}"/><path d="M-96 -236H96V-218H-96Z" fill="{c2}"/>
<path d="M0 -240C-22 -258 -56 -260 -84 -252V-314C-56 -322 -22 -318 0 -302C22 -318 56 -322 84 -314V-252C56 -260 22 -258 0 -240Z" fill="{c3}"/><path d="M0 -252C-22 -268 -50 -270 -76 -264V-318C-50 -326 -20 -322 0 -306Z" fill="#FFFFFF"/><path d="M0 -252C22 -268 50 -270 76 -264V-318C50 -326 20 -322 0 -306Z" fill="#E7E4F2"/><path d="M-60 -304Q-36 -306 -16 -296M-60 -288Q-36 -290 -16 -280M16 -296Q36 -306 60 -304M16 -280Q36 -290 60 -288" stroke="#A9A9BD" stroke-width="4" stroke-linecap="round" fill="none"/>
""" + _path("".join(_arch(x, -180, 100, 142) for x in (-204, 104)), "{c2}") + _path("".join(_arch(x, -172, 84, 134) for x in (-196, 112)), "#FFE9B0") + _path("M-196 -92H-112V-86H-196ZM112 -92H196V-86H112ZM-196 -44H-112V-38H-196ZM112 -44H196V-38H112Z", "#9A6244") + """
<path d="M-190 -92v-34h9v34ZM-156 -92v-30h9v30ZM-134 -92v-36h9v36ZM-178 -44v-32h9v32ZM-146 -44v-34h9v34ZM118 -92v-32h9v32ZM152 -92v-36h9v36ZM176 -92v-30h9v30ZM130 -44v-34h9v34ZM166 -44v-30h9v30Z" fill="#E8596A"/><path d="M-179 -92v-28h9v28ZM-145 -92v-36h9v36ZM-190 -44v-30h9v30ZM-134 -44v-28h9v28ZM129 -92v-38h9v38ZM163 -92v-28h9v28ZM118 -44v-28h9v28ZM154 -44v-34h9v34ZM178 -44v-34h9v34Z" fill="#5B8DEF"/><path d="M-168 -92v-38h9v38ZM-166 -44v-26h9v26ZM-124 -44v-32h9v32ZM140 -92v-30h9v30ZM142 -44v-26h9v26Z" fill="#46AB79"/>
<path d="M-46 -24V-138C-46 -186 46 -186 46 -138V-24Z" fill="{c2}"/><path d="M-36 -24V-132H36V-24Z" fill="#7A4D33"/><path d="M-36 -138C-34 -170 34 -170 36 -138Z" fill="#FFE9B0"/><path d="M0 -24V-138M-24 -116H-10V-72H-24ZM10 -116H24V-72H10Z" stroke="#5B3A2E" stroke-width="4" fill="#A9D8F2"/><circle cx="-7" cy="-56" r="4" fill="#F2B632"/><circle cx="7" cy="-56" r="4" fill="#F2B632"/>
""" + _steps(232, 3, 8, 12), shadow=1, c="#E9C9A0", c2="#8E5A4B", c3="teal", desc="kutubxona: ochiq kitob belgisi, derazada kitob javonlari")

prop("museum", 500, 330, """
<path d="M-228 -24V-170H228V-24Z" fill="{c}"/><path d="M194 -170H228V-24H194Z" fill="{c-}"/><path d="M-238 -184H238V-166H-238Z" fill="{c++}"/>
<path d="M-116 -24V-206H116V-24Z" fill="{c--}"/><path d="M-26 -24V-140H26V-24Z" fill="#4B3442"/><path d="M-20 -24V-134H20V-24Z" fill="#FFE9B0"/><path d="M-10 -24V-44H10V-24Z" fill="#CFC9DD"/><path d="M-5 -44C-18 -56 -14 -74 -6 -78V-88H6V-78C14 -74 18 -56 5 -44Z" fill="{c2}"/><path d="M-12 -64H12" stroke="#FFF1D6" stroke-width="4"/>
""" + _cols([-104, -56, 56, 104], -202, -24, 24) + """
<path d="M-134 -222H134V-200H-134Z" fill="{c++}"/><path d="M-134 -206H134V-200H-134Z" fill="{c-}"/>
""" + _pediment(140, -222, 96) + """
<path d="M-15 -234H15V-240H-15ZM-24 -292H24V-284H-24Z" fill="{c--}"/><path d="M-18 -284H18V-240H-18Z" fill="{c-}"/><path d="M-10 -282V-242M0 -282V-242M10 -282V-242" stroke="{c--}" stroke-width="4"/>
<path d="M-206 -154H-140V-46L-173 -60L-206 -46ZM140 -154H206V-46L173 -60L140 -46Z" fill="{c2}"/><path d="M-212 -158H-134M134 -158H212" stroke="#7A4D33" stroke-width="6" stroke-linecap="round"/><path d="M173 -154H206V-46L173 -60ZM-173 -154H-140V-46L-173 -60Z" fill="{c2-}"/>
<path d="M-194 -138H-152V-92H-194Z" fill="#F2B632"/><path d="M-189 -133H-157V-97H-189Z" fill="#CDEBFA"/><path d="M-189 -97L-178 -114L-170 -104L-164 -110L-157 -97Z" fill="#46AB79"/><circle cx="-165" cy="-124" r="4" fill="#FFB347"/>
<path d="M156 -92C150 -108 158 -114 168 -116V-126H178V-116C188 -114 196 -108 190 -92Q173 -82 156 -92Z" fill="#FFF1D6"/><path d="M157 -102H189" stroke="#F2B632" stroke-width="5"/>
""" + _steps(240, 3, 8, 14), shadow=1, c="#E8DCC6", c2="#B4524F", desc="muzey: ustunlar, rasm va ko'za tushirilgan bayroqlar")

prop("theatre", 448, 318, """
<path d="M-206 -18V-220H206V-18Z" fill="{c}"/><path d="M174 -220H206V-18H174Z" fill="{c-}"/><path d="M-218 -236H218V-216H-218Z" fill="{c+}"/><path d="M-218 -222H218V-216H-218Z" fill="{c-}"/>
<path d="M-120 -236C-110 -290 -60 -312 0 -314C60 -312 110 -290 120 -236Z" fill="{c+}"/><path d="M120 -236C110 -290 60 -312 0 -314C50 -300 82 -276 86 -236Z" fill="{c-}"/>
<path d="M-62 -296C-44 -290 -24 -292 -8 -300C0 -270 -12 -240 -34 -236C-56 -242 -68 -268 -62 -296Z" fill="#FFFFFF"/><path d="M-50 -276Q-45 -282 -39 -277M-28 -279Q-22 -284 -17 -280" stroke="#4A4763" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M-48 -262Q-32 -256 -18 -264Q-22 -246 -33 -246T-48 -262Z" fill="{c2}"/>
<path d="M4 -288C20 -280 42 -278 60 -284C64 -254 50 -228 28 -226C8 -232 -2 -258 4 -288Z" fill="#F2B632"/><path d="M14 -264Q20 -270 27 -265M37 -265Q44 -270 49 -266" stroke="#4A4763" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M18 -242Q30 -256 44 -244" stroke="#4A4763" stroke-width="5" stroke-linecap="round" fill="none"/>
""" + _path("".join(_arch(x, -194, 72, 176) for x in (-190, -90, 18, 118)), "{c--}") + """
<path d="M-184 -18V-158C-184 -196 -124 -196 -124 -158V-18ZM124 -18V-158C124 -196 184 -196 184 -158V-18Z" fill="#FFE9B0"/><path d="M-84 -18V-158C-84 -196 -24 -196 -24 -158V-18ZM24 -18V-158C24 -196 84 -196 84 -158V-18Z" fill="#FFE9B0"/>
""" + _path("".join(f"M{x} -18V-158C{x} -178 {x + 14} -186 {x + 30} -187C{x + 28} -130 {x + 18} -96 {x + 6} -84Q{x + 14} -50 {x + 14} -18ZM{x + 60} -18V-158C{x + 60} -178 {x + 46} -186 {x + 30} -187C{x + 32} -130 {x + 42} -96 {x + 54} -84Q{x + 46} -50 {x + 46} -18Z" for x in (-184, -84, 24, 124)), "{c2}") + _path("".join(_r(x, -86, 9, 7) + _r(x + 51, -86, 9, 7) for x in (-184, -84, 24, 124)), "#F2B632") + _cols([-204, -104, 0, 104, 204], -216, -18, 18) + _steps(222, 2, 9, 12), shadow=1, c="#EFD3AE", c2="red", desc="teatr: niqoblar belgisi, qizil pardalar")

prop("prison", 500, 330, """
<path d="M-176 0V-212H176V0Z" fill="{c}"/><path d="M144 -212H176V0H144Z" fill="{c-}"/><path d="M-186 -224H186V-206H-186Z" fill="{c-}"/>
""" + _path(_grid(-154, -182, 40, 36, 6, 2, 52, 62), "{c+}") + _path(_grid(-149, -177, 30, 26, 6, 2, 52, 62), "#3E3956") + _path(_grid(-142, -177, 4, 26, 6, 2, 52, 62) + _grid(-132, -177, 4, 26, 6, 2, 52, 62), "#A9A9BD") + """
<path d="M-240 0V-78H240V0Z" fill="{c+}"/><path d="M-240 -78H240V-68H-240Z" fill="{c++}"/><path d="M-216 -44H-168M-190 -22H-130M-120 -50H-76M96 -46H140M120 -20H176" stroke="{c-}" stroke-width="5" stroke-linecap="round"/>
<path d="M-180 -88q8 -14 16 0t16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0 16 0" stroke="#6E6B87" stroke-width="4" fill="none"/>
<path d="M-242 0L-234 -230H-180L-172 0ZM172 0L180 -230H234L242 0Z" fill="{c}"/><path d="M-196 -230H-180L-172 0H-196ZM218 -230H234L242 0H218Z" fill="{c-}"/><path d="M-248 -238H-166V-224H-248ZM166 -238H248V-224H166Z" fill="{c--}"/>
<path d="M-236 -284H-178V-238H-236ZM178 -284H236V-238H178Z" fill="#8FC3E6"/><path d="M-236 -238V-284M-207 -238V-284M-178 -238V-284M178 -238V-284M207 -238V-284M236 -238V-284" stroke="{c--}" stroke-width="5"/><path d="M-250 -282L-207 -316L-164 -282ZM164 -282L207 -316L250 -282Z" fill="{c2}"/><path d="M-207 -316L-164 -282H-190ZM207 -316L250 -282H224Z" fill="{c2-}"/>
<path d="M-54 0V-100H54V0Z" fill="{c--}"/><path d="M-42 0V-88H42V0Z" fill="#4A4763"/><path d="M-28 -4V-84M-14 -4V-84M0 -4V-84M14 -4V-84M28 -4V-84M-42 -46H42" stroke="#A9A9BD" stroke-width="5"/><path d="M-9 -54H9V-36H-9Z" fill="#F2B632"/>
""", shadow=1, c="#A7A3BC", c2="#5B5678", desc="qamoqxona: panjarali derazalar, qo'riqchi minoralari")

prop("station", 540, 330, """
<path d="M-256 -14V-150H256V-14Z" fill="{c}"/><path d="M224 -150H256V-14H224Z" fill="{c-}"/><path d="M-268 -164H268V-146H-268Z" fill="{c2}"/><path d="M-268 -152H268V-146H-268Z" fill="{c2-}"/>
<path d="M-124 -14V-180C-124 -258 -70 -300 0 -300C70 -300 124 -258 124 -180V-14Z" fill="{c+}"/><path d="M124 -14V-180C124 -258 70 -300 0 -300C60 -288 98 -250 98 -180V-14Z" fill="{c-}"/>
<path d="M-132 -180C-132 -262 -74 -306 0 -306C74 -306 132 -262 132 -180" stroke="{c2}" stroke-width="16" stroke-linecap="round" fill="none"/>
<path d="M-88 -96V-170C-88 -224 -50 -250 0 -250C50 -250 88 -224 88 -170V-96Z" fill="#A9D8F2"/><path d="M-88 -130V-170C-88 -224 -50 -250 -20 -249Z" fill="#FFFFFF" opacity=".4"/><path d="M-52 -96V-236M-18 -96V-250M18 -96V-250M52 -96V-236M-88 -134H88M-88 -172H88" stroke="#FFFFFF" stroke-width="5"/><path d="M-88 -96V-170C-88 -224 -50 -250 0 -250C50 -250 88 -224 88 -170V-96Z" stroke="#FFFFFF" stroke-width="7" fill="none"/>
<circle cx="0" cy="-282" r="35" fill="{c2-}"/><circle cx="0" cy="-282" r="28" fill="#FFFFFF"/><path d="M0 -300V-282L13 -274" stroke="#4A4763" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-104 -84H104V-70H-104Z" fill="{c2}"/><path d="M-76 -14V-70H-30V-14ZM-20 -14V-70H20V-14ZM30 -14V-70H76V-14Z" fill="#7A6A8E"/><path d="M-53 -14V-70M0 -14V-70M53 -14V-70" stroke="#FFFFFF" stroke-width="4"/>
""" + _arches([(-236, -122), (-192, -122), (-148, -122), (206, -122)], 28, 74, frame="{c++}", f=4) + """
<path d="M-270 -14H270V-6H-270Z" fill="#CFC9DD"/>
<path d="M112 -6V-104Q112 -134 142 -134H168Q198 -134 198 -104V-6Z" fill="{c3}"/><path d="M174 -6V-134Q198 -132 198 -104V-6Z" fill="{c3-}"/><path d="M122 -98Q122 -122 146 -122H164Q188 -122 188 -98V-78H122Z" fill="#CDEBFA"/><path d="M155 -122V-78" stroke="{c3-}" stroke-width="4"/><path d="M112 -60H198V-50H112Z" fill="#FFFFFF"/><circle cx="128" cy="-34" r="7" fill="#FFE39A"/><circle cx="182" cy="-34" r="7" fill="#FFE39A"/><path d="M118 -20H192L200 -4H110Z" fill="#4A4763"/>
<path d="M-270 -6H270V0H-270Z" fill="#8D8AA3"/><path d="M-250 -3H262" stroke="#5B5678" stroke-width="6" stroke-dasharray="12 16"/>
""", shadow=1, c="#F1C48E", c2="#6D8FB8", c3="red", desc="temir yo'l vokzali: soat, shisha arka, poyezd")

prop("gas-station", 500, 290, """
<path d="M-20 0V-150H210V0Z" fill="{c2}"/><path d="M184 -150H210V0H184Z" fill="{c2-}"/><path d="M-28 -162H218V-146H-28Z" fill="{c}"/>
<path d="M0 -122H92V-36H0Z" fill="#FFFFFF"/><path d="M6 -116H86V-42H6Z" fill="#CDEBFA"/><path d="M6 -70H86V-64H6Z" fill="#C98F62"/><path d="M14 -70v-20h14v20ZM52 -70v-26h12v26ZM14 -42v-14h20v14Z" fill="#E8596A"/><path d="M34 -70v-28h12v28ZM68 -70v-18h14v18ZM44 -42v-16h18v16Z" fill="#46AB79"/>
<path d="M112 0V-116H168V0Z" fill="#FFFFFF"/><path d="M118 0V-110H162V0Z" fill="#8FC3E6"/><path d="M118 -110h32l-32 56Z" fill="#FFFFFF" opacity=".5"/>
<path d="M-204 -12V-220H-182V-12ZM98 -12V-220H120V-12Z" fill="#E7E4F2"/><path d="M-190 -12V-220H-182V-12ZM112 -12V-220H120V-12Z" fill="#B9B7CB"/>
<path d="M-242 -262H158V-208H-242Z" fill="{c}"/><path d="M122 -262H158V-208H122Z" fill="{c-}"/><path d="M-242 -218H158V-208H-242Z" fill="#FFFFFF"/><path d="M-242 -262H158V-254H-242Z" fill="{c+}"/>
<circle cx="-42" cy="-240" r="42" fill="#FFFFFF"/><path d="M-42 -270C-34 -256 -20 -246 -20 -232C-20 -204 -64 -204 -64 -232C-64 -246 -50 -256 -42 -270Z" fill="{c}"/><path d="M-54 -232Q-54 -222 -46 -218" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-216 -14H-10V0H-216Z" fill="#CFC9DD"/>
<path d="M-168 -14V-118Q-168 -126 -160 -126H-120Q-112 -126 -112 -118V-14ZM-86 -14V-118Q-86 -126 -78 -126H-38Q-30 -126 -30 -118V-14Z" fill="{c}"/><path d="M-126 -14V-126H-120Q-112 -126 -112 -118V-14ZM-44 -14V-126H-38Q-30 -126 -30 -118V-14Z" fill="{c-}"/>
<path d="M-160 -116H-120V-84H-160ZM-78 -116H-38V-84H-78Z" fill="#33417E"/><path d="M-154 -106H-128M-154 -95H-138M-72 -106H-46M-72 -95H-56" stroke="#A3D5B3" stroke-width="4" stroke-linecap="round"/><path d="M-158 -74H-122V-24H-158ZM-76 -74H-40V-24H-76Z" fill="#FFFFFF"/>
<path d="M-112 -94H-102V-46Q-102 -34 -112 -34M-30 -94H-20V-46Q-20 -34 -30 -34" stroke="#35314F" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M-116 -104h14v16h-14ZM-34 -104h14v16h-14Z" fill="#35314F"/>
""", shadow=1, c="coral", c2="#F1EEF8", desc="benzin quyish shoxobchasi")

prop("factory", 520, 360, """
<path d="M108 -270C80 -280 92 -312 118 -306C122 -334 162 -338 170 -314C186 -330 222 -324 220 -300C246 -296 244 -266 218 -268C200 -250 176 -262 168 -264C150 -252 122 -254 108 -270Z" fill="#D5D1E4"/><path d="M190 -330C184 -352 214 -362 224 -346C244 -352 254 -330 238 -322C228 -310 200 -312 190 -330Z" fill="#E4E1EF"/>
<path d="M100 -110L108 -256H140L148 -110ZM170 -110L178 -234H210L218 -110Z" fill="{c3}"/><path d="M128 -110V-256H140L148 -110ZM198 -110V-234H210L218 -110Z" fill="{c3-}"/><path d="M107 -238H141L142 -216H106ZM177 -218H211L212 -196H176Z" fill="{c2}"/><path d="M102 -264H146V-252H102ZM172 -242H216V-230H172Z" fill="{c3--}"/>
<path d="M-244 0V-196L-164 -140V-196L-84 -140V-196L-4 -140V-196L76 -140H246V0Z" fill="{c}"/><path d="M214 -140H246V0H214Z" fill="{c-}"/>
<path d="M-250 -200L-164 -140V-150L-244 -206ZM-170 -200L-84 -140V-150L-164 -206ZM-90 -200L-4 -140V-150L-84 -206ZM-10 -200L76 -140V-150L-4 -206Z" fill="{c--}"/><path d="M76 -148H254V-134H76Z" fill="{c--}"/>
<path d="M-234 -140V-174L-186 -140ZM-154 -140V-174L-106 -140ZM-74 -140V-174L-26 -140ZM6 -140V-174L54 -140Z" fill="#A9D8F2"/>
""" + _wins([(x, -108) for x in (-226, -170, -114, 106, 158)], 38, 34, frame="{c+}", f=4) + """
<path d="M-60 0V-112H76V0Z" fill="{c+}"/><path d="M-50 0V-102H66V0Z" fill="#8D8AA3"/><path d="M-50 -82H66M-50 -62H66" stroke="#6E6B87" stroke-width="5"/><path d="M-50 0V-44H66V0Z" fill="#4A4763"/><path d="M-34 0V-34H-2V0ZM6 0V-26H34V0Z" fill="#C98F62"/><path d="M-34 -20H-2M6 -14H34" stroke="#DDAA7D" stroke-width="5"/>
<path d="M-244 -50H-60V-40H-244ZM76 -50H246V-40H76Z" fill="{c2}"/><path d="M-222 0V-26H-196V0ZM-190 0V-26H-164V0ZM-206 -26V-50H-180V-26Z" fill="#5B8DEF"/><path d="M118 0V-32H150V0Z" fill="#46AB79"/><path d="M118 -24H150M118 -10H150" stroke="#37906B" stroke-width="4"/>
""", shadow=1, c="#C98A78", c2="amber", c3="#B9B4CC", desc="zavod: arrasimon tom, tutunli mo'rilar")

prop("power-plant", 540, 370, """
<path d="M-214 -262C-244 -272 -232 -310 -204 -304C-206 -340 -152 -350 -144 -320C-122 -334 -94 -312 -110 -288C-104 -266 -132 -254 -148 -264C-168 -248 -196 -248 -214 -262Z" fill="#FFFFFF"/><path d="M-66 -284C-96 -292 -86 -330 -58 -324C-60 -362 2 -376 14 -342C38 -352 64 -330 48 -306C52 -284 22 -276 6 -284C-14 -270 -46 -272 -66 -284Z" fill="#FFFFFF"/><path d="M-110 -288C-104 -266 -132 -254 -148 -264C-130 -268 -118 -276 -110 -288ZM48 -306C52 -284 22 -276 6 -284C24 -286 38 -294 48 -306Z" fill="#DCDAEA"/>
<path d="M-250 0C-222 -70 -214 -160 -226 -252H-104C-116 -160 -108 -70 -80 0Z" fill="{c}"/><path d="M-80 0C-108 -70 -116 -160 -104 -252H-140C-148 -160 -140 -70 -120 0Z" fill="{c-}"/><ellipse cx="-165" cy="-252" rx="61" ry="11" fill="{c--}"/>
<path d="M-104 0C-74 -78 -66 -180 -80 -276H56C42 -180 50 -78 80 0Z" fill="{c}"/><path d="M80 0C50 -78 42 -180 56 -276H18C8 -180 16 -78 38 0Z" fill="{c-}"/><ellipse cx="-12" cy="-276" rx="68" ry="12" fill="{c--}"/>
<path d="M-219 -214H-111L-113 -194H-217ZM-74 -234H50L48 -212H-72Z" fill="{c2}"/><path d="M-202 -150C-200 -110 -206 -70 -216 -40M-52 -170C-50 -120 -58 -70 -70 -36" stroke="{c+}" stroke-width="9" stroke-linecap="round" fill="none"/>
<path d="M62 0V-104H256V0Z" fill="{c3}"/><path d="M226 -104H256V0H226Z" fill="{c3-}"/><path d="M54 -118H264V-100H54Z" fill="{c3--}"/>""" + _path(_grid(80, -84, 24, 26, 4, 1, 36, 0), GLASS) + """
<path d="M146 0V-44H186V0Z" fill="#4A4763"/><path d="M88 -44H124V-8H88Z" fill="#FFD25E"/><path d="M109 -41L95 -23H105L101 -11L117 -29H107Z" fill="#4A4763"/>
<path d="M196 -118L214 -262H224L242 -118M200 -150H238M204 -184H234M208 -218H230M202 -150L234 -184L208 -218M238 -150L204 -184L230 -218M184 -238H254M192 -204H246" stroke="#6E6B87" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M188 -236V-226M250 -236V-226M196 -202V-192M242 -202V-192" stroke="#E8596A" stroke-width="6" stroke-linecap="round"/>
""", shadow=1, c="#D3CEDF", c2="coral", c3="#8FA9CF", desc="elektr stansiyasi: sovitish minoralari")

prop("dam", 540, 290, """
<path d="M-270 0V-226C-240 -262 -206 -252 -186 -228L-128 -200V0ZM270 0V-238C238 -272 204 -254 184 -226L128 -200V0Z" fill="#6FA678"/><path d="M-270 0V-150C-236 -176 -200 -150 -160 -110L-120 0ZM270 0V-160C232 -180 200 -150 164 -112L120 0Z" fill="#9C8A86"/><path d="M-270 0V-90C-240 -100 -216 -70 -196 0ZM270 0V-100C246 -104 222 -70 204 0Z" fill="#84747A"/>
<path d="M-184 -232H184V-190H-184Z" fill="{c2}"/><path d="M-150 -218H-100M-60 -210H-10M30 -220H90M116 -210H146" stroke="{c2++}" stroke-width="5" stroke-linecap="round"/>
<path d="M-196 -196H196L150 -24H-150Z" fill="{c}"/><path d="M150 -196H196L150 -24H112Z" fill="{c-}"/><path d="M-184 -152H184M-172 -108H172M-161 -66H161" stroke="{c-}" stroke-width="4"/>
<path d="M-204 -212H204V-190H-204Z" fill="{c+}"/><path d="M-204 -196H204V-190H-204Z" fill="{c--}"/><path d="M-196 -224H196M-190 -212V-224M-150 -212V-224M-110 -212V-224M-70 -212V-224M-30 -212V-224M10 -212V-224M50 -212V-224M90 -212V-224M130 -212V-224M170 -212V-224" stroke="{c--}" stroke-width="4" stroke-linecap="round"/>
<path d="M-96 -166H-48V-18H-104ZM-24 -166H24V-18H-24ZM48 -166H96L104 -18H48Z" fill="{c--}"/><path d="M-90 -152H-54V-14H-98ZM-18 -152H18V-14H-18ZM54 -152H90L98 -14H54Z" fill="#FFFFFF"/><path d="M-80 -140L-84 -30M-66 -146L-68 -40M-6 -140V-30M8 -146V-40M66 -146L70 -40M80 -140L84 -30" stroke="{c2+}" stroke-width="5" stroke-linecap="round"/>
<path d="M-206 0Q-190 -26 -150 -24H150Q190 -26 206 0Z" fill="{c2}"/><path d="M-118 -10C-122 -28 -98 -36 -86 -26C-74 -38 -52 -34 -46 -20C-34 -36 -14 -36 -4 -26C8 -38 32 -36 40 -22C52 -36 72 -36 82 -26C96 -36 122 -28 118 -10Z" fill="#FFFFFF"/>
<path d="M-250 -240L-236 -274L-222 -240ZM-226 -238L-210 -280L-194 -232ZM206 -246L222 -288L238 -246ZM232 -250L246 -282L260 -248Z" fill="#2F7D5B"/>
""", shadow=1, c="#C9C4D8", c2="#4FA3DB", desc="to'g'on: suv ombori va sharshara oqimi")

prop("oil-rig", 436, 402, """
<path d="M-112 -40V-150M112 -40V-150M-40 -40V-150M40 -40V-150" stroke="{c-}" stroke-width="20"/><path d="M-112 -140L-40 -60M-40 -140L-112 -60M112 -140L40 -60M40 -140L112 -60M-40 -140L40 -60M40 -140L-40 -60" stroke="{c--}" stroke-width="6"/>
<path d="M-156 -186H156V-148H-156Z" fill="{c}"/><path d="M120 -186H156V-148H120Z" fill="{c-}"/><path d="M-166 -194H166V-180H-166Z" fill="#6E6B87"/><path d="M-140 -166H-100M-80 -166H-40M-20 -166H20M40 -166H80" stroke="{c+}" stroke-width="7" stroke-linecap="round"/>
<path d="M-54 -194L-18 -384H18L54 -194" stroke="{c2}" stroke-width="9" stroke-linejoin="round" fill="none"/><path d="M-46 -236H46M-38 -278H38M-30 -320H30M-22 -356H22M-50 -214L38 -278L-30 -320L22 -356M50 -214L-38 -278L30 -320L-22 -356" stroke="{c2-}" stroke-width="5" fill="none"/><path d="M-26 -398H26V-380H-26Z" fill="{c2--}"/><path d="M0 -380V-194" stroke="#4A4763" stroke-width="6"/>
<path d="M-148 -194V-262H-74V-194Z" fill="#FFFFFF"/><path d="M-92 -262H-74V-194H-92Z" fill="#DCDAEA"/>""" + _path(_grid(-140, -252, 14, 14, 3, 2, 17, 26), "#5B8DEF") + """
<path d="M-178 -272H-92V-262H-178Z" fill="#6E6B87"/><path d="M-168 -276H-104" stroke="#46AB79" stroke-width="6" stroke-linecap="round"/>
<path d="M84 -194V-236H140V-194Z" fill="{c3}"/><path d="M124 -236H140V-194H124Z" fill="{c3-}"/><path d="M104 -236V-262L170 -330M104 -262L88 -244M170 -330V-250" stroke="{c3-}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M164 -252H176V-240H164Z" fill="#4A4763"/>
<path d="M156 -180L196 -226" stroke="#6E6B87" stroke-width="8" stroke-linecap="round"/>""" + _flame(198, -226, .75) + """
<path d="M-204 0V-44Q-190 -58 -170 -46T-136 -46T-102 -46T-68 -46T-34 -46T0 -46T34 -46T68 -46T102 -46T136 -46T170 -46T204 -44V0Z" fill="#4FA3DB"/><path d="M-204 0V-20Q-180 -32 -156 -22T-108 -22T-60 -22T-12 -22T36 -22T84 -22T132 -22T180 -22L204 -20V0Z" fill="#3B87C0"/><path d="M-150 -34H-128M-20 -36H8M96 -34H124" stroke="#CDEBFA" stroke-width="5" stroke-linecap="round"/>
""", c="amber", c2="red", c3="teal", desc="dengizdagi neft platformasi, suvi bilan")

prop("airport-tower", 260, 450, """
<path d="M0 -416V-446M-26 -408V-430" stroke="#8D8AA3" stroke-width="5" stroke-linecap="round"/><circle cx="0" cy="-444" r="5" fill="#E8596A"/><path d="M14 -418C22 -446 50 -440 52 -426Z" fill="#CFD2E0"/><path d="M34 -424V-410" stroke="#8D8AA3" stroke-width="5"/>
<path d="M-34 0L-24 -300H24L34 0Z" fill="{c}"/><path d="M8 -300H24L34 0H12Z" fill="{c-}"/><path d="M-14 -284V-40" stroke="{c-}" stroke-width="5" stroke-linecap="round" stroke-dasharray="16 18"/>
<path d="M-28 -286L-62 -326H62L28 -286Z" fill="{c-}"/><path d="M-72 -342H72V-324H-72Z" fill="{c2}"/><path d="M40 -342H72V-324H40Z" fill="{c2-}"/>
<path d="M-64 -342L-82 -396H82L64 -342Z" fill="#8FC3E6"/><path d="M-60 -346L-74 -392H-36L-46 -346Z" fill="#FFFFFF" opacity=".45"/><path d="M-36 -342L-44 -396M0 -342V-396M36 -342L44 -396" stroke="#FFFFFF" stroke-width="5"/>
<path d="M-94 -412H94V-394H-94Z" fill="{c+}"/><path d="M50 -412H94V-394H50Z" fill="{c-}"/><path d="M-50 -422H50V-410H-50Z" fill="{c2}"/>
<path d="M-124 0V-74H124V0Z" fill="{c+}"/><path d="M96 -74H124V0H96Z" fill="{c-}"/><path d="M-130 -84H130V-70H-130Z" fill="{c2}"/><path d="M-108 -56H-34V-20H-108ZM34 -56H108V-20H34Z" fill="#A9D8F2"/><path d="M-84 -56V-20M-58 -56V-20M58 -56V-20M84 -56V-20" stroke="#FFFFFF" stroke-width="4"/><path d="M-18 0V-56H18V0Z" fill="#6E8FC9"/><path d="M0 0V-56" stroke="#FFFFFF" stroke-width="4"/>
""", shadow=1, c="#D5D9EA", c2="blue", desc="aeroport dispetcherlik minorasi")


# --- diniy va tarixiy binolar ----------------------------------------------------------------------------------

prop("church", 320, 440, """
<path d="M-140 0V-128L0 -218L140 -128V0Z" fill="{c}"/><path d="M140 0V-128L104 -152V0Z" fill="{c-}"/><path d="M-152 -118L-40 -190M40 -190L152 -118" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>
<path d="M-54 0V-270H54V0Z" fill="{c+}"/><path d="M28 -270H54V0H28Z" fill="{c-}"/><path d="M-62 -200H62V-190H-62Z" fill="{c-}"/>
<path d="M-66 -264L0 -392L66 -264Z" fill="{c2}"/><path d="M0 -392L66 -264H22Z" fill="{c2-}"/><path d="M-70 -272H70V-260H-70Z" fill="{c2--}"/>
<path d="M0 -386V-436M-16 -420H16" stroke="#F2B632" stroke-width="8" stroke-linecap="round"/>
<path d="M-22 -206V-232C-22 -258 22 -258 22 -232V-206Z" fill="#5A4A66"/><path d="M-12 -210C-10 -236 10 -236 12 -210Z" fill="#F2B632"/><circle cx="0" cy="-208" r="4" fill="#D9952B"/>
<circle cx="0" cy="-146" r="27" fill="#FFFFFF"/><circle cx="0" cy="-146" r="21" fill="#8FA3FF"/><path d="M0 -167A21 21 0 0 1 21 -146H0ZM0 -125A21 21 0 0 1 -21 -146H0Z" fill="#F59CBB"/><circle cx="0" cy="-146" r="7" fill="#FFD25E"/><path d="M0 -167V-125M-21 -146H21" stroke="#FFFFFF" stroke-width="3"/>
<path d="M-32 0V-66C-32 -106 32 -106 32 -66V0Z" fill="#FFFFFF"/><path d="M-25 0V-64C-25 -96 25 -96 25 -64V0Z" fill="#8A5A3F"/><path d="M0 0V-88M-14 -4V-80M14 -4V-80" stroke="#6B4231" stroke-width="3"/><path d="M-6 -42V-32M6 -42V-32" stroke="#F2B632" stroke-width="4" stroke-linecap="round"/>
<path d="M-112 -30V-84C-112 -106 -80 -106 -80 -84V-30ZM80 -30V-84C80 -106 112 -106 112 -84V-30Z" fill="#8FA3FF" stroke="#FFFFFF" stroke-width="5"/><path d="M-112 -52H-80V-30H-112ZM80 -52H112V-30H80Z" fill="#F59CBB"/><path d="M-96 -98V-30M96 -98V-30M-112 -54H-80M80 -54H112" stroke="#FFFFFF" stroke-width="3"/>
<path d="M-44 -8H44V0H-44Z" fill="#CFC9DD"/>
""" + _bush(-128, .7) + _bush(126, .75), shadow=1, c="ivory", c2="#7A86B8", desc="cherkov: qo'ng'iroqxona va xoch")

prop("mosque", 480, 420, """
<path d="M0 -384V-406" stroke="#F2B632" stroke-width="5" stroke-linecap="round"/><path d="M6 -418A9 9 0 1 0 6 -402A11 11 0 0 1 6 -418Z" fill="#F2B632"/>
<path d="M-70 -236H70V-290H-70Z" fill="{c}"/><path d="M40 -290H70V-236H40Z" fill="{c-}"/><path d="M-62 -282L-50 -268L-38 -282L-26 -268L-14 -282L-2 -268L10 -282L22 -268L34 -282L46 -268L58 -282" stroke="{c2}" stroke-width="6" stroke-linejoin="round" fill="none"/>
<path d="M-74 -290C-98 -338 -44 -364 0 -390C44 -364 98 -338 74 -290Z" fill="{c2}"/><path d="M74 -290C98 -338 44 -364 0 -390C34 -350 48 -326 42 -290Z" fill="{c2-}"/><path d="M-52 -292C-66 -334 -26 -362 -4 -384M-26 -292C-34 -334 -12 -362 -2 -384M0 -292V-384M26 -292C34 -334 12 -362 2 -384M52 -292C66 -334 26 -362 4 -384" stroke="{c2--}" stroke-width="4" fill="none" opacity=".6"/><path d="M-70 -308C-72 -328 -58 -342 -46 -350" stroke="{c2++}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M-80 -296H80V-284H-80Z" fill="{c3}"/>
<path d="M-186 0V-150H186V0Z" fill="{c}"/><path d="M156 -150H186V0H156Z" fill="{c-}"/><path d="M-192 -160H192V-142H-192Z" fill="{c2}"/><path d="M-192 -148H192V-142H-192Z" fill="{c3}"/>
<path d="M-176 0V-78Q-176 -104 -154 -118Q-132 -104 -132 -78V0ZM132 0V-78Q132 -104 154 -118Q176 -104 176 -78V0Z" fill="{c3}"/><path d="M-170 0V-76Q-170 -98 -154 -109Q-138 -98 -138 -76V0ZM138 0V-76Q138 -98 154 -109Q170 -98 170 -76V0Z" fill="{c-}"/><path d="M-164 0V-48H-144V0ZM144 0V-48H164V0Z" fill="#7A4D33"/>
<path d="M-108 0V-252H108V0Z" fill="{c3}"/><path d="M-100 0V-244H100V0Z" fill="{c2}"/><path d="M-78 0V-222H78V0Z" fill="{c}"/>
<path d="M-89 -10V-233H89V-10" stroke="{c3++}" stroke-width="7" stroke-dasharray="7 9" fill="none"/>
<path d="M-62 0V-124C-62 -166 -24 -178 0 -204C24 -178 62 -166 62 -124V0Z" fill="{c3}"/><path d="M-54 0V-122C-54 -158 -22 -170 0 -193C22 -170 54 -158 54 -122V0Z" fill="{c2--}"/><path d="M-54 -96L-36 -112L-18 -96L0 -112L18 -96L36 -112L54 -96M-46 -134L-28 -146L0 -132L28 -146L46 -134" stroke="{c2+}" stroke-width="5" stroke-linejoin="round" fill="none"/>
<path d="M-26 0V-66Q-22 -80 0 -90Q22 -80 26 -66V0Z" fill="#7A4D33"/><path d="M0 0V-88" stroke="#5B3A2E" stroke-width="4"/><path d="M-66 -196l12 -10 12 10 -12 10ZM42 -196l12 -10 12 10 -12 10Z" fill="{c3}"/>
<path d="M-232 0L-224 -306H-196L-188 0ZM188 0L196 -306H224L232 0Z" fill="{c}"/><path d="M-206 0V-306H-196L-188 0ZM214 0V-306H224L232 0Z" fill="{c-}"/>
<path d="M-226 -240H-194L-192 -196H-228ZM194 -240H226L228 -196H192ZM-230 -110H-190L-189 -72H-231ZM190 -110H230L231 -72H189Z" fill="{c2}"/><path d="M-224 -218L-217 -230L-210 -218L-203 -230L-196 -218M196 -218L203 -230L210 -218L217 -230L224 -218M-226 -91L-218 -103L-210 -91L-202 -103L-194 -91M194 -91L202 -103L210 -91L218 -103L226 -91" stroke="{c3++}" stroke-width="4" fill="none"/>
<path d="M-234 -318H-186V-302H-234ZM186 -318H234V-302H186Z" fill="{c3}"/><path d="M-226 -318C-228 -344 -216 -350 -210 -362C-204 -350 -192 -344 -194 -318ZM194 -318C192 -344 204 -350 210 -362C216 -350 228 -344 226 -318Z" fill="{c2}"/>
""", shadow=1, c="#E8C48E", c2="#2FA3B8", c3="#2F5FA8", desc="Samarqand uslubidagi masjid: moviy gumbaz, peshtoq, minoralar")

prop("temple", 420, 400, """
<path d="M0 -352V-392" stroke="#F2B632" stroke-width="7" stroke-linecap="round"/><path d="M-10 -362H10M-7 -374H7" stroke="#F2B632" stroke-width="6" stroke-linecap="round"/>
<path d="M-60 -250V-308H60V-250ZM-92 -140V-206H92V-140ZM-128 -24V-104H128V-24Z" fill="{c}"/><path d="M36 -250V-308H60V-250ZM62 -140V-206H92V-140ZM94 -24V-104H128V-24Z" fill="{c-}"/>
<path d="M-46 -286H46V-262H-46ZM-76 -182H76V-152H-76Z" fill="#FFE9B0"/><path d="M-46 -274H46M-23 -286V-262M0 -286V-262M23 -286V-262M-76 -167H76M-50 -182V-152M-25 -182V-152M0 -182V-152M25 -182V-152M50 -182V-152" stroke="{c-}" stroke-width="4"/>
""" + "".join(_path(f"M-{w} {y - 20}Q-{w - 34} {y - 12} -{t} {y - h}H{t}Q{w - 34} {y - 12} {w} {y - 20}Q{w - 4} {y + 8} {w - 26} {y + 8}H-{w - 26}Q-{w - 4} {y + 8} -{w} {y - 20}Z", "{c2}") + _path(f"M{t - 24} {y - h}H{t}Q{w - 34} {y - 12} {w} {y - 20}Q{w - 4} {y + 8} {w - 26} {y + 8}H{t - 6}Z", "{c2-}") + _path(f"M-{w - 26} {y}H{w - 26}V{y + 8}H-{w - 26}Z", "#F2B632") for w, y, t, h in ((122, -306, 14, 50), (164, -206, 58, 46), (204, -104, 90, 40))) + """
<path d="M-40 -342L-58 -318M-8 -346L-14 -318M-84 -240L-108 -214M-40 -240L-52 -214M4 -240V-214M-116 -136L-140 -112M-64 -136L-76 -112M-10 -136L-12 -112" stroke="{c2+}" stroke-width="4" stroke-linecap="round"/>
<path d="M-34 -24V-88H34V-24Z" fill="#5B3A2E"/><path d="M-28 -24V-82H-2V-24ZM2 -24V-82H28V-24Z" fill="#8A5A3F"/><circle cx="-7" cy="-52" r="4" fill="#F2B632"/><circle cx="7" cy="-52" r="4" fill="#F2B632"/>
<path d="M-124 -24V-96H-110V-24ZM-62 -24V-96H-48V-24ZM48 -24V-96H62V-24ZM110 -24V-96H124V-24Z" fill="{c--}"/><path d="M-100 -76H-70V-42H-100ZM70 -76H100V-42H70Z" fill="#FFE9B0"/><path d="M-85 -76V-42M-100 -59H-70M85 -76V-42M70 -59H100" stroke="{c-}" stroke-width="4"/>
<path d="M-158 -96V-86M158 -96V-86" stroke="#7A4D33" stroke-width="4"/><path d="M-168 -86H-148V-60H-168ZM148 -86H168V-60H148Z" fill="#FFB347" stroke="#D9545F" stroke-width="4"/>
""" + _steps(170, 3, 8, 14, "#E6E1EE", "#B9B3CC"), shadow=1, c="#D9545F", c2="#3E7F7A", desc="sharqona ibodatxona (pagoda), uch qavat tom")

prop("temple-greek", 460, 300, """
<path d="M-186 -30V-184H186V-30Z" fill="{c--}"/><path d="M-30 -30V-146H30V-30Z" fill="#3E3550"/>
""" + _cols([-172, -116, -60, 60, 116, 172], -188, -30, 28) + """
<path d="M-168 -178V-44M-112 -178V-44M-56 -178V-44M64 -178V-44M120 -178V-44M176 -178V-44" stroke="{c-}" stroke-width="3" opacity=".7"/>
<path d="M-202 -210H202V-184H-202Z" fill="{c}"/><path d="M-202 -190H202V-184H-202Z" fill="{c-}"/>""" + _path(_grid(-188, -206, 14, 12, 13, 1, 30, 0), "{c-}") + _pediment(212, -210, 88) + """
<circle cx="0" cy="-242" r="20" fill="{c-}"/><path d="M-72 -222Q-60 -240 -34 -238M72 -222Q60 -240 34 -238" stroke="{c-}" stroke-width="7" stroke-linecap="round" fill="none"/><path d="M0 -256L4 -246L14 -245L6 -239L9 -229L0 -235L-9 -229L-6 -239L-14 -245L-4 -246Z" fill="{c++}"/>
""" + _steps(226, 3, 10, 12), shadow=1, c="#E9DCC3", desc="qadimgi yunon ibodatxonasi, ustunlar")

prop("castle", 500, 430, """
<path d="M0 -384V-426M-196 -330V-368M196 -330V-368" stroke="#7A4D33" stroke-width="5" stroke-linecap="round"/><path d="M3 -424L42 -412L3 -398ZM-193 -366L-160 -355L-193 -342ZM199 -366L232 -355L199 -342Z" fill="{c3}"/>
<path d="M-84 -100V-296H84V-100Z" fill="{c}"/><path d="M52 -296H84V-100H52Z" fill="{c-}"/><path d="M-94 -290V-324H-68V-308H-46V-324H-14V-308H14V-324H46V-308H68V-324H94V-290Z" fill="{c+}"/><path d="M-94 -296H94V-288H-94Z" fill="{c-}"/>
<path d="M-32 -308V-340H32V-308Z" fill="{c}"/><path d="M-44 -336L0 -394L44 -336Z" fill="{c2}"/><path d="M0 -394L44 -336H14Z" fill="{c2-}"/>
<path d="M-170 0V-156H170V0Z" fill="{c}"/><path d="M-176 -150V-182H-148V-168H-126V-182H-96V-168H-74V-182H-44V-168H-22V-182H22V-168H44V-182H74V-168H96V-182H126V-168H148V-182H176V-150Z" fill="{c+}"/><path d="M-170 -154H170V-146H-170Z" fill="{c-}"/>
<path d="M-232 0V-246H-160V0ZM160 0V-246H232V0Z" fill="{c}"/><path d="M-182 -246H-160V0H-182ZM210 -246H232V0H210Z" fill="{c-}"/><path d="M-242 -258H-150V-240H-242ZM150 -258H242V-240H150Z" fill="{c+}"/><path d="M-248 -254L-196 -338L-144 -254ZM144 -254L196 -338L248 -254Z" fill="{c2}"/><path d="M-196 -338L-144 -254H-178ZM196 -338L248 -254H214Z" fill="{c2-}"/>
<path d="M-208 -178V-200C-208 -216 -186 -216 -186 -200V-178ZM186 -178V-200C186 -216 208 -216 208 -200V-178ZM-208 -98V-120C-208 -136 -186 -136 -186 -120V-98ZM186 -98V-120C186 -136 208 -136 208 -120V-98ZM-50 -214V-240C-50 -258 -26 -258 -26 -240V-214ZM26 -214V-240C26 -258 50 -258 50 -240V-214Z" fill="#4B4470"/>
<path d="M-222 -150h18M-206 -60h20M-222 -34h16M176 -66h20M200 -150h16M180 -28h18M-138 -110h20M-120 -56h22M96 -100h22M112 -44h20M-104 -128h16M78 -128h18M-66 -270h18M30 -196h20M-60 -196h16" stroke="{c-}" stroke-width="8" stroke-linecap="round"/>
<path d="M-58 0V-76C-58 -132 58 -132 58 -76V0Z" fill="{c--}"/><path d="M-46 0V-74C-46 -116 46 -116 46 -74V0Z" fill="#4B3442"/><path d="M-46 0V-74C-46 -116 46 -116 46 -74V0Z" fill="#9A6244"/><path d="M-30 -2V-98M-10 -2V-105M10 -2V-105M30 -2V-98M-46 -70H46M-46 -34H46" stroke="#6B4231" stroke-width="5"/>
""" + _bush(-122, .7) + _bush(120, .8), shadow=1, c="#C3BDD6", c2="blue", c3="red", desc="qal'a: minoralar, darvoza, bayroqlar")

prop("palace", 560, 380, """
<path d="M0 -346V-374M-222 -238V-258M222 -238V-258" stroke="#D9952B" stroke-width="6" stroke-linecap="round"/><circle cx="0" cy="-374" r="6" fill="#F2B632"/>
<path d="M-62 -210V-266H62V-210Z" fill="{c}"/><path d="M34 -266H62V-210H34Z" fill="{c-}"/>""" + _path("".join(_arch(x, -254, 18, 40) for x in (-49, -22, 5, 32)), "#8FC3E6") + """
<path d="M-66 -272C-92 -316 -38 -336 0 -352C38 -336 92 -316 66 -272Z" fill="{c3}"/><path d="M66 -272C92 -316 38 -336 0 -352C30 -324 40 -304 36 -272Z" fill="{c3-}"/><path d="M-62 -290C-64 -306 -46 -318 -34 -324" stroke="{c3++}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M-74 -278H74V-264H-74Z" fill="#FFFFFF"/>
<path d="M-262 -16V-160H262V-16Z" fill="{c}"/><path d="M-268 -174H268V-156H-268Z" fill="#FFFFFF"/><path d="M-268 -162H268V-156H-268Z" fill="{c-}"/>
<path d="M-264 -16V-186H-180V-16ZM180 -16V-186H264V-16Z" fill="{c+}"/><path d="M-200 -186H-180V-16H-200ZM240 -186H264V-16H240Z" fill="{c-}"/><path d="M-272 -198H-172V-182H-272ZM172 -198H272V-182H172Z" fill="#FFFFFF"/><path d="M-262 -198C-268 -226 -240 -236 -222 -244C-204 -236 -176 -226 -182 -198ZM182 -198C176 -226 204 -236 222 -244C240 -236 268 -226 262 -198Z" fill="{c2}"/><path d="M-222 -244C-204 -236 -176 -226 -182 -198H-206C-204 -216 -210 -232 -222 -244ZM222 -244C240 -236 268 -226 262 -198H238C240 -216 234 -232 222 -244Z" fill="{c2-}"/>
<path d="M-86 -16V-204H86V-16Z" fill="{c+}"/><path d="M58 -204H86V-16H58Z" fill="{c-}"/><path d="M-96 -218H96V-200H-96Z" fill="#FFFFFF"/>
""" + _arches([(x, y) for x in (-242, -162, -122, 98, 138, 206) for y in (-140, -78)], 26, 44, f=4) + _path("".join(_arch(x, -190, 34, 60) for x in (-68, -17, 34)), "#FFFFFF") + _path("".join(_arch(x, -184, 24, 54) for x in (-63, -12, 39)), GLASS) + """
<path d="M-80 -128H80V-106H-80Z" fill="#FFFFFF"/><path d="M-68 -122V-108M-52 -122V-108M-36 -122V-108M-20 -122V-108M-4 -122V-108M12 -122V-108M28 -122V-108M44 -122V-108M60 -122V-108" stroke="{c-}" stroke-width="5"/>
<path d="M-28 -16V-62C-28 -92 28 -92 28 -62V-16Z" fill="{c2}"/><path d="M0 -16V-84" stroke="{c2--}" stroke-width="4"/><circle cx="-7" cy="-46" r="4" fill="#F2B632"/><circle cx="7" cy="-46" r="4" fill="#F2B632"/><path d="M-64 -16V-104H-50V-16ZM50 -16V-104H64V-16Z" fill="#FFFFFF"/>
<path d="M-276 -16H276V0H-276Z" fill="#E6E1EE"/><path d="M-56 0L-30 -16H30L56 0Z" fill="#E8596A"/>
""", shadow=1, c="#F8D491", c2="teal", c3="gold", desc="saroy: oltin gumbaz, balkon, ko'p derazalar")

prop("tower", 200, 440, """
<path d="M0 -368V-432" stroke="#7A4D33" stroke-width="6" stroke-linecap="round"/><path d="M3 -430Q22 -438 38 -428T70 -426V-396Q54 -390 38 -398T3 -400Z" fill="{c2}"/>
<path d="M-66 0L-56 -290H56L66 0Z" fill="{c}"/><path d="M26 -290H56L66 0H32Z" fill="{c-}"/>
<path d="M-56 -290L-78 -318H78L56 -290Z" fill="{c-}"/><path d="M-80 -314V-368H-52V-346H-28V-368H28V-346H52V-368H80V-314Z" fill="{c+}"/><path d="M52 -346V-368H80V-314H44V-346Z" fill="{c-}"/><path d="M-80 -322H80V-314H-80Z" fill="{c--}"/>
<path d="M-44 -266h20M-18 -244h22M-46 -214h16M-50 -160h22M-28 -136h20M12 -150h18M-52 -90h18M-54 -44h22M-26 -108h16M18 -88h20M10 -196h18M36 -252h12M44 -120h12M46 -40h14" stroke="{c-}" stroke-width="9" stroke-linecap="round"/><path d="M36 -252h12M40 -190h12M44 -120h12M46 -40h14" stroke="{c--}" stroke-width="9" stroke-linecap="round"/>
<path d="M-15 -196V-228C-15 -250 15 -250 15 -228V-196Z" fill="{c+}"/><path d="M-9 -196V-227C-9 -241 9 -241 9 -227V-196Z" fill="#4B4470"/>
<path d="M-32 0V-54C-32 -94 32 -94 32 -54V0Z" fill="{c+}"/><path d="M-23 0V-52C-23 -80 23 -80 23 -52V0Z" fill="#8A5A3F"/><path d="M-8 -2V-72M8 -2V-72" stroke="#6B4231" stroke-width="3"/><circle cx="15" cy="-32" r="4" fill="#F2B632"/>
""" + _bush(-66, .7) + _bush(68, .6), shadow=1, c="#CFBFA8", c2="red", desc="toshdan qurilgan baland minora")

prop("lighthouse", 300, 440, """
<path d="M-18 -376L-150 -420V-330ZM18 -376L150 -420V-330Z" fill="#FFE39A" opacity=".65"/>
<path d="M-130 0C-126 -30 -96 -34 -84 -52C-60 -66 60 -66 88 -46C108 -40 130 -26 134 0Z" fill="#9C93AE"/><path d="M134 0C130 -26 108 -40 88 -46C70 -58 40 -60 20 -61C50 -40 60 -20 58 0Z" fill="#7E7694"/><path d="M-108 -10L-86 -30L-66 -8M-20 -14L4 -34L24 -12" stroke="#B8B0C8" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-54 -54L-34 -332H34L54 -54Z" fill="{c}"/><path d="M-51 -100L-46 -166H46L51 -100ZM-42 -226L-37 -290H37L42 -226Z" fill="{c2}"/><path d="M10 -332H34L54 -54H20Z" fill="#2B1F5C" opacity=".15"/>
<path d="M-20 -54V-88C-20 -110 20 -110 20 -88V-54Z" fill="#7A4D33"/><circle cx="12" cy="-72" r="3" fill="#FFD25E"/><path d="M-8 -190h16v22h-16ZM-7 -266h14v20h-14Z" fill="#4B4470"/>
<path d="M-48 -344H48V-330H-48Z" fill="{c2-}"/><path d="M-44 -344V-362M-22 -344V-362M22 -344V-362M44 -344V-362M-46 -362H46" stroke="{c2-}" stroke-width="4" stroke-linecap="round"/>
<path d="M-24 -344V-396H24V-344Z" fill="#CDEBFA"/><circle cx="0" cy="-372" r="16" fill="#FFD25E"/><path d="M-12 -344V-396M12 -344V-396" stroke="#8D8AA3" stroke-width="4"/>
<path d="M-32 -394C-26 -424 26 -424 32 -394Z" fill="{c2}"/><path d="M32 -394C26 -424 6 -418 0 -418Q14 -410 14 -394Z" fill="{c2-}"/><path d="M0 -416V-436" stroke="{c2-}" stroke-width="5" stroke-linecap="round"/>
<path d="M-150 0Q-136 -16 -118 -8T-88 -8T-58 -8T-28 -8T2 -8T32 -8T62 -8T92 -8T122 -8L150 0Z" fill="#CDEBFA"/>
""", shadow=0, c="white", c2="red", desc="mayoq: qizil-oq, nur tarqatib turibdi, qoya ustida")

prop("clock-tower", 150, 500, """
<path d="M0 -466V-496" stroke="#F2B632" stroke-width="6" stroke-linecap="round"/>
<path d="M-58 -378L-24 -440H24L58 -378Z" fill="{c2}"/><path d="M24 -440L58 -378H26L8 -440Z" fill="{c2-}"/><path d="M-22 -440L0 -474L22 -440Z" fill="{c2}"/><path d="M0 -474L22 -440H6Z" fill="{c2-}"/><path d="M-30 -396C-30 -418 -10 -418 -10 -396ZM10 -396C10 -418 30 -418 30 -396Z" fill="#F2B632"/>
<path d="M-54 0V-268H54V0Z" fill="{c}"/><path d="M26 -268H54V0H26Z" fill="{c-}"/><path d="M-64 -268V-372H64V-268Z" fill="{c+}"/><path d="M38 -372H64V-268H38Z" fill="{c-}"/>
<path d="M-72 -384H72V-368H-72ZM-72 -272H72V-258H-72ZM-60 -152H60V-140H-60Z" fill="{c--}"/><path d="M-70 -384L-64 -404L-58 -384ZM58 -384L64 -404L70 -384Z" fill="#F2B632"/>
<circle cx="0" cy="-320" r="46" fill="#D9952B"/><circle cx="0" cy="-320" r="40" fill="#FFFFFF"/><path d="M0 -354V-346M0 -294V-286M-34 -320H-26M26 -320H34" stroke="#4A4763" stroke-width="5" stroke-linecap="round"/><path d="M0 -343V-320L17 -309" stroke="#4A4763" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/><circle cx="0" cy="-320" r="5" fill="#E8596A"/>
<path d="M-38 -160V-236C-38 -250 -18 -250 -18 -236V-160ZM-10 -160V-236C-10 -250 10 -250 10 -236V-160ZM18 -160V-236C18 -250 38 -250 38 -236V-160Z" fill="#6A5B7E"/><path d="M-38 -84V-120C-38 -132 -18 -132 -18 -120V-84ZM18 -84V-120C18 -132 38 -132 38 -120V-84Z" fill="#6A5B7E"/>
<path d="M-24 0V-46C-24 -74 24 -74 24 -46V0Z" fill="{c++}"/><path d="M-17 0V-44C-17 -63 17 -63 17 -44V0Z" fill="#7A4D33"/><path d="M-66 -10H66V0H-66Z" fill="{c--}"/><path d="M-46 -20V-132M-46 -166V-250" stroke="{c+}" stroke-width="5" stroke-linecap="round"/>
""", shadow=1, c="#E0B783", c2="#4F6E8C", desc="soat minorasi")

prop("pyramid", 500, 300, """
<circle cx="172" cy="-250" r="34" fill="#FFD25E"/>
<path d="M112 -10L186 -138L250 -10Z" fill="{c+}"/><path d="M186 -138L250 -10H206Z" fill="{c-}"/>
<path d="M-222 -8L-40 -292L150 -8Z" fill="{c}"/><path d="M-40 -292L150 -8H26Z" fill="{c-}"/>
<path d="M-62 -258H-30M-86 -220H-22M-112 -180H-10M-136 -142H0M-162 -102H8M-186 -64H18M-204 -34H24" stroke="{c-}" stroke-width="4"/><path d="M-48 -258V-220M-44 -220V-180M-100 -180V-142M-64 -180V-220M-34 -180V-142M-120 -102V-142M-72 -102V-142M-140 -64V-102M-90 -64V-102M-40 -64V-102M-160 -34V-64M-104 -34V-64M-20 -34V-64" stroke="{c-}" stroke-width="3" opacity=".8"/>
<path d="M-30 -252L-14 -248M-21 -214L12 -208M-12 -174L41 -166M-3 -136L68 -126M6 -98L94 -86M15 -58L121 -46" stroke="{c--}" stroke-width="4" opacity=".6"/><path d="M-76 -236L-40 -292L-8 -244L-28 -250L-44 -238L-58 -246Z" fill="{c+}"/>
<path d="M-108 -8V-54L-86 -70L-64 -54V-8Z" fill="{c--}"/><path d="M-98 -8V-48H-74V-8Z" fill="#4B3442"/>
<path d="M-250 0Q-230 -20 -170 -12T-60 -10T40 -14T140 -10T250 0Z" fill="{c++}"/>
<path d="M-206 -8C-200 -40 -208 -66 -214 -84" stroke="#8A5A3F" stroke-width="8" stroke-linecap="round" fill="none"/><path d="M-214 -84C-236 -98 -246 -82 -246 -66C-236 -78 -226 -82 -214 -84ZM-214 -84C-196 -104 -180 -92 -176 -74C-190 -82 -200 -84 -214 -84ZM-214 -84C-226 -110 -206 -118 -190 -112C-202 -106 -210 -98 -214 -84ZM-214 -84C-220 -106 -240 -110 -248 -100C-234 -98 -224 -94 -214 -84Z" fill="#46AB79"/>
""", c="#EBC078", desc="Misr piramidasi, qum va palma bilan")

prop("ruins", 460, 270, """
<path d="M-206 -14V-232H-168V-14ZM-92 -14V-212H-54V-14Z" fill="{c}"/><path d="M-182 -14V-232H-168V-14ZM-68 -14V-212H-54V-14Z" fill="{c-}"/><path d="M-218 -262H-20L-32 -246L-20 -232L-40 -228H-218Z" fill="{c+}"/><path d="M-218 -238H-24L-40 -228H-218Z" fill="{c-}"/><path d="M-214 -230H-160V-218H-214ZM-100 -230H-46V-212H-100ZM-214 -24H-160V-12H-214ZM-100 -24H-46V-12H-100Z" fill="{c++}"/>
<path d="M10 -14V-118L20 -128L28 -116L38 -134L48 -122V-14Z" fill="{c}"/><path d="M34 -14V-126L38 -134L48 -122V-14Z" fill="{c-}"/><path d="M2 -24H56V-12H2Z" fill="{c++}"/>
<path d="M150 -14V-178L162 -170L172 -190L182 -176L190 -182V-14Z" fill="{c}"/><path d="M176 -14V-184L182 -176L190 -182V-14Z" fill="{c-}"/><path d="M142 -24H198V-12H142Z" fill="{c++}"/>
<path d="M-194 -212V-30M-80 -206V-30M22 -110V-30M162 -164V-30" stroke="{c-}" stroke-width="4"/><path d="M-176 -190L-188 -166L-176 -148M-60 -120L-74 -100L-64 -84M184 -110L172 -96" stroke="{c--}" stroke-width="4" stroke-linejoin="round" fill="none"/>
<g transform="translate(0 -5) rotate(-7 100 -20)"><path d="M62 -44H136V-8H62Z" fill="{c}"/><path d="M62 -20H136V-8H62Z" fill="{c-}"/><ellipse cx="136" cy="-26" rx="9" ry="18" fill="{c++}"/><path d="M52 -50H68V-2H52Z" fill="{c+}"/></g>
<path d="M-150 -14V-40L-128 -46L-112 -34V-14ZM-20 -14L-14 -32L2 -36V-14ZM196 -14L200 -38L222 -30L226 -14Z" fill="{c-}"/><path d="M-150 -40L-128 -46L-112 -34L-134 -30Z" fill="{c+}"/>
<path d="M-230 0V-10Q-120 -20 0 -14T230 -10V0Z" fill="#8FB56B"/><path d="M-206 -120C-216 -110 -214 -90 -204 -84C-212 -72 -206 -54 -198 -50C-196 -66 -194 -78 -200 -88C-190 -100 -196 -114 -206 -120Z" fill="#46AB79"/>
<path d="M-222 -8L-216 -30L-208 -10L-200 -26L-194 -8ZM-44 -10L-38 -30L-30 -12L-22 -26L-16 -10ZM198 -8L206 -32L212 -12L220 -26L226 -8Z" fill="#5E9A5E"/>
""", shadow=1, c="#D9C7A8", desc="qadimiy xarobalar, singan ustunlar")

prop("arch", 340, 320, """
<path d="M-150 0V-240H150V0H70V-110C70 -196 -70 -196 -70 -110V0Z" fill="{c}"/><path d="M118 -240H150V0H118Z" fill="{c-}"/><path d="M-70 0V-110C-70 -196 70 -196 70 -110V0H52V-108C52 -172 -44 -178 -56 -112V0Z" fill="{c--}"/>
<path d="M-140 -240V-296H140V-240Z" fill="{c+}"/><path d="M110 -296H140V-240H110Z" fill="{c-}"/><path d="M-154 -312H154V-292H-154ZM-164 -250H164V-228H-164Z" fill="{c++}"/><path d="M-154 -298H154V-292H-154ZM-164 -236H164V-228H-164Z" fill="{c-}"/>
<path d="M-86 -110C-86 -216 86 -216 86 -110" stroke="{c++}" stroke-width="12" fill="none"/><path d="M-12 -178L-16 -208H16L12 -178Z" fill="{c+}"/><path d="M4 -178L4 -208H16L12 -178Z" fill="{c-}"/>
<path d="M-164 -14H-62V0H-164ZM62 -14H164V0H62ZM-160 -122H-70V-110H-160ZM70 -122H160V-110H70Z" fill="{c++}"/>
<path d="M-136 -100H-92V-28H-136ZM92 -100H136V-28H92Z" fill="{c-}"/><path d="M-130 -94H-98V-34H-130ZM98 -94H130V-34H98Z" fill="{c+}"/><circle cx="-114" cy="-74" r="8" fill="{c-}"/><path d="M-124 -38Q-124 -62 -114 -62T-104 -38ZM104 -38Q104 -62 114 -62T124 -38Z" fill="{c-}"/><circle cx="114" cy="-74" r="8" fill="{c-}"/>
<circle cx="-116" cy="-176" r="20" fill="{c-}"/><circle cx="-116" cy="-176" r="13" fill="{c++}"/><circle cx="116" cy="-176" r="20" fill="{c-}"/><circle cx="116" cy="-176" r="13" fill="{c++}"/>""" + _path(_grid(-118, -284, 22, 26, 7, 1, 36, 0), "{c-}") + """
""", shadow=1, c="#E3CFAE", desc="zafar arkasi (tosh ravoq)")

prop("monument", 180, 428, """
<path d="M-24 -246L-20 -316C-32 -344 -28 -366 -12 -374H14C30 -366 32 -340 24 -316L36 -246Z" fill="{c2}"/><path d="M36 -246L24 -316C32 -340 30 -366 14 -374H4C14 -350 12 -290 14 -246Z" fill="{c2-}"/>
<circle cx="1" cy="-394" r="17" fill="{c2}"/><path d="M8 -378C16 -386 14 -402 6 -410C16 -410 20 -400 18 -390Q16 -380 8 -378Z" fill="{c2-}"/><path d="M-18 -398C-20 -420 22 -424 20 -398Q2 -406 -18 -398Z" fill="{c2--}"/>
<path d="M-20 -360L-40 -332L-22 -314" stroke="{c2}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M22 -362L48 -374L66 -406" stroke="{c2}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M56 -420L80 -404" stroke="{c2+}" stroke-width="10" stroke-linecap="round"/><path d="M-10 -350L-12 -256M4 -300L8 -254" stroke="{c2-}" stroke-width="4" stroke-linecap="round"/><path d="M-16 -352Q-14 -362 -6 -366" stroke="{c2+}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-52 -228H52V-246H-52Z" fill="{c2--}"/><path d="M-62 -214H62V-232H-62Z" fill="{c++}"/><path d="M-52 -50V-216H52V-50Z" fill="{c}"/><path d="M24 -216H52V-50H24Z" fill="{c-}"/><path d="M-66 -62H66V-40H-66Z" fill="{c+}"/><path d="M34 -62H66V-40H34Z" fill="{c-}"/>
<path d="M-86 0V-22H86V0ZM-76 -22V-42H76V-22Z" fill="{c}"/><path d="M-86 -22H86V-16H-86ZM-76 -42H76V-37H-76Z" fill="{c++}"/>
<path d="M-32 -176H32V-116H-32Z" fill="{c2-}"/><path d="M-20 -160H20M-20 -146H20M-20 -132H8" stroke="{c2+}" stroke-width="5" stroke-linecap="round"/>
<path d="M-34 -22Q-30 -44 -18 -34Q-12 -50 0 -38Q12 -50 18 -34Q30 -44 34 -22Z" fill="#46AB79"/><path d="M-22 -34h1M0 -40h1M20 -34h1" stroke="#E8596A" stroke-width="12" stroke-linecap="round"/><path d="M-10 -30h1M10 -30h1" stroke="#FFD25E" stroke-width="10" stroke-linecap="round"/>
""", shadow=1, c="#CFC9DD", c2="#7F9C8E", desc="haykal-yodgorlik: baland poydevorda bronza odam, gullar")


# --- katta maydonlar, sahna, maydoncha ---------------------------------------------------------------------------

prop("stadium", 560, 330, """
<path d="M-228 -150V-300M228 -150V-300M-120 -180V-306M120 -180V-306" stroke="#8D8AA3" stroke-width="7"/><path d="M-256 -326H-200V-292H-256ZM200 -326H256V-292H200ZM-144 -328H-96V-298H-144ZM96 -328H144V-298H96Z" fill="#5B5678"/><path d="M-247 -316h1M-228 -316h1M-209 -316h1M-247 -302h1M-228 -302h1M-209 -302h1M209 -316h1M228 -316h1M247 -316h1M209 -302h1M228 -302h1M247 -302h1M-134 -313h1M-120 -313h1M-106 -313h1M106 -313h1M120 -313h1M134 -313h1" stroke="#FFE39A" stroke-width="11" stroke-linecap="round"/>
<path d="M-274 -168V-60C-274 -20 -150 0 0 0S274 -20 274 -60V-168Z" fill="{c}"/><path d="M274 -168V-60C274 -36 230 -20 166 -10V-168Z" fill="{c-}"/>
<ellipse cx="0" cy="-168" rx="274" ry="84" fill="{c+}"/><ellipse cx="0" cy="-166" rx="250" ry="72" fill="{c2-}"/><ellipse cx="0" cy="-158" rx="214" ry="56" fill="{c2}"/>
<path d="M-222 -176h1M-196 -192h1M-160 -204h1M-122 -212h1M-80 -219h1M-34 -223h1M12 -223h1M58 -221h1M102 -215h1M146 -207h1M184 -196h1M216 -180h1M-206 -160h1M-176 -182h1M-140 -194h1M-100 -202h1M36 -210h1M82 -206h1M126 -198h1M168 -185h1M200 -166h1" stroke="#FFD25E" stroke-width="9" stroke-linecap="round"/><path d="M-210 -186h1M-178 -199h1M-142 -209h1M-100 -216h1M-56 -221h1M-12 -224h1M36 -223h1M80 -218h1M124 -211h1M166 -202h1M202 -188h1M-192 -172h1M-158 -188h1M-56 -208h1M-10 -211h1M104 -202h1M148 -192h1M186 -176h1" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round"/>
<ellipse cx="0" cy="-146" rx="172" ry="42" fill="#46AB79"/><path d="M-116 -177Q-80 -184 -48 -186L-60 -106Q-96 -109 -128 -118ZM8 -188Q40 -188 66 -185L76 -108Q40 -104 8 -104ZM118 -177Q160 -166 172 -148Q168 -130 134 -119Z" fill="#5CBB8A"/>
<path d="M-108 -172H108L132 -120H-132ZM0 -172V-120M-116 -158H-92L-100 -134H-126M116 -158H92L100 -134H126" stroke="#FFFFFF" stroke-width="4" stroke-linejoin="round" fill="none"/><ellipse cx="0" cy="-146" rx="26" ry="11" stroke="#FFFFFF" stroke-width="4" fill="none"/>
<path d="M-274 -168C-274 -122 -150 -84 0 -84S274 -122 274 -168V-150C274 -104 150 -66 0 -66S-274 -104 -274 -150Z" fill="{c2--}"/>
<path d="M-252 -36V-72C-252 -92 -224 -84 -224 -64V-24ZM-206 -20V-56C-206 -78 -174 -72 -174 -50V-13ZM-154 -10V-44C-154 -68 -118 -64 -118 -40V-6ZM-96 -4V-38C-96 -60 -58 -58 -58 -36V-2ZM252 -36V-72C252 -92 224 -84 224 -64V-24ZM206 -20V-56C206 -78 174 -72 174 -50V-13ZM154 -10V-44C154 -68 118 -64 118 -40V-6ZM96 -4V-38C96 -60 58 -58 58 -36V-2Z" fill="#6A6390"/><path d="M-32 0V-44H32V0Z" fill="#4A4763"/><path d="M-40 -56H40V-42H-40Z" fill="{c2}"/><path d="M0 0V-42" stroke="{c-}" stroke-width="4"/>
""", shadow=1, c="#DAD6E8", c2="blue", desc="stadion: yashil maydon, tomoshabinlar, projektorlar")

prop("skyline", 560, 290, """
<path d="M-276 0V-120H-214V0ZM-120 0V-236H-62V0ZM36 0V-262L66 -280H92V0ZM214 0V-132H276V0Z" fill="{c-}"/><path d="M-228 0V-178H-158V0ZM-170 0V-108H-104V0ZM-66 0V-170L-34 -196L-2 -170V0ZM150 0V-206H222V0Z" fill="{c}"/><path d="M-16 0V-126H50V0ZM88 0V-150H156V0Z" fill="{c+}"/>
<path d="M-176 0V-178H-158V0ZM-120 0V-108H-104V0ZM-18 0V-183L-2 -170V0ZM34 0V-126H50V0ZM138 0V-150H156V0ZM204 0V-206H222V0Z" fill="#2B1F5C" opacity=".12"/>
<path d="M-91 -236V-262M186 -206V-232M-34 -196V-214" stroke="{c-}" stroke-width="5" stroke-linecap="round"/><path d="M-214 -178V-192H-188V-178ZM106 -150V-164H132V-150Z" fill="{c-}"/>
""" + _path(_grid(-264, -106, 10, 12, 3, 4, 16, 24) + _grid(-110, -222, 10, 12, 3, 4, 15, 24) + _grid(56, -246, 10, 12, 2, 4, 16, 24) + _grid(230, -118, 10, 12, 3, 4, 14, 24), "{c+}", ' opacity=".8"') + _path(_grid(-218, -164, 12, 14, 2, 6, 20, 26) + _grid(-162, -96, 10, 14, 3, 3, 14, 28) + _grid(-56, -158, 12, 14, 2, 5, 20, 28) + _grid(160, -192, 12, 14, 2, 6, 22, 28), "{c++}") + _path(_grid(-6, -112, 12, 14, 2, 3, 20, 28) + _grid(98, -136, 12, 14, 2, 4, 20, 28), "#FFFFFF") + """
<path d="M-218 -138h12v14h-12ZM-198 -86h12v14h-12ZM-148 -68h10v14h-10ZM-36 -130h12v14h-12ZM-56 -74h12v14h-12ZM14 -84h12v14h-12ZM98 -108h12v14h-12ZM118 -52h12v14h-12ZM182 -164h12v14h-12ZM160 -80h12v14h-12ZM-95 -198h10v12h-10ZM56 -198h10v12h-10Z" fill="#FFD25E"/>
<path d="M-280 0Q-262 -26 -240 -16Q-222 -34 -200 -16Q-184 -28 -168 0ZM60 0Q70 -22 86 -14Q100 -30 116 -14Q132 -24 142 0ZM232 0Q240 -24 256 -16Q274 -24 280 0Z" fill="#46AB79"/>
""", shadow=1, c="periwinkle", desc="shahar manzarasi: bir qator binolar (uzoqdan)")

prop("circus-tent", 460, 370, """
<path d="M0 -316V-364M-150 -196V-236M150 -196V-236" stroke="#7A4D33" stroke-width="5" stroke-linecap="round"/><path d="M3 -362L44 -350L3 -336ZM-147 -234L-116 -224L-147 -212ZM153 -234L184 -224L153 -212Z" fill="{c2}"/>
<path d="M-196 0L-186 -150H186L196 0Z" fill="#FFF6E4"/><path d="M-196 0L-186 -150H-133L-140 0ZM-84 0L-80 -150H-27L-28 0ZM28 0L27 -150H80L84 0ZM140 0L133 -150H186L196 0Z" fill="{c}"/><path d="M140 0L133 -150H186L196 0Z" fill="{c-}"/>
<path d="M0 -322C-40 -240 -130 -190 -214 -150H214C130 -190 40 -240 0 -322Z" fill="#FFF6E4"/><path d="M0 -322C-40 -240 -130 -190 -214 -150H-153C-90 -190 -30 -240 0 -322ZM0 -322C-14 -240 -50 -190 -92 -150H-31C-16 -190 -4 -240 0 -322ZM0 -322C4 -240 16 -190 31 -150H92C50 -190 14 -240 0 -322ZM0 -322C30 -240 90 -190 153 -150H214C130 -190 40 -240 0 -322Z" fill="{c}"/><path d="M0 -322C30 -240 90 -190 153 -150H214C130 -190 40 -240 0 -322Z" fill="{c-}"/>
""" + _path("".join(f"M{-216 + i * 36} -152h36a18 18 0 0 1 -36 0Z" for i in range(0, 12, 2)), "{c2}") + _path("".join(f"M{-216 + i * 36} -152h36a18 18 0 0 1 -36 0Z" for i in range(1, 12, 2)), "{c2+}") + """
<path d="M-216 -158H216V-150H-216Z" fill="{c2-}"/><circle cx="0" cy="-318" r="10" fill="{c2}"/>
<path d="M0 -122C-20 -70 -40 -30 -62 0H62C40 -30 20 -70 0 -122Z" fill="#4B3442"/><path d="M0 -122C-20 -70 -40 -30 -62 0H-40C-22 -34 -8 -76 0 -122ZM0 -122C20 -70 40 -30 62 0H40C22 -34 8 -76 0 -122Z" fill="{c2}"/><path d="M-46 -30L-34 -26M46 -30L34 -26" stroke="{c2-}" stroke-width="7" stroke-linecap="round"/>
<path d="M-196 -120L-226 0M196 -120L226 0" stroke="#A9A9BD" stroke-width="4" stroke-linecap="round"/>
""", shadow=1, c="red", c2="gold", desc="sirk chodiri")

prop("slide", 340, 290, """
<path d="M-96 -150V-6M-24 -150V-6" stroke="{c3-}" stroke-width="11" stroke-linecap="round"/><path d="M-96 -70L-24 -20" stroke="{c3-}" stroke-width="7" stroke-linecap="round"/>
<path d="M-32 -160C30 -160 40 -24 112 -20H156" stroke="{c-}" stroke-width="24" stroke-linecap="round" fill="none"/><path d="M-32 -168C36 -168 46 -32 112 -28H156" stroke="{c}" stroke-width="16" stroke-linecap="round" fill="none"/><path d="M-18 -170C38 -164 50 -36 112 -33H150" stroke="{c+}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M70 -36V-5M132 -14V-5" stroke="{c3-}" stroke-width="9" stroke-linecap="round"/>
<path d="M-108 -166H-16V-150H-108Z" fill="{c3}"/><path d="M-100 -160V-252M-22 -160V-252" stroke="{c3}" stroke-width="9" stroke-linecap="round"/><path d="M-100 -196H-60" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>
<path d="M-120 -240L-61 -286L-2 -240Q-8 -230 -20 -234H-102Q-114 -230 -120 -240Z" fill="{c2}"/><path d="M-61 -286L-2 -240Q-8 -230 -20 -234H-40Z" fill="{c2-}"/>
<path d="M-156 -5L-108 -188M-126 -5L-90 -158" stroke="{c3-}" stroke-width="8" stroke-linecap="round"/><path d="M-151 -24H-122M-143 -54H-115M-135 -84H-108M-127 -114H-100M-119 -144H-94" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>
""", shadow=1, c="yellow", c2="coral", c3="blue", desc="bolalar sirpanchig'i; platforma y=-166")

prop("swing", 340, 280, """
<path d="M-140 -262L-109 -6M140 -262L109 -6" stroke="{c--}" stroke-width="10" stroke-linecap="round"/>
<path d="M-138 -262L-160 -7M138 -262L160 -7" stroke="{c}" stroke-width="12" stroke-linecap="round"/><path d="M-152 -92H-120M152 -92H120" stroke="{c-}" stroke-width="7"/>
<path d="M-150 -266H150" stroke="{c}" stroke-width="15" stroke-linecap="round"/><path d="M-146 -270H146" stroke="{c+}" stroke-width="4" stroke-linecap="round"/>
<path d="M-94 -260V-74M-34 -260V-74M34 -260V-74M94 -260V-74" stroke="#8D8AA3" stroke-width="4"/><path d="M-94 -258v1M-34 -258v1M34 -258v1M94 -258v1" stroke="#5B5678" stroke-width="13" stroke-linecap="round"/>
<path d="M-104 -80H-24V-68H-104ZM24 -80H104V-68H24Z" fill="{c2}"/><path d="M-104 -72H-24V-66H-104ZM24 -72H104V-66H24Z" fill="{c2-}"/>
""", shadow=1, c="teal", c2="coral", desc="ikki o'rinli arg'imchoq; o'rindiqlar y=-80, x=-64 va x=64")

prop("seesaw", 380, 130, """
<path d="M-34 0L-10 -58H10L34 0Z" fill="{c2}"/><path d="M10 -58L34 0H12L2 -58Z" fill="{c2-}"/><path d="M-44 -8H44V0H-44Z" fill="{c2--}"/>
<g transform="rotate(-10 0 -60)"><path d="M-180 -68H180V-54H-180Z" fill="{c}"/><path d="M-180 -59H180V-54H-180Z" fill="{c-}"/><path d="M-186 -78Q-186 -84 -180 -84H-132Q-126 -84 -126 -78V-66H-186ZM126 -78Q126 -84 132 -84H180Q186 -84 186 -78V-66H126Z" fill="{c3}"/><path d="M-186 -70H-126V-64H-186ZM126 -70H186V-64H126Z" fill="{c3-}"/>
<path d="M-108 -66V-104M108 -66V-104M-118 -104H-98M98 -104H118" stroke="#6E6B87" stroke-width="7" stroke-linecap="round"/></g>
<circle cx="0" cy="-60" r="10" fill="#6E6B87"/><circle cx="-2" cy="-62" r="4" fill="#CFD2E0"/>
""", shadow=1, c="yellow", c2="green", c3="coral", desc="belanchak-taxta (tebranma arg'imchoq), o'ng tomoni yuqorida")

prop("sandcastle", 240, 190, """
<path d="M0 -146V-184" stroke="#7A4D33" stroke-width="4" stroke-linecap="round"/><path d="M2 -183L30 -174L2 -163Z" fill="{c2}"/>
<path d="M-26 -80V-146H-14V-138H-6V-146H6V-138H14V-146H26V-80Z" fill="{c}"/><path d="M12 -80V-138H14V-146H26V-80Z" fill="{c-}"/>
<path d="M-54 -6V-92H54V-6Z" fill="{c}"/><path d="M-54 -84V-98H-40V-90H-26V-98H-10V-90H10V-98H26V-90H40V-98H54V-84Z" fill="{c+}"/>
<path d="M-90 -10L-84 -106H-46L-40 -10ZM40 -10L46 -106H84L90 -10Z" fill="{c}"/><path d="M-58 -106H-46L-40 -10H-56ZM72 -106H84L90 -10H74Z" fill="{c-}"/><path d="M-90 -100V-118H-78V-110H-71V-118H-59V-110H-52V-118H-40V-100ZM40 -100V-118H52V-110H59V-118H71V-110H78V-118H90V-100Z" fill="{c+}"/>
<path d="M-18 -10V-42C-18 -64 18 -64 18 -42V-10Z" fill="{c--}"/><path d="M-70 -62V-76C-70 -86 -58 -86 -58 -76V-62ZM58 -62V-76C58 -86 70 -86 70 -76V-62ZM-6 -106V-118C-6 -126 6 -126 6 -118V-106Z" fill="{c--}"/>
<path d="M-78 -44h1M-64 -30h1M-36 -62h1M34 -70h1M62 -36h1M78 -50h1M-30 -34h1M30 -36h1" stroke="{c-}" stroke-width="5" stroke-linecap="round"/>
<path d="M-118 0Q-112 -18 -84 -16T-30 -14T30 -14T84 -16T118 0Z" fill="{c+}"/><path d="M-34 -10C-34 -26 -10 -26 -10 -10Q-22 -4 -34 -10ZM40 -4L36 -14L46 -12L52 -22L57 -12L67 -13L61 -4Z" fill="#F59CBB"/><path d="M-22 -9V-20M-29 -11L-26 -18M-15 -11L-18 -18" stroke="#FFFFFF" stroke-width="2"/>
<path d="M88 0L84 -30H116L112 0Z" fill="{c3}"/><path d="M104 -30H116L112 0H102Z" fill="{c3-}"/><path d="M82 -34H118V-26H82Z" fill="{c3+}"/><path d="M85 -34C86 -52 114 -52 115 -34" stroke="#FFFFFF" stroke-width="4" fill="none"/>
""", shadow=1, c="#E8C07A", c2="red", c3="blue", desc="qum qal'a, chelakcha bilan")

prop("stage", 580, 430, """
<path d="M-262 -78V-400H262V-78Z" fill="{c2}"/><path d="M-200 -100V-380H200V-100Z" fill="{c2+}" opacity=".5"/>
<path d="M-150 -372L-216 -92H-60ZM150 -372L216 -92H60ZM0 -372L-76 -92H76Z" fill="#FFF3C4" opacity=".28"/>
<path d="M-262 -112H262L282 -70H-282Z" fill="#D9A877"/><path d="M-150 -112L-160 -70M-50 -112L-54 -70M50 -112L54 -70M150 -112L160 -70M-266 -92H266" stroke="#C08F60" stroke-width="3"/><ellipse cx="0" cy="-90" rx="110" ry="12" fill="#FFF3C4" opacity=".6"/>
<path d="M-286 -74H286V0H-286Z" fill="#9A6244"/><path d="M-286 -74H286V-62H-286Z" fill="#B97D56"/><path d="M-200 -50H-100V-14H-200ZM-50 -50H50V-14H-50ZM100 -50H200V-14H100Z" fill="#84523A"/>
<path d="M-276 -396H-168C-172 -300 -196 -200 -232 -160C-222 -130 -222 -110 -222 -84H-276Z" fill="{c}"/><path d="M276 -396H168C172 -300 196 -200 232 -160C222 -130 222 -110 222 -84H276Z" fill="{c}"/>
<path d="M-248 -390C-248 -280 -256 -200 -262 -170M-214 -390C-216 -290 -232 -200 -246 -164M-248 -146V-88M248 -390C248 -280 256 -200 262 -170M214 -390C216 -290 232 -200 246 -164M248 -146V-88" stroke="{c-}" stroke-width="9" stroke-linecap="round" fill="none"/><path d="M-278 -172H-226V-158H-278ZM226 -172H278V-158H226Z" fill="#F2B632"/>
""" + _path("".join(f"M{-288 + i * 96} -396H{-192 + i * 96}Q{-198 + i * 96} -340 {-240 + i * 96} -340T{-288 + i * 96} -396Z" for i in range(6)), "{c}") + _path("".join(f"M{-256 + i * 96} -390Q{-252 + i * 96} -362 {-240 + i * 96} -352M{-224 + i * 96} -390Q{-228 + i * 96} -362 {-240 + i * 96} -352" for i in range(6)), "none", ' stroke="{c-}" stroke-width="5" stroke-linecap="round"') + """
<path d="M-290 -426H290V-392H-290Z" fill="{c-}"/><path d="M-290 -398H290V-390H-290Z" fill="#F2B632"/><path d="M-160 -390L-172 -366H-140L-146 -390ZM-14 -390L-18 -364H18L14 -390ZM146 -390L140 -366H172L160 -390Z" fill="#4A4763"/><path d="M-172 -368H-140V-362H-172ZM-18 -366H18V-360H-18ZM140 -368H172V-362H140Z" fill="#FFE39A"/>
""", shadow=1, c="#D9465A", c2="#5B4A8C", desc="teatr/konsert sahnasi: parda va projektor; odam oyog'i y=-90 da turadi")

prop("podium-speaker", 150, 200, """
<path d="M-54 0V-14H54V0Z" fill="{c--}"/><path d="M-44 -12L-52 -126H52L44 -12Z" fill="{c}"/><path d="M26 -126H52L44 -12H20Z" fill="{c-}"/>
<path d="M-36 -112H36L32 -28H-32Z" fill="{c-}"/><path d="M-30 -106H30L26 -34H-26Z" fill="{c+}"/><path d="M0 -92L7 -77L23 -75L11 -64L14 -48L0 -56L-14 -48L-11 -64L-23 -75L-7 -77Z" fill="{c2}"/>
<path d="M-68 -124L-58 -150H58L68 -124Z" fill="{c+}"/><path d="M-70 -126H70V-114H-70Z" fill="{c-}"/><path d="M-34 -130L-28 -146H-2L-3 -130ZM3 -130L2 -146H28L34 -130Z" fill="#FFFFFF"/><path d="M-24 -140H-8M-26 -135H-9M8 -140H24M9 -135H26" stroke="#A9A9BD" stroke-width="2"/>
<path d="M42 -148C46 -170 38 -178 26 -184" stroke="#6E6B87" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M27 -184L16 -190" stroke="#35314F" stroke-width="14" stroke-linecap="round"/><path d="M20 -192L15 -188" stroke="#8D8AA3" stroke-width="4" stroke-linecap="round"/>
<path d="M-40 -100L-36 -30" stroke="{c+}" stroke-width="4" stroke-linecap="round"/>
""", shadow=1, c="#B97D56", c2="gold", desc="notiq minbari (old tomondan), mikrofon bilan; odam orqasida turadi")

prop("winners-podium", 420, 170, """
<path d="M-206 0V-104H-68V0Z" fill="{c2}"/><path d="M68 0V-76H206V0Z" fill="{c3}"/><path d="M180 -76H206V0H180Z" fill="{c3-}"/><path d="M-206 -104H-68V-92H-206Z" fill="{c2++}"/><path d="M68 -76H206V-64H68Z" fill="{c3+}"/>
<path d="M-72 0V-152H72V0Z" fill="{c}"/><path d="M44 -152H72V0H44Z" fill="{c-}"/><path d="M-76 -160H76V-146H-76Z" fill="{c+}"/><path d="M-82 -92V0H-72V-92Z" fill="{c2-}"/>
<path d="M-18 -132L-6 -100H8L20 -132ZM-154 -90L-144 -64H-132L-122 -90ZM122 -62L130 -40H144L152 -62Z" fill="#5B8DEF"/><path d="M2 -132H20L8 -100H1ZM-138 -90H-122L-132 -64H-138ZM137 -62H152L144 -40H137Z" fill="#E8596A"/>
<circle cx="0" cy="-74" r="32" fill="#FFF1D6"/><circle cx="0" cy="-74" r="25" fill="#F2B632"/><path d="M0 -92L5 -80L18 -79L8 -71L11 -58L0 -65L-11 -58L-8 -71L-18 -79L-5 -80Z" fill="#FFF1D6"/>
<circle cx="-138" cy="-44" r="25" fill="#FFFFFF"/><circle cx="-138" cy="-44" r="19" fill="#A9A9BD"/><path d="M-138 -58L-134 -48L-124 -47L-132 -41L-129 -31L-138 -37L-147 -31L-144 -41L-152 -47L-142 -48Z" fill="#FFFFFF"/>
<circle cx="137" cy="-26" r="20" fill="#FFF1D6"/><circle cx="137" cy="-26" r="15" fill="#B9743F"/><path d="M137 -36L140 -29L147 -28L142 -24L143 -17L137 -21L131 -17L132 -24L127 -28L134 -29Z" fill="#FFF1D6"/>
""", shadow=1, c="violet", c2="periwinkle", c3="#F0A46C", desc="g'oliblar shohsupasi: o'rta y=-160, chap y=-104, o'ng y=-76")

prop("big-gate", 392, 314, """
<path d="M-184 0V-252H-128V0ZM128 0V-252H184V0Z" fill="{c}"/><path d="M-146 -252H-128V0H-146ZM166 -252H184V0H166Z" fill="{c-}"/><path d="M-190 -268H-122V-250H-190ZM122 -268H190V-250H122ZM-190 -26H-122V0H-190ZM122 -26H190V0H122Z" fill="{c+}"/><path d="M-190 -254H-122V-248H-190ZM122 -254H190V-248H122Z" fill="{c--}"/>
<circle cx="-156" cy="-290" r="22" fill="{c}"/><circle cx="156" cy="-290" r="22" fill="{c}"/><path d="M-148 -310A22 22 0 0 1 -148 -270Q-138 -290 -148 -310ZM164 -310A22 22 0 0 1 164 -270Q174 -290 164 -310Z" fill="{c-}"/>
<path d="M-184 -200H-146M-184 -150H-146M-184 -100H-146M-184 -56H-146M128 -200H166M128 -150H166M128 -100H166M128 -56H166" stroke="{c-}" stroke-width="4"/>
<path d="M-120 -4V-196C-80 -206 -30 -236 -4 -276V-4ZM120 -4V-196C80 -206 30 -236 4 -276V-4Z" stroke="{c2}" stroke-width="9" stroke-linejoin="round" fill="none"/>
<path d="M-98 -4V-220M-76 -4V-232M-54 -4V-246M-30 -4V-270M98 -4V-220M76 -4V-232M54 -4V-246M30 -4V-270M-120 -40H-4M4 -40H120M-120 -170H-4M4 -170H120" stroke="{c2}" stroke-width="6"/>
<path d="M-98 -236L-91 -220H-105ZM-76 -248L-69 -232H-83ZM-54 -262L-47 -246H-61ZM-30 -286L-23 -270H-37ZM98 -236L91 -220H105ZM76 -248L69 -232H83ZM54 -262L47 -246H61ZM30 -286L23 -270H37ZM-4 -300L4 -300L10 -276H-10Z" fill="{c3}"/>
<path d="M-62 -106m-26 0a26 26 0 1 1 52 0a26 26 0 1 1 -52 0M62 -106m-26 0a26 26 0 1 1 52 0a26 26 0 1 1 -52 0" stroke="{c3}" stroke-width="7" fill="none"/><path d="M-62 -120L-50 -106L-62 -92L-74 -106ZM62 -120L74 -106L62 -92L50 -106Z" fill="{c3}"/>
<path d="M-18 -112V-88M18 -112V-88" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>
""" + _bush(-168, .6) + _bush(172, .6), shadow=1, c="#C9BFD0", c2="charcoal", c3="gold", desc="katta temir darvoza, tosh ustunlar bilan")

prop("well", 200, 250, """
<path d="M-68 -70V-196H-56V-70ZM56 -70V-196H68V-70Z" fill="{c2}"/><path d="M62 -70V-196H68V-70ZM-62 -70V-196H-56V-70Z" fill="{c2-}"/>
<path d="M-72 -150H72" stroke="{c2-}" stroke-width="11" stroke-linecap="round"/><path d="M-16 -150H16" stroke="#E6CFA2" stroke-width="17" stroke-linecap="round"/><path d="M-10 -157V-143M0 -157V-143M10 -157V-143" stroke="#C9A96E" stroke-width="3"/><path d="M72 -150H84V-130H94" stroke="#6E6B87" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-98 -176L-22 -238Q0 -250 22 -238L98 -176Q94 -166 82 -168H-82Q-94 -166 -98 -176Z" fill="{c3}"/><path d="M8 -244Q16 -242 22 -238L98 -176Q94 -166 82 -168H44Z" fill="{c3-}"/><path d="M-62 -192H-34M-30 -212H-6M-8 -186H20M-86 -172H-60" stroke="{c3+}" stroke-width="4" stroke-linecap="round"/>
<path d="M-74 -8V-76H74V-8Q0 8 -74 -8Z" fill="{c}"/><path d="M44 -76H74V-8Q60 -4 44 -2Z" fill="{c-}"/>
<path d="M-74 -52Q0 -38 74 -52M-74 -30Q0 -16 74 -30M-44 -72V-46M0 -68V-42M42 -72V-46M-60 -48V-28M-22 -44V-22M22 -44V-22M60 -48V-28M-42 -24V-3M0 -22V0M42 -24V-3" stroke="{c--}" stroke-width="4" fill="none" opacity=".55"/>
<ellipse cx="0" cy="-76" rx="82" ry="15" fill="{c+}"/><ellipse cx="0" cy="-77" rx="62" ry="9" fill="#3E4F78"/>
<path d="M0 -142V-114" stroke="#E6CFA2" stroke-width="4"/><path d="M-18 -102C-16 -120 16 -120 18 -102" stroke="#6E6B87" stroke-width="4" fill="none"/><path d="M-20 -104H20L15 -74H-15Z" fill="#C98F62"/><path d="M8 -104H20L15 -74H6Z" fill="#A8714A"/><path d="M-19 -95H19M-17 -82H17" stroke="#6E6B87" stroke-width="4"/>
""" + _bush(-80, .45), shadow=1, c="#B9B3CC", c2="#9A6244", c3="coral", desc="quduq: tosh halqa, tom, chelak")

prop("tent-army", 380, 220, """
<path d="M-20 -204L112 -212L182 -4H92Z" fill="{c-}"/><path d="M36 -190C52 -204 80 -196 76 -180C98 -170 82 -148 64 -156C44 -152 24 -172 36 -190ZM96 -120C116 -134 142 -120 136 -102C124 -86 96 -94 96 -120ZM110 -52C130 -66 158 -52 158 -34C142 -20 112 -30 110 -52Z" fill="{c--}"/><path d="M80 -146C92 -158 112 -152 112 -140C104 -126 84 -130 80 -146ZM118 -80C126 -90 144 -86 144 -76C136 -64 122 -68 118 -80Z" fill="{c2-}"/>
<path d="M-128 -4L-20 -204L92 -4Z" fill="{c}"/>
<path d="M-60 -124C-46 -142 -22 -132 -26 -116C-36 -100 -66 -106 -60 -124ZM-98 -54C-90 -72 -62 -68 -62 -50C-70 -34 -100 -38 -98 -54ZM40 -70C48 -80 60 -62 66 -50C58 -38 34 -50 40 -70Z" fill="{c-}"/><path d="M-26 -164C-18 -176 0 -168 -4 -156C-10 -146 -28 -152 -26 -164ZM-112 -18C-106 -30 -84 -28 -86 -14L-90 -4H-122Z" fill="{c2}"/><path d="M8 -112C14 -122 24 -106 28 -98C22 -90 6 -98 8 -112Z" fill="{c2}"/>
<path d="M-20 -164L-50 -4H18Z" fill="#3E3B33"/><path d="M-20 -164L-50 -4H-74C-60 -60 -38 -120 -20 -164ZM-20 -164L18 -4H46C30 -60 0 -120 -20 -164Z" fill="{c+}"/><path d="M-68 -66L-40 -58M28 -66L4 -58" stroke="{c2--}" stroke-width="5" stroke-linecap="round"/>
<path d="M-20 -206V-216M112 -212V-218" stroke="#7A4D33" stroke-width="7" stroke-linecap="round"/><path d="M-20 -200L-170 -4M112 -208L188 -40" stroke="#E6CFA2" stroke-width="3"/><path d="M-176 -16L-169 -4" stroke="#7A4D33" stroke-width="7" stroke-linecap="round"/>
<path d="M-128 -4L-20 -204L92 -4" stroke="{c+}" stroke-width="5" stroke-linejoin="round" fill="none"/><path d="M-132 -6H186V0H-132Z" fill="{c--}"/>
<path d="M112 0V-32H166V0Z" fill="#7F8A45"/><path d="M112 -20H166" stroke="#5C6633" stroke-width="4"/><path d="M134 -24h10v8h-10Z" fill="#F2B632"/>
""", shadow=1, c="#97A65B", c2="#C2B27A", desc="harbiy chodir, kamuflyaj rangda")

UZ_OUTLINE = (
    "M-236 -162L-237 -298L-166 -320L-161 -317L-118 -291L-95 -277L-69 -243L-36 -249L11 -252L45 -225L42 -18"
    "7L56 -187L62 -157L97 -156L104 -138L115 -138L127 -165L163 -191L179 -197L188 -194L164 -170L185 -156L20"
    "4 -165L237 -146L202 -119L181 -123L169 -122L165 -132L171 -149L134 -141L125 -117L112 -96L89 -98L82 -82"
    "L102 -73L108 -45L93 -12L72 -16L56 -16L57 -39L20 -55L-9 -73L-27 -90L-59 -116L-72 -154L-82 -160L-112 -"
    "159L-122 -166L-125 -196L-162 -215L-186 -194L-210 -181L-205 -163Z"
)

prop("map-uzbekistan-shape", 480, 330, _path(UZ_OUTLINE, "{c--}", ' transform="translate(0 10)"')
     + _path(UZ_OUTLINE, "{c}", ' stroke="{c+}" stroke-width="5" stroke-linejoin="round"') + """
<path d="M-222 -286L-168 -306L-126 -280" stroke="{c++}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity=".8"/>
<path d="M132 -166C116 -184 112 -192 112 -202A20 20 0 0 1 152 -202C152 -192 148 -184 132 -166Z" fill="{c2}"/><circle cx="132" cy="-202" r="8" fill="#FFFFFF"/>
""", c="#3FA7A3", c2="red", desc="O'zbekiston xaritasi shakli, Toshkentda belgi")

prop("city-model", 300, 180, """
<path d="M-146 -24L-116 -58H116L146 -24Z" fill="#8CC79A"/><path d="M-146 -24H146V-6Q146 0 140 0H-140Q-146 0 -146 -6Z" fill="{c}"/><path d="M-146 -24H146V-18H-146Z" fill="{c+}"/><path d="M116 -24H146V-6Q146 0 140 0H116Z" fill="{c-}"/>
<path d="M-134 -38H134L139 -32H-139ZM-22 -58H-6L-12 -24H-34ZM56 -58H70L84 -24H64Z" fill="#CFC9DD"/><path d="M-128 -35H132" stroke="#FFFFFF" stroke-width="2" stroke-dasharray="7 6"/>
<path d="M-98 -48V-126H-66V-48ZM2 -48V-168H40V-48ZM78 -48V-104H110V-48Z" fill="{c2}"/><path d="M-76 -126H-66V-48H-76ZM28 -168H40V-48H28ZM100 -104H110V-48H100Z" fill="{c2-}"/><path d="M-60 -48V-94H-30V-48Z" fill="#FFFFFF"/><path d="M-40 -94H-30V-48H-40Z" fill="#DCDAEA"/>
""" + _path(_grid(-92, -116, 6, 8, 2, 5, 9, 13) + _grid(8, -158, 7, 8, 2, 8, 10, 13) + _grid(84, -94, 6, 8, 2, 3, 9, 14), "{c2++}") + _path(_grid(-55, -86, 5, 7, 2, 3, 9, 12), "#8FC3E6") + """
<path d="M21 -168V-178" stroke="#8D8AA3" stroke-width="3" stroke-linecap="round"/><path d="M-66 -92L-45 -110L-24 -92Z" fill="#FF8A73"/><path d="M-52 -26V-44L-40 -54L-28 -44V-26Z" fill="#FFF1D6"/><path d="M-58 -42L-40 -58L-22 -42Z" fill="#E8596A"/><path d="M-43 -26v-10h7v10Z" fill="#7A4D33"/>
<path d="M-112 -26V-34M-84 -26V-34M16 -26V-34M44 -26V-34M104 -26V-34M124 -48V-54" stroke="#7A4D33" stroke-width="4"/><path d="M-112 -40h1M-84 -40h1M16 -40h1M44 -40h1M104 -40h1M124 -60h1" stroke="#2F7D5B" stroke-width="16" stroke-linecap="round"/>
""", c="#C98F62", c2="periwinkle", desc="shahar maketi (stol ustiga qo'yiladi)")

prop("ferris-wheel", 400, 440, """
<path d="M-98 -8L0 -230L98 -8M-62 -86H62" stroke="{c-}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="0" cy="-230" r="162" stroke="{c}" stroke-width="10" fill="none"/><circle cx="0" cy="-230" r="126" stroke="{c+}" stroke-width="5" fill="none"/>
<path d="M0 -392V-68M-162 -230H162M-115 -345L115 -115M115 -345L-115 -115" stroke="{c+}" stroke-width="6"/><circle cx="0" cy="-230" r="22" fill="{c}"/><circle cx="0" cy="-230" r="11" fill="#FFD25E"/>
<path d="M-24 -402H24L20 -380Q0 -366 -20 -380ZM-24 -78H24L20 -56Q0 -42 -20 -56ZM138 -240H186L182 -218Q162 -204 142 -218ZM-186 -240H-138L-142 -218Q-162 -204 -182 -218Z" fill="{c2}"/><path d="M91 -355H139L135 -333Q115 -319 95 -333ZM-139 -355H-91L-95 -333Q-115 -319 -135 -333ZM91 -125H139L135 -103Q115 -89 95 -103ZM-139 -125H-91L-95 -103Q-115 -89 -135 -103Z" fill="{c3}"/>
<path d="M-28 -412Q0 -440 28 -412ZM-28 -88Q0 -116 28 -88ZM134 -250Q162 -278 190 -250ZM-190 -250Q-162 -278 -134 -250Z" fill="{c2-}"/><path d="M87 -365Q115 -393 143 -365ZM-143 -365Q-115 -393 -87 -365ZM87 -135Q115 -163 143 -135ZM-143 -135Q-115 -163 -87 -135Z" fill="{c3-}"/>
<path d="M-20 -414V-400M20 -414V-400M-20 -90V-76M20 -90V-76M142 -252V-238M182 -252V-238M-182 -252V-238M-142 -252V-238M95 -367V-353M135 -367V-353M-135 -367V-353M-95 -367V-353M95 -137V-123M135 -137V-123M-135 -137V-123M-95 -137V-123" stroke="#FFFFFF" stroke-width="4"/>
<path d="M-124 0V-12H124V0Z" fill="{c--}"/>
""", shadow=1, c="violet", c2="coral", c3="amber", desc="charxpalak (attraksion)")
