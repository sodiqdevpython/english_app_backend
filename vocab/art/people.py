"""Odamlar va ikki oyoqli hayvon qahramonlar: gavda, holat (poza), kayfiyat, soch, kiyim, bosh kiyim."""
import random

from .core import INK, ArtError, color, ik, mix, n, shade

SKINS = ["#F8CDAE", "#F0B791", "#E2A47E", "#C98B5E", "#9A6A49"]
HAIR = {"black": "#2F2740", "dark": "#3E2B36", "brown": "#6B4230", "chestnut": "#8A5236", "blonde": "#EBBE6A",
        "ginger": "#D9743F", "grey": "#C3C3D2", "white": "#E9E8F1", "purple": "#7B5CD6", "pink": "#EF8FB6"}
TOPS = ["purple", "blue", "orange", "green", "coral", "teal", "periwinkle", "pink", "amber", "red", "lilac", "mint"]
BOTTOMS = ["navy", "charcoal", "#5A5F8C", "wood", "#46619E", "#6B6480"]

# leg, torso, head r, neck->head, yarim yelka, yarim bel, qo'l bo'g'inlari, qo'l/oyoq qalinligi
BODY = {
    "adult": dict(leg=118, torso=92, r=38, gap=33, sh=31, hw=25, arm=(47, 44), aw=19, lw=23),
    "kid": dict(leg=70, torso=64, r=37, gap=31, sh=23, hw=20, arm=(34, 32), aw=16, lw=19),
    "baby": dict(leg=30, torso=46, r=34, gap=27, sh=18, hw=20, arm=(23, 21), aw=15, lw=18),
    "beast": dict(leg=56, torso=82, r=46, gap=36, sh=29, hw=32, arm=(40, 37), aw=22, lw=27),
}

# Qo'llar: (o'ng qo'l uchi, chap qo'l uchi) — bo'yin nuqtasidan, qo'l uzunligi birligida
ARMS = {
    "rest": ((.42, 1.13), (-.42, 1.13)), "wave": ((.80, -.48), None), "wave2": ((.80, -.48), (-.80, -.48)),
    "point": ((1.28, .10), None), "point-up": ((.62, -.62), None), "point-down": ((.95, .95), None),
    "hips": ((.44, .74), (-.44, .74)), "crossed": ((-.24, .52), (.26, .62)), "think": ((.13, .10), (.20, .60)),
    "shrug": ((.95, .18), (-.95, .18)), "cheer": ((.66, -.72), (-.66, -.72)), "clap": ((.09, .34), (-.09, .34)),
    "hold": ((.17, .56), (-.17, .56)), "give": ((1.18, .42), None), "offer": ((1.10, .40), (.80, .50)),
    "carry": ((.42, .66), (-.42, .66)), "lift": ((.42, -.74), (-.42, -.74)), "call": ((.47, -.26), None),
    "read": ((.27, .50), (-.27, .50)), "eat": ((.24, -.06), None), "type": ((.92, .52), (.70, .58)),
    "push": ((1.18, .22), (1.0, .32)), "pull": ((1.05, .50), (.86, .58)), "throw": ((.50, -.70), (-.92, .16)),
    "pray": ((.05, .28), (-.05, .28)), "hug": ((1.08, .10), (-1.08, .10)), "cry": ((.17, -.36), (-.17, -.36)),
    "facepalm": ((.06, -.52), None), "ears": ((.45, -.36), (-.45, -.36)), "gasp": ((.10, -.10), (-.30, .10)),
    "salute": ((.40, -.60), None), "reach": ((.40, -.76), None), "stop": ((1.16, -.02), None),
    "strong": ((.72, -.36), (-.72, -.36)), "side": ((.66, .46), None), "both": ((.78, .30), (-.78, .30)),
    "back": ((.20, .80), (-.20, .80)), "sneak": ((.60, .16), (.18, .20)), "swing": ((.60, .82), (-.62, .78)),
    "runarms": ((.80, .34), (-.66, .60)), "scratch": ((.42, -.70), None), "heart": ((.08, .22), None),
    "belly": ((.10, .74), (-.10, .74)), "whisper": ((.52, -.20), None), "grab": ((1.05, .80), (.80, .88)),
}
# Oyoqlar: hip — son balandligi (oyoq uzunligi ulushi), oyoq uchlari (oyoq uzunligi birligida), lean — gavda qiyaligi
LEGS = {
    "stand": dict(hip=1, rf=(.17, 0), lf=(-.17, 0), arms="rest"),
    "walk": dict(hip=.95, rf=(.40, 0), lf=(-.44, -.05), lean=3, arms="swing"),
    "run": dict(hip=.92, rf=(.62, -.20), lf=(-.80, -.34), lean=12, arms="runarms"),
    "jump": dict(hip=1.0, rf=(.32, -.16), lf=(-.34, -.22), arms="cheer", up=52),
    "sit": dict(sit="side", arms="lap"), "sit-front": dict(sit="front", arms="lapf"),
    "sit-floor": dict(sit="floor", arms="rest"), "kneel": dict(hip=.56, rf=(.46, 0), lf=(-.42, -.03), arms="rest"),
    "crouch": dict(hip=.52, rf=(.36, 0), lf=(-.36, 0), lean=8, arms="read"),
    "kick": dict(hip=.98, rf=(.96, -.42), lf=(-.10, 0), lean=-8, arms="both"),
    "climb": dict(hip=.86, rf=(.26, -.36), lf=(-.22, 0), arms="lift"),
    "dance": dict(hip=.95, rf=(.22, 0), lf=(-.62, -.26), lean=-4, arms="danc"),
    "bow": dict(hip=1, rf=(.15, 0), lf=(-.15, 0), lean=42, arms="belly"),
    "slump": dict(hip=.97, rf=(.17, 0), lf=(-.17, 0), lean=9, arms="slack", tilt=14),
    "lean-back": dict(hip=.96, rf=(.34, 0), lf=(-.16, 0), lean=-14, arms="pull"),
    "lean": dict(hip=.92, rf=(.30, 0), lf=(-.52, 0), lean=16, arms="push"),
    "ride": dict(sit="ride", lean=10, arms="ridearms"), "step": dict(hip=.98, rf=(.36, -.36), lf=(-.16, 0), arms="swing"),
    "lie": dict(rf=(.14, 0), lf=(-.14, 0), turn=-90, arms="rest"),
    "sleep": dict(rf=(.14, 0), lf=(-.14, 0), turn=-90, arms="rest", mood="sleep"),
    "fall": dict(hip=.95, rf=(.42, -.16), lf=(-.40, -.06), turn=-62, arms="cheer", up=14),
    "trip": dict(hip=.95, rf=(.36, 0), lf=(-.50, -.30), turn=48, arms="offer", up=4),
    "fly": dict(hip=1, rf=(.12, 0), lf=(-.12, 0), turn=68, arms="lift", up=120),
    "swim": dict(hip=.97, rf=(.26, 0), lf=(-.26, 0), turn=78, arms="swimarms", up=10),
    "float": dict(hip=.96, rf=(.2, -.05), lf=(-.24, .02), arms="both", up=70),
}
ARMS.update({"lap": ((.62, .74), (.36, .82)), "lapf": ((.34, .92), (-.34, .92)), "danc": ((.86, -.50), (-.96, .40)),
             "slack": ((.34, 1.05), (-.34, 1.05)), "ridearms": ((1.02, .50), (.90, .56)),
             "swimarms": ((.55, -.80), (-.80, .50))})
# Qulaylik uchun: poza nomi -> (oyoq, qo'l)
COMBO = {"wait": ("stand", "crossed"), "tired": ("slump", None), "write": ("sit", "type"), "drive": ("sit", "type"),
         "win": ("jump", "cheer"), "pushing": ("lean", "push"), "pulling": ("lean-back", "pull"),
         "sneaking": ("crouch", "sneak"), "beg": ("kneel", "pray"), "propose": ("kneel", "give")}

MOODS = ["happy", "smile", "laugh", "sad", "cry", "angry", "scared", "surprised", "confused", "bored", "tired", "sleepy",
         "sleep", "love", "disgust", "proud", "shy", "sick", "neutral", "thinking", "smug", "wink", "shout", "dizzy",
         "ko", "cool", "worried", "calm", "excited", "pain", "evil", "tongue", "kiss", "focus"]
CRYING = {"cry"}


def _eye(kind, x, y, look, k=1.0):
    lx, ly = look
    e = INK
    if kind == "dot":
        return (f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(4.4 * k)}" ry="{n(5.4 * k)}" fill="{e}"/>'
                f'<circle cx="{n(x + 1.5)}" cy="{n(y - 2)}" r="{n(1.5 * k)}" fill="#fff"/>')
    if kind == "wide":
        return (f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(8.6 * k)}" fill="#fff"/>'
                f'<circle cx="{n(x + lx * .35)}" cy="{n(y + ly * .35)}" r="{n(3.8 * k)}" fill="{e}"/>')
    if kind == "spark":
        return (f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(7 * k)}" fill="{e}"/><circle cx="{n(x + 2.4)}" cy="{n(y - 2.6)}" '
                f'r="{n(2.6 * k)}" fill="#fff"/><circle cx="{n(x - 2.4)}" cy="{n(y + 2.6)}" r="{n(1.4 * k)}" fill="#fff"/>')
    if kind == "half":
        return (f'<ellipse cx="{n(x)}" cy="{n(y + 1)}" rx="{n(4.6 * k)}" ry="{n(3.8 * k)}" fill="{e}"/>'
                f'<path d="M{n(x - 7)} {n(y - 2)}H{n(x + 7)}" stroke="{e}" stroke-width="3.2" stroke-linecap="round"/>')
    d = {"closed": f"M{n(x - 6)} {n(y)}Q{n(x)} {n(y + 6)} {n(x + 6)} {n(y)}",
         "arc": f"M{n(x - 6)} {n(y + 3)}Q{n(x)} {n(y - 6)} {n(x + 6)} {n(y + 3)}",
         "line": f"M{n(x - 5)} {n(y)}H{n(x + 5)}",
         "x": f"M{n(x - 5)} {n(y - 5)}L{n(x + 5)} {n(y + 5)}M{n(x + 5)} {n(y - 5)}L{n(x - 5)} {n(y + 5)}",
         "gt": f"M{n(x - 5)} {n(y - 5)}L{n(x + 5)} {n(y)}L{n(x - 5)} {n(y + 5)}",
         "lt": f"M{n(x + 5)} {n(y - 5)}L{n(x - 5)} {n(y)}L{n(x + 5)} {n(y + 5)}"}.get(kind)
    if kind == "heart":
        return (f'<path d="M{n(x)} {n(y + 8)}C{n(x - 14)} {n(y - 2)} {n(x - 7)} {n(y - 11)} {n(x)} {n(y - 4)}'
                f'C{n(x + 7)} {n(y - 11)} {n(x + 14)} {n(y - 2)} {n(x)} {n(y + 8)}Z" fill="#E8596A"/>')
    return f'<path d="{d}" stroke="{e}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'


