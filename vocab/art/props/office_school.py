"""Idora va maktab buyumlari: kitob-daftar, qog'ozlar, yozuv qurollari, jadval va o'quv asboblari."""
from ..core import prop

# --- kitob va daftarlar ----------------------------------------------------------------------------------------

prop("book", 62, 80, """
<path d="M-31 -9V-70C-31 -76 -27 -80 -21 -80H27C30 -80 31 -78 31 -76V-3C31 -1 30 0 28 0H-21C-27 0 -31 -4 -31 -9Z" fill="{c--}"/>
<path d="M-21 -15H28V-4H-21C-27 -4 -27 -15 -21 -15Z" fill="#FBF6EC"/>
<path d="M-22 -11H28M-22 -8H28" stroke="#DCCFB8" stroke-width="1.5"/>
<path d="M-31 -9V-70C-31 -76 -27 -80 -21 -80H27C30 -80 31 -78 31 -76V-17C31 -15 30 -14 28 -14H-21C-26 -14 -30 -12 -31 -9Z" fill="{c}"/>
<path d="M-31 -9V-70C-31 -76 -27 -80 -21 -80H-18V-14H-21C-26 -14 -30 -12 -31 -9Z" fill="{c-}"/>
<rect x="-9" y="-68" width="30" height="20" rx="4" fill="{c2}"/>
<path d="M-3 -61H15M0 -55H12" stroke="{c}" stroke-width="3" stroke-linecap="round"/>
<path d="M-3 -26H15" stroke="{c2}" stroke-width="3" stroke-linecap="round"/>
<path d="M-13 -74V-22" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
""", c="blue", c2="cream", desc="yopiq kitob; c — muqova, c2 — yorlig'i")

prop("book-open", 116, 68, """
<path d="M-58 -56C-58 -59 -56 -61 -53 -61H53C56 -61 58 -59 58 -56V-7C58 -4 56 -2 53 -2H9C5 -2 4 0 0 0C-4 0 -5 -2 -9 -2H-53C-56 -2 -58 -4 -58 -7Z" fill="{c}"/>
<path d="M0 -5C12 -14 34 -14 53 -8V-5C34 -10 12 -10 0 -3C-12 -10 -34 -10 -53 -5V-8C-34 -14 -12 -14 0 -5Z" fill="{c2--}"/>
<path d="M0 -58C-12 -69 -34 -69 -53 -63V-8C-34 -14 -12 -14 0 -5Z" fill="{c2}"/>
<path d="M0 -58C12 -69 34 -69 53 -63V-8C34 -14 12 -14 0 -5Z" fill="{c2}"/>
<path d="M0 -58C5 -63 11 -65 17 -66C10 -50 10 -28 14 -12C9 -11 4 -8 0 -5Z" fill="{c2-}"/>
<path d="M0 -58C-3 -61 -6 -63 -9 -64C-5 -48 -5 -26 -7 -10C-4 -9 -2 -7 0 -5Z" fill="{c2-}" opacity=".6"/>
<path d="M-45 -54C-34 -57 -24 -57 -15 -53M-45 -44C-34 -47 -24 -47 -15 -43M-45 -34C-34 -37 -24 -37 -15 -33M-45 -24C-38 -26 -32 -26 -26 -25M22 -54C30 -57 38 -56 46 -54M22 -44C30 -47 38 -46 46 -44M22 -34C30 -37 38 -36 46 -34M22 -24C28 -26 32 -26 36 -25" stroke="#BDB6CC" stroke-width="2.6" stroke-linecap="round" fill="none"/>
""", hold=(0, -10), c="coral", c2="ivory", desc="ochiq kitob, old tomondan; pastidan ushlanadi")

prop("books", 100, 82, """
<path d="M-42 -26H46C49 -26 50 -24 50 -22V-4C50 -2 49 0 46 0H-42C-52 0 -52 -26 -42 -26Z" fill="{c}"/>
<path d="M-42 -8H50V-4C50 -2 49 0 46 0H-42C-46 0 -48 -4 -49 -8Z" fill="{c-}"/>
<path d="M-30 -26H-22V0H-30ZM24 -26H32V0H24Z" fill="{c++}"/>
<path d="M38 -51H-34C-37 -51 -38 -49 -38 -47V-46H34V-31H-38V-29C-38 -27 -37 -26 -34 -26H38C48 -26 48 -51 38 -51Z" fill="{c2}"/>
<path d="M-36 -46H35C31 -42 31 -35 35 -31H-36Z" fill="#FBF6EC"/>
<path d="M-36 -41H32M-36 -36H32" stroke="#DCCFB8" stroke-width="1.6"/>
<path d="M-34 -73H34C37 -73 38 -71 38 -69V-55C38 -52 37 -51 34 -51H-34C-43 -51 -43 -73 -34 -73Z" fill="{c3}"/>
<path d="M-40 -58H38V-55C38 -52 37 -51 34 -51H-34C-37 -51 -39 -54 -40 -58Z" fill="{c3-}"/>
<rect x="-14" y="-67" width="30" height="8" rx="4" fill="{c3++}"/>
<path d="M-28 -73H-22V-51H-28Z" fill="{c3++}"/>
<path d="M22 -73V-82H30V-73Z" fill="#E8596A"/>
""", c="blue", c2="coral", c3="gold", desc="uchta kitob taxlami")

prop("notebook", 64, 80, """
<rect x="-26" y="-78" width="58" height="78" rx="6" fill="{c--}"/>
<rect x="-26" y="-78" width="54" height="76" rx="3" fill="#FBF6EC"/>
<rect x="-28" y="-80" width="54" height="78" rx="6" fill="{c}"/>
<path d="M-22 -80H-14V-2H-22C-25 -2 -28 -4 -28 -8V-74C-28 -78 -25 -80 -22 -80Z" fill="{c-}"/>
<rect x="-6" y="-64" width="24" height="18" rx="4" fill="{c2}"/>
<path d="M-1 -58H13M-1 -52H8" stroke="{c-}" stroke-width="2.6" stroke-linecap="round"/>
<path d="M20 -74V-20" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
<path d="M-30 -70H-20M-30 -58H-20M-30 -46H-20M-30 -34H-20M-30 -22H-20M-30 -10H-20" stroke="#8D8BA6" stroke-width="4.5" stroke-linecap="round"/>
<path d="M-29 -71H-22M-29 -59H-22M-29 -47H-22M-29 -35H-22M-29 -23H-22M-29 -11H-22" stroke="#E4E5EE" stroke-width="1.6" stroke-linecap="round"/>
""", c="teal", c2="white", desc="prujinali daftar")

prop("diary", 62, 84, """
<path d="M8 -12H18V0L13 -5L8 0Z" fill="#E8596A"/>
<rect x="-30" y="-84" width="58" height="78" rx="7" fill="{c--}"/>
<rect x="-26" y="-82" width="52" height="73" rx="3" fill="#FBF6EC"/>
<rect x="-31" y="-84" width="56" height="76" rx="7" fill="{c}"/>
<path d="M-24 -84H-19V-8H-24C-28 -8 -31 -11 -31 -15V-77C-31 -81 -28 -84 -24 -84Z" fill="{c-}"/>
<path d="M0 -50C-14 -59 -12 -70 -5 -70C-2 -70 0 -68 0 -66C0 -68 2 -70 5 -70C12 -70 14 -59 0 -50Z" fill="{c2}"/>
<rect x="4" y="-42" width="27" height="13" rx="4" fill="{c--}"/>
<rect x="8" y="-47" width="17" height="22" rx="5" fill="{c2}"/>
<path d="M16 -37V-32" stroke="{c2--}" stroke-width="3.5" stroke-linecap="round"/><circle cx="16" cy="-38" r="3.2" fill="{c2--}"/>
<path d="M-14 -78V-16" stroke="{c+}" stroke-width="2.6" stroke-linecap="round"/>
""", c="pink", c2="gold", desc="qulfli shaxsiy kundalik")

prop("dictionary", 82, 84, """
<path d="M-41 -73L-14 -84H39C41 -84 41 -82 41 -81V-12L15 0H-36C-39 0 -41 -2 -41 -5Z" fill="{c--}"/>
<path d="M-35 -73L-12 -81H37L13 -71Z" fill="#FBF6EC"/>
<path d="M-28 -75H18M-21 -78H26" stroke="#DCCFB8" stroke-width="1.5"/>
<path d="M14 -70L37 -80V-14L14 -4Z" fill="#EADFCB"/>
<path d="M20 -68V-10M26 -70V-12M32 -73V-14" stroke="#CDBFA6" stroke-width="1.5"/>
<path d="M14 -66L22 -69V-60L14 -57ZM19 -53L27 -56V-47L19 -44ZM24 -40L32 -43V-34L24 -31ZM29 -27L37 -30V-21L29 -18Z" fill="#35314F"/>
<path d="M-41 -69C-41 -72 -39 -74 -36 -74H11C14 -74 16 -72 16 -69V-5C16 -2 14 0 11 0H-36C-39 0 -41 -2 -41 -5Z" fill="{c}"/>
<path d="M-36 -74H-31V0H-36C-39 0 -41 -2 -41 -5V-69C-41 -72 -39 -74 -36 -74Z" fill="{c-}"/>
<circle cx="-7" cy="-45" r="15" fill="{c2}"/>
<path d="M-7 -60C-16 -51 -16 -39 -7 -30C2 -39 2 -51 -7 -60ZM-22 -45H8" stroke="{c}" stroke-width="2.5" fill="none"/>
<path d="M-20 -18H6M-14 -10H0" stroke="{c2}" stroke-width="4" stroke-linecap="round"/>
<path d="M-26 -68V-34" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
""", c="maroon", c2="peach", desc="qalin lug'at: muqovasida globus, chetida barmoq kertiklari")

prop("magazine", 64, 82, """
<path d="M-28 -78H30C31 -78 32 -77 32 -76V-2C32 -1 31 0 30 0H-28Z" fill="#D5D1E2"/>
<path d="M-32 -80C-32 -81 -31 -82 -30 -82H27C28 -82 29 -81 29 -80V-4C29 -3 28 -2 27 -2H-30C-31 -2 -32 -3 -32 -4Z" fill="{c}"/>
<path d="M-26 -76H23V-66H-26Z" fill="#FFFFFF"/>
<path d="M-21 -2C-21 -18 -12 -22 -2 -22C9 -22 17 -18 17 -2Z" fill="{c2}"/>
<path d="M-18 -24C-20 -48 -14 -60 -1 -60C13 -60 16 -46 14 -24C8 -22 -12 -22 -18 -24Z" fill="#7A4D33"/>
<path d="M-7 -30H4V-20C1 -16 -4 -16 -7 -20Z" fill="#E2A07C"/>
<path d="M-12 -44C-12 -54 9 -54 9 -44C9 -32 4 -26 -1 -26C-7 -26 -12 -32 -12 -44Z" fill="#F6C4A0"/>
<path d="M-13 -42C-12 -54 -6 -56 0 -56C7 -56 10 -52 10 -42C4 -44 0 -48 -2 -51C-4 -46 -8 -43 -13 -42Z" fill="#7A4D33"/>
<path d="M-26 -12H-14M-26 -6H-18M16 -28H23M16 -34H23" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>
<path d="M-32 -80C-32 -81 -31 -82 -30 -82H-29V-2H-30C-31 -2 -32 -3 -32 -4Z" fill="{c-}"/>
""", c="magenta", c2="yellow", desc="jurnal, muqovasida portret")

prop("newspaper", 92, 74, """
<path d="M36 -58H42C44 -58 46 -56 46 -54V-8C46 -3 43 0 39 0H30Z" fill="{c--}"/>
<path d="M-46 -71C-46 -73 -45 -74 -43 -74H33C35 -74 36 -73 36 -71V-8C36 -4 37 -1 40 0H-38C-43 0 -46 -3 -46 -8Z" fill="{c}"/>
<path d="M30 -74H33C35 -74 36 -73 36 -71V-8C36 -4 37 -1 40 0H34C31 -2 30 -5 30 -9Z" fill="{c-}"/>
<path d="M-38 -64H22" stroke="#4A4763" stroke-width="7" stroke-linecap="round"/>
<rect x="-41" y="-53" width="32" height="25" rx="2" fill="#9FD3F5"/>
<path d="M-41 -34L-32 -44L-24 -36L-19 -41L-9 -31V-30C-9 -29 -10 -28 -11 -28H-39C-40 -28 -41 -29 -41 -30Z" fill="#46AB79"/>
<circle cx="-16" cy="-47" r="3" fill="#FFD25E"/>
<path d="M-2 -51H24M-2 -44H24M-2 -37H24M-2 -30H18M-40 -21H-10M-40 -14H-10M-40 -7H-18M-2 -21H24M-2 -14H24M-2 -7H14" stroke="#ACA9C0" stroke-width="3" stroke-linecap="round"/>
""", c="ivory", desc="buklangan gazeta")

prop("report", 66, 84, """
<rect x="-29" y="-81" width="62" height="81" rx="5" fill="{c--}"/>
<rect x="-29" y="-82" width="59" height="79" rx="3" fill="#FFFFFF"/>
<rect x="-33" y="-84" width="60" height="80" rx="5" fill="{c}"/>
<path d="M-28 -84H-22V-4H-28C-31 -4 -33 -6 -33 -9V-79C-33 -82 -31 -84 -28 -84Z" fill="{c-}"/>
<path d="M-15 -73H19M-15 -65H8" stroke="{c++}" stroke-width="4" stroke-linecap="round"/>
<rect x="-17" y="-57" width="38" height="36" rx="4" fill="#FFFFFF"/>
<rect x="-12" y="-37" width="7" height="12" rx="1.5" fill="#FFD25E"/>
<rect x="-2" y="-45" width="7" height="20" rx="1.5" fill="#FF8A73"/>
<rect x="8" y="-52" width="7" height="27" rx="1.5" fill="#46AB79"/>
<path d="M-15 -13H8" stroke="{c++}" stroke-width="3" stroke-linecap="round"/>
""", c="navy", desc="muqovasida diagrammali hisobot")

