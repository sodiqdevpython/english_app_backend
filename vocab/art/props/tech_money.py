"""Texnika va pul buyumlari: kompyuter, telefon, aloqa, fan, tarozi, pul, bank."""
from ..core import prop

# --- kompyuter va telefonlar ---------------------------------------------------------------------------------

prop("laptop", 132, 90, """
<rect x="-50" y="-90" width="100" height="72" rx="7" fill="{c-}"/>
<rect x="-45" y="-85" width="90" height="60" rx="3" fill="{c2}"/>
<path d="M-45 -82C-45 -84 -44 -85 -42 -85H6L-32 -25H-45Z" fill="{c2+}" opacity=".55"/>
<path d="M-32 -71H8M-32 -59H26M-32 -47H16" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" fill="none"/>
<circle cx="29" cy="-71" r="7" fill="#FFD25E"/>
<path d="M-50 -22H50L66 -6H-66Z" fill="{c}"/>
<path d="M-44 -19H44L51 -11H-51Z" fill="{c--}"/>
<path d="M-43 -15H45" stroke="{c+}" stroke-width="4" stroke-dasharray="6 2" fill="none"/>
<path d="M-66 -6H66C66 -2 63 0 58 0H-58C-63 0 -66 -2 -66 -6Z" fill="{c-}"/>
<path d="M-14 -6H14C13 -3 11 -3 9 -3H-9C-11 -3 -13 -3 -14 -6Z" fill="{c--}"/>
""", c="silver", c2="blue", desc="ochiq noutbuk; c2 — ekran rangi")

prop("computer", 200, 144, """
<rect x="52" y="-132" width="46" height="130" rx="6" fill="{c}"/>
<path d="M84 -132H92C95 -132 98 -129 98 -126V-8C98 -4 95 -2 92 -2H84Z" fill="{c-}"/>
<path d="M60 -120H80M60 -110H80" stroke="{c--}" stroke-width="5" stroke-linecap="round"/>
<circle cx="70" cy="-90" r="6" fill="{c--}"/><circle cx="70" cy="-90" r="3" fill="#7FE0A8"/>
<path d="M62 -40H78M62 -30H78M62 -20H78" stroke="{c--}" stroke-width="3" stroke-linecap="round"/>
<path d="M-38 -52H-20L-14 -20H-44Z" fill="{c--}"/>
<rect x="-58" y="-26" width="58" height="8" rx="4" fill="{c-}"/>
<rect x="-98" y="-144" width="140" height="98" rx="8" fill="#4A4763"/>
<rect x="-91" y="-137" width="126" height="78" rx="3" fill="{c2}"/>
<path d="M-91 -137H-20L-66 -59H-91Z" fill="{c2+}" opacity=".5"/>
<rect x="-76" y="-122" width="58" height="42" rx="4" fill="#FFFFFF"/>
<path d="M-68 -88L-54 -104L-44 -94L-34 -108L-26 -88Z" fill="#46AB79"/>
<path d="M-4 -116H22M-4 -103H16M-4 -90H22" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>
<circle cx="-28" cy="-52" r="2" fill="#7FE0A8"/>
<path d="M-90 -14H26L34 -2C34 -1 33 0 32 0H-96C-97 0 -98 -1 -98 -2Z" fill="{c}"/>
<path d="M-85 -10H22M-89 -5H26" stroke="{c--}" stroke-width="3" stroke-dasharray="7 2"/>
""", c="silver", c2="blue", desc="monitor, tizim bloki va klaviatura (stol ustiga)")

prop("keyboard", 150, 54, """
<path d="M-66 -54H66C70 -54 72 -52 73 -48L75 -8C75 -3 72 0 67 0H-67C-72 0 -75 -3 -75 -8L-73 -48C-72 -52 -70 -54 -66 -54Z" fill="{c-}"/>
<path d="M-66 -54H66C70 -54 72 -52 73 -48L74 -11C74 -7 71 -5 67 -5H-67C-71 -5 -74 -7 -74 -11L-73 -48C-72 -52 -70 -54 -66 -54Z" fill="{c}"/>
<path d="M-65 -44H67M-59 -32H67M-66 -20H-32M36 -20H67" stroke="{c2}" stroke-width="9" stroke-dasharray="9 3" fill="none"/>
<rect x="-29" y="-25" width="60" height="9" rx="2" fill="{c2}"/>
<rect x="-65" y="-37" width="9" height="9" rx="2" fill="#FF8A73"/>
<rect x="49" y="-36" width="18" height="9" rx="2" fill="#5B8DEF"/>
""", c="silver", c2="white")

prop("computer-mouse", 48, 88, """
<path d="M0 -64C0 -76 10 -74 8 -88" stroke="#4A4763" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M0 -68C18 -68 24 -54 24 -34C24 -12 16 0 0 0C-16 0 -24 -12 -24 -34C-24 -54 -18 -68 0 -68Z" fill="{c}"/>
<path d="M4 -68C19 -66 24 -53 24 -34C24 -12 16 0 0 0C16 -10 18 -50 4 -68Z" fill="{c-}"/>
<path d="M-24 -40C-10 -36 10 -36 24 -40M0 -68V-37" stroke="{c--}" stroke-width="2" fill="none"/>
<rect x="-4" y="-60" width="8" height="16" rx="4" fill="#4A4763"/>
<ellipse cx="-14" cy="-24" rx="4" ry="10" fill="{c++}" opacity=".8" transform="rotate(-8 -14 -24)"/>
""", c="silver", desc="tepadan ko'rinish")

prop("phone", 48, 92, """
<rect x="-24" y="-92" width="48" height="92" rx="10" fill="{c-}"/>
<rect x="-24" y="-92" width="45" height="92" rx="10" fill="{c}"/>
<rect x="-20" y="-87" width="38" height="82" rx="6" fill="{c2}"/>
<path d="M-20 -81C-20 -85 -18 -87 -14 -87H8L-20 -34Z" fill="{c2+}" opacity=".6"/>
<rect x="-8" y="-84" width="14" height="4" rx="2" fill="{c}"/>
<rect x="-14" y="-72" width="26" height="14" rx="4" fill="#FFFFFF" opacity=".9"/>
<rect x="-14" y="-50" width="11" height="11" rx="3" fill="#FFD25E"/><rect x="1" y="-50" width="11" height="11" rx="3" fill="#FF8A73"/>
<rect x="-14" y="-35" width="11" height="11" rx="3" fill="#7FD6A2"/><rect x="1" y="-35" width="11" height="11" rx="3" fill="#FFFFFF"/>
<rect x="-7" y="-11" width="12" height="3" rx="1" fill="#FFFFFF"/>
""", hold=(0, -26), c="black", c2="periwinkle", desc="smartfon; c2 — ekran rangi")

prop("phone-ringing", 118, 100, """
<path d="M-35 -78C-44 -66 -46 -50 -40 -34M-46 -86C-58 -68 -58 -44 -50 -26M37 -66C44 -52 44 -36 37 -22M48 -74C58 -56 58 -34 48 -14" stroke="{c3}" stroke-width="6" stroke-linecap="round" fill="none"/>
<g transform="rotate(-10 0 -48)">
<rect x="-24" y="-94" width="48" height="92" rx="10" fill="{c}"/>
<rect x="-20" y="-89" width="40" height="82" rx="6" fill="{c2}"/>
<circle cx="0" cy="-66" r="13" fill="#FFFFFF"/>
<circle cx="0" cy="-70" r="5" fill="{c2-}"/><path d="M-9 -58C-8 -64 8 -64 9 -58C5 -52 -5 -52 -9 -58Z" fill="{c2-}"/>
<path d="M-9 -45H9" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
<circle cx="-10" cy="-23" r="8" fill="#E8596A"/><circle cx="10" cy="-23" r="8" fill="#46AB79"/>
</g>
""", hold=(4, -20), c="black", c2="periwinkle", c3="orange", desc="qo'ng'iroq bo'layotgan telefon")

prop("old-phone", 112, 88, """
<path d="M-26 -58H26C36 -38 48 -26 52 -8C53 -3 50 0 45 0H-45C-50 0 -53 -3 -52 -8C-48 -26 -36 -38 -26 -58Z" fill="{c}"/>
<path d="M14 -58H26C36 -38 48 -26 52 -8C53 -3 50 0 45 0H24C34 -20 26 -42 14 -58Z" fill="{c-}"/>
<path d="M-22 -68V-54M22 -68V-54" stroke="{c--}" stroke-width="10" stroke-linecap="round"/>
<path d="M-56 -60C-58 -80 -32 -88 0 -88C32 -88 58 -80 56 -60C56 -56 53 -53 49 -53H34C30 -53 28 -56 28 -60C28 -68 14 -70 0 -70C-14 -70 -28 -68 -28 -60C-28 -56 -30 -53 -34 -53H-49C-53 -53 -56 -56 -56 -60Z" fill="{c-}"/>
<path d="M-56 -62C-57 -80 -32 -88 0 -88C32 -88 57 -80 56 -62C46 -76 24 -78 0 -78C-24 -78 -46 -76 -56 -62Z" fill="{c}"/>
<circle cx="0" cy="-28" r="22" fill="{c--}"/><circle cx="0" cy="-29" r="20" fill="{c2}"/>
<circle cx="0" cy="-29" r="14" fill="none" stroke="{c--}" stroke-width="6" stroke-linecap="round" stroke-dasharray="0.1 9.7"/>
<circle cx="0" cy="-29" r="7" fill="{c+}"/>
""", c="red", c2="cream", desc="diskli eski telefon")

prop("tablet", 90, 116, """
<rect x="-45" y="-116" width="90" height="116" rx="10" fill="{c-}"/>
<rect x="-45" y="-116" width="87" height="116" rx="10" fill="{c}"/>
<rect x="-38" y="-108" width="74" height="96" rx="4" fill="{c2}"/>
<circle cx="18" cy="-88" r="9" fill="#FFD25E"/>
<path d="M-38 -46L-16 -76L4 -50L14 -62L36 -40V-32H-38Z" fill="#46AB79"/>
<path d="M-38 -36H36V-16C36 -14 34 -12 32 -12H-34C-36 -12 -38 -14 -38 -16Z" fill="#FFFFFF"/>
<path d="M-30 -27H22M-30 -19H8" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>
<path d="M-38 -108H0L-38 -52Z" fill="#FFFFFF" opacity=".25"/>
<circle cx="-1" cy="-6" r="3" fill="{c+}"/>
""", c="black", c2="sky", desc="planshet; c2 — ekran foni")

prop("camera", 92, 70, """
<path d="M-24 -54L-16 -67C-15 -69 -13 -70 -11 -70H11C13 -70 15 -69 16 -67L24 -54Z" fill="{c-}"/>
<rect x="-38" y="-62" width="18" height="9" rx="3" fill="{c2}"/>
<rect x="-46" y="-56" width="92" height="56" rx="10" fill="{c}"/>
<path d="M30 -56H36C42 -56 46 -52 46 -46V-10C46 -4 42 0 36 0H30Z" fill="{c-}"/>
<rect x="-46" y="-40" width="92" height="26" fill="{c--}"/>
<circle cx="0" cy="-28" r="25" fill="#CFD2E0"/><circle cx="0" cy="-28" r="20" fill="#35314F"/>
<circle cx="0" cy="-28" r="13" fill="#5B8DEF"/><path d="M-11 -34A13 13 0 0 1 4 -40C0 -34 -4 -30 -11 -34Z" fill="#CFE4FF"/>
<circle cx="5" cy="-23" r="3" fill="#CFE4FF" opacity=".8"/>
<rect x="28" y="-51" width="13" height="8" rx="2" fill="#FFF1D6"/>
<path d="M-7 -63H7" stroke="{c+}" stroke-width="5" stroke-linecap="round"/>
""", hold=(-38, -28), c="#6B6890", c2="coral", desc="fotoapparat")

prop("video-camera", 130, 86, """
<path d="M-36 -50V-62C-36 -66 -34 -68 -30 -68H14C18 -68 20 -66 20 -62V-50" stroke="{c--}" stroke-width="8" fill="none"/>
<rect x="4" y="-86" width="46" height="12" rx="6" fill="#6B6890"/><path d="M14 -76V-68M30 -76L22 -64" stroke="{c--}" stroke-width="5"/>
<rect x="-65" y="-46" width="22" height="16" rx="5" fill="{c--}"/>
<rect x="-50" y="-54" width="84" height="54" rx="9" fill="{c}"/>
<path d="M-50 -16H34V-9C34 -4 30 0 25 0H-41C-46 0 -50 -4 -50 -9Z" fill="{c-}"/>
<rect x="34" y="-46" width="14" height="36" fill="{c--}"/>
<path d="M48 -46L60 -54V-2L48 -10Z" fill="{c-}"/><rect x="59" y="-56" width="6" height="56" rx="3" fill="{c--}"/>
<rect x="-38" y="-46" width="40" height="26" rx="4" fill="#35314F"/><rect x="-35" y="-43" width="34" height="20" rx="2" fill="{c2}"/>
<path d="M-35 -43H-12L-28 -23H-35Z" fill="#FFFFFF" opacity=".3"/>
<circle cx="19" cy="-40" r="6" fill="#E8596A"/><circle cx="17" cy="-42" r="2" fill="#FFFFFF" opacity=".7"/>
<path d="M12 -26H26M-38 -8H-10" stroke="{c+}" stroke-width="4" stroke-linecap="round"/>
""", hold=(-8, -68), c="charcoal", c2="sky", desc="videokamera, o'ngga qaragan; tutqichi tepada")

prop("movie-camera", 170, 236, """
<path d="M-12 -112L-58 -4M12 -112L58 -4M0 -112V-8" stroke="#623C27" stroke-width="9" stroke-linecap="round"/>
<path d="M-26 -80H26" stroke="#7A4D33" stroke-width="5"/>
<rect x="-20" y="-124" width="40" height="16" rx="5" fill="{c--}"/>
<circle cx="-34" cy="-200" r="34" fill="{c-}"/><circle cx="-34" cy="-200" r="25" fill="none" stroke="{c+}" stroke-width="10" stroke-dasharray="15 11.2"/><circle cx="-34" cy="-200" r="6" fill="{c+}"/>
<circle cx="32" cy="-204" r="30" fill="{c-}"/><circle cx="32" cy="-204" r="21" fill="none" stroke="{c+}" stroke-width="10" stroke-dasharray="12 10"/><circle cx="32" cy="-204" r="6" fill="{c+}"/>
<rect x="-60" y="-178" width="106" height="58" rx="8" fill="{c}"/><path d="M-60 -136H46V-128C46 -123 43 -120 38 -120H-52C-57 -120 -60 -123 -60 -128Z" fill="{c-}"/>
<rect x="46" y="-164" width="14" height="30" fill="{c--}"/><path d="M60 -164L82 -176V-122L60 -134Z" fill="{c-}"/><rect x="80" y="-178" width="5" height="58" rx="2" fill="{c--}"/>
<rect x="-78" y="-168" width="20" height="14" rx="4" fill="{c--}"/>
<circle cx="-36" cy="-152" r="8" fill="{c2}"/><path d="M-16 -160H28M-16 -148H16" stroke="{c+}" stroke-width="5" stroke-linecap="round"/>
""", shadow=1, c="charcoal", c2="red", desc="shtativdagi kino kamera, o'ngga qaragan")

prop("headphones", 92, 92, """
<path d="M-34 -36V-46C-34 -98 34 -98 34 -46V-36" stroke="{c-}" stroke-width="10" fill="none"/>
<path d="M-34 -36V-46C-34 -98 34 -98 34 -46" stroke="{c}" stroke-width="6" fill="none" transform="translate(-1 -1)"/>
<path d="M-20 -80C-8 -87 8 -87 20 -80" stroke="{c2}" stroke-width="7" stroke-linecap="round" fill="none"/>
<rect x="-30" y="-42" width="12" height="40" rx="6" fill="{c2}"/><rect x="18" y="-42" width="12" height="40" rx="6" fill="{c2}"/>
<rect x="-46" y="-46" width="21" height="46" rx="10" fill="{c}"/><rect x="25" y="-46" width="21" height="46" rx="10" fill="{c-}"/>
<rect x="-41" y="-38" width="5" height="22" rx="2" fill="{c+}"/><rect x="38" y="-38" width="4" height="30" rx="2" fill="{c--}"/>
""", hold=(0, -80), c="violet", c2="black")

