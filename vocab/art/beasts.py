"""Hayvonlar: bosh chizmalari, to'rt oyoqli (yon tomondan) gavdalar. Ikki oyoqli qahramon — people.Figure bilan."""
from .core import INK, ik, n, shade
from .people import face

BLACK, PINK = "#35314F", "#F5A9B8"


def _round_ears(c, inner=PINK, x=29, y=-31, r=14):
    return "".join(f'<circle cx="{q * x}" cy="{y}" r="{r}" fill="{shade(c, -.1)}"/><circle cx="{q * x}" cy="{y + 1}" r="{n(r * .55)}" fill="{inner}"/>'
                   for q in (-1, 1))


def _point_ears(c, inner=PINK, h=30, tip=None):
    out = ""
    for q in (-1, 1):
        out += (f'<path d="M{q * 38} -10L{q * 34} {-26 - h}Q{q * 14} {-34 - h * .3:.0f} {q * 8} -34Z" fill="{shade(c, -.1)}" stroke="{shade(c, -.1)}" stroke-width="4" stroke-linejoin="round"/>'
                f'<path d="M{q * 32} -20L{q * 30} {-18 - h}Q{q * 20} {-30 - h * .3:.0f} {q * 14} -32Z" fill="{inner}"/>')
        if tip:
            out += f'<path d="M{q * 34.5} {-8 - h}L{q * 34} {-27 - h}L{q * 22} {-22 - h}Z" fill="{tip}"/>'
    return out


def _base(c, rx=40, ry=39):
    return (f'<ellipse rx="{rx}" ry="{ry}" fill="{c}"/><path d="M12 {1 - ry}C{rx * .8:.0f} {-ry * .8:.0f} {rx} -14 {rx} 2C{rx} 24 24 {ry} 2 {ry}C24 28 32 -8 12 {1 - ry}Z" '
            f'fill="{shade(c, -.07)}"/>')


def _muzzle(lx, ly, c="#FFF6EC", rx=17, ry=13, y=15, nose=BLACK, nw=7):
    return (f'<ellipse cx="{n(lx)}" cy="{n(ly + y)}" rx="{rx}" ry="{ry}" fill="{c}"/>'
            f'<path d="M{n(lx - nw)} {n(ly + y - 9)}H{n(lx + nw)}Q{n(lx + nw)} {n(ly + y - 2)} {n(lx)} {n(ly + y - 1)}Q{n(lx - nw)} {n(ly + y - 2)} {n(lx - nw)} {n(ly + y - 9)}Z" fill="{nose}"/>')


def cat(c, mood, look):
    lx, ly = look
    st = shade(c, -.2)
    return (_point_ears(c) + _base(c, 42, 38) + f'<path d="M0 -37V-22M-11 -35L-8 -23M11 -35L8 -23M-41 4L-30 6M41 4L30 6" stroke="{st}" stroke-width="5" stroke-linecap="round"/>'
            + face(mood, look, eye_y=0, eye_dx=16, mouth_y=17, brows=st)
            + f'<path d="M{n(lx - 5)} {n(ly + 8)}H{n(lx + 5)}L{n(lx)} {n(ly + 13)}Z" fill="#E8798F"/>'
            f'<path d="M{n(lx - 26)} {n(ly + 13)}L-50 10M{n(lx - 26)} {n(ly + 18)}L-49 22M{n(lx + 26)} {n(ly + 13)}L50 10M{n(lx + 26)} {n(ly + 18)}L49 22" stroke="{INK}" stroke-width="1.8" stroke-linecap="round" opacity=".6"/>')


def dog(c, mood, look):
    d = shade(c, -.28)
    ears = "".join(f'<path d="M{q * 24} -34C{q * 52} -40 {q * 58} -4 {q * 48} 18C{q * 38} 26 {q * 30} 8 {q * 30} -12Z" fill="{d}"/>' for q in (-1, 1))
    return _base(c) + _muzzle(*look) + ears + face(mood, look, eye_y=-3, mouth_y=22, brows=d)


def bear(c, mood, look):
    return _round_ears(c, shade(c, .4)) + _base(c, 41, 38) + _muzzle(*look, c=shade(c, .55)) + face(mood, look, eye_y=-4, mouth_y=21, brows=shade(c, -.35))


def panda(c, mood, look):
    lx, ly = look
    p = "".join(f'<ellipse cx="{n(lx + q * 15)}" cy="{n(ly - 1)}" rx="11" ry="13" fill="{BLACK}" opacity=".9" transform="rotate({q * 18} {n(lx + q * 15)} {n(ly - 1)})"/>'
                f'<circle cx="{n(lx + q * 14)}" cy="{n(ly - 3)}" r="8" fill="#fff"/>' for q in (-1, 1))
    return _round_ears(BLACK, "#5A5675") + _base("#FFFFFF", 41, 38) + p + _muzzle(lx, ly, "#F1EEFA", 13, 10) + face(mood, look, eye_y=-3, mouth_y=21, brows=None)


def rabbit(c, mood, look):
    lx, ly = look
    ears = "".join(f'<path d="M{q * 8} -30C{q * 2} -70 {q * 14} -92 {q * 24} -88C{q * 36} -84 {q * 34} -50 {q * 26} -26Z" fill="{shade(c, -.06)}"/>'
                   f'<path d="M{q * 14} -36C{q * 12} -62 {q * 16} -78 {q * 22} -77C{q * 28} -76 {q * 27} -52 {q * 22} -34Z" fill="{PINK}"/>' for q in (-1, 1))
    return (ears + _base(c, 38, 37) + face(mood, look, eye_y=0, mouth_y=19, brows=shade(c, -.35)) + f'<ellipse cx="{n(lx)}" cy="{n(ly + 10)}" rx="5" ry="3.6" fill="#E8798F"/>'
            + (f'<path d="M{n(lx - 5)} {n(ly + 25)}h10v8q-5 3 -10 0z" fill="#fff"/><path d="M{n(lx)} {n(ly + 25)}v9" stroke="{shade(c, -.3)}" stroke-width="1.4"/>' if mood in ("happy", "smile", "neutral", "proud", "surprised") else ""))