prop("brochure", 104, 82, """
<path d="M-52 -74L-18 -82V-8L-52 0Z" fill="{c}"/>
<path d="M-18 -82L17 -74V0L-18 -8Z" fill="{c-}"/>
<path d="M17 -74L52 -82V-8L17 0Z" fill="{c}"/>
<path d="M-52 -74L-18 -82V-52L-52 -44Z" fill="{c2}"/>
<path d="M-52 -48L-41 -60L-33 -54L-27 -61L-18 -54V-52L-52 -44Z" fill="{c2--}"/>
<circle cx="-26" cy="-70" r="4" fill="#FFF1D6"/>
<path d="M-46 -34L-24 -39M-46 -26L-24 -31M-46 -18L-31 -21.5" stroke="#B4B1C8" stroke-width="3" stroke-linecap="round"/>
<path d="M-11 -69L10 -64" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>
<path d="M-11 -57L10 -52M-11 -49L10 -44M-11 -41L3 -38" stroke="#A19DB8" stroke-width="3" stroke-linecap="round"/>
<path d="M-11 -31L10 -26V-9L-11 -14Z" fill="{c3}"/>
<path d="M24 -65L45 -70V-48L24 -43Z" fill="{c3+}"/>
<path d="M24 -33L45 -38M24 -25L45 -30M24 -17L36 -20" stroke="#B4B1C8" stroke-width="3" stroke-linecap="round"/>
""", c="white", c2="sky", c3="coral", desc="uch buklangan buklet")

# --- yozuv qurollari -------------------------------------------------------------------------------------------

prop("pen", 66, 66, """
<g transform="translate(-32 0) rotate(45)">
<path d="M0 0L-5 -14H5Z" fill="#CFD2E0"/><path d="M0 0L-1.5 -5H1.5Z" fill="#35314F"/>
<path d="M-5 -14H5L7 -34H-7Z" fill="{c2}"/>
<path d="M-7 -34H7V-76C7 -81 4 -84 0 -84C-4 -84 -7 -81 -7 -76Z" fill="{c}"/>
<path d="M2 -14H5L7 -34V-76C7 -81 4 -84 0 -84C2 -82 3 -80 3 -76V-34Z" fill="{c--}" opacity=".55"/>
<path d="M-3.5 -74V-40" stroke="{c+}" stroke-width="2.5" stroke-linecap="round"/>
<rect x="-7" y="-55" width="14" height="4" fill="{c2}"/>
<path d="M0 -80H9V-56" stroke="{c2-}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="-3" y="-90" width="6" height="7" rx="2" fill="{c2-}"/>
</g>
""", hold=(-16, -16), c="blue", c2="silver", desc="ruchka, uchi chap pastda")

prop("pencil", 72, 72, """
<g transform="translate(-36 0) rotate(45)">
<path d="M0 0L-8 -18H8Z" fill="#F5D9B0"/><path d="M0 0L-2.8 -6.5H2.8Z" fill="{c2}"/>
<path d="M-8 -18C-6 -21 -4 -21 -2.7 -18C-1 -21 1 -21 2.7 -18C4 -21 6 -21 8 -18V-74H-8Z" fill="{c}"/>
<path d="M2.7 -18C4 -21 6 -21 8 -18V-74H2.7Z" fill="{c-}"/>
<path d="M-8 -18C-6 -21 -4 -21 -2.7 -18V-74H-8Z" fill="{c+}"/>
<rect x="-8" y="-81" width="16" height="8" fill="#CFD2E0"/><path d="M-8 -77H8" stroke="#A9A9BD" stroke-width="2"/>
<path d="M-8 -81H8V-87C8 -90 6 -92 3 -92H-3C-6 -92 -8 -90 -8 -87Z" fill="#F59CBB"/>
</g>
""", hold=(-16, -16), c="yellow", c2="charcoal", desc="qalam, uchi chap pastda")

prop("marker", 70, 72, """
<g transform="translate(-33 -4) rotate(45)">
<path d="M-4 -2L4 1V-12H-4Z" fill="{c}"/>
<path d="M-6 -11H6L9 -24H-9Z" fill="{c2--}"/>
<rect x="-9" y="-88" width="18" height="65" rx="4" fill="{c2}"/>
<path d="M3 -23H5C7 -23 9 -25 9 -27V-84C9 -86 7 -88 5 -88H3Z" fill="{c2-}"/>
<rect x="-9" y="-62" width="18" height="24" fill="{c}"/>
<path d="M-9 -80H9V-84C9 -86 7 -88 5 -88H-5C-7 -88 -9 -86 -9 -84Z" fill="{c}"/>
<path d="M3 -62H9V-38H3Z" fill="{c-}"/>
</g>
""", hold=(-13, -18), c="green", c2="white", desc="flomaster, uchi chap pastda; c — siyoh rangi")

prop("chalk", 62, 40, """
<g transform="translate(4 -21) rotate(-24)">
<path d="M-24 -7H22C26 -7 26 7 22 7H-24Z" fill="{c}"/>
<path d="M-24 2H25C24 5 23 7 22 7H-24Z" fill="{c-}"/>
<ellipse cx="-24" cy="0" rx="4" ry="7" fill="{c++}"/>
</g>
<g transform="translate(-4 -8) rotate(12)">
<path d="M-22 -7H14C18 -7 18 7 14 7H-22Z" fill="{c2}"/>
<path d="M-22 2H17C16 5 15 7 14 7H-22Z" fill="{c2-}"/>
<ellipse cx="-22" cy="0" rx="4" ry="7" fill="{c2++}"/>
</g>
""", c="white", c2="pink", desc="ikki bo'lak bo'r")

