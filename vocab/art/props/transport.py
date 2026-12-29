"""Transport, yo'l va ko'cha buyumlari, sayohat anjomlari. Barcha mashinalar o'ngga qaragan."""
from ..core import prop

GLASS, DARK, TYRE, RIM, STEEL = "#CFEAF8", "#3E4C7C", "#35314F", "#CFD2E0", "#8C8CA6"


def _wheel(x, r, rim=RIM):
    """Yerda (y=0) turgan g'ildirak."""
    return (f'<circle cx="{x}" cy="{-r}" r="{r}" fill="{TYRE}"/><circle cx="{x}" cy="{-r}" r="{round(r * .6)}" fill="{rim}"/>'
            f'<circle cx="{x}" cy="{-r}" r="{round(r * .4)}" fill="{STEEL}"/><circle cx="{x}" cy="{-r}" r="{round(r * .18)}" fill="#F4F4FA"/>')


def _row(xs, y, w, h, rx, fill):
    return "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>' for x in xs)


def _spokes(cx, cy, r, n, color, width):
    import math
    d = "".join(f"M{cx} {cy}L{round(cx + r * math.cos(2 * math.pi * i / n + .3))} {round(cy + r * math.sin(2 * math.pi * i / n + .3))}" for i in range(n))
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="none"/>'


# --- yengil mashinalar -----------------------------------------------------------------------------------------

prop("car", 360, 148, """
<path d="M-176 -44C-180 -72 -172 -86 -150 -90L-114 -96C-98 -124 -80 -146 -44 -148H28C62 -148 86 -124 110 -98C142 -96 170 -88 176 -66C181 -52 179 -36 172 -28H-166C-174 -28 -175 -36 -176 -44Z" fill="{c}"/>
<path d="M-177 -54H179C180 -42 177 -34 172 -28H-166C-174 -28 -177 -40 -177 -54Z" fill="{c-}"/>
<path d="M-94 -98C-84 -118 -70 -134 -44 -135H-14V-98Z" fill="#CFEAF8"/><path d="M-3 -135H26C52 -135 70 -116 86 -98H-3Z" fill="#CFEAF8"/>
<path d="M-66 -98L-40 -135H-24L-50 -98ZM22 -98L42 -132L54 -126L36 -98Z" fill="#FFFFFF" opacity=".6"/>
<path d="M-9 -96V-36M-98 -92Q-94 -70 -78 -62" stroke="{c-}" stroke-width="3" fill="none"/>
<rect x="-34" y="-84" width="18" height="6" rx="3" fill="{c--}"/><rect x="58" y="-84" width="18" height="6" rx="3" fill="{c--}"/>
<path d="M-150 -82L-112 -88M112 -88Q138 -87 152 -81" stroke="{c+}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M156 -82C170 -78 176 -70 177 -60H164C154 -64 152 -74 156 -82Z" fill="#FFF1C2"/><path d="M-174 -76H-162V-60H-178Z" fill="#E8596A"/>
<path d="M-144 -28A38 38 0 0 1 -68 -28ZM68 -28A38 38 0 0 1 144 -28Z" fill="{c--}"/>
""" + _wheel(-106, 30) + _wheel(106, 30), shadow=1, c="coral", desc="o'ngga qaragan yengil mashina")

_SEDAN = """
<path d="M-180 -48C-182 -74 -178 -88 -160 -92L-110 -98C-92 -124 -74 -140 -42 -141H26C58 -141 80 -120 100 -97L150 -89C174 -84 184 -70 183 -50C183 -38 180 -30 174 -28H-170C-178 -28 -180 -38 -180 -48Z" fill="{c}"/>
<path d="M-181 -52H183C183 -38 180 -30 174 -28H-170C-178 -28 -181 -40 -181 -52Z" fill="{c-}"/>
<path d="M-90 -98C-76 -116 -64 -128 -42 -129H-12V-98Z" fill="#CFEAF8"/><path d="M-2 -129H26C46 -129 62 -116 77 -98H-2Z" fill="#CFEAF8"/>
<path d="M-62 -98L-38 -129H-24L-48 -98ZM22 -98L42 -126L52 -120L36 -98Z" fill="#FFFFFF" opacity=".6"/>
<path d="M-7 -96V-36" stroke="{c--}" stroke-width="3"/>
<path d="M-156 -84L-112 -90M106 -89L148 -81" stroke="{c+}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M160 -80C176 -76 182 -68 183 -58H168C158 -62 156 -72 160 -80Z" fill="#FFF1C2"/><path d="M-179 -80H-164V-62H-181Z" fill="#E8596A"/>
<path d="M-146 -28A38 38 0 0 1 -70 -28ZM70 -28A38 38 0 0 1 146 -28Z" fill="{c--}"/>
"""

prop("taxi", 366, 160, """
<path d="M-32 -141L-28 -158Q-27 -160 -24 -160H12Q15 -160 16 -158L20 -141Z" fill="{c2}"/><path d="M-26 -148H14L16 -141H-28Z" fill="{c+}"/>
""" + _SEDAN + "".join(f'<rect x="{x}" y="{y}" width="10" height="8" fill="#35314F"/>' for i, x in enumerate(range(-56, 56, 10)) for y in ([-78] if i % 2 else [-70]))
     + '<rect x="-34" y="-90" width="18" height="6" rx="3" fill="{c--}"/><rect x="52" y="-90" width="18" height="6" rx="3" fill="{c--}"/>'
     + _wheel(-108, 30) + _wheel(108, 30), shadow=1, c="yellow", c2="white", desc="sariq taksi, tomida belgisi bor")

prop("police-car", 366, 158, """
<rect x="-38" y="-148" width="64" height="8" rx="3" fill="#4A4763"/><path d="M-34 -147V-152Q-34 -158 -28 -158H-7V-147Z" fill="#E8596A"/><path d="M-5 -147V-158H16Q22 -158 22 -152V-147Z" fill="#5B8DEF"/>
<path d="M-28 -154H-16M2 -154H14" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity=".7"/>
""" + _SEDAN + """
<path d="M-70 -92H66L60 -30H-64Z" fill="{c2}"/><path d="M-66 -52H62L60 -30H-64Z" fill="{c2-}"/><path d="M-7 -92V-32" stroke="{c-}" stroke-width="3"/>
<path d="M-38 -78L-33 -68L-22 -67L-30 -59L-28 -48L-38 -53L-48 -48L-46 -59L-54 -67L-43 -68Z" fill="#F2B632"/>
<rect x="38" y="-84" width="18" height="6" rx="3" fill="{c-}"/>
""" + _wheel(-108, 30) + _wheel(108, 30), shadow=1, c="navy", c2="white", desc="politsiya mashinasi, chirog'i bilan")

prop("sports-car", 370, 120, """
<path d="M-186 -120H-136Q-130 -120 -132 -114L-136 -108H-180Q-186 -108 -186 -114Z" fill="{c-}"/><path d="M-166 -110H-152L-142 -84H-158Z" fill="{c--}"/>
<path d="M-183 -50C-185 -74 -176 -86 -150 -88L-104 -90C-76 -108 -46 -114 -12 -114C28 -114 56 -100 82 -82C126 -78 170 -68 183 -44C187 -32 182 -22 172 -20H-172C-180 -22 -183 -36 -183 -50Z" fill="{c}"/>
<path d="M-184 -46C-120 -40 110 -36 184 -40C185 -30 180 -22 172 -20H-172C-180 -22 -183 -34 -184 -46Z" fill="{c-}"/>
<path d="M-78 -88C-56 -100 -36 -104 -12 -104C18 -104 40 -96 60 -82C20 -80 -40 -82 -78 -88Z" fill="#3E4C7C"/><path d="M-20 -104H-6L-22 -85L-38 -85Z" fill="#CFEAF8" opacity=".7"/>
<path d="M-70 -70L-28 -66L-40 -48H-62Z" fill="{c--}"/><path d="M70 -72Q120 -72 154 -58" stroke="{c+}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-20 -80Q-14 -50 -24 -36M66 -80Q72 -56 60 -36" stroke="{c-}" stroke-width="3" fill="none"/>
<path d="M140 -66C156 -64 168 -58 174 -50L152 -52C144 -54 140 -60 140 -66Z" fill="#FFF1C2"/><path d="M-182 -72H-160V-62H-184Z" fill="#FFB347"/>
<path d="M-150 -20A40 40 0 0 1 -70 -20ZM74 -20A40 40 0 0 1 154 -20Z" fill="{c--}"/>
""" + _wheel(-110, 32, "#FFD25E") + _wheel(114, 32, "#FFD25E"), shadow=1, c="red", desc="past, tezkor sport mashinasi")

prop("old-car", 338, 176, """
<path d="M-126 -44V-134Q-126 -164 -98 -168H22Q44 -168 46 -146L50 -108H136V-44Z" fill="{c}"/>
<path d="M-126 -66H136V-40H-126Z" fill="{c-}"/><path d="M-130 -160Q-124 -176 -104 -176H24Q48 -176 54 -156Q0 -164 -130 -160Z" fill="{c2}"/>
<rect x="-108" y="-148" width="62" height="42" rx="8" fill="#CFEAF8"/><path d="M-32 -148H28Q34 -148 35 -140L38 -106H-32Z" fill="#CFEAF8"/>
<path d="M-94 -106L-74 -148H-62L-82 -106ZM-8 -106L12 -148H22L4 -106Z" fill="#FFFFFF" opacity=".6"/>
<path d="M-39 -152V-52M46 -100V-52" stroke="{c--}" stroke-width="3"/><path d="M64 -94V-72M78 -94V-72M92 -94V-72M106 -94V-72" stroke="{c--}" stroke-width="4" stroke-linecap="round"/>
<rect x="-28" y="-92" width="16" height="5" rx="2" fill="#F2B632"/><path d="M130 -118Q148 -118 148 -104V-44H130Z" fill="#CFD2E0"/><path d="M142 -110V-50" stroke="#8C8CA6" stroke-width="4"/>
<rect x="-160" y="-88" width="22" height="42" rx="6" fill="#9A6244"/>
<path d="M-158 -30C-160 -92 -60 -98 -56 -40H58C60 -98 158 -96 162 -34H146C142 -72 78 -76 70 -30H-62C-70 -76 -138 -76 -144 -30Z" fill="{c2}"/>
<circle cx="142" cy="-86" r="13" fill="#F2B632"/><ellipse cx="149" cy="-86" rx="7" ry="11" fill="#FFF6D9"/><rect x="152" y="-42" width="16" height="9" rx="4" fill="#CFD2E0"/>
""" + "".join(f'<circle cx="{x}" cy="-33" r="29" fill="#FFF1D6" stroke="#35314F" stroke-width="8"/>' + _spokes(x, -33, 24, 10, "#C98F62", 3) + f'<circle cx="{x}" cy="-33" r="7" fill="#F2B632"/>' for x in (-104, 106)),
     shadow=1, c="teal", c2="charcoal", desc="eski, retro mashina")

# --- xizmat va yuk mashinalari ---------------------------------------------------------------------------------

prop("van", 360, 178, """
<path d="M-178 -42V-154Q-178 -178 -152 -178H66C94 -178 110 -162 124 -138L142 -106C166 -100 178 -88 178 -66V-42Q178 -28 164 -28H-164Q-178 -28 -178 -42Z" fill="{c}"/>
<path d="M-178 -60H178V-42Q178 -28 164 -28H-164Q-178 -28 -178 -42Z" fill="{c-}"/><rect x="-178" y="-88" width="356" height="12" fill="{c2}"/>
<path d="M56 -162H72C90 -162 100 -150 112 -130L124 -108H56Z" fill="#CFEAF8"/><path d="M78 -108L98 -146L108 -134L94 -108Z" fill="#FFFFFF" opacity=".6"/>
<path d="M44 -168V-36M-66 -168V-36" stroke="{c--}" stroke-width="3" opacity=".6"/><path d="M-60 -158H36" stroke="{c--}" stroke-width="4" opacity=".5"/>
<rect x="24" y="-104" width="7" height="20" rx="3" fill="#8C8CA6"/><rect x="54" y="-98" width="18" height="6" rx="3" fill="#8C8CA6"/>
<path d="M-160 -168H50" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
<path d="M156 -92C170 -88 177 -80 178 -68H164C154 -72 152 -84 156 -92Z" fill="#FFF1C2"/><rect x="-178" y="-120" width="9" height="28" rx="3" fill="#E8596A"/>
<path d="M-146 -28A38 38 0 0 1 -70 -28ZM70 -28A38 38 0 0 1 146 -28Z" fill="{c--}"/>
""" + _wheel(-108, 30) + _wheel(108, 30), shadow=1, c="periwinkle", c2="white", desc="yopiq furgon")

prop("ambulance", 380, 206, """
<rect x="76" y="-174" width="34" height="16" rx="6" fill="#5B8DEF"/><rect x="-170" y="-206" width="40" height="16" rx="6" fill="#5B8DEF"/><path d="M-162 -200H-146M82 -168H94" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".7"/>
<path d="M56 -160H102C120 -160 128 -148 136 -130L148 -106C176 -100 188 -88 188 -64V-42Q188 -28 174 -28H56Z" fill="{c}"/>
<path d="M-188 -42V-180Q-188 -194 -174 -194H50Q62 -194 62 -182V-28H-174Q-188 -28 -188 -42Z" fill="{c}"/>
<path d="M50 -194Q62 -194 62 -182V-28H44V-194ZM-188 -54H188V-42Q188 -28 174 -28H-174Q-188 -28 -188 -42Z" fill="{c-}"/>
<path d="M-188 -96H188Q187 -84 188 -76H-188Z" fill="{c2}"/>
<path d="M78 -146H100C112 -146 118 -138 124 -124L132 -106H78Z" fill="#CFEAF8"/><path d="M94 -106L110 -140L120 -128L110 -106Z" fill="#FFFFFF" opacity=".7"/>
<circle cx="-66" cy="-130" r="40" fill="#FFFFFF"/><path d="M-76 -160H-56V-140H-36V-120H-56V-100H-76V-120H-96V-140H-76Z" fill="{c2}"/>
<rect x="-4" y="-172" width="40" height="34" rx="6" fill="#CFEAF8"/><path d="M72 -152V-36" stroke="{c--}" stroke-width="3" opacity=".6"/><rect x="82" y="-70" width="18" height="6" rx="3" fill="#8C8CA6"/>
<path d="M168 -92C182 -88 188 -80 188 -70H176C166 -74 164 -84 168 -92Z" fill="#FFF1C2"/><rect x="-188" y="-126" width="9" height="26" rx="3" fill="{c2}"/>
<path d="M-152 -28A38 38 0 0 1 -76 -28ZM82 -28A38 38 0 0 1 158 -28Z" fill="{c--}"/>
""" + _wheel(-114, 30) + _wheel(120, 30), shadow=1, c="#F6F6FC", c2="red", desc="tez yordam, yonida qizil xoch")

prop("fire-truck", 500, 226, """
<rect x="-244" y="-60" width="488" height="28" rx="8" fill="#4A4763"/>
<path d="M-246 -166H96V-46H-238Q-246 -46 -246 -54Z" fill="{c}"/><path d="M-246 -76H96V-46H-238Q-246 -46 -246 -54Z" fill="{c-}"/>
<path d="M104 -186H200C218 -186 226 -176 230 -160L244 -106C248 -100 248 -60 246 -52Q244 -46 236 -46H104Z" fill="{c}"/><path d="M104 -76H248V-54Q246 -46 236 -46H104Z" fill="{c-}"/>
<rect x="150" y="-200" width="44" height="15" rx="6" fill="#5B8DEF"/><path d="M158 -194H174" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".7"/>
<rect x="116" y="-170" width="44" height="52" rx="7" fill="#CFEAF8"/><path d="M170 -170H198C208 -170 212 -164 215 -154L224 -118H170Z" fill="#CFEAF8"/><path d="M186 -118L200 -168L210 -160L200 -118ZM126 -118L142 -170H152L138 -118Z" fill="#FFFFFF" opacity=".6"/>
<path d="M165 -176V-52" stroke="{c--}" stroke-width="3"/><rect x="172" y="-104" width="18" height="6" rx="3" fill="{c++}"/>
<rect x="-232" y="-150" width="66" height="64" rx="5" fill="#CFD2E0"/><rect x="-156" y="-150" width="66" height="64" rx="5" fill="#CFD2E0"/><path d="M-232 -136H-166M-232 -122H-166M-232 -108H-166M-156 -136H-90M-156 -122H-90M-156 -108H-90" stroke="#A9A9BD" stroke-width="3"/>
<circle cx="-34" cy="-118" r="32" fill="#4A4763"/><circle cx="-34" cy="-118" r="23" fill="none" stroke="#FFD25E" stroke-width="9"/><circle cx="-34" cy="-118" r="10" fill="#CFD2E0"/>
<rect x="20" y="-150" width="62" height="64" rx="5" fill="#CFD2E0"/><path d="M20 -136H82M20 -122H82M20 -108H82" stroke="#A9A9BD" stroke-width="3"/>
<rect x="-246" y="-78" width="494" height="9" fill="#FFFFFF"/>
<path d="M-246 -184L140 -220M-242 -170L142 -206" stroke="#F4F4FA" stroke-width="7" stroke-linecap="round"/><path d="M-216 -186L-215 -174M-176 -190L-175 -178M-136 -194L-135 -181M-96 -197L-95 -185M-56 -201L-55 -189M-16 -205L-15 -192M24 -209L25 -196M64 -212L65 -200M104 -216L105 -203" stroke="#CFD2E0" stroke-width="6"/>
<path d="M-160 -174H-140L-144 -166H-156ZM60 -198H76V-166H60Z" fill="#8C8CA6"/><path d="M230 -98H246V-82H232Z" fill="#FFF1C2"/>
""" + _wheel(-170, 34) + _wheel(-96, 34) + _wheel(174, 34), shadow=1, c="red", desc="o't o'chirish mashinasi, tomida narvon")

