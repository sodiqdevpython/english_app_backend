"""Mayda hayvonlar, qushlar, hasharotlar va ularga oid buyumlar. Yondan chizilganlari o'ngga qaragan."""
from ..core import prop

# --- qushlar ----------------------------------------------------------------------------------------------------

prop("bird", 74, 62, """
<path d="M-4 -13L-5 -2H3M8 -13L8 -2H16" stroke="#F2953D" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-18 -30L-37 -42C-38 -32 -34 -22 -16 -16Z" fill="{c--}"/>
<path d="M-26 -26C-22 -40 -8 -38 -2 -50C4 -62 24 -65 30 -52C34 -42 32 -26 24 -18C14 -7 -8 -8 -18 -15C-24 -18 -27 -22 -26 -26Z" fill="{c}"/>
<path d="M31 -44C34 -20 16 -8 0 -10C-6 -11 -10 -12 -14 -13C4 -14 12 -22 13 -32C15 -42 24 -46 31 -44Z" fill="{c2}"/>
<path d="M-20 -34C-8 -42 8 -38 9 -30C8 -20 -10 -14 -26 -20C-28 -26 -26 -31 -20 -34Z" fill="{c-}"/>
<path d="M-18 -22C-10 -21 -4 -23 0 -27" stroke="{c--}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M29 -52L38 -46L29 -43Z" fill="#FFB347"/>
<ellipse cx="6" cy="-53" rx="5" ry="3" fill="{c++}" opacity=".6" transform="rotate(-40 6 -53)"/>
<circle cx="20" cy="-50" r="3.2" fill="#2C2844"/><circle cx="21.1" cy="-51.1" r="1.1" fill="#FFFFFF"/>
<ellipse cx="21" cy="-42" rx="3.5" ry="2.3" fill="#F58CA5" opacity=".6"/>
""", c="sky", c2="peach")

prop("bird-flying", 120, 92, """
<path d="M10 -40C10 -62 24 -80 44 -88C46 -68 40 -50 24 -34Z" fill="{c--}"/>
<path d="M-28 -34L-60 -44C-56 -36 -58 -28 -54 -20L-26 -20Z" fill="{c--}"/>
<path d="M-38 -30C-20 -46 6 -46 22 -46C30 -56 50 -54 52 -38C50 -18 26 -6 4 -8C-16 -10 -30 -20 -38 -30Z" fill="{c}"/>
<path d="M52 -34C48 -14 26 -6 4 -8C-10 -9 -20 -14 -28 -20C-4 -16 22 -18 34 -32C40 -38 48 -40 52 -34Z" fill="{c2}"/>
<path d="M18 -34C16 -62 -6 -86 -34 -92C-40 -70 -34 -46 -14 -28C2 -18 18 -22 18 -34Z" fill="{c-}"/>
<path d="M18 -34C16 -58 2 -76 -16 -86C-18 -66 -14 -46 0 -30C8 -24 18 -26 18 -34Z" fill="{c}"/>
<path d="M-32 -78C-28 -60 -20 -44 -10 -34" stroke="{c--}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M50 -44L60 -38L50 -34Z" fill="#FFB347"/>
<circle cx="41" cy="-42" r="3.2" fill="#2C2844"/><circle cx="42.1" cy="-43.1" r="1.1" fill="#FFFFFF"/>
<ellipse cx="39" cy="-34" rx="3.5" ry="2.3" fill="#F58CA5" opacity=".6"/>
""", c="sky", c2="peach")

prop("birds-flock", 210, 116, """
<g transform="translate(62 -78)">
<path d="M-34 -18C-20 -26 -8 -18 -2 -4C6 -20 20 -28 36 -22C24 -16 14 -6 8 6C4 10 -4 10 -8 5C-12 -6 -20 -14 -34 -18Z" fill="{c}"/>
<path d="M-2 -4C6 -20 20 -28 36 -22C24 -16 14 -6 8 6C4 8 0 6 -2 -4Z" fill="{c-}"/>
<path d="M7 0L15 5L6 7Z" fill="#FFB347"/>
</g>
<g transform="translate(4 -56) scale(.86)">
<path d="M-34 -10C-22 -22 -8 -18 -2 -4C6 -20 20 -28 36 -16C24 -16 14 -6 8 6C4 10 -4 10 -8 5C-12 -6 -20 -12 -34 -10Z" fill="{c}"/>
<path d="M-2 -4C6 -20 20 -28 36 -16C24 -16 14 -6 8 6C4 8 0 6 -2 -4Z" fill="{c-}"/>
<path d="M7 0L15 5L6 7Z" fill="#FFB347"/>
</g>
<g transform="translate(-26 -92) scale(.72)">
<path d="M-34 -18C-20 -26 -8 -18 -2 -4C6 -20 20 -28 36 -22C24 -16 14 -6 8 6C4 10 -4 10 -8 5C-12 -6 -20 -14 -34 -18Z" fill="{c}"/>
<path d="M7 0L15 5L6 7Z" fill="#FFB347"/>
</g>
<g transform="translate(-76 -58) scale(.76)">
<path d="M-34 -10C-22 -22 -8 -18 -2 -4C6 -20 20 -28 36 -16C24 -16 14 -6 8 6C4 10 -4 10 -8 5C-12 -6 -20 -12 -34 -10Z" fill="{c}"/>
<path d="M7 0L15 5L6 7Z" fill="#FFB347"/>
</g>
<g transform="translate(-36 -16) scale(.8)">
<path d="M-34 -18C-20 -26 -8 -18 -2 -4C6 -20 20 -28 36 -22C24 -16 14 -6 8 6C4 10 -4 10 -8 5C-12 -6 -20 -14 -34 -18Z" fill="{c}"/>
<path d="M-2 -4C6 -20 20 -28 36 -22C24 -16 14 -6 8 6C4 8 0 6 -2 -4Z" fill="{c-}"/>
<path d="M7 0L15 5L6 7Z" fill="#FFB347"/>
</g>
<g transform="translate(52 -14) scale(.66)">
<path d="M-34 -10C-22 -22 -8 -18 -2 -4C6 -20 20 -28 36 -16C24 -16 14 -6 8 6C4 10 -4 10 -8 5C-12 -6 -20 -12 -34 -10Z" fill="{c}"/>
<path d="M7 0L15 5L6 7Z" fill="#FFB347"/>
</g>
""", c="navy", desc="osmonda uchayotgan qushlar galasi")

prop("parrot", 88, 128, """
<path d="M-10 -44C-26 -28 -38 -12 -44 -1C-30 -2 -12 -14 0 -30Z" fill="{c2-}"/>
<path d="M-6 -42C-20 -28 -28 -14 -31 -2C-18 -6 -4 -18 4 -32Z" fill="{c}"/>
<path d="M4 -22V-2H12M16 -24V-2H24" stroke="#8C8CA6" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-20 -54C-22 -88 -14 -124 14 -127C36 -128 42 -110 36 -96C32 -82 38 -72 32 -50C28 -28 14 -16 0 -18C-14 -20 -20 -36 -20 -54Z" fill="{c}"/>
<path d="M36 -96C32 -82 38 -72 32 -50C28 -28 14 -16 0 -18C18 -30 24 -50 22 -72C21 -86 28 -92 36 -96Z" fill="{c-}"/>
<ellipse cx="26" cy="-104" rx="12" ry="12" fill="#FFFFFF"/>
<path d="M31 -114C44 -115 49 -102 40 -88C38 -96 34 -98 29 -99Z" fill="#35314F"/>
<path d="M31 -114C38 -114 43 -110 44 -104C38 -107 34 -106 29 -104Z" fill="#8C8CA6"/>
<path d="M-22 -60C-23 -84 -4 -92 6 -76C12 -60 0 -34 -20 -20C-24 -34 -22 -48 -22 -60Z" fill="{c3}"/>
<path d="M-23 -52C-14 -58 0 -58 8 -62C6 -46 -6 -28 -20 -20C-24 -32 -23 -42 -23 -52Z" fill="{c2}"/>
<path d="M-16 -46C-14 -40 -14 -34 -16 -28M-6 -48C-5 -42 -7 -36 -10 -32" stroke="{c2-}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="25" cy="-105" r="3.6" fill="#2C2844"/><circle cx="26.3" cy="-106.3" r="1.2" fill="#FFFFFF"/>
<ellipse cx="-2" cy="-112" rx="5" ry="8" fill="{c++}" opacity=".5" transform="rotate(28 -2 -112)"/>
""", c="red", c2="blue", c3="yellow", hold=(10, -4))

