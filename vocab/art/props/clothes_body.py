"""Kiyim, bezak, tana a'zolari, qo'l imo-ishoralari va tibbiyot buyumlari."""
from ..core import prop

# --- kiyimlar ----------------------------------------------------------------------------------------------------

prop("shirt", 140, 124, """
<path d="M-28 -117C-46 -113 -52 -100 -54 -86L-66 -30L-46 -24L-30 -72Z" fill="{c-}"/>
<path d="M28 -117C46 -113 52 -100 54 -86L66 -30L46 -24L30 -72Z" fill="{c--}"/>
<path d="M-65 -33L-46 -28L-49 -15L-68 -20Z" fill="{c++}" stroke="{c++}" stroke-width="3" stroke-linejoin="round"/>
<path d="M65 -33L46 -28L49 -15L68 -20Z" fill="{c+}" stroke="{c+}" stroke-width="3" stroke-linejoin="round"/>
<path d="M-18 -120L-34 -115C-36 -90 -33 -60 -36 -8C-36 -3 -34 0 -30 0H30C34 0 36 -3 36 -8C33 -60 36 -90 34 -115L18 -120Z" fill="{c}"/>
<path d="M34 -115C36 -90 33 -60 36 -8C36 -3 34 0 30 0H18C26 -40 26 -80 20 -119Z" fill="{c-}"/>
<path d="M-18 -120C-8 -124 8 -124 18 -120L0 -100Z" fill="{c--}"/>
<rect x="-5" y="-106" width="10" height="106" fill="{c+}"/>
<path d="M10 -82H28V-66C28 -62 24 -61 19 -58C14 -61 10 -62 10 -66Z" fill="{c+}"/>
<path d="M-19 -122L0 -103L-13 -88L-28 -113Z" fill="{c++}"/><path d="M19 -122L0 -103L13 -88L28 -113Z" fill="{c++}"/>
<path d="M0 -90V-89M0 -68V-67M0 -46V-45M0 -24V-23" stroke="{c--}" stroke-width="5" stroke-linecap="round"/>
""", c="sky", desc="tugmali uzun yengli ko'ylak")

prop("tshirt", 128, 114, """
<path d="M-20 -113L-38 -107C-44 -104 -48 -98 -52 -92L-63 -74C-64 -72 -63 -70 -61 -69L-46 -60C-44 -59 -42 -60 -41 -62L-35 -72V-6C-35 -2 -33 0 -29 0H29C33 0 35 -2 35 -6V-72L41 -62C42 -60 44 -59 46 -60L61 -69C63 -70 64 -72 63 -74L52 -92C48 -98 44 -104 38 -107L20 -113Z" fill="{c}"/>
<path d="M35 -72L41 -62C42 -60 44 -59 46 -60L61 -69C63 -70 64 -72 63 -74L52 -92C48 -98 44 -104 38 -107L30 -110C32 -90 34 -84 35 -72ZM35 -80V-6C35 -2 33 0 29 0H12C24 -24 30 -50 28 -90Z" fill="{c-}"/>
<path d="M-35 -72L-34 -88M35 -72L34 -90" stroke="{c--}" stroke-width="2" stroke-linecap="round"/>
<path d="M-20 -113C-14 -96 14 -96 20 -113C8 -110 -8 -110 -20 -113Z" fill="{c--}"/>
<path d="M-20 -113C-14 -94 14 -94 20 -113" stroke="{c+}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M0 -36C-22 -50 -18 -68 -8 -68C-4 -68 -1 -66 0 -62C1 -66 4 -68 8 -68C18 -68 22 -50 0 -36Z" fill="{c2}"/>
""", c="coral", c2="cream", desc="futbolka; c2 — ko'krakdagi belgi rangi")

prop("trousers", 80, 146, """
<path d="M-32 -146H32L39 -5C39 -2 37 0 34 0H14C11 0 9 -2 9 -5L2 -92H-2L-9 -5C-9 -2 -11 0 -14 0H-34C-37 0 -39 -2 -39 -5Z" fill="{c}"/>
<path d="M32 -146L39 -5C39 -2 37 0 34 0H26C28 -50 26 -100 20 -146ZM-2 -92L-9 -5C-9 -2 -11 0 -14 0H-16C-14 -40 -10 -80 -2 -92Z" fill="{c-}"/>
<path d="M-20 -126L-25 -6M20 -126L24 -6" stroke="{c--}" stroke-width="2" stroke-linecap="round" fill="none"/>
<path d="M-32 -146H32L33 -132H-33Z" fill="{c-}"/>
<path d="M-20 -146V-132M20 -146V-132" stroke="{c--}" stroke-width="4"/>
<path d="M0 -132V-104C-4 -104 -8 -108 -8 -114M-33 -122L-24 -132M33 -122L24 -132" stroke="{c--}" stroke-width="2" stroke-linecap="round" fill="none"/>
<circle cx="0" cy="-139" r="3" fill="{c+}"/>
""", c="tan", desc="shim")

prop("jeans", 86, 146, """
<path d="M-33 -146H33L41 -8H11L2 -90H-2L-11 -8H-41Z" fill="{c}"/>
<path d="M33 -146L41 -8H30C32 -60 30 -110 22 -146ZM-2 -90L-11 -8H-18C-14 -50 -10 -80 -2 -90Z" fill="{c-}"/>
<path d="M-28 -84C-22 -90 -16 -84 -17 -66C-18 -44 -24 -30 -28 -30C-32 -40 -32 -72 -28 -84ZM12 -84C18 -90 24 -80 25 -64C26 -46 24 -30 20 -30C16 -44 10 -70 12 -84Z" fill="{c+}" opacity=".45"/>
<path d="M-33 -146H33L34 -133H-34Z" fill="{c-}"/>
<path d="M-34 -120C-24 -118 -18 -124 -17 -133M34 -120C24 -118 18 -124 17 -133M0 -133V-102C-6 -102 -9 -108 -9 -116M-34 -131H34" stroke="#F2B05E" stroke-width="2" stroke-linecap="round" fill="none"/>
<path d="M-22 -148V-131M22 -148V-131" stroke="{c--}" stroke-width="4"/>
<path d="M-43 -14C-43 -16 -42 -17 -40 -17H-13C-11 -17 -10 -16 -10 -14V-3C-10 -1 -11 0 -13 0H-40C-42 0 -43 -1 -43 -3Z" fill="{c+}"/>
<path d="M43 -14C43 -16 42 -17 40 -17H13C11 -17 10 -16 10 -14V-3C10 -1 11 0 13 0H40C42 0 43 -1 43 -3Z" fill="{c+}"/>
<path d="M30 -17H40C42 -17 43 -16 43 -14V-3C43 -1 42 0 40 0H30Z" fill="{c}"/>
<circle cx="0" cy="-139" r="4" fill="#F2B632"/>
""", c="#4C76C9", desc="jinsi")