prop("truck", 480, 222, """
<rect x="-236" y="-62" width="470" height="24" rx="6" fill="#4A4763"/>
<rect x="-240" y="-222" width="336" height="164" rx="10" fill="{c2}"/><path d="M-240 -84H96V-68Q96 -58 86 -58H-230Q-240 -58 -240 -68Z" fill="{c2-}"/><path d="M78 -222H86Q96 -222 96 -212V-68Q96 -58 86 -58H78Z" fill="{c2-}"/>
<path d="M-198 -210V-96M-156 -210V-96M-114 -210V-96M-72 -210V-96M-30 -210V-96M12 -210V-96M54 -210V-96" stroke="{c2-}" stroke-width="4" stroke-linecap="round" opacity=".7"/>
<path d="M108 -182H172C196 -182 206 -166 212 -144L222 -108C236 -104 240 -96 240 -82V-50Q240 -40 230 -40H108Z" fill="{c}"/><path d="M108 -72H240V-50Q240 -40 230 -40H108Z" fill="{c-}"/>
<path d="M128 -164H168C184 -164 190 -154 195 -138L203 -110H128Z" fill="#CFEAF8"/><path d="M152 -110L172 -162L184 -156L168 -110Z" fill="#FFFFFF" opacity=".6"/>
<path d="M118 -176V-48M118 -100H204" stroke="{c-}" stroke-width="3" fill="none"/><rect x="128" y="-92" width="20" height="7" rx="3" fill="{c--}"/>
<path d="M112 -190Q112 -200 122 -200H156Q170 -200 176 -182H112Z" fill="{c-}"/><path d="M224 -100H238V-82H226Z" fill="#FFF1C2"/><rect x="222" y="-54" width="18" height="12" rx="4" fill="#CFD2E0"/>
<path d="M134 -38A40 40 0 0 1 214 -38Z" fill="{c--}"/>
""" + _wheel(-176, 34) + _wheel(-98, 34) + _wheel(174, 34), shadow=1, c="blue", c2="ivory", desc="yuk mashinasi; c — kabina, c2 — kuzov")

prop("bus", 520, 206, """
<rect x="-180" y="-206" width="110" height="16" rx="7" fill="{c-}"/><rect x="60" y="-204" width="70" height="14" rx="6" fill="{c-}"/>
<path d="M-258 -44V-172Q-258 -194 -236 -194H222C244 -194 252 -182 254 -162L260 -96V-44Q260 -30 246 -30H-244Q-258 -30 -258 -44Z" fill="{c}"/>
<path d="M-258 -62H260V-44Q260 -30 246 -30H-244Q-258 -30 -258 -44Z" fill="{c-}"/><path d="M-258 -92H260V-76H-258Z" fill="{c2}"/>
""" + _row((-242, -184, -126, -26, 32, 90), -174, 50, 60, 8, GLASS) + """
<path d="M-226 -114L-208 -174H-196L-214 -114ZM-110 -114L-92 -174H-80L-98 -114ZM48 -114L66 -174H78L60 -114Z" fill="#FFFFFF" opacity=".6"/>
<rect x="-70" y="-176" width="38" height="138" rx="5" fill="#3E4C7C"/><rect x="-66" y="-172" width="14" height="126" rx="3" fill="#CFEAF8"/><rect x="-50" y="-172" width="14" height="126" rx="3" fill="#CFEAF8"/>
<rect x="150" y="-176" width="40" height="138" rx="5" fill="#3E4C7C"/><rect x="154" y="-172" width="15" height="126" rx="3" fill="#CFEAF8"/><rect x="171" y="-172" width="15" height="126" rx="3" fill="#CFEAF8"/>
<path d="M200 -174H226C236 -174 238 -168 239 -158L244 -108H200Z" fill="#CFEAF8"/><path d="M214 -108L224 -174H234L228 -108Z" fill="#FFFFFF" opacity=".6"/>
<path d="M-236 -185H210" stroke="{c+}" stroke-width="5" stroke-linecap="round"/><path d="M246 -72H260V-52H248Z" fill="#FFF1C2"/><rect x="-258" y="-72" width="9" height="20" rx="3" fill="#FFB347"/>
<path d="M-198 -30A40 40 0 0 1 -118 -30ZM66 -30A40 40 0 0 1 146 -30Z" fill="{c--}"/>
""" + _wheel(-158, 32) + _wheel(106, 32), shadow=1, c="green", c2="white", desc="shahar avtobusi, eshiklari shu tomonda")

prop("school-bus", 484, 204, """
<path d="M-238 -48V-172Q-238 -194 -216 -194H116Q138 -194 142 -174L150 -118H204Q236 -116 238 -88V-48Q238 -34 224 -34H-224Q-238 -34 -238 -48Z" fill="{c}"/>
<path d="M-238 -62H238V-48Q238 -34 224 -34H-224Q-238 -34 -238 -48Z" fill="{c-}"/><path d="M-196 -194H92L86 -204H-190Z" fill="{c-}"/>
<path d="M-238 -108H150V-101H-238ZM-238 -84H238V-77H-238Z" fill="#35314F"/>
""" + _row((-222, -174, -126, -78, -30, 18), -176, 40, 54, 7, GLASS) + """
<path d="M-212 -122L-196 -176H-186L-202 -122ZM-116 -122L-100 -176H-90L-106 -122ZM28 -122L44 -176H54L38 -122Z" fill="#FFFFFF" opacity=".6"/><path d="M-222 -150H58" stroke="{c}" stroke-width="4"/>
<rect x="68" y="-178" width="38" height="136" rx="5" fill="{c--}"/><rect x="72" y="-174" width="14" height="124" rx="3" fill="#CFEAF8"/><rect x="88" y="-174" width="14" height="124" rx="3" fill="#CFEAF8"/>
<path d="M114 -176H120Q127 -176 129 -166L136 -120H114Z" fill="#CFEAF8"/><path d="M154 -108H200" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
<path d="M-64 -102L-56 -110H-46L-38 -102V-92L-46 -84H-56L-64 -92Z" fill="#E8596A"/><circle cx="-51" cy="-97" r="5" fill="#FFFFFF"/>
<circle cx="106" cy="-186" r="6" fill="#E8596A"/><circle cx="-222" cy="-185" r="6" fill="#E8596A"/><path d="M222 -106Q236 -102 238 -88H224Q216 -96 222 -106Z" fill="#FFF1C2"/><rect x="204" y="-50" width="38" height="12" rx="5" fill="#4A4763"/>
<path d="M-190 -34A40 40 0 0 1 -110 -34ZM126 -34A40 40 0 0 1 206 -34Z" fill="{c--}"/>
""" + _wheel(-150, 34) + _wheel(166, 34), shadow=1, c="#FFC23D", desc="sariq maktab avtobusi")

prop("cement-truck", 460, 230, """
<rect x="-226" y="-62" width="452" height="24" rx="6" fill="#4A4763"/><path d="M-190 -62L-176 -130H-160L-164 -62ZM54 -62V-120H76V-62Z" fill="#8C8CA6"/>
<path d="M-196 -196C-150 -222 -90 -238 -40 -226C14 -212 60 -176 80 -140C86 -124 80 -106 62 -98C10 -76 -70 -76 -120 -100C-160 -120 -190 -150 -206 -178C-210 -188 -206 -192 -196 -196Z" fill="{c2}"/>
<path d="M82 -128C82 -114 76 -104 62 -98C10 -76 -70 -76 -120 -100C-160 -120 -190 -150 -206 -178C-150 -128 -20 -98 82 -128Z" fill="{c2-}"/>
<path d="M-120 -218C-140 -180 -140 -140 -120 -100L-96 -91C-120 -132 -118 -184 -92 -227ZM-24 -222C-40 -180 -40 -130 -24 -84L4 -84C-16 -130 -14 -180 6 -212Z" fill="{c}"/>
<path d="M-172 -196Q-150 -208 -132 -212M20 -190Q42 -174 54 -156" stroke="{c2++}" stroke-width="7" stroke-linecap="round" fill="none"/>
<path d="M-216 -204L-190 -196L-206 -170L-230 -186Z" fill="#8C8CA6"/><path d="M-218 -166H-196L-206 -96H-224Z" fill="#CFD2E0"/>
<path d="M98 -178H168C188 -178 196 -166 202 -146L212 -110C226 -106 230 -98 230 -84V-50Q230 -40 220 -40H98Z" fill="{c}"/><path d="M98 -74H230V-50Q230 -40 220 -40H98Z" fill="{c-}"/>
<path d="M118 -162H162C176 -162 182 -152 186 -138L194 -110H118Z" fill="#CFEAF8"/><path d="M142 -110L162 -160L174 -154L160 -110Z" fill="#FFFFFF" opacity=".6"/><rect x="118" y="-96" width="20" height="7" rx="3" fill="{c--}"/><path d="M214 -100H228V-82H216Z" fill="#FFF1C2"/>
<path d="M128 -38A40 40 0 0 1 208 -38Z" fill="{c--}"/>
""" + _wheel(-160, 34) + _wheel(-82, 34) + _wheel(168, 34), shadow=1, c="orange", c2="ivory", desc="beton qorgich mashina")

# --- ikki g'ildirakli ------------------------------------------------------------------------------------------

prop("motorcycle", 242, 156, """
<path d="M-82 -39L0 -46M82 -39L50 -122" stroke="#A9A9BD" stroke-width="9" stroke-linecap="round"/>
<circle cx="-82" cy="-39" r="32" fill="none" stroke="#35314F" stroke-width="14"/><circle cx="-82" cy="-39" r="24" fill="none" stroke="#CFD2E0" stroke-width="4"/><circle cx="-82" cy="-39" r="9" fill="#8C8CA6"/>
<circle cx="82" cy="-39" r="32" fill="none" stroke="#35314F" stroke-width="14"/><circle cx="82" cy="-39" r="24" fill="none" stroke="#CFD2E0" stroke-width="4"/><circle cx="82" cy="-39" r="9" fill="#8C8CA6"/>
<path d="M-30 -84H36L30 -36Q28 -28 18 -28H-18Q-28 -28 -28 -38Z" fill="#8C8CA6"/><circle cx="-4" cy="-48" r="15" fill="#CFD2E0"/><circle cx="-4" cy="-48" r="7" fill="#8C8CA6"/><path d="M-22 -74H30M-22 -66H28" stroke="#6D6A88" stroke-width="4"/>
<path d="M16 -34H-60L-112 -50" stroke="#CFD2E0" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M-88 -42L-112 -50" stroke="#6D6A88" stroke-width="12" stroke-linecap="round"/>
<path d="M-112 -104L-62 -92L-26 -84V-70H-62C-88 -72 -108 -88 -112 -104Z" fill="{c}"/><path d="M-96 -104C-74 -98 -58 -102 -44 -94C-32 -88 -22 -88 -12 -92V-78H-46C-66 -80 -90 -88 -96 -104Z" fill="#4A4763"/>
<path d="M-18 -92C-10 -116 24 -124 50 -112C58 -106 54 -88 40 -80H-14C-20 -82 -20 -88 -18 -92Z" fill="{c}"/><path d="M54 -104C54 -94 48 -84 40 -80H-14C-20 -82 -20 -88 -18 -92C6 -88 34 -92 54 -104Z" fill="{c-}"/><path d="M0 -106Q14 -114 30 -112" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M46 -66C54 -92 104 -96 120 -62C104 -76 66 -80 46 -66Z" fill="{c}"/><path d="M60 -122C74 -128 80 -142 76 -156C62 -150 52 -136 52 -122Z" fill="#CFEAF8"/>
<path d="M50 -122L44 -140L24 -144" stroke="#35314F" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M50 -122H66Q74 -122 74 -112T66 -100H54Z" fill="{c-}"/><ellipse cx="72" cy="-111" rx="6" ry="11" fill="#FFF1C2"/><rect x="-116" y="-106" width="10" height="9" rx="3" fill="#E8596A"/>
""", shadow=1, c="red", desc="mototsikl; o'rindiq x=-50, y=-98", hold=(24, -144))

prop("bicycle", 250, 162, """
<circle cx="-74" cy="-48" r="44" fill="none" stroke="#4A4763" stroke-width="7"/><circle cx="74" cy="-48" r="44" fill="none" stroke="#4A4763" stroke-width="7"/>
""" + _spokes(-74, -48, 41, 10, "#A9A9BD", 2) + _spokes(74, -48, 41, 10, "#A9A9BD", 2) + """
<path d="M-74 -48L-10 -46L-32 -116L-74 -48ZM-28 -104L44 -116L-10 -46M74 -48L40 -128" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M-24 -109L36 -119" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
<path d="M-32 -114L-36 -130M40 -128L36 -146" stroke="#A9A9BD" stroke-width="6" stroke-linecap="round"/>
<path d="M-62 -138C-48 -142 -30 -140 -14 -134C-14 -128 -22 -128 -34 -128C-48 -126 -62 -128 -62 -138Z" fill="#4A4763"/>
<path d="M36 -146C50 -156 66 -152 66 -142C64 -132 54 -132 48 -134" stroke="#8C8CA6" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M54 -133H44" stroke="#4A4763" stroke-width="9" stroke-linecap="round"/>
<path d="M-74 -52L-10 -60M-74 -44L-10 -32" stroke="#6D6A88" stroke-width="3"/><circle cx="-10" cy="-46" r="14" fill="none" stroke="#6D6A88" stroke-width="5"/>
<path d="M-10 -46L4 -20" stroke="#6D6A88" stroke-width="6" stroke-linecap="round"/><rect x="-6" y="-20" width="22" height="7" rx="3" fill="#4A4763"/><circle cx="-74" cy="-48" r="6" fill="#6D6A88"/><circle cx="74" cy="-48" r="6" fill="#6D6A88"/>
""", shadow=1, c="teal", desc="velosiped; egar (-38,-136), rul (50,-140), pedal (5,-17)", hold=(48, -134))

prop("scooter", 218, 168, """
<path d="M-108 -58C-108 -92 -72 -100 -26 -94C-12 -90 -6 -62 -8 -36H-98C-105 -40 -108 -48 -108 -58Z" fill="{c}"/><path d="M-108 -58C-60 -46 -30 -50 -9 -62C-7 -52 -7 -44 -8 -36H-98C-105 -40 -108 -48 -108 -58Z" fill="{c-}"/>
<path d="M-12 -48H30C36 -80 40 -104 34 -132L54 -136C66 -100 62 -62 54 -36Q52 -30 44 -30H-12Z" fill="{c}"/><path d="M34 -132L42 -134C50 -104 46 -70 36 -44H-12V-48H30C36 -80 40 -104 34 -132Z" fill="{c-}"/>
<path d="M48 -34C50 -64 100 -66 106 -28C90 -38 66 -40 48 -34Z" fill="{c}"/><path d="M58 -48Q72 -56 88 -48" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M28 -130C28 -152 60 -156 72 -142C74 -130 66 -124 54 -124H34Z" fill="{c}"/><circle cx="68" cy="-138" r="10" fill="#FFF1C2"/><path d="M44 -146L26 -156" stroke="#4A4763" stroke-width="8" stroke-linecap="round"/><path d="M52 -148L60 -164" stroke="#8C8CA6" stroke-width="3"/><circle cx="62" cy="-162" r="6" fill="#CFD2E0"/>
<path d="M-84 -100H-32L-26 -88H-92Z" fill="{c--}"/><rect x="-96" y="-112" width="74" height="19" rx="9" fill="{c2}"/><path d="M-86 -106H-46" stroke="{c2+}" stroke-width="4" stroke-linecap="round"/><path d="M-96 -72Q-86 -84 -62 -84" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/><rect x="-109" y="-78" width="9" height="16" rx="4" fill="#E8596A"/>
<path d="M-54 -34H-20" stroke="#8C8CA6" stroke-width="8" stroke-linecap="round"/>
""" + _wheel(-64, 25) + _wheel(76, 25), shadow=1, c="mint", c2="brown", desc="moped (Vespa turi); o'rindiq y=-112", hold=(26, -156))

prop("kick-scooter", 140, 150, """
<path d="M52 -16L36 -140" stroke="#A9A9BD" stroke-width="8" stroke-linecap="round"/><path d="M50 -28L42 -92" stroke="{c}" stroke-width="12" stroke-linecap="round"/>
<path d="M-66 -28L-48 -22H34Q46 -22 50 -34" stroke="{c-}" stroke-width="9" stroke-linecap="round" fill="none"/><path d="M-46 -26H32" stroke="{c+}" stroke-width="5" stroke-linecap="round"/>
<path d="M18 -138L52 -144" stroke="#6D6A88" stroke-width="7" stroke-linecap="round"/><path d="M12 -137L26 -139M46 -143L58 -145" stroke="#4A4763" stroke-width="10" stroke-linecap="round"/>
""" + _wheel(-56, 13) + _wheel(54, 13), shadow=1, c="pink", desc="oyoq bilan haydaladigan samokat", hold=(20, -138))

# --- temir yo'l ------------------------------------------------------------------------------------------------


def _bogie(x):
    return (f'<rect x="{x - 46}" y="-34" width="92" height="14" rx="5" fill="#4A4763"/>'
            + "".join(f'<circle cx="{x + d}" cy="-17" r="17" fill="{TYRE}"/><circle cx="{x + d}" cy="-17" r="8" fill="#A9A9BD"/>' for d in (-26, 26)))


prop("train", 560, 172, _bogie(-196) + _bogie(110) + """
<path d="M-280 -46V-156Q-280 -172 -264 -172H90C166 -172 226 -140 264 -92C284 -66 280 -40 254 -30H-266Q-280 -30 -280 -46Z" fill="{c}"/>
<path d="M-280 -58H276C274 -44 268 -35 254 -30H-266Q-280 -30 -280 -46Z" fill="{c-}"/><path d="M-280 -88H266C274 -78 278 -68 277 -58H-280Z" fill="{c2}"/><path d="M-280 -66H278L277 -58H-280Z" fill="{c2-}"/>
""" + _row((-222, -172, -122, -72, -22, 28), -146, 40, 40, 8, DARK) + """
<path d="M-212 -106L-196 -146H-186L-202 -106ZM-112 -106L-96 -146H-86L-102 -106ZM-12 -106L4 -146H14L-2 -106Z" fill="#CFEAF8" opacity=".5"/>
<path d="M136 -152C180 -144 214 -124 238 -98H172C150 -98 138 -112 136 -130Z" fill="#3E4C7C"/><path d="M152 -146C166 -142 178 -136 190 -130L166 -106C152 -112 148 -130 152 -146Z" fill="#CFEAF8" opacity=".55"/>
<rect x="84" y="-150" width="38" height="112" rx="6" fill="{c--}" opacity=".45"/><rect x="87" y="-147" width="32" height="106" rx="5" fill="{c}"/><rect x="93" y="-140" width="20" height="38" rx="5" fill="#3E4C7C"/><rect x="87" y="-88" width="32" height="30" fill="{c2}"/>
<path d="M-264 -162H84" stroke="{c++}" stroke-width="5" stroke-linecap="round"/><path d="M-250 -168V-34" stroke="{c-}" stroke-width="4"/><ellipse cx="258" cy="-78" rx="12" ry="6" fill="#FFF1C2" transform="rotate(38 258 -78)"/>
""", shadow=1, c="#F4F4FA", c2="blue", desc="zamonaviy tezyurar poyezd; c2 — chizig'i")