# mood: (chap ko'z, o'ng ko'z, qosh burchagi, qosh balandligi, og'iz)
FACES = {
    "happy": ("dot", "dot", 0, 0, "smile"), "smile": ("dot", "dot", 0, 0, "smile"),
    "laugh": ("arc", "arc", 0, -2, "open"), "sad": ("dot", "dot", -5, -1, "frown"),
    "cry": ("closed", "closed", -6, -1, "wail"), "angry": ("dot", "dot", 7, 3, "frown"),
    "scared": ("wide", "wide", -4, -7, "wavy"), "surprised": ("wide", "wide", 0, -8, "o"),
    "confused": ("dot", "dot", 0, 0, "skew"), "bored": ("half", "half", 0, 1, "flat"),
    "tired": ("half", "half", -3, 1, "smallfrown"), "sleepy": ("closed", "closed", 0, 0, "smallo"),
    "sleep": ("closed", "closed", 0, 0, "small"), "love": ("heart", "heart", 0, -4, "smile"),
    "disgust": ("line", "half", 5, 2, "yuck"), "proud": ("arc", "arc", 0, -3, "smile"),
    "shy": ("dot", "dot", -3, -2, "small"), "sick": ("half", "half", -5, 0, "wavy"),
    "neutral": ("dot", "dot", 0, 0, "flat"), "thinking": ("dot", "dot", 0, -3, "skewsmall"),
    "smug": ("half", "half", 2, 0, "smirk"), "wink": ("dot", "arc", 0, -1, "smile"),
    "shout": ("dot", "dot", 7, 3, "big"), "dizzy": ("x", "x", -3, -2, "wavy"), "ko": ("x", "x", 0, 0, "tongue"),
    "cool": ("dot", "dot", 0, 0, "smirk"), "worried": ("dot", "dot", -6, -3, "smallfrown"),
    "calm": ("closed", "closed", 0, -1, "small"), "excited": ("spark", "spark", 0, -5, "open"),
    "pain": ("gt", "lt", 0, 2, "grit"), "evil": ("dot", "dot", 8, 3, "grin"), "tongue": ("dot", "arc", 0, -1, "tongue"),
    "kiss": ("closed", "closed", 0, -1, "kiss"), "focus": ("dot", "dot", 4, 2, "small"),
}


def _mouth(kind, x, y):
    s = f'stroke="{INK}" stroke-width="3" stroke-linecap="round" fill="none"'
    lines = {
        "smile": f"M{n(x - 9)} {n(y - 1)}Q{n(x)} {n(y + 8)} {n(x + 9)} {n(y - 1)}",
        "small": f"M{n(x - 5)} {n(y)}Q{n(x)} {n(y + 4)} {n(x + 5)} {n(y)}",
        "frown": f"M{n(x - 9)} {n(y + 5)}Q{n(x)} {n(y - 5)} {n(x + 9)} {n(y + 5)}",
        "smallfrown": f"M{n(x - 6)} {n(y + 3)}Q{n(x)} {n(y - 3)} {n(x + 6)} {n(y + 3)}",
        "flat": f"M{n(x - 7)} {n(y + 1)}H{n(x + 7)}",
        "skew": f"M{n(x - 8)} {n(y + 4)}Q{n(x - 2)} {n(y - 3)} {n(x + 9)} {n(y - 1)}",
        "skewsmall": f"M{n(x - 3)} {n(y + 1)}L{n(x + 7)} {n(y - 2)}",
        "smirk": f"M{n(x - 6)} {n(y + 1)}Q{n(x + 4)} {n(y + 5)} {n(x + 10)} {n(y - 4)}",
        "wavy": f"M{n(x - 10)} {n(y + 2)}Q{n(x - 6)} {n(y - 4)} {n(x - 2)} {n(y + 1)}T{n(x + 5)} {n(y + 1)}T{n(x + 11)} {n(y)}",
    }
    if kind in lines:
        return f'<path d="{lines[kind]}" {s}/>'
    if kind == "open":
        return (f'<path d="M{n(x - 12)} {n(y - 3)}H{n(x + 12)}C{n(x + 11)} {n(y + 15)} {n(x - 11)} {n(y + 15)} {n(x - 12)} '
                f'{n(y - 3)}Z" fill="#8E2F45"/><path d="M{n(x - 6)} {n(y + 8)}Q{n(x)} {n(y + 3)} {n(x + 6)} {n(y + 8)}'
                f'Q{n(x)} {n(y + 12)} {n(x - 6)} {n(y + 8)}Z" fill="#F2849B"/>')
    if kind == "big":
        return f'<ellipse cx="{n(x)}" cy="{n(y + 5)}" rx="11" ry="12" fill="#8E2F45"/><ellipse cx="{n(x)}" cy="{n(y + 12)}" rx="7" ry="4" fill="#F2849B"/>'
    if kind == "wail":
        return f'<path d="M{n(x - 10)} {n(y + 10)}C{n(x - 9)} {n(y - 7)} {n(x + 9)} {n(y - 7)} {n(x + 10)} {n(y + 10)}Z" fill="#8E2F45"/>'
    if kind == "o":
        return f'<ellipse cx="{n(x)}" cy="{n(y + 3)}" rx="6" ry="8" fill="#8E2F45"/>'
    if kind == "smallo":
        return f'<ellipse cx="{n(x)}" cy="{n(y + 2)}" rx="4" ry="5" fill="#8E2F45"/>'
    if kind == "kiss":
        return f'<path d="M{n(x - 2)} {n(y - 4)}Q{n(x + 5)} {n(y - 2)} {n(x)} {n(y + 1)}Q{n(x + 5)} {n(y + 4)} {n(x - 2)} {n(y + 6)}" {s}/>'
    if kind in ("grit", "grin"):
        return (f'<rect x="{n(x - 11)}" y="{n(y - 4)}" width="22" height="11" rx="5" fill="#fff" stroke="{INK}" '
                f'stroke-width="2.6"/><path d="M{n(x - 4)} {n(y - 4)}V{n(y + 7)}M{n(x + 4)} {n(y - 4)}V{n(y + 7)}" '
                f'stroke="{INK}" stroke-width="1.6"/>')
    if kind == "tongue":
        return (f'<path d="M{n(x - 2)} {n(y + 1)}H{n(x + 9)}V{n(y + 8)}C{n(x + 9)} {n(y + 15)} {n(x - 2)} {n(y + 15)} {n(x - 2)} '
                f'{n(y + 8)}Z" fill="#F2849B"/><path d="M{n(x - 9)} {n(y)}Q{n(x)} {n(y + 5)} {n(x + 10)} {n(y)}" {s}/>')
    if kind == "yuck":
        return (f'<path d="M{n(x - 9)} {n(y + 4)}Q{n(x)} {n(y - 5)} {n(x + 9)} {n(y + 4)}" {s}/><path d="M{n(x - 3)} {n(y + 1)}'
                f'H{n(x + 5)}V{n(y + 9)}C{n(x + 5)} {n(y + 14)} {n(x - 3)} {n(y + 14)} {n(x - 3)} {n(y + 9)}Z" fill="#F2849B"/>')
    return ""


def face(mood, look=(0, 0), *, eye_dx=14, eye_y=1, mouth_y=17, brows="#4A3550", blush=True, k=1.0):
    """Yuz chizig'i: r=40 li bosh markaziga nisbatan. look — nigoh yo'nalishi bo'yicha siljish."""
    if mood not in FACES:
        raise ArtError(f"noma'lum kayfiyat: {mood}")
    left, right, tilt, lift, mouth = FACES[mood]
    lx, ly = look
    if mood == "thinking" and look == (0, 0):
        lx, ly = 4, -4
    out = []
    if blush:
        strong = mood in ("shy", "love", "kiss")
        for s in (-1, 1):
            out.append(f'<ellipse cx="{n(lx + s * (eye_dx + 10))}" cy="{n(ly + eye_y + 12)}" rx="7" ry="4.5" fill="#F2839F" '
                       f'opacity="{".75" if strong else ".4"}"/>')
    if mood == "cool":
        y = ly + eye_y
        out.append(f'<path d="M{n(lx - eye_dx - 11)} {n(y - 8)}H{n(lx + eye_dx + 11)}V{n(y - 2)}C{n(lx + eye_dx + 10)} {n(y + 12)} '
                   f'{n(lx + 5)} {n(y + 11)} {n(lx + 3)} {n(y - 2)}H{n(lx - 3)}C{n(lx - 5)} {n(y + 11)} {n(lx - eye_dx - 10)} '
                   f'{n(y + 12)} {n(lx - eye_dx - 11)} {n(y - 2)}Z" fill="{INK}"/><path d="M{n(lx - eye_dx - 5)} {n(y - 3)}l6 0'
                   f'M{n(lx + eye_dx - 3)} {n(y - 3)}l6 0" stroke="#8FA3FF" stroke-width="3" stroke-linecap="round"/>')
    else:
        out.append(_eye(left, lx - eye_dx, ly + eye_y, look, k) + _eye(right, lx + eye_dx, ly + eye_y, look, k))
        if brows and mood not in ("sleep", "calm", "cool"):
            by = ly + eye_y - 12 + lift
            a = b = tilt
            if mood in ("confused", "thinking", "smug"):
                a, b = 0, -5
            out.append(f'<path d="M{n(lx - eye_dx - 7)} {n(by - a / 2)}L{n(lx - eye_dx + 6)} {n(by + a / 2)}M{n(lx + eye_dx + 7)} '
                       f'{n(by - (a if a == b else 0) / 2 + (b if a != b else 0))}L{n(lx + eye_dx - 6)} '
                       f'{n(by + (a if a == b else 0) / 2 + (b if a != b else 0))}" stroke="{brows}" stroke-width="3.4" '
                       f'stroke-linecap="round" fill="none"/>')
    if mouth_y is not None:
        out.append(_mouth(mouth, lx, ly + mouth_y))
    if mood == "cry":
        for s in (-1, 1):
            x, y = lx + s * eye_dx, ly + eye_y + 6
            out.append(f'<path d="M{n(x - 3)} {n(y)}H{n(x + 3)}L{n(x + 4)} {n(y + 20)}Q{n(x)} {n(y + 26)} {n(x - 4)} {n(y + 20)}Z" '
                       f'fill="#7CC4F5" opacity=".9"/>')
    if mood in ("sad", "pain"):
        x, y = lx + eye_dx + 4, ly + eye_y + 9
        out.append(f'<path d="M{n(x)} {n(y - 3)}C{n(x + 6)} {n(y + 5)} {n(x + 4)} {n(y + 10)} {n(x)} {n(y + 10)}C{n(x - 4)} '
                   f'{n(y + 10)} {n(x - 6)} {n(y + 5)} {n(x)} {n(y - 3)}Z" fill="#7CC4F5"/>')
    if mood in ("worried", "scared", "sick", "tired"):
        out.append('<path d="M33 -30C40 -20 39 -13 33 -13C27 -13 26 -20 33 -30Z" fill="#7CC4F5"/>')
    return "".join(out)


# --- soch va bosh kiyim (r=40 bosh koordinatasida) ---------------------------------------------------------------

