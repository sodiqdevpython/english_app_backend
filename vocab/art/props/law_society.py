"""Qonun, jamiyat, ishlab chiqarish, xavfsizlik, madaniyat va an'ana buyumlari."""
from ..core import prop

# --- sud, qonun, hokimiyat ---------------------------------------------------------------------------------------

prop("judge-gavel", 136, 104, """
<path d="M-64 -16V-9C-64 3 24 3 24 -9V-16Z" fill="{c-}"/>
<ellipse cx="-20" cy="-16" rx="44" ry="8" fill="{c+}"/><ellipse cx="-20" cy="-16" rx="32" ry="5" fill="{c}"/>
<g transform="translate(-16 -60) rotate(-24)">
<rect x="10" y="-6" width="78" height="12" rx="6" fill="{c}"/><rect x="10" y="1" width="76" height="5" rx="2" fill="{c-}"/>
<rect x="-17" y="-30" width="34" height="60" fill="{c}"/><rect x="4" y="-30" width="13" height="60" fill="{c-}"/>
<rect x="-17" y="-22" width="34" height="5" fill="{c2}"/><rect x="-17" y="17" width="34" height="5" fill="{c2}"/>
<rect x="-21" y="-38" width="42" height="14" rx="6" fill="{c+}"/><rect x="-21" y="24" width="42" height="14" rx="6" fill="{c}"/>
<rect x="-12" y="-14" width="5" height="26" rx="2" fill="{c++}" opacity=".6"/></g>
""", hold=(46, -88), c="brown", c2="gold", desc="tagligi bilan sud bolg'achasi")

prop("gavel", 122, 78, """
<rect x="-30" y="-46" width="92" height="13" rx="6" fill="{c}"/><rect x="-30" y="-38" width="90" height="5" rx="2" fill="{c-}"/>
<circle cx="56" cy="-39" r="8" fill="{c-}"/>
<rect x="-56" y="-70" width="36" height="62" fill="{c}"/><rect x="-33" y="-70" width="13" height="62" fill="{c-}"/>
<rect x="-56" y="-62" width="36" height="5" fill="{c2}"/><rect x="-56" y="-21" width="36" height="5" fill="{c2}"/>
<rect x="-61" y="-78" width="46" height="15" rx="6" fill="{c+}"/><rect x="-61" y="-15" width="46" height="15" rx="6" fill="{c-}"/>
<rect x="-50" y="-53" width="5" height="26" rx="2" fill="{c++}" opacity=".6"/>
""", hold=(42, -39), c="brown", c2="gold", desc="qo'lda ushlash uchun, tagliksiz")

prop("judge-bench", 360, 204, """
<rect x="-168" y="-116" width="336" height="108" fill="{c-}"/>
<rect x="-154" y="-94" width="54" height="72" rx="4" fill="{c--}"/><rect x="100" y="-94" width="54" height="72" rx="4" fill="{c--}"/>
<rect x="-150" y="-90" width="46" height="64" rx="3" fill="{c}"/><rect x="104" y="-90" width="46" height="64" rx="3" fill="{c-}"/>
<rect x="-178" y="-128" width="356" height="15" rx="5" fill="{c}"/>
<rect x="-88" y="-172" width="176" height="164" fill="{c}"/><path d="M52 -172H88V-8H26Z" fill="{c-}"/>
<rect x="-104" y="-186" width="208" height="18" rx="6" fill="{c+}"/><rect x="-96" y="-168" width="192" height="6" fill="{c--}"/>
<rect x="-180" y="-12" width="360" height="12" rx="4" fill="{c--}"/>
<circle cx="0" cy="-90" r="50" fill="{c--}"/><circle cx="0" cy="-90" r="44" fill="{c2}"/><path d="M20 -129A44 44 0 0 1 -12 -48C24 -56 38 -92 20 -129Z" fill="{c2-}"/>
<path d="M0 -118V-64M-16 -62H16M-26 -108H26M-26 -108L-36 -86M-26 -108L-16 -86M26 -108L16 -86M26 -108L36 -86" stroke="#FFF6E0" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-38 -86H-14C-15 -75 -37 -75 -38 -86ZM14 -86H38C37 -75 15 -75 14 -86Z" fill="#FFF6E0"/>
<g transform="translate(60 -195) rotate(-8)"><rect x="4" y="-2" width="32" height="5" rx="2" fill="{c-}"/><rect x="-6" y="-9" width="13" height="19" rx="3" fill="{c}"/><rect x="-6" y="-4" width="13" height="3" fill="{c2}"/></g>
""", shadow=1, c="brown", c2="gold", desc="sudya orqasida o'tiradi, usti y=-186")