prop("steam-train", 500, 262, """
<circle cx="112" cy="-222" r="17" fill="#FFFFFF"/><circle cx="84" cy="-238" r="22" fill="#FFFFFF"/><circle cx="46" cy="-242" r="18" fill="#F4F4FA"/><circle cx="16" cy="-234" r="12" fill="#F4F4FA"/><circle cx="66" cy="-226" r="15" fill="#DCDAEA"/>
<path d="M-222 -126C-214 -146 -196 -138 -188 -146C-176 -152 -164 -142 -156 -138C-150 -136 -146 -130 -146 -124H-222Z" fill="#4A4763"/>
<rect x="-240" y="-128" width="104" height="82" rx="6" fill="{c-}"/><rect x="-240" y="-128" width="104" height="14" rx="5" fill="{c}"/><rect x="-228" y="-102" width="80" height="42" rx="5" fill="none" stroke="{c2}" stroke-width="4"/>
<rect x="-144" y="-50" width="24" height="10" fill="#4A4763"/><rect x="-124" y="-60" width="326" height="22" rx="5" fill="#4A4763"/>
<path d="M-40 -152H170Q190 -152 190 -132V-78Q190 -58 170 -58H-40Z" fill="{c}"/><path d="M-40 -84H190V-78Q190 -58 170 -58H-40Z" fill="{c-}"/><path d="M-30 -142H156" stroke="{c+}" stroke-width="7" stroke-linecap="round"/>
<path d="M164 -154H176Q196 -154 196 -134V-76Q196 -56 176 -56H164Z" fill="#4A4763"/><path d="M6 -152V-58M84 -152V-58" stroke="{c2}" stroke-width="6"/>
<path d="M114 -152L108 -196H102V-206H144V-196H138L132 -152Z" fill="#4A4763"/><rect x="100" y="-208" width="46" height="12" rx="4" fill="{c2}"/><path d="M28 -152V-162C28 -182 62 -182 62 -162V-152Z" fill="{c2}"/>
<path d="M-120 -190H-40V-50H-120Z" fill="{c}"/><path d="M-120 -80H-40V-50H-120Z" fill="{c-}"/><rect x="-106" y="-174" width="52" height="50" rx="8" fill="#CFEAF8"/><path d="M-94 -124L-76 -174H-64L-82 -124Z" fill="#FFFFFF" opacity=".6"/><path d="M-138 -188Q-134 -204 -116 -204H-42Q-26 -204 -22 -188Z" fill="#4A4763"/>
<circle cx="202" cy="-130" r="11" fill="{c2}"/><ellipse cx="208" cy="-130" rx="6" ry="9" fill="#FFF6D9"/><path d="M196 -54H214L246 -6Q246 -2 242 -2H190Z" fill="{c}"/><path d="M204 -52L208 -4M212 -50L228 -4" stroke="{c--}" stroke-width="4"/>
""" + "".join(f'<circle cx="{x}" cy="{-r}" r="{r}" fill="#35314F"/><circle cx="{x}" cy="{-r}" r="{r - 7}" fill="{{c}}"/>' + _spokes(x, -r, r - 7, 6, "#35314F", 4) + f'<circle cx="{x}" cy="{-r}" r="6" fill="#CFD2E0"/>' for x, r in ((-212, 20), (-164, 20), (-84, 32), (-14, 32), (56, 32), (118, 20), (164, 20)))
     + '<path d="M-84 -24H56L122 -28" stroke="#CFD2E0" stroke-width="7" stroke-linecap="round" fill="none"/>', shadow=1, c="red", c2="gold", desc="parovoz: bug'li, tutunli eski poyezd")

prop("tram", 460, 244, _bogie(-128) + _bogie(128) + """
<path d="M-20 -190L20 -214L-12 -238M-44 -240H30" stroke="#6D6A88" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><rect x="-60" y="-198" width="120" height="14" rx="6" fill="#8C8CA6"/>
<path d="M-226 -44L-220 -150C-218 -178 -206 -190 -184 -190H184C206 -190 218 -178 220 -150L226 -44Q226 -28 212 -28H-212Q-226 -28 -226 -44Z" fill="{c2}"/>
<path d="M-224 -88H224L226 -44Q226 -28 212 -28H-212Q-226 -28 -226 -44Z" fill="{c}"/><path d="M-225 -54H225L226 -44Q226 -28 212 -28H-212Q-226 -28 -226 -44Z" fill="{c-}"/>
<path d="M-206 -102L-202 -148Q-200 -170 -184 -170H-168V-102ZM206 -102L202 -148Q200 -170 184 -170H168V-102Z" fill="#CFEAF8"/>
""" + _row((-92, -28, 36), -170, 56, 68, 8, GLASS) + """
<path d="M-74 -102L-54 -170H-42L-62 -102ZM54 -102L74 -170H86L66 -102ZM176 -102L190 -168L198 -160L188 -102Z" fill="#FFFFFF" opacity=".6"/>
<rect x="-156" y="-174" width="54" height="138" rx="6" fill="{c--}"/><rect x="-151" y="-168" width="21" height="124" rx="4" fill="#CFEAF8"/><rect x="-128" y="-168" width="21" height="124" rx="4" fill="#CFEAF8"/>
<rect x="102" y="-174" width="54" height="138" rx="6" fill="{c--}"/><rect x="107" y="-168" width="21" height="124" rx="4" fill="#CFEAF8"/><rect x="130" y="-168" width="21" height="124" rx="4" fill="#CFEAF8"/>
<path d="M-176 -181H176" stroke="{c2-}" stroke-width="4" stroke-linecap="round"/><path d="M-84 -78H86" stroke="{c+}" stroke-width="5" stroke-linecap="round"/><circle cx="212" cy="-70" r="8" fill="#FFF1C2"/><circle cx="-212" cy="-70" r="7" fill="#FFB347"/>
""", shadow=1, c="red", c2="cream", desc="shahar tramvayi, tomida pantograf")

prop("metro", 560, 176, _bogie(-190) + _bogie(190) + """
<path d="M-280 -46V-158Q-280 -176 -262 -176H228C252 -176 262 -166 266 -148L280 -70V-44Q280 -30 266 -30H-264Q-280 -30 -280 -46Z" fill="{c}"/>
<path d="M-280 -52H280V-44Q280 -30 266 -30H-264Q-280 -30 -280 -46Z" fill="{c-}"/><path d="M-280 -84H278L280 -66H-280Z" fill="{c2}"/><path d="M-280 -176H-270V-30H-280Z" fill="{c--}" opacity=".5"/>
<path d="M-258 -167H222" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
""" + _row((-262, -140, -18, 104), -152, 40, 50, 9, DARK) + "".join(
    f'<rect x="{x}" y="-158" width="68" height="122" rx="5" fill="{{c--}}"/><rect x="{x + 3}" y="-155" width="30" height="116" rx="3" fill="{{c2}}"/><rect x="{x + 35}" y="-155" width="30" height="116" rx="3" fill="{{c2}}"/>'
    f'<rect x="{x + 8}" y="-146" width="20" height="50" rx="6" fill="#3E4C7C"/><rect x="{x + 40}" y="-146" width="20" height="50" rx="6" fill="#3E4C7C"/>' for x in (-216, -94, 28)) + """
<path d="M-254 -102L-240 -152H-230L-244 -102ZM-132 -102L-118 -152H-108L-122 -102ZM-10 -102L4 -152H14L0 -102ZM112 -102L126 -152H136L122 -102Z" fill="#CFEAF8" opacity=".5"/>
<path d="M206 -158H234Q246 -158 249 -146L260 -98H206Z" fill="#3E4C7C"/><path d="M220 -98L232 -156L242 -152L234 -98Z" fill="#CFEAF8" opacity=".55"/><path d="M196 -160V-38M162 -160V-38" stroke="{c-}" stroke-width="3"/><path d="M264 -62H280V-48H266Z" fill="#FFF1C2"/>
""", shadow=1, c="silver", c2="violet", desc="metro vagoni; c2 — eshik va chiziq rangi")

# --- havo transporti -------------------------------------------------------------------------------------------

prop("plane", 460, 176, """
<path d="M52 -112L-14 -152Q-18 -156 -10 -156H8Q14 -156 18 -152L88 -112Z" fill="{c-}"/>
<path d="M-196 -98L-228 -170Q-230 -176 -222 -176H-196Q-190 -176 -186 -171L-124 -106Z" fill="{c}"/><path d="M-196 -98L-228 -170Q-230 -176 -222 -176H-216L-168 -102Z" fill="{c-}"/>
<path d="M-206 -92C-180 -112 -140 -118 -90 -118H140C186 -118 218 -100 228 -80C234 -62 200 -48 150 -48H-50C-120 -50 -180 -72 -206 -92Z" fill="{c2}"/>
<path d="M-206 -92C-120 -72 120 -62 230 -74C230 -58 196 -48 150 -48H-50C-120 -50 -180 -72 -206 -92Z" fill="{c2-}"/>
<path d="M184 -110C200 -104 212 -96 219 -88H190Q184 -88 184 -94Z" fill="#3E4C7C"/><path d="M-120 -109H130" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".8"/>
""" + _row(range(-108, 160, 22), -98, 11, 14, 5, "#5B7FB8") + """
<path d="M-184 -88L-226 -66Q-228 -62 -222 -62H-200L-150 -82Z" fill="{c}"/>
<path d="M-12 -44H24Q36 -44 36 -31T24 -18H-12Q-20 -31 -12 -44Z" fill="#8C8CA6"/><path d="M20 -44H24Q36 -44 36 -31T24 -18H20Q26 -31 20 -44Z" fill="#4A4763"/>
<path d="M70 -76H-14L-92 -6Q-96 0 -88 0H-66Q-60 0 -54 -4L66 -60Q76 -66 70 -76Z" fill="{c}"/><path d="M66 -60Q76 -66 72 -74L-88 -10L-92 -6Q-96 0 -88 0H-66Q-60 0 -54 -4Z" fill="{c-}"/>
""", c="blue", c2="#F6F6FC", desc="yo'lovchi samolyoti, o'ngga uchmoqda; c — qanot va dum")

prop("small-plane", 300, 132, """
<path d="M-118 -72L-146 -122Q-148 -128 -140 -128H-122Q-116 -128 -112 -122L-82 -78Z" fill="{c-}"/>
<path d="M-134 -66C-120 -80 -80 -82 -44 -88C-32 -110 -14 -118 14 -118C44 -118 58 -108 68 -88C96 -86 118 -80 122 -62C122 -46 104 -36 76 -34H-10C-60 -36 -110 -50 -134 -66Z" fill="{c}"/>
<path d="M-134 -66C-60 -56 60 -54 122 -62C122 -46 104 -36 76 -34H-10C-60 -36 -110 -50 -134 -66Z" fill="{c-}"/>
<path d="M-30 -86C-20 -102 -8 -108 8 -108V-84Z" fill="#CFEAF8"/><path d="M16 -108C38 -108 48 -102 56 -86L16 -84Z" fill="#CFEAF8"/><path d="M26 -85L38 -106L46 -100L36 -85Z" fill="#FFFFFF" opacity=".6"/>
<path d="M-96 -72L18 -74" stroke="{c2}" stroke-width="7" stroke-linecap="round"/><path d="M-128 -76H-86Q-80 -70 -88 -68H-130Q-140 -70 -128 -76Z" fill="{c2}"/>
<path d="M-70 -122Q0 -138 88 -124Q96 -118 88 -114Q0 -110 -70 -114Q-78 -118 -70 -122Z" fill="{c2}"/><path d="M-72 -117Q0 -114 92 -119Q92 -116 88 -114Q0 -110 -70 -114Q-73 -115 -72 -117Z" fill="{c2-}"/><path d="M-26 -114L-8 -68M50 -114L34 -68" stroke="#8C8CA6" stroke-width="4"/>
<path d="M14 -36L4 -16M88 -36L94 -14" stroke="#8C8CA6" stroke-width="6" stroke-linecap="round"/><circle cx="4" cy="-14" r="14" fill="#35314F"/><circle cx="4" cy="-14" r="6" fill="#CFD2E0"/><circle cx="94" cy="-12" r="12" fill="#35314F"/><circle cx="94" cy="-12" r="5" fill="#CFD2E0"/>
<ellipse cx="136" cy="-64" rx="8" ry="46" fill="#9FD3F5" opacity=".55"/><path d="M134 -108Q144 -86 137 -64Q130 -40 138 -20Q126 -40 134 -64Q140 -86 134 -108Z" fill="#6D6A88"/><path d="M120 -76Q142 -72 146 -64Q142 -54 120 -52Z" fill="{c2}"/>
""", c="yellow", c2="red", desc="parrakli kichik samolyot")

prop("helicopter", 340, 180, """
<path d="M-24 -106L-142 -112L-150 -94L-20 -66Z" fill="{c-}"/><path d="M-138 -106L-162 -146H-144L-118 -108Z" fill="{c2}"/><circle cx="-146" cy="-108" r="24" fill="#CFD2E0" opacity=".6"/><path d="M-160 -126L-132 -90M-128 -122L-164 -94" stroke="#6D6A88" stroke-width="5" stroke-linecap="round"/>
<path d="M-62 -80C-60 -116 -20 -138 34 -138C88 -138 124 -108 128 -74C128 -48 104 -36 70 -36H-8C-40 -38 -62 -54 -62 -80Z" fill="{c}"/>
<path d="M-60 -68C0 -58 80 -58 128 -68C126 -46 102 -36 70 -36H-8C-36 -38 -56 -50 -60 -68Z" fill="{c-}"/>
<path d="M52 -128C90 -124 114 -104 118 -78C100 -72 74 -72 52 -74Z" fill="#CFEAF8"/><path d="M66 -74L86 -116L98 -108L80 -73Z" fill="#FFFFFF" opacity=".6"/><rect x="-6" y="-124" width="46" height="50" rx="10" fill="#CFEAF8"/><path d="M4 -74L20 -124H30L14 -74Z" fill="#FFFFFF" opacity=".6"/>
<path d="M-50 -62C10 -54 80 -54 126 -62" stroke="{c2}" stroke-width="7" fill="none"/><path d="M-44 -96Q-34 -116 -14 -124" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M4 -136L12 -156H34L46 -137Z" fill="{c--}"/><rect x="18" y="-172" width="9" height="20" fill="#6D6A88"/><path d="M-134 -170Q22 -182 170 -170Q22 -160 -134 -170Z" fill="#6D6A88"/><circle cx="22" cy="-171" r="8" fill="#4A4763"/>
<path d="M-10 -38L-20 -8M74 -38L82 -8" stroke="#8C8CA6" stroke-width="6"/><path d="M-52 -5H100Q116 -5 122 -16" stroke="#6D6A88" stroke-width="8" stroke-linecap="round" fill="none"/>
""", c="orange", c2="white", desc="vertolyot")

prop("balloon-hot-air", 210, 300, """
<path d="M-60 -122L-20 -44M60 -122L20 -44M-18 -108L-9 -44M18 -108L9 -44" stroke="#9A6244" stroke-width="3"/>
<path d="M0 -300C-66 -300 -105 -254 -105 -204C-105 -160 -64 -136 -44 -104H44C64 -136 105 -160 105 -204C105 -254 66 -300 0 -300Z" fill="{c}"/>
<path d="M0 -300C-40 -290 -62 -250 -62 -204C-62 -160 -36 -130 -26 -104H26C36 -130 62 -160 62 -204C62 -250 40 -290 0 -300Z" fill="{c2}"/>
<path d="M0 -300C-16 -286 -24 -250 -24 -204C-24 -160 -14 -130 -9 -104H9C14 -130 24 -160 24 -204C24 -250 16 -286 0 -300Z" fill="{c}"/>
<path d="M0 -300C66 -300 105 -254 105 -204C105 -160 64 -136 44 -104H20C50 -140 76 -166 76 -210C76 -256 46 -290 0 -300Z" fill="#2B1F5C" opacity=".16"/>
<path d="M-88 -214C-86 -242 -72 -264 -52 -276" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round" opacity=".55" fill="none"/>
<path d="M-44 -104H44L38 -94H-38Z" fill="{c3}"/><path d="M-6 -62Q-10 -76 0 -86Q10 -76 6 -62Z" fill="#FFA24A"/>
<path d="M-27 -44H27L23 -6Q22 0 16 0H-16Q-22 0 -23 -6Z" fill="#C98F62"/><path d="M12 -44H27L23 -6Q22 0 16 0H4Q14 -20 12 -44Z" fill="#9A6244"/><path d="M-25 -28H25M-24 -14H23" stroke="#9A6244" stroke-width="3"/><rect x="-31" y="-50" width="62" height="10" rx="5" fill="#7A4D33"/>
""", c="coral", c2="yellow", c3="violet", desc="havo shari, savati bilan")

# --- suv transporti --------------------------------------------------------------------------------------------

prop("boat", 290, 100, """
<path d="M-30 -60L-96 -96" stroke="{c2-}" stroke-width="7" stroke-linecap="round"/>
<path d="M-142 -76C-60 -64 60 -64 142 -80L120 -40H-120Z" fill="{c--}"/><path d="M-84 -66H-46V-48H-78ZM52 -66H92V-48H58Z" fill="{c2}"/><path d="M-84 -66H-46V-60H-83ZM52 -66H92V-60H54Z" fill="{c2+}"/>
<path d="M-145 -76C-60 -36 60 -36 145 -80C140 -36 112 0 84 0H-82C-112 0 -138 -34 -145 -76Z" fill="{c}"/>
<path d="M-126 -30C-60 -14 60 -14 127 -32C116 -14 100 0 84 0H-82C-100 0 -116 -12 -126 -30Z" fill="{c-}"/><path d="M-137 -54C-60 -24 60 -24 138 -57" stroke="{c--}" stroke-width="3" fill="none"/>
<path d="M-142 -76C-60 -36 60 -36 142 -80" stroke="{c2}" stroke-width="8" stroke-linecap="round" fill="none"/>
<path d="M44 -84L-60 -20" stroke="{c2}" stroke-width="7" stroke-linecap="round"/><path d="M-50 -34L-44 -22L-88 -2Q-100 2 -102 -5Q-103 -11 -96 -15Z" fill="{c2}"/><circle cx="-8" cy="-52" r="6" fill="#6D6A88"/>
""", c="#C98F62", c2="tan", desc="eshkakli yog'och qayiq; pasti suvga botsin", hold=(40, -82))