def _hair(style, c):
    """(orqa qatlam, old qatlam)"""
    d = shade(c, -.18)
    top = f'<path d="M-40 0C-45 -34 -24 -49 2 -48C28 -48 45 -32 40 0C37 -9 34 -16 29 -21C10 -15 -12 -17 -27 -25C-34 -18 -37 -9 -40 0Z" fill="{c}"/>'
    mid = f'<path d="M0 -48C-28 -48 -44 -28 -41 4C-35 -10 -18 -22 0 -31C18 -22 35 -10 41 4C44 -28 28 -48 0 -48Z" fill="{c}"/>'
    if style == "short":
        return "", top
    if style == "side":
        return "", (f'<path d="M-40 2C-46 -34 -20 -52 8 -49C32 -47 44 -30 40 2C38 -8 35 -14 31 -18C16 -16 0 -20 -12 -32C-16 -20 '
                    f'-34 -16 -40 2Z" fill="{c}"/>')
    if style == "spiky":
        return "", (f'<path d="M-40 0L-46 -20L-36 -26L-38 -44L-22 -42L-16 -58L-2 -46L12 -60L18 -44L36 -48L34 -30L46 -22L40 0'
                    f'C36 -10 34 -16 29 -21C10 -15 -12 -17 -27 -24C-34 -18 -37 -9 -40 0Z" fill="{c}"/>')
    if style == "curly":
        spots = [(-34, -14, 13), (-28, -32, 15), (-10, -43, 16), (10, -44, 16), (28, -33, 15), (35, -14, 13), (0, -30, 15)]
        return "", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r in spots)
    if style == "buzz":
        return "", f'<path d="M-39 -8C-40 -34 -22 -44 0 -44C22 -44 40 -34 39 -8C32 -22 20 -28 0 -28C-20 -28 -32 -22 -39 -8Z" fill="{c}" opacity=".75"/>'
    if style == "bald":
        return "", '<ellipse cx="-12" cy="-26" rx="11" ry="6" fill="#fff" opacity=".35" transform="rotate(-24 -12 -26)"/>'
    if style == "sides":
        return "", (f'<circle cx="-38" cy="-6" r="10" fill="{c}"/><circle cx="38" cy="-6" r="10" fill="{c}"/>'
                    f'<circle cx="-37" cy="6" r="8" fill="{c}"/><circle cx="37" cy="6" r="8" fill="{c}"/>')
    if style == "long":
        return (f'<path d="M-42 -8C-46 -56 46 -56 42 -8C44 18 50 40 46 62C24 72 -24 72 -46 62C-50 40 -44 18 -42 -8Z" fill="{d}"/>', mid)
    if style == "wavy":
        return (f'<path d="M-40 -14C-46 -58 46 -58 40 -14C54 -2 40 14 50 28C58 44 44 60 30 56C12 66 -12 66 -30 56C-44 60 -58 44 -50 28'
                f'C-40 14 -54 -2 -40 -14Z" fill="{d}"/>', mid)
    if style == "bob":
        return (f'<path d="M-42 -8C-46 -56 46 -56 42 -8C46 10 48 22 44 32C24 40 -24 40 -44 32C-48 22 -46 10 -42 -8Z" fill="{d}"/>',
                f'<path d="M-41 4C-46 -34 -26 -49 0 -49C26 -49 46 -34 41 4C39 -8 36 -14 33 -17C12 -20 -12 -20 -33 -17C-36 -14 -39 -8 -41 4Z" fill="{c}"/>')
    if style == "bun":
        return f'<circle cx="0" cy="-54" r="18" fill="{d}"/>', mid
    if style == "ponytail":
        return (f'<path d="M26 -36C58 -46 66 -14 58 14C56 28 46 36 44 32C48 12 44 -12 24 -20Z" fill="{d}"/>', mid)
    if style in ("pigtails", "braids"):
        side = "".join(f'<path d="M{s * 34} -10C{s * 58} -14 {s * 62} 20 {s * 52} 42C{s * 44} 40 {s * 40} 12 {s * 34} -10Z" fill="{d}"/>'
                       f'<circle cx="{s * 38}" cy="-8" r="6" fill="#F59CBB"/>' for s in (-1, 1))
        if style == "braids":
            side = "".join("".join(f'<ellipse cx="{s * (40 + i)}" cy="{4 + i * 15}" rx="9" ry="10" fill="{d}"/>' for i in range(5))
                           + f'<circle cx="{s * 45}" cy="74" r="5" fill="#E8596A"/>' for s in (-1, 1))
        return side, mid
    if style == "afro":
        return f'<circle cx="0" cy="-14" r="58" fill="{d}"/>', f'<path d="M-40 0C-50 -40 -24 -56 0 -56C24 -56 50 -40 40 0C34 -18 20 -26 0 -26C-20 -26 -34 -18 -40 0Z" fill="{c}"/>'
    if style == "scarf":
        return (f'<path d="M-46 -4C-50 -62 50 -62 46 -4C48 22 44 40 56 66C30 82 -30 82 -56 66C-44 40 -48 22 -46 -4Z" fill="{d}"/>',
                f'<path fill-rule="evenodd" d="M0 -53C-34 -53 -48 -28 -45 2C-44 30 -24 46 0 47C24 46 44 30 45 2C48 -28 34 -53 0 -53ZM0 -31C20 '
                f'-31 32 -16 31 4C30 26 16 38 0 38C-16 38 -30 26 -31 4C-32 -16 -20 -31 0 -31Z" fill="{c}"/>'
                f'<path d="M-30 34C-10 50 14 50 32 32C40 48 34 66 14 74C-6 70 -26 58 -30 34Z" fill="{c}"/>'
                f'<path d="M-18 46C-4 58 14 60 24 54" stroke="{d}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    if style == "headscarf":  # orqaga bog'langan ro'mol
        return (f'<path d="M20 20C44 24 54 48 44 60C34 50 26 40 14 34Z" fill="{d}"/>',
                f'<path d="M-42 6C-48 -36 -26 -52 0 -52C26 -52 48 -36 42 6C36 -14 22 -24 0 -26C-22 -24 -36 -14 -42 6Z" fill="{c}"/>'
                f'<circle cx="-20" cy="-36" r="4" fill="#fff" opacity=".7"/><circle cx="4" cy="-40" r="4" fill="#fff" opacity=".7"/>'
                f'<circle cx="26" cy="-32" r="4" fill="#fff" opacity=".7"/>')
    raise ArtError(f"noma'lum soch: {style}")


HAIRS = ["short", "side", "spiky", "curly", "buzz", "bald", "sides", "long", "wavy", "bob", "bun", "ponytail", "pigtails",
         "braids", "afro", "scarf", "headscarf"]


def _hat(kind, c):
    d, li = shade(c, -.2), shade(c, .3)
    if kind == "cap":
        return f'<path d="M-41 -14C-42 -44 -22 -56 0 -56C24 -56 42 -44 41 -14Z" fill="{c}"/><path d="M4 -18C30 -24 58 -18 66 -8C50 -10 24 -10 4 -12Z" fill="{d}"/><circle cy="-56" r="4" fill="{d}"/>'
    if kind == "beanie":
        return f'<path d="M-41 -16C-42 -52 -20 -60 0 -60C20 -60 42 -52 41 -16Z" fill="{c}"/><rect x="-44" y="-26" width="88" height="17" rx="8" fill="{d}"/><circle cy="-64" r="9" fill="{li}"/>'
    if kind == "chef":
        return '<path d="M-32 -22L-34 -46C-54 -52 -46 -80 -24 -74C-16 -92 16 -92 24 -74C46 -80 54 -52 34 -46L32 -22Z" fill="#fff"/><path d="M-32 -22L-33 -36H33L32 -22Z" fill="#DDD8F2"/><path d="M-12 -44V-58M10 -44V-60" stroke="#DDD8F2" stroke-width="3" stroke-linecap="round"/>'
    if kind == "crown":
        return '<path d="M-32 -24L-38 -60L-18 -44L0 -68L18 -44L38 -60L32 -24Z" fill="#F2B632"/><path d="M-32 -24L-34 -34H34L32 -24Z" fill="#D9962B"/><circle cy="-42" r="5" fill="#E8596A"/><circle cx="-20" cy="-36" r="3.5" fill="#5B8DEF"/><circle cx="20" cy="-36" r="3.5" fill="#46AB79"/>'
    if kind == "tiara":
        return '<path d="M-26 -34C-14 -42 14 -42 26 -34L20 -46L10 -44L0 -58L-10 -44L-20 -46Z" fill="#F2B632"/><circle cy="-46" r="4" fill="#F59CBB"/>'
    if kind == "police":
        return f'<path d="M-46 -34C-44 -62 44 -62 46 -34L36 -22H-36Z" fill="{c}"/><path d="M-36 -26H36L38 -14C16 -20 -16 -20 -38 -14Z" fill="#2C2844"/><path d="M0 -52L8 -46L5 -36H-5L-8 -46Z" fill="#F2B632"/>'
    if kind == "hardhat":
        return f'<path d="M-40 -18C-42 -48 -22 -60 0 -60C22 -60 42 -48 40 -18Z" fill="{c}"/><rect x="-50" y="-24" width="100" height="11" rx="5" fill="{d}"/><path d="M-10 -58C-6 -62 6 -62 10 -58V-24H-10Z" fill="{li}"/>'
    if kind == "fire":
        return f'<path d="M-40 -18C-42 -50 -22 -62 0 -62C22 -62 42 -50 40 -18Z" fill="{c}"/><path d="M-58 -14C-40 -28 40 -28 58 -14C40 -10 -40 -10 -58 -14Z" fill="{d}"/><path d="M0 -58L12 -50V-32L0 -24L-12 -32V-50Z" fill="#FFD25E"/>'
    if kind == "doppi":
        return '<path d="M-36 -26L-32 -56C-14 -64 14 -64 32 -56L36 -26C14 -34 -14 -34 -36 -26Z" fill="#2E3A5C"/><path d="M-36 -26L-35 -34C-14 -42 14 -42 35 -34L36 -26C14 -34 -14 -34 -36 -26Z" fill="#fff"/><path d="M-18 -44C-10 -56 -4 -50 -8 -42M18 -44C10 -56 4 -50 8 -42M-4 -56C0 -62 4 -58 0 -50" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/>'
    if kind == "straw":
        return f'<path d="M-34 -24C-34 -56 34 -56 34 -24Z" fill="{c}"/><path d="M-68 -18C-40 -34 40 -34 68 -18C40 -10 -40 -10 -68 -18Z" fill="{li}"/><path d="M-34 -26C-20 -32 20 -32 34 -26L34 -34C20 -40 -20 -40 -34 -34Z" fill="#E8596A"/>'
    if kind == "wizard":
        return f'<path d="M-40 -22C-20 -60 0 -84 26 -104C24 -76 30 -48 42 -22Z" fill="{c}"/><path d="M-58 -16C-30 -32 30 -32 58 -16C30 -10 -30 -10 -58 -16Z" fill="{d}"/><path d="M-4 -58l4 8 8 1-6 6 2 8-8-4-7 4 1-8-6-6 9-1z" fill="#FFD25E"/>'
    if kind == "witch":
        return _hat("wizard", "charcoal" if c == "#6542F5" else c).replace("#FFD25E", "#B9A7FF")
    if kind == "santa":
        return '<path d="M-40 -18C-34 -60 20 -72 52 -38C38 -42 34 -34 40 -18Z" fill="#E8596A"/><rect x="-46" y="-28" width="90" height="17" rx="8" fill="#fff"/><circle cx="54" cy="-34" r="10" fill="#fff"/>'
    if kind == "party":
        return f'<path d="M-24 -32L0 -88L24 -32C10 -38 -10 -38 -24 -32Z" fill="{c}"/><path d="M-16 -50L12 -60M-20 -40L18 -48" stroke="#FFD25E" stroke-width="5"/><circle cy="-88" r="7" fill="#F59CBB"/>'
    if kind == "grad":
        return '<path d="M-30 -20V-42H30V-20C12 -28 -12 -28 -30 -20Z" fill="#35314F"/><path d="M-60 -48L0 -70L60 -48L0 -28Z" fill="#4A4763"/><path d="M0 -48L44 -42V-18" stroke="#FFD25E" stroke-width="4" fill="none"/><circle cx="44" cy="-14" r="6" fill="#FFD25E"/>'
    if kind == "cowboy":
        return f'<path d="M-30 -26C-36 -66 -14 -58 0 -54C14 -58 36 -66 30 -26Z" fill="{c}"/><path d="M-70 -34C-50 -14 50 -14 70 -34C62 -4 -62 -4 -70 -34Z" fill="{d}"/><path d="M-31 -30H31V-38H-31Z" fill="{shade(c, -.4)}"/>'
    if kind == "headphones":
        return f'<path d="M-42 2C-46 -62 46 -62 42 2" stroke="{d}" stroke-width="8" fill="none"/><rect x="-52" y="-12" width="17" height="30" rx="8" fill="{c}"/><rect x="35" y="-12" width="17" height="30" rx="8" fill="{c}"/>'
    if kind == "knight":
        return '<path fill-rule="evenodd" d="M-44 38V-10C-44 -44 -24 -56 0 -56C24 -56 44 -44 44 -10V38C20 48 -20 48 -44 38ZM-30 -8V22H30V-8Z" fill="#CFD2E0"/><path d="M-44 -10H44V-18H-44Z" fill="#A9A9BD"/><path d="M0 -56C10 -84 40 -80 48 -60C32 -66 18 -60 6 -46Z" fill="#E8596A"/>'
    if kind == "nurse":
        return '<path d="M-30 -30C-34 -56 34 -56 30 -30C12 -38 -12 -38 -30 -30Z" fill="#fff"/><path d="M-3 -51H3V-46H8V-40H3V-35H-3V-40H-8V-46H-3Z" fill="#E8596A"/>'
    if kind == "soldier":
        return '<path d="M-42 -12C-44 -46 -24 -58 0 -58C24 -58 44 -46 42 -12C16 -20 -16 -20 -42 -12Z" fill="#6E8052"/><path d="M-42 -12C-16 -20 16 -20 42 -12L44 -20C16 -28 -16 -28 -44 -20Z" fill="#566540"/><ellipse cx="-14" cy="-42" rx="9" ry="5" fill="#8C9A4B"/><ellipse cx="16" cy="-38" rx="8" ry="5" fill="#8C9A4B"/>'
    if kind == "pirate":
        return '<path d="M-56 -20C-50 -62 50 -62 56 -20C30 -34 -30 -34 -56 -20Z" fill="#35314F"/><circle cy="-42" r="8" fill="#fff"/><path d="M-12 -30L12 -34M-12 -34L12 -30" stroke="#fff" stroke-width="4" stroke-linecap="round"/><circle cx="-3" cy="-43" r="2" fill="#35314F"/><circle cx="3" cy="-43" r="2" fill="#35314F"/>'
    if kind == "tophat":
        return f'<path d="M-28 -26L-32 -84H32L28 -26Z" fill="{c}"/><rect x="-46" y="-32" width="92" height="11" rx="5" fill="{d}"/><path d="M-29 -32L-30 -46H30L29 -32Z" fill="#E8596A"/>'
    if kind == "beret":
        return f'<path d="M-46 -26C-48 -58 40 -66 48 -34C30 -26 -20 -22 -46 -26Z" fill="{c}"/><path d="M4 -58L8 -68" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    if kind == "bike":
        return f'<path d="M-42 -14C-46 -50 -20 -60 2 -60C28 -60 48 -44 42 -14Z" fill="{c}"/><path d="M-22 -20C-24 -40 -18 -50 -12 -56M8 -20C8 -40 10 -50 14 -57" stroke="{d}" stroke-width="6"/><path d="M-36 -14L-22 34M36 -14L22 34" stroke="{INK}" stroke-width="3" fill="none"/>'
    if kind == "bow":
        return f'<path d="M14 -42C2 -58 -8 -44 -4 -34C2 -30 10 -34 14 -40C18 -34 28 -30 32 -36C38 -46 26 -58 14 -42Z" fill="{c}"/><circle cx="14" cy="-41" r="5" fill="{d}"/>'
    if kind == "flowers":
        return "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{f}"/><circle cx="{x}" cy="{y}" r="3" fill="#FFD25E"/>' for x, y, f in
                       [(-32, -26, "#F59CBB"), (-18, -38, "#B9A7FF"), (0, -43, "#FF8A73"), (18, -38, "#F59CBB"), (32, -26, "#8FA3FF")])
    if kind == "halo":
        return '<ellipse cy="-62" rx="28" ry="8" fill="none" stroke="#FFD25E" stroke-width="6"/>'
    if kind == "horns":
        return '<path d="M-30 -30C-44 -44 -40 -58 -34 -64C-32 -50 -24 -44 -16 -40ZM30 -30C44 -44 40 -58 34 -64C32 -50 24 -44 16 -40Z" fill="#E8596A"/>'
    if kind == "bandage":
        return '<path d="M-41 -8C-40 -22 -36 -30 -30 -36C-10 -26 20 -26 32 -34C38 -26 40 -18 41 -8C20 -16 -20 -16 -41 -8Z" fill="#fff"/><path d="M-20 -26L-12 -18M4 -26V-16" stroke="#DDD8F2" stroke-width="3"/>'
    if kind == "sleepcap":
        return f'<path d="M-40 -18C-34 -60 30 -70 62 -10C48 -26 40 -26 40 -18Z" fill="{c}"/><rect x="-44" y="-28" width="88" height="15" rx="7" fill="#fff"/><circle cx="63" cy="-6" r="9" fill="#fff"/>'
    if kind == "turban":
        return f'<path d="M-44 -14C-52 -62 52 -62 44 -14C20 -26 -20 -26 -44 -14Z" fill="{c}"/><path d="M-40 -24C-10 -56 20 -50 42 -26M-44 -16C-20 -44 10 -40 30 -22" stroke="{d}" stroke-width="4" fill="none"/>'
    if kind == "space":
        return '<circle r="56" fill="#CFE6FF" opacity=".38"/><circle r="56" fill="none" stroke="#fff" stroke-width="8"/><path d="M-36 -26C-28 -38 -16 -42 -8 -44" stroke="#fff" stroke-width="7" stroke-linecap="round" fill="none"/>'
    if kind == "clown":
        return '<circle cx="-42" cy="-14" r="19" fill="#FF8A73"/><circle cx="42" cy="-14" r="19" fill="#FF8A73"/><path d="M-18 -36L2 -78L20 -36C6 -42 -6 -42 -18 -36Z" fill="#6542F5"/><circle cx="2" cy="-78" r="7" fill="#FFD25E"/>'
    raise ArtError(f"noma'lum bosh kiyim: {kind}")