def mouse(c, mood, look):
    lx, ly = look
    return (_round_ears(c, PINK, 33, -28, 22) + _base(c, 36, 34) + face(mood, look, eye_y=0, mouth_y=18, brows=shade(c, -.35))
            + f'<circle cx="{n(lx)}" cy="{n(ly + 10)}" r="5" fill="#E8798F"/><path d="M{n(lx - 20)} {n(ly + 13)}L-44 10M{n(lx - 20)} {n(ly + 17)}L-43 20M{n(lx + 20)} {n(ly + 13)}L44 10M{n(lx + 20)} {n(ly + 17)}L43 20" stroke="{INK}" stroke-width="1.6" opacity=".5"/>')


def elephant(c, mood, look):
    lx, ly = look
    d = shade(c, -.12)
    ears = "".join(f'<path d="M{q * 24} -30C{q * 62} -56 {q * 88} -24 {q * 74} 10C{q * 64} 34 {q * 40} 28 {q * 28} 16Z" fill="{d}"/>'
                   f'<path d="M{q * 34} -22C{q * 58} -38 {q * 74} -16 {q * 64} 6C{q * 56} 20 {q * 42} 16 {q * 34} 8Z" fill="{PINK}" opacity=".8"/>' for q in (-1, 1))
    x = lx * 1.3
    trunk = (f'<path d="M{n(x - 11)} {n(ly + 6)}C{n(x - 12)} {n(ly + 34)} {n(x - 8)} 58 {n(x + 14)} 62C{n(x + 28)} 64 {n(x + 34)} 54 {n(x + 28)} 48C{n(x + 16)} 52 {n(x + 11)} 40 {n(x + 12)} {n(ly + 6)}Z" fill="{shade(c, .1)}"/>'
             f'<path d="M{n(x - 9)} 26q9 4 19 0M{n(x - 8)} 36q9 4 19 0M{n(x - 4)} 46q8 4 16 -1" stroke="{d}" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
    tusk = "".join(f'<path d="M{n(x + q * 14)} {n(ly + 17)}C{n(x + q * 16)} {n(ly + 32)} {n(x + q * 24)} {n(ly + 34)} {n(x + q * 28)} {n(ly + 30)}C{n(x + q * 24)} {n(ly + 28)} {n(x + q * 23)} {n(ly + 22)} {n(x + q * 22)} {n(ly + 16)}Z" fill="#fff"/>' for q in (-1, 1))
    f = face(mood, look, eye_y=-5, eye_dx=19, mouth_y=None, brows=d)
    extra = f'<ellipse cx="{n(x + 2)}" cy="{n(ly + 30)}" rx="13" ry="9" fill="#8E2F45"/>' if mood in ("laugh", "surprised", "excited", "shout", "scared", "cry") else ""
    return ears + _base(c, 42, 40) + extra + tusk + trunk + f


def lion(c, mood, look):
    m = "#C9743A"
    mane = "".join(f'<circle cx="{x}" cy="{y}" r="17" fill="{m}"/>' for x, y in ((-40, -14), (-32, -34), (-12, -45), (12, -45), (32, -34), (40, -14), (42, 8), (34, 28), (16, 40), (-16, 40), (-34, 28), (-42, 8)))
    return mane + _round_ears(c, "#FBE3C0", 27, -30, 10) + _base(c, 36, 35) + _muzzle(*look, nose="#8E3B52") + face(mood, look, eye_y=-4, mouth_y=21, brows=m)


def tiger(c, mood, look):
    st = f'<path d="M0 -38V-22M-12 -36L-9 -24M12 -36L9 -24M-41 -2L-28 1M-40 10L-29 10M41 -2L28 1M40 10L29 10" stroke="{BLACK}" stroke-width="5" stroke-linecap="round"/>'
    return _round_ears(c, "#fff") + _base(c, 41, 38) + st + _muzzle(*look, nose="#C9586E") + face(mood, look, eye_y=-3, mouth_y=21, brows=BLACK)


def fox(c, mood, look):
    lx, ly = look
    return (_point_ears(c, "#FFF1E2", 32, BLACK) + _base(c, 42, 37) + f'<path d="M-41 4C-30 -2 -14 4 {n(lx)} {n(ly + 14)}C14 4 30 -2 41 4C36 28 18 37 0 37C-18 37 -36 28 -41 4Z" fill="#FFF6EC"/>'
            + f'<ellipse cx="{n(lx)}" cy="{n(ly + 11)}" rx="6" ry="4.6" fill="{BLACK}"/>' + face(mood, look, eye_y=-3, mouth_y=20, brows=shade(c, -.35)))


def wolf(c, mood, look):
    lx, ly = look
    return (_point_ears(c, "#5A5675", 32) + _base(c, 42, 38) + f'<path d="M-40 6C-26 0 -14 2 {n(lx)} {n(ly + 6)}C14 2 26 0 40 6C36 30 18 38 0 38C-18 38 -36 30 -40 6Z" fill="{shade(c, .55)}"/>'
            + _muzzle(lx, ly, shade(c, .7), 14, 11) + face(mood, look, eye_y=-4, mouth_y=21, brows=shade(c, -.4)))


def _horns(c="#EFE3CC", up=26, spread=46):
    return "".join(f'<path d="M{q * 20} -32C{q * 30} -34 {q * spread} -38 {q * (spread - 2)} {-34 - up}C{q * (spread + 10)} -40 {q * 40} -22 {q * 24} -22Z" fill="{c}"/>' for q in (-1, 1))


def _leaf_ears(c, y=-14, w=30):
    return "".join(f'<path d="M{q * 30} {y - 8}C{q * 44} {y - 20} {q * (34 + w)} {y - 10} {q * (32 + w)} {y + 2}C{q * 50} {y + 12} {q * 36} {y + 8} {q * 30} {y + 4}Z" fill="{shade(c, -.12)}"/>'
                   f'<path d="M{q * 36} {y - 4}C{q * 46} {y - 11} {q * (28 + w)} {y - 6} {q * (27 + w)} {y}C{q * 48} {y + 6} {q * 40} {y + 4} {q * 36} {y - 4}Z" fill="{PINK}"/>' for q in (-1, 1))


def _snout(lx, ly, c, rx=24, ry=15, y=20, nc="#8E3B52"):
    return (f'<ellipse cx="{n(lx)}" cy="{n(ly + y)}" rx="{rx}" ry="{ry}" fill="{c}"/><ellipse cx="{n(lx - rx * .4)}" cy="{n(ly + y - 3)}" rx="3" ry="4" fill="{nc}" opacity=".7"/>'
            f'<ellipse cx="{n(lx + rx * .4)}" cy="{n(ly + y - 3)}" rx="3" ry="4" fill="{nc}" opacity=".7"/>')


def cow(c, mood, look):
    lx, ly = look
    return (_horns() + _leaf_ears(c) + _base(c, 36, 40) + f'<path d="M-35 -10C-36 -34 -14 -42 -4 -39C-4 -22 -16 -4 -35 -2Z" fill="{BLACK}" opacity=".85"/>' + _snout(lx, ly, "#F7B9C4")
            + face(mood, look, eye_y=-6, eye_dx=15, mouth_y=28, brows="#5A5675"))


def bull(c, mood, look):
    return _horns("#F3EBDD", 34, 54) + _leaf_ears(c, -10) + _base(c, 37, 40) + _snout(*look, shade(c, .45)) + f'<path d="M{n(look[0] - 7)} {n(look[1] + 21)}a7 8 0 1 0 14 0" stroke="#F2B632" stroke-width="3" fill="none"/>' + face(mood, look, eye_y=-6, eye_dx=15, mouth_y=30, brows=shade(c, -.4))


def _long_head(c, mz, mood, look, extra="", brows=None, ears=None):
    lx, ly = look
    return ((ears or "") + f'<path d="M-32 -20C-32 -46 32 -46 32 -20C32 0 28 20 25 34C20 54 -20 54 -25 34C-28 20 -32 0 -32 -20Z" fill="{c}"/>'
            f'<path d="M14 -39C28 -36 32 -28 32 -20C32 0 28 20 25 34C22 46 8 50 0 49C20 30 24 -10 14 -39Z" fill="{shade(c, -.08)}"/>' + extra
            + f'<ellipse cx="{n(lx * .7)}" cy="{n(ly * .6 + 34)}" rx="24" ry="17" fill="{mz}"/><ellipse cx="{n(lx * .7 - 9)}" cy="{n(ly * .6 + 30)}" rx="3" ry="4.4" fill="{INK}" opacity=".6"/>'
            f'<ellipse cx="{n(lx * .7 + 9)}" cy="{n(ly * .6 + 30)}" rx="3" ry="4.4" fill="{INK}" opacity=".6"/>' + face(mood, (lx * .7, ly * .6), eye_y=-7, eye_dx=17, mouth_y=42, brows=brows or shade(c, -.35)))


def _up_ears(c, h=30, inner=PINK):
    return "".join(f'<path d="M{q * 10} -34C{q * 8} {-44 - h * .5:.0f} {q * 16} {-36 - h} {q * 22} {-38 - h}C{q * 34} {-40 - h * .4:.0f} {q * 34} -40 {q * 28} -28Z" fill="{shade(c, -.1)}"/>'
                   f'<path d="M{q * 15} -38C{q * 15} {-44 - h * .4:.0f} {q * 18} {-34 - h * .8:.0f} {q * 21} {-34 - h * .8:.0f}C{q * 28} {-40 - h * .3:.0f} {q * 28} -40 {q * 24} -32Z" fill="{inner}"/>' for q in (-1, 1))


def horse(c, mood, look):
    m = shade(c, -.45)
    return f'<path d="M-6 -46C-40 -46 -48 -10 -42 26C-34 30 -28 10 -26 -10Z" fill="{m}"/>' + _long_head(c, shade(c, .35), mood, look, f'<path d="M-12 -44C-10 -56 16 -56 14 -42C16 -30 8 -18 2 -16C2 -26 -8 -30 -12 -44Z" fill="{m}"/>', ears=_up_ears(c, 14))


def donkey(c, mood, look):
    return _long_head(c, "#F3EFF9", mood, look, f'<path d="M-9 -44C-8 -56 10 -56 9 -44L4 -28H-4Z" fill="{shade(c, -.4)}"/>', ears=_up_ears(c, 44))


def zebra(c, mood, look):
    st = f'<path d="M0 -42V-24M-14 -38L-10 -24M14 -38L10 -24M-32 -14L-24 -10M32 -14L24 -10M-30 4L-22 6M30 4L22 6" stroke="{BLACK}" stroke-width="5.5" stroke-linecap="round"/>'
    return _long_head(c, "#5A5675", mood, look, st + f'<path d="M-9 -44C-8 -60 10 -60 9 -44L4 -38H-4Z" fill="{BLACK}"/>', brows=BLACK, ears=_up_ears(c, 16))


def giraffe(c, mood, look):
    sp = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#C98B4A"/>' for x, y, r in ((-20, -26, 5), (18, -28, 6), (0, -34, 4), (27, 2, 4), (-27, 4, 4)))
    horns = "".join(f'<path d="M{q * 10} -38V-58" stroke="{shade(c, -.2)}" stroke-width="6"/><circle cx="{q * 10}" cy="-60" r="6" fill="#8A5236"/>' for q in (-1, 1))
    return horns + _leaf_ears(c, -24, 24) + _long_head(c, "#FFF1D6", mood, look, sp)


def camel(c, mood, look):
    return _leaf_ears(c, -28, 12) + _long_head(c, shade(c, .3), mood, look, f'<path d="M-16 -44C-10 -56 12 -56 16 -43C6 -36 -6 -36 -16 -44Z" fill="{shade(c, -.3)}"/>')


def deer(c, mood, look):
    a = "".join(f'<path d="M{q * 12} -36C{q * 16} -56 {q * 30} -60 {q * 30} -80M{q * 18} -54C{q * 14} -64 {q * 14} -70 {q * 12} -76M{q * 28} -64C{q * 38} -66 {q * 42} -72 {q * 44} -78" stroke="#9A6A49" stroke-width="6" stroke-linecap="round" fill="none"/>' for q in (-1, 1))
    return a + _leaf_ears(c, -20, 24) + _long_head(c, "#FFF1E2", mood, look, "").replace('fill="#FFF1E2"', 'fill="#F6DDC2"', 1)


def sheep(c, mood, look):
    wool = "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="{c}"/>' for x, y in ((-28, -22), (-14, -36), (4, -40), (20, -34), (31, -20), (-34, -4), (35, -2)))
    sk = "#6B6480"
    return _leaf_ears(sk, -4, 22) + wool + '<ellipse cy="4" rx="29" ry="33" fill="#F3DCC8"/>' + f'<g>{"".join(f"<circle cx=\"{x}\" cy=\"{y}\" r=\"11\" fill=\"{c}\"/>" for x, y in ((-12, -30), (3, -33), (17, -28)))}</g>' + face(mood, look, eye_y=0, eye_dx=12, mouth_y=19) + f'<path d="M{n(look[0] - 4)} {n(look[1] + 9)}h8l-4 4z" fill="#B98A8A"/>'


def goat(c, mood, look):
    h = "".join(f'<path d="M{q * 8} -34C{q * 8} -58 {q * 24} -68 {q * 34} -66C{q * 24} -58 {q * 20} -44 {q * 20} -30Z" fill="#B99B7A"/>' for q in (-1, 1))
    return h + _leaf_ears(c, -12, 24) + _long_head(c, "#FBF1F0", mood, look, "") + f'<path d="M{n(look[0] * .7 - 9)} 48C-6 66 0 74 {n(look[0] * .7 + 1)} 76C6 70 9 60 {n(look[0] * .7 + 10)} 48Z" fill="{shade(c, -.12)}"/>'


def pig(c, mood, look):
    ears = "".join(f'<path d="M{q * 14} -34C{q * 20} -56 {q * 42} -54 {q * 42} -46C{q * 44} -32 {q * 38} -20 {q * 32} -18Z" fill="{shade(c, -.14)}"/>' for q in (-1, 1))
    return ears + _base(c, 42, 38) + face(mood, look, eye_y=-4, eye_dx=17, mouth_y=26, brows=shade(c, -.35)) + _snout(look[0], look[1], shade(c, -.16), 15, 11, 11)


def monkey(c, mood, look):
    lx, ly = look
    skin = "#F6D9B8"
    return (f'<circle cx="-40" cy="0" r="13" fill="{c}"/><circle cx="40" cy="0" r="13" fill="{c}"/><circle cx="-40" cy="0" r="8" fill="{skin}"/><circle cx="40" cy="0" r="8" fill="{skin}"/>' + _base(c, 39, 39)
            + f'<path d="M{n(lx)} {n(ly - 14)}C{n(lx + 10)} {n(ly - 24)} {n(lx + 32)} {n(ly - 20)} {n(lx + 28)} {n(ly + 4)}C34 30 14 36 {n(lx)} 36C-14 36 -34 30 {n(lx - 28)} {n(ly + 4)}C{n(lx - 32)} {n(ly - 20)} {n(lx - 10)} {n(ly - 24)} {n(lx)} {n(ly - 14)}Z" fill="{skin}"/>'
            + face(mood, look, eye_y=-2, eye_dx=12, mouth_y=21, brows=shade(c, -.2)) + f'<path d="M{n(lx - 4)} {n(ly + 10)}h1M{n(lx + 4)} {n(ly + 10)}h1" stroke="{shade(c, -.2)}" stroke-width="3.4" stroke-linecap="round"/>')


def frog(c, mood, look):
    lx, ly = look
    bump = "".join(f'<circle cx="{q * 20}" cy="-30" r="16" fill="{c}"/>' for q in (-1, 1))
    f = face(mood, look, eye_y=-28, eye_dx=20, mouth_y=12, brows=None, blush=False)
    whites = "".join(f'<circle cx="{n(lx * .5 + q * 20)}" cy="{n(ly * .5 - 30)}" r="11" fill="#fff"/>' for q in (-1, 1))
    return bump + _base(c, 46, 32) + whites + f + f'<ellipse cx="{n(lx - 30)}" cy="12" rx="8" ry="5" fill="#F2839F" opacity=".45"/><ellipse cx="{n(lx + 30)}" cy="12" rx="8" ry="5" fill="#F2839F" opacity=".45"/>'


def _bird(c, mood, look, beak="#FFA24A", bw=13, bh=16, eye_dx=16, crest="", ring=None, base=None):
    lx, ly = look
    eyes = face(mood, look, eye_y=-3, eye_dx=eye_dx, mouth_y=None, brows=shade(c, -.35) if mood in ("angry", "sad", "worried", "scared", "surprised", "evil", "confused") else None)
    rings = "".join(f'<circle cx="{n(lx + q * eye_dx)}" cy="{n(ly - 3)}" r="14" fill="{ring}"/>' for q in (-1, 1)) if ring else ""
    openb = mood in ("laugh", "shout", "surprised", "excited", "cry", "scared")
    b = (f'<path d="M{n(lx - bw)} {n(ly + 9)}Q{n(lx)} {n(ly + 1)} {n(lx + bw)} {n(ly + 9)}Q{n(lx + 2)} {n(ly + 9 + bh * .6)} {n(lx)} {n(ly + 9 + bh * .6)}Q{n(lx - 2)} {n(ly + 9 + bh * .6)} {n(lx - bw)} {n(ly + 9)}Z" fill="{beak}"/>')
    if openb:
        b = f'<path d="M{n(lx - bw + 3)} {n(ly + 10)}H{n(lx + bw - 3)}Q{n(lx)} {n(ly + 12 + bh * 1.4)} {n(lx - bw + 3)} {n(ly + 10)}Z" fill="{shade(beak, -.3)}"/>' + b
    return crest + (base or _base(c, 38, 38)) + rings + eyes + b


def chicken(c, mood, look):
    crest = '<path d="M-14 -34C-22 -56 -4 -56 -2 -46C2 -62 18 -58 14 -46C26 -52 28 -36 16 -32Z" fill="#E8596A"/>'
    return _bird(c, mood, look, crest=crest) + f'<path d="M{n(look[0] - 6)} {n(look[1] + 20)}C-10 36 0 40 {n(look[0])} {n(look[1] + 28)}C4 40 12 34 {n(look[0] + 6)} {n(look[1] + 20)}Z" fill="#E8596A"/>'


def duck(c, mood, look):
    return _bird(c, mood, look, bw=20, bh=18, crest=f'<path d="M-4 -36C-8 -50 4 -54 10 -50C4 -48 4 -42 6 -36Z" fill="{c}"/>')


def owl(c, mood, look):
    tuft = "".join(f'<path d="M{q * 36} -14L{q * 34} -50L{q * 12} -36Z" fill="{shade(c, -.15)}"/>' for q in (-1, 1))
    return _bird(c, mood, look, bw=8, bh=18, ring="#FFF1D6", crest=tuft)


def penguin(c, mood, look):
    lx, ly = look
    white = f'<path d="M{n(lx)} {n(ly - 16)}C{n(lx + 12)} {n(ly - 28)} {n(lx + 32)} {n(ly - 18)} {n(lx + 29)} 4C28 26 14 37 0 37C-14 37 -28 26 {n(lx - 29)} 4C{n(lx - 32)} {n(ly - 18)} {n(lx - 12)} {n(ly - 28)} {n(lx)} {n(ly - 16)}Z" fill="#fff"/>'
    return _bird(c, mood, look, bw=9, bh=16, eye_dx=14, base=_base(c, 39, 39) + white)


def hippo(c, mood, look):
    lx, ly = look
    return (_round_ears(c, PINK, 26, -36, 9) + _base(c, 40, 36) + f'<ellipse cx="{n(lx)}" cy="{n(ly * .5 + 22)}" rx="40" ry="24" fill="{shade(c, .18)}"/><ellipse cx="{n(lx - 13)}" cy="{n(ly * .5 + 12)}" rx="4" ry="5" fill="{shade(c, -.4)}"/><ellipse cx="{n(lx + 13)}" cy="{n(ly * .5 + 12)}" rx="4" ry="5" fill="{shade(c, -.4)}"/>'
            + face(mood, look, eye_y=-13, eye_dx=17, mouth_y=28, brows=shade(c, -.35)) + f'<path d="M{n(lx - 20)} 34v7M{n(lx + 20)} 34v7" stroke="#fff" stroke-width="7" stroke-linecap="round"/>')


def koala(c, mood, look):
    lx, ly = look
    return _round_ears(c, "#F1EEFA", 38, -22, 20) + _base(c, 38, 36) + face(mood, look, eye_y=-3, eye_dx=17, mouth_y=24, brows=shade(c, -.35)) + f'<ellipse cx="{n(lx)}" cy="{n(ly + 7)}" rx="8" ry="12" fill="{BLACK}"/>'


# --- dumlar (ikki oyoqli qahramon uchun; bel nuqtasidan) ----------------------------------------------------------
def _curl_tail(c):
    return f'<path d="M20 -4C52 6 70 -14 60 -40C54 -54 44 -50 46 -40" stroke="{shade(c, -.08)}" stroke-width="11" stroke-linecap="round" fill="none"/>'


def _bushy(c):
    return f'<path d="M18 0C50 14 84 -8 74 -50C70 -66 56 -62 52 -48C48 -30 34 -20 18 -20Z" fill="{shade(c, -.06)}"/><path d="M74 -50C70 -66 56 -62 52 -48C58 -40 70 -40 75 -40Z" fill="#FFF6EC"/>'


def _tuft_tail(c):
    return f'<path d="M22 -4C46 0 58 -14 56 -34" stroke="{shade(c, -.08)}" stroke-width="7" stroke-linecap="round" fill="none"/><path d="M50 -32C48 -46 56 -52 62 -54C66 -46 66 -36 62 -30Z" fill="{shade(c, -.45)}"/>'


def _thin_tail(c):
    return '<path d="M20 0C54 16 66 -10 86 -8" stroke="#F0A6B4" stroke-width="6" stroke-linecap="round" fill="none"/>'


def _puff(c):
    return f'<circle cx="30" cy="0" r="13" fill="{shade(c, .5)}"/>'


def _small_tail(c):
    return f'<path d="M26 0C40 2 46 -8 44 -18" stroke="{shade(c, -.12)}" stroke-width="7" stroke-linecap="round" fill="none"/>'


ANIMALS = {
    # nom: rang, bosh, dum, (yarim uzunlik, yarim balandlik, oyoq, oyoq eni, bo'yin dx, dy, bosh r), naqsh
    "cat": ("#F2A65A", cat, _curl_tail, (52, 27, 40, 14, 40, -30, 33), "bands"),
    "dog": ("#D9A066", dog, _curl_tail, (56, 29, 46, 15, 44, -34, 34), None),
    "bear": ("#9A6A49", bear, _puff, (90, 54, 52, 32, 78, -30, 46), None),
    "polar-bear": ("#F3F1FA", bear, _puff, (90, 54, 52, 32, 78, -30, 46), None),
    "panda": ("#FFFFFF", panda, _puff, (76, 48, 42, 28, 64, -30, 44), "panda"),
    "rabbit": ("#E7DFF2", rabbit, _puff, (36, 25, 20, 13, 26, -30, 30), None),
    "mouse": ("#B7B3C9", mouse, _thin_tail, (28, 17, 12, 8, 24, -16, 24), None),
    "elephant": ("#A3A3C7", elephant, _tuft_tail, (108, 74, 74, 42, 92, -44, 66), None),
    "lion": ("#F0B45E", lion, _tuft_tail, (84, 38, 66, 22, 72, -42, 45), None),
    "tiger": ("#F5A04C", tiger, _curl_tail, (88, 38, 62, 22, 76, -34, 42), "tiger"),
    "fox": ("#F0824A", fox, _bushy, (54, 26, 42, 13, 44, -30, 34), None),
    "wolf": ("#9A9BB4", wolf, _bushy, (66, 31, 56, 16, 56, -36, 36), None),
    "cow": ("#F7F2F7", cow, _tuft_tail, (92, 48, 64, 21, 84, -42, 44), "cow"),
    "bull": ("#8A5A48", bull, _tuft_tail, (96, 54, 62, 23, 84, -38, 46), None),
    "horse": ("#B9784F", horse, _bushy, (86, 40, 96, 19, 84, -84, 42), None),
    "donkey": ("#A7A3BC", donkey, _tuft_tail, (72, 36, 72, 16, 66, -60, 38), None),
    "zebra": ("#FFFFFF", zebra, _tuft_tail, (80, 38, 84, 17, 76, -72, 39), "zebra"),
    "giraffe": ("#F7CE7B", giraffe, _tuft_tail, (72, 38, 118, 17, 74, -168, 38), "spots"),
    "camel": ("#DDB07A", camel, _tuft_tail, (86, 42, 96, 18, 104, -74, 40), "hump"),
    "deer": ("#C98B5E", deer, _puff, (66, 31, 84, 13, 60, -66, 34), "dots"),
    "sheep": ("#FFFDF8", sheep, _puff, (66, 42, 40, 14, 62, -24, 34), "wool"),
    "goat": ("#EDE7F0", goat, _small_tail, (62, 32, 54, 14, 58, -48, 34), None),
    "pig": ("#F7B3C0", pig, _small_tail, (70, 42, 32, 18, 60, -18, 38), None),
    "monkey": ("#9A6A49", monkey, _curl_tail, None, None),
    "frog": ("#7CC48A", frog, None, None, None),
    "koala": ("#A9A9BD", koala, None, None, None),
    "chicken": ("#FFF6EC", chicken, None, None, None),
    "duck": ("#FFD25E", duck, None, None, None),
    "owl": ("#A9784F", owl, None, None, None),
    "penguin": ("#3F4470", penguin, None, None, None),
    "hippo": ("#A99BC4", hippo, _small_tail, (100, 58, 40, 36, 88, -26, 46), None),
}
QUADS = {k for k, v in ANIMALS.items() if v[3]}


def beast_info(name, color_=None):
    c, head, tail, _dims, _pat = ANIMALS[name]
    belly = {"penguin": "#FFFFFF", "panda": "#FFFFFF", "frog": "#DDF2CF", "chicken": "#FFFFFF"}.get(name)
    return {"name": name, "color": color_ or c, "head": head, "tail": tail, "belly": belly,
            "hat": {"rabbit": "translate(0 -6)", "frog": "translate(0 -12)", "elephant": "translate(0 -4)", "giraffe": "translate(0 -10)",
                    "horse": "translate(0 -6)", "donkey": "translate(0 -6)"}.get(name)}


def _pattern(kind, c, L, H, cy):
    if kind == "cow":
        return "".join(f'<ellipse cx="{n(x * L)}" cy="{n(cy + y * H)}" rx="{n(rx * L)}" ry="{n(ry * H)}" fill="{BLACK}" opacity=".85"/>' for x, y, rx, ry in ((-.55, -.25, .24, .42), (.12, -.45, .22, .34), (.42, .3, .16, .3), (-.2, .45, .16, .25)))
    if kind == "tiger":
        return "".join(f'<path d="M{n(x * L)} {n(cy - H * .92)}Q{n(x * L + 6)} {n(cy - H * .4)} {n(x * L)} {n(cy - H * .05)}" stroke="{BLACK}" stroke-width="7" stroke-linecap="round" fill="none"/>' for x in (-.6, -.32, -.04, .24, .5))
    if kind == "bands":
        return "".join(f'<path d="M{n(x * L)} {n(cy - H * .92)}V{n(cy - H * .3)}" stroke="{shade(c, -.2)}" stroke-width="6" stroke-linecap="round"/>' for x in (-.45, -.15, .15))
    if kind == "zebra":
        return "".join(f'<path d="M{n(x * L)} {n(cy - H * .9)}Q{n(x * L - 8)} {n(cy)} {n(x * L)} {n(cy + H * .8)}" stroke="{BLACK}" stroke-width="7" stroke-linecap="round" fill="none"/>' for x in (-.62, -.38, -.12, .14, .4, .64))
    if kind in ("spots", "dots"):
        col = "#C98B4A" if kind == "spots" else "#FFF1D6"
        r = .13 if kind == "spots" else .05
        return "".join(f'<circle cx="{n(x * L)}" cy="{n(cy + y * H)}" r="{n(r * L)}" fill="{col}"/>' for x, y in ((-.65, -.2), (-.35, -.5), (-.3, .25), (0, -.15), (.2, .4), (.32, -.45), (.6, 0)))
    if kind == "panda":
        return f'<ellipse cx="{n(.5 * L)}" cy="{n(cy)}" rx="{n(.3 * L)}" ry="{n(H * .97)}" fill="{BLACK}"/>'
    if kind == "wool":
        return "".join(f'<circle cx="{n(x * L)}" cy="{n(cy + y * H)}" r="{n(H * .42)}" fill="{c if i % 2 else shade(c, -.05)}"/>' for i, (x, y) in enumerate(((-.8, 0), (-.6, -.6), (-.2, -.78), (.25, -.75), (.62, -.5), (.8, .05), (.5, .6), (0, .72), (-.5, .6), (0, 0), (-.35, -.1), (.35, -.05))))
    return ""


def quad(name, mood, look, pose="stand", color_=None, hat=""):
    """To'rt oyoqli hayvon: o'ngga qaragan. Qaytaradi: (svg, balandlik, og'iz nuqtasi)."""
    c0, head, _t, dims, pat = ANIMALS[name]
    c = color_ or c0
    L, H, leg, lw, ndx, ndy, r = dims
    lc = {"panda": BLACK, "sheep": "#6B6480", "zebra": "#FFFFFF"}.get(name, c)
    far = shade(lc, -.18)
    cy = -(leg + H * .72)
    tilt = 0
    if pose in ("sleep", "lie"):
        cy = -H * .92
    legs_far, legs_near = "", ""
    xs = [(-.62, 0), (-.44, 1), (.44, 0), (.62, 1)]
    step = {"walk": (.22, -.2, -.2, .22), "run": (-.75, -.45, .5, .8), "jump": (-.75, -.45, .5, .8)}.get(pose, (0, 0, 0, 0))
    if pose in ("sleep", "lie"):
        legs_near = "".join(f'<path d="M{n(x * L)} {n(-lw * .5)}H{n(x * L + leg * .5 + 10)}" stroke="{lc}" stroke-width="{n(lw)}" stroke-linecap="round"/>' for x in (-.55, .42))
    elif pose == "sit":
        tilt = -30
        front_x = L * .55
        legs_near = (f'<path d="M{n(front_x)} {n(cy)}V{n(-lw * .5)}" stroke="{lc}" stroke-width="{n(lw)}" stroke-linecap="round"/>'
                     f'<ellipse cx="{n(-L * .42)}" cy="{n(-leg * .42)}" rx="{n(L * .4)}" ry="{n(leg * .42)}" fill="{shade(lc, -.06)}"/><path d="M{n(-L * .4)} {n(-lw * .45)}H{n(L * .1)}" stroke="{shade(lc, -.06)}" stroke-width="{n(lw * .9)}" stroke-linecap="round"/>')
        legs_far = f'<path d="M{n(front_x + lw)} {n(cy)}V{n(-lw * .5)}" stroke="{far}" stroke-width="{n(lw)}" stroke-linecap="round"/>'
    else:
        for (x, near), st in zip(xs, step):
            x0, y0 = x * L, cy + H * .45
            x1, y1 = x0 + st * leg, -lw * .5 - (leg * .22 if pose in ("run", "jump") else 0) - (4 if st and not near else 0)
            seg = (abs(y1 - y0) ** 2 + (x1 - x0) ** 2) ** .5
            (jx, jy), (ex, ey) = ik(x0, y0, x1, y1, seg * .52, seg * .52, 1 if x < 0 else -1) if st else ((x0, (y0 + y1) / 2), (x1, y1))
            col = lc if near else far
            hoof = f'<path d="M{n(ex)} {n(ey - lw * .1)}V{n(ey)}" stroke="{BLACK if name in ("cow", "horse", "donkey", "zebra", "goat", "deer", "giraffe", "bull") else shade(col, -.12)}" stroke-width="{n(lw)}" stroke-linecap="round"/>'
            part = f'<path d="M{n(x0)} {n(y0)}L{n(jx)} {n(jy)}L{n(ex)} {n(ey)}" stroke="{col}" stroke-width="{n(lw)}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>' + hoof
            if near:
                legs_near += part
            else:
                legs_far += part
    # dum
    if name in ("cat", "tiger"):
        tail = f'<path d="M{n(-L * .9)} {n(cy - H * .1)}C{n(-L * 1.3)} {n(cy + 4)} {n(-L * 1.45)} {n(cy - H)} {n(-L * 1.25)} {n(cy - H * 1.7)}" stroke="{shade(c, -.06)}" stroke-width="{n(lw * .72)}" stroke-linecap="round" fill="none"/>'
    elif name in ("dog",):
        tail = f'<path d="M{n(-L * .88)} {n(cy - H * .3)}C{n(-L * 1.2)} {n(cy - H * .6)} {n(-L * 1.25)} {n(cy - H * 1.3)} {n(-L * 1.08)} {n(cy - H * 1.6)}" stroke="{shade(c, -.06)}" stroke-width="{n(lw * .8)}" stroke-linecap="round" fill="none"/>'
    elif name in ("fox", "wolf"):
        tail = f'<path d="M{n(-L * .8)} {n(cy - H * .4)}C{n(-L * 1.3)} {n(cy - H * .9)} {n(-L * 1.9)} {n(cy - H * .3)} {n(-L * 1.95)} {n(cy + H * .7)}C{n(-L * 1.6)} {n(cy + H * .5)} {n(-L * 1.2)} {n(cy + H * .7)} {n(-L * .8)} {n(cy + H * .3)}Z" fill="{shade(c, -.08)}"/><path d="M{n(-L * 1.95)} {n(cy + H * .7)}C{n(-L * 1.94)} {n(cy + H * .3)} {n(-L * 1.88)} 0 {n(-L * 1.78)} {n(cy - H * .12)}C{n(-L * 1.7)} {n(cy + H * .2)} {n(-L * 1.66)} {n(cy + H * .3)} {n(-L * 1.6)} {n(cy + H * .58)}Z" fill="#FFF6EC"/>'
        tail = tail.replace(f'{n(-L * 1.94)} {n(cy + H * .3)} {n(-L * 1.88)} 0', f'{n(-L * 1.94)} {n(cy + H * .3)} {n(-L * 1.88)} {n(cy)}')
    elif name == "horse":
        tail = f'<path d="M{n(-L * .85)} {n(cy - H * .55)}C{n(-L * 1.35)} {n(cy - H * .7)} {n(-L * 1.4)} {n(cy + H)} {n(-L * 1.25)} {n(cy + H * 2)}C{n(-L * 1.1)} {n(cy + H * 1.6)} {n(-L * 1.0)} {n(cy + H * .4)} {n(-L * .85)} {n(cy)}Z" fill="{shade(c, -.45)}"/>'
    elif name in ("rabbit", "bear", "polar-bear", "panda", "sheep", "deer"):
        tail = f'<circle cx="{n(-L * .98)}" cy="{n(cy - H * .1)}" r="{n(H * .26)}" fill="{shade(c, .4) if name != "panda" else "#fff"}"/>'
    elif name == "mouse":
        tail = f'<path d="M{n(-L * .9)} {n(cy + 4)}C{n(-L * 1.7)} {n(cy + 12)} {n(-L * 1.7)} {n(cy - 16)} {n(-L * 2.3)} {n(cy - 12)}" stroke="#F0A6B4" stroke-width="4.5" stroke-linecap="round" fill="none"/>'
    elif name == "pig":
        tail = f'<path d="M{n(-L * .95)} {n(cy - 6)}C{n(-L * 1.2)} {n(cy - 22)} {n(-L * 1.25)} {n(cy + 8)} {n(-L * 1.12)} {n(cy - 2)}C{n(-L * 1.05)} {n(cy - 12)} {n(-L * 1.3)} {n(cy - 18)} {n(-L * 1.36)} {n(cy - 6)}" stroke="{shade(c, -.14)}" stroke-width="5" stroke-linecap="round" fill="none"/>'
    else:
        tail = (f'<path d="M{n(-L * .92)} {n(cy - H * .3)}C{n(-L * 1.16)} {n(cy - H * .1)} {n(-L * 1.12)} {n(cy + H * .4)} {n(-L * 1.14)} {n(cy + H * .8)}" stroke="{shade(c, -.1)}" stroke-width="{n(max(5, lw * .3))}" stroke-linecap="round" fill="none"/>'
                f'<ellipse cx="{n(-L * 1.14)}" cy="{n(cy + H * .95)}" rx="6" ry="11" fill="{shade(c, -.45)}"/>')
    hx, hy = ndx, cy + ndy
    neck = ""
    long_neck = name in ("horse", "donkey", "zebra", "giraffe", "camel", "deer", "goat")
    if pose in ("sleep", "lie"):
        hx, hy = L * .98, -r * .92
        if name == "giraffe":
            hx = L * 1.4
    elif pose == "sit":
        hx, hy = L * .62, cy + ndy * 1.15 - H * .35
    if pose == "eat":
        hx, hy = L * 1.05 + r * .3, -r * 1.05
    if long_neck and pose not in ("sleep", "lie"):
        w = r * (1.0 if name != "giraffe" else .8)
        neck = (f'<path d="M{n(L * .62)} {n(cy - H * .1)}L{n(hx - r * .1)} {n(hy + r * .3)}" stroke="{c}" stroke-width="{n(w)}" stroke-linecap="round"/>')
        if name in ("horse", "zebra", "donkey"):
            neck += f'<path d="M{n(L * .42)} {n(cy - H * .6)}L{n(hx - r * .55)} {n(hy)}" stroke="{shade(c, -.45) if name != "zebra" else BLACK}" stroke-width="{n(r * .3)}" stroke-linecap="round"/>'
        if name == "giraffe":
            neck += "".join(f'<circle cx="{n(L * .62 + (hx - L * .62) * t)}" cy="{n(cy + (hy + r - cy) * t)}" r="7" fill="#C98B4A"/>' for t in (.2, .42, .64, .84))
    elif pose != "sleep" and not long_neck:
        neck = f'<path d="M{n(L * .5)} {n(cy - H * .1)}L{n(hx)} {n(hy)}" stroke="{c if name != "panda" else BLACK}" stroke-width="{n(min(H * 1.1, r * 1.3))}" stroke-linecap="round"/>'
        if name == "sheep":
            neck = ""
    hump = f'<path d="M{n(-L * .5)} {n(cy - H * .6)}C{n(-L * .3)} {n(cy - H * 2.2)} {n(L * .1)} {n(cy - H * 2.2)} {n(L * .32)} {n(cy - H * .6)}Z" fill="{c}"/>' if pat == "hump" else ""
    body = (hump + f'<ellipse cy="{n(cy)}" rx="{L}" ry="{H}" fill="{c}"/><path d="M{n(-L * .93)} {n(cy + H * .36)}C{n(-L * .5)} {n(cy + H * .75)} {n(L * .5)} {n(cy + H * .75)} {n(L * .93)} {n(cy + H * .36)}C{n(L * .7)} {n(cy + H * 1.02)} {n(-L * .7)} {n(cy + H * 1.02)} {n(-L * .93)} {n(cy + H * .36)}Z" fill="{shade(c, -.12)}"/>'
            f'<path d="M{n(-L * .6)} {n(cy - H * .62)}Q0 {n(cy - H * .95)} {n(L * .45)} {n(cy - H * .72)}" stroke="{shade(c, .35)}" stroke-width="{n(max(4, H * .12))}" stroke-linecap="round" fill="none" opacity=".7"/>')
    body += _pattern(pat, c, L, H, cy)
    if tilt:
        body = f'<g transform="rotate({tilt} {n(-L * .3)} {n(cy + H * .3)})">{body}</g>'
        tail = f'<g transform="translate(0 {n(leg * .55)})">{tail}</g>'
    m = "sleep" if pose == "sleep" else mood
    head_svg = f'<g transform="translate({n(hx)} {n(hy)}) scale({round(r / 40, 2)})">{head(c, m, look)}{hat}</g>'
    up = f'translate(0 {n(-leg * .5)})' if pose == "jump" else ""
    svg = tail + legs_far + neck + body + legs_near + head_svg
    if up:
        svg = f'<g transform="{up}">{svg}</g>'
    return svg, -(hy - r), (hx + r * .5, hy + r * .5), L