prop("eagle", 132, 144, """
<path d="M-34 -34L-60 -6C-54 0 -42 1 -34 -1L-14 -20Z" fill="{c2-}"/>
<path d="M2 -18V-3H14M22 -20V-3H34M2 -3L-6 -2M22 -3L16 -2" stroke="#FFB347" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-36 -58C-40 -92 -16 -112 8 -112L36 -98C44 -76 40 -44 26 -24C12 -10 -12 -12 -24 -26C-32 -36 -36 -46 -36 -58Z" fill="{c}"/>
<path d="M36 -98C44 -76 40 -44 26 -24C18 -14 6 -12 -6 -14C16 -32 24 -66 20 -100Z" fill="{c-}"/>
<path d="M-38 -62C-38 -96 -8 -106 4 -82C10 -58 -10 -24 -44 -4C-48 -22 -40 -42 -38 -62Z" fill="{c--}"/>
<path d="M-34 -58C-34 -46 -38 -36 -40 -26M-22 -62C-22 -48 -26 -36 -30 -26M-10 -64C-10 -52 -14 -42 -20 -32" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-8 -98C-10 -128 8 -143 30 -140C46 -138 52 -126 48 -112C46 -102 42 -98 40 -88L30 -95L20 -84L10 -94L0 -86Z" fill="{c2}"/>
<path d="M48 -112C46 -102 42 -98 40 -88L30 -95L20 -84C24 -96 34 -108 48 -112Z" fill="{c2-}"/>
<path d="M43 -129C60 -132 68 -118 59 -101C57 -110 50 -114 43 -114Z" fill="#FFB347"/>
<path d="M43 -119C50 -118 56 -114 59 -101C57 -110 50 -114 43 -114Z" fill="#E08A3C"/>
<circle cx="33" cy="-124" r="3.6" fill="#2C2844"/><circle cx="34.3" cy="-125.3" r="1.2" fill="#FFFFFF"/>
<path d="M25 -133L40 -128" stroke="{c--}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="brown", c2="white")

prop("eagle-flying", 260, 120, """
<path d="M-18 -66C-50 -92 -90 -108 -128 -106L-120 -92L-128 -88L-114 -78L-120 -72L-102 -66L-104 -58C-70 -44 -40 -38 -14 -36Z" fill="{c--}"/>
<path d="M18 -66C50 -92 90 -108 128 -106L120 -92L128 -88L114 -78L120 -72L102 -66L104 -58C70 -44 40 -38 14 -36Z" fill="{c--}"/>
<path d="M-14 -74C-46 -98 -88 -110 -128 -106C-92 -96 -72 -70 -20 -46Z" fill="{c}"/>
<path d="M14 -74C46 -98 88 -110 128 -106C92 -96 72 -70 20 -46Z" fill="{c}"/>
<path d="M-12 -30L-24 -4L-10 -8L0 0L10 -8L24 -4L12 -30Z" fill="{c2-}"/>
<path d="M-20 -76C-24 -46 -14 -22 0 -20C14 -22 24 -46 20 -76Z" fill="{c}"/>
<path d="M4 -76H20C24 -46 14 -22 0 -20C10 -34 10 -56 4 -76Z" fill="{c-}"/>
<path d="M-8 -24V-14M8 -24V-14" stroke="#FFB347" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-22 -74C-24 -104 -14 -118 0 -118C14 -118 24 -104 22 -74L12 -80L6 -68L0 -78L-6 -68L-12 -80Z" fill="{c2}"/>
<path d="M-7 -98C-4 -102 4 -102 7 -98C8 -88 4 -80 0 -78C-4 -80 -8 -88 -7 -98Z" fill="#FFB347"/>
<circle cx="-11" cy="-100" r="3" fill="#2C2844"/><circle cx="-9.9" cy="-101" r="1" fill="#FFFFFF"/>
<circle cx="11" cy="-100" r="3" fill="#2C2844"/><circle cx="12.1" cy="-101" r="1" fill="#FFFFFF"/>
<path d="M-18 -108L-7 -104M18 -108L7 -104" stroke="{c--}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="brown", c2="white", desc="qanotlarini yoygan burgut (old tomondan)")

prop("owl", 88, 112, """
<path d="M-14 -5V-3M-20 -3H-8M14 -5V-3M8 -3H20" stroke="#FFB347" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-38 -44C-42 -68 -42 -92 -38 -111C-26 -106 -14 -102 0 -102C14 -102 26 -106 38 -111C42 -92 42 -68 38 -44C35 -16 20 -5 0 -5C-20 -5 -35 -16 -38 -44Z" fill="{c}"/>
<path d="M38 -111C42 -92 42 -68 38 -44C35 -16 20 -5 0 -5C20 -14 28 -38 28 -64V-107Z" fill="{c-}"/>
<path d="M-24 -44C-24 -20 -12 -10 0 -10C12 -10 24 -20 24 -44C16 -52 -16 -52 -24 -44Z" fill="{c2}"/>
<path d="M-14 -38L-9 -33L-4 -38M4 -38L9 -33L14 -38M-5 -26L0 -21L5 -26" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-40 -58C-46 -36 -42 -18 -28 -12C-22 -28 -26 -50 -40 -58ZM40 -58C46 -36 42 -18 28 -12C22 -28 26 -50 40 -58Z" fill="{c--}"/>
<circle cx="-17" cy="-74" r="17" fill="{c2}"/>
<circle cx="17" cy="-74" r="17" fill="{c2}"/>
<circle cx="-15" cy="-73" r="8" fill="#2C2844"/><circle cx="-12.2" cy="-75.8" r="2.7" fill="#FFFFFF"/>
<circle cx="15" cy="-73" r="8" fill="#2C2844"/><circle cx="17.8" cy="-75.8" r="2.7" fill="#FFFFFF"/>
<path d="M-6 -66C-2 -69 2 -69 6 -66L0 -54Z" fill="#FFB347"/>
<path d="M-24 -100C-14 -96 -6 -92 0 -84C6 -92 14 -96 24 -100C12 -99 -12 -99 -24 -100Z" fill="{c+}"/>
""", c="#A9784F", c2="cream")

prop("duck", 122, 92, """
<path d="M-4 -12V-3H8M12 -12V-3H24" stroke="#F2953D" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-60 -56C-52 -48 -42 -46 -30 -48C-10 -52 10 -48 22 -44C44 -38 44 -12 12 -9C-28 -6 -56 -24 -60 -56Z" fill="{c}"/>
<path d="M38 -32C38 -18 28 -10 12 -9C-28 -6 -56 -24 -60 -56C-50 -26 -20 -16 4 -18C20 -20 32 -26 38 -32Z" fill="{c-}"/>
<path d="M10 -46C18 -54 10 -62 14 -74C20 -92 44 -90 46 -74C47 -62 38 -58 38 -44C30 -36 16 -38 10 -46Z" fill="{c2}"/>
<path d="M46 -74C47 -62 38 -58 38 -44C32 -38 24 -38 18 -40C32 -48 34 -66 40 -82C44 -81 46 -78 46 -74Z" fill="{c2-}"/>
<path d="M12 -44C20 -38 30 -38 37 -42" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-36 -44C-18 -52 10 -44 8 -32C4 -20 -20 -18 -44 -30C-44 -36 -42 -41 -36 -44Z" fill="{c--}"/>
<path d="M-26 -25C-18 -22 -8 -22 0 -25L4 -29C-6 -26 -20 -26 -30 -28Z" fill="#5B8DEF"/>
<path d="M43 -78C52 -76 58 -74 61 -69C56 -65 48 -65 42 -67Z" fill="#FFB347"/>
<ellipse cx="24" cy="-80" rx="5" ry="3" fill="{c2++}" opacity=".6" transform="rotate(-40 24 -80)"/>
<circle cx="34" cy="-75" r="3.4" fill="#2C2844"/><circle cx="35.2" cy="-76.2" r="1.2" fill="#FFFFFF"/>
""", c="tan", c2="green")

prop("duckling", 64, 62, """
<path d="M-4 -8V-2H4M8 -8V-2H16" stroke="#F2953D" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-31 -30C-24 -25 -18 -26 -10 -28C2 -30 22 -30 22 -20C22 -10 10 -7 0 -7C-18 -7 -30 -16 -31 -30Z" fill="{c}"/>
<circle cx="9" cy="-40" r="20" fill="{c}"/>
<path d="M22 -24C24 -10 10 -7 0 -7C-18 -7 -30 -16 -31 -30C-22 -16 -6 -13 6 -15C14 -16 20 -19 22 -24Z" fill="{c-}"/>
<path d="M-14 -26C-4 -30 8 -26 6 -18C0 -12 -12 -13 -20 -20C-19 -23 -17 -25 -14 -26Z" fill="{c-}"/>
<path d="M4 -59C6 -62 10 -61 9 -58" stroke="{c-}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M27 -43C32 -43 33 -40 32 -37C29 -34 26 -34 23 -35Z" fill="#F2953D"/>
<circle cx="17" cy="-43" r="3.2" fill="#2C2844"/><circle cx="18.1" cy="-44.1" r="1.1" fill="#FFFFFF"/>
<ellipse cx="15" cy="-34" rx="3.6" ry="2.3" fill="#F58CA5" opacity=".6"/>
<ellipse cx="0" cy="-50" rx="5" ry="3" fill="{c++}" opacity=".8" transform="rotate(-35 0 -50)"/>
""", c="yellow")

prop("chicken", 112, 112, """
<path d="M-6 -18V-3H6M12 -18V-3H24M-6 -3L-12 -2M12 -3L6 -2" stroke="#FFB347" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M20 -94C16 -104 23 -110 28 -103C29 -113 38 -113 39 -103C45 -109 51 -101 44 -92Z" fill="{c2}"/>
<path d="M-54 -82C-46 -90 -40 -86 -34 -76C-24 -62 -4 -60 8 -72C12 -92 22 -98 34 -97C48 -95 50 -80 45 -66C48 -36 32 -14 2 -13C-34 -12 -56 -44 -54 -82Z" fill="{c}"/>
<path d="M45 -66C48 -36 32 -14 2 -13C-34 -12 -56 -44 -54 -82C-48 -46 -24 -26 4 -28C26 -30 40 -46 45 -66Z" fill="{c-}"/>
<path d="M-26 -56C-10 -62 12 -58 12 -46C10 -30 -12 -26 -26 -34C-32 -42 -32 -51 -26 -56Z" fill="{c-}"/>
<path d="M-20 -38C-10 -35 0 -37 6 -43M-22 -46C-16 -44 -10 -45 -6 -48" stroke="{c--}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-46 -82C-44 -72 -40 -64 -36 -58" stroke="{c--}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M45 -88L56 -81L45 -76Z" fill="#FFB347"/>
<path d="M41 -77C48 -76 48 -62 42 -61C36 -62 36 -73 41 -77Z" fill="{c2}"/>
<circle cx="34" cy="-84" r="3.4" fill="#2C2844"/><circle cx="35.2" cy="-85.2" r="1.2" fill="#FFFFFF"/>
<ellipse cx="28" cy="-74" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
""", c="#FFF6EC", c2="red")

prop("rooster", 140, 148, """
<path d="M-24 -56C-46 -58 -62 -76 -62 -100" stroke="{c2-}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-22 -60C-44 -72 -54 -92 -44 -114" stroke="{c2}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-20 -62C-36 -80 -36 -104 -20 -118" stroke="{c2+}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-26 -48C-44 -46 -58 -54 -64 -68" stroke="{c2-}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-4 -20V-3H8M14 -20V-3H26M-4 -3L-10 -2M14 -3L8 -2" stroke="#FFB347" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-34 -62C-24 -74 -6 -70 6 -84C10 -98 12 -116 30 -118C46 -118 50 -104 46 -90C52 -60 44 -18 8 -15C-20 -13 -38 -34 -34 -62Z" fill="{c}"/>
<path d="M46 -90C52 -60 44 -18 8 -15C-20 -13 -38 -34 -34 -62C-26 -38 -6 -26 14 -30C36 -36 42 -62 46 -90Z" fill="{c-}"/>
<path d="M12 -104C16 -116 22 -119 32 -118C46 -117 50 -104 46 -92L44 -70L36 -78L28 -64L20 -76L8 -66L6 -80C10 -90 10 -98 12 -104Z" fill="{c3}"/>
<path d="M-22 -56C-4 -64 14 -58 12 -46C8 -30 -14 -28 -28 -38C-30 -46 -28 -53 -22 -56Z" fill="{c2}"/>
<path d="M-20 -42C-10 -38 0 -40 6 -45" stroke="{c2+}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M18 -114C10 -124 14 -134 22 -128C22 -142 34 -144 36 -132C44 -140 54 -130 46 -116C38 -122 28 -120 18 -114Z" fill="#E8596A"/>
<path d="M45 -108L58 -101L45 -95Z" fill="#FFB347"/>
<path d="M41 -96C50 -95 50 -76 42 -76C35 -77 35 -92 41 -96Z" fill="#E8596A"/>
<circle cx="35" cy="-105" r="3.6" fill="#2C2844"/><circle cx="36.3" cy="-106.3" r="1.2" fill="#FFFFFF"/>
""", c="#D9743F", c2="forest", c3="amber")

prop("chick", 54, 58, """
<path d="M-8 -8V-2M-13 -2H-3M8 -8V-2M3 -2H13" stroke="#F2953D" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="0" cy="-30" rx="24" ry="24" fill="{c}"/>
<path d="M10 -51C24 -46 28 -26 18 -14C10 -5 -6 -4 -14 -10C8 -10 18 -28 10 -51Z" fill="{c-}"/>
<path d="M-22 -32C-28 -26 -28 -18 -22 -14C-17 -18 -16 -26 -22 -32ZM22 -32C28 -26 28 -18 22 -14C17 -18 16 -26 22 -32Z" fill="{c-}"/>
<path d="M-3 -53C-4 -57 0 -59 1 -54M1 -54C3 -58 7 -56 4 -53" stroke="{c-}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-5 -33L0 -36L5 -33L0 -27Z" fill="#F2953D"/>
<circle cx="-10" cy="-36" r="3.2" fill="#2C2844"/><circle cx="-8.9" cy="-37.1" r="1.1" fill="#FFFFFF"/>
<circle cx="10" cy="-36" r="3.2" fill="#2C2844"/><circle cx="11.1" cy="-37.1" r="1.1" fill="#FFFFFF"/>
<ellipse cx="-14" cy="-29" rx="3.4" ry="2.2" fill="#F58CA5" opacity=".6"/>
<ellipse cx="14" cy="-29" rx="3.4" ry="2.2" fill="#F58CA5" opacity=".6"/>
<ellipse cx="-10" cy="-47" rx="5" ry="3" fill="{c++}" opacity=".8" transform="rotate(-30 -10 -47)"/>
""", c="yellow")

prop("chick-hatching", 76, 88, """
<ellipse cx="0" cy="-46" rx="25" ry="25" fill="{c}"/>
<path d="M12 -68C26 -60 28 -40 20 -28H4C14 -36 18 -52 12 -68Z" fill="{c-}"/>
<path d="M-36 -34L-26 -26L-17 -36L-8 -26L1 -36L10 -26L19 -36L28 -26L36 -34C38 -12 22 0 0 0C-22 0 -38 -12 -36 -34Z" fill="{c2}"/>
<path d="M36 -34C38 -12 22 0 0 0C-6 0 -12 -1 -17 -3C8 -2 24 -12 28 -26Z" fill="{c2-}"/>
<path d="M-24 -64C-22 -80 -8 -88 4 -86C16 -84 24 -76 25 -62L17 -68L9 -60L1 -68L-8 -60L-16 -69Z" fill="{c2}"/>
<path d="M25 -62C24 -76 16 -84 4 -86C12 -80 16 -74 17 -68Z" fill="{c2-}"/>
<path d="M-5 -45L0 -48L5 -45L0 -39Z" fill="#F2953D"/>
<circle cx="-11" cy="-49" r="3.4" fill="#2C2844"/><circle cx="-9.8" cy="-50.2" r="1.2" fill="#FFFFFF"/>
<circle cx="11" cy="-49" r="3.4" fill="#2C2844"/><circle cx="12.2" cy="-50.2" r="1.2" fill="#FFFFFF"/>
<ellipse cx="-15" cy="-41" rx="3.6" ry="2.3" fill="#F58CA5" opacity=".6"/>
<ellipse cx="15" cy="-41" rx="3.6" ry="2.3" fill="#F58CA5" opacity=".6"/>
<ellipse cx="-22" cy="-18" rx="4" ry="7" fill="#FFFFFF" opacity=".9" transform="rotate(-20 -22 -18)"/>
""", c="yellow", c2="ivory", desc="tuxumdan chiqayotgan jo'ja")

prop("goose", 128, 130, """
<path d="M-8 -16V-3H4M12 -16V-3H24" stroke="#F2953D" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-62 -60C-54 -54 -42 -56 -28 -58C-8 -62 6 -58 16 -58C20 -74 18 -92 20 -112C22 -132 50 -132 52 -114C52 -104 44 -102 40 -96C36 -84 44 -60 40 -42C36 -18 16 -12 -6 -13C-38 -14 -60 -34 -62 -60Z" fill="{c}"/>
<path d="M40 -96C36 -84 44 -60 40 -42C36 -18 16 -12 -6 -13C-38 -14 -60 -34 -62 -60C-50 -36 -24 -26 2 -28C32 -32 30 -70 40 -96Z" fill="{c-}"/>
<path d="M-36 -54C-16 -62 14 -56 12 -44C8 -30 -20 -26 -46 -38C-46 -46 -42 -51 -36 -54Z" fill="{c2}"/>
<path d="M-38 -40C-24 -34 -10 -35 0 -40M-34 -47C-26 -44 -16 -44 -10 -47" stroke="{c2-}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M50 -121C60 -118 64 -114 64 -109C58 -106 52 -106 46 -107Z" fill="#F2953D"/>
<circle cx="40" cy="-116" r="3.6" fill="#2C2844"/><circle cx="41.3" cy="-117.3" r="1.2" fill="#FFFFFF"/>
<ellipse cx="36" cy="-106" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
""", c="white", c2="silver")

prop("swan", 164, 122, """
<path d="M-80 -52C-66 -46 -56 -48 -44 -62C-40 -40 -20 -20 0 -10H-40C-64 -14 -78 -30 -80 -52Z" fill="{c-}"/>
<path d="M-58 -24C-50 -48 -20 -52 8 -46C26 -42 40 -46 42 -56C44 -68 26 -74 24 -92C22 -112 40 -124 56 -120C68 -117 72 -106 68 -98C62 -96 54 -96 48 -92C42 -86 60 -74 62 -54C64 -24 44 0 14 0H-30C-46 0 -60 -10 -58 -24Z" fill="{c}"/>
<path d="M62 -54C64 -24 44 0 14 0H-30C-46 0 -60 -10 -58 -24C-50 -10 -24 -10 4 -12C34 -14 54 -30 62 -54Z" fill="{c-}"/>
<path d="M-72 -72C-46 -74 -8 -64 20 -38C8 -20 -26 -18 -46 -30C-60 -40 -70 -54 -72 -72Z" fill="{c}"/>
<path d="M20 -38C8 -20 -26 -18 -46 -30C-60 -40 -70 -54 -72 -72C-60 -52 -44 -40 -22 -36C-8 -33 8 -34 20 -38Z" fill="{c-}"/>
<path d="M-56 -64C-42 -58 -26 -52 -14 -44M-46 -52C-34 -47 -24 -44 -14 -41" stroke="{c-}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M63 -112C74 -110 80 -102 82 -93C74 -91 66 -94 61 -99Z" fill="{c2}"/>
<path d="M61 -114C68 -116 70 -110 67 -107L60 -102Z" fill="#35314F"/>
<circle cx="54" cy="-110" r="3.2" fill="#2C2844"/><circle cx="55.1" cy="-111.1" r="1.1" fill="#FFFFFF"/>
""", c="white", c2="#F0813F", desc="suvda suzayotgan oqqush; oyog'i ko'rinmaydi, past tomoni tekis")

prop("peacock", 250, 210, """
<path d="M0 -26C-60 -20 -120 -50 -124 -96C-120 -160 -66 -208 0 -210C66 -208 120 -160 124 -96C120 -50 60 -20 0 -26Z" fill="{c2-}"/>
<path d="M0 -30C-48 -26 -98 -52 -102 -94C-98 -148 -54 -186 0 -188C54 -186 98 -148 102 -94C98 -52 48 -26 0 -30Z" fill="{c2}"/>
<path d="M0 -40L-92 -62M0 -40L-100 -104M0 -40L-80 -148M0 -40L-44 -178M0 -40V-188M0 -40L44 -178M0 -40L80 -148M0 -40L100 -104M0 -40L92 -62" stroke="{c2+}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-108 -72a13 13 0 1 0 .1 0ZM-104 -112a13 13 0 1 0 .1 0ZM-81 -160a13 13 0 1 0 .1 0ZM-45 -190a13 13 0 1 0 .1 0ZM0 -201a13 13 0 1 0 .1 0ZM45 -190a13 13 0 1 0 .1 0ZM81 -160a13 13 0 1 0 .1 0ZM104 -112a13 13 0 1 0 .1 0ZM108 -72a13 13 0 1 0 .1 0Z" fill="{c3}"/>
<path d="M-108 -66a7 7 0 1 0 .1 0ZM-104 -106a7 7 0 1 0 .1 0ZM-81 -154a7 7 0 1 0 .1 0ZM-45 -184a7 7 0 1 0 .1 0ZM0 -195a7 7 0 1 0 .1 0ZM45 -184a7 7 0 1 0 .1 0ZM81 -154a7 7 0 1 0 .1 0ZM104 -106a7 7 0 1 0 .1 0ZM108 -66a7 7 0 1 0 .1 0Z" fill="{c-}"/>
<path d="M-62 -76a9 9 0 1 0 .1 0ZM-46 -112a9 9 0 1 0 .1 0ZM46 -112a9 9 0 1 0 .1 0ZM62 -76a9 9 0 1 0 .1 0Z" fill="{c3}"/>
<path d="M-62 -72a5 5 0 1 0 .1 0ZM-46 -108a5 5 0 1 0 .1 0ZM46 -108a5 5 0 1 0 .1 0ZM62 -72a5 5 0 1 0 .1 0Z" fill="{c-}"/>
<path d="M-9 -14V-3M-16 -3H-3M9 -14V-3M3 -3H16" stroke="#FFB347" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-15 -118C-15 -100 -10 -94 -14 -78C-20 -62 -30 -50 -28 -34C-26 -18 -14 -10 0 -10C14 -10 26 -18 28 -34C30 -50 20 -62 14 -78C10 -94 15 -100 15 -118C14 -138 -14 -138 -15 -118Z" fill="{c}"/>
<path d="M15 -118C15 -100 10 -94 14 -78C20 -62 30 -50 28 -34C26 -18 14 -10 0 -10C16 -24 14 -50 6 -76C2 -96 8 -116 6 -132C12 -130 15 -124 15 -118Z" fill="{c-}"/>
<path d="M-2 -132L-10 -148M0 -132V-150M2 -132L10 -148" stroke="{c}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="-10" cy="-150" r="3.5" fill="{c3}"/>
<circle cx="0" cy="-152" r="3.5" fill="{c3}"/>
<circle cx="10" cy="-150" r="3.5" fill="{c3}"/>
<path d="M-5 -114L0 -117L5 -114L0 -105Z" fill="#FFB347"/>
<circle cx="-7" cy="-120" r="2.8" fill="#2C2844"/><circle cx="-6" cy="-121" r="1" fill="#FFFFFF"/>
<circle cx="7" cy="-120" r="2.8" fill="#2C2844"/><circle cx="8" cy="-121" r="1" fill="#FFFFFF"/>
""", c="blue", c2="teal", c3="gold")

prop("penguin", 92, 124, """
<path d="M-28 -4C-28 -12 -6 -12 -6 -4C-6 0 -28 0 -28 -4ZM6 -4C6 -12 28 -12 28 -4C28 0 6 0 6 -4Z" fill="#F2953D"/>
<path d="M-34 -70C-50 -54 -48 -36 -42 -28C-34 -32 -28 -48 -28 -60ZM34 -70C50 -54 48 -36 42 -28C34 -32 28 -48 28 -60Z" fill="{c-}"/>
<path d="M-36 -46C-36 -66 -30 -72 -30 -88C-30 -112 -16 -124 0 -124C16 -124 30 -112 30 -88C30 -72 36 -66 36 -46C36 -18 22 -6 0 -6C-22 -6 -36 -18 -36 -46Z" fill="{c}"/>
<path d="M-26 -42C-26 -60 -20 -66 -22 -84C-24 -100 -8 -106 0 -94C8 -106 24 -100 22 -84C20 -66 26 -60 26 -42C26 -20 16 -10 0 -10C-16 -10 -26 -20 -26 -42Z" fill="{c2}"/>
<path d="M22 -84C20 -66 26 -60 26 -42C26 -20 16 -10 0 -10C14 -20 18 -36 16 -54C15 -66 20 -74 22 -84Z" fill="#E2DFF0"/>
<path d="M-8 -84C-4 -88 4 -88 8 -84L0 -74Z" fill="#FFB347"/>
<circle cx="-11" cy="-92" r="3.6" fill="#2C2844"/><circle cx="-9.7" cy="-93.3" r="1.2" fill="#FFFFFF"/>
<circle cx="11" cy="-92" r="3.6" fill="#2C2844"/><circle cx="12.3" cy="-93.3" r="1.2" fill="#FFFFFF"/>
<ellipse cx="-16" cy="-82" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
<ellipse cx="16" cy="-82" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
<ellipse cx="-16" cy="-112" rx="6" ry="3.5" fill="{c+}" opacity=".6" transform="rotate(-40 -16 -112)"/>
""", c="#3F4470", c2="white")

prop("turkey", 170, 156, """
<path d="M0 -30C-50 -10 -86 -40 -84 -80C-80 -128 -44 -156 0 -156C44 -156 80 -128 84 -80C86 -40 50 -10 0 -30Z" fill="{c--}"/>
<path d="M0 -34C-46 -18 -76 -42 -74 -80C-70 -122 -38 -146 0 -146C38 -146 70 -122 74 -80C76 -42 46 -18 0 -34Z" fill="{c2}"/>
<path d="M0 -38C-40 -24 -62 -46 -60 -80C-56 -114 -30 -132 0 -132C30 -132 56 -114 60 -80C62 -46 40 -24 0 -38Z" fill="#E8596A"/>
<path d="M-20 -60L-80 -58M-20 -66L-74 -108M-14 -74L-42 -144M0 -80V-154M14 -74L42 -144M20 -66L74 -108M20 -60L80 -58" stroke="{c--}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-10 -14V-3M-18 -3H-3M10 -14V-3M3 -3H18" stroke="#FFB347" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-40 -46C-40 -74 -20 -84 0 -84C20 -84 40 -74 40 -46C40 -22 22 -10 0 -10C-22 -10 -40 -22 -40 -46Z" fill="{c}"/>
<path d="M22 -78C34 -72 40 -62 40 -46C40 -22 22 -10 0 -10C-6 -10 -10 -11 -14 -12C16 -18 28 -46 22 -78Z" fill="{c-}"/>
<path d="M-40 -54C-46 -34 -36 -18 -22 -14C-18 -30 -24 -48 -40 -54ZM40 -54C46 -34 36 -18 22 -14C18 -30 24 -48 40 -54Z" fill="{c--}"/>
<path d="M-8 -44L-4 -40L0 -44L4 -40L8 -44M-5 -32L0 -28L5 -32" stroke="{c+}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-14 -100C-14 -86 -12 -78 -12 -70C-8 -62 8 -62 12 -70C12 -78 14 -86 14 -100C13 -116 -13 -116 -14 -100Z" fill="#8FB8E8"/>
<path d="M-6 -96L0 -99L6 -96L0 -87Z" fill="#FFB347"/>
<path d="M2 -93C8 -92 9 -74 4 -70C-1 -74 -1 -88 2 -93Z" fill="#E8596A"/>
<circle cx="-8" cy="-102" r="3" fill="#2C2844"/><circle cx="-7" cy="-103" r="1" fill="#FFFFFF"/>
<circle cx="8" cy="-102" r="3" fill="#2C2844"/><circle cx="9.1" cy="-103" r="1" fill="#FFFFFF"/>
""", c="brown", c2="amber")

prop("pigeon", 108, 86, """
<path d="M-2 -14V-2H6M12 -14V-2H20" stroke="#E8788A" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-26 -36L-54 -28C-54 -20 -48 -16 -40 -16L-14 -16Z" fill="{c--}"/>
<path d="M-34 -30C-24 -48 -4 -50 8 -58C14 -64 12 -84 30 -84C44 -84 46 -72 42 -62C48 -38 36 -12 6 -12C-16 -12 -30 -18 -34 -30Z" fill="{c}"/>
<path d="M14 -68C22 -62 34 -60 43 -63C45 -56 45 -50 44 -44C30 -40 14 -44 6 -54C10 -58 13 -62 14 -68Z" fill="{c2}"/>
<path d="M6 -54C14 -44 30 -40 44 -44C43 -40 42 -36 40 -33C26 -28 6 -36 -2 -52Z" fill="{c3}"/>
<path d="M40 -33C36 -20 24 -12 6 -12C-8 -12 -20 -15 -28 -21C0 -18 26 -20 40 -33Z" fill="{c-}"/>
<path d="M-22 -40C-4 -48 14 -42 14 -32C10 -20 -16 -16 -42 -22C-36 -30 -30 -36 -22 -40Z" fill="{c+}"/>
<path d="M-20 -38C-22 -32 -24 -26 -28 -22M-8 -41C-10 -34 -12 -26 -16 -21" stroke="#5B5F86" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M43 -76L54 -70L43 -67Z" fill="#8C8CA6"/>
<circle cx="44" cy="-75" r="2.5" fill="#FFFFFF"/>
<circle cx="34" cy="-75" r="3.2" fill="#2C2844"/><circle cx="35.1" cy="-76.1" r="1.1" fill="#FFFFFF"/>
""", c="#A6ACC8", c2="teal", c3="violet")

prop("crow", 122, 90, """
<path d="M-2 -14V-2H8M12 -14V-2H22" stroke="#8C8CA6" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-28 -40L-60 -30L-52 -24L-56 -18L-20 -14Z" fill="{c--}"/>
<path d="M-36 -32C-26 -50 -4 -50 8 -60C14 -66 14 -88 32 -88C46 -88 48 -76 44 -64C48 -38 36 -12 6 -12C-18 -12 -32 -20 -36 -32Z" fill="{c}"/>
<path d="M44 -64C48 -38 36 -12 6 -12C-14 -12 -26 -17 -33 -26C0 -14 38 -26 44 -64Z" fill="{c-}"/>
<path d="M-24 -42C-4 -50 14 -44 14 -32C10 -20 -20 -14 -48 -22C-40 -30 -32 -38 -24 -42Z" fill="{c--}"/>
<path d="M-32 -26C-20 -22 -8 -24 0 -29M-24 -34C-16 -31 -8 -32 -2 -35" stroke="{c+}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M43 -82C54 -80 60 -74 61 -68C54 -68 48 -68 42 -68Z" fill="#22203A"/>
<circle cx="35" cy="-77" r="5" fill="#FFFFFF"/>
<circle cx="36" cy="-77" r="3.2" fill="#2C2844"/><circle cx="37.1" cy="-78.1" r="1.1" fill="#FFFFFF"/>
<ellipse cx="20" cy="-76" rx="6" ry="3.5" fill="{c+}" opacity=".6" transform="rotate(-55 20 -76)"/>
""", c="#423F63")

prop("ostrich", 180, 270, """
<path d="M-14 -100L-6 -54L-20 -6H-6" stroke="{c2-}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M16 -100L26 -54L14 -6H30" stroke="{c2}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-62 -154C-84 -154 -92 -138 -88 -122C-90 -112 -80 -100 -66 -104L-44 -120Z" fill="#FFFFFF"/>
<path d="M-88 -122C-90 -112 -80 -100 -66 -104L-44 -120C-60 -114 -76 -114 -88 -122Z" fill="#E2DFF0"/>
<path d="M42 -132C62 -150 42 -190 50 -240" stroke="{c2}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-66 -136C-60 -168 -14 -176 20 -166C50 -158 62 -136 50 -112C38 -88 -8 -86 -36 -98C-54 -106 -68 -118 -66 -136Z" fill="{c}"/>
<path d="M54 -128C52 -120 50 -112 50 -112C38 -88 -8 -86 -36 -98C-54 -106 -68 -118 -66 -136C-50 -112 -20 -106 6 -108C28 -110 46 -116 54 -128Z" fill="{c-}"/>
<path d="M-40 -146C-14 -160 20 -152 20 -136C16 -118 -24 -112 -52 -122C-54 -132 -50 -140 -40 -146Z" fill="{c--}"/>
<path d="M-52 -122C-24 -112 16 -118 20 -136C26 -118 4 -104 -24 -104C-40 -106 -50 -112 -52 -122Z" fill="#FFFFFF"/>
<path d="M38 -244C36 -262 48 -270 60 -268C74 -266 78 -254 72 -246C64 -236 42 -232 38 -244Z" fill="{c2}"/>
<path d="M68 -262C80 -260 88 -254 90 -248C82 -244 74 -243 66 -243Z" fill="#FFB347"/>
<circle cx="59" cy="-256" r="4.4" fill="#2C2844"/><circle cx="60.5" cy="-257.5" r="1.5" fill="#FFFFFF"/>
<path d="M46 -266L42 -270M52 -268L50 -270M42 -262L36 -266" stroke="{c}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="54" cy="-244" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
""", shadow=1, c="#423F63", c2="#F4B8AC")

prop("flamingo", 124, 220, """
<path d="M4 -92V-3H18" stroke="{c--}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-8 -92L-22 -62L6 -52" stroke="{c--}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M28 -112C56 -124 40 -146 26 -158C12 -172 16 -204 36 -204" stroke="{c}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-56 -104C-46 -130 -8 -138 18 -130C40 -122 42 -98 22 -88C-4 -78 -40 -84 -56 -104Z" fill="{c}"/>
<path d="M36 -108C36 -100 32 -92 22 -88C-4 -78 -40 -84 -56 -104C-30 -92 10 -90 36 -108Z" fill="{c-}"/>
<path d="M-34 -118C-14 -128 14 -120 12 -110C6 -98 -26 -96 -48 -104C-44 -112 -40 -115 -34 -118Z" fill="{c--}"/>
<path d="M-36 -108C-24 -104 -12 -105 -4 -109" stroke="{c}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="36" cy="-204" r="13" fill="{c}"/>
<path d="M46 -210C58 -208 62 -198 58 -186L51 -190C52 -196 48 -198 44 -198Z" fill="#FFF1D6"/>
<path d="M60 -198C62 -190 58 -182 53 -178C49 -182 50 -188 51 -191Z" fill="#35314F"/>
<circle cx="39" cy="-207" r="3" fill="#2C2844"/><circle cx="40" cy="-208.1" r="1" fill="#FFFFFF"/>
<ellipse cx="35" cy="-198" rx="3.4" ry="2.2" fill="#F58CA5" opacity=".6"/>
""", c="#FF9DB0")

# --- dengiz va suv hayvonlari -----------------------------------------------------------------------------------

prop("fish", 104, 68, """
<path d="M-20 -32L-50 -58C-44 -40 -44 -24 -50 -8Z" fill="{c2}"/>
<path d="M-14 -52C-4 -66 14 -68 26 -62L22 -50ZM0 -10C2 -2 12 0 20 -2L18 -14Z" fill="{c2}"/>
<path d="M-28 -33C-14 -60 24 -64 51 -33C24 -4 -14 -6 -28 -33Z" fill="{c}"/>
<path d="M51 -33C24 -4 -14 -6 -28 -33C-12 -20 24 -16 51 -33Z" fill="{c-}"/>
<path d="M-8 -52C-2 -42 -2 -26 -8 -15L-2 -12C6 -24 6 -44 -1 -55Z" fill="{c+}"/>
<path d="M8 -58C16 -46 16 -22 9 -9L15 -9C24 -24 24 -44 15 -58Z" fill="{c+}"/>
<path d="M14 -28C8 -20 0 -18 -6 -20C-6 -28 2 -34 12 -34Z" fill="{c2}"/>
<path d="M49 -31C45 -29 42 -28 39 -29" stroke="#2C2844" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="34" cy="-39" r="4" fill="#2C2844"/><circle cx="35.4" cy="-40.4" r="1.4" fill="#FFFFFF"/>
<ellipse cx="32" cy="-28" rx="3.5" ry="2.3" fill="#F58CA5" opacity=".6"/>
""", c="blue", c2="amber")

prop("goldfish", 122, 80, """
<path d="M-14 -40C-30 -60 -46 -74 -61 -70C-58 -58 -50 -50 -46 -42C-56 -34 -62 -20 -58 -6C-40 -6 -24 -20 -14 -34Z" fill="{c2}"/>
<path d="M-14 -38C-28 -48 -40 -60 -52 -62C-46 -54 -42 -48 -40 -40C-46 -32 -48 -24 -48 -16C-34 -18 -22 -28 -14 -36Z" fill="{c-}"/>
<path d="M-14 -56C-14 -72 4 -80 22 -78C20 -70 24 -64 28 -60ZM-2 -14C-8 -4 -4 0 4 -1C12 -4 18 -10 20 -16Z" fill="{c2}"/>
<path d="M-22 -38C-14 -62 18 -72 42 -60C52 -54 58 -46 60 -38C56 -24 40 -10 16 -10C-4 -10 -18 -22 -22 -38Z" fill="{c}"/>
<path d="M60 -38C56 -24 40 -10 16 -10C-4 -10 -18 -22 -22 -38C-8 -24 24 -16 60 -38Z" fill="{c-}"/>
<path d="M-8 -46C-4 -42 -4 -38 -8 -34M4 -52C8 -48 8 -42 4 -38M4 -34C8 -30 8 -26 4 -22M16 -46C20 -42 20 -36 16 -32" stroke="{c+}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M24 -30C18 -20 10 -16 0 -18C0 -28 10 -34 22 -36Z" fill="{c2}"/>
<path d="M59 -36C55 -34 52 -34 49 -35" stroke="#2C2844" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="42" cy="-46" r="4.6" fill="#2C2844"/><circle cx="43.6" cy="-47.6" r="1.6" fill="#FFFFFF"/>
<ellipse cx="40" cy="-33" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
""", c="orange", c2="#FFC27A")

prop("fish-school", 230, 134, """
<g transform="translate(70 -76)">
<path d="M-16 0L-36 -14C-32 -4 -32 4 -36 14Z" fill="{c-}"/>
<path d="M-22 0C-10 -20 16 -20 34 0C16 20 -10 20 -22 0Z" fill="{c}"/>
<path d="M-2 -14C4 -6 4 6 -2 14L4 14C10 6 10 -6 4 -15Z" fill="{c+}"/>
<circle cx="21" cy="-4" r="3" fill="#2C2844"/><circle cx="22.1" cy="-5" r="1" fill="#FFFFFF"/>
</g>
<g transform="translate(6 -104) scale(.8)">
<path d="M-16 0L-36 -14C-32 -4 -32 4 -36 14Z" fill="{c-}"/>
<path d="M-22 0C-10 -20 16 -20 34 0C16 20 -10 20 -22 0Z" fill="{c}"/>
<path d="M-2 -14C4 -6 4 6 -2 14L4 14C10 6 10 -6 4 -15Z" fill="{c+}"/>
<circle cx="21" cy="-4" r="3" fill="#2C2844"/><circle cx="22.1" cy="-5" r="1" fill="#FFFFFF"/>
</g>
<g transform="translate(0 -60)">
<path d="M-16 0L-36 -14C-32 -4 -32 4 -36 14Z" fill="{c2-}"/>
<path d="M-22 0C-10 -20 16 -20 34 0C16 20 -10 20 -22 0Z" fill="{c2}"/>
<path d="M-2 -14C4 -6 4 6 -2 14L4 14C10 6 10 -6 4 -15Z" fill="{c2+}"/>
<circle cx="21" cy="-4" r="3" fill="#2C2844"/><circle cx="22.1" cy="-5" r="1" fill="#FFFFFF"/>
</g>
<g transform="translate(-74 -92) scale(.86)">
<path d="M-16 0L-36 -14C-32 -4 -32 4 -36 14Z" fill="{c-}"/>
<path d="M-22 0C-10 -20 16 -20 34 0C16 20 -10 20 -22 0Z" fill="{c}"/>
<path d="M-2 -14C4 -6 4 6 -2 14L4 14C10 6 10 -6 4 -15Z" fill="{c+}"/>
<circle cx="21" cy="-4" r="3" fill="#2C2844"/><circle cx="22.1" cy="-5" r="1" fill="#FFFFFF"/>
</g>
<g transform="translate(-76 -42) scale(.76)">
<path d="M-16 0L-36 -14C-32 -4 -32 4 -36 14Z" fill="{c-}"/>
<path d="M-22 0C-10 -20 16 -20 34 0C16 20 -10 20 -22 0Z" fill="{c}"/>
<path d="M-2 -14C4 -6 4 6 -2 14L4 14C10 6 10 -6 4 -15Z" fill="{c+}"/>
<circle cx="21" cy="-4" r="3" fill="#2C2844"/><circle cx="22.1" cy="-5" r="1" fill="#FFFFFF"/>
</g>
<g transform="translate(60 -24) scale(.86)">
<path d="M-16 0L-36 -14C-32 -4 -32 4 -36 14Z" fill="{c-}"/>
<path d="M-22 0C-10 -20 16 -20 34 0C16 20 -10 20 -22 0Z" fill="{c}"/>
<path d="M-2 -14C4 -6 4 6 -2 14L4 14C10 6 10 -6 4 -15Z" fill="{c+}"/>
<circle cx="21" cy="-4" r="3" fill="#2C2844"/><circle cx="22.1" cy="-5" r="1" fill="#FFFFFF"/>
</g>
<g transform="translate(-14 -16) scale(.7)">
<path d="M-16 0L-36 -14C-32 -4 -32 4 -36 14Z" fill="{c-}"/>
<path d="M-22 0C-10 -20 16 -20 34 0C16 20 -10 20 -22 0Z" fill="{c}"/>
<circle cx="21" cy="-4" r="3" fill="#2C2844"/><circle cx="22.1" cy="-5" r="1" fill="#FFFFFF"/>
</g>
""", c="teal", c2="amber", desc="baliqlar to'dasi")

prop("shark", 284, 138, """
<path d="M-88 -66C-102 -86 -118 -110 -141 -120C-138 -98 -128 -78 -122 -64C-128 -50 -134 -36 -132 -22C-116 -30 -100 -44 -88 -54Z" fill="{c-}"/>
<path d="M-28 -84C-16 -106 4 -130 30 -137C26 -118 30 -104 42 -92Z" fill="{c-}"/>
<path d="M141 -66C112 -98 50 -106 -6 -90C-44 -80 -74 -72 -102 -70C-106 -64 -104 -56 -98 -54C-60 -44 -10 -22 50 -26C96 -30 130 -48 141 -66Z" fill="{c}"/>
<path d="M141 -66C130 -48 96 -30 50 -26C-10 -22 -60 -44 -98 -54C-50 -52 0 -50 50 -54C84 -56 116 -60 141 -66Z" fill="{c2}"/>
<path d="M118 -44C100 -32 76 -27 50 -26C-10 -22 -60 -44 -98 -54C-50 -38 10 -36 50 -38C80 -39 100 -42 118 -44Z" fill="#E2DFF0"/>
<path d="M46 -46C38 -24 20 -6 -6 0C-4 -20 4 -36 14 -48Z" fill="{c-}"/>
<path d="M126 -56C112 -53 98 -54 84 -58C90 -42 110 -40 126 -56Z" fill="#8E3B52"/>
<path d="M122 -55L116 -48L111 -54L105 -47L100 -55L95 -49L89 -57Z" fill="#FFFFFF"/>
<path d="M50 -78C45 -70 45 -62 49 -56M61 -80C56 -72 56 -63 60 -57M72 -80C67 -73 67 -65 70 -59" stroke="{c--}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="102" cy="-74" r="4.6" fill="#2C2844"/><circle cx="103.6" cy="-75.6" r="1.6" fill="#FFFFFF"/>
<path d="M92 -84L108 -82" stroke="{c--}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="10" cy="-82" rx="26" ry="4" fill="{c+}" opacity=".5" transform="rotate(-6 10 -82)"/>
""", c="#7F93B8", c2="white")

prop("whale", 330, 210, """
<path d="M62 -148C62 -168 56 -184 36 -188C28 -188 24 -182 26 -176M62 -148C62 -168 68 -184 88 -188C96 -188 100 -182 98 -176" stroke="#9FD3F5" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="62" cy="-200" r="5" fill="#9FD3F5"/>
<path d="M-116 -104C-138 -106 -160 -126 -164 -152C-144 -154 -128 -146 -122 -132C-118 -148 -104 -160 -84 -162C-82 -136 -96 -112 -116 -104Z" fill="{c-}"/>
<path d="M164 -72C164 -126 110 -146 50 -144C-10 -142 -52 -114 -80 -94C-94 -86 -100 -98 -100 -118L-130 -120C-140 -76 -92 -18 -20 -4C50 8 164 6 164 -72Z" fill="{c}"/>
<path d="M164 -72C164 6 50 8 -20 -4C-58 -12 -88 -32 -108 -56C-60 -30 0 -26 54 -38C100 -48 130 -66 164 -72Z" fill="{c2}"/>
<path d="M-40 -14C10 -8 40 -10 70 -18M-4 -4C40 0 76 -4 110 -18M100 -36C120 -36 136 -40 152 -48" stroke="#B9CBEF" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M44 -50C48 -28 32 -6 0 2C-2 -20 4 -40 16 -52Z" fill="{c-}"/>
<path d="M150 -64C138 -56 126 -56 116 -62" stroke="{c--}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="114" cy="-84" r="6" fill="#2C2844"/><circle cx="116.1" cy="-86.1" r="2" fill="#FFFFFF"/>
<ellipse cx="104" cy="-68" rx="7" ry="4.5" fill="#F58CA5" opacity=".6"/>
<ellipse cx="40" cy="-130" rx="34" ry="6" fill="{c+}" opacity=".5" transform="rotate(-4 40 -130)"/>
""", c="blue", c2="#E4EEFF")

prop("dolphin", 230, 146, """
<path d="M-10 -122C-18 -136 -34 -146 -52 -145C-44 -132 -44 -118 -46 -102Z" fill="{c-}"/>
<path d="M114 -58C104 -62 96 -68 90 -76C82 -108 44 -130 4 -128C-46 -124 -78 -86 -90 -38C-88 -30 -78 -28 -74 -34C-54 -62 -20 -74 16 -70C40 -66 60 -52 80 -52C94 -50 110 -48 114 -58Z" fill="{c}"/>
<path d="M112 -54C104 -49 92 -51 80 -52C60 -52 40 -66 16 -70C-14 -73 -42 -64 -62 -46C-46 -78 -12 -94 22 -88C50 -82 64 -66 86 -64Z" fill="{c2}"/>
<path d="M40 -76C44 -54 34 -38 14 -28C10 -46 12 -62 18 -76Z" fill="{c-}"/>
<path d="M-80 -44C-98 -48 -110 -40 -115 -24C-102 -28 -92 -26 -84 -28C-84 -16 -76 -4 -60 0C-56 -16 -62 -32 -74 -40Z" fill="{c-}"/>
<path d="M108 -57C98 -58 90 -60 82 -66" stroke="{c--}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="74" cy="-78" r="4.2" fill="#2C2844"/><circle cx="75.5" cy="-79.5" r="1.4" fill="#FFFFFF"/>
<ellipse cx="66" cy="-68" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
<ellipse cx="10" cy="-116" rx="26" ry="4" fill="{c+}" opacity=".6" transform="rotate(3 10 -116)"/>
""", c="#6F9BDD", c2="#E9F1FF")

prop("octopus", 176, 148, """
<path d="M-22 -48C-28 -22 -44 -6 -60 -8M22 -48C28 -22 44 -6 60 -8" stroke="{c-}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-28 -54C-42 -30 -58 -24 -72 -34C-82 -44 -74 -56 -66 -50" stroke="{c}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M28 -54C42 -30 58 -24 72 -34C82 -44 74 -56 66 -50" stroke="{c}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-10 -46C-10 -24 -16 -10 -32 -8M10 -46C10 -24 16 -10 32 -8" stroke="{c}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-54 -26a3 3 0 1 0 .1 0ZM-44 -32a3 3 0 1 0 .1 0ZM-20 -20a3 3 0 1 0 .1 0ZM-14 -30a3 3 0 1 0 .1 0ZM54 -26a3 3 0 1 0 .1 0ZM44 -32a3 3 0 1 0 .1 0ZM20 -20a3 3 0 1 0 .1 0ZM14 -30a3 3 0 1 0 .1 0Z" fill="{c2}"/>
<path d="M-46 -96C-46 -128 -24 -147 0 -147C24 -147 46 -128 46 -96C46 -74 36 -62 36 -46C24 -38 -24 -38 -36 -46C-36 -62 -46 -74 -46 -96Z" fill="{c}"/>
<path d="M24 -140C38 -132 46 -116 46 -96C46 -74 36 -62 36 -46C30 -42 20 -40 10 -40C26 -60 38 -100 24 -140Z" fill="{c-}"/>
<circle cx="-15" cy="-86" r="5.5" fill="#2C2844"/><circle cx="-13.1" cy="-87.9" r="1.9" fill="#FFFFFF"/>
<circle cx="15" cy="-86" r="5.5" fill="#2C2844"/><circle cx="16.9" cy="-87.9" r="1.9" fill="#FFFFFF"/>
<path d="M-6 -74C-3 -70 3 -70 6 -74" stroke="#2C2844" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-26" cy="-75" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
<ellipse cx="26" cy="-75" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
<ellipse cx="-22" cy="-124" rx="10" ry="6" fill="{c++}" opacity=".6" transform="rotate(-42 -22 -124)"/>
<path d="M4 -132a4 4 0 1 0 .1 0ZM-6 -120a3 3 0 1 0 .1 0Z" fill="{c+}"/>
""", c="violet", c2="#E4DAFF")

prop("crab", 156, 104, """
<path d="M-34 -30C-50 -34 -58 -22 -60 -8M-30 -22C-40 -22 -46 -14 -46 -3M34 -30C50 -34 58 -22 60 -8M30 -22C40 -22 46 -14 46 -3M-38 -38C-54 -46 -68 -38 -73 -24M38 -38C54 -46 68 -38 73 -24" stroke="{c-}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-40 -46C-56 -52 -62 -60 -58 -70M40 -46C56 -52 62 -60 58 -70" stroke="{c}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-58 -68C-76 -72 -80 -92 -66 -103C-64 -94 -60 -90 -56 -86C-56 -92 -52 -98 -46 -100C-36 -88 -40 -70 -58 -68ZM58 -68C76 -72 80 -92 66 -103C64 -94 60 -90 56 -86C56 -92 52 -98 46 -100C36 -88 40 -70 58 -68Z" fill="{c}"/>
<path d="M-13 -58V-74M13 -58V-74" stroke="{c-}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-50 -38C-50 -58 -26 -66 0 -66C26 -66 50 -58 50 -38C50 -18 28 -8 0 -8C-28 -8 -50 -18 -50 -38Z" fill="{c}"/>
<path d="M50 -38C50 -18 28 -8 0 -8C-28 -8 -50 -18 -50 -38C-40 -22 -20 -18 4 -18C28 -18 42 -26 50 -38Z" fill="{c-}"/>
<circle cx="-13" cy="-77" r="8" fill="#FFFFFF"/>
<circle cx="13" cy="-77" r="8" fill="#FFFFFF"/>
<circle cx="-12" cy="-77" r="5" fill="#2C2844"/><circle cx="-10.2" cy="-78.8" r="1.7" fill="#FFFFFF"/>
<circle cx="14" cy="-77" r="5" fill="#2C2844"/><circle cx="15.8" cy="-78.8" r="1.7" fill="#FFFFFF"/>
<path d="M-8 -36C-4 -31 4 -31 8 -36" stroke="#2C2844" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-24" cy="-38" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
<ellipse cx="24" cy="-38" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
<ellipse cx="-22" cy="-56" rx="11" ry="3.5" fill="{c+}" opacity=".7" transform="rotate(-14 -22 -56)"/>
""", c="red")

prop("jellyfish", 104, 146, """
<path d="M-30 -78C-40 -60 -20 -48 -30 -30C-36 -20 -28 -12 -32 -4M30 -78C40 -60 20 -48 30 -30C36 -20 28 -12 32 -4" stroke="{c2}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M0 -78C-8 -60 8 -46 0 -28C-4 -20 4 -12 0 -4" stroke="{c2}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-16 -76C-24 -60 -6 -50 -14 -32M16 -76C24 -60 6 -50 14 -32" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-50 -88C-52 -124 -28 -145 0 -145C28 -145 52 -124 50 -88C48 -76 36 -74 32 -82C28 -72 14 -72 10 -80C6 -72 -6 -72 -10 -80C-14 -72 -28 -72 -32 -82C-36 -74 -48 -76 -50 -88Z" fill="{c}"/>
<path d="M22 -140C42 -130 52 -112 50 -88C48 -76 36 -74 32 -82C28 -72 14 -72 10 -80C28 -90 36 -118 22 -140Z" fill="{c-}"/>
<circle cx="-14" cy="-98" r="4.4" fill="#2C2844"/><circle cx="-12.5" cy="-99.5" r="1.5" fill="#FFFFFF"/>
<circle cx="14" cy="-98" r="4.4" fill="#2C2844"/><circle cx="15.5" cy="-99.5" r="1.5" fill="#FFFFFF"/>
<path d="M-5 -91C-2 -88 2 -88 5 -91" stroke="#2C2844" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-24" cy="-91" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
<ellipse cx="24" cy="-91" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
<ellipse cx="-24" cy="-126" rx="10" ry="5" fill="{c++}" opacity=".7" transform="rotate(-42 -24 -126)"/>
""", c="#F2A0D0", c2="#C9A6F5")

prop("starfish", 108, 104, """
<path d="M0 -92L13 -62L44 -58L22 -36L28 -10L0 -24L-28 -10L-22 -36L-44 -58L-13 -62Z" fill="{c}" stroke="{c}" stroke-width="19" stroke-linejoin="round"/>
<path d="M0 -48L0 -98L13 -62ZM0 -48L50 -60L22 -36ZM0 -48L31 -6L0 -24ZM0 -48L-28 -10L0 -24ZM0 -48L-50 -60L-22 -36Z" fill="{c-}"/>
<path d="M0 -96a3.5 3.5 0 1 0 .1 0ZM0 -84a3 3 0 1 0 .1 0ZM-46 -62a3.5 3.5 0 1 0 .1 0ZM-34 -60a3 3 0 1 0 .1 0ZM46 -62a3.5 3.5 0 1 0 .1 0ZM34 -60a3 3 0 1 0 .1 0ZM-29 -16a3.5 3.5 0 1 0 .1 0ZM-22 -24a3 3 0 1 0 .1 0ZM29 -16a3.5 3.5 0 1 0 .1 0ZM22 -24a3 3 0 1 0 .1 0Z" fill="{c++}"/>
<circle cx="-10" cy="-52" r="4" fill="#2C2844"/><circle cx="-8.6" cy="-53.4" r="1.4" fill="#FFFFFF"/>
<circle cx="10" cy="-52" r="4" fill="#2C2844"/><circle cx="11.4" cy="-53.4" r="1.4" fill="#FFFFFF"/>
<path d="M-5 -43C-2 -39 2 -39 5 -43" stroke="#2C2844" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-18" cy="-44" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
<ellipse cx="18" cy="-44" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
""", c="#FF9A62")

prop("seahorse", 84, 148, """
<path d="M-22 -104C-36 -100 -42 -86 -36 -72L-30 -76L-32 -64L-18 -66L-14 -92Z" fill="{c2}"/>
<path d="M-6 -50C-14 -30 -2 -10 14 -9" stroke="{c}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M14 -9C30 -9 34 -28 20 -30C12 -30 10 -22 16 -20" stroke="{c}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-12 -128L-14 -142L-4 -136L2 -147L8 -136L18 -140L14 -126Z" fill="{c2}"/>
<path d="M-18 -112C-18 -128 -6 -136 6 -134C18 -133 22 -126 26 -121L40 -117C43 -114 42 -108 38 -107C30 -106 24 -106 18 -106C12 -98 18 -90 20 -78C22 -60 12 -44 -2 -42C-18 -40 -24 -54 -22 -70C-20 -86 -14 -96 -18 -112Z" fill="{c}"/>
<path d="M20 -78C22 -60 12 -44 -2 -42C-10 -42 -16 -46 -19 -52C-2 -50 8 -66 4 -84L18 -90Z" fill="{c-}"/>
<path d="M-2 -84L16 -88M0 -74L19 -78M-1 -64L18 -66M-6 -54L12 -54" stroke="{c--}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="7" cy="-119" r="4" fill="#2C2844"/><circle cx="8.4" cy="-120.4" r="1.4" fill="#FFFFFF"/>
<ellipse cx="5" cy="-109" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
<ellipse cx="-8" cy="-120" rx="3" ry="6" fill="{c++}" opacity=".6" transform="rotate(20 -8 -120)"/>
""", c="amber", c2="coral")

prop("snake", 170, 104, """
<path d="M-50 -14C-66 -8 -74 -18 -83 -28" stroke="{c-}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="0" cy="-15" rx="62" ry="15" fill="{c}"/>
<path d="M62 -15C62 -4 34 0 0 0C-34 0 -62 -4 -62 -15C-50 -6 -30 -4 0 -4C34 -4 54 -8 62 -15Z" fill="{c-}"/>
<ellipse cx="-2" cy="-33" rx="48" ry="14" fill="{c}"/>
<path d="M46 -33C44 -20 20 -19 -2 -19C-28 -19 -48 -22 -50 -33C-40 -25 -24 -23 -2 -23C24 -23 38 -26 46 -33Z" fill="{c-}"/>
<path d="M-34 -46C-34 -56 -6 -56 10 -56C34 -56 26 -74 34 -86" stroke="{c}" stroke-width="21" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-44 -44C-38 -36 -14 -36 6 -36C24 -36 36 -42 39 -58C30 -47 16 -45 0 -45C-20 -45 -36 -47 -44 -44Z" fill="{c-}"/>
<path d="M-40 -22L-32 -28L-24 -22L-32 -16ZM-8 -20L0 -26L8 -20L0 -14ZM26 -22L34 -28L42 -22L34 -16ZM-24 -40L-17 -45L-10 -40L-17 -35ZM10 -40L17 -45L24 -40L17 -35ZM-16 -57L-9 -62L-2 -57L-9 -52Z" fill="{c2}"/>
<path d="M66 -83H76M76 -83L83 -88M76 -83L83 -78" stroke="#E8596A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M22 -90C24 -104 44 -106 58 -98C68 -92 72 -84 66 -80C54 -72 24 -72 22 -90Z" fill="{c}"/>
<path d="M68 -87C71 -83 69 -81 66 -80C54 -72 28 -72 23 -84C36 -78 54 -80 68 -87Z" fill="{c-}"/>
<circle cx="48" cy="-92" r="4" fill="#2C2844"/><circle cx="49.4" cy="-93.4" r="1.4" fill="#FFFFFF"/>
<ellipse cx="42" cy="-83" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
""", c="lime", c2="green")

prop("snail", 120, 82, """
<path d="M-60 -4C-52 -14 -40 -18 -24 -18C0 -18 18 -18 26 -28C30 -36 28 -46 40 -48C54 -49 60 -38 57 -26C54 -8 40 0 20 0H-54C-60 0 -62 -2 -60 -4Z" fill="{c2}"/>
<path d="M58 -22C54 -8 40 0 20 0H-54C-60 0 -62 -2 -60 -4C-30 -6 10 -4 28 -8C42 -10 50 -16 58 -22Z" fill="{c2-}"/>
<path d="M42 -46L38 -66M50 -45L54 -64" stroke="{c2}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="38" cy="-68" r="4.5" fill="{c2-}"/>
<circle cx="54" cy="-66" r="4.5" fill="{c2-}"/>
<circle cx="-10" cy="-44" r="33" fill="{c}"/>
<path d="M10 -70C26 -58 28 -34 14 -21C-2 -6 -30 -8 -39 -27C-22 -14 4 -18 12 -38C16 -50 14 -62 10 -70Z" fill="{c-}"/>
<path d="M-30 -30C-40 -52 -18 -70 0 -62C18 -52 12 -28 -6 -28C-22 -28 -24 -48 -10 -50C-2 -50 0 -42 -6 -40" stroke="{c--}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-24" cy="-64" rx="7" ry="4" fill="{c++}" opacity=".6" transform="rotate(-40 -24 -64)"/>
<circle cx="47" cy="-33" r="3.4" fill="#2C2844"/><circle cx="48.2" cy="-34.2" r="1.2" fill="#FFFFFF"/>
<path d="M50 -23C53 -21 55 -22 56 -24" stroke="#2C2844" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="40" cy="-24" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
""", c="#D98B5F", c2="#F3D3A2")

prop("turtle", 150, 86, """
<path d="M-50 -18L-68 -10L-46 -8Z" fill="{c2-}"/>
<path d="M-44 -22C-46 -6 -42 0 -32 0C-22 0 -20 -8 -20 -20ZM14 -20C14 -6 18 0 28 0C38 0 42 -8 40 -24Z" fill="{c2}"/>
<path d="M-24 -18C-24 -6 -20 -3 -14 -3C-6 -3 -4 -10 -4 -18ZM0 -18C0 -8 2 -3 8 -3C14 -3 16 -8 14 -18Z" fill="{c2-}"/>
<path d="M34 -22C44 -20 48 -32 46 -44C44 -62 56 -68 64 -64C76 -60 76 -42 68 -34C62 -20 50 -12 36 -12Z" fill="{c2}"/>
<path d="M-56 -22C-58 -62 -30 -84 -4 -84C24 -84 46 -62 46 -22Z" fill="{c}"/>
<path d="M16 -81C36 -72 46 -52 46 -22H24C32 -44 30 -68 16 -81Z" fill="{c-}"/>
<path d="M-20 -70L0 -72L10 -56L0 -42L-20 -42L-28 -56ZM-52 -36L-36 -50L-26 -36L-32 -26H-54ZM18 -50L34 -52L42 -34L38 -26H12L6 -36Z" fill="{c+}"/>
<rect x="-62" y="-28" width="114" height="12" rx="6" fill="{c--}"/>
<circle cx="62" cy="-50" r="3.8" fill="#2C2844"/><circle cx="63.3" cy="-51.3" r="1.3" fill="#FFFFFF"/>
<path d="M62 -38C66 -37 69 -39 71 -42" stroke="#2C2844" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="56" cy="-41" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
""", c="green", c2="#B5D88A")

prop("frog", 108, 90, """
<path d="M-30 -34C-54 -40 -58 -8 -44 -4L-20 -6ZM30 -34C54 -40 58 -8 44 -4L20 -6Z" fill="{c-}"/>
<path d="M-32 -44C-34 -20 -26 -4 0 -4C26 -4 34 -20 32 -44Z" fill="{c}"/>
<path d="M-20 -34C-22 -16 -14 -6 0 -6C14 -6 22 -16 20 -34Z" fill="{c2}"/>
<path d="M-52 -4C-52 -10 -44 -10 -42 -6C-40 -11 -32 -11 -30 -6C-26 -10 -20 -8 -20 -2C-20 0 -52 0 -52 -4ZM52 -4C52 -10 44 -10 42 -6C40 -11 32 -11 30 -6C26 -10 20 -8 20 -2C20 0 52 0 52 -4Z" fill="{c}"/>
<circle cx="-23" cy="-73" r="15" fill="{c}"/>
<circle cx="23" cy="-73" r="15" fill="{c}"/>
<path d="M-46 -52C-46 -70 -24 -78 0 -78C24 -78 46 -70 46 -52C46 -34 24 -28 0 -28C-24 -28 -46 -34 -46 -52Z" fill="{c}"/>
<path d="M46 -52C46 -34 24 -28 0 -28C-24 -28 -46 -34 -46 -52C-34 -38 -18 -36 4 -36C26 -36 40 -42 46 -52Z" fill="{c-}"/>
<circle cx="-23" cy="-74" r="10" fill="#FFFFFF"/>
<circle cx="23" cy="-74" r="10" fill="#FFFFFF"/>
<circle cx="-22" cy="-74" r="6.5" fill="#2C2844"/><circle cx="-19.7" cy="-76.3" r="2.2" fill="#FFFFFF"/>
<circle cx="24" cy="-74" r="6.5" fill="#2C2844"/><circle cx="26.3" cy="-76.3" r="2.2" fill="#FFFFFF"/>
<path d="M-24 -50C-14 -40 14 -40 24 -50" stroke="#2C2844" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-34" cy="-51" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
<ellipse cx="34" cy="-51" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
<circle cx="-5" cy="-62" r="2" fill="{c--}"/>
<circle cx="5" cy="-62" r="2" fill="{c--}"/>
""", c="#7CC48A", c2="#E6F3C9")

prop("lizard", 210, 72, """
<path d="M-22 -26L-34 -10L-26 -3M46 -26L38 -10L46 -3" stroke="{c-}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-30 -40C-60 -40 -72 -22 -86 -18C-98 -15 -104 -24 -100 -32C-104 -30 -107 -18 -100 -10C-88 0 -66 -6 -50 -14C-40 -19 -34 -20 -26 -18Z" fill="{c}"/>
<path d="M-36 -34C-20 -50 30 -48 50 -42C58 -58 78 -60 92 -50C104 -44 106 -34 100 -28C88 -22 70 -24 58 -20C30 -12 -16 -12 -36 -20Z" fill="{c}"/>
<path d="M104 -34C103 -30 101 -28 100 -28C88 -22 70 -24 58 -20C30 -12 -16 -12 -36 -20L-40 -27C-10 -18 30 -20 56 -28C72 -32 90 -30 104 -34Z" fill="{c-}"/>
<path d="M-6 -22L4 -8L-6 -4M62 -24L72 -10L64 -4" stroke="{c}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-6 -4L-14 -2M-6 -4L-10 -8M64 -4L56 -2M64 -4L60 -8M-26 -3H-18M46 -3H52" stroke="{c}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-24 -40L-16 -48L-8 -42L0 -50L8 -43L16 -50L24 -43L32 -49L40 -42C20 -38 -4 -36 -24 -38Z" fill="{c2}"/>
<path d="M-10 -32a4 4 0 1 0 .1 0ZM10 -34a4 4 0 1 0 .1 0ZM30 -34a4 4 0 1 0 .1 0ZM-56 -30a3 3 0 1 0 .1 0Z" fill="{c2}"/>
<circle cx="81" cy="-47" r="4" fill="#2C2844"/><circle cx="82.4" cy="-48.4" r="1.4" fill="#FFFFFF"/>
<path d="M102 -34C94 -32 88 -33 82 -36" stroke="#2C2844" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="76" cy="-38" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
""", c="#8CC46A", c2="#4F9E5E")

prop("crocodile", 320, 104, """
<path d="M-70 -28L-76 -2H-52L-44 -28ZM36 -28L32 -2H56L60 -28Z" fill="{c-}"/>
<path d="M-60 -62C-96 -60 -120 -36 -159 -30C-150 -16 -110 -12 -62 -18Z" fill="{c}"/>
<path d="M-72 -58C-40 -72 30 -72 58 -64C70 -80 90 -80 98 -66C120 -62 144 -60 154 -58C162 -56 162 -44 156 -40L84 -34C70 -22 40 -14 -10 -14C-46 -14 -70 -18 -84 -24Z" fill="{c}"/>
<path d="M84 -34C70 -22 40 -14 -10 -14C-46 -14 -70 -16 -84 -22C-50 -26 30 -20 62 -36Z" fill="{c2}"/>
<path d="M156 -38C158 -30 154 -22 146 -22L84 -18C70 -18 60 -26 62 -38L84 -40Z" fill="{c-}"/>
<path d="M156 -41L84 -36L70 -34C76 -26 90 -26 100 -27L150 -33C155 -34 157 -38 156 -41Z" fill="#B9505F"/>
<path d="M152 -42L148 -34L142 -41L137 -33L131 -40L126 -32L120 -39L115 -31L109 -38L104 -30L98 -37ZM146 -23L142 -31L137 -22L130 -30L126 -21L118 -29L114 -20Z" fill="#FFFFFF"/>
<path d="M-44 -30C-52 -16 -46 -8 -40 0H-14C-12 -6 -20 -8 -22 -10L-16 -28ZM60 -30C54 -16 62 -8 66 0H92C94 -6 86 -8 84 -10L86 -28Z" fill="{c}"/>
<path d="M-140 -34L-130 -48L-122 -39L-112 -54L-104 -46L-92 -64L-84 -55L-70 -74L-60 -62L-46 -80L-36 -66L-20 -82L-10 -68L6 -82L16 -68L30 -80L38 -66L50 -72L56 -64C20 -68 -30 -66 -64 -58C-94 -52 -112 -40 -140 -34Z" fill="{c--}"/>
<circle cx="82" cy="-70" r="10" fill="{c}"/>
<circle cx="84" cy="-70" r="5" fill="#2C2844"/><circle cx="85.8" cy="-71.8" r="1.7" fill="#FFFFFF"/>
<path d="M74 -78L90 -80" stroke="{c--}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="150" cy="-56" r="2.5" fill="{c--}"/>
<ellipse cx="74" cy="-52" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
""", c="#6FAE6B", c2="#DDE8B5")

prop("dinosaur", 344, 286, """
<path d="M-116 -92L-122 -112L-100 -104L-100 -126L-76 -118L-70 -142L-48 -130L-36 -154L-16 -138L0 -158L18 -142L36 -160L50 -146L70 -162L68 -180L88 -186L74 -204L94 -210L84 -230L104 -234L60 -130L-80 -100Z" fill="{c3}"/>
<path d="M-24 -80H12V-10C12 -2 6 0 0 0H-14C-22 0 -26 -4 -26 -12ZM64 -90H92V-10C92 -2 86 0 80 0H66C60 0 56 -4 56 -12Z" fill="{c--}"/>
<path d="M-170 -34C-140 -50 -124 -112 -66 -128C-20 -140 30 -136 56 -150C82 -164 82 -210 92 -242C100 -270 120 -286 142 -281C164 -276 172 -260 168 -248C162 -234 142 -232 128 -230C124 -190 126 -150 102 -104C88 -72 66 -56 30 -52H-50C-84 -52 -100 -62 -110 -70C-126 -44 -146 -26 -170 -34Z" fill="{c}"/>
<path d="M126 -214C124 -178 122 -144 102 -104C88 -72 66 -56 30 -52H-50C-84 -52 -100 -62 -110 -70C-70 -62 20 -66 56 -92C88 -116 98 -170 108 -214Z" fill="{c2}"/>
<path d="M-86 -88C-76 -110 -34 -106 -34 -76V-12C-34 -4 -40 0 -48 0H-66C-74 0 -78 -4 -78 -12V-50C-84 -60 -90 -74 -86 -88ZM24 -80C28 -102 66 -102 68 -76V-12C68 -4 62 0 54 0H38C30 0 26 -4 26 -12Z" fill="{c}"/>
<path d="M-50 -96C-40 -92 -34 -86 -34 -76V-12C-34 -4 -40 0 -48 0H-58C-50 -20 -46 -70 -50 -96ZM52 -94C62 -90 68 -84 68 -76V-12C68 -4 62 0 54 0H46C52 -20 56 -70 52 -94Z" fill="{c-}"/>
<path d="M-78 -9a5 6 0 0 1 10 0V0H-72C-76 -1 -78 -4 -78 -9ZM-65 -8a5 6 0 0 1 10 0V0H-65ZM-52 -8a5 6 0 0 1 10 0V-1L-48 0H-52ZM26 -9a5 6 0 0 1 10 0V0H32C28 -1 26 -4 26 -9ZM39 -8a5 6 0 0 1 10 0V0H39ZM52 -8a5 6 0 0 1 10 0V-2L56 0H52Z" fill="#FFF1D6"/>
<path d="M-60 -116a8 7 0 1 0 .1 0ZM-34 -122a6 6 0 1 0 .1 0ZM-6 -120a9 8 0 1 0 .1 0ZM20 -126a6 5 0 1 0 .1 0ZM80 -178a6 7 0 1 0 .1 0ZM92 -206a5 5 0 1 0 .1 0ZM-98 -98a5 5 0 1 0 .1 0Z" fill="{c-}"/>
<circle cx="134" cy="-262" r="5" fill="#2C2844"/><circle cx="135.8" cy="-263.8" r="1.7" fill="#FFFFFF"/>
<path d="M164 -248C156 -242 146 -242 138 -246" stroke="#2C2844" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="160" cy="-260" r="2" fill="{c--}"/>
<ellipse cx="128" cy="-248" rx="6" ry="3.9" fill="#F58CA5" opacity=".6"/>
""", shadow=1, c="green", c2="lime", c3="coral", desc="uzun bo'yinli dinozavr")

prop("dragon", 400, 300, """
<path d="M40 -150C52 -200 84 -224 122 -222C108 -204 108 -190 112 -174C96 -176 86 -166 82 -150C70 -156 60 -146 56 -132Z" fill="{c2--}"/>
<path d="M-40 -60C-70 -30 -104 -34 -114 -64C-118 -84 -132 -92 -146 -90L-150 -100L-170 -84L-154 -64L-146 -72C-138 -72 -134 -66 -132 -58C-116 -8 -60 2 -20 -8Z" fill="{c-}"/>
<path d="M-170 -84C-168 -100 -156 -110 -140 -112C-138 -100 -140 -84 -152 -62C-160 -66 -168 -74 -170 -84Z" fill="{c2}"/>
<path d="M-24 -150C-44 -206 -92 -238 -150 -232C-130 -212 -128 -188 -136 -164C-114 -174 -96 -166 -86 -146C-72 -156 -54 -150 -42 -124Z" fill="{c2}"/>
<path d="M-28 -146C-56 -196 -96 -224 -146 -231M-30 -144C-64 -172 -100 -176 -134 -165M-32 -140C-52 -152 -70 -154 -85 -148" stroke="{c2-}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-34 -118L-58 -116L-44 -100L-66 -90L-48 -76L-66 -62L-40 -50ZM0 -168L-24 -176L-14 -154L-36 -146L-20 -130Z" fill="{c2-}"/>
<path d="M-58 -56C-62 -104 -24 -124 -8 -164L10 -210L78 -196C62 -160 86 -108 74 -56C66 -20 32 -6 6 -6C-32 -6 -56 -20 -58 -56Z" fill="{c}"/>
<path d="M34 -186L68 -190C62 -158 82 -108 72 -58C66 -24 34 -12 12 -10C40 -50 36 -130 34 -186Z" fill="{c3}"/>
<path d="M38 -160H64M42 -136H70M43 -112H75M41 -88H76M37 -64H73M28 -40H66" stroke="#E3C994" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-54 -40C-54 -74 -4 -76 2 -44C6 -26 0 -14 8 -14H28C38 -14 38 0 28 0H-30C-46 0 -54 -18 -54 -40Z" fill="{c}"/>
<path d="M2 -44C6 -26 0 -14 8 -14H28C38 -14 38 0 28 0H-30C-40 0 -47 -7 -50 -17C-30 -4 -4 -14 -8 -44C-8 -54 -12 -62 -16 -66C-6 -62 0 -54 2 -44Z" fill="{c-}"/>
<path d="M14 -128C22 -108 40 -102 56 -108" stroke="{c-}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M30 -262C26 -282 12 -296 -6 -298C2 -280 4 -262 16 -248ZM54 -270C54 -286 46 -296 36 -300C38 -286 36 -276 40 -266Z" fill="#FFF1D6"/>
<path d="M8 -214C0 -256 34 -282 68 -276C94 -270 98 -250 120 -246C144 -242 150 -222 138 -210C120 -194 88 -188 60 -188C32 -188 12 -196 8 -214Z" fill="{c}"/>
<path d="M146 -226C147 -220 144 -215 138 -210C120 -194 88 -188 60 -188C32 -188 12 -196 8 -214C40 -200 100 -204 130 -220Z" fill="{c-}"/>
<path d="M12 -226L-14 -224L2 -212L-10 -200L14 -204Z" fill="{c2-}"/>
<path d="M142 -218C122 -206 100 -206 88 -214" stroke="#2C2844" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M122 -210L118 -200L113 -208Z" fill="#FFFFFF"/>
<circle cx="134" cy="-234" r="3" fill="{c--}"/>
<circle cx="78" cy="-238" r="6.5" fill="#2C2844"/><circle cx="80.3" cy="-240.3" r="2.2" fill="#FFFFFF"/>
<ellipse cx="74" cy="-220" rx="7" ry="4.5" fill="#F58CA5" opacity=".6"/>
<path d="M140 -215C152 -230 164 -224 172 -238C176 -228 186 -228 199 -236C194 -220 202 -208 192 -198C178 -188 152 -198 140 -215Z" fill="#F2953D"/>
<path d="M152 -214C162 -222 170 -216 178 -222C182 -214 190 -212 184 -205C176 -200 162 -204 152 -214Z" fill="#FFD25E"/>
""", shadow=1, c="#5DB88A", c2="violet", c3="cream")

# --- hasharotlar ------------------------------------------------------------------------------------------------

prop("bee", 96, 82, """
<ellipse cx="-14" cy="-60" rx="13" ry="22" fill="#DDEFFB" transform="rotate(-24 -14 -60)"/>
<ellipse cx="10" cy="-60" rx="12" ry="20" fill="#C9E3F6" transform="rotate(16 10 -60)"/>
<path d="M-34 -35L-48 -29L-34 -23Z" fill="{c2}"/>
<path d="M-36 -29C-36 -48 -16 -54 4 -54C28 -54 42 -44 42 -29C42 -13 28 -4 4 -4C-16 -4 -36 -10 -36 -29Z" fill="{c}"/>
<path d="M-22 -49C-16 -38 -16 -20 -22 -9L-11 -5.5C-5 -20 -5 -38 -11 -52.500ZM1 -54C8 -40 8 -18 1 -4L12 -4.500C19 -18 19 -40 12 -53.500Z" fill="{c2}"/>
<path d="M42 -29C42 -13 28 -4 4 -4C-16 -4 -36 -10 -36 -29C-26 -14 -4 -12 10 -13C26 -14 36 -20 42 -29Z" fill="#2C2844" opacity=".13"/>
<path d="M24 -51C24 -62 30 -66 35 -66M32 -48C34 -57 40 -60 45 -59" stroke="{c2}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="35" cy="-66" r="3" fill="{c2}"/>
<circle cx="44.5" cy="-59" r="3" fill="{c2}"/>
<circle cx="30" cy="-33" r="3.8" fill="#2C2844"/><circle cx="31.3" cy="-34.3" r="1.3" fill="#FFFFFF"/>
<path d="M34 -22C37 -21 39 -23 40 -25" stroke="#2C2844" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="24" cy="-24" rx="3.5" ry="2.3" fill="#F58CA5" opacity=".6"/>
""", c="yellow", c2="black")

prop("butterfly", 124, 102, """
<path d="M-2 -48C-10 -84 -40 -106 -56 -96C-68 -86 -58 -44 -2 -44ZM2 -48C10 -84 40 -106 56 -96C68 -86 58 -44 2 -44Z" fill="{c}"/>
<path d="M-2 -46C-40 -48 -54 -30 -44 -12C-34 2 -10 -8 -2 -40ZM2 -46C40 -48 54 -30 44 -12C34 2 10 -8 2 -40Z" fill="{c2}"/>
<path d="M-10 -56C-18 -78 -36 -90 -46 -86C-54 -80 -44 -58 -10 -56ZM10 -56C18 -78 36 -90 46 -86C54 -80 44 -58 10 -56Z" fill="{c+}"/>
<path d="M56 -96C68 -86 58 -44 2 -44L2 -48C36 -50 56 -66 56 -96Z" fill="{c-}"/>
<path d="M44 -12C34 2 10 -8 2 -40C14 -16 30 -8 47 -20Z" fill="{c2-}"/>
<path d="M-32 -32a7 7 0 1 0 .1 0ZM32 -32a7 7 0 1 0 .1 0ZM-28 -14a3.5 3.5 0 1 0 .1 0ZM28 -14a3.5 3.5 0 1 0 .1 0Z" fill="{c3}"/>
<path d="M-2 -66C-4 -80 -10 -88 -18 -90M2 -66C4 -80 10 -88 18 -90" stroke="#2C2844" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="-18" cy="-90" r="3" fill="#2C2844"/>
<circle cx="18" cy="-90" r="3" fill="#2C2844"/>
<path d="M-5 -56C-5 -30 -3 -14 0 -8C3 -14 5 -30 5 -56Z" fill="#5A4470"/>
<circle cx="0" cy="-62" r="8" fill="#5A4470"/>
<path d="M-4 -46H4M-4 -36H4M-3 -26H3" stroke="#8B74A6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="-3" cy="-63" r="1.6" fill="#FFFFFF"/>
<circle cx="3" cy="-63" r="1.6" fill="#FFFFFF"/>
""", c="orange", c2="pink", c3="cream")

prop("ant", 116, 72, """
<path d="M-8 -30L-22 -40L-32 -2H-38M-2 -28L-6 -2H-12M4 -30L16 -36L22 -2H28" stroke="{c--}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-4 -30L-14 -34L-18 -2H-24M2 -28L10 -28L10 -2H16" stroke="{c-}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-34" cy="-36" rx="21" ry="16" fill="{c}"/>
<path d="M-14 -40C-10 -26 -22 -20 -34 -20C-46 -20 -55 -27 -55 -36C-44 -26 -26 -26 -14 -40Z" fill="{c-}"/>
<ellipse cx="0" cy="-33" rx="13" ry="10" fill="{c}"/>
<path d="M18 -40C18 -54 32 -58 42 -52C50 -46 52 -36 46 -30C38 -24 18 -26 18 -40Z" fill="{c}"/>
<path d="M49 -38C49 -35 48 -32 46 -30C38 -24 20 -25 18 -38C26 -30 40 -30 49 -38Z" fill="{c-}"/>
<path d="M32 -54C32 -64 38 -68 46 -68M40 -52C44 -60 50 -62 56 -60" stroke="{c--}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-42" cy="-44" rx="8" ry="4" fill="{c+}" opacity=".7" transform="rotate(-24 -42 -44)"/>
<circle cx="38" cy="-43" r="4" fill="#2C2844"/><circle cx="39.4" cy="-44.4" r="1.4" fill="#FFFFFF"/>
<ellipse cx="32" cy="-34" rx="3.5" ry="2.3" fill="#F58CA5" opacity=".6"/>
""", c="#8E4B3F")

prop("ants-row", 300, 66, """
<g transform="translate(106 0)">
<path d="M-6 -18L-14 -2M0 -18V-2M6 -18L14 -2M22 -30L30 -38M26 -28L34 -32" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-10 -22C-10 -14 -16 -11 -22 -11C-30 -11 -34 -17 -34 -22C-34 -28 -28 -33 -22 -33C-16 -33 -10 -30 -10 -22C-6 -28 6 -28 10 -22C10 -32 18 -36 26 -32C32 -28 32 -18 24 -14C16 -11 10 -14 10 -20C6 -15 -6 -15 -10 -22Z" fill="{c}"/>
<path d="M-14 -36C-20 -56 0 -68 30 -62C28 -44 10 -32 -14 -36Z" fill="{c2}"/>
<path d="M-12 -37C0 -46 12 -52 24 -58" stroke="{c2-}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="23" cy="-25" r="2.4" fill="#2C2844"/><circle cx="23.8" cy="-25.8" r="0.8" fill="#FFFFFF"/>
</g>
<g transform="translate(30 0)">
<path d="M-6 -18L-10 -2M0 -18L4 -2M6 -18L16 -2M22 -30L30 -38M26 -28L34 -32" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-10 -22C-10 -14 -16 -11 -22 -11C-30 -11 -34 -17 -34 -22C-34 -28 -28 -33 -22 -33C-16 -33 -10 -30 -10 -22C-6 -28 6 -28 10 -22C10 -32 18 -36 26 -32C32 -28 32 -18 24 -14C16 -11 10 -14 10 -20C6 -15 -6 -15 -10 -22Z" fill="{c}"/>
<circle cx="23" cy="-25" r="2.4" fill="#2C2844"/><circle cx="23.8" cy="-25.8" r="0.8" fill="#FFFFFF"/>
</g>
<g transform="translate(-46 0)">
<path d="M-6 -18L-14 -2M0 -18V-2M6 -18L14 -2M22 -30L30 -38M26 -28L34 -32" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-10 -22C-10 -14 -16 -11 -22 -11C-30 -11 -34 -17 -34 -22C-34 -28 -28 -33 -22 -33C-16 -33 -10 -30 -10 -22C-6 -28 6 -28 10 -22C10 -32 18 -36 26 -32C32 -28 32 -18 24 -14C16 -11 10 -14 10 -20C6 -15 -6 -15 -10 -22Z" fill="{c}"/>
<path d="M-12 -36C-16 -48 -4 -56 4 -52C16 -54 20 -42 14 -36C6 -30 -6 -32 -12 -36Z" fill="#E8B777"/>
<circle cx="23" cy="-25" r="2.4" fill="#2C2844"/><circle cx="23.8" cy="-25.8" r="0.8" fill="#FFFFFF"/>
</g>
<g transform="translate(-116 0)">
<path d="M-6 -18L-10 -2M0 -18L4 -2M6 -18L16 -2M22 -30L30 -38M26 -28L34 -32" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-10 -22C-10 -14 -16 -11 -22 -11C-30 -11 -34 -17 -34 -22C-34 -28 -28 -33 -22 -33C-16 -33 -10 -30 -10 -22C-6 -28 6 -28 10 -22C10 -32 18 -36 26 -32C32 -28 32 -18 24 -14C16 -11 10 -14 10 -20C6 -15 -6 -15 -10 -22Z" fill="{c}"/>
<circle cx="23" cy="-25" r="2.4" fill="#2C2844"/><circle cx="23.8" cy="-25.8" r="0.8" fill="#FFFFFF"/>
</g>
""", c="#6B3E3A", c2="lime", desc="qator bo'lib yurayotgan chumolilar, barg va ushoq ko'targan")

prop("spider", 140, 92, """
<path d="M-20 -46C-30 -78 -46 -82 -52 -62L-62 -26M-22 -38C-38 -58 -48 -50 -46 -36L-52 -3M20 -46C30 -78 46 -82 52 -62L62 -26M22 -38C38 -58 48 -50 46 -36L52 -3" stroke="{c-}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-22 -30C-36 -40 -38 -30 -36 -20L-38 -3M22 -30C36 -40 38 -30 36 -20L38 -3M-24 -44C-42 -72 -60 -62 -62 -40L-67 -12M24 -44C42 -72 60 -62 62 -40L67 -12" stroke="{c}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="0" cy="-58" r="28" fill="{c}"/>
<path d="M14 -82C28 -74 32 -56 24 -42L10 -36C20 -50 22 -70 14 -82Z" fill="{c-}"/>
<path d="M-10 -74L0 -80L10 -74L0 -68ZM-8 -84L0 -86L8 -84L0 -81Z" fill="{c2}"/>
<ellipse cx="0" cy="-32" rx="27" ry="23" fill="{c}"/>
<path d="M27 -32C27 -18 14 -9 0 -9C-12 -9 -23 -16 -26 -27C-12 -14 16 -16 27 -32Z" fill="{c-}"/>
<circle cx="-9" cy="-35" r="8" fill="#FFFFFF"/>
<circle cx="9" cy="-35" r="8" fill="#FFFFFF"/>
<circle cx="-8" cy="-34" r="5" fill="#2C2844"/><circle cx="-6.2" cy="-35.8" r="1.7" fill="#FFFFFF"/>
<circle cx="10" cy="-34" r="5" fill="#2C2844"/><circle cx="11.8" cy="-35.8" r="1.7" fill="#FFFFFF"/>
<circle cx="-21" cy="-44" r="3" fill="#FFFFFF"/>
<circle cx="21" cy="-44" r="3" fill="#FFFFFF"/>
<circle cx="-21" cy="-44" r="1.6" fill="#2C2844"/>
<circle cx="21" cy="-44" r="1.6" fill="#2C2844"/>
<path d="M-6 -20C-3 -16 3 -16 6 -20" stroke="#2C2844" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-5 -18.500L-3 -13L-1 -17.300ZM5 -18.500L3 -13L1 -17.300Z" fill="#FFFFFF"/>
""", c="#5B4C80", c2="lilac")

prop("ladybug", 104, 76, """
<path d="M-24 -12L-30 -2M-4 -10L-6 -2M16 -12L20 -2M42 -44C44 -56 50 -58 50 -62M34 -46C32 -60 36 -64 34 -68" stroke="{c2}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="50" cy="-62" r="2.5" fill="{c2}"/>
<circle cx="34" cy="-68" r="2.5" fill="{c2}"/>
<path d="M18 -14C14 -40 30 -52 42 -46C54 -40 54 -18 42 -12C32 -8 22 -8 18 -14Z" fill="{c2}"/>
<path d="M-50 -12C-54 -46 -28 -70 -4 -70C20 -70 32 -46 28 -14C28 -9 24 -8 20 -8H-44C-48 -8 -50 -9 -50 -12Z" fill="{c}"/>
<path d="M28 -26C28 -22 28.500 -18 28 -14C28 -9 24 -8 20 -8H-44C-48 -8 -50 -9 -50 -12L-50 -26C-30 -18 10 -18 28 -26Z" fill="{c-}"/>
<path d="M-50 -30C-30 -46 0 -56 18 -58" stroke="{c2}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-22 -36a8 7 0 1 0 .1 0ZM4 -44a8 7 0 1 0 .1 0ZM-2 -26a6 5 0 1 0 .1 0ZM-38 -26a5 5 0 1 0 .1 0ZM-20 -64a7 5 0 1 0 .1 0Z" fill="{c2}"/>
<ellipse cx="-34" cy="-48" rx="7" ry="4" fill="{c++}" opacity=".6" transform="rotate(-48 -34 -48)"/>
<circle cx="42" cy="-32" r="7" fill="#FFFFFF"/>
<circle cx="43" cy="-32" r="4.6" fill="#2C2844"/><circle cx="44.6" cy="-33.6" r="1.6" fill="#FFFFFF"/>
<path d="M40 -20C43 -18 46 -19 48 -21" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="red", c2="black")

prop("fly", 104, 82, """
<path d="M-12 -14L-24 -12L-28 -2M0 -12L-4 -2M12 -14L20 -10L20 -2" stroke="{c--}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-24" cy="-54" rx="10" ry="28" fill="#C9DDEF" transform="rotate(-64 -24 -54)"/>
<ellipse cx="-14" cy="-58" rx="10" ry="27" fill="#E4F0FA" transform="rotate(-34 -14 -58)"/>
<path d="M-4 -44L-24 -72M-8 -44L-42 -61" stroke="#A9C0D8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M32 -44L34 -64M38 -44L46 -62" stroke="{c--}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-44 -26C-42 -42 -24 -46 -6 -46C14 -46 24 -36 24 -26C24 -14 8 -8 -8 -8C-26 -8 -44 -14 -44 -26Z" fill="{c}"/>
<path d="M24 -26C24 -14 8 -8 -8 -8C-26 -8 -44 -14 -44 -26C-28 -16 6 -14 24 -26Z" fill="{c-}"/>
<path d="M-30 -40C-26 -32 -26 -20 -30 -13M-16 -44C-12 -34 -12 -20 -16 -9" stroke="{c--}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M14 -34C14 -52 48 -54 50 -32C50 -18 38 -12 30 -12C20 -12 14 -20 14 -34Z" fill="{c}"/>
<ellipse cx="24" cy="-42" rx="12" ry="14" fill="{c2}"/>
<ellipse cx="43" cy="-40" rx="8" ry="13" fill="{c2-}"/>
<ellipse cx="20" cy="-47" rx="4" ry="5" fill="#FFFFFF" opacity=".7"/>
<ellipse cx="42" cy="-46" rx="2.5" ry="4" fill="#FFFFFF" opacity=".7"/>
<path d="M36 -18L44 -6" stroke="{c--}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="#5F6C8C", c2="red")

prop("mosquito", 140, 110, """
<path d="M4 -56L-22 -72L-40 -2M8 -54L-6 -30L-16 -2M14 -54L28 -34L24 -2M18 -56L46 -58L56 -2" stroke="{c--}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-22" cy="-80" rx="9" ry="34" fill="#D5E6F4" transform="rotate(-56 -22 -80)"/>
<ellipse cx="-8" cy="-83" rx="8" ry="28" fill="#E8F3FB" transform="rotate(-30 -8 -83)"/>
<path d="M2 -66C-20 -62 -48 -50 -68 -28C-64 -20 -58 -18 -52 -20C-32 -26 -8 -40 8 -50Z" fill="{c}"/>
<path d="M-14 -57L-7 -44M-28 -50L-20 -36M-42 -41L-34 -27" stroke="{c2}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="10" cy="-61" rx="16" ry="13" fill="{c}"/>
<path d="M26 -61C26 -53 19 -48 10 -48C2 -48 -5 -53 -6 -60C4 -52 18 -52 26 -61Z" fill="{c-}"/>
<path d="M42 -58L68 -26" stroke="{c--}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M38 -70C42 -84 52 -88 60 -86M36 -72C36 -86 42 -94 50 -96" stroke="{c}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="36" cy="-61" r="12" fill="{c}"/>
<circle cx="40" cy="-64" r="4.6" fill="#2C2844"/><circle cx="41.6" cy="-65.6" r="1.6" fill="#FFFFFF"/>
""", c="#6D6884", c2="#C9C6DC")

prop("worm", 124, 72, """
<path d="M-50 -11C-26 -8 -30 -48 -8 -48C14 -48 8 -12 30 -12C42 -12 46 -24 46 -46" stroke="{c}" stroke-width="19" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-50 -5C-30 -4 -22 -14 -18 -28C-14 -44 -4 -42 0 -30C6 -10 16 -4 32 -5C44 -6 50 -14 53 -28" stroke="{c-}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-39 -19L-34 -14M-30 -36L-22 -32M-12 -56L-10 -48M6 -47L0 -41M12 -28L6 -24" stroke="{c+}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="46" cy="-53" r="16" fill="{c}"/>
<circle cx="42" cy="-55" r="3.6" fill="#2C2844"/><circle cx="43.3" cy="-56.3" r="1.2" fill="#FFFFFF"/>
<circle cx="54" cy="-55" r="3.6" fill="#2C2844"/><circle cx="55.3" cy="-56.3" r="1.2" fill="#FFFFFF"/>
<path d="M46 -47C48 -44 51 -44 53 -47" stroke="#2C2844" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="37" cy="-48" rx="3.5" ry="2.3" fill="#F58CA5" opacity=".6"/>
""", c="#F0958F")

prop("caterpillar", 148, 78, """
<path d="M-58 -10V-3M-42 -10V-3M-30 -10V-3M-14 -10V-3M0 -10V-3M14 -10V-3" stroke="{c3}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M36 -58C32 -70 28 -72 24 -72M52 -58C56 -70 60 -72 64 -72" stroke="{c--}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="24" cy="-72" r="4" fill="{c3}"/>
<circle cx="64" cy="-72" r="4" fill="{c3}"/>
<circle cx="-52" cy="-22" r="18" fill="{c2}"/>
<circle cx="-32" cy="-26" r="19" fill="{c}"/>
<circle cx="-9" cy="-24" r="19" fill="{c2}"/>
<circle cx="15" cy="-24" r="19" fill="{c}"/>
<path d="M-70 -20C-64 -8 -44 -8 -40 -12C-30 -8 -20 -10 -18 -12C-8 -6 0 -8 4 -12C12 -8 24 -8 32 -16C32 -8 24 -5 15 -5C8 -5 4 -8 3 -10C-2 -4 -16 -3 -21 -10C-26 -4 -38 -5 -42 -9C-52 0 -70 -6 -70 -20Z" fill="#2C2844" opacity=".13"/>
<circle cx="44" cy="-36" r="26" fill="{c}"/>
<path d="M62 -54C74 -42 72 -22 58 -14C48 -8 34 -10 26 -17C48 -14 66 -30 62 -54Z" fill="{c-}"/>
<circle cx="37" cy="-40" r="4.4" fill="#2C2844"/><circle cx="38.5" cy="-41.5" r="1.5" fill="#FFFFFF"/>
<circle cx="55" cy="-40" r="4.4" fill="#2C2844"/><circle cx="56.5" cy="-41.5" r="1.5" fill="#FFFFFF"/>
<path d="M41 -28C44 -24 48 -24 51 -28" stroke="#2C2844" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="30" cy="-30" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
<ellipse cx="62" cy="-30" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
<ellipse cx="32" cy="-54" rx="6" ry="4" fill="{c++}" opacity=".8" transform="rotate(-40 32 -54)"/>
""", c="lime", c2="green", c3="coral")

prop("scorpion", 170, 124, """
<path d="M-22 -20L-36 -26L-44 -3M-6 -18L-16 -20L-22 -3M10 -18L6 -3M24 -20L30 -3" stroke="{c--}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-32 -30C-70 -34 -76 -84 -44 -98" stroke="{c}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-44 -98C-32 -103 -20 -101 -12 -93" stroke="{c}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-50 -45L-58 -36M-58 -61L-70 -59M-56 -79L-66 -85M-46 -104L-42 -93M-28 -106V-96" stroke="{c--}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-18 -100C-6 -104 4 -94 4 -84C6 -76 2 -70 -2 -66C-2 -76 -8 -80 -14 -84C-20 -88 -22 -96 -18 -100Z" fill="{c--}"/>
<path d="M34 -34C46 -44 52 -46 58 -52M34 -26C44 -22 50 -20 58 -22" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M52 -50C46 -66 58 -80 74 -80C68 -74 68 -70 68 -66C74 -70 80 -70 84 -66C82 -50 64 -40 52 -50ZM54 -18C52 -30 64 -38 78 -32C72 -30 70 -26 68 -24C74 -24 78 -20 80 -16C74 -6 58 -4 54 -18Z" fill="{c}"/>
<path d="M-44 -30C-42 -44 -20 -48 6 -48C30 -48 46 -42 46 -30C46 -18 28 -12 4 -12C-22 -12 -44 -18 -44 -30Z" fill="{c}"/>
<path d="M46 -30C46 -18 28 -12 4 -12C-22 -12 -44 -18 -44 -30C-28 -20 28 -18 46 -30Z" fill="{c-}"/>
<path d="M-26 -45C-22 -36 -22 -24 -26 -15M-10 -47C-6 -36 -6 -22 -10 -13M6 -48C10 -36 10 -22 6 -12" stroke="{c--}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="34" cy="-37" r="3.8" fill="#2C2844"/><circle cx="35.3" cy="-38.3" r="1.3" fill="#FFFFFF"/>
<ellipse cx="27" cy="-28" rx="3.5" ry="2.3" fill="#F58CA5" opacity=".6"/>
""", c="#D9824A")

prop("spider-web", 200, 200, """
<path d="M0 -100L0 -199M0 -100L70 -170M0 -100L99 -100M0 -100L70 -30M0 -100V-1M0 -100L-70 -30M0 -100L-99 -100M0 -100L-70 -170" stroke="{c}" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M0 -186C22 -168 42 -160 61 -161C60 -142 68 -122 86 -100C68 -78 60 -58 61 -39C42 -40 22 -32 0 -14C-22 -32 -42 -40 -61 -39C-60 -58 -68 -78 -86 -100C-68 -122 -60 -142 -61 -161C-42 -160 -22 -168 0 -186Z" stroke="{c}" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M0 -164C16 -150 30 -145 45 -145C45 -130 50 -116 64 -100C50 -84 45 -70 45 -55C30 -55 16 -50 0 -36C-16 -50 -30 -55 -45 -55C-45 -70 -50 -84 -64 -100C-50 -116 -45 -130 -45 -145C-30 -145 -16 -150 0 -164Z" stroke="{c}" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M0 -140C10 -132 20 -128 28 -128C28 -120 32 -110 40 -100C32 -90 28 -80 28 -72C20 -72 10 -68 0 -60C-10 -68 -20 -72 -28 -72C-28 -80 -32 -90 -40 -100C-32 -110 -28 -120 -28 -128C-20 -128 -10 -132 0 -140Z" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M0 -119L13 -113L19 -100L13 -87L0 -81L-13 -87L-19 -100L-13 -113Z" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="#B9BCD6", hold=(0, -200), desc="o'rgimchak to'ri")

# --- mayda sut emizuvchilar -------------------------------------------------------------------------------------

prop("squirrel", 122, 128, """
<path d="M-14 -8C-50 -4 -64 -34 -58 -66C-54 -102 -26 -130 -4 -116C14 -104 4 -82 -10 -84C-24 -84 -24 -60 -6 -42Z" fill="{c-}"/>
<path d="M-20 -14C-46 -16 -52 -44 -47 -68C-43 -92 -26 -112 -12 -108C-32 -96 -42 -54 -20 -14Z" fill="{c+}"/>
<path d="M-14 -4C-28 -30 -16 -60 6 -66L34 -58C42 -40 38 -14 28 -4Z" fill="{c}"/>
<path d="M20 -58C38 -50 38 -16 26 -4H12C22 -20 24 -42 20 -58Z" fill="{c2}"/>
<path d="M-22 -20C-22 -44 14 -46 16 -20C16 -10 12 -6 24 -6C32 -6 32 0 24 0H-8C-18 0 -22 -10 -22 -20Z" fill="{c}"/>
<path d="M16 -20C16 -10 12 -6 24 -6C32 -6 32 0 24 0H-8C-14 0 -18 -4 -20 -9C-4 -4 8 -10 8 -28C8 -32 7 -34 6 -36C12 -33 16 -28 16 -20Z" fill="{c-}"/>
<path d="M8 -88C2 -104 6 -112 10 -116C20 -110 26 -102 26 -94ZM30 -92C28 -106 34 -112 38 -114C44 -106 44 -98 42 -90Z" fill="{c}"/>
<path d="M4 -72C2 -92 18 -100 34 -98C50 -94 60 -80 61 -72C60 -60 44 -56 30 -56C14 -56 6 -60 4 -72Z" fill="{c}"/>
<path d="M61 -72C60 -60 44 -56 30 -56C26 -56 23 -56 20 -57C28 -72 46 -78 60 -75Z" fill="{c2}"/>
<circle cx="60" cy="-74" r="3.500" fill="#2C2844"/>
<circle cx="38" cy="-80" r="4.2" fill="#2C2844"/><circle cx="39.5" cy="-81.5" r="1.4" fill="#FFFFFF"/>
<ellipse cx="32" cy="-68" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
<path d="M37 -40C35 -26 42 -20 48 -18C54 -21 60 -28 57 -41Z" fill="#E0A862"/>
<path d="M34 -40C34 -50 60 -52 60 -41C56 -38 40 -37 34 -40ZM45 -48L46 -55H49V-48Z" fill="#7A4D33"/>
<path d="M12 -44C20 -36 28 -32 38 -33" stroke="{c-}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="#C9743F", c2="cream")

prop("hedgehog", 128, 82, """
<path d="M-24 -8V-4H-18M22 -8V-4H28" stroke="{c2-}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-50 -6L-60 -14L-50 -18L-62 -30L-50 -32L-58 -46L-46 -45L-48 -60L-36 -56L-34 -71L-23 -64L-16 -78L-7 -68L4 -80L11 -68L23 -76L26 -62L38 -66L36 -50C44 -30 30 -6 10 -6Z" fill="{c}"/>
<path d="M-50 -6L-60 -14L-50 -18L-56 -24C-36 -14 0 -14 26 -26L10 -6Z" fill="{c-}"/>
<path d="M-34 -40L-28 -32M-20 -54L-14 -45M-4 -58L0 -48M-36 -24L-28 -18M-18 -34L-12 -26M-2 -34L2 -26M12 -60L14 -51" stroke="{c+}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M18 -52C30 -58 42 -48 48 -36C54 -32 62 -30 62 -26C62 -20 52 -16 44 -12C34 -6 10 -4 -34 -5C-30 -14 -10 -14 4 -16C14 -26 8 -46 18 -52Z" fill="{c2}"/>
<path d="M62 -26C62 -20 52 -16 44 -12C34 -6 10 -4 -34 -5L-32 -8C0 -8 34 -12 62 -26Z" fill="{c2-}"/>
<circle cx="60" cy="-29" r="4" fill="#2C2844"/>
<path d="M14 -44C8 -50 14 -60 22 -57C28 -54 26 -46 22 -42Z" fill="{c2-}"/>
<circle cx="39" cy="-37" r="4" fill="#2C2844"/><circle cx="40.4" cy="-38.4" r="1.4" fill="#FFFFFF"/>
<ellipse cx="32" cy="-26" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
<path d="M54 -19C50 -17 46 -18 44 -21" stroke="#2C2844" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="#7A5B4A", c2="#F0CFA8")

prop("bat-animal", 204, 104, """
<path d="M-14 -60C-34 -92 -66 -100 -101 -88C-92 -72 -90 -54 -92 -36C-80 -46 -68 -46 -60 -30C-50 -42 -36 -40 -30 -22L-10 -28ZM14 -60C34 -92 66 -100 101 -88C92 -72 90 -54 92 -36C80 -46 68 -46 60 -30C50 -42 36 -40 30 -22L10 -28Z" fill="{c}"/>
<path d="M-16 -54C-36 -82 -62 -92 -90 -83C-84 -70 -82 -60 -83 -48C-74 -52 -64 -50 -58 -40C-48 -48 -36 -46 -28 -34L-14 -36ZM16 -54C36 -82 62 -92 90 -83C84 -70 82 -60 83 -48C74 -52 64 -50 58 -40C48 -48 36 -46 28 -34L14 -36Z" fill="{c2}"/>
<path d="M-16 -54L-58 -36M-16 -56L-86 -84M16 -54L58 -36M16 -56L86 -84" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-7 -8V-2M7 -8V-2" stroke="{c-}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-24 -72L-26 -103L-6 -86ZM24 -72L26 -103L6 -86Z" fill="{c}"/>
<path d="M-20 -80L-21 -94L-11 -85ZM20 -80L21 -94L11 -85Z" fill="#F59CBB"/>
<path d="M-27 -58C-27 -80 -14 -88 0 -88C14 -88 27 -80 27 -58C27 -46 20 -40 20 -28C20 -14 10 -6 0 -6C-10 -6 -20 -14 -20 -28C-20 -40 -27 -46 -27 -58Z" fill="{c}"/>
<path d="M16 -84C24 -78 27 -70 27 -58C27 -46 20 -40 20 -28C20 -14 10 -6 0 -6C12 -20 12 -30 14 -42C18 -52 20 -70 16 -84Z" fill="{c-}"/>
<ellipse cx="0" cy="-24" rx="11" ry="13" fill="{c2}"/>
<circle cx="-10" cy="-62" r="4.6" fill="#2C2844"/><circle cx="-8.4" cy="-63.6" r="1.6" fill="#FFFFFF"/>
<circle cx="10" cy="-62" r="4.6" fill="#2C2844"/><circle cx="11.6" cy="-63.6" r="1.6" fill="#FFFFFF"/>
<path d="M-6 -50C-3 -46 3 -46 6 -50" stroke="#2C2844" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-5 -48.500L-3 -42L-1 -47ZM5 -48.500L3 -42L1 -47Z" fill="#FFFFFF"/>
<ellipse cx="-18" cy="-53" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
<ellipse cx="18" cy="-53" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
""", c="#5A4E7C", c2="#8C7BB5", desc="ko'rshapalak")

prop("kangaroo", 200, 254, """
<path d="M-26 -78C-44 -40 -72 -20 -96 -14C-102 -8 -98 0 -88 0C-54 0 -20 -14 0 -40Z" fill="{c-}"/>
<path d="M8 -40C4 -26 10 -14 18 -8H44" stroke="{c-}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-46 -62C-46 -100 -8 -126 10 -156C18 -170 20 -182 24 -194L60 -184C58 -158 62 -132 54 -100C48 -70 34 -42 6 -34C-20 -28 -46 -38 -46 -62Z" fill="{c}"/>
<path d="M44 -178C58 -160 62 -132 54 -100C48 -72 36 -46 14 -36C22 -60 24 -84 34 -108C42 -130 42 -156 44 -178Z" fill="{c2}"/>
<path d="M30 -94C26 -112 34 -120 40 -117C46 -122 56 -120 58 -110C64 -108 68 -104 68 -100C66 -94 56 -92 50 -90Z" fill="{c-}"/>
<circle cx="54" cy="-107" r="2.8" fill="#2C2844"/><circle cx="55" cy="-108" r="1" fill="#FFFFFF"/>
<path d="M20 -88C32 -96 50 -96 56 -92C52 -66 38 -46 16 -40C14 -58 14 -76 20 -88Z" fill="{c2-}"/>
<path d="M-48 -54C-50 -84 6 -88 10 -52C12 -36 -4 -30 -6 -14H30C44 -14 44 0 30 0H-14C-28 0 -24 -14 -26 -24C-38 -30 -47 -40 -48 -54Z" fill="{c}"/>
<path d="M10 -52C12 -36 -4 -30 -6 -14H30C44 -14 44 0 30 0H-14C-26 0 -25 -10 -26 -20C-14 -24 2 -36 0 -58C-1 -66 -4 -70 -8 -74C2 -70 9 -62 10 -52Z" fill="{c-}"/>
<path d="M36 -154C44 -138 54 -130 68 -134" stroke="{c-}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M20 -204C4 -226 8 -246 14 -253C28 -244 34 -226 34 -212ZM38 -212C32 -232 38 -248 46 -253C56 -240 54 -222 50 -210Z" fill="{c}"/>
<path d="M22 -210C12 -226 14 -238 16 -243C24 -234 28 -222 29 -212Z" fill="#F59CBB" opacity=".8"/>
<path d="M20 -194C16 -216 34 -226 52 -222C70 -218 86 -206 90 -196C92 -184 78 -180 62 -180C42 -178 24 -180 20 -194Z" fill="{c}"/>
<path d="M90 -196C92 -184 78 -180 62 -180C54 -180 48 -180 42 -181C54 -196 74 -202 90 -196Z" fill="{c2}"/>
<circle cx="88" cy="-197" r="4" fill="#2C2844"/>
<circle cx="60" cy="-206" r="4.6" fill="#2C2844"/><circle cx="61.6" cy="-207.6" r="1.6" fill="#FFFFFF"/>
<ellipse cx="52" cy="-194" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
""", shadow=1, c="#C98B5E", c2="#F3DCC0")

prop("seal", 208, 130, """
<path d="M-66 -8C-78 -26 -92 -32 -104 -30C-98 -20 -98 -12 -104 0C-88 0 -74 -2 -60 -6Z" fill="{c-}"/>
<path d="M-74 -10C-44 -24 -8 -40 8 -70C16 -88 20 -116 46 -122C70 -126 88 -112 86 -92C84 -80 76 -76 72 -64C70 -42 70 -18 52 -6C30 4 -50 0 -74 -10Z" fill="{c}"/>
<path d="M80 -80C75 -74 74 -72 72 -64C70 -42 70 -18 52 -6C40 0 10 0 -20 -2C30 -10 46 -40 52 -72C62 -70 72 -74 80 -80Z" fill="{c2}"/>
<path d="M22 -40C40 -36 66 -18 84 -4C86 0 84 0 80 0H52C34 0 18 -14 16 -30Z" fill="{c-}"/>
<ellipse cx="78" cy="-92" rx="15" ry="11" fill="{c2}"/>
<ellipse cx="86" cy="-99" rx="5" ry="3.500" fill="#2C2844"/>
<path d="M84 -89C80 -84 74 -85 71 -88" stroke="#2C2844" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M74 -93L58 -90M74 -90L60 -84M90 -92L103 -92M90 -89L102 -85" stroke="{c--}" stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="63" cy="-104" r="5" fill="#2C2844"/><circle cx="64.8" cy="-105.8" r="1.7" fill="#FFFFFF"/>
<ellipse cx="57" cy="-92" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
<ellipse cx="28" cy="-90" rx="5" ry="13" fill="{c+}" opacity=".6" transform="rotate(26 28 -90)"/>
<path d="M-20 -30a5 4 0 1 0 .1 0ZM-6 -42a4 3 0 1 0 .1 0ZM-36 -20a4 3 0 1 0 .1 0Z" fill="{c-}"/>
""", c="#8C9CC0", c2="#D7DFF0")

prop("hamster", 96, 88, """
<path d="M-36 -66C-42 -84 -24 -90 -16 -78ZM36 -66C42 -84 24 -90 16 -78Z" fill="{c}"/>
<path d="M-32 -70C-35 -80 -26 -83 -21 -76ZM32 -70C35 -80 26 -83 21 -76Z" fill="#F59CBB"/>
<path d="M-42 -34C-46 -64 -28 -82 0 -82C28 -82 46 -64 42 -34C40 -12 24 -4 0 -4C-24 -4 -40 -12 -42 -34Z" fill="{c}"/>
<path d="M22 -78C40 -70 45 -54 42 -34C40 -12 24 -4 0 -4C26 -14 36 -50 22 -78Z" fill="{c-}"/>
<path d="M-30 -32C-34 -50 -14 -58 0 -46C14 -58 34 -50 30 -32C32 -14 16 -6 0 -6C-16 -6 -32 -14 -30 -32Z" fill="{c2}"/>
<path d="M-5 -80H5L3 -50H-3Z" fill="{c2}"/>
<circle cx="-17" cy="-56" r="5" fill="#2C2844"/><circle cx="-15.2" cy="-57.8" r="1.7" fill="#FFFFFF"/>
<circle cx="17" cy="-56" r="5" fill="#2C2844"/><circle cx="18.8" cy="-57.8" r="1.7" fill="#FFFFFF"/>
<ellipse cx="0" cy="-49" rx="3.500" ry="2.500" fill="#D65B7A"/>
<path d="M-5 -43C-3 -40 0 -41 0 -45C0 -41 3 -40 5 -43" stroke="#2C2844" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-26" cy="-44" rx="5.5" ry="3.6" fill="#F58CA5" opacity=".6"/>
<ellipse cx="26" cy="-44" rx="5.5" ry="3.6" fill="#F58CA5" opacity=".6"/>
<path d="M-6 -32C-8 -22 -4 -14 0 -12C4 -14 8 -22 6 -32C4 -36 -4 -36 -6 -32Z" fill="#E8C873"/>
<path d="M-2 -32V-17M2 -32V-17" stroke="#B9925A" stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-20 -26L-9 -23M20 -26L9 -23" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-24 -5C-24 -9 -10 -9 -8 -4C-8 0 -24 0 -24 -5ZM24 -5C24 -9 10 -9 8 -4C8 0 24 0 24 -5Z" fill="#F59CBB"/>
""", c="#E8A960", c2="#FFF6E8")

prop("mole", 150, 96, """
<path d="M-36 -20C-42 -66 -26 -94 0 -94C26 -94 42 -66 36 -20Z" fill="{c}"/>
<path d="M14 -90C34 -78 40 -52 36 -20H18C26 -46 26 -72 14 -90Z" fill="{c-}"/>
<path d="M-20 -36C-20 -52 20 -52 20 -36V-16H-20Z" fill="{c+}"/>
<circle cx="-14" cy="-66" r="3" fill="#2C2844"/><circle cx="-12.9" cy="-67" r="1" fill="#FFFFFF"/>
<circle cx="14" cy="-66" r="3" fill="#2C2844"/><circle cx="15.1" cy="-67" r="1" fill="#FFFFFF"/>
<path d="M-11 -58C-8 -64 8 -64 11 -58C10 -50 5 -47 0 -47C-5 -47 -10 -50 -11 -58Z" fill="{c2}"/>
<ellipse cx="-3" cy="-59" rx="4" ry="2.500" fill="#FFFFFF" opacity=".6"/>
<path d="M-14 -54L-28 -57M-14 -51L-27 -49M14 -54L28 -57M14 -51L27 -49" stroke="{c--}" stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-22" cy="-61" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
<ellipse cx="22" cy="-61" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
<path d="M-74 0C-70 -14 -58 -14 -50 -22C-42 -30 -30 -28 -20 -24C-8 -28 10 -28 22 -24C34 -30 46 -28 52 -20C62 -14 70 -14 74 0Z" fill="#8A5F45"/>
<path d="M74 0C70 -14 62 -14 52 -20C48 -25 42 -27 36 -27C44 -16 40 -6 20 -2L10 0Z" fill="#6E4836"/>
<path d="M-46 -14a4 3 0 1 0 .1 0ZM-6 -16a5 3 0 1 0 .1 0ZM24 -12a4 3 0 1 0 .1 0ZM-24 -8a3 2 0 1 0 .1 0ZM50 -10a3 2 0 1 0 .1 0Z" fill="#A87A5A"/>
<path d="M-50 -28C-50 -40 -28 -40 -26 -28L-28 -16L-32 -22L-35 -14L-39 -22L-43 -15L-45 -23ZM50 -28C50 -40 28 -40 26 -28L28 -16L32 -22L35 -14L39 -22L43 -15L45 -23Z" fill="{c2}"/>
""", c="#6B5F7E", c2="#F5A9B8", desc="tuproq uyumidan chiqqan ko'rsichqon")

prop("beaver", 164, 134, """
<path d="M-24 -20C-40 -40 -66 -44 -78 -30C-86 -16 -72 0 -52 0H-20Z" fill="#5E4540"/>
<path d="M-72 -28L-50 -4M-60 -36L-36 -8M-46 -38L-28 -20M-76 -16L-52 -36M-64 -6L-38 -34M-44 -3L-28 -26" stroke="#846560" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-34 -30C-36 -66 -10 -84 16 -82C42 -80 56 -56 54 -30C52 -8 40 -2 10 -2C-20 -2 -34 -10 -34 -30Z" fill="{c}"/>
<path d="M14 -62C40 -66 50 -46 48 -28C46 -10 36 -4 20 -4C2 -4 -4 -16 -2 -34C0 -50 4 -58 14 -62Z" fill="{c2}"/>
<path d="M-30 -18C-28 -40 6 -38 8 -16C8 -6 0 0 -10 0H-18C-26 0 -32 -8 -30 -18Z" fill="{c-}"/>
<path d="M-20 -5C-18 -10 6 -10 10 -5C12 0 8 0 4 0H-16C-20 0 -22 -2 -20 -5ZM30 -5C32 -10 52 -10 56 -5C58 0 54 0 50 0H34C30 0 28 -2 30 -5Z" fill="#5E4540"/>
<circle cx="-4" cy="-120" r="10" fill="{c-}"/>
<circle cx="40" cy="-122" r="10" fill="{c-}"/>
<path d="M-18 -96C-18 -120 0 -132 20 -132C42 -132 58 -118 58 -96C60 -76 42 -66 22 -66C0 -66 -20 -76 -18 -96Z" fill="{c}"/>
<path d="M42 -126C54 -120 58 -108 58 -96C60 -76 42 -66 22 -66C46 -76 52 -100 42 -126Z" fill="{c-}"/>
<path d="M15 -80H32V-66C32 -63 30 -62 28 -62H26L23.500 -64L21 -62H19C17 -62 15 -63 15 -66Z" fill="#FFFFFF"/>
<path d="M23.500 -78V-65" stroke="#CFC8DA" stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M4 -88C4 -98 16 -100 24 -98C32 -100 44 -98 44 -88C44 -78 32 -76 24 -80C16 -76 4 -78 4 -88Z" fill="{c2}"/>
<ellipse cx="24" cy="-98" rx="8" ry="5.500" fill="#2C2844"/>
<circle cx="6" cy="-106" r="4.6" fill="#2C2844"/><circle cx="7.6" cy="-107.6" r="1.6" fill="#FFFFFF"/>
<circle cx="41" cy="-106" r="4.6" fill="#2C2844"/><circle cx="42.6" cy="-107.6" r="1.6" fill="#FFFFFF"/>
<ellipse cx="-4" cy="-94" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
<ellipse cx="51" cy="-94" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
<path d="M-4 -52C4 -40 14 -38 24 -42M52 -50C48 -42 42 -40 36 -42" stroke="{c-}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="#A06A48", c2="#D9AE82")

prop("otter", 104, 168, """
<path d="M20 -24C40 -30 52 -18 50 -6C48 2 36 0 30 -4C26 -8 16 -4 10 -4Z" fill="{c-}"/>
<path d="M-28 -36C-30 -70 -26 -90 -20 -108H20C26 -90 30 -70 28 -36C28 -14 18 -4 0 -4C-18 -4 -28 -14 -28 -36Z" fill="{c}"/>
<path d="M20 -108C26 -90 30 -70 28 -36C28 -14 18 -4 0 -4C18 -20 18 -76 12 -108Z" fill="{c-}"/>
<path d="M-14 -100C-20 -70 -20 -50 -18 -34C-16 -16 -8 -10 0 -10C8 -10 16 -16 18 -34C20 -50 20 -70 14 -100Z" fill="{c2}"/>
<path d="M-30 -5C-28 -11 -8 -11 -6 -4C-6 0 -10 0 -12 0H-26C-30 0 -32 -2 -30 -5ZM30 -5C28 -11 8 -11 6 -4C6 0 10 0 12 0H26C30 0 32 -2 30 -5Z" fill="{c--}"/>
<circle cx="-28" cy="-150" r="8" fill="{c-}"/>
<circle cx="28" cy="-150" r="8" fill="{c-}"/>
<path d="M-34 -130C-34 -154 -18 -167 0 -167C18 -167 34 -154 34 -130C34 -112 18 -102 0 -102C-18 -102 -34 -112 -34 -130Z" fill="{c}"/>
<path d="M18 -162C30 -154 34 -144 34 -130C34 -112 18 -102 0 -102C22 -112 28 -138 18 -162Z" fill="{c-}"/>
<path d="M-20 -120C-20 -132 -8 -134 0 -130C8 -134 20 -132 20 -120C20 -108 10 -104 0 -104C-10 -104 -20 -108 -20 -120Z" fill="{c2}"/>
<ellipse cx="0" cy="-128" rx="6.500" ry="4.500" fill="#2C2844"/>
<path d="M-7 -118C-4 -114 0 -115 0 -121C0 -115 4 -114 7 -118" stroke="#2C2844" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-16 -121L-38 -125M-16 -117L-37 -115M16 -121L38 -125M16 -117L37 -115" stroke="{c--}" stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="-16" cy="-138" r="4.6" fill="#2C2844"/><circle cx="-14.4" cy="-139.6" r="1.6" fill="#FFFFFF"/>
<circle cx="16" cy="-138" r="4.6" fill="#2C2844"/><circle cx="17.6" cy="-139.6" r="1.6" fill="#FFFFFF"/>
<ellipse cx="-24" cy="-127" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
<ellipse cx="24" cy="-127" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
<path d="M-13 -66C-14 -78 14 -78 13 -66C12 -56 4 -52 0 -52C-4 -52 -12 -56 -13 -66Z" fill="#F2C4B0"/>
<path d="M0 -56V-72M-3 -56L-8 -70M3 -56L8 -70" stroke="#D99A86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-24 -90C-28 -76 -22 -66 -13 -64M24 -90C28 -76 22 -66 13 -64" stroke="{c}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="#8A6350", c2="#E8CDB2")

prop("sloth-hanging", 250, 168, """
<path d="M-124 -152C-80 -158 -20 -146 40 -152C80 -156 104 -152 124 -156V-140C100 -138 80 -140 40 -136C-20 -130 -80 -142 -124 -136Z" fill="#8A5F43"/>
<path d="M124 -144V-140C100 -138 80 -140 40 -136C-20 -130 -80 -142 -124 -136V-141C-80 -146 -20 -136 40 -142C80 -146 100 -142 124 -144Z" fill="#6E4836"/>
<path d="M-96 -152C-104 -170 -84 -170 -78 -164C-76 -156 -86 -150 -96 -152ZM96 -152C92 -168 110 -170 118 -164C118 -154 106 -148 96 -152Z" fill="#46AB79"/>
<path d="M-34 -44C-46 -76 -42 -108 -38 -138M22 -50C14 -80 14 -110 18 -138" stroke="{c-}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-88 -72C-100 -30 -60 -4 -14 -6C36 -8 70 -34 66 -70C40 -54 -40 -48 -60 -78C-70 -88 -84 -86 -88 -72Z" fill="{c}"/>
<path d="M66 -70C70 -34 36 -8 -14 -6C-60 -4 -98 -28 -90 -66C-80 -36 -40 -22 -4 -24C32 -26 58 -44 66 -70Z" fill="{c-}"/>
<path d="M-74 -68C-84 -92 -80 -116 -74 -140M52 -66C62 -90 58 -114 54 -140" stroke="{c}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-81 -152V-140M-74 -154V-140M-67 -152V-140M47 -152V-140M54 -154V-140M61 -152V-140" stroke="#FFF1D6" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="82" cy="-62" r="32" fill="{c}"/>
<path d="M100 -88C116 -78 118 -52 104 -38C94 -28 76 -28 64 -36C98 -38 108 -64 100 -88Z" fill="{c-}"/>
<ellipse cx="82" cy="-58" rx="25" ry="22" fill="{c2}"/>
<path d="M60 -66C62 -76 76 -74 78 -62C76 -52 66 -50 58 -54ZM104 -66C102 -76 88 -74 86 -62C88 -52 98 -50 106 -54Z" fill="{c--}"/>
<circle cx="70" cy="-63" r="4.2" fill="#2C2844"/><circle cx="71.5" cy="-64.5" r="1.4" fill="#FFFFFF"/>
<circle cx="94" cy="-63" r="4.2" fill="#2C2844"/><circle cx="95.5" cy="-64.5" r="1.4" fill="#FFFFFF"/>
<ellipse cx="82" cy="-54" rx="5" ry="3.500" fill="#2C2844"/>
<path d="M73 -47C78 -42 86 -42 91 -47" stroke="#2C2844" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="64" cy="-47" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
<ellipse cx="100" cy="-47" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
""", hold=(0, -146), c="#A98D74", c2="#EBD8BE", desc="shoxga osilgan yalqov; shox ham chizilgan")

prop("monkey-hanging", 150, 220, """
<path d="M-72 -212C-30 -218 30 -210 74 -216V-201C30 -196 -30 -202 -72 -198Z" fill="#8A5F43"/>
<path d="M74 -205V-201C30 -196 -30 -202 -72 -198V-202C-30 -206 30 -200 74 -205Z" fill="#6E4836"/>
<path d="M-54 -200C-66 -190 -64 -178 -56 -172C-46 -178 -44 -192 -54 -200Z" fill="#46AB79"/>
<path d="M12 -56C34 -44 50 -60 44 -76C40 -86 28 -82 31 -73" stroke="{c-}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M4 -56C16 -40 10 -28 18 -12" stroke="{c-}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M14 -108C30 -134 22 -168 14 -200" stroke="{c}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-20 -110C-26 -80 -24 -54 0 -52C24 -52 30 -84 22 -114Z" fill="{c}"/>
<path d="M22 -114C30 -84 24 -52 0 -52C-6 -52 -10 -54 -13 -57C10 -58 16 -88 12 -112Z" fill="{c-}"/>
<ellipse cx="-3" cy="-78" rx="11" ry="17" fill="{c2}"/>
<path d="M-10 -58C-20 -40 -14 -28 -24 -12M-16 -104C-34 -96 -42 -84 -52 -92" stroke="{c}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-31 -8a6 5 0 1 0 14 0ZM11 -8a6 5 0 1 0 14 0Z" fill="{c2}"/>
<circle cx="-56" cy="-96" r="7" fill="{c2}"/>
<path d="M5 -204C5 -213 22 -214 23 -205C22 -198 7 -197 5 -204Z" fill="{c2}"/>
<circle cx="-36" cy="-140" r="11" fill="{c}"/>
<circle cx="24" cy="-140" r="11" fill="{c-}"/>
<circle cx="-36" cy="-140" r="6" fill="{c2}"/>
<circle cx="24" cy="-140" r="6" fill="{c2-}"/>
<circle cx="-6" cy="-140" r="29" fill="{c}"/>
<path d="M-28 -140C-32 -156 -14 -160 -6 -150C2 -160 20 -156 16 -140C20 -126 8 -116 -6 -116C-20 -116 -32 -126 -28 -140Z" fill="{c2}"/>
<circle cx="-16" cy="-143" r="4.6" fill="#2C2844"/><circle cx="-14.4" cy="-144.6" r="1.6" fill="#FFFFFF"/>
<circle cx="4" cy="-143" r="4.6" fill="#2C2844"/><circle cx="5.6" cy="-144.6" r="1.6" fill="#FFFFFF"/>
<circle cx="-8" cy="-134" r="1.500" fill="{c--}"/>
<circle cx="-4" cy="-134" r="1.500" fill="{c--}"/>
<path d="M-14 -128C-10 -126 -2 -126 2 -128C0 -119 -12 -119 -14 -128Z" fill="#B9505F"/>
<ellipse cx="-24" cy="-133" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
<ellipse cx="12" cy="-133" rx="4" ry="2.6" fill="#F58CA5" opacity=".6"/>
""", hold=(12, -206), c="#9A6A49", c2="#F0CFA8", desc="shoxga osilgan maymun; shox ham chizilgan")

# --- uy hayvonlari va bolalari ----------------------------------------------------------------------------------

prop("cat-sleeping", 166, 82, """
<path d="M-78 -26C-80 -58 -40 -74 -4 -72C40 -70 72 -50 74 -24C74 -8 58 0 36 0H-44C-66 0 -77 -8 -78 -26Z" fill="{c}"/>
<path d="M74 -24C74 -8 58 0 36 0H-44C-66 0 -77 -8 -78 -26C-64 -22 -30 -22 0 -22C40 -22 62 -22 74 -24Z" fill="{c-}"/>
<path d="M-34 -67C-38 -58 -38 -52 -36 -46M-16 -71C-20 -61 -20 -54 -18 -48M3 -71C0 -62 0 -56 1 -51" stroke="{c--}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-70 -26C-68 -8 -40 -8 0 -9" stroke="{c}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-8 -9H0" stroke="{c2}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M14 -52C2 -44 2 -14 16 -4H40V-52Z" fill="{c--}"/>
<path d="M20 -46L18 -70L38 -58ZM68 -48L72 -70L54 -58Z" fill="{c}"/>
<path d="M23 -52L22 -64L32 -58ZM65 -52L68 -64L58 -58Z" fill="#F59CBB"/>
<path d="M12 -30C12 -50 28 -58 46 -58C64 -58 78 -48 78 -30C78 -12 62 -5 45 -5C28 -5 12 -12 12 -30Z" fill="{c}"/>
<path d="M68 -52C75 -46 78 -39 78 -30C78 -12 62 -5 45 -5C62 -14 72 -30 68 -52Z" fill="{c-}"/>
<ellipse cx="45" cy="-18" rx="14" ry="9" fill="{c2}"/>
<path d="M45 -56V-49M37 -55V-50M53 -55V-50" stroke="{c--}" stroke-width="3.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M26 -31C29 -27 35 -27 38 -31M52 -31C55 -27 61 -27 64 -31" stroke="#2C2844" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M41 -24H49L45 -20Z" fill="#E07A8C"/>
<path d="M40 -17C42 -15 45 -16 45 -20C45 -16 48 -15 50 -17" stroke="#2C2844" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="26" cy="-22" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
<ellipse cx="65" cy="-22" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
""", c="#F2A65A", c2="#FFF1D6")

prop("dog-sleeping", 210, 92, """
<path d="M-86 -14C-100 -14 -102 -28 -96 -36" stroke="{c-}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-92 -26C-94 -58 -58 -72 -20 -68C16 -66 44 -52 50 -26C52 -8 40 0 20 0H-66C-84 0 -92 -10 -92 -26Z" fill="{c}"/>
<path d="M50 -26C52 -8 40 0 20 0H-66C-84 0 -92 -10 -92 -26C-80 -10 -50 -12 -20 -12C20 -12 40 -16 50 -26Z" fill="{c-}"/>
<path d="M-84 -22C-84 -52 -38 -54 -36 -24C-36 -16 -40 -12 -28 -12C-18 -12 -18 0 -28 0H-64C-78 0 -84 -8 -84 -22Z" fill="{c-}"/>
<path d="M22 -8H88" stroke="{c}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M82 -8V-4M87 -9V-4" stroke="{c-}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M22 -42C20 -66 38 -80 58 -76C76 -72 82 -58 88 -48C100 -44 106 -36 102 -26C96 -14 74 -14 58 -15C36 -16 24 -26 22 -42Z" fill="{c}"/>
<path d="M88 -48C100 -44 106 -36 102 -26C96 -14 74 -14 58 -15C56 -28 66 -44 88 -48Z" fill="{c2}"/>
<path d="M103 -28C96 -14 74 -14 58 -15C56 -18 57 -21 58 -23C72 -18 92 -20 103 -28Z" fill="#E2D8D0"/>
<path d="M34 -72C18 -74 10 -56 12 -36C14 -22 28 -20 36 -30C44 -42 48 -62 34 -72Z" fill="{c--}"/>
<ellipse cx="99" cy="-43" rx="6.500" ry="5" fill="#2C2844"/>
<path d="M62 -50C66 -46 72 -47 75 -51" stroke="#2C2844" stroke-width="2.800" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M98 -31C92 -26 84 -26 78 -29" stroke="#2C2844" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="66" cy="-38" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
<path d="M-70 -52C-54 -62 -36 -64 -20 -62" stroke="{c+}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="#D9A066", c2="#FFF6E8")

prop("puppy", 112, 114, """
<path d="M26 -12C44 -10 52 -24 46 -36" stroke="{c-}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-28 -6C-34 -36 -20 -56 0 -56C20 -56 34 -36 28 -6C26 0 -26 0 -28 -6Z" fill="{c}"/>
<path d="M14 -52C32 -42 32 -20 28 -6C26 0 10 0 0 0C16 -14 18 -36 14 -52Z" fill="{c-}"/>
<path d="M-14 -44C-16 -24 -10 -14 0 -14C10 -14 16 -24 14 -44Z" fill="{c2}"/>
<path d="M-34 -6C-34 -14 -16 -14 -16 -4C-16 0 -20 0 -24 0H-28C-32 0 -34 -2 -34 -6ZM34 -6C34 -14 16 -14 16 -4C16 0 20 0 24 0H28C32 0 34 -2 34 -6Z" fill="{c-}"/>
<rect x="-17" y="-32" width="15" height="32" rx="7" fill="{c}"/>
<rect x="2" y="-32" width="15" height="32" rx="7" fill="{c}"/>
<path d="M-17 -7a7.500 6 0 0 1 15 0V-5C-2 -1 -5 0 -9.500 0C-14 0 -17 -1 -17 -5ZM2 -7a7.500 6 0 0 1 15 0V-5C17 -1 14 0 9.500 0C5 0 2 -1 2 -5Z" fill="{c2}"/>
<path d="M-17 -50C-6 -44 6 -44 17 -50" stroke="{c3}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="0" cy="-40" r="5.500" fill="#F2B632"/>
<path d="M-38 -78C-38 -102 -20 -113 0 -113C20 -113 38 -102 38 -78C38 -58 20 -48 0 -48C-20 -48 -38 -58 -38 -78Z" fill="{c}"/>
<path d="M-5 -113H5C4 -96 8 -84 18 -74C22 -60 12 -50 0 -50C-12 -50 -22 -60 -18 -74C-8 -84 -4 -96 -5 -113Z" fill="{c2}"/>
<path d="M-26 -106C-46 -110 -56 -88 -50 -66C-46 -54 -36 -56 -33 -68C-30 -84 -20 -94 -26 -106ZM26 -106C46 -110 56 -88 50 -66C46 -54 36 -56 33 -68C30 -84 20 -94 26 -106Z" fill="{c--}"/>
<circle cx="-17" cy="-82" r="5.5" fill="#2C2844"/><circle cx="-15.1" cy="-83.9" r="1.9" fill="#FFFFFF"/>
<circle cx="17" cy="-82" r="5.5" fill="#2C2844"/><circle cx="18.9" cy="-83.9" r="1.9" fill="#FFFFFF"/>
<ellipse cx="0" cy="-72" rx="6.500" ry="4.500" fill="#2C2844"/>
<path d="M-5 -62H5V-57C5 -52 -5 -52 -5 -57Z" fill="#E8788A"/>
<path d="M-9 -64C-6 -60 0 -61 0 -67C0 -61 6 -60 9 -64" stroke="#2C2844" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-25" cy="-70" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
<ellipse cx="25" cy="-70" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
""", c="#D9A066", c2="#FFF6E8", c3="red")

prop("kitten", 104, 104, """
<path d="M22 -8C44 -4 52 -20 44 -36" stroke="{c-}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-25 -6C-30 -34 -18 -52 0 -52C18 -52 30 -34 25 -6C23 0 -23 0 -25 -6Z" fill="{c}"/>
<path d="M12 -49C28 -40 28 -20 25 -6C23 0 8 0 0 0C14 -14 16 -34 12 -49Z" fill="{c-}"/>
<path d="M-12 -44C-14 -26 -8 -16 0 -16C8 -16 14 -26 12 -44Z" fill="{c2}"/>
<rect x="-15" y="-28" width="13" height="28" rx="6" fill="{c}"/>
<rect x="2" y="-28" width="13" height="28" rx="6" fill="{c}"/>
<ellipse cx="-8.500" cy="-4" rx="7" ry="4" fill="{c2}"/>
<ellipse cx="8.500" cy="-4" rx="7" ry="4" fill="{c2}"/>
<path d="M-37 -66L-38 -101L-12 -90ZM37 -66L38 -101L12 -90Z" fill="{c}"/>
<path d="M-32 -76L-33 -92L-19 -86ZM32 -76L33 -92L19 -86Z" fill="#F59CBB"/>
<path d="M-38 -66C-38 -86 -20 -94 0 -94C20 -94 38 -86 38 -66C38 -48 20 -40 0 -40C-20 -40 -38 -48 -38 -66Z" fill="{c}"/>
<path d="M22 -90C32 -85 38 -78 38 -66C38 -48 20 -40 0 -40C22 -48 32 -68 22 -90Z" fill="{c-}"/>
<path d="M0 -91V-82M-9 -90L-8 -83M9 -90L8 -83" stroke="{c--}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="0" cy="-52" rx="13" ry="9" fill="{c2}"/>
<circle cx="-17" cy="-66" r="6.5" fill="#2C2844"/><circle cx="-14.7" cy="-68.3" r="2.2" fill="#FFFFFF"/>
<circle cx="17" cy="-66" r="6.5" fill="#2C2844"/><circle cx="19.3" cy="-68.3" r="2.2" fill="#FFFFFF"/>
<path d="M-4 -58H4L0 -53Z" fill="#E07A8C"/>
<path d="M-5 -49C-3 -47 0 -48 0 -53C0 -48 3 -47 5 -49" stroke="#2C2844" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-24 -54L-42 -57M-24 -50L-41 -49M24 -54L42 -57M24 -50L41 -49" stroke="{c--}" stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-26" cy="-56" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
<ellipse cx="26" cy="-56" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
""", c="#A9A9BD", c2="#F6F3FA")

prop("cat-sitting", 128, 152, """
<path d="M22 -10C52 -2 62 -26 50 -44C46 -52 50 -60 55 -64" stroke="{c-}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-32 -10C-38 -50 -24 -82 0 -82C24 -82 38 -50 32 -10C30 0 -30 0 -32 -10Z" fill="{c}"/>
<path d="M14 -78C34 -64 36 -34 32 -10C30 0 10 0 0 0C18 -18 20 -56 14 -78Z" fill="{c-}"/>
<path d="M-15 -72C-20 -46 -12 -28 0 -28C12 -28 20 -46 15 -72Z" fill="{c2}"/>
<path d="M-33 -40L-24 -38M-33 -28L-24 -27M33 -40L24 -38M33 -28L24 -27" stroke="{c--}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="-18" y="-44" width="16" height="44" rx="8" fill="{c}"/>
<rect x="2" y="-44" width="16" height="44" rx="8" fill="{c}"/>
<path d="M-19 -6C-19 -13 -1 -13 -1 -6C-1 -1 -4 0 -10 0C-16 0 -19 -1 -19 -6ZM19 -6C19 -13 1 -13 1 -6C1 -1 4 0 10 0C16 0 19 -1 19 -6Z" fill="{c2}"/>
<path d="M-39 -108L-40 -150L-10 -136ZM39 -108L40 -150L10 -136Z" fill="{c}"/>
<path d="M-34 -120L-35 -139L-19 -132ZM34 -120L35 -139L19 -132Z" fill="#F59CBB"/>
<path d="M-42 -108C-42 -130 -22 -140 0 -140C22 -140 42 -130 42 -108C42 -86 22 -76 0 -76C-22 -76 -42 -86 -42 -108Z" fill="{c}"/>
<path d="M24 -136C36 -130 42 -121 42 -108C42 -86 22 -76 0 -76C24 -84 36 -110 24 -136Z" fill="{c-}"/>
<path d="M0 -137V-126M-10 -136L-9 -127M10 -136L9 -127" stroke="{c--}" stroke-width="4.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="0" cy="-91" rx="15" ry="10" fill="{c2}"/>
<circle cx="-17" cy="-108" r="5.5" fill="#2C2844"/><circle cx="-15.1" cy="-109.9" r="1.9" fill="#FFFFFF"/>
<circle cx="17" cy="-108" r="5.5" fill="#2C2844"/><circle cx="18.9" cy="-109.9" r="1.9" fill="#FFFFFF"/>
<path d="M-5 -98H5L0 -92Z" fill="#E07A8C"/>
<path d="M-7 -88C-4 -85 0 -86 0 -92C0 -86 4 -85 7 -88" stroke="#2C2844" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-26 -94L-48 -98M-26 -89L-47 -88M26 -94L48 -98M26 -89L47 -88" stroke="{c--}" stroke-width="1.600" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-28" cy="-97" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
<ellipse cx="28" cy="-97" rx="5" ry="3.2" fill="#F58CA5" opacity=".6"/>
""", c="#F2A65A", c2="#FFF1D6")

prop("cat-scared", 196, 180, """
<path d="M-58 -84C-76 -100 -76 -132 -66 -176L-58 -160L-50 -172L-48 -152L-38 -158L-42 -136L-32 -136L-42 -116L-30 -96Z" fill="{c-}"/>
<path d="M-34 -70L-26 -40L-32 -7M30 -70L24 -40L32 -7" stroke="{c--}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-66 -74L-76 -86L-60 -92L-62 -108L-44 -104L-38 -122L-22 -110L-8 -126L4 -112L22 -122L28 -106L46 -110L46 -94L62 -92L66 -62C44 -76 34 -66 24 -58C8 -70 -14 -72 -28 -56C-40 -44 -60 -46 -66 -74Z" fill="{c}"/>
<path d="M-54 -66L-58 -36L-70 -7M44 -70L46 -40L56 -7" stroke="{c}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-48 -92L-40 -84M-20 -98L-14 -88M10 -98L14 -88M-34 -76L-28 -68" stroke="{c+}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M36 -90L30 -124L56 -108ZM92 -92L94 -126L70 -110Z" fill="{c}"/>
<path d="M40 -98L37 -114L49 -107ZM88 -99L89 -115L78 -108Z" fill="#F59CBB" opacity=".8"/>
<path d="M34 -82C34 -102 48 -110 64 -110C80 -110 94 -102 94 -82C94 -64 80 -56 64 -56C48 -56 34 -64 34 -82Z" fill="{c}"/>
<circle cx="52" cy="-84" r="9" fill="{c2}"/>
<circle cx="76" cy="-84" r="9" fill="{c2}"/>
<circle cx="52" cy="-84" r="4" fill="#2C2844"/><circle cx="53.4" cy="-85.4" r="1.4" fill="#FFFFFF"/>
<circle cx="76" cy="-84" r="4" fill="#2C2844"/><circle cx="77.4" cy="-85.4" r="1.4" fill="#FFFFFF"/>
<path d="M61 -73H67L64 -69Z" fill="#F59CBB"/>
<path d="M57 -66C59 -70 69 -70 71 -66C71 -58 57 -58 57 -66Z" fill="#B9505F"/>
<path d="M59 -68L61 -63L63 -68.500ZM65 -68.500L67 -63L69 -68Z" fill="#FFFFFF"/>
<path d="M46 -72L30 -76M46 -68L31 -67M82 -72L94 -76M82 -68L94 -67" stroke="{c+}" stroke-width="1.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="black", c2="yellow", desc="qo'rqib yoyini egib, junini hurpaytirgan mushuk")

prop("piglet", 124, 94, """
<path d="M-46 -44C-56 -46 -60 -56 -53 -58C-47 -58 -48 -50 -56 -50" stroke="{c-}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="-28" y="-20" width="14" height="18" rx="5" fill="{c-}"/>
<rect x="18" y="-20" width="14" height="18" rx="5" fill="{c-}"/>
<path d="M-50 -38C-50 -58 -28 -66 -6 -66C20 -66 36 -54 36 -36C36 -18 14 -12 -8 -12C-32 -12 -50 -20 -50 -38Z" fill="{c}"/>
<path d="M36 -36C36 -18 14 -12 -8 -12C-32 -12 -50 -20 -50 -38C-40 -24 -20 -22 0 -22C20 -22 32 -26 36 -36Z" fill="{c-}"/>
<rect x="-42" y="-24" width="15" height="24" rx="6" fill="{c}"/>
<rect x="4" y="-24" width="15" height="24" rx="6" fill="{c}"/>
<path d="M-42 -7H-27V-5C-27 -1 -30 0 -33 0H-36C-40 0 -42 -2 -42 -5ZM4 -7H19V-5C19 -1 16 0 13 0H10C6 0 4 -2 4 -5Z" fill="{c--}"/>
<path d="M8 -72C2 -86 10 -94 26 -84ZM54 -74C62 -86 54 -96 38 -86Z" fill="{c-}"/>
<path d="M2 -56C2 -76 16 -84 32 -84C48 -84 61 -76 61 -56C61 -38 48 -30 32 -30C16 -30 2 -38 2 -56Z" fill="{c}"/>
<path d="M50 -80C58 -74 61 -66 61 -56C61 -38 48 -30 32 -30C50 -38 58 -58 50 -80Z" fill="{c-}"/>
<ellipse cx="34" cy="-50" rx="13" ry="9.500" fill="{c2}"/>
<ellipse cx="29" cy="-50" rx="2.500" ry="3.500" fill="#B9596F"/>
<ellipse cx="39" cy="-50" rx="2.500" ry="3.500" fill="#B9596F"/>
<circle cx="18" cy="-62" r="4.6" fill="#2C2844"/><circle cx="19.6" cy="-63.6" r="1.6" fill="#FFFFFF"/>
<circle cx="48" cy="-62" r="4.6" fill="#2C2844"/><circle cx="49.6" cy="-63.6" r="1.6" fill="#FFFFFF"/>
<path d="M27 -38C31 -35 37 -35 41 -38" stroke="#2C2844" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="12" cy="-51" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
<ellipse cx="54" cy="-51" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
<ellipse cx="-26" cy="-56" rx="12" ry="4" fill="{c++}" opacity=".6" transform="rotate(-14 -26 -56)"/>
""", c="#F7B3C0", c2="#E88A9F")

prop("lamb", 128, 116, """
<rect x="-34" y="-30" width="10" height="28" rx="5" fill="{c3-}"/>
<rect x="18" y="-30" width="10" height="28" rx="5" fill="{c3-}"/>
<rect x="-44" y="-30" width="11" height="30" rx="5" fill="{c3}"/>
<rect x="6" y="-30" width="11" height="30" rx="5" fill="{c3}"/>
<path d="M-60 -58C-66 -74 -48 -82 -42 -78C-36 -92 -16 -92 -10 -84C2 -94 20 -88 22 -78L36 -40C34 -22 18 -20 12 -26C4 -16 -12 -18 -16 -24C-26 -16 -42 -20 -44 -30C-58 -30 -64 -46 -60 -58Z" fill="{c-}"/>
<path d="M-60 -58C-66 -74 -48 -82 -42 -78C-36 -92 -16 -92 -10 -84C2 -94 20 -88 22 -78L30 -46C26 -34 12 -32 6 -38C-2 -28 -16 -30 -20 -36C-28 -28 -44 -32 -46 -42C-56 -42 -60 -50 -60 -58Z" fill="{c}"/>
<path d="M-44 -60C-42 -54 -34 -54 -32 -60M-22 -70C-20 -64 -12 -64 -10 -70M-20 -48C-18 -42 -10 -42 -8 -48" stroke="{c-}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M8 -76C-4 -80 -10 -70 -2 -64C4 -60 10 -64 12 -68ZM52 -76C62 -80 68 -70 60 -64C54 -60 50 -64 48 -68Z" fill="{c2-}"/>
<path d="M8 -68C8 -88 18 -94 30 -94C42 -94 53 -88 53 -68C53 -50 42 -40 30 -40C18 -40 8 -50 8 -68Z" fill="{c2}"/>
<path d="M46 -89C51 -84 53 -78 53 -68C53 -50 42 -40 30 -40C46 -50 50 -72 46 -89Z" fill="{c2-}"/>
<path d="M8 -82C0 -92 8 -102 16 -98C18 -110 34 -112 38 -102C48 -106 58 -98 54 -88C52 -78 42 -78 38 -84C32 -76 24 -78 22 -84C18 -76 10 -76 8 -82Z" fill="{c}"/>
<circle cx="20" cy="-68" r="4.6" fill="#2C2844"/><circle cx="21.6" cy="-69.6" r="1.6" fill="#FFFFFF"/>
<circle cx="41" cy="-68" r="4.6" fill="#2C2844"/><circle cx="42.6" cy="-69.6" r="1.6" fill="#FFFFFF"/>
<path d="M26 -58H35L30.500 -53Z" fill="#D98A93"/>
<path d="M24 -49C27 -46 30 -48 30.500 -53C31 -48 34 -46 37 -49" stroke="#2C2844" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="15" cy="-58" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
<ellipse cx="46" cy="-58" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
""", c="#FFFDF8", c2="#F3D9C2", c3="#6B6484")

prop("calf", 176, 160, """
<path d="M-70 -88C-82 -80 -82 -62 -80 -50" stroke="{c-}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-80" cy="-44" rx="5" ry="9" fill="{c2}"/>
<path d="M-46 -56H-30V-4C-30 0 -46 0 -46 -4ZM24 -56H40V-4C40 0 24 0 24 -4Z" fill="{c-}"/>
<path d="M-74 -74C-74 -98 -46 -106 -12 -106C24 -106 48 -94 48 -72C48 -52 24 -42 -10 -42C-46 -42 -74 -50 -74 -74Z" fill="{c}"/>
<path d="M48 -72C48 -52 24 -42 -10 -42C-46 -42 -74 -50 -74 -74C-60 -56 -30 -54 -4 -54C24 -54 42 -60 48 -72Z" fill="{c-}"/>
<path d="M-60 -95C-46 -104 -30 -98 -34 -82C-38 -68 -60 -68 -66 -80C-68 -88 -66 -92 -60 -95ZM-14 -106C-8 -90 8 -88 16 -103C6 -106 -4 -107 -14 -106ZM-16 -62C-8 -74 10 -70 10 -58C6 -48 -12 -48 -16 -62Z" fill="{c2}"/>
<path d="M-66 -58H-48V-4C-48 0 -66 0 -66 -4ZM6 -58H24V-4C24 0 6 0 6 -4Z" fill="{c}"/>
<path d="M-66 -11H-48V-4C-48 0 -66 0 -66 -4ZM-46 -11H-30V-4C-30 0 -46 0 -46 -4ZM6 -11H24V-4C24 0 6 0 6 -4ZM24 -11H40V-4C40 0 24 0 24 -4Z" fill="#2C2844"/>
<path d="M20 -126C2 -140 -4 -124 0 -118C6 -110 16 -112 22 -114ZM78 -126C92 -140 90 -120 86 -116C82 -110 76 -112 74 -114Z" fill="{c-}"/>
<path d="M16 -122C6 -130 2 -122 4 -119C8 -114 14 -116 18 -117Z" fill="{c3}"/>
<path d="M26 -140C22 -150 24 -156 28 -158C32 -154 34 -148 36 -142ZM72 -140C76 -150 74 -156 70 -158C66 -154 64 -148 62 -142Z" fill="#FFF1D6"/>
<path d="M16 -110C14 -136 28 -146 49 -146C70 -146 82 -136 82 -110C82 -86 68 -74 49 -74C30 -74 16 -86 16 -110Z" fill="{c}"/>
<path d="M48 -146C28 -146 14 -136 16 -112C32 -106 46 -122 48 -146Z" fill="{c2}"/>
<path d="M70 -141C78 -136 82 -126 82 -110C82 -86 68 -74 49 -74C72 -84 78 -114 70 -141Z" fill="{c-}"/>
<path d="M22 -92C22 -104 36 -106 49 -106C62 -106 76 -104 76 -92C76 -78 62 -72 49 -72C36 -72 22 -78 22 -92Z" fill="{c3}"/>
<ellipse cx="41" cy="-94" rx="3" ry="4" fill="#B9596F"/>
<ellipse cx="57" cy="-94" rx="3" ry="4" fill="#B9596F"/>
<circle cx="33" cy="-118" r="7" fill="#FFFFFF"/>
<circle cx="33" cy="-118" r="5" fill="#2C2844"/><circle cx="34.8" cy="-119.8" r="1.7" fill="#FFFFFF"/>
<circle cx="65" cy="-118" r="5" fill="#2C2844"/><circle cx="66.8" cy="-119.8" r="1.7" fill="#FFFFFF"/>
<path d="M42 -82C46 -78 52 -78 56 -82" stroke="#2C2844" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="72" cy="-106" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
""", shadow=1, c="#F7F2F7", c2="#5A5474", c3="#F6A9B6")

prop("foal", 190, 204, """
<path d="M-60 -112C-80 -112 -88 -90 -88 -58C-76 -60 -68 -74 -64 -90Z" fill="{c2}"/>
<path d="M-40 -90H-22L-26 -44L-24 -4C-24 0 -38 0 -38 -4L-40 -44ZM28 -90H46L42 -44L44 -4C44 0 30 0 30 -4L30 -44Z" fill="{c-}"/>
<path d="M-68 -98C-66 -120 -40 -122 -14 -120C10 -118 20 -128 26 -146L62 -136C62 -114 62 -92 46 -80C30 -70 -20 -70 -42 -76C-60 -78 -68 -84 -68 -98Z" fill="{c}"/>
<path d="M61 -112C60 -96 56 -87 46 -80C30 -70 -20 -70 -42 -76C-60 -78 -68 -84 -68 -98C-56 -86 -30 -86 -6 -86C30 -86 48 -92 61 -112Z" fill="{c-}"/>
<path d="M-64 -92C-60 -104 -40 -100 -40 -84L-46 -46L-44 -4C-44 0 -60 0 -60 -4L-60 -46ZM8 -92C12 -100 32 -98 32 -84L26 -46L28 -4C28 0 12 0 12 -4L12 -46Z" fill="{c}"/>
<path d="M-61 -11H-44V-4C-44 0 -60 0 -60 -4ZM-39 -11H-24V-4C-24 0 -38 0 -38 -4ZM12 -11H28V-4C28 0 12 0 12 -4ZM30 -11H44V-4C44 0 30 0 30 -4Z" fill="#2C2844"/>
<path d="M32 -196C10 -192 10 -160 14 -130C22 -122 34 -132 36 -146Z" fill="{c2}"/>
<path d="M34 -176L28 -201L48 -190ZM76 -176L82 -201L62 -190Z" fill="{c}"/>
<path d="M26 -166C26 -186 38 -194 55 -194C72 -194 84 -186 84 -166C84 -156 82 -148 80 -140C78 -124 68 -118 55 -118C42 -118 32 -124 30 -140C28 -148 26 -156 26 -166Z" fill="{c}"/>
<path d="M74 -188C81 -183 84 -176 84 -166C84 -156 82 -148 80 -140C78 -124 68 -118 55 -118C74 -132 80 -164 74 -188Z" fill="{c-}"/>
<path d="M55 -200C40 -200 38 -186 44 -176C54 -174 66 -182 70 -194C66 -199 60 -200 55 -200Z" fill="{c2}"/>
<path d="M55 -174C60 -168 60 -160 55 -154C50 -160 50 -168 55 -174Z" fill="#FFFFFF"/>
<path d="M32 -136C32 -148 42 -150 55 -150C68 -150 78 -148 78 -136C78 -122 68 -117 55 -117C42 -117 32 -122 32 -136Z" fill="#F0D2B4"/>
<ellipse cx="47" cy="-138" rx="2.500" ry="3.500" fill="{c--}"/>
<ellipse cx="63" cy="-138" rx="2.500" ry="3.500" fill="{c--}"/>
<circle cx="39" cy="-164" r="5" fill="#2C2844"/><circle cx="40.8" cy="-165.8" r="1.7" fill="#FFFFFF"/>
<circle cx="71" cy="-164" r="5" fill="#2C2844"/><circle cx="72.8" cy="-165.8" r="1.7" fill="#FFFFFF"/>
<path d="M48 -127C52 -123 58 -123 62 -127" stroke="#2C2844" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="34" cy="-152" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
<ellipse cx="76" cy="-152" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
""", shadow=1, c="#C98A5E", c2="#7A4D3F")

prop("horse-running", 350, 250, """
<path d="M-94 -156C-124 -172 -150 -152 -174 -158C-166 -142 -154 -138 -146 -138C-154 -130 -160 -128 -166 -128C-140 -110 -108 -118 -92 -136Z" fill="{c2}"/>
<path d="M52 -112L96 -86" stroke="{c-}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M96 -86L88 -46" stroke="{c-}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-62 -118L-52 -76" stroke="{c-}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-52 -76L-92 -46" stroke="{c-}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M80 -50L95 -46L92 -32L76 -36ZM-88 -54L-83 -42L-102 -30L-108 -42Z" fill="#2C2844"/>
<path d="M-98 -142C-96 -170 -58 -174 -26 -166C4 -160 34 -168 56 -190C74 -208 84 -226 104 -236L108 -250L118 -236C132 -230 148 -206 158 -192C162 -182 152 -174 142 -178C132 -182 122 -188 112 -188C106 -170 100 -140 80 -118C60 -98 18 -104 -14 -102C-42 -100 -62 -94 -80 -104C-94 -112 -100 -126 -98 -142Z" fill="{c}"/>
<path d="M110 -184C104 -166 98 -138 80 -118C60 -98 18 -104 -14 -102C-42 -100 -62 -94 -80 -104C-90 -110 -96 -118 -98 -130C-80 -112 -50 -118 -20 -118C20 -118 60 -122 82 -156C90 -170 98 -178 110 -184Z" fill="{c-}"/>
<path d="M-92 -146C-80 -164 -52 -152 -56 -128C-58 -112 -76 -100 -84 -84L-100 -92C-102 -112 -100 -132 -92 -146ZM50 -132C62 -144 80 -138 84 -124L119 -104L112 -93L68 -104C54 -110 46 -122 50 -132Z" fill="{c}"/>
<path d="M-91 -88L-120 -54L-142 -16M116 -99L152 -76" stroke="{c}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-150 -22L-136 -14L-142 0L-160 -6ZM150 -85L164 -76L156 -62L143 -70Z" fill="#2C2844"/>
<path d="M104 -238C84 -244 66 -222 54 -204C40 -192 30 -190 14 -194C22 -182 30 -178 38 -176C30 -170 22 -170 14 -172C30 -158 52 -166 66 -180C82 -196 88 -212 106 -224Z" fill="{c2}"/>
<path d="M106 -238C116 -240 126 -232 130 -222C120 -220 112 -224 106 -238Z" fill="{c2}"/>
<circle cx="124" cy="-212" r="4.6" fill="#2C2844"/><circle cx="125.6" cy="-213.6" r="1.6" fill="#FFFFFF"/>
<circle cx="152" cy="-188" r="2.500" fill="{c--}"/>
<path d="M150 -180C144 -182 138 -184 134 -187" stroke="#2C2844" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="120" cy="-198" rx="5.5" ry="3.6" fill="#F58CA5" opacity=".6"/>
<path d="M-74 -158C-56 -164 -40 -162 -22 -158" stroke="{c+}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", shadow=1, c="#B9784F", c2="#5E3D3F", desc="chopayotgan ot, yon tomondan")

prop("dog-running", 220, 146, """
<path d="M-62 -82C-82 -92 -88 -108 -98 -112" stroke="{c-}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-46 -64L-34 -42" stroke="{c-}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-34 -42L-60 -26" stroke="{c-}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M34 -60L56 -40" stroke="{c-}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M56 -40L46 -20" stroke="{c-}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-72 -74C-70 -98 -34 -94 -8 -92C14 -92 30 -96 44 -110L70 -84C66 -62 50 -50 26 -52C2 -56 -20 -58 -40 -48C-58 -44 -72 -54 -72 -74Z" fill="{c}"/>
<path d="M66 -80C62 -60 48 -50 26 -52C2 -56 -20 -58 -40 -48C-20 -64 34 -58 50 -90Z" fill="{c2}"/>
<path d="M-68 -82C-50 -88 -36 -74 -46 -58C-52 -48 -62 -44 -68 -36L-80 -42C-82 -58 -80 -74 -68 -82ZM34 -76C48 -84 60 -72 58 -62L84 -50L78 -38L44 -46C32 -52 26 -68 34 -76Z" fill="{c}"/>
<path d="M-74 -40L-90 -24L-100 -5M80 -44L102 -34" stroke="{c}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M42 -112C42 -134 58 -144 74 -142C88 -140 92 -130 96 -120C106 -118 111 -110 108 -102C104 -92 88 -92 76 -90C58 -86 42 -94 42 -112Z" fill="{c}"/>
<path d="M96 -120C106 -118 111 -110 108 -102C104 -92 88 -92 76 -90C74 -104 82 -116 96 -120Z" fill="{c2}"/>
<path d="M82 -92L94 -94C96 -84 92 -74 86 -76C80 -78 80 -86 82 -92Z" fill="#E8788A"/>
<path d="M60 -142C44 -146 26 -140 22 -126C22 -116 34 -112 46 -112C58 -112 66 -128 60 -142Z" fill="{c--}"/>
<ellipse cx="106" cy="-117" rx="5.500" ry="4.500" fill="#2C2844"/>
<path d="M104 -101C96 -95 88 -95 80 -98" stroke="#2C2844" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="78" cy="-122" r="4.6" fill="#2C2844"/><circle cx="79.6" cy="-123.6" r="1.6" fill="#FFFFFF"/>
<ellipse cx="71" cy="-109" rx="4.5" ry="2.9" fill="#F58CA5" opacity=".6"/>
<path d="M48 -98C54 -88 62 -84 70 -84" stroke="{c3}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="#D9A066", c2="#FFF6E8", c3="red")

# --- buyumlar ---------------------------------------------------------------------------------------------------

prop("bone", 94, 42, """
<path d="M-28 -29C-30 -40 -44 -42 -46 -32C-47 -27 -46 -24 -43 -21C-48 -16 -48 -6 -41 -2C-34 1 -28 -4 -28 -12C-10 -15 10 -15 28 -12C28 -4 34 1 41 -2C48 -6 48 -16 43 -21C46 -24 47 -27 46 -32C44 -42 30 -40 28 -29C10 -26 -10 -26 -28 -29Z" fill="{c}"/>
<path d="M43 -21C48 -16 48 -6 41 -2C34 1 28 -4 28 -12C10 -15 -10 -15 -28 -12C-28 -4 -34 1 -41 -2C-45 -4 -47 -8 -47 -12C-40 -8 -34 -12 -30 -18C-10 -21 10 -21 30 -18C38 -14 42 -17 43 -21Z" fill="{c-}"/>
<path d="M-18 -24C-6 -22 6 -22 18 -24" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="-38" cy="-33" r="3" fill="#FFFFFF"/>
""", c="cream")

prop("paw-print", 88, 86, """
<path d="M-28 -20C-28 -34 -14 -46 0 -46C14 -46 28 -34 28 -20C28 -8 20 0 12 -2C4 -5 -4 -5 -12 -2C-20 0 -28 -8 -28 -20Z" fill="{c}"/>
<path d="M10 -44C20 -40 28 -30 28 -20C28 -8 20 0 12 -2C6 -4 0 -4 -4 -4C12 -10 18 -28 10 -44Z" fill="{c-}"/>
<ellipse cx="-34" cy="-48" rx="9" ry="13" fill="{c}" transform="rotate(-24 -34 -48)"/>
<ellipse cx="-13" cy="-68" rx="10" ry="15" fill="{c}" transform="rotate(-8 -13 -68)"/>
<ellipse cx="13" cy="-68" rx="10" ry="15" fill="{c}" transform="rotate(8 13 -68)"/>
<ellipse cx="34" cy="-48" rx="9" ry="13" fill="{c}" transform="rotate(24 34 -48)"/>
<ellipse cx="-14" cy="-30" rx="6" ry="4" fill="{c+}" opacity=".6" transform="rotate(-36 -14 -30)"/>
<path d="M-16 -76a3 4 0 1 0 .1 0ZM10 -76a3 4 0 1 0 .1 0ZM-37 -55a3 4 0 1 0 .1 0ZM32 -55a3 4 0 1 0 .1 0Z" fill="{c+}" opacity=".6"/>
""", c="#9A6A49")

prop("fishbowl", 128, 114, """
<path d="M-34 -104H34C54 -92 63 -74 63 -54C63 -28 48 -8 34 0H-34C-48 -8 -63 -28 -63 -54C-63 -74 -54 -92 -34 -104Z" fill="#E4F2FB"/>
<path d="M-59 -70C-40 -76 -20 -64 0 -70C20 -76 40 -64 59 -70C64 -40 50 -14 32 -4H-32C-50 -14 -64 -40 -59 -70Z" fill="{c2}"/>
<path d="M-46 -16C-30 -24 -14 -18 0 -20C16 -24 32 -18 46 -16C42 -10 38 -6 32 -4H-32C-38 -6 -42 -10 -46 -16Z" fill="#F3D9A6"/>
<path d="M-34 -18C-40 -30 -28 -38 -34 -52M-26 -18C-22 -28 -30 -34 -24 -42M38 -18C44 -26 34 -34 40 -44" stroke="#46AB79" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-10 -42L-28 -54C-24 -44 -24 -38 -28 -28Z" fill="{c-}"/>
<path d="M0 -54C4 -62 14 -62 18 -58L14 -52Z" fill="{c-}"/>
<path d="M-16 -41C-8 -58 16 -60 28 -41C16 -24 -8 -26 -16 -41Z" fill="{c}"/>
<path d="M-2 -53C4 -46 4 -36 -2 -29L4 -27C10 -36 10 -46 4 -55Z" fill="#FFD9A8"/>
<circle cx="18" cy="-44" r="3.2" fill="#2C2844"/><circle cx="19.1" cy="-45.1" r="1.1" fill="#FFFFFF"/>
<path d="M34 -52a3 3 0 1 0 .1 0M40 -62a2 2 0 1 0 .1 0" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-51 -66C-54 -50 -50 -36 -42 -26" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity=".8"/>
<ellipse cx="0" cy="-104" rx="38" ry="8" fill="#C7E2F3"/>
<ellipse cx="0" cy="-105" rx="31" ry="5" fill="#F2F9FE"/>
""", c="orange", c2="#8CCBF0")

prop("bird-cage", 140, 204, """
<path d="M0 -188a7 7 0 1 0 .1 0" stroke="{c-}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-58 -22V-104C-58 -146 -34 -170 0 -172C34 -170 58 -146 58 -104V-22Z" fill="{c3}" opacity=".14"/>
<path d="M-20 -168C-34 -140 -36 -110 -36 -22M20 -168C34 -140 36 -110 36 -22" stroke="{c--}" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-54 -64H54" stroke="#9A6244" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-8 -72L-30 -56C-24 -52 -16 -54 -8 -60Z" fill="{c2-}"/>
<path d="M-14 -74C-10 -88 0 -92 4 -98C10 -110 30 -108 30 -92C30 -72 18 -60 2 -62C-8 -64 -14 -68 -14 -74Z" fill="{c2}"/>
<path d="M-10 -78C0 -84 10 -80 10 -74C6 -66 -4 -66 -12 -70Z" fill="{c2-}"/>
<path d="M29 -98L38 -93L29 -89Z" fill="#F2953D"/>
<circle cx="21" cy="-96" r="3" fill="#2C2844"/><circle cx="22.1" cy="-97" r="1" fill="#FFFFFF"/>
<path d="M4 -62V-58M12 -62V-58" stroke="#F2953D" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M0 -170V-114M0 -50V-22M-8 -171C-20 -150 -20 -120 -20 -100M8 -171C40 -160 57 -140 57 -104V-22M-8 -171C-40 -160 -57 -140 -57 -104V-22M-18 -46V-22M18 -56V-22" stroke="{c}" stroke-width="3.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-57 -108H-26M30 -108H57" stroke="{c}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-14 -168C-12 -178 12 -178 14 -168C10 -164 -10 -164 -14 -168Z" fill="{c}"/>
<rect x="-66" y="-26" width="132" height="14" rx="7" fill="{c}"/>
<rect x="-62" y="-12" width="124" height="12" rx="6" fill="{c-}"/>
<rect x="-58" y="-24" width="100" height="4" rx="2" fill="{c+}"/>
""", hold=(0, -192), c="gold", c2="yellow", c3="violet", desc="ichida qushchali qafas")

prop("cage-empty", 210, 170, """
<path d="M-22 -138V-150C-22 -164 22 -164 22 -150V-138" stroke="{c--}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="-88" y="-134" width="172" height="122" rx="4" fill="#E2DCF2"/>
<path d="M-66 -130V-16M-46 -130V-16M-26 -130V-16M70 -130V-16" stroke="{c+}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-76 -130V-16M-56 -130V-16M-36 -130V-16M-16 -130V-16M4 -130V-116M24 -130V-116M44 -130V-116M64 -130V-16M80 -130V-16" stroke="{c}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="-90" y="-76" width="82" height="6" rx="3" fill="{c-}"/>
<rect x="4" y="-114" width="50" height="90" rx="4" fill="#C9C1E2"/>
<path d="M4 -114H54V-24H4Z" stroke="{c-}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M56 -112L96 -98V-8L56 -24Z" fill="#EFEAFB" opacity=".55"/>
<path d="M56 -112L96 -98V-8L56 -24Z" stroke="{c-}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M69 -105V-20M83 -100V-14" stroke="{c}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="-96" y="-142" width="186" height="14" rx="6" fill="{c}"/>
<rect x="-92" y="-140" width="176" height="4" rx="2" fill="{c+}"/>
<rect x="-96" y="-20" width="186" height="20" rx="6" fill="{c-}"/>
<rect x="-96" y="-20" width="186" height="6" rx="3" fill="{c}"/>
""", hold=(0, -160), c="grey", desc="bo'sh qafas, eshigi ochiq")

prop("pet-bowl", 108, 50, """
<path d="M-38 -34C-38 -44 -30 -46 -26 -44C-22 -52 -10 -50 -8 -46C-2 -52 10 -52 12 -46C18 -50 28 -48 30 -42C36 -42 40 -38 38 -32Z" fill="#8A5A3C"/>
<path d="M-30 -40a5 4 0 1 0 .1 0ZM-12 -44a5 4 0 1 0 .1 0ZM8 -45a5 4 0 1 0 .1 0ZM26 -40a5 4 0 1 0 .1 0ZM-2 -39a4 3 0 1 0 .1 0Z" fill="#A9744E"/>
<path d="M-40 -34H40L52 -6C53 -2 50 0 46 0H-46C-50 0 -53 -2 -52 -6Z" fill="{c}"/>
<path d="M24 -34H40L52 -6C53 -2 50 0 46 0H20C28 -10 28 -22 24 -34Z" fill="{c-}"/>
<rect x="-43" y="-37" width="86" height="7" rx="3.500" fill="{c+}"/>
<path d="M-10 -21C-11 -25 -17 -24 -16 -20C-20 -18 -19 -12 -15 -13C-13 -9 -9 -11 -10 -14H10C9 -11 13 -9 15 -13C19 -12 20 -18 16 -20C17 -24 11 -25 10 -21Z" fill="{c2}"/>
""", c="red", c2="white")

prop("dog-leash", 150, 118, """
<path d="M-22 -30C0 -4 44 -4 52 -22C60 -42 14 -50 10 -34C8 -20 44 -26 48 -50" stroke="{c-}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M48 -50C52 -66 34 -72 30 -86C26 -104 44 -114 56 -108C72 -100 66 -78 46 -62" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="38" y="-66" width="14" height="12" rx="4" fill="{c--}"/>
<path d="M-66 -40C-66 -52 -18 -52 -18 -40" stroke="{c2-}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-66 -40C-66 -22 -18 -22 -18 -40" stroke="{c2}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="-48" y="-34" width="12" height="14" rx="3" fill="#CFD2E0"/>
<rect x="-45" y="-30" width="6" height="6" rx="1" fill="{c2-}"/>
<path d="M-26 -29L-18 -28" stroke="#8C8CA6" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="-52" cy="-13" r="9" fill="#F2B632"/>
<circle cx="-52" cy="-13" r="5" fill="#FFE08A"/>
<path d="M-54 -26L-53 -22" stroke="#8C8CA6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="-22" cy="-30" r="5" fill="#CFD2E0"/>
""", hold=(48, -92), c="blue", c2="red", desc="it tasmasi va bo'yinbog'i")

prop("saddle", 160, 136, """
<path d="M-66 -92C-40 -78 20 -78 60 -96L66 -52C40 -44 -44 -44 -70 -52Z" fill="{c2-}"/>
<path d="M-10 -84H38C48 -66 52 -44 44 -24C36 -14 6 -14 -4 -24C-14 -44 -16 -66 -10 -84Z" fill="{c-}"/>
<path d="M-74 -98C-76 -112 -62 -120 -54 -112C-44 -96 -8 -92 22 -104C32 -110 34 -128 46 -132C58 -134 62 -122 56 -114C62 -100 58 -84 44 -76C10 -62 -40 -66 -62 -80C-70 -86 -73 -92 -74 -98Z" fill="{c}"/>
<path d="M-62 -108C-50 -92 -8 -86 26 -98C36 -104 38 -122 48 -126C46 -112 44 -98 30 -91C-4 -78 -48 -82 -62 -100Z" fill="{c+}"/>
<path d="M58 -108C60 -96 56 -84 44 -76C10 -62 -40 -66 -62 -80C-68 -84 -72 -90 -74 -96C-50 -72 30 -70 58 -108Z" fill="{c--}"/>
<path d="M-2 -70C-6 -52 -4 -38 4 -28C12 -22 30 -22 38 -29C44 -42 42 -58 36 -72" stroke="{c+}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<rect x="12" y="-74" width="10" height="48" rx="4" fill="{c2}"/>
<rect x="12" y="-52" width="10" height="8" rx="2" fill="{c3-}"/>
<path d="M17 -28C6 -18 4 -10 4 -4H30C30 -10 28 -18 17 -28Z" stroke="{c3}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="brown", c2="wood", c3="silver", desc="ot egari")

prop("beehive", 170, 156, """
<path d="M-22 -140C-22 -150 22 -150 22 -140C34 -138 38 -122 32 -118H-32C-38 -122 -34 -138 -22 -140Z" fill="{c}"/>
<rect x="-46" y="-124" width="92" height="28" rx="14" fill="{c-}"/>
<rect x="-56" y="-100" width="112" height="28" rx="14" fill="{c}"/>
<rect x="-62" y="-76" width="124" height="28" rx="14" fill="{c-}"/>
<rect x="-62" y="-52" width="124" height="28" rx="14" fill="{c}"/>
<rect x="-54" y="-28" width="108" height="24" rx="12" fill="{c-}"/>
<path d="M12 -147C18 -146 22 -144 22 -140C32 -138 36 -128 34 -123.500C50 -122 50 -102 42 -100C60 -99 60 -78 50 -76C66 -75 66 -54 54 -51.500C66 -48 66 -28 50 -26C58 -20 56 -4 42 -4H14C40 -36 38 -106 12 -147Z" fill="#2C2844" opacity=".1"/>
<path d="M-34 -112H-14M-44 -88H-22M-50 -64H-28M-50 -40H-30M-16 -134H0" stroke="{c+}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-17 -24C-17 -52 17 -52 17 -24Z" fill="#6B4326"/>
<rect x="-23" y="-28" width="46" height="7" rx="3.500" fill="{c--}"/>
<rect x="-66" y="-6" width="132" height="6" rx="3" fill="#7A4D33"/>
<g transform="translate(-70 -120)">
<ellipse cx="0" cy="-9" rx="4" ry="7" fill="#DDEFFB" transform="rotate(-20)"/>
<ellipse cx="6" cy="-9" rx="4" ry="6" fill="#C9E3F6" transform="rotate(16)"/>
<ellipse cx="0" cy="0" rx="11" ry="7.500" fill="{c2}"/>
<path d="M-4 -5V5M2 -6V6" stroke="#2C2844" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="7.500" cy="-1" r="1.500" fill="#2C2844"/>
</g>
<g transform="translate(68 -96) scale(-1 1)">
<ellipse cx="0" cy="-9" rx="4" ry="7" fill="#DDEFFB" transform="rotate(-20)"/>
<ellipse cx="6" cy="-9" rx="4" ry="6" fill="#C9E3F6" transform="rotate(16)"/>
<ellipse cx="0" cy="0" rx="11" ry="7.500" fill="{c2}"/>
<path d="M-4 -5V5M2 -6V6" stroke="#2C2844" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<circle cx="7.500" cy="-1" r="1.500" fill="#2C2844"/>
</g>
""", shadow=1, c="#EDB24A", c2="yellow")

prop("ant-hill", 200, 112, """
<path d="M-98 0C-82 -10 -74 -30 -56 -48C-42 -66 -34 -96 -18 -102H20C36 -94 42 -66 58 -46C74 -28 82 -10 98 0Z" fill="{c}"/>
<path d="M20 -102C36 -94 42 -66 58 -46C74 -28 82 -10 98 0H10C44 -16 34 -70 20 -102Z" fill="{c-}"/>
<ellipse cx="1" cy="-102" rx="20" ry="6" fill="#4A2D26"/>
<path d="M-44 -50a5 3 0 1 0 .1 0ZM-20 -78a5 3 0 1 0 .1 0ZM-62 -22a6 4 0 1 0 .1 0ZM-10 -46a5 3 0 1 0 .1 0ZM12 -70a4 3 0 1 0 .1 0Z" fill="{c+}"/>
<path d="M44 -40a5 3 0 1 0 .1 0ZM60 -16a6 4 0 1 0 .1 0ZM20 -18a5 3 0 1 0 .1 0ZM34 -72a4 3 0 1 0 .1 0Z" fill="{c--}"/>
<g transform="translate(-14 -24) rotate(-30)">
<path d="M-3 -3L-6 5M1 -3L1 5M4 -3L8 5M15 -8L20 -12" stroke="{c2}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-3 -4C-5 2 -18 2 -18 -5C-18 -12 -5 -12 -3 -6C0 -9 5 -9 7 -6C8 -12 18 -12 18 -6C18 0 8 1 7 -3C5 -1 0 -1 -3 -4Z" fill="{c2}"/>
</g>
<g transform="translate(-46 -26) rotate(-48)">
<path d="M-3 -3L-6 5M1 -3L1 5M4 -3L8 5M15 -8L20 -12" stroke="{c2}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-3 -4C-5 2 -18 2 -18 -5C-18 -12 -5 -12 -3 -6C0 -9 5 -9 7 -6C8 -12 18 -12 18 -6C18 0 8 1 7 -3C5 -1 0 -1 -3 -4Z" fill="{c2}"/>
</g>
<g transform="translate(52 -58) rotate(54)">
<path d="M-3 -3L-6 5M1 -3L1 5M4 -3L8 5M15 -8L20 -12" stroke="{c2}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-3 -4C-5 2 -18 2 -18 -5C-18 -12 -5 -12 -3 -6C0 -9 5 -9 7 -6C8 -12 18 -12 18 -6C18 0 8 1 7 -3C5 -1 0 -1 -3 -4Z" fill="{c2}"/>
</g>
""", c="#B07A4E", c2="#5E3730")

prop("egg-cracked", 66, 84, """
<path d="M-31 -34C-31 -58 -16 -83 0 -83C16 -83 31 -58 31 -34C31 -14 18 0 0 0C-18 0 -31 -14 -31 -34Z" fill="{c}"/>
<path d="M10 -80C22 -72 31 -52 31 -34C31 -14 18 0 0 0C-6 0 -11 -1 -15 -4C14 -8 24 -40 10 -80Z" fill="{c-}"/>
<path d="M-31 -40L-18 -48L-10 -36L2 -50L10 -38L20 -48L31 -40L30 -35L20 -42L10 -31L1 -43L-10 -29L-18 -41L-31 -34Z" fill="#6B4A3E"/>
<path d="M2 -50L-2 -60L4 -66M-10 -30L-14 -20L-8 -14M20 -42L22 -32" stroke="#6B4A3E" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-14" cy="-62" rx="5" ry="9" fill="{c++}" transform="rotate(24 -14 -62)"/>
""", c="#FBEAD2")

prop("eggs-nest", 156, 84, """
<path d="M-66 -44C-60 -56 60 -56 66 -44L50 -28H-50Z" fill="{c--}"/>
<path d="M-44 -40C-46 -60 -34 -76 -24 -76C-12 -76 -2 -58 -4 -40ZM8 -40C4 -60 14 -76 26 -76C38 -76 48 -60 44 -40Z" fill="{c2-}"/>
<path d="M-44 -40C-46 -60 -34 -76 -26 -76C-16 -74 -10 -58 -14 -40ZM8 -40C4 -60 14 -76 24 -76C34 -74 40 -58 36 -40Z" fill="{c2}"/>
<path d="M-20 -36C-22 -62 -10 -82 0 -82C12 -82 22 -62 20 -36Z" fill="{c2}"/>
<path d="M4 -81C14 -78 22 -58 20 -36H6C14 -54 12 -70 4 -81Z" fill="{c2-}"/>
<path d="M-8 -66a2 2 0 1 0 .1 0ZM2 -56a2 2 0 1 0 .1 0ZM-10 -50a2 2 0 1 0 .1 0ZM-32 -58a2 2 0 1 0 .1 0ZM30 -62a2 2 0 1 0 .1 0ZM26 -52a2 2 0 1 0 .1 0Z" fill="#7FA9B8"/>
<path d="M-72 -42C-50 -30 50 -30 72 -42C72 -14 44 0 0 0C-44 0 -72 -14 -72 -42Z" fill="{c}"/>
<path d="M72 -42C72 -14 44 0 0 0C-22 0 -40 -4 -53 -10C10 -4 50 -16 72 -42Z" fill="{c-}"/>
<path d="M-60 -26C-30 -12 10 -20 40 -24M-44 -12C-14 -2 30 -10 56 -26M-30 -28C0 -22 20 -28 58 -32" stroke="{c--}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-64 -34C-40 -24 -10 -26 10 -24M-50 -20C-30 -10 0 -10 24 -16M-20 -7C0 -4 20 -6 36 -12" stroke="{c+}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-66 -38L-77 -46M66 -38L77 -48M52 -16L64 -12M-54 -14L-66 -10" stroke="{c}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="#A87A4E", c2="#BFE3E8")

prop("feather", 60, 110, """
<path d="M-14 -20C-34 -50 -20 -92 24 -109C34 -74 26 -38 -2 -18Z" fill="{c}"/>
<path d="M24 -109C34 -74 26 -38 -2 -18L-10 -19C6 -50 16 -80 24 -109Z" fill="{c-}"/>
<path d="M-26 -56L-10 -48L-24 -50ZM30 -72L14 -64L30 -66Z" fill="#EFEAFB"/>
<path d="M-20 -2C-10 -36 4 -72 22 -104" stroke="{c2}" stroke-width="3.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-20 -40L-8 -34M-18 -64L2 -56M-6 -82L10 -74" stroke="{c++}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
""", c="#8FA3FF", c2="cream", desc="pat")

prop("seashell", 84, 76, """
<path d="M-16 -14L-24 -2C-24 0 24 0 24 -2L16 -14Z" fill="{c-}"/>
<path d="M0 -6C-20 -8 -40 -30 -40 -48C-36 -54 -32 -52 -30 -54C-28 -64 -20 -64 -16 -64C-12 -74 -4 -72 0 -74C4 -72 12 -74 16 -64C20 -64 28 -64 30 -54C32 -52 36 -54 40 -48C40 -30 20 -8 0 -6Z" fill="{c}"/>
<path d="M16 -64C20 -64 28 -64 30 -54C32 -52 36 -54 40 -48C40 -30 20 -8 0 -6C10 -20 16 -44 16 -64Z" fill="{c-}"/>
<path d="M-2 -10L-30 -50M-1 -12L-16 -61M0 -12V-68M1 -12L16 -61M2 -10L30 -50" stroke="{c--}" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<ellipse cx="-24" cy="-48" rx="4" ry="7" fill="{c++}" opacity=".7" transform="rotate(-30 -24 -48)"/>
""", c="#FFB9A3", desc="dengiz chig'anog'i")