prop("shorts", 92, 72, """
<path d="M-34 -72H34L45 -7C45 -3 44 -1 41 -1L9 0C6 0 5 -1 4 -4L0 -28L-4 -4C-5 -1 -6 0 -9 0L-41 -1C-44 -1 -45 -3 -45 -7Z" fill="{c}"/>
<path d="M34 -72L45 -7C45 -3 44 -1 41 -1L28 0C32 -26 30 -50 22 -72ZM0 -28L-4 -4C-5 -1 -6 0 -9 0H-13C-10 -14 -6 -26 0 -28Z" fill="{c-}"/>
<path d="M-41 -31L-45 -7C-45 -3 -44 -1 -41 -1L-35 -1L-31 -60L-36 -60ZM41 -31L45 -7C45 -3 44 -1 41 -1L36 -1L31 -60L36 -60Z" fill="{c2}"/>
<path d="M0 -58V-28" stroke="{c--}" stroke-width="2" stroke-linecap="round"/>
<rect x="-36" y="-72" width="72" height="13" rx="5" fill="{c-}"/>
<path d="M-26 -70V-61M-18 -70V-61M18 -70V-61M26 -70V-61" stroke="{c--}" stroke-width="2"/>
<path d="M0 -64C-10 -56 -8 -46 -10 -40M0 -64C8 -56 6 -48 9 -44" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="teal", c2="white", desc="kalta shim; c2 — yon chizig'i")

prop("dress", 120, 168, """
<path d="M-22 -164C-34 -162 -42 -150 -44 -138L-28 -130L-18 -148ZM22 -164C34 -162 42 -150 44 -138L28 -130L18 -148Z" fill="{c-}"/>
<path d="M-24 -166L-14 -168C-10 -152 10 -152 14 -168L24 -166C22 -146 20 -124 20 -104C34 -76 50 -44 59 -16C61 -8 56 -6 50 -5C20 2 -20 2 -50 -5C-56 -6 -61 -8 -59 -16C-50 -44 -34 -76 -20 -104C-20 -124 -22 -146 -24 -166Z" fill="{c}"/>
<path d="M24 -166C22 -146 20 -124 20 -104C34 -76 50 -44 59 -16C61 -8 56 -6 50 -5C42 -3 34 -2 26 -1C28 -40 18 -76 6 -98C12 -120 16 -146 18 -167Z" fill="{c-}"/>
<path d="M-10 -92C-18 -64 -28 -34 -32 -8M4 -90C6 -62 6 -34 4 -8" stroke="{c-}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-21 -110H21V-98H-21Z" fill="{c2}"/>
<path d="M0 -104C-8 -114 -16 -112 -16 -104C-16 -96 -8 -94 0 -104C8 -94 16 -96 16 -104C16 -112 8 -114 0 -104Z" fill="{c2}"/>
<circle cx="0" cy="-104" r="4" fill="{c2-}"/>
<path d="M-56 -22C-24 -10 24 -10 56 -22" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-18 -146C-17 -132 -16 -124 -16 -118" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="pink", c2="magenta", desc="ayollar ko'ylagi; c2 — kamar")

prop("wedding-dress", 190, 206, """
<path d="M-18 -140C-44 -110 -76 -56 -94 -16C-97 -6 -90 -2 -82 -4C-74 2 -64 2 -56 -3C-46 3 -34 3 -26 -2C-16 3 16 3 26 -2C34 3 46 3 56 -3C64 2 74 2 82 -4C90 -2 97 -6 94 -16C76 -56 44 -110 18 -140Z" fill="{c}"/>
<path d="M18 -140C44 -110 76 -56 94 -16C97 -6 90 -2 82 -4C74 2 64 2 56 -3C46 3 40 2 34 1C44 -50 30 -100 6 -138Z" fill="{c-}"/>
<path d="M-18 -138C-40 -112 -58 -74 -66 -46C-58 -40 -50 -42 -44 -48C-36 -40 -26 -40 -20 -47C-12 -39 0 -40 6 -47C14 -40 26 -40 32 -48C40 -42 52 -40 60 -46C54 -74 38 -112 18 -138Z" fill="{c}"/>
<path d="M-66 -46C-58 -40 -50 -42 -44 -48C-36 -40 -26 -40 -20 -47C-12 -39 0 -40 6 -47C14 -40 26 -40 32 -48C40 -42 52 -40 60 -46" stroke="{c-}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-12 -126C-22 -102 -32 -78 -36 -56M6 -126C12 -102 16 -78 16 -56M-52 -34C-58 -24 -62 -16 -64 -8M-8 -34C-10 -24 -10 -16 -10 -8" stroke="{c-}" stroke-width="2" stroke-linecap="round" fill="none"/>
<path d="M-26 -198C-16 -206 -5 -202 0 -192C5 -202 16 -206 26 -198C25 -178 22 -156 19 -140H-19C-22 -156 -25 -178 -26 -198Z" fill="{c}"/>
<path d="M26 -198C25 -178 22 -156 19 -140H8C14 -158 16 -180 16 -203C20 -203 23 -201 26 -198Z" fill="{c-}"/>
<path d="M-26 -198C-16 -206 -5 -202 0 -192C5 -202 16 -206 26 -198" stroke="{c2}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-20 -148H20L21 -136H-21Z" fill="{c2}"/><path d="M12 -148H20L21 -136H12Z" fill="{c2-}"/>
<circle cx="0" cy="-142" r="7" fill="{c2+}"/><circle cx="0" cy="-142" r="3" fill="#FFFFFF"/>
<path d="M-10 -184V-184M10 -180V-180M0 -168V-168M-11 -164V-164M10 -160V-160M-46 -66V-66M-14 -72V-72M34 -70V-70M-76 -18V-18M-36 -20V-20M24 -18V-18M70 -18V-18" stroke="{c2}" stroke-width="4" stroke-linecap="round"/>
""", c="white", c2="#F2C7A5", desc="kelin ko'ylagi")

prop("skirt", 104, 88, """
<path d="M-28 -84H28C36 -58 46 -34 52 -12C52 -8 50 -6 46 -6L36 -10L24 -1L10 -8L-4 0L-18 -8L-32 -2L-46 -6C-50 -6 -52 -8 -52 -12C-46 -34 -36 -58 -28 -84Z" fill="{c}"/>
<path d="M-18 -78L-32 -2L-18 -8L-10 -78ZM-2 -78L-4 0L10 -8L6 -78ZM14 -78L24 -1L36 -10L20 -78Z" fill="{c-}"/>
<path d="M28 -84C36 -58 46 -34 52 -12C52 -8 50 -6 46 -6L42 -8C38 -34 30 -60 24 -80Z" fill="{c-}"/>
<rect x="-30" y="-88" width="60" height="13" rx="4" fill="{c2}"/>
<path d="M14 -88H26C28 -88 30 -86 30 -84V-79C30 -77 28 -75 26 -75H14Z" fill="{c2-}"/>
<circle cx="-18" cy="-82" r="3" fill="#FFFFFF"/>
""", c="violet", c2="purple", desc="burmali yubka")

prop("coat", 140, 180, """
<path d="M-30 -168C-48 -162 -54 -148 -57 -130L-66 -58L-46 -52L-34 -110Z" fill="{c-}"/>
<path d="M30 -168C48 -162 54 -148 57 -130L66 -58L46 -52L34 -110Z" fill="{c--}"/>
<path d="M-67 -66L-44 -60L-46 -48C-46 -46 -48 -45 -50 -46L-66 -50C-68 -51 -69 -52 -69 -54ZM67 -66L44 -60L46 -48C46 -46 48 -45 50 -46L66 -50C68 -51 69 -52 69 -54Z" fill="{c--}"/>
<path d="M-18 -174L-34 -167C-37 -140 -34 -110 -38 -76L-47 -6C-47 -2 -45 0 -42 0H42C45 0 47 -2 47 -6L38 -76C34 -110 37 -140 34 -167L18 -174Z" fill="{c}"/>
<path d="M34 -167C37 -140 34 -110 38 -76L47 -6C47 -2 45 0 42 0H26C32 -50 28 -120 20 -173Z" fill="{c-}"/>
<path d="M-14 -176H14L12 -160L0 -112L-12 -160Z" fill="{c2}"/>
<path d="M0 -112L6 -84V0" stroke="{c--}" stroke-width="3" fill="none"/>
<path d="M-15 -179C-22 -176 -27 -170 -28 -164L-32 -146L-22 -142L-26 -134L0 -106C-6 -132 -12 -152 -15 -179ZM15 -179C22 -176 27 -170 28 -164L32 -146L22 -142L26 -134L0 -106C6 -132 12 -152 15 -179Z" fill="{c+}"/>
<path d="M15 -179C22 -176 27 -170 28 -164L32 -146L22 -142L26 -134L0 -106C6 -132 12 -152 15 -179Z" fill="{c-}" opacity=".45"/>
<rect x="-39" y="-94" width="78" height="13" rx="3" fill="{c--}"/>
<rect x="-8" y="-98" width="20" height="21" rx="4" fill="none" stroke="#F2C76B" stroke-width="4"/>
<path d="M-10 -106V-106M-10 -64V-64M18 -64V-64M-10 -40V-40M18 -40V-40" stroke="{c--}" stroke-width="8" stroke-linecap="round"/>
<path d="M-32 -58L-20 -56M32 -58L24 -56" stroke="{c--}" stroke-width="4" stroke-linecap="round"/>
""", c="#C99462", c2="cream", desc="palto; c2 — ichidagi sharf/astar")

prop("jacket", 146, 126, """
<path d="M-28 -118C-48 -114 -56 -102 -59 -86L-68 -34L-46 -28L-32 -72Z" fill="{c-}"/>
<path d="M28 -118C48 -114 56 -102 59 -86L68 -34L46 -28L32 -72Z" fill="{c--}"/>
<path d="M-70 -36L-45 -29L-48 -17C-49 -15 -50 -15 -52 -15L-69 -20C-71 -21 -72 -22 -72 -24ZM70 -36L45 -29L48 -17C49 -15 50 -15 52 -15L69 -20C71 -21 72 -22 72 -24Z" fill="{c2}"/>
<path d="M-18 -122L-32 -117C-38 -90 -36 -50 -40 -12H40C36 -50 38 -90 32 -117L18 -122Z" fill="{c}"/>
<path d="M32 -117C38 -90 36 -50 40 -12H22C28 -46 26 -84 20 -121Z" fill="{c-}"/>
<rect x="-39" y="-15" width="78" height="15" rx="5" fill="{c2}"/>
<path d="M-30 -13V-2M-20 -13V-2M-10 -13V-2M10 -13V-2M20 -13V-2M30 -13V-2" stroke="{c2--}" stroke-width="2" stroke-linecap="round"/>
<path d="M-20 -124C-10 -128 10 -128 20 -124L18 -108C8 -102 -8 -102 -18 -108Z" fill="{c2}"/>
<path d="M-14 -121C-6 -123 6 -123 14 -121L0 -106Z" fill="{c2--}"/>
<path d="M0 -105V-2" stroke="{c--}" stroke-width="6"/>
<path d="M0 -105V-2" stroke="#E9EAF3" stroke-width="3" stroke-dasharray="3 2"/>
<rect x="-3" y="-90" width="6" height="13" rx="3" fill="#FFFFFF"/>
<path d="M-30 -48L-16 -40M30 -48L16 -40" stroke="{c--}" stroke-width="4" stroke-linecap="round"/>
<path d="M-28 -106C-31 -92 -31 -78 -31 -66" stroke="{c+}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", c="teal", c2="navy", desc="zamokli kurtka")

prop("sweater", 146, 120, """
<path d="M-26 -114C-48 -110 -57 -98 -60 -82L-69 -30L-46 -24L-32 -70Z" fill="{c-}"/>
<path d="M26 -114C48 -110 57 -98 60 -82L69 -30L46 -24L32 -70Z" fill="{c--}"/>
<path d="M-70 -34L-45 -27L-47 -15C-48 -13 -49 -12 -51 -13L-69 -18C-71 -18 -72 -20 -72 -22ZM70 -34L45 -27L47 -15C48 -13 49 -12 51 -13L69 -18C71 -18 72 -20 72 -22Z" fill="{c+}"/>
<path d="M-18 -118L-32 -113C-39 -90 -38 -50 -39 -10H39C38 -50 39 -90 32 -113L18 -118Z" fill="{c}"/>
<path d="M32 -113C39 -90 38 -50 39 -10H22C30 -46 28 -84 20 -117Z" fill="{c-}"/>
<path d="M-37 -78L-26 -66L-13 -78L0 -66L13 -78L26 -66L37 -78" stroke="{c2}" stroke-width="7" stroke-linejoin="round" fill="none"/>
<path d="M-39 -46H39" stroke="{c2}" stroke-width="5" stroke-dasharray="6 6"/>
<path d="M-38 -56H38M-39 -36H39" stroke="{c2}" stroke-width="3"/>
<rect x="-40" y="-14" width="80" height="14" rx="5" fill="{c+}"/>
<path d="M-32 -12V-2M-24 -12V-2M-16 -12V-2M-8 -12V-2M0 -12V-2M8 -12V-2M16 -12V-2M24 -12V-2M32 -12V-2" stroke="{c-}" stroke-width="2" stroke-linecap="round"/>
<path d="M-18 -118C-10 -98 10 -98 18 -118C8 -120 -8 -120 -18 -118Z" fill="{c--}"/>
<path d="M-18 -117C-12 -96 12 -96 18 -117" stroke="{c+}" stroke-width="7" stroke-linecap="round" fill="none"/>
""", c="red", c2="cream", desc="sviter; c2 — naqsh rangi")

prop("suit", 136, 214, """
<path d="M-30 -110H30L33 -5C33 -2 32 0 29 0H10C7 0 6 -2 6 -5L1 -74H-1L-6 -5C-6 -2 -7 0 -10 0H-29C-32 0 -33 -2 -33 -5Z" fill="{c-}"/>
<path d="M30 -110L33 -5C33 -2 32 0 29 0H22L18 -90ZM-1 -74L-6 -5C-6 -2 -7 0 -10 0H-14L-10 -80Z" fill="{c--}"/>
<path d="M-28 -204C-46 -200 -52 -188 -54 -172L-64 -104L-46 -99L-32 -156Z" fill="{c-}"/>
<path d="M28 -204C46 -200 52 -188 54 -172L64 -104L46 -99L32 -156Z" fill="{c--}"/>
<path d="M-65 -102L-46 -97L-47 -91L-66 -96ZM65 -102L46 -97L47 -91L66 -96Z" fill="#FFFFFF"/>
<path d="M-14 -210H14L16 -190L0 -128L-16 -190Z" fill="#FFFFFF"/>
<path d="M-6 -200H6L4 -191L9 -146L0 -130L-9 -146L-4 -191Z" fill="{c2}"/>
<path d="M1 -191H4L9 -146L0 -130Z" fill="{c2-}"/>
<path d="M-15 -209L-32 -203C-37 -176 -33 -150 -38 -96C-38 -92 -36 -90 -33 -90H-8C-2 -90 2 -110 3 -132C-6 -154 -14 -180 -15 -209Z" fill="{c}"/>
<path d="M15 -209L32 -203C37 -176 33 -150 38 -96C38 -92 36 -90 33 -90H14C6 -92 0 -108 -2 -130C6 -154 14 -180 15 -209Z" fill="{c}"/>
<path d="M32 -203C37 -176 33 -150 38 -96C38 -92 36 -90 33 -90H22C28 -130 28 -170 22 -206Z" fill="{c-}"/>
<path d="M-15 -211L-28 -196L-31 -180L-22 -176L-26 -170L0 -130C-8 -154 -14 -180 -15 -211ZM15 -211L28 -196L31 -180L22 -176L26 -170L0 -130C8 -154 14 -180 15 -211Z" fill="{c+}"/>
<path d="M-14 -212L0 -200L-9 -190L-18 -205ZM14 -212L0 -200L9 -190L18 -205Z" fill="#F1EFF8"/>
<path d="M4 -120V-120M7 -106V-106" stroke="{c--}" stroke-width="5" stroke-linecap="round"/>
<path d="M14 -158H26" stroke="#FFFFFF" stroke-width="4"/>
<path d="M-32 -116H-18M32 -116H20" stroke="{c--}" stroke-width="4" stroke-linecap="round"/>
""", c="#4A5B9A", c2="red", desc="kostyum-shim; c2 — galstuk")

prop("uniform", 146, 176, """
<path d="M-28 -118C-48 -114 -56 -102 -59 -86L-68 -34L-46 -28L-32 -72Z" fill="{c-}"/>
<path d="M28 -118C48 -114 56 -102 59 -86L68 -34L46 -28L32 -72Z" fill="{c--}"/>
<path d="M-69 -38L-45 -31L-48 -17L-71 -23ZM69 -38L45 -31L48 -17L71 -23Z" fill="{c--}"/>
<path d="M-68 -33L-46 -27M68 -33L46 -27" stroke="{c2}" stroke-width="3"/>
<path d="M-16 -122L-32 -117C-38 -90 -34 -50 -38 -4C-38 -1 -36 0 -34 0H34C36 0 38 -1 38 -4C34 -50 38 -90 32 -117L16 -122Z" fill="{c}"/>
<path d="M32 -117C38 -90 34 -50 38 -4C38 -1 36 0 34 0H20C28 -46 26 -84 20 -121Z" fill="{c-}"/>
<path d="M-14 -122H14L0 -92Z" fill="#FFFFFF"/><path d="M-5 -114H5L3 -108L5 -96L0 -90L-5 -96L-3 -108Z" fill="{c--}"/>
<path d="M-16 -124L-30 -112L-16 -98L0 -86ZM16 -124L30 -112L16 -98L0 -86Z" fill="{c+}"/>
<path d="M-24 -120L-46 -112L-48 -104L-26 -111ZM24 -120L46 -112L48 -104L26 -111Z" fill="{c2}"/>
<path d="M0 -86V0" stroke="{c--}" stroke-width="2"/>
<path d="M0 -74V-74M0 -56V-56M0 -18V-18" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>
<path d="M-30 -76H-12V-60H-30ZM12 -76H30V-60H12Z" fill="{c-}" stroke="{c--}" stroke-width="2"/>
<path d="M21 -98L24 -91L31 -90L26 -85L27 -78L21 -82L15 -78L16 -85L11 -90L18 -91Z" fill="{c2}"/>
<rect x="-37" y="-44" width="74" height="12" fill="{c--}"/><rect x="-9" y="-47" width="18" height="18" rx="3" fill="{c2}"/><rect x="-4" y="-42" width="8" height="8" fill="{c--}"/>
<path d="M-26 -138C-26 -132 26 -132 26 -138L22 -148H-22Z" fill="{c--}"/>
<path d="M-40 -158C-40 -172 -16 -176 0 -176C16 -176 40 -172 40 -158C40 -152 30 -148 24 -146H-24C-30 -148 -40 -152 -40 -158Z" fill="{c}"/>
<path d="M14 -175C28 -173 40 -169 40 -158C40 -152 30 -148 24 -146H12C22 -154 22 -166 14 -175Z" fill="{c-}"/>
<path d="M-24 -148C-10 -152 10 -152 24 -148V-141C10 -145 -10 -145 -24 -141Z" fill="{c2}"/>
<circle cx="0" cy="-159" r="7" fill="{c2}"/><circle cx="0" cy="-159" r="3" fill="{c2-}"/>
<path d="M-26 -138C-14 -146 14 -146 26 -138C20 -128 -20 -128 -26 -138Z" fill="#35314F"/>
""", c="navy", c2="gold", desc="forma kiyim (politsiya/xizmat) va furajka")

prop("tie", 40, 118, """
<path d="M-12 -118H12C14 -118 15 -116 14 -114L8 -100H-8L-14 -114C-15 -116 -14 -118 -12 -118Z" fill="{c}"/>
<path d="M4 -118H12C14 -118 15 -116 14 -114L8 -100H2Z" fill="{c-}"/>
<path d="M-7 -100H7L19 -22L2 -1C1 0 -1 0 -2 -1L-19 -22Z" fill="{c}"/>
<path d="M-11 -74L10 -84L13 -64L-14 -51ZM-16 -40L15 -54L18 -34L-19 -17Z" fill="{c2}"/>
<path d="M2 -100H7L19 -22L2 -1C1 0 0 0 -1 -1C6 -34 6 -70 2 -100Z" fill="{c--}" opacity=".35"/>
<path d="M-7 -100H7L8 -95H-8Z" fill="{c--}"/>
""", c="blue", c2="sky", hold=(0, -108), desc="galstuk; c2 — yo'llar")

prop("bow-tie", 88, 48, """
<path d="M0 -24C-14 -40 -30 -48 -38 -48C-46 -46 -46 -2 -38 0C-30 0 -14 -8 0 -24Z" fill="{c}"/>
<path d="M0 -24C14 -40 30 -48 38 -48C46 -46 46 -2 38 0C30 0 14 -8 0 -24Z" fill="{c}"/>
<path d="M0 -24C14 -40 30 -48 38 -48C46 -46 46 -2 38 0C34 0 28 -2 22 -5C34 -16 36 -34 30 -46C20 -42 8 -34 0 -24ZM-43 -14C-42 -6 -40 0 -38 0C-30 0 -14 -8 0 -24C-14 -16 -30 -10 -43 -14Z" fill="{c-}"/>
<path d="M-10 -28C-18 -34 -24 -36 -30 -36M-10 -20C-16 -16 -22 -13 -27 -12M10 -28C18 -34 24 -36 30 -36M10 -20C16 -16 22 -13 27 -12" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
<rect x="-10" y="-35" width="20" height="22" rx="7" fill="{c+}"/>
<path d="M2 -35H4C8 -35 10 -32 10 -28V-20C10 -16 8 -13 4 -13H0C5 -20 5 -28 2 -35Z" fill="{c}"/>
""", c="red", desc="kapalak galstuk")

prop("socks", 104, 100, """
<path d="M4 -94H34V-50C34 -42 38 -38 44 -32C54 -22 52 -8 40 -6C32 -5 26 -8 20 -14L8 -26C4 -30 4 -36 4 -42Z" fill="{c-}"/>
<path d="M4 -72H34V-64H4ZM4 -58H34V-50H4Z" fill="{c2-}"/><path d="M30 -8C32 -20 40 -28 48 -28C54 -20 50 -8 40 -6C36 -6 33 -6 30 -8Z" fill="{c2-}"/>
<rect x="2" y="-100" width="34" height="16" rx="5" fill="{c2-}"/>
<path d="M-46 -88H-14V-46C-14 -38 -10 -34 -4 -28C8 -16 6 0 -8 0C-16 0 -22 -4 -28 -10L-42 -24C-46 -28 -46 -34 -46 -40Z" fill="{c}"/>
<path d="M-14 -88V-46C-14 -38 -10 -34 -4 -28C8 -16 6 0 -8 0C-6 -14 -22 -26 -24 -44V-88Z" fill="{c-}"/>
<path d="M-46 -66H-14V-58H-46ZM-46 -52H-14V-46L-13 -44H-46ZM-46 -32C-38 -32 -32 -28 -32 -14L-42 -24C-44 -26 -45 -28 -46 -32Z" fill="{c2}"/>
<path d="M-18 -3C-18 -14 -10 -24 -1 -25C8 -14 5 0 -8 0C-12 0 -15 -1 -18 -3Z" fill="{c2}"/>
<rect x="-48" y="-94" width="36" height="17" rx="5" fill="{c2}"/>
<path d="M-40 -91V-80M-32 -91V-80M-24 -91V-80" stroke="{c}" stroke-width="2" stroke-linecap="round"/>
""", c="periwinkle", c2="yellow", hold=(-30, -88), desc="bir juft paypoq")

SHOE = """
<path d="M-50 -10H50V-6C50 -2 48 0 44 0H-16L-20 -4H-24V0H-46C-49 0 -50 -2 -50 -4Z" fill="{c--}"/>
<path d="M-49 -10C-52 -24 -50 -36 -47 -46C-40 -50 -24 -50 -17 -47C-10 -38 4 -34 22 -30C42 -26 52 -20 50 -10Z" fill="{c}"/>
<path d="M50 -10H-49L-50 -18C-20 -14 20 -16 48 -20C50 -17 51 -14 50 -10Z" fill="{c-}"/>
<path d="M22 -30C20 -24 20 -18 24 -11" stroke="{c--}" stroke-width="2" fill="none"/>
<path d="M-47 -46C-40 -50 -24 -50 -17 -47C-24 -42 -40 -42 -47 -46Z" fill="{c--}"/>
<path d="M-17 -47C-10 -38 -2 -36 8 -33C4 -26 -12 -26 -20 -32Z" fill="{c-}"/>
<path d="M-14 -34L-7 -41M-5 -31L2 -36" stroke="{c2}" stroke-width="4" stroke-linecap="round"/>
<path d="M30 -24C36 -23 40 -21 43 -18" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
"""
prop("shoe", 106, 52, SHOE, c="brown", c2="cream", desc="oyoq kiyim (yon tomondan, o'ngga qaragan)")
prop("shoes", 134, 66, '<g transform="translate(-14 -16)">' + SHOE + '</g><g transform="translate(14 0)">' + SHOE + "</g>",
     c="brown", c2="cream", desc="bir juft oyoq kiyim")

BOOT = """
<path d="M-28 -10H30V-6C30 -2 28 0 24 0H-2L-5 -4H-8V0H-24C-27 0 -28 -2 -28 -4Z" fill="#4A3340"/>
<path d="M-28 -100H8L6 -46C8 -38 14 -36 20 -32C28 -27 31 -20 30 -10H-28C-30 -40 -28 -70 -28 -100Z" fill="{c}"/>
<path d="M8 -100L6 -46C8 -38 14 -36 20 -32C28 -27 31 -20 30 -10H4C-6 -30 -6 -60 -4 -100Z" fill="{c-}"/>
<path d="M-28 -36C-20 -32 -10 -32 6 -40L8 -36C-6 -26 -20 -26 -29 -28Z" fill="{c--}"/>
<rect x="-15" y="-38" width="12" height="13" rx="3" fill="#F2C76B"/>
<rect x="-32" y="-108" width="44" height="18" rx="8" fill="{c2}"/>
<path d="M2 -108H4C9 -108 12 -104 12 -99C12 -94 9 -90 4 -90H-4C2 -96 4 -102 2 -108Z" fill="{c2-}"/>
<path d="M-20 -80V-52" stroke="{c+}" stroke-width="5" stroke-linecap="round"/>
"""
prop("boots", 108, 114, '<g transform="translate(-21 -6)">' + BOOT + '</g><g transform="translate(23 0)">' + BOOT + "</g>",
     c="#B06B45", c2="cream", desc="qishki etik (bir juft)")

SNEAKER = """
<path d="M-52 -14C-54 -30 -50 -40 -46 -50C-42 -54 -36 -50 -32 -47C-28 -46 -20 -48 -16 -52C-8 -42 4 -36 20 -32C40 -28 54 -24 53 -12Z" fill="{c}"/>
<path d="M53 -12L-52 -13L-53 -20C-20 -18 20 -20 48 -25C52 -22 53 -17 53 -12Z" fill="{c-}"/>
<path d="M24 -31C40 -28 54 -24 53 -12H26C20 -18 20 -26 24 -31Z" fill="{c2}"/>
<path d="M-16 -52C-8 -42 2 -37 14 -34L6 -24C-8 -26 -20 -34 -26 -47C-22 -48 -18 -50 -16 -52Z" fill="{c2}"/>
<path d="M-15 -36L-7 -43M-7 -31L1 -38M2 -27L9 -34" stroke="{c--}" stroke-width="3" stroke-linecap="round"/>
<path d="M-40 -18C-28 -18 -18 -24 -14 -32M-28 -16C-18 -17 -8 -20 -4 -27" stroke="{c2}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-54 -14H54C56 -6 52 0 44 0H-46C-54 0 -56 -8 -54 -14Z" fill="#FFFFFF"/>
<path d="M-55 -7H54C53 -3 50 0 44 0H-46C-52 0 -54 -3 -55 -7Z" fill="#DDDAEA"/>
"""
prop("sneakers", 138, 70, '<g transform="translate(-13 -16)">' + SNEAKER + '</g><g transform="translate(13 0)">' + SNEAKER + "</g>",
     c="blue", c2="white", desc="krossovka (bir juft)")

HEEL = """
<path d="M-40 -62C-34 -66 -28 -58 -22 -50C-10 -32 6 -26 22 -23C36 -20 45 -12 43 -4C43 -1 41 0 38 0H16C0 0 -10 -20 -26 -33L-31 0H-36L-39 -36C-43 -44 -45 -56 -40 -62Z" fill="{c}"/>
<path d="M43 -6C43 -1 41 0 38 0H16C0 0 -10 -20 -26 -33L-31 0H-36L-39 -36C-30 -44 -18 -34 -8 -22C4 -8 24 -4 43 -6Z" fill="{c-}"/>
<path d="M-38 -58C-30 -54 -24 -46 -18 -38C-8 -26 6 -20 22 -23C6 -26 -10 -32 -22 -50C-28 -58 -34 -66 -38 -58Z" fill="{c--}"/>
<path d="M26 -16C32 -14 36 -12 38 -9" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
"""
prop("high-heels", 116, 78, '<g transform="translate(-12 -14)">' + HEEL + '</g><g transform="translate(12 0)">' + HEEL + "</g>",
     c="red", desc="baland poshnali tufli (bir juft)")

SANDAL = """
<path d="M-4 -98C12 -100 20 -84 19 -66C18 -50 15 -40 16 -24C17 -8 10 0 0 0C-11 0 -16 -8 -15 -22C-14 -38 -20 -50 -20 -68C-20 -84 -14 -97 -4 -98Z" fill="{c2-}"/>
<path d="M-4 -98C10 -100 16 -84 15 -66C14 -50 11 -40 12 -24C13 -10 8 -3 0 -3C-10 -3 -14 -10 -13 -22C-12 -38 -18 -50 -18 -68C-18 -84 -13 -97 -4 -98Z" fill="{c2}"/>
<path d="M-20 -72C-10 -82 10 -82 19 -72V-54C10 -64 -8 -64 -19 -56Z" fill="{c}"/>
<path d="M6 -79C11 -78 16 -75 19 -72V-54C16 -58 12 -60 8 -61Z" fill="{c-}"/>
<path d="M-15 -34C-6 -42 8 -42 16 -34V-24C8 -32 -6 -32 -15 -24Z" fill="{c}"/>
<rect x="8" y="-41" width="9" height="13" rx="3" fill="#F2C76B"/>
"""
prop("sandals", 98, 104, '<g transform="translate(24 -4) scale(-1 1)">' + SANDAL + '</g><g transform="translate(-24 0) rotate(-3)">' + SANDAL + "</g>",
     c="coral", c2="tan", desc="sandal (bir juft, tepadan)")

prop("hat", 124, 64, """
<path d="M-62 -14C-62 -24 -30 -26 0 -26C30 -26 62 -24 62 -14C62 -4 34 0 0 0C-34 0 -62 -4 -62 -14Z" fill="{c-}"/>
<path d="M-60 -16C-56 -24 -30 -26 0 -26C30 -26 56 -24 60 -16C52 -8 30 -6 0 -6C-30 -6 -52 -8 -60 -16Z" fill="{c}"/>
<path d="M-34 -16C-36 -40 -30 -60 -16 -63C-8 -65 -6 -59 2 -59C10 -59 12 -65 20 -62C32 -57 36 -38 34 -16C18 -8 -18 -8 -34 -16Z" fill="{c}"/>
<path d="M20 -62C32 -57 36 -38 34 -16C29 -13 22 -12 14 -11C22 -28 22 -46 14 -61C16 -63 18 -63 20 -62Z" fill="{c-}"/>
<path d="M-35 -28C-18 -20 18 -20 35 -28L34 -15C18 -7 -18 -7 -34 -15Z" fill="{c2}"/>
<path d="M-24 -54C-27 -48 -28 -42 -28 -36" stroke="{c+}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", c="tan", c2="wood", hold=(0, -14), desc="shlyapa; c2 — lenta")

prop("cap", 116, 60, """
<path d="M22 -18C38 -20 56 -14 58 -6C59 -2 56 0 52 -1C36 -6 12 -8 -8 -6L-6 -16Z" fill="{c2-}"/>
<path d="M22 -20C38 -22 56 -16 58 -8C40 -12 14 -12 -8 -8L-6 -18Z" fill="{c2}"/>
<path d="M-56 -8C-60 -36 -40 -56 -14 -56C12 -56 28 -40 28 -16C28 -12 26 -11 22 -11C-4 -13 -30 -10 -50 -4C-54 -3 -56 -5 -56 -8Z" fill="{c}"/>
<path d="M-14 -56C12 -56 28 -40 28 -16C28 -12 26 -11 22 -11L10 -11C10 -30 2 -46 -14 -56Z" fill="{c-}"/>
<path d="M-14 -56C-34 -44 -40 -26 -38 -8M-14 -56C2 -46 10 -30 10 -12" stroke="{c--}" stroke-width="2" fill="none"/>
<ellipse cx="-14" cy="-57" rx="6" ry="3" fill="{c--}"/>
<path d="M-14 -40L-11 -32L-3 -31L-9 -26L-7 -18L-14 -22L-21 -18L-19 -26L-25 -31L-17 -32Z" fill="#FFFFFF"/>
<path d="M-48 -32C-46 -38 -42 -43 -37 -46" stroke="{c+}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", c="red", c2="navy", hold=(40, -8), desc="kepka")

prop("helmet", 94, 88, """
<path d="M-44 -38C-46 -68 -24 -88 2 -88C30 -88 47 -66 46 -36C46 -14 40 -2 30 0H-22C-34 0 -42 -14 -44 -38Z" fill="{c}"/>
<path d="M10 -88C32 -84 47 -64 46 -36C46 -14 40 -2 30 0H4C28 -20 32 -60 10 -88Z" fill="{c-}"/>
<path d="M-12 -86C-4 -88 6 -88 14 -87C28 -72 32 -58 32 -46H20C18 -62 6 -76 -12 -86Z" fill="{c2}"/>
<path d="M-45 -46C-30 -56 14 -56 34 -46C38 -36 36 -26 30 -20C10 -14 -26 -14 -40 -20C-44 -28 -46 -38 -45 -46Z" fill="#35314F"/>
<path d="M-41 -44C-28 -51 12 -51 30 -43C32 -36 31 -29 27 -24C10 -19 -24 -19 -37 -24C-40 -30 -41 -38 -41 -44Z" fill="#5E6FB8"/>
<path d="M-34 -42C-26 -46 -18 -47 -10 -47L-22 -23C-28 -23 -32 -24 -34 -25C-37 -30 -37 -36 -34 -42Z" fill="#A9C4F5" opacity=".8"/>
<circle cx="35" cy="-34" r="6" fill="{c--}"/><circle cx="35" cy="-34" r="3" fill="#CFD2E0"/>
<path d="M-24 -8H-6" stroke="{c--}" stroke-width="5" stroke-linecap="round"/>
<path d="M-34 -62C-30 -70 -24 -76 -17 -79" stroke="{c+}" stroke-width="6" stroke-linecap="round" fill="none"/>
""", c="orange", c2="white", desc="mototsikl dubulg'asi")

prop("hard-hat", 112, 60, """
<path d="M-56 -8C-56 -14 -46 -17 -40 -18H40C46 -17 56 -14 56 -8C56 -2 50 0 44 0H-44C-50 0 -56 -2 -56 -8Z" fill="{c-}"/>
<path d="M-42 -16C-42 -42 -24 -58 0 -58C24 -58 42 -42 42 -16C20 -10 -20 -10 -42 -16Z" fill="{c}"/>
<path d="M12 -57C30 -52 42 -38 42 -16C36 -14 30 -13 22 -12C28 -28 24 -46 12 -57Z" fill="{c-}"/>
<path d="M-9 -56C-9 -61 9 -61 9 -56L11 -14C4 -12 -4 -12 -11 -14Z" fill="{c+}"/>
<path d="M-24 -50C-28 -40 -30 -28 -29 -16M24 -50C28 -40 30 -28 29 -16" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-54 -10C-30 -4 30 -4 54 -10" stroke="{c+}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="yellow", desc="quruvchi kaskasi")

prop("beanie", 80, 84, """
<circle cx="0" cy="-70" r="14" fill="{c2}"/><path d="M4 -83C14 -80 17 -68 11 -61C8 -58 4 -56 0 -56C8 -64 9 -74 4 -83Z" fill="{c2-}"/>
<path d="M-36 -20C-38 -48 -20 -62 0 -62C20 -62 38 -48 36 -20Z" fill="{c}"/>
<path d="M8 -61C26 -58 38 -44 36 -20H20C24 -36 20 -52 8 -61Z" fill="{c-}"/>
<path d="M-22 -24C-23 -38 -18 -50 -10 -58M0 -24V-60M22 -24C23 -38 18 -50 10 -58" stroke="{c-}" stroke-width="3" stroke-linecap="round" fill="none"/>
<rect x="-40" y="-26" width="80" height="26" rx="10" fill="{c2}"/>
<path d="M22 -26H30C36 -26 40 -22 40 -16V-10C40 -4 36 0 30 0H20C26 -8 26 -18 22 -26Z" fill="{c2-}"/>
<path d="M-28 -20V-6M-16 -20V-6M-4 -20V-6M8 -20V-6" stroke="{c2-}" stroke-width="3" stroke-linecap="round"/>
""", c="teal", c2="cream", desc="to'qilgan qishki qalpoq")

prop("scarf", 92, 122, """
<path d="M6 -84L30 -86L38 -16L14 -12Z" fill="{c-}"/>
<path d="M11 -38L36 -40L38 -26L13 -23Z" fill="{c2-}"/>
<path d="M16 -13L17 -3M23 -14L24 -4M30 -15L31 -5M36 -16L37 -6" stroke="{c-}" stroke-width="4" stroke-linecap="round"/>
<path d="M-40 -98C-40 -114 -20 -122 2 -122C26 -122 44 -114 44 -98C44 -82 24 -72 0 -72C-22 -72 -40 -82 -40 -98Z" fill="{c}"/>
<path d="M-24 -104C-18 -112 -8 -114 2 -114C14 -114 24 -112 28 -104C20 -98 10 -96 2 -96C-8 -96 -18 -98 -24 -104Z" fill="{c--}"/>
<path d="M28 -118C38 -114 44 -108 44 -98C44 -82 24 -72 0 -72C24 -80 36 -96 28 -118Z" fill="{c-}"/>
<path d="M-38 -90C-26 -80 -8 -78 8 -80M-36 -106C-34 -98 -26 -92 -16 -90" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-28 -92C-14 -80 -2 -82 4 -76L-2 -10L-32 -13Z" fill="{c}"/>
<path d="M-3 -82C1 -80 3 -78 4 -76L-2 -10L-12 -11Z" fill="{c-}"/>
<path d="M-30 -58L2 -56L1 -44L-30 -46ZM-31 -34L0 -32L-1 -24L-32 -26Z" fill="{c2}"/>
<path d="M-29 -12V-2M-21 -11V-1M-13 -11V-1M-5 -10V-2" stroke="{c}" stroke-width="4" stroke-linecap="round"/>
""", c="red", c2="cream", hold=(2, -96), desc="sharf; c2 — yo'llar")

GLOVE = """
<path d="M-17 -40V-68M-6 -40V-78M6 -40V-80M17 -40V-72M10 -28L30 -48" stroke="{c-}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-24 -52H24V-30C24 -22 20 -16 18 -12H-18C-22 -20 -24 -30 -24 -42Z" fill="{c-}"/>
<path d="M-18 -40V-68M-7 -40V-78M5 -40V-80M16 -40V-72M9 -28L29 -48" stroke="{c}" stroke-width="10" stroke-linecap="round" fill="none"/>
<path d="M-23 -52H20V-30C18 -22 16 -16 12 -12H-17C-21 -20 -23 -30 -23 -42Z" fill="{c}"/>
<path d="M-10 -46V-34M0 -48V-32M10 -46V-34" stroke="{c-}" stroke-width="3" stroke-linecap="round"/>
<rect x="-22" y="-17" width="44" height="17" rx="6" fill="{c2}"/>
<path d="M-13 -14V-3M-4 -14V-3M5 -14V-3M14 -14V-3" stroke="{c2-}" stroke-width="3" stroke-linecap="round"/>
"""
prop("gloves", 128, 94, '<g transform="translate(-26 -2) rotate(-5) scale(-1 1)">' + GLOVE + '</g><g transform="translate(26 -2) rotate(5)">' + GLOVE + "</g>",
     c="violet", c2="cream", desc="qo'lqop (bir juft)")

prop("belt", 128, 66, """<g transform="translate(0 -5)">
<path d="M-60 -38C-60 -52 -32 -60 0 -60C32 -60 60 -52 60 -38L56 -24C48 -36 26 -42 0 -42C-26 -42 -48 -36 -56 -24Z" fill="{c--}"/>
<path d="M-62 -40C-62 -26 -34 -18 0 -18C34 -18 62 -26 62 -40V-20C62 -6 34 2 0 2C-34 2 -62 -6 -62 -20Z" fill="{c}" transform="translate(0 -2)"/>
<path d="M62 -42C62 -28 34 -20 0 -20V-14C30 -14 54 -20 62 -30ZM62 -22C62 -8 34 0 0 0C20 -2 48 -10 52 -30L62 -38Z" fill="{c-}"/>
<path d="M-56 -30C-44 -20 -24 -16 -20 -16M-56 -16C-44 -7 -26 -4 -22 -4M22 -4C34 -5 46 -9 56 -16" stroke="{c+}" stroke-width="2" stroke-dasharray="5 4" fill="none"/>
<rect x="-17" y="-25" width="32" height="30" rx="5" transform="translate(0 -3)" fill="none" stroke="{c2}" stroke-width="6"/>
<path d="M-17 -13H8" stroke="{c2+}" stroke-width="5" stroke-linecap="round"/>
<path d="M28 -10V-10M38 -13V-13M47 -17V-17" stroke="{c--}" stroke-width="5" stroke-linecap="round"/></g>
""", c="brown", c2="gold", hold=(0, -14), desc="kamar; c2 — to'qa")

prop("button-shirt", 60, 60, """
<circle cx="0" cy="-30" r="30" fill="{c-}"/><circle cx="-1" cy="-32" r="28" fill="{c}"/>
<circle cx="0" cy="-31" r="20" fill="{c-}"/><circle cx="1" cy="-29" r="19" fill="{c+}"/>
<circle cx="-6" cy="-36" r="4" fill="{c--}"/><circle cx="7" cy="-36" r="4" fill="{c--}"/><circle cx="-6" cy="-23" r="4" fill="{c--}"/><circle cx="7" cy="-23" r="4" fill="{c--}"/>
<path d="M-6 -36L7 -23M7 -36L-6 -23" stroke="{c2}" stroke-width="4" stroke-linecap="round"/>
<path d="M-24 -38C-22 -46 -16 -52 -9 -55" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="coral", c2="cream", desc="kiyim tugmasi")

prop("zip", 74, 124, """
<path d="M-36 -124H-16C-14 -100 -8 -84 0 -74V0H-24C-27 0 -28 -2 -28 -5V-60C-28 -84 -34 -104 -36 -124Z" fill="{c}"/>
<path d="M36 -124H16C14 -100 8 -84 0 -74V0H24C27 0 28 -2 28 -5V-60C28 -84 34 -104 36 -124Z" fill="{c-}"/>
<path d="M-18 -124C-16 -100 -10 -82 -2 -72M18 -124C16 -100 10 -82 2 -72" stroke="{c2}" stroke-width="9" stroke-dasharray="5 3" fill="none"/>
<path d="M0 -70V-4" stroke="{c2-}" stroke-width="12"/>
<path d="M0 -70V-4" stroke="{c2+}" stroke-width="14" stroke-dasharray="3 4"/>
<path d="M-14 -84C-8 -88 8 -88 14 -84L10 -60C9 -56 -9 -56 -10 -60Z" fill="{c2}"/>
<path d="M4 -87C8 -87 12 -86 14 -84L10 -60C9 -57 5 -57 2 -57C6 -66 6 -78 4 -87Z" fill="{c2-}"/>
<path d="M-5 -72H5L8 -36C8 -28 -8 -28 -8 -36Z" fill="{c2+}" stroke="{c2--}" stroke-width="2"/>
<rect x="-3" y="-45" width="6" height="9" rx="3" fill="{c2--}"/>
""", c="blue", c2="gold", hold=(0, -36), desc="zamok (molniya)")

prop("needle-thread", 104, 92, """
<path d="M-6 -30C14 -20 10 2 26 -4C40 -10 18 -34 36 -52C42 -58 46 -66 41 -76" stroke="{c}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M49 -88C52 -84 50 -78 46 -70L17 -10L18 -14L41 -80C44 -88 47 -91 49 -88Z" fill="#CFD2E0"/>
<path d="M49 -88C52 -84 50 -78 46 -70L17 -10L44 -74Z" fill="#8E90AE"/>
<path d="M46 -82L43 -75" stroke="#4A4763" stroke-width="3" stroke-linecap="round"/>
<rect x="-46" y="-66" width="44" height="50" rx="7" fill="{c}"/>
<path d="M-12 -66H-9C-5 -66 -2 -63 -2 -59V-23C-2 -19 -5 -16 -9 -16H-16C-10 -30 -10 -52 -12 -66Z" fill="{c-}"/>
<path d="M-45 -52L-3 -58M-45 -42L-3 -48M-45 -32L-3 -38M-45 -22L-3 -28" stroke="{c-}" stroke-width="3"/>
<path d="M-50 -78C-50 -82 -47 -84 -44 -84H-4C-1 -84 2 -82 2 -78V-70C2 -66 -1 -64 -4 -64H-44C-47 -64 -50 -66 -50 -70ZM-50 -14C-50 -18 -47 -20 -44 -20H-4C-1 -20 2 -18 2 -14V-6C2 -2 -1 0 -4 0H-44C-47 0 -50 -2 -50 -6Z" fill="#D9AE82"/>
<path d="M-12 -84H-4C-1 -84 2 -82 2 -78V-70C2 -66 -1 -64 -4 -64H-14C-10 -70 -10 -78 -12 -84ZM-12 -20H-4C-1 -20 2 -18 2 -14V-6C2 -2 -1 0 -4 0H-14C-10 -6 -10 -14 -12 -20Z" fill="#B98A62"/>
<path d="M-42 -78H-26M-42 -14H-26" stroke="#F1D9BD" stroke-width="4" stroke-linecap="round"/>
""", c="magenta", desc="ip g'altagi va igna; c — ip rangi")

prop("wool-ball", 104, 100, """
<path d="M-10 -44L34 -94" stroke="#D9AE82" stroke-width="6" stroke-linecap="round"/><path d="M-4 -40L-34 -92" stroke="#C39468" stroke-width="6" stroke-linecap="round"/>
<circle cx="35" cy="-94" r="6" fill="#E8596A"/><circle cx="-35" cy="-93" r="6" fill="#E8596A"/>
<path d="M4 -4C24 2 36 -2 50 -6" stroke="{c-}" stroke-width="5" stroke-linecap="round" fill="none"/>
<circle cx="-4" cy="-36" r="36" fill="{c}"/>
<path d="M10 -69C28 -62 36 -42 30 -24C24 -6 4 4 -14 -2C14 -8 26 -40 10 -69Z" fill="{c-}"/>
<path d="M-34 -56C-20 -62 6 -50 20 -18M-39 -44C-24 -50 -2 -38 10 -8M-40 -30C-28 -34 -12 -26 -4 -4M-20 -68C-4 -68 16 -56 27 -36" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".7"/>
<path d="M-28 -12C-18 -34 0 -50 22 -58M-18 -4C-6 -24 10 -36 30 -42" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="pink", desc="kalava va to'qish ignalari")

prop("hanger", 124, 74, """
<path d="M0 -42V-50C0 -56 11 -56 11 -64C11 -71 -8 -73 -9 -62" stroke="#A9A9BD" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M0 -44C6 -44 10 -41 14 -38L56 -13C63 -8 61 0 53 0H-53C-61 0 -63 -8 -56 -13L-14 -38C-10 -41 -6 -44 0 -44ZM0 -32C-3 -32 -6 -30 -8 -29L-38 -10H38L8 -29C6 -30 3 -32 0 -32Z" fill="{c}" fill-rule="evenodd"/>
<path d="M-53 0C-59 0 -62 -4 -61 -8C-50 -4 50 -4 61 -8C62 -4 59 0 53 0Z" fill="{c-}"/>
<path d="M-46 -14L-14 -33" stroke="{c+}" stroke-width="4" stroke-linecap="round"/>
""", c="#C98F62", hold=(0, -64), desc="kiyim ilgich")

prop("clothes-rack", 270, 250, """
<rect x="-118" y="-240" width="9" height="230" rx="4" fill="{c}"/><rect x="109" y="-240" width="9" height="230" rx="4" fill="{c-}"/>
<rect x="-132" y="-18" width="38" height="8" rx="4" fill="{c-}"/><rect x="94" y="-18" width="38" height="8" rx="4" fill="{c-}"/>
<rect x="-112" y="-46" width="224" height="7" rx="3" fill="{c-}"/>
<path d="M-125 -5V-5M-101 -5V-5M101 -5V-5M125 -5V-5" stroke="#4A4763" stroke-width="10" stroke-linecap="round"/>
<path d="M-76 -240V-222M-30 -240V-222M18 -240V-222M68 -240V-222" stroke="#8E90AE" stroke-width="4"/>
<path d="M-86 -224H-66C-54 -220 -50 -212 -48 -198L-44 -150L-54 -148L-57 -168L-56 -112H-96L-95 -168L-98 -148L-108 -150L-104 -198C-102 -212 -98 -220 -86 -224Z" fill="{c2}"/>
<path d="M-66 -224C-54 -220 -50 -212 -48 -198L-44 -150L-54 -148L-57 -168L-56 -112H-70C-66 -140 -66 -180 -72 -224ZM-86 -224C-82 -214 -70 -214 -66 -224Z" fill="{c2-}"/>
<path d="M-38 -224H-22L-8 -212L-14 -164L0 -66C-18 -58 -42 -58 -60 -66L-46 -164L-52 -212Z" fill="{c3}"/>
<path d="M-22 -224L-8 -212L-14 -164L0 -66C-8 -62 -16 -61 -24 -60C-22 -110 -22 -170 -28 -224ZM-46 -168H-14L-14 -158H-46Z" fill="{c3-}"/>
<path d="M10 -224H26C38 -220 44 -214 46 -202L42 -140H34V-108H2V-140H-6L-10 -202C-8 -214 -2 -220 10 -224Z" fill="#F7F3FF"/>
<path d="M26 -224C38 -220 44 -214 46 -202L42 -140H34V-108H22C28 -150 28 -190 22 -224Z" fill="#DAD6E8"/>
<path d="M0 -196H36M0 -182H36M0 -168H36M0 -154H36M2 -140H34M2 -126H34" stroke="#5B8DEF" stroke-width="5"/>
<path d="M58 -224H78C92 -220 98 -212 100 -198L98 -120H90L94 -74H42L46 -120H38L36 -198C38 -212 44 -220 58 -224Z" fill="#C99462"/>
<path d="M78 -224C92 -220 98 -212 100 -198L98 -120H90L94 -74H76C82 -120 82 -180 74 -224ZM58 -224L68 -178L78 -224L68 -218Z" fill="#A97650"/>
<path d="M68 -178V-74M56 -150V-150M56 -126V-126" stroke="#7D533B" stroke-width="3" stroke-linecap="round"/>
<rect x="-128" y="-250" width="256" height="11" rx="5" fill="{c}"/><rect x="-122" y="-248" width="244" height="3" rx="1" fill="{c++}"/>
""", shadow=1, c="grey", c2="coral", c3="violet", desc="kiyimlar osilgan ilgich-stoyka")

prop("swimsuit", 66, 116, """
<path d="M-20 -114L-22 -90M20 -114L22 -90" stroke="{c-}" stroke-width="7" stroke-linecap="round"/>
<path d="M-26 -92C-14 -96 -6 -90 0 -82C6 -90 14 -96 26 -92C30 -84 24 -66 25 -56C26 -44 32 -34 33 -22C24 -20 14 -12 9 -2C6 1 -6 1 -9 -2C-14 -12 -24 -20 -33 -22C-32 -34 -26 -44 -25 -56C-24 -66 -30 -84 -26 -92Z" fill="{c}"/>
<path d="M26 -92C30 -84 24 -66 25 -56C26 -44 32 -34 33 -22C24 -20 14 -12 9 -2C8 -1 5 0 2 0C16 -28 18 -60 12 -91C17 -94 21 -94 26 -92Z" fill="{c-}"/>
<path d="M-25 -58C-10 -50 10 -50 25 -58L27 -46C12 -38 -12 -38 -28 -46Z" fill="{c2}"/>
<path d="M-18 -84V-84M-10 -72V-72M8 -74V-74M18 -82V-82M-16 -28V-28M0 -20V-20M14 -28V-28" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>
""", c="teal", c2="yellow", hold=(0, -108), desc="ayollar suzish kiyimi")

# --- taqinchoq va bezaklar ---------------------------------------------------------------------------------------

prop("glasses", 108, 44, """
<path d="M-48 -34C-52 -38 -53 -42 -50 -43M48 -34C52 -38 53 -42 50 -43" stroke="{c-}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-46 -36C-38 -41 -18 -41 -10 -36C-8 -18 -14 -4 -28 -4C-42 -4 -48 -18 -46 -36ZM46 -36C38 -41 18 -41 10 -36C8 -18 14 -4 28 -4C42 -4 48 -18 46 -36Z" fill="{c2}" opacity=".6" stroke="none"/>
<path d="M-36 -36L-44 -20M-26 -37L-38 -10M20 -37L12 -20" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".8"/>
<path d="M-46 -36C-38 -41 -18 -41 -10 -36C-8 -18 -14 -4 -28 -4C-42 -4 -48 -18 -46 -36ZM46 -36C38 -41 18 -41 10 -36C8 -18 14 -4 28 -4C42 -4 48 -18 46 -36Z" fill="none" stroke="{c}" stroke-width="7" stroke-linejoin="round"/>
<path d="M-10 -28C-5 -34 5 -34 10 -28" stroke="{c}" stroke-width="6" fill="none"/>
<path d="M-40 -39C-32 -41 -22 -41 -16 -39M16 -39C22 -41 32 -41 40 -39" stroke="{c+}" stroke-width="2" stroke-linecap="round" fill="none"/>
""", c="black", c2="sky", desc="ko'zoynak; c — gardish")

prop("sunglasses", 112, 46, """
<path d="M-50 -34C-54 -38 -55 -42 -52 -44M50 -34C54 -38 55 -42 52 -44" stroke="{c-}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-54 -42C-40 -46 -20 -44 -6 -38H6C20 -44 40 -46 54 -42C56 -38 54 -32 50 -30C50 -12 42 0 28 0C14 0 8 -12 6 -26C4 -30 -4 -30 -6 -26C-8 -12 -14 0 -28 0C-42 0 -50 -12 -50 -30C-54 -32 -56 -38 -54 -42Z" fill="{c}"/>
<path d="M-44 -35C-36 -38 -20 -36 -12 -32C-12 -16 -18 -6 -28 -6C-38 -6 -44 -18 -44 -35ZM44 -35C36 -38 20 -36 12 -32C12 -16 18 -6 28 -6C38 -6 44 -18 44 -35Z" fill="{c2}"/>
<path d="M-36 -36L-43 -26M-24 -35L-38 -13M28 -36L15 -18" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".45"/>
<path d="M-48 -40C-38 -42 -26 -41 -16 -38" stroke="{c++}" stroke-width="2" stroke-linecap="round" fill="none" opacity=".7"/>
""", c="black", c2="#7A5BB5", desc="quyosh ko'zoynagi")

prop("watch", 56, 116, """
<path d="M-15 -84L-13 -112C-13 -115 -11 -116 -9 -116H9C11 -116 13 -115 13 -112L15 -84Z" fill="{c}"/>
<path d="M-15 -32L-12 -5C-12 -2 -10 0 -8 0H8C10 0 12 -2 12 -5L15 -32Z" fill="{c}"/>
<path d="M5 -116H9C11 -116 13 -115 13 -112L15 -84H6ZM6 -32H15L12 -5C12 -2 10 0 8 0H4Z" fill="{c-}"/>
<path d="M0 -20V-20M0 -12V-12" stroke="{c--}" stroke-width="4" stroke-linecap="round"/>
<path d="M-9 -108H7" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
<rect x="24" y="-62" width="6" height="9" rx="2" fill="{c2-}"/>
<circle cx="0" cy="-58" r="27" fill="{c2}"/><path d="M8 -84C20 -80 27 -70 27 -58C27 -43 15 -31 0 -31C18 -40 24 -64 8 -84Z" fill="{c2-}"/>
<circle cx="0" cy="-58" r="20" fill="#FFFFFF"/>
<path d="M0 -74V-72M0 -44V-42M-16 -58H-14M14 -58H16" stroke="#8E90AE" stroke-width="3" stroke-linecap="round"/>
<path d="M0 -58V-70M0 -58L9 -52" stroke="#35314F" stroke-width="4" stroke-linecap="round"/><circle cx="0" cy="-58" r="3" fill="#E8596A"/>
""", c="brown", c2="gold", hold=(0, -8), desc="qo'l soati; c — tasma")

prop("ring", 62, 84, """
<circle cx="0" cy="-28" r="24" fill="none" stroke="{c}" stroke-width="9"/>
<path d="M12 -49C22 -44 26 -36 26 -28C26 -12 14 -2 0 -2C-8 -2 -15 -5 -20 -10" stroke="{c-}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-23 -36C-20 -44 -15 -48 -9 -51" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-15 -62L-7 -48H7L15 -62" fill="{c-}" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>
<path d="M-14 -84H14L24 -71L0 -48L-24 -71Z" fill="{c2}"/>
<path d="M-14 -84L-8 -71H-24ZM8 -71H24L0 -48Z" fill="{c2-}"/><path d="M-14 -84H14L8 -71H-8Z" fill="{c2++}"/><path d="M-8 -71H8L0 -48Z" fill="{c2+}"/>
""", c="gold", c2="#6CC8EE", desc="brilliantli uzuk; c2 — tosh")

prop("necklace", 100, 104, """
<path d="M-40 -100C-50 -60 -30 -34 0 -34C30 -34 50 -60 40 -100" stroke="{c-}" stroke-width="3" fill="none"/>
<path d="M-40 -100V-100M-44 -86V-86M-43 -72V-72M-37 -59V-59M-27 -48V-48M-15 -40V-40M40 -100V-100M44 -86V-86M43 -72V-72M37 -59V-59M27 -48V-48M15 -40V-40" stroke="{c-}" stroke-width="12" stroke-linecap="round"/>
<path d="M-41 -101V-101M-45 -87V-87M-44 -73V-73M-38 -60V-60M-28 -49V-49M-16 -41V-41M39 -101V-101M43 -87V-87M42 -73V-73M36 -60V-60M26 -49V-49M14 -41V-41" stroke="{c}" stroke-width="9" stroke-linecap="round"/>
<circle cx="0" cy="-36" r="6" fill="#F2B632"/>
<path d="M0 -34C-12 -22 -17 -16 -17 -11C-17 -4 -10 0 0 0C10 0 17 -4 17 -11C17 -16 12 -22 0 -34Z" fill="#F2B632"/>
<path d="M0 -27C-9 -18 -12 -14 -12 -11C-12 -7 -7 -4 0 -4C7 -4 12 -7 12 -11C12 -14 9 -18 0 -27Z" fill="{c2}"/>
<path d="M0 -27C9 -18 12 -14 12 -11C12 -7 7 -4 0 -4C5 -10 5 -18 0 -27Z" fill="{c2-}"/>
<circle cx="-5" cy="-12" r="2" fill="#FFFFFF"/>
""", c="#F3E9F4", c2="red", hold=(0, -98), desc="marvarid marjon, toshli kulon; c2 — tosh")

EARRING = """
<path d="M0 -58C-4 -72 10 -78 11 -66" stroke="{c}" stroke-width="4" stroke-linecap="round" fill="none"/>
<circle cx="0" cy="-53" r="6" fill="{c}"/><path d="M0 -48V-40" stroke="{c-}" stroke-width="3"/>
<path d="M0 -42C-9 -28 -14 -22 -14 -14C-14 -6 -8 0 0 0C8 0 14 -6 14 -14C14 -22 9 -28 0 -42Z" fill="{c}"/>
<path d="M0 -34C-7 -24 -10 -19 -10 -14C-10 -8 -6 -4 0 -4C6 -4 10 -8 10 -14C10 -19 7 -24 0 -34Z" fill="{c2}"/>
<path d="M0 -34C7 -24 10 -19 10 -14C10 -8 6 -4 0 -4C5 -12 5 -22 0 -34Z" fill="{c2-}"/>
<path d="M-5 -16C-5 -19 -4 -21 -3 -22" stroke="{c2++}" stroke-width="3" stroke-linecap="round" fill="none"/>
"""
prop("earrings", 76, 76, '<g transform="translate(-20 0)">' + EARRING + '</g><g transform="translate(22 -4) rotate(-6)">' + EARRING + "</g>",
     c="gold", c2="green", hold=(0, -66), desc="bir juft zirak; c2 — tosh")

prop("crown", 108, 80, """
<path d="M-40 -20L-50 -60C-50 -62 -48 -63 -46 -61L-28 -42L-3 -74C-1 -76 1 -76 3 -74L28 -42L46 -61C48 -63 50 -62 50 -60L40 -20Z" fill="{c}"/>
<path d="M3 -74L28 -42L46 -61C48 -63 50 -62 50 -60L40 -20H16C22 -40 14 -60 0 -75C1 -76 2 -75 3 -74Z" fill="{c-}"/>
<circle cx="0" cy="-74" r="6" fill="{c+}"/><circle cx="-49" cy="-62" r="5" fill="{c+}"/><circle cx="49" cy="-62" r="5" fill="{c}"/>
<path d="M-42 -22C-20 -16 20 -16 42 -22L40 -5C20 1 -20 1 -40 -5Z" fill="{c+}"/>
<path d="M42 -22L40 -5C30 -2 20 -1 12 0C18 -6 20 -12 18 -18C28 -19 36 -20 42 -22Z" fill="{c}"/>
<path d="M0 -54L8 -42L0 -30L-8 -42Z" fill="{c2}"/><path d="M0 -54L8 -42L0 -30Z" fill="{c2-}"/>
<circle cx="-27" cy="-32" r="4" fill="#5B8DEF"/><circle cx="27" cy="-32" r="4" fill="#4C76C9"/>
<path d="M-28 -11V-11M28 -11V-11" stroke="{c2}" stroke-width="7" stroke-linecap="round"/><path d="M-14 -9V-9M14 -9V-9M0 -8V-8" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/>
<path d="M-42 -48L-36 -28" stroke="{c++}" stroke-width="4" stroke-linecap="round"/>
""", c="gold", c2="red", desc="toj")

prop("handbag", 108, 104, """
<path d="M-26 -56C-28 -110 28 -110 26 -56" stroke="{c--}" stroke-width="8" stroke-linecap="round" fill="none"/>
<path d="M-42 -64H42C45 -64 47 -62 48 -59L54 -8C54 -3 51 0 46 0H-46C-51 0 -54 -3 -54 -8L-48 -59C-47 -62 -45 -64 -42 -64Z" fill="{c}"/>
<path d="M42 -64C45 -64 47 -62 48 -59L54 -8C54 -3 51 0 46 0H22C34 -18 34 -44 28 -64Z" fill="{c-}"/>
<path d="M-44 -64H44C48 -64 49 -60 48 -57C42 -38 24 -28 0 -28C-24 -28 -42 -38 -48 -57C-49 -60 -48 -64 -44 -64Z" fill="{c+}"/>
<path d="M44 -64C48 -64 49 -60 48 -57C42 -38 24 -28 0 -28C18 -34 28 -48 28 -64Z" fill="{c}"/>
<path d="M-42 -58C-36 -42 -20 -34 0 -34C20 -34 36 -42 42 -58" stroke="{c-}" stroke-width="2" stroke-dasharray="4 4" fill="none"/>
<circle cx="-26" cy="-58" r="5" fill="{c2}"/><circle cx="26" cy="-58" r="5" fill="{c2}"/>
<rect x="-9" y="-38" width="18" height="16" rx="5" fill="{c2}"/><rect x="-4" y="-33" width="8" height="6" rx="3" fill="{c2--}"/>
""", c="coral", c2="gold", hold=(0, -96), desc="ayollar sumkasi")

prop("perfume", 68, 100, """
<path d="M-10 -72H10V-62H-10Z" fill="#C9A24A"/>
<rect x="-14" y="-100" width="28" height="29" rx="5" fill="{c2}"/><path d="M5 -100H9C12 -100 14 -98 14 -95V-76C14 -73 12 -71 9 -71H3C7 -80 8 -90 5 -100Z" fill="{c2-}"/>
<path d="M-8 -94V-80" stroke="{c2++}" stroke-width="4" stroke-linecap="round"/>
<path d="M-22 -64H22C29 -64 34 -59 34 -52V-12C34 -5 29 0 22 0H-22C-29 0 -34 -5 -34 -12V-52C-34 -59 -29 -64 -22 -64Z" fill="{c++}"/>
<path d="M-28 -44C-14 -48 10 -40 28 -45V-14C28 -9 25 -6 20 -6H-20C-25 -6 -28 -9 -28 -14Z" fill="{c}"/>
<path d="M22 -64C29 -64 34 -59 34 -52V-12C34 -5 29 0 22 0H12C22 -16 24 -44 16 -64Z" fill="{c-}" opacity=".45"/>
<rect x="-15" y="-36" width="30" height="20" rx="4" fill="#FFFFFF"/><path d="M0 -20C-8 -25 -7 -32 -3 -32C-1 -32 0 -31 0 -29C0 -31 1 -32 3 -32C7 -32 8 -25 0 -20Z" fill="{c-}"/>
<path d="M-27 -52C-27 -55 -25 -57 -22 -57H-8" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="pink", c2="gold", desc="atir")

prop("lipstick", 40, 100, """
<path d="M-11 -46V-82C-11 -92 2 -100 9 -100C11 -100 11 -98 11 -95V-46Z" fill="{c}"/>
<path d="M3 -46V-86C3 -92 6 -97 9 -100C11 -100 11 -98 11 -95V-46Z" fill="{c-}"/>
<path d="M-11 -82C-11 -92 2 -100 9 -100C10 -92 0 -80 -11 -78Z" fill="{c+}"/>
<rect x="-14" y="-58" width="28" height="22" rx="2" fill="{c2}"/><rect x="5" y="-58" width="9" height="22" rx="2" fill="{c2-}"/><path d="M-9 -54V-42" stroke="{c2++}" stroke-width="4" stroke-linecap="round"/>
<path d="M-20 -38H20V-5C20 -2 18 0 15 0H-15C-18 0 -20 -2 -20 -5Z" fill="{c3}"/><path d="M8 -38H20V-5C20 -2 18 0 15 0H5C9 -10 10 -26 8 -38Z" fill="{c3-}"/>
<path d="M-20 -30H20" stroke="{c2}" stroke-width="4"/><path d="M-13 -22V-9" stroke="{c3+}" stroke-width="4" stroke-linecap="round"/>
""", c="red", c2="gold", c3="black", hold=(0, -18), desc="lab bo'yog'i; c — rangi")

prop("razor", 64, 108, """
<path d="M-6 -80H6L8 -8C8 -3 5 0 0 0C-5 0 -8 -3 -8 -8Z" fill="{c}"/>
<path d="M1 -80H6L8 -8C8 -3 5 0 0 0C3 -20 3 -50 1 -80Z" fill="{c-}"/>
<path d="M-4 -44H4M-4 -36H4M-4 -28H4M-4 -20H4" stroke="{c--}" stroke-width="3" stroke-linecap="round"/>
<path d="M-20 -84H20L8 -72H-8Z" fill="{c-}"/>
<rect x="-32" y="-108" width="64" height="26" rx="8" fill="{c}"/><path d="M20 -108H24C29 -108 32 -104 32 -100V-90C32 -85 29 -82 24 -82H16C22 -90 23 -100 20 -108Z" fill="{c-}"/>
<rect x="-25" y="-102" width="50" height="14" rx="3" fill="#EEF0F8"/><path d="M-25 -98H25M-25 -92H25" stroke="#8E90AE" stroke-width="2"/>
<path d="M-24 -105H18" stroke="{c2}" stroke-width="4" stroke-linecap="round"/>
""", c="blue", c2="mint", hold=(0, -28), desc="soqol olish dastgohi")

prop("mask-face", 124, 64, """
<path d="M-38 -52C-64 -58 -66 -12 -38 -16M38 -52C64 -58 66 -12 38 -16" stroke="#C9CBDD" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-40 -54C-26 -56 -12 -64 0 -64C12 -64 26 -56 40 -54C44 -40 44 -26 38 -14C26 -10 14 0 0 0C-14 0 -26 -10 -38 -14C-44 -26 -44 -40 -40 -54Z" fill="{c}"/>
<path d="M14 -61C24 -58 32 -55 40 -54C44 -40 44 -26 38 -14C28 -11 18 -4 8 -1C22 -20 24 -42 14 -61Z" fill="{c-}"/>
<path d="M-40 -54C-26 -56 -12 -64 0 -64C12 -64 26 -56 40 -54L41 -48C26 -50 12 -57 0 -57C-12 -57 -26 -50 -41 -48Z" fill="{c++}"/>
<path d="M-41 -38C-24 -38 -14 -44 0 -44C14 -44 24 -38 41 -38M-42 -28C-24 -27 -14 -31 0 -31C14 -31 24 -27 42 -28M-40 -19C-24 -16 -14 -18 0 -18C14 -18 24 -16 40 -19" stroke="{c--}" stroke-width="2" stroke-linecap="round" fill="none"/>
<path d="M-12 -61C-4 -63 4 -63 12 -61" stroke="{c-}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="sky", desc="tibbiy niqob")

# --- qo'llar (c — teri rangi, c2 — yeng) -------------------------------------------------------------------------

SKIN = "#F0B791"

prop("hand-open", 100, 124, """
<path d="M-20 -58L-38 -88M-8 -62L-16 -106M7 -62L9 -114M20 -58L32 -100M20 -32L42 -56" stroke="{c-}" stroke-width="16" stroke-linecap="round"/>
<path d="M-21 -58L-39 -88M-9 -62L-17 -106M6 -62L8 -114M19 -58L31 -100M18 -31L41 -57" stroke="{c}" stroke-width="13" stroke-linecap="round"/>
<path d="M-28 -64L27 -64C30 -50 32 -36 26 -26C22 -18 18 -16 18 0H-16V-14C-28 -24 -32 -44 -28 -64Z" fill="{c}"/>
<path d="M27 -64C30 -50 32 -36 26 -26C22 -18 18 -16 18 0H6C8 -14 20 -28 20 -44Z" fill="{c-}" opacity=".6"/>
<path d="M-22 -46C-12 -40 4 -44 14 -54M-24 -36C-12 -32 0 -34 8 -40M14 -44C6 -36 4 -26 6 -14" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".6"/>
<path d="M-22 -16H24L27 0H-25Z" fill="{c2}"/><path d="M12 -16H24L27 0H13Z" fill="{c2-}"/><rect x="-24" y="-20" width="50" height="8" rx="4" fill="#FFFFFF"/>
""", c=SKIN, c2="blue", hold=(0, -44), desc="ochiq kaft, barmoqlar yoyilgan (besh)")

prop("hand-stop", 84, 132, """
<path d="M-21 -64V-100M-7 -64V-114M7 -64V-118M21 -64V-106M20 -38L34 -62" stroke="{c-}" stroke-width="15" stroke-linecap="round"/>
<path d="M-22 -64V-100M-8 -64V-114M6 -64V-118M20 -64V-106M18 -37L33 -63" stroke="{c}" stroke-width="12" stroke-linecap="round"/>
<path d="M-28 -72H28V-46C28 -34 20 -30 18 -18H-18C-20 -30 -28 -40 -28 -54Z" fill="{c}"/>
<path d="M28 -72V-46C28 -34 20 -30 18 -18H8C8 -32 20 -40 20 -58V-72Z" fill="{c-}" opacity=".6"/>
<path d="M-22 -58C-12 -52 6 -56 16 -66M-23 -48C-12 -44 0 -46 8 -52M14 -56C6 -48 4 -38 6 -28" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".6"/>
<path d="M-26 -24H26L30 0H-30Z" fill="{c2}"/><path d="M12 -24H26L30 0H14Z" fill="{c2-}"/>
<rect x="-28" y="-29" width="56" height="10" rx="5" fill="#FFFFFF"/>
""", c=SKIN, c2="red", hold=(0, -60), desc="to'xta ishorasi: kaft oldinga, barmoqlar jips")

THUMB = """
<path d="M-48 -48H-30V-4H-48C-50 -4 -51 -5 -51 -7V-45C-51 -47 -50 -48 -48 -48Z" fill="{c2}"/><path d="M-51 -16H-30V-4H-48C-50 -4 -51 -5 -51 -7Z" fill="{c2-}"/>
<rect x="-34" y="-50" width="10" height="48" rx="4" fill="#FFFFFF"/>
<path d="M-26 -46C-12 -48 -8 -64 -7 -82C-7 -98 15 -98 16 -82C16 -70 13 -62 10 -54L24 -52V-2H-4C-14 -2 -18 -8 -26 -8Z" fill="{c}"/>
<path d="M9 -92C14 -91 16 -87 16 -82C16 -70 13 -62 10 -54L2 -50C8 -62 12 -78 9 -92ZM-26 -18C-14 -16 -8 -10 6 -10V-2H-4C-14 -2 -18 -8 -26 -8Z" fill="{c-}"/>
<path d="M8 -46H36M8 -33H40M8 -20H38M10 -8H31" stroke="{c-}" stroke-width="15" stroke-linecap="round"/>
<path d="M8 -47H35M8 -34H39M8 -21H37M10 -9H30" stroke="{c}" stroke-width="11" stroke-linecap="round"/>
<path d="M-3 -80C-3 -84 -1 -87 2 -88" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
"""
prop("thumbs-up", 104, 96, THUMB, c=SKIN, c2="blue", desc="bosh barmoq yuqoriga: zo'r, yoqdi")
prop("thumbs-down", 104, 96, '<g transform="translate(0 -96) scale(1 -1)">' + THUMB + "</g>", c=SKIN, c2="red", desc="bosh barmoq pastga: yomon, yoqmadi")

prop("hand-point", 132, 70, """
<path d="M-62 -58H-42V-8H-62C-64 -8 -66 -10 -66 -12V-54C-66 -56 -64 -58 -62 -58Z" fill="{c2}"/><path d="M-66 -22H-42V-8H-62C-64 -8 -66 -10 -66 -12Z" fill="{c2-}"/>
<rect x="-46" y="-60" width="10" height="54" rx="4" fill="#FFFFFF"/>
<path d="M-38 -54C-24 -58 -10 -60 2 -54L6 -4C-10 2 -24 -8 -38 -10Z" fill="{c}"/>
<path d="M-38 -20C-24 -16 -12 -10 4 -14L6 -4C-10 2 -24 -8 -38 -10Z" fill="{c-}"/>
<path d="M-4 -46H57" stroke="{c-}" stroke-width="17" stroke-linecap="round"/><path d="M-4 -47H57" stroke="{c}" stroke-width="13" stroke-linecap="round"/>
<path d="M-2 -31H18M-4 -19H16M-6 -8H8" stroke="{c-}" stroke-width="14" stroke-linecap="round"/>
<path d="M-2 -32H17M-4 -20H15M-6 -9H7" stroke="{c}" stroke-width="10" stroke-linecap="round"/>
<path d="M-26 -50C-14 -62 -2 -62 12 -60" stroke="{c-}" stroke-width="15" stroke-linecap="round" fill="none"/>
<path d="M-28 -50C-16 -63 -2 -63 12 -61" stroke="{c}" stroke-width="12" stroke-linecap="round" fill="none"/>
<path d="M54 -51H60" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
""", c=SKIN, c2="blue", hold=(-20, -30), desc="ko'rsatkich barmoq o'ngga ko'rsatyapti (chapga: flip)")

prop("hand-ok", 96, 128, """
<path d="M-24 -56L-38 -92M-12 -60L-18 -112M4 -60L6 -118" stroke="{c-}" stroke-width="16" stroke-linecap="round"/>
<path d="M-25 -56L-39 -92M-13 -60L-19 -112M3 -60L5 -118" stroke="{c}" stroke-width="13" stroke-linecap="round"/>
<path d="M-32 -60C-24 -70 8 -72 18 -62C22 -48 26 -36 18 -28C14 -24 14 -20 14 -14H-18V-22C-30 -30 -34 -46 -32 -60Z" fill="{c}"/>
<path d="M14 -62C20 -80 40 -80 42 -60M8 -30C22 -28 36 -36 42 -58" stroke="{c-}" stroke-width="16" stroke-linecap="round" fill="none"/>
<path d="M13 -63C19 -81 39 -81 41 -61M6 -31C21 -29 35 -37 41 -59" stroke="{c}" stroke-width="13" stroke-linecap="round" fill="none"/>
<path d="M-24 -48C-14 -44 -4 -46 6 -52M-24 -38C-16 -36 -8 -37 0 -41" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".6"/>
<path d="M-24 -20H20L24 0H-28Z" fill="{c2}"/><path d="M8 -20H20L24 0H10Z" fill="{c2-}"/><rect x="-26" y="-24" width="48" height="9" rx="4" fill="#FFFFFF"/>
""", c=SKIN, c2="teal", desc="OK ishorasi")

prop("fist", 78, 100, """
<path d="M-32 -52C-32 -36 -24 -30 -20 -18H22C24 -30 34 -40 34 -58Z" fill="{c}"/>
<path d="M34 -58C34 -40 24 -30 22 -18H8C10 -34 22 -42 22 -58Z" fill="{c-}"/>
<path d="M-26 -84V-60M-9 -90V-60M8 -89V-60M25 -82V-60" stroke="{c-}" stroke-width="18" stroke-linecap="round"/>
<path d="M-27 -84V-61M-10 -90V-61M7 -89V-61M24 -82V-61" stroke="{c}" stroke-width="14" stroke-linecap="round"/>
<path d="M30 -52C28 -38 14 -40 -10 -44" stroke="{c-}" stroke-width="19" stroke-linecap="round" fill="none"/>
<path d="M29 -54C27 -41 14 -42 -10 -46" stroke="{c}" stroke-width="15" stroke-linecap="round" fill="none"/>
<path d="M-15 -48C-15 -50 -13 -51 -9 -50" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-24 -24H26L30 0H-28Z" fill="{c2}"/><path d="M12 -24H26L30 0H14Z" fill="{c2-}"/><rect x="-27" y="-28" width="55" height="10" rx="5" fill="#FFFFFF"/>
""", c=SKIN, c2="orange", desc="musht (kuch, g'azab)")

prop("handshake", 180, 92, """
<path d="M58 -78L88 -86C89 -86 90 -85 90 -84V-32C90 -31 89 -30 88 -30L62 -28Z" fill="{c3}"/><path d="M60 -44L90 -46V-32C90 -31 89 -30 88 -30L62 -28Z" fill="{c3-}"/>
<path d="M56 -80L64 -82L68 -27L60 -25Z" fill="#FFFFFF"/>
<path d="M58 -76C40 -80 20 -82 4 -76L-22 -52L-30 -24L-6 -8L30 -14L60 -32Z" fill="{c2}"/>
<path d="M-26 -30L-14 -40M-16 -20L-2 -32M-4 -12L8 -22" stroke="{c2-}" stroke-width="16" stroke-linecap="round"/>
<path d="M-27 -31L-14 -42M-17 -21L-2 -34M-5 -13L8 -24" stroke="{c2}" stroke-width="13" stroke-linecap="round"/>
<path d="M-58 -78L-88 -86C-89 -86 -90 -85 -90 -84V-32C-90 -31 -89 -30 -88 -30L-62 -28Z" fill="{c4}"/><path d="M-60 -44L-90 -46V-32C-90 -31 -89 -30 -88 -30L-62 -28Z" fill="{c4-}"/>
<path d="M8 -52L40 -28M2 -44L32 -18M-6 -36L20 -10" stroke="{c-}" stroke-width="16" stroke-linecap="round"/>
<path d="M8 -54L40 -30M2 -46L32 -20M-6 -38L20 -12" stroke="{c}" stroke-width="13" stroke-linecap="round"/>
<path d="M-60 -76C-44 -80 -32 -80 -20 -76L16 -62L34 -44L18 -36L-8 -40C-20 -36 -36 -34 -60 -30Z" fill="{c}"/>
<path d="M-60 -42C-40 -44 -22 -50 -8 -46L-8 -40C-20 -36 -36 -34 -60 -30Z" fill="{c-}"/>
<path d="M-56 -80L-64 -82L-68 -27L-60 -25Z" fill="#FFFFFF"/>
<path d="M36 -72C20 -84 8 -80 -10 -64" stroke="{c2-}" stroke-width="17" stroke-linecap="round" fill="none"/>
<path d="M36 -74C20 -86 8 -82 -10 -66" stroke="{c2}" stroke-width="14" stroke-linecap="round" fill="none"/>
""", c=SKIN, c2="#B9784F", c3="coral", c4="blue", desc="qo'l siqishish; c, c2 — teri, c3, c4 — yenglar")

HEART_HAND = """
<path d="M-62 -6L-64 -54C-62 -64 -44 -64 -40 -50L-32 -6Z" fill="{c}"/>
<path d="M-50 -58C-60 -108 -22 -122 -4 -92" stroke="{c-}" stroke-width="19" stroke-linecap="round" fill="none"/>
<path d="M-52 -52C-57 -96 -24 -109 -9 -82" stroke="{c}" stroke-width="17" stroke-linecap="round" fill="none"/>
<path d="M-50 -46C-38 -38 -22 -34 -8 -26" stroke="{c-}" stroke-width="19" stroke-linecap="round" fill="none"/>
<path d="M-51 -47C-39 -40 -23 -36 -9 -28" stroke="{c}" stroke-width="15" stroke-linecap="round" fill="none"/>
<path d="M-66 -16H-28L-26 0H-68Z" fill="{c3}"/><path d="M-68 -5H-26V0H-68Z" fill="{c3-}"/><rect x="-68" y="-20" width="42" height="8" rx="4" fill="#FFFFFF"/>
"""
prop("hands-heart", 138, 120, '<path d="M0 -34C-24 -50 -36 -62 -34 -76C-32 -92 -10 -94 0 -76C10 -94 32 -92 34 -76C36 -62 24 -50 0 -34Z" fill="{c2}"/>'
     + HEART_HAND + '<g transform="scale(-1 1)">' + HEART_HAND + "</g>",
     c=SKIN, c2="red", c3="periwinkle", hold=(0, -66), desc="qo'llar bilan yasalgan yurak; c2 — yurak, c3 — yeng")

CUP_HAND = """
<path d="M-56 -36C-66 -46 -72 -58 -72 -72" stroke="{c-}" stroke-width="17" stroke-linecap="round" fill="none"/><path d="M-57 -37C-67 -47 -73 -59 -73 -73" stroke="{c}" stroke-width="13" stroke-linecap="round" fill="none"/>
<path d="M-9 -30V-72M-20 -30L-26 -78M-30 -32L-43 -76M-38 -34L-58 -66" stroke="{c-}" stroke-width="19" stroke-linecap="round"/>
<path d="M-10 -30V-73M-22 -30L-28 -79M-32 -32L-45 -77M-40 -34L-60 -67" stroke="{c}" stroke-width="14" stroke-linecap="round"/>
<path d="M1 -44C-18 -42 -44 -44 -64 -50C-62 -36 -50 -26 -42 -14H1Z" fill="{c}"/>
<path d="M-16 -46V-36M-32 -46L-30 -36M-47 -49L-43 -39" stroke="{c-}" stroke-width="4" stroke-linecap="round"/>
<path d="M-46 -14H-1V0H-42Z" fill="{c2}"/><path d="M-44 -5H-1V0H-42Z" fill="{c2-}"/><rect x="-49" y="-18" width="47" height="8" rx="4" fill="#FFFFFF"/>
"""
prop("two-hands-holding", 164, 88, '<ellipse cx="0" cy="-68" rx="66" ry="14" fill="{c--}"/>' + CUP_HAND + '<g transform="scale(-1 1)">' + CUP_HAND + '</g><path d="M0 -70V-22" stroke="{c--}" stroke-width="3" stroke-linecap="round"/>',
     c=SKIN, c2="teal", hold=(0, -72), desc="hovuch qilingan ikki kaft; buyumning tagi y=-70 da tursin")

prop("hand-palm-up", 150, 56, """
<path d="M-72 -40H-50V-2H-72C-74 -2 -75 -3 -75 -5V-37C-75 -39 -74 -40 -72 -40Z" fill="{c2}"/><path d="M-75 -14H-50V-2H-72C-74 -2 -75 -3 -75 -5Z" fill="{c2-}"/>
<path d="M10 -22H66M6 -14H54" stroke="{c-}" stroke-width="13" stroke-linecap="round"/>
<path d="M-48 -38C-28 -40 -14 -30 10 -30H66C74 -30 74 -20 66 -20L20 -16C10 -4 -6 0 -18 -2C-30 -2 -38 -6 -48 -8Z" fill="{c}"/>
<path d="M66 -20L20 -16C10 -4 -6 0 -18 -2C-30 -2 -38 -6 -48 -8V-14C-24 -8 0 -8 14 -20Z" fill="{c-}"/>
<path d="M-26 -36C-16 -44 -4 -48 10 -46" stroke="{c-}" stroke-width="15" stroke-linecap="round" fill="none"/><path d="M-28 -36C-17 -45 -4 -49 10 -47" stroke="{c}" stroke-width="12" stroke-linecap="round" fill="none"/>
<rect x="-54" y="-42" width="9" height="42" rx="4" fill="#FFFFFF"/>
""", c=SKIN, c2="blue", hold=(24, -36), desc="kafti tepaga ochiq bitta qo'l (berish, taklif); buyum x=30, y=-34 ustiga")

prop("hand-writing", 138, 104, """
<path d="M46 -52L69 -46V-2C69 -1 68 0 67 0L44 -2Z" fill="{c2}"/><path d="M45 -16L69 -14V-2C69 -1 68 0 67 0L44 -2Z" fill="{c2-}"/>
<path d="M-24 -8H14" stroke="{c-}" stroke-width="15" stroke-linecap="round"/><path d="M-24 -10H14" stroke="{c}" stroke-width="12" stroke-linecap="round"/>
<path d="M-28 -20H16" stroke="{c-}" stroke-width="16" stroke-linecap="round"/><path d="M-28 -22H16" stroke="{c}" stroke-width="13" stroke-linecap="round"/>
<path d="M-10 -34C-2 -58 24 -64 48 -50L46 -4H10C0 -4 -6 -20 -10 -34Z" fill="{c}"/><path d="M48 -18L46 -4H10C4 -4 0 -10 -4 -18C10 -10 30 -14 48 -18Z" fill="{c-}"/>
<path d="M-54 -14L4 -96" stroke="{c3}" stroke-width="11" stroke-linecap="round"/><path d="M-50 -14L8 -96" stroke="{c3-}" stroke-width="4" stroke-linecap="round"/>
<path d="M-55 -20L-46 -13L-63 -2C-64 -1 -65 -2 -64 -4Z" fill="#F2D3A6"/><path d="M-61 -8L-58 -5L-63 -2C-64 -1 -65 -2 -64 -4Z" fill="#35314F"/>
<path d="M14 -52C-4 -58 -20 -50 -34 -34" stroke="{c-}" stroke-width="16" stroke-linecap="round" fill="none"/><path d="M14 -54C-4 -60 -20 -52 -34 -36" stroke="{c}" stroke-width="13" stroke-linecap="round" fill="none"/>
<path d="M18 -32C4 -38 -10 -34 -24 -26" stroke="{c-}" stroke-width="16" stroke-linecap="round" fill="none"/><path d="M18 -34C4 -40 -10 -36 -24 -28" stroke="{c}" stroke-width="13" stroke-linecap="round" fill="none"/>
<path d="M43 -56L51 -54L49 2L41 0Z" fill="#FFFFFF"/>
""", c=SKIN, c2="blue", c3="yellow", hold=(-10, -50), desc="qalam bilan yozayotgan qo'l; c3 — qalam")

# --- tana a'zolari -----------------------------------------------------------------------------------------------

prop("foot", 122, 96, """
<circle cx="48" cy="-13" r="12" fill="{c-}"/><path d="M50 -22C56 -21 59 -17 59 -13H51C49 -16 49 -19 50 -22Z" fill="{c++}"/>
<path d="M-46 -94C-46 -96 -44 -96 -42 -96H-14C-12 -96 -11 -95 -11 -93C-12 -70 -6 -58 10 -50C28 -40 46 -34 50 -20C52 -8 46 -1 36 -1L0 -2C-10 -8 -20 -6 -26 -2C-40 2 -56 -4 -54 -20C-52 -34 -44 -46 -46 -94Z" fill="{c}"/>
<path d="M-54 -20C-52 -10 -30 -16 -16 -18C0 -22 20 -14 44 -14C44 -6 42 -1 36 -1L0 -2C-10 -8 -20 -6 -26 -2C-40 2 -56 -4 -54 -20Z" fill="{c-}" opacity=".7"/>
<path d="M36 -11V-11" stroke="{c-}" stroke-width="22" stroke-linecap="round"/>
<path d="M36 -12V-11M25 -10V-9M14 -9V-8M4 -8V-7" stroke="{c-}" stroke-width="17" stroke-linecap="round"/>
<path d="M36 -12V-12M25 -10V-10M14 -9V-9M4 -8V-8" stroke="{c}" stroke-width="13" stroke-linecap="round"/>
<path d="M39 -15V-14M28 -13V-12M17 -12V-11M7 -11V-10" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
<circle cx="-28" cy="-40" r="7" fill="{c-}"/><circle cx="-29" cy="-42" r="6" fill="{c+}"/>
<path d="M-38 -88V-66" stroke="{c+}" stroke-width="5" stroke-linecap="round"/>
""", c=SKIN, desc="yalang'och oyoq kafti, yon tomondan")

prop("leg", 90, 206, """
<path d="M-30 -194H30C31 -160 24 -134 23 -116C26 -106 24 -98 21 -88C20 -62 12 -44 12 -28C20 -20 42 -18 43 -6C43 -1 40 0 36 0H-14C-22 0 -22 -10 -18 -20C-14 -34 -20 -50 -25 -68C-28 -86 -22 -98 -20 -110C-20 -134 -29 -160 -30 -194Z" fill="{c}"/>
<path d="M-30 -194C-29 -160 -20 -134 -20 -110C-22 -98 -28 -86 -25 -68C-20 -50 -14 -34 -18 -20C-22 -10 -22 0 -14 0H-6C-10 -24 -4 -44 -12 -72C-14 -90 -10 -100 -10 -114C-10 -140 -18 -164 -18 -194Z" fill="{c-}"/>
<path d="M9 -118C16 -116 19 -110 17 -102M4 -100C8 -96 13 -95 17 -97" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M20 -176C20 -158 17 -144 15 -132M12 -80C11 -66 8 -56 6 -46" stroke="{c+}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M30 -10V-3M37 -10V-4" stroke="{c-}" stroke-width="2" stroke-linecap="round"/>
<path d="M-32 -206H32L33 -176C12 -170 -12 -170 -33 -176Z" fill="{c2}"/><path d="M-32 -206H-16C-18 -194 -20 -182 -20 -173C-26 -174 -30 -175 -33 -176Z" fill="{c2-}"/>
""", c=SKIN, c2="blue", desc="oyoq (son, tizza, boldir); c2 — shorti cheti")

prop("arm-muscle", 122, 114, """
<path d="M-54 -44C-44 -46 -40 -48 -36 -52C-26 -68 0 -66 10 -46C14 -54 14 -62 12 -72L40 -76C46 -60 52 -46 54 -30C56 -12 46 -3 30 -1C0 4 -30 0 -54 -4Z" fill="{c}"/>
<path d="M40 -76C46 -60 52 -46 54 -30C56 -12 46 -3 30 -1C0 4 -30 0 -54 -4V-12C-24 -6 6 -8 24 -14C40 -20 38 -46 30 -75Z" fill="{c-}"/>
<path d="M10 -46C14 -38 14 -32 10 -26M-30 -34C-22 -28 -12 -26 -2 -28" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-24 -52C-18 -57 -10 -57 -4 -53" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M4 -98C4 -108 14 -114 26 -114C40 -114 46 -104 45 -90C44 -78 38 -72 26 -71C12 -70 4 -76 4 -86Z" fill="{c}"/>
<path d="M36 -112C44 -108 46 -100 45 -90C44 -78 38 -72 26 -71C22 -71 18 -71 15 -72C32 -78 40 -94 36 -112Z" fill="{c-}"/>
<path d="M8 -106H22M4 -96H20M4 -86H20M8 -77H20" stroke="{c-}" stroke-width="12" stroke-linecap="round"/>
<path d="M8 -107H22M4 -97H20M4 -87H20M8 -78H20" stroke="{c}" stroke-width="9" stroke-linecap="round"/>
<path d="M-58 -52L-44 -50L-42 0L-58 -2C-60 -2 -61 -4 -61 -6V-48C-61 -51 -60 -52 -58 -52Z" fill="{c2}"/><path d="M-61 -14L-43 -12L-42 0L-58 -2C-60 -2 -61 -4 -61 -6Z" fill="{c2-}"/>
""", c=SKIN, c2="red", desc="muskul (kuchli qo'l)")

prop("eye", 108, 68, """
<path d="M-46 -26C-28 -58 28 -58 46 -26C28 2 -28 2 -46 -26Z" fill="#FFFFFF"/>
<path d="M-46 -26C-28 -58 28 -58 46 -26C28 -48 -28 -48 -46 -26Z" fill="#D8D5EA"/>
<circle cx="0" cy="-28" r="19" fill="{c-}"/><circle cx="0" cy="-27" r="16" fill="{c}"/><path d="M-13 -21C-8 -12 8 -12 13 -21C8 -17 -8 -17 -13 -21Z" fill="{c+}"/>
<circle cx="0" cy="-28" r="9" fill="#2C2844"/><circle cx="6" cy="-35" r="5" fill="#FFFFFF"/><circle cx="-6" cy="-22" r="2" fill="#FFFFFF"/>
<path d="M-46 -26C-28 2 28 2 46 -26" stroke="#C99A86" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-48 -25C-28 -58 28 -58 48 -25" stroke="#2C2844" stroke-width="7" stroke-linecap="round" fill="none"/>
<path d="M-38 -39L-46 -49M-22 -48L-27 -60M-2 -51V-64M20 -48L26 -60M37 -39L46 -49" stroke="#2C2844" stroke-width="5" stroke-linecap="round"/>
""", c="teal", desc="ko'z; c — rangi")

prop("eye-closed", 108, 62, """
<path d="M-46 -30C-28 -58 28 -58 46 -30C28 -8 -28 -8 -46 -30Z" fill="{c}"/>
<path d="M-46 -30C-28 -58 28 -58 46 -30C28 -46 -28 -46 -46 -30Z" fill="{c-}"/>
<path d="M-47 -30C-28 -9 28 -9 47 -30" stroke="#2C2844" stroke-width="7" stroke-linecap="round" fill="none"/>
<path d="M-38 -20L-47 -11M-21 -14L-26 -3M0 -13V0M21 -14L26 -3M38 -20L47 -11" stroke="#2C2844" stroke-width="5" stroke-linecap="round"/>
<path d="M-42 -50C-26 -63 24 -63 42 -50" stroke="{c--}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c=SKIN, desc="yumilgan ko'z (uyqu)")

EYE = """
<path d="M-32 -20C-20 -44 20 -44 32 -20C20 2 -20 2 -32 -20Z" fill="#FFFFFF"/><path d="M-32 -20C-20 -44 20 -44 32 -20C20 -36 -20 -36 -32 -20Z" fill="#D8D5EA"/>
<circle cx="0" cy="-21" r="14" fill="{c}"/><circle cx="0" cy="-21" r="7" fill="#2C2844"/><circle cx="5" cy="-26" r="4" fill="#FFFFFF"/>
<path d="M-34 -19C-20 -44 20 -44 34 -19" stroke="#2C2844" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-28 -52C-16 -62 12 -62 28 -50" stroke="{c2}" stroke-width="8" stroke-linecap="round" fill="none"/>
"""
prop("eyes", 166, 66, '<g transform="translate(-44 0)">' + EYE + '</g><g transform="translate(44 0)">' + EYE.replace("M-28 -52C-16 -62 12 -62 28 -50", "M28 -52C16 -62 -12 -62 -28 -50") + "</g>",
     c="blue", c2="wood", desc="ikki ko'z va qoshlar; c — ko'z, c2 — qosh rangi")

prop("ear", 66, 96, """
<path d="M-6 -95C20 -98 34 -76 31 -52C28 -34 16 -28 13 -14C10 0 -10 5 -19 -6C-26 -14 -22 -28 -24 -40C-36 -64 -30 -92 -6 -95Z" fill="{c}"/>
<path d="M14 -90C28 -82 33 -68 31 -52C28 -34 16 -28 13 -14C10 0 -10 5 -19 -6C-4 -6 0 -16 4 -28C10 -40 22 -46 22 -62C22 -74 20 -82 14 -90Z" fill="{c-}"/>
<path d="M-18 -66C-18 -84 12 -86 16 -64C18 -48 4 -44 0 -32C-2 -22 -8 -18 -12 -22" stroke="{c--}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-12 -58C-12 -70 4 -70 4 -58C4 -50 -4 -48 -8 -42C-14 -44 -12 -50 -12 -58Z" fill="{c--}"/>
<path d="M-24 -74C-22 -82 -16 -87 -8 -89" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c=SKIN, desc="quloq")

prop("nose", 70, 92, """
<path d="M-9 -88C-9 -93 9 -93 9 -88C8 -60 12 -46 24 -32C38 -20 34 -2 18 -4C12 2 -12 2 -18 -4C-34 -2 -38 -20 -24 -32C-12 -46 -8 -60 -9 -88Z" fill="{c}"/>
<path d="M4 -91C7 -91 9 -90 9 -88C8 -60 12 -46 24 -32C38 -20 34 -2 18 -4C12 2 -2 1 -8 -1C8 -4 16 -14 12 -28C6 -44 4 -62 4 -91Z" fill="{c-}"/>
<path d="M-24 -10C-22 -16 -12 -14 -10 -8C-12 -4 -20 -5 -24 -10ZM24 -10C22 -16 12 -14 10 -8C12 -4 20 -5 24 -10Z" fill="{c--}"/>
<path d="M-26 -24C-30 -20 -30 -14 -27 -10M26 -24C30 -20 30 -14 27 -10" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-2 -78V-52" stroke="{c+}" stroke-width="6" stroke-linecap="round"/><ellipse cx="-4" cy="-26" rx="8" ry="6" fill="{c++}"/>
""", c=SKIN, desc="burun")

prop("mouth", 108, 66, """
<path d="M-53 -46C-38 -60 -16 -72 0 -60C16 -72 38 -60 53 -46C42 -14 22 0 0 0C-22 0 -42 -14 -53 -46Z" fill="{c}"/>
<path d="M53 -46C42 -14 22 0 0 0C-22 0 -42 -14 -53 -46C-34 -18 -18 -10 0 -10C18 -10 34 -18 53 -46Z" fill="{c-}"/>
<path d="M-42 -46C-24 -52 -12 -53 0 -49C12 -53 24 -52 42 -46C32 -20 16 -12 0 -12C-16 -12 -32 -20 -42 -46Z" fill="#6B2440"/>
<path d="M-42 -46C-24 -52 -12 -53 0 -49C12 -53 24 -52 42 -46L36 -35C14 -31 -14 -31 -36 -35Z" fill="#FFFFFF"/>
<path d="M-24 -48V-34M-12 -50V-33M0 -49V-32M12 -50V-33M24 -48V-34" stroke="#DAD6E8" stroke-width="2"/>
<path d="M-24 -18C-14 -28 -6 -26 0 -23C6 -26 14 -28 24 -18C16 -13 8 -12 0 -12C-8 -12 -16 -13 -24 -18Z" fill="#F58A97"/>
<path d="M-30 -56C-22 -60 -16 -62 -10 -61M-12 -5H8" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="red", desc="ochiq og'iz (gapirish, kulish)")

prop("lips", 104, 52, """
<path d="M-51 -29C-36 -38 -18 -54 0 -44C18 -54 36 -38 51 -29C36 -24 18 -22 0 -22C-18 -22 -36 -24 -51 -29Z" fill="{c-}"/>
<path d="M-51 -29C-36 -32 -14 -30 0 -26C14 -30 36 -32 51 -29C38 -8 20 0 0 0C-20 0 -38 -8 -51 -29Z" fill="{c}"/>
<path d="M51 -29C38 -8 20 0 0 0C-10 0 -20 -2 -29 -7C-6 -4 22 -10 36 -30C42 -30 47 -30 51 -29Z" fill="{c-}" opacity=".6"/>
<path d="M-50 -29C-34 -30 -14 -31 0 -26C14 -31 34 -30 50 -29" stroke="{c--}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-20 -15C-12 -11 -4 -10 4 -11" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M-22 -40L-12 -43" stroke="{c+}" stroke-width="4" stroke-linecap="round"/>
""", c="red", desc="lablar")

prop("tooth", 72, 88, """
<path d="M0 -78C-10 -88 -34 -92 -36 -64C-37 -46 -27 -38 -25 -20C-23 -8 -18 0 -12 0C-4 0 -8 -28 0 -28C8 -28 4 0 12 0C18 0 23 -8 25 -20C27 -38 37 -46 36 -64C34 -92 10 -88 0 -78Z" fill="{c}"/>
<path d="M22 -86C31 -84 35 -76 36 -64C37 -46 27 -38 25 -20C23 -8 18 0 12 0C9 0 7 -4 7 -10C16 -30 34 -50 22 -86ZM-7 -10C-7 -4 -9 0 -12 0C-15 0 -18 -2 -20 -6C-15 -10 -12 -18 -10 -28C-6 -26 -7 -16 -7 -10Z" fill="{c-}"/>
<path d="M0 -78C4 -74 8 -72 13 -72" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".6"/>
<path d="M-27 -58C-28 -70 -24 -77 -17 -78" stroke="{c2}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M-25 -48V-48" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>
""", c="white", c2="sky", desc="tish")

prop("tongue", 100, 96, """
<path d="M-49 -74C-34 -88 -14 -102 0 -91C14 -102 34 -88 49 -74C40 -46 22 -36 0 -36C-22 -36 -40 -46 -49 -74Z" fill="{c}"/>
<path d="M-38 -74C-22 -81 -10 -82 0 -79C10 -82 22 -81 38 -74C30 -52 16 -46 0 -46C-16 -46 -30 -52 -38 -74Z" fill="#6B2440"/>
<path d="M-38 -74C-22 -81 -10 -82 0 -79C10 -82 22 -81 38 -74L33 -65C14 -62 -14 -62 -33 -65Z" fill="#FFFFFF"/>
<path d="M-26 -50C-24 -62 -8 -60 0 -56C8 -60 24 -62 26 -50V-24C26 -8 14 0 0 0C-14 0 -26 -8 -26 -24Z" fill="{c2}"/>
<path d="M14 -59C20 -59 25 -57 26 -50V-24C26 -8 14 0 0 0C14 -10 18 -34 14 -59Z" fill="{c2-}"/>
<path d="M0 -52V-18" stroke="{c2--}" stroke-width="4" stroke-linecap="round"/><path d="M-17 -44V-26" stroke="{c2+}" stroke-width="5" stroke-linecap="round"/>
<path d="M-28 -84C-22 -88 -16 -91 -10 -91" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="red", c2="#F58A97", desc="chiqarilgan til")

prop("heart-organ", 104, 124, """
<path d="M-28 -70V-114" stroke="#5B8DEF" stroke-width="16"/><path d="M-23 -70V-114" stroke="#4C76C9" stroke-width="6"/>
<path d="M0 -70C-2 -112 34 -116 36 -82" stroke="{c-}" stroke-width="17" fill="none"/>
<path d="M4 -100V-120M17 -106V-122M29 -102L32 -118" stroke="{c-}" stroke-width="8" stroke-linecap="round"/>
<path d="M4 -76C12 -92 26 -90 48 -90" stroke="#5B8DEF" stroke-width="13" fill="none"/>
<path d="M-38 -76C-54 -60 -52 -34 -32 -18C-16 -6 4 2 18 -1C40 -10 54 -42 44 -66C38 -80 20 -84 6 -76C-8 -88 -28 -86 -38 -76Z" fill="{c}"/>
<path d="M44 -66C54 -42 40 -10 18 -1C8 1 -4 -2 -16 -8C14 -12 32 -40 28 -79C36 -78 41 -73 44 -66Z" fill="{c-}"/>
<path d="M6 -74C0 -54 6 -36 18 -14M4 -54C-6 -44 -18 -42 -28 -44M8 -38C0 -28 -10 -26 -18 -28M6 -52C16 -50 24 -44 28 -36" stroke="{c--}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-40 -58C-39 -66 -34 -71 -28 -73" stroke="{c++}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-36 -114H-20" stroke="#A9C4F5" stroke-width="5" stroke-linecap="round"/>
""", c="red", desc="yurak (organ)")

prop("brain", 116, 92, """
<path d="M8 -30C14 -18 14 -8 10 0H24C28 -10 28 -20 24 -32Z" fill="{c--}"/>
<path d="M10 -30C10 -14 26 -8 40 -12C54 -16 56 -30 48 -38Z" fill="{c--}"/><path d="M18 -20C28 -16 40 -18 50 -26M22 -12C32 -10 40 -12 48 -18" stroke="{c-}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-50 -42C-62 -54 -54 -72 -40 -74C-34 -88 -14 -92 -4 -86C8 -94 28 -92 36 -80C50 -78 60 -64 56 -50C58 -38 48 -30 36 -32C28 -26 16 -26 10 -30C2 -22 -14 -22 -20 -28C-34 -22 -50 -28 -50 -42Z" fill="{c}"/>
<path d="M36 -80C50 -78 60 -64 56 -50C58 -38 48 -30 36 -32C28 -26 16 -26 10 -30C2 -22 -14 -22 -20 -28C-34 -22 -50 -28 -50 -42C-34 -32 -14 -38 2 -40C24 -42 42 -50 36 -80Z" fill="{c-}"/>
<path d="M-4 -86C-10 -80 -8 -72 0 -70M-40 -74C-34 -76 -26 -72 -26 -64C-26 -56 -36 -54 -40 -58M-20 -46C-14 -54 -4 -56 4 -50C12 -46 20 -50 20 -58C20 -66 12 -70 14 -78M-46 -44C-38 -48 -30 -46 -28 -38M36 -62C30 -58 32 -48 40 -46M10 -30C12 -36 18 -40 24 -38M-12 -30C-8 -34 -4 -36 0 -35" stroke="{c--}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-30 -80C-26 -84 -20 -85 -15 -84M10 -86C16 -88 22 -87 27 -84" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="pink", desc="miya")

prop("bone-body", 116, 70, """<g transform="translate(0 -35) rotate(-22)">
<path d="M-36 -10C-34 -24 -54 -28 -56 -14C-62 -10 -62 -2 -56 1C-62 6 -56 22 -44 18C-38 16 -36 12 -35 9H35C36 14 40 20 48 18C58 16 58 6 54 2C62 -2 60 -14 52 -14C52 -26 34 -24 35 -10Z" fill="{c}"/>
<path d="M-56 1C-62 6 -56 22 -44 18C-38 16 -36 12 -35 9H35C36 14 40 20 48 18C58 16 58 6 54 2C50 8 44 8 38 3H-38C-44 8 -52 8 -56 1Z" fill="{c-}"/>
<path d="M-26 -5H14" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/></g>
""", c="ivory", desc="suyak")

prop("skull", 88, 104, """
<path d="M-28 -34H28L24 -6C22 -2 18 0 14 0H-14C-18 0 -22 -2 -24 -6Z" fill="{c-}"/>
<path d="M-42 -62C-44 -90 -24 -104 0 -104C24 -104 44 -90 42 -62C42 -50 38 -44 34 -40C32 -34 34 -28 26 -26H-26C-34 -28 -32 -34 -34 -40C-38 -44 -42 -50 -42 -62Z" fill="{c}"/>
<path d="M18 -101C34 -96 44 -84 42 -62C42 -50 38 -44 34 -40C32 -34 34 -28 26 -26H12C28 -40 34 -74 18 -101Z" fill="{c-}"/>
<ellipse cx="-18" cy="-56" rx="12" ry="13" fill="#4A4763"/><ellipse cx="18" cy="-56" rx="12" ry="13" fill="#4A4763"/>
<path d="M0 -46C-6 -38 -8 -34 -4 -32C-2 -31 -1 -33 0 -34C1 -33 2 -31 4 -32C8 -34 6 -38 0 -46Z" fill="#4A4763"/>
<path d="M-22 -26H22V-18C22 -14 20 -13 16 -13H-16C-20 -13 -22 -14 -22 -18Z" fill="{c+}"/>
<path d="M-14 -26V-14M-5 -26V-14M5 -26V-14M14 -26V-14" stroke="{c--}" stroke-width="3" stroke-linecap="round"/>
<path d="M-32 -74C-30 -84 -24 -91 -14 -95" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" fill="none"/>
""", c="#F3EAD9", desc="bosh suyagi")

BONES = """M0 -226V-134M-34 -212H34M-34 -210L-42 -164L-46 -122M34 -210L42 -164L46 -122M-13 -124L-18 -68L-17 -12M13 -124L18 -68L17 -12M-17 -7L-27 -5M17 -7L27 -5"""
prop("skeleton", 116, 292, f"""
<path d="{BONES}" stroke="{{c--}}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="{BONES}" stroke="{{c}}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M0 -206C-24 -206 -28 -192 -24 -182M0 -206C24 -206 28 -192 24 -182M0 -194C-28 -194 -30 -178 -24 -170M0 -194C28 -194 30 -178 24 -170M0 -182C-26 -182 -28 -166 -20 -158M0 -182C26 -182 28 -166 20 -158M0 -170C-18 -170 -22 -160 -16 -150M0 -170C18 -170 22 -160 16 -150" stroke="{{c-}}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M0 -224V-136" stroke="{{c--}}" stroke-width="9" stroke-dasharray="2 7"/>
<path d="M-26 -140C-14 -148 14 -148 26 -140C28 -124 18 -114 12 -118C6 -112 -6 -112 -12 -118C-18 -114 -28 -124 -26 -140Z" fill="{{c}}"/><circle cx="-10" cy="-130" r="5" fill="{{c--}}"/><circle cx="10" cy="-130" r="5" fill="{{c--}}"/>
<path d="M-34 -211V-211M34 -211V-211M-42 -165V-165M42 -165V-165M-46 -122V-122M46 -122V-122M-18 -68V-68M18 -68V-68" stroke="{{c}}" stroke-width="14" stroke-linecap="round"/>
<path d="M-46 -118L-52 -106M-46 -118L-47 -103M-46 -118L-41 -105M46 -118L52 -106M46 -118L47 -103M46 -118L41 -105" stroke="{{c-}}" stroke-width="4" stroke-linecap="round"/>
<path d="M-14 -242H14L12 -231C11 -228 -11 -228 -12 -231Z" fill="{{c-}}"/>
<path d="M-24 -266C-25 -284 -12 -292 0 -292C12 -292 25 -284 24 -266C24 -256 18 -252 16 -248C16 -242 14 -240 10 -240H-10C-14 -240 -16 -242 -16 -248C-18 -252 -24 -256 -24 -266Z" fill="{{c}}"/>
<circle cx="-10" cy="-263" r="7" fill="#4A4763"/><circle cx="10" cy="-263" r="7" fill="#4A4763"/><path d="M0 -256L-3 -249H3Z" fill="#4A4763"/>
<path d="M-6 -243V-236M0 -243V-236M6 -243V-236" stroke="{{c--}}" stroke-width="2" stroke-linecap="round"/>
""", shadow=1, c="#F3EAD9", desc="odam skeleti (bo'yi odamniki bilan teng)")

prop("lungs", 128, 122, """
<path d="M-8 -92C-24 -96 -46 -68 -58 -34C-66 -8 -56 4 -42 0C-26 -6 -16 -14 -10 -26C-6 -36 -6 -80 -8 -92Z" fill="{c}"/>
<path d="M8 -92C24 -96 46 -68 58 -34C66 -8 56 4 42 0C26 -6 16 -14 10 -26C6 -36 6 -80 8 -92Z" fill="{c}"/>
<path d="M26 -84C40 -72 50 -54 58 -34C66 -8 56 4 42 0C38 -2 34 -3 30 -6C46 -22 44 -54 26 -84ZM-8 -92C-6 -80 -6 -36 -10 -26C-16 -14 -26 -6 -42 0C-46 1 -50 1 -54 -2C-30 -10 -20 -30 -18 -50C-17 -70 -16 -84 -8 -92Z" fill="{c-}"/>
<path d="M-54 -38C-42 -40 -28 -46 -18 -56M54 -38C42 -40 30 -46 18 -56" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M0 -116V-74L-22 -54M0 -74L22 -54M-22 -54L-38 -52M-22 -54L-26 -30M22 -54L38 -52M22 -54L26 -30" stroke="{c2}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M0 -122V-76" stroke="{c2}" stroke-width="16"/><path d="M0 -119V-78" stroke="{c2-}" stroke-width="16" stroke-dasharray="3 6"/>
<path d="M-48 -28C-46 -44 -38 -62 -30 -72" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none" opacity=".8"/>
""", c="coral", c2="cream", desc="o'pka")

prop("stomach-organ", 110, 116, """
<path d="M10 -116C10 -96 14 -88 20 -82" stroke="{c-}" stroke-width="17" fill="none"/>
<path d="M12 -86C26 -98 48 -88 52 -64C58 -32 40 -2 6 0C-14 2 -26 -8 -32 -14C-40 -18 -42 -10 -42 -2H-55C-56 -22 -46 -36 -30 -36C-14 -36 -8 -28 -2 -34C6 -44 -4 -72 12 -86Z" fill="{c}"/>
<path d="M36 -90C45 -86 50 -76 52 -64C58 -32 40 -2 6 0C-14 2 -26 -8 -32 -14C-36 -16 -39 -15 -40 -12C-34 -28 -18 -14 0 -14C30 -16 46 -52 36 -90Z" fill="{c-}"/>
<path d="M10 -58C14 -46 14 -36 8 -28M22 -66C28 -50 26 -34 16 -22M-28 -26C-22 -26 -16 -23 -10 -22" stroke="{c--}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M18 -80C22 -84 28 -84 32 -81" stroke="{c++}" stroke-width="6" stroke-linecap="round" fill="none"/>
<ellipse cx="10" cy="-114" rx="9" ry="3" fill="{c--}"/><ellipse cx="-48" cy="-2" rx="7" ry="2" fill="{c--}"/>
""", c="coral", desc="oshqozon")

prop("blood-drop", 56, 80, """
<path d="M0 -80C-4 -80 -28 -46 -28 -28C-28 -12 -16 0 0 0C16 0 28 -12 28 -28C28 -46 4 -80 0 -80Z" fill="{c}"/>
<path d="M0 -80C4 -80 28 -46 28 -28C28 -12 16 0 0 0C-4 0 -8 -1 -12 -2C10 -8 18 -38 0 -80Z" fill="{c-}"/>
<path d="M-18 -30C-18 -36 -15 -43 -11 -49" stroke="{c++}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M-17 -19V-19" stroke="{c++}" stroke-width="6" stroke-linecap="round"/>
""", c="red", desc="qon tomchisi")

prop("hair-lock", 70, 130, """
<path d="M-12 -108C-26 -92 -22 -76 -12 -62C-4 -50 -10 -40 -22 -34C-20 -18 -8 -14 2 -18C0 -8 -8 -2 -16 0C6 2 26 -10 28 -32C30 -50 18 -58 16 -72C14 -86 22 -96 12 -108Z" fill="{c}"/>
<path d="M2 -108H12C22 -96 14 -86 16 -72C18 -58 30 -50 28 -32C26 -10 6 2 -16 0C-8 -2 0 -8 2 -18C10 -26 14 -38 8 -52C0 -68 -2 -86 2 -108Z" fill="{c-}"/>
<path d="M-8 -104C-14 -88 -10 -74 -2 -60C6 -46 4 -32 -6 -24M10 -100C8 -84 8 -72 14 -58C22 -42 18 -24 6 -10" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-15 -90C-14 -82 -10 -74 -5 -67" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".8"/>
<path d="M-8 -112C-14 -120 -18 -126 -14 -130C-8 -130 -4 -124 0 -120C2 -124 8 -130 14 -128C16 -124 12 -118 8 -112Z" fill="{c}"/>
<path d="M-2 -110C-16 -122 -30 -120 -30 -110C-30 -100 -16 -98 -2 -110ZM2 -110C16 -122 30 -120 30 -110C30 -100 16 -98 2 -110Z" fill="{c2}"/><rect x="-10" y="-116" width="20" height="12" rx="5" fill="{c2-}"/>
""", c="#8A5236", c2="red", hold=(0, -122), desc="bir tutam jingalak soch, lenta bilan")

prop("beard", 108, 96, """
<path d="M-53 -88C-53 -97 -43 -98 -41 -90C-38 -76 -34 -62 -22 -60H22C34 -62 38 -76 41 -90C43 -98 53 -97 53 -88C56 -66 54 -42 40 -24C36 -18 30 -17 26 -10C20 -10 16 -2 0 0C-16 -2 -20 -10 -26 -10C-30 -17 -36 -18 -40 -24C-54 -42 -56 -66 -53 -88Z" fill="{c}"/>
<path d="M41 -90C43 -98 53 -97 53 -88C56 -66 54 -42 40 -24C36 -18 30 -17 26 -10C20 -10 16 -2 0 0C-4 -1 -7 -2 -10 -3C20 -14 40 -44 41 -90Z" fill="{c-}"/>
<path d="M-16 -48C-8 -42 8 -42 16 -48C10 -36 -10 -36 -16 -48Z" fill="#E8798A"/>
<path d="M0 -72C-12 -80 -28 -70 -30 -60C-34 -54 -40 -54 -44 -58C-42 -44 -26 -42 -14 -48C-6 -52 -2 -56 0 -60C2 -56 6 -52 14 -48C26 -42 42 -44 44 -58C40 -54 34 -54 30 -60C28 -70 12 -80 0 -72Z" fill="{c+}"/>
<path d="M-30 -34C-28 -28 -24 -22 -18 -18M0 -28V-12M-14 -30C-12 -24 -10 -20 -8 -16M28 -34C26 -28 22 -22 17 -18M14 -30C12 -24 10 -20 8 -16" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="#8A5236", desc="soqol va mo'ylov")

SOLE = """
<path d="M-4 -78C10 -80 18 -66 17 -52C16 -42 13 -36 13 -30H-14C-14 -38 -19 -44 -19 -56C-19 -68 -14 -77 -4 -78Z" fill="{c}"/>
<path d="M-13 -22H13C14 -8 10 0 0 0C-10 0 -14 -8 -13 -22Z" fill="{c}"/>
<path d="M-10 -68L2 -62L12 -66M-14 -57L0 -50L13 -55M-12 -45L0 -39L11 -43M-7 -14H7M-6 -7H6" stroke="{c2}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
"""
prop("footprint-shoe", 86, 128, '<g transform="translate(-22 -2) rotate(-4)">' + SOLE + '</g><g transform="translate(22 -48) rotate(5) scale(-1 1)">' + SOLE + "</g>",
     c="#7B6A94", c2="lilac", desc="poyabzal izlari (iz, qadam)")

# --- tibbiyot ----------------------------------------------------------------------------------------------------

prop("pill", 78, 62, """<g transform="translate(0 -31) rotate(-32)">
<path d="M0 -16H22C31 -16 38 -9 38 0C38 9 31 16 22 16H0Z" fill="{c2}"/><path d="M0 4C16 6 30 4 37 -4C40 8 32 16 22 16H0Z" fill="{c2-}"/>
<path d="M0 -16H-22C-31 -16 -38 -9 -38 0C-38 9 -31 16 -22 16H0Z" fill="{c}"/><path d="M0 4C-16 6 -30 4 -38 -2C-38 9 -31 16 -22 16H0Z" fill="{c-}"/>
<path d="M-24 -8H-8" stroke="{c++}" stroke-width="5" stroke-linecap="round"/><path d="M8 -8H20" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/></g>
""", c="red", c2="cream", desc="kapsula dori")

prop("pills", 124, 74, """
<g transform="translate(-24 -44) rotate(-30)"><path d="M0 -13H18C25 -13 31 -7 31 0C31 7 25 13 18 13H0Z" fill="{c2}"/><path d="M0 -13H-18C-25 -13 -31 -7 -31 0C-31 7 -25 13 -18 13H0Z" fill="{c}"/><path d="M31 -1C31 7 25 13 18 13H-18C-25 13 -31 7 -31 1C-16 6 16 6 31 -1Z" fill="{c--}" opacity=".25"/><path d="M-20 -6H-6" stroke="{c++}" stroke-width="4" stroke-linecap="round"/></g>
<path d="M8 -52C8 -62 18 -68 30 -68C42 -68 52 -62 52 -52V-46C52 -36 42 -30 30 -30C18 -30 8 -36 8 -46Z" fill="#DAD6E8"/><ellipse cx="30" cy="-52" rx="22" ry="16" fill="#FFFFFF"/><path d="M16 -57L44 -47" stroke="#DAD6E8" stroke-width="3" stroke-linecap="round"/>
<path d="M-38 -14C-38 -21 -30 -26 -20 -26C-10 -26 -2 -21 -2 -14V-11C-2 -4 -10 0 -20 0C-30 0 -38 -4 -38 -11Z" fill="{c3-}"/><ellipse cx="-20" cy="-14" rx="18" ry="11" fill="{c3}"/><path d="M-30 -17L-10 -11" stroke="{c3-}" stroke-width="3" stroke-linecap="round"/>
<g transform="translate(34 -14) rotate(14)"><rect x="-26" y="-10" width="52" height="20" rx="10" fill="{c4}"/><path d="M26 0C26 6 22 10 16 10H-16C-22 10 -26 6 -26 0C-10 4 10 4 26 0Z" fill="{c4-}"/><path d="M-15 -4H2" stroke="{c4++}" stroke-width="4" stroke-linecap="round"/></g>
""", c="red", c2="cream", c3="sky", c4="amber", desc="har xil dorilar")

prop("medicine-bottle", 76, 108, """
<path d="M-24 -84H24V-76C32 -72 37 -66 37 -56V-9C37 -3 33 0 28 0H-28C-33 0 -37 -3 -37 -9V-56C-37 -66 -32 -72 -24 -76Z" fill="{c}"/>
<path d="M12 -84H24V-76C32 -72 37 -66 37 -56V-9C37 -3 33 0 28 0H14C24 -20 26 -60 12 -84Z" fill="{c-}"/>
<rect x="-30" y="-108" width="60" height="25" rx="6" fill="#FFFFFF"/><path d="M14 -108H24C28 -108 30 -106 30 -102V-89C30 -85 28 -83 24 -83H12C18 -90 18 -100 14 -108Z" fill="#DAD6E8"/>
<path d="M-20 -101V-90M-10 -101V-90M0 -101V-90M10 -101V-90" stroke="#DAD6E8" stroke-width="3" stroke-linecap="round"/>
<path d="M-37 -56H37V-16H-37Z" fill="#FFFFFF"/><path d="M26 -56H37V-16H22C26 -28 27 -42 26 -56Z" fill="#DAD6E8"/>
<path d="M-24 -42H-19V-47H-11V-42H-6V-34H-11V-29H-19V-34H-24Z" fill="{c2}"/>
<path d="M4 -44H20M4 -36H16M-24 -22H16" stroke="#B9B6CF" stroke-width="4" stroke-linecap="round"/>
<path d="M-29 -62C-29 -67 -26 -70 -22 -72" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="orange", c2="green", desc="dori shishasi")

prop("syringe", 124, 124, """<g transform="translate(0 -62) rotate(-45)">
<path d="M-80 0H-50" stroke="#8E90AE" stroke-width="3" stroke-linecap="round"/><path d="M-58 -5H-46V5H-58Z" fill="{c2}"/>
<rect x="14" y="-5" width="46" height="10" fill="#CFD2E0"/><rect x="14" y="0" width="46" height="5" fill="#A9A9BD"/>
<rect x="58" y="-15" width="9" height="30" rx="4" fill="{c2}"/>
<rect x="-48" y="-14" width="74" height="28" rx="5" fill="#FFFFFF"/><path d="M-43 -9H-6V9H-43C-44 9 -44 8 -44 7V-7C-44 -8 -44 -9 -43 -9Z" fill="{c}"/>
<rect x="-7" y="-10" width="9" height="20" rx="2" fill="#4A4763"/><rect x="2" y="-4" width="24" height="8" fill="#CFD2E0"/>
<path d="M-48 4H26V9C26 12 24 14 21 14H-43C-46 14 -48 12 -48 9Z" fill="#6E7BB8" opacity=".25"/>
<path d="M-36 -13V-6M-26 -13V-3M-16 -13V-6M8 -13V-6M16 -13V-3" stroke="#6E7BB8" stroke-width="2" stroke-linecap="round"/>
<rect x="24" y="-22" width="8" height="44" rx="4" fill="{c2}"/><rect x="24" y="2" width="8" height="20" rx="4" fill="{c2-}"/></g>
""", c="mint", c2="blue", hold=(18, -80), desc="shprits (igna pastki chapda)")

prop("thermometer-body", 122, 122, """<g transform="translate(0 -61) rotate(-45)">
<rect x="-78" y="-5" width="26" height="10" rx="5" fill="#A9A9BD"/><path d="M-73 -2H-56" stroke="#E4E6F1" stroke-width="3" stroke-linecap="round"/>
<path d="M-56 -6C-40 -8 -30 -17 -12 -17H58C68 -17 76 -10 76 0C76 10 68 17 58 17H-12C-30 17 -40 8 -56 6Z" fill="#FFFFFF"/>
<path d="M76 0C76 10 68 17 58 17H-12C-30 17 -40 8 -56 6V2C-34 8 40 10 76 0Z" fill="#DAD6E8"/>
<path d="M50 -17H58C68 -17 76 -10 76 0C76 10 68 17 58 17H50Z" fill="{c}"/><path d="M50 8C60 8 70 6 76 0C76 10 68 17 58 17H50Z" fill="{c-}"/>
<rect x="-10" y="-10" width="42" height="20" rx="5" fill="#4A4763"/><rect x="-6" y="-7" width="34" height="14" rx="3" fill="#BFE6C8"/>
<path d="M-1 0H18" stroke="{c}" stroke-width="6" stroke-linecap="round"/><circle cx="41" cy="0" r="5" fill="{c}"/></g>
""", c="red", hold=(30, -92), desc="tana haroratini o'lchagich (raqamli, uchi pastki chapda)")

prop("bandage", 112, 80, """
<path d="M14 -56C28 -46 42 -58 56 -48V-4C42 -14 28 0 14 -12Z" fill="{c-}"/>
<path d="M22 -42C32 -38 42 -44 52 -40M22 -30C32 -26 42 -32 52 -28M22 -18C32 -14 42 -20 52 -16" stroke="{c--}" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 7" fill="none"/>
<path d="M-56 -64V-14C-56 5 26 5 26 -14V-64Z" fill="{c}"/><path d="M26 -64V-14C26 -4 4 1 -16 0C4 -8 10 -30 8 -56Z" fill="{c-}"/>
<path d="M-48 -44V-44M-48 -30V-30M-48 -16V-16M-38 -8V-8M18 -44V-44M18 -30V-30M18 -16V-16M8 -8V-8" stroke="{c--}" stroke-width="3" stroke-linecap="round"/>
<ellipse cx="-15" cy="-64" rx="41" ry="15" fill="{c+}"/>
<path d="M-15 -64C-10 -68 -2 -65 -4 -61C-8 -56 -30 -57 -30 -64C-29 -72 4 -72 8 -63C8 -54 -40 -53 -42 -64C-40 -72 -28 -75 -14 -75" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-21 -44H-9V-34H1V-22H-9V-12H-21V-22H-31V-34H-21Z" fill="{c2}"/>
""", c="#FBF1E2", c2="red", desc="bint (o'ram)")

prop("plaster", 108, 84, """<g transform="translate(0 -42) rotate(-32)">
<rect x="-54" y="-20" width="108" height="40" rx="20" fill="{c}"/><path d="M54 0C54 11 45 20 34 20H-34C-45 20 -54 11 -54 0C-30 12 30 12 54 0Z" fill="{c-}"/>
<rect x="-19" y="-20" width="38" height="40" fill="{c+}"/><rect x="-19" y="6" width="38" height="14" fill="{c}"/>
<path d="M-10 -10V-10M0 -10V-10M10 -10V-10M-10 0V0M0 0V0M10 0V0M-10 10V10M0 10V10M10 10V10" stroke="{c--}" stroke-width="5" stroke-linecap="round"/>
<path d="M-40 -6V-6M-31 5V5M-42 5V5M-31 -7V-7M40 -6V-6M31 5V5M42 5V5M31 -7V-7" stroke="{c--}" stroke-width="4" stroke-linecap="round" opacity=".6"/>
<path d="M-38 -14H-26" stroke="{c++}" stroke-width="4" stroke-linecap="round"/></g>
""", c="#EFB27E", desc="yopishtiruvchi plastir")

prop("first-aid", 132, 112, """
<path d="M-26 -84V-96C-26 -104 -22 -107 -16 -107H16C22 -107 26 -104 26 -96V-84" stroke="{c--}" stroke-width="9" stroke-linecap="round" fill="none"/>
<rect x="-66" y="-88" width="132" height="88" rx="14" fill="{c}"/>
<path d="M44 -88H52C60 -88 66 -82 66 -74V-14C66 -6 60 0 52 0H28C46 -22 52 -58 44 -88Z" fill="{c-}"/>
<path d="M-66 -62H66V-56H-66Z" fill="{c--}" opacity=".6"/>
<rect x="-46" y="-68" width="14" height="18" rx="4" fill="#E9EAF3"/><rect x="32" y="-68" width="14" height="18" rx="4" fill="#CFD2E0"/>
<circle cx="0" cy="-42" r="30" fill="#FFFFFF"/><path d="M12 -69C24 -64 30 -54 30 -42C30 -25 17 -12 0 -12C16 -24 22 -50 12 -69Z" fill="#E1DEEE"/>
<path d="M-7 -61H7V-49H19V-35H7V-23H-7V-35H-19V-49H-7Z" fill="{c}"/>
<path d="M-56 -74C-56 -78 -54 -80 -50 -80H-30" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", c="red", hold=(0, -104), desc="birinchi yordam qutisi")

prop("stethoscope", 112, 136, """
<path d="M-44 -126C-46 -100 -40 -86 -24 -78M8 -126C10 -100 4 -86 -12 -78" stroke="#A9A9BD" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-40 -130L-46 -126M4 -130L10 -126" stroke="#4A4763" stroke-width="11" stroke-linecap="round"/>
<path d="M-27 -80C-20 -74 -18 -66 -18 -56C-18 -24 -20 -5 2 -5C28 -5 14 -58 34 -62" stroke="{c-}" stroke-width="10" stroke-linecap="round" fill="none"/>
<path d="M-28 -81C-20 -76 -19 -68 -19 -56C-19 -24 -21 -6 1 -6C27 -6 13 -59 34 -64M-9 -81C-16 -76 -18 -68 -18 -60" stroke="{c}" stroke-width="7" stroke-linecap="round" fill="none"/>
<circle cx="36" cy="-64" r="20" fill="#8E90AE"/><circle cx="35" cy="-66" r="18" fill="#E9EAF3"/><circle cx="35" cy="-66" r="12" fill="#B9BCD0"/><circle cx="34" cy="-67" r="9" fill="#FFFFFF"/>
<path d="M23 -74C25 -78 28 -80 32 -81" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="blue", hold=(35, -62), desc="stetoskop")

CRUTCH = """
<path d="M-13 -196L-4 -84V-10M13 -196L4 -84V-10" stroke="{c-}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-14 -196L-5 -84V-10" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="-6" y="-84" width="12" height="72" rx="3" fill="{c}"/><rect x="1" y="-84" width="5" height="72" rx="2" fill="{c-}"/>
<path d="M0 -74V-74M0 -62V-62M0 -50V-50" stroke="{c--}" stroke-width="4" stroke-linecap="round"/>
<rect x="-14" y="-139" width="28" height="11" rx="5" fill="{c2}"/>
<path d="M-22 -200C-22 -210 -12 -208 0 -206C12 -208 22 -210 22 -200C22 -192 14 -190 0 -190C-14 -190 -22 -192 -22 -200Z" fill="{c2}"/><path d="M-22 -200C-10 -196 10 -196 22 -200C22 -192 14 -190 0 -190C-14 -190 -22 -192 -22 -200Z" fill="{c2-}"/>
<path d="M-8 -14H8L10 -3C10 -1 8 0 6 0H-6C-8 0 -10 -1 -10 -3Z" fill="#4A4763"/>
"""
prop("crutches", 144, 212, '<g transform="translate(-28 -1) rotate(-4)">' + CRUTCH + '</g><g transform="translate(26 -1) rotate(5)">' + CRUTCH + "</g>",
     c="wood", c2="cream", shadow=1, hold=(-37, -132), desc="qo'ltiqtayoq (juft)")

prop("xray", 120, 146, """
<rect x="-60" y="-140" width="120" height="140" rx="8" fill="#26315F"/><rect x="-53" y="-132" width="106" height="125" rx="5" fill="#33417E"/>
<path d="M-46 -20C-46 -40 -42 -60 -36 -84C-30 -108 -16 -118 0 -118C16 -118 30 -108 36 -84C42 -60 46 -40 46 -20C30 -10 -30 -10 -46 -20Z" fill="#5E76C9" opacity=".45"/>
<path d="M-4 -96C-22 -100 -36 -70 -36 -38C-24 -34 -10 -36 -4 -42ZM4 -96C22 -100 36 -70 36 -38C24 -34 10 -36 4 -42Z" fill="#26315F" opacity=".8"/>
<path d="M0 -106C-20 -114 -34 -108 -44 -100M0 -106C20 -114 34 -108 44 -100M0 -92C-22 -98 -34 -84 -36 -74M0 -92C22 -98 34 -84 36 -74M0 -77C-24 -82 -38 -68 -39 -56M0 -77C24 -82 38 -68 39 -56M0 -62C-24 -66 -38 -52 -40 -40M0 -62C24 -66 38 -52 40 -40M0 -47C-22 -50 -34 -38 -38 -26M0 -47C22 -50 34 -38 38 -26" stroke="{c}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M0 -126V-14" stroke="{c-}" stroke-width="13"/><path d="M0 -126V-14" stroke="{c+}" stroke-width="13" stroke-dasharray="9 3"/>
<path d="M-53 -127C-53 -130 -51 -132 -48 -132H-22L-53 -88Z" fill="#FFFFFF" opacity=".12"/>
<rect x="-34" y="-146" width="16" height="13" rx="3" fill="#A9A9BD"/><rect x="18" y="-146" width="16" height="13" rx="3" fill="#A9A9BD"/>
""", c="#C9DDF7", desc="rentgen surati (ko'krak qafasi)")

prop("hospital-bed", 344, 172, """
<path d="M-122 -14L-96 -46M130 -14L104 -46" stroke="{c2--}" stroke-width="8" stroke-linecap="round"/>
<path d="M-70 -70L40 -44M-40 -44L70 -70" stroke="{c2-}" stroke-width="7" stroke-linecap="round"/>
<rect x="-126" y="-50" width="260" height="11" rx="5" fill="{c2}"/><rect x="-126" y="-44" width="260" height="5" rx="2" fill="{c2-}"/>
<circle cx="-122" cy="-12" r="12" fill="#4A4763"/><circle cx="130" cy="-12" r="12" fill="#4A4763"/><circle cx="-122" cy="-12" r="5" fill="#CFD2E0"/><circle cx="130" cy="-12" r="5" fill="#CFD2E0"/>
<path d="M-152 -136L-66 -78H150" stroke="{c2-}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="-166" y="-172" width="11" height="104" rx="5" fill="{c2}" transform="rotate(-6 -160 -70)"/>
<path d="M-144 -146L-62 -91H146" stroke="#FFFFFF" stroke-width="19" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-148 -138L-66 -83H148" stroke="#D5D2E6" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-152 -156C-150 -168 -136 -166 -128 -160L-104 -144C-96 -138 -96 -126 -108 -126C-120 -128 -154 -146 -152 -156Z" fill="#FFFFFF"/><path d="M-152 -156C-140 -144 -116 -132 -99 -137C-98 -130 -101 -126 -108 -126C-120 -128 -154 -146 -152 -156Z" fill="#D5D2E6"/>
<path d="M-30 -104C-10 -112 20 -104 50 -108C90 -112 130 -110 150 -104C156 -100 158 -80 154 -64H-24C-32 -76 -34 -94 -30 -104Z" fill="{c}"/>
<path d="M154 -80C156 -76 156 -70 154 -64H-24C-28 -70 -30 -76 -31 -82C10 -74 100 -74 154 -80Z" fill="{c-}"/>
<path d="M-31 -101C-26 -106 -16 -108 -6 -108C-12 -94 -12 -78 -6 -64H-24C-32 -76 -34 -90 -31 -101Z" fill="{c++}"/>
<rect x="154" y="-128" width="12" height="90" rx="6" fill="{c2}"/><path d="M160 -128C164 -128 166 -125 166 -122V-44C166 -41 164 -38 160 -38Z" fill="{c2-}"/>
<path d="M34 -66V-120H104V-66M57 -118V-68M81 -118V-68" stroke="{c2}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="sky", c2="silver", shadow=1, desc="shifoxona karavoti; boshi chapda, yotish sathi y=-100")

prop("drip-stand", 96, 290, """
<path d="M-40 -8L0 -26L40 -8M0 -26V-6" stroke="#8E90AE" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-40 -5V-5M40 -5V-5M0 -5V-5" stroke="#4A4763" stroke-width="10" stroke-linecap="round"/>
<rect x="-4" y="-282" width="8" height="258" rx="3" fill="#CFD2E0"/><rect x="0" y="-282" width="4" height="258" rx="2" fill="#A9A9BD"/>
<path d="M-32 -274C-36 -286 -24 -286 -22 -282H22C24 -286 36 -286 32 -274" stroke="#A9A9BD" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M28 -196V-172C28 -130 44 -120 38 -90C34 -72 18 -76 14 -92" stroke="{c-}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M14 -268H42C46 -268 48 -266 48 -262V-218C48 -208 40 -202 34 -200H22C16 -202 8 -208 8 -218V-262C8 -266 10 -268 14 -268Z" fill="#FFFFFF"/>
<path d="M8 -244C20 -248 34 -240 48 -244V-218C48 -208 40 -202 34 -200H22C16 -202 8 -208 8 -218Z" fill="{c}"/><path d="M38 -268H42C46 -268 48 -266 48 -262V-218C48 -208 40 -202 34 -200H28C38 -212 42 -240 38 -268Z" fill="{c-}" opacity=".6"/>
<rect x="17" y="-236" width="18" height="16" rx="3" fill="#FFFFFF"/><path d="M26 -233V-223M21 -228H31" stroke="#E8596A" stroke-width="4"/>
<rect x="23" y="-202" width="10" height="20" rx="4" fill="{c--}"/><rect x="-9" y="-150" width="18" height="12" rx="4" fill="#6E7BB8"/>
""", c="sky", shadow=1, desc="tomchi (kapelnitsa) ustuni; c — suyuqlik")

prop("tooth-brushing-kit", 132, 126, """
<path d="M-30 -30L-46 -92" stroke="{c}" stroke-width="7" stroke-linecap="round"/><path d="M-14 -30L-5 -96" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>
<path d="M-45 -90L-51 -114" stroke="{c}" stroke-width="10" stroke-linecap="round"/><path d="M-5 -94L-2 -118" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>
<path d="M-54 -94L-60 -115" stroke="#FFFFFF" stroke-width="9"/><path d="M5 -95L8 -117" stroke="#FFFFFF" stroke-width="9"/><path d="M-56 -101L-58 -108M6 -103L7 -109" stroke="{c3}" stroke-width="9"/>
<path d="M-54 -64H10L4 -6C4 -2 1 0 -3 0H-41C-45 0 -48 -2 -48 -6Z" fill="#CDE6F7" opacity=".85"/><path d="M-4 -64H10L4 -6C4 -2 1 0 -3 0H-14C-6 -18 -4 -42 -4 -64Z" fill="#9FC3E4" opacity=".8"/>
<ellipse cx="-22" cy="-64" rx="32" ry="6" fill="#EAF6FD"/><path d="M-43 -52L-40 -16" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>
<path d="M22 -92H64L56 -20H32Z" fill="#FFFFFF"/><path d="M50 -92H64L56 -20H44C50 -44 52 -68 50 -92Z" fill="#DAD6E8"/>
<path d="M24 -74L62 -74L59 -44H28C36 -50 36 -66 24 -74Z" fill="{c3}"/><path d="M24 -74C34 -76 44 -66 60 -66L59 -58C46 -58 38 -64 29 -66Z" fill="{c}"/>
<rect x="20" y="-98" width="46" height="10" rx="3" fill="#C9C6DC"/><rect x="31" y="-22" width="26" height="22" rx="4" fill="{c3}"/><path d="M48 -22H53C55 -22 57 -20 57 -18V-4C57 -2 55 0 53 0H46C49 -7 50 -15 48 -22Z" fill="{c3-}"/>
""", c="coral", c2="violet", c3="teal", desc="stakanda tish cho'tkalari va pasta")

prop("vitamin", 112, 110, """
<path d="M-40 -84H20V-78C26 -76 30 -70 30 -62V-9C30 -3 26 0 21 0H-41C-46 0 -50 -3 -50 -9V-62C-50 -70 -46 -76 -40 -78Z" fill="{c}"/>
<path d="M10 -84H20V-78C26 -76 30 -70 30 -62V-9C30 -3 26 0 21 0H8C18 -20 20 -60 10 -84Z" fill="{c-}"/>
<rect x="-45" y="-110" width="70" height="26" rx="6" fill="{c2}"/><path d="M10 -110H19C23 -110 25 -108 25 -104V-90C25 -86 23 -84 19 -84H8C14 -92 14 -102 10 -110Z" fill="{c2-}"/>
<path d="M-35 -103V-91M-25 -103V-91M-15 -103V-91M-5 -103V-91M5 -103V-91" stroke="{c2-}" stroke-width="3" stroke-linecap="round"/>
<path d="M-50 -64H30V-14H-50Z" fill="#FFFFFF"/><path d="M20 -64H30V-14H16C20 -30 21 -48 20 -64Z" fill="#DAD6E8"/>
<circle cx="-12" cy="-39" r="21" fill="#FF9A3D"/><circle cx="-12" cy="-39" r="17" fill="#FFE3B0"/><circle cx="-12" cy="-39" r="14" fill="#FFB347"/>
<path d="M-12 -53V-25M-24 -46L0 -32M-24 -32L0 -46" stroke="#FFE3B0" stroke-width="3"/>
<path d="M2 -58C8 -68 18 -66 20 -62C16 -54 8 -53 2 -58Z" fill="#46AB79"/>
<path d="M28 -10V-8" stroke="{c3-}" stroke-width="19" stroke-linecap="round" transform="rotate(70 28 -9)"/><path d="M27 -9H48" stroke="{c3}" stroke-width="18" stroke-linecap="round"/><path d="M27 0H38V-18H27C22 -18 18 -14 18 -9C18 -4 22 0 27 0Z" fill="#FFF1D6"/><path d="M30 -13H46" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity=".7"/>
""", c="green", c2="cream", c3="orange", desc="vitamin idishi (apelsin belgisi) va kapsula")

prop("baby-bottle", 56, 130, """
<path d="M-15 -100C-14 -108 -7 -110 -6 -118C-6 -126 -4 -130 0 -130C4 -130 6 -126 6 -118C7 -110 14 -108 15 -100Z" fill="#F5C98F"/><path d="M1 -130C5 -129 6 -125 6 -118C7 -110 14 -108 15 -100H6C6 -110 3 -118 1 -130Z" fill="#D9A46C"/>
<path d="M-24 -86H24V-76C24 -72 22 -70 22 -64C22 -58 26 -54 26 -48V-10C26 -4 22 0 16 0H-16C-22 0 -26 -4 -26 -10V-48C-26 -54 -22 -58 -22 -64C-22 -70 -24 -72 -24 -76Z" fill="#D7EBFA"/>
<path d="M-22 -64H22C22 -58 26 -54 26 -48V-10C26 -4 22 0 16 0H-16C-22 0 -26 -4 -26 -10V-48C-26 -54 -22 -58 -22 -64Z" fill="#FFFFFF"/>
<path d="M14 -86H24V-76C24 -72 22 -70 22 -64C22 -58 26 -54 26 -48V-10C26 -4 22 0 16 0H8C18 -20 12 -60 14 -86Z" fill="#7E93C9" opacity=".28"/>
<rect x="-28" y="-101" width="56" height="19" rx="6" fill="{c}"/><path d="M14 -101H22C26 -101 28 -98 28 -95V-88C28 -84 26 -82 22 -82H12C16 -88 17 -95 14 -101Z" fill="{c-}"/>
<path d="M-16 -96V-87M-6 -96V-87M4 -96V-87" stroke="{c-}" stroke-width="3" stroke-linecap="round"/>
<path d="M-25 -44H-13M-25 -34H-17M-25 -24H-13M-25 -14H-17" stroke="{c}" stroke-width="3" stroke-linecap="round"/>
<path d="M4 -18C-8 -26 -6 -36 0 -36C2 -36 4 -34 4 -32C4 -34 6 -36 8 -36C14 -36 16 -26 4 -18Z" fill="{c+}"/>
""", c="pink", desc="chaqaloq shishasi (sut bilan)")

prop("dummy-pacifier", 84, 92, """
<path d="M-9 -58C-8 -66 -15 -70 -15 -78C-15 -87 -8 -92 0 -92C8 -92 15 -87 15 -78C15 -70 8 -66 9 -58Z" fill="#F5C98F"/><path d="M4 -91C11 -90 15 -85 15 -78C15 -70 8 -66 9 -58H2C2 -70 8 -80 4 -91Z" fill="#D9A46C"/>
<path d="M-7 -82C-7 -85 -4 -87 -2 -87" stroke="#FFF1D6" stroke-width="4" stroke-linecap="round" fill="none"/>
<circle cx="0" cy="-20" r="16" fill="none" stroke="{c2-}" stroke-width="9"/><path d="M-14 -28C-18 -12 -8 -4 2 -5" stroke="{c2}" stroke-width="8" stroke-linecap="round" fill="none"/>
<path d="M-42 -50C-42 -62 -28 -66 -16 -62C-6 -59 6 -59 16 -62C28 -66 42 -62 42 -50C42 -36 26 -28 0 -28C-26 -28 -42 -36 -42 -50Z" fill="{c}"/>
<path d="M28 -64C36 -63 42 -58 42 -50C42 -36 26 -28 0 -28C-6 -28 -12 -28 -17 -30C8 -32 30 -44 28 -64Z" fill="{c-}"/>
<circle cx="-29" cy="-50" r="4" fill="{c--}"/><circle cx="29" cy="-50" r="4" fill="{c--}"/><ellipse cx="0" cy="-44" rx="15" ry="11" fill="{c+}"/><path d="M0 -37C-8 -42 -7 -49 -3 -49C-1 -49 0 -48 0 -46C0 -48 1 -49 3 -49C7 -49 8 -42 0 -37Z" fill="{c2}"/>
""", c="sky", c2="coral", hold=(0, -8), desc="so'rg'ich")

prop("diaper", 124, 86, """
<path d="M-58 -84H58C61 -84 62 -82 62 -80L58 -56C40 -52 28 -34 26 -10C24 0 -24 0 -26 -10C-28 -34 -40 -52 -58 -56L-62 -80C-62 -82 -61 -84 -58 -84Z" fill="{c}"/>
<path d="M44 -84H58C61 -84 62 -82 62 -80L58 -56C40 -52 28 -34 26 -10C25 -4 12 -2 0 -2C18 -20 38 -46 44 -84Z" fill="{c-}"/>
<path d="M-58 -56C-40 -52 -28 -34 -26 -10M58 -56C40 -52 28 -34 26 -10" stroke="{c2+}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-62 -80C-62 -82 -61 -84 -58 -84H58C61 -84 62 -82 62 -80L61 -72H-61Z" fill="{c2}"/><path d="M44 -84H58C61 -84 62 -82 62 -80L61 -72H42Z" fill="{c2-}"/>
<path d="M-60 -70H-40C-36 -70 -34 -67 -34 -64C-34 -60 -36 -58 -40 -58H-58ZM60 -70H40C36 -70 34 -67 34 -64C34 -60 36 -58 40 -58H58Z" fill="{c2+}"/>
<path d="M0 -30C-14 -40 -12 -52 -5 -52C-2 -52 0 -50 0 -47C0 -50 2 -52 5 -52C12 -52 14 -40 0 -30Z" fill="{c3}"/>
<path d="M-22 -60V-60M20 -60V-60M-18 -34V-34M16 -28V-28M-6 -14V-14" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>
""", c="white", c2="sky", c3="pink", desc="chaqaloq tagligi (pampers)")

prop("wig", 112, 150, """
<path d="M-26 -8C-26 -14 -12 -16 -10 -24V-44H10V-24C12 -16 26 -14 26 -8C26 -2 14 0 0 0C-14 0 -26 -2 -26 -8Z" fill="#C98F62"/><path d="M2 -44H10V-24C12 -16 26 -14 26 -8C26 -2 14 0 0 0C6 -10 4 -28 2 -44Z" fill="#A97650"/>
<path d="M-48 -90C-52 -130 -30 -150 0 -150C30 -150 52 -130 48 -90C48 -72 60 -62 54 -46C50 -34 36 -32 26 -36H-26C-36 -32 -50 -34 -54 -46C-60 -62 -48 -72 -48 -90Z" fill="{c-}"/>
<path d="M-28 -108H28V-82C28 -62 14 -50 0 -50C-14 -50 -28 -62 -28 -82Z" fill="#F3E3D0"/><path d="M12 -108H28V-82C28 -62 14 -50 0 -50C12 -64 16 -88 12 -108Z" fill="#D9C6B4"/>
<path d="M-6 -150C-34 -148 -52 -130 -48 -90C-48 -72 -60 -62 -54 -46C-50 -34 -34 -34 -24 -42C-30 -58 -26 -76 -28 -96C-14 -100 -2 -110 4 -122C10 -110 20 -102 30 -98C28 -76 30 -58 24 -42C34 -34 50 -34 54 -46C60 -62 48 -72 48 -90C52 -130 28 -152 -6 -150Z" fill="{c}"/>
<path d="M20 -146C40 -138 50 -120 48 -90C48 -72 60 -62 54 -46C50 -34 34 -34 24 -42C38 -50 34 -70 36 -92C38 -112 34 -130 20 -146Z" fill="{c-}"/>
<path d="M4 -122C2 -132 -2 -138 -8 -142M-38 -104C-40 -82 -48 -70 -46 -54M-34 -84C-34 -70 -38 -60 -36 -48M40 -84C40 -70 46 -62 44 -50" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-38 -116C-36 -128 -28 -136 -18 -140" stroke="{c++}" stroke-width="6" stroke-linecap="round" fill="none"/>
""", c="magenta", hold=(0, -12), desc="parik (taglikda)")

prop("fabric-roll", 168, 96, """
<path d="M-74 -52H60C64 -30 72 -14 82 -4C60 4 40 -6 16 -2C-10 2 -36 -4 -58 0C-66 -14 -72 -32 -74 -52Z" fill="{c+}"/>
<path d="M60 -52C64 -30 72 -14 82 -4C70 0 60 -1 50 -2C42 -16 38 -34 36 -52Z" fill="{c}"/>
<path d="M-52 -28V-28M-24 -28V-28M4 -28V-28M32 -28V-28M-40 -12V-12M-12 -12V-12M18 -12V-12M46 -14V-14" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>
<path d="M-70 -96H58V-40H-70C-80 -40 -84 -52 -84 -68C-84 -84 -80 -96 -70 -96Z" fill="{c}"/>
<path d="M-83 -58C-60 -52 40 -52 60 -56V-40H-70C-77 -40 -81 -47 -83 -58Z" fill="{c-}"/>
<path d="M-62 -82V-82M-34 -82V-82M-6 -82V-82M22 -82V-82M-74 -66V-66M-48 -66V-66M-20 -66V-66M8 -66V-66M34 -66V-66" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>
<ellipse cx="58" cy="-68" rx="16" ry="28" fill="{c--}"/><ellipse cx="58" cy="-68" rx="12" ry="22" fill="{c+}"/><ellipse cx="58" cy="-68" rx="9" ry="16" fill="{c-}"/><ellipse cx="58" cy="-68" rx="6" ry="10" fill="#EBD3B4"/><ellipse cx="59" cy="-68" rx="3" ry="6" fill="#7A4D33"/>
<path d="M-66 -92H20" stroke="{c++}" stroke-width="3" stroke-linecap="round"/>
""", c="violet", c2="cream", desc="mato o'rami; c2 — nuqtalar")

prop("sewing-machine", 196, 146, """
<rect x="26" y="-146" width="16" height="22" rx="4" fill="{c2}"/><path d="M22 -146H46M22 -126H46" stroke="#D9AE82" stroke-width="5" stroke-linecap="round"/>
<path d="M-58 -56V-36" stroke="#8E90AE" stroke-width="4" stroke-linecap="round"/><path d="M-66 -34H-48L-46 -29H-70Z" fill="#8E90AE"/>
<path d="M34 -124L-40 -122L-58 -60" stroke="{c2}" stroke-width="2" fill="none"/>
<path d="M-70 -120H62C78 -120 88 -110 88 -96V-24H38V-62C38 -72 32 -78 22 -78H-34V-62C-34 -58 -37 -56 -40 -56H-74C-78 -56 -80 -58 -80 -62V-108C-80 -116 -76 -120 -70 -120Z" fill="{c}"/>
<path d="M62 -120C78 -120 88 -110 88 -96V-24H64C76 -60 76 -92 56 -120ZM-34 -78V-62C-34 -58 -37 -56 -40 -56H-52C-46 -70 -46 -84 -50 -96C-20 -84 10 -86 30 -80L22 -78Z" fill="{c-}"/>
<rect x="86" y="-106" width="12" height="34" rx="5" fill="#A9A9BD"/><rect x="92" y="-106" width="6" height="34" rx="3" fill="#8E90AE"/>
<path d="M-98 -30H98V-8C98 -3 95 0 90 0H-90C-95 0 -98 -3 -98 -8Z" fill="{c-}"/><path d="M-98 -34C-98 -36 -96 -38 -94 -38H94C96 -38 98 -36 98 -34V-26H-98Z" fill="{c+}"/>
<path d="M-98 -36C-84 -42 -60 -36 -30 -38C-20 -38 -14 -34 -14 -30H-84C-90 -24 -92 -10 -98 -6Z" fill="{c3}"/><path d="M-84 -30H-14L-18 -26H-86Z" fill="{c3-}"/>
<circle cx="58" cy="-92" r="13" fill="#FFFFFF"/><path d="M58 -92L64 -100" stroke="#4A4763" stroke-width="4" stroke-linecap="round"/><circle cx="58" cy="-56" r="8" fill="#FFFFFF"/><circle cx="58" cy="-56" r="3" fill="{c2}"/>
<path d="M-66 -100H-54M-66 -90H-54M10 -14H70" stroke="{c--}" stroke-width="4" stroke-linecap="round"/><path d="M-68 -112H20" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
""", c="teal", c2="red", c3="yellow", desc="tikuv mashinasi; c3 — mato, c2 — ip")

prop("badge-star", 104, 102, """
<path d="M0 -92L13 -65L43 -62L21 -40L27 -11L0 -25L-27 -11L-21 -40L-43 -62L-13 -65Z" fill="{c-}" stroke="{c-}" stroke-width="10" stroke-linejoin="round"/>
<path d="M0 -95V-95M46 -63V-63M28 -8V-8M-28 -8V-8M-46 -63V-63" stroke="{c-}" stroke-width="14" stroke-linecap="round"/>
<path d="M0 -93L13 -66L42 -63L20 -41L26 -13L0 -27L-26 -13L-20 -41L-42 -63L-13 -66Z" fill="{c}" stroke="{c}" stroke-width="6" stroke-linejoin="round"/>
<path d="M-1 -96V-96M45 -64V-64M27 -9V-9M-29 -9V-9M-47 -64V-64" stroke="{c+}" stroke-width="10" stroke-linecap="round"/>
<path d="M0 -93L13 -66L42 -63L20 -41L26 -13L0 -27Z" fill="{c-}" opacity=".5"/>
<circle cx="0" cy="-49" r="20" fill="{c-}"/><circle cx="-1" cy="-50" r="18" fill="{c+}"/><circle cx="0" cy="-50" r="13" fill="{c2}"/>
<path d="M0 -60L3 -53L10 -52L5 -47L6 -40L0 -44L-6 -40L-5 -47L-10 -52L-3 -53Z" fill="{c++}"/>
""", c="gold", c2="navy", desc="sherif/politsiya yulduz nishoni")