prop("police-badge", 76, 88, """
<path d="M0 -88C10 -81 22 -79 34 -82C32 -70 38 -62 38 -46C38 -22 18 -8 0 0C-18 -8 -38 -22 -38 -46C-38 -62 -32 -70 -34 -82C-22 -79 -10 -81 0 -88Z" fill="{c}"/>
<path d="M0 -88C10 -81 22 -79 34 -82C32 -70 38 -62 38 -46C38 -22 18 -8 0 0Z" fill="{c-}"/>
<path d="M0 -76C8 -72 16 -70 25 -71C25 -62 29 -58 29 -46C29 -28 14 -17 0 -10C-14 -17 -29 -28 -29 -46C-29 -58 -25 -62 -25 -71C-16 -70 -8 -72 0 -76Z" fill="{c2}"/>
<polygon points="0,-16 4,-6 15,-5 7,2 9,13 0,7 -9,13 -7,2 -15,-5 -4,-6" transform="translate(0 -43) scale(1.35)" fill="{c+}"/>
<circle cx="0" cy="-43" r="6" fill="{c-}"/>
<path d="M-31 -72C-32 -64 -35 -58 -35 -48" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="gold", c2="navy")

prop("handcuffs", 140, 74, """
<g transform="rotate(8 -42 -36)"><circle cx="-42" cy="-36" r="24" fill="none" stroke="{c}" stroke-width="9"/>
<path d="M-60 -20A24 24 0 0 0 -24 -20" stroke="{c-}" stroke-width="9" fill="none"/><path d="M-62 -48A24 24 0 0 1 -44 -60" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
<rect x="-27" y="-50" width="16" height="28" rx="5" fill="{c--}"/><circle cx="-19" cy="-39" r="3" fill="{c+}"/><path d="M-19 -38V-31" stroke="{c+}" stroke-width="2"/></g>
<g transform="rotate(-10 42 -34)"><circle cx="42" cy="-34" r="24" fill="none" stroke="{c}" stroke-width="9"/>
<path d="M24 -18A24 24 0 0 0 60 -18" stroke="{c-}" stroke-width="9" fill="none"/><path d="M36 -57A24 24 0 0 1 56 -52" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
<rect x="11" y="-48" width="16" height="28" rx="5" fill="{c--}"/><circle cx="19" cy="-37" r="3" fill="{c+}"/><path d="M19 -36V-29" stroke="{c+}" stroke-width="2"/></g>
<g fill="none" stroke="{c-}" stroke-width="4"><ellipse cx="-7" cy="-34" rx="6" ry="4"/><ellipse cx="7" cy="-32" rx="6" ry="4"/><path d="M-3 -32L3 -34" stroke="{c--}"/></g>
""", c="#B4BAD0")

prop("jail-bars", 300, 330, """
<path d="M-120 -20V-310M-88 -20V-310M-22 -20V-310M10 -20V-310M42 -20V-310M108 -20V-310" stroke="{c}" stroke-width="11"/>
<path d="M-123 -20V-310M-91 -20V-310M-25 -20V-310M7 -20V-310M39 -20V-310M105 -20V-310" stroke="{c+}" stroke-width="3"/>
<rect x="-150" y="-184" width="300" height="12" fill="{c-}"/>
<rect x="-62" y="-310" width="16" height="292" fill="{c--}"/><rect x="66" y="-310" width="16" height="292" fill="{c--}"/>
<rect x="-150" y="-330" width="18" height="330" fill="{c-}"/><rect x="132" y="-330" width="18" height="330" fill="{c--}"/>
<rect x="-150" y="-330" width="300" height="26" rx="4" fill="{c-}"/><rect x="-150" y="-330" width="300" height="8" rx="4" fill="{c}"/>
<rect x="-150" y="-24" width="300" height="24" rx="4" fill="{c--}"/>
<rect x="44" y="-204" width="42" height="54" rx="6" fill="{c-}"/><rect x="48" y="-200" width="34" height="46" rx="4" fill="{c2}"/>
<circle cx="65" cy="-182" r="6" fill="#35314F"/><path d="M62 -180H68L70 -164H60Z" fill="#35314F"/>
<g fill="{c--}"><rect x="-68" y="-284" width="12" height="26" rx="4"/><rect x="-68" y="-76" width="12" height="26" rx="4"/></g>
""", shadow=1, c="#8E90AB", c2="gold", desc="kamera panjarasi, oralari shaffof; odam orqasida turadi")

prop("jail-door-open", 350, 334, """
<path d="M-142 -20V-306M-110 -20V-306M-78 -20V-306" stroke="{c}" stroke-width="11"/><path d="M-145 -20V-306M-113 -20V-306M-81 -20V-306" stroke="{c+}" stroke-width="3"/>
<rect x="-170" y="-180" width="116" height="12" fill="{c-}"/>
<rect x="-175" y="-328" width="16" height="322" fill="{c-}"/><rect x="-60" y="-320" width="16" height="314" fill="{c--}"/><rect x="70" y="-320" width="18" height="314" fill="{c--}"/>
<rect x="-175" y="-328" width="263" height="24" rx="4" fill="{c-}"/><rect x="-175" y="-328" width="263" height="8" rx="4" fill="{c}"/>
<rect x="-175" y="-26" width="131" height="20" rx="4" fill="{c--}"/>
<path d="M108 -300V-24M126 -304V-20M144 -308V-14" stroke="{c}" stroke-width="8"/>
<path d="M84 -184L162 -190V-178L84 -172Z" fill="{c-}"/>
<path d="M84 -306L166 -326V-308L84 -290Z" fill="{c-}"/><path d="M84 -36L166 -18V0L84 -20Z" fill="{c--}"/>
<path d="M84 -306H96V-18L84 -20Z" fill="{c--}"/><path d="M158 -324L174 -328V2L158 -2Z" fill="{c-}"/><path d="M158 -324L163 -325V-1L158 -2Z" fill="{c+}"/>
<path d="M144 -204L172 -207V-152L144 -152Z" fill="{c2}"/><circle cx="158" cy="-184" r="5" fill="#35314F"/><path d="M156 -182H161L163 -166H154Z" fill="#35314F"/>
<g fill="{c+}"><rect x="78" y="-276" width="14" height="22" rx="4"/><rect x="78" y="-78" width="14" height="22" rx="4"/></g>
""", shadow=1, c="#8E90AB", c2="gold", desc="ochiq kamera eshigi; chiqish joyi x=-44..70 bo'sh")

prop("cage-big", 250, 306, """
<circle cx="0" cy="-292" r="10" fill="none" stroke="{c-}" stroke-width="6"/>
<g fill="none" stroke="{c}" stroke-width="7"><path d="M-76 -30V-168C-76 -240 -34 -272 0 -278C34 -272 76 -240 76 -168V-30"/><path d="M-40 -30V-168C-40 -236 -16 -268 0 -278C16 -268 40 -236 40 -168V-30M0 -30V-278"/></g>
<path d="M-111 -30V-168C-111 -238 -56 -278 0 -278C56 -278 111 -238 111 -168V-30" fill="none" stroke="{c-}" stroke-width="10"/>
<path d="M-113 -36V-168C-113 -214 -90 -244 -62 -260" fill="none" stroke="{c++}" stroke-width="3" stroke-linecap="round"/>
<rect x="-116" y="-174" width="232" height="11" rx="5" fill="{c-}"/><rect x="-46" y="-140" width="92" height="9" rx="4" fill="{c--}"/>
<path d="M-42 -30V-136M42 -30V-136" stroke="{c--}" stroke-width="9"/><path d="M-22 -280C-22 -290 22 -290 22 -280V-272H-22Z" fill="{c-}"/>
<rect x="32" y="-96" width="22" height="26" rx="5" fill="{c2}"/><circle cx="43" cy="-83" r="4" fill="#35314F"/>
<rect x="-125" y="-36" width="250" height="26" rx="8" fill="{c}"/><rect x="-125" y="-22" width="250" height="14" rx="6" fill="{c-}"/>
<rect x="-108" y="-10" width="26" height="10" rx="4" fill="{c--}"/><rect x="82" y="-10" width="26" height="10" rx="4" fill="{c--}"/>
""", shadow=1, c="#C9973A", c2="silver", desc="katta qafas, simlari orasi shaffof; hayvonni orqasiga qo'ying")

prop("ballot-box", 132, 152, """
<path d="M-60 -92L-46 -112H46L60 -92Z" fill="{c+}"/><path d="M-32 -106H32L36 -99H-36Z" fill="#35314F"/>
<g transform="rotate(-7 0 -120)"><rect x="-24" y="-150" width="48" height="48" rx="3" fill="#FFFFFF"/><rect x="10" y="-150" width="14" height="48" rx="3" fill="#E4E3EE"/><rect x="-16" y="-142" width="14" height="14" rx="3" fill="{c2}"/><path d="M-13 -135L-10 -132L-5 -139" stroke="#FFFFFF" stroke-width="3" fill="none"/><path d="M3 -135H16M-16 -120H16M-16 -112H8" stroke="#A9A9BD" stroke-width="4" stroke-linecap="round"/></g>
<path d="M-36 -99H36L38 -95H-38Z" fill="{c}"/>
<rect x="-60" y="-94" width="120" height="94" rx="6" fill="{c}"/><path d="M34 -94H54C58 -94 60 -92 60 -88V-6C60 -2 58 0 54 0H16C34 -30 38 -60 34 -94Z" fill="{c-}"/>
<rect x="-66" y="-97" width="132" height="13" rx="6" fill="{c+}"/>
<circle cx="0" cy="-42" r="28" fill="#FFFFFF"/><path d="M-13 -42L-4 -32L14 -53" stroke="{c2}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="blue", c2="red")

prop("vote-card", 72, 94, """
<rect x="-36" y="-94" width="72" height="94" rx="6" fill="#FFFFFF"/><path d="M22 -94H30C34 -94 36 -92 36 -88V-6C36 -2 34 0 30 0H8C22 -28 26 -60 22 -94Z" fill="#E9E8F2"/>
<path d="M-30 -94H30C34 -94 36 -92 36 -88V-76H-36V-88C-36 -92 -34 -94 -30 -94Z" fill="{c}"/><rect x="-20" y="-88" width="40" height="6" rx="3" fill="{c++}"/>
<g fill="none" stroke="#8C8BA6" stroke-width="3"><rect x="-27" y="-66" width="13" height="13" rx="3"/><rect x="-27" y="-24" width="13" height="13" rx="3"/></g>
<rect x="-29" y="-47" width="17" height="17" rx="4" fill="{c2}"/><path d="M-25 -39L-21 -34L-10 -49" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-5 -60H26M-5 -17H20" stroke="#B9B8CC" stroke-width="6" stroke-linecap="round"/><path d="M-3 -38H24" stroke="#6E6B8E" stroke-width="6" stroke-linecap="round"/>
""", c="blue", c2="red", desc="saylov byulleteni")

prop("throne", 170, 296, """
<path d="M-56 -20V-232C-56 -262 -24 -258 0 -280C24 -258 56 -262 56 -232V-20Z" fill="{c}"/>
<path d="M0 -280C24 -258 56 -262 56 -232V-20H34C40 -120 44 -220 0 -280Z" fill="{c-}"/>
<path d="M-42 -90V-226C-42 -246 -18 -242 0 -258C18 -242 42 -246 42 -226V-90Z" fill="{c2}"/>
<path d="M0 -258C18 -242 42 -246 42 -226V-90H22C28 -150 30 -220 0 -258Z" fill="{c2-}"/>
<g fill="{c+}"><circle cx="0" cy="-206" r="4"/><circle cx="-20" cy="-180" r="4"/><circle cx="20" cy="-180" r="4"/><circle cx="0" cy="-154" r="4"/><circle cx="-20" cy="-128" r="4"/><circle cx="20" cy="-128" r="4"/></g>
<circle cx="-56" cy="-250" r="10" fill="{c+}"/><circle cx="56" cy="-250" r="10" fill="{c}"/><circle cx="0" cy="-284" r="12" fill="{c+}"/><circle cx="0" cy="-284" r="6" fill="{c3}"/>
<rect x="-68" y="-60" width="17" height="60" rx="6" fill="{c}"/><rect x="51" y="-60" width="17" height="60" rx="6" fill="{c-}"/>
<rect x="-70" y="-80" width="140" height="28" rx="6" fill="{c}"/><path d="M-60 -52H60C44 -34 20 -44 0 -32C-20 -44 -44 -34 -60 -52Z" fill="{c-}"/><rect x="-62" y="-70" width="124" height="5" rx="2" fill="{c+}"/>
<rect x="-62" y="-100" width="124" height="24" rx="11" fill="{c2}"/><rect x="-54" y="-97" width="92" height="6" rx="3" fill="{c2+}"/>
<rect x="-76" y="-136" width="15" height="62" rx="5" fill="{c-}"/><rect x="61" y="-136" width="15" height="62" rx="5" fill="{c-}"/>
<rect x="-84" y="-148" width="30" height="17" rx="8" fill="{c+}"/><rect x="54" y="-148" width="30" height="17" rx="8" fill="{c}"/>
""", shadow=1, c="gold", c2="red", c3="blue", desc="oldidan, o'rindiq balandligi 80-90")

prop("king-crown", 96, 74, """
<path d="M-40 -14L-46 -54L-24 -34L0 -66L24 -34L46 -54L40 -14Z" fill="{c}"/><path d="M0 -66L24 -34L46 -54L40 -14H14C16 -36 12 -52 0 -66Z" fill="{c-}"/>
<path d="M-42 -20C-20 -14 20 -14 42 -20L40 -4C20 2 -20 2 -40 -4Z" fill="{c+}"/><path d="M18 -16C28 -17 36 -18 42 -20L40 -4C34 -2 26 -1 18 0Z" fill="{c}"/>
<circle cx="-43" cy="-56" r="5" fill="{c+}"/><circle cx="43" cy="-56" r="5" fill="{c}"/><circle cx="0" cy="-67" r="7" fill="{c2}"/><circle cx="-2" cy="-69" r="2" fill="{c2++}"/>
<path d="M0 -44L8 -33L0 -22L-8 -33Z" fill="{c2}"/><path d="M0 -44L8 -33L0 -22Z" fill="{c2-}"/>
<circle cx="-24" cy="-9" r="4" fill="{c3}"/><circle cx="0" cy="-7" r="4" fill="{c2}"/><circle cx="24" cy="-9" r="4" fill="{c3}"/><path d="M-37 -44L-33 -24" stroke="{c++}" stroke-width="3" stroke-linecap="round"/>
""", c="gold", c2="red", c3="blue")

prop("holy-book", 86, 104, """
<path d="M-38 -96H34C40 -96 42 -92 42 -88V-4H-32C-40 -4 -43 -8 -43 -14V-90Z" fill="{c-}"/>
<rect x="-34" y="-16" width="74" height="11" fill="#FFF6E0"/><path d="M-34 -12H40M-34 -8H40" stroke="#E3D3B0" stroke-width="1"/>
<path d="M-35 -104H36C40 -104 43 -101 43 -97V-16H-33C-38 -16 -41 -13 -43 -10V-96C-43 -101 -40 -104 -35 -104Z" fill="{c}"/>
<path d="M22 -104H36C40 -104 43 -101 43 -97V-16H6C24 -40 30 -76 22 -104Z" fill="{c-}"/><rect x="-43" y="-104" width="10" height="92" rx="5" fill="{c--}"/>
<path d="M-26 -97H35V-23H-26Z" fill="none" stroke="{c2}" stroke-width="3"/>
<path d="M4 -82L20 -76L27 -60L20 -44L4 -38L-12 -44L-19 -60L-12 -76Z" fill="{c2}"/><path d="M-9 -73H17V-47H-9Z" fill="{c2+}"/><path d="M4 -78L22 -60L4 -42L-14 -60Z" fill="{c2+}"/><circle cx="4" cy="-60" r="8" fill="{c}"/><circle cx="4" cy="-60" r="3" fill="{c2+}"/>
<path d="M-22 -93H-12L-22 -83ZM31 -93H21L31 -83ZM-22 -27H-12L-22 -37ZM31 -27H21L31 -37Z" fill="{c2}"/><path d="M20 -8V4L24 0L28 4V-8Z" transform="translate(0 -4)" fill="#E8596A"/>
""", c="forest", c2="gold", desc="muqaddas kitob, naqshli muqova")

prop("prayer-rug", 210, 132, """
<path d="M-102 -8L-105 0M-86 -8L-88 0M-70 -8L-72 0M-54 -8L-55 0M-36 -8L-37 0M-18 -8V0M0 -8V0M18 -8V0M36 -8L37 0M54 -8L55 0M70 -8L72 0M86 -8L88 0M102 -8L105 0M-76 -124L-74 -132M-50 -124L-49 -132M-25 -124V-132M0 -124V-132M25 -124V-132M50 -124L49 -132M76 -124L74 -132" stroke="{c2+}" stroke-width="4" stroke-linecap="round"/>
<path d="M-78 -125H78L104 -7H-104Z" fill="{c}"/><path d="M-70 -118H70L93 -14H-93Z" fill="{c2}"/><path d="M-65 -113H65L86 -19H-86Z" fill="{c-}"/>
<path d="M-60 -22L-52 -72C-48 -94 -16 -90 0 -108C16 -90 48 -94 52 -72L60 -22Z" fill="{c2}"/><path d="M-53 -26L-46 -70C-42 -86 -14 -84 0 -99C14 -84 42 -86 46 -70L53 -26Z" fill="{c3}"/>
<path d="M0 -97V-80" stroke="{c2}" stroke-width="2"/><path d="M-9 -80H9L13 -66C8 -56 -8 -56 -13 -66Z" fill="{c2}"/><path d="M-4 -76H4L5 -66H-5Z" fill="#FFF6E0"/>
<path d="M-30 -30C-18 -46 18 -46 30 -30Z" fill="{c}"/><circle cx="0" cy="-37" r="5" fill="{c2}"/>
<g fill="{c2+}"><path d="M-62 -100L-56 -106L-52 -100L-58 -94ZM62 -100L56 -106L52 -100L58 -94Z"/><circle cx="-70" cy="-60" r="3"/><circle cx="-75" cy="-40" r="3"/><circle cx="70" cy="-60" r="3"/><circle cx="75" cy="-40" r="3"/></g>
""", c="maroon", c2="gold", c3="teal", desc="polda yotgan joynamoz (yengil perspektiva)")

prop("candle-holder", 116, 158, """
<g fill="{c2}"><rect x="-50" y="-122" width="13" height="36" rx="3"/><rect x="37" y="-122" width="13" height="36" rx="3"/><rect x="-7" y="-134" width="14" height="38" rx="3"/></g>
<path d="M-42 -122H-37V-86H-42ZM45 -122H50V-86H45ZM2 -134H7V-96H2Z" fill="{c2-}"/>
<path d="M-43 -146C-34 -134 -36 -124 -43 -124C-51 -124 -52 -134 -43 -146ZM44 -146C53 -134 51 -124 44 -124C36 -124 35 -134 44 -146ZM0 -158C10 -145 8 -136 0 -136C-8 -136 -10 -145 0 -158Z" fill="#FFA24A"/>
<path d="M-43 -136C-39 -130 -40 -125 -43 -125C-47 -125 -47 -130 -43 -136ZM44 -136C48 -130 47 -125 44 -125C40 -125 40 -130 44 -136ZM0 -148C4 -142 4 -137 0 -137C-4 -137 -4 -142 0 -148Z" fill="#FFF1B8"/>
<path d="M-43 -82C-43 -52 -14 -62 0 -46C14 -62 44 -52 44 -82" stroke="{c}" stroke-width="7" fill="none"/>
<path d="M-5 -92H5L4 -26H-4Z" fill="{c}"/><circle cx="0" cy="-48" r="9" fill="{c+}"/><circle cx="0" cy="-72" r="7" fill="{c}"/>
<path d="M-56 -90H-30C-31 -78 -55 -78 -56 -90ZM31 -90H57C56 -78 32 -78 31 -90ZM-14 -100H14C13 -87 -13 -87 -14 -100Z" fill="{c+}"/>
<path d="M-7 -30H7C10 -14 32 -16 34 -6C34 1 -34 1 -34 -6C-32 -16 -10 -14 -7 -30Z" fill="{c}"/><path d="M3 -30H7C10 -14 32 -16 34 -6C34 0 18 0 8 0C16 -10 4 -16 3 -30Z" fill="{c-}"/>
""", hold=(0, -34), c="gold", c2="ivory", desc="uch shoxli shamdon")

prop("gravestone", 136, 158, """
<path d="M-46 -10V-104C-46 -172 46 -172 46 -104V-10Z" fill="{c}"/><path d="M12 -154C34 -150 46 -132 46 -104V-10H24C34 -60 34 -120 12 -154Z" fill="{c-}"/>
<path d="M-34 -24V-104C-34 -154 34 -154 34 -104V-24" fill="none" stroke="{c-}" stroke-width="4"/>
<g fill="{c--}"><circle cx="0" cy="-122" r="6"/><circle cx="9" cy="-115" r="6"/><circle cx="6" cy="-105" r="6"/><circle cx="-6" cy="-105" r="6"/><circle cx="-9" cy="-115" r="6"/></g><circle cx="0" cy="-112" r="4" fill="{c+}"/>
<path d="M-20 -78H20M-14 -64H14M-20 -50H8" stroke="{c--}" stroke-width="5" stroke-linecap="round"/><path d="M-38 -96C-38 -122 -30 -134 -18 -141" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<rect x="-58" y="-20" width="116" height="20" rx="5" fill="{c-}"/><rect x="-58" y="-20" width="116" height="7" rx="3" fill="{c+}"/>
<path d="M-68 0C-66 -12 -62 -16 -60 -18C-58 -12 -56 -12 -52 -24C-48 -10 -44 -10 -42 -12C-40 -8 -38 -4 -38 0ZM44 0C46 -10 48 -14 50 -16C52 -10 56 -14 60 -20C62 -10 66 -8 68 0Z" fill="#46AB79"/>
<path d="M20 -4L30 -26M26 -4L38 -20" stroke="#2F7D5B" stroke-width="3"/><circle cx="31" cy="-29" r="7" fill="{c2}"/><circle cx="41" cy="-22" r="6" fill="{c2+}"/><circle cx="31" cy="-29" r="3" fill="#FFD25E"/>
""", shadow=1, c="#A7A9C0", c2="pink")

prop("coffin", 260, 108, """
<path d="M-126 -56L-64 -42V0L-126 -16Z" fill="{c-}"/><path d="M-64 -42L122 -54V-16L-64 0Z" fill="{c}"/><path d="M-64 -14L122 -26V-16L-64 0Z" fill="{c-}"/>
<path d="M-126 -56L-114 -80L-60 -94L112 -76L122 -54L-64 -42Z" fill="{c+}"/><path d="M-130 -60L-116 -86L-60 -100L116 -81L128 -58L-64 -45Z" fill="{c}"/>
<path d="M-112 -63L-104 -78L-58 -89L104 -73L110 -62L-62 -54Z" fill="{c+}"/><path d="M-130 -60L-64 -45L128 -58V-52L-64 -39L-130 -54Z" fill="{c--}"/>
<g fill="none" stroke="{c2}" stroke-width="5" stroke-linecap="round"><path d="M-34 -30C-34 -18 -8 -20 -8 -31M46 -35C46 -23 72 -25 72 -36M-108 -40C-106 -28 -92 -26 -88 -35"/></g>
<path d="M-26 -74C-10 -90 34 -88 44 -70C30 -64 -10 -64 -26 -74Z" fill="#46AB79"/><g fill="{c3}"><circle cx="-10" cy="-79" r="9"/><circle cx="10" cy="-86" r="10"/><circle cx="29" cy="-79" r="9"/><circle cx="9" cy="-73" r="9"/></g><g fill="#FFD25E"><circle cx="-10" cy="-79" r="3"/><circle cx="10" cy="-86" r="3"/><circle cx="29" cy="-79" r="3"/><circle cx="9" cy="-73" r="3"/></g>
""", shadow=1, c="brown", c2="gold", c3="white")

prop("medal-military", 66, 108, """
<path d="M-21 -104H21V-62L0 -50L-21 -62Z" fill="{c2}"/><path d="M-12 -104H-4V-52L-12 -57ZM4 -104H12V-57L4 -52Z" fill="{c3}"/><path d="M12 -104H21V-62L12 -57Z" fill="{c2-}"/>
<rect x="-25" y="-108" width="50" height="9" rx="4" fill="{c-}"/><circle cx="0" cy="-54" r="6" fill="none" stroke="{c-}" stroke-width="4"/>
<polygon points="0,-16 4,-6 15,-5 7,2 9,13 0,7 -9,13 -7,2 -15,-5 -4,-6" transform="translate(0 -26) scale(2)" fill="{c}"/>
<path d="M0 -58L8 -38L30 -36L14 -22L18 0L0 -12Z" fill="{c-}"/><circle cx="0" cy="-27" r="12" fill="{c+}"/><circle cx="0" cy="-27" r="8" fill="{c2}"/><circle cx="-3" cy="-30" r="2" fill="{c2++}"/>
""", hold=(0, -100), c="gold", c2="red", c3="white")

prop("medal-ribbon", 92, 120, """
<path d="M-18 -50L-32 0L-18 -9L-6 2L4 -44Z" fill="{c-}"/><path d="M18 -50L32 0L18 -9L6 2L-4 -44Z" fill="{c--}"/>
<path d="M0 -112A10 10 0 0 1 19 -107A10 10 0 0 1 33 -93A10 10 0 0 1 38 -74A10 10 0 0 1 33 -55A10 10 0 0 1 19 -41A10 10 0 0 1 0 -36A10 10 0 0 1 -19 -41A10 10 0 0 1 -33 -55A10 10 0 0 1 -38 -74A10 10 0 0 1 -33 -93A10 10 0 0 1 -19 -107A10 10 0 0 1 0 -112Z" fill="{c}"/>
<circle cx="0" cy="-74" r="28" fill="{c-}"/><circle cx="0" cy="-74" r="23" fill="{c2}"/><path d="M10 -95A23 23 0 0 1 -8 -52C12 -58 20 -78 10 -95Z" fill="{c2-}"/>
<polygon points="0,-16 4,-6 15,-5 7,2 9,13 0,7 -9,13 -7,2 -15,-5 -4,-6" transform="translate(0 -73)" fill="#FFFFFF"/>
""", c="blue", c2="gold", desc="g'olib rozetkasi")

prop("soldier-helmet", 120, 80, """
<path d="M-40 -22C-38 -6 -16 0 -4 0C10 0 26 -8 34 -20" stroke="{c--}" stroke-width="5" fill="none"/><rect x="-14" y="-6" width="20" height="7" rx="3" fill="#35314F"/>
<path d="M-52 -24C-54 -64 -28 -80 2 -80C34 -80 52 -56 54 -28L60 -20C60 -13 44 -16 22 -16H-46C-58 -16 -60 -22 -52 -24Z" fill="{c}"/>
<path d="M20 -78C40 -71 53 -52 54 -28L60 -20C60 -13 44 -16 22 -16H8C34 -30 38 -58 20 -78Z" fill="{c-}"/>
<path d="M-34 -52C-26 -64 -10 -60 -8 -50C-14 -42 -30 -40 -34 -52ZM6 -38C14 -46 28 -42 28 -34C22 -26 8 -28 6 -38Z" fill="{c-}"/><path d="M2 -70C12 -74 24 -66 22 -58C14 -54 2 -58 2 -70ZM-44 -30C-38 -36 -26 -34 -26 -28C-30 -24 -42 -24 -44 -30Z" fill="{c+}"/><path d="M36 -56C42 -58 46 -50 44 -44C38 -44 34 -50 36 -56Z" fill="{c--}"/>
<path d="M-53 -25C-20 -20 24 -20 55 -27L60 -20C60 -13 44 -16 22 -16H-46C-58 -16 -60 -22 -53 -25Z" fill="{c--}"/><path d="M-42 -50C-38 -62 -28 -69 -16 -72" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="olive")

prop("sandbag-wall", 320, 122, """
<g fill="{c-}"><rect x="-80" y="-122" width="82" height="42" rx="13"/><rect x="0" y="-118" width="80" height="40" rx="13"/><rect x="-122" y="-82" width="84" height="44" rx="13"/><rect x="-40" y="-82" width="82" height="44" rx="13"/><rect x="40" y="-80" width="84" height="42" rx="13"/><rect x="-160" y="-42" width="82" height="42" rx="13"/><rect x="-80" y="-42" width="82" height="42" rx="13"/><rect x="0" y="-42" width="82" height="42" rx="13"/><rect x="80" y="-42" width="80" height="42" rx="13"/></g>
<g fill="{c}"><rect x="-80" y="-122" width="80" height="33" rx="12"/><rect x="-40" y="-82" width="80" height="34" rx="12"/><rect x="40" y="-80" width="80" height="32" rx="12"/><rect x="-160" y="-42" width="80" height="33" rx="12"/><rect x="0" y="-42" width="80" height="33" rx="12"/></g>
<g fill="{c+}"><rect x="0" y="-118" width="77" height="30" rx="12"/><rect x="-122" y="-82" width="82" height="34" rx="12"/><rect x="-80" y="-42" width="79" height="33" rx="12"/><rect x="80" y="-42" width="77" height="33" rx="12"/></g>
<path d="M-66 -114V-92M66 -110V-88M-108 -74V-50M28 -74V-50M54 -72V-48M-146 -34V-10M-66 -34V-10M68 -34V-10M94 -34V-10" stroke="{c--}" stroke-width="3" stroke-dasharray="5 4"/>
<path d="M-52 -110H-26M16 -106H38M-94 -70H-66M-26 -70H0M-132 -30H-106M14 -30H40M108 -30H132" stroke="{c++}" stroke-width="4" stroke-linecap="round" opacity=".7"/>
""", shadow=1, c="tan")

prop("catapult", 310, 214, """
<path d="M54 -178L128 -52" stroke="{c-}" stroke-width="13"/><path d="M-104 -52L-76 -126" stroke="{c--}" stroke-width="3"/>
<rect x="40" y="-180" width="20" height="132" rx="4" fill="{c}"/><rect x="51" y="-180" width="9" height="132" rx="4" fill="{c-}"/>
<path d="M38 -60L-112 -150" stroke="{c-}" stroke-width="17" stroke-linecap="round"/><path d="M36 -64L-112 -153" stroke="{c+}" stroke-width="5" stroke-linecap="round"/>
<path d="M-146 -196A25 25 0 0 1 -102 -190A24 24 0 0 1 -104 -164H-144A25 25 0 0 1 -146 -196Z" fill="{c3}"/><path d="M-112 -204A25 25 0 0 1 -104 -164H-126C-108 -172 -104 -190 -112 -204Z" fill="{c3-}"/><ellipse cx="-134" cy="-194" rx="7" ry="4" fill="{c3+}" transform="rotate(-30 -134 -194)"/>
<path d="M-155 -174L-88 -168C-88 -140 -104 -134 -118 -136C-136 -138 -154 -148 -155 -174Z" fill="{c2}"/><path d="M-155 -174L-88 -168L-89 -160L-154 -166Z" fill="{c2+}"/>
<rect x="26" y="-190" width="46" height="24" rx="10" fill="{c2}"/><path d="M36 -188V-168M48 -188V-168M60 -188V-168" stroke="{c2-}" stroke-width="3"/>
<rect x="-140" y="-62" width="284" height="20" rx="6" fill="{c}"/><rect x="-140" y="-50" width="284" height="8" rx="4" fill="{c-}"/>
<circle cx="-104" cy="-56" r="12" fill="{c2}"/><circle cx="-104" cy="-56" r="5" fill="{c--}"/><circle cx="38" cy="-60" r="10" fill="{c--}"/><circle cx="38" cy="-60" r="4" fill="#CFD2E0"/>
<g fill="{c--}"><circle cx="-88" cy="-30" r="30"/><circle cx="92" cy="-30" r="30"/></g><g fill="{c+}"><circle cx="-88" cy="-30" r="22"/><circle cx="92" cy="-30" r="22"/></g>
<path d="M-88 -52V-8M-110 -30H-66M-104 -46L-72 -14M-72 -46L-104 -14M92 -52V-8M70 -30H114M76 -46L108 -14M108 -46L76 -14" stroke="{c-}" stroke-width="5"/><g fill="{c--}"><circle cx="-88" cy="-30" r="8"/><circle cx="92" cy="-30" r="8"/></g>
""", shadow=1, c="#A8714B", c2="tan", c3="grey")

prop("castle-wall", 500, 330, """
<path d="M-164 -196V-232H-128V-208H-104V-232H-64V-208H-40V-232H0V-208H24V-232H64V-208H88V-232H128V-208H164V0H-164Z" fill="{c}"/>
<rect x="-164" y="-196" width="328" height="12" fill="{c-}"/><path d="M-150 -14H150V0H-150Z" fill="{c-}"/>
<g fill="{c-}"><rect x="-120" y="-160" width="40" height="17" rx="4"/><rect x="-74" y="-160" width="26" height="17" rx="4"/><rect x="56" y="-132" width="42" height="17" rx="4"/><rect x="10" y="-60" width="36" height="17" rx="4"/><rect x="-104" y="-82" width="32" height="17" rx="4"/><rect x="78" y="-46" width="30" height="17" rx="4"/></g>
<g fill="{c+}"><rect x="-96" y="-138" width="34" height="17" rx="4"/><rect x="30" y="-154" width="32" height="17" rx="4"/><rect x="-66" y="-82" width="40" height="17" rx="4"/><rect x="52" y="-60" width="22" height="17" rx="4"/><rect x="-20" y="-112" width="30" height="17" rx="4"/><rect x="-130" y="-40" width="30" height="17" rx="4"/></g>
<path d="M-240 -270V-322H-214V-300H-196V-322H-168V-300H-150V-322H-122V-270H-132V0H-230V-270Z" fill="{c}"/><path d="M-146 -270H-122V-322H-150V-300H-160V0H-132V-270Z" fill="{c-}"/><path d="M-240 -278H-122V-266L-132 -256H-230L-240 -266Z" fill="{c--}"/>
<path d="M122 -270V-322H148V-300H166V-322H194V-300H212V-322H240V-270H230V0H132V-270Z" fill="{c}"/><path d="M216 -270H240V-322H212V-300H202V0H230V-270Z" fill="{c-}"/><path d="M122 -278H240V-266L230 -256H132L122 -266Z" fill="{c--}"/>
<path d="M-192 -160V-190C-192 -206 -170 -206 -170 -190V-160ZM170 -160V-190C170 -206 192 -206 192 -190V-160Z" fill="#4A4763"/>
<g fill="{c+}"><rect x="-218" y="-236" width="32" height="16" rx="4"/><rect x="-214" y="-122" width="30" height="16" rx="4"/><rect x="-222" y="-60" width="36" height="16" rx="4"/><rect x="144" y="-228" width="30" height="16" rx="4"/><rect x="146" y="-104" width="36" height="16" rx="4"/><rect x="142" y="-36" width="28" height="16" rx="4"/></g>
<path d="M-250 0C-246 -16 -240 -16 -236 -14C-230 -24 -222 -18 -218 0ZM216 0C220 -18 228 -20 234 -12C240 -18 248 -12 250 0Z" fill="#46AB79"/>
""", shadow=1, c="#C4B7A6", desc="ikki minorali qal'a devori")

prop("drawbridge", 440, 360, """
<path d="M-216 -14C-216 -46 216 -46 216 -14C216 4 -216 4 -216 -14Z" fill="#7FC4EE"/><path d="M-190 -14H-140M130 -8H186M-176 -4H-150M150 -22H196" stroke="#D3EEFC" stroke-width="4" stroke-linecap="round"/>
<path d="M-96 -254V-282H-66V-262H-42V-282H-14V-262H14V-282H42V-262H66V-282H96V-254V-44H-96Z" fill="{c}"/><rect x="-96" y="-250" width="192" height="10" fill="{c-}"/>
<path d="M-70 -44V-148C-70 -226 70 -226 70 -148V-44Z" fill="{c--}"/><path d="M-58 -44V-146C-58 -210 58 -210 58 -146V-44Z" fill="#3B3557"/>
<path d="M-40 -170V-194M-20 -170V-202M0 -170V-204M20 -170V-202M40 -170V-194M-54 -176H54" stroke="#8E90AB" stroke-width="6"/>
<path d="M-184 -296V-346H-162V-326H-144V-346H-120V-326H-102V-346H-80V-296H-90V-40H-174V-296Z" fill="{c+}"/><path d="M-104 -296H-80V-346H-102V-326H-112V-40H-90V-296Z" fill="{c}"/><path d="M-184 -302H-80V-290L-90 -280H-174L-184 -290Z" fill="{c-}"/>
<path d="M80 -296V-346H102V-326H120V-346H144V-326H162V-346H184V-296H174V-40H90V-296Z" fill="{c}"/><path d="M160 -296H184V-346H162V-326H152V-40H174V-296Z" fill="{c-}"/><path d="M80 -302H184V-290L174 -280H90L80 -290Z" fill="{c--}"/>
<path d="M-146 -196V-224C-146 -238 -126 -238 -126 -224V-196ZM126 -196V-224C126 -238 146 -238 146 -224V-196Z" fill="#4A4763"/>
<g fill="{c-}"><rect x="-164" y="-160" width="30" height="15" rx="4"/><rect x="-150" y="-96" width="32" height="15" rx="4"/><rect x="108" y="-140" width="30" height="15" rx="4"/><rect x="114" y="-84" width="32" height="15" rx="4"/></g>
<path d="M-58 -50H58L104 -10H-104Z" fill="{c2}"/><path d="M-104 -10H104V0H-104Z" fill="{c2--}"/><path d="M-35 -50L-62 -10M-12 -50L-21 -10M12 -50L21 -10M35 -50L62 -10" stroke="{c2-}" stroke-width="4"/><path d="M-72 -38H72L77 -33H-77Z" fill="{c2--}"/>
<path d="M-84 -168L-98 -16M84 -168L98 -16" stroke="#5D5A7A" stroke-width="6" stroke-dasharray="9 4"/><circle cx="-84" cy="-170" r="7" fill="#5D5A7A"/><circle cx="84" cy="-170" r="7" fill="#5D5A7A"/>
""", shadow=1, c="#C4B7A6", c2="brown", desc="tushirilgan ko'prikli qal'a darvozasi")

# --- bayroq, tinchlik, matbuot, tadbirlar ------------------------------------------------------------------------

prop("flag-pole", 180, 336, """
<path d="M-92 0C-92 -12 -84 -14 -76 -14H-56C-48 -14 -40 -12 -40 0Z" fill="#8E90AB"/><rect x="-71" y="-322" width="10" height="312" rx="4" fill="#CFD2E0"/><rect x="-65" y="-322" width="4" height="312" rx="2" fill="#A9A9BD"/>
<circle cx="-66" cy="-327" r="9" fill="#F2B632"/><circle cx="-69" cy="-330" r="3" fill="#FFE9AE"/>
<path d="M-61 -312C-30 -330 -4 -296 28 -308C50 -316 72 -310 90 -304C82 -276 82 -246 90 -212C70 -220 50 -224 28 -216C-4 -204 -30 -238 -61 -220Z" fill="{c}"/>
<path d="M-28 -317C-10 -312 6 -302 28 -308C24 -278 24 -246 28 -216C6 -208 -10 -220 -28 -225C-22 -256 -22 -286 -28 -317Z" fill="{c-}"/><path d="M62 -312C72 -311 82 -308 90 -304C82 -276 82 -246 90 -212C82 -215 72 -219 62 -219C56 -250 56 -280 62 -312Z" fill="{c-}"/>
<path d="M-54 -306C-48 -309 -42 -310 -36 -309" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", hold=(-66, -120), shadow=1, c="red", desc="hilpirayotgan bir rangli bayroq")

prop("uzbek-flag", 236, 300, """
<rect x="-116" y="-292" width="10" height="292" rx="5" fill="#CFD2E0"/><rect x="-110" y="-292" width="4" height="292" rx="2" fill="#A9A9BD"/><circle cx="-111" cy="-293" r="7" fill="#F2B632"/>
<path d="M-106 -284c36 -18 72 14 108 2c36 -12 72 8 108 -4v118c-36 12 -72 -8 -108 4c-36 12 -72 -20 -108 -2z" fill="#D8434F"/>
<path d="M-106 -284c36 -18 72 14 108 2c36 -12 72 8 108 -4v37c-36 12 -72 -8 -108 4c-36 12 -72 -20 -108 -2z" fill="#1E9FC4"/>
<path d="M-106 -243c36 -18 72 14 108 2c36 -12 72 8 108 -4v36c-36 12 -72 -8 -108 4c-36 12 -72 -20 -108 -2z" fill="#FFFFFF"/>
<path d="M-106 -203c36 -18 72 14 108 2c36 -12 72 8 108 -4v37c-36 12 -72 -8 -108 4c-36 12 -72 -20 -108 -2z" fill="#35B45A"/>
<path d="M-76 -281A12 12 0 1 0 -76 -259A14 14 0 0 1 -76 -281Z" fill="#FFFFFF"/>
<path d="M-36 -284l1.4 3h3l-2.4 2l1 3l-3 -2l-3 2l1 -3l-2.4 -2h3zM-22 -283l1.4 3h3l-2.4 2l1 3l-3 -2l-3 2l1 -3l-2.4 -2h3zM-8 -282l1.4 3h3l-2.4 2l1 3l-3 -2l-3 2l1 -3l-2.4 -2h3zM-50 -275l1.4 3h3l-2.4 2l1 3l-3 -2l-3 2l1 -3l-2.4 -2h3zM-36 -274l1.4 3h3l-2.4 2l1 3l-3 -2l-3 2l1 -3l-2.4 -2h3zM-22 -273l1.4 3h3l-2.4 2l1 3l-3 -2l-3 2l1 -3l-2.4 -2h3zM-8 -272l1.4 3h3l-2.4 2l1 3l-3 -2l-3 2l1 -3l-2.4 -2h3zM-64 -266l1.4 3h3l-2.4 2l1 3l-3 -2l-3 2l1 -3l-2.4 -2h3zM-50 -265l1.4 3h3l-2.4 2l1 3l-3 -2l-3 2l1 -3l-2.4 -2h3zM-36 -264l1.4 3h3l-2.4 2l1 3l-3 -2l-3 2l1 -3l-2.4 -2h3zM-22 -263l1.4 3h3l-2.4 2l1 3l-3 -2l-3 2l1 -3l-2.4 -2h3zM-8 -262l1.4 3h3l-2.4 2l1 3l-3 -2l-3 2l1 -3l-2.4 -2h3z" transform="translate(0 7)" fill="#FFFFFF"/>
<path d="M-60 -286C-40 -282 -20 -279 2 -282V-164C-20 -160 -40 -168 -60 -172C-54 -210 -54 -250 -60 -286Z" fill="#2B1F5C" opacity=".05"/><path d="M62 -284C80 -282 96 -282 110 -286V-168C96 -164 80 -164 62 -168C56 -206 56 -246 62 -284Z" fill="#2B1F5C" opacity=".07"/>
""", hold=(-111, -60), c="blue", desc="O'zbekiston bayrog'i tayoqda; ranglari o'zgarmaydi")

prop("peace-dove", 160, 112, """
<g transform="translate(5 0)"><path d="M-6 -56C-22 -72 -24 -96 -8 -112C-4 -104 4 -104 8 -96C16 -94 18 -86 18 -80C26 -76 26 -62 22 -52Z" fill="{c-}"/>
<path d="M-60 -52C-58 -66 -38 -72 -28 -60C-18 -50 10 -48 34 -36L72 -42L62 -30L70 -20L54 -20C40 -10 18 -6 0 -10C-28 -14 -46 -30 -50 -44Z" fill="{c}"/>
<path d="M-50 -44C-30 -26 0 -22 34 -28L54 -20C40 -10 18 -6 0 -10C-28 -14 -46 -30 -50 -44Z" fill="{c-}"/>
<path d="M-16 -34C-16 -62 14 -86 62 -90C60 -82 54 -78 50 -76C52 -68 44 -64 38 -63C38 -55 32 -51 25 -50C22 -32 -4 -18 -16 -34Z" fill="{c-}"/>
<path d="M-17 -39C-16 -66 14 -90 62 -93C60 -85 54 -81 50 -79C50 -72 42 -68 36 -67C36 -59 30 -55 22 -54C18 -38 -6 -24 -17 -39Z" fill="{c}"/>
<path d="M-60 -52L-72 -47L-58 -43Z" fill="#FFA24A"/><circle cx="-46" cy="-55" r="3" fill="#35314F"/>
<path d="M-70 -48C-74 -38 -68 -26 -58 -18" stroke="{c2-}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-71 -42C-80 -46 -84 -40 -84 -34C-76 -32 -72 -36 -71 -42ZM-69 -34C-60 -38 -56 -34 -54 -29C-60 -26 -66 -28 -69 -34ZM-67 -29C-76 -30 -79 -24 -78 -18C-70 -18 -66 -22 -67 -29ZM-59 -19C-51 -23 -46 -17 -46 -11C-52 -9 -58 -12 -59 -19Z" fill="{c2}"/></g>
""", c="white", c2="green", desc="tumshug'ida zaytun novdasi; chapga uchmoqda")

prop("olive-branch", 130, 74, """
<path d="M-62 -8C-30 -12 20 -30 54 -58" stroke="#8A6A45" stroke-width="5" stroke-linecap="round" fill="none"/>
<g fill="{c-}"><path d="M-40 -11C-36 -30 -24 -38 -10 -38C-12 -24 -22 -12 -40 -11ZM-10 -20C-8 -40 4 -50 18 -52C18 -36 8 -22 -10 -20ZM18 -35C16 -52 26 -66 40 -70C44 -54 36 -40 18 -35ZM52 -56C50 -66 56 -74 65 -74C66 -64 62 -56 52 -56Z"/></g>
<g fill="{c}"><path d="M-46 -10C-30 -14 -16 -8 -8 4C-24 8 -40 4 -46 -10ZM-14 -17C2 -24 18 -20 28 -10C14 0 -6 -2 -14 -17ZM16 -33C30 -42 46 -40 56 -32C46 -20 26 -18 16 -33Z"/></g>
<path d="M-40 -8C-30 -5 -20 -3 -12 1M-8 -16C2 -14 12 -14 22 -11M22 -33C32 -34 42 -33 50 -31" stroke="{c+}" stroke-width="2" stroke-linecap="round" fill="none"/>
<path d="M-26 -14L-30 -26M36 -44L46 -48" stroke="#8A6A45" stroke-width="2"/><ellipse cx="-46" cy="-24" rx="8" ry="10" fill="{c2}" transform="rotate(-20 -46 -24)"/><ellipse cx="50" cy="-45" rx="7" ry="9" fill="{c2}" transform="rotate(50 50 -45)"/><ellipse cx="-49" cy="-27" rx="2" ry="4" fill="{c2++}"/>
""", hold=(-56, -9), c="#7FA05A", c2="#5E6E3A")

prop("globe-hands", 160, 158, """
<circle cx="0" cy="-104" r="50" fill="{c}"/><path d="M18 -151A50 50 0 0 1 -18 -57C22 -62 40 -114 18 -151Z" fill="{c-}"/>
<path d="M-42 -126C-34 -146 -12 -152 2 -148C4 -140 -8 -138 -6 -130C-4 -122 -18 -122 -18 -112C-18 -104 -28 -104 -28 -96C-28 -88 -38 -90 -46 -96C-50 -106 -48 -118 -42 -126ZM8 -124C18 -132 34 -130 42 -122C50 -110 50 -94 44 -84C36 -84 34 -92 26 -92C16 -92 6 -100 8 -108C2 -114 4 -120 8 -124ZM-14 -86C-4 -90 8 -84 10 -76C8 -66 2 -58 -4 -56C-14 -62 -20 -78 -14 -86Z" fill="{c2}"/>
<path d="M-40 -122C-34 -136 -22 -144 -10 -146" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-12 0V-22C-2 -30 -2 -42 -14 -46C-34 -50 -48 -60 -56 -84C-60 -94 -72 -92 -73 -80C-76 -48 -58 -28 -44 -18V0Z" fill="{c3}"/><path d="M-12 0V-22C-2 -30 -2 -42 -14 -46C-18 -34 -30 -26 -30 0Z" fill="{c3-}"/>
<path d="M12 0V-22C2 -30 2 -42 14 -46C34 -50 48 -60 56 -84C60 -94 72 -92 73 -80C76 -48 58 -28 44 -18V0Z" fill="{c3}"/><path d="M44 0V-18C58 -28 76 -48 73 -80C66 -50 40 -34 32 -16V0Z" fill="{c3-}"/>
<path d="M-62 -72C-56 -54 -44 -42 -30 -36M62 -72C56 -54 44 -42 30 -36" stroke="{c3-}" stroke-width="3" stroke-linecap="round" fill="none"/>
<rect x="-50" y="-12" width="44" height="12" rx="4" fill="{c2-}"/><rect x="6" y="-12" width="44" height="12" rx="4" fill="{c2-}"/>
""", c="sky", c2="green", c3="#F0BE98", desc="Yerni asrayotgan qo'llar; c3 — teri rangi")

prop("podium-mics", 180, 214, """
<path d="M-26 -160C-34 -176 -36 -184 -38 -192M0 -160V-196M26 -160C34 -176 36 -184 38 -192" stroke="#6E6B8E" stroke-width="5" fill="none"/>
<g fill="#4A4763"><rect x="-49" y="-206" width="18" height="28" rx="9" transform="rotate(-12 -40 -192)"/><rect x="-9" y="-214" width="18" height="30" rx="9"/><rect x="31" y="-206" width="18" height="28" rx="9" transform="rotate(12 40 -192)"/></g>
<path d="M-48 -186L-31 -190L-29 -182L-46 -178Z" fill="{c3}"/><rect x="-9" y="-196" width="18" height="8" fill="#FFD25E"/><path d="M48 -186L31 -190L29 -182L46 -178Z" fill="#5BC0A0"/>
<path d="M-56 -132H56L46 -14H-46Z" fill="{c}"/><path d="M26 -132H56L46 -14H12C24 -50 28 -90 26 -132Z" fill="{c-}"/>
<path d="M-40 -120H40L33 -28H-33Z" fill="{c+}" opacity=".5"/>
<circle cx="0" cy="-76" r="24" fill="{c2}"/><path d="M8 -99A24 24 0 0 1 -4 -52C12 -58 16 -82 8 -99Z" fill="{c2-}"/><polygon points="0,-16 4,-6 15,-5 7,2 9,13 0,7 -9,13 -7,2 -15,-5 -4,-6" transform="translate(0 -75)" fill="#FFFFFF"/>
<path d="M-76 -160H76L88 -134C88 -128 86 -126 80 -126H-80C-86 -126 -88 -128 -88 -134Z" fill="{c+}"/><path d="M-88 -136H88C88 -128 86 -124 80 -124H-80C-86 -124 -88 -128 -88 -136Z" fill="{c-}"/>
<path d="M-34 -154H34L40 -141H-40Z" fill="#FFFFFF"/><path d="M-24 -150H16M-26 -145H24" stroke="#B9B8CC" stroke-width="2"/>
<rect x="-58" y="-16" width="116" height="16" rx="5" fill="{c-}"/><rect x="-58" y="-16" width="116" height="5" rx="2" fill="{c}"/>
""", shadow=1, c="brown", c2="gold", c3="red", desc="minbar, notiq orqasida turadi; usti y=-155")

prop("tv-news-desk", 430, 158, """
<path d="M-186 -110H186L160 -8H-160Z" fill="{c}"/><path d="M96 -110H186L160 -8H62C88 -40 98 -76 96 -110Z" fill="{c-}"/>
<path d="M-128 -98H128L112 -20H-112Z" fill="{c2}"/><path d="M-128 -98H-60L-84 -20H-112Z" fill="{c2+}" opacity=".5"/>
<circle cx="0" cy="-59" r="30" fill="{c}"/><g fill="none" stroke="{c2+}" stroke-width="3"><circle cx="0" cy="-59" r="30"/><ellipse cx="0" cy="-59" rx="13" ry="30"/><path d="M-30 -59H30M-26 -74H26M-26 -44H26"/></g>
<path d="M-92 -66H-50M-88 -50H-56M50 -66H92M56 -50H88" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity=".75"/>
<path d="M-174 -14H174L170 0H-170Z" fill="{c--}"/><path d="M-166 -18H166" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>
<path d="M-215 -118C-215 -128 -206 -130 -196 -130H196C206 -130 215 -128 215 -118C215 -108 204 -106 194 -106H-194C-204 -106 -215 -108 -215 -118Z" fill="#FFFFFF"/><path d="M-214 -114C-206 -108 206 -108 214 -114C212 -108 204 -106 194 -106H-194C-204 -106 -212 -108 -214 -114Z" fill="{c3}"/>
<path d="M-126 -156H-72L-66 -130H-120Z" fill="#8E90AB"/><path d="M-120 -130H-60V-126H-120Z" fill="#6E6B8E"/><circle cx="-97" cy="-143" r="4" fill="#CFD2E0"/>
<path d="M66 -134L118 -138L124 -130H72Z" fill="#E4E3EE"/><path d="M62 -137L112 -141L118 -133H68Z" fill="#FFFFFF"/><path d="M150 -148H168L166 -128H152Z" fill="{c3}"/><path d="M167 -144C176 -145 176 -134 166 -135" stroke="{c3}" stroke-width="3" fill="none"/>
""", shadow=1, c="navy", c2="blue", c3="red", desc="yangiliklar studiyasi stoli, boshlovchi orqasida o'tiradi; usti y=-128")

prop("press-camera", 116, 122, """
<path d="M-54 -58C-62 -20 -40 0 0 0C40 0 62 -20 54 -58" stroke="{c2}" stroke-width="6" fill="none"/>
<rect x="-24" y="-122" width="48" height="34" rx="6" fill="{c}"/><rect x="-19" y="-117" width="38" height="20" rx="4" fill="#FFF6D8"/><path d="M-10 -117H2L-8 -97H-19V-100Z" fill="#FFFFFF"/><rect x="-10" y="-90" width="20" height="10" fill="{c--}"/>
<path d="M-26 -72L-18 -86H18L26 -72Z" fill="{c+}"/><rect x="-54" y="-76" width="108" height="62" rx="12" fill="{c}"/><path d="M36 -76H42C50 -76 54 -72 54 -64V-26C54 -18 50 -14 42 -14H22C38 -32 42 -56 36 -76Z" fill="{c-}"/>
<rect x="-52" y="-82" width="20" height="10" rx="4" fill="{c2}"/><path d="M-54 -58H-36V-18H-42C-50 -18 -54 -22 -54 -26Z" fill="{c+}"/>
<circle cx="4" cy="-45" r="29" fill="{c--}"/><circle cx="4" cy="-45" r="23" fill="#8E90AB"/><circle cx="4" cy="-45" r="18" fill="#2C2844"/><circle cx="4" cy="-45" r="11" fill="#5B6FC4"/><circle cx="-2" cy="-51" r="5" fill="#CFE0FF"/><circle cx="44" cy="-66" r="4" fill="{c2}"/>
""", hold=(0, -40), c="charcoal", c2="red", desc="jurnalist kamerasi, chaqnog'i va tasmasi bilan")

prop("queue-rope", 290, 122, """
<path d="M-126 -96C-112 -44 -14 -44 0 -96C14 -44 112 -44 126 -96" stroke="{c-}" stroke-width="13" fill="none"/><path d="M-126 -99C-112 -49 -14 -49 0 -99C14 -49 112 -49 126 -99" stroke="{c}" stroke-width="8" fill="none"/>
<g fill="{c2}"><rect x="-131" y="-108" width="10" height="100"/><rect x="-5" y="-108" width="10" height="100"/><rect x="121" y="-108" width="10" height="100"/></g><g fill="{c2-}"><rect x="-125" y="-108" width="4" height="100"/><rect x="1" y="-108" width="4" height="100"/><rect x="127" y="-108" width="4" height="100"/></g>
<g fill="{c2+}"><circle cx="-126" cy="-113" r="9"/><circle cx="0" cy="-113" r="9"/><circle cx="126" cy="-113" r="9"/></g>
<g fill="{c2-}"><rect x="-134" y="-103" width="16" height="9" rx="3"/><rect x="-8" y="-103" width="16" height="9" rx="3"/><rect x="118" y="-103" width="16" height="9" rx="3"/></g>
<path d="M-145 0C-145 -14 -107 -14 -107 0ZM-19 0C-19 -14 19 -14 19 0ZM107 0C107 -14 145 -14 145 0Z" fill="{c2}"/>
""", shadow=1, c="red", c2="gold")

prop("red-carpet", 460, 170, """
<path d="M-108 -170H108V-150H-108Z" fill="#E7E6F1"/><path d="M-120 -150H120V-128H-120Z" fill="#DAD9E8"/><path d="M-132 -128H132V-104H-132Z" fill="#CBCADD"/>
<path d="M-108 -156H108V-150H-108ZM-120 -134H120V-128H-120ZM-132 -110H132V-104H-132Z" fill="#B4B3CC"/>
<path d="M-60 -170H60V-150H-60ZM-64 -150H64V-128H-64ZM-68 -128H68V-104H-68Z" fill="{c}"/><path d="M-60 -156H60V-150H-60ZM-64 -134H64V-128H-64ZM-68 -110H68V-104H-68Z" fill="{c--}"/>
<path d="M-68 -104H68L230 0H-230Z" fill="{c}"/><path d="M-68 -104H-58L-206 0H-230ZM68 -104H58L206 0H230Z" fill="{c2}"/>
<path d="M22 -104H54L196 0H100Z" fill="{c-}"/><path d="M-40 -104H-26L-94 0H-140Z" fill="{c+}" opacity=".45"/>
""", shadow=1, c="red", c2="gold", desc="zinapoyali qizil gilam; odam ustida turadi")

prop("turnstile", 200, 146, """
<path d="M2 -84L-44 -28" stroke="{c-}" stroke-width="11" stroke-linecap="round"/><path d="M2 -84L-14 -20" stroke="{c-}" stroke-width="11" stroke-linecap="round"/>
<path d="M4 -86H-94" stroke="{c}" stroke-width="12" stroke-linecap="round"/><path d="M4 -89H-92" stroke="{c++}" stroke-width="4" stroke-linecap="round"/>
<path d="M22 -138H82C92 -138 98 -132 98 -124V0H16V-132C16 -136 18 -138 22 -138Z" fill="{c2}"/><path d="M76 -138H82C92 -138 98 -132 98 -124V0H60C76 -40 82 -90 76 -138Z" fill="{c2-}"/>
<path d="M16 -146H84C94 -146 100 -140 100 -132V-126H8V-138C8 -142 10 -146 16 -146Z" fill="{c+}"/><rect x="8" y="-130" width="92" height="6" fill="{c-}"/>
<circle cx="8" cy="-86" r="16" fill="{c-}"/><circle cx="8" cy="-86" r="9" fill="{c+}"/>
<rect x="34" y="-112" width="38" height="28" rx="5" fill="#35314F"/><path d="M42 -98H58M52 -105L60 -98L52 -91" stroke="#6BE39B" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="34" y="-70" width="38" height="8" rx="4" fill="{c2--}"/><rect x="34" y="-54" width="38" height="8" rx="4" fill="{c2--}"/><rect x="8" y="-10" width="92" height="10" rx="3" fill="{c2--}"/>
""", shadow=1, c="silver", c2="#7C86B8")

prop("id-gate", 300, 156, """
<path d="M-104 -108L-8 -98V-34L-104 -24Z" fill="{c3}" opacity=".6"/><path d="M104 -108L8 -98V-34L104 -24Z" fill="{c3}" opacity=".6"/><path d="M-78 -105L-60 -103L-84 -26L-102 -24ZM60 -103L46 -102L22 -32L36 -31Z" fill="#FFFFFF" opacity=".5"/>
<path d="M-148 -124C-148 -132 -144 -136 -136 -136H-112C-104 -136 -100 -132 -100 -124V0H-148Z" fill="{c}"/><path d="M-114 -136H-112C-104 -136 -100 -132 -100 -124V0H-120C-110 -40 -108 -90 -114 -136Z" fill="{c-}"/>
<path d="M148 -124C148 -132 144 -136 136 -136H112C104 -136 100 -132 100 -124V0H148Z" fill="{c}"/><path d="M134 -136H136C144 -136 148 -132 148 -124V0H126C136 -40 138 -90 134 -136Z" fill="{c-}"/>
<rect x="-140" y="-100" width="32" height="62" rx="5" fill="{c--}"/><rect x="108" y="-100" width="32" height="62" rx="5" fill="{c--}"/><path d="M-124 -88V-52M124 -88V-52" stroke="#6BE39B" stroke-width="6" stroke-linecap="round"/>
<rect x="-150" y="-8" width="52" height="8" rx="3" fill="{c--}"/><rect x="98" y="-8" width="52" height="8" rx="3" fill="{c--}"/>
<path d="M104 -136L110 -150H138L144 -136Z" fill="#35314F"/><path d="M114 -143H134" stroke="#6BE39B" stroke-width="4" stroke-linecap="round"/>
<g transform="rotate(-10 82 -140)"><rect x="56" y="-152" width="42" height="28" rx="4" fill="#FFFFFF"/><rect x="56" y="-152" width="42" height="7" rx="3" fill="{c2}"/><circle cx="67" cy="-137" r="4" fill="#F0BE98"/><path d="M61 -127C61 -134 73 -134 73 -127Z" fill="{c2}"/><path d="M79 -138H92M79 -131H89" stroke="#A9A9BD" stroke-width="3" stroke-linecap="round"/></g>
""", shadow=1, c="silver", c2="blue", c3="sky", desc="hujjat/karta bilan o'tiladigan darvoza")

prop("donation-box", 124, 160, """
<circle cx="4" cy="-144" r="16" fill="#F2B632"/><circle cx="4" cy="-144" r="10" fill="#FFD98A"/><path d="M4 -138L-2 -145C-4 -149 2 -152 4 -148C6 -152 12 -149 10 -145Z" fill="#D99A1E"/>
<path d="M-54 -102L-42 -118H42L54 -102Z" fill="{c+}"/><path d="M-22 -112H26L28 -107H-24Z" fill="#35314F"/>
<rect x="-54" y="-104" width="108" height="104" rx="8" fill="{c}"/><path d="M30 -104H46C52 -104 54 -101 54 -96V-8C54 -3 51 0 46 0H14C30 -34 34 -70 30 -104Z" fill="{c-}"/><rect x="-60" y="-107" width="120" height="13" rx="6" fill="{c+}"/>
<path d="M0 -22L-26 -48C-40 -66 -14 -84 0 -64C14 -84 40 -66 26 -48Z" fill="{c2}"/><path d="M0 -22L26 -48C34 -58 28 -70 18 -72C22 -54 10 -40 -8 -30Z" fill="{c2-}"/><path d="M-22 -60C-22 -66 -18 -68 -14 -68" stroke="{c2++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="#7FB8E8", c2="red", desc="ustidan tanga tushmoqda")

prop("helping-hands", 170, 138, """
<path d="M-10 -110L-22 -122C-28 -130 -16 -138 -10 -129C-4 -138 8 -130 2 -122Z" transform="translate(-24 14)" fill="#E8596A"/>
<g transform="translate(0 -60) rotate(-28)">
<path d="M8 -20C22 -26 44 -22 60 -20V20C44 20 20 26 4 20Z" fill="{c2}"/><path d="M-4 16C14 28 44 20 60 20V8C40 10 16 14 -4 16Z" fill="{c2-}"/>
<path d="M-60 -20C-42 -20 -24 -28 -4 -26C14 -24 28 -10 26 2C24 14 6 22 -14 22C-32 22 -44 20 -60 20Z" fill="{c}"/>
<path d="M36 -22C22 -32 2 -30 -16 -22C-26 -17 -22 -6 -12 -8C2 -11 12 -12 22 -6Z" fill="{c2}"/><path d="M22 -6C12 -12 2 -11 -12 -8C-18 -7 -22 -11 -21 -15C-10 -18 10 -22 26 -14Z" fill="{c2-}"/>
<g fill="{c2}"><rect x="8" y="4" width="13" height="25" rx="6" transform="rotate(24 14 16)"/><rect x="-6" y="5" width="13" height="26" rx="6" transform="rotate(18 0 18)"/><rect x="-20" y="5" width="13" height="25" rx="6" transform="rotate(12 -14 17)"/><rect x="-33" y="5" width="12" height="21" rx="6" transform="rotate(8 -27 15)"/></g>
<path d="M7 8L3 24M-7 9L-9 25M-20 9L-21 24" stroke="{c2-}" stroke-width="2" stroke-linecap="round"/>
<rect x="-84" y="-25" width="30" height="50" rx="5" fill="{c3}"/><rect x="-84" y="8" width="30" height="17" rx="5" fill="{c3-}"/><rect x="54" y="-25" width="30" height="50" rx="5" fill="#FFB347"/><rect x="54" y="8" width="30" height="17" rx="5" fill="#E39A3C"/></g>
""", c="#F3C9A5", c2="#B97A56", c3="blue", desc="bir-birini ushlagan qo'llar; c, c2 — teri ranglari")

prop("petition", 100, 124, """
<rect x="-46" y="-114" width="92" height="114" rx="8" fill="{c}"/><path d="M36 -114H38C43 -114 46 -111 46 -106V-8C46 -3 43 0 38 0H-38C-43 0 -46 -3 -46 -7H36Z" fill="{c-}"/>
<rect x="-38" y="-106" width="76" height="98" rx="3" fill="#FFFFFF"/><rect x="-16" y="-124" width="32" height="18" rx="5" fill="#8E90AB"/><rect x="-22" y="-114" width="44" height="10" rx="4" fill="#A9A9BD"/>
<path d="M-28 -94H28" stroke="{c2}" stroke-width="7" stroke-linecap="round"/><path d="M-28 -84H16" stroke="#B9B8CC" stroke-width="3" stroke-linecap="round"/>
<path d="M-28 -60H30M-28 -42H30M-28 -24H30" stroke="#D5D4E2" stroke-width="2"/>
<path d="M-26 -64C-22 -76 -18 -76 -20 -66C-18 -72 -14 -72 -14 -66C-10 -72 -8 -66 -2 -68M-26 -45C-20 -56 -16 -50 -20 -45C-14 -54 -10 -52 -10 -46C-4 -54 0 -46 8 -50M-26 -28C-24 -38 -18 -38 -20 -28C-16 -34 -12 -34 -10 -29" stroke="{c2}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-9 -28L-6 -38L38 -80L46 -72L2 -31Z" fill="{c3}"/><path d="M-9 -28L-6 -38L2 -31Z" fill="#35314F"/><path d="M2 -31L-2 -35L42 -76L46 -72Z" fill="{c3-}"/><path d="M34 -76L42 -84C46 -86 52 -80 50 -76L42 -68Z" fill="{c3+}"/>
""", c="brown", c2="navy", c3="red", desc="imzo to'planadigan ariza")

prop("protest-sign", 160, 250, """
<rect x="-6" y="-150" width="12" height="150" rx="4" fill="{c2}"/><rect x="1" y="-150" width="5" height="150" rx="2" fill="{c2-}"/>
<g transform="rotate(-3 0 -196)"><rect x="-78" y="-246" width="156" height="104" rx="6" fill="{c-}"/><rect x="-78" y="-246" width="150" height="99" rx="6" fill="{c}"/>
<path d="M50 -246H68C70 -246 72 -244 72 -241V-152C72 -149 70 -147 67 -147H28C50 -176 56 -210 50 -246Z" fill="{c-}" opacity=".45"/>
<path d="M-6 -236H6M-6 -157H6" stroke="#A9A9BD" stroke-width="4" stroke-linecap="round"/><path d="M-68 -230V-222M-68 -236H-58" stroke="{c++}" stroke-width="4" stroke-linecap="round"/></g>
""", hold=(0, -50), c="ivory", c2="tan", desc="bo'sh plakat tayoqda; markazi y=-196")

prop("banner-blank", 380, 116, """
<path d="M-190 -112L-160 -100M190 -112L160 -100M-188 -8L-160 -22M188 -8L160 -22" stroke="#A98B66" stroke-width="4" stroke-linecap="round"/>
<path d="M-168 -108C-90 -92 90 -92 168 -108V-14C90 2 -90 2 -168 -14Z" fill="{c}"/>
<path d="M-168 -108C-90 -92 90 -92 168 -108V-98C90 -82 -90 -82 -168 -98ZM-168 -24C-90 -8 90 -8 168 -24V-14C90 2 -90 2 -168 -14Z" fill="{c2}"/>
<path d="M-168 -98C-158 -96 -148 -94 -138 -92C-150 -70 -150 -50 -142 -18C-150 -20 -160 -22 -168 -24ZM168 -98C158 -96 148 -94 138 -92C150 -70 150 -50 142 -18C150 -20 160 -22 168 -24Z" fill="{c-}" opacity=".6"/>
<g fill="{c-}"><circle cx="-160" cy="-99" r="5"/><circle cx="160" cy="-99" r="5"/><circle cx="-160" cy="-21" r="5"/><circle cx="160" cy="-21" r="5"/></g><g fill="#6E6B8E"><circle cx="-160" cy="-99" r="2"/><circle cx="160" cy="-99" r="2"/><circle cx="-160" cy="-21" r="2"/><circle cx="160" cy="-21" r="2"/></g>
""", c="white", c2="coral", desc="osilgan bo'sh banner")

prop("poster-blank", 136, 184, """
<rect x="-62" y="-176" width="128" height="176" rx="3" fill="#2B1F5C" opacity=".12"/>
<path d="M-66 -180H62V-28L36 -4H-66Z" fill="{c}"/><path d="M-56 -170H52V-34L30 -14H-56Z" fill="{c-}" opacity=".35"/><path d="M-50 -164H46V-38L26 -20H-50Z" fill="{c}"/>
<path d="M36 -4C40 -12 40 -22 36 -32C44 -28 54 -26 62 -28Z" fill="{c-}"/>
<path d="M-68 -168L-50 -184L-42 -176L-62 -158ZM64 -168L46 -184L38 -176L58 -158Z" fill="{c2}" opacity=".9"/><path d="M-68 -14L-60 -22L-46 -6L-54 0Z" fill="{c2}" opacity=".9"/>
""", c="ivory", c2="amber", desc="devorga yopishtirilgan bo'sh plakat")

prop("stop-hand-sign", 130, 260, """
<rect x="-6" y="-140" width="12" height="140" rx="4" fill="#A9A9BD"/><rect x="1" y="-140" width="5" height="140" rx="2" fill="#8E90AB"/><path d="M-26 0C-26 -12 26 -12 26 0Z" fill="#6E6B8E"/>
<path d="M-26 -260H26L64 -222V-168L26 -130H-26L-64 -168V-222Z" fill="#FFFFFF"/><path d="M-24 -254H24L58 -220V-170L24 -136H-24L-58 -170V-220Z" fill="{c}"/><path d="M20 -254H24L58 -220V-170L24 -136H0C28 -160 38 -210 20 -254Z" fill="{c-}"/>
<g fill="#FFFFFF"><rect x="-22" y="-228" width="10" height="44" rx="5"/><rect x="-10" y="-238" width="10" height="54" rx="5"/><rect x="2" y="-236" width="10" height="52" rx="5"/><rect x="14" y="-228" width="10" height="46" rx="5"/><path d="M-22 -200H24V-172C24 -156 12 -148 2 -148C-8 -148 -14 -152 -20 -160L-40 -186C-42 -194 -34 -198 -30 -194L-22 -186Z"/></g>
""", hold=(0, -60), shadow=1, c="red", desc="kaft tasvirli to'xtash belgisi")

# --- chiqindi, quvur, suv, sanoat --------------------------------------------------------------------------------

prop("recycling-bin", 112, 152, """
<circle cx="32" cy="-12" r="12" fill="#35314F"/><circle cx="32" cy="-12" r="5" fill="#A9A9BD"/>
<path d="M-46 -126H46L36 -10C36 -4 32 0 26 0H-26C-32 0 -36 -4 -36 -10Z" fill="{c}"/><path d="M20 -126H46L36 -10C36 -4 32 0 26 0H6C20 -40 26 -84 20 -126Z" fill="{c-}"/>
<path d="M-44 -146C-44 -150 -40 -152 -36 -152H32C44 -152 52 -146 54 -136V-122H-52V-134C-52 -140 -48 -144 -44 -146Z" fill="{c+}"/><rect x="-54" y="-132" width="110" height="12" rx="5" fill="{c-}"/><path d="M-38 -144H16" stroke="{c++}" stroke-width="4" stroke-linecap="round"/>
<g transform="translate(-2 -66)" stroke="#FFFFFF" fill="#FFFFFF"><g><path d="M-16 -9A18 18 0 0 1 4 -18" fill="none" stroke-width="8"/><path d="M4 -28L18 -14L2 -7Z" stroke="none"/></g><g transform="rotate(120)"><path d="M-16 -9A18 18 0 0 1 4 -18" fill="none" stroke-width="8"/><path d="M4 -28L18 -14L2 -7Z" stroke="none"/></g><g transform="rotate(240)"><path d="M-16 -9A18 18 0 0 1 4 -18" fill="none" stroke-width="8"/><path d="M4 -28L18 -14L2 -7Z" stroke="none"/></g></g>
""", shadow=1, c="green")

prop("bins-row", 356, 132, """
<path d="M-172 -104H-100L-108 -6C-108 -2 -110 0 -114 0H-158C-162 0 -164 -2 -164 -6Z" fill="{c}"/><path d="M-82 -104H-10L-18 -6C-18 -2 -20 0 -24 0H-68C-72 0 -74 -2 -74 -6Z" fill="{c2}"/><path d="M8 -104H80L72 -6C72 -2 70 0 66 0H22C18 0 16 -2 16 -6Z" fill="{c3}"/><path d="M98 -104H170L162 -6C162 -2 160 0 156 0H112C108 0 106 -2 106 -6Z" fill="#9A6244"/>
<path d="M-118 -104H-100L-108 -6C-108 -2 -110 0 -114 0H-128C-118 -34 -114 -70 -118 -104ZM-28 -104H-10L-18 -6C-18 -2 -20 0 -24 0H-38C-28 -34 -24 -70 -28 -104ZM62 -104H80L72 -6C72 -2 70 0 66 0H52C62 -34 66 -70 62 -104ZM152 -104H170L162 -6C162 -2 160 0 156 0H142C152 -34 156 -70 152 -104Z" fill="#2B1F5C" opacity=".14"/>
<path d="M-178 -104C-178 -126 -94 -126 -94 -104Z" fill="{c+}"/><path d="M-88 -104C-88 -126 -4 -126 -4 -104Z" fill="{c2+}"/><path d="M2 -104C2 -126 86 -126 86 -104Z" fill="{c3+}"/><path d="M92 -104C92 -126 176 -126 176 -104Z" fill="#B8927C"/>
<path d="M-178 -108H-94V-100H-178ZM-88 -108H-4V-100H-88ZM2 -108H86V-100H2ZM92 -108H176V-100H92Z" fill="#2B1F5C" opacity=".25"/><g fill="#4A4763"><rect x="-146" y="-125" width="20" height="7" rx="3"/><rect x="-56" y="-125" width="20" height="7" rx="3"/><rect x="34" y="-125" width="20" height="7" rx="3"/><rect x="124" y="-125" width="20" height="7" rx="3"/></g>
<g fill="#FFFFFF"><path d="M-150 -78H-130L-122 -70V-32H-150ZM-50 -80H-42V-68C-36 -62 -34 -58 -34 -52V-32C-34 -30 -36 -28 -38 -28H-54C-56 -28 -58 -30 -58 -32V-52C-58 -58 -56 -62 -50 -68Z"/><path d="M32 -74C36 -78 52 -78 56 -74L58 -70V-34L56 -30C52 -28 36 -28 32 -30L30 -34V-70ZM124 -70C132 -66 136 -66 144 -70C140 -58 140 -46 144 -34C136 -28 132 -28 124 -34C128 -46 128 -58 124 -70Z"/></g>
<path d="M-144 -62H-128M-144 -52H-128M-144 -42H-134" stroke="{c}" stroke-width="3" stroke-linecap="round"/><path d="M30 -62H58V-44H30Z" fill="{c3}"/><path d="M134 -68C134 -74 138 -78 142 -78" stroke="#FFFFFF" stroke-width="3" fill="none"/><path d="M134 -56V-48" stroke="#9A6244" stroke-width="4" stroke-linecap="round"/><path d="M-52 -50H-40" stroke="{c2}" stroke-width="6"/>
""", shadow=1, c="blue", c2="green", c3="#F2B632", desc="qog'oz, shisha, metall va organik chiqindi qutilari")

prop("garbage-pile", 300, 150, """
<path d="M-144 -2C-138 -40 -100 -60 -72 -84C-40 -116 40 -120 76 -82C108 -60 140 -40 146 -2Z" fill="{c--}"/>
<path d="M-36 -146C-40 -138 -34 -132 -30 -128C-62 -118 -74 -80 -62 -50H26C38 -84 22 -118 -10 -128C-6 -132 0 -138 -4 -146C-12 -140 -26 -140 -36 -146Z" fill="{c}"/><path d="M-4 -146C0 -138 -6 -132 -10 -128C22 -118 38 -84 26 -50H-4C14 -76 8 -112 -18 -128C-12 -134 -10 -140 -4 -146Z" fill="{c-}"/><path d="M-50 -76C-50 -96 -42 -108 -32 -114" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-108 -78C-110 -72 -106 -68 -104 -66C-134 -56 -148 -28 -138 0H-52C-42 -30 -58 -58 -88 -66C-84 -70 -82 -74 -84 -80C-92 -76 -100 -76 -108 -78Z" fill="{c2}"/><path d="M-84 -80C-82 -74 -84 -70 -88 -66C-58 -58 -42 -30 -52 0H-78C-62 -24 -70 -54 -96 -66C-90 -70 -88 -76 -84 -80Z" fill="{c2-}"/><path d="M-126 -20C-126 -36 -120 -46 -112 -52" stroke="{c2++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M36 -74L104 -86L116 -24L50 -10Z" fill="#D9AE82"/><path d="M36 -74L104 -86L106 -76L38 -64Z" fill="#EBD3B4"/><path d="M66 -79L78 -81L80 -66L68 -64Z" fill="#B78A5E"/>
<path d="M-44 -34C-24 -52 16 -50 30 -30C38 -18 40 -8 36 0H-46C-54 -10 -52 -24 -44 -34Z" fill="{c+}"/><path d="M14 -45C32 -38 42 -18 36 0H12C24 -14 24 -32 14 -45Z" fill="{c}"/>
<g transform="rotate(-24 92 -14)"><rect x="70" y="-30" width="44" height="24" rx="4" fill="#E8596A"/><rect x="70" y="-14" width="44" height="8" rx="3" fill="#CC4F69"/><rect x="110" y="-30" width="7" height="24" rx="3" fill="#CFD2E0"/></g>
<path d="M112 0C110 -14 120 -26 132 -28C128 -20 130 -14 136 -12C142 -10 148 -6 148 0C140 -4 134 -4 130 0C126 -6 118 -6 112 0Z" fill="#FFD25E"/>
<g fill="#4A4763"><circle cx="60" cy="-122" r="3"/><circle cx="84" cy="-134" r="3"/><circle cx="-96" cy="-116" r="3"/></g><path d="M56 -126L52 -132M62 -126L66 -132M80 -138L77 -143M86 -138L90 -143M-100 -120L-104 -125M-94 -120L-91 -125" stroke="#B9B8CC" stroke-width="3" stroke-linecap="round"/>
""", shadow=1, c="#5E5B7C", c2="#5F9E86")

prop("smoke-stack", 220, 380, """
<g fill="{c3-}"><circle cx="40" cy="-334" r="28"/><circle cx="84" cy="-338" r="24"/><circle cx="6" cy="-310" r="17"/></g><g fill="{c3}"><circle cx="-2" cy="-304" r="16"/><circle cx="16" cy="-326" r="24"/><circle cx="52" cy="-350" r="29"/><circle cx="88" cy="-356" r="22"/></g><circle cx="42" cy="-358" r="12" fill="#FFFFFF" opacity=".5"/>
<path d="M-34 -284H18L36 0H-52Z" fill="{c}"/><path d="M4 -284H18L36 0H6C14 -90 12 -190 4 -284Z" fill="{c-}"/>
<path d="M-36 -254H20L22 -220H-38ZM-41 -170H25L27 -136H-43Z" fill="{c2}"/><path d="M7 -254H20L22 -220H9ZM11 -170H25L27 -136H11Z" fill="{c2-}"/>
<rect x="-39" y="-294" width="62" height="15" rx="5" fill="{c2}"/><path d="M8 -294H18C21 -294 23 -292 23 -289V-284C23 -281 21 -279 18 -279H8Z" fill="{c2-}"/>
<path d="M-26 -276L-40 -10" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".5"/><path d="M-76 0V-44C-76 -48 -74 -50 -70 -50H54C58 -50 60 -48 60 -44V0Z" fill="#B9806A"/><path d="M34 -50H54C58 -50 60 -48 60 -44V0H20C32 -14 36 -32 34 -50Z" fill="#9F6D62"/>
<path d="M-66 -36H-38M-26 -36H2M14 -36H40M-52 -22H-24M-12 -22H16M-66 -8H-38M-26 -8H2" stroke="#D3A08A" stroke-width="5" stroke-linecap="round"/>
""", shadow=1, c="#E3E1EC", c2="red", c3="#B7B6C9", desc="tutun chiqarayotgan zavod mo'risi")

prop("oil-barrel", 108, 144, """
<path d="M-48 -132V-12C-48 4 48 4 48 -12V-132Z" fill="{c}"/><path d="M22 -132H48V-12C48 -5 32 -2 14 -1C26 -40 28 -92 22 -132Z" fill="{c-}"/>
<path d="M-51 -94C-30 -84 30 -84 51 -94V-86C30 -76 -30 -76 -51 -86ZM-51 -50C-30 -40 30 -40 51 -50V-42C30 -32 -30 -32 -51 -42Z" fill="{c+}"/><path d="M24 -87C34 -89 44 -91 51 -94V-86C44 -83 34 -81 24 -79ZM24 -43C34 -45 44 -47 51 -50V-42C44 -39 34 -37 24 -35Z" fill="{c}"/>
<ellipse cx="0" cy="-131" rx="52" ry="13" fill="{c+}"/><ellipse cx="0" cy="-131" rx="43" ry="9" fill="{c-}"/><ellipse cx="18" cy="-130" rx="10" ry="4" fill="{c2}"/>
<path d="M6 -128C14 -122 28 -122 32 -126V-104C32 -98 24 -98 24 -104V-112C24 -118 16 -118 16 -112V-90C16 -84 8 -84 8 -90Z" fill="{c2}"/>
<path d="M-14 -74C-4 -58 0 -52 0 -44C0 -26 -28 -26 -28 -44C-28 -52 -24 -58 -14 -74Z" fill="#FFD25E"/><path d="M-22 -44C-22 -38 -18 -35 -14 -35" stroke="#FFF6D8" stroke-width="3" stroke-linecap="round" fill="none"/><path d="M-41 -116V-96" stroke="{c++}" stroke-width="4" stroke-linecap="round"/>
""", shadow=1, c="#4F78B0", c2="#2C2844")

prop("water-tap", 128, 146, """
<path d="M32 -66H50V-8H32Z" fill="{c2}"/><path d="M36 -64V-10" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".7"/><path d="M18 0C16 -12 26 -14 32 -10C36 -18 46 -18 50 -10C58 -14 66 -10 64 0Z" fill="{c2}"/><circle cx="16" cy="-16" r="4" fill="{c2}"/><circle cx="66" cy="-20" r="4" fill="{c2}"/>
<rect x="-64" y="-114" width="12" height="46" rx="4" fill="{c-}"/><path d="M-54 -104H16C40 -104 54 -92 54 -70H28C28 -76 24 -80 16 -80H-54Z" fill="{c}"/><path d="M-54 -88H16C28 -88 36 -82 38 -70H28C28 -76 24 -80 16 -80H-54Z" fill="{c-}"/><path d="M-46 -99H16C26 -99 36 -96 42 -88" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<rect x="24" y="-74" width="34" height="10" rx="4" fill="{c-}"/><rect x="-24" y="-108" width="30" height="32" rx="6" fill="{c+}"/><path d="M-4 -108H0C4 -108 6 -106 6 -102V-82C6 -78 4 -76 0 -76H-10C-4 -86 -2 -98 -4 -108Z" fill="{c}"/>
<rect x="-14" y="-126" width="10" height="20" fill="{c-}"/><rect x="-38" y="-136" width="58" height="14" rx="7" fill="{c3}"/><circle cx="-9" cy="-129" r="12" fill="{c3-}"/><circle cx="-9" cy="-130" r="7" fill="{c3+}"/>
""", c="silver", c2="sky", c3="red", desc="ochiq jo'mrak, suv oqmoqda")

prop("water-tap-dripping", 128, 146, """
<path d="M41 -58C48 -47 50 -44 50 -39C50 -28 32 -28 32 -39C32 -44 34 -47 41 -58Z" fill="{c2}"/><path d="M41 -26C45 -20 47 -17 47 -14C47 -6 35 -6 35 -14C35 -17 37 -20 41 -26Z" fill="{c2}"/><path d="M36 -39C36 -36 38 -34 40 -33" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" fill="none"/>
<ellipse cx="41" cy="-3" rx="20" ry="3" fill="{c2}"/><path d="M28 -8L24 -13M54 -8L58 -13" stroke="{c2}" stroke-width="3" stroke-linecap="round"/>
<rect x="-64" y="-114" width="12" height="46" rx="4" fill="{c-}"/><path d="M-54 -104H16C40 -104 54 -92 54 -70H28C28 -76 24 -80 16 -80H-54Z" fill="{c}"/><path d="M-54 -88H16C28 -88 36 -82 38 -70H28C28 -76 24 -80 16 -80H-54Z" fill="{c-}"/><path d="M-46 -99H16C26 -99 36 -96 42 -88" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<rect x="24" y="-74" width="34" height="10" rx="4" fill="{c-}"/><rect x="-24" y="-108" width="30" height="32" rx="6" fill="{c+}"/><path d="M-4 -108H0C4 -108 6 -106 6 -102V-82C6 -78 4 -76 0 -76H-10C-4 -86 -2 -98 -4 -108Z" fill="{c}"/>
<rect x="-14" y="-126" width="10" height="20" fill="{c-}"/><rect x="-38" y="-136" width="58" height="14" rx="7" fill="{c3}"/><circle cx="-9" cy="-129" r="12" fill="{c3-}"/><circle cx="-9" cy="-130" r="7" fill="{c3+}"/>
""", c="silver", c2="sky", c3="red", desc="tomchilayotgan jo'mrak")

prop("water-pipe", 280, 168, """
<path d="M-126 -112H52C92 -112 116 -88 116 -52V-12H64V-46C64 -56 58 -62 48 -62H-126Z" fill="{c}"/><path d="M-126 -80H50C70 -80 82 -68 82 -48V-12H64V-46C64 -56 58 -62 48 -62H-126Z" fill="{c-}"/>
<path d="M-112 -102H52C78 -102 98 -90 104 -66" stroke="{c++}" stroke-width="6" stroke-linecap="round" fill="none"/>
<rect x="-140" y="-122" width="20" height="70" rx="6" fill="{c-}"/><rect x="-140" y="-122" width="8" height="70" rx="4" fill="{c}"/><rect x="14" y="-122" width="18" height="70" rx="6" fill="{c-}"/><rect x="14" y="-122" width="7" height="70" rx="3" fill="{c+}"/><rect x="54" y="-18" width="72" height="18" rx="6" fill="{c-}"/><rect x="54" y="-18" width="72" height="7" rx="3" fill="{c+}"/>
<g fill="{c--}"><circle cx="24" cy="-112" r="3"/><circle cx="24" cy="-87" r="3"/><circle cx="24" cy="-62" r="3"/><circle cx="-128" cy="-112" r="3"/><circle cx="-128" cy="-87" r="3"/><circle cx="-128" cy="-62" r="3"/></g>
<path d="M-72 -118H-36L-40 -112H-68Z" fill="{c-}"/><rect x="-59" y="-148" width="10" height="32" fill="{c--}"/><ellipse cx="-54" cy="-152" rx="36" ry="12" fill="none" stroke="{c2}" stroke-width="8"/><path d="M-88 -152H-20M-54 -164V-140" stroke="{c2-}" stroke-width="6"/><circle cx="-54" cy="-152" r="7" fill="{c2}"/>
""", c="#8FA5BD", c2="red", desc="ventilli quvur")

prop("pipe-leak", 290, 168, """
<path d="M-120 0C-120 -14 -60 -16 -20 -14C40 -18 116 -14 118 -4C118 2 -120 4 -120 0Z" fill="{c2}"/><path d="M-60 -6H-20M30 -6H70" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".7"/>
<g fill="none" stroke="{c2}" stroke-linecap="round"><path d="M0 -110C-14 -142 -40 -150 -62 -128" stroke-width="9"/><path d="M4 -110C2 -138 6 -152 18 -160" stroke-width="9"/><path d="M8 -110C24 -138 50 -142 68 -118" stroke-width="9"/></g><g fill="{c2}"><circle cx="-70" cy="-114" r="6"/><circle cx="76" cy="-104" r="6"/><circle cx="-22" cy="-156" r="5"/><circle cx="40" cy="-156" r="5"/></g>
<rect x="-132" y="-106" width="264" height="50" fill="{c}"/><rect x="-132" y="-74" width="264" height="18" fill="{c-}"/><rect x="-118" y="-98" width="80" height="6" rx="3" fill="{c++}"/><rect x="50" y="-98" width="60" height="6" rx="3" fill="{c++}"/>
<path d="M-14 -106L-4 -92L-12 -84L4 -70L2 -84L14 -90L8 -98L20 -106Z" fill="#35314F"/><path d="M-4 -106L2 -94L-2 -86L4 -76L2 -88L10 -96L6 -106Z" fill="{c2+}"/>
<rect x="-145" y="-116" width="20" height="70" rx="6" fill="{c-}"/><rect x="-145" y="-116" width="8" height="70" rx="4" fill="{c+}"/><rect x="125" y="-116" width="20" height="70" rx="6" fill="{c-}"/><rect x="125" y="-116" width="8" height="70" rx="4" fill="{c+}"/>
<path d="M4 -70C2 -66 0 -64 0 -58V-14H10V-58C10 -64 6 -66 4 -70Z" fill="{c2}"/><path d="M-28 -52C-24 -46 -23 -44 -23 -41C-23 -35 -33 -35 -33 -41C-33 -44 -32 -46 -28 -52ZM36 -44C40 -38 41 -36 41 -33C41 -27 31 -27 31 -33C31 -36 32 -38 36 -44Z" fill="{c2}"/>
""", c="#8FA5BD", c2="sky", desc="yorilgan quvurdan suv otilmoqda")

prop("pump", 170, 196, """
<path d="M-60 -92C-62 -60 -60 -30 -58 -8H-46C-46 -30 -46 -60 -46 -92Z" fill="{c2}"/><path d="M-80 0C-80 -10 -70 -12 -62 -10C-56 -18 -46 -16 -42 -10C-34 -12 -26 -8 -26 0Z" fill="{c2}"/>
<path d="M10 -170C40 -186 64 -164 74 -92" stroke="{c--}" stroke-width="10" stroke-linecap="round" fill="none"/><path d="M75 -108L79 -80" stroke="#7A4D33" stroke-width="13" stroke-linecap="round"/>
<path d="M-12 -132C-40 -134 -62 -124 -64 -94H-42C-40 -106 -28 -110 -12 -108Z" fill="{c-}"/><rect x="-68" y="-100" width="30" height="9" rx="4" fill="{c--}"/>
<path d="M-16 -146H18V-16H-16Z" fill="{c}"/><path d="M6 -146H18V-16H0C8 -60 10 -100 6 -146Z" fill="{c-}"/><path d="M-9 -138V-60" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
<path d="M-20 -146C-20 -166 -8 -174 1 -174C10 -174 22 -166 22 -146Z" fill="{c+}"/><path d="M4 -174C14 -172 22 -164 22 -146H8C12 -156 10 -168 4 -174Z" fill="{c}"/><rect x="-24" y="-150" width="50" height="10" rx="4" fill="{c-}"/><rect x="-3" y="-192" width="8" height="24" rx="4" fill="#A9A9BD"/><circle cx="9" cy="-172" r="7" fill="{c-}"/>
<rect x="-22" y="-58" width="46" height="9" rx="4" fill="{c-}"/><path d="M-22 -22H24L34 -8H-32Z" fill="{c}"/><rect x="-38" y="-10" width="78" height="10" rx="4" fill="{c--}"/>
""", hold=(76, -92), shadow=1, c="green", c2="sky", desc="qo'l nasosi (suv); dastasi o'ngda")

prop("field-irrigation", 470, 190, """
<path d="M-150 -96H150L235 0H-235Z" fill="{c2}"/>
<path d="M-128 -96H-108L-168 0H-204ZM-76 -96H-56L-86 0H-122ZM-24 -96H-4L-4 0H-40ZM28 -96H48L78 0H42ZM80 -96H100L160 0H124Z" fill="{c}"/><path d="M-114 -96H-108L-168 0H-180ZM-62 -96H-56L-86 0H-98ZM-10 -96H-4L-4 0H-16ZM42 -96H48L78 0H66ZM94 -96H100L160 0H148Z" fill="{c-}"/>
<g fill="{c+}"><circle cx="-124" cy="-80" r="6"/><circle cx="-142" cy="-54" r="8"/><circle cx="-168" cy="-18" r="10"/><circle cx="-74" cy="-78" r="6"/><circle cx="-86" cy="-50" r="8"/><circle cx="-102" cy="-16" r="10"/><circle cx="-16" cy="-78" r="6"/><circle cx="-20" cy="-50" r="8"/><circle cx="-24" cy="-16" r="10"/><circle cx="40" cy="-76" r="6"/><circle cx="48" cy="-48" r="8"/><circle cx="58" cy="-14" r="10"/><circle cx="96" cy="-78" r="6"/><circle cx="114" cy="-50" r="8"/><circle cx="138" cy="-18" r="10"/></g>
<g fill="none" stroke="{c3}" stroke-width="5" stroke-linecap="round" stroke-dasharray="12 9"><path d="M-104 -140C-130 -172 -168 -164 -186 -122M-104 -140C-118 -176 -142 -186 -160 -180M-104 -140C-84 -172 -50 -166 -34 -124M-104 -140C-92 -178 -72 -186 -56 -182"/><path d="M104 -140C78 -172 46 -164 34 -124M104 -140C92 -176 72 -186 56 -182M104 -140C130 -172 168 -164 186 -122M104 -140C118 -176 142 -186 160 -180"/></g>
<g fill="#7D89A8"><rect x="-108" y="-138" width="9" height="104" rx="4"/><rect x="100" y="-138" width="9" height="104" rx="4"/></g><g fill="#5D5A7A"><rect x="-116" y="-148" width="25" height="13" rx="5"/><rect x="92" y="-148" width="25" height="13" rx="5"/><rect x="-116" y="-40" width="25" height="8" rx="4"/><rect x="92" y="-40" width="25" height="8" rx="4"/></g>
""", shadow=0, c="green", c2="#A9784F", c3="sky", desc="yomg'irlatib sug'orilayotgan ekin dalasi")

prop("conveyor-belt", 440, 164, """
<path d="M-170 -44H-154L-146 0H-178ZM154 -44H170L178 0H146ZM-8 -44H8L14 0H-14Z" fill="{c-}"/>
<rect x="-220" y="-88" width="440" height="50" rx="25" fill="#4A4763"/><rect x="-206" y="-76" width="412" height="26" rx="13" fill="{c}"/><rect x="-206" y="-62" width="412" height="12" rx="6" fill="{c-}"/>
<g fill="#CFD2E0"><circle cx="-192" cy="-63" r="11"/><circle cx="-115" cy="-63" r="11"/><circle cx="-38" cy="-63" r="11"/><circle cx="38" cy="-63" r="11"/><circle cx="115" cy="-63" r="11"/><circle cx="192" cy="-63" r="11"/></g><g fill="#6E6B8E"><circle cx="-192" cy="-63" r="4"/><circle cx="-115" cy="-63" r="4"/><circle cx="-38" cy="-63" r="4"/><circle cx="38" cy="-63" r="4"/><circle cx="115" cy="-63" r="4"/><circle cx="192" cy="-63" r="4"/></g>
<path d="M-196 -83H196" stroke="#6E6B8E" stroke-width="4" stroke-dasharray="14 10"/>
<rect x="-170" y="-146" width="76" height="58" rx="4" fill="{c2}"/><rect x="-108" y="-146" width="14" height="58" rx="4" fill="{c2-}"/><rect x="-140" y="-146" width="16" height="22" fill="{c2++}"/><rect x="-162" y="-106" width="22" height="10" rx="2" fill="#FFFFFF"/>
<rect x="-42" y="-164" width="84" height="76" rx="4" fill="{c2+}"/><rect x="26" y="-164" width="16" height="76" rx="4" fill="{c2}"/><rect x="-9" y="-164" width="18" height="28" fill="{c2-}"/><rect x="-32" y="-108" width="26" height="12" rx="2" fill="#FFFFFF"/>
<rect x="98" y="-138" width="70" height="50" rx="4" fill="{c2}"/><rect x="154" y="-138" width="14" height="50" rx="4" fill="{c2-}"/><rect x="125" y="-138" width="15" height="19" fill="{c2++}"/>
""", shadow=1, c="#7C86B8", c2="tan", desc="konveyer, ustida qutilar")

prop("assembly-robot", 250, 304, """
<rect x="-116" y="-18" width="150" height="18" rx="6" fill="#4A4763"/><path d="M-100 -18L-88 -52H6L18 -18Z" fill="#6E6B8E"/><path d="M-20 -52H6L18 -18H-16Z" fill="#5A5778"/>
<path d="M-62 -78L-94 -206L-54 -216L-20 -86Z" fill="{c}"/><path d="M-36 -82L-68 -212L-54 -216L-20 -86Z" fill="{c-}"/>
<path d="M-60 -70C-120 -90 -124 -170 -96 -220" stroke="#4A4763" stroke-width="7" stroke-linecap="round" fill="none"/>
<path d="M-78 -236L62 -270L70 -238L-66 -196Z" fill="{c}"/><path d="M-68 -206L68 -248L70 -238L-66 -196Z" fill="{c-}"/><path d="M-50 -232L44 -256" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
<circle cx="-42" cy="-72" r="32" fill="{c}"/><path d="M-20 -95A32 32 0 0 1 -48 -41C-28 -50 -18 -72 -20 -95Z" fill="{c-}"/><circle cx="-42" cy="-72" r="15" fill="#4A4763"/><circle cx="-42" cy="-72" r="6" fill="#CFD2E0"/>
<circle cx="-74" cy="-214" r="28" fill="{c}"/><path d="M-54 -234A28 28 0 0 1 -80 -187C-62 -194 -54 -214 -54 -234Z" fill="{c-}"/><circle cx="-74" cy="-214" r="13" fill="#4A4763"/><circle cx="-74" cy="-214" r="5" fill="#CFD2E0"/>
<rect x="56" y="-252" width="32" height="66" rx="8" fill="#6E6B8E"/><rect x="76" y="-252" width="12" height="66" rx="6" fill="#5A5778"/><circle cx="72" cy="-252" r="22" fill="{c}"/><circle cx="72" cy="-252" r="10" fill="#4A4763"/><rect x="60" y="-206" width="24" height="7" fill="#FFD25E"/>
<path d="M50 -188H94V-178L108 -150L100 -124H90L96 -150L82 -172H62L48 -150L54 -124H44L36 -150L50 -178Z" fill="#4A4763"/>
<rect x="46" y="-146" width="52" height="40" rx="5" fill="{c2}"/><rect x="86" y="-146" width="12" height="40" rx="5" fill="{c2-}"/><circle cx="68" cy="-126" r="9" fill="{c2++}"/><circle cx="68" cy="-126" r="4" fill="{c2-}"/>
""", shadow=1, c="orange", c2="blue", desc="zavod roboti, detal ushlab turibdi")

prop("forklift", 340, 258, """
<path d="M-108 -110L-92 -240H34L56 -104" stroke="#4A4763" stroke-width="10" stroke-linejoin="round" fill="none"/><rect x="-110" y="-254" width="152" height="16" rx="7" fill="#4A4763"/><rect x="-104" y="-252" width="136" height="5" rx="2" fill="#6E6B8E"/>
<path d="M-94 -170C-94 -178 -82 -178 -80 -170L-72 -122H-86Z" fill="#35314F"/><rect x="-86" y="-126" width="54" height="16" rx="7" fill="#35314F"/>
<path d="M26 -110L10 -146" stroke="#35314F" stroke-width="6"/><path d="M-4 -140L22 -152" stroke="#35314F" stroke-width="7" stroke-linecap="round"/>
<path d="M-158 -30V-92C-158 -108 -148 -118 -132 -118H-60C-46 -118 -44 -72 -30 -72H0C10 -72 8 -118 20 -118H48C56 -118 58 -112 58 -104V-30Z" fill="{c}"/><path d="M-158 -54H58V-30H-158Z" fill="{c-}"/><path d="M-158 -30V-92C-158 -108 -148 -118 -132 -118H-126C-136 -100 -136 -60 -130 -30Z" fill="{c--}"/>
<path d="M-112 -104H-72" stroke="{c++}" stroke-width="6" stroke-linecap="round"/><rect x="30" y="-104" width="18" height="14" rx="4" fill="#FFF6D8"/><path d="M-116 -78H-76M-116 -66H-76" stroke="{c-}" stroke-width="5" stroke-linecap="round"/>
<rect x="62" y="-250" width="11" height="236" rx="3" fill="#6E6B8E"/><rect x="77" y="-232" width="9" height="218" rx="3" fill="#8E90AB"/><rect x="62" y="-250" width="24" height="9" rx="3" fill="#4A4763"/>
<rect x="80" y="-92" width="12" height="74" rx="3" fill="#4A4763"/><path d="M84 -22H168C170 -22 170 -14 164 -13H84Z" fill="#35314F"/>
<rect x="96" y="-92" width="68" height="60" rx="4" fill="{c2}"/><rect x="150" y="-92" width="14" height="60" rx="4" fill="{c2-}"/><rect x="121" y="-92" width="16" height="22" fill="{c2++}"/><path d="M94 -32H166V-26H94ZM98 -26H108V-22H98ZM126 -26H136V-22H126ZM154 -26H164V-22H154Z" fill="#9A6244"/>
<g fill="#35314F"><circle cx="-104" cy="-28" r="28"/><circle cx="24" cy="-28" r="28"/></g><g fill="#CFD2E0"><circle cx="-104" cy="-28" r="14"/><circle cx="24" cy="-28" r="14"/></g><g fill="#6E6B8E"><circle cx="-104" cy="-28" r="6"/><circle cx="24" cy="-28" r="6"/></g>
""", shadow=1, c="amber", c2="tan", desc="yuk ko'targich, o'ngga qaragan")

prop("pallet", 190, 42, """
<rect x="-90" y="-10" width="180" height="10" rx="2" fill="{c-}"/><g fill="{c--}"><rect x="-86" y="-28" width="30" height="20"/><rect x="-15" y="-28" width="30" height="20"/><rect x="56" y="-28" width="30" height="20"/></g>
<path d="M-82 -42H82L95 -32H-95Z" fill="{c+}"/><path d="M-50 -42L-56 -32M-17 -42L-20 -32M17 -42L20 -32M50 -42L56 -32" stroke="{c-}" stroke-width="4"/><rect x="-95" y="-32" width="190" height="10" rx="2" fill="{c}"/>
<path d="M-80 -28H-40M10 -26H44M-60 -5H-20" stroke="{c-}" stroke-width="2" stroke-linecap="round"/><g fill="#6E5A50"><circle cx="-71" cy="-27" r="2"/><circle cx="0" cy="-27" r="2"/><circle cx="71" cy="-27" r="2"/></g>
""", shadow=1, c="tan", desc="yuk tagligi; ustiga y=-34 dan quti qo'yiladi")

prop("warehouse-shelves", 370, 340, """
<path d="M-172 -20L172 -112M-172 -112L172 -20" stroke="{c-}" stroke-width="5" opacity=".5"/>
<g fill="{c3}"><rect x="-156" y="-102" width="80" height="78" rx="3"/><rect x="30" y="-90" width="62" height="66" rx="3"/><rect x="-62" y="-196" width="70" height="66" rx="3"/><rect x="74" y="-206" width="84" height="76" rx="3"/><rect x="-150" y="-300" width="66" height="64" rx="3"/><rect x="14" y="-308" width="78" height="72" rx="3"/></g>
<g fill="{c3-}"><rect x="-92" y="-102" width="16" height="78"/><rect x="80" y="-90" width="12" height="66"/><rect x="-6" y="-196" width="14" height="66"/><rect x="142" y="-206" width="16" height="76"/><rect x="-97" y="-300" width="13" height="64"/><rect x="77" y="-308" width="15" height="72"/></g>
<g fill="{c3+}"><rect x="-68" y="-78" width="46" height="54" rx="3"/><rect x="-14" y="-62" width="38" height="38" rx="3"/><rect x="100" y="-74" width="58" height="50" rx="3"/><rect x="-156" y="-186" width="50" height="56" rx="3"/><rect x="-102" y="-168" width="34" height="38" rx="3"/><rect x="18" y="-176" width="50" height="46" rx="3"/><rect x="-76" y="-276" width="42" height="40" rx="3"/><rect x="100" y="-282" width="56" height="46" rx="3"/></g>
<g fill="{c3++}"><rect x="-128" y="-102" width="14" height="22"/><rect x="50" y="-90" width="12" height="18"/><rect x="-38" y="-196" width="13" height="20"/><rect x="104" y="-206" width="14" height="22"/><rect x="-128" y="-300" width="12" height="18"/><rect x="42" y="-308" width="14" height="20"/></g>
<g fill="#FFFFFF"><rect x="-150" y="-44" width="22" height="12" rx="2"/><rect x="108" y="-44" width="20" height="11" rx="2"/><rect x="-148" y="-150" width="20" height="11" rx="2"/><rect x="82" y="-150" width="22" height="12" rx="2"/><rect x="22" y="-256" width="20" height="11" rx="2"/></g>
<g fill="{c2}"><rect x="-172" y="-26" width="344" height="14"/><rect x="-172" y="-132" width="344" height="14"/><rect x="-172" y="-238" width="344" height="14"/></g><path d="M-172 -16H172M-172 -122H172M-172 -228H172" stroke="{c2-}" stroke-width="4"/>
<g fill="{c}"><rect x="-184" y="-340" width="18" height="340" rx="3"/><rect x="166" y="-340" width="18" height="340" rx="3"/></g><path d="M-171 -338V0M179 -338V0" stroke="{c-}" stroke-width="6"/><path d="M-179 -330V-10M171 -330V-10" stroke="{c++}" stroke-width="3" stroke-dasharray="6 12"/>
""", shadow=1, c="blue", c2="orange", c3="tan", desc="ombor javonlari, qutilar bilan")

prop("parcel", 124, 104, """
<path d="M-60 -78L-34 -104H60L36 -78Z" fill="{c+}"/><path d="M36 -78L60 -104V-24L36 0Z" fill="{c--}"/><rect x="-60" y="-78" width="96" height="78" rx="2" fill="{c}"/>
<path d="M-24 -78L0 -104H18L-6 -78Z" fill="{c++}"/><rect x="-24" y="-78" width="18" height="24" fill="{c++}"/><path d="M-24 -54L-20 -58L-15 -54L-11 -58L-6 -54V-78H-24Z" fill="{c++}"/>
<rect x="-2" y="-42" width="32" height="32" rx="2" fill="#FFFFFF"/><path d="M4 -35H20M4 -29H24" stroke="#A9A9BD" stroke-width="3"/><path d="M5 -24V-14M9 -24V-14M12 -24V-14M17 -24V-14M20 -24V-14M24 -24V-14" stroke="#35314F" stroke-width="2"/>
<path d="M-48 -10V-24M-52 -20L-48 -26L-44 -20M-34 -10V-24M-38 -20L-34 -26L-30 -20" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="tan", desc="yorliqli pochta qutisi")

prop("parcel-open", 160, 138, """
<path d="M-54 -78L-30 -100H66L42 -78Z" fill="{c--}"/>
<path d="M-40 -82C-44 -100 -28 -106 -20 -98C-14 -112 4 -112 8 -100C16 -110 34 -106 32 -94C44 -96 48 -84 40 -76H-40Z" fill="#FFFFFF"/><path d="M8 -100C16 -110 34 -106 32 -94C44 -96 48 -84 40 -76H10C18 -84 14 -92 8 -100Z" fill="#E4E3EE"/>
<rect x="-14" y="-132" width="34" height="46" rx="5" fill="{c2}" transform="rotate(-10 3 -109)"/><path d="M-11 -118L22 -124L24 -114L-9 -108Z" fill="{c2++}"/><path d="M-28 -88C-20 -96 -12 -96 -6 -88C2 -96 14 -96 18 -88C26 -94 36 -92 38 -84V-76H-30Z" fill="#FFFFFF"/>
<path d="M-54 -78L-30 -100L-52 -120L-80 -96Z" fill="{c+}"/><path d="M42 -78L66 -100L80 -86L58 -62Z" fill="{c}"/>
<path d="M42 -78L66 -100V-22L42 0Z" fill="{c--}"/><rect x="-54" y="-80" width="96" height="80" rx="2" fill="{c}"/><path d="M-54 -80H42L34 -58H-64Z" fill="{c+}"/><path d="M-64 -58H34L38 -69V-54H-54Z" fill="{c-}" opacity=".6"/>
<rect x="6" y="-42" width="28" height="30" rx="2" fill="#FFFFFF"/><path d="M11 -35H27M11 -29H29" stroke="#A9A9BD" stroke-width="3"/><path d="M12 -24V-17M16 -24V-17M20 -24V-17M24 -24V-17M28 -24V-17" stroke="#35314F" stroke-width="2"/>
""", c="tan", c2="violet", desc="ochilgan pochta qutisi, ichida buyum")

prop("delivery-bag", 124, 150, """
<path d="M-20 -132C-20 -154 20 -154 20 -132" stroke="{c--}" stroke-width="8" fill="none"/>
<path d="M-52 -84C-66 -70 -64 -40 -50 -26M52 -84C66 -70 64 -40 50 -26" stroke="{c--}" stroke-width="9" stroke-linecap="round" fill="none"/>
<rect x="-52" y="-134" width="104" height="134" rx="14" fill="{c}"/><path d="M24 -134H38C46 -134 52 -128 52 -120V-14C52 -6 46 0 38 0H6C26 -44 32 -92 24 -134Z" fill="{c-}"/>
<path d="M-52 -106V-120C-52 -128 -46 -134 -38 -134H38C46 -134 52 -128 52 -120V-106Z" fill="{c+}"/><path d="M-52 -104H52" stroke="{c--}" stroke-width="4" stroke-dasharray="7 4"/><rect x="28" y="-110" width="10" height="16" rx="3" fill="#CFD2E0"/>
<rect x="-52" y="-22" width="104" height="9" fill="#FFF6D8"/><circle cx="0" cy="-62" r="28" fill="#FFFFFF"/>
<path d="M-12 -78V-68M-7 -78V-68M-2 -78V-68M-12 -68C-12 -62 -2 -62 -2 -68M-7 -64V-46M10 -46V-78C16 -76 17 -64 10 -60" stroke="{c}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", hold=(0, -146), c="teal", desc="yetkazib beruvchining termosumkasi")

prop("delivery-scooter", 270, 196, """
<path d="M80 -120L98 -28" stroke="#8E90AB" stroke-width="10"/>
<g fill="#35314F"><circle cx="-76" cy="-27" r="27"/><circle cx="98" cy="-27" r="27"/></g><g fill="#CFD2E0"><circle cx="-76" cy="-27" r="14"/><circle cx="98" cy="-27" r="14"/></g><g fill="#6E6B8E"><circle cx="-76" cy="-27" r="5"/><circle cx="98" cy="-27" r="5"/></g>
<path d="M-112 -44C-114 -78 -86 -92 -50 -92H4C12 -92 14 -82 16 -70C18 -56 24 -50 38 -50H48C60 -64 62 -118 68 -146H86C88 -114 94 -84 104 -62C84 -66 66 -52 62 -30H-44C-46 -52 -64 -60 -80 -58C-96 -56 -104 -50 -112 -44Z" fill="{c}"/>
<path d="M-44 -30C-46 -52 -64 -60 -80 -58C-96 -56 -104 -50 -112 -44C-112 -52 -110 -60 -106 -66C-80 -78 -40 -70 -20 -44H62C62 -40 62 -36 62 -30Z" fill="{c-}"/><path d="M80 -146H86C88 -114 94 -84 104 -62C96 -64 88 -62 82 -58C82 -86 82 -116 80 -146Z" fill="{c-}"/>
<path d="M66 -34C68 -64 126 -68 130 -32L120 -34C114 -52 84 -52 78 -32Z" fill="{c+}"/><path d="M70 -132C68 -112 64 -88 58 -68" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M78 -142L74 -160L54 -166" stroke="#4A4763" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M76 -160L82 -178" stroke="#4A4763" stroke-width="4"/><ellipse cx="84" cy="-184" rx="8" ry="10" fill="#A9BFE0"/><path d="M84 -150C94 -150 98 -144 98 -138C98 -132 92 -128 86 -130Z" fill="#FFE9A0"/>
<path d="M-54 -104H-2C10 -104 12 -90 2 -90H-54Z" fill="#4A4763"/><path d="M-120 -92H-44" stroke="#6E6B8E" stroke-width="6"/><circle cx="-112" cy="-72" r="6" fill="#E8596A"/>
<rect x="-132" y="-172" width="78" height="78" rx="8" fill="{c2}"/><path d="M-72 -172H-62C-57 -172 -54 -169 -54 -164V-102C-54 -97 -57 -94 -62 -94H-86C-72 -118 -68 -146 -72 -172Z" fill="{c2-}"/><rect x="-136" y="-176" width="86" height="14" rx="6" fill="{c2+}"/><circle cx="-94" cy="-130" r="17" fill="#FFFFFF"/><path d="M-102 -130L-96 -123L-85 -137" stroke="{c2}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", shadow=1, c="coral", c2="teal", desc="yetkazish skuteri, orqasida quti; o'ngga qaragan, o'rindiq y=-104")

# --- mehnat, xavfsizlik ------------------------------------------------------------------------------------------

prop("tool-belt", 190, 128, """
<g><rect x="-70" y="-116" width="9" height="50" rx="3" fill="#C98F62"/><path d="M-84 -122C-84 -128 -78 -128 -74 -128H-52C-46 -128 -42 -122 -40 -116H-60L-62 -112H-70L-72 -116H-84Z" fill="#8E90AB"/><path d="M-20 -96L-20 -112C-28 -118 -26 -128 -20 -128V-120H-12V-128C-6 -128 -4 -118 -12 -112V-80H-20Z" fill="#A9A9BD"/><path d="M49 -94V-76M72 -88V-76" stroke="#8E90AB" stroke-width="5"/><rect x="42" y="-124" width="14" height="32" rx="6" fill="#E8596A"/><rect x="51" y="-124" width="5" height="32" rx="2" fill="#CC4F69"/><rect x="66" y="-112" width="12" height="28" rx="5" fill="#FFD25E"/></g>
<path d="M-94 -92C-60 -78 60 -78 94 -92V-66C60 -52 -60 -52 -94 -66Z" fill="{c-}"/><path d="M-92 -86C-60 -73 60 -73 92 -86M-92 -71C-60 -58 60 -58 92 -71" stroke="{c+}" stroke-width="2" stroke-dasharray="5 4" fill="none"/>
<path d="M-84 -78H-36L-40 -8C-40 -3 -43 0 -48 0H-72C-77 0 -80 -3 -80 -8Z" fill="{c}"/><path d="M-50 -78H-36L-40 -8C-40 -3 -43 0 -48 0H-58C-50 -26 -48 -52 -50 -78Z" fill="{c-}"/><path d="M-84 -78H-36L-38 -54C-48 -46 -72 -46 -82 -54Z" fill="{c+}"/><circle cx="-60" cy="-56" r="4" fill="#F2B632"/>
<path d="M34 -80H86L82 -18C82 -12 78 -8 72 -8H48C42 -8 38 -12 38 -18Z" fill="{c}"/><path d="M72 -80H86L82 -18C82 -12 78 -8 72 -8H62C70 -30 74 -54 72 -80Z" fill="{c-}"/><path d="M58 -78V-14" stroke="{c-}" stroke-width="3"/><path d="M35 -64H85" stroke="{c+}" stroke-width="2" stroke-dasharray="5 4"/>
<rect x="-18" y="-92" width="36" height="32" rx="5" fill="#F2B632"/><rect x="-10" y="-84" width="20" height="16" rx="3" fill="{c-}"/><rect x="-2" y="-79" width="18" height="5" rx="2" fill="#FFE9AE"/>
""", c="brown", desc="asboblar kamari")

prop("hard-hat", 116, 76, """
<path d="M-46 -18C-48 -52 -28 -70 0 -70C30 -70 48 -50 48 -18Z" fill="{c}"/><path d="M22 -66C40 -58 48 -42 48 -18H22C32 -34 32 -52 22 -66Z" fill="{c-}"/>
<path d="M-10 -72C-10 -78 12 -78 12 -72L16 -18H-12Z" fill="{c+}"/><path d="M6 -76C10 -76 12 -74 12 -72L16 -18H6C10 -36 10 -58 6 -76Z" fill="{c}"/>
<path d="M-28 -58C-32 -46 -32 -32 -30 -20M32 -58C36 -46 36 -32 34 -20" stroke="{c--}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".7"/>
<path d="M-54 -20H50C58 -20 60 -4 50 -4C20 -12 -20 -12 -48 -2C-60 -2 -60 -18 -54 -20Z" fill="{c}"/><path d="M-57 -8C-24 -20 24 -20 56 -8C55 -5 53 -3 50 -4C20 -12 -20 -12 -48 -2C-53 -2 -56 -4 -57 -8Z" fill="{c-}"/>
<path d="M-40 -34C-39 -46 -34 -54 -28 -60" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", c="yellow")

prop("safety-vest", 122, 144, """
<path d="M-34 -138C-22 -122 22 -122 34 -138L30 -96H-30Z" fill="{c--}"/>
<path d="M-22 -142L-44 -138C-48 -116 -50 -106 -58 -94L-54 0H-3V-76Z" fill="{c}"/><path d="M22 -142L44 -138C48 -116 50 -106 58 -94L54 0H3V-76Z" fill="{c}"/><path d="M34 -140L44 -138C48 -116 50 -106 58 -94L54 0H30C40 -50 42 -100 34 -140Z" fill="{c-}"/>
<path d="M-57 -64H-3V-48H-56ZM57 -64H3V-48H56ZM-55 -34H-3V-18H-55ZM55 -34H3V-18H55Z" fill="{c2}"/><path d="M-39 -139L-27 -141L-20 -64H-36ZM39 -139L27 -141L20 -64H36Z" fill="{c2}"/>
<path d="M-57 -64H-3V-60H-57ZM57 -64H3V-60H57ZM-55 -34H-3V-30H-55ZM55 -34H3V-30H55Z" fill="#FFFFFF" opacity=".6"/><path d="M0 -76V0" stroke="{c--}" stroke-width="4"/><rect x="-3" y="-72" width="6" height="10" rx="2" fill="#6E6B8E"/>
<path d="M-22 -142L-2 -76M22 -142L2 -76" stroke="{c--}" stroke-width="4" stroke-linecap="round"/>
""", c="#FF8A3D", c2="#E6E9F2", desc="aks ettiruvchi nimcha")

prop("high-vis-sign", 170, 176, """
<path d="M-24 -40L-44 -2M24 -40L44 -2M0 -40V-4" stroke="#6E6B8E" stroke-width="8" stroke-linecap="round"/>
<path d="M-9 -169C-5 -177 5 -177 9 -169L82 -46C87 -38 82 -30 73 -30H-73C-82 -30 -87 -38 -82 -46Z" fill="{c2}"/><path d="M0 -175C4 -175 7 -173 9 -169L82 -46C87 -38 82 -30 73 -30H40Z" fill="{c2-}"/>
<path d="M0 -152L63 -44H-63Z" fill="{c}"/>
<g fill="#35314F"><circle cx="-2" cy="-112" r="9"/><path d="M-8 -101C-2 -104 6 -102 8 -96L10 -80L22 -70L18 -64L4 -72L-2 -84L-6 -72L4 -62L6 -46H-2L-6 -58L-16 -64L-24 -46H-32L-22 -72C-20 -86 -16 -96 -8 -101Z"/><path d="M16 -46C20 -60 40 -62 48 -46Z"/></g><path d="M4 -86L34 -58" stroke="#35314F" stroke-width="4" stroke-linecap="round"/>
<path d="M-70 -40L-14 -134" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".45"/>
""", shadow=1, c="yellow", c2="#FF7A45", desc="yo'l ishlari ogohlantirish belgisi")

prop("fire-extinguisher", 92, 154, """
<path d="M8 -128C44 -126 42 -86 38 -44" stroke="#35314F" stroke-width="7" fill="none"/><path d="M32 -50H44L48 -20H28Z" fill="#4A4763"/>
<path d="M-32 -96C-32 -112 -18 -118 -4 -118C10 -118 24 -112 24 -96V-10C24 -4 20 0 14 0H-22C-28 0 -32 -4 -32 -10Z" fill="{c}"/><path d="M8 -116C18 -113 24 -106 24 -96V-10C24 -4 20 0 14 0H0C12 -34 16 -80 8 -116Z" fill="{c-}"/>
<rect x="-13" y="-130" width="18" height="15" rx="3" fill="#8E90AB"/><path d="M-40 -152L10 -142C14 -141 14 -134 10 -134L-8 -136L-38 -144C-44 -146 -44 -152 -40 -152Z" fill="#4A4763"/><path d="M-36 -132L-10 -136V-128L-34 -124C-40 -124 -40 -131 -36 -132Z" fill="#35314F"/><circle cx="8" cy="-126" r="7" fill="#FFFFFF"/><path d="M8 -126L11 -129" stroke="#E8596A" stroke-width="2" stroke-linecap="round"/>
<rect x="-32" y="-74" width="56" height="44" fill="#FFFFFF"/><path d="M12 -74H24V-30H6C10 -44 12 -58 12 -74Z" fill="#E4E3EE"/><path d="M-4 -70C8 -60 8 -52 6 -46C2 -36 -14 -36 -16 -46C-18 -54 -12 -56 -12 -62C-6 -60 -4 -64 -4 -70Z" fill="{c}"/><path d="M-5 -52C0 -46 -1 -40 -5 -40C-10 -40 -10 -46 -5 -52Z" fill="#FFD25E"/>
<path d="M-24 -92C-24 -102 -18 -106 -12 -108" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", hold=(-22, -140), c="red")

prop("fire-hydrant", 124, 158, """
<rect x="-60" y="-94" width="26" height="32" rx="5" fill="{c-}"/><rect x="-62" y="-88" width="9" height="20" rx="3" fill="{c2}"/><rect x="34" y="-94" width="26" height="32" rx="5" fill="{c--}"/><rect x="53" y="-88" width="9" height="20" rx="3" fill="{c2-}"/>
<path d="M-34 -118H34V-14H-34Z" fill="{c}"/><path d="M14 -118H34V-14H6C18 -50 20 -88 14 -118Z" fill="{c-}"/><path d="M-36 -120C-36 -140 -16 -148 0 -148C16 -148 36 -140 36 -120Z" fill="{c}"/><path d="M10 -147C26 -144 36 -136 36 -120H16C20 -130 18 -140 10 -147Z" fill="{c-}"/>
<rect x="-7" y="-158" width="14" height="13" rx="3" fill="{c2}"/><rect x="-42" y="-124" width="84" height="12" rx="5" fill="{c+}"/><path d="M16 -124H37C40 -124 42 -122 42 -118C42 -114 40 -112 37 -112H14Z" fill="{c}"/>
<circle cx="0" cy="-78" r="22" fill="{c-}"/><circle cx="0" cy="-78" r="17" fill="{c2}"/><path d="M0 -87L8 -82V-73L0 -69L-8 -73V-82Z" fill="{c2--}"/>
<rect x="-46" y="-16" width="92" height="16" rx="5" fill="{c-}"/><rect x="-46" y="-16" width="92" height="6" rx="3" fill="{c+}"/><path d="M-26 -106V-34" stroke="{c++}" stroke-width="5" stroke-linecap="round"/><g fill="{c--}"><circle cx="-34" cy="-6" r="3"/><circle cx="0" cy="-6" r="3"/><circle cx="34" cy="-6" r="3"/></g>
""", shadow=1, c="red", c2="silver")

prop("alarm-bell", 164, 124, """
<path d="M-54 -96C-66 -80 -66 -52 -54 -36M-66 -108C-82 -84 -82 -48 -66 -24M54 -96C66 -80 66 -52 54 -36M66 -108C82 -84 82 -48 66 -24" stroke="{c2}" stroke-width="6" stroke-linecap="round" fill="none"/>
<rect x="-20" y="-30" width="40" height="30" rx="6" fill="#6E6B8E"/><rect x="6" y="-30" width="14" height="30" rx="6" fill="#5A5778"/><path d="M0 -14L26 -28" stroke="#CFD2E0" stroke-width="5" stroke-linecap="round"/><circle cx="29" cy="-30" r="7" fill="#CFD2E0"/>
<circle cx="0" cy="-72" r="46" fill="{c-}"/><circle cx="-2" cy="-74" r="42" fill="{c}"/><path d="M20 -110A42 42 0 0 1 -6 -32C22 -44 32 -80 20 -110Z" fill="{c-}"/><circle cx="-2" cy="-74" r="26" fill="none" stroke="{c-}" stroke-width="3"/>
<circle cx="-2" cy="-74" r="11" fill="#CFD2E0"/><circle cx="-2" cy="-74" r="5" fill="#8E90AB"/><path d="M-34 -80C-32 -94 -24 -102 -14 -106" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", c="red", c2="amber", desc="jiringlayotgan signal qo'ng'irog'i")

prop("siren", 156, 118, """
<path d="M-46 -76L-70 -90M-28 -98L-40 -116M0 -104V-118M28 -98L40 -116M46 -76L70 -90M-48 -50H-74M48 -50H74" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>
<path d="M-34 -26V-56C-34 -80 -18 -92 0 -92C18 -92 34 -80 34 -56V-26Z" fill="{c}"/><path d="M12 -90C26 -86 34 -74 34 -56V-26H10C22 -46 22 -70 12 -90Z" fill="{c-}"/>
<path d="M-14 -28V-50C-14 -66 14 -66 14 -50V-28Z" fill="{c++}"/><circle cx="0" cy="-48" r="8" fill="#FFFFFF"/><path d="M-25 -40V-56C-25 -68 -20 -76 -12 -80" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<rect x="-44" y="-30" width="88" height="14" rx="5" fill="#6E6B8E"/><path d="M-52 -18H52L56 0H-56Z" fill="#4A4763"/><path d="M-42 -12H-6" stroke="#8E90AB" stroke-width="4" stroke-linecap="round"/>
""", c="red", c2="amber", desc="aylanma signal chirog'i")

prop("camera-cctv", 164, 118, """
<rect x="52" y="-118" width="20" height="58" rx="6" fill="{c-}"/><rect x="52" y="-118" width="8" height="58" rx="4" fill="{c}"/><path d="M56 -92H20V-66" stroke="{c--}" stroke-width="10" stroke-linejoin="round" fill="none"/><circle cx="20" cy="-66" r="9" fill="{c--}"/>
<g transform="rotate(-18 0 -40)"><rect x="-58" y="-62" width="112" height="44" rx="10" fill="{c}"/><path d="M-50 -30H54V-28C54 -22 50 -18 44 -18H-48C-54 -18 -58 -22 -58 -28Z" fill="{c-}"/>
<path d="M-74 -72H50C56 -72 60 -68 60 -62V-56H-74Z" fill="{c2}"/><path d="M-74 -72H50C54 -72 57 -70 59 -67H-74Z" fill="{c2+}"/>
<rect x="-68" y="-56" width="20" height="34" rx="6" fill="#4A4763"/><ellipse cx="-68" cy="-39" rx="7" ry="14" fill="#2C2844"/><ellipse cx="-69" cy="-40" rx="4" ry="8" fill="#5B6FC4"/><ellipse cx="-70" cy="-44" rx="2" ry="3" fill="#CFE0FF"/><circle cx="-34" cy="-38" r="4" fill="#E8596A"/><path d="M-18 -42H30" stroke="{c-}" stroke-width="4" stroke-linecap="round"/></g>
""", c="#E6E8F2", c2="#7C86B8", desc="devor kuzatuv kamerasi, chapga-pastga qaragan")

prop("door-lock-code", 100, 160, """
<rect x="-32" y="-160" width="64" height="160" rx="16" fill="{c}"/><path d="M12 -160H16C26 -160 32 -154 32 -144V-16C32 -6 26 0 16 0H2C14 -50 18 -110 12 -160Z" fill="{c-}"/>
<rect x="-24" y="-150" width="48" height="24" rx="6" fill="#35314F"/><g fill="#6BE39B"><circle cx="-14" cy="-138" r="4"/><circle cx="-4" cy="-138" r="4"/><circle cx="6" cy="-138" r="4"/></g><circle cx="16" cy="-138" r="3" fill="#6E6B8E"/>
<g fill="{c++}"><circle cx="-16" cy="-112" r="7"/><circle cx="0" cy="-112" r="7"/><circle cx="16" cy="-112" r="7"/><circle cx="-16" cy="-95" r="7"/><circle cx="0" cy="-95" r="7"/><circle cx="16" cy="-95" r="7"/><circle cx="-16" cy="-78" r="7"/><circle cx="16" cy="-78" r="7"/></g><circle cx="0" cy="-78" r="7" fill="{c2}"/>
<circle cx="0" cy="-44" r="16" fill="{c--}"/><circle cx="0" cy="-44" r="10" fill="#CFD2E0"/><path d="M-4 -52H40C48 -52 50 -46 50 -44C50 -38 46 -36 40 -36H-4Z" fill="#CFD2E0"/><path d="M-4 -42H49C48 -38 46 -36 40 -36H-4Z" fill="#A9A9BD"/><circle cx="0" cy="-16" r="5" fill="#35314F"/>
""", c="#6E7398", c2="amber", desc="raqamsiz kod paneli va tutqich")

prop("metal-detector", 230, 340, """
<path d="M-88 -282H88V-272H-88Z" fill="{c--}"/><rect x="-112" y="-300" width="32" height="294" rx="8" fill="{c}"/><rect x="-92" y="-300" width="12" height="294" rx="6" fill="{c-}"/><rect x="80" y="-300" width="32" height="294" rx="8" fill="{c}"/><rect x="100" y="-300" width="12" height="294" rx="6" fill="{c-}"/>
<rect x="-104" y="-250" width="8" height="220" rx="4" fill="{c2}"/><rect x="88" y="-250" width="8" height="220" rx="4" fill="{c2}"/><path d="M-100 -240V-180M92 -240V-180" stroke="#6BE39B" stroke-width="4" stroke-linecap="round"/>
<rect x="-115" y="-338" width="230" height="60" rx="12" fill="{c2}"/><path d="M80 -338H103C110 -338 115 -333 115 -326V-290C115 -283 110 -278 103 -278H64C80 -298 84 -318 80 -338Z" fill="{c2-}"/><path d="M-96 -328H-30" stroke="{c2++}" stroke-width="5" stroke-linecap="round"/>
<rect x="-34" y="-322" width="68" height="28" rx="6" fill="#2C2844"/><path d="M-12 -308L-3 -300L14 -316" stroke="#6BE39B" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/><circle cx="64" cy="-308" r="9" fill="#E8596A"/><circle cx="-64" cy="-308" r="9" fill="#6BE39B"/>
<rect x="-115" y="-12" width="40" height="12" rx="4" fill="{c--}"/><rect x="75" y="-12" width="40" height="12" rx="4" fill="{c--}"/>
""", shadow=1, c="silver", c2="#5E6CA8", desc="o'tiladigan metall detektor darvozasi, ichi shaffof")

# --- madaniyat, san'at, O'zbekiston ------------------------------------------------------------------------------

prop("cinema-ticket", 142, 96, """
<g transform="rotate(10 0 -48)"><path d="M-58 -78H58V-62A10 10 0 0 0 58 -42V-26H-58V-42A10 10 0 0 0 -58 -62Z" fill="{c2}"/></g>
<g transform="rotate(-8 0 -46)"><path d="M-62 -76H62V-56A10 10 0 0 0 62 -36V-14H-62V-36A10 10 0 0 0 -62 -56Z" fill="{c}"/><path d="M42 -76H62V-56A10 10 0 0 0 62 -36V-14H28C40 -34 44 -56 42 -76Z" fill="{c-}"/>
<path d="M30 -72V-18" stroke="{c++}" stroke-width="3" stroke-dasharray="6 5"/><rect x="-42" y="-68" width="62" height="46" rx="5" fill="none" stroke="{c++}" stroke-width="3"/>
<path d="M-32 -44H-2V-30C-2 -28 -3 -27 -5 -27H-29C-31 -27 -32 -28 -32 -30Z" fill="#FFFFFF"/><path d="M-33 -53L-4 -61L-2 -53L-31 -45Z" fill="#35314F"/><path d="M-26 -55L-21 -48M-17 -57L-12 -51M-8 -60L-4 -53" stroke="#FFFFFF" stroke-width="3"/><path d="M6 -56V-34M12 -56V-42" stroke="{c++}" stroke-width="4" stroke-linecap="round"/>
<polygon points="0,-16 4,-6 15,-5 7,2 9,13 0,7 -9,13 -7,2 -15,-5 -4,-6" transform="translate(45 -45) scale(.6)" fill="#FFD25E"/></g>
""", c="red", c2="amber", desc="ikkita kino chiptasi")

prop("museum-frame", 230, 176, """
<rect x="-115" y="-176" width="230" height="176" rx="6" fill="{c-}"/><path d="M-115 -170C-115 -174 -113 -176 -109 -176H109C113 -176 115 -174 115 -170L96 -157H-96V-19L-115 -6Z" fill="{c+}"/><rect x="-103" y="-164" width="206" height="152" fill="{c}"/>
<rect x="-90" y="-151" width="180" height="126" fill="#BFE3F7"/><path d="M-90 -106H90V-80H-90Z" fill="#FFE3C2"/><circle cx="42" cy="-116" r="14" fill="#FFD25E"/>
<path d="M-90 -92L-52 -134L-24 -104L6 -132L44 -92L62 -108L90 -86V-70H-90Z" fill="#8E9BD6"/><path d="M-52 -134L-38 -119L-48 -112L-54 -118L-66 -118ZM6 -132L18 -119L8 -112L2 -118L-8 -118Z" fill="#FFFFFF"/>
<path d="M-90 -80C-50 -92 -20 -72 20 -80C50 -86 70 -78 90 -82V-25H-90Z" fill="#7CC08A"/><path d="M30 -80C0 -66 40 -58 -4 -44C-24 -38 -20 -30 -30 -25H26C30 -36 52 -44 44 -56C38 -64 28 -68 36 -81Z" fill="#7FC4EE"/>
<path d="M-90 -44C-70 -52 -50 -44 -40 -25H-90Z" fill="#4E9E70"/><path d="M-70 -48V-36" stroke="#7A4D33" stroke-width="5"/><path d="M-70 -92L-54 -46H-86Z" fill="#2F7D5B"/><path d="M68 -44V-32" stroke="#7A4D33" stroke-width="5"/><circle cx="68" cy="-56" r="15" fill="#46AB79"/><circle cx="63" cy="-61" r="6" fill="#8FD0A8"/>
<g fill="{c++}"><circle cx="-107" cy="-168" r="4"/><circle cx="107" cy="-168" r="4"/><circle cx="-107" cy="-8" r="4"/><circle cx="107" cy="-8" r="4"/></g>
""", c="gold", desc="ramkadagi manzara surati")

prop("sculpture", 130, 256, """
<rect x="-58" y="-16" width="116" height="16" rx="3" fill="{c2-}"/><rect x="-46" y="-92" width="92" height="78" fill="{c2}"/><path d="M22 -92H46V-14H14C24 -40 26 -66 22 -92Z" fill="{c2-}"/><rect x="-56" y="-104" width="112" height="14" rx="4" fill="{c2+}"/><rect x="-24" y="-62" width="48" height="20" rx="3" fill="#F2B632"/><path d="M-14 -55H14M-14 -49H6" stroke="#B9851E" stroke-width="3" stroke-linecap="round"/>
<path d="M-18 -118H18L22 -102H-22Z" fill="{c-}"/><path d="M-52 -128C-52 -148 -30 -154 -15 -160V-184H17V-160C32 -154 52 -148 52 -128C36 -116 18 -110 0 -110C-18 -110 -36 -116 -52 -128Z" fill="{c}"/><path d="M17 -174V-160C32 -154 52 -148 52 -128C36 -116 18 -110 0 -110C24 -122 28 -146 4 -160C10 -164 16 -168 17 -174Z" fill="{c-}"/>
<path d="M-52 -128C-50 -142 -40 -148 -30 -152C-18 -134 10 -124 40 -122C28 -114 14 -110 0 -110C-18 -110 -36 -116 -52 -128Z" fill="{c+}"/><path d="M-40 -142C-28 -126 -6 -116 20 -114M-46 -132C-34 -122 -20 -116 -4 -112" stroke="{c-}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-26 -214C-26 -238 28 -238 28 -214V-198C28 -180 14 -168 1 -168C-12 -168 -26 -180 -26 -198Z" fill="{c}"/><path d="M12 -230C22 -228 28 -222 28 -214V-198C28 -180 14 -168 1 -168C14 -184 18 -208 12 -230Z" fill="{c-}"/>
<g fill="{c-}"><circle cx="-24" cy="-216" r="9"/><circle cx="-22" cy="-230" r="11"/><circle cx="-8" cy="-240" r="13"/><circle cx="10" cy="-242" r="13"/><circle cx="24" cy="-230" r="12"/><circle cx="28" cy="-214" r="9"/></g><g fill="{c+}"><circle cx="-23" cy="-233" r="6"/><circle cx="-9" cy="-244" r="8"/><circle cx="8" cy="-246" r="7"/></g>
<path d="M-17 -206C-13 -203 -8 -203 -5 -206M8 -206C12 -203 17 -203 20 -206M1 -206L-3 -192H4M-7 -181C-2 -178 6 -178 10 -181" stroke="{c--}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", shadow=1, c="#EDEBF3", c2="#B9A7C9", desc="poydevordagi marmar byust")

prop("pottery", 222, 148, """
<path d="M34 -118C64 -118 62 -72 34 -66" stroke="{c-}" stroke-width="8" fill="none" transform="translate(-54 0)"/>
<path d="M-56 -144H-24L-28 -118C-28 -106 -4 -92 -4 -56C-4 -22 -20 0 -28 0H-52C-60 0 -76 -22 -76 -56C-76 -92 -52 -106 -52 -118Z" fill="{c}"/><path d="M-34 -144H-24L-28 -118C-28 -106 -4 -92 -4 -56C-4 -22 -20 0 -28 0H-42C-24 -24 -18 -60 -30 -92C-38 -106 -36 -122 -34 -144Z" fill="{c-}"/><rect x="-60" y="-148" width="40" height="9" rx="4" fill="{c+}"/>
<path d="M-74 -72C-52 -62 -28 -62 -6 -72L-4 -58C-28 -48 -52 -48 -76 -58Z" fill="#FFFFFF"/><path d="M-66 -68L-60 -54L-52 -65L-44 -52L-36 -65L-28 -52L-20 -65L-14 -56" stroke="{c}" stroke-width="3" fill="none"/><path d="M-51 -114H-29M-71 -40C-50 -32 -30 -32 -9 -40" stroke="#FFFFFF" stroke-width="3" fill="none"/>
<path d="M18 -96H42C40 -84 58 -76 58 -44C58 -18 46 0 40 0H20C14 0 2 -18 2 -44C2 -76 20 -84 18 -96Z" fill="{c2}"/><path d="M34 -96H42C40 -84 58 -76 58 -44C58 -18 46 0 40 0H30C44 -20 46 -52 36 -74C32 -82 34 -90 34 -96Z" fill="{c2-}"/><rect x="13" y="-101" width="34" height="8" rx="4" fill="{c2+}"/><path d="M4 -52C20 -46 40 -46 56 -52M4 -36C20 -30 40 -30 57 -36" stroke="{c2++}" stroke-width="4" fill="none"/>
<path d="M26 -52H110C108 -22 90 -8 82 -8H54C46 -8 28 -22 26 -52Z" fill="#FFFFFF"/><path d="M92 -52H110C108 -22 90 -8 82 -8H66C82 -18 92 -34 92 -52Z" fill="#DFE3F0"/><ellipse cx="68" cy="-52" rx="42" ry="8" fill="#EEF1F8"/><ellipse cx="68" cy="-51" rx="35" ry="5" fill="{c}"/><path d="M52 -8H84L86 0H50Z" fill="{c-}"/>
<path d="M34 -36C40 -26 46 -26 50 -35C54 -26 62 -25 67 -34C72 -25 80 -26 85 -35C89 -26 96 -26 102 -36" stroke="{c}" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M-66 -86C-64 -94 -58 -100 -53 -104" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", c="#2F86C9", c2="#CF7F55", desc="sopol idishlar: ko'za, guldon, kosa")

prop("loom", 250, 256, """
<rect x="-118" y="-10" width="34" height="10" rx="4" fill="{c--}"/><rect x="84" y="-10" width="34" height="10" rx="4" fill="{c--}"/>
<rect x="-84" y="-214" width="168" height="180" fill="#FFF6E0"/><path d="M-78 -216V-120M-66 -216V-120M-54 -216V-120M-42 -216V-120M-30 -216V-120M-18 -216V-120M-6 -216V-120M6 -216V-120M18 -216V-120M30 -216V-120M42 -216V-120M54 -216V-120M66 -216V-120M78 -216V-120" stroke="#D9C39A" stroke-width="3"/>
<rect x="-84" y="-126" width="168" height="92" fill="{c2}"/><path d="M-84 -114H84V-106H-84ZM-84 -52H84V-44H-84Z" fill="{c3}"/><path d="M-60 -98L-38 -79L-60 -60L-82 -79ZM0 -98L22 -79L0 -60L-22 -79ZM60 -98L82 -79L60 -60L38 -79Z" fill="{c3}"/><path d="M-60 -89L-48 -79L-60 -69L-72 -79ZM0 -89L12 -79L0 -69L-12 -79ZM60 -89L72 -79L60 -69L48 -79Z" fill="#2F86C9"/>
<path d="M-98 -146H98" stroke="{c-}" stroke-width="8" stroke-linecap="round"/><path d="M-36 -128C-20 -140 20 -140 36 -128C20 -118 -20 -118 -36 -128Z" fill="{c+}"/><path d="M-18 -129H18" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>
<rect x="-110" y="-250" width="18" height="246" rx="5" fill="{c}"/><rect x="92" y="-250" width="18" height="246" rx="5" fill="{c}"/><path d="M-96 -248V-6M106 -248V-6" stroke="{c-}" stroke-width="6"/>
<rect x="-125" y="-232" width="250" height="20" rx="10" fill="{c+}"/><rect x="-125" y="-220" width="250" height="8" rx="4" fill="{c}"/><rect x="-125" y="-40" width="250" height="18" rx="9" fill="{c}"/><rect x="-125" y="-30" width="250" height="8" rx="4" fill="{c-}"/><circle cx="-101" cy="-250" r="6" fill="{c+}"/><circle cx="101" cy="-250" r="6" fill="{c+}"/>
""", shadow=1, c="#B9794E", c2="red", c3="gold", desc="gilam to'qish dastgohi")

prop("carpet-uzbek", 260, 176, """
<path d="M-126 -170H-118M-126 -154H-118M-126 -138H-118M-126 -122H-118M-126 -106H-118M-126 -90H-118M-126 -74H-118M-126 -58H-118M-126 -42H-118M-126 -26H-118M-126 -8H-118M126 -170H118M126 -154H118M126 -138H118M126 -122H118M126 -106H118M126 -90H118M126 -74H118M126 -58H118M126 -42H118M126 -26H118M126 -8H118" stroke="#D9BE8C" stroke-width="5" stroke-linecap="round"/>
<rect x="-120" y="-176" width="240" height="176" rx="4" fill="{c}"/><rect x="-112" y="-168" width="224" height="160" fill="none" stroke="{c3}" stroke-width="3"/><rect x="-88" y="-144" width="176" height="112" fill="{c2}"/><rect x="-83" y="-139" width="166" height="102" fill="none" stroke="{c}" stroke-width="3"/>
<g fill="{c3}"><circle cx="-100" cy="-156" r="8"/><circle cx="-60" cy="-156" r="8"/><circle cx="-20" cy="-156" r="8"/><circle cx="20" cy="-156" r="8"/><circle cx="60" cy="-156" r="8"/><circle cx="100" cy="-156" r="8"/><circle cx="-100" cy="-20" r="8"/><circle cx="-60" cy="-20" r="8"/><circle cx="-20" cy="-20" r="8"/><circle cx="20" cy="-20" r="8"/><circle cx="60" cy="-20" r="8"/><circle cx="100" cy="-20" r="8"/><circle cx="-100" cy="-111" r="8"/><circle cx="-100" cy="-65" r="8"/><circle cx="100" cy="-111" r="8"/><circle cx="100" cy="-65" r="8"/></g>
<circle cx="0" cy="-88" r="40" fill="{c}"/><circle cx="0" cy="-88" r="31" fill="{c3}"/><path d="M0 -119L8 -96L31 -88L8 -80L0 -57L-8 -80L-31 -88L-8 -96Z" fill="{c2}"/><path d="M-20 -108L0 -98L20 -108L10 -88L20 -68L0 -78L-20 -68L-10 -88Z" fill="{c}"/><circle cx="0" cy="-88" r="7" fill="{c2}"/>
<g fill="{c}"><circle cx="-60" cy="-116" r="15"/><circle cx="60" cy="-116" r="15"/><circle cx="-60" cy="-60" r="15"/><circle cx="60" cy="-60" r="15"/></g><g fill="none" stroke="{c3+}" stroke-width="4"><circle cx="-60" cy="-116" r="8"/><circle cx="60" cy="-116" r="8"/><circle cx="-60" cy="-60" r="8"/><circle cx="60" cy="-60" r="8"/></g>
<path d="M-76 -88C-68 -98 -54 -98 -46 -88C-54 -78 -68 -78 -76 -88ZM76 -88C68 -98 54 -98 46 -88C54 -78 68 -78 76 -88Z" fill="#46AB79"/><path d="M-36 -128C-28 -136 -18 -134 -12 -128M36 -128C28 -136 18 -134 12 -128M-36 -48C-28 -40 -18 -42 -12 -48M36 -48C28 -40 18 -42 12 -48" stroke="#46AB79" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="#C23B4E", c2="ivory", c3="navy", desc="so'zana naqshli o'zbek gilami (tekis ko'rinish)")

prop("doppi", 108, 76, """
<path d="M-48 -26C-50 -48 -34 -60 -3 -76H3C34 -60 50 -48 48 -26C30 -14 -30 -14 -48 -26Z" fill="{c}"/><path d="M0 -76H3C34 -60 50 -48 48 -26C42 -22 34 -19 26 -18C28 -40 18 -60 0 -76Z" fill="{c-}"/><path d="M0 -76H-3C-34 -60 -50 -48 -48 -26C-42 -22 -34 -19 -26 -18C-28 -40 -18 -60 0 -76Z" fill="{c+}"/>
<path d="M0 -76C-18 -60 -28 -40 -26 -18M0 -76C18 -60 28 -40 26 -18" stroke="{c--}" stroke-width="2" fill="none"/>
<path d="M-3 -21C-17 -21 -21 -36 -12 -45C-5 -52 9 -50 12 -62C19 -52 18 -42 14 -35C10 -27 8 -21 -3 -21Z" fill="{c2}"/><path d="M-2 -27C-10 -27 -12 -36 -6 -40C0 -44 7 -42 11 -48" stroke="{c}" stroke-width="3" stroke-linecap="round" fill="none"/><circle cx="1" cy="-34" r="3" fill="{c}"/>
<path d="M-36 -27C-42 -30 -44 -37 -39 -42C-36 -45 -32 -46 -30 -51M36 -27C42 -30 44 -37 39 -42C36 -45 32 -46 30 -51" stroke="{c2}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-52 -28C-26 -13 26 -13 52 -28L50 -8C26 3 -26 3 -50 -8Z" fill="{c}"/><path d="M30 -20C38 -22 46 -24 52 -28L50 -8C44 -5 36 -3 28 -2C31 -8 32 -14 30 -20Z" fill="{c-}"/>
<path d="M-51 -26C-26 -11 26 -11 51 -26M-50 -9C-26 2 26 2 50 -9" stroke="{c2}" stroke-width="2" fill="none"/><path d="M-47 -10C-46 -20 -39 -18 -38 -7C-37 -17 -29 -15 -28 -5C-27 -14 -19 -13 -18 -3C-17 -13 -9 -12 -8 -2C-7 -12 7 -12 8 -2C9 -12 17 -13 18 -3C19 -13 27 -14 28 -5C29 -15 37 -17 38 -7C39 -18 46 -20 47 -10" stroke="{c2}" stroke-width="2" fill="none"/>
""", c="black", c2="white", desc="chust do'ppisi, qalampir nusxali")

prop("dutor", 76, 262, """
<path d="M-15 -238H15M-15 -226H12" stroke="{c--}" stroke-width="5" stroke-linecap="round"/><circle cx="-18" cy="-238" r="5" fill="{c2}"/><circle cx="18" cy="-226" r="5" fill="{c2}"/><path d="M-4 -226H15" stroke="{c--}" stroke-width="5"/>
<path d="M0 0C-26 0 -36 -20 -34 -42C-32 -66 -8 -78 -6 -100H6C8 -78 32 -66 34 -42C36 -20 26 0 0 0Z" fill="{c--}"/><path d="M0 -4C-20 -4 -29 -20 -28 -40C-26 -60 -6 -76 -5 -94H5C6 -76 26 -60 28 -40C29 -20 20 -4 0 -4Z" fill="{c2}"/><path d="M5 -94C6 -76 26 -60 28 -40C29 -20 20 -4 0 -4C16 -20 18 -46 4 -72Z" fill="{c2-}"/>
<rect x="-6" y="-254" width="12" height="172" rx="3" fill="{c}"/><rect x="1" y="-254" width="5" height="172" rx="2" fill="{c-}"/><path d="M-7 -262H7L9 -244H-9Z" fill="{c--}"/><path d="M-6 -206H6M-6 -190H6M-6 -175H6M-6 -161H6M-6 -148H6M-6 -136H6M-6 -125H6M-6 -115H6" stroke="{c++}" stroke-width="2"/>
<g fill="{c--}"><circle cx="-12" cy="-52" r="2"/><circle cx="12" cy="-52" r="2"/><circle cx="-16" cy="-44" r="2"/><circle cx="16" cy="-44" r="2"/><circle cx="-10" cy="-38" r="2"/><circle cx="10" cy="-38" r="2"/></g><rect x="-10" y="-26" width="20" height="5" rx="2" fill="{c--}"/><path d="M-2 -244V-12M2 -244V-12" stroke="#FFF6E0" stroke-width="1"/><path d="M-22 -40C-22 -50 -16 -58 -11 -64" stroke="{c2++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", hold=(0, -170), c="brown", c2="#E0A766", desc="ikki torli o'zbek cholg'usi")

prop("teahouse-tapchan", 400, 196, """
<g fill="{c-}"><rect x="-158" y="-170" width="316" height="10" rx="4"/><rect x="-158" y="-104" width="316" height="8"/></g><path d="M-140 -160V-100M-120 -160V-100M-100 -160V-100M-80 -160V-100M-60 -160V-100M-40 -160V-100M-20 -160V-100M0 -160V-100M20 -160V-100M40 -160V-100M60 -160V-100M80 -160V-100M100 -160V-100M120 -160V-100M140 -160V-100" stroke="{c}" stroke-width="7"/>
<path d="M-164 -182H-150V-90H-164ZM150 -182H164V-90H150Z" fill="{c-}"/><path d="M-158 -164L-192 -138V-126L-158 -152ZM158 -164L192 -138V-126L158 -152Z" fill="{c-}"/><circle cx="-157" cy="-186" r="8" fill="{c+}"/><circle cx="157" cy="-186" r="8" fill="{c}"/>
<path d="M-152 -112H152L186 -80H-186Z" fill="{c+}"/><path d="M-148 -122C-148 -127 -145 -128 -141 -128H141C145 -128 148 -127 148 -122V-106H-148Z" fill="{c2}"/><path d="M-104 -128H-82V-106H-104ZM-38 -128H-16V-106H-38ZM28 -128H50V-106H28ZM94 -128H116V-106H94Z" fill="{c3}"/>
<path d="M-150 -110H-100L-120 -84C-122 -80 -126 -78 -130 -78H-178C-184 -78 -184 -84 -181 -87ZM150 -110H100L120 -84C122 -80 126 -78 130 -78H178C184 -78 184 -84 181 -87Z" fill="{c2}"/><path d="M-158 -103H-106L-112 -95H-168ZM158 -103H106L112 -95H168Z" fill="{c3}"/>
<rect x="-146" y="-142" width="42" height="24" rx="11" fill="{c3+}" transform="rotate(-6 -125 -130)"/><rect x="104" y="-142" width="42" height="24" rx="11" fill="{c3+}" transform="rotate(6 125 -130)"/><path d="M-136 -130H-114M114 -130H136" stroke="#FFFFFF" stroke-width="3" stroke-dasharray="4 4"/>
<path d="M-52 -108L-56 -84M52 -108L56 -84" stroke="{c--}" stroke-width="8"/><rect x="-68" y="-118" width="136" height="13" rx="5" fill="{c}"/><rect x="-60" y="-118" width="120" height="4" rx="2" fill="{c++}"/>
<path d="M-6 -118C-20 -124 -18 -146 0 -146C18 -146 20 -124 6 -118ZM14 -136L28 -142L24 -130L14 -126Z" fill="#2F86C9"/><path d="M-14 -138C-24 -142 -26 -126 -14 -126" stroke="#2F86C9" stroke-width="4" fill="none"/><circle cx="0" cy="-149" r="4" fill="#F2B632"/><path d="M-12 -132H12" stroke="#FFFFFF" stroke-width="4" stroke-dasharray="4 3"/>
<path d="M-54 -128H-32C-33 -120 -38 -118 -43 -118C-48 -118 -53 -120 -54 -128Z" fill="#FFFFFF"/><path d="M34 -118C34 -130 62 -130 62 -118Z" fill="#E0A766"/><path d="M42 -122H54" stroke="#C98440" stroke-width="3" stroke-linecap="round"/>
<path d="M-196 -80H196V-60H-196Z" fill="{c}"/><rect x="-196" y="-68" width="392" height="9" fill="{c-}"/><path d="M-176 -73H-60M-30 -73H70M100 -73H176" stroke="{c++}" stroke-width="3" stroke-linecap="round" opacity=".6"/>
<path d="M-198 -146H-182V-22C-178 -16 -178 -8 -182 0H-198C-202 -8 -202 -16 -198 -22ZM182 -146H198V-22C202 -16 202 -8 198 0H182C178 -8 178 -16 182 -22Z" fill="{c}"/><path d="M-188 -146H-182V-22C-178 -16 -178 -8 -182 0H-188ZM192 -146H198V-22C202 -16 202 -8 198 0H192Z" fill="{c-}"/><circle cx="-190" cy="-150" r="9" fill="{c+}"/><circle cx="190" cy="-150" r="9" fill="{c+}"/><path d="M-150 -60H-138V-14H-150ZM138 -60H150V-14H138Z" fill="{c--}"/>
""", shadow=1, c="#B9794E", c2="red", c3="teal", desc="choyxona tapchani: ko'rpacha, xontaxta, choynak; o'tirish balandligi y=-85")

prop("chandelier", 240, 190, """
<path d="M0 -190V-150" stroke="{c-}" stroke-width="5" stroke-dasharray="7 3"/><path d="M-16 -190H16C14 -182 8 -178 0 -178C-8 -178 -14 -182 -16 -190Z" fill="{c}"/>
<path d="M0 -146C-22 -132 -92 -124 -104 -92M0 -146C22 -132 92 -124 104 -92" stroke="{c++}" stroke-width="3" stroke-dasharray="1 6" stroke-linecap="round" fill="none"/>
<path d="M0 -62C-40 -34 -104 -40 -104 -88M0 -62C40 -34 104 -40 104 -88M0 -56C-22 -40 -52 -48 -52 -82M0 -56C22 -40 52 -48 52 -82" stroke="{c}" stroke-width="7" fill="none"/>
<path d="M-8 -152H8C6 -138 14 -130 14 -118C14 -106 6 -102 6 -90C20 -86 22 -62 10 -50H-10C-22 -62 -20 -86 -6 -90C-6 -102 -14 -106 -14 -118C-14 -130 -6 -138 -8 -152Z" fill="{c}"/><path d="M2 -152H8C6 -138 14 -130 14 -118C14 -106 6 -102 6 -90C20 -86 22 -62 10 -50H0C8 -64 8 -78 0 -90C4 -104 6 -112 6 -120C4 -132 0 -140 2 -152Z" fill="{c-}"/>
<g fill="{c+}"><path d="M-118 -96H-90C-91 -84 -117 -84 -118 -96ZM118 -96H90C91 -84 117 -84 118 -96ZM-66 -90H-38C-39 -78 -65 -78 -66 -90ZM66 -90H38C39 -78 65 -78 66 -90Z"/></g>
<g fill="#FFF6E0"><rect x="-109" y="-120" width="10" height="25" rx="2"/><rect x="99" y="-120" width="10" height="25" rx="2"/><rect x="-57" y="-114" width="10" height="25" rx="2"/><rect x="47" y="-114" width="10" height="25" rx="2"/></g>
<g fill="#FFE07A" opacity=".45"><circle cx="-104" cy="-130" r="16"/><circle cx="104" cy="-130" r="16"/><circle cx="-52" cy="-124" r="16"/><circle cx="52" cy="-124" r="16"/></g><path d="M-104 -144C-96 -132 -98 -120 -104 -120C-110 -120 -112 -132 -104 -144ZM104 -144C112 -132 110 -120 104 -120C98 -120 96 -132 104 -144ZM-52 -138C-44 -126 -46 -114 -52 -114C-58 -114 -60 -126 -52 -138ZM52 -138C60 -126 58 -114 52 -114C46 -114 44 -126 52 -138Z" fill="#FFD25E"/>
<path d="M-104 -84L-98 -72L-104 -60L-110 -72ZM104 -84L110 -72L104 -60L98 -72ZM-52 -78L-46 -66L-52 -54L-58 -66ZM52 -78L58 -66L52 -54L46 -66ZM-76 -48L-71 -37L-76 -25L-81 -37ZM76 -48L81 -37L76 -25L71 -37ZM-30 -46L-25 -36L-30 -24L-35 -36ZM30 -46L35 -36L30 -24L25 -36ZM0 -48L10 -26L0 0L-10 -26Z" fill="{c2}"/><path d="M0 -48L10 -26L0 0Z" fill="{c2-}"/>
""", hold=(0, -186), c="gold", c2="sky", desc="shiftga osiladi; ustki markazi y=-190")

prop("wedding-rings", 120, 100, """
<circle cx="24" cy="-34" r="28" fill="none" stroke="{c-}" stroke-width="11"/><circle cx="24" cy="-35" r="28" fill="none" stroke="{c}" stroke-width="7"/>
<circle cx="-20" cy="-36" r="30" fill="none" stroke="{c-}" stroke-width="12"/><circle cx="-20" cy="-37" r="30" fill="none" stroke="{c+}" stroke-width="7"/>
<path d="M4 -54A28 28 0 0 1 32 -62" fill="none" stroke="{c-}" stroke-width="11"/><path d="M4 -54A28 28 0 0 1 32 -62" fill="none" stroke="{c}" stroke-width="7"/>
<path d="M-32 -72H-8L-12 -64H-28Z" fill="{c-}"/><path d="M-32 -100H-8L2 -88L-20 -66L-42 -88Z" fill="{c2}"/><path d="M-42 -88H-28L-20 -66ZM-32 -100H-20L-28 -88Z" fill="{c2++}"/><path d="M-12 -88H2L-20 -66ZM-20 -100H-8L-12 -88Z" fill="{c2-}"/>
<path d="M-46 -46C-44 -54 -40 -59 -34 -62" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M50 -92L53 -84L60 -81L53 -78L50 -70L47 -78L40 -81L47 -84Z" fill="#FFD98A"/>
""", c="gold", c2="sky")

prop("wedding-arch", 320, 350, """
<path d="M-126 0V-196C-126 -366 126 -366 126 -196V0" stroke="{c-}" stroke-width="13" fill="none"/><path d="M-129 0V-196C-129 -362 122 -362 122 -196V0" stroke="{c}" stroke-width="7" fill="none"/>
<path d="M-116 -258C-60 -216 -30 -260 0 -300C30 -260 60 -216 116 -258C100 -290 60 -322 0 -324C-60 -322 -100 -290 -116 -258Z" fill="{c}"/><path d="M-104 -262C-60 -230 -34 -270 -10 -306M104 -262C60 -230 34 -270 10 -306M-84 -284C-56 -266 -38 -290 -20 -312M84 -284C56 -266 38 -290 20 -312" stroke="{c-}" stroke-width="3" fill="none"/>
<path d="M-124 -250C-100 -190 -98 -120 -146 -8H-102C-82 -90 -78 -190 -104 -262ZM124 -250C100 -190 98 -120 146 -8H102C82 -90 78 -190 104 -262Z" fill="{c}"/><path d="M-106 -250C-88 -180 -94 -90 -120 -8H-102C-82 -90 -78 -190 -104 -262ZM106 -250C88 -180 94 -90 120 -8H102C82 -90 78 -190 104 -262Z" fill="{c-}"/>
<path d="M-150 -196C-160 -230 -146 -280 -104 -306C-110 -326 -64 -350 -40 -338C-20 -354 20 -354 40 -338C64 -350 110 -326 104 -306C146 -280 160 -230 150 -196C138 -206 124 -236 108 -262C70 -302 30 -316 0 -316C-30 -316 -70 -302 -108 -262C-124 -236 -138 -206 -150 -196Z" fill="#7CC08A"/>
<g fill="{c2}"><circle cx="-126" cy="-248" r="19"/><circle cx="-88" cy="-296" r="18"/><circle cx="-34" cy="-322" r="17"/><circle cx="34" cy="-322" r="17"/><circle cx="88" cy="-296" r="18"/><circle cx="126" cy="-248" r="19"/></g><g fill="{c2++}"><circle cx="-108" cy="-274" r="15"/><circle cx="-62" cy="-314" r="15"/><circle cx="0" cy="-328" r="18"/><circle cx="62" cy="-314" r="15"/><circle cx="108" cy="-274" r="15"/><circle cx="-138" cy="-218" r="13"/><circle cx="138" cy="-218" r="13"/></g>
<g fill="{c2-}"><circle cx="-126" cy="-248" r="7"/><circle cx="-88" cy="-296" r="7"/><circle cx="-34" cy="-322" r="6"/><circle cx="34" cy="-322" r="6"/><circle cx="88" cy="-296" r="7"/><circle cx="126" cy="-248" r="7"/></g><g fill="#FFD25E"><circle cx="-108" cy="-274" r="5"/><circle cx="-62" cy="-314" r="5"/><circle cx="0" cy="-328" r="6"/><circle cx="62" cy="-314" r="5"/><circle cx="108" cy="-274" r="5"/></g>
<path d="M-158 0C-158 -20 -142 -30 -128 -26C-112 -32 -96 -20 -96 0ZM96 0C96 -20 112 -32 128 -26C142 -30 158 -20 158 0Z" fill="#7CC08A"/><g fill="{c2}"><circle cx="-142" cy="-16" r="11"/><circle cx="-112" cy="-16" r="11"/><circle cx="142" cy="-16" r="11"/><circle cx="112" cy="-16" r="11"/></g><circle cx="-127" cy="-24" r="10" fill="{c2++}"/><circle cx="127" cy="-24" r="10" fill="{c2++}"/>
""", shadow=1, c="white", c2="pink", desc="gulli to'y arkasi, ichida juftlik turadi")

prop("wedding-cake", 160, 218, """
<path d="M0 -190L-12 -202C-20 -212 -6 -222 0 -211C6 -222 20 -212 12 -202Z" fill="{c2}"/><path d="M0 -190V-172" stroke="#F2B632" stroke-width="4"/>
<path d="M-28 -172H28V-124H-28Z" fill="{c}"/><path d="M14 -172H28V-124H10C16 -138 18 -156 14 -172Z" fill="{c-}"/><path d="M-46 -124H46V-72H-46Z" fill="{c}"/><path d="M26 -124H46V-72H20C28 -88 30 -106 26 -124Z" fill="{c-}"/><path d="M-64 -72H64V-14H-64Z" fill="{c}"/><path d="M40 -72H64V-14H32C42 -32 44 -52 40 -72Z" fill="{c-}"/>
<path d="M-31 -174C-31 -178 31 -178 31 -174V-162C25 -154 19 -154 15 -162C9 -154 3 -154 0 -162C-4 -154 -10 -154 -15 -162C-20 -154 -26 -154 -31 -162ZM-49 -126C-49 -130 49 -130 49 -126V-113C43 -104 35 -104 29 -113C23 -104 16 -104 10 -113C4 -104 -4 -104 -10 -113C-16 -104 -23 -104 -29 -113C-35 -104 -43 -104 -49 -113ZM-67 -74C-67 -78 67 -78 67 -74V-60C61 -50 53 -50 48 -60C42 -50 34 -50 29 -60C23 -50 15 -50 10 -60C4 -50 -4 -50 -10 -60C-15 -50 -23 -50 -29 -60C-34 -50 -42 -50 -48 -60C-53 -50 -61 -50 -67 -60Z" fill="{c2++}"/>
<path d="M-26 -128H26M-44 -78H44M-62 -20H62" stroke="{c2+}" stroke-width="6" stroke-dasharray=".1 9" stroke-linecap="round"/>
<path d="M-80 -14H80C78 -4 60 -4 40 -4V0H-40V-4C-60 -4 -78 -4 -80 -14Z" fill="#CFD2E0"/><path d="M-80 -14H80L76 -8H-76Z" fill="#EEF0F7"/>
<path d="M-54 -130C-46 -142 -36 -140 -30 -130C-38 -122 -48 -122 -54 -130ZM30 -82C40 -94 54 -92 62 -80C50 -72 38 -74 30 -82ZM-70 -26C-60 -38 -48 -34 -42 -24C-52 -16 -64 -18 -70 -26Z" fill="#7CC08A"/><g fill="{c2}"><circle cx="-34" cy="-134" r="11"/><circle cx="36" cy="-88" r="12"/><circle cx="-48" cy="-30" r="12"/></g><g fill="{c2+}"><circle cx="-20" cy="-130" r="9"/><circle cx="51" cy="-82" r="10"/><circle cx="-33" cy="-25" r="10"/></g><g fill="{c2-}"><circle cx="-34" cy="-134" r="4"/><circle cx="36" cy="-88" r="5"/><circle cx="-48" cy="-30" r="5"/></g>
""", c="white", c2="pink", desc="uch qavatli to'y torti")

prop("baby-cradle", 200, 160, """
<path d="M-98 -28C-60 6 60 6 98 -28" stroke="{c-}" stroke-width="11" stroke-linecap="round" fill="none"/>
<path d="M-70 -10L-76 -58H-62L-56 -6ZM70 -10L76 -58H62L56 -6Z" fill="{c-}"/>
<path d="M-90 -92C-98 -138 -64 -160 -26 -156C-32 -136 -34 -112 -30 -92Z" fill="{c2}"/><path d="M-56 -154C-46 -157 -36 -157 -26 -156C-32 -136 -34 -112 -30 -92H-46C-52 -114 -54 -136 -56 -154Z" fill="{c2-}"/><path d="M-26 -156C-20 -155 -18 -150 -20 -146C-26 -128 -26 -110 -24 -92H-32C-36 -112 -34 -136 -26 -156Z" fill="#FFFFFF"/>
<path d="M-34 -92C-34 -108 -2 -110 2 -92Z" fill="#FFFFFF"/><path d="M-6 -92C6 -116 40 -110 56 -112C74 -114 86 -104 88 -92Z" fill="{c3}"/><path d="M36 -110C44 -111 50 -111 56 -112C74 -114 86 -104 88 -92H50C48 -100 44 -106 36 -110Z" fill="{c3-}"/>
<path d="M-94 -92H94L78 -34C76 -28 72 -26 66 -26H-66C-72 -26 -76 -28 -78 -34Z" fill="{c}"/><path d="M62 -92H94L78 -34C76 -28 72 -26 66 -26H40C54 -46 62 -68 62 -92Z" fill="{c-}"/>
<path d="M-56 -80L-50 -38M-28 -80L-25 -38M0 -80V-38M28 -80L25 -38M56 -80L50 -38" stroke="{c-}" stroke-width="4" stroke-linecap="round"/><rect x="-100" y="-98" width="200" height="13" rx="6" fill="{c+}"/>
<path d="M8 -98H70V-70C62 -60 54 -60 50 -70C44 -60 34 -60 30 -70C24 -60 14 -60 8 -70Z" fill="{c3+}"/><g fill="#FFFFFF"><circle cx="24" cy="-82" r="4"/><circle cx="40" cy="-76" r="4"/><circle cx="56" cy="-84" r="4"/></g><path d="M0 -53L-7 -60C-12 -66 -4 -72 0 -66C4 -72 12 -66 7 -60Z" transform="translate(-14 0)" fill="{c2}"/>
""", shadow=1, c="#D39A6A", c2="sky", c3="yellow", desc="tebranma belanchak, ichi bo'sh (yostiq va adyol)")

prop("beshik", 210, 160, """
<path d="M-98 -8C-94 4 -58 4 -54 -8M98 -8C94 4 58 4 54 -8" stroke="{c-}" stroke-width="9" stroke-linecap="round" fill="none"/>
<path d="M-90 -6L-92 -110C-92 -134 -60 -134 -60 -110L-62 -6H-72V-40H-80V-6ZM90 -6L92 -110C92 -134 60 -134 60 -110L62 -6H72V-40H80V-6Z" fill="{c}"/><path d="M-68 -124C-62 -121 -60 -116 -60 -110L-62 -6H-68ZM84 -124C90 -121 92 -116 92 -110L90 -6H84Z" fill="{c-}"/>
<rect x="-100" y="-136" width="200" height="12" rx="6" fill="{c+}"/><circle cx="-100" cy="-130" r="8" fill="{c3}"/><circle cx="100" cy="-130" r="8" fill="{c3}"/>
<rect x="-62" y="-60" width="124" height="18" rx="4" fill="{c-}"/><path d="M-60 -76C-30 -84 30 -84 60 -76V-56H-60Z" fill="{c3}"/>
<path d="M-54 -138C-54 -144 54 -144 54 -138L62 -54C54 -46 46 -46 38 -54C30 -46 22 -46 13 -54C5 -46 -5 -46 -13 -54C-22 -46 -30 -46 -38 -54C-46 -46 -54 -46 -62 -54Z" fill="{c2}"/><path d="M26 -142C42 -142 54 -141 54 -138L62 -54C54 -46 46 -46 38 -54C36 -84 32 -114 26 -142Z" fill="{c2-}"/><path d="M-59 -76C-30 -68 30 -68 60 -76" stroke="{c3}" stroke-width="5" fill="none"/>
<circle cx="-2" cy="-106" r="18" fill="{c3}"/><circle cx="-2" cy="-106" r="12" fill="#FFFFFF"/><circle cx="-2" cy="-106" r="6" fill="{c2}"/><g fill="{c3}"><circle cx="-36" cy="-118" r="6"/><circle cx="-38" cy="-92" r="6"/><circle cx="32" cy="-118" r="6"/><circle cx="36" cy="-92" r="6"/></g>
<g fill="{c3}"><rect x="-84" y="-104" width="16" height="6" rx="3"/><rect x="-83" y="-92" width="14" height="6" rx="3"/><rect x="68" y="-104" width="16" height="6" rx="3"/><rect x="69" y="-92" width="14" height="6" rx="3"/></g>
""", shadow=1, c="#C7814F", c2="#C23B4E", c3="gold", desc="o'zbek beshigi, ustiga mato yopilgan")

prop("birthday-table", 380, 340, """
<path d="M-140 -120C-150 -170 -146 -200 -150 -236M-112 -120C-118 -160 -112 -180 -108 -210M140 -120C150 -170 146 -200 150 -240M112 -120C116 -160 110 -180 106 -206" stroke="#B9B8CC" stroke-width="2" fill="none"/>
<path d="M-150 -330C-124 -330 -112 -308 -116 -286C-120 -262 -138 -248 -150 -244C-162 -248 -180 -262 -184 -286C-188 -308 -176 -330 -150 -330Z" fill="{c2}"/><path d="M-106 -288C-86 -288 -76 -270 -78 -252C-81 -232 -96 -220 -106 -216C-116 -220 -131 -232 -134 -252C-136 -270 -126 -288 -106 -288Z" fill="#FFD25E"/><path d="M150 -334C176 -334 188 -312 184 -290C180 -266 162 -252 150 -248C138 -252 120 -266 116 -290C112 -312 124 -334 150 -334Z" fill="{c3}"/><path d="M106 -286C126 -286 136 -268 134 -250C131 -230 116 -218 106 -214C96 -218 81 -230 78 -250C76 -268 86 -286 106 -286Z" fill="#46AB79"/>
<g fill="#FFFFFF" opacity=".55"><ellipse cx="-164" cy="-306" rx="6" ry="10" transform="rotate(25 -164 -306)"/><ellipse cx="-117" cy="-268" rx="5" ry="8" transform="rotate(25 -117 -268)"/><ellipse cx="136" cy="-310" rx="6" ry="10" transform="rotate(25 136 -310)"/><ellipse cx="95" cy="-266" rx="5" ry="8" transform="rotate(25 95 -266)"/></g>
<path d="M-140 -20L-146 0M140 -20L146 0" stroke="#9A6244" stroke-width="12"/>
<path d="M-168 -122H168L178 -30C166 -16 152 -16 140 -28C126 -14 110 -14 98 -26C84 -12 68 -12 56 -24C42 -12 26 -12 14 -24C0 -12 -16 -12 -28 -24C-42 -12 -58 -12 -70 -26C-84 -14 -100 -14 -112 -28C-126 -16 -140 -16 -152 -28C-160 -20 -170 -22 -178 -30Z" fill="{c}"/><path d="M110 -122H168L178 -30C166 -16 152 -16 140 -28C126 -14 110 -14 98 -26C112 -54 116 -90 110 -122Z" fill="{c-}"/><rect x="-172" y="-128" width="344" height="14" rx="7" fill="{c+}"/>
<g fill="#FFFFFF" opacity=".7"><circle cx="-130" cy="-86" r="6"/><circle cx="-86" cy="-60" r="6"/><circle cx="-44" cy="-90" r="6"/><circle cx="0" cy="-58" r="6"/><circle cx="46" cy="-90" r="6"/><circle cx="88" cy="-60" r="6"/><circle cx="134" cy="-86" r="6"/></g>
<rect x="-60" y="-134" width="120" height="8" rx="4" fill="#CFD2E0"/><rect x="-50" y="-178" width="100" height="46" rx="5" fill="#FFF1D6"/><rect x="-34" y="-212" width="68" height="36" rx="5" fill="#FFF1D6"/><path d="M-50 -178H50V-166C42 -156 34 -156 28 -166C20 -156 12 -156 6 -166C-2 -156 -12 -156 -18 -166C-24 -156 -44 -152 -50 -166ZM-34 -212H34V-202C26 -194 18 -194 12 -202C6 -194 -6 -194 -12 -202C-18 -194 -28 -194 -34 -202Z" fill="{c2}"/><path d="M-20 -212V-232M0 -212V-234M20 -212V-232" stroke="{c3}" stroke-width="6"/><path d="M-20 -248C-14 -240 -15 -233 -20 -233C-25 -233 -26 -240 -20 -248ZM0 -250C6 -242 5 -235 0 -235C-5 -235 -6 -242 0 -250ZM20 -248C26 -240 25 -233 20 -233C15 -233 14 -240 20 -248Z" fill="#FFA24A"/>
<rect x="-146" y="-172" width="58" height="46" rx="4" fill="{c3}"/><rect x="-122" y="-172" width="10" height="46" fill="#FFD25E"/><path d="M-117 -172C-140 -192 -140 -166 -117 -172C-94 -192 -94 -166 -117 -172Z" fill="#FFD25E"/><path d="M84 -164H108L104 -128H88ZM120 -158H144L140 -128H124Z" fill="#FFA24A"/><path d="M84 -164H108L107 -156H85ZM120 -158H144L143 -150H121Z" fill="#FFFFFF"/><path d="M98 -162L106 -180M134 -156L142 -174" stroke="#E8596A" stroke-width="4" stroke-linecap="round"/>
""", shadow=1, c="lilac", c2="pink", c3="blue", desc="tug'ilgan kun dasturxoni: tort, sovg'a, sharlar; stol usti y=-126")

prop("family-tree", 350, 350, """
<path d="M-20 -110C-14 -60 -20 -20 -52 0H52C20 -20 14 -60 20 -110Z" fill="#8A5A3C"/><path d="M4 -110C4 -60 8 -20 26 0H52C20 -20 14 -60 20 -110Z" fill="#6E4430"/>
<g fill="{c-}"><circle cx="-112" cy="-176" r="58"/><circle cx="112" cy="-176" r="58"/><circle cx="0" cy="-150" r="66"/></g><g fill="{c}"><circle cx="-100" cy="-256" r="72"/><circle cx="100" cy="-256" r="72"/><circle cx="0" cy="-276" r="72"/><circle cx="-90" cy="-196" r="56"/><circle cx="90" cy="-196" r="56"/><circle cx="0" cy="-190" r="78"/></g><circle cx="-124" cy="-298" r="16" fill="{c+}" opacity=".6"/><circle cx="-6" cy="-334" r="10" fill="{c+}" opacity=".6"/>
<path d="M-118 -280H-46M46 -280H118M-82 -280V-198M82 -280V-198M-82 -198H82M0 -198V-116" stroke="#FFF1D6" stroke-width="6" fill="none"/>
<g fill="#FFF6E0"><circle cx="-118" cy="-280" r="27"/><circle cx="-46" cy="-280" r="27"/><circle cx="46" cy="-280" r="27"/><circle cx="118" cy="-280" r="27"/><circle cx="-82" cy="-198" r="29"/><circle cx="82" cy="-198" r="29"/><circle cx="0" cy="-116" r="29"/></g>
<path d="M-136 -262C-132 -276 -104 -276 -100 -262C-108 -252 -128 -252 -136 -262ZM100 -262C104 -276 132 -276 136 -262C128 -252 108 -252 100 -262Z" fill="#5B8DEF"/><path d="M-64 -262C-60 -276 -32 -276 -28 -262C-36 -252 -56 -252 -64 -262ZM28 -262C32 -276 60 -276 64 -262C56 -252 36 -252 28 -262Z" fill="#8A6BF7"/><path d="M-102 -179C-98 -194 -66 -194 -62 -179C-72 -168 -92 -168 -102 -179Z" fill="#E8596A"/><path d="M62 -179C66 -194 98 -194 102 -179C92 -168 72 -168 62 -179Z" fill="#FFB347"/><path d="M-20 -97C-16 -112 16 -112 20 -97C10 -86 -10 -86 -20 -97Z" fill="#3FA7A3"/>
<g fill="#CFD2E0"><circle cx="-118" cy="-291" r="12"/><circle cx="-46" cy="-290" r="14"/><circle cx="-46" cy="-304" r="6"/><circle cx="46" cy="-290" r="14"/><circle cx="118" cy="-291" r="12"/></g><circle cx="-82" cy="-210" r="13" fill="#4A3230"/><path d="M66 -190C62 -230 102 -230 98 -190Z" fill="#7A4D33"/><circle cx="0" cy="-128" r="13" fill="#4A3230"/>
<g fill="#F3C9A5"><circle cx="-118" cy="-286" r="10"/><circle cx="-46" cy="-285" r="10"/><circle cx="46" cy="-285" r="10"/><circle cx="118" cy="-286" r="10"/><circle cx="-82" cy="-205" r="11"/><circle cx="82" cy="-204" r="11"/><circle cx="0" cy="-123" r="11"/></g>
<path d="M-121 -282C-119 -280 -117 -280 -115 -282M-49 -281C-47 -279 -45 -279 -43 -281M43 -281C45 -279 47 -279 49 -281M115 -282C117 -280 119 -280 121 -282M-85 -201C-83 -199 -81 -199 -79 -201M79 -200C81 -198 83 -198 85 -200M-4 -119C-2 -116 2 -116 4 -119" stroke="#A85F55" stroke-width="2" stroke-linecap="round" fill="none"/>
""", shadow=1, c="green", desc="oila shajarasi: bobo-buvilar, ota-ona, bola")

prop("handwritten-letter", 116, 132, """
<path d="M-50 -128L46 -132L52 -8L-44 -2Z" fill="{c-}"/><path d="M-52 -130H46V-4H-52Z" fill="{c}"/><path d="M-52 -88H46M-52 -46H46" stroke="{c-}" stroke-width="2"/>
<path d="M-40 -114C-36 -124 -30 -122 -32 -114C-28 -120 -24 -120 -22 -114C-18 -120 -12 -118 -8 -115" stroke="{c2}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-40 -96C-36 -102 -34 -92 -30 -98C-26 -104 -24 -92 -20 -97C-14 -103 -12 -92 -6 -98C0 -102 2 -92 8 -97C14 -102 16 -92 22 -97C26 -101 30 -94 34 -97M-40 -80C-34 -86 -32 -76 -26 -81C-20 -87 -18 -76 -12 -81C-6 -86 -4 -76 2 -81C8 -87 10 -76 16 -81C22 -86 26 -78 30 -80M-40 -64C-36 -70 -34 -60 -28 -65C-22 -70 -20 -60 -14 -65C-8 -70 -6 -60 0 -65C6 -70 8 -60 14 -65C20 -70 28 -62 34 -65M-40 -38C-34 -44 -32 -34 -26 -39C-20 -44 -18 -34 -12 -39C-6 -44 -2 -36 4 -38" stroke="{c2}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-28 -12L-36 -20C-42 -27 -33 -33 -28 -26C-23 -33 -14 -27 -20 -20Z" fill="{c3}"/>
<path d="M10 -12L16 -28L50 -72C56 -78 62 -72 58 -66L24 -20Z" fill="#35314F"/><path d="M10 -12L16 -28L24 -20Z" fill="#F2B632"/><path d="M36 -54L44 -47M20 -28L50 -66" stroke="#8E90AB" stroke-width="3" stroke-linecap="round"/><path d="M10 -13C2 -8 -2 -16 -8 -12" stroke="{c2}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="#FFF3D9", c2="navy", c3="red", desc="qo'lda yozilgan xat va ruchka")

prop("message-bottle", 176, 116, """
<path d="M-88 -26C-70 -40 -54 -40 -38 -28C-20 -42 0 -42 16 -28C34 -42 54 -42 70 -28C78 -34 84 -34 88 -32V-8C88 -3 84 0 78 0H-78C-84 0 -88 -3 -88 -8Z" fill="{c3-}"/>
<g transform="rotate(-24 0 -54)"><path d="M-62 -78H16C30 -78 32 -66 44 -64H64V-44H44C32 -42 30 -30 16 -30H-62C-70 -30 -74 -34 -74 -42V-66C-74 -74 -70 -78 -62 -78Z" fill="{c}" opacity=".85"/>
<rect x="-54" y="-68" width="66" height="28" rx="4" fill="#FFF1D6"/><path d="M-54 -50H12V-44C12 -42 10 -40 8 -40H-50C-52 -40 -54 -42 -54 -44Z" fill="#EBD3B4"/><ellipse cx="12" cy="-54" rx="6" ry="14" fill="#EBD3B4"/><ellipse cx="12" cy="-54" rx="3" ry="8" fill="#C9A57E"/><rect x="-28" y="-69" width="9" height="30" rx="2" fill="{c2}"/>
<path d="M-62 -78H16C30 -78 32 -66 44 -64H64V-60H44C30 -62 28 -72 14 -72H-60C-66 -72 -70 -70 -74 -66C-74 -74 -70 -78 -62 -78Z" fill="{c++}" opacity=".8"/><path d="M-74 -42C-70 -36 -66 -35 -60 -35H14C28 -35 32 -46 44 -48H64V-44H44C32 -42 30 -30 16 -30H-62C-70 -30 -74 -34 -74 -42Z" fill="{c-}" opacity=".8"/>
<rect x="58" y="-68" width="9" height="28" rx="4" fill="{c-}"/><path d="M66 -63H82C86 -63 86 -45 82 -45H66Z" fill="#C98F62"/></g>
<path d="M-88 -18C-72 -30 -56 -30 -40 -18C-22 -30 -4 -30 12 -18C30 -30 50 -30 66 -18C74 -24 82 -25 88 -23V-8C88 -3 84 0 78 0H-78C-84 0 -88 -3 -88 -8Z" fill="{c3}"/><path d="M-60 -10H-36M10 -8H40M56 -12H70" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".7"/>
""", c="#9BD6C4", c2="red", c3="#6DB8EA", desc="to'lqin ustidagi xatli shisha")

prop("time-capsule", 198, 170, """
<path d="M-92 -8C-84 -34 -60 -44 -40 -40C-20 -48 24 -48 42 -40C64 -46 86 -32 92 -8C92 2 -92 2 -92 -8Z" fill="#8A5A3C"/><path d="M-44 -36C-44 -48 44 -48 44 -36C44 -26 -44 -26 -44 -36Z" fill="#5C3A2B"/>
<rect x="-30" y="-150" width="26" height="42" rx="3" fill="#FFFFFF" transform="rotate(-10 -17 -128)"/><rect x="-27" y="-146" width="20" height="24" rx="2" fill="#9FD3F5" transform="rotate(-10 -17 -128)"/><rect x="0" y="-146" width="30" height="40" rx="3" fill="#FFE7BE" transform="rotate(9 14 -126)"/><path d="M8 -138L26 -135M7 -131L24 -128M6 -124L18 -122" stroke="#B08A5E" stroke-width="3" stroke-linecap="round"/>
<path d="M-38 -108H38V-30C24 -22 -24 -22 -38 -30Z" fill="{c}"/><path d="M16 -108H38V-30C30 -26 20 -25 8 -24C20 -48 22 -80 16 -108Z" fill="{c-}"/><path d="M-43 -112H43V-98H-43Z" fill="{c-}"/><path d="M-43 -112H43V-107H-43Z" fill="{c++}"/><path d="M-30 -92V-40" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
<circle cx="2" cy="-68" r="21" fill="{c2}"/><circle cx="2" cy="-68" r="16" fill="#FFFFFF"/><path d="M2 -79V-68L10 -63" stroke="#35314F" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M46 -120C50 -146 82 -152 94 -128L50 -108Z" fill="{c}"/><path d="M74 -142C82 -142 90 -138 94 -128L62 -113C76 -122 80 -132 74 -142Z" fill="{c-}"/><path d="M46 -114L95 -136L98 -128L50 -106Z" fill="{c--}"/>
<path d="M-46 -32C-30 -20 30 -20 46 -32C70 -34 88 -24 92 -8C92 2 -92 2 -92 -8C-86 -26 -70 -34 -46 -32Z" fill="#A9754F"/><g fill="#C79068"><circle cx="-62" cy="-18" r="5"/><circle cx="-24" cy="-12" r="4"/><circle cx="34" cy="-14" r="5"/><circle cx="66" cy="-16" r="4"/></g><path d="M-92 -4C-90 -18 -86 -22 -84 -26C-80 -18 -78 -16 -74 -22C-72 -14 -70 -8 -70 -3ZM74 -3C74 -14 78 -20 80 -24C84 -16 88 -16 90 -20C92 -12 92 -8 92 -4Z" fill="#46AB79"/>
""", c="silver", c2="gold", desc="yerdan qazib olingan vaqt kapsulasi: surat va xatlar")

prop("old-key", 128, 52, """
<path d="M-20 -31H50V-21H-20Z" fill="{c}"/><path d="M-20 -25H50V-21H-20Z" fill="{c-}"/><path d="M26 -22H36V-8H31V-2H26ZM42 -22H54V-2H48V-8H42Z" fill="{c-}"/><circle cx="54" cy="-26" r="7" fill="{c}"/>
<path d="M-40 -48A11 11 0 0 1 -26 -34A11 11 0 0 1 -26 -18A11 11 0 0 1 -40 -4A11 11 0 0 1 -58 -14A13 13 0 0 1 -58 -38A11 11 0 0 1 -40 -48Z" fill="{c}"/><path d="M-26 -18A11 11 0 0 1 -40 -4A11 11 0 0 1 -58 -14C-46 -14 -34 -18 -26 -30Z" fill="{c-}"/>
<circle cx="-43" cy="-26" r="9" fill="{c--}"/><circle cx="-43" cy="-26" r="4" fill="{c2}"/><g fill="{c--}"><circle cx="-38" cy="-42" r="3"/><circle cx="-38" cy="-10" r="3"/><circle cx="-58" cy="-26" r="3"/></g>
<rect x="-24" y="-35" width="7" height="18" rx="3" fill="{c+}"/><rect x="-12" y="-33" width="5" height="14" rx="2" fill="{c+}"/><path d="M0 -28H40" stroke="{c++}" stroke-width="2" stroke-linecap="round"/>
""", hold=(-43, -26), c="#C8913F", c2="red", desc="qadimiy naqshli kalit")

prop("treasure-map", 170, 128, """
<path d="M-76 -124L-52 -119L-30 -125L-4 -119L22 -126L48 -119L78 -124L73 -96L80 -70L73 -44L79 -6L50 -10L26 -3L-2 -9L-28 -2L-52 -9L-80 -4L-74 -36L-80 -62L-73 -92Z" fill="{c-}"/><path d="M-72 -118L-52 -114L-30 -120L-4 -114L22 -121L48 -114L73 -118L68 -96L75 -70L68 -44L73 -11L50 -15L26 -8L-2 -14L-28 -7L-52 -14L-74 -9L-69 -36L-75 -62L-68 -92Z" fill="{c}"/>
<path d="M-4 -114L22 -121V-8L-2 -14Z" fill="{c-}" opacity=".45"/><path d="M-60 -20C-46 -28 -34 -18 -26 -24" stroke="#7FB6D6" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M-60 -30C-50 -36 -42 -30 -36 -33" stroke="#7FB6D6" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-58 -76L-44 -100L-34 -84L-28 -92L-18 -76Z" fill="#B98C5C"/><path d="M-44 -100L-39 -92L-44 -89L-49 -92Z" fill="#FFFFFF"/>
<path d="M-34 -44C-20 -62 -4 -40 8 -50C22 -62 10 -84 28 -90C38 -94 46 -84 50 -72" stroke="{c2}" stroke-width="5" stroke-linecap="round" stroke-dasharray="8 8" fill="none"/><path d="M42 -58L60 -40M60 -58L42 -40" stroke="{c2}" stroke-width="8" stroke-linecap="round"/><circle cx="-38" cy="-42" r="6" fill="{c2}"/>
<path d="M-2 -90C-1 -96 -1 -100 -4 -104" stroke="#8A5A3C" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M-4 -104C-14 -110 -18 -100 -18 -98C-12 -102 -8 -102 -4 -104C-4 -112 8 -112 10 -100C4 -104 0 -104 -4 -104Z" fill="#46AB79"/>
<circle cx="8" cy="-30" r="12" fill="none" stroke="#9A6B45" stroke-width="2"/><path d="M8 -46L12 -30L8 -14L4 -30Z" fill="#9A6B45"/><path d="M-8 -30L8 -34L24 -30L8 -26Z" fill="#C79A6B"/>
""", c="#F0D6A4", c2="red", desc="xazina xaritasi")

prop("wizard-potion", 92, 134, """
<path d="M-13 -92H13V-62C32 -56 44 -42 44 -26C44 -8 28 0 0 0C-28 0 -44 -8 -44 -26C-44 -42 -32 -56 -13 -62Z" fill="#DCEBFA"/>
<path d="M-40 -38C-26 -46 -14 -30 4 -36C20 -42 32 -38 40 -38C46 -14 32 -4 0 -4C-32 -4 -46 -14 -40 -38Z" fill="{c}"/><path d="M22 -39C30 -39 34 -38 40 -38C46 -14 32 -4 0 -4C20 -10 28 -22 22 -39Z" fill="{c-}"/>
<g fill="{c++}"><circle cx="-18" cy="-24" r="5"/><circle cx="-4" cy="-14" r="4"/><circle cx="-26" cy="-14" r="3"/></g><polygon points="0,-16 4,-6 15,-5 7,2 9,13 0,7 -9,13 -7,2 -15,-5 -4,-6" transform="translate(12 -22) scale(.55)" fill="{c2}"/>
<path d="M-7 -88V-60C-20 -56 -30 -50 -35 -40" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" fill="none" opacity=".85"/><rect x="-18" y="-96" width="36" height="9" rx="4" fill="#B7CDE6"/><rect x="-11" y="-108" width="22" height="14" rx="4" fill="#C98F62"/><rect x="-15" y="-72" width="30" height="7" rx="3" fill="{c2}"/><path d="M12 -68L22 -56L16 -52" stroke="{c2}" stroke-width="3" fill="none"/>
<g fill="{c+}"><circle cx="-22" cy="-110" r="6"/><circle cx="22" cy="-118" r="8"/><circle cx="2" cy="-126" r="6"/></g><path d="M34 -98L36 -92L42 -90L36 -88L34 -82L32 -88L26 -90L32 -92ZM-34 -96L-32 -90L-26 -88L-32 -86L-34 -80L-36 -86L-42 -88L-36 -90Z" fill="{c2}"/>
""", c="violet", c2="yellow", desc="sehrli damlama")

prop("cauldron", 164, 168, """
<path d="M-54 -4L46 -18M-46 -18L54 -4" stroke="#8A5A3C" stroke-width="12" stroke-linecap="round"/><path d="M-34 -14C-40 -32 -26 -36 -24 -50C-14 -42 -12 -36 -10 -30C-6 -40 -4 -48 2 -56C10 -46 10 -36 12 -30C18 -34 20 -40 24 -48C32 -36 38 -28 32 -14Z" fill="#FFA24A"/><path d="M-16 -12C-20 -24 -10 -28 -6 -36C0 -30 4 -28 8 -34C16 -26 18 -18 14 -12Z" fill="#FFE07A"/>
<path d="M-48 -44L-58 -18M48 -44L58 -18" stroke="{c--}" stroke-width="10" stroke-linecap="round"/>
<path d="M-62 -122C-90 -90 -72 -30 0 -30C72 -30 90 -90 62 -122Z" fill="{c}"/><path d="M34 -122H62C90 -90 72 -30 0 -30C46 -46 54 -90 34 -122Z" fill="{c-}"/><path d="M-60 -96C-64 -78 -58 -64 -48 -54" stroke="{c++}" stroke-width="6" stroke-linecap="round" fill="none" opacity=".7"/>
<path d="M-68 -106C-84 -106 -84 -84 -72 -82M68 -106C84 -106 84 -84 72 -82" stroke="{c--}" stroke-width="6" fill="none"/>
<ellipse cx="0" cy="-122" rx="72" ry="16" fill="{c+}"/><ellipse cx="0" cy="-123" rx="61" ry="11" fill="{c--}"/><path d="M-56 -124C-50 -138 -34 -134 -30 -130C-26 -146 -4 -146 0 -132C8 -142 26 -140 28 -130C38 -138 54 -134 56 -124C52 -110 -52 -110 -56 -124Z" fill="{c2}"/><path d="M-40 -122C-20 -116 20 -116 42 -122" stroke="{c2-}" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M-30 -118C-28 -112 -28 -104 -30 -98C-34 -92 -42 -96 -42 -104V-116Z" fill="{c2}"/>
<circle cx="-16" cy="-154" r="7" fill="{c2}"/><circle cx="12" cy="-160" r="8" fill="{c2+}"/><circle cx="34" cy="-148" r="5" fill="{c2}"/><circle cx="10" cy="-163" r="2" fill="#FFFFFF"/><circle cx="-16" cy="-134" r="5" fill="{c2+}"/><circle cx="18" cy="-130" r="4" fill="{c2+}"/>
""", shadow=1, c="charcoal", c2="#8ED66A", desc="olov ustidagi sehrgar qozoni")

prop("crystal-ball", 116, 148, """
<circle cx="0" cy="-90" r="58" fill="{c+}" opacity=".35"/><path d="M-30 -34H30L42 -8C44 -2 40 0 34 0H-34C-40 0 -44 -2 -42 -8Z" fill="{c2}"/><path d="M14 -34H30L42 -8C44 -2 40 0 34 0H10C22 -10 20 -24 14 -34Z" fill="{c2-}"/>
<circle cx="0" cy="-88" r="48" fill="{c}"/><path d="M22 -131A48 48 0 0 1 -14 -42C24 -50 42 -96 22 -131Z" fill="{c-}"/>
<path d="M-34 -72C-20 -92 -4 -66 10 -80C20 -92 6 -104 -4 -96M-22 -60C-6 -70 10 -52 28 -70" stroke="{c++}" stroke-width="7" stroke-linecap="round" fill="none" opacity=".8"/><path d="M14 -120L17 -111L26 -108L17 -105L14 -96L11 -105L2 -108L11 -111ZM24 -88L26 -82L32 -80L26 -78L24 -72L22 -78L16 -80L22 -82Z" fill="#FFF1B8"/>
<path d="M-36 -96C-34 -112 -24 -122 -10 -126" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" fill="none"/><path d="M-40 -48C-20 -30 20 -30 40 -48L36 -32C18 -22 -18 -22 -36 -32Z" fill="{c2+}"/><g fill="#E8596A"><circle cx="0" cy="-13" r="5"/><circle cx="-22" cy="-13" r="4"/><circle cx="22" cy="-13" r="4"/></g>
""", c="violet", c2="gold", desc="folbin billur shari")

prop("magic-lamp", 190, 136, """
<path d="M-82 -70C-96 -84 -66 -90 -76 -104C-84 -116 -62 -122 -62 -136C-44 -124 -54 -112 -50 -104C-46 -94 -62 -90 -66 -74Z" fill="{c2}"/><path d="M-70 -76C-78 -88 -56 -92 -62 -104C-66 -112 -58 -118 -58 -126C-48 -118 -54 -110 -50 -102C-48 -94 -62 -90 -66 -74Z" fill="{c2+}"/>
<path d="M44 -54C70 -84 96 -62 84 -44C76 -32 58 -30 44 -30" stroke="{c-}" stroke-width="9" stroke-linecap="round" fill="none"/>
<path d="M-90 -70C-72 -72 -60 -62 -46 -58H52C54 -34 34 -18 8 -18H-8C-36 -18 -52 -34 -62 -50C-68 -58 -80 -62 -90 -62Z" fill="{c}"/><path d="M30 -58H52C54 -34 34 -18 8 -18H-8C-22 -18 -34 -22 -42 -28C-10 -22 26 -30 30 -58Z" fill="{c-}"/>
<path d="M-38 -58C-34 -76 -12 -80 2 -80C18 -80 38 -76 42 -58Z" fill="{c+}"/><path d="M18 -78C30 -76 40 -70 42 -58H22C26 -66 24 -72 18 -78Z" fill="{c}"/><rect x="-44" y="-62" width="92" height="8" rx="4" fill="{c-}"/><path d="M-4 -80H8L6 -88H-2Z" fill="{c-}"/><circle cx="2" cy="-92" r="7" fill="{c+}"/>
<path d="M-10 -20H14L18 -10H-14Z" fill="{c-}"/><path d="M-30 0C-30 -12 34 -12 34 0Z" fill="{c}"/><path d="M-26 -42C-14 -34 -4 -48 4 -40C10 -34 20 -46 28 -40" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/><circle cx="2" cy="-28" r="5" fill="#E8596A"/><path d="M-26 -66C-20 -72 -14 -74 -6 -75" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M64 -110L67 -101L76 -98L67 -95L64 -86L61 -95L52 -98L61 -101ZM-26 -112L-24 -106L-18 -104L-24 -102L-26 -96L-28 -102L-34 -104L-28 -106Z" fill="#FFD98A"/>
""", hold=(80, -56), c="gold", c2="lilac", desc="Alovuddin chirog'i, tutun bilan")

prop("flying-carpet", 320, 124, """
<path d="M-130 -14C-124 -2 -84 -2 -76 -12C-68 -2 -40 -4 -36 -14ZM40 -8C48 4 92 4 98 -8C108 0 130 -4 132 -12Z" fill="#FFFFFF" opacity=".9"/>
<path d="M-104 -96C-60 -120 -30 -76 14 -96C56 -116 90 -90 122 -106L152 -52C116 -36 78 -62 32 -40C-14 -20 -56 -62 -112 -34L-146 -48Z" fill="{c--}" transform="translate(0 8)"/>
<path d="M-104 -96C-60 -120 -30 -76 14 -96C56 -116 90 -90 122 -106L152 -52C116 -36 78 -62 32 -40C-14 -20 -56 -62 -146 -42Z" fill="{c}"/>
<path d="M-96 -90C-58 -110 -30 -68 16 -88C56 -106 86 -82 116 -96L138 -56C108 -46 76 -70 30 -49C-12 -30 -56 -68 -128 -51Z" fill="{c2}"/><path d="M-90 -85C-56 -102 -30 -61 17 -81C56 -98 84 -76 112 -88L128 -59C102 -52 74 -77 28 -56C-10 -38 -54 -74 -116 -58Z" fill="{c-}"/>
<path d="M6 -78C22 -84 38 -80 42 -70C32 -58 2 -50 -8 -58C-10 -66 -4 -74 6 -78Z" fill="{c2}"/><path d="M8 -73C18 -77 28 -76 32 -70C26 -62 6 -57 0 -61C-2 -66 2 -71 8 -73Z" fill="{c3}"/>
<path d="M-72 -83L-54 -74L-68 -66L-88 -72ZM86 -82L104 -72L92 -64L72 -72Z" fill="{c2}"/><path d="M-72 -78L-62 -74L-69 -70L-80 -73ZM86 -77L95 -72L90 -68L79 -72Z" fill="{c3}"/>
<path d="M-108 -92L-118 -97M-117 -82L-128 -86M-126 -70L-138 -73M-136 -57L-148 -59M-146 -44L-158 -44M124 -102L134 -108M130 -90L142 -95M137 -78L149 -82M144 -66L156 -69M151 -54L160 -54" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>
<path d="M-84 -122L-81 -114L-73 -111L-81 -108L-84 -100L-87 -108L-95 -111L-87 -114Z" transform="translate(130 0)" fill="#FFD98A"/>
""", c="#C23B4E", c2="gold", c3="teal", desc="uchar gilam; ustida o'tirish mumkin y=-75")

prop("doira", 116, 116, """
<circle cx="0" cy="-58" r="58" fill="{c-}"/><circle cx="-1" cy="-59" r="55" fill="{c}"/><circle cx="0" cy="-58" r="47" fill="{c-}"/><circle cx="0" cy="-58" r="44" fill="{c2}"/><path d="M20 -97A44 44 0 0 1 -14 -16C26 -26 38 -66 20 -97Z" fill="{c2-}"/>
<g fill="none" stroke="{c3}" stroke-width="3"><circle cx="0" cy="-58" r="34" stroke-dasharray="7 5"/><circle cx="0" cy="-58" r="14"/></g><circle cx="0" cy="-58" r="6" fill="{c3}"/>
<g fill="none" stroke="#E9C25C" stroke-width="3"><circle cx="0" cy="-109" r="4"/><circle cx="36" cy="-94" r="4"/><circle cx="51" cy="-58" r="4"/><circle cx="36" cy="-22" r="4"/><circle cx="0" cy="-7" r="4"/><circle cx="-36" cy="-22" r="4"/><circle cx="-51" cy="-58" r="4"/><circle cx="-36" cy="-94" r="4"/></g>
""", hold=(-40, -18), c="#A8653F", c2="#FFF1D6", c3="red", desc="o'zbek childirmasi (doira)")