prop("earphones", 70, 92, """
<path d="M-24 -66C-24 -40 0 -44 0 -26V-8M24 -66C24 -40 0 -44 0 -26" stroke="{c--}" stroke-width="4" fill="none"/>
<path d="M0 -26V-12C0 2 20 2 20 -12" stroke="{c--}" stroke-width="4" fill="none"/>
<rect x="-5" y="-34" width="10" height="14" rx="4" fill="{c--}"/>
<rect x="15" y="-26" width="10" height="17" rx="3" fill="{c--}"/><rect x="18" y="-36" width="4" height="11" rx="2" fill="#F2B632"/>
<rect x="-28" y="-78" width="9" height="24" rx="4" fill="{c-}"/><rect x="19" y="-78" width="9" height="24" rx="4" fill="{c-}"/>
<circle cx="-22" cy="-80" r="12" fill="{c}"/><circle cx="22" cy="-80" r="12" fill="{c}"/>
<ellipse cx="-14" cy="-80" rx="5" ry="8" fill="{c--}"/><ellipse cx="14" cy="-80" rx="5" ry="8" fill="{c--}"/>
<circle cx="-27" cy="-85" r="3" fill="{c++}"/><circle cx="26" cy="-85" r="3" fill="{c++}"/>
""", hold=(0, -28), c="white", desc="simli quloqchin")

prop("microphone", 38, 96, """
<path d="M-13 -62H13L8 -4C8 -1 6 0 4 0H-4C-6 0 -8 -1 -8 -4Z" fill="{c}"/>
<path d="M4 -62H13L8 -4C8 -1 6 0 4 0H1C4 -20 5 -40 4 -62Z" fill="{c-}"/>
<circle cx="0" cy="-77" r="19" fill="#CFD2E0"/>
<path d="M6 -95C15 -92 19 -85 19 -77C19 -67 11 -58 0 -58C12 -66 14 -82 6 -95Z" fill="#A9A9BD"/>
<path d="M-17 -84H17M-19 -76H19M-16 -68H16M-8 -94V-60M0 -96V-58M8 -94V-60" stroke="#8B8AA6" stroke-width="1.500" fill="none"/>
<rect x="-16" y="-65" width="32" height="7" rx="3" fill="{c2}"/>
<rect x="-3" y="-48" width="6" height="12" rx="3" fill="{c++}"/>
<ellipse cx="-9" cy="-86" rx="4" ry="6" fill="#FFFFFF" opacity=".8" transform="rotate(30 -9 -86)"/>
""", hold=(0, -28), c="black", c2="gold")

prop("mic-stand", 96, 252, """
<ellipse cx="8" cy="-6" rx="38" ry="6" fill="{c--}"/><path d="M-28 -9C-20 -18 36 -18 44 -9C44 -4 -28 -4 -28 -9Z" fill="{c}"/>
<rect x="4" y="-206" width="8" height="196" rx="3" fill="{c-}"/><rect x="4" y="-206" width="3" height="196" rx="1" fill="{c+}"/>
<rect x="1" y="-126" width="14" height="16" rx="4" fill="{c--}"/><rect x="14" y="-122" width="9" height="8" rx="3" fill="{c--}"/>
<circle cx="8" cy="-208" r="8" fill="{c--}"/>
<g transform="rotate(-58 8 -210)">
<path d="M0 -240H16L13 -186C13 -183 11 -182 8 -182C5 -182 3 -183 3 -186Z" fill="{c}"/>
<circle cx="8" cy="-251" r="14" fill="#CFD2E0"/><path d="M-5 -255H21M-5 -247H21M4 -264V-238M12 -264V-238" stroke="#8B8AA6" stroke-width="1.500"/>
<rect x="-4" y="-242" width="24" height="6" rx="3" fill="{c2}"/>
</g>
""", hold=(8, -150), shadow=1, c="charcoal", c2="gold", desc="tik turgan mikrofon, chapga (so'zlovchiga) qaragan")

prop("loudspeaker", 108, 184, """
<rect x="-46" y="-8" width="16" height="8" rx="2" fill="#35314F"/><rect x="30" y="-8" width="16" height="8" rx="2" fill="#35314F"/>
<rect x="-54" y="-184" width="108" height="178" rx="10" fill="{c}"/>
<path d="M40 -184H44C50 -184 54 -180 54 -174V-16C54 -10 50 -6 44 -6H40Z" fill="{c-}"/>
<circle cx="-4" cy="-146" r="24" fill="{c--}"/><circle cx="-4" cy="-146" r="17" fill="{c+}"/><circle cx="-4" cy="-146" r="8" fill="{c--}"/>
<circle cx="-4" cy="-66" r="43" fill="{c--}"/><circle cx="-4" cy="-66" r="35" fill="{c2}"/><circle cx="-4" cy="-66" r="27" fill="{c2-}"/>
<circle cx="-4" cy="-66" r="13" fill="{c--}"/><path d="M-28 -78C-24 -88 -16 -92 -8 -93" stroke="{c2++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<circle cx="-10" cy="-71" r="3" fill="{c+}"/>
""", shadow=1, c="charcoal", c2="silver", desc="kolonka (ovoz kuchaytirgich)")

prop("megaphone", 116, 92, """
<path d="M-30 -38L-22 -5C-21 -2 -19 0 -16 0H-10C-6 0 -4 -3 -5 -6L-12 -36Z" fill="#4A4763"/>
<rect x="-58" y="-66" width="26" height="36" rx="9" fill="{c-}"/>
<path d="M-38 -66L40 -92V-4L-38 -30Z" fill="{c2}"/>
<path d="M-38 -42L40 -28V-4L-38 -30Z" fill="{c2-}"/>
<path d="M-14 -74L4 -80V-16L-14 -22Z" fill="{c}"/><path d="M-14 -38L4 -35V-16L-14 -22Z" fill="{c-}"/>
<ellipse cx="42" cy="-48" rx="15" ry="44" fill="{c}"/><ellipse cx="45" cy="-48" rx="10" ry="36" fill="{c--}"/>
<ellipse cx="42" cy="-48" rx="6" ry="13" fill="{c-}"/>
<path d="M-30 -60L-18 -64" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
""", hold=(-14, -16), c="coral", c2="white", desc="karnay (rupor), o'ngga qaragan")

prop("printer", 140, 108, """
<path d="M-40 -108H40V-60H-40Z" fill="#FFFFFF"/><path d="M28 -108H40V-60H28Z" fill="#E4E2F0"/>
<path d="M-28 -96H16M-28 -86H8" stroke="#CFD2E0" stroke-width="5" stroke-linecap="round"/>
<path d="M-54 -78H54C58 -78 60 -76 62 -72L68 -58H-68L-62 -72C-60 -76 -58 -78 -54 -78Z" fill="{c-}"/>
<path d="M-44 -78H44V-74H-44Z" fill="{c--}"/>
<rect x="-70" y="-62" width="140" height="52" rx="10" fill="{c}"/>
<path d="M-70 -28H70V-20C70 -14 66 -10 60 -10H-60C-66 -10 -70 -14 -70 -20Z" fill="{c-}"/>
<rect x="-50" y="-40" width="100" height="14" rx="5" fill="#35314F"/>
<path d="M-42 -32H42L48 0H-48Z" fill="#FFFFFF"/><path d="M-42 -32H42L43 -26H-43Z" fill="#CFD2E0"/>
<path d="M-32 -18H-4M-34 -9H-4" stroke="#CFD2E0" stroke-width="5" stroke-linecap="round"/><path d="M8 -21H34L37 -5H9Z" fill="{c2}"/>
<circle cx="54" cy="-50" r="5" fill="#46AB79"/><rect x="26" y="-53" width="18" height="6" rx="3" fill="{c--}"/>
<rect x="-60" y="-55" width="50" height="5" rx="2" fill="{c++}"/>
""", c="silver", c2="sky", desc="printer, qog'oz chiqyapti")

prop("usb", 36, 96, """
<rect x="-12" y="-96" width="24" height="30" rx="2" fill="#CFD2E0"/><path d="M5 -96H10C11 -96 12 -95 12 -94V-66H5Z" fill="#A9A9BD"/>
<rect x="-8" y="-87" width="5" height="7" fill="#4A4763"/><rect x="3" y="-87" width="5" height="7" fill="#4A4763"/>
<path d="M-18 -62C-18 -67 -15 -70 -10 -70H10C15 -70 18 -67 18 -62V-12C18 -4 13 0 6 0H-6C-13 0 -18 -4 -18 -12Z" fill="{c}"/>
<path d="M6 -70H10C15 -70 18 -67 18 -62V-12C18 -4 13 0 6 0H0C8 -16 9 -50 6 -70Z" fill="{c-}"/>
<rect x="-12" y="-62" width="6" height="30" rx="3" fill="{c+}"/><rect x="2" y="-60" width="7" height="4" rx="2" fill="#A3F0C4"/>
<circle cx="0" cy="-10" r="6" fill="{c--}"/><circle cx="0" cy="-10" r="3" fill="{c++}"/>
""", hold=(0, -30), c="blue", desc="fleshka")

prop("battery-full", 54, 96, """
<rect x="-12" y="-96" width="24" height="14" rx="4" fill="{c-}"/>
<rect x="-27" y="-87" width="54" height="87" rx="10" fill="{c}"/><path d="M14 -87H17C23 -87 27 -83 27 -77V-10C27 -4 23 0 17 0H14Z" fill="{c-}"/>
<rect x="-20" y="-80" width="40" height="73" rx="5" fill="#E9FBEF"/>
<path d="M-16 -68H16M-16 -51.500H16M-16 -35H16M-16 -18.500H16" stroke="{c2}" stroke-width="13"/>
<path d="M10 -68H16M10 -51.500H16M10 -35H16M10 -18.500H16" stroke="{c2-}" stroke-width="13"/>
""", c="charcoal", c2="#5CCB86", desc="to'la batareya")

prop("battery-low", 54, 96, """
<rect x="-12" y="-96" width="24" height="14" rx="4" fill="{c-}"/>
<rect x="-27" y="-87" width="54" height="87" rx="10" fill="{c}"/><path d="M14 -87H17C23 -87 27 -83 27 -77V-10C27 -4 23 0 17 0H14Z" fill="{c-}"/>
<rect x="-20" y="-80" width="40" height="73" rx="5" fill="#FFF4F2"/>
<path d="M-16 -68H16M-16 -51.500H16M-16 -35H16" stroke="#EADFE8" stroke-width="13"/>
<rect x="-16" y="-25" width="32" height="13" fill="{c2}"/><rect x="10" y="-25" width="6" height="13" fill="{c2-}"/>
""", c="charcoal", c2="red", desc="quvvati tugayotgan batareya")

# --- robot, fan, kosmos -------------------------------------------------------------------------------------