prop("crayons", 72, 92, """
<path d="M-26 -50V-74L-22 -84H-18L-14 -74V-50Z" fill="#E8596A"/><path d="M-13 -50V-80L-9 -91H-5L-1 -80V-50Z" fill="#FFD25E"/>
<path d="M0 -50V-76L4 -87H8L12 -76V-50Z" fill="#46AB79"/><path d="M13 -50V-72L17 -82H21L25 -72V-50Z" fill="#5B8DEF"/>
<path d="M-18 -84L-14 -74V-50H-18ZM-5 -91L-1 -80V-50H-5ZM8 -87L12 -76V-50H8ZM21 -82L25 -72V-50H21Z" fill="#2B1F5C" opacity=".16"/>
<path d="M-26 -66H-14M-13 -71H-1M0 -67H12M13 -64H25" stroke="#35314F" stroke-width="2.5" opacity=".35"/>
<path d="M-34 -58H34V-5C34 -2 32 0 29 0H-29C-32 0 -34 -2 -34 -5Z" fill="{c}"/>
<path d="M24 -58H34V-5C34 -2 32 0 29 0H19C22 0 24 -2 24 -5Z" fill="{c-}"/>
<path d="M-34 -58C-18 -44 18 -44 34 -58V-52C18 -38 -18 -38 -34 -52Z" fill="{c+}"/>
<path d="M-34 -14H34V-7H-34Z" fill="{c2}"/>
<path d="M-15 -27C-9 -37 -3 -37 0 -29C3 -21 9 -21 15 -31" stroke="{c2}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", c="orange", c2="cream", desc="rangli qalamlar (bo'r-qalam) qutisi")

prop("inkwell", 84, 104, """
<path d="M-8 -30C-2 -58 14 -92 42 -104C42 -84 36 -62 22 -50C18 -46 12 -44 6 -44L-4 -28Z" fill="{c2}"/>
<path d="M42 -104C42 -84 36 -62 22 -50C18 -46 12 -44 6 -44C16 -62 28 -84 42 -104Z" fill="{c2-}"/>
<path d="M-8 -28C4 -54 20 -80 38 -98" stroke="{c2--}" stroke-width="2.5" stroke-linecap="round" fill="none"/>
<path d="M22 -50L20 -58L15 -45ZM32 -68L28 -70L29 -60Z" fill="{c2--}" opacity=".5"/>
<path d="M-22 -26H8V-20C18 -18 24 -12 24 -6C24 -2 22 0 18 0H-32C-36 0 -38 -2 -38 -6C-38 -12 -32 -18 -22 -20Z" fill="{c}"/>
<path d="M0 -26H8V-20C18 -18 24 -12 24 -6C24 -2 22 0 18 0H6C12 -6 10 -14 0 -20Z" fill="{c-}"/>
<ellipse cx="-7" cy="-29" rx="19" ry="6" fill="{c+}"/><ellipse cx="-7" cy="-30" rx="13" ry="3.5" fill="#35314F"/>
<path d="M-9 -30L-4 -42" stroke="{c2--}" stroke-width="3" stroke-linecap="round"/>
<path d="M-29 -8C-28 -12 -24 -14 -20 -15" stroke="{c++}" stroke-width="3.5" stroke-linecap="round" fill="none"/>
""", hold=(6, -52), c="navy", c2="white", desc="siyohdon va pat qalam")

prop("ruler", 124, 28, """
<rect x="-62" y="-28" width="124" height="28" rx="4" fill="{c-}"/>
<rect x="-62" y="-28" width="124" height="24" rx="4" fill="{c}"/>
<path d="M-54 -28V-14M-34 -28V-14M-14 -28V-14M6 -28V-14M26 -28V-14M46 -28V-14" stroke="{c--}" stroke-width="2.4"/>
<path d="M-49 -28V-21M-44 -28V-18M-39 -28V-21M-29 -28V-21M-24 -28V-18M-19 -28V-21M-9 -28V-21M-4 -28V-18M1 -28V-21M11 -28V-21M16 -28V-18M21 -28V-21M31 -28V-21M36 -28V-18M41 -28V-21M51 -28V-21M56 -28V-18" stroke="{c--}" stroke-width="1.5"/>
<circle cx="54" cy="-10" r="3" fill="{c--}"/>
<path d="M-56 -8H40" stroke="{c++}" stroke-width="2.5" stroke-linecap="round"/>
""", hold=(-44, -12), c="yellow", desc="chizg'ich, gorizontal")

prop("eraser", 70, 44, """
<path d="M-35 -20L-20 -40C-19 -42 -17 -43 -14 -43H-2L-16 -22V0H-29C-33 0 -35 -2 -35 -6Z" fill="{c}"/>
<path d="M-35 -20C-35 -23 -33 -24 -30 -24H-14V0H-29C-33 0 -35 -2 -35 -6Z" fill="{c-}"/>
<path d="M-15 -24L-2 -43H31C34 -43 35 -42 35 -40V-19C35 -17 34 -15 33 -14L25 -2C24 -1 22 0 20 0H-15Z" fill="{c2}"/>
<path d="M-15 -24H22L35 -41V-19C35 -17 34 -15 33 -14L25 -2C24 -1 22 0 20 0H-15Z" fill="{c2-}"/>
<path d="M22 -24L35 -41V-19C35 -17 34 -15 33 -14L25 -2C24 -1 23 0 22 0Z" fill="{c2--}"/>
<path d="M-15 -15H22V-8H-15Z" fill="#FFFFFF"/><path d="M22 -15L35 -32V-25L22 -8Z" fill="#D5D1E2"/>
<path d="M-24 -30L-17 -39" stroke="{c++}" stroke-width="3" stroke-linecap="round"/>
""", c="pink", c2="blue", desc="o'chirg'ich")

prop("scissors", 60, 92, """
<path d="M4 -40L-22 -88C-24 -92 -20 -93 -18 -90L10 -48Z" fill="#CFD2E0"/>
<path d="M-4 -40L22 -88C24 -92 20 -93 18 -90L-10 -48Z" fill="#E6E8F1"/>
<path d="M4 -40L22 -88C23 -90 23 -91 22 -91L-1 -46Z" fill="#A9A9BD"/>
<path d="M-10 -48L-4 -40C2 -34 8 -30 11 -26" stroke="{c-}" stroke-width="9" stroke-linecap="round" fill="none"/>
<path d="M10 -48L4 -40C-2 -34 -8 -30 -11 -26" stroke="{c}" stroke-width="9" stroke-linecap="round" fill="none"/>
<ellipse cx="17" cy="-15" rx="9.5" ry="12" fill="none" stroke="{c-}" stroke-width="7" transform="rotate(-22 17 -15)"/>
<ellipse cx="-17" cy="-15" rx="9.5" ry="12" fill="none" stroke="{c}" stroke-width="7" transform="rotate(22 -17 -15)"/>
<path d="M-27 -20C-26 -24 -23 -26 -20 -27" stroke="{c+}" stroke-width="2.5" stroke-linecap="round" fill="none"/>
<circle cx="0" cy="-45" r="4" fill="#6B6885"/><circle cx="-1" cy="-46" r="1.5" fill="#E6E8F1"/>
""", hold=(0, -16), c="coral", desc="qaychi, tig'lari yuqorida ochiq")

prop("glue", 42, 88, """
<path d="M-7 -66L-3 -84C-2 -89 2 -89 3 -84L7 -66Z" fill="{c2}"/><path d="M2 -66L1 -87C2 -87 3 -86 3 -84L7 -66Z" fill="{c2-}"/>
<rect x="-12" y="-69" width="24" height="9" rx="3" fill="{c2-}"/>
<path d="M-12 -61H12C18 -58 21 -54 21 -47V-7C21 -2 18 0 14 0H-14C-18 0 -21 -2 -21 -7V-47C-21 -54 -18 -58 -12 -61Z" fill="{c}"/>
<path d="M8 -61H12C18 -58 21 -54 21 -47V-7C21 -2 18 0 14 0H6C10 -1 12 -4 12 -8V-48C12 -54 11 -58 8 -61Z" fill="{c-}"/>
<path d="M-21 -44H21V-14H-21Z" fill="{c3}"/><path d="M12 -44H21V-14H12Z" fill="{c3-}"/>
<path d="M-3 -40C3 -32 6 -29 6 -25C6 -20 2 -17 -3 -17C-8 -17 -12 -20 -12 -25C-12 -29 -9 -32 -3 -40Z" fill="#FFFFFF"/>
<path d="M-15 -52C-14 -54 -13 -55 -11 -56" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>
""", c="white", c2="orange", c3="blue", desc="yelim idishi")

prop("tape", 74, 60, """
<path d="M-6 0H33C35 0 37 -1 37 -3L33 -6L36 -9L33 -12H4Z" fill="{c-}"/>
<circle cx="-7" cy="-30" r="30" fill="{c}"/>
<path d="M4 -58C28 -50 30 -10 4 -2C38 -8 34 -52 4 -58Z" fill="{c--}"/>
<path d="M-7 -60C-24 -60 -37 -47 -37 -30C-37 -13 -24 0 -7 0C10 0 23 -13 23 -30C23 -47 10 -60 -7 -60ZM-7 -46C2 -46 9 -39 9 -30C9 -21 2 -14 -7 -14C-16 -14 -23 -21 -23 -30C-23 -39 -16 -46 -7 -46Z" fill="{c}" fill-rule="evenodd"/>
<circle cx="-7" cy="-30" r="20" fill="none" stroke="{c-}" stroke-width="2"/><circle cx="-7" cy="-30" r="25" fill="none" stroke="{c-}" stroke-width="1.5"/>
<circle cx="-7" cy="-30" r="14.5" fill="#EFE7DC"/><circle cx="-7" cy="-30" r="14.5" fill="none" stroke="#A97B55" stroke-width="4"/>
<path d="M-31 -34C-29 -44 -23 -51 -14 -53" stroke="{c++}" stroke-width="3.5" stroke-linecap="round" fill="none"/>
""", c="amber", desc="yopishqoq lenta o'rami")

prop("stapler", 98, 52, """
<path d="M-46 -8H44C47 -8 49 -6 49 -4C49 -1 47 0 44 0H-44C-49 0 -49 -8 -46 -8Z" fill="{c--}"/>
<path d="M26 -8V-22H42V-8Z" fill="{c-}"/>
<path d="M-42 -20H34V-12L-40 -14Z" fill="#CFD2E0"/><path d="M-42 -20H34V-17H-42Z" fill="#A9A9BD"/>
<path d="M-48 -26C-48 -34 -42 -40 -30 -43C-8 -50 20 -54 38 -50C46 -48 49 -42 49 -34V-24C49 -20 47 -18 43 -18H-42C-46 -18 -48 -21 -48 -26Z" fill="{c}"/>
<path d="M-48 -25C-20 -28 20 -28 49 -30V-24C49 -20 47 -18 43 -18H-42C-46 -18 -48 -21 -48 -25Z" fill="{c-}"/>
<path d="M-34 -36C-14 -42 10 -46 32 -44" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<circle cx="35" cy="-24" r="4" fill="{c--}"/>
<rect x="-42" y="-10" width="16" height="4" rx="2" fill="#CFD2E0"/>
""", hold=(-6, -36), c="red", desc="stepler, yon tomondan")

prop("paperclip", 34, 72, """
<g transform="rotate(8 0 -36)">
<path d="M-6 -50V-20C-6 -10 8 -10 8 -20V-56C8 -72 -14 -72 -14 -56V-18C-14 2 14 2 14 -18V-52" stroke="{c-}" stroke-width="5" stroke-linecap="round" fill="none" transform="translate(1 1)"/>
<path d="M-6 -50V-20C-6 -10 8 -10 8 -20V-56C8 -72 -14 -72 -14 -56V-18C-14 2 14 2 14 -18V-52" stroke="{c}" stroke-width="4.5" stroke-linecap="round" fill="none"/>
<path d="M-14 -56V-24M8 -56V-40" stroke="{c+}" stroke-width="1.6" stroke-linecap="round"/>
</g>
""", c="blue", desc="qog'oz qisqichi")

# --- qog'oz va hujjatlar ---------------------------------------------------------------------------------------

prop("paper", 60, 78, """
<path d="M-30 -74C-30 -77 -28 -78 -26 -78H13L30 -61V-4C30 -1 28 0 26 0H-26C-28 0 -30 -1 -30 -4Z" fill="{c}"/>
<path d="M22 -61H30V-4C30 -1 28 0 26 0H-26C-28 0 -30 -1 -30 -4V-7H16C20 -7 22 -9 22 -13Z" fill="{c-}"/>
<path d="M13 -78L30 -61H18C15 -61 13 -63 13 -66Z" fill="{c--}"/>
""", c="white", desc="toza qog'oz varag'i, burchagi buklangan")

prop("paper-crumpled", 62, 56, """
<path d="M-10 -55L4 -50L17 -53L23 -41L31 -33L27 -20L30 -9L17 -5L6 0L-7 -4L-21 -1L-24 -12L-31 -21L-25 -32L-27 -44L-16 -46Z" fill="{c}"/>
<path d="M-10 -55L4 -50L-8 -38ZM17 -53L23 -41L10 -36ZM31 -33L27 -20L16 -22L10 -36ZM30 -9L17 -5L16 -22ZM6 0L-7 -4L-2 -20ZM-31 -21L-25 -32L-15 -26ZM10 -36L16 -22L-2 -20ZM-8 -38L-2 -20L-15 -26ZM-21 -1L-24 -12L-7 -4Z" fill="{c-}"/>
<path d="M27 -20L30 -9L16 -22ZM17 -5L6 0L-2 -20L16 -22ZM-7 -4L-24 -12L-2 -20Z" fill="{c--}" opacity=".75"/>
<path d="M-23 -39L-14 -43M-20 -34L-11 -39M-4 -27L9 -30M-3 -31L8 -34M1 -44L7 -42M-20 -15L-9 -18" stroke="{c2}" stroke-width="2" stroke-linecap="round" fill="none"/>
""", c="white", c2="#8FA3D9", desc="g'ijimlangan qog'oz")

prop("paper-stack", 100, 56, """
<path d="M-44 -8L42 -10L46 -2C46 -1 45 0 44 0H-44C-46 0 -47 -1 -47 -2Z" fill="{c-}"/>
<path d="M-46 -14H45V-7H-46Z" fill="{c}"/><path d="M-49 -20H42V-14H-49Z" fill="{c-}"/>
<path d="M-45 -26H48V-20H-45Z" fill="{c}"/><path d="M-47 -32H44V-26H-47Z" fill="{c-}"/>
<path d="M-50 -37H43V-32H-50Z" fill="{c}"/>
<path d="M-46 -7H45M-49 -14H42M-45 -20H48M-47 -26H44M-50 -32H43" stroke="{c--}" stroke-width="1.6"/>
<path d="M-32 -56H34C36 -56 37 -55 38 -54L49 -39C50 -37 49 -36 47 -36H-46C-48 -36 -49 -37 -48 -39L-36 -54C-35 -55 -34 -56 -32 -56Z" fill="{c}"/>
<path d="M-48 -39H49C50 -37 49 -36 47 -36H-46C-48 -36 -49 -37 -48 -39Z" fill="{c-}"/>
<path d="M-26 -51H16M-30 -47H30M-34 -43H20" stroke="{c--}" stroke-width="2" stroke-linecap="round"/>
""", c="white", desc="qog'ozlar taxlami")

prop("document", 62, 80, """
<path d="M-31 -76C-31 -79 -29 -80 -27 -80H14L31 -63V-4C31 -1 29 0 27 0H-27C-29 0 -31 -1 -31 -4Z" fill="{c}"/>
<path d="M24 -63H31V-4C31 -1 29 0 27 0H-27C-29 0 -31 -1 -31 -4V-6H18C22 -6 24 -8 24 -12Z" fill="{c-}"/>
<path d="M14 -80L31 -63H19C16 -63 14 -65 14 -68Z" fill="{c--}"/>
<path d="M-21 -66H3" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>
<path d="M-21 -52H15M-21 -43H15M-21 -34H8M-21 -25H15M-21 -16H-2" stroke="#ACA9C0" stroke-width="3.5" stroke-linecap="round"/>
""", c="white", c2="blue", desc="matnli hujjat")

prop("contract", 66, 86, """
<rect x="-33" y="-86" width="66" height="86" rx="4" fill="{c-}"/>
<rect x="-33" y="-86" width="62" height="83" rx="4" fill="{c}"/>
<path d="M-14 -76H10" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>
<path d="M-24 -64H20M-24 -56H20M-24 -48H20M-24 -40H4" stroke="#ACA9C0" stroke-width="3.2" stroke-linecap="round"/>
<path d="M-26 -12H4" stroke="#6B6885" stroke-width="2" stroke-linecap="round"/>
<path d="M-24 -17C-20 -32 -14 -34 -15 -27C-16 -20 -22 -14 -16 -16C-11 -18 -11 -25 -8 -24C-6 -23 -9 -17 -5 -18C-2 -19 -2 -23 1 -22C2 -21 1 -18 5 -19" stroke="{c2}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M12 -20L9 -3L16 -7L23 -3L21 -20Z" fill="#B8394F"/>
<circle cx="16" cy="-24" r="10" fill="#E8596A"/><circle cx="16" cy="-24" r="6" fill="#F28C98"/>
""", c="ivory", c2="blue", c3="charcoal", desc="imzo va muhrli shartnoma")

prop("form", 66, 84, """
<rect x="-33" y="-84" width="66" height="84" rx="5" fill="{c-}"/>
<rect x="-33" y="-84" width="62" height="81" rx="5" fill="{c}"/>
<path d="M-33 -79C-33 -82 -31 -84 -28 -84H24C27 -84 29 -82 29 -79V-68H-33Z" fill="{c2}"/>
<path d="M-24 -76H6" stroke="#FFFFFF" stroke-width="4.5" stroke-linecap="round"/>
<path d="M-24 -60H-14V-50H-24ZM-24 -44H-14V-34H-24ZM-24 -28H-14V-18H-24Z" fill="#FFFFFF" stroke="#8D8BA6" stroke-width="2.6" stroke-linejoin="round"/>
<path d="M-23 -56L-19 -52L-11 -63M-23 -24L-19 -20L-11 -31" stroke="{c3}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-6 -55H20M-6 -39H14M-6 -23H20" stroke="#ACA9C0" stroke-width="3.6" stroke-linecap="round"/>
<path d="M-24 -9H20" stroke="{c2+}" stroke-width="3" stroke-linecap="round"/>
""", c="white", c2="violet", c3="green", desc="belgilash katakchali anketa")

prop("exam-paper", 68, 88, """
<rect x="-34" y="-88" width="68" height="88" rx="4" fill="{c-}"/>
<rect x="-34" y="-88" width="64" height="85" rx="4" fill="{c}"/>
<path d="M-25 -77H-3M-25 -69H-10" stroke="#6B6885" stroke-width="4" stroke-linecap="round"/>
<circle cx="15" cy="-74" r="9.5" fill="none" stroke="{c2}" stroke-width="3"/>
<path d="M10 -74L14 -70L21 -78" stroke="{c2}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-25 -54H6M-25 -47H-2M-25 -36H4M-25 -29H-6M-25 -18H6M-25 -11H-2" stroke="#B4B1C8" stroke-width="3.2" stroke-linecap="round"/>
<path d="M13 -50L17 -45L25 -56M13 -14L17 -9L25 -20" stroke="#46AB79" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M14 -37L24 -27M24 -37L14 -27" stroke="#E8596A" stroke-width="4.5" stroke-linecap="round"/>
""", c="white", c2="coral", desc="tekshirilgan imtihon varag'i: to'g'ri va noto'g'ri belgilar")

prop("checklist", 66, 86, """
<rect x="-33" y="-82" width="66" height="82" rx="6" fill="{c-}"/>
<rect x="-33" y="-82" width="62" height="79" rx="6" fill="{c}"/>
<path d="M-33 -76C-33 -80 -31 -82 -27 -82H23C27 -82 29 -80 29 -76V-72H-33Z" fill="{c2}"/>
<path d="M-20 -86V-76M-2 -86V-76M16 -86V-76" stroke="#8D8BA6" stroke-width="4" stroke-linecap="round"/>
<circle cx="-19" cy="-58" r="7.5" fill="{c3}"/><circle cx="-19" cy="-37" r="7.5" fill="{c3}"/><circle cx="-19" cy="-16" r="7.5" fill="{c3}"/>
<path d="M-23 -58L-20 -55L-15 -61M-23 -37L-20 -34L-15 -40M-23 -16L-20 -13L-15 -19" stroke="#FFFFFF" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-5 -58H20M-5 -37H14M-5 -16H20" stroke="#ACA9C0" stroke-width="4" stroke-linecap="round"/>
""", c="white", c2="coral", c3="green", desc="hammasi belgilangan ro'yxat")

prop("list", 52, 88, """
<path d="M-26 -84C-26 -87 -24 -88 -22 -88H22C24 -88 26 -87 26 -84V-3L20 0L13 -4L6 0L0 -4L-7 0L-13 -4L-20 0L-26 -3Z" fill="{c}"/>
<path d="M20 -88H22C24 -88 26 -87 26 -84V-3L20 0Z" fill="{c-}"/>
<path d="M-12 -78H10" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>
<circle cx="-16" cy="-64" r="3.2" fill="{c2}"/><circle cx="-16" cy="-52" r="3.2" fill="{c2}"/><circle cx="-16" cy="-40" r="3.2" fill="{c2}"/><circle cx="-16" cy="-28" r="3.2" fill="{c2}"/><circle cx="-16" cy="-16" r="3.2" fill="{c2}"/>
<path d="M-7 -64H13M-7 -52H8M-7 -40H14M-7 -28H6M-7 -16H11" stroke="#A19DB8" stroke-width="3.5" stroke-linecap="round"/>
""", c="cream", c2="coral", desc="punktli ro'yxat (xarid ro'yxati)")

prop("envelope", 86, 58, """
<rect x="-43" y="-58" width="86" height="58" rx="6" fill="{c}"/>
<path d="M-41 -2L-8 -30H8L41 -2C40 -1 39 0 37 0H-37C-39 0 -40 -1 -41 -2Z" fill="{c-}"/>
<path d="M-41 -56C-40 -57 -39 -58 -37 -58H37C39 -58 40 -57 41 -56L5 -23C2 -20 -2 -20 -5 -23Z" fill="{c--}" opacity=".45"/>
<path d="M-41 -56C-40 -57 -39 -58 -37 -58H37C39 -58 40 -57 41 -56L5 -27C2 -24 -2 -24 -5 -27Z" fill="{c+}"/>
<circle cx="0" cy="-27" r="8" fill="{c2}"/><path d="M0 -23C-5 -27 -4 -31 -1 -31L0 -30L1 -31C4 -31 5 -27 0 -23Z" fill="#FFFFFF"/>
""", c="peach", c2="red", desc="yopiq konvert")

prop("letter", 88, 88, """
<path d="M-44 -46L-6 -74C-2 -77 2 -77 6 -74L44 -46V-8H-44Z" fill="{c--}"/>
<rect x="-34" y="-88" width="68" height="74" rx="4" fill="#FFFFFF"/>
<path d="M-24 -78H-4" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>
<path d="M-24 -67H24M-24 -58H24M-24 -49H24M-24 -40H24" stroke="#ACA9C0" stroke-width="3.2" stroke-linecap="round"/>
<path d="M-44 -46L0 -16L44 -46V-6C44 -2 42 0 38 0H-38C-42 0 -44 -2 -44 -6Z" fill="{c}"/>
<path d="M-42 -2L-5 -21C-2 -23 2 -23 5 -21L42 -2C41 -1 40 0 38 0H-38C-40 0 -41 -1 -42 -2Z" fill="{c-}"/>
""", c="peach", c2="coral", desc="ochiq konvertdan chiqib turgan xat")

prop("stamp", 60, 70, """
<rect x="-28" y="-68" width="56" height="66" fill="{c}"/>
<path d="M-28 -68V-2M28 -68V-2" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-dasharray="0 7.3"/>
<path d="M-28 -68H28M-28 -2H28" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-dasharray="0 7"/>
<rect x="-21" y="-61" width="42" height="52" rx="2" fill="{c2}"/>
<circle cx="9" cy="-48" r="6" fill="#FFD25E"/>
<path d="M-21 -26L-8 -44L4 -29L10 -35L21 -23V-9H-21Z" fill="{c3}"/>
<path d="M-8 -44L-1 -35L-6 -32L-10 -36L-14 -36Z" fill="#FFFFFF"/>
<path d="M-21 -18C-10 -24 6 -14 21 -19V-11C21 -10 20 -9 19 -9H-19C-20 -9 -21 -10 -21 -11Z" fill="{c3--}"/>
""", c="white", c2="sky", c3="teal", desc="pochta markasi (manzarali)")

prop("rubber-stamp", 64, 72, """
<path d="M-9 -30C-3 -40 -14 -48 -14 -58C-14 -67 -8 -72 0 -72C8 -72 14 -67 14 -58C14 -48 3 -40 9 -30Z" fill="{c}"/>
<path d="M4 -71C10 -70 14 -65 14 -58C14 -48 3 -40 9 -30H2C-1 -42 8 -50 4 -71Z" fill="{c-}"/>
<path d="M-7 -62C-6 -65 -4 -66 -2 -67" stroke="{c++}" stroke-width="3.5" stroke-linecap="round"/>
<path d="M-26 -22C-26 -28 -22 -32 -16 -32H16C22 -32 26 -28 26 -22V-12H-26Z" fill="{c}"/>
<path d="M12 -32H16C22 -32 26 -28 26 -22V-12H14C16 -20 16 -26 12 -32Z" fill="{c-}"/>
<rect x="-29" y="-14" width="58" height="8" rx="2" fill="#4A4763"/>
<rect x="-31" y="-6" width="62" height="6" rx="3" fill="{c2}"/>
""", hold=(0, -56), c="wood", c2="red", desc="dastali muhr")

prop("signature", 100, 60, """
<path d="M-50 -36C-50 -39 -48 -40 -46 -40H46C48 -40 50 -39 50 -36V-4C50 -1 48 0 46 0H-46C-48 0 -50 -1 -50 -4Z" fill="{c}"/>
<path d="M-50 -7H50V-4C50 -1 48 0 46 0H-46C-48 0 -50 -1 -50 -4Z" fill="{c-}"/>
<path d="M-42 -12H40" stroke="#A9A9BD" stroke-width="2" stroke-linecap="round"/>
<path d="M-40 -17C-32 -34 -25 -40 -25 -32C-25 -24 -36 -12 -30 -14C-24 -16 -22 -28 -17 -27C-13 -26 -20 -15 -14 -17C-9 -19 -9 -26 -5 -25C-1 -24 -6 -16 0 -18C4 -20 5 -22 9 -21" stroke="{c2}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<g transform="translate(9 -21) rotate(46)">
<path d="M0 0L-4 -10H4Z" fill="#CFD2E0"/><path d="M-4 -10H4V-46C4 -49 2 -51 0 -51C-2 -51 -4 -49 -4 -46Z" fill="{c2}"/>
<path d="M1 -10H4V-46C4 -49 2 -51 0 -51L1 -46Z" fill="{c2--}"/><path d="M-4 -30H4" stroke="#FFD25E" stroke-width="3"/>
</g>
""", c="white", c2="navy", desc="qog'ozdagi imzo va ruchka")

prop("sticky-notes", 88, 80, """
<g transform="rotate(-8 -20 -50)"><path d="M-40 -74H4V-30H-40Z" fill="{c2}"/><path d="M-40 -74H4V-67H-40Z" fill="{c2-}"/><path d="M-33 -58H-10M-33 -50H-16" stroke="{c2--}" stroke-width="3" stroke-linecap="round"/></g>
<g transform="rotate(7 24 -46)"><path d="M2 -72H43V-30H2Z" fill="{c3}"/><path d="M2 -72H43V-65H2Z" fill="{c3-}"/><path d="M12 -56H34M16 -48H34" stroke="{c3--}" stroke-width="3" stroke-linecap="round"/></g>
<path d="M-22 -50H26V-10C20 -8 16 -5 14 0H-22Z" fill="{c}"/>
<path d="M-22 -50H26V-42H-22Z" fill="{c-}"/>
<path d="M26 -10C20 -8 16 -5 14 0C13 -6 13 -10 15 -13C19 -13 23 -12 26 -10Z" fill="{c--}"/>
<path d="M-14 -32H17M-14 -23H17M-14 -14H4" stroke="{c--}" stroke-width="3.2" stroke-linecap="round"/>
""", c="yellow", c2="pink", c3="mint", desc="yopishqoq eslatma qog'ozlari")

prop("business-card", 86, 58, """
<g transform="rotate(-7 0 -30)"><rect x="-38" y="-56" width="78" height="46" rx="4" fill="{c2}"/><path d="M-38 -26C-10 -34 20 -14 40 -24V-14C40 -12 38 -10 36 -10H-34C-36 -10 -38 -12 -38 -14Z" fill="{c2-}"/></g>
<rect x="-42" y="-48" width="82" height="48" rx="4" fill="{c-}"/>
<rect x="-42" y="-48" width="82" height="46" rx="4" fill="{c}"/>
<path d="M28 -48H36C38 -48 40 -46 40 -44V-6C40 -4 38 -2 36 -2H28Z" fill="{c2}"/>
<circle cx="-27" cy="-34" r="8" fill="{c2}"/><path d="M-27 -39L-23 -34L-27 -29L-31 -34Z" fill="#FFFFFF"/>
<path d="M-13 -37H14" stroke="#4A4763" stroke-width="4.5" stroke-linecap="round"/>
<path d="M-13 -29H6M-34 -16H8M-34 -9H-6" stroke="#ACA9C0" stroke-width="3" stroke-linecap="round"/>
""", c="white", c2="teal", desc="tashrif qog'ozi")

prop("id-card", 60, 108, """
<path d="M-20 -108L-3 -80M20 -108L3 -80" stroke="{c2}" stroke-width="7"/>
<path d="M20 -108L3 -80" stroke="{c2-}" stroke-width="7"/>
<rect x="-5" y="-84" width="10" height="14" rx="3" fill="#A9A9BD"/>
<rect x="-30" y="-74" width="60" height="74" rx="7" fill="{c-}"/>
<rect x="-30" y="-74" width="57" height="72" rx="7" fill="{c}"/>
<path d="M-30 -67C-30 -71 -27 -74 -23 -74H20C24 -74 27 -71 27 -67V-58H-30Z" fill="{c2}"/>
<rect x="-8" y="-70" width="14" height="4" rx="2" fill="#35314F"/>
<rect x="-17" y="-53" width="32" height="30" rx="4" fill="#CFE5F8"/>
<path d="M-13 -23C-13 -32 -7 -34 -1 -34C5 -34 11 -32 11 -23Z" fill="{c2}"/>
<circle cx="-1" cy="-41" r="7" fill="#F6C4A0"/><path d="M-8 -41C-9 -50 7 -50 6 -41C3 -43 0 -44 -1 -46C-3 -43 -6 -42 -8 -41Z" fill="#7A4D33"/>
<path d="M-15 -15H13M-9 -8H7" stroke="#A19DB8" stroke-width="3.5" stroke-linecap="round"/>
""", hold=(0, -100), c="white", c2="blue", desc="tasmali shaxsiy guvohnoma (beyj)")

prop("certificate", 112, 84, """
<rect x="-56" y="-84" width="112" height="78" rx="4" fill="{c-}"/>
<rect x="-56" y="-84" width="110" height="75" rx="4" fill="{c}"/>
<path d="M-49 -77H47V-16H-49Z" fill="none" stroke="{c2}" stroke-width="3"/>
<path d="M-49 -66V-77H-38M36 -77H47V-66M-38 -16H-49V-27" fill="none" stroke="{c2-}" stroke-width="6"/>
<path d="M-20 -65H18" stroke="#4A4763" stroke-width="6" stroke-linecap="round"/>
<path d="M-32 -53H30M-24 -45H22" stroke="#ACA9C0" stroke-width="3" stroke-linecap="round"/>
<path d="M-35 -29C-30 -36 -27 -36 -28 -31C-29 -27 -24 -33 -20 -31C-18 -29 -14 -32 -12 -31" stroke="#5B8DEF" stroke-width="2.4" stroke-linecap="round" fill="none"/>
<path d="M-37 -24H-8" stroke="#A19DB8" stroke-width="2" stroke-linecap="round"/>
<path d="M20 -24L14 0L25 -6L31 0L33 -20ZM30 -22L33 -1L38 -7L46 -3L38 -26Z" fill="{c3}"/>
<circle cx="29" cy="-29" r="13" fill="{c2}"/><circle cx="29" cy="-29" r="8.5" fill="{c2+}"/>
<path d="M29 -35L31 -31L35 -30L32 -27L33 -23L29 -25L25 -23L26 -27L23 -30L27 -31Z" fill="{c2-}"/>
""", c="ivory", c2="gold", c3="red", desc="muhrli sertifikat/diplom")

prop("scroll", 84, 92, """
<path d="M-32 -82H32V-10H-32Z" fill="{c}"/><path d="M22 -82H32V-10H22Z" fill="{c-}"/>
<path d="M-32 -74H32V-68H-32Z" fill="{c-}"/>
<path d="M-21 -58H16M-21 -49H16M-21 -40H8M-21 -31H16" stroke="{c--}" stroke-width="3.2" stroke-linecap="round"/>
<rect x="-42" y="-88" width="84" height="8" rx="4" fill="{c2}"/><rect x="-42" y="-12" width="84" height="8" rx="4" fill="{c2}"/>
<rect x="-36" y="-92" width="72" height="18" rx="9" fill="{c+}"/><path d="M-36 -82H36C36 -77 32 -74 27 -74H-27C-32 -74 -36 -77 -36 -82Z" fill="{c-}"/>
<rect x="-36" y="-18" width="72" height="18" rx="9" fill="{c+}"/><path d="M-36 -8H36C36 -3 32 0 27 0H-27C-32 0 -36 -3 -36 -8Z" fill="{c-}"/>
<circle cx="12" cy="-24" r="8" fill="#E8596A"/><circle cx="12" cy="-24" r="4.5" fill="#F28C98"/>
""", c="beige", c2="brown", desc="eski o'ram qog'oz, muhr bilan")

prop("calendar", 80, 86, """
<rect x="-40" y="-78" width="80" height="78" rx="8" fill="{c2-}"/>
<rect x="-40" y="-78" width="80" height="74" rx="8" fill="{c2}"/>
<path d="M-40 -70C-40 -75 -37 -78 -32 -78H32C37 -78 40 -75 40 -70V-56H-40Z" fill="{c}"/>
<path d="M28 -78H32C37 -78 40 -75 40 -70V-56H28Z" fill="{c-}"/>
<path d="M-22 -83V-70M22 -83V-70" stroke="#6B6885" stroke-width="6" stroke-linecap="round"/><path d="M-23 -83V-74M21 -83V-74" stroke="#CFD2E0" stroke-width="2" stroke-linecap="round"/>
<path d="M-30 -46H30M-30 -34H30M-30 -22H30M-30 -11H0" stroke="#C6C3D6" stroke-width="7.5" stroke-dasharray="9 8"/>
<circle cx="8" cy="-34" r="9" fill="{c}"/><path d="M4 -34L7 -31L12 -37" stroke="#FFFFFF" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="red", c2="white", desc="taqvim, bir kuni belgilangan")