HATS = {"cap": "purple", "beanie": "teal", "chef": "white", "crown": "gold", "tiara": "gold", "police": "navy",
        "hardhat": "yellow", "fire": "red", "doppi": "navy", "straw": "#E9C46A", "wizard": "purple", "witch": "charcoal",
        "santa": "red", "party": "purple", "grad": "black", "cowboy": "brown", "headphones": "purple", "knight": "silver",
        "nurse": "white", "soldier": "olive", "pirate": "black", "tophat": "black", "beret": "red", "bike": "orange",
        "bow": "pink", "flowers": "pink", "halo": "gold", "horns": "red", "bandage": "white", "sleepcap": "periwinkle",
        "turban": "white", "space": "white", "clown": "coral"}

OUTFITS = {"tshirt", "shirt", "suit", "dress", "coat", "sweater", "labcoat", "apron", "police-uniform", "chef-coat",
           "army", "fire-suit", "overalls", "stripes", "robe", "pajamas", "sport", "chapan", "atlas", "vest", "gown",
           "space-suit", "armor", "tank", "hoodie", "raincoat", "swimwear", "cape"}
LONG = {"shirt", "suit", "coat", "sweater", "labcoat", "police-uniform", "chef-coat", "army", "fire-suit", "robe", "pajamas",
        "chapan", "space-suit", "armor", "hoodie", "raincoat", "gown"}
SKIRTED = {"dress", "atlas", "gown"}
SKIRT_LONG = {"gown", "robe", "chapan"}