prop("robot", 136, 200, """
<path d="M0 -182V-168" stroke="{c--}" stroke-width="5"/><circle cx="0" cy="-190" r="9" fill="{c2}"/><circle cx="-3" cy="-193" r="3" fill="{c2++}"/>
<rect x="-32" y="-34" width="22" height="26" fill="{c--}"/><rect x="10" y="-34" width="22" height="26" fill="{c--}"/>
<path d="M-40 -4C-40 -16 -34 -20 -22 -20C-10 -20 -6 -14 -6 -4C-6 -1 -8 0 -10 0H-36C-38 0 -40 -1 -40 -4Z" fill="{c-}"/>
<path d="M6 -4C6 -14 10 -20 22 -20C34 -20 40 -16 40 -4C40 -1 38 0 36 0H10C8 0 6 -1 6 -4Z" fill="{c-}"/>
<path d="M-40 -88C-56 -84 -60 -70 -58 -54M40 -88C56 -84 60 -70 58 -54" stroke="{c--}" stroke-width="11" stroke-linecap="round" fill="none"/>
<circle cx="-58" cy="-46" r="11" fill="{c}"/><circle cx="57" cy="-46" r="11" fill="{c-}"/>
<rect x="-14" y="-108" width="28" height="12" fill="{c--}"/>
<rect x="-42" y="-100" width="84" height="70" rx="18" fill="{c}"/><path d="M24 -100C36 -100 42 -92 42 -82V-48C42 -38 36 -30 24 -30H12C26 -46 30 -80 24 -100Z" fill="{c-}"/>
<rect x="-24" y="-86" width="48" height="28" rx="8" fill="{c++}"/><circle cx="-12" cy="-72" r="5" fill="#E8596A"/><circle cx="2" cy="-72" r="5" fill="#FFD25E"/><path d="M12 -78V-66" stroke="#46AB79" stroke-width="5" stroke-linecap="round"/>
<rect x="-60" y="-150" width="12" height="24" rx="5" fill="{c--}"/><rect x="48" y="-150" width="12" height="24" rx="5" fill="{c--}"/>
<rect x="-52" y="-172" width="104" height="68" rx="24" fill="{c}"/><path d="M30 -172C44 -172 52 -162 52 -148V-128C52 -114 44 -104 30 -104H14C34 -118 38 -152 30 -172Z" fill="{c-}"/>
<rect x="-40" y="-160" width="80" height="44" rx="18" fill="#35314F"/>
<circle cx="-18" cy="-142" r="8" fill="{c2}"/><circle cx="18" cy="-142" r="8" fill="{c2}"/><path d="M-9 -128C-4 -123 4 -123 9 -128" stroke="{c2}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", shadow=1, c="#B9D3F2", c2="#7FE8E0", desc="do'stona robot")

prop("robot-arm", 210, 230, """
<rect x="-90" y="-16" width="110" height="16" rx="5" fill="#4A4763"/>
<path d="M-74 -16L-64 -46H-6L4 -16Z" fill="{c2}"/><path d="M-22 -46H-6L4 -16H-18Z" fill="{c2-}"/>
<path d="M-36 -56L-14 -172" stroke="{c}" stroke-width="32" stroke-linecap="round"/><path d="M-25 -54L-3 -170" stroke="{c-}" stroke-width="11" stroke-linecap="round"/>
<circle cx="-36" cy="-54" r="24" fill="{c-}"/><circle cx="-36" cy="-54" r="11" fill="{c2}"/>
<path d="M-12 -190L64 -170" stroke="{c}" stroke-width="26" stroke-linecap="round"/><path d="M-14 -181L62 -161" stroke="{c-}" stroke-width="9" stroke-linecap="round"/>
<circle cx="-12" cy="-190" r="25" fill="{c-}"/><circle cx="-12" cy="-190" r="12" fill="{c2}"/>
<circle cx="68" cy="-168" r="18" fill="{c-}"/><circle cx="68" cy="-168" r="8" fill="{c2}"/>
<rect x="60" y="-154" width="16" height="30" fill="{c2-}"/><rect x="46" y="-130" width="44" height="14" rx="5" fill="#4A4763"/>
<path d="M52 -118L44 -98L54 -80M84 -118L92 -98L82 -80" stroke="{c2}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-36 -78L-32 -100" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
""", shadow=1, c="orange", c2="silver", desc="zavod robot qo'li, qisqichi o'ngda pastda (68,-78)")

prop("satellite", 200, 128, """
<g transform="rotate(-20 0 -64)">
<path d="M-40 -64H40" stroke="#8B8AA6" stroke-width="6"/>
<rect x="-98" y="-86" width="62" height="44" rx="3" fill="{c2}"/><rect x="36" y="-86" width="62" height="44" rx="3" fill="{c2}"/>
<path d="M-98 -64H-36M-77 -86V-42M-57 -86V-42M36 -64H98M57 -86V-42M77 -86V-42" stroke="{c2++}" stroke-width="2"/>
<path d="M-94 -82H-81V-68H-94ZM40 -82H53V-68H40Z" fill="{c2+}"/>
<rect x="-24" y="-94" width="48" height="58" rx="6" fill="{c}"/><path d="M8 -94H18C22 -94 24 -92 24 -88V-42C24 -38 22 -36 18 -36H8Z" fill="{c-}"/>
<path d="M-24 -78H24" stroke="{c--}" stroke-width="4"/><circle cx="-6" cy="-58" r="8" fill="{c--}"/><circle cx="-6" cy="-58" r="4" fill="#9FD3F5"/>
<path d="M0 -94V-106" stroke="#8B8AA6" stroke-width="4"/><circle cx="0" cy="-108" r="4" fill="#E8596A"/>
<path d="M-22 -18C-18 -36 18 -36 22 -18Z" fill="#E4E2F0"/><ellipse cx="0" cy="-18" rx="22" ry="5" fill="#A9A9BD"/><path d="M0 -18V-8" stroke="#8B8AA6" stroke-width="3"/><circle cx="0" cy="-7" r="4" fill="#E8596A"/>
</g>
""", c="gold", c2="blue", desc="sun'iy yo'ldosh; c2 — quyosh panellari")

prop("satellite-dish", 136, 160, """
<path d="M-42 -6L-10 -70L22 -6" stroke="{c--}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" fill="none"/><path d="M-28 -32H8" stroke="{c--}" stroke-width="5"/>
<rect x="-50" y="-8" width="80" height="8" rx="4" fill="#6B6890"/>
<circle cx="-10" cy="-70" r="11" fill="#6B6890"/>
<g transform="translate(6 -100) rotate(38)">
<path d="M-62 0C-54 46 54 46 62 0Z" fill="{c-}"/>
<ellipse cx="0" cy="0" rx="62" ry="19" fill="{c}"/><ellipse cx="2" cy="2" rx="52" ry="14" fill="{c-}"/>
<path d="M-50 1C-40 -9 -14 -12 6 -12C-14 -4 -26 4 -28 13C-40 11 -50 6 -50 1Z" fill="{c++}" opacity=".7"/>
<path d="M-34 6L0 -44L34 6M0 12V-44" stroke="#6B6890" stroke-width="3" fill="none"/>
<circle cx="0" cy="-46" r="8" fill="{c2}"/>
</g>
""", shadow=1, c="#E6E8F2", c2="red", desc="sun'iy yo'ldosh antennasi (likopcha)")

prop("rocket", 116, 260, """
<path d="M-22 -58C-32 -34 -12 -20 0 0C12 -20 32 -34 22 -58Z" fill="#FFA24A"/><path d="M-12 -58C-18 -42 -6 -32 0 -18C6 -32 18 -42 12 -58Z" fill="#FFE59A"/>
<path d="M-30 -138C-52 -120 -60 -92 -57 -60C-46 -74 -36 -80 -24 -82Z" fill="{c2}"/><path d="M30 -138C52 -120 60 -92 57 -60C46 -74 36 -80 24 -82Z" fill="{c2-}"/>
<path d="M-20 -70H20L24 -56H-24Z" fill="#6B6890"/>
<path d="M0 -260C36 -230 44 -176 36 -126L26 -66H-26L-36 -126C-44 -176 -36 -230 0 -260Z" fill="{c}"/>
<path d="M0 -260C36 -230 44 -176 36 -126L26 -66H4C22 -120 24 -200 0 -260Z" fill="{c-}"/>
<path d="M0 -260C18 -245 29 -224 34 -200C12 -206 -12 -206 -34 -200C-29 -224 -18 -245 0 -260Z" fill="{c2}"/><path d="M0 -260C18 -245 29 -224 34 -200C28 -202 21 -203 14 -204C14 -226 8 -244 0 -260Z" fill="{c2-}"/>
<circle cx="0" cy="-164" r="20" fill="#6B6890"/><circle cx="0" cy="-164" r="14" fill="#9FD3F5"/><path d="M-11 -168A12 12 0 0 1 2 -176C0 -170 -4 -166 -11 -168Z" fill="#FFFFFF" opacity=".8"/>
<path d="M-32 -104C-12 -98 12 -98 32 -104L30 -92C12 -87 -12 -87 -30 -92Z" fill="{c2}"/>
<path d="M-6 -118C-6 -124 6 -124 6 -118V-62C6 -56 -6 -56 -6 -62Z" fill="{c2-}"/>
""", c="ivory", c2="red", desc="uchayotgan raketa, olovi bilan")

prop("atom", 112, 112, """
<g fill="none" stroke="{c}" stroke-width="5"><ellipse cx="0" cy="-56" rx="53" ry="19"/><ellipse cx="0" cy="-56" rx="53" ry="19" transform="rotate(60 0 -56)"/><ellipse cx="0" cy="-56" rx="53" ry="19" transform="rotate(120 0 -56)"/></g>
<circle cx="-7" cy="-61" r="9" fill="{c2}"/><circle cx="8" cy="-60" r="9" fill="{c3}"/><circle cx="-5" cy="-49" r="9" fill="{c3-}"/><circle cx="7" cy="-49" r="9" fill="{c2-}"/><circle cx="0" cy="-56" r="8" fill="{c2}"/><circle cx="-3" cy="-59" r="2" fill="#FFFFFF" opacity=".8"/>
<circle cx="-48" cy="-49" r="7" fill="{c-}"/><circle cx="33" cy="-98" r="7" fill="{c-}"/><circle cx="18" cy="-9" r="7" fill="{c-}"/>
""", c="violet", c2="red", c3="amber")

prop("dna", 66, 168, """
<path d="M-23 -160H23M-14 -147H14M-14 -121H14M-23 -110H23M-14 -99H14M-14 -69H14M-23 -58H23M-14 -47H14M-14 -21H14M-23 -8H23" stroke="{c3}" stroke-width="5"/>
<path d="M0 -160H23M0 -147H14M0 -121H14M0 -110H23M0 -99H14M0 -69H14M0 -58H23M0 -47H14M0 -21H14M0 -8H23" stroke="{c3-}" stroke-width="5"/>
<path d="M26 -164C26 -136 -26 -136 -26 -110C-26 -84 26 -84 26 -58C26 -32 -26 -32 -26 -4" stroke="{c2}" stroke-width="9" stroke-linecap="round" fill="none"/>
<path d="M-26 -164C-26 -136 26 -136 26 -110C26 -84 -26 -84 -26 -58C-26 -32 26 -32 26 -4" stroke="{c}" stroke-width="9" stroke-linecap="round" fill="none"/>
<path d="M14 -94C4 -84 -4 -84 -14 -74" stroke="{c2}" stroke-width="9" fill="none" transform="matrix(-1 0 0 1 0 0)"/>
<path d="M-26 -118C-28 -110 -26 -102 -22 -97" stroke="{c2+}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="blue", c2="coral", c3="gold", desc="DNK spirali")

prop("gear", 84, 84, """
<path d="M-7 -72L-6 -82L6 -82L7 -72L14 -69L21 -76L30 -69L25 -61L29 -54L38 -54L40 -43L31 -41L30 -33L37 -27L32 -17L23 -21L17 -16L19 -7L8 -3L4 -11L-4 -11L-8 -3L-19 -7L-17 -16L-23 -21L-32 -17L-37 -27L-30 -33L-31 -41L-40 -43L-38 -54L-29 -54L-25 -61L-30 -69L-21 -76L-14 -69Z" fill="{c}" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>
<circle cx="0" cy="-42" r="24" fill="{c-}"/><circle cx="-1" cy="-43" r="21" fill="{c+}"/>
<circle cx="0" cy="-42" r="12" fill="{c--}"/><path d="M-22 -54A25 25 0 0 1 -6 -66" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="periwinkle", desc="tishli g'ildirak")

prop("gears", 132, 114, """
<path d="M34 -104L37 -112L45 -110L43 -102L48 -98L56 -102L60 -94L53 -90L54 -84L62 -81L60 -73L52 -75L48 -70L52 -62L44 -58L40 -65L34 -64L31 -56L23 -58L25 -66L20 -70L12 -66L8 -74L15 -78L14 -84L6 -87L8 -95L16 -93L20 -98L16 -106L24 -110L28 -103Z" fill="{c2}" stroke="{c2}" stroke-width="3" stroke-linejoin="round"/>
<circle cx="34" cy="-84" r="13" fill="{c2+}"/><circle cx="34" cy="-84" r="7" fill="{c2--}"/>
<path d="M40 -40L41 -47L48 -46L47 -39L52 -37L57 -41L62 -36L56 -31L58 -26L65 -25L64 -18L57 -19L55 -14L59 -9L54 -4L49 -10L44 -8L43 -1L36 -2L37 -9L32 -11L27 -7L22 -12L28 -17L26 -22L19 -23L20 -30L27 -29L29 -34L25 -39L30 -44L35 -38Z" fill="{c3}" stroke="{c3}" stroke-width="2" stroke-linejoin="round"/>
<circle cx="42" cy="-24" r="10" fill="{c3+}"/><circle cx="42" cy="-24" r="5" fill="{c3--}"/>
<path d="M-28 -76L-27 -86L-17 -86L-16 -76L-8 -74L-2 -81L7 -75L2 -66L7 -60L16 -62L19 -52L11 -48L11 -40L19 -36L16 -26L7 -28L2 -22L7 -13L-2 -7L-8 -14L-16 -12L-17 -2L-27 -2L-28 -12L-36 -14L-42 -7L-51 -13L-46 -22L-51 -28L-60 -26L-63 -36L-55 -40L-55 -48L-63 -52L-60 -62L-51 -60L-46 -66L-51 -75L-42 -81L-36 -74Z" fill="{c}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>
<circle cx="-22" cy="-44" r="23" fill="{c-}"/><circle cx="-23" cy="-45" r="21" fill="{c+}"/><circle cx="-22" cy="-44" r="11" fill="{c--}"/>
""", c="periwinkle", c2="amber", c3="teal", desc="ishlayotgan mexanizm: uchta tishli g'ildirak")

prop("magnifier", 82, 104, """
<path d="M10 -40L32 -9" stroke="{c--}" stroke-width="8"/>
<path d="M18 -29L34 -7" stroke="{c2}" stroke-width="14" stroke-linecap="round"/><path d="M22 -31L38 -9" stroke="{c2-}" stroke-width="5" stroke-linecap="round"/>
<circle cx="-8" cy="-70" r="29" fill="#BFE3FA" opacity=".65"/>
<path d="M-28 -72C-27 -83 -19 -90 -9 -91" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M10 -58C7 -54 4 -52 0 -50" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none"/>
<circle cx="-8" cy="-70" r="29" fill="none" stroke="{c-}" stroke-width="8"/><path d="M-37 -70A29 29 0 0 1 13 -90" stroke="{c+}" stroke-width="8" fill="none"/>
""", hold=(26, -18), c="charcoal", c2="brown", desc="lupa; linza markazi (-8,-70)")

prop("server-rack", 116, 250, """
<rect x="-58" y="-250" width="116" height="250" rx="8" fill="{c}"/><path d="M46 -250H50C55 -250 58 -247 58 -242V-8C58 -3 55 0 50 0H46Z" fill="{c-}"/>
<rect x="-48" y="-240" width="92" height="224" rx="4" fill="{c--}"/>
<path d="M-44 -220H40M-44 -184H40M-44 -148H40M-44 -112H40M-44 -76H40M-44 -40H40" stroke="{c2}" stroke-width="28"/>
<path d="M-44 -207.500H40M-44 -171.500H40M-44 -135.500H40M-44 -99.500H40M-44 -63.500H40M-44 -27.500H40" stroke="{c2-}" stroke-width="3"/>
<path d="M-8 -224H32M-8 -216H32M-8 -188H32M-8 -180H32M-8 -152H32M-8 -144H32M-8 -116H32M-8 -108H32M-8 -80H32M-8 -72H32M-8 -44H32M-8 -36H32" stroke="{c--}" stroke-width="3" stroke-dasharray="5 3"/>
<path d="M-36 -220H-18M-36 -184H-28M-36 -148H-18M-36 -112H-18M-36 -76H-18M-36 -40H-18" stroke="#7FE8A8" stroke-width="6" stroke-linecap="round" stroke-dasharray="0.1 9"/>
<path d="M-18 -184H-17.900M-27 -112H-26.900" stroke="#FFB347" stroke-width="6" stroke-linecap="round"/>
<path d="M-40 -8H36" stroke="{c--}" stroke-width="4" stroke-dasharray="4 4"/>
""", shadow=1, c="#5C5980", c2="#7C7AA3", desc="server shkafi")

prop("chip", 90, 90, """
<path d="M-42 -67H42M-42 -52H42M-42 -38H42M-42 -23H42M-22 -87V-3M-7 -87V-3M7 -87V-3M22 -87V-3" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>
<rect x="-34" y="-79" width="68" height="68" rx="7" fill="{c}"/><path d="M22 -79H27C31 -79 34 -76 34 -72V-18C34 -14 31 -11 27 -11H-27C-31 -11 -34 -14 -34 -18V-23H22Z" fill="{c-}"/>
<rect x="-19" y="-64" width="38" height="38" rx="5" fill="{c+}"/><rect x="-13" y="-58" width="26" height="26" rx="3" fill="{c2}"/>
<path d="M-13 -44V-55C-13 -57 -12 -58 -10 -58H1Z" fill="{c2+}"/><circle cx="-26" cy="-71" r="3" fill="{c++}"/>
""", c="#3F7C6E", c2="gold", desc="mikrosxema")

prop("cable", 136, 84, """
<ellipse cx="2" cy="-30" rx="42" ry="27" fill="none" stroke="{c-}" stroke-width="7"/>
<path d="M-40 -66C-12 -66 -44 -10 4 -8C50 -6 50 -56 6 -56C-34 -56 -30 -14 6 -16C30 -17 34 -34 52 -34" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M-60 -73H-50M-60 -59H-50" stroke="#A9A9BD" stroke-width="5" stroke-linecap="round"/><path d="M-52 -78H-42C-36 -78 -32 -72 -30 -66C-32 -60 -36 -54 -42 -54H-52Z" fill="{c2}"/><path d="M-52 -62H-31C-33 -57 -37 -54 -42 -54H-52Z" fill="{c2-}"/>
<rect x="44" y="-43" width="14" height="18" rx="4" fill="{c2}"/><rect x="58" y="-40" width="10" height="12" fill="#CFD2E0"/>
<path d="M-6 -64H12V-46H-6Z" fill="{c2}"/><path d="M4 -64H12V-46H4Z" fill="{c2-}"/>
""", c="charcoal", c2="coral", desc="o'ralgan sim, vilkasi bilan")

# --- aloqa, ekran, energiya ---------------------------------------------------------------------------------

prop("antenna", 132, 160, """
<path d="M0 -4V-152" stroke="{c--}" stroke-width="7" stroke-linecap="round"/><path d="M-2 -8V-150" stroke="{c-}" stroke-width="3"/>
<path d="M-2 -60L-26 -4M2 -60L26 -4" stroke="{c--}" stroke-width="5" stroke-linecap="round"/><rect x="-34" y="-6" width="68" height="6" rx="3" fill="#6B6890"/>
<path d="M-60 -120H62" stroke="{c-}" stroke-width="6" stroke-linecap="round"/>
<path d="M-54 -154V-86M-34 -150V-90M-14 -146V-94M18 -142V-98M36 -139V-101M54 -136V-104" stroke="{c}" stroke-width="5" stroke-linecap="round"/>
<rect x="-10" y="-130" width="20" height="20" rx="5" fill="{c2}"/><path d="M4 -130H5C8 -130 10 -128 10 -125V-115C10 -112 8 -110 5 -110H4Z" fill="{c2-}"/>
<path d="M8 -112C20 -96 -8 -84 4 -66" stroke="#4A4763" stroke-width="3" fill="none"/>
""", c="grey", c2="red", desc="tomdagi televizor antennasi")

prop("wifi", 100, 76, """
<circle cx="0" cy="-9" r="9" fill="{c}"/>
<path d="M-18 -28A25 25 0 0 1 18 -28" stroke="{c}" stroke-width="11" stroke-linecap="round" fill="none"/>
<path d="M-31 -43A44 44 0 0 1 31 -43" stroke="{c}" stroke-width="11" stroke-linecap="round" fill="none"/>
<path d="M-44 -57A64 64 0 0 1 44 -57" stroke="{c}" stroke-width="11" stroke-linecap="round" fill="none"/>
<path d="M-40 -60A58 58 0 0 1 -14 -72M-28 -46A40 40 0 0 1 -10 -55" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
<circle cx="-3" cy="-12" r="3" fill="{c+}"/>
""", c="blue")

prop("signal-tower", 170, 370, """
<path d="M-30 -96L22 -168M30 -96L-22 -168M-22 -168L15 -228M22 -168L-15 -228M-15 -228L10 -274M15 -228L-10 -274M-44 -8L30 -96M44 -8L-30 -96" stroke="{c-}" stroke-width="4"/>
<path d="M-30 -96H30M-22 -168H22M-15 -228H15" stroke="{c-}" stroke-width="6"/>
<path d="M-46 -4L-9 -290M46 -4L9 -290" stroke="{c}" stroke-width="8" stroke-linecap="round"/>
<path d="M-37 -72L-31 -118M-25 -164L-19 -210M37 -72L31 -118M25 -164L19 -210" stroke="{c2}" stroke-width="8"/>
<rect x="-58" y="-8" width="24" height="8" rx="3" fill="#6B6890"/><rect x="34" y="-8" width="24" height="8" rx="3" fill="#6B6890"/>
<rect x="-20" y="-296" width="40" height="8" rx="4" fill="#6B6890"/><path d="M0 -296V-336" stroke="#6B6890" stroke-width="6"/>
<rect x="-18" y="-284" width="9" height="28" rx="3" fill="{c2-}"/><rect x="9" y="-284" width="9" height="28" rx="3" fill="{c2-}"/>
<circle cx="0" cy="-338" r="9" fill="{c}"/><circle cx="-3" cy="-341" r="3" fill="{c++}"/>
<path d="M-22 -356A28 28 0 0 0 -22 -320M22 -356A28 28 0 0 1 22 -320M-40 -366A48 48 0 0 0 -40 -310M40 -366A48 48 0 0 1 40 -310" stroke="{c3}" stroke-width="6" stroke-linecap="round" fill="none"/>
""", shadow=1, c="red", c2="white", c3="blue", desc="aloqa minorasi, signal tarqatyapti")

prop("drone", 176, 74, """
<path d="M-22 -36L-66 -50M22 -36L66 -50" stroke="{c-}" stroke-width="9" stroke-linecap="round"/>
<path d="M-24 -22L-34 -3M24 -22L34 -3M-44 -3H-24M24 -3H44" stroke="{c--}" stroke-width="5" stroke-linecap="round"/>
<rect x="-74" y="-62" width="16" height="22" rx="5" fill="{c--}"/><rect x="58" y="-62" width="16" height="22" rx="5" fill="{c--}"/>
<ellipse cx="-66" cy="-66" rx="22" ry="4" fill="#8B8AA6"/><ellipse cx="66" cy="-66" rx="22" ry="4" fill="#8B8AA6"/>
<ellipse cx="-66" cy="-66" rx="22" ry="8" fill="#8B8AA6" opacity=".3"/><ellipse cx="66" cy="-66" rx="22" ry="8" fill="#8B8AA6" opacity=".3"/>
<circle cx="-66" cy="-40" r="4" fill="#E8596A"/><circle cx="66" cy="-40" r="4" fill="#46AB79"/>
<path d="M-34 -34C-32 -52 -16 -58 0 -58C16 -58 32 -52 34 -34C34 -24 22 -18 0 -18C-22 -18 -34 -24 -34 -34Z" fill="{c}"/>
<path d="M12 -57C24 -54 33 -46 34 -34C34 -24 22 -18 0 -18C18 -26 22 -44 12 -57Z" fill="{c-}"/>
<path d="M-20 -46C-14 -51 -6 -52 2 -52" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<rect x="-11" y="-28" width="22" height="18" rx="6" fill="#35314F"/><circle cx="0" cy="-18" r="6" fill="{c2}"/><circle cx="-2" cy="-20" r="2" fill="#FFFFFF"/>
""", c="#E6E8F2", c2="blue", desc="uchayotgan dron")

prop("game-controller", 108, 72, """
<path d="M-28 -66C-28 -70 -24 -72 -20 -72H20C24 -72 28 -70 28 -66Z" fill="{c--}"/>
<path d="M-30 -67H30C46 -67 50 -46 54 -20C57 -2 42 6 32 -6L20 -20H-20L-32 -6C-42 6 -57 -2 -54 -20C-50 -46 -46 -67 -30 -67Z" fill="{c-}"/>
<path d="M-30 -67H30C44 -67 48 -50 51 -30C40 -22 30 -26 20 -26H-20L-34 -10C-43 1 -56 -4 -54 -20C-50 -46 -46 -67 -30 -67Z" fill="{c}"/>
<path d="M-30 -56V-38M-39 -47H-21" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>
<circle cx="30" cy="-56" r="4" fill="#FFD25E"/><circle cx="30" cy="-38" r="4" fill="#7FD6A2"/><circle cx="21" cy="-47" r="4" fill="#9FD3F5"/><circle cx="39" cy="-47" r="4" fill="#FF8A73"/>
<circle cx="-13" cy="-33" r="8" fill="{c2}"/><circle cx="-13" cy="-34" r="5" fill="{c2+}"/><circle cx="13" cy="-33" r="8" fill="{c2}"/><circle cx="13" cy="-34" r="5" fill="{c2+}"/>
<rect x="-8" y="-60" width="16" height="10" rx="4" fill="{c++}"/>
""", hold=(0, -40), c="violet", c2="black", desc="o'yin pulti")

prop("vr-headset", 112, 72, """
<path d="M-34 -50C-30 -78 30 -78 34 -50" stroke="{c--}" stroke-width="10" fill="none"/>
<path d="M-56 -40L-44 -48V-14L-56 -20ZM56 -40L44 -48V-14L56 -20Z" fill="{c--}"/>
<path d="M-38 -56H38C46 -56 50 -50 50 -42V-18C50 -6 44 0 34 0H22C10 0 10 -12 0 -12C-10 -12 -10 0 -22 0H-34C-44 0 -50 -6 -50 -18V-42C-50 -50 -46 -56 -38 -56Z" fill="{c}"/>
<path d="M30 -56H38C46 -56 50 -50 50 -42V-18C50 -6 44 0 34 0H26C38 -14 40 -40 30 -56Z" fill="{c-}"/>
<path d="M-32 -48H32C39 -48 42 -44 42 -38V-26C42 -18 38 -14 31 -14H20C12 -14 10 -22 0 -22C-10 -22 -12 -14 -20 -14H-31C-38 -14 -42 -18 -42 -26V-38C-42 -44 -39 -48 -32 -48Z" fill="{c2}"/>
<path d="M-34 -44H-8L-26 -18H-31C-36 -18 -39 -21 -39 -26V-38C-39 -42 -37 -44 -34 -44Z" fill="{c2+}" opacity=".6"/>
<circle cx="28" cy="-38" r="3" fill="#7FE8E0"/>
""", c="#E6E8F2", c2="#4B3F8C", desc="virtual reallik ko'zoynagi, old tomondan")

prop("smartwatch", 52, 100, """
<path d="M-15 -72L-12 -96C-12 -99 -10 -100 -8 -100H8C10 -100 12 -99 12 -96L15 -72ZM-15 -28L-12 -4C-12 -1 -10 0 -8 0H8C10 0 12 -1 12 -4L15 -28Z" fill="{c}"/>
<path d="M4 -100H8C10 -100 12 -99 12 -96L15 -72H4ZM4 0H8C10 0 12 -1 12 -4L15 -28H4Z" fill="{c-}"/>
<path d="M-5 -10H5M-5 -17H5" stroke="{c--}" stroke-width="3" stroke-linecap="round"/>
<rect x="21" y="-58" width="5" height="14" rx="2" fill="#8B8AA6"/>
<rect x="-23" y="-76" width="46" height="52" rx="12" fill="#CFD2E0"/><rect x="-20" y="-73" width="40" height="46" rx="10" fill="#35314F"/>
<circle cx="-7" cy="-58" r="7" fill="none" stroke="#46AB79" stroke-width="4"/><path d="M5 -62H13M5 -54H11" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
<path d="M-14 -39H-7L-3 -46L2 -33L6 -39H14" stroke="{c2}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="teal", c2="#FF6F7F", desc="aqlli soat")

prop("film-reel", 126, 100, """
<path d="M-12 -4C10 -4 14 -24 34 -26C46 -27 50 -20 63 -22V-2C50 0 44 -6 34 -5C20 -2 16 0 -12 0Z" fill="#35314F"/>
<path d="M22 -16C30 -21 44 -19 62 -18M22 -5C30 -9 44 -4 62 -5" stroke="#FFFFFF" stroke-width="3" stroke-dasharray="4 4" fill="none"/>
<circle cx="-13" cy="-50" r="50" fill="{c--}"/><circle cx="-14" cy="-51" r="47" fill="{c}"/>
<path d="M4 -94A47 47 0 0 1 -2 -6C22 -26 24 -66 4 -94Z" fill="{c-}"/>
<circle cx="-14" cy="-80" r="12" fill="{c2}"/><circle cx="14" cy="-60" r="12" fill="{c2}"/><circle cx="3" cy="-27" r="12" fill="{c2}"/><circle cx="-31" cy="-27" r="12" fill="{c2}"/><circle cx="-42" cy="-60" r="12" fill="{c2}"/>
<circle cx="-14" cy="-51" r="8" fill="{c--}"/><circle cx="-14" cy="-51" r="3" fill="{c++}"/>
""", c="silver", c2="#4A4763", desc="kino lentasi g'altagi")

prop("clapperboard", 104, 106, """
<g transform="rotate(-13 -46 -72)"><rect x="-50" y="-86" width="102" height="15" rx="3" fill="{c}"/><path d="M-38 -86H-24L-33 -71H-47ZM-10 -86H4L-5 -71H-19ZM18 -86H32L23 -71H9ZM44 -86H49C51 -86 52 -85 52 -83V-74C52 -72 51 -71 49 -71H37Z" fill="{c2}"/></g>
<rect x="-50" y="-70" width="100" height="70" rx="6" fill="{c}"/><path d="M38 -56H50V-6C50 -3 47 0 44 0H38Z" fill="{c-}"/>
<path d="M-50 -70H-36L-27 -55H-50ZM-22 -70H-8L1 -55H-13ZM6 -70H20L29 -55H15ZM34 -70H46C48 -70 50 -68 50 -66V-55H43Z" fill="{c2}"/>
<path d="M-42 -40H42M-42 -22H42M-14 -22V-8M14 -22V-8" stroke="{c2}" stroke-width="3" stroke-linecap="round" opacity=".85"/>
<path d="M-40 -48H-18M-34 -31H8M-38 -13H-24M-6 -13H6M22 -13H34" stroke="#A9A9BD" stroke-width="5" stroke-linecap="round"/>
<circle cx="-44" cy="-72" r="4" fill="#CFD2E0"/>
""", hold=(0, -16), c="black", c2="white", desc="kino xlopushkasi")

prop("projector", 132, 74, """
<rect x="-52" y="-10" width="18" height="10" rx="4" fill="#4A4763"/><rect x="34" y="-10" width="18" height="10" rx="4" fill="#4A4763"/>
<rect x="-14" y="-74" width="52" height="14" rx="6" fill="{c-}"/><circle cx="-2" cy="-69" r="3" fill="#E8596A"/><path d="M10 -69H28" stroke="{c--}" stroke-width="4" stroke-linecap="round"/>
<rect x="-66" y="-66" width="132" height="60" rx="14" fill="{c}"/>
<path d="M-66 -22H66V-20C66 -12 60 -6 52 -6H-52C-60 -6 -66 -12 -66 -20Z" fill="{c-}"/>
<path d="M16 -52H52M16 -42H52M16 -32H52" stroke="{c--}" stroke-width="5" stroke-linecap="round"/>
<circle cx="-26" cy="-36" r="27" fill="{c--}"/><circle cx="-26" cy="-36" r="21" fill="#35314F"/><circle cx="-26" cy="-36" r="15" fill="{c2}"/><circle cx="-26" cy="-36" r="8" fill="#FFFFFF"/>
<path d="M-41 -44C-38 -51 -33 -53 -28 -53" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" fill="none"/>
<circle cx="50" cy="-14" r="3" fill="#7FE0A8"/>
""", c="#E6E8F2", c2="#FFE59A", desc="proyektor, old tomondan, linzasi yonib turibdi")

prop("screen", 300, 290, """
<path d="M0 -60L-60 -4M0 -60L60 -4M0 -282V-10" stroke="#6B6890" stroke-width="8" stroke-linecap="round"/><path d="M-26 -30H26" stroke="#8B8AA6" stroke-width="5"/>
<circle cx="0" cy="-60" r="8" fill="#4A4763"/>
<rect x="-144" y="-274" width="288" height="188" fill="{c-}"/><path d="M-144 -274H144V-92H-144Z" fill="#4A4763"/>
<rect x="-134" y="-266" width="268" height="164" fill="{c}"/><path d="M-134 -266H-20L-96 -102H-134Z" fill="#FFFFFF" opacity=".5"/>
<rect x="-150" y="-290" width="300" height="20" rx="8" fill="#6B6890"/><rect x="-144" y="-287" width="288" height="5" rx="2" fill="#A9A9BD"/>
<rect x="-148" y="-94" width="296" height="10" rx="5" fill="#6B6890"/><path d="M-10 -84V-78C-10 -74 10 -74 10 -78V-84" stroke="#A9A9BD" stroke-width="4" fill="none"/>
""", shadow=1, c="#F4F3FB", desc="shtativdagi proyektor ekrani; ekran ichi x -134..134, y -266..-102; c — ekran rangi")

prop("cd", 82, 82, """
<circle cx="0" cy="-41" r="41" fill="{c-}"/><circle cx="-1" cy="-41" r="39" fill="{c}"/>
<g transform="translate(0 -1)"><path d="M0 -40L13 -77A39 39 0 0 1 24 -71ZM0 -40L-13 -3A39 39 0 0 1 -24 -9Z" fill="#F7B6CF"/><path d="M0 -40L24 -71A39 39 0 0 1 32 -63ZM0 -40L-24 -9A39 39 0 0 1 -32 -17Z" fill="#FFE59A"/><path d="M0 -40L32 -63A39 39 0 0 1 37 -52ZM0 -40L-32 -17A39 39 0 0 1 -37 -28Z" fill="#A5E3D8"/></g>
<path d="M-30 -58A34 34 0 0 1 -12 -73" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" fill="none"/>
<circle cx="0" cy="-41" r="15" fill="{c-}"/><circle cx="0" cy="-41" r="12" fill="{c++}"/><circle cx="0" cy="-41" r="6" fill="#6B6890"/>
""", c="silver", desc="disk")

prop("solar-panel", 190, 150, """
<path d="M10 -70V-8M10 -30L46 -64" stroke="#8B8AA6" stroke-width="9" stroke-linecap="round"/><rect x="-24" y="-10" width="68" height="10" rx="5" fill="#6B6890"/>
<path d="M-54 -150H94L62 -46H-94Z" fill="{c2-}" stroke="{c2-}" stroke-width="2" stroke-linejoin="round" transform="translate(0 4)"/>
<path d="M-54 -150H94L58 -48H-94Z" fill="{c2}"/>
<path d="M-50 -145H87L55 -53H-86Z" fill="{c}"/><path d="M-50 -145H-16L-52 -53H-86Z" fill="{c+}" opacity=".6"/><path d="M53 -145H64L30 -53H20Z" fill="{c+}" opacity=".45"/>
<path d="M-16 -145L-51 -53M18 -145L-16 -53M53 -145L20 -53M-61 -114H76M-73 -84H66" stroke="{c2}" stroke-width="3"/>
""", shadow=1, c="#3D66C9", c2="silver", desc="quyosh paneli")

prop("wind-turbine", 260, 420, """
<path d="M-7 -286H7L12 -6H-12Z" fill="{c}"/><path d="M2 -286H7L12 -6H4Z" fill="{c-}"/><rect x="-26" y="-9" width="52" height="9" rx="4" fill="#A9A9BD"/>
<path d="M-8 -300H24C30 -300 32 -290 26 -286H-8Z" fill="{c--}"/>
<g transform="translate(0 -292)"><g transform="rotate(12)"><path d="M-6 0C-16 -30 -11 -70 1 -128C6 -80 8 -40 6 0Z" fill="{c}"/><path d="M0 0C2 -44 2 -84 1 -128C6 -80 8 -40 6 0Z" fill="{c-}"/></g>
<g transform="rotate(132)"><path d="M-6 0C-16 -30 -11 -70 1 -128C6 -80 8 -40 6 0Z" fill="{c-}"/><path d="M-6 0C-16 -30 -11 -70 1 -128C0 -84 -2 -44 0 0Z" fill="{c}"/></g>
<g transform="rotate(252)"><path d="M-6 0C-16 -30 -11 -70 1 -128C6 -80 8 -40 6 0Z" fill="{c}"/><path d="M-6 0C-16 -30 -11 -70 1 -128C0 -84 -2 -44 0 0Z" fill="{c-}"/></g></g>
<circle cx="0" cy="-292" r="12" fill="{c--}"/><circle cx="-1" cy="-293" r="8" fill="{c2}"/>
""", shadow=1, c="#F1F2FA", c2="coral", desc="shamol generatori")

prop("power-line", 400, 350, """
<path d="M-200 -240C-150 -218 -120 -214 -92 -222M92 -222C120 -214 150 -218 200 -240M-200 -300C-140 -274 -100 -268 -66 -276M66 -276C100 -268 140 -274 200 -300M-92 -222C-50 -210 50 -210 92 -222" stroke="{c2}" stroke-width="3" fill="none"/>
<path d="M-46 -6L22 -110M46 -6L-22 -110M-24 -110L16 -170M24 -110L-16 -170M-16 -170L12 -240M16 -170L-12 -240M-12 -240L10 -296M12 -240L-10 -296" stroke="{c-}" stroke-width="4"/>
<path d="M-24 -110H24M-16 -170H16" stroke="{c-}" stroke-width="5"/>
<path d="M-14 -262L-96 -240H96L14 -262M-10 -314L-70 -294H70L10 -314" stroke="{c}" stroke-width="6" stroke-linejoin="round" fill="none"/>
<path d="M-48 -4L-14 -200L-10 -314L0 -346L10 -314L14 -200L48 -4" stroke="{c}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<path d="M-92 -238V-222M92 -238V-222M-66 -292V-276M66 -292V-276" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>
<rect x="-60" y="-8" width="26" height="8" rx="3" fill="#A9A9BD"/><rect x="34" y="-8" width="26" height="8" rx="3" fill="#A9A9BD"/>
""", shadow=1, c="#7C7AA3", c2="#4A4763", c3="coral", desc="elektr uzatish liniyasi ustuni, simlari ikki chetga chiqadi")

prop("engine", 176, 132, """
<path d="M-44 -20H56L44 -4C42 -1 40 0 36 0H-24C-30 0 -34 -2 -36 -6Z" fill="{c--}"/>
<rect x="-52" y="-72" width="116" height="54" rx="6" fill="{c}"/><path d="M50 -72H58C62 -72 64 -70 64 -66V-24C64 -20 62 -18 58 -18H50Z" fill="{c-}"/>
<path d="M-32 -56V-32M-16 -56V-32" stroke="{c-}" stroke-width="7" stroke-linecap="round"/>
<path d="M-24 -78C-24 -52 0 -44 26 -44H78M4 -78C4 -62 14 -52 30 -52M30 -78C30 -64 36 -56 48 -52M54 -78C54 -68 58 -58 66 -52" stroke="{c3-}" stroke-width="10" stroke-linecap="round" fill="none"/>
<path d="M-18 -78C-16 -58 4 -47 26 -47H80" stroke="{c3}" stroke-width="5" stroke-linecap="round" fill="none"/><rect x="76" y="-54" width="10" height="20" rx="3" fill="{c3-}"/>
<rect x="-46" y="-94" width="112" height="22" rx="4" fill="{c-}"/><path d="M-36 -83H60" stroke="{c--}" stroke-width="6" stroke-linecap="round" stroke-dasharray="0.1 16"/>
<rect x="-42" y="-120" width="104" height="28" rx="9" fill="{c2}"/><path d="M-42 -100H62C61 -95 58 -92 53 -92H-33C-38 -92 -41 -95 -42 -100Z" fill="{c2-}"/>
<path d="M-18 -112H46M-18 -104H46" stroke="{c2+}" stroke-width="4" stroke-linecap="round"/><rect x="-36" y="-130" width="18" height="12" rx="4" fill="#35314F"/>
<path d="M-83 -30V-86" stroke="#35314F" stroke-width="5"/><path d="M-47 -30L-57 -86" stroke="#35314F" stroke-width="5"/>
<circle cx="-65" cy="-28" r="21" fill="#35314F"/><circle cx="-65" cy="-28" r="16" fill="{c-}"/><circle cx="-65" cy="-28" r="6" fill="{c++}"/>
<circle cx="-70" cy="-86" r="15" fill="#35314F"/><circle cx="-70" cy="-86" r="10" fill="{c-}"/><circle cx="-70" cy="-86" r="4" fill="{c++}"/>
<circle cx="28" cy="-29" r="3" fill="{c--}"/><circle cx="44" cy="-29" r="3" fill="{c--}"/>
""", c="silver", c2="red", c3="tan", desc="avtomobil dvigateli")

# --- tugma, o'lchov asboblari ---------------------------------------------------------------------------------

prop("switch-on", 72, 100, """
<rect x="-36" y="-100" width="72" height="100" rx="12" fill="{c-}"/><rect x="-36" y="-100" width="69" height="97" rx="12" fill="{c}"/>
<circle cx="-1" cy="-91" r="3" fill="{c--}"/><circle cx="-1" cy="-11" r="3" fill="{c--}"/>
<rect x="-20" y="-82" width="38" height="62" rx="19" fill="{c2-}"/><rect x="-18" y="-80" width="36" height="60" rx="18" fill="{c2}"/>
<path d="M-11 -34C-9 -29 -5 -26 0 -26" stroke="{c2+}" stroke-width="4" stroke-linecap="round" fill="none"/>
<circle cx="0" cy="-61" r="16" fill="{c2--}" opacity=".5"/><circle cx="0" cy="-63" r="16" fill="#FFFFFF"/><path d="M6 -78A16 16 0 0 1 0 -47C8 -54 11 -68 6 -78Z" fill="#E4E2F0"/>
""", c="ivory", c2="green", desc="yoqilgan kalit (tepada, yashil)")

prop("switch-off", 72, 100, """
<rect x="-36" y="-100" width="72" height="100" rx="12" fill="{c-}"/><rect x="-36" y="-100" width="69" height="97" rx="12" fill="{c}"/>
<circle cx="-1" cy="-91" r="3" fill="{c--}"/><circle cx="-1" cy="-11" r="3" fill="{c--}"/>
<rect x="-20" y="-82" width="38" height="62" rx="19" fill="{c2-}"/><rect x="-18" y="-80" width="36" height="60" rx="18" fill="{c2}"/>
<path d="M-11 -66C-9 -71 -5 -74 0 -74" stroke="{c2+}" stroke-width="4" stroke-linecap="round" fill="none"/>
<circle cx="0" cy="-36" r="16" fill="{c2--}" opacity=".5"/><circle cx="0" cy="-38" r="16" fill="#FFFFFF"/><path d="M6 -53A16 16 0 0 1 0 -22C8 -29 11 -43 6 -53Z" fill="#E4E2F0"/>
""", c="ivory", c2="grey", desc="o'chirilgan kalit (pastda, kulrang)")

prop("button", 104, 74, """
<path d="M-52 -26V-14C-52 4 52 4 52 -14V-26Z" fill="{c2-}"/><path d="M20 -26H52V-14C52 -6 38 -2 20 -1Z" fill="{c2--}"/>
<ellipse cx="0" cy="-26" rx="52" ry="17" fill="{c2}"/><ellipse cx="0" cy="-27" rx="40" ry="12" fill="{c2--}"/>
<path d="M-34 -30V-46C-34 -66 -20 -74 0 -74C20 -74 34 -66 34 -46V-30C34 -20 -34 -20 -34 -30Z" fill="{c}"/>
<path d="M12 -73C26 -70 34 -62 34 -46V-30C34 -24 18 -22 2 -22C20 -32 24 -56 12 -73Z" fill="{c-}"/>
<ellipse cx="-14" cy="-60" rx="10" ry="6" fill="{c++}" opacity=".85" transform="rotate(-24 -14 -60)"/>
""", c="red", c2="silver", desc="katta qizil tugma")

prop("control-panel", 230, 150, """
<path d="M-92 -62H92L84 0H-84Z" fill="{c--}"/><path d="M-70 -44H70L66 -12H-66Z" fill="{c-}"/><path d="M-50 -34H50M-49 -24H49" stroke="{c--}" stroke-width="4" stroke-linecap="round"/>
<path d="M-86 -150H86C90 -150 92 -148 93 -145L100 -104H-100L-93 -145C-92 -148 -90 -150 -86 -150Z" fill="{c-}"/>
<rect x="-80" y="-143" width="72" height="34" rx="4" fill="#35314F"/><path d="M-74 -122H-60L-54 -134L-44 -114L-37 -122H-14" stroke="#7FE0A8" stroke-width="3" stroke-linejoin="round" fill="none"/>
<rect x="4" y="-143" width="36" height="34" rx="4" fill="#35314F"/><path d="M12 -114V-126M22 -114V-136M32 -114V-121" stroke="{c2}" stroke-width="6"/>
<circle cx="64" cy="-126" r="16" fill="#FFFFFF"/><path d="M53 -122A12 12 0 0 1 75 -122" stroke="#46AB79" stroke-width="4" fill="none"/><path d="M64 -120L71 -130" stroke="#E8596A" stroke-width="3" stroke-linecap="round"/>
<path d="M-100 -104H100L115 -64H-115Z" fill="{c}"/><path d="M-115 -64H115V-58C115 -55 113 -52 109 -52H-109C-113 -52 -115 -55 -115 -58Z" fill="{c-}"/>
<g stroke-linecap="round"><path d="M-84 -93H-44M-88 -76H-46" stroke="#E8596A" stroke-width="10" stroke-dasharray="0.1 19.500"/><path d="M-65 -93H-64.900M-68 -76H-67.900" stroke="#FFD25E" stroke-width="10"/>
<path d="M-24 -96L-26 -72M-4 -96V-72M16 -96L18 -72" stroke="{c--}" stroke-width="4"/><path d="M-28 -88H-22M-8 -78H0M14 -92H20" stroke="{c2}" stroke-width="8"/>
<path d="M48 -78L42 -100M78 -78L86 -100" stroke="#6B6890" stroke-width="6"/></g>
<ellipse cx="48" cy="-76" rx="10" ry="5" fill="{c--}"/><ellipse cx="78" cy="-76" rx="10" ry="5" fill="{c--}"/><circle cx="42" cy="-104" r="8" fill="#E8596A"/><circle cx="86" cy="-104" r="8" fill="#46AB79"/>
""", shadow=1, c="#A9B3D6", c2="amber", desc="boshqaruv pulti: ekranlar, tugmalar, richaglar")

prop("scales", 170, 156, """
<path d="M-36 -8C-36 -18 -14 -20 -8 -28H8C14 -20 36 -18 36 -8V-4C36 -1 34 0 31 0H-31C-34 0 -36 -1 -36 -4Z" fill="{c}"/><path d="M4 -28H8C14 -20 36 -18 36 -8V-4C36 -1 34 0 31 0H12C22 -10 6 -16 4 -28Z" fill="{c-}"/>
<path d="M-5 -140H5L7 -26H-7Z" fill="{c}"/><path d="M1 -140H5L7 -26H2Z" fill="{c-}"/>
<path d="M-58 -124L-80 -64M-58 -124L-36 -64M58 -124L36 -64M58 -124L80 -64" stroke="{c--}" stroke-width="2"/>
<path d="M-60 -124C-40 -126 -30 -138 0 -138C30 -138 40 -126 60 -124" stroke="{c}" stroke-width="8" stroke-linecap="round" fill="none"/>
<circle cx="-59" cy="-124" r="6" fill="{c-}"/><circle cx="59" cy="-124" r="6" fill="{c-}"/><circle cx="0" cy="-146" r="10" fill="{c}"/><circle cx="-3" cy="-149" r="3" fill="{c++}"/>
<path d="M-85 -66H-31C-33 -52 -44 -46 -58 -46C-72 -46 -83 -52 -85 -66Z" fill="{c}"/><path d="M-52 -66H-31C-33 -52 -44 -46 -58 -46C-52 -50 -50 -58 -52 -66Z" fill="{c-}"/>
<path d="M31 -66H85C83 -52 72 -46 58 -46C44 -46 33 -52 31 -66Z" fill="{c}"/><path d="M64 -66H85C83 -52 72 -46 58 -46C64 -50 66 -58 64 -66Z" fill="{c-}"/>
<path d="M-85 -66H-31M31 -66H85" stroke="{c+}" stroke-width="4" stroke-linecap="round"/>
""", c="gold", desc="muvozanatdagi tarozi; pallalar usti (-58,-66) va (58,-66)")

prop("scales-tilted", 170, 156, """
<path d="M-36 -8C-36 -18 -14 -20 -8 -28H8C14 -20 36 -18 36 -8V-4C36 -1 34 0 31 0H-31C-34 0 -36 -1 -36 -4Z" fill="{c}"/><path d="M4 -28H8C14 -20 36 -18 36 -8V-4C36 -1 34 0 31 0H12C22 -10 6 -16 4 -28Z" fill="{c-}"/>
<path d="M-5 -140H5L7 -26H-7Z" fill="{c}"/><path d="M1 -140H5L7 -26H2Z" fill="{c-}"/>
<path d="M-54 -104L-76 -44M-54 -104L-32 -44M58 -144L36 -90M58 -144L80 -90" stroke="{c--}" stroke-width="2"/>
<path d="M-55 -104C-38 -112 -28 -130 0 -138C28 -146 42 -140 59 -144" stroke="{c}" stroke-width="8" stroke-linecap="round" fill="none"/>
<circle cx="-54" cy="-104" r="6" fill="{c-}"/><circle cx="58" cy="-144" r="6" fill="{c-}"/><circle cx="0" cy="-144" r="10" fill="{c}"/><circle cx="-3" cy="-147" r="3" fill="{c++}"/>
<path d="M-70 -44L-65 -66H-43L-38 -44Z" fill="{c2}"/><path d="M-50 -66H-43L-38 -44H-48Z" fill="{c2-}"/><path d="M-59 -66C-61 -76 -47 -76 -49 -66" stroke="{c2}" stroke-width="4" fill="none"/>
<path d="M-81 -46H-27C-29 -32 -40 -26 -54 -26C-68 -26 -79 -32 -81 -46Z" fill="{c}"/><path d="M-48 -46H-27C-29 -32 -40 -26 -54 -26C-48 -30 -46 -38 -48 -46Z" fill="{c-}"/>
<path d="M31 -92H85C83 -78 72 -72 58 -72C44 -72 33 -78 31 -92Z" fill="{c}"/><path d="M64 -92H85C83 -78 72 -72 58 -72C64 -76 66 -84 64 -92Z" fill="{c-}"/>
<path d="M-81 -46H-27M31 -92H85" stroke="{c+}" stroke-width="4" stroke-linecap="round"/>
""", c="gold", c2="charcoal", desc="og'gan tarozi: chapda og'ir tosh; o'ng palla usti (58,-92)")

prop("kitchen-scale", 104, 98, """
<path d="M-52 -98H52C48 -80 32 -72 16 -70H-16C-32 -72 -48 -80 -52 -98Z" fill="{c2}"/><path d="M18 -98H52C48 -80 32 -72 16 -70H4C16 -78 20 -88 18 -98Z" fill="{c2-}"/><path d="M-52 -98H52L51 -93H-51Z" fill="{c2++}"/>
<rect x="-12" y="-72" width="24" height="10" fill="#8B8AA6"/>
<path d="M-26 -64H26C31 -64 34 -61 35 -57L42 -8C43 -3 40 0 35 0H-35C-40 0 -43 -3 -42 -8L-35 -57C-34 -61 -31 -64 -26 -64Z" fill="{c}"/>
<path d="M20 -64H26C31 -64 34 -61 35 -57L42 -8C43 -3 40 0 35 0H22C30 -20 28 -46 20 -64Z" fill="{c-}"/>
<circle cx="0" cy="-32" r="24" fill="{c--}"/><circle cx="0" cy="-32" r="21" fill="#FFFFFF"/>
<circle cx="0" cy="-32" r="16" fill="none" stroke="#8B8AA6" stroke-width="5" stroke-dasharray="2 6.370"/>
<path d="M0 -32L9 -44" stroke="#E8596A" stroke-width="4" stroke-linecap="round"/><circle cx="0" cy="-32" r="4" fill="#35314F"/>
""", c="mint", c2="silver", desc="oshxona tarozisi; idish usti y=-98")

prop("thermometer-hot", 58, 130, """
<rect x="-21" y="-130" width="30" height="106" rx="15" fill="{c-}"/><circle cx="-6" cy="-24" r="24" fill="{c-}"/>
<rect x="-21" y="-130" width="27" height="106" rx="13" fill="{c}"/><circle cx="-7" cy="-24" r="22" fill="{c}"/>
<circle cx="-6" cy="-24" r="16" fill="{c2}"/><rect x="-12" y="-114" width="12" height="86" rx="6" fill="{c2}"/><path d="M-3 -112C-1 -112 0 -110 0 -108V-39A16 16 0 0 1 -2 -9C4 -20 4 -30 -3 -38Z" fill="{c2-}"/>
<circle cx="-12" cy="-29" r="4" fill="#FFFFFF" opacity=".75"/>
<path d="M15 -112H27M15 -98H22M15 -84H27M15 -70H22M15 -56H27" stroke="{c3}" stroke-width="4" stroke-linecap="round"/>
""", c="white", c2="red", c3="grey", desc="issiq: ustun tepada, qizil")

prop("thermometer-cold", 58, 130, """
<rect x="-21" y="-130" width="30" height="106" rx="15" fill="{c-}"/><circle cx="-6" cy="-24" r="24" fill="{c-}"/>
<rect x="-21" y="-130" width="27" height="106" rx="13" fill="{c}"/><circle cx="-7" cy="-24" r="22" fill="{c}"/>
<rect x="-12" y="-114" width="12" height="86" rx="6" fill="#E8ECF8"/>
<circle cx="-6" cy="-24" r="16" fill="{c2}"/><rect x="-12" y="-56" width="12" height="30" fill="{c2}"/><path d="M-3 -56H0V-39A16 16 0 0 1 -2 -9C4 -20 4 -30 -3 -38Z" fill="{c2-}"/>
<circle cx="-12" cy="-29" r="4" fill="#FFFFFF" opacity=".75"/>
<path d="M15 -112H27M15 -98H22M15 -84H27M15 -70H22M15 -56H27" stroke="{c3}" stroke-width="4" stroke-linecap="round"/>
""", c="white", c2="blue", c3="grey", desc="sovuq: ustun pastda, ko'k")

prop("gauge", 100, 112, """
<rect x="-10" y="-18" width="20" height="18" rx="3" fill="{c--}"/><path d="M-14 -8H14" stroke="{c-}" stroke-width="6" stroke-linecap="round"/>
<circle cx="0" cy="-62" r="50" fill="{c--}"/><circle cx="-1" cy="-63" r="47" fill="{c}"/><circle cx="0" cy="-62" r="40" fill="#FFFFFF"/>
<g fill="none" stroke-width="10"><path d="M-22 -42A30 30 0 0 1 -18 -86" stroke="#46AB79"/><path d="M-18 -86A30 30 0 0 1 15 -88" stroke="#FFD25E"/><path d="M15 -88A30 30 0 0 1 22 -42" stroke="#E8596A"/></g>
<path d="M-3 -65L16 -76L2 -58Z" fill="#35314F" stroke="#35314F" stroke-width="3" stroke-linejoin="round"/><circle cx="0" cy="-62" r="7" fill="#35314F"/>
<path d="M-9 -38H9" stroke="#A9A9BD" stroke-width="5" stroke-linecap="round"/>
<path d="M-38 -88A46 46 0 0 1 -18 -104" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="charcoal", desc="bosim o'lchagich, ko'rsatkichi qizil tomonda")

prop("telescope-big", 220, 240, """
<path d="M-4 -128L-60 -5M4 -128L62 -5M0 -128V-8" stroke="{c2}" stroke-width="10" stroke-linecap="round"/><path d="M4 -128L62 -5" stroke="{c2-}" stroke-width="10" stroke-linecap="round"/>
<path d="M-32 -66H34" stroke="{c2-}" stroke-width="5"/>
<path d="M-14 -138H14L10 -112H-10Z" fill="#6B6890"/>
<g transform="rotate(-30 0 -152)">
<rect x="-84" y="-160" width="24" height="16" rx="3" fill="{c--}"/><rect x="-92" y="-165" width="12" height="26" rx="4" fill="#4A4763"/>
<rect x="-64" y="-168" width="54" height="32" rx="4" fill="{c-}"/><rect x="-16" y="-176" width="104" height="48" rx="5" fill="{c}"/>
<path d="M-64 -146H-10V-140C-10 -138 -12 -136 -14 -136H-60C-62 -136 -64 -138 -64 -140Z" fill="{c--}"/><path d="M-16 -142H88V-133C88 -130 86 -128 83 -128H-11C-14 -128 -16 -130 -16 -133Z" fill="{c-}"/>
<rect x="84" y="-182" width="18" height="60" rx="5" fill="#F2B632"/><rect x="-20" y="-178" width="9" height="52" rx="3" fill="#F2B632"/>
<ellipse cx="103" cy="-152" rx="5" ry="24" fill="#BFE3FA"/>
<rect x="-6" y="-168" width="76" height="6" rx="3" fill="{c+}"/><rect x="-34" y="-186" width="44" height="10" rx="4" fill="#4A4763"/>
</g>
<circle cx="0" cy="-142" r="11" fill="#4A4763"/><circle cx="0" cy="-142" r="5" fill="#A9A9BD"/>
""", hold=(-74, -112), shadow=1, c="blue", c2="wood", desc="shtativli teleskop, o'ng-tepaga qaragan; okulyar chapda (-80,-106)")

# --- pul va savdo ---------------------------------------------------------------------------------------------

prop("money", 104, 56, """
<rect x="-52" y="-56" width="104" height="56" rx="6" fill="{c}"/><path d="M36 -56H46C49 -56 52 -53 52 -50V-6C52 -3 49 0 46 0H16C30 -14 40 -34 36 -56Z" fill="{c-}"/>
<path d="M-36 -49H36C36 -44 40 -40 45 -40V-16C40 -16 36 -12 36 -7H-36C-36 -12 -40 -16 -45 -16V-40C-40 -40 -36 -44 -36 -49Z" fill="none" stroke="{c++}" stroke-width="3"/>
<circle cx="0" cy="-28" r="16" fill="{c++}"/><circle cx="0" cy="-33" r="5" fill="{c-}"/><path d="M-10 -18C-9 -26 9 -26 10 -18C5 -13 -5 -13 -10 -18Z" fill="{c-}"/>
<circle cx="-28" cy="-28" r="4" fill="{c++}"/><circle cx="28" cy="-28" r="4" fill="{c++}"/>
""", c="green", desc="qog'oz pul (banknota)")

prop("money-stack", 120, 78, """
<path d="M-60 -44H36V-4C36 -2 35 0 32 0H-56C-59 0 -60 -2 -60 -4Z" fill="{c+}"/><path d="M36 -44L60 -74V-32L36 0Z" fill="{c--}"/>
<path d="M-60 -36H36L59 -65M-60 -28H36L59 -57M-60 -20H36L59 -49M-60 -12H36L59 -41M-60 -5H36" stroke="{c-}" stroke-width="2" fill="none"/>
<path d="M-36 -78H57C60 -78 61 -76 59 -73L39 -46C38 -45 37 -44 35 -44H-57C-60 -44 -61 -46 -59 -49L-40 -76C-39 -77 -38 -78 -36 -78Z" fill="{c}"/>
<path d="M-34 -73H50L32 -49H-51Z" fill="none" stroke="{c++}" stroke-width="2"/>
<ellipse cx="0" cy="-61" rx="16" ry="8" fill="{c++}"/>
<path d="M-6 -78H14L-8 -44H-28Z" fill="{c2}"/><path d="M-28 -44H-8V0H-28Z" fill="{c2-}"/><path d="M-28 -44H-22V0H-28Z" fill="{c2}"/>
""", c="green", c2="cream", desc="bog'langan pul dastasi")

prop("money-bag", 92, 106, """
<path d="M-20 -106C-12 -100 -8 -106 0 -106C8 -106 14 -100 22 -104C22 -96 16 -88 12 -80H-12C-16 -88 -22 -96 -20 -106Z" fill="{c-}"/>
<path d="M-12 -80H12C32 -66 46 -42 46 -22C46 -6 36 0 22 0H-22C-36 0 -46 -6 -46 -22C-46 -42 -32 -66 -12 -80Z" fill="{c}"/>
<path d="M4 -80H12C32 -66 46 -42 46 -22C46 -6 36 0 22 0H4C30 -8 32 -52 4 -80Z" fill="{c-}"/>
<path d="M-14 -70C-24 -60 -31 -48 -34 -36" stroke="{c+}" stroke-width="5" stroke-linecap="round" fill="none"/>
<rect x="-17" y="-85" width="34" height="9" rx="4" fill="{c2}"/><path d="M12 -80C20 -78 22 -70 20 -62M10 -80C14 -74 12 -68 10 -64" stroke="{c2}" stroke-width="4" stroke-linecap="round" fill="none"/>
<circle cx="0" cy="-32" r="20" fill="#D99A22"/><circle cx="-1" cy="-33" r="18" fill="#F8CB55"/><circle cx="-1" cy="-33" r="13" fill="none" stroke="#D99A22" stroke-width="2"/>
<path d="M-1 -42L2 -36L8 -36L3 -32L5 -25L-1 -29L-7 -25L-5 -32L-10 -36L-4 -36Z" fill="#D99A22"/>
""", hold=(0, -80), c="tan", c2="maroon", desc="pul solingan qop")

prop("coin", 50, 50, """
<circle cx="1" cy="-25" r="24" fill="{c--}"/><circle cx="-1" cy="-25" r="24" fill="{c}"/>
<circle cx="-1" cy="-25" r="18" fill="{c-}"/><circle cx="-1" cy="-24" r="17" fill="{c+}"/>
<path d="M-1 -37L3 -29L11 -28L5 -22L7 -14L-1 -18L-9 -14L-7 -22L-13 -28L-5 -29Z" fill="{c-}" stroke="{c-}" stroke-width="2" stroke-linejoin="round"/>
<path d="M-21 -32A21 21 0 0 1 -9 -44" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="gold", desc="tanga")

prop("coins", 116, 66, """
<path d="M-56 -18V-9C-56 3 -10 3 -10 -9V-18Z" fill="{c-}"/><path d="M-24 -18H-10V-9C-10 -4 -16 -1 -24 0Z" fill="{c--}"/><ellipse cx="-33" cy="-18" rx="23" ry="9" fill="{c}"/><ellipse cx="-33" cy="-18" rx="16" ry="6" fill="{c+}"/>
<path d="M-50 -31V-24C-50 -13 -6 -13 -6 -24V-31Z" fill="{c-}"/><path d="M-20 -31H-6V-24C-6 -19 -12 -16 -20 -15Z" fill="{c--}"/><ellipse cx="-28" cy="-31" rx="22" ry="9" fill="{c}"/><ellipse cx="-28" cy="-31" rx="15" ry="6" fill="{c+}"/>
<path d="M18 -14V-8C18 3 58 3 58 -8V-14Z" fill="{c-}"/><path d="M46 -14H58V-8C58 -4 53 -1 46 0Z" fill="{c--}"/><ellipse cx="38" cy="-14" rx="20" ry="8" fill="{c}"/><ellipse cx="38" cy="-14" rx="13" ry="5" fill="{c+}"/>
<g transform="rotate(14 10 -30)"><circle cx="13" cy="-34" r="28" fill="{c--}"/><circle cx="9" cy="-34" r="28" fill="{c}"/><circle cx="9" cy="-34" r="21" fill="{c-}"/><circle cx="9" cy="-33" r="20" fill="{c+}"/>
<path d="M9 -47L13 -38L22 -37L16 -31L18 -22L9 -26L0 -22L2 -31L-4 -37L5 -38Z" fill="{c-}" stroke="{c-}" stroke-width="2" stroke-linejoin="round"/>
<path d="M-15 -40A25 25 0 0 1 0 -57" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/></g>
""", c="gold", desc="sochilgan tangalar")

prop("coin-stack", 60, 96, """
<path d="M-28 -12V-7C-28 2 24 2 24 -7V-12Z" fill="{c-}"/><path d="M9 -12H24V-7C24 -3 18 -1 9 -1Z" fill="{c--}"/>
<path d="M-24 -23V-15C-24 -6 28 -6 28 -15V-23Z" fill="{c}"/><path d="M13 -23H28V-15C28 -11 22 -9 13 -9Z" fill="{c-}"/>
<path d="M-28 -34V-26C-28 -17 24 -17 24 -26V-34Z" fill="{c-}"/><path d="M9 -34H24V-26C24 -22 18 -20 9 -20Z" fill="{c--}"/>
<path d="M-26 -45V-37C-26 -28 26 -28 26 -37V-45Z" fill="{c}"/><path d="M11 -45H26V-37C26 -33 20 -31 11 -31Z" fill="{c-}"/>
<path d="M-22 -56V-48C-22 -39 30 -39 30 -48V-56Z" fill="{c-}"/><path d="M15 -56H30V-48C30 -44 24 -42 15 -42Z" fill="{c--}"/>
<path d="M-26 -67V-59C-26 -50 26 -50 26 -59V-67Z" fill="{c}"/><path d="M11 -67H26V-59C26 -55 20 -53 11 -53Z" fill="{c-}"/>
<path d="M-29 -78V-70C-29 -61 23 -61 23 -70V-78Z" fill="{c-}"/><path d="M8 -78H23V-70C23 -66 17 -64 8 -64Z" fill="{c--}"/>
<path d="M-25 -86V-80C-25 -71 27 -71 27 -80V-86Z" fill="{c}"/><path d="M12 -86H27V-80C27 -76 21 -74 12 -74Z" fill="{c-}"/>
<ellipse cx="1" cy="-86" rx="26" ry="10" fill="{c+}"/><ellipse cx="1" cy="-86" rx="18" ry="6" fill="{c-}"/><ellipse cx="1" cy="-85" rx="17" ry="5" fill="{c}"/>
""", c="gold", desc="tangalar ustuni")

prop("wallet", 96, 78, """
<path d="M-34 -78L30 -70L26 -40H-38Z" fill="#46AB79"/><path d="M-28 -72L24 -66" stroke="#A3D5B3" stroke-width="3"/><path d="M-26 -70L40 -74L42 -40H-26Z" fill="#6CC495"/><path d="M-20 -65L35 -68" stroke="#C8ECD8" stroke-width="3"/>
<rect x="-46" y="-60" width="90" height="60" rx="10" fill="{c}"/><path d="M-46 -14H44V-10C44 -4 40 0 34 0H-36C-42 0 -46 -4 -46 -10Z" fill="{c-}"/>
<path d="M-46 -50C-46 -56 -42 -60 -36 -60H34C40 -60 44 -56 44 -50Z" fill="{c+}"/>
<path d="M-40 -44H20M-40 -6H36" stroke="{c++}" stroke-width="2" stroke-dasharray="5 4" opacity=".8"/>
<path d="M48 -40H24C16 -40 12 -34 12 -28C12 -22 16 -16 24 -16H48Z" fill="{c-}"/><path d="M48 -40H24C16 -40 12 -34 12 -28L48 -30Z" fill="{c}"/><path d="M48 -40H24C16 -40 12 -34 12 -28C12 -22 16 -16 24 -16H48" stroke="{c--}" stroke-width="2" fill="none"/>
<circle cx="26" cy="-28" r="6" fill="#F2B632"/><circle cx="24" cy="-30" r="2" fill="#FFF1D6"/>
""", c="brown", desc="puli bor hamyon")

prop("wallet-empty", 112, 104, """
<path d="M-54 -50C-54 -62 -48 -66 -40 -66H40C48 -66 54 -62 54 -50V-14H-54Z" fill="{c-}"/>
<path d="M-48 -48C-46 -58 -42 -60 -36 -60H36C42 -60 46 -58 48 -48L44 -24H-44Z" fill="{c--}"/><path d="M-40 -46C-38 -52 -34 -54 -30 -54H30C34 -54 38 -52 40 -46L38 -28H-38Z" fill="#35263F"/>
<path d="M-54 -50C-30 -30 30 -30 54 -50V-10C54 -4 50 0 44 0H-44C-50 0 -54 -4 -54 -10Z" fill="{c}"/><path d="M38 -40C44 -43 50 -46 54 -50V-10C54 -4 50 0 44 0H30C38 -10 40 -26 38 -40Z" fill="{c-}"/>
<path d="M-48 -39C-26 -24 26 -24 48 -39M-46 -6H44" stroke="{c++}" stroke-width="2" stroke-dasharray="5 4" fill="none" opacity=".8"/>
<path d="M-6 -48C-20 -56 -8 -68 4 -72" stroke="#A9A9BD" stroke-width="3" stroke-dasharray="1 7" stroke-linecap="round" fill="none"/>
<path d="M14 -84C6 -102 -6 -98 -2 -88C0 -83 8 -80 14 -84ZM14 -84C22 -102 34 -98 30 -88C28 -83 20 -80 14 -84Z" fill="{c2}"/><path d="M14 -83C8 -80 4 -72 9 -72C12 -72 14 -77 14 -83ZM14 -83C20 -80 24 -72 19 -72C16 -72 14 -77 14 -83Z" fill="{c2-}"/><path d="M14 -90V-76" stroke="#6B6890" stroke-width="4" stroke-linecap="round"/>
""", c="brown", c2="#D9D3EE", desc="bo'sh hamyon, ichidan kuya uchib chiqyapti")

prop("purse", 90, 84, """
<path d="M-30 -58C-42 -48 -45 -34 -45 -24C-45 -6 -30 0 0 0C30 0 45 -6 45 -24C45 -34 42 -48 30 -58Z" fill="{c}"/>
<path d="M16 -58H30C42 -48 45 -34 45 -24C45 -6 30 0 4 0C30 -10 32 -38 16 -58Z" fill="{c-}"/>
<path d="M-16 -54C-20 -42 -21 -32 -20 -24M2 -54V-26M18 -54C22 -44 23 -36 22 -28" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".6"/>
<path d="M-34 -50C-32 -72 32 -72 34 -50" stroke="{c2-}" stroke-width="9" stroke-linecap="round" fill="none"/><path d="M-34 -52C-32 -73 32 -73 34 -52" stroke="{c2}" stroke-width="6" stroke-linecap="round" fill="none"/>
<circle cx="-7" cy="-74" r="8" fill="{c2}"/><circle cx="8" cy="-75" r="8" fill="{c2-}"/><circle cx="-9" cy="-77" r="3" fill="{c2++}"/>
<path d="M-36 -30C-36 -22 -33 -16 -28 -12" stroke="{c+}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", c="magenta", c2="gold", desc="tanga hamyoncha")

prop("credit-card", 98, 62, """
<rect x="-49" y="-62" width="98" height="62" rx="8" fill="{c}"/>
<path d="M14 -62H41C46 -62 49 -59 49 -54V-8C49 -3 46 0 41 0H-20C10 -10 26 -32 14 -62Z" fill="{c-}"/>
<path d="M-49 -54C-49 -59 -46 -62 -41 -62H-8C-20 -50 -34 -44 -49 -42Z" fill="{c+}" opacity=".7"/>
<rect x="-39" y="-44" width="20" height="15" rx="3" fill="{c2}"/><path d="M-39 -36.500H-19M-29 -44V-29" stroke="{c2--}" stroke-width="1.500"/>
<path d="M-12 -42A8 8 0 0 1 -12 -31M-7 -45A13 13 0 0 1 -7 -28" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" fill="none"/>
<path d="M-38 -19H36" stroke="#FFFFFF" stroke-width="4" stroke-dasharray="4 2 4 2 4 6"/><path d="M-38 -9H-10" stroke="{c++}" stroke-width="4" stroke-linecap="round"/>
<circle cx="35" cy="-48" r="7" fill="#FFFFFF" opacity=".55"/>
""", c="blue", c2="gold", desc="bank kartasi")

prop("piggy-bank", 128, 116, """
<path d="M-48 -56C-60 -58 -62 -48 -56 -46C-52 -45 -52 -52 -58 -52" stroke="{c-}" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M-18 -20H0V-3C0 -1 -1 0 -3 0H-13C-15 0 -16 -1 -16 -3ZM22 -20H38V-3C38 -1 37 0 35 0H25C23 0 22 -1 22 -3Z" fill="{c--}"/>
<circle cx="-4" cy="-102" r="14" fill="#D99A22"/><circle cx="-5" cy="-102" r="13" fill="#F8CB55"/><circle cx="-5" cy="-102" r="8" fill="none" stroke="#D99A22" stroke-width="2"/>
<path d="M-50 -48C-50 -76 -26 -90 2 -90C24 -90 40 -80 46 -66C48 -62 52 -60 58 -60C62 -60 64 -58 64 -54V-42C64 -38 62 -36 58 -36C50 -34 44 -26 34 -20L30 -14H-30C-42 -20 -50 -32 -50 -48Z" fill="{c}"/>
<path d="M-50 -46C-40 -26 26 -22 62 -38C61 -36 60 -36 58 -36C50 -34 44 -26 34 -20L30 -14H-30C-42 -20 -50 -30 -50 -46Z" fill="{c-}"/>
<path d="M-36 -18H-16V-3C-16 -1 -17 0 -19 0H-31C-33 0 -34 -1 -34 -3ZM8 -18H28L26 -3C26 -1 25 0 23 0H12C10 0 9 -1 9 -3Z" fill="{c-}"/>
<rect x="-20" y="-93" width="32" height="6" rx="3" fill="{c--}"/>
<path d="M16 -84C16 -96 24 -102 34 -102C36 -92 36 -84 28 -78Z" fill="{c--}"/><path d="M19 -84C20 -92 25 -96 31 -97C32 -90 31 -84 27 -80Z" fill="{c+}"/>
<ellipse cx="60" cy="-48" rx="5" ry="11" fill="{c--}"/><circle cx="34" cy="-64" r="4" fill="#35314F"/><path d="M36 -42C40 -38 46 -38 50 -41" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-38 -60C-34 -70 -26 -76 -18 -78" stroke="{c++}" stroke-width="6" stroke-linecap="round" fill="none"/>
""", c="pink", desc="cho'chqacha-kopilka, o'ngga qaragan, tanga tushyapti")

prop("broken-piggy-bank", 160, 84, """
<ellipse cx="0" cy="-5" rx="78" ry="5" fill="#2B1F5C" opacity=".12"/>
<path d="M-50 -46L-36 -34L-26 -48L-12 -32L4 -46L16 -34L28 -46L30 -20C24 -8 14 -4 2 -4H-26C-42 -4 -52 -22 -50 -46Z" fill="{c--}"/>
<circle cx="-26" cy="-36" r="12" fill="#D99A22"/><circle cx="-27" cy="-37" r="11" fill="#F8CB55"/><circle cx="-6" cy="-42" r="12" fill="#D99A22"/><circle cx="-7" cy="-43" r="11" fill="#F8CB55"/><circle cx="12" cy="-36" r="12" fill="#D99A22"/><circle cx="11" cy="-37" r="11" fill="#F8CB55"/><circle cx="-7" cy="-43" r="6" fill="none" stroke="#D99A22" stroke-width="2"/>
<path d="M-52 -50L-42 -30L-32 -40L-22 -22L-6 -36L8 -22L20 -34L30 -24C28 -10 16 -3 2 -3H-26C-44 -3 -54 -24 -52 -50Z" fill="{c}"/><path d="M-47 -24C-30 -12 10 -10 28 -20C24 -8 14 -3 2 -3H-26C-36 -3 -44 -12 -47 -24Z" fill="{c-}"/>
<g transform="rotate(16 52 -30)"><path d="M32 -54L40 -48L46 -58C60 -58 68 -48 70 -40C78 -40 80 -38 80 -32V-24C80 -20 78 -18 72 -18C64 -10 52 -8 42 -8L46 -20L34 -26L42 -38Z" fill="{c}"/><path d="M80 -26V-24C80 -20 78 -18 72 -18C64 -10 52 -8 42 -8L45 -16C58 -16 70 -20 80 -26Z" fill="{c-}"/><path d="M42 -50C40 -62 46 -70 56 -70C60 -62 58 -54 54 -50Z" fill="{c--}"/><ellipse cx="77" cy="-29" rx="4" ry="8" fill="{c--}"/><path d="M53 -41L60 -34M60 -41L53 -34" stroke="#35314F" stroke-width="3" stroke-linecap="round"/></g>
<path d="M-78 -4L-70 -20L-58 -4ZM-70 -34L-58 -38L-62 -24Z" fill="{c}"/><path d="M-70 -20L-58 -4H-68Z" fill="{c-}"/><path d="M-14 -66L-2 -74L2 -60ZM18 -62L30 -66L26 -54Z" fill="{c+}"/>
<ellipse cx="32" cy="-4" rx="11" ry="4" fill="#D99A22"/><ellipse cx="32" cy="-6" rx="11" ry="4" fill="#F8CB55"/><ellipse cx="-48" cy="-3" rx="10" ry="3" fill="#D99A22"/><ellipse cx="-48" cy="-5" rx="10" ry="3" fill="#F8CB55"/>
""", c="pink", desc="singan kopilka, parchalar va tangalar")

prop("price-tag", 66, 104, """
<path d="M0 -72C-14 -88 -8 -102 4 -102C16 -102 14 -86 0 -72" stroke="#8B8AA6" stroke-width="3" fill="none"/>
<path d="M-12 -84H12C15 -84 17 -83 19 -81L31 -66C32 -64 33 -62 33 -60V-8C33 -3 30 0 25 0H-25C-30 0 -33 -3 -33 -8V-60C-33 -62 -32 -64 -31 -66L-19 -81C-17 -83 -15 -84 -12 -84Z" fill="{c}"/>
<path d="M12 -84C15 -84 17 -83 19 -81L31 -66C32 -64 33 -62 33 -60V-8C33 -3 30 0 25 0H14C24 -20 26 -56 12 -84Z" fill="{c-}"/>
<circle cx="0" cy="-70" r="8" fill="{c--}"/><circle cx="0" cy="-70" r="5" fill="#FFFFFF"/>
<circle cx="0" cy="-41" r="13" fill="#FFFFFF"/><circle cx="0" cy="-41" r="8" fill="none" stroke="{c--}" stroke-width="3"/>
<path d="M-18 -19H18M-10 -10H10" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>
""", hold=(4, -100), c="amber", desc="narx yorlig'i, ipi bilan")

prop("sale-tag", 84, 104, """
<g transform="rotate(14 0 -52)"><path d="M0 -76C-14 -90 -10 -106 0 -106C12 -106 12 -90 0 -76" stroke="#8B8AA6" stroke-width="3" fill="none"/>
<path d="M-12 -88H12C15 -88 17 -87 19 -85L31 -70C32 -68 33 -66 33 -64V-14C33 -9 30 -6 25 -6H-25C-30 -6 -33 -9 -33 -14V-64C-33 -66 -32 -68 -31 -70L-19 -85C-17 -87 -15 -88 -12 -88Z" fill="{c}"/>
<path d="M12 -88C15 -88 17 -87 19 -85L31 -70C32 -68 33 -66 33 -64V-14C33 -9 30 -6 25 -6H14C24 -26 26 -60 12 -88Z" fill="{c-}"/>
<circle cx="0" cy="-74" r="8" fill="{c--}"/><circle cx="0" cy="-74" r="5" fill="#FFFFFF"/>
<path d="M12 -54L-12 -18" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/><circle cx="-12" cy="-46" r="7" fill="none" stroke="#FFFFFF" stroke-width="6"/><circle cx="12" cy="-26" r="7" fill="none" stroke="#FFFFFF" stroke-width="6"/></g>
""", hold=(12, -100), c="red", desc="chegirma yorlig'i (foiz belgisi)")

prop("receipt", 62, 106, """
<path d="M-31 -102L-25 -106L-18 -102L-12 -106L-6 -102L0 -106L6 -102L12 -106L18 -102L25 -106L31 -102V-4L25 0L18 -4L12 0L6 -4L0 0L-6 -4L-12 0L-18 -4L-25 0L-31 -4Z" fill="{c}"/>
<path d="M20 -103L25 -106L31 -102V-4L25 0L20 -3Z" fill="{c-}"/>
<path d="M-12 -92H10" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>
<path d="M-22 -78H-2M-22 -68H-6M-22 -58H-2M-22 -48H-8" stroke="#A9A9BD" stroke-width="4" stroke-linecap="round"/><path d="M11 -78H20M13 -68H20M11 -58H20M14 -48H20" stroke="#6B6890" stroke-width="4" stroke-linecap="round"/>
<path d="M-23 -39H22" stroke="#A9A9BD" stroke-width="2" stroke-dasharray="4 3"/>
<path d="M-22 -30H-8M8 -30H20" stroke="#35314F" stroke-width="6" stroke-linecap="round"/>
<path d="M-22 -14H20" stroke="#35314F" stroke-width="10" stroke-dasharray="2 2 4 2 1 2 3 2"/>
""", c="white", c2="coral", desc="do'kon cheki")

prop("shopping-cart", 176, 160, """
<path d="M-56 -124L-40 -34H62" stroke="{c--}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M-34 -58H56L66 -34" stroke="{c-}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<path d="M-54 -122H84L66 -58H-42Z" fill="{c}" opacity=".35"/>
<path d="M-50 -106H80M-48 -90H76M-45 -74H71M-30 -122L-24 -58M-6 -122L-4 -58M18 -122L16 -58M42 -122L36 -58M64 -122L53 -58" stroke="{c-}" stroke-width="3"/>
<path d="M-54 -122H84L66 -58H-42Z" fill="none" stroke="{c}" stroke-width="6" stroke-linejoin="round"/>
<path d="M-56 -124L-60 -146C-61 -150 -63 -152 -67 -152H-80" stroke="{c--}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M-84 -152H-64" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>
<path d="M-36 -32V-18M56 -32V-18" stroke="{c--}" stroke-width="7"/>
<circle cx="-36" cy="-13" r="13" fill="#35314F"/><circle cx="-36" cy="-13" r="5" fill="#CFD2E0"/><circle cx="56" cy="-13" r="13" fill="#35314F"/><circle cx="56" cy="-13" r="5" fill="#CFD2E0"/>
""", hold=(-76, -152), shadow=1, c="#A3A8C6", c2="coral", desc="do'kon aravachasi; tutqichi chapda, savat x -46..78, tubi y=-58")

prop("shopping-bag", 84, 112, """
<path d="M-18 -74V-90C-18 -112 18 -112 18 -90V-74" stroke="{c--}" stroke-width="5" fill="none" transform="translate(4 2)"/>
<path d="M-36 -80H36L42 -5C42 -2 40 0 37 0H-37C-40 0 -42 -2 -42 -5Z" fill="{c}"/><path d="M22 -80H36L42 -5C42 -2 40 0 37 0H26Z" fill="{c-}"/>
<path d="M-36 -80H36L37 -72H-37Z" fill="{c+}"/>
<path d="M-18 -70V-88C-18 -110 18 -110 18 -88V-70" stroke="{c2}" stroke-width="5" stroke-linecap="round" fill="none"/>
<circle cx="-18" cy="-69" r="4" fill="{c--}"/><circle cx="18" cy="-69" r="4" fill="{c--}"/>
<path d="M-3 -20C-20 -32 -19 -48 -9 -48C-6 -48 -4 -46 -3 -43C-2 -46 0 -48 3 -48C13 -48 14 -32 -3 -20Z" fill="{c2}"/>
""", hold=(0, -104), c="pink", c2="white", desc="xarid paketi")

prop("shopping-basket", 128, 108, """
<path d="M-44 -62C-44 -122 44 -122 44 -62" stroke="{c2}" stroke-width="7" stroke-linecap="round" fill="none"/><path d="M-14 -106C-6 -108 6 -108 14 -106" stroke="{c2-}" stroke-width="11" stroke-linecap="round" fill="none"/>
<path d="M-56 -60H56L46 -6C45 -2 43 0 39 0H-39C-43 0 -45 -2 -46 -6Z" fill="{c}"/><path d="M36 -60H56L46 -6C45 -2 43 0 39 0H26Z" fill="{c-}"/>
<path d="M-42 -44L-40 -32M-24 -44L-23 -32M-7 -44V-32M10 -44V-32M26 -44L25 -32M42 -44L40 -32M-38 -22L-36 -11M-22 -22L-21 -11M-7 -22V-11M9 -22V-11M24 -22L23 -11M38 -22L36 -11" stroke="{c--}" stroke-width="6" stroke-linecap="round"/>
<rect x="-64" y="-68" width="128" height="14" rx="7" fill="{c}"/><path d="M30 -68H57C61 -68 64 -65 64 -61C64 -57 61 -54 57 -54H28Z" fill="{c-}"/><path d="M-54 -64H14" stroke="{c++}" stroke-width="3" stroke-linecap="round"/>
<circle cx="-44" cy="-61" r="5" fill="{c2-}"/><circle cx="44" cy="-61" r="5" fill="{c2-}"/>
""", hold=(0, -106), c="red", c2="charcoal", desc="do'kon savati; usti y=-68")

prop("cash-register", 160, 146, """
<path d="M-48 -146L-42 -142L-36 -146L-30 -142L-24 -146L-18 -142V-84H-48Z" fill="#FFFFFF"/><path d="M-41 -132H-25M-41 -122H-29M-41 -112H-25" stroke="#CFD2E0" stroke-width="4" stroke-linecap="round"/>
<rect x="28" y="-116" width="12" height="28" fill="{c--}"/><rect x="0" y="-144" width="68" height="36" rx="7" fill="{c-}"/><rect x="6" y="-138" width="56" height="24" rx="4" fill="#35314F"/><path d="M28 -126H54" stroke="#7FE0A8" stroke-width="8" stroke-dasharray="6 4"/>
<path d="M-56 -96H56C60 -96 63 -94 64 -90L74 -44H-74L-64 -90C-63 -94 -60 -96 -56 -96Z" fill="{c}"/><path d="M50 -96H56C60 -96 63 -94 64 -90L74 -44H58Z" fill="{c-}"/>
<path d="M-54 -98H-12V-90H-54Z" fill="{c--}"/>
<path d="M-46 -78H12M-49 -66H13M-52 -54H14" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" stroke-dasharray="4 12"/>
<rect x="26" y="-83" width="24" height="10" rx="4" fill="#FFD25E"/><rect x="28" y="-69" width="26" height="19" rx="4" fill="#FF8A73"/>
<rect x="-80" y="-46" width="160" height="46" rx="7" fill="{c-}"/><path d="M-80 -46H80V-38H-80Z" fill="{c--}"/><rect x="-70" y="-33" width="140" height="26" rx="4" fill="{c}"/>
<rect x="-18" y="-24" width="36" height="8" rx="4" fill="{c--}"/><circle cx="54" cy="-20" r="4" fill="#F2B632"/>
""", c="teal", desc="kassa apparati (stol ustiga)")

prop("atm", 140, 240, """
<rect x="-70" y="-240" width="140" height="240" rx="12" fill="{c}"/><path d="M54 -240H58C66 -240 70 -235 70 -228V-12C70 -4 66 0 58 0H54Z" fill="{c-}"/>
<path d="M-70 -228C-70 -235 -66 -240 -58 -240H58C66 -240 70 -235 70 -228V-204H-70Z" fill="{c2}"/><circle cx="-44" cy="-222" r="8" fill="#F8CB55"/><path d="M-26 -222H34" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round"/>
<path d="M-58 -192H46V-96H-58Z" fill="{c--}"/><rect x="-50" y="-186" width="68" height="50" rx="4" fill="#33417E"/><path d="M-50 -186H-12L-34 -136H-50Z" fill="#5B8DEF" opacity=".5"/><path d="M-38 -170H4M-38 -158H-8" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>
<rect x="24" y="-184" width="16" height="6" rx="3" fill="#7FE0A8"/><rect x="22" y="-174" width="20" height="6" rx="2" fill="#35314F"/><path d="M27 -172H37V-160H27Z" fill="#5B8DEF"/>
<path d="M-64 -128H52L58 -100H-70Z" fill="{c+}"/><path d="M-70 -100H58V-94H-70Z" fill="{c-}"/>
<path d="M-40 -121H-5M-41 -114H-6M-42 -107H-7" stroke="#6B6890" stroke-width="5" stroke-dasharray="9 4"/><rect x="10" y="-122" width="30" height="16" rx="3" fill="#6B6890"/>
<rect x="-46" y="-82" width="80" height="14" rx="5" fill="#35314F"/><path d="M-36 -75H24V-44C24 -42 23 -41 21 -41H-33C-35 -41 -36 -42 -36 -44Z" fill="#46AB79"/><path d="M-36 -75H24V-68H-36Z" fill="#2F7D5B"/><ellipse cx="-6" cy="-56" rx="9" ry="7" fill="#C8ECD8"/>
<path d="M-54 -22H42" stroke="{c-}" stroke-width="5" stroke-linecap="round"/><rect x="-70" y="-8" width="140" height="8" rx="4" fill="{c--}"/>
""", shadow=1, c="silver", c2="blue", desc="bankomat, pul chiqib turibdi")

prop("bank-building-icon", 360, 270, """
<path d="M-150 -170H150V-40H-150Z" fill="{c-}"/><path d="M-150 -170H150V-150H-150Z" fill="{c--}"/>
<path d="M-30 -40V-116C-30 -140 30 -140 30 -116V-40Z" fill="#6B4A3A"/><path d="M0 -134V-40" stroke="#4F3529" stroke-width="3"/><circle cx="-7" cy="-84" r="4" fill="#F2B632"/><circle cx="7" cy="-84" r="4" fill="#F2B632"/>
<rect x="-94" y="-130" width="32" height="54" rx="4" fill="#9FD3F5"/><rect x="62" y="-130" width="32" height="54" rx="4" fill="#9FD3F5"/><path d="M-78 -130V-76M78 -130V-76M-94 -103H-62M62 -103H94" stroke="#FFFFFF" stroke-width="4"/>
<path d="M-146 -160H-108V-40H-146ZM-56 -160H-34V-40H-56ZM34 -160H56V-40H34ZM108 -160H146V-40H108Z" fill="{c}"/>
<path d="M-118 -160H-108V-40H-118ZM-41 -160H-34V-40H-41ZM49 -160H56V-40H49ZM136 -160H146V-40H136Z" fill="{c-}"/>
<path d="M-152 -164H-102V-152H-152ZM-60 -164H-30V-152H-60ZM30 -164H60V-152H30ZM102 -164H152V-152H102ZM-152 -50H-102V-38H-152ZM-60 -50H-30V-38H-60ZM30 -50H60V-38H30ZM102 -50H152V-38H102Z" fill="{c+}"/>
<rect x="-164" y="-186" width="328" height="24" rx="4" fill="{c}"/><path d="M-164 -170H164V-166C164 -164 162 -162 160 -162H-160C-162 -162 -164 -164 -164 -166Z" fill="{c-}"/>
<path d="M-6 -268C-2 -270 2 -270 6 -268L170 -194C174 -192 173 -184 168 -184H-168C-173 -184 -174 -192 -170 -194Z" fill="{c2}"/><path d="M0 -252L126 -196H-126Z" fill="{c+}"/><path d="M0 -270C2 -270 4 -269 6 -268L170 -194C174 -192 173 -184 168 -184H120L132 -194Z" fill="{c2-}"/>
<circle cx="0" cy="-216" r="17" fill="#D99A22"/><circle cx="-1" cy="-217" r="15" fill="#F8CB55"/><circle cx="-1" cy="-217" r="9" fill="none" stroke="#D99A22" stroke-width="3"/>
<rect x="-160" y="-40" width="320" height="14" rx="3" fill="{c+}"/><rect x="-170" y="-27" width="340" height="14" rx="3" fill="{c}"/><rect x="-180" y="-14" width="360" height="14" rx="3" fill="{c-}"/>
""", shadow=1, c="#EADFCB", c2="periwinkle", desc="ustunli bank binosi")

prop("treasure-chest", 160, 142, """
<path d="M-70 -76L-60 -122C-57 -136 -50 -142 -38 -142H38C50 -142 57 -136 60 -122L70 -76Z" fill="{c2}"/><path d="M38 -142C50 -142 57 -136 60 -122L70 -76H60L50 -120C48 -130 46 -136 38 -142Z" fill="{c2-}"/>
<path d="M-60 -76L-51 -119C-49 -129 -44 -133 -36 -133H36C44 -133 49 -129 51 -119L60 -76Z" fill="{c--}"/><path d="M-51 -119C-49 -129 -44 -133 -36 -133H36C44 -133 49 -129 51 -119Z" fill="{c-}"/>
<path d="M-34 -133L-40 -76M34 -133L40 -76" stroke="{c2-}" stroke-width="10"/>
<path d="M-62 -66C-56 -88 -40 -86 -34 -98C-22 -112 -6 -100 4 -110C18 -118 30 -100 40 -94C52 -90 58 -80 62 -66Z" fill="{c2}"/><path d="M-62 -66C-56 -82 -40 -76 -30 -84C-14 -92 2 -82 16 -90C34 -94 52 -82 62 -66Z" fill="{c2-}"/>
<circle cx="-34" cy="-84" r="11" fill="#FFE08A"/><circle cx="-34" cy="-84" r="6" fill="{c2}"/><circle cx="2" cy="-96" r="11" fill="#FFE08A"/><circle cx="2" cy="-96" r="6" fill="{c2}"/><circle cx="26" cy="-80" r="11" fill="#FFE08A"/><circle cx="26" cy="-80" r="6" fill="{c2}"/>
<path d="M-14 -88L-6 -80L-14 -68L-22 -80Z" fill="#E8596A"/><path d="M44 -90L51 -82L44 -70L37 -82Z" fill="#5BC6E8"/>
<rect x="-70" y="-72" width="140" height="72" rx="8" fill="{c}"/><path d="M-70 -24H70V-8C70 -3 67 0 62 0H-62C-67 0 -70 -3 -70 -8Z" fill="{c-}"/><path d="M-70 -48H70M-70 -24H70" stroke="{c--}" stroke-width="3"/>
<path d="M-56 -72H-38V0H-56ZM38 -72H56V0H38Z" fill="{c2}"/><path d="M-43 -72H-38V0H-43ZM51 -72H56V0H51Z" fill="{c2-}"/><rect x="-74" y="-76" width="148" height="13" rx="5" fill="{c2}"/><path d="M-74 -68H74C74 -65 72 -63 69 -63H-69C-72 -63 -74 -65 -74 -68Z" fill="{c2-}"/>
<rect x="-14" y="-72" width="28" height="32" rx="6" fill="{c2}"/><circle cx="0" cy="-59" r="5" fill="#4F3529"/><path d="M-2 -58H2L4 -47H-4Z" fill="#4F3529"/>
""", shadow=1, c="brown", c2="gold", desc="oltin to'la ochiq sandiq")

prop("gold-bar", 112, 54, """
<path d="M-34 -54H50L38 -42H-46Z" fill="{c++}"/><path d="M-34 -54H50C53 -54 54 -53 54 -52L36 -38H-44Z" fill="{c+}"/>
<path d="M-44 -40H36L46 -4C47 -2 45 0 43 0H-52C-55 0 -56 -2 -55 -4Z" fill="{c}"/><path d="M36 -40L53 -53L56 -20C56 -18 56 -17 55 -16L46 -2Z" fill="{c--}"/>
<path d="M-34 -31H28L33 -10H-40Z" fill="{c-}"/><path d="M-32 -29H27L31 -12H-37Z" fill="{c+}" opacity=".6"/>
<path d="M-24 -20H16" stroke="{c-}" stroke-width="5" stroke-linecap="round"/><path d="M-26 -47H20" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity=".8"/>
""", c="gold", desc="oltin quyma")

prop("diamond", 84, 70, """
<path d="M-24 -70H24L42 -46L0 0L-42 -46Z" fill="{c}"/>
<path d="M-24 -70L-18 -46H-42Z" fill="{c+}"/><path d="M-24 -70H0L-18 -46Z" fill="{c++}"/><path d="M0 -70L18 -46H-18Z" fill="{c+}"/><path d="M0 -70H24L18 -46Z" fill="{c}"/><path d="M24 -70L42 -46H18Z" fill="{c-}"/>
<path d="M-42 -46H-18L0 0Z" fill="{c}"/><path d="M-18 -46H18L0 0Z" fill="{c+}"/><path d="M18 -46H42L0 0Z" fill="{c-}"/>
<path d="M-15 -42H-6L-3 -14Z" fill="#FFFFFF" opacity=".55"/><path d="M-26 -63L-32 -54" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>
""", c="#6CC8EE", desc="olmos")

prop("safe-open", 230, 184, """
<rect x="-34" y="-10" width="24" height="10" rx="3" fill="#35314F"/><rect x="80" y="-10" width="24" height="10" rx="3" fill="#35314F"/>
<rect x="-46" y="-184" width="160" height="176" rx="12" fill="{c}"/><path d="M98 -184H102C110 -184 114 -179 114 -172V-20C114 -13 110 -8 102 -8H98Z" fill="{c-}"/>
<rect x="-32" y="-170" width="130" height="148" rx="6" fill="{c--}"/><rect x="-24" y="-162" width="116" height="134" rx="4" fill="#35314F"/>
<path d="M-24 -98H92" stroke="{c-}" stroke-width="7"/>
<path d="M-12 -126H36V-102H-12Z" fill="#6CC495"/><path d="M-12 -118H36M-12 -110H36" stroke="#2F7D5B" stroke-width="2"/><path d="M6 -126H18V-102H6Z" fill="#FFF1D6"/><path d="M-6 -142H42V-126H-6Z" fill="#46AB79"/><path d="M12 -142H24V-126H12Z" fill="#FFF1D6"/>
<path d="M52 -117V-107C52 -100 84 -100 84 -107V-117ZM52 -129V-121C52 -114 84 -114 84 -121V-129Z" fill="#F2B632"/><ellipse cx="68" cy="-117" rx="16" ry="5" fill="#D99A22"/><ellipse cx="68" cy="-129" rx="16" ry="5" fill="#FFE08A"/>
<path d="M-10 -52H28L34 -32H-16ZM38 -52H76L82 -32H32ZM14 -74H52L58 -54H8Z" fill="#F2B632"/><path d="M-10 -52H28L30 -46H-12ZM38 -52H76L78 -46H36ZM14 -74H52L54 -68H12Z" fill="#FFE08A"/>
<path d="M-46 -180L-100 -172C-106 -171 -110 -167 -110 -161V-18C-110 -12 -106 -8 -100 -7L-46 -10Z" fill="{c-}"/><path d="M-54 -168L-94 -162C-97 -161 -99 -159 -99 -156V-24C-99 -21 -97 -19 -94 -18L-54 -21Z" fill="{c+}"/>
<path d="M-110 -120H-115V-104H-110ZM-110 -76H-115V-60H-110Z" fill="#A9A9BD"/><ellipse cx="-77" cy="-92" rx="15" ry="22" fill="{c--}"/><ellipse cx="-77" cy="-92" rx="8" ry="12" fill="{c2}"/><path d="M-77 -118V-66M-96 -92H-58" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>
""", shadow=1, c="#7F8BB8", c2="silver", desc="ochiq seyf: ichida pul va oltin, eshigi chapda")

prop("safe-closed", 176, 184, """
<rect x="-72" y="-10" width="26" height="10" rx="3" fill="#35314F"/><rect x="46" y="-10" width="26" height="10" rx="3" fill="#35314F"/>
<rect x="-86" y="-184" width="172" height="176" rx="14" fill="{c-}"/><rect x="-86" y="-184" width="162" height="170" rx="14" fill="{c}"/>
<rect x="-72" y="-170" width="136" height="142" rx="8" fill="{c--}"/><rect x="-68" y="-166" width="128" height="134" rx="6" fill="{c+}"/><path d="M42 -166H54C58 -166 60 -164 60 -160V-38C60 -34 58 -32 54 -32H-10C30 -60 50 -110 42 -166Z" fill="{c}"/>
<path d="M-76 -146V-126M-76 -72V-52" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>
<circle cx="-14" cy="-98" r="32" fill="{c--}"/><circle cx="-14" cy="-98" r="26" fill="{c2}"/><circle cx="-14" cy="-98" r="20" fill="none" stroke="#6B6890" stroke-width="5" stroke-dasharray="2 5.850"/><circle cx="-14" cy="-98" r="12" fill="#6B6890"/><path d="M-14 -108V-100" stroke="#E8596A" stroke-width="4" stroke-linecap="round"/>
<path d="M40 -124V-76" stroke="#6B6890" stroke-width="13" stroke-linecap="round"/><path d="M38 -124V-78" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>
<path d="M-58 -156H-26" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
""", shadow=1, c="#7F8BB8", c2="silver", desc="yopiq seyf")

prop("sign-blank", 160, 220, """
<rect x="-7" y="-130" width="14" height="130" rx="4" fill="{c2}"/><rect x="1" y="-130" width="6" height="130" rx="3" fill="{c2-}"/>
<rect x="-80" y="-220" width="160" height="104" rx="12" fill="{c2-}"/><rect x="-80" y="-220" width="160" height="99" rx="12" fill="{c2}"/>
<rect x="-70" y="-210" width="140" height="79" rx="7" fill="{c}"/><path d="M50 -210H63C67 -210 70 -207 70 -203V-138C70 -134 67 -131 63 -131H30C46 -154 54 -182 50 -210Z" fill="{c-}" opacity=".6"/>
<circle cx="-62" cy="-202" r="3" fill="{c2--}"/><circle cx="62" cy="-202" r="3" fill="{c2--}"/><circle cx="-62" cy="-139" r="3" fill="{c2--}"/><circle cx="62" cy="-139" r="3" fill="{c2--}"/>
""", hold=(0, -70), shadow=1, c="ivory", c2="#C98F62", desc="bo'sh yozuv taxtasi; yuzi x -70..70, y -210..-131")

prop("barcode", 100, 68, """
<rect x="-50" y="-68" width="100" height="68" rx="7" fill="{c-}"/><rect x="-50" y="-68" width="100" height="65" rx="7" fill="{c}"/>
<path d="M-40 -58H-36V-22H-40ZM-33 -58H-31V-22H-33ZM-28 -58H-22V-22H-28ZM-19 -58H-17V-22H-19ZM-14 -58H-11V-22H-14ZM-7 -58H-5V-22H-7ZM-2 -58H4V-22H-2ZM7 -58H9V-22H7ZM12 -58H16V-22H12ZM19 -58H21V-22H19ZM24 -58H29V-22H24ZM32 -58H34V-22H32ZM37 -58H40V-22H37Z" fill="{c2}"/>
<path d="M-38 -12H38" stroke="{c2}" stroke-width="5" stroke-dasharray="5 3" opacity=".55"/>
""", c="white", c2="black", desc="shtrix-kod")