prop("motorboat", 320, 110, """
<path d="M-152 -92H-134Q-130 -92 -130 -86V-60H-156V-86Q-156 -92 -152 -92Z" fill="#4A4763"/><path d="M-150 -60H-140V-14H-150Z" fill="#8C8CA6"/>
<path d="M-134 -66H40L20 -84H-70L-84 -66Z" fill="{c2-}"/><path d="M-60 -66V-92Q-60 -98 -54 -98H-46Q-40 -98 -40 -92V-66Z" fill="#9A6244"/><path d="M14 -72L-4 -108H8L52 -72Z" fill="#CFEAF8"/><path d="M-4 -108H8L52 -72" stroke="#8C8CA6" stroke-width="4" fill="none"/>
<path d="M-136 -68H30C80 -72 126 -78 158 -82C140 -36 104 0 60 0H-116Q-130 0 -132 -12Z" fill="{c2}"/><path d="M-133 -22H118C102 -8 84 0 60 0H-116Q-130 0 -132 -12Z" fill="{c}"/>
<path d="M-135 -52C-40 -48 60 -52 148 -64L140 -50C60 -38 -40 -36 -134 -38Z" fill="{c}"/><path d="M-133 -10H98C86 -4 74 0 60 0H-116Q-128 0 -133 -10Z" fill="{c-}"/>
""", c="red", c2="white", desc="motorli qayiq")

prop("sailboat", 250, 310, """
<path d="M-4 -46V-302" stroke="#7A4D33" stroke-width="8" stroke-linecap="round"/><path d="M-4 -304L-34 -296L-4 -286Z" fill="{c}"/>
<path d="M6 -284C60 -220 92 -150 104 -78C70 -66 36 -66 6 -72Z" fill="{c2}"/><path d="M6 -284C60 -220 92 -150 104 -78C90 -73 76 -70 62 -69C66 -140 44 -220 6 -284Z" fill="{c2-}"/><path d="M6 -152C36 -146 62 -146 83 -152L93 -124C64 -116 34 -116 6 -122Z" fill="{c}"/>
<path d="M-14 -262C-40 -200 -68 -130 -108 -82C-76 -70 -44 -70 -14 -76Z" fill="{c3}"/><path d="M-14 -262C-22 -200 -30 -130 -48 -72C-36 -72 -24 -74 -14 -76Z" fill="{c3-}"/>
<path d="M-8 -62H100" stroke="#7A4D33" stroke-width="7" stroke-linecap="round"/>
<path d="M-124 -56C-50 -44 50 -44 124 -58C116 -22 94 0 70 0H-66C-94 0 -116 -22 -124 -56Z" fill="{c}"/><path d="M-110 -26C-40 -14 50 -14 112 -28C102 -10 88 0 70 0H-66C-86 0 -100 -10 -110 -26Z" fill="{c-}"/><path d="M-118 -42C-50 -30 50 -30 119 -44" stroke="#FFFFFF" stroke-width="7" fill="none"/>
""", c="red", c2="white", c3="cream", desc="yelkanli qayiq; c2, c3 — yelkanlar")

prop("ship", 540, 236, """
<path d="M34 -168L42 -230H86L80 -168Z" fill="{c2}"/><path d="M42 -230H86L84 -210H39Z" fill="#4A4763"/><path d="M-46 -168L-38 -230H6L0 -168Z" fill="{c2}"/><path d="M-38 -230H6L4 -210H-41Z" fill="#4A4763"/>
<path d="M-130 -172H140Q150 -172 154 -164L166 -134H-140V-162Q-140 -172 -130 -172Z" fill="#FFFFFF"/><path d="M-196 -138H190Q198 -138 202 -130L214 -96H-206V-128Q-206 -138 -196 -138Z" fill="#F4F4FA"/>
<path d="M-140 -140H164L166 -134H-140ZM-206 -104H211L214 -94H-206Z" fill="#DCDAEA"/>
""" + _row(range(-122, 110, 26), -161, 14, 14, 3, DARK) + '<path d="M118 -162H140L148 -146H118Z" fill="#3E4C7C"/>' + _row(range(-188, 180, 26), -126, 14, 14, 3, DARK) + """
<path d="M-264 -98H268C254 -60 236 -24 214 0H-226C-246 -22 -258 -58 -264 -98Z" fill="{c}"/><path d="M-250 -46H246C236 -28 226 -12 214 0H-226C-238 -12 -245 -28 -250 -46Z" fill="{c2}"/><path d="M-239 -20H232L214 0H-226Q-233 -8 -239 -20Z" fill="{c2-}"/>
<path d="M-264 -98H268L264 -86H-262Z" fill="{c+}"/>
""" + "".join(f'<circle cx="{x}" cy="-66" r="7" fill="#CFEAF8"/>' for x in range(-216, 200, 36)) + """
<path d="M220 -108V-128M-240 -98V-124H-206" stroke="#8C8CA6" stroke-width="4" fill="none"/><path d="M234 -78V-62M226 -66Q234 -54 242 -66" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="navy", c2="red", desc="yo'lovchi kemasi; pasti suvga botsin")

prop("cargo-ship", 560, 220, """
<path d="M-250 -96V-196Q-250 -204 -242 -204H-190Q-182 -204 -182 -196V-96Z" fill="#F4F4FA"/><path d="M-196 -204H-190Q-182 -204 -182 -196V-96H-196Z" fill="#DCDAEA"/><path d="M-262 -204H-172V-192H-262Z" fill="{c}"/><path d="M-236 -204V-220H-212V-204Z" fill="{c-}"/>
<rect x="-242" y="-184" width="52" height="16" rx="3" fill="#3E4C7C"/><path d="M-240 -152H-196M-240 -132H-196M-240 -112H-196" stroke="#3E4C7C" stroke-width="7" stroke-linecap="round" stroke-dasharray="1 13"/>
""" + "".join(f'<rect x="{-164 + i * 74}" y="{y}" width="70" height="32" rx="2" fill="{f}"/><path d="M{-152 + i * 74} {y + 6}V{y + 26}M{-138 + i * 74} {y + 6}V{y + 26}M{-124 + i * 74} {y + 6}V{y + 26}M{-110 + i * 74} {y + 6}V{y + 26}" stroke="#2B1F5C" stroke-opacity=".18" stroke-width="5"/>'
              for i, y, f in ((0, -126, "#5B8DEF"), (1, -126, "#FFB347"), (2, -126, "#46AB79"), (3, -126, "#E8596A"), (4, -126, "#8FA3FF"), (0, -160, "#46AB79"), (1, -160, "#E8596A"), (2, -160, "#FFD25E"), (3, -160, "#5B8DEF"), (1, -194, "#8FA3FF"), (2, -194, "#FF8A73"))) + """
<path d="M-276 -96H216L228 -112H278C268 -66 250 -26 232 0H-244C-262 -24 -272 -58 -276 -96Z" fill="{c}"/><path d="M-264 -42H257C250 -26 242 -12 232 0H-244C-253 -12 -259 -26 -264 -42Z" fill="{c2}"/><path d="M-254 -18H242L232 0H-244Q-250 -8 -254 -18Z" fill="{c2-}"/>
<path d="M-276 -96H216L228 -112H278L275 -101H234L222 -85H-275Z" fill="{c+}"/><path d="M250 -82V-66M242 -70Q250 -58 258 -70" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M252 -112V-142" stroke="#8C8CA6" stroke-width="5" stroke-linecap="round"/>
""", c="#4C6A8F", c2="coral", desc="konteyner tashuvchi yuk kemasi")

prop("submarine", 350, 176, """
<path d="M16 -110V-168H42" stroke="#6D6A88" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" fill="none"/><circle cx="46" cy="-167" r="7" fill="#CFEAF8"/>
<path d="M-54 -100L-42 -140Q-40 -148 -32 -148H38Q46 -148 48 -140L58 -100Z" fill="{c-}"/><path d="M-32 -148H38Q46 -148 48 -140L50 -132H-44L-42 -140Q-40 -148 -32 -148Z" fill="{c}"/>
<ellipse cx="-158" cy="-56" rx="9" ry="34" fill="#8C8CA6"/><path d="M-158 -56L-128 -56" stroke="#6D6A88" stroke-width="10"/><path d="M-138 -62L-152 -104H-122L-92 -86ZM-138 -50L-152 -8H-122L-92 -26Z" fill="{c--}"/>
<path d="M-146 -56C-120 -96 -70 -112 0 -112H70C132 -112 170 -90 172 -56C170 -22 132 0 70 0H0C-70 0 -120 -16 -146 -56Z" fill="{c}"/>
<path d="M-146 -56C-90 -30 110 -26 170 -44C164 -16 128 0 70 0H0C-70 0 -120 -16 -146 -56Z" fill="{c-}"/><path d="M-84 -92Q-40 -102 40 -101" stroke="{c++}" stroke-width="7" stroke-linecap="round" fill="none"/>
""" + "".join(f'<circle cx="{x}" cy="-60" r="19" fill="{{c2}}"/><circle cx="{x}" cy="-60" r="13" fill="#CFEAF8"/><path d="M{x - 6} -56L{x + 4} -68" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>' for x in (-52, 6, 64))
     + '<path d="M120 -98Q100 -60 122 -14" stroke="{c--}" stroke-width="4" fill="none" opacity=".6"/>', c="yellow", c2="grey", desc="suv osti kemasi, periskopli")

prop("canoe", 320, 74, """
<path d="M-158 -72C-100 -58 100 -58 158 -72L120 -30H-120Z" fill="{c--}"/><path d="M-74 -61H-50V-36H-70ZM50 -61H74V-36H54Z" fill="{c2-}"/>
<path d="M-158 -72C-162 -30 -136 0 -100 0H100C136 0 162 -30 158 -72C140 -48 70 -40 0 -40S-140 -48 -158 -72Z" fill="{c}"/>
<path d="M-150 -30C-90 -14 90 -14 150 -30C140 -10 122 0 100 0H-100C-122 0 -140 -10 -150 -30Z" fill="{c-}"/><path d="M-156 -71C-140 -48 -70 -40 0 -40S140 -48 156 -71" stroke="{c2}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-126 -40L-112 -30L-126 -20L-140 -30ZM126 -40L140 -30L126 -20L112 -30Z" fill="{c2}"/><path d="M-90 -26Q0 -18 90 -26" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="red", c2="cream", desc="kanoe, ikki uchi qayrilgan (eshkak alohida: paddle)")

prop("paddle", 40, 210, """
<path d="M0 -204V-60" stroke="{c}" stroke-width="8" stroke-linecap="round"/><path d="M-12 -206H12" stroke="{c-}" stroke-width="9" stroke-linecap="round"/>
<path d="M-4 -76H4C14 -64 19 -46 18 -26C17 -8 10 0 0 0S-17 -8 -18 -26C-19 -46 -14 -64 -4 -76Z" fill="{c}"/><path d="M0 -76H4C14 -64 19 -46 18 -26C17 -8 10 0 0 0Z" fill="{c-}"/><path d="M-18 -26H18C17 -8 10 0 0 0S-17 -8 -18 -26Z" fill="{c2}"/>
""", c="tan", c2="red", desc="eshkak", hold=(0, -150))

# --- qurilish va dala texnikasi --------------------------------------------------------------------------------

prop("tractor", 310, 224, """
<path d="M100 -128V-186" stroke="#6D6A88" stroke-width="10" stroke-linecap="round"/><path d="M94 -190H110" stroke="#4A4763" stroke-width="9" stroke-linecap="round"/>
<path d="M-104 -96V-204M22 -122L4 -204" stroke="#4A4763" stroke-width="10"/><path d="M-99 -198H0L16 -122H-99Z" fill="#CFEAF8"/><path d="M-60 -122L-30 -198H-14L-44 -122Z" fill="#FFFFFF" opacity=".6"/><rect x="-124" y="-224" width="148" height="22" rx="10" fill="{c}"/><path d="M-114 -206H18" stroke="{c-}" stroke-width="7" stroke-linecap="round"/>
<path d="M-62 -100V-140Q-62 -146 -56 -146H-50V-112H-20V-96Z" fill="#4A4763"/><path d="M2 -122L-10 -148M-20 -142L-2 -154" stroke="#4A4763" stroke-width="6" stroke-linecap="round"/>
<path d="M-108 -124H122Q146 -124 146 -100V-50H-108Z" fill="{c}"/><path d="M-108 -74H146V-50H-108Z" fill="{c-}"/><path d="M130 -122Q146 -118 146 -100V-50H130Z" fill="#4A4763"/><path d="M40 -112H116" stroke="{c+}" stroke-width="6" stroke-linecap="round"/><path d="M56 -96H112M56 -84H112" stroke="{c--}" stroke-width="5" stroke-linecap="round"/><circle cx="146" cy="-106" r="8" fill="#FFF1C2"/>
<path d="M-152 -92C-140 -144 -28 -148 -14 -76H-30C-44 -122 -122 -122 -136 -84Z" fill="{c-}"/>
<circle cx="-82" cy="-62" r="54" fill="#35314F" stroke="#35314F" stroke-width="16" stroke-dasharray="17 11"/><circle cx="-82" cy="-62" r="54" fill="#4A4763"/><circle cx="-82" cy="-62" r="34" fill="{c2}"/><circle cx="-82" cy="-62" r="12" fill="{c2-}"/>
<circle cx="102" cy="-38" r="33" fill="#35314F" stroke="#35314F" stroke-width="10" stroke-dasharray="12 9"/><circle cx="102" cy="-38" r="32" fill="#4A4763"/><circle cx="102" cy="-38" r="19" fill="{c2}"/><circle cx="102" cy="-38" r="7" fill="{c2-}"/>
""", shadow=1, c="green", c2="yellow", desc="traktor, o'ngga qaragan")

prop("digger", 460, 252, """
<path d="M10 -120L92 -236L186 -170" stroke="{c-}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M10 -124L92 -240L186 -174" stroke="{c}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M186 -172L196 -72" stroke="{c-}" stroke-width="22" stroke-linecap="round"/><path d="M36 -128L104 -198M118 -238L176 -190" stroke="#CFD2E0" stroke-width="8" stroke-linecap="round"/><circle cx="92" cy="-238" r="9" fill="#4A4763"/><circle cx="186" cy="-172" r="9" fill="#4A4763"/>
<path d="M176 -82H214C230 -66 232 -34 218 -10C196 -2 168 -6 150 -20L162 -28C176 -36 182 -56 176 -82Z" fill="#6D6A88"/><path d="M150 -20L136 -8L158 -12L152 0L174 -7L174 0L192 -6Z" fill="#4A4763"/><path d="M200 -82H214C230 -66 232 -34 218 -10C210 -6 204 -5 196 -5C214 -30 214 -60 200 -82Z" fill="#4A4763"/><circle cx="196" cy="-74" r="8" fill="#CFD2E0"/>
<rect x="-206" y="-60" width="232" height="60" rx="30" fill="#4A4763"/><rect x="-194" y="-48" width="208" height="36" rx="18" fill="#6D6A88"/>
""" + "".join(f'<circle cx="{x}" cy="-30" r="15" fill="#CFD2E0"/><circle cx="{x}" cy="-30" r="6" fill="#6D6A88"/>' for x in (-176, -133, -90, -47, -4)) + """
<rect x="-130" y="-74" width="86" height="18" fill="#4A4763"/><path d="M-218 -142Q-218 -156 -204 -156H-64V-72H-196Q-218 -72 -218 -94Z" fill="{c}"/><path d="M-218 -100H-64V-72H-196Q-218 -72 -218 -94Z" fill="{c-}"/><path d="M-198 -140H-150M-198 -128H-150M-198 -116H-150" stroke="{c--}" stroke-width="5" stroke-linecap="round"/>
<path d="M-90 -210Q-90 -222 -78 -222H-6Q4 -222 8 -212L36 -130V-84Q36 -72 24 -72H-90Z" fill="{c}"/><path d="M-90 -100H36V-84Q36 -72 24 -72H-90Z" fill="{c-}"/><path d="M-76 -208H-8L16 -134H-76Z" fill="#CFEAF8"/><path d="M-46 -134L-22 -208H-8L-6 -200L-28 -134Z" fill="#FFFFFF" opacity=".6"/><path d="M-36 -208V-76" stroke="{c-}" stroke-width="5"/>
""", shadow=1, c="#FFB92E", desc="ekskavator, cho'michi o'ngda yerda")

prop("crane", 420, 472, """
<path d="M-110 -456L-196 -404M-110 -456L170 -404" stroke="#6D6A88" stroke-width="4"/>
<path d="M-206 -404H206V-382H-206Z" fill="none" stroke="{c}" stroke-width="7" stroke-linejoin="round"/><path d="M-206 -382L-184 -404L-162 -382L-140 -404M-80 -382L-58 -404L-36 -382L-14 -404L8 -382L30 -404L52 -382L74 -404L96 -382L118 -404L140 -382L162 -404L184 -382L206 -404" stroke="{c-}" stroke-width="5" stroke-linejoin="round" fill="none"/>
<path d="M-204 -384H-150V-340Q-150 -334 -156 -334H-198Q-204 -334 -204 -340Z" fill="#8C8CA6"/><path d="M-168 -384H-150V-340Q-150 -334 -156 -334H-168Z" fill="#6D6A88"/>
<path d="M-130 -404L-114 -460H-106L-90 -404Z" fill="{c}"/><circle cx="-110" cy="-464" r="8" fill="#E8596A"/>
<path d="M-134 -26V-382M-86 -26V-382" stroke="{c}" stroke-width="8"/><path d="M-134 -26L-86 -66L-134 -106L-86 -146L-134 -186L-86 -226L-134 -266L-86 -306L-134 -346" stroke="{c-}" stroke-width="6" stroke-linejoin="round" fill="none"/>
<path d="M-84 -386H-32V-352L-44 -334H-84Z" fill="{c}"/><path d="M-74 -378H-42V-356L-50 -344H-74Z" fill="#CFEAF8"/><path d="M-66 -344L-54 -378H-46L-58 -344Z" fill="#FFFFFF" opacity=".6"/>
<rect x="100" y="-388" width="44" height="14" rx="5" fill="#4A4763"/><path d="M122 -376V-214" stroke="#6D6A88" stroke-width="4"/><path d="M122 -214V-200Q134 -194 130 -184Q122 -176 114 -186" stroke="#4A4763" stroke-width="7" stroke-linecap="round" fill="none"/>
<path d="M-160 -30H-60L-48 0H-172Z" fill="#A9A9BD"/><path d="M-80 -30H-60L-48 0H-74Z" fill="#8C8CA6"/>
""", shadow=1, c="yellow", desc="minorali qurilish krani; ilgagi (122,-180), yuk osish mumkin")

# --- ehtiyot qismlar, yo'l belgilari ---------------------------------------------------------------------------