# --- jild, sumka, idora mebeli ---------------------------------------------------------------------------------

prop("folder", 92, 70, """
<path d="M-46 -62C-46 -66 -44 -68 -40 -68H-16C-12 -68 -11 -60 -6 -60H36C40 -60 42 -58 42 -54V-4H-46Z" fill="{c-}"/>
<rect x="-34" y="-70" width="66" height="40" rx="3" fill="#FFFFFF" transform="rotate(3 0 -50)"/>
<path d="M-24 -59H16M-24 -52H22" stroke="#B4B1C8" stroke-width="3" stroke-linecap="round" transform="rotate(3 0 -50)"/>
<path d="M-40 -46H42C45 -46 46 -44 46 -42L42 -5C42 -2 40 0 36 0H-40C-44 0 -46 -2 -46 -5V-40C-46 -44 -44 -46 -40 -46Z" fill="{c}"/>
<path d="M-46 -8H42L42 -5C42 -2 40 0 36 0H-40C-44 0 -46 -2 -46 -5Z" fill="{c-}"/>
<path d="M-38 -39H36" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
""", c="amber", desc="hujjatlar jildi")

prop("file-cabinet", 112, 206, """
<rect x="-50" y="-8" width="100" height="8" fill="{c--}"/>
<rect x="-56" y="-206" width="112" height="200" rx="7" fill="{c}"/>
<path d="M44 -206H49C53 -206 56 -203 56 -199V-13C56 -9 53 -6 49 -6H44Z" fill="{c-}"/>
<path d="M-50 -201H38" stroke="{c+}" stroke-width="4" stroke-linecap="round"/>
<path d="M-46 -192H36V-134H-46ZM-46 -128H36V-72H-46ZM-46 -66H36V-12H-46Z" fill="{c-}" stroke="{c-}" stroke-width="4" stroke-linejoin="round"/>
<path d="M-46 -192H36V-137H-46ZM-46 -128H36V-75H-46ZM-46 -66H36V-15H-46Z" fill="{c+}" stroke="{c+}" stroke-width="3" stroke-linejoin="round"/>
<path d="M-18 -183H8V-171H-18ZM-18 -119H8V-107H-18ZM-18 -57H8V-45H-18Z" fill="#FFFFFF"/>
<path d="M-13 -177H3M-13 -113H3M-13 -51H3" stroke="{c--}" stroke-width="2.6" stroke-linecap="round"/>
<path d="M-20 -157H10M-20 -93H10M-20 -31H10" stroke="{c--}" stroke-width="7" stroke-linecap="round"/>
<path d="M-19 -159H9M-19 -95H9M-19 -33H9" stroke="#E6E8F1" stroke-width="3" stroke-linecap="round"/>
""", shadow=1, c="grey", desc="uch tortmali hujjat shkafi")