# Kasb/rol -> standart belgilar
ROLES = {
    "man": [], "woman": [], "boy": [], "girl": [], "grandpa": [], "grandma": [], "baby": [], "person": [], "teen": [],
    "doctor": ["man", "labcoat", "stetho"], "nurse": ["woman", "shirt", "top=sky", "hat=nurse", "bun"],
    "teacher": ["woman", "shirt", "top=teal", "glasses", "bun"], "chef": ["man", "chef-coat", "hat=chef", "mustache"],
    "policeman": ["man", "police-uniform", "hat=police"], "firefighter": ["man", "fire-suit", "hat=fire"],
    "soldier": ["man", "army", "hat=soldier"], "farmer": ["man", "overalls", "hat=straw"],
    "builder": ["man", "vest", "hat=hardhat"], "scientist": ["woman", "labcoat", "glasses", "bob"],
    "businessman": ["man", "suit"], "businesswoman": ["woman", "suit", "bob"], "boss": ["man", "suit", "mustache", "hc=grey"],
    "judge": ["man", "robe", "top=black", "hc=white", "curly"], "king": ["man", "robe", "top=red", "hat=crown", "beard"],
    "queen": ["woman", "gown", "top=purple", "hat=crown", "long"], "prince": ["man", "suit", "top=blue", "hat=crown"],
    "princess": ["girl", "gown", "top=pink", "hat=tiara", "long"], "knight": ["man", "armor", "hat=knight"],
    "wizard": ["man", "robe", "top=purple", "hat=wizard", "beard", "hc=white"],
    "witch": ["woman", "dress", "top=charcoal", "hat=witch", "long"], "pirate": ["man", "stripes", "hat=pirate", "beard"],
    "thief": ["man", "stripes", "top=charcoal", "hat=beanie:black", "robber"], "astronaut": ["man", "space-suit", "hat=space"],
    "artist": ["woman", "apron", "hat=beret", "bob"], "student": ["teen", "hoodie", "bag"], "waiter": ["man", "vest-black"],
    "waitress": ["woman", "apron", "ponytail"], "pilot": ["man", "police-uniform", "top=white", "hat=police"],
    "mechanic": ["man", "overalls", "hat=cap:blue"], "athlete": ["man", "sport", "top=red"], "clown": ["man", "overalls", "top=yellow",
    "hat=clown", "nose"], "magician": ["man", "suit", "top=black", "hat=tophat", "cape"], "hero": ["man", "sweater", "top=blue", "cape", "mask"],
    "angel": ["girl", "dress", "top=white", "hat=halo", "wings"], "santa": ["man", "sweater", "top=red", "hat=santa", "beard", "hc=white"],
    "bride": ["woman", "gown", "top=white", "hat=flowers", "long"], "groom": ["man", "suit", "top=black"],
    "singer": ["woman", "dress", "top=magenta", "wavy"], "worker": ["man", "overalls", "hat=cap:orange"],
    "schoolgirl": ["girl", "shirt", "top=white", "skirt", "bottom=navy", "pigtails", "bag"], "schoolboy": ["boy", "shirt", "top=white", "bag"],
    "dancer": ["woman", "dress", "top=pink", "bun"], "detective": ["man", "coat", "top=tan", "hat=cowboy:tan"],
    "coach": ["man", "sport", "top=orange", "hat=cap:orange"], "patient": ["man", "pajamas", "top=sky", "hat=bandage"],
    "beggar": ["man", "coat", "top=#8A7C74", "beard"], "uzbek-man": ["man", "chapan", "hat=doppi"], "uzbek-boy": ["boy", "shirt", "top=white", "hat=doppi"],
    "uzbek-woman": ["woman", "atlas", "braids"], "uzbek-girl": ["girl", "atlas", "braids"], "bobo": ["grandpa", "chapan", "hat=doppi", "beard"],
    "buvi": ["grandma", "atlas", "headscarf"], "mother": ["woman", "dress"], "father": ["man", "shirt"],
    "secretary": ["woman", "shirt", "glasses", "bun"], "politician": ["man", "suit", "top=navy", "hc=grey"],
    "reporter": ["woman", "suit", "top=coral", "bob"], "scout": ["boy", "shirt", "top=olive", "hat=cap:olive"],
}
TRAITS = {"glasses", "mustache", "beard", "stetho", "bag", "cape", "mask", "robber", "nose", "wings", "skirt", "fat",
          "thin", "tall", "freckles", "vest-black", "facemask", "earrings", "scar"}


def _limb(ax, ay, jx, jy, bx, by, w, c1, c2=None):
    """Ikki bo'g'inli yumaloq qo'l/oyoq; c2 — pastki bo'g'in rangi (boshqacha bo'lsa)."""
    if c2 is None or c2 == c1:
        return (f'<path d="M{n(ax)} {n(ay)}L{n(jx)} {n(jy)}L{n(bx)} {n(by)}" stroke="{c1}" stroke-width="{n(w)}" '
                f'stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    return (f'<path d="M{n(ax)} {n(ay)}L{n(jx)} {n(jy)}L{n(bx)} {n(by)}" stroke="{c2}" stroke-width="{n(w * .86)}" '
            f'stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
            f'<path d="M{n(ax)} {n(ay)}L{n(jx)} {n(jy)}" stroke="{c1}" stroke-width="{n(w + 1)}" stroke-linecap="round" fill="none"/>')


def _pick_elbow(sx, sy, hx, hy, l1, l2, side):
    best = None
    for sign in (1, -1):
        (ex, ey), end = ik(sx, sy, hx, hy, l1, l2, sign)
        score = side * ex + .9 * ey
        if best is None or score > best[0]:
            best = (score, ex, ey, end)
    return best[1], best[2], best[3]


