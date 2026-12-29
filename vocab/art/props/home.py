"""Uy buyumlari: mebel, hammom, tozalash, yorug'lik, eshik-deraza."""
from ..core import prop

# --- mebel -----------------------------------------------------------------------------------------------------

prop("sofa", 300, 142, """
<path d="M-118 -16H-98L-103 0H-113Z" fill="#7A4D33"/><path d="M118 -16H98L103 0H113Z" fill="#623C27"/>
<rect x="-128" y="-142" width="256" height="112" rx="26" fill="{c-}"/>
<path d="M-116 -70V-114Q-116 -132 -98 -132H-16Q-2 -132 -2 -118V-70Z" fill="{c}"/>
<path d="M116 -70V-114Q116 -132 98 -132H16Q2 -132 2 -118V-70Z" fill="{c}"/>
<path d="M-98 -121Q-60 -127 -20 -122M20 -122Q60 -127 94 -121" stroke="{c+}" stroke-width="5" stroke-linecap="round" fill="none"/>
<rect x="-106" y="-114" width="44" height="42" rx="10" fill="{c2}" transform="rotate(-10 -84 -93)"/>
<path d="M-90 -110L-82 -74" stroke="{c2+}" stroke-width="6" stroke-linecap="round"/>
<rect x="-122" y="-52" width="244" height="40" rx="8" fill="{c-}"/>
<rect x="-116" y="-80" width="115" height="34" rx="12" fill="{c+}"/><rect x="1" y="-80" width="115" height="34" rx="12" fill="{c+}"/>
<path d="M-112 -50H112V-44H-112Z" fill="{c--}" opacity=".5"/>
<path d="M-150 -84C-150 -110 -108 -110 -108 -84V-10H-136Q-144 -10 -144 -20Z" fill="{c}"/>
<path d="M150 -84C150 -110 108 -110 108 -84V-10H136Q144 -10 144 -20Z" fill="{c}"/>
<path d="M150 -84C150 -100 134 -106 124 -102C140 -90 136 -40 132 -10H136Q144 -10 144 -20Z" fill="{c-}"/>
<path d="M-140 -88C-138 -97 -128 -99 -121 -96" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", shadow=1, c="teal", c2="amber", desc="old tomondan, o'rindiq balandligi 78; c2 — yostiqcha")

prop("armchair", 164, 158, """
<path d="M-56 -16H-38L-43 0H-52Z" fill="#7A4D33"/><path d="M56 -16H38L43 0H52Z" fill="#623C27"/>
<path d="M-60 -40V-118C-60 -170 60 -170 60 -118V-40Z" fill="{c-}"/>
<path d="M-49 -60V-114C-49 -158 49 -158 49 -114V-60Z" fill="{c}"/>
<path d="M-36 -122C-32 -138 -12 -143 4 -142" stroke="{c+}" stroke-width="6" stroke-linecap="round" fill="none"/>
<circle cx="-18" cy="-112" r="3" fill="{c--}"/><circle cx="18" cy="-112" r="3" fill="{c--}"/><circle cx="0" cy="-96" r="3" fill="{c--}"/>
<rect x="-62" y="-52" width="124" height="40" rx="8" fill="{c-}"/>
<rect x="-50" y="-82" width="100" height="36" rx="13" fill="{c+}"/><path d="M-46 -50H46V-44H-46Z" fill="{c--}" opacity=".5"/>
<path d="M-82 -88C-82 -116 -44 -116 -44 -88V-10H-68Q-76 -10 -76 -20Z" fill="{c}"/>
<path d="M82 -88C82 -116 44 -116 44 -88V-10H68Q76 -10 76 -20Z" fill="{c}"/>
<path d="M82 -88C82 -104 68 -111 58 -107C73 -94 69 -40 65 -10H68Q76 -10 76 -20Z" fill="{c-}"/>
<path d="M-73 -92C-71 -101 -62 -103 -56 -100" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", shadow=1, c="coral", desc="old tomondan, o'rindiq balandligi 80")

prop("bed", 300, 132, """
<path d="M-150 0V-120Q-150 -132 -140 -132Q-130 -132 -130 -120V0Z" fill="{c2}"/><path d="M-138 0V-131Q-130 -130 -130 -120V0Z" fill="{c2-}"/>
<rect x="-134" y="-46" width="272" height="22" fill="{c2-}"/>
<rect x="-131" y="-72" width="266" height="32" rx="9" fill="#FFFFFF"/><rect x="-131" y="-50" width="266" height="8" fill="#DCDAEA"/>
<path d="M-126 -74C-132 -94 -118 -98 -98 -95C-76 -98 -62 -94 -66 -76C-68 -68 -120 -66 -126 -74Z" fill="{c3}"/>
<path d="M-126 -74C-124 -80 -80 -76 -66 -84C-64 -68 -120 -66 -126 -74Z" fill="{c3-}" opacity=".6"/>
<path d="M-60 -74Q-56 -86 -38 -86H108Q136 -86 136 -64V-28Q112 -20 84 -28T28 -27T-28 -27T-60 -30Z" fill="{c}"/>
<path d="M-60 -74Q-56 -86 -38 -86H-26Q-34 -80 -34 -70V-26Q-48 -25 -60 -30Z" fill="{c+}"/>
<path d="M10 -62Q14 -44 8 -28M66 -66Q72 -46 66 -29M136 -64V-28Q122 -23 108 -24Q122 -50 118 -84Q136 -82 136 -64Z" fill="none" stroke="{c-}" stroke-width="4" stroke-linecap="round"/>
<path d="M136 -64V-28Q122 -23 108 -24Q122 -50 118 -85Q136 -82 136 -64Z" fill="{c-}"/>
<path d="M132 0V-88Q132 -98 141 -98Q150 -98 150 -88V0Z" fill="{c2}"/><path d="M142 0V-98Q150 -97 150 -88V0Z" fill="{c2-}"/>
""", shadow=1, c="blue", c2="#C98F62", c3="ivory", desc="yon tomondan, boshi chapda; matras usti y=-72 (yotgan odam uchun)")

prop("double-bed", 316, 174, """
<path d="M-158 0V-138Q-158 -152 -144 -154Q0 -194 144 -154Q158 -152 158 -138V0H140V-20H-140V0Z" fill="{c2}"/>
<path d="M-142 -40V-134Q-142 -140 -134 -142Q0 -176 134 -142Q142 -140 142 -134V-40Z" fill="{c2+}"/>
<path d="M158 0V-138Q158 -152 144 -154Q152 -100 146 -20H140V0Z" fill="{c2-}"/>
<rect x="-146" y="-100" width="292" height="60" rx="12" fill="#FFFFFF"/>
<path d="M-132 -92C-140 -124 -124 -130 -72 -127C-22 -130 -8 -124 -14 -92Z" fill="{c3}"/><path d="M-132 -92C-134 -100 -40 -94 -11 -112Q-11 -100 -14 -88H-132Z" fill="{c3-}" opacity=".5"/>
<path d="M132 -92C140 -124 124 -130 72 -127C22 -130 8 -124 14 -92Z" fill="{c3}"/><path d="M14 -92C40 -94 110 -94 135 -114Q136 -102 132 -88H14Z" fill="{c3-}" opacity=".5"/>
<path d="M-148 -80Q0 -90 148 -80L154 -22Q154 -12 144 -12Q110 -18 76 -12T0 -12T-76 -12T-144 -12Q-154 -12 -154 -22Z" fill="{c}"/>
<path d="M-148 -80Q0 -90 148 -80L150 -64Q0 -74 -150 -64Z" fill="{c++}"/>
<path d="M148 -80L154 -22Q154 -12 144 -12Q124 -16 104 -15Q128 -40 124 -82Z" fill="{c-}"/>
<path d="M-108 -46Q-112 -30 -106 -18M-40 -48Q-44 -30 -38 -17M34 -46Q30 -32 36 -17" stroke="{c-}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", shadow=1, c="periwinkle", c2="#B57C52", c3="ivory", desc="ikki kishilik, oyoq tomondan")

prop("bunk-bed", 300, 296, """
<path d="M-134 -58H134V-38H-134ZM-134 -190H134V-170H-134Z" fill="{c-}"/>
<rect x="-132" y="-78" width="264" height="24" rx="8" fill="#FFFFFF"/><rect x="-132" y="-210" width="264" height="24" rx="8" fill="#FFFFFF"/>
<rect x="-128" y="-98" width="60" height="26" rx="11" fill="#FBF6EC"/><rect x="-128" y="-230" width="60" height="26" rx="11" fill="#FBF6EC"/>
<path d="M-60 -76Q-58 -86 -44 -86H112Q134 -86 134 -70V-44H-60Z" fill="{c2}"/><path d="M-60 -76Q-58 -86 -44 -86H-36V-44H-60Z" fill="{c2+}"/>
<path d="M-60 -208Q-58 -218 -44 -218H112Q134 -218 134 -202V-176H-60Z" fill="{c3}"/><path d="M-60 -208Q-58 -218 -44 -218H-36V-176H-60Z" fill="{c3+}"/>
<rect x="-140" y="-244" width="196" height="12" rx="5" fill="{c}"/><path d="M-90 -234H-80V-188H-90ZM-24 -234H-14V-188H-24ZM44 -244H56V-184H44Z" fill="{c}"/>
<rect x="-150" y="-296" width="18" height="296" rx="7" fill="{c}"/><rect x="132" y="-296" width="18" height="296" rx="7" fill="{c-}"/>
<path d="M72 -34H112M72 -70H112M72 -106H112M72 -142H112M72 -178H112" stroke="{c+}" stroke-width="8"/>
<rect x="64" y="-252" width="11" height="252" rx="5" fill="{c}"/><rect x="109" y="-252" width="11" height="252" rx="5" fill="{c-}"/>
""", shadow=1, c="#C98F62", c2="coral", c3="mint", desc="ikki qavatli karavot; pastki matras y=-78, yuqorisi y=-210")

prop("crib", 188, 158, """
<path d="M-82 -118H82V-106H-82Z" fill="{c-}"/>
<path d="M-64 -108V-40M-32 -108V-40M0 -108V-40M32 -108V-40M64 -108V-40" stroke="{c--}" stroke-width="6" opacity=".55"/>
<rect x="-80" y="-64" width="160" height="22" rx="7" fill="#FFFFFF"/>
<rect x="-76" y="-82" width="44" height="22" rx="10" fill="#FBF6EC"/>
<path d="M-24 -66Q-20 -80 0 -78Q50 -88 80 -70V-44H-24Z" fill="{c2}"/><path d="M-24 -66Q-20 -80 -6 -78V-44H-24Z" fill="{c2+}"/>
<rect x="-82" y="-46" width="164" height="16" rx="4" fill="{c}"/>
<path d="M-60 -112V-46M-36 -112V-46M-12 -112V-46M12 -112V-46M36 -112V-46M60 -112V-46" stroke="{c+}" stroke-width="7"/>
<rect x="-86" y="-126" width="172" height="16" rx="8" fill="{c}"/><rect x="-78" y="-124" width="150" height="4" rx="2" fill="{c+}"/>
<path d="M-94 -8V-142H-78V-8ZM78 -8V-142H94V-8Z" fill="{c}"/><path d="M86 -8V-142H94V-8ZM-84 -8V-142H-78V-8Z" fill="{c-}"/>
<circle cx="-86" cy="-148" r="10" fill="{c}"/><circle cx="86" cy="-148" r="10" fill="{c-}"/>
<circle cx="-86" cy="-7" r="7" fill="#4A4763"/><circle cx="86" cy="-7" r="7" fill="#4A4763"/>
""", shadow=1, c="#E2B887", c2="sky", desc="chaqaloq karavoti")

prop("cupboard", 176, 236, """
<path d="M-72 0V-12H-56V0ZM56 0V-12H72V0Z" fill="{c--}"/>
<rect x="-76" y="-226" width="152" height="130" fill="{c-}"/><path d="M-84 -236H84L78 -222H-78Z" fill="{c+}"/>
<rect x="-66" y="-214" width="132" height="110" fill="{c--}"/>
<path d="M-66 -164H66V-158H-66Z" fill="{c-}"/>
<circle cx="-46" cy="-180" r="15" fill="#FFFFFF"/><circle cx="-46" cy="-180" r="9" fill="#9FD3F5"/><circle cx="-20" cy="-180" r="15" fill="#FFFFFF"/><circle cx="-20" cy="-180" r="9" fill="#9FD3F5"/>
<path d="M14 -164V-184H34V-164ZM42 -164V-178H56V-164Z" fill="#FF8A73"/>
<path d="M-56 -104V-124H-38V-104ZM-32 -104V-132H-20V-104Z" fill="#FFD25E"/><path d="M12 -122H56C54 -110 46 -104 34 -104C22 -104 14 -110 12 -122Z" fill="#A3D5B3"/>
<path d="M-66 -214H-4V-104H-66ZM4 -214H66V-104H4Z" fill="#DDF1FF" opacity=".28"/><path d="M-58 -160L-22 -208H-8L-58 -142ZM14 -160L50 -208H60L14 -148Z" fill="#FFFFFF" opacity=".25"/>
<path d="M-70 -218H70V-100H-70ZM-62 -210V-108H-5V-210ZM5 -210V-108H62V-210Z" fill="{c}" fill-rule="evenodd"/>
<rect x="-88" y="-98" width="176" height="12" rx="4" fill="{c+}"/><rect x="-82" y="-86" width="164" height="76" fill="{c}"/>
<rect x="-74" y="-78" width="70" height="60" rx="4" fill="{c+}"/><rect x="4" y="-78" width="70" height="60" rx="4" fill="{c+}"/>
<path d="M-82 -86H82V-81H-82ZM74 -86H82V-10H74Z" fill="{c-}"/>
<circle cx="-12" cy="-50" r="4" fill="#7A4D33"/><circle cx="12" cy="-50" r="4" fill="#7A4D33"/><circle cx="-11" cy="-156" r="3" fill="#7A4D33"/><circle cx="11" cy="-156" r="3" fill="#7A4D33"/>
""", shadow=1, c="#D9A877", desc="idish-tovoq shkafi, yuqorisi oynali")

prop("wardrobe", 184, 300, """
<path d="M-80 0L-76 -16H-58L-62 0ZM80 0L76 -16H58L62 0Z" fill="{c--}"/>
<rect x="-86" y="-286" width="172" height="274" rx="5" fill="{c}"/><rect x="74" y="-286" width="12" height="274" rx="4" fill="{c-}"/>
<path d="M-92 -300H92L86 -282H-86Z" fill="{c+}"/><path d="M-86 -282H86V-277H-86Z" fill="{c--}" opacity=".5"/>
<rect x="-78" y="-270" width="76" height="200" rx="4" fill="{c+}"/><rect x="2" y="-270" width="74" height="200" rx="4" fill="{c+}"/>
<path d="M-66 -258H-14V-176H-66ZM-66 -164H-14V-82H-66ZM14 -258H64V-176H14ZM14 -164H64V-82H14Z" fill="{c}"/>
<path d="M-66 -258H-14V-253H-61V-176H-66ZM-66 -164H-14V-159H-61V-82H-66ZM14 -258H64V-253H19V-176H14ZM14 -164H64V-159H19V-82H14Z" fill="{c-}"/>
<rect x="-9" y="-184" width="5" height="28" rx="2" fill="{c2}"/><rect x="4" y="-184" width="5" height="28" rx="2" fill="{c2}"/>
<rect x="-78" y="-62" width="154" height="42" rx="4" fill="{c+}"/><path d="M-78 -26H76V-24Q76 -20 72 -20H-74Q-78 -20 -78 -24Z" fill="{c-}"/>
<rect x="-46" y="-46" width="24" height="6" rx="3" fill="{c2}"/><rect x="22" y="-46" width="24" height="6" rx="3" fill="{c2}"/>
""", shadow=1, c="#C08A5E", c2="gold")

prop("wardrobe-open", 306, 300, """
<path d="M-80 0L-76 -16H-58L-62 0ZM80 0L76 -16H58L62 0Z" fill="{c--}"/>
<rect x="-88" y="-286" width="176" height="274" rx="4" fill="{c}"/><path d="M-94 -300H94L88 -282H-88Z" fill="{c+}"/>
<rect x="-78" y="-274" width="156" height="250" fill="{c--}"/><path d="M-78 -72H78V-64H-78Z" fill="{c-}"/>
<rect x="-78" y="-256" width="156" height="6" fill="#CFD2E0"/>
<path d="M-54 -244V-258M-16 -244V-258M20 -244V-258M56 -244V-258" stroke="#CFD2E0" stroke-width="3"/>
<path d="M-60 -244H-48L-36 -236L-33 -158H-43L-44 -140H-64L-65 -158H-75L-72 -236Z" fill="#E8596A"/><path d="M-22 -244H-10L4 -236L8 -160H-2V-150H-30V-160H-40L-36 -236Z" fill="#FFF1D6"/>
<path d="M13 -244H27L36 -232L30 -196L42 -98H-2L10 -196L4 -232Z" fill="{c2}"/><path d="M24 -244H27L36 -232L30 -196L42 -98H24Q28 -180 24 -244Z" fill="{c2-}"/>
<path d="M50 -244H62L74 -236L76 -126H38L40 -236Z" fill="#5B8DEF"/><path d="M56 -230V-128M50 -244L56 -230L62 -244" stroke="#33417E" stroke-width="3" fill="none"/>
<path d="M-68 -24V-52H-18V-24Z" fill="#FFCF96"/><path d="M-70 -60H-16V-50H-70Z" fill="#E9B277"/>
<path d="M4 -24V-36Q18 -36 22 -46H34V-24ZM40 -24V-36Q54 -36 58 -46H70V-24Z" fill="#33417E"/>
<path d="M-88 -284L-150 -298V-2L-88 -14Z" fill="{c+}"/><path d="M-98 -266L-140 -276V-160L-98 -156ZM-98 -140L-140 -142V-24L-98 -32Z" fill="{c}"/>
<path d="M88 -284L150 -298V-2L88 -14Z" fill="{c}"/><path d="M98 -266L140 -276V-160L98 -156ZM98 -140L140 -142V-24L98 -32Z" fill="{c-}"/>
<path d="M-145 -166V-140M145 -166V-140" stroke="#F2B632" stroke-width="5" stroke-linecap="round"/>
""", shadow=1, c="#C08A5E", c2="lilac", desc="eshiklari ochiq, ichida kiyimlar")

prop("drawers", 172, 148, """
<path d="M-74 0L-70 -16H-54L-60 0ZM74 0L70 -16H54L60 0Z" fill="{c--}"/>
<rect x="-80" y="-140" width="160" height="128" rx="5" fill="{c-}"/><rect x="-86" y="-148" width="172" height="13" rx="6" fill="{c+}"/>
<rect x="-72" y="-128" width="69" height="32" rx="4" fill="{c}"/><rect x="3" y="-128" width="69" height="32" rx="4" fill="{c}"/>
<rect x="-72" y="-90" width="144" height="32" rx="4" fill="{c}"/><rect x="-72" y="-52" width="144" height="32" rx="4" fill="{c}"/>
<path d="M-68 -126H-7V-122H-68ZM7 -126H68V-122H7ZM-68 -88H68V-84H-68ZM-68 -50H68V-46H-68Z" fill="{c+}"/>
<g fill="{c2}"><circle cx="-38" cy="-111" r="5"/><circle cx="38" cy="-111" r="5"/><circle cx="-38" cy="-73" r="5"/><circle cx="38" cy="-73" r="5"/><circle cx="-38" cy="-35" r="5"/><circle cx="38" cy="-35" r="5"/></g>
""", shadow=1, c="#D09A68", c2="wood", desc="komod, usti y=-148")

prop("nightstand", 92, 88, """
<path d="M-38 0L-36 -20H-26L-30 0ZM38 0L36 -20H26L30 0Z" fill="{c--}"/>
<rect x="-42" y="-82" width="84" height="66" rx="4" fill="{c-}"/><rect x="-46" y="-88" width="92" height="11" rx="5" fill="{c+}"/>
<rect x="-35" y="-72" width="70" height="23" rx="3" fill="{c}"/><rect x="-35" y="-45" width="70" height="23" rx="3" fill="{c}"/>
<path d="M-32 -71H32V-68H-32ZM-32 -44H32V-41H-32Z" fill="{c+}"/><circle cx="0" cy="-60" r="4" fill="{c2}"/><circle cx="0" cy="-33" r="4" fill="{c2}"/>
""", shadow=1, c="#D09A68", c2="wood", desc="karavot yonidagi tumba, usti y=-88")

prop("shelf", 200, 94, """
<path d="M-74 -14H-62V0Q-74 0 -74 -14ZM62 -14H74Q74 0 62 0Z" fill="{c--}"/>
<path d="M-84 -20V-78H-68V-20ZM-30 -20V-70H-18V-20Z" fill="#E8596A"/><path d="M-66 -20V-88H-52V-20Z" fill="#5B8DEF"/><path d="M-50 -20V-72H-32V-20Z" fill="#FFD25E"/>
<path d="M4 -20L-17 -70L-5 -75L18 -20Z" fill="#46AB79"/>
<path d="M-84 -68H-68V-64H-84ZM-66 -78H-52V-74H-66ZM-50 -62H-32V-58H-50ZM-30 -60H-18V-56H-30Z" fill="#FFFFFF" opacity=".7"/>
<path d="M56 -46C36 -52 34 -72 42 -80C54 -78 58 -64 56 -46ZM60 -46C58 -72 64 -88 74 -94C84 -80 78 -60 60 -46ZM60 -46C68 -64 82 -68 92 -64C90 -52 76 -46 60 -46Z" fill="#46AB79"/>
<path d="M42 -48H78L74 -24Q73 -20 69 -20H51Q47 -20 46 -24Z" fill="{c2}"/><path d="M66 -48H78L74 -24Q73 -20 69 -20H62Z" fill="{c2-}"/>
<rect x="-100" y="-22" width="200" height="12" rx="4" fill="{c}"/><rect x="-96" y="-21" width="190" height="4" rx="2" fill="{c+}"/>
""", c="#C98F62", c2="coral", desc="devor tokchasi: kitoblar va gul")

prop("bookshelf", 184, 288, """
<path d="M-80 0V-10H-64V0ZM64 0V-10H80V0Z" fill="{c--}"/>
<rect x="-92" y="-288" width="184" height="282" rx="6" fill="{c}"/><rect x="-80" y="-276" width="160" height="260" fill="{c--}"/>
<path d="M-74 -216V-262H-60V-216ZM-14 -216V-266H-2V-216ZM42 -216V-258H58V-216ZM-60 -150V-194H-46V-150ZM18 -150V-200H32V-150ZM-74 -84V-134H-58V-84ZM8 -84V-128H20V-84ZM-24 -16V-62H-8V-16Z" fill="#E8596A"/>
<path d="M-58 -216V-268H-46V-216ZM0 -216V-256H14V-216ZM-74 -150V-202H-62V-150ZM34 -150V-192H48V-150ZM-40 -84V-136H-28V-84ZM36 -84V-134H50V-84ZM-6 -16V-68H8V-16Z" fill="#5B8DEF"/>
<path d="M-44 -216V-256H-28V-216ZM60 -216V-264H74V-216ZM-44 -150V-190H-30V-150ZM-56 -84V-126H-42V-84ZM22 -84V-138H34V-84ZM10 -16V-58H24V-16Z" fill="#FFD25E"/>
<path d="M-26 -216V-264H-16V-216ZM16 -216V-268H28V-216ZM-28 -150V-204H-16V-150ZM-26 -84V-130H-12V-84ZM52 -84V-126H64V-84ZM26 -16V-66H38V-16Z" fill="#A3D5B3"/>
<path d="M30 -216V-262H40V-216ZM50 -150V-200H62V-150ZM-10 -84V-134H6V-84Z" fill="#FFF1D6"/>
<path d="M-12 -150L2 -198L14 -194L0 -150ZM40 -16L52 -64L64 -60L54 -16Z" fill="#B9A7FF"/>
<rect x="-70" y="-46" width="38" height="30" rx="3" fill="#FFCF96"/><rect x="-58" y="-34" width="14" height="5" rx="2" fill="#9A6244"/>
<path d="M-80 -216H80V-207H-80ZM-80 -150H80V-141H-80ZM-80 -84H80V-75H-80Z" fill="{c+}"/><path d="M80 -288H86Q92 -288 92 -282V-12Q92 -6 86 -6H80Z" fill="{c-}"/>
""", shadow=1, c="#B57C52", desc="to'la kitob javoni")

prop("desk", 280, 122, """
<path d="M-128 -108H-114V0H-128Z" fill="{c-}"/><path d="M-114 -108H36V-88H-114Z" fill="{c--}"/>
<rect x="36" y="-110" width="92" height="106" rx="4" fill="{c-}"/><path d="M42 -4H54V0H42ZM110 -4H122V0H110Z" fill="{c--}"/>
<rect x="43" y="-102" width="78" height="25" rx="3" fill="{c}"/><rect x="43" y="-72" width="78" height="25" rx="3" fill="{c}"/><rect x="43" y="-42" width="78" height="32" rx="3" fill="{c}"/>
<path d="M72 -90H92M72 -60H92M72 -27H92" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>
<rect x="-140" y="-122" width="280" height="16" rx="7" fill="{c}"/><rect x="-133" y="-120" width="266" height="5" rx="2" fill="{c+}"/>
""", shadow=1, c="#D09A68", c2="wood", desc="yozuv stoli, usti y=-122, tortmalari o'ngda")

prop("coffee-table", 210, 68, """
<path d="M-70 -52H-54L-68 0H-78ZM70 -52H54L68 0H78Z" fill="{c-}"/><path d="M-44 -52H-34L-40 -8H-47ZM44 -52H34L40 -8H47Z" fill="{c--}"/>
<ellipse cx="0" cy="-50" rx="105" ry="16" fill="{c-}"/><ellipse cx="0" cy="-54" rx="105" ry="14" fill="{c}"/><ellipse cx="-14" cy="-57" rx="76" ry="7" fill="{c+}" opacity=".7"/>
""", shadow=1, c="#C98F62", desc="past oval stolcha, usti y=-56")

prop("stool", 86, 80, """
<path d="M-20 -62H-10L-16 -6H-23ZM20 -62H10L16 -6H23Z" fill="{c--}"/><path d="M-28 -24H28V-17H-28Z" fill="{c-}"/>
<path d="M-32 -64H-20L-32 0H-42ZM32 -64H20L32 0H42Z" fill="{c}"/><path d="M26 -64H32L42 0H36Z" fill="{c-}"/>
<path d="M-43 -70V-64C-43 -52 43 -52 43 -64V-70Z" fill="{c-}"/><ellipse cx="0" cy="-70" rx="43" ry="10" fill="{c}"/><ellipse cx="-6" cy="-72" rx="28" ry="5" fill="{c+}"/>
""", shadow=1, c="#D09A68", desc="kursi (suyanchiqsiz), o'rindiq y=-74")

# --- yorug'lik, soat, devor buyumlari ----------------------------------------------------------------------------

prop("lamp", 124, 116, """
<path d="M-40 -56L-62 0H62L40 -56Z" fill="#FFE9A8" opacity=".55"/>
<path d="M-6 -58H6L4 -44C18 -40 20 -18 10 -8H-10C-20 -18 -18 -40 -4 -44Z" fill="{c2}"/><path d="M1 -58H6L4 -44C18 -40 20 -18 10 -8H2C12 -20 10 -40 0 -44Z" fill="{c2-}"/>
<rect x="-24" y="-9" width="48" height="9" rx="4" fill="{c2-}"/><ellipse cx="0" cy="-56" rx="42" ry="6" fill="#FFF7DC"/>
<path d="M-23 -113Q0 -119 23 -113L43 -56Q0 -47 -43 -56Z" fill="{c}"/><path d="M12 -115Q18 -114 23 -113L43 -56Q34 -53 22 -52Q24 -84 12 -115Z" fill="{c-}"/>
<path d="M-16 -106L-30 -64" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity=".6"/>
""", c="yellow", c2="teal", desc="yoniq stol chirog'i")

prop("lamp-off", 88, 116, """
<path d="M-6 -58H6L4 -44C18 -40 20 -18 10 -8H-10C-20 -18 -18 -40 -4 -44Z" fill="{c2}"/><path d="M1 -58H6L4 -44C18 -40 20 -18 10 -8H2C12 -20 10 -40 0 -44Z" fill="{c2-}"/>
<rect x="-24" y="-9" width="48" height="9" rx="4" fill="{c2-}"/><ellipse cx="0" cy="-56" rx="42" ry="6" fill="{c--}"/>
<path d="M-23 -113Q0 -119 23 -113L43 -56Q0 -47 -43 -56Z" fill="{c}"/><path d="M12 -115Q18 -114 23 -113L43 -56Q34 -53 22 -52Q24 -84 12 -115Z" fill="{c-}"/>
<path d="M18 -52V-34" stroke="#A9A9BD" stroke-width="2"/><circle cx="18" cy="-31" r="4" fill="#F2B632"/>
""", c="#C9C4D6", c2="teal", desc="o'chiq stol chirog'i")

prop("floor-lamp", 128, 294, """
<path d="M-42 -226L-64 -90H64L42 -226Z" fill="#FFE9A8" opacity=".45"/>
<rect x="-4" y="-232" width="8" height="226" fill="{c2}"/><rect x="1" y="-232" width="3" height="226" fill="{c2-}"/>
<path d="M-34 0C-34 -14 34 -14 34 0Z" fill="{c2}"/><path d="M4 -10C22 -10 34 -7 34 0H10Z" fill="{c2-}"/>
<ellipse cx="0" cy="-228" rx="46" ry="7" fill="#FFF7DC"/>
<path d="M-27 -290Q0 -297 27 -290L47 -228Q0 -218 -47 -228Z" fill="{c}"/><path d="M14 -293Q21 -292 27 -290L47 -228Q38 -225 25 -223Q28 -258 14 -293Z" fill="{c-}"/>
<path d="M-19 -282L-34 -236" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity=".6"/>
<path d="M20 -222V-196" stroke="{c2-}" stroke-width="2"/><circle cx="20" cy="-193" r="4" fill="{c2}"/>
""", shadow=1, c="yellow", c2="charcoal", desc="yoniq torsher")

prop("ceiling-lamp", 132, 140, """
<path d="M-48 -54L-66 0H66L48 -54Z" fill="#FFE9A8" opacity=".5"/>
<path d="M-14 -140H14L10 -131H-10Z" fill="{c-}"/><path d="M0 -132V-98" stroke="#4A4763" stroke-width="4"/>
<circle cx="0" cy="-51" r="14" fill="#FFF3B8"/><circle cx="0" cy="-51" r="8" fill="#FFFFFF"/>
<path d="M-9 -102H9V-92H-9Z" fill="{c--}"/>
<path d="M-54 -54C-52 -82 -32 -96 0 -96C32 -96 52 -82 54 -54Z" fill="{c}"/><path d="M54 -54C52 -80 34 -95 6 -96C28 -86 34 -70 32 -54Z" fill="{c-}"/>
<path d="M-54 -57H54V-51H-54Z" fill="{c--}"/><path d="M-42 -64C-38 -78 -28 -85 -16 -88" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", hold=(0, -140), c="coral", desc="shiftga osilgan yoniq chiroq, hold — ilgagi")

prop("candle", 70, 100, """
<circle cx="-2" cy="-78" r="22" fill="#FFE08A" opacity=".45"/>
<path d="M20 -16C38 -24 40 2 22 -3" stroke="{c2-}" stroke-width="5" fill="none"/>
<rect x="-13" y="-60" width="22" height="50" rx="4" fill="{c}"/><path d="M2 -60H5Q9 -60 9 -56V-10H1Z" fill="{c-}"/>
<path d="M-13 -57Q-13 -61 -9 -61H5Q9 -61 9 -57V-44Q6 -38 3 -44V-50Q0 -54 -3 -50V-34Q-6 -28 -9 -34V-46Q-11 -48 -13 -46Z" fill="{c+}"/>
<path d="M-2 -60V-68" stroke="#4A4763" stroke-width="3" stroke-linecap="round"/>
<path d="M-2 -100C6 -88 10 -82 8 -74C6 -65 -10 -65 -12 -74C-14 -82 -6 -88 -2 -100Z" fill="#FF9A3D"/><path d="M-2 -86C3 -80 4 -76 3 -72C1 -67 -5 -67 -7 -72C-8 -76 -6 -80 -2 -86Z" fill="#FFE27A"/>
<path d="M-32 -14H28C28 -4 18 0 10 0H-14C-24 0 -32 -4 -32 -14Z" fill="{c2}"/><path d="M12 -14H28C28 -4 18 0 10 0H0C8 -2 12 -7 12 -14Z" fill="{c2-}"/>
<rect x="-17" y="-20" width="30" height="9" rx="3" fill="{c2+}"/>
""", hold=(28, -10), c="cream", c2="gold", desc="shamdondagi yoniq sham")

prop("clock", 100, 100, """
<circle cx="0" cy="-50" r="50" fill="{c}"/><path d="M28 -91A50 50 0 0 1 -28 -9A50 50 0 0 0 28 -91Z" fill="{c-}"/>
<circle cx="0" cy="-50" r="40" fill="{c2}"/><path d="M-40 -50A40 40 0 0 1 40 -50A41 37 0 0 0 -40 -50Z" fill="#2C2844" opacity=".1"/>
<path d="M0 -85V-77M0 -23V-15M-35 -50H-27M27 -50H35" stroke="#4A4763" stroke-width="5" stroke-linecap="round"/>
<path d="M17 -80L15 -76M30 -67L26 -65M30 -33L26 -35M17 -20L15 -24M-17 -20L-15 -24M-30 -33L-26 -35M-30 -67L-26 -65M-17 -80L-15 -76" stroke="#A9A9BD" stroke-width="3" stroke-linecap="round"/>
<path d="M0 -50L-15 -61" stroke="#35314F" stroke-width="6" stroke-linecap="round"/><path d="M0 -50L17 -73" stroke="#35314F" stroke-width="4" stroke-linecap="round"/><path d="M-3 -58L6 -26" stroke="#E8596A" stroke-width="2" stroke-linecap="round"/>
<circle cx="0" cy="-50" r="5" fill="#E8596A"/>
""", c="blue", c2="white", desc="devor soati")

prop("alarm-clock", 92, 104, """
<path d="M-28 -14L-38 -3M28 -14L38 -3" stroke="{c--}" stroke-width="9" stroke-linecap="round"/>
<path d="M-15 -96H15" stroke="#4A4763" stroke-width="5" stroke-linecap="round"/><path d="M0 -96V-84" stroke="#4A4763" stroke-width="5"/><path d="M-10 -101H10V-91H-10Z" fill="#4A4763"/>
<path d="M-44 -70C-50 -88 -30 -104 -13 -92Z" fill="{c2}"/><path d="M44 -70C50 -88 30 -104 13 -92Z" fill="{c2-}"/>
<circle cx="0" cy="-46" r="41" fill="{c}"/><path d="M22 -81A41 41 0 0 1 -24 -13A44 44 0 0 0 22 -81Z" fill="{c-}"/>
<circle cx="0" cy="-46" r="31" fill="#FFFFFF"/>
<path d="M0 -73V-67M0 -25V-19M-27 -46H-21M21 -46H27" stroke="#A9A9BD" stroke-width="4" stroke-linecap="round"/>
<path d="M0 -46V-62" stroke="#35314F" stroke-width="5" stroke-linecap="round"/><path d="M0 -46L14 -38" stroke="#35314F" stroke-width="4" stroke-linecap="round"/><circle cx="0" cy="-46" r="4" fill="#E8596A"/>
<path d="M-34 -56C-31 -66 -26 -72 -20 -76" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="red", c2="gold")

prop("grandfather-clock", 108, 300, """
<path d="M-40 -278Q-20 -278 0 -298Q20 -278 40 -278L44 -270H-44Z" fill="{c+}"/><circle cx="0" cy="-295" r="5" fill="#F2B632"/>
<rect x="-46" y="-270" width="92" height="90" rx="4" fill="{c}"/><path d="M36 -270H42Q46 -270 46 -266V-184Q46 -180 42 -180H36Z" fill="{c-}"/>
<circle cx="0" cy="-225" r="35" fill="#F2B632"/><circle cx="0" cy="-225" r="29" fill="#FFF8E6"/>
<path d="M0 -249V-243M0 -207V-201M-24 -225H-18M18 -225H24" stroke="#7A4D33" stroke-width="4" stroke-linecap="round"/><path d="M0 -225V-240M0 -225L11 -217" stroke="#35314F" stroke-width="4" stroke-linecap="round"/><circle cx="0" cy="-225" r="3" fill="#35314F"/>
<rect x="-36" y="-180" width="72" height="136" fill="{c}"/><path d="M27 -180H36V-44H27Z" fill="{c-}"/>
<rect x="-24" y="-168" width="48" height="112" rx="5" fill="{c--}"/>
<path d="M0 -168L6 -88" stroke="#F2B632" stroke-width="4"/><circle cx="7" cy="-82" r="12" fill="#F2B632"/><circle cx="4" cy="-85" r="4" fill="#FFE9A8"/>
<path d="M-18 -120L6 -164H18L-18 -98Z" fill="#FFFFFF" opacity=".18"/>
<rect x="-50" y="-186" width="100" height="10" rx="4" fill="{c+}"/><path d="M-40 -50H40L48 -38H-48Z" fill="{c+}"/><rect x="-48" y="-38" width="96" height="30" fill="{c}"/><path d="M36 -38H48V-8H36Z" fill="{c-}"/>
<rect x="-54" y="-10" width="108" height="10" rx="3" fill="{c--}"/>
""", shadow=1, c="#A8693F", desc="mayatnikli katta soat")

prop("mirror", 116, 164, """
<ellipse cx="0" cy="-78" rx="58" ry="78" fill="{c}"/><path d="M30 -145C70 -112 70 -30 14 -2C44 -30 54 -100 30 -145Z" fill="{c-}"/>
<path d="M-22 -150C-18 -162 -8 -164 0 -158C8 -164 18 -162 22 -150Z" fill="{c+}"/><circle cx="0" cy="-154" r="5" fill="{c-}"/>
<ellipse cx="0" cy="-78" rx="46" ry="66" fill="{c2}"/><path d="M28 -130C52 -100 54 -40 20 -18C-8 -4 -30 -26 -38 -42C0 -18 44 -60 28 -130Z" fill="{c2-}" opacity=".45"/>
<path d="M-30 -72L6 -126L20 -122L-26 -52Z" fill="#FFFFFF" opacity=".75"/><path d="M-18 -44L28 -112L32 -104L-12 -38Z" fill="#FFFFFF" opacity=".6"/>
""", c="gold", c2="#C4E6F7", desc="devorga osiladigan oval ko'zgu")

prop("standing-mirror", 136, 254, """
<path d="M-60 -150V-10M60 -150V-10" stroke="{c-}" stroke-width="9" stroke-linecap="round"/><path d="M-60 -34H60" stroke="{c--}" stroke-width="8"/>
<path d="M-66 0Q-64 -18 -52 -18H-46L-42 0ZM66 0Q64 -18 52 -18H46L42 0Z" fill="{c-}"/>
<rect x="-52" y="-254" width="104" height="212" rx="50" fill="{c}"/><path d="M8 -254C38 -252 52 -230 52 -204V-92C52 -60 34 -42 4 -42C34 -60 42 -90 42 -140C42 -200 40 -232 8 -254Z" fill="{c-}"/>
<rect x="-42" y="-244" width="84" height="192" rx="40" fill="{c2}"/>
<path d="M-32 -150L16 -224L30 -214L-32 -118Z" fill="#FFFFFF" opacity=".7"/><path d="M-28 -98L32 -190V-174L-24 -86Z" fill="#FFFFFF" opacity=".55"/>
<circle cx="-60" cy="-150" r="8" fill="{c+}"/><circle cx="60" cy="-150" r="8" fill="{c}"/>
""", shadow=1, c="#B57C52", c2="#C4E6F7", desc="polda turadigan katta ko'zgu")

prop("picture-frame", 136, 108, """
<rect x="-68" y="-108" width="136" height="108" rx="5" fill="{c}"/><path d="M68 -103V-5Q68 0 63 0H-63Q-68 0 -68 -5L-58 -10H58V-98L68 -108Z" fill="{c-}"/>
<rect x="-58" y="-98" width="116" height="88" fill="#FFFDF6"/><rect x="-49" y="-89" width="98" height="70" fill="#BFE4F8"/>
<circle cx="28" cy="-72" r="9" fill="#FFD25E"/><path d="M-49 -46L-22 -76L2 -50L16 -62L49 -36V-19H-49Z" fill="#8FA3FF"/><path d="M-22 -76L-12 -65L-18 -62L-24 -66L-31 -66Z" fill="#FFFFFF"/>
<path d="M-49 -38Q-20 -48 6 -36T49 -36V-19H-49Z" fill="#46AB79"/><path d="M-49 -28Q-10 -34 20 -26Q36 -22 49 -27V-19H-49Z" fill="#A3D5B3"/>
""", c="#B57C52", desc="ramkadagi manzara rasmi")

prop("family-photo", 124, 104, """
<rect x="-62" y="-104" width="124" height="104" rx="6" fill="{c}"/><path d="M62 -98V-6Q62 0 56 0H-56Q-62 0 -62 -6L-52 -10H52V-94L62 -104Z" fill="{c-}"/>
<rect x="-52" y="-94" width="104" height="84" fill="{c2}"/>
<path d="M-44 -10C-44 -34 -36 -42 -24 -42C-10 -42 -4 -34 -4 -10Z" fill="#5B8DEF"/><path d="M4 -10C4 -34 12 -42 24 -42C36 -42 44 -34 44 -10Z" fill="#E8596A"/>
<path d="M8 -46C4 -82 14 -84 24 -84C36 -84 44 -80 40 -46Q24 -34 8 -46Z" fill="#7A4D33"/>
<path d="M-29 -50H-19V-40Q-24 -34 -29 -40ZM19 -50H29V-40Q24 -34 19 -40Z" fill="#E9AE88"/><circle cx="-24" cy="-60" r="14" fill="#F6C6A0"/><circle cx="24" cy="-60" r="13" fill="#F6C6A0"/>
<path d="M-39 -60C-41 -78 -30 -80 -22 -79C-12 -79 -8 -72 -9 -60C-13 -68 -18 -70 -26 -69C-34 -70 -37 -66 -39 -60Z" fill="#4A4763"/><path d="M10 -58C10 -74 20 -78 30 -74C36 -72 38 -66 38 -58C34 -66 28 -70 24 -70C18 -66 14 -64 10 -58Z" fill="#7A4D33"/>
<path d="M-17 -10C-17 -24 -10 -28 0 -28C10 -28 17 -24 17 -10Z" fill="#FFD25E"/><circle cx="0" cy="-37" r="11" fill="#F6C6A0"/><path d="M-12 -37C-12 -50 -4 -52 2 -51C10 -50 12 -44 12 -37C6 -44 -2 -45 -12 -37Z" fill="#9A6244"/>
""", c="gold", c2="#D8EEF9", desc="oila surati ramkada: ota, ona, bola")

# --- gilam, parda, deraza, eshik ----------------------------------------------------------------------------------

prop("carpet", 316, 60, """
<path d="M-124 -60L-134 -58M-128 -50L-139 -48M-133 -40L-144 -38M-137 -30L-149 -28M-141 -20L-154 -18M-146 -10L-158 -8M124 -60L134 -58M128 -50L139 -48M133 -40L144 -38M137 -30L149 -28M141 -20L154 -18M146 -10L158 -8" stroke="{c2+}" stroke-width="4" stroke-linecap="round"/>
<path d="M-122 -60H122L149 0H-149Z" fill="{c}"/><path d="M-112 -54H112L133 -7H-133Z" fill="{c2}"/><path d="M-106 -50H106L123 -12H-123Z" fill="{c-}"/>
<path d="M0 -48L42 -31L0 -14L-42 -31Z" fill="{c2}"/><path d="M0 -41L25 -31L0 -21L-25 -31Z" fill="{c+}"/>
<path d="M-76 -42L-52 -31L-80 -20L-100 -31ZM76 -42L52 -31L80 -20L100 -31Z" fill="{c3}"/>
""", c="red", c2="cream", c3="amber", desc="polga yoyilgan gilam")

prop("curtain", 292, 284, """
<path d="M-134 -276H134" stroke="{c2}" stroke-width="8" stroke-linecap="round"/><circle cx="-138" cy="-276" r="8" fill="{c2-}"/><circle cx="138" cy="-276" r="8" fill="{c2-}"/>
<path d="M-130 -270H-14C-20 -200 -60 -140 -100 -114C-84 -80 -80 -40 -78 0H-132Z" fill="{c}"/><path d="M130 -270H14C20 -200 60 -140 100 -114C84 -80 80 -40 78 0H132Z" fill="{c}"/>
<path d="M-106 -270H-92C-94 -210 -104 -150 -116 -116H-122C-110 -160 -106 -220 -106 -270ZM-66 -270H-50C-56 -204 -86 -146 -108 -115H-114C-90 -150 -70 -210 -66 -270ZM-116 -110H-110C-104 -80 -102 -40 -102 0H-114C-112 -40 -112 -80 -116 -110ZM66 -270H50C56 -204 86 -146 108 -115H114C90 -150 70 -210 66 -270ZM106 -270H92C94 -210 104 -150 116 -116H122C110 -160 106 -220 106 -270ZM116 -110H110C104 -80 102 -40 102 0H114C112 -40 112 -80 116 -110Z" fill="{c-}"/>
<path d="M-130 -270H-14L-16 -258H-130ZM130 -270H14L16 -258H130Z" fill="{c+}"/>
<path d="M-131 -122Q-114 -106 -97 -118L-94 -108Q-114 -94 -131 -110ZM131 -122Q114 -106 97 -118L94 -108Q114 -94 131 -110Z" fill="{c3}"/>
<g fill="{c2-}"><rect x="-122" y="-282" width="6" height="14" rx="2"/><rect x="-74" y="-282" width="6" height="14" rx="2"/><rect x="-28" y="-282" width="6" height="14" rx="2"/><rect x="22" y="-282" width="6" height="14" rx="2"/><rect x="68" y="-282" width="6" height="14" rx="2"/><rect x="116" y="-282" width="6" height="14" rx="2"/></g>
""", c="violet", c2="#B57C52", c3="gold", desc="ochiq parda, orasiga window qo'yish mumkin")

prop("curtain-closed", 260, 284, """
<path d="M-118 -276H118" stroke="{c2}" stroke-width="8" stroke-linecap="round"/><circle cx="-122" cy="-276" r="8" fill="{c2-}"/><circle cx="122" cy="-276" r="8" fill="{c2-}"/>
<path d="M-114 -270H114L118 -4Q104 2 90 -4T60 -4T30 -4T0 -4T-30 -4T-60 -4T-90 -4T-118 -4Z" fill="{c}"/>
<path d="M-90 -270H-78L-72 -4Q-82 2 -90 -4ZM-50 -270H-38L-32 -4Q-42 2 -50 -4ZM34 -270H46L52 -4Q42 2 34 -4ZM76 -270H88L94 -4Q84 2 76 -4Z" fill="{c-}"/>
<path d="M-4 -270H4L6 -3H-6Z" fill="{c--}"/><path d="M-114 -270H114V-258H-114Z" fill="{c+}"/>
<path d="M-104 -240L-107 -40M-64 -240L-65 -60M20 -240L18 -40M62 -240L64 -70" stroke="{c+}" stroke-width="5" stroke-linecap="round" opacity=".7"/>
""", c="violet", c2="#B57C52", desc="yopiq parda")

prop("window", 190, 214, """
<rect x="-86" y="-214" width="172" height="204" rx="6" fill="{c}"/><path d="M76 -214H80Q86 -214 86 -208V-10H76Z" fill="{c-}"/>
<rect x="-74" y="-202" width="148" height="182" fill="{c2}"/><path d="M-74 -52Q-40 -78 0 -58T74 -62V-20H-74Z" fill="#A3D5B3"/><path d="M-74 -36Q-20 -52 30 -36Q56 -30 74 -38V-20H-74Z" fill="#6DBE93"/>
<circle cx="44" cy="-172" r="15" fill="#FFE27A"/><path d="M-62 -148C-62 -160 -46 -162 -43 -154C-38 -164 -20 -160 -21 -148Z" fill="#FFFFFF"/>
<path d="M-70 -120L-18 -198H4L-70 -88Z" fill="#FFFFFF" opacity=".25"/>
<path d="M-6 -206H6V-16H-6ZM-76 -122H76V-111H-76Z" fill="{c}"/><path d="M3 -202H6V-122H3ZM3 -111H6V-20H3ZM-74 -114H-6V-111H-74ZM6 -114H74V-111H6Z" fill="{c-}"/>
<rect x="-95" y="-16" width="190" height="16" rx="5" fill="{c}"/><path d="M-90 -5H90Q90 0 86 0H-86Q-90 0 -90 -5Z" fill="{c-}"/>
""", c="white", c2="#A9DBF7", desc="kunduzgi deraza")

prop("window-open", 304, 214, """
<rect x="-86" y="-214" width="172" height="204" rx="6" fill="{c}"/><rect x="-74" y="-202" width="148" height="182" fill="{c2}"/>
<path d="M-74 -56Q-34 -84 4 -62T74 -66V-20H-74Z" fill="#A3D5B3"/><path d="M-74 -38Q-20 -54 30 -38Q56 -32 74 -40V-20H-74Z" fill="#6DBE93"/>
<circle cx="42" cy="-168" r="17" fill="#FFE27A"/><path d="M-60 -138C-60 -154 -40 -158 -35 -147C-28 -160 -4 -156 -6 -138Z" fill="#FFFFFF"/>
<path d="M22 -118Q29 -126 35 -118Q41 -126 48 -118" stroke="#4A4763" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-74 -202L-150 -212V-6L-74 -20ZM-85 -190V-117L-139 -115V-199ZM-85 -106V-32L-139 -21V-104Z" fill="{c}" fill-rule="evenodd"/><path d="M-85 -190V-117L-139 -115V-199ZM-85 -106V-32L-139 -21V-104Z" fill="#DDF1FF" opacity=".75"/>
<path d="M74 -202L150 -212V-6L74 -20ZM85 -190V-117L139 -115V-199ZM85 -106V-32L139 -21V-104Z" fill="{c-}" fill-rule="evenodd"/><path d="M85 -190V-117L139 -115V-199ZM85 -106V-32L139 -21V-104Z" fill="#DDF1FF" opacity=".75"/>
<path d="M-132 -140L-100 -188V-172L-132 -124ZM98 -60L130 -98V-82L98 -44Z" fill="#FFFFFF" opacity=".7"/>
<rect x="-95" y="-16" width="190" height="16" rx="5" fill="{c}"/><path d="M-90 -5H90Q90 0 86 0H-86Q-90 0 -90 -5Z" fill="{c-}"/>
""", c="white", c2="#A9DBF7", desc="qanotlari ochilgan deraza")

prop("window-night", 190, 214, """
<rect x="-86" y="-214" width="172" height="204" rx="6" fill="{c}"/><path d="M76 -214H80Q86 -214 86 -208V-10H76Z" fill="{c-}"/>
<rect x="-74" y="-202" width="148" height="182" fill="{c2}"/><path d="M-74 -56Q-40 -80 0 -60T74 -64V-20H-74Z" fill="{c2-}"/><path d="M-74 -38Q-20 -52 30 -38Q56 -32 74 -40V-20H-74Z" fill="{c2--}"/>
<path d="M50 -188A20 20 0 1 0 62 -156A24 24 0 0 1 50 -188Z" fill="#FFE9A8"/>
<path d="M-50 -184L-47 -177L-40 -174L-47 -171L-50 -164L-53 -171L-60 -174L-53 -177Z" fill="#FFF3C4"/>
<g fill="#FFFFFF"><circle cx="-24" cy="-190" r="2"/><circle cx="-26" cy="-146" r="3"/><circle cx="-58" cy="-138" r="2"/><circle cx="22" cy="-140" r="2"/><circle cx="-44" cy="-98" r="2"/><circle cx="40" cy="-94" r="3"/><circle cx="18" cy="-192" r="2"/></g>
<path d="M-6 -206H6V-16H-6ZM-76 -122H76V-111H-76Z" fill="{c}"/><path d="M3 -202H6V-122H3ZM3 -111H6V-20H3ZM-74 -114H-6V-111H-74ZM6 -114H74V-111H6Z" fill="{c-}"/>
<rect x="-95" y="-16" width="190" height="16" rx="5" fill="{c}"/><path d="M-90 -5H90Q90 0 86 0H-86Q-90 0 -90 -5Z" fill="{c-}"/>
""", c="white", c2="navy", desc="tungi deraza: oy va yulduzlar")

prop("broken-window", 200, 214, """
<rect x="-86" y="-214" width="172" height="204" rx="6" fill="{c}"/><path d="M76 -214H80Q86 -214 86 -208V-10H76Z" fill="{c-}"/>
<rect x="-74" y="-202" width="148" height="182" fill="{c2}"/><path d="M-70 -70L-6 -190H14L-70 -30Z" fill="#FFFFFF" opacity=".35"/>
<path d="M-28 -148L-8 -128L-2 -164L14 -132L46 -152L34 -116L60 -104L32 -92L42 -58L14 -76L0 -44L-12 -78L-46 -60L-30 -94L-58 -108L-30 -118Z" fill="#4A4763"/>
<path d="M-28 -148L-56 -190M-2 -164L4 -202M46 -152L68 -184M60 -104L74 -100M42 -58L62 -30M0 -44L-4 -20M-46 -60L-66 -36M-58 -108L-74 -112M-43 -168L-62 -160M57 -168L46 -186M52 -44L70 -50M-56 -48L-46 -28" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-74 -202H74M-74 -202V-20" stroke="{c-}" stroke-width="4" fill="none"/>
<rect x="-95" y="-22" width="190" height="16" rx="5" fill="{c}"/><path d="M-90 -11H90Q90 -6 86 -6H-86Q-90 -6 -90 -11Z" fill="{c-}"/>
<path d="M-60 -22L-48 -40L-38 -22ZM22 -22L38 -32L48 -22ZM-100 0L-84 -12L-76 0ZM70 0L84 -16L100 0Z" fill="#D4EEFB"/><path d="M-48 -40L-38 -22H-46ZM84 -16L100 0H88Z" fill="#8CC4E6"/>
""", c="white", c2="#A9DBF7", desc="oynasi singan deraza")

prop("door", 158, 322, """
<path d="M-79 0V-316Q-79 -322 -73 -322H73Q79 -322 79 -316V0H64V-306H-64V0Z" fill="{c2}"/><path d="M79 0V-316Q79 -322 73 -322H70V0ZM-64 0V-306H-60V0Z" fill="{c2-}"/>
<rect x="-62" y="-306" width="124" height="306" fill="{c}"/>
<path d="M-48 -288H-6V-170H-48ZM6 -288H48V-170H6ZM-48 -128H-6V-22H-48ZM6 -128H48V-22H6Z" fill="{c-}"/><path d="M-42 -282H-6V-170H-42ZM12 -282H48V-170H12ZM-42 -122H-6V-22H-42ZM12 -122H48V-22H12Z" fill="{c+}"/>
<path d="M-62 -306H62V-300H-62Z" fill="{c--}" opacity=".5"/><rect x="42" y="-164" width="13" height="32" rx="6" fill="{c3-}"/><circle cx="48" cy="-150" r="8" fill="{c3}"/><circle cx="46" cy="-152" r="3" fill="{c3++}"/>
""", shadow=1, c="#C98F62", c2="#F3E4CF", c3="gold", desc="yopiq eshik")

prop("door-open", 236, 326, """
<path d="M-40 -8V-312Q-40 -318 -34 -318H112Q118 -318 118 -312V-8Z" fill="{c2}"/><path d="M118 -8V-312Q118 -318 112 -318H109V-8Z" fill="{c2-}"/>
<rect x="-26" y="-304" width="129" height="296" fill="{c4}"/><path d="M-26 -70H103V-8H-26Z" fill="{c4-}"/><path d="M10 -70H66L92 -8H-14Z" fill="#FFFFFF" opacity=".4"/>
<path d="M-26 -304H103V-296H-14V-8H-26Z" fill="{c4--}" opacity=".5"/>
<path d="M-26 -304L-112 -326Q-117 -326 -117 -320V-5Q-117 0 -112 0L-26 -8Z" fill="{c}"/><path d="M-117 -320Q-117 -326 -112 -326L-108 -325V0H-112Q-117 0 -117 -5Z" fill="{c-}"/>
<path d="M-94 -302L-42 -288V-174L-94 -178ZM-94 -134L-42 -134V-28L-94 -24Z" fill="{c-}"/><path d="M-89 -295L-42 -283V-174L-89 -178ZM-89 -128L-42 -128V-28L-89 -24Z" fill="{c+}"/>
<rect x="-106" y="-172" width="11" height="32" rx="5" fill="{c3-}"/><circle cx="-100" cy="-157" r="8" fill="{c3}"/><circle cx="-102" cy="-159" r="3" fill="{c3++}"/>
""", shadow=1, c="#C98F62", c2="#F3E4CF", c3="gold", c4="#FFE9B8", desc="ochiq eshik, ichkaridan yorug'lik (c4)")

prop("stairs", 308, 300, """
<path d="M-144 0V-26H-104V-56H-64V-86H-24V-116H16V-146H56V-176H96V-206H144V0Z" fill="{c2}"/><path d="M-116 0L144 -192V-160L-72 0Z" fill="{c2-}" opacity=".55"/>
<path d="M-144 -26H-138V0H-144ZM-104 -56H-98V-26H-104ZM-64 -86H-58V-56H-64ZM-24 -116H-18V-86H-24ZM16 -146H22V-116H16ZM56 -176H62V-146H56ZM96 -206H102V-176H96Z" fill="{c-}"/>
<path d="M-124 -32V-114M-84 -62V-144M-44 -92V-174M-4 -122V-204M36 -152V-234M76 -182V-264" stroke="{c3}" stroke-width="6"/>
<path d="M-134 -108L112 -292H140" stroke="{c}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M-133 -111L111 -294" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
<path d="M-140 -26V-116H-128V-26ZM116 -208V-292H128V-208Z" fill="{c-}"/><circle cx="-134" cy="-118" r="9" fill="{c}"/>
<path d="M-150 -34H-98V-26H-150ZM-110 -64H-58V-56H-110ZM-70 -94H-18V-86H-70ZM-30 -124H22V-116H-30ZM10 -154H62V-146H10ZM50 -184H102V-176H50ZM90 -214H146V-206H90Z" fill="{c}"/>
""", shadow=1, c="#C98F62", c2="cream", c3="white", desc="chapdan o'ngga ko'tariladi, pog'ona 40x30")

prop("fireplace", 268, 216, """
<rect x="-112" y="-190" width="224" height="182" fill="{c}"/><path d="M100 -190H112V-8H100Z" fill="{c-}"/>
<path d="M-104 -172H-76V-160H-104ZM-70 -172H-34V-160H-70ZM34 -154H70V-142H34ZM-30 -178H8V-166H-30ZM62 -176H94V-164H62ZM-98 -132H-72V-120H-98ZM74 -124H98V-112H74ZM-104 -92H-78V-80H-104ZM76 -84H100V-72H76ZM-98 -52H-74V-40H-98ZM74 -44H98V-32H74Z" fill="{c-}"/>
<path d="M14 -174H46V-162H14ZM-60 -154H-26V-142H-60ZM76 -154H98V-142H76ZM-104 -152H-82V-140H-104ZM-104 -72H-78V-60H-104ZM74 -104H100V-92H74ZM76 -64H100V-52H76Z" fill="{c+}"/>
<path d="M-66 -8V-94C-66 -144 66 -144 66 -94V-8Z" fill="{c+}"/><path d="M-56 -8V-92C-56 -132 56 -132 56 -92V-8Z" fill="#35314F"/>
<path d="M-6 -106C4 -88 26 -80 32 -54C38 -28 22 -16 0 -16C-24 -16 -38 -30 -32 -52C-30 -64 -22 -68 -20 -80C-14 -76 -10 -70 -10 -64C-4 -74 -4 -92 -6 -106Z" fill="#FF8A3D"/>
<path d="M2 -78C6 -64 20 -56 20 -40C20 -24 10 -18 -2 -18C-16 -18 -24 -28 -18 -42C-14 -40 -10 -40 -8 -44C-2 -52 2 -64 2 -78Z" fill="#FFD25E"/>
<path d="M-42 -14L36 -28" stroke="#7A4D33" stroke-width="13" stroke-linecap="round"/><path d="M42 -14L-34 -28" stroke="#9A6244" stroke-width="13" stroke-linecap="round"/><circle cx="42" cy="-14" r="5" fill="#D9AE82"/><circle cx="-42" cy="-14" r="5" fill="#D9AE82"/>
<rect x="-124" y="-202" width="248" height="13" rx="3" fill="{c2-}"/><rect x="-134" y="-216" width="268" height="16" rx="5" fill="{c2}"/><rect x="-128" y="-214" width="254" height="4" rx="2" fill="{c2+}"/>
<rect x="-130" y="-10" width="260" height="10" rx="3" fill="#A9A9BD"/>
""", shadow=1, c="#D9826B", c2="#B57C52", desc="yonib turgan kamin, tokchasi y=-216")

# --- hammom ------------------------------------------------------------------------------------------------------

prop("bathtub", 300, 146, """
<path d="M-94 -20C-94 -8 -106 -8 -104 0H-86C-78 -4 -74 -12 -74 -20ZM94 -20C94 -8 106 -8 104 0H86C78 -4 74 -12 74 -20Z" fill="{c2}"/>
<path d="M-126 -88V-130Q-126 -142 -114 -142H-108Q-98 -142 -98 -132V-124" stroke="{c2}" stroke-width="9" stroke-linecap="round" fill="none"/><path d="M-136 -112H-118" stroke="{c2-}" stroke-width="7" stroke-linecap="round"/>
<circle cx="-62" cy="-96" r="15" fill="#FFFFFF"/><circle cx="-36" cy="-104" r="19" fill="#FFFFFF"/><circle cx="-6" cy="-98" r="17" fill="#FFFFFF"/><circle cx="22" cy="-104" r="15" fill="#FFFFFF"/><circle cx="46" cy="-94" r="13" fill="#FFFFFF"/><circle cx="-24" cy="-98" r="9" fill="#D4EEFB"/><circle cx="24" cy="-98" r="8" fill="#D4EEFB"/><circle cx="-56" cy="-122" r="5" fill="#D4EEFB"/><circle cx="4" cy="-126" r="6" fill="#D4EEFB"/>
<path d="M66 -92C60 -108 78 -110 86 -104C84 -118 106 -122 108 -106C108 -98 104 -96 104 -88H72Z" fill="#FFD25E"/><path d="M106 -110L118 -106L107 -102Z" fill="#FF8A3D"/><circle cx="100" cy="-110" r="2" fill="#35314F"/>
<path d="M-140 -84H140C136 -36 112 -16 80 -16H-80C-112 -16 -136 -36 -140 -84Z" fill="{c}"/><path d="M140 -84C136 -36 112 -16 80 -16H-80C-94 -16 -106 -20 -116 -28C0 -22 92 -30 104 -84Z" fill="{c-}"/>
<rect x="-150" y="-94" width="300" height="14" rx="7" fill="{c}"/><path d="M-140 -80H140V-76H-140Z" fill="{c--}" opacity=".5"/>
""", shadow=1, c="white", c2="gold", desc="ko'pikli vanna, chekkasi y=-94; ichidagi odamni orqasiga qo'ying")

prop("shower", 172, 316, """
<rect x="-80" y="-316" width="160" height="306" rx="6" fill="{c}"/>
<path d="M-80 -265H80M-80 -214H80M-80 -163H80M-80 -112H80M-80 -61H80M-40 -316V-12M0 -316V-12M40 -316V-12" stroke="{c+}" stroke-width="3"/>
<path d="M54 -140V-280Q54 -294 40 -294H4Q-8 -294 -8 -282V-272" stroke="{c2}" stroke-width="8" stroke-linecap="round" fill="none"/>
<path d="M-36 -254C-34 -272 -22 -276 -8 -276C6 -276 18 -272 20 -254Z" fill="{c2}"/><path d="M4 -275C14 -273 19 -266 20 -254H6Z" fill="{c2-}"/><rect x="-39" y="-257" width="62" height="7" rx="3" fill="{c2-}"/>
<path d="M-28 -238L-31 -218M-8 -238V-216M12 -238L15 -218M-20 -204L-23 -182M4 -204L6 -180M-33 -196L-37 -174M20 -194L24 -172M-8 -196V-174M-28 -160L-32 -138M-10 -154V-132M10 -160L13 -138M28 -152L32 -130M-40 -150L-44 -130M-20 -120L-23 -98M2 -114V-92M20 -118L23 -96M-38 -110L-42 -88M36 -110L40 -90M-10 -78V-56M12 -76L14 -54M-30 -80L-33 -58M32 -72L35 -52" stroke="#5B9DEF" stroke-width="4" stroke-linecap="round"/>
<rect x="40" y="-150" width="28" height="18" rx="8" fill="{c2}"/><circle cx="54" cy="-141" r="5" fill="#E8596A"/>
<path d="M-86 -18H86L80 0H-80Z" fill="#FFFFFF"/><path d="M-84 -8H83L80 0H-80Z" fill="#DCDAEA"/><ellipse cx="-2" cy="-18" rx="52" ry="5" fill="#BFE4F8"/>
""", shadow=1, c="#CBE8F5", c2="#A9A9BD", desc="dush, suvi oqib turibdi")

prop("toilet", 124, 158, """
<rect x="-56" y="-146" width="40" height="78" rx="6" fill="{c}"/><path d="M-26 -146H-22Q-16 -146 -16 -140V-68H-26Z" fill="{c-}"/><rect x="-60" y="-154" width="48" height="11" rx="5" fill="{c}"/><path d="M-58 -146H-14V-143H-58Z" fill="{c-}"/><rect x="-44" y="-158" width="14" height="6" rx="3" fill="#A9A9BD"/>
<path d="M-14 -84L-10 -142Q-9 -150 -2 -149Q5 -148 4 -140L-4 -82Z" fill="{c2}"/><path d="M-3 -149Q5 -148 4 -140L-4 -82H-9Z" fill="{c2-}"/>
<path d="M-50 -72H56C58 -48 42 -34 24 -28L28 0H-34L-30 -34Q-50 -44 -50 -72Z" fill="{c}"/><path d="M56 -72C58 -48 42 -34 24 -28L28 0H8L6 -34C26 -40 36 -54 38 -72Z" fill="{c-}"/>
<path d="M-50 -72H56L55 -64H-49Z" fill="{c-}" opacity=".7"/><rect x="-24" y="-83" width="86" height="12" rx="6" fill="{c2}"/><path d="M-18 -74H60Q58 -71 56 -71H-18Q-22 -71 -18 -74Z" fill="{c2-}"/>
<rect x="-40" y="-8" width="74" height="8" rx="4" fill="{c}"/><path d="M4 -8H30Q34 -8 34 -4Q34 0 30 0H4Z" fill="{c-}"/>
""", shadow=1, c="white", c2="sky", desc="yon tomondan, o'rindiq y=-82, o'ngga qaragan")

prop("washbasin", 148, 168, """
<path d="M-17 -76H17L24 0H-24Z" fill="{c}"/><path d="M6 -76H17L24 0H10Z" fill="{c-}"/><rect x="-30" y="-8" width="60" height="8" rx="4" fill="{c-}"/>
<path d="M-26 -116V-146Q-26 -162 -10 -162Q6 -162 6 -148V-142" stroke="{c2}" stroke-width="10" stroke-linecap="round" fill="none"/><path d="M-44 -132H-30" stroke="{c2-}" stroke-width="8" stroke-linecap="round"/>
<path d="M6 -134V-118" stroke="#5B9DEF" stroke-width="7" stroke-linecap="round"/>
<path d="M-66 -110H66C64 -76 38 -64 0 -64C-38 -64 -64 -76 -66 -110Z" fill="{c}"/><path d="M66 -110C64 -76 38 -64 0 -64C-12 -64 -24 -65 -34 -68C10 -68 40 -78 42 -110Z" fill="{c-}"/>
<rect x="-74" y="-120" width="148" height="14" rx="7" fill="{c}"/><path d="M-64 -106H64V-102H-64Z" fill="{c--}" opacity=".45"/>
""", shadow=1, c="white", c2="#A9A9BD", desc="qo'l yuvgich, suvi oqyapti, chekkasi y=-120")

prop("towel", 108, 122, """
<path d="M-22 -108H38V-20H-22Z" fill="{c-}"/>
<path d="M-50 -110H50" stroke="#A9A9BD" stroke-width="7" stroke-linecap="round"/><circle cx="-49" cy="-110" r="7" fill="#7E7C98"/><circle cx="49" cy="-110" r="7" fill="#7E7C98"/>
<path d="M-36 -108Q-36 -117 -26 -117H22Q30 -117 30 -108L32 -10H-36Z" fill="{c}"/><path d="M18 -117H22Q30 -117 30 -108L32 -10H22Z" fill="{c-}"/>
<path d="M-36 -42H31V-34H-36ZM-36 -29H31V-25H-36Z" fill="{c2}"/><path d="M-33 -10V-2M-24 -10V-2M-15 -10V-2M-6 -10V-2M3 -10V-2M12 -10V-2M21 -10V-2M29 -10V-2" stroke="{c+}" stroke-width="4" stroke-linecap="round"/>
<path d="M-26 -104V-54" stroke="{c+}" stroke-width="6" stroke-linecap="round"/>
""", hold=(0, -112), c="teal", c2="white", desc="ilgichdagi sochiq")

prop("soap", 86, 70, """
<path d="M-40 -24C-40 -34 -30 -38 -4 -38C24 -38 36 -34 36 -24V-14C36 -4 26 0 -2 0C-32 0 -40 -4 -40 -14Z" fill="{c-}"/><path d="M-40 -26C-40 -36 -28 -40 -2 -40C26 -40 36 -36 36 -26C36 -14 26 -10 -2 -10C-30 -10 -40 -14 -40 -26Z" fill="{c}"/>
<ellipse cx="-2" cy="-25" rx="23" ry="8" fill="{c-}"/><path d="M-24 -24C-20 -32 16 -32 20 -24C14 -20 -18 -20 -24 -24Z" fill="{c+}"/>
<circle cx="24" cy="-40" r="11" fill="#D4EEFB"/><circle cx="36" cy="-28" r="7" fill="#EAF7FE"/><circle cx="10" cy="-46" r="7" fill="#EAF7FE"/><circle cx="26" cy="-61" r="8" fill="#D4EEFB"/><circle cx="-14" cy="-56" r="6" fill="#D4EEFB"/><circle cx="4" cy="-65" r="4" fill="#EAF7FE"/>
<path d="M18 -42Q19 -47 24 -47M21 -62Q22 -66 26 -66M-17 -57Q-17 -59 -14 -60" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="pink", desc="ko'pikli sovun")

prop("toothbrush", 34, 104, """
<path d="M-15 -100H-3V-72H-15Z" fill="#FFFFFF"/><path d="M-15 -93H-3V-86H-15ZM-15 -79H-3V-72H-15Z" fill="{c2}"/>
<path d="M-4 -98C-4 -106 7 -106 7 -98V-72C7 -60 4 -56 5 -48C8 -36 12 -20 9 -6C7 2 -4 2 -5 -6C-8 -22 -2 -40 -1 -50C0 -58 -4 -62 -4 -72Z" fill="{c}"/>
<path d="M3 -103C6 -102 7 -100 7 -98V-72C7 -60 4 -56 5 -48C8 -36 12 -20 9 -6C8 -2 5 0 2 0C7 -16 3 -36 1 -48C1 -58 3 -62 3 -72Z" fill="{c-}"/>
<path d="M-1 -10C-2 -20 -1 -28 1 -36" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", hold=(2, -22), c="blue", c2="mint")

prop("toothpaste", 48, 104, """
<rect x="-24" y="-104" width="48" height="11" rx="3" fill="{c-}"/><path d="M-18 -104V-93M-9 -104V-93M0 -104V-93M9 -104V-93M18 -104V-93" stroke="{c--}" stroke-width="2"/>
<path d="M-23 -94H23C22 -66 20 -40 14 -20H-14C-20 -40 -22 -66 -23 -94Z" fill="{c}"/><path d="M-23 -80C-6 -66 6 -84 22 -72C21 -60 20 -50 18 -40C4 -54 -8 -36 -20 -48Z" fill="{c2}"/><path d="M-22 -66C-6 -52 8 -70 21 -58L20 -50C6 -62 -8 -42 -21 -56Z" fill="{c3}"/>
<path d="M12 -94H23C22 -66 20 -40 14 -20H6C12 -42 13 -68 12 -94Z" fill="#2B1F5C" opacity=".12"/>
<path d="M-12 -21H12L10 -2Q10 0 8 0H-8Q-10 0 -10 -2Z" fill="{c3}"/><path d="M-6 -16V-3M0 -16V-3M6 -16V-3" stroke="{c3-}" stroke-width="2"/>
""", c="white", c2="sky", c3="red", desc="tish pastasi tyubigi")

prop("comb", 104, 38, """
<path d="M-8 -26V-6M0 -26V-4M8 -26V-3M16 -26V-2M24 -26V-2M32 -26V-2M40 -26V-3" stroke="{c-}" stroke-width="5" stroke-linecap="round"/><path d="M42 -28H50V-6Q50 0 46 0Q42 0 42 -6Z" fill="{c-}"/>
<path d="M-52 -26C-52 -34 -46 -36 -38 -35C-26 -33 -18 -38 -4 -38H42Q52 -38 52 -28V-22H-10C-18 -22 -24 -18 -36 -17C-46 -16 -52 -18 -52 -26Z" fill="{c}"/>
<path d="M-6 -33H40" stroke="{c++}" stroke-width="3" stroke-linecap="round"/><circle cx="-43" cy="-26" r="3" fill="{c--}"/>
""", hold=(-32, -26), c="magenta", desc="taroq, dastasi chapda")

prop("hairdryer", 112, 104, """
<path d="M-30 -52H-6L2 -10Q3 0 -7 0H-14Q-22 0 -23 -8Z" fill="{c2}"/><path d="M-16 -52H-6L2 -10Q3 0 -7 0H-10Q-6 -4 -7 -10Z" fill="{c2-}"/><rect x="-22" y="-38" width="9" height="15" rx="4" fill="#FFFFFF" opacity=".85"/>
<path d="M-56 -72C-56 -94 -40 -104 -20 -104C0 -104 14 -94 40 -92V-54C14 -52 0 -42 -20 -42C-40 -42 -56 -52 -56 -72Z" fill="{c}"/>
<path d="M-54 -62C-30 -54 10 -72 40 -70V-54C14 -52 0 -42 -20 -42C-38 -42 -52 -50 -54 -62Z" fill="{c-}"/>
<path d="M38 -94H50Q56 -94 56 -88V-58Q56 -52 50 -52H38Z" fill="{c2}"/><path d="M38 -70H56V-58Q56 -52 50 -52H38Z" fill="{c2-}"/>
<circle cx="-30" cy="-73" r="14" fill="{c--}"/><path d="M-39 -79H-21M-41 -73H-19M-39 -67H-21" stroke="{c+}" stroke-width="3" stroke-linecap="round"/><path d="M-34 -96Q-14 -101 6 -94" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", hold=(-12, -24), c="pink", c2="charcoal", desc="fen, o'ngga puflaydi")

# --- yostiq, ko'rpa, vaza, gul -----------------------------------------------------------------------------------

prop("pillow", 104, 66, """
<path d="M-46 -62C-30 -56 30 -56 46 -62C54 -64 54 -56 50 -50C44 -40 44 -26 50 -16C54 -8 54 -2 46 -4C30 -8 -30 -8 -46 -4C-54 -2 -54 -8 -50 -16C-44 -26 -44 -40 -50 -50C-54 -56 -54 -64 -46 -62Z" fill="{c}"/>
<path d="M46 -62C54 -64 54 -56 50 -50C44 -40 44 -26 50 -16C54 -8 54 -2 46 -4C30 -8 -30 -8 -46 -4C-50 -3 -52 -5 -52 -8C-20 -18 34 -16 34 -40C34 -50 36 -58 46 -62Z" fill="{c-}"/>
<path d="M-34 -48Q-18 -52 0 -51" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M-40 -14Q-34 -20 -28 -20M34 -46Q30 -42 24 -42" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".6"/>
""", c="#C9D9FF")

prop("blanket", 128, 76, """
<path d="M-60 -24H54Q64 -24 64 -13Q64 -2 54 -2H-60Q-64 -4 -64 -13Q-64 -22 -60 -24Z" fill="{c-}"/><path d="M-58 -48H52Q62 -48 62 -36Q62 -24 52 -24H-58Q-62 -26 -62 -36Q-62 -46 -58 -48Z" fill="{c}"/><path d="M-58 -72H48Q60 -72 60 -60Q60 -48 48 -48H-58Q-62 -50 -62 -60Q-62 -70 -58 -72Z" fill="{c+}"/>
<path d="M-40 -72H-30V-48H-40ZM-40 -48H-30V-24H-40ZM-40 -24H-30V-2H-40ZM24 -72H34V-48H24ZM24 -48H34V-24H24ZM24 -24H34V-2H24Z" fill="{c2}"/><path d="M-20 -72H-16V-2H-20ZM12 -72H16V-2H12Z" fill="{c2}" opacity=".7"/>
<path d="M-60 -49H50M-60 -25H54" stroke="{c--}" stroke-width="3" stroke-linecap="round" opacity=".6"/>
<path d="M-58 -72Q-20 -78 48 -72" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="coral", c2="cream", desc="taxlangan ko'rpa/adyol")

prop("vase", 62, 96, """
<path d="M-14 -94C-8 -84 -10 -78 -16 -72C-34 -56 -36 -26 -18 -4Q-16 0 -12 0H12Q16 0 18 -4C36 -26 34 -56 16 -72C10 -78 8 -84 14 -94Z" fill="{c}"/>
<path d="M4 -94H14C8 -84 10 -78 16 -72C34 -56 36 -26 18 -4Q16 0 12 0H0C22 -22 24 -52 8 -70C2 -78 2 -86 4 -94Z" fill="{c-}"/>
<path d="M-30 -42Q0 -32 30 -42L30 -32Q0 -22 -30 -32Z" fill="{c2}"/><ellipse cx="0" cy="-93" rx="16" ry="3" fill="{c--}"/><path d="M-20 -56C-18 -62 -14 -66 -11 -69" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", hold=(0, -50), c="blue", c2="cream", desc="bo'sh vaza")

prop("vase-flowers", 116, 176, """
<path d="M-2 -76C-6 -104 -26 -114 -34 -124M0 -76C0 -110 -4 -130 -4 -146M4 -76C8 -104 26 -112 34 -126M-2 -80C-12 -96 -30 -96 -42 -94M4 -80C14 -92 28 -94 42 -92" stroke="#2F7D5B" stroke-width="4" fill="none"/>
<path d="M-6 -94C-24 -90 -34 -78 -36 -70C-22 -70 -8 -78 -6 -94ZM8 -92C24 -90 36 -80 40 -68C24 -68 10 -76 8 -92ZM0 -112C12 -114 18 -124 18 -134C6 -132 0 -124 0 -112Z" fill="#46AB79"/>
<g fill="{c2}"><circle cx="-4" cy="-163" r="9"/><circle cx="9" cy="-153" r="9"/><circle cx="4" cy="-139" r="9"/><circle cx="-12" cy="-139" r="9"/><circle cx="-17" cy="-153" r="9"/></g><circle cx="-4" cy="-149" r="7" fill="#FFD25E"/>
<g fill="{c3}"><circle cx="-36" cy="-140" r="8"/><circle cx="-25" cy="-132" r="8"/><circle cx="-29" cy="-119" r="8"/><circle cx="-43" cy="-119" r="8"/><circle cx="-47" cy="-132" r="8"/><circle cx="36" cy="-142" r="8"/><circle cx="47" cy="-134" r="8"/><circle cx="43" cy="-121" r="8"/><circle cx="29" cy="-121" r="8"/><circle cx="25" cy="-134" r="8"/></g><circle cx="-36" cy="-128" r="6" fill="#FFF1D6"/><circle cx="36" cy="-130" r="6" fill="#FFF1D6"/>
<circle cx="-45" cy="-93" r="9" fill="{c2+}"/><circle cx="45" cy="-91" r="9" fill="{c2+}"/><circle cx="-45" cy="-93" r="4" fill="{c2}"/><circle cx="45" cy="-91" r="4" fill="{c2}"/>
<path d="M-16 -80H16C12 -72 14 -68 18 -62C32 -46 32 -22 18 -4Q16 0 12 0H-12Q-16 0 -18 -4C-32 -22 -32 -46 -18 -62C-14 -68 -12 -72 -16 -80Z" fill="{c}"/><path d="M6 -80H16C12 -72 14 -68 18 -62C32 -46 32 -22 18 -4Q16 0 12 0H0C20 -20 22 -44 8 -62C4 -68 4 -74 6 -80Z" fill="{c-}"/>
<path d="M-21 -48C-19 -54 -16 -57 -13 -60" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", hold=(0, -36), c="sky", c2="pink", c3="violet", desc="gulli vaza")

prop("broken-vase", 184, 84, """
<ellipse cx="6" cy="-8" rx="84" ry="8" fill="#BFE4F8"/>
<path d="M-50 -4C-68 -22 -68 -44 -56 -58L-46 -46L-36 -66L-26 -48L-14 -62L-8 -42L0 -50C4 -34 0 -18 -14 -4Q-16 0 -20 0H-44Q-48 0 -50 -4Z" fill="{c}"/><path d="M-14 -62L-8 -42L0 -50C4 -34 0 -18 -14 -4Q-16 0 -20 0H-32C-14 -18 -10 -36 -14 -62Z" fill="{c-}"/>
<path d="M-62 -32Q-32 -22 2 -32V-24Q-30 -14 -61 -24Z" fill="{c2}"/>
<path d="M14 -4L28 -32L46 -22L40 -2Z" fill="{c}"/><path d="M28 -32L46 -22L40 -2L34 -3Z" fill="{c-}"/><path d="M-90 -2L-82 -18L-70 -2Z" fill="{c}"/><path d="M74 0L80 -14L92 -4L88 0Z" fill="{c-}"/><path d="M50 -2L56 -10L64 -1Z" fill="{c+}"/><path d="M18 -52L30 -62L34 -48Z" fill="{c-}"/><path d="M-6 -78L6 -84L4 -70Z" fill="{c}"/>
<path d="M10 -6C34 -14 50 -10 64 -22" stroke="#2F7D5B" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M36 -10C36 -20 46 -26 54 -26C54 -16 46 -10 36 -10Z" fill="#46AB79"/>
<g fill="{c3}"><circle cx="70" cy="-34" r="7"/><circle cx="78" cy="-26" r="7"/><circle cx="74" cy="-16" r="7"/><circle cx="63" cy="-17" r="7"/><circle cx="60" cy="-28" r="7"/></g><circle cx="69" cy="-24" r="5" fill="#FFD25E"/>
""", c="blue", c2="cream", c3="pink", desc="singan vaza, suv va gul yerda")

prop("plant", 132, 176, """
<path d="M-2 -54C-8 -92 -30 -112 -40 -118M0 -54C0 -104 2 -130 4 -150M2 -54C10 -92 30 -106 42 -112M-2 -54C-16 -72 -34 -78 -48 -76M2 -54C16 -72 34 -74 50 -70" stroke="{c-}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-8 -92C-34 -92 -58 -108 -62 -140C-34 -140 -10 -122 -8 -92Z" fill="{c}"/><path d="M8 -90C10 -118 34 -138 62 -134C60 -106 36 -88 8 -90Z" fill="{c-}"/>
<path d="M2 -98C-22 -118 -20 -154 6 -176C30 -152 28 -118 2 -98Z" fill="{c}"/><path d="M2 -98C6 -124 8 -150 6 -176C30 -152 28 -118 2 -98Z" fill="{c-}"/>
<path d="M-6 -58C-22 -50 -52 -54 -66 -78C-42 -92 -14 -84 -6 -58Z" fill="{c+}"/><path d="M6 -58C18 -84 48 -90 66 -72C52 -50 24 -48 6 -58Z" fill="{c}"/>
<path d="M-54 -132C-36 -122 -22 -110 -12 -96M4 -164C4 -144 4 -120 2 -102M54 -128C38 -118 24 -106 12 -94M-56 -76C-40 -76 -24 -70 -10 -60M56 -70C40 -70 24 -66 10 -60" stroke="{c++}" stroke-width="2" stroke-linecap="round" fill="none" opacity=".7"/>
<path d="M-32 -50H32L25 -6Q24 0 18 0H-18Q-24 0 -25 -6Z" fill="{c2}"/><path d="M14 -50H32L25 -6Q24 0 18 0H4Q12 -20 14 -50Z" fill="{c2-}"/><rect x="-37" y="-58" width="74" height="13" rx="5" fill="{c2}"/><path d="M14 -58H32Q37 -58 37 -52Q37 -45 32 -45H14Z" fill="{c2-}"/><path d="M-30 -54H4" stroke="{c2++}" stroke-width="3" stroke-linecap="round"/>
""", shadow=1, c="green", c2="coral", desc="tuvakdagi xona guli")

prop("wilted-plant", 132, 130, """
<path d="M-2 -54C-4 -96 -18 -118 -34 -112C-46 -106 -48 -92 -48 -82M0 -54C2 -104 10 -130 26 -124C40 -118 42 -100 42 -88M-2 -54C-10 -76 -20 -84 -28 -76M2 -54C6 -76 14 -84 20 -78" stroke="{c-}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-48 -88C-62 -76 -66 -56 -56 -36C-42 -46 -38 -70 -48 -88Z" fill="{c}"/><path d="M-48 -88C-54 -70 -58 -54 -56 -36C-42 -46 -38 -70 -48 -88Z" fill="{c-}"/>
<path d="M42 -94C30 -80 30 -58 42 -42C56 -54 56 -78 42 -94Z" fill="{c}"/><path d="M42 -94C44 -76 44 -58 42 -42C56 -54 56 -78 42 -94Z" fill="{c-}"/>
<path d="M-26 -80C-38 -76 -40 -62 -34 -52C-24 -56 -20 -70 -26 -80Z" fill="{c3}"/><path d="M19 -82C30 -80 34 -66 28 -56C18 -60 14 -72 19 -82Z" fill="{c3}"/>
<path d="M-32 -50H32L25 -6Q24 0 18 0H-18Q-24 0 -25 -6Z" fill="{c2}"/><path d="M14 -50H32L25 -6Q24 0 18 0H4Q12 -20 14 -50Z" fill="{c2-}"/><rect x="-37" y="-58" width="74" height="13" rx="5" fill="{c2}"/><path d="M14 -58H32Q37 -58 37 -52Q37 -45 32 -45H14Z" fill="{c2-}"/>
<path d="M36 -2C40 -14 54 -14 64 -4C56 2 44 2 36 -2Z" fill="{c3}"/><path d="M-64 -1C-60 -10 -48 -10 -40 -2C-46 1 -56 1 -64 -1Z" fill="{c-}"/>
""", shadow=1, c="#B3A052", c2="coral", c3="#C98A4B", desc="so'lib qolgan gul")

# --- texnika -----------------------------------------------------------------------------------------------------

prop("fan", 120, 166, """
<path d="M-6 -60H6L8 -10H-8Z" fill="{c2}"/><path d="M1 -60H6L8 -10H2Z" fill="{c2-}"/><path d="M-38 0C-38 -16 38 -16 38 0Z" fill="{c2}"/><path d="M8 -12C26 -11 38 -8 38 0H16Z" fill="{c2-}"/><circle cx="-14" cy="-5" r="3" fill="#E8596A"/>
<circle cx="0" cy="-106" r="56" fill="#FFFFFF" opacity=".55"/>
<path d="M0 -106C-26 -114 -28 -148 -6 -154C18 -156 18 -124 0 -106Z" fill="{c}"/><path d="M0 -106C-26 -114 -28 -148 -6 -154C18 -156 18 -124 0 -106Z" fill="{c}" transform="rotate(120 0 -106)"/><path d="M0 -106C-26 -114 -28 -148 -6 -154C18 -156 18 -124 0 -106Z" fill="{c+}" transform="rotate(240 0 -106)"/>
<path d="M0 -162V-50M-56 -106H56M-40 -146L40 -66M40 -146L-40 -66" stroke="{c2-}" stroke-width="2" opacity=".7"/><circle cx="0" cy="-106" r="36" fill="none" stroke="{c2-}" stroke-width="2" opacity=".7"/>
<circle cx="0" cy="-106" r="56" fill="none" stroke="{c2}" stroke-width="7"/><path d="M40 -146A56 56 0 0 1 -14 -52" fill="none" stroke="{c2-}" stroke-width="7"/><circle cx="0" cy="-106" r="12" fill="{c2}"/><circle cx="-3" cy="-109" r="4" fill="{c2++}"/>
""", c="sky", c2="periwinkle", desc="stol ventilyatori")

prop("heater", 168, 136, """
<path d="M-46 -104C-54 -112 -38 -122 -46 -132M0 -104C-8 -112 8 -122 0 -132M46 -104C38 -112 54 -122 46 -132" stroke="#FF8A3D" stroke-width="6" stroke-linecap="round" fill="none" opacity=".8"/>
<path d="M-70 -14H-46L-42 0H-76ZM70 -14H46L42 0H76Z" fill="{c--}"/>
<rect x="-82" y="-96" width="164" height="84" rx="12" fill="{c}"/><path d="M70 -96Q82 -96 82 -84V-24Q82 -12 70 -12H-70Q-78 -12 -81 -18H60Q70 -18 70 -28Z" fill="{c-}"/>
<rect x="-70" y="-86" width="112" height="62" rx="6" fill="#4A4763"/><path d="M-62 -74H34M-62 -55H34M-62 -36H34" stroke="#FF7A3D" stroke-width="9" stroke-linecap="round"/><path d="M-60 -75H32M-60 -56H32M-60 -37H32" stroke="#FFD98A" stroke-width="3" stroke-linecap="round"/>
<path d="M-46 -86V-24M-14 -86V-24M18 -86V-24" stroke="#CFD2E0" stroke-width="2"/>
<circle cx="57" cy="-70" r="8" fill="{c--}"/><path d="M57 -70V-77" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/><circle cx="57" cy="-44" r="5" fill="#E8596A"/><path d="M-70 -92H50" stroke="{c++}" stroke-width="3" stroke-linecap="round"/>
""", shadow=1, c="silver", desc="yoniq elektr isitgich")

prop("air-conditioner", 218, 118, """
<path d="M-62 -42C-54 -30 -78 -22 -70 -6M-22 -42C-14 -30 -34 -20 -26 -2M20 -42C28 -30 12 -20 20 -2M60 -42C70 -30 60 -22 70 -6" stroke="#7FC4F0" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-109 -106Q-109 -118 -97 -118H97Q109 -118 109 -106V-66Q109 -52 95 -52H-95Q-109 -52 -109 -66Z" fill="{c}"/><path d="M99 -118Q109 -117 109 -106V-66Q109 -52 95 -52H-95Q-106 -52 -108 -62H84Q98 -62 98 -76Z" fill="{c-}"/>
<path d="M-90 -72H82L74 -52H-82Z" fill="#4A4763"/><path d="M-86 -60H78L73 -48H-81Z" fill="{c}"/><path d="M-83 -52H75L73 -48H-81Z" fill="{c-}"/>
<path d="M-90 -106H40M-90 -98H40" stroke="{c-}" stroke-width="3" stroke-linecap="round"/><circle cx="86" cy="-92" r="4" fill="#46AB79"/><rect x="56" y="-96" width="20" height="8" rx="4" fill="#BFE4F8"/>
""", c="white", desc="devor konditsioneri, sovuq havo chiqyapti")

prop("tv", 244, 168, """
<path d="M-44 0L-30 -14H30L44 0Z" fill="{c-}"/><path d="M-10 -26H10V-12H-10Z" fill="{c--}"/>
<rect x="-122" y="-168" width="244" height="146" rx="9" fill="{c}"/><path d="M-118 -28H118Q116 -22 110 -22H-110Q-116 -22 -118 -28Z" fill="{c--}"/>
<rect x="-113" y="-159" width="226" height="126" rx="3" fill="{c2}"/><circle cx="62" cy="-124" r="17" fill="#FFE27A"/>
<path d="M-113 -64L-62 -118L-24 -76L8 -102L62 -40V-33H-113Z" fill="#8FA3FF"/><path d="M-62 -118L-44 -98L-54 -92L-64 -100L-78 -101Z" fill="#FFFFFF"/><path d="M-113 -56Q-60 -78 0 -58T113 -66V-36Q113 -33 110 -33H-110Q-113 -33 -113 -36Z" fill="#46AB79"/>
<path d="M-98 -84L-30 -159H4L-108 -42V-84Z" fill="#FFFFFF" opacity=".16"/><circle cx="104" cy="-27" r="2" fill="#E8596A"/>
""", shadow=0, c="black", c2="#A9DBF7", desc="yoniq televizor, tagligi bilan (tumba ustiga qo'ying)")

prop("tv-off", 244, 168, """
<path d="M-44 0L-30 -14H30L44 0Z" fill="{c-}"/><path d="M-10 -26H10V-12H-10Z" fill="{c--}"/>
<rect x="-122" y="-168" width="244" height="146" rx="9" fill="{c}"/><path d="M-118 -28H118Q116 -22 110 -22H-110Q-116 -22 -118 -28Z" fill="{c--}"/>
<rect x="-113" y="-159" width="226" height="126" rx="3" fill="{c+}"/>
<path d="M-113 -70L-34 -159H10L-102 -33H-113ZM30 -159H46L-66 -33H-82Z" fill="#FFFFFF" opacity=".12"/><circle cx="104" cy="-27" r="3" fill="#E8596A"/>
""", c="black", desc="o'chiq televizor")

prop("remote", 34, 96, """
<rect x="-17" y="-96" width="34" height="96" rx="11" fill="{c}"/><path d="M6 -96Q17 -96 17 -85V-11Q17 0 6 0H2Q11 -2 11 -12V-84Q11 -94 4 -96Z" fill="{c-}"/>
<circle cx="-3" cy="-83" r="5" fill="#E8596A"/><circle cx="-3" cy="-62" r="11" fill="{c+}"/><circle cx="-3" cy="-62" r="4" fill="{c}"/>
<g fill="#CFD2E0"><circle cx="-10" cy="-42" r="3"/><circle cx="-2" cy="-42" r="3"/><circle cx="6" cy="-42" r="3"/><circle cx="-10" cy="-32" r="3"/><circle cx="-2" cy="-32" r="3"/><circle cx="6" cy="-32" r="3"/></g><rect x="-12" y="-22" width="8" height="12" rx="3" fill="#FFB347"/><rect x="0" y="-22" width="8" height="12" rx="3" fill="#46AB79"/>
""", hold=(0, -30), c="charcoal", desc="televizor pulti")

prop("radio", 142, 122, """
<path d="M44 -84L66 -119" stroke="#A9A9BD" stroke-width="4" stroke-linecap="round"/><circle cx="66" cy="-118" r="4" fill="#7E7C98"/>
<path d="M-40 -84V-94Q-40 -102 -32 -102H18Q26 -102 26 -94V-84" stroke="{c--}" stroke-width="7" fill="none"/>
<path d="M-54 -6H-36V0H-54ZM36 -6H54V0H36Z" fill="{c--}"/><rect x="-70" y="-88" width="140" height="84" rx="14" fill="{c}"/><path d="M58 -88Q70 -86 70 -74V-18Q70 -4 56 -4H-56Q-66 -4 -69 -12H46Q58 -12 58 -24Z" fill="{c-}"/>
<circle cx="-34" cy="-44" r="28" fill="{c2}"/><circle cx="-34" cy="-44" r="21" fill="#4A4763"/><path d="M-48 -53H-20M-52 -44H-16M-48 -35H-20" stroke="#8C8AA6" stroke-width="3" stroke-linecap="round"/>
<rect x="4" y="-76" width="50" height="22" rx="5" fill="{c2}"/><path d="M12 -60V-66M20 -60V-70M28 -60V-66M36 -60V-70M44 -60V-66" stroke="{c--}" stroke-width="2"/><path d="M32 -73V-57" stroke="#E8596A" stroke-width="3"/>
<circle cx="16" cy="-33" r="10" fill="{c2}"/><path d="M16 -33L20 -40" stroke="{c--}" stroke-width="3" stroke-linecap="round"/><circle cx="42" cy="-33" r="10" fill="{c2}"/><path d="M42 -33L36 -38" stroke="{c--}" stroke-width="3" stroke-linecap="round"/>
<path d="M-54 -81H-8" stroke="{c++}" stroke-width="4" stroke-linecap="round"/>
""", hold=(-6, -100), c="coral", c2="cream", desc="antennali radio")

prop("lightbulb", 112, 118, """
<path d="M0 -116V-106M-38 -100L-31 -93M38 -100L31 -93M-54 -62H-44M54 -62H44M-40 -28L-33 -34M40 -28L33 -34" stroke="{c}" stroke-width="6" stroke-linecap="round"/>
<path d="M-14 -24C-14 -38 -32 -44 -32 -66C-32 -86 -18 -98 0 -98C18 -98 32 -86 32 -66C32 -44 14 -38 14 -24Z" fill="{c}"/><path d="M12 -96C24 -91 32 -81 32 -66C32 -44 14 -38 14 -24H2C4 -44 22 -58 12 -96Z" fill="{c-}" opacity=".55"/>
<path d="M-5 -24V-50L-12 -62M5 -24V-50L12 -62M-12 -62L-4 -56L0 -64L4 -56L12 -62" stroke="#E08A2E" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-16" cy="-76" rx="5" ry="10" fill="#FFFFFF" opacity=".8" transform="rotate(28 -16 -76)"/>
<rect x="-14" y="-26" width="28" height="8" rx="3" fill="#CFD2E0"/><rect x="-13" y="-18" width="26" height="7" rx="3" fill="#A9A9BD"/><path d="M-9 -11H9L5 0H-5Z" fill="#4A4763"/>
""", hold=(0, -14), c="yellow", desc="yoniq lampochka (g'oya)")

prop("lightbulb-off", 68, 100, """
<path d="M-14 -24C-14 -38 -32 -44 -32 -66C-32 -86 -18 -98 0 -98C18 -98 32 -86 32 -66C32 -44 14 -38 14 -24Z" fill="{c}"/><path d="M12 -96C24 -91 32 -81 32 -66C32 -44 14 -38 14 -24H2C4 -44 22 -58 12 -96Z" fill="{c-}"/>
<path d="M-5 -24V-50L-12 -62M5 -24V-50L12 -62M-12 -62L-4 -56L0 -64L4 -56L12 -62" stroke="#7E7C98" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-16" cy="-76" rx="5" ry="10" fill="#FFFFFF" opacity=".8" transform="rotate(28 -16 -76)"/>
<rect x="-14" y="-26" width="28" height="8" rx="3" fill="#A9A9BD"/><rect x="-13" y="-18" width="26" height="7" rx="3" fill="#8C8AA6"/><path d="M-9 -11H9L5 0H-5Z" fill="#4A4763"/>
""", hold=(0, -14), c="#C6CBDD", desc="o'chiq lampochka")

prop("plug", 118, 56, """
<path d="M-56 -4C-34 -2 -40 -30 -14 -30" stroke="{c--}" stroke-width="7" stroke-linecap="round" fill="none"/>
<path d="M36 -44H54Q57 -44 57 -41Q57 -38 54 -38H36ZM36 -20H54Q57 -20 57 -17Q57 -14 54 -14H36Z" fill="#CFD2E0"/><path d="M36 -40H57Q56 -38 54 -38H36ZM36 -16H57Q56 -14 54 -14H36Z" fill="#8C8AA6"/>
<path d="M-18 -38H-6V-20H-18Q-22 -20 -22 -24V-34Q-22 -38 -18 -38Z" fill="{c-}"/>
<path d="M-8 -36C2 -56 14 -56 30 -56Q38 -56 38 -48V-10Q38 -2 30 -2C14 -2 2 -2 -8 -22Z" fill="{c}"/><path d="M-8 -28H38V-10Q38 -2 30 -2C14 -2 2 -2 -8 -22Z" fill="{c-}"/><path d="M8 -46Q16 -50 28 -50" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", hold=(12, -28), c="charcoal", desc="vilka, tishlari o'ngda")

prop("socket", 78, 78, """
<rect x="-39" y="-78" width="78" height="78" rx="12" fill="{c-}"/><rect x="-39" y="-78" width="76" height="75" rx="12" fill="{c}"/>
<circle cx="0" cy="-40" r="28" fill="{c--}"/><circle cx="0" cy="-38" r="26" fill="{c-}"/>
<circle cx="-11" cy="-39" r="5" fill="#35314F"/><circle cx="11" cy="-39" r="5" fill="#35314F"/><path d="M-5 -66H5V-58H-5ZM-5 -20H5V-12H-5Z" fill="#A9A9BD"/><path d="M-30 -70H-14" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>
""", c="ivory", desc="devor rozetkasi")

# --- kalit, qulf, sovg'a, quti, soyabon --------------------------------------------------------------------------

prop("key", 100, 42, """
<path d="M-12 -26H48V-16H42V-4H34V-16H28V-7H20V-16H-12Z" fill="{c}"/><path d="M-12 -20H48V-16H42V-4H38V-16H28V-7H24V-16H-12Z" fill="{c-}"/>
<path d="M-28 -42A21 21 0 1 0 -28 0A21 21 0 1 0 -28 -42ZM-32 -30A9 9 0 1 1 -32 -12A9 9 0 1 1 -32 -30Z" fill="{c}" fill-rule="evenodd"/><path d="M-22 -41C-2 -36 -2 -6 -22 -1C-26 0 -34 0 -38 -3C-16 -4 -8 -24 -22 -41Z" fill="{c-}"/>
<path d="M-43 -28C-41 -34 -36 -37 -31 -37" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", hold=(-28, -21), c="gold", desc="kalit, tishlari o'ngda")

prop("keys", 92, 112, """
<circle cx="0" cy="-92" r="17" fill="none" stroke="#A9A9BD" stroke-width="5"/>
<g transform="rotate(28 0 -78)"><path d="M0 -78A14 14 0 1 0 0 -50A14 14 0 1 0 0 -78ZM0 -74A5 5 0 1 1 0 -64A5 5 0 1 1 0 -74Z" fill="{c}" fill-rule="evenodd"/><path d="M-4 -52H4V0H-4ZM4 -8H13V-1H4ZM4 -20H11V-13H4Z" fill="{c}"/><path d="M0 -52H4V0H0Z" fill="{c-}"/></g>
<g transform="rotate(-24 0 -78)"><path d="M-14 -72Q-14 -78 -8 -78H8Q14 -78 14 -72V-58Q14 -50 0 -50Q-14 -50 -14 -58ZM0 -74A5 5 0 1 1 0 -64A5 5 0 1 1 0 -74Z" fill="{c2}" fill-rule="evenodd"/><path d="M8 -78Q14 -78 14 -72V-58Q14 -50 0 -50Q10 -56 8 -78Z" fill="{c2-}"/><path d="M-4 -52H4V4H-4ZM-4 -6H-13V1H-4ZM-4 -18H-11V-11H-4Z" fill="{c2}"/><path d="M0 -52H4V4H0Z" fill="{c2-}"/></g>
""", hold=(0, -100), c="gold", c2="silver", desc="halqadagi kalitlar")

prop("lock", 68, 90, """
<path d="M-19 -50V-66C-19 -92 19 -92 19 -66V-50" stroke="#A9A9BD" stroke-width="10" fill="none"/><path d="M-20 -56V-66C-20 -78 -12 -86 -2 -87" stroke="#E4E6F0" stroke-width="3" stroke-linecap="round" fill="none"/><path d="M-26 -58H-12V-54H-26ZM12 -58H26V-54H12Z" fill="#7E7C98"/>
<rect x="-34" y="-54" width="68" height="54" rx="10" fill="{c}"/><path d="M22 -54H24Q34 -54 34 -44V-10Q34 0 24 0H-24Q-31 0 -33 -6H12Q22 -6 22 -16Z" fill="{c-}"/>
<circle cx="-2" cy="-32" r="7" fill="#4A4763"/><path d="M-5 -30H1L3 -13H-7Z" fill="#4A4763"/><path d="M-24 -47H-6" stroke="{c++}" stroke-width="4" stroke-linecap="round"/>
""", c="gold", desc="yopiq qulf")

prop("lock-open", 112, 104, """
<g transform="rotate(24 4 -54)"><path d="M4 -46V-78C4 -104 42 -104 42 -78V-66" stroke="#A9A9BD" stroke-width="10" fill="none"/><path d="M3 -56V-78C3 -90 11 -98 21 -99" stroke="#E4E6F0" stroke-width="3" stroke-linecap="round" fill="none"/></g>
<rect x="-46" y="-54" width="68" height="54" rx="10" fill="{c}"/><path d="M10 -54H12Q22 -54 22 -44V-10Q22 0 12 0H-36Q-43 0 -45 -6H0Q10 -6 10 -16Z" fill="{c-}"/>
<circle cx="-14" cy="-32" r="7" fill="#4A4763"/><path d="M-17 -30H-11L-9 -13H-19Z" fill="#4A4763"/><path d="M-36 -47H-18" stroke="{c++}" stroke-width="4" stroke-linecap="round"/>
""", c="green", desc="ochiq qulf")

prop("safe", 156, 156, """
<path d="M-66 -10H-42V0H-66ZM42 -10H66V0H42Z" fill="{c--}"/><rect x="-78" y="-156" width="156" height="148" rx="10" fill="{c}"/><path d="M66 -156H68Q78 -156 78 -146V-18Q78 -8 68 -8H-68Q-75 -8 -77 -14H56Q66 -14 66 -24Z" fill="{c-}"/>
<rect x="-62" y="-142" width="116" height="118" rx="6" fill="{c--}"/><rect x="-58" y="-138" width="108" height="110" rx="5" fill="{c+}"/>
<circle cx="-14" cy="-84" r="32" fill="{c-}"/><circle cx="-14" cy="-84" r="25" fill="#FFFFFF"/><path d="M-14 -106V-100M-14 -68V-62M-36 -84H-30M2 -84H8M-30 -100L-26 -96M2 -100L-2 -96M-30 -68L-26 -72M2 -68L-2 -72" stroke="#7E7C98" stroke-width="3" stroke-linecap="round"/><circle cx="-14" cy="-84" r="11" fill="{c2}"/><path d="M-14 -84L-8 -92" stroke="{c2--}" stroke-width="3" stroke-linecap="round"/>
<path d="M34 -104V-64" stroke="{c2}" stroke-width="8" stroke-linecap="round"/><path d="M24 -84H44" stroke="{c2-}" stroke-width="8" stroke-linecap="round"/><path d="M-74 -128H-60V-108H-74ZM-74 -60H-60V-40H-74Z" fill="{c--}"/><path d="M-64 -150H30" stroke="{c++}" stroke-width="4" stroke-linecap="round"/>
""", shadow=1, c="#7F8BB5", c2="gold", desc="seyf")

prop("umbrella", 212, 212, """
<path d="M0 -204V-22Q0 -5 16 -5Q30 -5 30 -20" stroke="{c2}" stroke-width="8" stroke-linecap="round" fill="none"/><path d="M0 -48V-22Q0 -5 16 -5Q30 -5 30 -20" stroke="{c2-}" stroke-width="11" stroke-linecap="round" fill="none"/>
<path d="M0 -212V-198" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>
<path d="M-106 -112C-104 -168 -56 -202 0 -202C56 -202 104 -168 106 -112Q86 -126 66 -112Q44 -126 22 -112Q0 -126 -22 -112Q-44 -126 -66 -112Q-86 -126 -106 -112Z" fill="{c}"/>
<path d="M0 -202C-18 -178 -24 -146 -22 -112Q0 -126 22 -112C24 -146 18 -178 0 -202Z" fill="{c+}"/><path d="M0 -202C-50 -190 -68 -150 -66 -112Q-86 -126 -106 -112C-104 -168 -56 -202 0 -202Z" fill="{c+}"/><path d="M0 -202C50 -190 68 -150 66 -112Q86 -126 106 -112C104 -168 56 -202 0 -202Z" fill="{c-}"/>
<path d="M-90 -140C-82 -160 -68 -174 -52 -182" stroke="{c++}" stroke-width="6" stroke-linecap="round" fill="none"/>
""", hold=(0, -56), c="red", c2="wood", desc="ochiq soyabon")

prop("umbrella-closed", 40, 152, """
<path d="M0 -104V-134Q0 -148 -9 -148Q-18 -148 -18 -136" stroke="{c2}" stroke-width="8" stroke-linecap="round" fill="none"/><path d="M0 -18V-3" stroke="#7E7C98" stroke-width="5" stroke-linecap="round"/>
<path d="M-15 -108L-8 -114L0 -108L8 -114L17 -106C15 -76 8 -40 3 -14H-3C-8 -40 -15 -76 -15 -108Z" fill="{c}"/><path d="M0 -108L8 -114L17 -106C15 -76 8 -40 3 -14H0Z" fill="{c-}"/><path d="M-8 -114L0 -108L0 -20C-4 -50 -8 -84 -8 -114Z" fill="{c+}"/>
<path d="M-12 -74Q2 -66 14 -76L13 -68Q2 -58 -11 -66Z" fill="{c--}"/><circle cx="4" cy="-67" r="3" fill="{c2}"/>
""", hold=(-6, -144), c="red", c2="wood", desc="yopiq soyabon, dastasi yuqorida")

prop("gift", 100, 108, """
<rect x="-42" y="-66" width="84" height="66" rx="4" fill="{c}"/><path d="M26 -66H42V-4Q42 0 38 0H26Z" fill="{c-}"/><path d="M-9 -66H9V0H-9Z" fill="{c2}"/><path d="M4 -66H9V0H4Z" fill="{c2-}"/>
<rect x="-50" y="-82" width="100" height="22" rx="5" fill="{c}"/><path d="M34 -82H45Q50 -82 50 -77V-65Q50 -60 45 -60H34Z" fill="{c-}"/><path d="M-46 -78H26" stroke="{c+}" stroke-width="4" stroke-linecap="round"/><path d="M-42 -60H42V-55H-42Z" fill="{c--}" opacity=".6"/><path d="M-11 -82H11V-60H-11Z" fill="{c2}"/>
<path d="M0 -82C-16 -112 -42 -112 -40 -94C-38 -84 -18 -80 0 -82ZM0 -82C16 -112 42 -112 40 -94C38 -84 18 -80 0 -82Z" fill="{c2}"/><path d="M-6 -86C-16 -100 -30 -102 -30 -94C-29 -88 -18 -85 -6 -86ZM6 -86C16 -100 30 -102 30 -94C29 -88 18 -85 6 -86Z" fill="{c2--}"/><rect x="-9" y="-91" width="18" height="13" rx="5" fill="{c2+}"/>
""", c="violet", c2="yellow", desc="lentali sovg'a qutisi")

prop("box", 120, 100, """
<path d="M-60 -82L-46 -100H46L60 -82Z" fill="{c+}"/><rect x="-60" y="-82" width="120" height="82" rx="3" fill="{c}"/><path d="M42 -82H60V-3Q60 0 57 0H42Z" fill="{c-}"/>
<path d="M-11 -100H11L14 -82V-58L9 -62L4 -58L-1 -62L-6 -58L-10 -62L-14 -58V-82Z" fill="{c2}"/><path d="M-60 -82H60V-79H-60Z" fill="{c-}" opacity=".6"/>
<path d="M-46 -16V-32M-51 -27L-46 -33L-41 -27M-32 -16V-32M-37 -27L-32 -33L-27 -27M-52 -11H-26" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="#D9A878", c2="cream", desc="yopiq karton quti")

prop("box-open", 172, 118, """
<path d="M-60 -84L-44 -102H44L60 -84Z" fill="{c--}"/><path d="M-44 -102L-34 -118H34L44 -102Z" fill="{c-}"/>
<path d="M-60 -84L-44 -102L-70 -114L-86 -96Z" fill="{c+}"/><path d="M60 -84L44 -102L70 -114L86 -96Z" fill="{c}"/>
<rect x="-60" y="-84" width="120" height="84" rx="3" fill="{c}"/><path d="M42 -84H60V-3Q60 0 57 0H42Z" fill="{c-}"/><path d="M-60 -84H60L66 -62H-66Z" fill="{c+}"/><path d="M-62 -62H62V-57H-60Z" fill="{c--}" opacity=".4"/>
<path d="M-46 -16V-32M-51 -27L-46 -33L-41 -27M-32 -16V-32M-37 -27L-32 -33L-27 -27M-52 -11H-26" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="#D9A878", desc="ochiq karton quti; ichidagi buyumni orqasiga qo'ying")

prop("box-stack", 214, 196, """
<rect x="-107" y="-92" width="112" height="92" rx="3" fill="{c}"/><path d="M-11 -92H5V0H-11Z" fill="{c-}"/><path d="M-107 -92H5V-86H-107Z" fill="{c+}"/><path d="M-62 -92H-40V-66L-46 -70L-51 -66L-56 -70L-62 -66Z" fill="{c2}"/><rect x="-96" y="-34" width="32" height="22" rx="2" fill="#FFFFFF"/><path d="M-91 -27H-71M-91 -20H-78" stroke="#A9A9BD" stroke-width="3" stroke-linecap="round"/>
<rect x="11" y="-78" width="96" height="78" rx="3" fill="{c+}"/><path d="M93 -78H107V0H93Z" fill="{c}"/><path d="M11 -78H107V-73H11Z" fill="{c++}"/><path d="M48 -78H68V-56L63 -60L58 -56L53 -60L48 -56Z" fill="{c2}"/><path d="M24 -14V-28M19 -24L24 -29L29 -24M38 -14V-28M33 -24L38 -29L43 -24" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
<g transform="rotate(-2 -36 -92)"><rect x="-84" y="-192" width="100" height="98" rx="3" fill="{c-}"/><path d="M-84 -192H2V-94H-84Z" fill="{c}"/><path d="M-84 -192H16V-187H-84Z" fill="{c+}"/><path d="M-44 -192H-24V-168L-29 -172L-34 -168L-39 -172L-44 -168Z" fill="{c2}"/><path d="M-70 -110V-124M-75 -120L-70 -125L-65 -120M-56 -110V-124M-61 -120L-56 -125L-51 -120" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/></g>
""", shadow=1, c="#D9A878", c2="cream", desc="ustma-ust uchta quti (ko'chish)")

# --- tozalash, kir yuvish ----------------------------------------------------------------------------------------

prop("broom", 74, 240, """
<rect x="-4" y="-240" width="8" height="184" rx="4" fill="{c2}"/><path d="M1 -240Q4 -240 4 -236V-56H1Z" fill="{c2-}"/><path d="M-3 -222H3" stroke="{c3}" stroke-width="5"/>
<path d="M-13 -62H13C18 -40 30 -20 36 -4Q26 2 18 -3Q10 3 2 -2Q-6 3 -14 -2Q-24 3 -36 -4C-30 -20 -18 -40 -13 -62Z" fill="{c}"/><path d="M4 -62H13C18 -40 30 -20 36 -4Q26 2 18 -3C16 -22 10 -42 4 -62Z" fill="{c-}"/>
<path d="M-10 -44C-14 -30 -20 -18 -24 -8M-3 -44C-4 -30 -7 -18 -8 -8M4 -44C6 -30 8 -18 9 -8" stroke="{c--}" stroke-width="2" stroke-linecap="round" fill="none"/>
<path d="M-12 -68Q-12 -74 -6 -74H6Q12 -74 12 -68L15 -54H-15Z" fill="{c3}"/><path d="M4 -74H6Q12 -74 12 -68L15 -54H6Z" fill="{c3-}"/>
""", hold=(0, -140), c="#EDBE5F", c2="#B57C52", c3="red", desc="supurgi")

prop("mop", 92, 240, """
<rect x="-4" y="-240" width="8" height="192" rx="4" fill="{c2}"/><path d="M1 -240Q4 -240 4 -236V-48H1Z" fill="{c2-}"/>
<path d="M-20 -46C-30 -30 -46 -18 -44 -4Q-38 2 -32 -4Q-28 3 -21 -3Q-15 3 -9 -3Q-3 3 3 -3Q9 3 15 -3Q21 3 27 -3Q34 3 44 -4C46 -18 30 -30 20 -46Z" fill="{c}"/><path d="M8 -46H20C30 -30 46 -18 44 -4Q34 3 27 -3Q24 -22 8 -46Z" fill="{c-}"/>
<path d="M-15 -42C-20 -28 -30 -18 -32 -6M-9 -42C-12 -28 -19 -16 -20 -5M-3 -42C-4 -28 -8 -16 -8 -5M3 -42C4 -28 4 -16 4 -5M9 -42C12 -28 16 -16 16 -5M15 -42C20 -28 28 -18 28 -6" stroke="{c-}" stroke-width="3" stroke-linecap="round" fill="none"/>
<rect x="-24" y="-56" width="48" height="14" rx="6" fill="{c3}"/><path d="M8 -56H18Q24 -56 24 -49Q24 -42 18 -42H8Z" fill="{c3-}"/><path d="M-8 -68H8V-54H-8Z" fill="{c3}"/>
""", hold=(0, -140), c="ivory", c2="blue", c3="teal", desc="pol artgich (shvabra)")

prop("vacuum", 232, 178, """
<path d="M-54 -58C-60 -130 0 -190 38 -162Q46 -156 50 -148" stroke="#7E7C98" stroke-width="11" stroke-linecap="round" fill="none"/><path d="M-54 -60C-58 -126 0 -184 36 -160" stroke="#A9A9BD" stroke-width="3" stroke-linecap="round" stroke-dasharray="3 6" fill="none"/>
<path d="M50 -146L90 -16" stroke="#CFD2E0" stroke-width="9" stroke-linecap="round"/><path d="M44 -158L58 -118" stroke="{c--}" stroke-width="13" stroke-linecap="round"/>
<path d="M72 -10Q74 -20 84 -20H100Q114 -18 116 -4V0H66V-4Z" fill="{c-}"/><path d="M66 -5H116V0H66Z" fill="#4A4763"/>
<path d="M-112 -26C-112 -58 -92 -74 -66 -74C-38 -74 -14 -62 -10 -26Q-10 -14 -20 -14H-102Q-112 -14 -112 -26Z" fill="{c}"/><path d="M-50 -72C-30 -68 -14 -54 -10 -26Q-10 -14 -20 -14H-46C-28 -26 -30 -56 -50 -72Z" fill="{c-}"/>
<path d="M-111 -34H-11L-10 -26H-112Z" fill="{c2}"/><path d="M-98 -48C-94 -60 -84 -66 -72 -67" stroke="{c++}" stroke-width="6" stroke-linecap="round" fill="none"/><rect x="-66" y="-80" width="24" height="9" rx="4" fill="{c--}"/>
<circle cx="-84" cy="-17" r="17" fill="#4A4763"/><circle cx="-84" cy="-17" r="8" fill="#CFD2E0"/><circle cx="-28" cy="-9" r="9" fill="#4A4763"/><circle cx="-28" cy="-9" r="4" fill="#CFD2E0"/>
""", hold=(48, -150), c="red", c2="cream", desc="changyutgich, dastagi (48,-150)")

prop("iron", 128, 90, """
<path d="M46 -52C62 -56 50 -80 62 -88" stroke="#4A4763" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-62 -10C-50 -40 -24 -52 -4 -54H40Q50 -54 52 -44L58 -10Z" fill="{c}"/><path d="M-62 -10C-60 -15 -57 -20 -54 -24H55L58 -10Z" fill="{c-}"/>
<path d="M-22 -50C-20 -78 -8 -86 8 -86H34Q52 -86 50 -66L48 -50H34L36 -64Q37 -72 30 -72H10C0 -72 -6 -66 -8 -52Z" fill="{c2}"/><path d="M50 -66L48 -50H34L36 -64Q37 -72 30 -72H8Q28 -80 50 -66Z" fill="{c2-}"/>
<path d="M-64 -10H60V-4Q60 0 56 0H-60Q-66 -2 -64 -10Z" fill="#CFD2E0"/><path d="M-65 -5H60V-4Q60 0 56 0H-60Q-64 -1 -65 -5Z" fill="#A9A9BD"/>
<circle cx="14" cy="-36" r="9" fill="#FFFFFF"/><path d="M14 -36L18 -42" stroke="#E8596A" stroke-width="3" stroke-linecap="round"/><path d="M-42 -30C-36 -37 -28 -41 -20 -44" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", hold=(18, -79), c="teal", c2="charcoal", desc="dazmol, uchi chapda")

prop("washing-machine", 156, 172, """
<path d="M-64 -8H-48V0H-64ZM48 -8H64V0H48Z" fill="#4A4763"/><rect x="-78" y="-172" width="156" height="166" rx="8" fill="{c}"/><path d="M66 -172H70Q78 -172 78 -164V-14Q78 -6 70 -6H66Z" fill="{c-}"/><path d="M-78 -136H78V-132H-78Z" fill="{c-}"/>
<rect x="-68" y="-162" width="40" height="18" rx="4" fill="{c-}"/><circle cx="-4" cy="-153" r="10" fill="{c2}"/><path d="M-4 -153L1 -159" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/><rect x="18" y="-160" width="28" height="14" rx="3" fill="#33417E"/><circle cx="57" cy="-153" r="4" fill="#46AB79"/>
<circle cx="-4" cy="-70" r="53" fill="{c-}"/><circle cx="-4" cy="-70" r="46" fill="{c2}"/><circle cx="-4" cy="-70" r="37" fill="#33417E"/>
<path d="M-40 -61Q-26 -74 -10 -64Q12 -52 32 -61A37 37 0 0 1 -40 -61Z" fill="#9FD3F5"/><path d="M-26 -52C-18 -64 -2 -58 2 -48C6 -40 -10 -36 -18 -40C-26 -42 -30 -46 -26 -52Z" fill="#E8596A"/><path d="M4 -54C10 -64 24 -60 24 -52C22 -42 10 -40 6 -44Z" fill="#FFD25E"/><circle cx="-18" cy="-78" r="4" fill="#FFFFFF"/><circle cx="14" cy="-76" r="5" fill="#FFFFFF"/><circle cx="0" cy="-84" r="3" fill="#FFFFFF"/>
<path d="M-32 -84C-28 -94 -18 -101 -8 -102" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" fill="none" opacity=".7"/><rect x="38" y="-78" width="10" height="20" rx="4" fill="{c--}"/>
""", shadow=1, c="white", c2="periwinkle", desc="kir yuvish mashinasi ishlayapti")

prop("clothesline", 330, 214, """
<path d="M-156 0V-206H-146V0ZM146 0V-206H156V0Z" fill="{c}"/><path d="M-150 0V-206H-146V0ZM152 0V-206H156V0Z" fill="{c-}"/><path d="M-165 -204H-137V-194H-165ZM137 -204H165V-194H137Z" fill="{c-}"/><circle cx="-151" cy="-208" r="6" fill="{c}"/><circle cx="151" cy="-208" r="6" fill="{c}"/>
<path d="M-148 -196Q0 -170 148 -196" stroke="#7E7C98" stroke-width="3" fill="none"/>
<path d="M-118 -190L-104 -188Q-96 -178 -88 -186L-74 -184L-56 -158L-70 -148L-76 -156V-104H-116V-158L-124 -152L-136 -164Z" fill="#5B8DEF"/><path d="M-88 -186L-74 -184L-56 -158L-70 -148L-76 -156V-104H-88Z" fill="#477DD6"/>
<path d="M-42 -182L10 -181L14 -84H-8L-15 -148L-24 -84H-46Z" fill="{c2}"/><path d="M-4 -181H10L14 -84H-8L-15 -148Z" fill="{c2-}"/><path d="M-42 -182L10 -181V-173L-42 -174Z" fill="{c2--}" opacity=".6"/>
<path d="M30 -182L84 -186L88 -118Q60 -110 32 -116Z" fill="#FFD25E"/><path d="M30 -140Q58 -136 86 -142V-134Q58 -128 31 -132ZM30 -126Q58 -122 87 -128V-124Q58 -118 31 -122Z" fill="#FFFFFF"/>
<path d="M106 -189L122 -191L124 -160Q126 -154 134 -150Q138 -140 126 -140Q108 -142 108 -156Z" fill="#46AB79"/><path d="M106 -183L122 -185V-178L107 -176Z" fill="#FFFFFF"/>
<path d="M-112 -196V-182M-80 -192V-178M-36 -188V-175M4 -187V-174M36 -188V-175M78 -192V-179M114 -197V-184" stroke="#D9AE82" stroke-width="6" stroke-linecap="round"/>
""", shadow=1, c="#A9A9BD", c2="coral", desc="dorga osilgan kirlar")

prop("laundry-basket", 136, 118, """
<path d="M-8 -74C-6 -100 8 -118 24 -110C32 -106 35 -101 35 -96C48 -100 60 -88 54 -74Z" fill="#FFF1D6"/><path d="M50 -92C57 -87 57 -79 54 -74H40Q50 -80 50 -92Z" fill="#E4D3C4"/>
<path d="M-56 -74C-62 -88 -52 -100 -38 -95C-36 -110 -16 -116 -6 -104C4 -108 16 -100 14 -88L18 -74Z" fill="#5B8DEF"/><path d="M-38 -95Q-32 -90 -32 -80M-6 -104Q-14 -96 -12 -82" stroke="#477DD6" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-62 -72H62L50 -6Q49 0 42 0H-42Q-49 0 -50 -6Z" fill="{c}"/><path d="M40 -72H62L50 -6Q49 0 42 0H24Q38 -30 40 -72Z" fill="{c-}"/>
<path d="M-44 -54H-34L-31 -38H-41ZM-24 -54H-14L-13 -38H-22ZM-5 -54H5V-38H-5ZM14 -54H24L22 -38H13ZM34 -54H44L41 -38H31ZM-40 -30H-30L-27 -14H-37ZM-21 -30H-12L-11 -14H-19ZM-4 -30H4V-14H-4ZM12 -30H21L19 -14H11ZM30 -30H40L37 -14H27Z" fill="{c--}"/>
<rect x="-68" y="-78" width="136" height="14" rx="7" fill="{c+}"/><path d="M40 -78H61Q68 -78 68 -71Q68 -64 61 -64H40Z" fill="{c}"/>
<path d="M-48 -78Q-47 -86 -40 -86H-20Q-13 -86 -13 -78L-11 -32H-46Z" fill="#FF8A73"/><path d="M-22 -86H-20Q-13 -86 -13 -78L-11 -32H-20Z" fill="#E07A70"/><path d="M-47 -48H-12V-42H-47ZM-46 -39H-11V-36H-46Z" fill="#FFFFFF"/>
<path d="M20 -84H36L37 -52Q40 -46 48 -44Q54 -34 42 -32Q24 -32 22 -48Z" fill="#FFD25E"/><path d="M20 -78H36V-72H20Z" fill="#FFFFFF"/>
""", hold=(0, -70), c="mint", desc="kir solingan savat")

prop("hanger", 112, 68, """
<path d="M0 -36V-44C0 -50 10 -50 10 -58C10 -68 -8 -68 -8 -58" stroke="#A9A9BD" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-50 -10L-4 -36Q0 -39 4 -36L50 -10" stroke="{c}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M2 -37L50 -9" stroke="{c-}" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M-46 -6H46" stroke="{c-}" stroke-width="6" stroke-linecap="round"/>
<path d="M-42 -17L-10 -35" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
""", hold=(0, -46), c="#C98F62", desc="kiyim ilgich")

prop("doormat", 164, 40, """
<path d="M-60 -40H60Q64 -40 66 -37L81 -7Q83 0 76 0H-76Q-83 0 -81 -7L-66 -37Q-64 -40 -60 -40Z" fill="{c-}"/><path d="M-60 -40H60Q64 -40 66 -37L80 -9Q81 -5 76 -5H-76Q-81 -5 -80 -9L-66 -37Q-64 -40 -60 -40Z" fill="{c}"/>
<path d="M-56 -35H56L70 -10H-70Z" fill="none" stroke="{c2}" stroke-width="3" stroke-linejoin="round"/>
<path d="M0 -14C-16 -20 -14 -30 -5 -30Q-1 -30 0 -27Q1 -30 5 -30C14 -30 16 -20 0 -14Z" fill="{c2}"/><path d="M-50 -22H-26M26 -22H50" stroke="{c2}" stroke-width="4" stroke-linecap="round"/>
<path d="M-56 -30H-48M-40 -30H-32M32 -30H40M48 -30H56M-60 -14H-52M-38 -14H-30M30 -14H38M52 -14H60" stroke="{c--}" stroke-width="2" stroke-linecap="round"/>
""", c="#C08A5E", c2="cream", desc="eshik oldidagi gilamcha")

prop("doorbell", 112, 92, """
<path d="M-38 -62C-46 -52 -46 -40 -38 -30M38 -62C46 -52 46 -40 38 -30" stroke="{c3}" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M-48 -72C-56 -56 -56 -36 -48 -20M48 -72C56 -56 56 -36 48 -20" stroke="{c3}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".6"/>
<rect x="-26" y="-92" width="52" height="92" rx="14" fill="{c}"/><path d="M12 -92Q26 -92 26 -78V-14Q26 0 12 0H4Q18 -2 18 -16V-78Q18 -90 6 -92Z" fill="{c-}"/>
<circle cx="-2" cy="-40" r="18" fill="{c-}"/><circle cx="-2" cy="-41" r="14" fill="{c2}"/><circle cx="-6" cy="-45" r="4" fill="{c2++}"/>
<path d="M-12 -76H8M-8 -69H4" stroke="{c--}" stroke-width="3" stroke-linecap="round"/><circle cx="-2" cy="-10" r="2" fill="{c--}"/>
""", hold=(-2, -41), c="silver", c2="red", c3="amber", desc="eshik qo'ng'irog'i, hold — tugmasi")