prop("briefcase", 104, 84, """
<path d="M-18 -66V-74C-18 -79 -15 -81 -11 -81H11C15 -81 18 -79 18 -74V-66" stroke="{c--}" stroke-width="6" stroke-linejoin="round" fill="none"/>
<path d="M-52 -58C-52 -64 -48 -68 -42 -68H42C48 -68 52 -64 52 -58V-8C52 -3 49 0 44 0H-44C-49 0 -52 -3 -52 -8Z" fill="{c}"/>
<path d="M40 -68H42C48 -68 52 -64 52 -58V-8C52 -3 49 0 44 0H34C39 0 41 -3 41 -8Z" fill="{c-}"/>
<path d="M-52 -40C-30 -28 30 -28 52 -40V-34C30 -22 -30 -22 -52 -34Z" fill="{c--}"/>
<path d="M-52 -58C-52 -64 -48 -68 -42 -68H42C48 -68 52 -64 52 -58V-39C30 -27 -30 -27 -52 -39Z" fill="{c}"/>
<path d="M41 -68H42C48 -68 52 -64 52 -58V-39C49 -37 45 -36 41 -35Z" fill="{c-}"/>
<rect x="-9" y="-39" width="18" height="17" rx="4" fill="{c2}"/><path d="M0 -33V-28" stroke="{c2--}" stroke-width="4" stroke-linecap="round"/>
<path d="M-43 -54C-43 -58 -40 -60 -36 -60H14" stroke="{c+}" stroke-width="3.5" stroke-linecap="round" fill="none"/>
""", hold=(0, -80), c="brown", c2="gold", desc="portfel, tutqichidan ushlanadi")

prop("backpack", 92, 112, """
<path d="M-12 -98V-104C-12 -113 12 -113 12 -104V-98" stroke="{c--}" stroke-width="6" fill="none"/>
<path d="M-34 -52C-44 -50 -46 -40 -46 -26C-46 -14 -44 -8 -36 -6ZM34 -52C44 -50 46 -40 46 -26C46 -14 44 -8 36 -6Z" fill="{c--}"/>
<path d="M-38 -64C-38 -90 -26 -102 0 -102C26 -102 38 -90 38 -64V-12C38 -4 33 0 26 0H-26C-33 0 -38 -4 -38 -12Z" fill="{c}"/>
<path d="M14 -100C30 -96 38 -84 38 -64V-12C38 -4 33 0 26 0H18C25 0 28 -4 28 -12V-64C28 -82 24 -94 14 -100Z" fill="{c-}"/>
<path d="M-28 -68C-28 -84 -18 -92 0 -92C18 -92 28 -84 28 -68" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M27 -68V-60" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>
<path d="M-29 -42C-29 -47 -26 -50 -21 -50H21C26 -50 29 -47 29 -42V-14C29 -9 26 -6 21 -6H-21C-26 -6 -29 -9 -29 -14Z" fill="{c-}"/>
<path d="M-29 -42C-29 -47 -26 -50 -21 -50H21C26 -50 29 -47 29 -42V-34C16 -26 -16 -26 -29 -34Z" fill="{c2}"/>
<rect x="-6" y="-35" width="12" height="13" rx="4" fill="{c2--}"/>
<circle cx="0" cy="-74" r="8" fill="{c2}"/><path d="M0 -80L2 -76L6 -75L3 -72L4 -68L0 -70L-4 -68L-3 -72L-6 -75L-2 -76Z" fill="#FFFFFF"/>
<path d="M-30 -70C-30 -80 -27 -87 -21 -92" stroke="{c+}" stroke-width="3.5" stroke-linecap="round" fill="none"/>
""", hold=(0, -107), c="coral", c2="yellow", desc="maktab ryukzagi, tepa ilgagidan ushlanadi")

prop("office-desk", 300, 124, """
<rect x="-138" y="-112" width="14" height="112" rx="4" fill="{c2-}"/><rect x="-124" y="-110" width="8" height="106" fill="{c2--}"/>
<path d="M-116 -110H44V-56H-116Z" fill="{c--}"/>
<path d="M44 -112H138V-8H44Z" fill="{c2}"/><path d="M128 -112H138V-8H128Z" fill="{c2-}"/>
<path d="M50 -8H60V0H50ZM122 -8H132V0H122Z" fill="{c2--}"/>
<path d="M53 -100H122V-76H53ZM53 -70H122V-44H53ZM53 -38H122V-14H53Z" fill="{c2+}" stroke="{c2-}" stroke-width="2.5"/>
<path d="M78 -90H97M78 -59H97M78 -28H97" stroke="{c2--}" stroke-width="5" stroke-linecap="round"/>
<path d="M-140 -110H140V-104H-140Z" fill="{c--}" opacity=".55"/>
<rect x="-150" y="-124" width="300" height="16" rx="6" fill="{c}"/>
<path d="M-150 -114H150C150 -110 147 -108 144 -108H-144C-147 -108 -150 -110 -150 -114Z" fill="{c-}"/>
<path d="M-142 -120H120" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
""", shadow=1, c="#C98F62", c2="white", desc="idora stoli, o'ngida tortmalar; usti y=-124")