prop("wheel", 92, 92, """
<circle cx="0" cy="-46" r="46" fill="#35314F"/><path d="M-38 -46A38 38 0 0 1 0 -84" stroke="#6D6A88" stroke-width="5" stroke-linecap="round" fill="none"/><circle cx="0" cy="-46" r="31" fill="{c-}"/><circle cx="0" cy="-46" r="25" fill="#4A4763"/>
<path d="M0 -46V-73M0 -46L26 -54M0 -46L16 -24M0 -46L-16 -24M0 -46L-26 -54" stroke="{c}" stroke-width="10"/><circle cx="0" cy="-46" r="28" fill="none" stroke="{c}" stroke-width="5"/><circle cx="0" cy="-46" r="10" fill="{c+}"/><circle cx="0" cy="-46" r="4" fill="{c--}"/>
""", c="silver", desc="mashina g'ildiragi")

prop("tyre", 92, 92, """
<circle cx="0" cy="-46" r="33" fill="none" stroke="{c}" stroke-width="25"/><circle cx="0" cy="-46" r="44" fill="none" stroke="{c--}" stroke-width="4" stroke-dasharray="7 5"/>
<path d="M38 -28A42 42 0 0 1 -28 -14L-18 -28A24 24 0 0 0 21 -35Z" fill="{c-}"/><circle cx="0" cy="-46" r="31" fill="none" stroke="{c+}" stroke-width="2"/><circle cx="0" cy="-46" r="20" fill="none" stroke="{c--}" stroke-width="4"/><path d="M-37 -50A37 37 0 0 1 -10 -82" stroke="{c+}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", c="charcoal", desc="faqat rezina shina, o'rtasi ochiq")

prop("flat-tyre", 112, 82, """
<path d="M0 -82C26 -82 44 -62 44 -40C44 -28 42 -20 46 -14C58 -10 58 0 48 0H-48C-58 0 -58 -10 -46 -14C-42 -20 -44 -28 -44 -40C-44 -62 -26 -82 0 -82Z" fill="#35314F"/><path d="M-46 -14C-30 -4 30 -4 46 -14C58 -10 58 0 48 0H-48C-58 0 -58 -10 -46 -14Z" fill="#4A4763"/>
<circle cx="0" cy="-41" r="29" fill="{c}"/><circle cx="0" cy="-41" r="21" fill="{c-}"/><circle cx="0" cy="-41" r="9" fill="{c+}"/><path d="M0 -58V-54M17 -46L13 -45M10 -27L8 -30M-10 -27L-8 -30M-17 -46L-13 -45" stroke="{c--}" stroke-width="5" stroke-linecap="round"/>
<path d="M-34 -52Q-30 -66 -16 -73" stroke="#6D6A88" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M34 -28L49 -37" stroke="#A9A9BD" stroke-width="5"/><path d="M46 -44L53 -32" stroke="#8C8CA6" stroke-width="5" stroke-linecap="round"/>
""", c="silver", desc="havosi chiqqan, mix kirgan g'ildirak")

prop("steering-wheel", 90, 90, """
<circle cx="0" cy="-45" r="39" fill="none" stroke="{c}" stroke-width="12"/><path d="M-30 -21A39 39 0 0 0 38 -38" stroke="{c--}" stroke-width="12" fill="none"/><path d="M-34 -62A39 39 0 0 1 -12 -82" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-36 -50H36L16 -34L8 -8H-8L-16 -34Z" fill="{c-}"/><path d="M-20 -54Q0 -62 20 -54L16 -34Q0 -26 -16 -34Z" fill="{c+}"/><circle cx="0" cy="-44" r="7" fill="{c2}"/><path d="M-32 -45H-22M22 -45H32" stroke="{c2}" stroke-width="4" stroke-linecap="round"/>
""", c="charcoal", c2="silver", desc="mashina ruli", hold=(-36, -58))

prop("fuel-pump", 132, 200, """
<path d="M40 -130C64 -128 58 -84 58 -56Q56 -38 46 -38Q38 -40 38 -52" stroke="#4A4763" stroke-width="7" stroke-linecap="round" fill="none"/>
<path d="M-58 -16V-184Q-58 -200 -42 -200H24Q40 -200 40 -184V-16Z" fill="{c}"/><path d="M22 -200H24Q40 -200 40 -184V-16H22Z" fill="{c-}"/><rect x="-64" y="-16" width="110" height="16" rx="5" fill="#8C8CA6"/>
<rect x="-46" y="-184" width="60" height="44" rx="7" fill="#F4F4FA"/><rect x="-39" y="-177" width="46" height="13" rx="3" fill="#3E4C7C"/><rect x="-39" y="-159" width="30" height="12" rx="3" fill="#3E4C7C"/><path d="M-34 -170H-6M-34 -153H-18" stroke="#A3D5B3" stroke-width="4" stroke-linecap="round"/>
<rect x="-46" y="-128" width="60" height="98" rx="7" fill="{c+}"/><path d="M-16 -108C-6 -92 0 -84 0 -74A16 16 0 0 1 -32 -74C-32 -84 -26 -92 -16 -108Z" fill="#FFFFFF"/><path d="M-26 -72A10 10 0 0 0 -18 -64" stroke="{c}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M32 -152H50L60 -164L66 -158L56 -140L52 -118H36Z" fill="#4A4763"/><rect x="30" y="-140" width="12" height="28" rx="4" fill="#CFD2E0"/>
""", shadow=1, c="red", desc="benzin quyish kolonkasi", hold=(50, -140))


def _light(red, amber, green):
    lamps = "".join(f'<path d="M-18 {y - 6}A18 18 0 0 1 18 {y - 6}L22 {y - 2}H-22Z" fill="#35314F"/><circle cx="0" cy="{y}" r="15" fill="{on if lit else off}"/>'
                    + (f'<circle cx="0" cy="{y}" r="21" fill="{on}" opacity=".28"/><ellipse cx="-5" cy="{y - 6}" rx="5" ry="3" fill="#FFFFFF" opacity=".75"/>' if lit else "")
                    for y, lit, on, off in ((-262, red, "#FF5B66", "#7B3B52"), (-222, amber, "#FFC23D", "#7C6245"), (-182, green, "#4FD08A", "#2F5F5B")))
    return ('<rect x="-6" y="-160" width="12" height="154" fill="#8C8CA6"/><rect x="1" y="-160" width="5" height="154" fill="#6D6A88"/><path d="M-20 0Q-20 -12 -8 -12H8Q20 -12 20 0Z" fill="#6D6A88"/>'
            '<rect x="-12" y="-296" width="24" height="10" rx="4" fill="#6D6A88"/><rect x="-29" y="-290" width="58" height="134" rx="15" fill="{c}"/><path d="M15 -290Q29 -290 29 -275V-171Q29 -156 14 -156H8Q20 -180 20 -222T8 -290Z" fill="{c-}"/>' + lamps)


prop("traffic-light", 60, 296, _light(1, 1, 1), shadow=1, c="charcoal", desc="svetofor, uchala rangi ham ko'rinadi")
prop("traffic-light-red", 60, 296, _light(1, 0, 0), shadow=1, c="charcoal", desc="svetofor: qizil yonib turibdi")
prop("traffic-light-green", 60, 296, _light(0, 0, 1), shadow=1, c="charcoal", desc="svetofor: yashil yonib turibdi")

_POST = '<rect x="-5" y="-190" width="10" height="186" fill="#A9A9BD"/><rect x="1" y="-190" width="4" height="186" fill="#8C8CA6"/><path d="M-16 0Q-16 -8 -6 -8H6Q16 -8 16 0Z" fill="#8C8CA6"/>'

prop("stop-sign", 96, 252, _POST + """
<path d="M-20 -252H20L48 -224V-184L20 -156H-20L-48 -184V-224Z" fill="#FFFFFF"/><path d="M-18 -246H18L42 -222V-186L18 -162H-18L-42 -186V-222Z" fill="{c}"/><path d="M18 -246L42 -222V-186L18 -162H2Q30 -184 26 -214Q24 -234 8 -246Z" fill="{c-}"/>
<path d="M-16 -204V-226Q-16 -230 -12 -230T-8 -226V-206M-7 -206V-232Q-7 -236 -3 -236T1 -232V-206M2 -206V-231Q2 -235 6 -235T10 -231V-206M11 -204V-224Q11 -228 15 -228T19 -224V-204" fill="#FFFFFF"/>
<path d="M-16 -208H19V-192C19 -178 11 -170 2 -170C-7 -170 -12 -174 -16 -181L-28 -197Q-31 -203 -26 -205Q-22 -206 -16 -199Z" fill="#FFFFFF"/>
""", shadow=1, c="red", desc="to'xta belgisi: sakkizburchak, oq kaft")

prop("arrow-sign", 124, 230, _POST + """
<rect x="-62" y="-230" width="124" height="74" rx="12" fill="#FFFFFF"/><rect x="-56" y="-224" width="112" height="62" rx="8" fill="{c}"/><path d="M48 -224Q56 -224 56 -216V-170Q56 -162 48 -162H20Q44 -190 40 -224Z" fill="{c-}"/>
<path d="M-40 -193H20M4 -211L24 -193L4 -175" stroke="#FFFFFF" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", shadow=1, c="blue", desc="o'ngga ko'rsatuvchi belgi (teskari tomoni uchun aylantiring)")

prop("signpost", 210, 262, """
<path d="M-8 0V-254L0 -262L8 -254V0Z" fill="{c-}"/><path d="M1 0V-262L8 -254V0Z" fill="{c--}"/>
<path d="M-62 -238H76L105 -212L76 -186H-62Q-68 -186 -68 -192V-232Q-68 -238 -62 -238Z" fill="{c}"/><path d="M-68 -200H91L76 -186H-62Q-68 -186 -68 -192Z" fill="{c-}"/><path d="M-54 -224H20M36 -224H60" stroke="{c+}" stroke-width="4" stroke-linecap="round"/>
<path d="M56 -172H-76L-105 -147L-76 -122H56Q62 -122 62 -128V-166Q62 -172 56 -172Z" fill="{c2}"/><path d="M62 -136H-92L-76 -122H56Q62 -122 62 -128Z" fill="{c2-}"/><path d="M46 -159H-40M-54 -159H-70" stroke="{c2+}" stroke-width="4" stroke-linecap="round"/>
<circle cx="0" cy="-224" r="3" fill="#623C27"/><circle cx="0" cy="-200" r="3" fill="#623C27"/><circle cx="0" cy="-159" r="3" fill="#623C27"/><circle cx="0" cy="-135" r="3" fill="#623C27"/>
<path d="M-30 0C-30 -10 -26 -16 -20 -20C-20 -14 -17 -10 -14 -9C-13 -18 -9 -24 -3 -28C-3 -20 0 -14 4 -10C6 -16 11 -20 18 -21C16 -16 17 -12 20 -8C24 -10 27 -10 30 -9C28 -6 28 -3 28 0Z" fill="#46AB79"/>
""", shadow=1, c="#C98F62", c2="tan", desc="ikki tomonni ko'rsatuvchi yo'l ustuni, yozuvsiz")

prop("no-entry-sign", 92, 250, _POST + """
<circle cx="0" cy="-204" r="46" fill="#FFFFFF"/><circle cx="0" cy="-204" r="41" fill="{c}"/><path d="M12 -243A41 41 0 0 1 12 -165Q30 -182 30 -204T12 -243Z" fill="{c-}"/><rect x="-28" y="-213" width="56" height="18" rx="4" fill="#FFFFFF"/><path d="M-32 -218Q-28 -232 -14 -237" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", shadow=1, c="red", desc="kirish taqiqlangan belgisi")

prop("warning-sign", 112, 248, _POST + """
<path d="M-9 -243Q0 -254 9 -243L54 -166Q59 -152 46 -150H-46Q-59 -152 -54 -166Z" fill="{c2}"/><path d="M-4 -231Q0 -237 4 -231L41 -167Q42 -161 37 -161H-37Q-42 -161 -41 -167Z" fill="{c}"/><path d="M4 -231L41 -167Q42 -161 37 -161H12Q24 -186 4 -231Z" fill="{c-}"/>
<path d="M-6 -212Q0 -218 6 -212L4 -186Q0 -182 -4 -186Z" fill="#35314F"/><circle cx="0" cy="-173" r="6" fill="#35314F"/>
""", shadow=1, c="yellow", c2="red", desc="ogohlantirish belgisi, undov")

prop("parking-barrier", 336, 130, """
<path d="M144 -82L138 0H156L150 -82Z" fill="#8C8CA6"/>
<rect x="-156" y="-112" width="312" height="20" rx="8" fill="{c2}"/><path d="M-100 -112H-68L-78 -92H-110ZM-36 -112H-4L-14 -92H-46ZM28 -112H60L50 -92H18ZM92 -112H124L114 -92H82Z" fill="{c}"/><path d="M-156 -98H156Q155 -92 148 -92H-150Z" fill="#2B1F5C" opacity=".14"/>
<path d="M-164 0V-118Q-164 -130 -152 -130H-122Q-110 -130 -110 -118V0Z" fill="{c3}"/><path d="M-124 -130H-122Q-110 -130 -110 -118V0H-124Z" fill="{c3-}"/><rect x="-154" y="-78" width="22" height="30" rx="4" fill="#4A4763"/><circle cx="-143" cy="-69" r="4" fill="#FF5B66"/><circle cx="-143" cy="-57" r="4" fill="#4FD08A"/><circle cx="-137" cy="-102" r="11" fill="#4A4763"/><circle cx="-137" cy="-102" r="5" fill="#CFD2E0"/><rect x="-168" y="-8" width="62" height="8" rx="3" fill="#8C8CA6"/>
""", shadow=1, c="red", c2="white", c3="amber", desc="yopiq to'xtash joyi to'sig'i (shlagbaum)")

prop("traffic-cone", 70, 82, """
<path d="M-35 -4Q-35 -12 -27 -12H27Q35 -12 35 -4V0H-35Z" fill="{c-}"/><path d="M-6 -78Q-5 -82 0 -82T6 -78L24 -10H-24Z" fill="{c}"/><path d="M1 -82Q5 -82 6 -78L24 -10H8Z" fill="{c-}"/>
<path d="M-10 -62H10L15 -45H-15ZM-19 -30H19L22 -17H-22Z" fill="#FFFFFF"/><path d="M3 -62H10L15 -45H5ZM7 -30H19L22 -17H8Z" fill="#DCDAEA"/>
""", shadow=1, c="orange", desc="yo'l konusi", hold=(0, -76))

prop("road-piece", 460, 110, """
<path d="M-230 0L-92 -110H92L230 0Z" fill="{c}"/><path d="M-230 0L-92 -110H-84L-212 0ZM230 0L92 -110H84L212 0Z" fill="#F4F4FA"/>
<path d="M-5 -110H5L6 -92H-6ZM-7 -80H7L9 -56H-9ZM-10 -42H10L13 0H-13Z" fill="{c2}"/><path d="M-130 -34L-112 -50M92 -86L104 -76M128 -24L146 -12" stroke="{c-}" stroke-width="5" stroke-linecap="round"/>
""", c="#6D6A88", c2="yellow", desc="uzoqqa ketgan yo'l bo'lagi (perspektiva), yerga yotqizing")

prop("crosswalk", 420, 100, """
<path d="M-210 0L-150 -100H150L210 0Z" fill="{c}"/>
<path d="M-185 -8L-136 -92H-112L-151 -8ZM-129 -8L-95 -92H-71L-95 -8ZM-73 -8L-53 -92H-29L-39 -8ZM-17 -8L-12 -92H12L17 -8ZM39 -8L29 -92H53L73 -8ZM95 -8L71 -92H95L129 -8ZM151 -8L112 -92H136L185 -8Z" fill="{c2}"/>
""", c="#6D6A88", c2="white", desc="piyodalar o'tish joyi (zebra), yerga yotqizing")

prop("rail-track", 480, 44, """
<path d="M-240 0L-222 -30H222L240 0Z" fill="#B9B3C9"/>
""" + "".join(f'<path d="M{round(x * 1.0) - 11} -2L{round(x * .94) - 9} -40H{round(x * .94) + 9}L{round(x * 1.0) + 11} -2Z" fill="{{c}}"/><path d="M{x - 11} -2L{x - 11} 0H{x + 11}V-2Z" fill="{{c--}}"/>' for x in range(-210, 211, 42)) + """
<rect x="-226" y="-40" width="452" height="6" rx="3" fill="{c2}"/><rect x="-226" y="-35" width="452" height="3" fill="{c2--}"/><rect x="-240" y="-18" width="480" height="8" rx="3" fill="{c2}"/><rect x="-240" y="-11" width="480" height="4" fill="{c2--}"/><path d="M-230 -16H230" stroke="{c2++}" stroke-width="2"/>
""", c="brown", c2="grey", desc="temir yo'l izi, yon tomondan; poyezd ostiga qo'ying (y=-14)")

prop("tunnel", 460, 300, """
<path d="M-230 0C-226 -90 -190 -170 -130 -220C-90 -254 -50 -300 10 -298C70 -296 96 -250 140 -210C196 -160 226 -90 230 0Z" fill="{c}"/><path d="M10 -298C70 -296 96 -250 140 -210C196 -160 226 -90 230 0H150C160 -120 110 -230 10 -298Z" fill="{c-}"/>
<path d="M-178 -140Q-168 -164 -150 -178M-90 -234Q-70 -252 -50 -266" stroke="{c+}" stroke-width="8" stroke-linecap="round" fill="none"/>
<path d="M-124 0V-86C-124 -156 -68 -206 0 -206S124 -156 124 -86V0Z" fill="{c2}"/><path d="M40 -196C90 -180 124 -140 124 -86V0H98V-86C98 -130 76 -166 40 -196Z" fill="{c2-}"/>
<path d="M-124 -86H-98M-120 -120L-95 -108M-104 -154L-84 -136M-76 -182L-62 -160M-40 -200L-32 -174M40 -200L32 -174M76 -182L62 -160M104 -154L84 -136M120 -120L95 -108M124 -86H98M-124 -44H-98M98 -44H124" stroke="{c2--}" stroke-width="3"/><path d="M-16 -212H16L11 -174H-11Z" fill="{c2+}"/>
<path d="M-98 0V-84C-98 -138 -54 -178 0 -178S98 -138 98 -84V0Z" fill="#35314F"/><path d="M-98 0L-34 -70H34L98 0Z" fill="#6D6A88"/><path d="M-4 -66H4L5 -50H-5ZM-6 -38H6L9 0H-9Z" fill="#FFD25E"/><path d="M-60 -92A62 62 0 0 1 60 -92L34 -70H-34Z" fill="#4A4763"/>
<path d="M-206 0C-210 -26 -186 -36 -176 -24C-170 -40 -144 -36 -144 0ZM150 0C148 -30 176 -34 182 -20C196 -30 210 -20 208 0Z" fill="{c--}"/>
""", shadow=1, c="green", c2="#C4BFD4", desc="tog' ichidagi yo'l tunneli")

prop("bridge", 540, 200, """
<path d="M-270 -86C-150 -100 -100 -164 0 -164S150 -100 270 -86V0H214C206 -56 176 -74 152 -74S100 -52 92 0H78C70 -72 40 -110 0 -110S-70 -72 -78 0H-92C-100 -52 -128 -74 -152 -74S-206 -56 -214 0H-270Z" fill="{c}"/>
<path d="M-214 0C-206 -56 -176 -74 -152 -74C-170 -60 -184 -36 -188 0ZM-78 0C-70 -72 -40 -110 0 -110C-30 -90 -50 -50 -54 0ZM92 0C100 -52 128 -74 152 -74C134 -60 120 -36 116 0Z" fill="{c--}"/>
<path d="M-270 -86C-150 -100 -100 -164 0 -164S150 -100 270 -86V-72C150 -86 100 -148 0 -148S-150 -86 -270 -72Z" fill="{c-}"/>
<path d="M-240 -92V-122M-190 -104V-136M-140 -124V-158M-90 -148V-180M-36 -162V-196M36 -162V-196M90 -148V-180M140 -124V-158M190 -104V-136M240 -92V-122" stroke="{c2-}" stroke-width="8" stroke-linecap="round"/>
<path d="M-266 -116C-150 -132 -100 -194 0 -194S150 -132 266 -116" stroke="{c2}" stroke-width="9" stroke-linecap="round" fill="none"/>
<path d="M-256 -52H-232M-246 -30H-226M-92 -60H-74M-88 -92H-62M66 -92H90M74 -58H94M236 -48H258M226 -26H246M-14 -128H14M-120 -96H-98M104 -98H126" stroke="{c-}" stroke-width="6" stroke-linecap="round"/><path d="M-88 0H-82M82 0H88" stroke="{c-}" stroke-width="2"/>
""", c="#CDC3D6", c2="wood", desc="tosh ko'prik; yo'li yoysimon: chetda y=-90, o'rtada y=-164")

# --- sayohat ---------------------------------------------------------------------------------------------------

prop("suitcase", 88, 156, """
<path d="M-20 -100V-152H20V-100" stroke="#A9A9BD" stroke-width="6" stroke-linejoin="round" fill="none"/><path d="M-22 -152H22" stroke="#4A4763" stroke-width="8" stroke-linecap="round"/>
<circle cx="-30" cy="-7" r="7" fill="#4A4763"/><circle cx="30" cy="-7" r="7" fill="#4A4763"/><path d="M-14 -108V-114H14V-108" stroke="{c--}" stroke-width="5" stroke-linejoin="round" fill="none"/>
<rect x="-44" y="-108" width="88" height="98" rx="14" fill="{c}"/><path d="M26 -108H30Q44 -108 44 -94V-24Q44 -10 30 -10H18Q32 -30 32 -60T26 -108Z" fill="{c-}"/>
<path d="M-24 -98V-20M-8 -98V-20M8 -98V-20M22 -98V-20" stroke="{c-}" stroke-width="4" stroke-linecap="round"/><path d="M-34 -78V-92Q-34 -99 -27 -99" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<circle cx="-14" cy="-44" r="11" fill="{c2}"/><path d="M8 -80L26 -74L20 -58L2 -64Z" fill="#FFFFFF"/><path d="M9 -72L19 -69" stroke="#5B8DEF" stroke-width="4" stroke-linecap="round"/>
""", c="teal", c2="yellow", desc="g'ildirakli chamadon, dastasi tortilgan", hold=(0, -152))

prop("suitcase-open", 218, 138, """
<path d="M-90 -58L-84 -128Q-83 -138 -73 -138H73Q83 -138 84 -128L90 -58Z" fill="{c}"/><path d="M-80 -60L-75 -122Q-74 -128 -68 -128H68Q74 -128 75 -122L80 -60Z" fill="{c2}"/><path d="M-72 -116L68 -72M72 -116L-68 -72" stroke="{c2-}" stroke-width="5"/><circle cx="0" cy="-94" r="6" fill="{c--}"/>
<path d="M-88 -52C-90 -74 -70 -78 -30 -74L-28 -44H-86Z" fill="#5B8DEF"/><path d="M-84 -66Q-60 -74 -32 -68" stroke="#9FD3F5" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M-34 -48V-82Q-34 -88 -26 -88H20Q28 -88 28 -82V-48Z" fill="#FFD25E"/><path d="M-34 -72H28M-34 -60H28" stroke="#F2B632" stroke-width="4"/><path d="M26 -48C22 -72 40 -78 62 -76C82 -76 90 -68 88 -48Z" fill="#F59CBB"/><path d="M42 -76L54 -62L68 -76" stroke="#FFFFFF" stroke-width="5" stroke-linejoin="round" fill="none"/>
<path d="M-102 -56H102L96 -8Q95 0 86 0H-86Q-95 0 -96 -8Z" fill="{c}"/><path d="M-99 -28H99L96 -8Q95 0 86 0H-86Q-95 0 -96 -8Z" fill="{c-}"/><path d="M-105 -56H105" stroke="{c+}" stroke-width="7" stroke-linecap="round"/>
<path d="M-20 -30V-20Q-20 -14 -14 -14H14Q20 -14 20 -20V-30" stroke="{c--}" stroke-width="7" stroke-linecap="round" fill="none"/><rect x="-68" y="-60" width="18" height="16" rx="4" fill="#F2B632"/><rect x="50" y="-60" width="18" height="16" rx="4" fill="#F2B632"/>
""", c="coral", c2="cream", desc="ochiq chamadon, ichida kiyimlar")

prop("travel-bag", 130, 92, """
<path d="M-30 -56C-34 -98 34 -98 30 -56" stroke="{c--}" stroke-width="8" stroke-linecap="round" fill="none"/>
<path d="M-50 -66H50C62 -66 65 -52 65 -34S62 0 50 0H-50C-62 0 -65 -16 -65 -34S-62 -66 -50 -66Z" fill="{c}"/><path d="M65 -30C65 -12 62 0 50 0H-50C-62 0 -65 -14 -65 -30C-30 -20 30 -20 65 -30Z" fill="{c-}"/>
<path d="M-50 -56H50" stroke="{c--}" stroke-width="4" stroke-linecap="round"/><path d="M-36 -66H-22V0H-36ZM22 -66H36V0H22Z" fill="{c2}"/><path d="M-36 -20H-22V0H-36ZM22 -20H36V0H22Z" fill="{c2-}"/>
<rect x="-14" y="-40" width="28" height="24" rx="5" fill="{c+}"/><path d="M-14 -33H14" stroke="{c-}" stroke-width="3"/><path d="M-56 -48Q-57 -38 -56 -30" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/><rect x="40" y="-60" width="10" height="7" rx="2" fill="#F2B632"/>
""", c="navy", c2="orange", desc="sport/safar sumkasi", hold=(0, -86))

prop("passport", 54, 72, """
<path d="M-20 -72H22Q27 -72 27 -67V-7Q27 -2 22 -2H-20Z" fill="#F4F4FA"/><path d="M-22 -72H18Q23 -72 23 -67V-5Q23 0 18 0H-22Q-27 0 -27 -5V-67Q-27 -72 -22 -72Z" fill="{c}"/><path d="M-22 -72H-19V0H-22Q-27 0 -27 -5V-67Q-27 -72 -22 -72Z" fill="{c-}"/>
<circle cx="2" cy="-40" r="13" fill="none" stroke="{c2}" stroke-width="3"/><ellipse cx="2" cy="-40" rx="5" ry="13" fill="none" stroke="{c2}" stroke-width="2"/><path d="M-11 -40H15" stroke="{c2}" stroke-width="2"/><path d="M-10 -62H14M-6 -16H10M-2 -9H6" stroke="{c2}" stroke-width="3" stroke-linecap="round"/>
""", c="maroon", c2="gold", desc="pasport, oltin globusli")

prop("ticket", 96, 50, """
<path d="M-44 -50H44Q48 -50 48 -46V-33A8 8 0 0 0 48 -17V-4Q48 0 44 0H-44Q-48 0 -48 -4V-17A8 8 0 0 0 -48 -33V-46Q-48 -50 -44 -50Z" fill="{c}"/><path d="M20 -50H44Q48 -50 48 -46V-33A8 8 0 0 0 48 -17V-4Q48 0 44 0H20Z" fill="{c-}"/>
<path d="M20 -46V-2" stroke="#FFFFFF" stroke-width="3" stroke-dasharray="4 5"/><path d="M-20 -39L-16 -29L-5 -28L-14 -21L-11 -11L-20 -17L-29 -11L-26 -21L-35 -28L-24 -29Z" fill="{c2}"/><path d="M4 -36H12M4 -26H12M4 -16H12" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/><path d="M29 -40V-10M34 -40V-10M38 -40V-10" stroke="#35314F" stroke-width="2"/>
""", c="coral", c2="#FFF1C2", desc="chipta, yirtma chizig'i bilan")

prop("tent", 294, 178, """
<path d="M-46 -160L92 -146L140 -6H48Z" fill="{c-}"/><path d="M-46 -160L92 -146L100 -122Q30 -128 -34 -140Z" fill="{c}" opacity=".7"/>
<path d="M-46 -160L-134 -4H52Z" fill="{c}"/><path d="M-46 -160L52 -4H20Z" fill="{c-}" opacity=".6"/>
<path d="M-46 -132L-88 -4H-6Z" fill="#4A4763"/><path d="M-46 -132L-88 -4H-68Q-50 -60 -46 -132Z" fill="{c2}"/><path d="M-46 -132L-6 -4H-22Q-42 -60 -46 -132Z" fill="{c2-}"/>
<path d="M-54 -174L47 -4M-38 -174L-133 -4" stroke="#7A4D33" stroke-width="6" stroke-linecap="round"/><path d="M92 -146L98 -162" stroke="#7A4D33" stroke-width="6" stroke-linecap="round"/>
<path d="M-46 -160L92 -146" stroke="{c+}" stroke-width="5" stroke-linecap="round"/><path d="M66 -100L88 -98L94 -74L72 -76Z" fill="{c2}"/><path d="M80 -99L83 -75" stroke="{c--}" stroke-width="3"/>
<path d="M140 -6L144 0M-134 -4L-142 0" stroke="#6D6A88" stroke-width="5" stroke-linecap="round"/><path d="M-136 -4H142" stroke="{c--}" stroke-width="5" stroke-linecap="round"/>
""", shadow=1, c="orange", c2="cream", desc="sayyohlik chodiri, kirish joyi chapda ochiq")

prop("campfire", 124, 118, """
<path d="M0 -118C6 -98 40 -78 38 -46C37 -24 20 -14 0 -14S-38 -24 -38 -46C-38 -62 -28 -70 -24 -84C-16 -80 -12 -74 -12 -68C-2 -80 -6 -100 0 -118Z" fill="#FF8A73"/>
<path d="M4 -90C8 -74 28 -62 26 -40C25 -24 14 -14 0 -14S-26 -24 -26 -40C-26 -50 -20 -56 -17 -64C-11 -60 -8 -56 -7 -52C1 -62 0 -76 4 -90Z" fill="#FFB347"/><path d="M2 -58C6 -48 15 -42 14 -30C13 -20 8 -14 0 -14S-14 -20 -14 -30C-13 -40 -2 -46 2 -58Z" fill="#FFE58F"/>
<path d="M-44 -26L40 -8" stroke="{c-}" stroke-width="15" stroke-linecap="round"/><path d="M44 -26L-40 -8" stroke="{c}" stroke-width="15" stroke-linecap="round"/><path d="M36 -28L-24 -15" stroke="{c+}" stroke-width="3" stroke-linecap="round"/><circle cx="-42" cy="-8" r="6" fill="#EBD3B4"/><circle cx="42" cy="-8" r="6" fill="#D9AE82"/>
<ellipse cx="-52" cy="-6" rx="10" ry="6" fill="#A9A9BD"/><ellipse cx="54" cy="-5" rx="8" ry="5" fill="#8C8CA6"/><ellipse cx="0" cy="-5" rx="12" ry="5" fill="#A9A9BD"/><circle cx="34" cy="-92" r="3" fill="#FFB347"/><circle cx="-34" cy="-100" r="3" fill="#FF8A73"/>
""", shadow=1, c="#9A6244", desc="gulxan")

prop("sleeping-bag", 272, 74, """
<path d="M-92 -66C-60 -76 60 -66 106 -58C136 -52 138 -10 108 -2C60 0 -60 0 -92 -2C-108 -8 -108 -60 -92 -66Z" fill="{c-}"/><path d="M-92 -68C-60 -76 60 -68 106 -60C132 -54 134 -18 106 -12C60 -6 -60 -6 -92 -10C-106 -16 -106 -62 -92 -68Z" fill="{c}"/>
<path d="M-92 -68C-76 -73 -50 -74 -24 -73L-54 -8C-68 -8 -82 -9 -92 -10C-106 -16 -106 -62 -92 -68Z" fill="{c2-}"/><path d="M-24 -73Q0 -73 16 -71L-20 -7Q-38 -7 -54 -8Z" fill="{c2}"/><path d="M16 -71L22 -70L-12 -7H-20Z" fill="{c--}" opacity=".5"/>
<path d="M-124 -62C-112 -68 -84 -68 -74 -62C-68 -50 -68 -28 -74 -16C-84 -10 -112 -10 -124 -16C-136 -14 -138 -26 -134 -39C-138 -52 -136 -64 -124 -62Z" fill="#FFFFFF"/><path d="M-74 -16C-84 -10 -112 -10 -124 -16C-134 -14 -137 -22 -135 -32C-116 -22 -90 -22 -70 -34C-70 -28 -71 -21 -74 -16Z" fill="#DCDAEA"/>
<path d="M46 -66Q56 -38 44 -9M82 -62Q92 -38 80 -11" stroke="{c-}" stroke-width="4" fill="none"/><path d="M34 -61L70 -58" stroke="{c+}" stroke-width="5" stroke-linecap="round"/><path d="M4 -16H108" stroke="#FFD25E" stroke-width="4" stroke-dasharray="5 3"/>
""", c="blue", c2="peach", desc="yerga yozilgan uyqu qopi, yostig'i chapda; usti y=-40")

prop("compass", 74, 88, """
<circle cx="0" cy="-80" r="7" fill="none" stroke="{c-}" stroke-width="4"/><rect x="-6" y="-76" width="12" height="8" rx="2" fill="{c-}"/><circle cx="0" cy="-36" r="36" fill="{c}"/><path d="M12 -70A36 36 0 0 1 -20 -6A32 32 0 0 0 12 -70Z" fill="{c-}"/>
<circle cx="0" cy="-36" r="28" fill="{c2}"/><path d="M0 -60V-54M0 -18V-12M-24 -36H-18M18 -36H24" stroke="#4A4763" stroke-width="4" stroke-linecap="round"/><path d="M-16 -52L-14 -50M16 -52L14 -50M-16 -20L-14 -22M16 -20L14 -22" stroke="#A9A9BD" stroke-width="3" stroke-linecap="round"/>
<path d="M13 -56L6 -32L-6 -40Z" fill="#E8596A"/><path d="M-13 -16L6 -32L-6 -40Z" fill="#5B8DEF"/><circle cx="0" cy="-36" r="4" fill="#4A4763"/><path d="M-30 -48Q-26 -58 -17 -64" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="gold", c2="ivory", desc="kompas")

prop("anchor", 88, 104, """
<circle cx="0" cy="-93" r="8" fill="none" stroke="{c}" stroke-width="6"/><path d="M-24 -70H24" stroke="{c}" stroke-width="10" stroke-linecap="round"/><path d="M0 -84V-8" stroke="{c}" stroke-width="11"/><path d="M3 -84V-8" stroke="{c-}" stroke-width="5"/>
<path d="M-34 -34C-30 -14 -16 -6 0 -6S30 -14 34 -34" stroke="{c}" stroke-width="11" fill="none"/><path d="M0 -4C16 -4 32 -12 36 -34" stroke="{c-}" stroke-width="5" fill="none"/><path d="M-44 -26L-34 -52L-20 -30ZM44 -26L34 -52L20 -30Z" fill="{c}"/><path d="M44 -26L34 -52L33 -28Z" fill="{c-}"/><path d="M-22 -72H-8" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
""", c="#5A5F8C", desc="kema langari", hold=(0, -93))

prop("life-ring", 92, 92, """
<circle cx="0" cy="-46" r="42" fill="none" stroke="#D9AE82" stroke-width="4"/><circle cx="0" cy="-46" r="30" fill="none" stroke="{c2}" stroke-width="22"/><circle cx="0" cy="-46" r="30" fill="none" stroke="{c}" stroke-width="22" stroke-dasharray="23.6 23.52" stroke-dashoffset="11.8"/>
<path d="M39 -58A41 41 0 0 1 -34 -23A44 44 0 0 0 39 -58Z" fill="#2B1F5C" opacity=".16"/><circle cx="0" cy="-46" r="19" fill="none" stroke="#2B1F5C" stroke-width="2" opacity=".14"/>
""", c="red", c2="white", desc="qutqaruv halqasi")

prop("parachute", 300, 270, """
<path d="M-146 -146L-12 0M-88 -146L-8 0M-30 -140L-4 0M146 -146L12 0M88 -146L8 0M30 -140L4 0" stroke="#8C8CA6" stroke-width="3"/>
<path d="M-150 -146C-150 -222 -84 -270 0 -270S150 -222 150 -146Q120 -166 90 -146Q60 -164 30 -144Q0 -160 -30 -144Q-60 -164 -90 -146Q-120 -166 -150 -146Z" fill="{c}"/>
<path d="M0 -270C-54 -258 -88 -210 -90 -146Q-60 -164 -30 -144C-30 -200 -18 -250 0 -270ZM0 -270C54 -258 88 -210 90 -146Q60 -164 30 -144C30 -200 18 -250 0 -270Z" fill="{c2}"/>
<path d="M0 -270C84 -270 150 -222 150 -146Q120 -166 90 -146C104 -206 70 -258 0 -270Z" fill="#2B1F5C" opacity=".14"/><path d="M-128 -182Q-112 -226 -70 -248" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" opacity=".5" fill="none"/>
""", c="red", c2="cream", desc="parashyut gumbazi; iplari (0,0) da tutashadi — odam yelkasi shu nuqtada", hold=(0, 0))

# --- g'ildirakli kichik transport ------------------------------------------------------------------------------

prop("skateboard", 144, 38, """
<path d="M-46 -22H-28L-32 -12H-42ZM28 -22H46L42 -12H32Z" fill="#8C8CA6"/><path d="M-68 -34Q-58 -22 -44 -22H44Q58 -22 68 -34" stroke="{c-}" stroke-width="8" stroke-linecap="round" fill="none"/><path d="M-66 -35Q-57 -25 -44 -25H44Q57 -25 66 -35" stroke="{c}" stroke-width="4" stroke-linecap="round" fill="none"/>
<circle cx="-37" cy="-10" r="10" fill="{c2}"/><circle cx="37" cy="-10" r="10" fill="{c2}"/><circle cx="-37" cy="-10" r="4" fill="#FFFFFF"/><circle cx="37" cy="-10" r="4" fill="#FFFFFF"/>
""", shadow=1, c="violet", c2="coral", desc="skeytbord; ustki yuzasi y=-27")


def _skate(x, tone):
    return (f'<path d="M{x - 30} -94H{x + 4}L{x + 6} -64C{x + 16} -56 {x + 36} -56 {x + 36} -34V-28H{x - 32}C{x - 34} -50 {x - 28} -70 {x - 30} -94Z" fill="{{c{tone}}}"/>'
            f'<path d="M{x - 32} -40H{x + 36}V-28H{x - 32}Z" fill="{{c--}}"/><rect x="{x - 33}" y="-98" width="40" height="12" rx="6" fill="{{c2}}"/>'
            f'<path d="M{x - 6} -78L{x + 7} -76M{x - 5} -68L{x + 8} -66M{x + 2} -58L{x + 16} -57" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/><path d="M{x - 26} -28H{x + 30}L{x + 24} -18H{x - 20}Z" fill="#8C8CA6"/>'
            f'<circle cx="{x - 18}" cy="-11" r="11" fill="{{c2}}"/><circle cx="{x + 22}" cy="-11" r="11" fill="{{c2}}"/><circle cx="{x - 18}" cy="-11" r="4" fill="#FFFFFF"/><circle cx="{x + 22}" cy="-11" r="4" fill="#FFFFFF"/><path d="M{x + 32} -34Q{x + 44} -34 {x + 43} -24Q{x + 36} -20 {x + 30} -28Z" fill="{{c2-}}"/>')


prop("roller-skates", 160, 98, _skate(36, "-") + _skate(-46, ""), shadow=1, c="pink", c2="yellow", desc="bir juft rolikli konki")

prop("stroller", 170, 182, """
<path d="M-40 -110L-74 -168" stroke="#8C8CA6" stroke-width="6" stroke-linecap="round"/><path d="M-80 -172L-64 -176" stroke="#4A4763" stroke-width="10" stroke-linecap="round"/><path d="M-38 -76L50 -24M42 -76L-40 -24" stroke="#A9A9BD" stroke-width="6" stroke-linecap="round"/>
<path d="M-54 -112H64C64 -76 44 -58 8 -58S-50 -76 -54 -112Z" fill="{c}"/><path d="M64 -112C64 -76 44 -58 8 -58C-10 -58 -26 -62 -37 -72C10 -66 40 -80 46 -112Z" fill="{c-}"/>
<path d="M6 -114L-2 -172C-36 -172 -58 -148 -56 -114Z" fill="{c-}"/><path d="M6 -114L-2 -172C-20 -172 -36 -165 -46 -152Z" fill="{c}"/><path d="M6 -114L-2 -172C-10 -172 -17 -171 -23 -168Z" fill="{c+}"/>
<path d="M12 -114C14 -126 30 -132 44 -126C52 -122 56 -118 58 -114Z" fill="{c2}"/><rect x="-60" y="-118" width="130" height="11" rx="5" fill="{c2}"/><path d="M-32 -96Q-24 -78 -8 -72" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""" + _wheel(-40, 23) + _wheel(52, 23), shadow=1, c="periwinkle", c2="cream", desc="bolalar aravachasi, dastasi chapda", hold=(-70, -174))

prop("wheelchair", 168, 172, """
<path d="M-44 -78L-54 -162H-76" stroke="#A9A9BD" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M-78 -162H-62" stroke="#4A4763" stroke-width="10" stroke-linecap="round"/><path d="M-58 -152L-46 -154L-36 -86H-50Z" fill="{c}"/><path d="M-46 -154L-42 -128L-50 -86H-36Z" fill="{c+}" opacity=".5"/>
<path d="M-44 -82H36L56 -18H74" stroke="#A9A9BD" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M-46 -112H20V-82" stroke="#A9A9BD" stroke-width="6" stroke-linejoin="round" fill="none"/><rect x="-44" y="-120" width="58" height="11" rx="5" fill="#4A4763"/>
<rect x="-46" y="-90" width="84" height="14" rx="6" fill="{c}"/><path d="M-46 -82H38Q37 -76 32 -76H-40Q-45 -76 -46 -82Z" fill="{c-}"/><path d="M58 -14H78" stroke="#4A4763" stroke-width="8" stroke-linecap="round"/><path d="M36 -78V-22" stroke="#8C8CA6" stroke-width="6"/>
<circle cx="-22" cy="-46" r="42" fill="none" stroke="#4A4763" stroke-width="8"/><circle cx="-22" cy="-46" r="34" fill="none" stroke="#CFD2E0" stroke-width="4"/>
""" + _spokes(-22, -46, 33, 8, "#A9A9BD", 2) + '<circle cx="-22" cy="-46" r="7" fill="#8C8CA6"/>' + _wheel(36, 13), shadow=1, c="blue", desc="nogironlar aravachasi; o'rindiq balandligi 90, suyanchig'i chapda", hold=(-72, -162))

prop("hand-cart", 230, 118, """
<path d="M-40 -52H108" stroke="{c-}" stroke-width="8" stroke-linecap="round"/><path d="M94 -52H108" stroke="#4A4763" stroke-width="11" stroke-linecap="round"/><path d="M54 -50L61 -5" stroke="{c--}" stroke-width="8" stroke-linecap="round"/>
<path d="M-108 -112H66L58 -48H-98Z" fill="{c}"/><path d="M-105 -90H63M-101 -68H60" stroke="{c--}" stroke-width="4"/><path d="M-100 -62H60L58 -48H-98Z" fill="{c-}"/><path d="M-110 -112H68" stroke="{c+}" stroke-width="8" stroke-linecap="round"/><path d="M-68 -108L-64 -50M26 -108L22 -50" stroke="{c-}" stroke-width="8"/>
<circle cx="-24" cy="-36" r="31" fill="none" stroke="#7A4D33" stroke-width="9"/>
""" + _spokes(-24, -36, 28, 8, "#9A6244", 6) + '<circle cx="-24" cy="-36" r="9" fill="#7A4D33"/><circle cx="-24" cy="-36" r="4" fill="#CFD2E0"/>', shadow=1, c="#C98F62", desc="yog'och qo'l aravasi, dastasi o'ngda", hold=(102, -52))

prop("horse-cart", 360, 156, """
<path d="M70 -62L176 -76" stroke="{c-}" stroke-width="9" stroke-linecap="round"/><path d="M160 -80V-64" stroke="#4A4763" stroke-width="6" stroke-linecap="round"/><rect x="-140" y="-62" width="220" height="12" rx="5" fill="{c--}"/>
<path d="M-164 -128H94L82 -58H-150Z" fill="{c}"/><path d="M-154 -76H85L82 -58H-150Z" fill="{c-}"/><path d="M-160 -106H90M-156 -84H86" stroke="{c--}" stroke-width="4"/><path d="M-166 -130H96" stroke="{c+}" stroke-width="10" stroke-linecap="round"/><path d="M-118 -126L-112 -58M-36 -126V-58M48 -126L42 -58" stroke="{c-}" stroke-width="10"/>
<path d="M52 -128L46 -156H56L62 -142H104V-132H98V-128Z" fill="{c--}"/><path d="M60 -142H106" stroke="{c+}" stroke-width="7" stroke-linecap="round"/>
""" + "".join(f'<circle cx="{x}" cy="{-r}" r="{r - 5}" fill="none" stroke="#7A4D33" stroke-width="10"/>' + _spokes(x, -r, r - 6, 10, "#9A6244", 6) + f'<circle cx="{x}" cy="{-r}" r="10" fill="#7A4D33"/><circle cx="{x}" cy="{-r}" r="4" fill="#F2B632"/>' for x, r in ((-98, 46), (40, 38))),
     shadow=1, c="#C98F62", desc="ot arava (otsiz); shotisi o'ngda (176,-76), otni o'sha yerga qo'ying")

# --- ko'cha, qurilish ------------------------------------------------------------------------------------------

prop("ladder", 88, 300, """
<path d="M-26 -262H26M-28 -224H28M-30 -186H30M-32 -148H32M-34 -110H34M-36 -72H36M-38 -34H38" stroke="{c-}" stroke-width="10"/><path d="M-26 -265H26M-28 -227H28M-30 -189H30M-32 -151H32M-34 -113H34M-36 -75H36M-38 -37H38" stroke="{c+}" stroke-width="4"/>
<path d="M-25 -294L-38 -6" stroke="{c}" stroke-width="12" stroke-linecap="round"/><path d="M25 -294L38 -6" stroke="{c-}" stroke-width="12" stroke-linecap="round"/><path d="M-28 -286L-37 -80" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
""", shadow=1, c="#C98F62", desc="narvon, tik turibdi; suyash uchun 10-15 gradus buring")

def _coil(y, rx, ry, start, end):
    """Bitta arqon halqasi: hoshiya, asosiy rang va qiya eshilgan chiziqlar."""
    import math
    ring = f'<ellipse cx="-4" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{{%s}}" stroke-width="%d"/>'
    ticks = "".join(f"M{round(-4 + rx * math.cos(math.radians(t))) - 4} {round(y + ry * math.sin(math.radians(t))) + 4}l8 -8" for t in range(start, end, 15))
    return ring % ("c--", 15) + ring % ("c", 11) + f'<path d="{ticks}" stroke="{{c-}}" stroke-width="3"/>'


prop("rope", 118, 76, _coil(-24, 44, 15, 0, 181) + _coil(-37, 42, 15, 0, 181) + _coil(-50, 39, 15, 0, 360) + """
<path d="M38 -20C46 -8 42 -8 51 -8" stroke="{c--}" stroke-width="15" stroke-linecap="round" fill="none"/><path d="M38 -20C46 -8 42 -8 51 -8" stroke="{c}" stroke-width="11" stroke-linecap="round" fill="none"/><path d="M48 -13V-3" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>
""", c="tan", c2="red", desc="o'ralgan arqon", hold=(-4, -64))


def _links(xs):
    return "".join(f'<rect x="{x - 21}" y="-23" width="42" height="26" rx="13" fill="none" stroke="{{c-}}" stroke-width="8" transform="translate(0 -4)"/><path d="M{x - 9} -29H{x + 9}" stroke="{{c++}}" stroke-width="3" stroke-linecap="round"/>' for x in xs)


def _bars(xs):
    return "".join(f'<rect x="{x - 19}" y="-19" width="38" height="10" rx="5" fill="{{c}}"/><path d="M{x - 11} -16H{x + 9}" stroke="{{c++}}" stroke-width="3" stroke-linecap="round"/>' for x in xs)


prop("chain", 210, 38, """<g transform="translate(0 -2)">""" + _links((-80, -27, 27, 80)).replace(' transform="translate(0 -4)"', '').replace('y="-23"', 'y="-30"').replace('-29H', '-31H') + _bars((-53, 0, 53)).replace('y="-19"', 'y="-22"').replace('-16H', '-19H') + "</g>",
     c="grey", desc="zanjir, gorizontal")

prop("chain-broken", 230, 66, """
<g transform="translate(0 -14)">""" + _links((-90, 90)).replace(' transform="translate(0 -4)"', '').replace('y="-23"', 'y="-30"').replace('-29H', '-31H') + _bars((-63, 63)).replace('y="-19"', 'y="-22"').replace('-16H', '-19H') + """
<path d="M-12 -34H-36A13 13 0 0 0 -36 -4H-18" stroke="{c-}" stroke-width="8" stroke-linecap="round" fill="none"/><path d="M16 -30H36A13 13 0 0 1 36 -4H12" stroke="{c-}" stroke-width="8" stroke-linecap="round" fill="none"/><path d="M-34 -35H-22M24 -31H34" stroke="{c++}" stroke-width="3" stroke-linecap="round"/></g>
<path d="M0 -54V-64M-14 -56L-20 -63M14 -56L20 -63M0 -12V-2M-13 -10L-18 -3M13 -10L18 -3" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>
""", c="grey", c2="amber", desc="o'rtasidan uzilgan zanjir")

prop("fence", 260, 104, """
<rect x="-130" y="-78" width="260" height="12" rx="4" fill="{c-}"/><rect x="-130" y="-36" width="260" height="12" rx="4" fill="{c-}"/>
""" + "".join(f'<path d="M{x - 13} 0V-88L{x} -104L{x + 13} -88V0Z" fill="{{c}}"/><path d="M{x + 5} 0V-98L{x + 13} -88V0Z" fill="{{c-}}"/><circle cx="{x - 3}" cy="-72" r="2" fill="{{c--}}"/><circle cx="{x - 3}" cy="-30" r="2" fill="{{c--}}"/>' for x in range(-111, 112, 37)),
     shadow=1, c="ivory", desc="yog'och panjara (shtaketnik), yonma-yon qo'yib uzaytirish mumkin")

prop("gate", 280, 220, """
<path d="M-104 -150C-70 -152 -30 -168 -3 -196V-6H-104Z" fill="none" stroke="{c}" stroke-width="8" stroke-linejoin="round"/><path d="M104 -150C70 -152 30 -168 3 -196V-6H104Z" fill="none" stroke="{c}" stroke-width="8" stroke-linejoin="round"/>
<path d="M-84 -150V-8M-64 -154V-8M-44 -162V-8M-24 -174V-8M84 -150V-8M64 -154V-8M44 -162V-8M24 -174V-8" stroke="{c}" stroke-width="5"/><path d="M-104 -112H-4M4 -112H104M-104 -40H-4M4 -40H104" stroke="{c}" stroke-width="7"/>
<path d="M-84 -152V-162M-64 -156V-168M-44 -164V-176M-24 -178V-190M84 -152V-162M64 -156V-168M44 -164V-176M24 -178V-190" stroke="{c3}" stroke-width="6" stroke-linecap="round"/><circle cx="-54" cy="-76" r="14" fill="none" stroke="{c3}" stroke-width="5"/><circle cx="54" cy="-76" r="14" fill="none" stroke="{c3}" stroke-width="5"/><rect x="-12" y="-92" width="24" height="26" rx="5" fill="{c3}"/><circle cx="0" cy="-80" r="4" fill="#4A4763"/>
""" + "".join(f'<rect x="{x - 18}" y="-184" width="36" height="184" fill="{{c2}}"/><rect x="{x + 6}" y="-184" width="12" height="184" fill="{{c2-}}"/><path d="M{x - 18} -140H{x + 18}M{x - 18} -94H{x + 18}M{x - 18} -48H{x + 18}" stroke="{{c2--}}" stroke-width="3" opacity=".5"/><rect x="{x - 23}" y="-194" width="46" height="13" rx="4" fill="{{c2+}}"/><circle cx="{x}" cy="-206" r="14" fill="{{c2}}"/><path d="M{x + 4} -219A14 14 0 0 1 {x + 4} -193Q{x + 10} -206 {x + 4} -219Z" fill="{{c2-}}"/><rect x="{x - 22}" y="-12" width="44" height="12" rx="3" fill="{{c2-}}"/>' for x in (-117, 117)),
     shadow=1, c="charcoal", c2="#CDC3D6", c3="gold", desc="temir darvoza, ikki tosh ustun orasida, yopiq")


def _bricks(w, h, bw, bh):
    """Terilgan g'isht yuzasi: chapdan w/2, pastdan yuqoriga; bir nechta g'isht ochroq/to'qroq."""
    rows, out = range(h // bh), {"": [], "+": [], "-": []}
    for r in rows:
        x, i = -w // 2 - (bw // 2 if r % 2 else 0), 0
        while x < w // 2:
            a, b = max(x, -w // 2) + 2, min(x + bw, w // 2) - 2
            if b - a > 4:
                k = (r * 7 + i * 5) % 9
                out["+" if k == 1 else "-" if k in (4, 6) else ""].append(f"M{a} {-r * bh - 2}V{-(r + 1) * bh + 2}H{b}V{-r * bh - 2}Z")
            x, i = x + bw, i + 1
    return "".join(f'<path d="{"".join(d)}" fill="{{c{t}}}"/>' for t, d in out.items())


prop("wall-brick", 300, 182, '<rect x="-144" y="-170" width="288" height="170" fill="{c2}"/>' + _bricks(288, 168, 48, 24) + """
<rect x="-150" y="-182" width="300" height="15" rx="4" fill="{c2+}"/><path d="M-150 -172H150V-171Q150 -167 146 -167H-146Q-150 -167 -150 -171Z" fill="{c2-}"/>
""", shadow=1, c="#DC7F68", c2="beige", desc="g'isht devor bo'lagi")

prop("brick", 86, 50, """
<path d="M-43 -32L-27 -50H43L29 -32Z" fill="{c+}"/><path d="M29 -32L43 -50V-20L29 0Z" fill="{c--}"/><path d="M-43 -32H29V0H-39Q-43 0 -43 -4Z" fill="{c}"/>
<ellipse cx="-14" cy="-41" rx="7" ry="4" fill="{c--}"/><ellipse cx="6" cy="-41" rx="7" ry="4" fill="{c--}"/><ellipse cx="25" cy="-41" rx="7" ry="4" fill="{c--}"/><path d="M-43 -10H29V0H-39Q-43 0 -43 -4Z" fill="{c-}"/><path d="M-34 -24H-16M-8 -24H-2" stroke="{c+}" stroke-width="4" stroke-linecap="round"/>
""", c="#DC7F68", desc="bitta g'isht")

prop("bricks", 186, 104, "".join(
    f'<path d="M{x - 28} {y - 22}L{x - 18} {y - 34}H{x + 38}L{x + 28} {y - 22}Z" fill="{{c+}}"/><path d="M{x + 28} {y - 22}L{x + 38} {y - 34}V{y - 12}L{x + 28} {y}Z" fill="{{c--}}"/><path d="M{x - 28} {y - 22}H{x + 28}V{y}H{x - 28}Z" fill="{{c}}"/><path d="M{x - 28} {y - 7}H{x + 28}V{y}H{x - 28}Z" fill="{{c-}}"/>'
    for x, y in ((-65, 0), (-5, 0), (55, 0), (-36, -23), (24, -23), (-5, -46))) + '<path d="M-36 -70L-26 -98L30 -78L22 -58Z" fill="{c}"/><path d="M-26 -98L-18 -104L38 -84L30 -78Z" fill="{c+}"/><path d="M30 -78L38 -84L30 -62L22 -58Z" fill="{c--}"/><path d="M-36 -70L-33 -78L25 -65L22 -58Z" fill="{c-}"/>',
     shadow=1, c="#DC7F68", desc="g'isht uyumi")

prop("bench", 250, 134, """
<path d="M-86 -128V-10M86 -128V-10" stroke="{c2-}" stroke-width="9" stroke-linecap="round"/><path d="M-116 -64H-98L-102 0H-114ZM116 -64H98L102 0H114Z" fill="{c2}"/><path d="M-106 -30H106" stroke="{c2-}" stroke-width="5"/><path d="M-116 -100H-90M116 -100H90M-112 -100V-66M112 -100V-66" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>
<rect x="-122" y="-134" width="244" height="17" rx="6" fill="{c}"/><rect x="-122" y="-112" width="244" height="17" rx="6" fill="{c}"/><path d="M-122 -122H122Q122 -117 116 -117H-116Q-122 -117 -122 -122ZM-122 -100H122Q122 -95 116 -95H-116Q-122 -95 -122 -100Z" fill="{c-}"/>
<path d="M-112 -86H112L122 -70H-122Z" fill="{c+}"/><path d="M-117 -78H117" stroke="{c-}" stroke-width="3"/><rect x="-125" y="-72" width="250" height="13" rx="5" fill="{c}"/><path d="M-125 -64H125Q125 -59 120 -59H-120Q-125 -59 -125 -64Z" fill="{c-}"/><path d="M-112 -129H-40" stroke="{c+}" stroke-width="4" stroke-linecap="round"/>
""", shadow=1, c="#C98F62", c2="charcoal", desc="park skameykasi, o'rindiq balandligi 78")

prop("street-lamp", 84, 366, """
<circle cx="0" cy="-306" r="42" fill="{c2}" opacity=".35"/><path d="M-5 -262H5L7 -30H-7Z" fill="{c}"/><path d="M1 -262H5L7 -30H2Z" fill="{c-}"/><path d="M-24 0Q-24 -10 -14 -12L-9 -46H9L14 -12Q24 -10 24 0Z" fill="{c}"/><path d="M2 -46H9L14 -12Q24 -10 24 0H8Z" fill="{c-}"/>
<rect x="-12" y="-54" width="24" height="9" rx="4" fill="{c+}"/><rect x="-10" y="-216" width="20" height="8" rx="4" fill="{c+}"/><path d="M-28 -236H28" stroke="{c}" stroke-width="7" stroke-linecap="round"/><circle cx="-30" cy="-236" r="5" fill="{c-}"/><circle cx="30" cy="-236" r="5" fill="{c-}"/>
<path d="M-24 -334H24L15 -272H-15Z" fill="{c2}"/><path d="M8 -334H24L15 -272H5Z" fill="{c2-}"/><path d="M0 -324C6 -314 8 -306 0 -298C-8 -306 -6 -314 0 -324Z" fill="#FFFFFF"/><path d="M-24 -334L-15 -272M24 -334L15 -272" stroke="{c}" stroke-width="5" stroke-linecap="round"/>
<path d="M-16 -274H16L10 -258H-10Z" fill="{c}"/><path d="M-32 -332Q-28 -350 0 -356Q28 -350 32 -332Z" fill="{c}"/><path d="M4 -355Q28 -350 32 -332H14Q14 -346 4 -355Z" fill="{c-}"/><circle cx="0" cy="-360" r="6" fill="{c}"/>
""", shadow=1, c="charcoal", c2="#FFE08A", desc="ko'cha fonari, yonib turibdi")

prop("mailbox", 116, 172, """
<path d="M-9 0V-108H9V0Z" fill="#9A6244"/><path d="M1 0V-108H9V0Z" fill="#7A4D33"/><path d="M-40 -92H36V-84H-40Z" fill="#7A4D33"/><path d="M-22 -86L-8 -64V-78L-14 -86ZM22 -86L8 -64V-78L14 -86Z" fill="#7A4D33"/>
<path d="M-28 -152H30C48 -152 54 -140 54 -126V-92H-28Z" fill="{c}"/><path d="M-28 -110H54V-92H-28Z" fill="{c-}"/><path d="M-10 -144H26" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
<path d="M-54 -92V-126C-54 -142 -44 -152 -29 -152S-4 -142 -4 -126V-92Z" fill="{c-}"/><path d="M-48 -97V-126C-48 -138 -40 -146 -29 -146S-10 -138 -10 -126V-97Z" fill="{c--}"/>
<path d="M-50 -122L-14 -128L-10 -104L-46 -98Z" fill="#FFFFFF"/><path d="M-50 -122L-29 -112L-14 -128" stroke="#A9A9BD" stroke-width="3" fill="none" stroke-linejoin="round"/>
<path d="M30 -118V-168" stroke="{c2-}" stroke-width="6" stroke-linecap="round"/><path d="M30 -172H52V-156H30Z" fill="{c2}"/><circle cx="30" cy="-118" r="5" fill="#CFD2E0"/>
""", shadow=1, c="blue", c2="red", desc="pochta qutisi, ichida xat, bayrog'i ko'tarilgan")

prop("fountain", 290, 232, """
<path d="M0 -214C-14 -236 -40 -230 -46 -196M0 -214C14 -236 40 -230 46 -196M0 -214C-22 -248 -72 -210 -76 -176M0 -214C22 -248 72 -210 76 -176" stroke="{c2}" stroke-width="7" stroke-linecap="round" fill="none" transform="translate(0 14)"/><path d="M0 -168V-222" stroke="{c2+}" stroke-width="9" stroke-linecap="round"/>
<path d="M-82 -146C-104 -130 -108 -96 -108 -62M82 -146C104 -130 108 -96 108 -62M-58 -138C-72 -120 -74 -90 -74 -60M58 -138C72 -120 74 -90 74 -60" stroke="{c2}" stroke-width="8" stroke-linecap="round" fill="none"/>
<path d="M-16 -128H16C12 -100 14 -76 26 -56H-26C-14 -76 -12 -100 -16 -128Z" fill="{c}"/><path d="M4 -128H16C12 -100 14 -76 26 -56H8C6 -80 6 -104 4 -128Z" fill="{c-}"/>
<path d="M-88 -156H88C80 -130 44 -120 0 -120S-80 -130 -88 -156Z" fill="{c}"/><path d="M88 -156C80 -130 44 -120 0 -120C40 -128 56 -140 60 -156Z" fill="{c-}"/><ellipse cx="0" cy="-156" rx="90" ry="10" fill="{c+}"/><ellipse cx="0" cy="-156" rx="80" ry="6" fill="{c2}"/>
<ellipse cx="0" cy="-56" rx="142" ry="18" fill="{c+}"/><ellipse cx="0" cy="-55" rx="130" ry="13" fill="{c2}"/><path d="M-122 -52Q-106 -60 -90 -54M88 -54Q104 -60 120 -52M-40 -48Q0 -42 40 -48" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-142 -56C-140 -34 -70 -36 0 -36S140 -34 142 -56L130 -12H-130Z" fill="{c}"/><path d="M142 -56L130 -12H84Q92 -24 92 -39C120 -41 141 -45 142 -56Z" fill="{c-}"/><rect x="-140" y="-14" width="280" height="14" rx="5" fill="{c-}"/><path d="M-26 -59C-20 -66 20 -66 26 -59Z" fill="{c-}"/>
<path d="M-84 -32V-16M-28 -30V-16M28 -30V-16" stroke="{c-}" stroke-width="4" stroke-linecap="round"/>
""", shadow=1, c="#D3CBDD", c2="sky", desc="ikki qavatli favvora")

prop("statue", 140, 322, """
<path d="M-54 -92H54L48 -18H-48Z" fill="{c2}"/><path d="M28 -92H54L48 -18H26Z" fill="{c2-}"/><rect x="-62" y="-104" width="124" height="15" rx="4" fill="{c2+}"/><rect x="-68" y="-20" width="136" height="20" rx="4" fill="{c2-}"/><rect x="-30" y="-74" width="60" height="36" rx="4" fill="{c2+}"/><path d="M-20 -62H20M-14 -50H14" stroke="{c2-}" stroke-width="4" stroke-linecap="round"/>
<path d="M-26 -104L-22 -150H26L30 -104Z" fill="{c-}"/><path d="M-26 -240C-38 -200 -36 -150 -40 -112C-20 -104 24 -104 40 -112C34 -150 38 -200 26 -240C16 -252 -16 -252 -26 -240Z" fill="{c}"/><path d="M8 -248C16 -247 22 -244 26 -240C38 -200 34 -150 40 -112C32 -108 22 -106 12 -105C20 -150 22 -200 8 -248Z" fill="{c-}"/>
<path d="M-24 -200C-10 -190 10 -196 30 -214M-20 -186C-22 -160 -24 -136 -26 -114M-6 -186C-6 -160 -8 -136 -8 -112" stroke="{c-}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M20 -234L44 -262L48 -304" stroke="{c}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" fill="none"/><circle cx="49" cy="-312" r="9" fill="{c}"/><path d="M-22 -232L-38 -198L-14 -184" stroke="{c-}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M-22 -198H8V-172H-22Z" fill="{c+}"/><path d="M-7 -198V-172" stroke="{c-}" stroke-width="3"/>
<rect x="-8" y="-262" width="16" height="20" fill="{c-}"/><ellipse cx="0" cy="-276" rx="18" ry="21" fill="{c}"/><path d="M-20 -276C-26 -304 -8 -306 2 -303C18 -304 24 -290 20 -274C16 -280 14 -288 8 -290C-2 -286 -14 -288 -20 -276Z" fill="{c--}"/><path d="M-9 -274H-4M5 -274H10M-3 -264H5" stroke="{c--}" stroke-width="3" stroke-linecap="round"/>
""", shadow=1, c="#BDB8D0", c2="#D3CBDD", desc="tosh haykal: poydevorda kitob tutib, qo'lini ko'targan odam")

prop("bus-stop", 330, 280, """
<path d="M-140 -222H70V-14H-140Z" fill="#CFEAF8" opacity=".75"/><path d="M-120 -14L-60 -222H-30L-90 -14ZM10 -14L62 -196V-120L32 -14Z" fill="#FFFFFF" opacity=".55"/><path d="M-36 -222V-10" stroke="{c}" stroke-width="5"/>
<path d="M-108 -60V0M36 -60V0" stroke="#4A4763" stroke-width="8"/><rect x="-124" y="-78" width="176" height="14" rx="6" fill="#C98F62"/><rect x="-124" y="-70" width="176" height="6" rx="3" fill="#9A6244"/><rect x="-124" y="-116" width="176" height="13" rx="6" fill="#C98F62"/><path d="M-108 -104V-78M36 -104V-78" stroke="#4A4763" stroke-width="6"/>
<rect x="-146" y="-226" width="11" height="226" fill="{c}"/><rect x="65" y="-226" width="11" height="226" fill="{c-}"/><path d="M-165 -224L-156 -244Q-154 -248 -148 -248H82Q88 -248 90 -244L99 -224Z" fill="{c}"/><path d="M-165 -224H99V-218Q99 -214 94 -214H-160Q-165 -214 -165 -218Z" fill="{c-}"/><path d="M-142 -240H20" stroke="{c+}" stroke-width="4" stroke-linecap="round"/>
<rect x="130" y="-220" width="9" height="220" fill="#8C8CA6"/><path d="M120 0Q120 -9 130 -9H139Q149 -9 149 0Z" fill="#6D6A88"/><rect x="104" y="-280" width="61" height="66" rx="10" fill="{c2}"/><rect x="115" y="-270" width="39" height="38" rx="6" fill="#FFFFFF"/><path d="M120 -264H149V-248H120Z" fill="{c2}"/><circle cx="123" cy="-239" r="3" fill="{c2}"/><circle cx="146" cy="-239" r="3" fill="{c2}"/><path d="M121 -232V-225M148 -232V-225" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/><rect x="114" y="-204" width="41" height="46" rx="5" fill="#FFFFFF"/><path d="M122 -194H147M122 -184H147M122 -174H138" stroke="#A9A9BD" stroke-width="4" stroke-linecap="round"/>
""", shadow=1, c="teal", c2="blue", desc="avtobus bekati: soyabon, skameyka (balandligi 78), belgisi o'ngda")

prop("billboard-blank", 404, 310, """
<path d="M-112 -120V0H-94V-120ZM94 -120V0H112V-120Z" fill="{c-}"/><path d="M-100 -120V0H-94V-120ZM106 -120V0H112V-120Z" fill="{c--}"/><path d="M-103 -60L-20 -112M103 -60L20 -112" stroke="{c--}" stroke-width="6"/><rect x="-124" y="-8" width="42" height="8" rx="3" fill="{c--}"/><rect x="82" y="-8" width="42" height="8" rx="3" fill="{c--}"/>
<rect x="-190" y="-290" width="380" height="180" rx="8" fill="{c}"/><rect x="-178" y="-278" width="356" height="156" rx="3" fill="{c2}"/><path d="M-178 -278H178V-270H-178Z" fill="{c2-}"/><path d="M-190 -118H190Q190 -110 182 -110H-182Q-190 -110 -190 -118Z" fill="{c-}"/><path d="M-198 -104H198" stroke="{c-}" stroke-width="7" stroke-linecap="round"/>
""" + "".join(f'<path d="M{x} -286V-300H{x + 12}" stroke="{{c-}}" stroke-width="4" fill="none"/><path d="M{x + 6} -308H{x + 26}L{x + 22} -294H{x + 8}Z" fill="{{c}}"/><ellipse cx="{x + 15}" cy="-293" rx="8" ry="3" fill="#FFE08A"/>' for x in (-130, -8, 110)),
     shadow=1, c="#6D6A88", c2="white", desc="bo'sh reklama taxtasi; yuzasi (-178,-278)..(178,-122)")

# --- bayroqlar -------------------------------------------------------------------------------------------------

_POLE = '<path d="M-56 -4V-190" stroke="#C98F62" stroke-width="7" stroke-linecap="round"/><path d="M-54 -2V-186" stroke="#9A6244" stroke-width="3"/><circle cx="-56" cy="-194" r="6" fill="#F2B632"/>'


def _band(y, h):
    """Hilpiragan matoning gorizontal bo'lagi: yuqori chegarasi y, balandligi h."""
    return f"M-53 {y}C-26 {y - 16} -8 {y - 10} 8 {y}S42 {y + 10} 62 {y - 4}V{y - 4 + h}C42 {y + 10 + h} 24 {y + 10 + h} 8 {y + h}S-26 {y - 16 + h} -53 {y + h}Z"


_FOLD = '<path d="M-20 -194C-8 -193 0 -188 8 -183C18 -177 28 -175 38 -176C30 -152 30 -126 40 -104C28 -102 18 -105 8 -111C0 -116 -8 -121 -20 -122C-10 -146 -10 -170 -20 -194Z" fill="#2B1F5C" opacity=".13"/><path d="M-46 -180V-130" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".4"/>'

prop("flag", 128, 200, _POLE + f'<path d="{_band(-183, 25)}" fill="{{c}}"/><path d="{_band(-159, 25)}" fill="{{c2}}"/><path d="{_band(-135, 24)}" fill="{{c3}}"/>' + _FOLD,
     c="blue", c2="white", c3="green", desc="uch rangli bayroq (c, c2, c3 — yo'llari)", hold=(-56, -60))
prop("flag-red", 128, 200, _POLE + f'<path d="{_band(-183, 72)}" fill="{{c}}"/>' + _FOLD, c="red", desc="qizil bayroq", hold=(-56, -60))
prop("flag-white", 128, 200, _POLE + f'<path d="{_band(-183, 72)}" fill="{{c}}"/>' + _FOLD, c="white", desc="oq bayroq (taslim)", hold=(-56, -60))


def _checks():
    xs = (-53, -34, -15, 4, 23, 42, 62)
    ys = (-183, -191, -190, -185, -178, -177, -187)
    return "".join(f"M{xs[i]} {ys[i] + 18 * r}L{xs[i + 1]} {ys[i + 1] + 18 * r}V{ys[i + 1] + 18 * (r + 1)}L{xs[i]} {ys[i] + 18 * (r + 1)}Z"
                   for r in range(4) for i in range(6) if (r + i) % 2 == 0)


prop("flag-finish", 128, 200, _POLE + f'<path d="{_band(-183, 72)}" fill="{{c2}}"/><path d="{_checks()}" fill="{{c}}"/>' + _FOLD, c="black", c2="white", desc="marra bayrog'i, katakli", hold=(-56, -60))

prop("scaffolding", 330, 340, """
<path d="M-146 -116L-4 -8M4 -116L146 -8M-4 -226L-146 -128M146 -226L4 -128" stroke="{c2-}" stroke-width="5" stroke-linecap="round"/>
<path d="M-146 -160H146M-146 -274H146M-146 -310H146M-146 -48H146" stroke="{c2}" stroke-width="6"/>
<path d="M-146 -336V-6M0 -336V-6M146 -336V-6" stroke="{c2}" stroke-width="10" stroke-linecap="round"/><path d="M-143 -330V-8M3 -330V-8M149 -330V-8" stroke="{c2-}" stroke-width="4"/>
<path d="M58 -236L42 -118M92 -236L76 -118M56 -218H90M53 -194H86M50 -170H83M46 -146H80" stroke="#A9764E" stroke-width="6" stroke-linecap="round"/>
<rect x="-164" y="-126" width="328" height="13" rx="4" fill="{c}"/><rect x="-164" y="-240" width="328" height="13" rx="4" fill="{c}"/><path d="M-164 -118H164V-117Q164 -113 160 -113H-160Q-164 -113 -164 -117ZM-164 -232H164V-231Q164 -227 160 -227H-160Q-164 -227 -164 -231Z" fill="{c-}"/><path d="M-154 -122H-60M-154 -236H-60" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
<path d="M-160 -4H-132M-14 -4H14M132 -4H160" stroke="#4A4763" stroke-width="8" stroke-linecap="round"/><circle cx="-146" cy="-160" r="6" fill="{c3}"/><circle cx="0" cy="-160" r="6" fill="{c3}"/><circle cx="146" cy="-160" r="6" fill="{c3}"/><circle cx="-146" cy="-274" r="6" fill="{c3}"/><circle cx="0" cy="-274" r="6" fill="{c3}"/><circle cx="146" cy="-274" r="6" fill="{c3}"/>
""", shadow=1, c="#D9A066", c2="grey", c3="amber", desc="qurilish havozasi; taxtalari y=-126 va y=-240 da (odam turishi mumkin)")