class Figure:
    """Bitta qahramon. svg — (0,0) nuqtasi oyoq ostida; hands — qo'l uchlari (buyum ushlash uchun)."""

    def __init__(self, spec: dict, rng: random.Random, held=None):
        self.s, self.rng, self.held = spec, rng, held or {}
        self.svg = self._build()

    # --- tashqi ko'rinish -------------------------------------------------------------------------------------
    def _look(self):
        s, rng = self.s, self.rng
        kind = s["kind"]
        beast = s.get("beast")
        female = kind in ("woman", "girl", "grandma")
        self.body = dict(BODY["beast" if beast else {"boy": "kid", "girl": "kid", "baby": "baby"}.get(kind, "adult")])
        b = self.body
        if female and not beast:
            b.update(sh=b["sh"] - 3, aw=b["aw"] - 2)
        if "fat" in s["traits"]:
            b.update(sh=b["sh"] + 8, hw=b["hw"] + 20)
        if "thin" in s["traits"]:
            b.update(sh=b["sh"] - 4, hw=b["hw"] - 6, aw=b["aw"] - 4, lw=b["lw"] - 6)
        if "tall" in s["traits"]:
            b.update(leg=b["leg"] + 34, torso=b["torso"] + 14)
        skin = s.get("skin")
        self.skin = SKINS[int(skin) - 1] if skin and skin in "12345" else color(skin) if skin else rng.choice(SKINS[:4])
        if s["mood"] == "sick" and not skin:
            self.skin = mix(self.skin, "#A9C98C", .45)
        old = kind in ("grandpa", "grandma")
        hc = s.get("hc")
        self.hair_c = HAIR.get(hc) or (color(hc) if hc else HAIR["grey" if old else rng.choice(
            ["black", "dark", "brown", "chestnut", "black", "dark", "ginger", "blonde"])])
        self.hair = s.get("hair") or {"man": rng.choice(["short", "side", "short", "curly", "side"]), "boy": rng.choice(["short", "spiky", "curly", "side"]),
                                      "woman": rng.choice(["long", "bob", "wavy", "bun", "ponytail"]), "girl": rng.choice(["pigtails", "ponytail", "long", "bob"]),
                                      "grandpa": "sides", "grandma": "bun", "baby": "buzz"}[kind]
        if s.get("hairc"):
            self.hair_c = color(s["hairc"])
        self.outfit = s.get("outfit") or {"woman": rng.choice(["dress", "tshirt", "sweater"]), "girl": rng.choice(["dress", "tshirt", "dress"]),
                                          "man": rng.choice(["tshirt", "shirt", "sweater"]), "boy": rng.choice(["tshirt", "stripes", "hoodie"]),
                                          "grandpa": "sweater", "grandma": "dress", "baby": "pajamas"}[kind]
        defaults = {"labcoat": "white", "police-uniform": "navy", "chef-coat": "white", "army": "olive", "fire-suit": "#C9553F", "robe": "red",
                    "suit": rng.choice(["navy", "charcoal", "#5A5F8C"]), "chapan": "blue", "atlas": "magenta", "space-suit": "#EDEFF8",
                    "armor": "silver", "overalls": "blue", "vest": "orange", "raincoat": "yellow"}
        self.top = color(s.get("top") or defaults.get(self.outfit) or rng.choice(TOPS))
        same = {"suit", "robe", "pajamas", "army", "fire-suit", "space-suit", "police-uniform", "armor", "chapan"}
        self.bottom = color(s.get("bottom") or (self.top if self.outfit in same else "white" if self.outfit == "chef-coat"
                                                else rng.choice(BOTTOMS)))
        if self.outfit in ("robe", "chapan"):
            self.bottom = color(s.get("bottom") or "charcoal")
        self.shoe = color(s.get("shoes") or ("#EDEFF8" if self.outfit == "space-suit" else rng.choice([INK, "wood", INK, "#5A5F8C"])))
        if beast:
            self.skin = beast["color"]
            self.hair, self.shoe = "bald", shade(self.skin, -.12)
            if not s.get("outfit") and not s.get("top"):
                self.outfit, self.top, self.bottom = "fur", self.skin, self.skin
            elif not s.get("bottom") and self.outfit in ("tshirt", "stripes", "sweater", "shirt", "vest", "apron", "hoodie", "tank"):
                self.bottom = self.skin

    # --- qurish -----------------------------------------------------------------------------------------------
    def _build(self):
        self._look()
        s, b = self.s, self.body
        legs = LEGS[s["legs"]]
        L, T = b["leg"], b["torso"]
        sit = legs.get("sit")
        hx, hy = 0, -L * legs.get("hip", 1)
        lw, back, front = b["lw"], [], []
        seat = float(s.get("seat") or 80)
        skirted = self.outfit in SKIRTED or "skirt" in s["traits"]
        leg_c = self.skin if (skirted or self.outfit in ("swimwear", "sport")) and not s.get("beast") else self.bottom
        far = shade(leg_c, -.14)
        if sit == "side" or sit == "ride":
            hx, hy = -14, -(seat + lw * .42)
            thigh, shin = L * .46, min(L * .62, seat - 6) if b is not BODY["adult"] else seat
            down = 0 if L > 100 else -(seat - 6 - min(seat - 6, L * .66))
            knee = (hx + thigh, hy + 3)
            pairs = [((knee[0] - 9, knee[1]), (knee[0] - 12, -7 + down), far), (knee, (knee[0] + 4, -7 + down), leg_c)]
            if sit == "ride":
                pairs = [((knee[0] - 6, knee[1] + 14), (knee[0] - 26, -34), far), ((knee[0], knee[1] + 22), (knee[0] - 10, -12), leg_c)]
            thigh_c = self.top if self.outfit in SKIRTED else self.bottom if "skirt" in s["traits"] else None
            for i, (k, f, c) in enumerate(pairs):
                part = _limb(hx, hy, k[0], k[1], f[0], f[1], lw, thigh_c or c, c if thigh_c else None) + self._shoe(f[0], f[1], 1, i == 0)
                (back if i == 0 else front).append(part)
        elif sit == "front":
            hy = -(seat + lw * .3)
            down = 0 if L > 100 else -(seat - 6 - min(seat - 6, L * .8))
            for i, sx in enumerate((-1, 1)):
                kx = sx * (b["hw"] - 2)
                front.append(_limb(sx * (b["hw"] - 11), hy - 2, kx + sx * 5, hy + 12, kx + sx * 4, -7 + down, lw, leg_c)
                             + self._shoe(kx + sx * 4, -7 + down, sx))
        elif sit == "floor":
            hy = -lw * .55
            for i, (dy, c) in enumerate(((-9, far), (0, leg_c))):
                part = (f'<path d="M0 {n(hy + dy)}L{n(L * .86)} {n(-lw * .5 + dy)}" stroke="{c}" stroke-width="{n(lw)}" stroke-linecap="round"/>'
                        f'<path d="M{n(L * .92)} {n(dy + 2)}V{n(dy - 25)}" stroke="{self.shoe}" stroke-width="15" stroke-linecap="round"/>')
                (back if i == 0 else front).append(part)
        else:
            order = [("lf", -1, far if s["legs"] not in ("stand", "bow", "slump", "crouch") else leg_c), ("rf", 1, leg_c)]
            for key, side, c in order:
                fx, fy = legs[key][0] * L, legs[key][1] * L - 7
                sx = side * (b["hw"] - lw * .5) * (.92 if s["legs"] in ("stand", "bow", "slump", "crouch", "float", "jump") else .35)
                seg = L * .5
                if s["legs"] in ("stand", "bow", "slump", "float"):  # tik turganda tizza bukilmaydi
                    seg = (((fx - sx) ** 2 + (fy - hy - 4) ** 2) ** .5) * .5015
                (kx, ky), (ex, ey) = min((ik(sx, hy + 4, fx, fy, seg, seg, sg) for sg in (1, -1)),
                                         key=lambda r: -(r[0][0] * (side if s["legs"] in ("crouch", "jump", "float", "stand") else 1)))
                back.append(_limb(sx, hy + 4, kx, ky, ex, ey, lw, c) + self._shoe(ex, ey, side if s["legs"] in ("stand", "crouch", "bow", "slump") else 1))
        upper = self._upper()
        lean = legs.get("lean", 0) + float(s.get("lean") or 0)
        rot = f' rotate({n(lean)})' if lean else ""
        body = "".join(back)
        sk = self._skirt(L, hy, sit)
        up = f'<g transform="translate({n(hx)} {n(hy)}){rot}">{upper}</g>'
        body += (sk + up + "".join(front)) if sit in ("side", "ride", "floor") else up + "".join(front)
        if sit not in ("side", "ride", "floor") and sk:
            body = "".join(back) + sk + up + "".join(front)
        turn, lift = legs.get("turn"), legs.get("up", 0) + float(s.get("up") or 0)
        self.height = L + T + b["gap"] + b["r"]
        if turn:
            h = self.height
            half = max(b["sh"], b["hw"], b["r"]) + 2
            if abs(turn) == 90:
                body = f'<g transform="translate({n(h / 2)} {n(-half - lift)}) rotate({turn})">{body}</g>'
            else:
                body = f'<g transform="translate(0 {n(-lift - 34)}) rotate({turn}) translate(0 {n(h * .5)})">{body}</g>'
        elif lift:
            body = f'<g transform="translate(0 {n(-lift)})">{body}</g>'
        self.lift = lift
        return body

    def _shoe(self, x, y, side=1, dark=False):
        c = shade(self.shoe, -.12) if dark else self.shoe
        w = self.body["lw"]
        return (f'<path d="M{n(x - side * w * .5)} {n(y + 7)}V{n(y - 3)}C{n(x - side * w * .4)} {n(y - 9)} {n(x + side * w * .4)} {n(y - 9)} '
                f'{n(x + side * w * .55)} {n(y - 4)}C{n(x + side * w)} {n(y - 3)} {n(x + side * w * 1.1)} {n(y + 3)} {n(x + side * w * 1.05)} {n(y + 7)}Z" fill="{c}"/>')

    def _skirt(self, L, hy, sit):
        if sit:
            return ""
        b, o = self.body, self.outfit
        if o in SKIRTED or o in SKIRT_LONG or o in ("coat", "labcoat", "raincoat") or "skirt" in self.s["traits"]:
            c = self.bottom if "skirt" in self.s["traits"] else self.top
            ln = .92 if o in SKIRT_LONG else .5 if o in ("coat", "labcoat", "raincoat") else .56
            w0, flare = b["hw"] + 1, 10 if o in ("coat", "labcoat", "raincoat") else 20 + L * .1 * (ln > .6)
            bot = hy + L * ln
            out = (f'<path d="M{-w0} {n(hy - 14)}H{w0}L{n(w0 + flare)} {n(bot - 5)}Q0 {n(bot + 9)} {n(-w0 - flare)} {n(bot - 5)}Z" fill="{c}"/>'
                   f'<path d="M{n(w0 * .3)} {n(hy - 6)}H{w0}L{n(w0 + flare)} {n(bot - 5)}Q{n(w0)} {n(bot)} {n(w0 * .55)} {n(bot + 1)}Z" fill="{shade(c, -.1)}"/>')
            if o == "atlas":
                out += self._ikat(hy - 6, bot - 8, w0 + flare * .6)
            if o in ("robe", "chapan", "coat", "labcoat"):
                out += f'<path d="M0 {n(hy - 8)}V{n(bot + 1)}" stroke="{shade(c, -.25)}" stroke-width="3"/>'
            if o == "chapan":
                out += f'<path d="M{n(-w0 * .5)} {n(hy)}L{n(-w0 * .75)} {n(bot)}M{n(w0 * .5)} {n(hy)}L{n(w0 * .75)} {n(bot)}" stroke="{shade(c, .35)}" stroke-width="5"/>'
            return out
        return ""

    @staticmethod
    def _ikat(y0, y1, w):
        out, y, i = [], y0, 0
        cs = ["#FFD25E", "#46AB79", "#5B8DEF"]
        while y < y1 - 4:
            q = w * (.55 + .4 * (y - y0) / max(1, y1 - y0))
            out.append(f'<path d="M{n(-q)} {n(y + 6)}L{n(-q * .5)} {n(y)}L0 {n(y + 7)}L{n(q * .5)} {n(y)}L{n(q)} {n(y + 6)}" stroke="{cs[i % 3]}" '
                       f'stroke-width="4" fill="none" stroke-linejoin="round"/>')
            y, i = y + 13, i + 1
        return "".join(out)

    def _upper(self):
        """Bel nuqtasi (0,0) dan yuqorisi: gavda, bosh, qo'llar, ushlagan buyumlar."""
        s, b = self.s, self.body
        T, sh, hw, r = b["torso"], b["sh"], b["hw"], b["r"]
        U = sum(b["arm"])
        neck = -T
        out = []
        traits = s["traits"]
        c, d = self.top, shade(self.top, -.13)
        if "wings" in traits:
            for q in (-1, 1):
                out.append(f'<path d="M{q * 10} {n(neck + 26)}C{q * 60} {n(neck - 40)} {q * 96} {n(neck - 10)} {q * 84} {n(neck + 40)}C{q * 70} {n(neck + 66)} '
                           f'{q * 36} {n(neck + 70)} {q * 10} {n(neck + 50)}Z" fill="#F3F0FF"/>')
        if "cape" in traits:
            cc = color(s.get("cape") or "red")
            out.append(f'<path d="M{-sh + 4} {n(neck + 8)}C{-sh - 26} {n(neck + 60)} {-sh - 34} {n(24)} {-sh - 30} {n(b["leg"] * .5)}C-20 {n(b["leg"] * .62)} 20 '
                       f'{n(b["leg"] * .62)} {sh + 30} {n(b["leg"] * .5)}C{sh + 34} {n(24)} {sh + 26} {n(neck + 60)} {sh - 4} {n(neck + 8)}Z" fill="{cc}"/>')
        beast = s.get("beast")
        k = r / 40
        head_t = f'translate(0 {n(neck - b["gap"])}) rotate({n(LEGS[s["legs"]].get("tilt", 0) + float(s.get("tilt") or 0))}) scale({round(k, 2)})'
        lookv = {"left": (-9, 0), "right": (9, 0), "up": (0, -8), "down": (0, 7), "upleft": (-8, -7), "upright": (8, -7),
                 "downleft": (-8, 6), "downright": (8, 6)}.get(s.get("look"), (0, 0))
        backview = "back" in s["flags"]
        hb, hf = ("", "") if beast else _hair(self.hair, self.hair_c)
        if beast:
            if beast.get("tail"):
                out.append(beast["tail"](self.skin))
        elif hb and not backview:
            out.append(f'<g transform="{head_t}">{hb}</g>')
        if "bag" in traits:
            bc = color(s.get("bag") or "orange")
            out.append(f'<rect x="{-sh - 9}" y="{n(neck + 12)}" width="{2 * sh + 18}" height="{n(T * .72)}" rx="14" fill="{bc}"/>')
        # qo'llar holati
        arms = ARMS[s["arms"]]
        rest = ARMS["rest"]
        targets = {"r": arms[0] or rest[0], "l": arms[1] or rest[1]}
        for key in ("r", "l"):
            if s.get(key + "h"):
                try:
                    x, y = (float(v) for v in s[key + "h"].split(","))
                except ValueError:
                    raise ArtError(f"{key}h=x,y ko'rinishida bo'lsin") from None
                targets[key] = (x, y)
        limbs, self.hands = {}, {}
        long_sleeve = self.outfit in LONG or (beast and self.outfit == "fur")
        sleeve = "white" if self.outfit in ("overalls", "vest", "apron") and not beast else None
        for key, q in (("l", -1), ("r", 1)):
            sx, sy = q * (sh - 6), neck + 15
            hx, hy = targets[key][0] * U, neck + targets[key][1] * U
            ex, ey, (hx, hy) = _pick_elbow(sx, sy, hx, hy, *b["arm"], q)
            up = color(sleeve) if sleeve else (self.skin if self.outfit in ("sport", "tank", "swimwear") else c)
            up = shade(up, -.08) if key == "l" else up
            low = up if long_sleeve or sleeve else self.skin
            limbs[key] = (_limb(sx, sy, ex, ey, hx, hy, b["aw"], up, low) + self._hand(hx, hy, ex, ey, s["arms"] if key == "r" else ""))
            self.hands[key] = (hx, hy)
        behind = {k_ for k_ in ("l", "r") if s["arms"] == "back"}
        out += [limbs[k_] for k_ in behind]
        # bo'yin, gavda
        out.append(f'<rect x="{n(-r * .24)}" y="{n(neck - 14)}" width="{n(r * .48)}" height="26" rx="6" fill="{shade(self.skin, -.13)}"/>')
        out.append(self._torso(neck, T, sh, hw, c, d))
        # bosh
        head = beast["head"](self.skin, s["mood"], lookv) if beast else self._head(lookv, hf, backview, hb)
        hat = ""
        if s.get("hat"):
            kind, _, hc = s["hat"].partition(":")
            if kind not in HATS:
                raise ArtError(f"noma'lum bosh kiyim: {kind}. Bor: {', '.join(HATS)}")
            hat = _hat(kind, color(hc or HATS[kind]))
            if beast and beast.get("hat"):
                hat = f'<g transform="{beast["hat"]}">{hat}</g>'
        head_svg = f'<g transform="{head_t}">{head}{hat}</g>'
        face_arms = s["arms"] in ("cry", "facepalm", "ears", "gasp", "think", "eat", "call", "salute", "scratch", "whisper", "pray", "heart")
        held_r, held_l, held_both = self.held.get("r", ""), self.held.get("l", ""), self.held.get("both", "")

        def place(svg, key):
            x, y = self.hands[key]
            return f'<g transform="translate({n(x)} {n(y)})">{svg}</g>' if svg else ""

        if held_both:
            x = (self.hands["r"][0] + self.hands["l"][0]) / 2
            y = (self.hands["r"][1] + self.hands["l"][1]) / 2
            held_both = f'<g transform="translate({n(x)} {n(y)})">{held_both}</g>'
        out.append(head_svg)
        for key in ("l", "r"):
            if key in behind:
                continue
            item = place(held_r if key == "r" else held_l, key)
            if item:  # buyum barmoqlar orasida: avval buyum, keyin qo'l; yuz oldidagi buyum ham shunday
                out.append(item)
            out.append(limbs[key])
        if held_both:
            out.append(held_both)
            for key in ("l", "r"):
                hx, hy = self.hands[key]
                out.append(f'<circle cx="{n(hx)}" cy="{n(hy)}" r="{n(b["aw"] * .5)}" fill="{self._hand_color()}"/>')
        self.head_at = (0, neck - b["gap"])
        self.face_arms = face_arms
        return "".join(out)

    def _hand_color(self):
        if self.outfit == "space-suit":
            return "#CFD2E0"
        return shade(self.skin, .12) if self.s.get("beast") else self.skin

    def _hand(self, x, y, ex, ey, pose):
        r = self.body["aw"] * .56
        c = self._hand_color()
        out = f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{c}"/>'
        dist = max(1, ((x - ex) ** 2 + (y - ey) ** 2) ** .5)
        ux, uy = (x - ex) / dist, (y - ey) / dist
        if pose.startswith("point"):
            out += (f'<path d="M{n(x)} {n(y)}L{n(x + ux * r * 2.3)} {n(y + uy * r * 2.3)}" stroke="{c}" stroke-width="{n(r * .8)}" stroke-linecap="round"/>')
        elif pose in ("wave", "stop", "wave2"):
            for a in (-.55, -.18, .18, .55):
                vx, vy = ux - uy * a, uy + ux * a
                out += (f'<path d="M{n(x)} {n(y)}L{n(x + vx * r * 1.75)} {n(y + vy * r * 1.75)}" stroke="{c}" stroke-width="{n(r * .55)}" stroke-linecap="round"/>')
        return out

    def _torso(self, neck, T, sh, hw, c, d):
        o, s = self.outfit, self.s
        path = (f"M{-sh} {n(neck + 18)}Q{-sh} {n(neck + 3)} {-sh + 15} {n(neck + 3)}H{sh - 15}Q{sh} {n(neck + 3)} {sh} {n(neck + 18)}"
                f"L{hw} 0Q{hw} 9 {hw - 9} 9H{-hw + 9}Q{-hw} 9 {-hw} 0Z")
        fat = "fat" in s["traits"]
        if fat:
            path = (f"M{-sh} {n(neck + 20)}Q{-sh} {n(neck + 3)} {-sh + 15} {n(neck + 3)}H{sh - 15}Q{sh} {n(neck + 3)} {sh} {n(neck + 20)}"
                    f"C{hw + 14} {n(neck * .5)} {hw + 8} 2 {hw - 12} 10H{-hw + 12}C{-hw - 8} 2 {-hw - 14} {n(neck * .5)} {-sh} {n(neck + 20)}Z")
        base = "#FFFFFF" if o in ("apron", "overalls", "vest") and not s.get("beast") else c
        out = [f'<path d="{path}" fill="{base}"/>']
        side = (f'<path d="M{n(sh * .45)} {n(neck + 3)}H{sh - 15}Q{sh} {n(neck + 3)} {sh} {n(neck + 18)}L{hw} 0Q{hw} 9 {hw - 9} 9H{n(hw * .3)}'
                f'C{n(sh * .62)} {n(-T * .35)} {n(sh * .62)} {n(-T * .7)} {n(sh * .45)} {n(neck + 3)}Z" fill="{shade(base, -.1)}"/>')
        out.append(side)
        mid = n(neck + 3)
        collar = f'<path d="M-13 {mid}L0 {n(neck + 19)}L13 {mid}L8 {n(neck - 3)}H-8Z" fill="{shade(self.skin, -.06)}"/>'
        if o in ("tshirt", "dress", "atlas", "sweater", "hoodie", "stripes", "pajamas", "gown", "tank", "sport"):
            out.append(f'<path d="M-11 {mid}Q0 {n(neck + 14)} 11 {mid}L8 {n(neck - 3)}H-8Z" fill="{shade(self.skin, -.06)}"/>')
        belt = lambda col, y=-4: f'<rect x="{-hw - 1}" y="{y}" width="{2 * hw + 2}" height="8" fill="{col}"/>'  # noqa: E731
        if o == "stripes":
            for i in range(3):
                y = neck + 26 + i * T * .25
                out.append(f'<path d="M{n(-sh + 2)} {n(y)}H{n(sh - 2)}" stroke="#fff" stroke-width="7" opacity=".85"/>')
        elif o in ("shirt", "police-uniform", "army", "chef-coat"):
            li = shade(c, .4) if o != "chef-coat" else "#DDD8F2"
            out.append(collar + f'<path d="M-15 {n(neck + 1)}L-4 {n(neck + 20)}L-19 {n(neck + 17)}ZM15 {n(neck + 1)}L4 {n(neck + 20)}L19 {n(neck + 17)}Z" fill="{li}"/>')
            if o == "chef-coat":
                out.append("".join(f'<circle cx="{x}" cy="{n(neck + y)}" r="3" fill="#A9A9BD"/>' for y in (30, 46, 62) for x in (-9, 9)))
                out.append(f'<path d="M-14 {n(neck + 3)}Q0 {n(neck + 20)} 14 {n(neck + 3)}L10 {n(neck + 16)}Q0 {n(neck + 26)} -10 {n(neck + 16)}Z" fill="#E8596A"/>')
            else:
                out.append(f'<path d="M0 {n(neck + 20)}V6" stroke="{shade(c, -.2)}" stroke-width="2.4"/>' + "".join(
                    f'<circle cy="{n(neck + y * T / 92)}" r="2.4" fill="{shade(c, .6)}"/>' for y in (32, 50, 68)))
            if o == "police-uniform":
                out.append(f'<path d="M{-sh + 9} {n(neck + 26)}l6 -4 6 4 -2 9h-8z" fill="#F2B632"/>' + belt(INK) + f'<rect x="-6" y="-5" width="12" height="10" rx="2" fill="#F2B632"/>')
            if o == "army":
                out.append("".join(f'<ellipse cx="{x}" cy="{n(neck + y)}" rx="8" ry="5" fill="{shade(c, -.25)}" opacity=".7"/>' for x, y in ((-14, 34), (14, 52), (-10, 68), (18, 28))) + belt(shade(c, -.45)))
        elif o in ("suit", "labcoat", "coat", "robe", "raincoat"):
            inner = "#FFFFFF" if o == "suit" else "#9FD3F5" if o == "labcoat" else shade(c, .5) if o != "robe" else "#FFF1D6"
            tie = color(s.get("tie") or ("purple" if self.top != color("purple") else "amber"))
            out.append(f'<path d="M-14 {n(neck + 2)}H14L0 {n(neck + T * .62)}Z" fill="{inner}"/>' + collar)
            if o == "suit" and s["kind"] not in ("woman", "girl", "grandma"):
                out.append(f'<path d="M-4 {n(neck + 17)}H4L7 {n(neck + 44)}L0 {n(neck + 53)}L-7 {n(neck + 44)}Z" fill="{tie}"/>')
            li = shade(c, .16) if o != "labcoat" else "#E4E0F5"
            out.append(f'<path d="M-15 {n(neck + 1)}L-22 {n(neck + 24)}L-13 {n(neck + 28)}L0 {n(neck + T * .62)}ZM15 {n(neck + 1)}L22 {n(neck + 24)}L13 {n(neck + 28)}L0 {n(neck + T * .62)}Z" fill="{li}"/>')
            out.append(f'<path d="M0 {n(neck + T * .62)}V8" stroke="{shade(c, -.25)}" stroke-width="2.4"/>')
        elif o == "overalls":
            out.append(f'<path d="M{n(-hw - 1)} {n(neck * .44)}H{n(hw + 1)}V0Q{hw} 9 {hw - 9} 9H{-hw + 9}Q{-hw} 9 {-hw - 1} 0Z" fill="{c}"/>'
                       f'<rect x="{n(-sh * .52)}" y="{n(neck * .72)}" width="{n(sh * 1.04)}" height="{n(T * .4)}" rx="6" fill="{c}"/>'
                       f'<path d="M{n(-sh * .48)} {n(neck * .7)}L{n(-sh * .62)} {n(neck + 5)}M{n(sh * .48)} {n(neck * .7)}L{n(sh * .62)} {n(neck + 5)}" stroke="{c}" stroke-width="8"/>'
                       f'<circle cx="{n(-sh * .42)}" cy="{n(neck * .68)}" r="3.5" fill="#FFD25E"/><circle cx="{n(sh * .42)}" cy="{n(neck * .68)}" r="3.5" fill="#FFD25E"/>'
                       f'<rect x="{n(-sh * .28)}" y="{n(neck * .56)}" width="{n(sh * .56)}" height="{n(T * .17)}" rx="4" fill="{d}"/>')
        elif o == "apron":
            out.append(f'<path d="M{n(-sh * .5)} {n(neck + 18)}H{n(sh * .5)}L{n(hw)} {n(neck * .45)}V{n(b_leg(self) * .3)}Q0 {n(b_leg(self) * .3 + 10)} {n(-hw)} {n(b_leg(self) * .3)}V{n(neck * .45)}Z" fill="{c}"/>'
                       f'<path d="M{n(-sh * .5)} {n(neck + 20)}L-9 {n(neck + 2)}M{n(sh * .5)} {n(neck + 20)}L9 {n(neck + 2)}" stroke="{c}" stroke-width="5"/>'
                       f'<rect x="{n(-hw * .5)}" y="{n(neck * .22)}" width="{n(hw)}" height="{n(T * .2)}" rx="4" fill="{d}"/>')
        elif o == "vest":
            out.append(f'<path d="M{-sh} {n(neck + 18)}Q{-sh} {n(neck + 3)} {-sh + 15} {n(neck + 3)}H-12L-4 9H{-hw + 9}Q{-hw} 9 {-hw} 0ZM{sh} {n(neck + 18)}Q{sh} {n(neck + 3)} {sh - 15} {n(neck + 3)}H12L4 9H{hw - 9}Q{hw} 9 {hw} 0Z" fill="{c}"/>'
                       f'<path d="M{n(-hw - 1)} {n(neck * .4)}H-5M5 {n(neck * .4)}H{n(hw + 1)}M{n(-sh * .7)} {n(neck + 5)}V{n(neck * .4)}M{n(sh * .7)} {n(neck + 5)}V{n(neck * .4)}" stroke="#FFF1A8" stroke-width="6"/>')
        elif o == "fire-suit":
            out.append(belt("#FFE28A", int(neck * .45)) + belt("#FFE28A", -6) + f'<path d="M0 {n(neck + 4)}V8" stroke="{shade(c, -.3)}" stroke-width="3"/>')
        elif o == "chapan":
            out.append(f'<path d="M-14 {n(neck + 2)}H14L0 {n(neck + T * .55)}Z" fill="#fff"/>' + collar
                       + f'<path d="M{n(-sh * .62)} {n(neck + 4)}L{n(-hw * .5)} 8M{n(sh * .62)} {n(neck + 4)}L{n(hw * .5)} 8" stroke="{shade(c, .35)}" stroke-width="5"/>'
                       + belt("#E8596A", -12))
        elif o == "atlas":
            out.append(self._ikat(neck + 24, 2, hw + 2))
        elif o == "space-suit":
            out.append(f'<rect x="-16" y="{n(neck + 30)}" width="32" height="24" rx="5" fill="#A9A9BD"/><circle cx="-7" cy="{n(neck + 42)}" r="4" fill="#E8596A"/><circle cx="7" cy="{n(neck + 42)}" r="4" fill="#5B8DEF"/>')
        elif o == "armor":
            out.append(f'<path d="M0 {n(neck + 8)}V6M{-sh + 4} {n(neck * .5)}H{sh - 4}" stroke="#A9A9BD" stroke-width="3"/><path d="M0 {n(neck + 24)}l9 10 -9 14 -9 -14z" fill="#E8596A"/>')
        elif o == "hoodie":
            out.append(f'<path d="M-17 {n(neck + 1)}Q0 {n(neck + 26)} 17 {n(neck + 1)}L12 {n(neck + 14)}Q0 {n(neck + 28)} -12 {n(neck + 14)}Z" fill="{d}"/>'
                       f'<path d="M-5 {n(neck + 21)}V{n(neck + 36)}M5 {n(neck + 21)}V{n(neck + 36)}" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>'
                       f'<path d="M{n(-hw * .6)} {n(-T * .1)}L{n(-hw * .4)} {n(-T * .32)}H{n(hw * .4)}L{n(hw * .6)} {n(-T * .1)}Z" fill="{d}"/>')
        elif o == "pajamas":
            out.append("".join(f'<circle cx="{x}" cy="{n(neck + y * T / 92)}" r="3.4" fill="#fff" opacity=".8"/>' for x, y in ((-14, 28), (8, 36), (-6, 52), (14, 62), (-14, 74), (4, 82))))
        elif o == "sport":
            out.append(f'<path d="M{n(-sh + 5)} {n(neck + 5)}L{n(-hw + 5)} 8M{n(sh - 5)} {n(neck + 5)}L{n(hw - 5)} 8" stroke="#fff" stroke-width="5"/>')
        elif o == "sweater":
            out.append(f'<path d="M{-hw} -2H{hw}V1Q{hw} 9 {hw - 9} 9H{-hw + 9}Q{-hw} 9 {-hw} 1Z" fill="{d}"/>')
        elif o == "gown":
            out.append(f'<path d="M{n(-hw)} -6H{hw}V2H{-hw}Z" fill="{shade(c, .4)}"/><circle cy="-2" r="6" fill="#FFD25E"/>')
        elif o == "fur":
            beast = s.get("beast") or {}
            belly = beast.get("belly") or shade(c, .35)
            out.append(f'<ellipse cy="{n(neck * .42)}" rx="{n(hw * .72)}" ry="{n(T * .4)}" fill="{belly}"/>')
        elif o == "swimwear" and s["kind"] in ("man", "boy", "grandpa"):
            out[0] = f'<path d="{path}" fill="{self.skin}"/>'
            out[1] = f'<path d="M{n(-hw - 1)} -12H{n(hw + 1)}V0Q{hw} 9 {hw - 9} 9H{-hw + 9}Q{-hw} 9 {-hw - 1} 0Z" fill="{c}"/>'
        t = s["traits"]
        if "stetho" in t:
            out.append(f'<path d="M-14 {n(neck + 3)}C-16 {n(neck + 34)} 0 {n(neck + 34)} 2 {n(neck + 46)}M14 {n(neck + 3)}C16 {n(neck + 30)} 6 {n(neck + 34)} 2 {n(neck + 46)}" stroke="{INK}" stroke-width="3" fill="none"/><circle cx="2" cy="{n(neck + 51)}" r="6" fill="#A9A9BD"/>')
        if "vest-black" in t:
            out.append(f'<path d="M{-sh + 6} {n(neck + 5)}L0 {n(neck + T * .55)}L{sh - 6} {n(neck + 5)}L{hw} 9H{-hw}Z" fill="{INK}"/><path d="M-10 {n(neck + 9)}L0 {n(neck + 14)}L10 {n(neck + 9)}V{n(neck + 20)}L0 {n(neck + 15)}L-10 {n(neck + 20)}Z" fill="#E8596A"/>')
        if "bag" in t:
            bc = shade(color(s.get("bag") or "orange"), -.15)
            out.append(f'<path d="M{-sh + 8} {n(neck + 5)}V{n(neck * .3)}M{sh - 8} {n(neck + 5)}V{n(neck * .3)}" stroke="{bc}" stroke-width="7" stroke-linecap="round"/>')
        if "cape" in t:
            cc = shade(color(s.get("cape") or "red"), -.1)
            out.append(f'<path d="M{-sh + 6} {n(neck + 6)}Q0 {n(neck + 24)} {sh - 6} {n(neck + 6)}L{sh - 12} {n(neck + 1)}Q0 {n(neck + 12)} {-sh + 12} {n(neck + 1)}Z" fill="{cc}"/>')
        return "".join(out)

    def _head(self, look, hair_front, backview, hair_back):
        s, sk = self.s, self.skin
        dk = shade(sk, -.13)
        t = s["traits"]
        lx, ly = look
        if backview:
            hc = self.hair_c
            return (f'<circle cx="-38" cy="4" r="8" fill="{dk}"/><circle cx="38" cy="4" r="8" fill="{dk}"/><circle r="40" fill="{hc if self.hair != "bald" else sk}"/>'
                    f'<path d="M-22 -14C-14 6 -10 20 -12 32M20 -16C14 6 12 18 14 32" stroke="{shade(hc, -.2)}" stroke-width="3" fill="none"/>{hair_back}')
        out = [f'<circle cx="{n(-38 - lx * .25)}" cy="4" r="8" fill="{dk}"/><circle cx="{n(38 - lx * .25)}" cy="4" r="8" fill="{dk}"/>',
               f'<ellipse rx="38.5" ry="40" fill="{sk}"/>',
               f'<path d="M10 -39C30 -34 39 -18 38.5 2C38 24 24 40 0 40C22 30 30 -6 10 -39Z" fill="{shade(sk, -.07)}"/>']
        if "beard" in t:
            out.append(f'<path d="M-37 4C-36 34 -20 {58} 0 58C20 58 36 34 37 4C32 14 24 12 16 10C8 6 -8 6 -16 10C-24 12 -32 14 -37 4Z" fill="{self.hair_c}"/>')
        brow = shade(self.hair_c, -.25) if self.hair_c not in (HAIR["white"], HAIR["grey"]) else "#A7A3BC"
        out.append(face(s["mood"], look, brows=brow))
        if s["kind"] in ("woman", "girl", "grandma") and s["mood"] in ("happy", "smile", "neutral", "sad", "worried", "thinking", "shy", "angry", "confused"):
            for q in (-1, 1):
                x, y = lx + q * 14, ly + 1
                out.append(f'<path d="M{n(x + q * 3)} {n(y - 4)}L{n(x + q * 8)} {n(y - 7)}" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
        out.append(f'<path d="M{n(lx * 1.25 - 1)} {n(ly + 7)}Q{n(lx * 1.25 + 4)} {n(ly + 11)} {n(lx * 1.25 - 1)} {n(ly + 12)}" stroke="{shade(sk, -.28)}" stroke-width="2.4" stroke-linecap="round" fill="none"/>')
        if "nose" in t:
            out.append(f'<circle cx="{n(lx)}" cy="{n(ly + 9)}" r="9" fill="#E8596A"/>')
        if "mustache" in t:
            out.append(f'<path d="M{n(lx)} {n(ly + 13)}C{n(lx - 8)} {n(ly + 9)} {n(lx - 18)} {n(ly + 12)} {n(lx - 20)} {n(ly + 19)}C{n(lx - 12)} {n(ly + 21)} {n(lx - 4)} {n(ly + 19)} {n(lx)} {n(ly + 16)}C{n(lx + 4)} {n(ly + 19)} {n(lx + 12)} {n(ly + 21)} {n(lx + 20)} {n(ly + 19)}C{n(lx + 18)} {n(ly + 12)} {n(lx + 8)} {n(ly + 9)} {n(lx)} {n(ly + 13)}Z" fill="{self.hair_c}"/>')
        if s["kind"] in ("grandpa", "grandma"):
            out.append(f'<path d="M{n(lx - 27)} {n(ly + 12)}l-4 4M{n(lx + 27)} {n(ly + 12)}l4 4" stroke="{shade(sk, -.25)}" stroke-width="2.2" stroke-linecap="round"/>')
        if "freckles" in t:
            out.append("".join(f'<circle cx="{n(lx + x)}" cy="{n(ly + y)}" r="1.6" fill="{shade(sk, -.35)}"/>' for x, y in ((-24, 9), (-19, 12), (-27, 14), (24, 9), (19, 12), (27, 14))))
        if "scar" in t:
            out.append(f'<path d="M{n(lx + 18)} {n(ly - 14)}L{n(lx + 24)} {n(ly + 12)}" stroke="#C96A6A" stroke-width="3" stroke-linecap="round"/>')
        out.append(hair_front)
        if "robber" in t or "mask" in t:
            y = ly + 1
            out.append(f'<path fill-rule="evenodd" d="M{n(lx - 34)} {n(y - 10)}C{n(lx - 10)} {n(y - 14)} {n(lx + 10)} {n(y - 14)} {n(lx + 34)} {n(y - 10)}C{n(lx + 34)} {n(y + 12)} {n(lx + 10)} {n(y + 14)} {n(lx)} {n(y + 4)}C{n(lx - 10)} {n(y + 14)} {n(lx - 34)} {n(y + 12)} {n(lx - 34)} {n(y - 10)}Z'
                       + "".join(f'M{n(lx + q * 14 - 8)} {n(y)}a8 7 0 1 0 16 0a8 7 0 1 0 -16 0Z' for q in (-1, 1)) + f'" fill="{INK if "robber" in t else "#E8596A"}"/>')
        if "glasses" in t or (s["kind"] == "grandma" and "noglasses" not in s["flags"]):
            y = ly + 1
            out.append(f'<g fill="#fff" fill-opacity=".25" stroke="{INK}" stroke-width="2.8"><circle cx="{n(lx - 14)}" cy="{n(y)}" r="11"/><circle cx="{n(lx + 14)}" cy="{n(y)}" r="11"/><path d="M{n(lx - 3)} {n(y)}H{n(lx + 3)}M{n(lx - 25)} {n(y - 1)}L-38 -2M{n(lx + 25)} {n(y - 1)}L38 -2" fill="none"/></g>')
        if "facemask" in t:
            out.append(f'<path d="M{n(lx - 24)} {n(ly + 7)}Q{n(lx)} {n(ly + 1)} {n(lx + 24)} {n(ly + 7)}V{n(ly + 24)}Q{n(lx)} {n(ly + 40)} {n(lx - 24)} {n(ly + 24)}Z" fill="#BFE3F7"/><path d="M{n(lx - 24)} {n(ly + 9)}L-37 2M{n(lx + 24)} {n(ly + 9)}L37 2" stroke="#fff" stroke-width="2.6"/>')
        if "earrings" in t:
            out.append('<circle cx="-38" cy="16" r="4" fill="#F2B632"/><circle cx="38" cy="16" r="4" fill="#F2B632"/>')
        return "".join(out)


def b_leg(fig):
    return fig.body["leg"]