prop("office-chair", 124, 200, """
<path d="M4 -70V-22" stroke="#6B6885" stroke-width="10"/><path d="M4 -70V-44" stroke="#4A4763" stroke-width="15"/>
<path d="M4 -24L-42 -12M4 -24L50 -12M4 -24L-14 -9M4 -24L24 -9" stroke="#6B6885" stroke-width="8" stroke-linecap="round"/>
<path d="M4 -24L50 -12M4 -24L24 -9" stroke="#4A4763" stroke-width="8" stroke-linecap="round"/>
<circle cx="-43" cy="-7" r="7" fill="#35314F"/><circle cx="-14" cy="-6" r="6" fill="#35314F"/><circle cx="24" cy="-6" r="6" fill="#35314F"/><circle cx="51" cy="-7" r="7" fill="#35314F"/>
<path d="M-6 -68H-28C-42 -68 -50 -78 -50 -92V-120" stroke="#6B6885" stroke-width="9" stroke-linecap="round" fill="none"/>
<path d="M-58 -186C-58 -196 -53 -200 -46 -200C-38 -200 -35 -195 -34 -186C-33 -160 -26 -136 -28 -112C-29 -102 -34 -98 -40 -98C-47 -98 -50 -102 -51 -110C-52 -136 -58 -160 -58 -186Z" fill="{c-}"/>
<path d="M-50 -186C-50 -196 -48 -200 -44 -200C-38 -200 -35 -195 -34 -186C-33 -160 -26 -136 -28 -112C-29 -102 -32 -98 -37 -98C-42 -98 -44 -102 -44 -110C-44 -136 -50 -160 -50 -186Z" fill="{c}"/>
<path d="M-36 -84C-36 -90 -32 -92 -26 -92H44C54 -92 60 -86 60 -78C60 -70 54 -66 46 -66H-26C-32 -66 -36 -70 -36 -76Z" fill="{c}"/>
<path d="M-36 -76C-10 -72 30 -72 60 -79C60 -70 54 -66 46 -66H-26C-32 -66 -36 -70 -36 -76Z" fill="{c-}"/>
<path d="M22 -74V-116" stroke="#4A4763" stroke-width="7"/><path d="M-14 -120H34" stroke="#35314F" stroke-width="10" stroke-linecap="round"/>
<path d="M-24 -86H36" stroke="{c+}" stroke-width="3.5" stroke-linecap="round"/><path d="M-43 -188C-42 -170 -38 -150 -37 -134" stroke="{c+}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", shadow=1, c="blue", desc="g'ildirakli idora kursisi, yon tomondan (o'ngga qaragan), o'rindiq y=-92")

# --- doskalar va jadvallar -------------------------------------------------------------------------------------

prop("blackboard", 344, 214, """
<rect x="-168" y="-214" width="336" height="204" rx="8" fill="{c2}"/>
<path d="M-168 -22H168V-18C168 -14 164 -10 160 -10H-160C-164 -10 -168 -14 -168 -18Z" fill="{c2-}"/>
<path d="M-160 -209H160" stroke="{c2+}" stroke-width="4" stroke-linecap="round"/>
<rect x="-156" y="-202" width="312" height="178" rx="3" fill="{c}"/>
<path d="M-156 -202H156V-194H-148V-24H-156Z" fill="{c--}"/>
<path d="M-110 -150C-60 -172 -10 -150 40 -168M-70 -92C-20 -112 50 -88 110 -108" stroke="{c+}" stroke-width="22" stroke-linecap="round" opacity=".22" fill="none"/>
<path d="M112 -194H138L-8 -24H-34Z" fill="{c+}" opacity=".14"/>
<rect x="-172" y="-16" width="344" height="12" rx="5" fill="{c2}"/><rect x="-168" y="-6" width="336" height="6" rx="3" fill="{c2--}"/>
<rect x="-118" y="-22" width="28" height="7" rx="3" fill="#FFFFFF"/><rect x="-82" y="-22" width="20" height="7" rx="3" fill="#FFD25E"/>
<rect x="78" y="-22" width="44" height="7" rx="2" fill="#CFD2E0"/><rect x="78" y="-32" width="44" height="11" rx="4" fill="#E8596A"/>
""", c="#33705A", c2="#B07A50", desc="bo'sh sinf doskasi (devorga); ichi 312x178, y -202..-24")

prop("whiteboard", 344, 214, """
<rect x="-168" y="-214" width="336" height="204" rx="10" fill="{c2}"/>
<path d="M-168 -24H168V-20C168 -14 164 -10 158 -10H-158C-164 -10 -168 -14 -168 -20Z" fill="{c2-}"/>
<rect x="-157" y="-203" width="314" height="180" rx="4" fill="{c}"/>
<path d="M-157 -203H157V-197H-151V-23H-157Z" fill="{c-}"/>
<path d="M92 -197H128L-20 -23H-56ZM140 -197H152L4 -23H-8Z" fill="{c2}" opacity=".28"/>
<path d="M-168 -194V-204C-168 -210 -164 -214 -158 -214H-148ZM168 -194V-204C168 -210 164 -214 158 -214H148Z" fill="{c2--}"/>
<rect x="-110" y="-16" width="220" height="10" rx="4" fill="{c2-}"/><rect x="-106" y="-8" width="212" height="8" rx="4" fill="{c2--}"/>
<path d="M-90 -19H-62" stroke="#E8596A" stroke-width="7" stroke-linecap="round"/><path d="M-46 -19H-18" stroke="#5B8DEF" stroke-width="7" stroke-linecap="round"/><path d="M-2 -19H26" stroke="#46AB79" stroke-width="7" stroke-linecap="round"/>
<path d="M-70 -19H-62M-26 -19H-18M18 -19H26" stroke="#35314F" stroke-width="7" stroke-linecap="round" opacity=".35"/>
<rect x="52" y="-26" width="38" height="11" rx="4" fill="#4A4763"/><rect x="52" y="-18" width="38" height="4" fill="#CFD2E0"/>
""", c="white", c2="silver", desc="bo'sh oq doska (devorga); ichi 314x180, y -203..-23")

prop("pin-board", 260, 182, """
<rect x="-130" y="-182" width="260" height="182" rx="9" fill="{c2}"/>
<path d="M-130 -12H130V-9C130 -4 126 0 121 0H-121C-126 0 -130 -4 -130 -9Z" fill="{c2-}"/>
<rect x="-118" y="-170" width="236" height="158" rx="3" fill="{c}"/>
<path d="M-118 -170H118V-164H-112V-12H-118Z" fill="{c-}"/>
<path d="M-92 -30H-92M-20 -26H-20M100 -152H100M8 -150H8M-104 -92H-104M62 -24H62M106 -70H106M-34 -86H-34" stroke="{c--}" stroke-width="5" stroke-linecap="round" opacity=".6"/>
<g transform="rotate(-4 -68 -122)"><path d="M-98 -152H-42V-96H-98Z" fill="#FFD25E"/><path d="M-88 -132H-54M-88 -122H-54M-88 -112H-66" stroke="#C99A2E" stroke-width="4" stroke-linecap="round"/></g>
<g transform="rotate(3 26 -110)"><path d="M-10 -146H60V-76H-10Z" fill="#FFFFFF"/><path d="M-3 -139H53V-92H-3Z" fill="#9FD3F5"/><path d="M-3 -104L14 -122L28 -108L37 -116L53 -100V-92H-3Z" fill="#46AB79"/><circle cx="40" cy="-128" r="5" fill="#FFD25E"/></g>
<g transform="rotate(5 -60 -52)"><path d="M-90 -76H-28V-26H-90Z" fill="#FFFFFF"/><path d="M-81 -58H-38M-81 -48H-38M-81 -38H-54" stroke="#ACA9C0" stroke-width="4" stroke-linecap="round"/></g>
<g transform="rotate(-5 88 -58)"><path d="M70 -86H106V-40H70Z" fill="#F59CBB"/><path d="M78 -66H98M78 -56H92" stroke="#B5607F" stroke-width="4" stroke-linecap="round"/></g>
<path d="M-6 -62H42V-24H-6Z" fill="#A3D5B3"/>
<circle cx="-70" cy="-148" r="6" fill="#E8596A"/><circle cx="25" cy="-142" r="6" fill="#5B8DEF"/><circle cx="-58" cy="-72" r="6" fill="#46AB79"/><circle cx="87" cy="-82" r="6" fill="#6542F5"/><circle cx="18" cy="-58" r="6" fill="#FF8A73"/>
""", c="tan", c2="brown", desc="devordagi probka taxta, qadalgan qog'ozlar bilan")

prop("chart-up", 116, 94, """
<rect x="-58" y="-94" width="116" height="94" rx="9" fill="{c2-}"/><rect x="-58" y="-94" width="116" height="90" rx="9" fill="{c2}"/>
<path d="M-40 -68H46M-40 -51H46M-40 -34H46" stroke="{c2-}" stroke-width="2.5"/>
<path d="M-42 -22L-22 -40L-6 -32L14 -56L44 -78V-17H-42Z" fill="{c}" opacity=".22"/>
<path d="M-42 -82V-17H46" stroke="#8D8BA6" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-38 -26L-21 -41L-5 -33L14 -57L37 -74" stroke="{c}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M28 -83L48 -83L43 -63Z" fill="{c}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>
<circle cx="-21" cy="-41" r="5" fill="{c-}"/><circle cx="-5" cy="-33" r="5" fill="{c-}"/><circle cx="14" cy="-57" r="5" fill="{c-}"/>
""", c="green", c2="white", desc="o'sib borayotgan chiziqli grafik")

prop("chart-down", 116, 94, """
<rect x="-58" y="-94" width="116" height="94" rx="9" fill="{c2-}"/><rect x="-58" y="-94" width="116" height="90" rx="9" fill="{c2}"/>
<path d="M-40 -68H46M-40 -51H46M-40 -34H46" stroke="{c2-}" stroke-width="2.5"/>
<path d="M-42 -80L-22 -62L-6 -68L14 -46L42 -28V-17H-42Z" fill="{c}" opacity=".22"/>
<path d="M-42 -82V-17H46" stroke="#8D8BA6" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-36 -76L-21 -61L-5 -68L14 -46L36 -32" stroke="{c}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M28 -25L48 -25L41 -44Z" fill="{c}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>
<circle cx="-21" cy="-61" r="5" fill="{c-}"/><circle cx="-5" cy="-68" r="5" fill="{c-}"/><circle cx="14" cy="-46" r="5" fill="{c-}"/>
""", c="red", c2="white", desc="pasayayotgan chiziqli grafik")

prop("bar-chart", 116, 94, """
<rect x="-58" y="-94" width="116" height="94" rx="9" fill="#E1DFE8"/><rect x="-58" y="-94" width="116" height="90" rx="9" fill="#FFFFFF"/>
<path d="M-42 -70H46M-42 -52H46M-42 -34H46" stroke="#E1DFE8" stroke-width="2.5"/>
<path d="M-35 -17V-38C-35 -40 -34 -41 -32 -41H-22C-20 -41 -19 -40 -19 -38V-17Z" fill="{c2}"/><path d="M-24 -41H-22C-20 -41 -19 -40 -19 -38V-17H-24Z" fill="{c2-}"/>
<path d="M-13 -17V-57C-13 -59 -12 -60 -10 -60H0C2 -60 3 -59 3 -57V-17Z" fill="{c}"/><path d="M-2 -60H0C2 -60 3 -59 3 -57V-17H-2Z" fill="{c-}"/>
<path d="M9 -17V-47C9 -49 10 -50 12 -50H22C24 -50 25 -49 25 -47V-17Z" fill="{c3}"/><path d="M20 -50H22C24 -50 25 -49 25 -47V-17H20Z" fill="{c3-}"/>
<path d="M31 -17V-77C31 -79 32 -80 34 -80H42C44 -80 45 -79 45 -77V-17Z" fill="#46AB79"/><path d="M41 -80H42C44 -80 45 -79 45 -77V-17H41Z" fill="#429774"/>
<path d="M-44 -82V-17H48" stroke="#8D8BA6" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="blue", c2="yellow", c3="coral", desc="ustunli diagramma")

prop("pie-chart", 98, 96, """
<path d="M-6 -44V-87A43 43 0 0 0 -39 -16Z" fill="{c}"/>
<path d="M-6 -87A43 43 0 0 0 -39 -16L-34 -20A36 36 0 0 1 -6 -80Z" fill="{c+}" opacity=".7"/>
<path d="M-6 -42L-38 -13A43 43 0 0 0 26 -13Z" fill="{c3}"/>
<path d="M-38 -13A43 43 0 0 0 26 -13L20 -18A35 35 0 0 1 -32 -18Z" fill="{c3-}"/>
<path d="M2 -49V-95A46 46 0 0 1 36 -18Z" fill="{c2}"/>
<path d="M41 -73A46 46 0 0 1 36 -18L30 -23A38 38 0 0 0 34 -69Z" fill="{c2-}"/>
<path d="M9 -87C16 -86 22 -83 27 -79" stroke="{c2++}" stroke-width="3.5" stroke-linecap="round" fill="none"/>
""", c="blue", c2="amber", c3="mint", desc="doiraviy diagramma, bir bo'lagi ajralgan")

prop("clipboard", 68, 92, """
<rect x="-34" y="-84" width="68" height="84" rx="8" fill="{c-}"/><rect x="-34" y="-84" width="64" height="81" rx="8" fill="{c}"/>
<rect x="-26" y="-75" width="49" height="66" rx="3" fill="#FFFFFF"/><path d="M-26 -14H23V-12C23 -10 22 -9 20 -9H-23C-25 -9 -26 -10 -26 -12Z" fill="#E1DFE8"/>
<path d="M-18 -58H15M-18 -49H15M-18 -40H8M-18 -31H15M-18 -22H2" stroke="#ACA9C0" stroke-width="3.5" stroke-linecap="round"/>
<path d="M-18 -78C-18 -82 -15 -84 -11 -84H-8C-8 -95 5 -95 5 -84H8C12 -84 15 -82 15 -78V-70H-18Z" fill="{c2}"/>
<path d="M-18 -75H15V-70H-18Z" fill="{c2--}"/><circle cx="-1.5" cy="-85" r="3" fill="#FFFFFF"/>
""", hold=(0, -14), c="brown", c2="grey", desc="qisqichli planshet va qog'oz")

prop("flipchart", 190, 290, """
<path d="M-50 -210L-76 0M50 -210L76 0" stroke="{c2}" stroke-width="9" stroke-linecap="round"/><path d="M0 -210V-14" stroke="{c2-}" stroke-width="8" stroke-linecap="round"/>
<rect x="-84" y="-282" width="168" height="196" rx="6" fill="{c2-}"/>
<path d="M-76 -270H76V-94L52 -92H-76Z" fill="{c-}"/>
<path d="M-76 -270H72V-112C62 -110 56 -104 54 -97H-76Z" fill="{c}"/>
<path d="M72 -112C62 -110 56 -104 54 -97C52 -108 53 -114 57 -119C62 -119 68 -116 72 -112Z" fill="{c--}"/>
<rect x="-90" y="-290" width="180" height="22" rx="8" fill="{c2}"/><path d="M-80 -284H60" stroke="{c2+}" stroke-width="4" stroke-linecap="round"/>
<circle cx="-54" cy="-274" r="5" fill="#4A4763"/><circle cx="54" cy="-274" r="5" fill="#4A4763"/>
<rect x="-88" y="-90" width="176" height="10" rx="4" fill="{c2}"/>
<path d="M-60 -94H-34" stroke="#E8596A" stroke-width="7" stroke-linecap="round"/><path d="M-22 -94H4" stroke="#5B8DEF" stroke-width="7" stroke-linecap="round"/>
""", shadow=1, c="white", c2="grey", desc="oyoqli flipchart, bo'sh varaq y -268..-97")

# --- jo'g'rofiya va ilm asboblari ------------------------------------------------------------------------------

prop("globe", 88, 114, """
<path d="M-28 -6C-28 -11 -14 -14 0 -14C14 -14 28 -11 28 -6V-3C28 -1 27 0 25 0H-25C-27 0 -28 -1 -28 -3Z" fill="{c2}"/><path d="M-28 -5H28V-3C28 -1 27 0 25 0H-25C-27 0 -28 -1 -28 -3Z" fill="{c2-}"/>
<path d="M-5 -28H5V-10H-5Z" fill="{c2-}"/>
<path d="M22 -108A46 46 0 1 1 -32 -34" stroke="{c2}" stroke-width="6" stroke-linecap="round" fill="none"/>
<circle cx="22" cy="-108" r="5" fill="{c2-}"/><circle cx="-32" cy="-34" r="5" fill="{c2-}"/>
<circle cx="-4" cy="-70" r="38" fill="{c}"/>
<path d="M-34 -92C-28 -102 -16 -108 -6 -108C-2 -104 -8 -100 -6 -96C-3 -92 -10 -88 -14 -88C-18 -86 -14 -82 -18 -80C-24 -80 -28 -86 -34 -92Z" fill="{c3}"/>
<path d="M-20 -74C-12 -78 -4 -74 -2 -68C0 -62 -8 -58 -9 -50C-10 -44 -14 -40 -17 -42C-20 -48 -24 -68 -20 -74Z" fill="{c3}"/>
<path d="M12 -96C18 -98 26 -92 29 -86C34 -78 34 -72 33 -66C28 -64 26 -72 20 -70C12 -68 6 -76 8 -82C9 -88 6 -92 12 -96ZM16 -58C22 -60 26 -56 24 -50C20 -44 14 -44 13 -50Z" fill="{c3}"/>
<path d="M14 -103C27 -97 34 -84 34 -70C34 -49 17 -32 -4 -32C-13 -32 -21 -35 -27 -40C2 -38 26 -62 14 -103Z" fill="#2B1F5C" opacity=".16"/>
<path d="M-34 -72C-34 -82 -30 -90 -24 -95" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".55" fill="none"/>
""", hold=(0, -12), c="#6FB3F2", c2="gold", c3="green", desc="taglikli globus")

prop("map", 116, 82, """
<path d="M-58 -70L-29 -80V-10L-58 0Z" fill="{c}"/><path d="M-29 -80L0 -70V0L-29 -10Z" fill="{c-}"/>
<path d="M0 -70L29 -80V-10L0 0Z" fill="{c}"/><path d="M29 -80L58 -70V0L29 -10Z" fill="{c-}"/>
<path d="M-58 -30C-48 -36 -40 -26 -29 -30V-10L-58 0Z" fill="{c2}"/><path d="M-29 -30C-18 -32 -14 -18 0 -16V0L-29 -10Z" fill="{c2-}"/><path d="M0 -16C6 -14 10 -10 12 -4L0 0Z" fill="{c2}"/>
<path d="M29 -80L58 -70V-48C46 -48 40 -58 29 -58Z" fill="{c3-}"/><path d="M29 -80L10 -73C12 -62 20 -58 29 -58Z" fill="{c3}"/>
<path d="M-58 -54L-29 -62L0 -50L29 -44L58 -32" stroke="#FFFFFF" stroke-width="4" fill="none"/>
<path d="M-46 -16L-36 -34L-14 -38L2 -30L18 -36" stroke="#E8596A" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="6 6" fill="none"/>
<circle cx="-46" cy="-15" r="4.5" fill="#E8596A"/>
<path d="M22 -30C13 -42 10 -47 10 -53C10 -60 15 -65 22 -65C29 -65 34 -60 34 -53C34 -47 31 -42 22 -30Z" fill="#E8596A"/><circle cx="22" cy="-53" r="4.5" fill="#FFFFFF"/>
""", c="cream", c2="sky", c3="mint", desc="buklangan xarita, yo'l va belgi bilan")

prop("map-pin", 52, 78, """
<ellipse cx="0" cy="-5" rx="18" ry="5" fill="#2B1F5C" opacity=".18"/>
<path d="M0 -4C-18 -28 -26 -40 -26 -52C-26 -67 -15 -78 0 -78C15 -78 26 -67 26 -52C26 -40 18 -28 0 -4Z" fill="{c}"/>
<path d="M8 -77C19 -73 26 -64 26 -52C26 -40 18 -28 0 -4C10 -26 18 -40 18 -54C18 -64 15 -72 8 -77Z" fill="{c-}"/>
<circle cx="0" cy="-52" r="11" fill="{c2}"/>
<path d="M-19 -52C-19 -61 -14 -68 -7 -70" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="red", c2="white", desc="joylashuv belgisi")

prop("microscope", 88, 124, """
<path d="M-40 -8C-40 -13 -37 -16 -32 -16H34C39 -16 42 -13 42 -8V-3C42 -1 41 0 39 0H-37C-39 0 -40 -1 -40 -3Z" fill="{c}"/><path d="M-40 -5H42V-3C42 -1 41 0 39 0H-37C-39 0 -40 -1 -40 -3Z" fill="{c-}"/>
<path d="M4 -86C34 -84 46 -54 34 -30C31 -23 26 -19 20 -16H4C18 -24 26 -36 24 -50C22 -62 14 -70 0 -70Z" fill="{c}"/>
<path d="M18 -82C38 -72 45 -50 34 -30C31 -23 26 -19 20 -16H12C36 -32 36 -62 18 -82Z" fill="{c-}"/>
<rect x="-36" y="-40" width="58" height="8" rx="3" fill="#4A4763"/><path d="M-16 -43H12" stroke="{c3}" stroke-width="4" stroke-linecap="round"/>
<path d="M-10 -32H6V-26H-10Z" fill="#CFD2E0"/>
<circle cx="28" cy="-34" r="8" fill="{c2}"/><circle cx="28" cy="-34" r="3.5" fill="{c2--}"/>
<g transform="rotate(-18 -6 -80)">
<rect x="-14" y="-62" width="8" height="16" rx="2" fill="#A9A9BD"/><rect x="-5" y="-62" width="7" height="11" rx="2" fill="#8D8BA6"/>
<rect x="-18" y="-72" width="24" height="12" rx="4" fill="#4A4763"/>
<rect x="-16" y="-110" width="20" height="40" rx="3" fill="{c2}"/><path d="M-3 -110H1C3 -110 4 -109 4 -107V-73C4 -71 3 -70 1 -70H-3Z" fill="{c2-}"/>
<rect x="-13" y="-122" width="14" height="13" rx="3" fill="#4A4763"/><rect x="-17" y="-96" width="22" height="6" rx="2" fill="{c}"/>
</g>
""", hold=(34, -58), c="blue", c2="white", c3="mint", desc="mikroskop")

prop("telescope", 170, 220, """
<path d="M-4 -128L-46 -4M-4 -128L42 -4" stroke="{c2}" stroke-width="9" stroke-linecap="round"/><path d="M-4 -128L4 -10" stroke="{c2-}" stroke-width="8" stroke-linecap="round"/>
<path d="M-28 -58H18" stroke="{c2-}" stroke-width="5"/>
<path d="M-50 -4H-41M37 -4H46M0 -8H8" stroke="#35314F" stroke-width="8" stroke-linecap="round"/>
<path d="M-14 -138H8L4 -120H-10Z" fill="#4A4763"/>
<g transform="translate(-4 -150) rotate(-32)">
<rect x="-86" y="-8" width="16" height="16" rx="4" fill="#35314F"/><rect x="-72" y="-10" width="38" height="20" rx="3" fill="{c-}"/>
<rect x="-40" y="-15" width="62" height="30" rx="4" fill="{c}"/><path d="M-40 6H22V11C22 14 20 15 18 15H-36C-38 15 -40 14 -40 11Z" fill="{c-}"/>
<rect x="16" y="-20" width="62" height="40" rx="4" fill="{c}"/><path d="M16 8H78V16C78 19 76 20 74 20H20C18 20 16 19 16 16Z" fill="{c-}"/>
<rect x="72" y="-23" width="13" height="46" rx="5" fill="{c3}"/><rect x="-42" y="-17" width="8" height="34" rx="3" fill="{c3}"/><rect x="12" y="-22" width="8" height="44" rx="3" fill="{c3}"/>
<path d="M28 -12H62M-26 -8H4" stroke="{c++}" stroke-width="4" stroke-linecap="round"/>
<rect x="-24" y="-25" width="34" height="8" rx="3" fill="#4A4763"/>
</g>
<circle cx="-4" cy="-136" r="8" fill="{c3}"/>
""", shadow=1, c="navy", c2="brown", c3="gold", desc="uch oyoqli teleskop, o'ngga-yuqoriga qaragan; ko'z joyi chapda y=-104")

prop("test-tube", 34, 90, """
<path d="M-12 -84H12V-12C12 -5 7 0 0 0C-7 0 -12 -5 -12 -12Z" fill="#DCEBF7"/>
<path d="M-12 -52C-6 -56 4 -48 12 -52V-12C12 -5 7 0 0 0C-7 0 -12 -5 -12 -12Z" fill="{c}"/>
<path d="M5 -50C8 -50 10 -51 12 -52V-12C12 -5 7 0 0 0C4 -3 5 -7 5 -12Z" fill="{c-}"/>
<path d="M5 -84H12V-52C10 -51 8 -50 5 -50Z" fill="#B9CFE4"/>
<rect x="-16" y="-90" width="32" height="9" rx="4" fill="#BFD6EA"/><path d="M-12 -87H4" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round"/>
<circle cx="-2" cy="-36" r="3.5" fill="{c++}"/><circle cx="2" cy="-22" r="2.5" fill="{c++}"/><circle cx="-4" cy="-14" r="2" fill="{c++}"/>
<path d="M-7 -74V-20" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity=".7"/>
""", hold=(0, -70), c="magenta", desc="suyuqlikli probirka; c — suyuqlik")

prop("flask", 76, 90, """
<path d="M-11 -84H11V-54L36 -12C40 -5 36 0 29 0H-29C-36 0 -40 -5 -36 -12L-11 -54Z" fill="#DCEBF7"/>
<path d="M5 -84H11V-54L36 -12C40 -5 36 0 29 0H18C25 0 27 -5 24 -11L5 -52Z" fill="#B9CFE4"/>
<path d="M-23 -34C-14 -39 -6 -29 4 -33C12 -36 18 -35 23 -34L36 -12C40 -5 36 0 29 0H-29C-36 0 -40 -5 -36 -12Z" fill="{c}"/>
<path d="M14 -35C18 -35 21 -34 23 -34L36 -12C40 -5 36 0 29 0H18C25 0 27 -5 24 -11Z" fill="{c-}"/>
<circle cx="-10" cy="-20" r="5" fill="{c++}"/><circle cx="4" cy="-12" r="3.5" fill="{c++}"/><circle cx="8" cy="-24" r="2.5" fill="{c++}"/><circle cx="-1" cy="-46" r="3" fill="{c+}"/>
<rect x="-16" y="-90" width="32" height="9" rx="4" fill="#BFD6EA"/><path d="M-12 -87H4" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round"/>
<path d="M-5 -76V-53L-28 -14" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" opacity=".7" fill="none"/>
""", hold=(0, -66), c="green", desc="kimyo kolbasi; c — suyuqlik")

prop("magnet", 82, 90, """
<path d="M-32 -62H-12V-32C-12 -15 12 -15 12 -32V-62H32V-32C32 11 -32 11 -32 -32Z" fill="{c}"/>
<path d="M22 -62H32V-32C32 -10 17 0 0 0C14 -5 22 -14 22 -32Z" fill="{c-}"/>
<path d="M-32 -62H-12V-46H-32ZM12 -62H32V-46H12Z" fill="{c2}"/><path d="M22 -62H32V-46H22ZM-16 -62H-12V-46H-16Z" fill="{c2-}"/>
<path d="M-26 -40V-30C-26 -22 -23 -16 -18 -12" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-22 -70L-26 -76L-18 -80L-22 -88M22 -70L18 -76L26 -80L22 -88M-36 -68L-40 -76M36 -68L40 -76M-7 -70L-5 -78M7 -70L5 -78" stroke="{c3}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", hold=(0, -8), c="red", c2="silver", c3="amber", desc="taqa shaklidagi magnit, qutblari yuqorida")

prop("compass-tool", 60, 104, """
<path d="M-26 -4C-10 0 14 0 27 -10" stroke="{c2}" stroke-width="3" stroke-linecap="round" stroke-dasharray="6 5" fill="none"/>
<path d="M-4 -84L-22 -20L-25 -4L-17 -18L4 -80Z" fill="#CFD2E0"/><path d="M0 -82L-20 -14L-25 -4L-17 -18L4 -80Z" fill="#A9A9BD"/>
<path d="M4 -84L18 -36L10 -33L-4 -80Z" fill="#CFD2E0"/>
<path d="M9 -44L18 -47L27 -20L25 -9L17 -17Z" fill="{c}"/><path d="M14 -46L18 -47L27 -20L25 -9L22 -18Z" fill="{c-}"/><path d="M17 -17L25 -9L27 -20C24 -21 19 -19 17 -17Z" fill="#F5D9B0"/><path d="M22 -12L25 -9L26 -14Z" fill="#35314F"/>
<rect x="6" y="-44" width="17" height="8" rx="3" fill="#6B6885" transform="rotate(-18 14 -40)"/>
<path d="M-13 -48H8" stroke="#8D8BA6" stroke-width="4" stroke-linecap="round"/>
<rect x="-4" y="-104" width="8" height="16" rx="3" fill="#6B6885"/>
<circle cx="0" cy="-82" r="11" fill="{c2}"/><circle cx="0" cy="-82" r="5" fill="{c2++}"/>
""", hold=(0, -98), c="yellow", c2="blue", desc="sirkul (doira chizadigan)")

prop("set-square", 92, 84, """
<path d="M-46 -80C-46 -84 -42 -85 -40 -82L44 -5C47 -2 46 0 42 0H-42C-45 0 -46 -1 -46 -4ZM-29 -48V-17H5Z" fill="{c}" fill-rule="evenodd"/>
<path d="M-46 -7H42L44 -5C47 -2 46 0 42 0H-42C-45 0 -46 -1 -46 -4ZM-29 -48L-24 -43V-17H-29Z" fill="{c-}"/>
<path d="M-34 -7V-13M-24 -7V-11M-14 -7V-13M-4 -7V-11M6 -7V-13M16 -7V-11M26 -7V-13M-46 -18H-40M-46 -28H-42M-46 -38H-40M-46 -48H-42M-46 -58H-40" stroke="{c--}" stroke-width="2"/>
<path d="M-36 -69L-24 -58" stroke="{c++}" stroke-width="3" stroke-linecap="round"/>
""", c="teal", desc="uchburchak chizg'ich")

prop("calculator", 62, 88, """
<rect x="-31" y="-88" width="62" height="88" rx="9" fill="{c-}"/><rect x="-31" y="-88" width="62" height="83" rx="9" fill="{c}"/>
<rect x="-23" y="-80" width="46" height="20" rx="4" fill="#CFE8D8"/><path d="M-23 -76C-23 -79 -21 -80 -19 -80H19C21 -80 23 -79 23 -76Z" fill="#A9CDB8"/>
<path d="M4 -68H17" stroke="#4A6B5C" stroke-width="4" stroke-linecap="round"/>
<path d="M-18 -48H-17M-6 -48H-5M6 -48H7M-18 -36H-17M-6 -36H-5M6 -36H7M-18 -24H-17M-6 -24H-5M6 -24H7M-18 -12H-5M6 -12H7" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round"/>
<path d="M18 -48H19M18 -36H19" stroke="{c2}" stroke-width="9" stroke-linecap="round"/><path d="M18.5 -24V-12" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>
""", c="charcoal", c2="orange", desc="kalkulyator")

prop("abacus", 110, 88, """
<path d="M-46 -72H46M-46 -54H46M-46 -36H46M-46 -18H46" stroke="#A9A9BD" stroke-width="3"/>
<g fill="#E8596A"><ellipse cx="-39" cy="-72" rx="5.5" ry="8"/><ellipse cx="-28" cy="-72" rx="5.5" ry="8"/><ellipse cx="-17" cy="-72" rx="5.5" ry="8"/><ellipse cx="28" cy="-72" rx="5.5" ry="8"/><ellipse cx="39" cy="-72" rx="5.5" ry="8"/></g>
<g fill="#FFD25E"><ellipse cx="-39" cy="-54" rx="5.5" ry="8"/><ellipse cx="6" cy="-54" rx="5.5" ry="8"/><ellipse cx="17" cy="-54" rx="5.5" ry="8"/><ellipse cx="28" cy="-54" rx="5.5" ry="8"/><ellipse cx="39" cy="-54" rx="5.5" ry="8"/></g>
<g fill="#46AB79"><ellipse cx="-39" cy="-36" rx="5.5" ry="8"/><ellipse cx="-28" cy="-36" rx="5.5" ry="8"/><ellipse cx="-17" cy="-36" rx="5.5" ry="8"/><ellipse cx="-6" cy="-36" rx="5.5" ry="8"/><ellipse cx="39" cy="-36" rx="5.5" ry="8"/></g>
<g fill="#5B8DEF"><ellipse cx="-39" cy="-18" rx="5.5" ry="8"/><ellipse cx="-28" cy="-18" rx="5.5" ry="8"/><ellipse cx="17" cy="-18" rx="5.5" ry="8"/><ellipse cx="28" cy="-18" rx="5.5" ry="8"/><ellipse cx="39" cy="-18" rx="5.5" ry="8"/></g>
<rect x="-55" y="-88" width="10" height="88" rx="5" fill="{c}"/><rect x="45" y="-88" width="10" height="88" rx="5" fill="{c-}"/>
<rect x="-52" y="-88" width="104" height="9" rx="4" fill="{c}"/><rect x="-52" y="-9" width="104" height="9" rx="4" fill="{c-}"/>
<path d="M-44 -85H36" stroke="{c+}" stroke-width="2.5" stroke-linecap="round"/>
""", c="#B07A50", desc="rangli donali cho't")

# --- mukofot, vaqt, turli buyumlar -----------------------------------------------------------------------------

prop("medal", 60, 96, """
<path d="M-26 -96H-8L10 -48L-4 -42Z" fill="{c2-}"/><path d="M26 -96H8L-10 -48L4 -42Z" fill="{c2}"/>
<path d="M20 -96H14L-6 -46L-2 -44ZM-20 -96H-14L-2 -64L-5 -57Z" fill="#FFFFFF" opacity=".75"/>
<rect x="-7" y="-55" width="14" height="9" rx="3" fill="{c-}"/>
<circle cx="0" cy="-26" r="26" fill="{c-}"/><circle cx="0" cy="-26" r="26" fill="{c}"/>
<path d="M12 -49C20 -45 26 -36 26 -26C26 -12 14 0 0 0C-6 0 -11 -2 -15 -5C10 -4 22 -26 12 -49Z" fill="{c-}"/>
<circle cx="0" cy="-26" r="18" fill="{c+}"/>
<path d="M0 -40L4 -31L14 -30L7 -23L9 -13L0 -18L-9 -13L-7 -23L-14 -30L-4 -31Z" fill="{c-}"/>
""", hold=(0, -92), c="gold", c2="blue", desc="lentali medal")

prop("trophy", 88, 100, """
<path d="M-26 -86H-40C-42 -66 -34 -54 -18 -52M26 -86H40C42 -66 34 -54 18 -52" stroke="{c-}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-6 -44H6L10 -22H-10Z" fill="{c-}"/>
<path d="M-28 -96H28C28 -66 20 -42 0 -40C-20 -42 -28 -66 -28 -96Z" fill="{c}"/>
<path d="M14 -96H28C28 -66 20 -42 0 -40C12 -50 16 -72 14 -96Z" fill="{c-}"/>
<rect x="-32" y="-100" width="64" height="8" rx="4" fill="{c+}"/>
<path d="M-3 -84L1 -76L10 -75L3 -69L5 -60L-3 -65L-11 -60L-9 -69L-16 -75L-7 -76Z" fill="{c++}"/>
<path d="M-21 -86C-21 -76 -19 -68 -16 -62" stroke="{c++}" stroke-width="3.5" stroke-linecap="round" fill="none"/>
<path d="M-16 -26H16L20 -18H-20Z" fill="{c}"/>
<path d="M-24 -18H24C26 -18 27 -17 27 -15V0H-27V-15C-27 -17 -26 -18 -24 -18Z" fill="{c2}"/><path d="M14 -18H24C26 -18 27 -17 27 -15V0H14Z" fill="{c2-}"/>
<rect x="-12" y="-13" width="24" height="8" rx="2" fill="{c+}"/>
""", hold=(0, -30), c="gold", c2="wood", desc="oltin kubok")

prop("hourglass", 62, 96, """
<path d="M-21 -86H21C21 -66 6 -56 5 -48C6 -40 21 -30 21 -10H-21C-21 -30 -6 -40 -5 -48C-6 -56 -21 -66 -21 -86Z" fill="#DCEBF7"/>
<path d="M12 -86H21C21 -66 6 -56 5 -48C6 -40 21 -30 21 -10H12C12 -30 1 -40 1 -48C1 -56 12 -66 12 -86Z" fill="#B9CFE4"/>
<path d="M-17 -72C-8 -69 8 -69 17 -72C13 -61 3 -56 2 -48H-2C-3 -56 -13 -61 -17 -72Z" fill="{c2}"/>
<path d="M0 -50V-24" stroke="{c2}" stroke-width="3"/>
<path d="M-20 -10C-18 -18 -8 -20 0 -30C8 -20 18 -18 20 -10Z" fill="{c2}"/><path d="M0 -30C8 -20 18 -18 20 -10H8C8 -18 4 -24 0 -30Z" fill="{c2-}"/>
<path d="M-15 -80C-14 -74 -12 -70 -9 -66M-15 -16C-15 -22 -12 -27 -9 -31" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-27 -88V-8M27 -88V-8" stroke="{c-}" stroke-width="5"/>
<rect x="-31" y="-96" width="62" height="11" rx="5" fill="{c}"/><rect x="-31" y="-11" width="62" height="11" rx="5" fill="{c}"/>
<path d="M-31 -5H31C31 -2 29 0 26 0H-26C-29 0 -31 -2 -31 -5ZM-31 -90H31C31 -87 29 -85 26 -85H-26C-29 -85 -31 -87 -31 -90Z" fill="{c-}"/>
<path d="M-24 -93H14" stroke="{c+}" stroke-width="2.5" stroke-linecap="round"/>
""", c="brown", c2="amber", desc="qum soati")

prop("stopwatch", 68, 88, """
<rect x="-5" y="-80" width="10" height="14" fill="{c--}"/><rect x="-11" y="-88" width="22" height="11" rx="4" fill="{c}"/>
<path d="M20 -62L27 -69" stroke="{c--}" stroke-width="7" stroke-linecap="round"/><path d="M24 -73L31 -66" stroke="{c}" stroke-width="7" stroke-linecap="round"/>
<circle cx="0" cy="-34" r="34" fill="{c}"/><path d="M14 -65C26 -60 34 -48 34 -34C34 -15 19 0 0 0C-7 0 -13 -2 -18 -5C14 -4 32 -32 14 -65Z" fill="{c-}"/>
<circle cx="0" cy="-34" r="26" fill="{c2}"/>
<path d="M0 -34V-60A26 26 0 0 1 24 -24Z" fill="{c+}" opacity=".65"/>
<path d="M0 -56V-52M0 -16V-12M22 -34H18M-18 -34H-22M15.5 -49.5L13 -47M-15.5 -49.5L-13 -47M15.5 -18.5L13 -21M-15.5 -18.5L-13 -21" stroke="#6B6885" stroke-width="3" stroke-linecap="round"/>
<path d="M0 -34L16 -27" stroke="#35314F" stroke-width="4" stroke-linecap="round"/><circle cx="0" cy="-34" r="4.5" fill="#35314F"/>
<path d="M-29 -38C-28 -47 -23 -55 -15 -59" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="coral", c2="white", desc="sekundomer")

prop("desk-bell", 80, 58, """
<path d="M-40 -8C-40 -11 -38 -13 -35 -13H35C38 -13 40 -11 40 -8V-3C40 -1 39 0 37 0H-37C-39 0 -40 -1 -40 -3Z" fill="{c2}"/><path d="M-40 -5H40V-3C40 -1 39 0 37 0H-37C-39 0 -40 -1 -40 -3Z" fill="{c2-}"/>
<path d="M-34 -13C-34 -34 -20 -46 0 -46C20 -46 34 -34 34 -13Z" fill="{c}"/>
<path d="M10 -45C25 -41 34 -30 34 -13H20C22 -26 19 -38 10 -45Z" fill="{c-}"/>
<path d="M-34 -13H34V-18H-34Z" fill="{c--}" opacity=".45"/>
<rect x="-3" y="-53" width="6" height="8" fill="{c--}"/><rect x="-9" y="-58" width="18" height="8" rx="4" fill="{c}"/>
<path d="M-24 -23C-22 -32 -16 -38 -8 -40" stroke="{c++}" stroke-width="4.5" stroke-linecap="round" fill="none"/>
""", c="gold", c2="wood", desc="stol qo'ng'irog'i (resepshn)")

prop("puzzle", 104, 102, """
<g transform="translate(-7 0)" stroke="#FFFFFF" stroke-width="2" stroke-linejoin="round">
<path d="M-44 -88H0V-71A8 8 0 1 1 0 -61V-44H-17A8 8 0 1 0 -27 -44H-44Z" fill="{c}"/>
<path d="M0 -44H17A8 8 0 1 0 27 -44H44V0H0V-17A8 8 0 1 1 0 -27Z" fill="{c3}"/>
<path d="M-44 -44H-27A8 8 0 1 1 -17 -44H0V-27A8 8 0 1 0 0 -17V0H-44Z" fill="#46AB79"/>
<path d="M0 -88H44V-44H27A8 8 0 1 1 17 -44H0V-61A8 8 0 1 0 0 -71Z" fill="{c2}" transform="translate(11 -7) rotate(9 22 -66)"/>
</g>
<path d="M-44 -80H-16M-44 -6H-14M2 -6H30" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity=".45"/>
<path d="M12 -84L38 -80" stroke="{c2++}" stroke-width="3" stroke-linecap="round"/>
""", c="coral", c2="yellow", c3="blue", desc="to'rt bo'lakli pazl, bittasi hali joyiga tushmagan")

prop("puzzle-piece", 74, 74, """
<path d="M-34 -50H-17A10 10 0 1 1 -5 -50H14V-31A10 10 0 1 1 14 -19V0H-5A10 10 0 1 0 -17 0H-34V-19A10 10 0 1 0 -34 -31Z" fill="{c--}" stroke="{c--}" stroke-width="4" stroke-linejoin="round" transform="translate(2 -2)"/>
<path d="M-34 -50H-17A10 10 0 1 1 -5 -50H14V-31A10 10 0 1 1 14 -19V0H-5A10 10 0 1 0 -17 0H-34V-19A10 10 0 1 0 -34 -31Z" fill="{c}" stroke="{c}" stroke-width="4" stroke-linejoin="round" transform="translate(0 -5)"/>
<path d="M-31 -52H-22M-16 -66C-15 -69 -13 -70 -10 -70" stroke="{c++}" stroke-width="3.5" stroke-linecap="round" fill="none"/>
""", c="violet", desc="pazlning bitta bo'lagi")

prop("school-bus-stop", 320, 270, """
<rect x="-150" y="-8" width="230" height="8" rx="3" fill="#B4B1C8"/>
<path d="M-138 -214H72V-40H-138Z" fill="#CFE5F3"/><path d="M-60 -214H-22L-96 -40H-134ZM-8 -214H8L-66 -40H-82Z" fill="#FFFFFF" opacity=".5"/>
<path d="M-138 -128H72" stroke="#A9C6DA" stroke-width="4"/>
<path d="M-140 -216H-130V-6H-140ZM64 -216H74V-6H64ZM-38 -216H-30V-40H-38Z" fill="{c2}"/><path d="M-133 -216H-130V-6H-133ZM71 -216H74V-6H71Z" fill="{c2--}"/>
<rect x="-154" y="-230" width="244" height="18" rx="7" fill="{c}"/><path d="M-154 -219H90C90 -215 87 -212 83 -212H-147C-151 -212 -154 -215 -154 -219Z" fill="{c-}"/>
<path d="M-108 -66V-6M34 -66V-6" stroke="{c2--}" stroke-width="8"/>
<rect x="-122" y="-78" width="172" height="13" rx="5" fill="#C98F62"/><rect x="-122" y="-104" width="172" height="13" rx="5" fill="#C98F62"/><path d="M-122 -69H50C50 -67 48 -65 45 -65H-117C-120 -65 -122 -67 -122 -69Z" fill="#A3745A"/>
<rect x="122" y="-200" width="9" height="200" rx="3" fill="{c2}"/><rect x="128" y="-200" width="3" height="200" fill="{c2--}"/><rect x="110" y="-7" width="34" height="7" rx="3" fill="{c2--}"/>
<rect x="94" y="-270" width="66" height="76" rx="10" fill="{c3}"/><rect x="99" y="-265" width="56" height="66" rx="7" fill="#FFFFFF"/>
<path d="M106 -246C106 -253 110 -257 117 -257H137C144 -257 148 -253 148 -246V-214H106Z" fill="#FFB52E"/>
<path d="M111 -244H143V-229H111Z" fill="#4A4763"/><path d="M119 -252H135" stroke="#4A4763" stroke-width="3" stroke-linecap="round"/>
<path d="M109 -214H117V-207H109ZM137 -214H145V-207H137Z" fill="#35314F"/><circle cx="113" cy="-221" r="3" fill="#FFFFFF"/><circle cx="141" cy="-221" r="3" fill="#FFFFFF"/>
<path d="M123 -221H131" stroke="#4A4763" stroke-width="3" stroke-linecap="round"/>
""", shadow=1, c="amber", c2="grey", c3="blue", desc="maktab avtobusi bekati: soyabon, o'rindiq (y=-78) va avtobus belgisi")
