"""Sport, o'yinchoq, musiqa asboblari, ish qurollari va o'yin-kulgi buyumlari."""
from ..core import prop

# --- to'plar va sport ------------------------------------------------------------------------------------------

_PATCH = '<path d="M0 -20L11 -26L9 -30A31 31 0 0 0 -9 -30L-11 -26ZM11 -26L21 -19M0 -11V-20"'

prop("football", 64, 64, f"""
<circle cx="0" cy="-32" r="32" fill="{{c}}"/>
<g transform="translate(0 -32) rotate(12)" fill="{{c2}}" stroke="{{c2}}" stroke-width="2" stroke-linejoin="round">
<path d="M0 -11L10 -3L6 9H-6L-10 -3Z"/>
{_PATCH}/>{_PATCH} transform="rotate(72)"/>{_PATCH} transform="rotate(144)"/>{_PATCH} transform="rotate(216)"/>{_PATCH} transform="rotate(288)"/></g>
<path d="M14 -61A32 32 0 1 1 -20 -7C10 -4 26 -30 14 -61Z" fill="#2B1F5C" opacity=".14"/>
<ellipse cx="-15" cy="-48" rx="6" ry="4" fill="#FFFFFF" opacity=".8" transform="rotate(-40 -15 -48)"/>
""", c="white", c2="charcoal", desc="futbol to'pi")

prop("basketball", 64, 64, """
<circle cx="0" cy="-32" r="32" fill="{c}"/>
<path d="M14 -61A32 32 0 1 1 -20 -7C10 -4 26 -30 14 -61Z" fill="{c-}"/>
<path d="M0 -63V-1M-31 -32H31M-22 -54C-7 -42 -7 -22 -22 -10M22 -54C7 -42 7 -22 22 -10" stroke="{c2}" stroke-width="3" fill="none" transform="rotate(20 0 -32)"/>
<ellipse cx="-16" cy="-49" rx="7" ry="4" fill="{c++}" opacity=".8" transform="rotate(-40 -16 -49)"/>
""", c="#F58B45", c2="#5A3348", desc="basketbol to'pi")

prop("tennis-ball", 44, 44, """
<circle cx="0" cy="-22" r="22" fill="{c}"/>
<path d="M10 -42A22 22 0 1 1 -14 -5C8 -3 18 -20 10 -42Z" fill="{c-}"/>
<path d="M-17 -35C-4 -33 -2 -12 -13 -5M17 -36C7 -31 6 -14 18 -10" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" fill="none"/>
<ellipse cx="-4" cy="-37" rx="5" ry="3" fill="{c++}" opacity=".8" transform="rotate(-20 -4 -37)"/>
""", c="#CBE04F", desc="tennis to'pi")

prop("volleyball", 64, 64, """
<circle cx="0" cy="-32" r="32" fill="{c}"/>
<g transform="translate(0 -32)"><path d="M0 0C6 -12 4 -24 -4 -32A32 32 0 0 1 29 12C19 15 7 11 0 0Z" fill="{c2}"/>
<path d="M0 0C6 -12 4 -24 -4 -32A32 32 0 0 1 29 12C19 15 7 11 0 0Z" fill="{c3}" transform="rotate(120)"/>
<g stroke="{c--}" stroke-width="2" fill="none"><path d="M-4 -32C4 -24 6 -12 0 0M4 -12C12 -1 22 1 32 -1M3 -22C10 -13 18 -13 28 -16"/>
<path d="M-4 -32C4 -24 6 -12 0 0M4 -12C12 -1 22 1 32 -1M3 -22C10 -13 18 -13 28 -16" transform="rotate(120)"/>
<path d="M-4 -32C4 -24 6 -12 0 0M4 -12C12 -1 22 1 32 -1M3 -22C10 -13 18 -13 28 -16" transform="rotate(240)"/></g></g>
<path d="M14 -61A32 32 0 1 1 -20 -7C10 -4 26 -30 14 -61Z" fill="#2B1F5C" opacity=".13"/>
<ellipse cx="-17" cy="-49" rx="6" ry="3" fill="#FFFFFF" opacity=".8" transform="rotate(-42 -17 -49)"/>
""", c="white", c2="yellow", c3="blue", desc="voleybol to'pi")

prop("tennis-racket", 74, 168, """
<ellipse cx="0" cy="-122" rx="31" ry="41" fill="#FFFFFF" opacity=".35"/>
<path d="M0 -162V-81M-10 -160V-83M10 -160V-83M-20 -152V-91M20 -152V-91M-30 -122H30M-29 -133H29M-29 -111H29M-26 -144H26M-26 -100H26M-18 -155H18M-18 -89H18" stroke="#FFFFFF" stroke-width="2"/>
<path d="M-18 -86C-12 -74 -5 -68 -3 -56M18 -86C12 -74 5 -68 3 -56" stroke="{c-}" stroke-width="7" stroke-linecap="round" fill="none"/>
<ellipse cx="0" cy="-122" rx="33" ry="42" fill="none" stroke="{c}" stroke-width="8"/>
<path d="M14 -160C36 -148 40 -108 20 -88" stroke="{c-}" stroke-width="8" stroke-linecap="round" fill="none"/>
<path d="M-32 -134C-30 -148 -22 -158 -12 -162" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
<rect x="-7" y="-62" width="14" height="62" rx="5" fill="{c2}"/>
<path d="M-7 -44L7 -50M-7 -32L7 -38M-7 -20L7 -26M-7 -8L7 -14" stroke="{c2+}" stroke-width="3"/>
""", hold=(0, -28), c="red", c2="charcoal", desc="tennis raketkasi, dastasi pastda")

prop("baseball-bat", 28, 176, """
<path d="M-5 -6V-54C-5 -84 -13 -114 -13 -152C-13 -168 -7 -176 0 -176C7 -176 13 -168 13 -152C13 -114 5 -84 5 -54V-6Z" fill="{c}"/>
<path d="M2 -176C8 -175 13 -167 13 -152C13 -114 5 -84 5 -54V-6H1C1 -60 7 -110 6 -150C6 -164 5 -172 2 -176Z" fill="{c-}"/>
<path d="M-7 -152C-7 -160 -5 -166 -2 -169" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-5 -54H5V-6H-5Z" fill="{c2}"/><path d="M-5 -42L5 -48M-5 -30L5 -36M-5 -18L5 -24" stroke="{c2+}" stroke-width="2"/>
<rect x="-10" y="-8" width="20" height="8" rx="4" fill="{c-}"/>
""", hold=(0, -28), c="#D9A066", c2="navy", desc="beysbol tayog'i, dastasi pastda")

prop("badminton-shuttle", 60, 76, """
<path d="M-11 -24L-30 -66Q-26 -76 -20 -68Q-15 -78 -10 -70Q-5 -79 0 -71Q5 -79 10 -70Q15 -78 20 -68Q26 -76 30 -66L11 -24Z" fill="{c}"/>
<path d="M4 -24L10 -70Q15 -78 20 -68Q26 -76 30 -66L11 -24Z" fill="{c-}"/>
<path d="M-8 -26L-20 -66M-4 -26L-10 -68M0 -26V-69M4 -26L10 -68M8 -26L20 -66M-22 -48Q0 -40 22 -48M-17 -37Q0 -31 17 -37" stroke="#B9B6CF" stroke-width="2" fill="none"/>
<path d="M-13 -18H13V-12C13 4 -13 4 -13 -12Z" fill="{c3}"/><path d="M5 -18H13V-12C13 -4 8 -1 2 0C6 -5 6 -12 5 -18Z" fill="{c3-}"/>
<rect x="-14" y="-27" width="28" height="10" rx="4" fill="{c2}"/><path d="M5 -27H10Q14 -27 14 -23V-21Q14 -17 10 -17H5Z" fill="{c2-}"/>
""", c="white", c2="red", c3="cream", desc="badminton voloni")

prop("football-goal", 360, 184, """
<path d="M-172 -176H172L148 -158V-24H-148V-158Z" fill="{c2}" opacity=".16"/><path d="M-172 -176L-148 -158V-24L-172 -2ZM172 -176L148 -158V-24L172 -2Z" fill="{c2}" opacity=".2"/>
<path d="M-124 -158V-24M-100 -158V-24M-76 -158V-24M-52 -158V-24M-26 -158V-24M0 -158V-24M26 -158V-24M52 -158V-24M76 -158V-24M100 -158V-24M124 -158V-24M-160 -168V-14M160 -168V-14M-172 -146L-148 -136H148L172 -146M-172 -120L-148 -114H148L172 -120M-172 -92L-148 -92H148L172 -92M-172 -64L-148 -69H148L172 -64M-172 -34L-148 -46H148L172 -34M-172 -176L-148 -158H148L172 -176M-124 -158L-144 -176M-76 -158L-88 -176M-26 -158L-30 -176M26 -158L30 -176M76 -158L88 -176M124 -158L144 -176" stroke="{c2}" stroke-width="2" fill="none" opacity=".6"/>
<path d="M-172 -3L-148 -24H148L172 -3M-148 -24V-158M148 -24V-158" stroke="{c-}" stroke-width="5" stroke-linejoin="round" fill="none"/>
<path d="M-174 -4V-178H174V-4" stroke="{c}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<path d="M-170 0V-174H168M178 -178V0" stroke="{c-}" stroke-width="4" stroke-linejoin="round" fill="none"/>
""", shadow=1, c="white", c2="#7E86B8", desc="futbol darvozasi, to'rli")

prop("basketball-hoop", 184, 390, """
<path d="M-46 0Q-44 -16 -28 -16H28Q44 -16 46 0Z" fill="{c3-}"/><rect x="-8" y="-290" width="16" height="280" fill="{c3}"/><path d="M2 -290H8V-10H2Z" fill="{c3-}"/>
<rect x="-92" y="-390" width="184" height="122" rx="10" fill="{c}"/><path d="M76 -390H82Q92 -390 92 -380V-278Q92 -268 82 -268H76Z" fill="{c-}"/>
<rect x="-83" y="-381" width="166" height="104" rx="4" fill="none" stroke="{c2}" stroke-width="5"/><rect x="-29" y="-344" width="58" height="44" rx="2" fill="none" stroke="{c2}" stroke-width="5"/>
<path d="M-10 -292H10V-276H-10Z" fill="{c3-}"/>
<path d="M-32 -276L-19 -222H19L32 -276Z" fill="#FFFFFF" opacity=".45"/>
<path d="M-32 -276L-8 -222M-18 -270L8 -222M0 -268L19 -224M18 -270L22 -236M32 -276L8 -222M18 -270L-8 -222M0 -268L-19 -224M-18 -270L-22 -236M-19 -222H19" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" fill="none"/>
<ellipse cx="0" cy="-276" rx="35" ry="8" fill="none" stroke="{c2-}" stroke-width="7"/><path d="M-35 -276C-34 -265 34 -265 35 -276" stroke="{c2}" stroke-width="7" stroke-linecap="round" fill="none"/>
""", shadow=1, c="ivory", c2="#F2703D", c3="#7E86A8", desc="basketbol savati, tik turgan; halqa y=-276")

prop("dumbbell", 104, 50, """
<rect x="-26" y="-31" width="52" height="12" rx="4" fill="{c2}"/><path d="M-26 -24H26V-19H-26Z" fill="{c2-}"/>
<rect x="-52" y="-39" width="14" height="28" rx="5" fill="{c-}"/><rect x="38" y="-39" width="14" height="28" rx="5" fill="{c--}"/>
<rect x="-44" y="-50" width="22" height="50" rx="7" fill="{c}"/><rect x="22" y="-50" width="22" height="50" rx="7" fill="{c}"/>
<path d="M-30 -50H-29Q-22 -50 -22 -43V-7Q-22 0 -29 0H-30ZM36 -50H37Q44 -50 44 -43V-7Q44 0 37 0H36Z" fill="{c-}"/>
<path d="M-38 -42V-24M28 -42V-24" stroke="{c++}" stroke-width="4" stroke-linecap="round" opacity=".7"/>
<path d="M-10 -31V-19M0 -31V-19M10 -31V-19" stroke="{c2--}" stroke-width="2"/>
""", hold=(0, -25), c="violet", c2="silver", desc="gantel")

prop("barbell", 330, 104, """
<rect x="-165" y="-56" width="330" height="8" rx="4" fill="{c3-}"/><path d="M-160 -55H160" stroke="{c3++}" stroke-width="2"/>
<rect x="-154" y="-82" width="16" height="60" rx="6" fill="{c2}"/><rect x="138" y="-82" width="16" height="60" rx="6" fill="{c2}"/>
<path d="M-144 -82Q-138 -82 -138 -76V-28Q-138 -22 -144 -22ZM148 -82Q154 -82 154 -76V-28Q154 -22 148 -22Z" fill="{c2-}"/>
<rect x="-137" y="-104" width="22" height="104" rx="8" fill="{c}"/><rect x="115" y="-104" width="22" height="104" rx="8" fill="{c}"/>
<path d="M-123 -104Q-115 -104 -115 -96V-8Q-115 0 -123 0ZM129 -104Q137 -104 137 -96V-8Q137 0 129 0Z" fill="{c-}"/>
<path d="M-131 -94V-60M121 -94V-60" stroke="{c++}" stroke-width="4" stroke-linecap="round" opacity=".7"/>
<rect x="-114" y="-61" width="12" height="18" rx="4" fill="{c3}"/><rect x="102" y="-61" width="12" height="18" rx="4" fill="{c3}"/>
<path d="M-70 -56H-36V-48H-70ZM36 -56H70V-48H36Z" fill="{c3--}"/>
""", hold=(0, -52), c="red", c2="blue", c3="#AEB4CC", desc="shtanga, ikki qo'lda ko'tariladi")

prop("whistle", 92, 58, """
<path d="M30 -40C42 -52 48 -36 42 -26C38 -16 44 -8 46 -4" stroke="{c2}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-40 -54H8A27 27 0 1 1 -18 -34H-40Q-46 -34 -46 -40V-48Q-46 -54 -40 -54Z" fill="{c}"/>
<path d="M8 -54A27 27 0 1 1 -16 -15C12 -4 30 -28 18 -52C15 -53 12 -54 8 -54Z" fill="{c-}"/>
<path d="M-14 -54H4L-6 -42H-14Z" fill="#35314F"/><path d="M-46 -40V-48Q-46 -54 -40 -54H-36V-34H-40Q-46 -34 -46 -40Z" fill="{c-}"/>
<circle cx="8" cy="-27" r="13" fill="{c--}"/><circle cx="6" cy="-29" r="8" fill="{c++}"/>
<circle cx="30" cy="-41" r="5" fill="none" stroke="#A9AFC8" stroke-width="3"/>
""", hold=(-20, -40), c="amber", c2="red", desc="hushtak, og'izga qo'yiladigan uchi chapda")

prop("chess-board", 232, 134, """
<path d="M-116 -20H116V-6Q116 0 110 0H-110Q-116 0 -116 -6Z" fill="{c2--}"/><path d="M-86 -88H86L116 -20Q116 -12 110 -12H-110Q-116 -12 -116 -20Z" fill="{c2}"/>
<path d="M-108 -16H108L80 -82H-80Z" fill="{c}"/>
<path d="M-108 -16H-81L-78 -27H-103ZM-54 -16H-27L-26 -27H-52ZM0 -16H27L26 -27H0ZM54 -16H81L78 -27H52ZM-78 -27H-52L-50 -36H-74ZM-26 -27H0L0 -36H-25ZM26 -27H52L50 -36H25ZM78 -27H103L99 -36H74ZM-99 -36H-74L-72 -46H-95ZM-50 -36H-25L-24 -46H-48ZM0 -36H25L24 -46H0ZM50 -36H74L72 -46H48ZM-72 -46H-48L-46 -54H-69ZM-24 -46H0L0 -54H-23ZM24 -46H48L46 -54H23ZM72 -46H95L92 -54H69ZM-92 -54H-69L-66 -62H-89ZM-46 -54H-23L-22 -62H-44ZM0 -54H23L22 -62H0ZM46 -54H69L66 -62H44ZM-66 -62H-44L-43 -69H-64ZM-22 -62H0L0 -69H-21ZM22 -62H44L43 -69H21ZM66 -62H89L86 -69H64ZM-86 -69H-64L-62 -76H-83ZM-43 -69H-21L-21 -76H-41ZM0 -69H21L21 -76H0ZM43 -69H64L62 -76H41ZM-62 -76H-41L-40 -82H-60ZM-21 -76H0L0 -82H-20ZM21 -76H41L40 -82H20ZM62 -76H83L80 -82H60Z" fill="{c2-}"/>
<path d="M-62 -68C-58 -78 -58 -86 -60 -92H-42C-44 -86 -44 -78 -40 -68ZM31 -70C35 -78 35 -84 33 -90H49C47 -84 47 -78 51 -70Z" fill="{c3}"/><circle cx="-51" cy="-96" r="9" fill="{c3}"/><circle cx="41" cy="-94" r="8" fill="{c3}"/>
<path d="M-4 -58C2 -76 1 -92 -2 -106H22C19 -92 18 -76 24 -58ZM7 -134H13V-128H18V-122H13V-114H7V-122H2V-128H7ZM-4 -116H24L20 -104H0Z" fill="{c3}"/><path d="M12 -106H22C19 -92 18 -76 24 -58H14C16 -76 15 -92 12 -106Z" fill="{c3-}"/>
<path d="M-84 -26C-79 -40 -79 -48 -82 -56H-60C-63 -48 -63 -40 -58 -26ZM52 -28C57 -42 57 -50 54 -58H76C73 -50 73 -42 78 -28Z" fill="#FFFFFF"/><circle cx="-71" cy="-62" r="11" fill="#FFFFFF"/><circle cx="65" cy="-64" r="11" fill="#FFFFFF"/>
<path d="M-70 -56H-60C-63 -48 -63 -40 -58 -26H-67C-65 -36 -66 -48 -70 -56ZM66 -58H76C73 -50 73 -42 78 -28H69C71 -38 70 -50 66 -58Z" fill="#D9D3E6"/>
""", c="cream", c2="#B07A52", c3="#4A4468", desc="shaxmat taxtasi, donalari bilan")

prop("chess-king", 54, 116, """
<path d="M-5 -116H5V-109H12V-100H5V-88H-5V-100H-12V-109H-5Z" fill="{c}"/>
<path d="M-12 -68L-19 -90Q-10 -96 0 -96Q10 -96 19 -90L12 -68Z" fill="{c}"/><path d="M4 -96Q12 -95 19 -90L12 -68H4Z" fill="{c-}"/>
<path d="M-14 -20C-7 -38 -7 -54 -11 -66H11C7 -54 7 -38 14 -20Z" fill="{c}"/><path d="M3 -66H11C7 -54 7 -38 14 -20H5C6 -36 6 -52 3 -66Z" fill="{c-}"/>
<rect x="-17" y="-73" width="34" height="9" rx="4" fill="{c+}"/><rect x="-21" y="-24" width="42" height="12" rx="6" fill="{c+}"/>
<rect x="-27" y="-14" width="54" height="14" rx="6" fill="{c}"/><path d="M10 -14H21Q27 -14 27 -8V-6Q27 0 21 0H10Z" fill="{c-}"/>
<path d="M-7 -60C-4 -50 -4 -40 -7 -28" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="#4A4468", desc="shaxmat shohi")

prop("dice", 112, 70, """
<path d="M-24 -66L6 -52L-24 -38L-54 -52Z" fill="{c}" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>
<path d="M-54 -50L-25 -36V-3L-54 -17Z" fill="{c-}" stroke="{c-}" stroke-width="4" stroke-linejoin="round"/><path d="M6 -50L-23 -36V-3L6 -17Z" fill="{c--}" stroke="{c--}" stroke-width="4" stroke-linejoin="round"/>
<ellipse cx="-24" cy="-52" rx="7" ry="4" fill="{c2}"/><g fill="{c3}"><ellipse cx="-47" cy="-39" rx="3" ry="4"/><ellipse cx="-39" cy="-27" rx="3" ry="4"/><ellipse cx="-32" cy="-15" rx="3" ry="4"/><ellipse cx="-16" cy="-31" rx="3" ry="4"/><ellipse cx="-1" cy="-24" rx="3" ry="4"/></g>
<g transform="rotate(-12 34 -20)"><rect x="14" y="-40" width="40" height="40" rx="8" fill="{c2}"/><path d="M46 -40Q54 -40 54 -32V-8Q54 0 46 0H22Q14 0 14 -8C36 -6 46 -16 46 -40Z" fill="{c2-}"/><g fill="#FFFFFF"><circle cx="24" cy="-30" r="4"/><circle cx="44" cy="-30" r="4"/><circle cx="34" cy="-20" r="4"/><circle cx="24" cy="-10" r="4"/><circle cx="44" cy="-10" r="4"/></g></g>
""", c="white", c2="red", c3="charcoal", desc="ikkita o'yin soqqasi")

prop("playing-cards", 134, 90, """
<g transform="rotate(-34 0 10)"><rect x="-22" y="-84" width="42" height="62" rx="5" fill="{c}" stroke="{c-}" stroke-width="2"/><path d="M-5 -70C3 -64 7 -60 7 -54C7 -48 0 -47 -3 -51L0 -44H-10L-7 -51C-10 -47 -17 -48 -17 -54C-17 -60 -13 -64 -5 -70Z" fill="{c3}"/></g>
<rect x="-24" y="-88" width="42" height="62" rx="5" fill="{c}" stroke="{c-}" stroke-width="2"/><path d="M-7 -78L3 -63L-7 -48L-17 -63Z" fill="{c2}"/>
<g transform="rotate(32 0 10)"><rect x="-22" y="-84" width="42" height="62" rx="5" fill="{c}" stroke="{c-}" stroke-width="2"/><path d="M-1 -40C-14 -49 -15 -55 -14 -59C-12 -65 -4 -65 -1 -58C2 -65 10 -65 12 -59C13 -55 12 -49 -1 -40Z" fill="{c2}"/><circle cx="-15" cy="-77" r="3" fill="{c2}"/><circle cx="13" cy="-29" r="3" fill="{c2}"/></g>
""", hold=(0, -16), c="white", c2="red", c3="charcoal", desc="yelpig'ich qilib tutilgan qartalar")

# --- o'yinchoqlar ----------------------------------------------------------------------------------------------

prop("kite", 150, 262, """
<path d="M-16 -186C0 -130 24 -70 60 -4" stroke="#8E8AA8" stroke-width="2" fill="none"/>
<path d="M4 -122C-20 -104 -4 -84 -26 -72C-50 -60 -34 -36 -58 -22" stroke="{c2}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-15 -96L-1 -98L-5 -84ZM-15 -96L-26 -92L-24 -106ZM-42 -58L-30 -62L-34 -48ZM-42 -58L-54 -54L-52 -68ZM-58 -22L-46 -24L-50 -10ZM-58 -22L-70 -18L-68 -32Z" fill="{c3}"/>
<g transform="rotate(-12 0 -122)"><path d="M0 -262L-48 -204H0Z" fill="{c}"/><path d="M0 -262L48 -204H0Z" fill="{c2}"/><path d="M-48 -204L0 -122V-204Z" fill="{c2-}"/><path d="M48 -204L0 -122V-204Z" fill="{c-}"/>
<path d="M0 -260V-124M-46 -204H46" stroke="#FFFFFF" stroke-width="3" opacity=".8"/><path d="M-8 -242L-30 -215" stroke="{c++}" stroke-width="4" stroke-linecap="round" opacity=".8"/></g>
""", hold=(58, -8), c="coral", c2="yellow", c3="teal", desc="varrak; ipi qo'lga (o'ng pastda) keladi")

_BALLOON = ('<path d="M0 0L-6 7H6Z" fill="{%s-}"/><path d="M0 2C-20 -4 -30 -22 -30 -40C-30 -60 -16 -72 0 -72C16 -72 30 -60 30 -40C30 -22 20 -4 0 2Z" fill="{%s}"/>'
            '<path d="M12 -70C24 -65 30 -54 30 -40C30 -22 20 -4 0 2C18 -16 24 -46 12 -70Z" fill="{%s-}"/>'
            '<ellipse cx="-14" cy="-52" rx="5" ry="10" fill="{%s++}" opacity=".85" transform="rotate(24 -14 -52)"/>')


def _balloon(key):
    return _BALLOON % ((key,) * 4)


prop("balloon", 64, 166, f"""
<path d="M0 -88C-12 -62 10 -40 0 -2" stroke="#8E8AA8" stroke-width="2" stroke-linecap="round" fill="none"/>
<g transform="translate(0 -94)">{_balloon("c")}</g>
""", hold=(0, -8), c="red", desc="bitta havo shari, ipi pastda")

prop("balloons", 176, 252, f"""
<path d="M-52 -124Q-30 -80 0 -48L0 0M52 -126Q30 -80 0 -48M-26 -164Q-14 -100 0 -48M28 -168Q14 -100 0 -48M0 -106V-48" stroke="#8E8AA8" stroke-width="2" fill="none"/>
<g transform="translate(-26 -172) rotate(-8)">{_balloon("c2")}</g><g transform="translate(28 -176) rotate(8)">{_balloon("c")}</g>
<g transform="translate(-52 -132) rotate(-14)">{_balloon("c3")}</g><g transform="translate(52 -134) rotate(14)">{_balloon("c4")}</g><g transform="translate(0 -112)">{_balloon("c5")}</g>
<path d="M0 -48L-10 -55V-41ZM0 -48L10 -55V-41Z" fill="{{c}}"/>
""", hold=(0, -12), c="red", c2="yellow", c3="blue", c4="green", c5="violet", desc="bir dasta havo sharlari")

prop("doll", 84, 132, """
<path d="M-26 -108C-44 -104 -42 -78 -34 -66M26 -108C44 -104 42 -78 34 -66" stroke="{c2}" stroke-width="13" stroke-linecap="round" fill="none"/>
<rect x="-16" y="-32" width="12" height="28" rx="5" fill="#FFFFFF"/><rect x="4" y="-32" width="12" height="28" rx="5" fill="#FFFFFF"/><path d="M-16 -24H-4M-16 -15H-4M4 -24H16M4 -15H16" stroke="{c}" stroke-width="4"/>
<rect x="-20" y="-9" width="18" height="9" rx="4" fill="{c2--}"/><rect x="2" y="-9" width="18" height="9" rx="4" fill="{c2--}"/>
<path d="M-14 -68L-32 -46M14 -68L32 -46" stroke="{c}" stroke-width="12" stroke-linecap="round"/><circle cx="-34" cy="-43" r="6" fill="#FFD3B0"/><circle cx="34" cy="-43" r="6" fill="#FFD3B0"/>
<path d="M-14 -74H14L30 -30Q0 -20 -30 -30Z" fill="{c}"/><path d="M4 -74H14L30 -30Q22 -27 12 -26Z" fill="{c-}"/><path d="M-11 -70H11L16 -38Q0 -33 -16 -38Z" fill="#FFFFFF" opacity=".85"/>
<circle cx="0" cy="-100" r="27" fill="#FFD3B0"/><path d="M-28 -98C-32 -140 32 -140 28 -98C20 -102 12 -110 8 -118C-2 -108 -16 -102 -28 -98Z" fill="{c2}"/>
<circle cx="-9" cy="-95" r="4" fill="#35314F"/><circle cx="11" cy="-95" r="4" fill="#35314F"/><circle cx="-17" cy="-86" r="5" fill="#F59CBB" opacity=".7"/><circle cx="19" cy="-86" r="5" fill="#F59CBB" opacity=".7"/>
<path d="M-5 -84Q1 -78 7 -84" stroke="#B5485F" stroke-width="3" stroke-linecap="round" fill="none"/><path d="M-22 -118L-34 -126V-108ZM-22 -118L-10 -126V-110Z" fill="{c}"/>
""", hold=(0, -56), c="pink", c2="#B5673F", desc="latta qo'g'irchoq")

prop("teddy", 100, 112, """
<circle cx="-25" cy="-98" r="13" fill="{c}"/><circle cx="25" cy="-98" r="13" fill="{c-}"/><circle cx="-25" cy="-98" r="7" fill="{c2}"/><circle cx="25" cy="-98" r="7" fill="{c2-}"/>
<ellipse cx="0" cy="-32" rx="30" ry="30" fill="{c}"/><path d="M12 -59C36 -48 36 -10 8 -3C22 -18 24 -42 12 -59Z" fill="{c-}"/><ellipse cx="-2" cy="-29" rx="18" ry="19" fill="{c2}"/>
<ellipse cx="-34" cy="-40" rx="9" ry="17" fill="{c}" transform="rotate(28 -34 -40)"/><ellipse cx="34" cy="-40" rx="9" ry="17" fill="{c-}" transform="rotate(-28 34 -40)"/>
<circle cx="-30" cy="-14" r="15" fill="{c+}"/><circle cx="30" cy="-14" r="15" fill="{c}"/><circle cx="-31" cy="-13" r="8" fill="{c2}"/><circle cx="31" cy="-13" r="8" fill="{c2}"/>
<ellipse cx="0" cy="-80" rx="32" ry="27" fill="{c}"/><path d="M14 -104C36 -94 40 -66 12 -55C24 -68 26 -90 14 -104Z" fill="{c-}"/><ellipse cx="0" cy="-71" rx="14" ry="11" fill="{c2}"/>
<circle cx="-13" cy="-85" r="4" fill="#35314F"/><circle cx="13" cy="-85" r="4" fill="#35314F"/><ellipse cx="0" cy="-76" rx="5" ry="4" fill="#35314F"/><path d="M0 -72V-68M-6 -67Q0 -62 6 -67" stroke="#35314F" stroke-width="2" stroke-linecap="round" fill="none"/>
<path d="M0 -52L-16 -60V-43ZM0 -52L16 -60V-43Z" fill="{c3}"/><circle cx="0" cy="-52" r="5" fill="{c3-}"/>
""", c="#C08552", c2="#F3D3A8", c3="red", desc="ayiqcha o'yinchoq, o'tirgan")

prop("toy-car", 124, 78, """
<path d="M-32 -46C-28 -68 -20 -76 -4 -76H8C24 -76 34 -64 40 -46Z" fill="{c}"/><path d="M-22 -48C-20 -60 -14 -67 -4 -67H0V-48ZM7 -48V-67H9C20 -67 26 -58 30 -48Z" fill="#CFEBFA"/>
<path d="M-62 -30C-62 -44 -52 -50 -38 -50H36C54 -50 62 -40 62 -26V-20Q62 -12 54 -12H-54Q-62 -12 -62 -20Z" fill="{c}"/><path d="M-62 -24H62V-20Q62 -12 54 -12H-54Q-62 -12 -62 -20Z" fill="{c-}"/>
<circle cx="55" cy="-34" r="6" fill="#FFF1D6"/><path d="M-46 -43H-20" stroke="{c++}" stroke-width="4" stroke-linecap="round"/><path d="M-2 -40L2 -33L10 -32L4 -27L6 -19L-2 -23L-9 -19L-7 -27L-13 -32L-5 -33Z" fill="{c2}"/>
<circle cx="-34" cy="-16" r="16" fill="#4A4763"/><circle cx="34" cy="-16" r="16" fill="#4A4763"/><circle cx="-34" cy="-16" r="8" fill="{c2}"/><circle cx="34" cy="-16" r="8" fill="{c2}"/><circle cx="-34" cy="-16" r="3" fill="{c2--}"/><circle cx="34" cy="-16" r="3" fill="{c2--}"/>
""", c="red", c2="yellow", desc="o'yinchoq mashina, o'ngga qarab")

prop("toy-blocks", 128, 116, """
<rect x="-62" y="-58" width="60" height="58" rx="7" fill="{c}"/><path d="M-14 -58H-9Q-2 -58 -2 -51V-7Q-2 0 -9 0H-14Z" fill="{c-}"/><rect x="-54" y="-50" width="40" height="42" rx="4" fill="{c++}"/><circle cx="-34" cy="-29" r="13" fill="{c}"/>
<rect x="2" y="-58" width="60" height="58" rx="7" fill="{c2}"/><path d="M50 -58H55Q62 -58 62 -51V-7Q62 0 55 0H50Z" fill="{c2-}"/><rect x="10" y="-50" width="40" height="42" rx="4" fill="{c2++}"/><path d="M30 -44L45 -17H15Z" fill="{c2}" stroke="{c2}" stroke-width="3" stroke-linejoin="round"/>
<g transform="rotate(-7 0 -58)"><rect x="-31" y="-116" width="58" height="57" rx="7" fill="{c3}"/><path d="M15 -116H20Q27 -116 27 -109V-66Q27 -59 20 -59H15Z" fill="{c3-}"/><rect x="-24" y="-109" width="40" height="42" rx="4" fill="{c3++}"/><path d="M-4 -104L1 -93L13 -92L4 -84L7 -72L-4 -78L-15 -72L-12 -84L-21 -92L-9 -93Z" fill="{c3-}"/></g>
""", c="blue", c2="coral", c3="yellow", desc="shakl tushirilgan uchta kubik")

prop("block-tower", 84, 212, """
<rect x="-40" y="-44" width="80" height="44" rx="6" fill="{c}"/><path d="M26 -44H34Q40 -44 40 -38V-6Q40 0 34 0H26Z" fill="{c-}"/>
<rect x="-30" y="-86" width="58" height="42" rx="6" fill="{c2}"/><path d="M15 -86H22Q28 -86 28 -80V-50Q28 -44 22 -44H15Z" fill="{c2-}"/><circle cx="-6" cy="-65" r="11" fill="{c2++}"/>
<path d="M-38 -88V-96Q-38 -124 0 -124Q38 -124 38 -96V-88Q38 -86 36 -86H18Q17 -104 0 -104Q-17 -104 -18 -86H-36Q-38 -86 -38 -88Z" fill="{c3}"/><path d="M12 -123Q38 -119 38 -96V-88Q38 -86 36 -86H26C30 -102 24 -116 12 -123Z" fill="{c3-}"/>
<g transform="rotate(4 0 -124)"><rect x="-24" y="-166" width="46" height="42" rx="6" fill="{c4}"/><path d="M10 -166H16Q22 -166 22 -160V-130Q22 -124 16 -124H10Z" fill="{c4-}"/></g>
<path d="M4 -208L34 -166H-28Z" fill="{c5}" stroke="{c5}" stroke-width="6" stroke-linejoin="round"/><path d="M4 -208L34 -166H14Z" fill="{c5-}" stroke="{c5-}" stroke-width="6" stroke-linejoin="round"/>
<path d="M-32 -36H-6M-22 -79H-14M-18 -158H-6" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".5"/>
""", c="blue", c2="yellow", c3="green", c4="violet", c5="red", desc="yog'och kubiklardan minora")

prop("toy-train", 226, 102, """
<path d="M-26 -22H-2" stroke="#4A4763" stroke-width="6"/>
<path d="M-108 -58H-24L-28 -18H-104Z" fill="{c2}"/><path d="M-40 -58H-24L-28 -18H-42Z" fill="{c2-}"/><rect x="-112" y="-62" width="92" height="9" rx="4" fill="{c2+}"/>
<rect x="-96" y="-84" width="24" height="22" rx="4" fill="{c4}"/><path d="M-48 -90L-34 -62H-63Z" fill="{c}" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>
<rect x="40" y="-68" width="62" height="42" rx="16" fill="{c}"/><path d="M50 -38H102Q100 -26 86 -26H50Z" fill="{c-}"/><path d="M64 -68V-92H58V-100H86V-92H80V-68Z" fill="{c3}"/>
<rect x="0" y="-88" width="44" height="66" rx="5" fill="{c4}"/><path d="M32 -88H39Q44 -88 44 -83V-22H32Z" fill="{c4-}"/><rect x="8" y="-78" width="24" height="24" rx="4" fill="#CFEBFA"/><rect x="-7" y="-96" width="58" height="11" rx="5" fill="{c}"/>
<path d="M-2 -28H104L112 -14H-2Z" fill="#4A4763"/><circle cx="102" cy="-48" r="6" fill="{c3}"/><path d="M54 -60H78" stroke="{c++}" stroke-width="4" stroke-linecap="round"/>
<g fill="{c3}"><circle cx="-86" cy="-14" r="14"/><circle cx="-46" cy="-14" r="14"/><circle cx="20" cy="-17" r="17"/><circle cx="60" cy="-13" r="13"/><circle cx="90" cy="-13" r="13"/></g>
<g fill="{c3--}"><circle cx="-86" cy="-14" r="5"/><circle cx="-46" cy="-14" r="5"/><circle cx="20" cy="-17" r="6"/><circle cx="60" cy="-13" r="5"/><circle cx="90" cy="-13" r="5"/></g>
""", c="red", c2="green", c3="yellow", c4="blue", desc="o'yinchoq poyezd: lokomotiv va vagon, o'ngga qarab")

prop("yo-yo", 58, 144, """
<path d="M3 -32C10 -70 -8 -100 0 -128" stroke="#8E8AA8" stroke-width="3" fill="none"/><ellipse cx="0" cy="-135" rx="6" ry="8" fill="none" stroke="#8E8AA8" stroke-width="3"/>
<circle cx="0" cy="-29" r="29" fill="{c}"/><path d="M12 -55A29 29 0 1 1 -18 -6C10 -4 24 -30 12 -55Z" fill="{c-}"/><circle cx="0" cy="-29" r="19" fill="{c2}"/>
<path d="M0 -43L4 -33L14 -32L6 -26L9 -16L0 -22L-9 -16L-6 -26L-14 -32L-4 -33Z" fill="{c}"/><path d="M-21 -40C-18 -47 -13 -51 -7 -53" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", hold=(0, -136), c="magenta", c2="yellow", desc="yo-yo, ipi yuqoridan qo'lda")

prop("jump-rope", 134, 122, """
<path d="M-42 -80C-74 -4 40 14 34 -34C30 -62 -30 -62 -34 -34C-40 14 74 -4 42 -80" stroke="{c2}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-31 -44C-24 -54 24 -54 31 -44" stroke="{c2+}" stroke-width="2" stroke-linecap="round" fill="none"/>
<g transform="rotate(14 -42 -80)"><rect x="-49" y="-122" width="14" height="44" rx="6" fill="{c}"/><path d="M-41 -122Q-35 -122 -35 -116V-84Q-35 -78 -41 -78Z" fill="{c-}"/><path d="M-49 -112H-35M-49 -90H-35" stroke="#FFFFFF" stroke-width="3"/></g>
<g transform="rotate(-14 42 -80)"><rect x="35" y="-122" width="14" height="44" rx="6" fill="{c}"/><path d="M43 -122Q49 -122 49 -116V-84Q49 -78 43 -78Z" fill="{c-}"/><path d="M35 -112H49M35 -90H49" stroke="#FFFFFF" stroke-width="3"/></g>
""", hold=(-48, -100), c="red", c2="blue", desc="arg'amchi (sakrash uchun)")

# --- suv, qish va ov ------------------------------------------------------------------------------------------

prop("surfboard", 76, 264, """
<path d="M-12 -14L-14 0H-6L-4 -12ZM12 -14L14 0H6L4 -12Z" fill="#4A4763"/>
<path d="M0 -264C28 -222 38 -164 38 -114C38 -60 28 -20 14 -8Q0 -3 -14 -8C-28 -20 -38 -60 -38 -114C-38 -164 -28 -222 0 -264Z" fill="{c}"/>
<path d="M-37 -136L36 -176L38 -152L-38 -108Z" fill="{c2}"/><path d="M-38 -96L38 -140V-126L-38 -82Z" fill="{c3}"/>
<path d="M0 -264C28 -222 38 -164 38 -114C38 -60 28 -20 14 -8Q8 -5 2 -5C22 -60 28 -170 0 -264Z" fill="#2B1F5C" opacity=".13"/>
<path d="M0 -248V-10" stroke="#FFFFFF" stroke-width="3" opacity=".85"/><path d="M-26 -166C-24 -188 -18 -208 -12 -222" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" fill="none" opacity=".7"/>
""", hold=(0, -120), c="sky", c2="coral", c3="yellow", desc="serfing taxtasi, tik turgan")

prop("swim-ring", 116, 100, """
<g transform="translate(0 -50) scale(1 .86)"><circle r="42" fill="none" stroke="{c}" stroke-width="32"/><circle r="42" fill="none" stroke="{c2}" stroke-width="32" stroke-dasharray="33 33" transform="rotate(10)"/>
<path d="M58 0A58 58 0 0 1 -58 0H-52A54 50 0 0 0 52 0Z" fill="#2B1F5C" opacity=".14"/><path d="M-26 -4A27 27 0 0 1 26 -4L31 -3A32 32 0 0 0 -31 -3Z" fill="#2B1F5C" opacity=".16"/>
<path d="M-45 -20A49 49 0 0 1 -18 -46" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" fill="none" opacity=".8"/></g>
""", c="coral", c2="white", desc="suzish halqasi")

prop("skis", 104, 246, """
<path d="M-44 -170V-6M44 -170V-6" stroke="#8E94B0" stroke-width="4" stroke-linecap="round"/><path d="M-52 -16H-36M36 -16H52" stroke="#4A4763" stroke-width="5" stroke-linecap="round"/><path d="M-44 -190V-166M44 -190V-166" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>
<path d="M-24 0V-218C-24 -236 -14 -244 -6 -246V0Q-15 3 -24 0Z" fill="{c}"/><path d="M-12 0V-242L-6 -246V0Z" fill="{c-}"/><path d="M24 0V-218C24 -236 14 -244 6 -246V0Q15 3 24 0Z" fill="{c}"/><path d="M18 0V-236C22 -231 24 -226 24 -218V0Z" fill="{c-}"/>
<path d="M-24 -196L-6 -206V-190L-24 -180ZM24 -196L6 -206V-190L24 -180ZM-24 -54L-6 -64V-48L-24 -38ZM24 -54L6 -64V-48L24 -38Z" fill="{c2}"/>
<rect x="-27" y="-130" width="24" height="16" rx="4" fill="#4A4763"/><rect x="3" y="-130" width="24" height="16" rx="4" fill="#4A4763"/><rect x="-25" y="-104" width="20" height="18" rx="4" fill="#4A4763"/><rect x="5" y="-104" width="20" height="18" rx="4" fill="#4A4763"/>
""", hold=(0, -120), c="blue", c2="yellow", desc="chang'i va tayoqlari, tik")

prop("sled", 200, 88, """
<path d="M84 -34C104 -40 98 -84 62 -84" stroke="#B98A5E" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-56 -46L-60 -6M10 -46L14 -6M-20 -46V-6M46 -46L54 -8" stroke="{c2-}" stroke-width="7" stroke-linecap="round"/>
<path d="M-94 -5H56C84 -5 98 -26 88 -46C80 -58 64 -54 66 -44" stroke="{c2}" stroke-width="8" stroke-linecap="round" fill="none"/>
<path d="M-92 -58H66Q74 -58 74 -51Q74 -44 66 -44H-92Q-98 -44 -98 -51Q-98 -58 -92 -58Z" fill="{c}"/><path d="M-96 -48H73Q72 -44 66 -44H-92Q-95 -44 -96 -48Z" fill="{c-}"/>
<path d="M-84 -66H58L66 -58H-92Z" fill="{c+}"/><path d="M-60 -66L-66 -58M-28 -66L-31 -58M6 -66V-58M38 -66L43 -58" stroke="{c-}" stroke-width="3"/>
""", shadow=1, c="#D79B62", c2="red", desc="chana, o'ngga qarab")

_SKATE = ('<path d="M-33 -5H36Q47 -5 48 -16" stroke="#A9AFC8" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M-22 -24H-12L-14 -5H-20ZM16 -24H26L24 -5H18Z" fill="#8E94B0"/>'
          '<path d="M-28 -102Q-12 -108 6 -102L7 -70C11 -58 22 -56 32 -52C42 -47 43 -34 40 -27H-30C-34 -42 -26 -54 -27 -68Z" fill="{c%s}"/>'
          '<path d="M-31 -31H41L40 -23H-31Q-34 -23 -33 -27Z" fill="{c2}"/>')

prop("ice-skates", 126, 116, f"""
<g transform="translate(-26 -9)">{_SKATE % "-"}<path d="M-30 -104Q-12 -112 8 -104L7 -92Q-12 -98 -28 -92Z" fill="{{c3-}}"/></g>
<g transform="translate(14 0)">{_SKATE % ""}<path d="M-28 -36C-10 -44 10 -34 41 -38Q42 -32 40 -31H-31Z" fill="{{c-}}"/><path d="M-30 -104Q-12 -112 8 -104L7 -92Q-12 -98 -28 -92Z" fill="{{c3}}"/>
<path d="M-4 -84L8 -86M-4 -74L9 -76M-1 -64L13 -67M8 -56L20 -61" stroke="{{c3}}" stroke-width="4" stroke-linecap="round"/><path d="M-20 -84C-19 -72 -20 -64 -23 -56" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none"/></g>
""", c="#F3F0FA", c2="charcoal", c3="sky", desc="bir juft konki")

prop("fishing-rod", 190, 236, """
<path d="M88 -230V-74" stroke="#8E8AA8" stroke-width="2"/><path d="M88 -56V-34C88 -20 74 -20 74 -32" stroke="#7E86A8" stroke-width="4" stroke-linecap="round" fill="none"/><circle cx="88" cy="-66" r="11" fill="#FFFFFF"/><path d="M77 -66A11 11 0 0 1 99 -66Z" fill="{c2}"/>
<path d="M-54 -56C-20 -120 24 -200 88 -231" stroke="{c}" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M-20 -112C10 -160 44 -206 88 -231" stroke="{c-}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-84 -6L-48 -66" stroke="#C98F62" stroke-width="12" stroke-linecap="round"/><path d="M-80 -4L-45 -63" stroke="#A9703F" stroke-width="4" stroke-linecap="round"/>
<path d="M-54 -62L-38 -52" stroke="#4A4763" stroke-width="6"/><circle cx="-36" cy="-48" r="13" fill="#4A4763"/><circle cx="-36" cy="-48" r="7" fill="#CFD2E0"/><path d="M-36 -48L-24 -38" stroke="#4A4763" stroke-width="4" stroke-linecap="round"/><circle cx="-23" cy="-37" r="4" fill="{c2}"/>
""", hold=(-72, -26), c="teal", c2="red", desc="qarmoq: dastasi chap pastda, ipi o'ngda osilgan")

prop("fishing-net", 178, 146, """
<path d="M-4 -124C-4 -80 10 -34 40 -34C72 -34 86 -84 84 -130Z" fill="#FFFFFF" opacity=".45"/>
<path d="M8 -122C10 -86 24 -54 40 -34M24 -122C26 -90 38 -60 56 -40M42 -122C46 -96 54 -72 68 -52M62 -122C64 -104 70 -90 78 -78M72 -124C70 -86 56 -54 40 -34M54 -122C50 -90 42 -62 24 -42M36 -122C32 -96 26 -72 12 -56M18 -122C16 -104 10 -90 2 -80M-4 -124C-4 -80 10 -34 40 -34C72 -34 86 -84 84 -130" stroke="{c2}" stroke-width="2" fill="none"/>
<path d="M-82 -6L-8 -118" stroke="{c}" stroke-width="9" stroke-linecap="round"/><path d="M-80 -3L-22 -91" stroke="{c-}" stroke-width="3" stroke-linecap="round"/><path d="M-82 -6L-66 -30" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>
<ellipse cx="40" cy="-127" rx="46" ry="14" fill="none" stroke="{c3}" stroke-width="7" transform="rotate(-4 40 -127)"/>
""", hold=(-56, -45), c="#C98F62", c2="#7E9CB8", c3="teal", desc="dastali baliq to'ri (sachok)")

_TARGET = ('<path d="M-26 -60L-46 -4M26 -60L46 -4" stroke="{c3-}" stroke-width="9" stroke-linecap="round"/><path d="M0 -60V-14" stroke="{c3--}" stroke-width="8" stroke-linecap="round"/>'
           '<circle cx="0" cy="-98" r="64" fill="{c}"/><circle cx="0" cy="-98" r="51" fill="{c2}"/><circle cx="0" cy="-98" r="38" fill="{c}"/><circle cx="0" cy="-98" r="25" fill="{c2}"/><circle cx="0" cy="-98" r="12" fill="{c}"/>'
           '<path d="M28 -156A64 64 0 1 1 -40 -48C20 -42 52 -96 28 -156Z" fill="#2B1F5C" opacity=".12"/>')

prop("target", 132, 164, _TARGET, shadow=1, c="red", c2="white", c3="wood", desc="oyoqli nishon")

prop("target-hit", 156, 172, _TARGET + """
<path d="M2 -96L62 -148" stroke="#2B1F5C" stroke-width="6" opacity=".18" transform="translate(4 8)"/>
<path d="M0 -98L64 -153" stroke="#8A5A3C" stroke-width="6" stroke-linecap="round"/>
<path d="M48 -139L54 -160L74 -172L68 -155ZM52 -135L73 -137L78 -160L68 -155Z" fill="{c4}"/><path d="M52 -135L73 -137L78 -160L68 -155Z" fill="{c4-}"/><circle cx="0" cy="-98" r="4" fill="#4A4763"/>
""", shadow=1, c="red", c2="white", c3="wood", c4="yellow", desc="nishon markaziga o'q tekkan")

prop("bow", 60, 184, """
<path d="M-20 -178V-6" stroke="#8E8AA8" stroke-width="2"/>
<path d="M-26 -181C-14 -184 -18 -172 -12 -162C8 -146 24 -122 24 -92C24 -62 8 -38 -12 -22C-18 -12 -14 0 -26 -3" stroke="{c}" stroke-width="8" stroke-linecap="round" fill="none"/>
<path d="M0 -148C16 -132 26 -114 26 -92C26 -70 16 -52 0 -36" stroke="{c-}" stroke-width="3" stroke-linecap="round" fill="none"/>
<rect x="17" y="-112" width="13" height="40" rx="6" fill="{c2}"/><path d="M17 -102H30M17 -92H30M17 -82H30" stroke="{c2+}" stroke-width="2"/>
""", hold=(23, -92), c="brown", c2="red", desc="kamon, ipi chapda")

prop("arrow-item", 156, 28, """
<rect x="-66" y="-17" width="126" height="6" rx="2" fill="{c}"/><path d="M-66 -14H60V-11H-66Z" fill="{c-}"/>
<path d="M50 -26L78 -14L50 -2L56 -14Z" fill="#8E94B0"/><path d="M78 -14L50 -2L56 -14Z" fill="#6F7596"/>
<path d="M-78 -28H-56L-40 -16H-66Z" fill="{c2}"/><path d="M-78 0H-56L-40 -12H-66Z" fill="{c2-}"/><path d="M-64 -26L-54 -17M-64 -2L-54 -11" stroke="#FFFFFF" stroke-width="2" opacity=".7"/>
""", hold=(-20, -14), c="#C98F62", c2="red", desc="kamon o'qi, uchi o'ngda")

prop("sword", 64, 176, """
<path d="M-9 -50V-156L0 -176L9 -156V-50Z" fill="{c}"/><path d="M0 -176L9 -156V-50H0Z" fill="{c-}"/><path d="M-5 -148V-64" stroke="{c++}" stroke-width="3" stroke-linecap="round"/>
<path d="M-28 -58Q0 -50 28 -58Q34 -54 30 -47Q0 -40 -30 -47Q-34 -54 -28 -58Z" fill="{c2}"/><path d="M4 -54Q18 -54 28 -58Q34 -54 30 -47Q18 -44 4 -43Z" fill="{c2-}"/>
<rect x="-6" y="-44" width="12" height="34" rx="3" fill="{c3}"/><path d="M-6 -34L6 -39M-6 -25L6 -30M-6 -16L6 -21" stroke="{c3+}" stroke-width="3"/><circle cx="0" cy="-8" r="8" fill="{c2}"/><circle cx="-2" cy="-10" r="3" fill="{c2++}"/>
""", hold=(0, -28), c="silver", c2="gold", c3="maroon", desc="qilich, uchi yuqorida")

prop("shield", 104, 124, """
<path d="M0 -124C16 -114 34 -111 52 -114V-64C52 -30 26 -10 0 0C-26 -10 -52 -30 -52 -64V-114C-34 -111 -16 -114 0 -124Z" fill="{c2}"/>
<path d="M0 -124C16 -114 34 -111 52 -114V-64C52 -30 26 -10 0 0Z" fill="{c2-}"/>
<path d="M0 -112C14 -104 28 -102 43 -103V-64C43 -36 22 -19 0 -10C-22 -19 -43 -36 -43 -64V-103C-28 -102 -14 -104 0 -112Z" fill="{c}"/>
<path d="M0 -112C14 -104 28 -102 43 -103V-64C43 -36 22 -19 0 -10Z" fill="{c-}"/>
<path d="M0 -92L8 -73L28 -71L13 -58L18 -38L0 -49L-18 -38L-13 -58L-28 -71L-8 -73Z" fill="{c2}"/><path d="M0 -92L8 -73L28 -71L13 -58L18 -38L0 -49Z" fill="{c2-}"/>
<path d="M-35 -92V-68" stroke="{c++}" stroke-width="5" stroke-linecap="round" opacity=".7"/>
""", c="blue", c2="gold", desc="qalqon")

prop("armour", 148, 304, """
<path d="M-4 -284C-10 -308 -38 -306 -42 -282C-46 -262 -40 -252 -34 -244C-32 -262 -26 -276 -4 -284Z" fill="{c2}"/>
<path d="M-32 -136H-6V-20H-28C-34 -60 -34 -100 -32 -136Z" fill="{c-}"/><path d="M32 -136H6V-20H28C34 -60 34 -100 32 -136Z" fill="{c--}"/><circle cx="-20" cy="-76" r="13" fill="{c}"/><circle cx="20" cy="-76" r="13" fill="{c-}"/>
<path d="M-40 0Q-42 -18 -26 -24H-6V0ZM40 0Q42 -18 26 -24H6V0Z" fill="{c}"/><path d="M40 0Q42 -18 26 -24H18Q28 -14 26 0Z" fill="{c-}"/>
<path d="M-54 -208L-60 -138M54 -208L60 -138" stroke="{c-}" stroke-width="20" stroke-linecap="round"/><circle cx="-57" cy="-172" r="12" fill="{c}"/><circle cx="57" cy="-172" r="12" fill="{c-}"/><path d="M-72 -146H-50L-52 -120Q-62 -112 -70 -120ZM72 -146H50L52 -120Q62 -112 70 -120Z" fill="{c}"/>
<path d="M-32 -156H32L42 -118Q0 -100 -42 -118Z" fill="{c}"/><path d="M8 -156H32L42 -118Q30 -112 16 -110Z" fill="{c-}"/><path d="M-37 -138Q0 -124 37 -138" stroke="{c--}" stroke-width="3" fill="none"/>
<path d="M-40 -222Q0 -238 40 -222C46 -196 40 -170 32 -152H-32C-40 -170 -46 -196 -40 -222Z" fill="{c+}"/><path d="M0 -231Q24 -230 40 -222C46 -196 40 -170 32 -152H0Q8 -190 0 -231Z" fill="{c-}"/><rect x="-33" y="-160" width="66" height="10" rx="4" fill="{c3}"/>
<ellipse cx="-50" cy="-212" rx="21" ry="17" fill="{c}" transform="rotate(-18 -50 -212)"/><ellipse cx="50" cy="-212" rx="21" ry="17" fill="{c-}" transform="rotate(18 50 -212)"/>
<path d="M-26 -240V-262C-26 -280 -14 -290 0 -290C14 -290 26 -280 26 -262V-240Q14 -230 0 -230Q-14 -230 -26 -240Z" fill="{c}"/><path d="M6 -289C18 -287 26 -276 26 -262V-240Q16 -232 6 -230Z" fill="{c-}"/>
<path d="M-26 -268H26V-259H4V-238H-4V-259H-26Z" fill="#35314F"/><path d="M-16 -250V-244M-10 -250V-242M10 -250V-242M16 -250V-244" stroke="#35314F" stroke-width="3" stroke-linecap="round"/><path d="M-29 -274H29V-268H-29Z" fill="{c3}"/>
""", shadow=1, c="#B4BAD2", c2="red", c3="gold", desc="ritsar zirhi (sovut), odam bo'yida")

# --- musiqa ----------------------------------------------------------------------------------------------------

prop("guitar", 94, 250, """
<path d="M-15 -240H-9M-15 -230H-9M-14 -220H-8M9 -240H15M9 -230H15M8 -220H14" stroke="#CFD2E0" stroke-width="5" stroke-linecap="round"/>
<path d="M0 -134C24 -136 35 -122 34 -106C33 -94 27 -88 31 -78C37 -70 47 -62 47 -44C47 -14 26 0 0 0C-26 0 -47 -14 -47 -44C-47 -62 -37 -70 -31 -78C-27 -88 -33 -94 -34 -106C-35 -122 -24 -136 0 -134Z" fill="{c-}"/>
<path d="M-3 -128C17 -130 27 -118 26 -106C25 -94 20 -88 24 -78C30 -70 39 -61 39 -44C39 -18 21 -6 -3 -6C-26 -6 -42 -18 -42 -44C-42 -61 -33 -70 -27 -78C-23 -88 -29 -94 -29 -106C-29 -118 -20 -129 -3 -128Z" fill="{c}"/>
<circle cx="0" cy="-84" r="15" fill="{c2}"/><circle cx="0" cy="-84" r="15" fill="none" stroke="{c+}" stroke-width="3"/><rect x="-17" y="-38" width="34" height="9" rx="3" fill="{c2}"/>
<path d="M-6 -218H6V-92H-6Z" fill="{c2}"/><path d="M-10 -250H10L7 -214H-7Z" fill="{c2-}"/><path d="M-6 -200H6M-6 -184H6M-6 -168H6M-6 -152H6M-6 -136H6M-6 -120H6" stroke="#E9D9B8" stroke-width="2"/>
<path d="M-3 -244V-34M0 -246V-34M3 -244V-34" stroke="#FFFFFF" stroke-width="1" opacity=".85"/><path d="M-34 -50C-34 -58 -30 -64 -26 -68" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", hold=(0, -110), c="#E0954F", c2="#6B3F33", desc="akustik gitara, tik; hr bilan qiya tutiladi")

prop("piano", 236, 192, """
<rect x="-106" y="-70" width="14" height="70" fill="{c--}"/><rect x="92" y="-70" width="14" height="70" fill="{c--}"/>
<rect x="-108" y="-182" width="216" height="174" rx="4" fill="{c}"/><path d="M92 -182H108V-12Q108 -8 104 -8H92Z" fill="{c-}"/><rect x="-118" y="-192" width="236" height="13" rx="5" fill="{c+}"/><path d="M-118 -183H118Q117 -179 113 -179H-113Q-117 -179 -118 -183Z" fill="{c-}"/>
<rect x="-94" y="-170" width="184" height="50" rx="4" fill="{c-}"/><rect x="-90" y="-62" width="176" height="46" rx="4" fill="{c-}"/>
<path d="M-30 -160H-1V-122H-30ZM1 -160H30V-122H1Z" fill="#FFFFFF"/><path d="M-24 -152H-7M-24 -144H-7M-24 -136H-7M7 -152H24M7 -144H24M7 -136H24" stroke="#A9A9BD" stroke-width="2"/><rect x="-38" y="-123" width="76" height="6" rx="3" fill="{c+}"/>
<rect x="-106" y="-106" width="212" height="26" fill="#FFFFFF"/><path d="M-91 -106V-80M-76 -106V-80M-61 -106V-80M-46 -106V-80M-31 -106V-80M-16 -106V-80M-1 -106V-80M14 -106V-80M29 -106V-80M44 -106V-80M59 -106V-80M74 -106V-80M89 -106V-80" stroke="#C9C4DA" stroke-width="2"/>
<path d="M-91 -106V-91M-76 -106V-91M-46 -106V-91M-31 -106V-91M-16 -106V-91M14 -106V-91M29 -106V-91M59 -106V-91M74 -106V-91M89 -106V-91" stroke="#35314F" stroke-width="8"/>
<path d="M-106 -108H106V-103H-106Z" fill="{c--}" opacity=".5"/><rect x="-118" y="-82" width="236" height="14" rx="5" fill="{c+}"/><path d="M-118 -73H118Q117 -68 113 -68H-113Q-117 -68 -118 -73Z" fill="{c-}"/>
<path d="M-112 -8H112V0H-112Z" fill="{c--}"/><path d="M-12 -14V-4M0 -14V-4M12 -14V-4" stroke="#F2B632" stroke-width="6" stroke-linecap="round"/>
""", shadow=1, c="#8A5140", desc="pianino, old tomondan; klavishlar y=-95")

prop("violin", 104, 190, """
<path d="M38 -8L48 -178" stroke="{c2}" stroke-width="4" stroke-linecap="round"/><path d="M33 -14L43 -174L48 -178" stroke="#FFFFFF" stroke-width="2" fill="none"/><rect x="31" y="-26" width="9" height="16" rx="2" fill="#35314F" transform="rotate(3 35 -18)"/>
<g transform="translate(-14 0)"><path d="M-13 -170H13M-12 -160H12" stroke="{c2}" stroke-width="4" stroke-linecap="round"/>
<path d="M0 -114C18 -115 27 -103 24 -91L19 -84C14 -74 14 -64 20 -54L27 -46C36 -30 28 0 0 0C-28 0 -36 -30 -27 -46L-20 -54C-14 -64 -14 -74 -19 -84L-24 -91C-27 -103 -18 -115 0 -114Z" fill="{c-}"/>
<path d="M-2 -109C13 -110 20 -101 17 -91L13 -84C8 -74 8 -64 14 -54L20 -46C28 -30 20 -5 -2 -5C-25 -5 -31 -30 -23 -46L-16 -54C-10 -64 -10 -74 -15 -84L-20 -91C-22 -101 -15 -110 -2 -109Z" fill="{c}"/>
<path d="M-13 -66C-9 -58 -17 -52 -13 -44M13 -66C9 -58 17 -52 13 -44" stroke="{c2}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-4 -166H4L5 -70H-5Z" fill="#4A2F3C"/><path d="M-5 -164V-178C-7 -188 7 -192 7 -182C7 -178 3 -178 3 -181L5 -164Z" fill="{c2}"/><path d="M-5 -36H5L4 -8H-4Z" fill="#4A2F3C"/><rect x="-10" y="-48" width="20" height="5" rx="2" fill="{c2}"/>
<path d="M-2 -160V-34M2 -160V-34" stroke="#FFFFFF" stroke-width="1" opacity=".85"/><path d="M-21 -30C-20 -36 -18 -40 -15 -43" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/></g>
""", hold=(-14, -136), c="#CE7440", c2="#7A3F2E", desc="skripka va kamoncha")

prop("drum", 126, 112, """
<path d="M-54 -70V-18C-54 6 54 6 54 -18V-70Z" fill="{c}"/><path d="M22 -70H54V-18C54 -8 40 -3 20 -1Z" fill="{c-}"/>
<path d="M-52 -56L-38 -14L-18 -52L0 -8L18 -52L38 -14L52 -56" stroke="{c3}" stroke-width="4" stroke-linejoin="round" fill="none"/>
<path d="M-56 -22C-56 4 56 4 56 -22V-14C56 12 -56 12 -56 -14Z" fill="{c2}" transform="translate(0 -5)"/><path d="M-56 -72C-56 -46 56 -46 56 -72V-62C56 -36 -56 -36 -56 -62Z" fill="{c2}"/><path d="M20 -55C42 -57 56 -63 56 -72V-62C56 -52 42 -46 20 -44Z" fill="{c2-}"/>
<ellipse cx="0" cy="-72" rx="56" ry="17" fill="{c2+}"/><ellipse cx="0" cy="-73" rx="49" ry="13" fill="#FFFFFF"/><path d="M12 -86C60 -82 60 -62 8 -60C34 -66 36 -78 12 -86Z" fill="#E4E0EF"/>
<path d="M-54 -106L16 -74M56 -108L-10 -76" stroke="#B9794A" stroke-width="5" stroke-linecap="round"/><ellipse cx="18" cy="-73" rx="7" ry="5" fill="#D9A066" transform="rotate(24 18 -73)"/><ellipse cx="-13" cy="-75" rx="7" ry="5" fill="#D9A066" transform="rotate(-24 -13 -75)"/>
""", c="red", c2="gold", c3="cream", desc="baraban, ikki tayoqchasi ustida")

prop("trumpet", 184, 76, """
<path d="M-66 -50V-28Q-66 -10 -48 -10H26Q44 -10 44 -28V-40" stroke="{c-}" stroke-width="8" stroke-linecap="round" fill="none"/>
<path d="M-82 -50H40" stroke="{c}" stroke-width="9" stroke-linecap="round"/><path d="M-90 -59Q-92 -50 -90 -41L-78 -46V-54Z" fill="#CFD2E0"/>
<path d="M34 -55C62 -55 76 -62 84 -76Q92 -78 92 -50Q92 -22 84 -24C76 -38 62 -45 34 -45Z" fill="{c}"/><path d="M34 -49C62 -48 80 -44 88 -30Q86 -23 84 -24C76 -38 62 -45 34 -45Z" fill="{c-}"/><ellipse cx="86" cy="-50" rx="6" ry="25" fill="{c--}"/>
<g fill="{c+}"><rect x="-30" y="-60" width="13" height="42" rx="4"/><rect x="-13" y="-60" width="13" height="42" rx="4"/><rect x="4" y="-60" width="13" height="42" rx="4"/></g><path d="M-22 -60H-21Q-17 -60 -17 -56V-22Q-17 -18 -21 -18H-22ZM-5 -60H-4Q0 -60 0 -56V-22Q0 -18 -4 -18H-5ZM12 -60H13Q17 -60 17 -56V-22Q17 -18 13 -18H12Z" fill="{c-}"/>
<path d="M-24 -60V-69M-7 -60V-69M10 -60V-69" stroke="#CFD2E0" stroke-width="4"/><path d="M-28 -71H-20M-11 -71H-3M6 -71H14" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>
<path d="M-70 -52H-40M46 -53C62 -54 72 -60 78 -66" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", hold=(-6, -34), c="gold", desc="truba, karnayi o'ngda, og'iz tomoni chapda")

prop("flute", 186, 30, """
<rect x="-93" y="-17" width="186" height="13" rx="5" fill="{c}"/><path d="M-93 -9H93Q92 -4 88 -4H-88Q-92 -4 -93 -9Z" fill="{c-}"/><path d="M-86 -14H-42M-32 -14H80" stroke="{c++}" stroke-width="2" stroke-linecap="round"/>
<path d="M-46 -20H-37V-2H-46ZM54 -20H62V-2H54ZM-93 -18H-87V-3H-93Z" fill="{c2}"/><path d="M-80 -17Q-66 -26 -52 -17V-13H-80Z" fill="{c-}"/><ellipse cx="-66" cy="-18" rx="6" ry="2" fill="#35314F"/>
<g fill="{c--}"><circle cx="-24" cy="-18" r="7"/><circle cx="-8" cy="-18" r="7"/><circle cx="8" cy="-18" r="7"/><circle cx="26" cy="-18" r="7"/><circle cx="42" cy="-18" r="7"/><circle cx="74" cy="-17" r="6"/></g>
<g fill="{c++}"><circle cx="-24" cy="-20" r="5"/><circle cx="-8" cy="-20" r="5"/><circle cx="8" cy="-20" r="5"/><circle cx="26" cy="-20" r="5"/><circle cx="42" cy="-20" r="5"/><circle cx="74" cy="-19" r="4"/></g>
""", hold=(8, -12), c="#A9B0CA", c2="gold", desc="fleyta, gorizontal; og'iz tomoni chapda")

prop("music-notes", 124, 100, """
<path d="M-44 -18V-80L0 -92V-30" stroke="{c}" stroke-width="7" stroke-linejoin="round" fill="none"/><path d="M-47 -84L3 -98V-80L-47 -66Z" fill="{c}"/>
<ellipse cx="-51" cy="-13" rx="12" ry="9" fill="{c}" transform="rotate(-22 -51 -13)"/><ellipse cx="-7" cy="-25" rx="12" ry="9" fill="{c}" transform="rotate(-22 -7 -25)"/><path d="M-59 -15Q-57 -20 -52 -20M-15 -27Q-13 -32 -8 -32" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M40 -14V-70C42 -54 62 -56 56 -32C56 -44 44 -46 40 -48" fill="{c2}"/><path d="M40 -12V-68" stroke="{c2}" stroke-width="6" stroke-linecap="round"/><ellipse cx="33" cy="-10" rx="12" ry="9" fill="{c2}" transform="rotate(-22 33 -10)"/><path d="M25 -12Q27 -17 32 -17" stroke="{c2++}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="violet", c2="coral", desc="notalar (musiqa yangrayapti)")

prop("record-player", 184, 134, """
<path d="M-70 -92L-62 -134H62L70 -92Z" fill="{c3}" opacity=".55"/><path d="M-50 -126L-56 -100" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".8"/>
<path d="M-72 -94H72L92 -34H-92Z" fill="{c+}"/><path d="M-92 -34H92V-14Q92 -8 86 -8H-86Q-92 -8 -92 -14Z" fill="{c}"/><path d="M-92 -16H92V-14Q92 -8 86 -8H-86Q-92 -8 -92 -14Z" fill="{c-}"/><path d="M-74 -8H-54V0H-74ZM54 -8H74V0H54Z" fill="#4A4763"/>
<ellipse cx="-18" cy="-62" rx="52" ry="26" fill="{c-}"/><ellipse cx="-18" cy="-64" rx="50" ry="25" fill="#35314F"/><ellipse cx="-18" cy="-64" rx="40" ry="20" fill="none" stroke="#5B5779" stroke-width="2"/><ellipse cx="-18" cy="-64" rx="30" ry="15" fill="none" stroke="#5B5779" stroke-width="2"/>
<path d="M-18 -64L-58 -78Q-50 -85 -38 -87Z" fill="#FFFFFF" opacity=".25"/><ellipse cx="-18" cy="-64" rx="17" ry="8" fill="{c2}"/><ellipse cx="-18" cy="-64" rx="3" ry="2" fill="#FFFFFF"/>
<ellipse cx="58" cy="-82" rx="10" ry="6" fill="#8E94B0"/><path d="M58 -84L52 -56L24 -50" stroke="#E7E9F3" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M28 -54L16 -51L20 -44L31 -47Z" fill="#4A4763"/>
<ellipse cx="70" cy="-44" rx="7" ry="4" fill="{c2}"/><circle cx="-74" cy="-24" r="4" fill="{c2}"/><path d="M-60 -24H-34" stroke="{c--}" stroke-width="4" stroke-linecap="round"/>
""", c="#4FB3AE", c2="coral", c3="sky", desc="plastinka qo'yadigan pleyer")

# --- ish qurollari --------------------------------------------------------------------------------------------

prop("hammer", 84, 142, """
<path d="M-6 -122H7L9 -6Q9 0 3 0H-3Q-9 0 -9 -6Z" fill="{c2}"/><path d="M2 -122H7L9 -6Q9 0 3 0H1Z" fill="{c2-}"/><path d="M-8 -52H8L9 -6Q9 0 3 0H-3Q-9 0 -9 -6Z" fill="{c}"/><path d="M2 -52H8L9 -6Q9 0 3 0H1Z" fill="{c-}"/>
<path d="M-12 -136C-28 -138 -40 -126 -42 -110C-34 -118 -24 -118 -12 -114Z" fill="{c3}"/><path d="M-12 -114C-24 -118 -34 -118 -42 -110L-41 -116C-34 -124 -22 -124 -12 -121Z" fill="{c3-}"/>
<rect x="-13" y="-139" width="28" height="28" rx="4" fill="{c3}"/><path d="M-13 -119H15V-115Q15 -111 11 -111H-9Q-13 -111 -13 -115Z" fill="{c3-}"/><rect x="14" y="-134" width="10" height="18" fill="{c3-}"/><rect x="23" y="-142" width="18" height="34" rx="5" fill="{c3}"/><path d="M35 -142H36Q41 -142 41 -137V-113Q41 -108 36 -108H35Z" fill="{c3--}"/>
<path d="M-8 -133H8" stroke="{c3++}" stroke-width="4" stroke-linecap="round"/>
""", hold=(0, -34), c="red", c2="#C98F62", c3="#8E94B0", desc="bolg'a, dastasi pastda")

prop("saw", 184, 72, """
<path d="M-40 -62L90 -50V-34L88 -30L84 -35L80 -29L76 -34L72 -27L68 -32L64 -25L60 -30L56 -23L52 -29L48 -22L44 -27L40 -20L36 -25L32 -18L28 -24L24 -17L20 -22L16 -15L12 -20L8 -14L4 -19L0 -12L-4 -17L-8 -11L-12 -16L-16 -9L-20 -14L-24 -8L-28 -13L-32 -6L-36 -11L-40 -5Z" fill="{c2}"/>
<path d="M-40 -62L90 -50V-44L-40 -54Z" fill="{c2++}"/><circle cx="80" cy="-42" r="3" fill="{c2--}"/>
<path fill-rule="evenodd" d="M-76 -72C-60 -70 -44 -72 -32 -66V-16C-34 -6 -46 0 -60 0C-78 0 -88 -6 -92 -10C-84 -16 -82 -26 -84 -38C-88 -50 -92 -58 -92 -64C-88 -68 -82 -70 -76 -72ZM-66 -52C-72 -50 -72 -44 -70 -38C-68 -30 -70 -22 -70 -18C-64 -14 -54 -14 -50 -20V-46C-52 -52 -60 -54 -66 -52Z" fill="{c}"/>
<path d="M-40 -69L-32 -66V-16C-34 -6 -46 0 -60 0C-78 0 -88 -6 -92 -10L-88 -14C-72 -4 -44 -4 -42 -22Z" fill="{c-}"/><circle cx="-41" cy="-54" r="3" fill="{c2}"/><circle cx="-41" cy="-24" r="3" fill="{c2}"/>
""", hold=(-78, -34), c="#D08B4F", c2="#B4BAD2", desc="arra, dastasi chapda")

prop("screwdriver", 32, 140, """
<rect x="-4" y="-130" width="8" height="78" fill="{c2}"/><path d="M1 -130H4V-52H1Z" fill="{c2-}"/><path d="M-4 -124L-7 -136L-5 -140H5L7 -136L4 -124Z" fill="{c2-}"/><path d="M-9 -60H9L7 -48H-7Z" fill="{c2--}"/>
<path d="M-10 -52Q0 -56 10 -52L15 -38V-10Q14 0 4 0H-4Q-14 0 -15 -10V-38Z" fill="{c}"/><path d="M4 -54L10 -52L15 -38V-10Q14 0 4 0Z" fill="{c-}"/><path d="M-8 -40V-10M0 -42V-10M8 -40V-10" stroke="{c3}" stroke-width="3" stroke-linecap="round"/>
""", hold=(0, -26), c="red", c2="#A9AFC8", c3="yellow", desc="otvyortka, uchi yuqorida")

prop("wrench", 58, 154, """
<path d="M-9 -104H9L8 -24H-8Z" fill="{c}"/><path d="M2 -104H9L8 -24H2Z" fill="{c-}"/><path d="M-3 -94H3V-38H-3Z" fill="{c-}"/>
<path fill-rule="evenodd" d="M0 -38A19 19 0 0 1 0 0A19 19 0 0 1 0 -38ZM0 -28L-8 -23V-14L0 -9L8 -14V-23Z" fill="{c}"/><path d="M12 -34C24 -26 22 -4 2 0C8 -3 15 -18 12 -34Z" fill="{c-}"/>
<g transform="rotate(18 0 -122)"><path d="M-11 -152V-128L0 -120L11 -128V-152C25 -145 30 -130 25 -117C21 -106 12 -100 6 -96H-6C-12 -100 -21 -106 -25 -117C-30 -130 -25 -145 -11 -152Z" fill="{c}"/><path d="M11 -128V-152C25 -145 30 -130 25 -117C21 -106 12 -100 6 -96C12 -106 14 -118 11 -128Z" fill="{c-}"/>
<path d="M-20 -136C-22 -130 -22 -124 -19 -118" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/></g>
""", hold=(0, -56), c="#A2A9C4", desc="gayka kaliti, ochiq og'zi yuqorida")

prop("drill", 152, 122, """
<path d="M46 -92H70L76 -88L70 -84H46Z" fill="#A9AFC8"/><path d="M50 -92L54 -84M57 -92L61 -84M64 -92L68 -84" stroke="#6F7596" stroke-width="2"/><path d="M28 -106L48 -98V-78L28 -70Z" fill="#4A4763"/><path d="M34 -103V-73M41 -100V-76" stroke="#77739A" stroke-width="2"/>
<path d="M-36 -78H2L-6 -20H-42Z" fill="{c2}"/><path d="M-10 -78H2L-6 -20H-16Z" fill="{c2-}"/><path d="M2 -72H12Q14 -58 2 -54H-2Z" fill="#E8596A"/>
<path d="M-60 -122H12Q30 -122 30 -104V-72H-46Q-70 -72 -72 -92Q-74 -114 -60 -122Z" fill="{c}"/><path d="M-72 -90H30V-72H-46Q-68 -72 -72 -90Z" fill="{c-}"/><path d="M-60 -104H-44M-60 -96H-44M-60 -88H-44" stroke="{c2}" stroke-width="4" stroke-linecap="round"/>
<path d="M-26 -114H8" stroke="{c++}" stroke-width="4" stroke-linecap="round"/><rect x="-54" y="-24" width="62" height="24" rx="6" fill="{c2}"/><path d="M-54 -14H8V-6Q8 0 2 0H-48Q-54 0 -54 -6Z" fill="{c2--}"/><rect x="-44" y="-20" width="16" height="6" rx="3" fill="{c}"/>
""", hold=(-20, -50), c="amber", c2="charcoal", desc="elektr drel, uchi o'ngda")

prop("nail", 30, 84, """
<path d="M-6 -78H6V-20L0 0L-6 -20Z" fill="{c}"/><path d="M1 -78H6V-20L0 0L1 -20Z" fill="{c-}"/><path d="M-6 -66H6M-6 -59H6" stroke="{c--}" stroke-width="2"/><rect x="-15" y="-84" width="30" height="9" rx="4" fill="{c}"/><path d="M-14 -78H14Q13 -75 11 -75H-11Q-13 -75 -14 -78Z" fill="{c--}"/>
""", c="#A9AFC8", desc="mix, uchi pastda")

prop("screw", 36, 86, """
<path d="M-7 -66H7L5 -16L0 0L-5 -16Z" fill="{c}"/><path d="M1 -66H7L5 -16L0 0Z" fill="{c-}"/><path d="M-10 -52L10 -58M-10 -42L10 -48M-9 -32L9 -38M-8 -22L8 -28M-6 -13L6 -18" stroke="{c--}" stroke-width="4" stroke-linecap="round"/>
<path d="M-18 -74C-16 -84 -8 -86 0 -86C8 -86 16 -84 18 -74L8 -64H-8Z" fill="{c}"/><path d="M4 -86C10 -86 16 -83 18 -74L8 -64H2Z" fill="{c-}"/><path d="M-5 -86H5V-78H-5Z" fill="{c--}"/><path d="M-13 -76Q-12 -81 -8 -83" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", c="#A9AFC8", desc="shurup (vint)")

prop("axe", 88, 188, """
<path d="M-16 -188H-4C-2 -150 -6 -110 -4 -70C-3 -44 2 -20 0 -4Q-6 2 -16 -2C-18 -30 -20 -50 -19 -80C-18 -120 -14 -150 -16 -188Z" fill="{c2}"/><path d="M-8 -188H-4C-2 -150 -6 -110 -4 -70C-3 -44 2 -20 0 -4Q-3 0 -8 0C-8 -30 -12 -50 -11 -80C-10 -120 -6 -150 -8 -188Z" fill="{c2-}"/>
<path d="M-24 -176H6C20 -178 30 -184 40 -188C46 -166 46 -138 36 -116C26 -128 16 -134 4 -136H-24Z" fill="{c}"/><path d="M-24 -146H6C18 -144 30 -136 39 -126L36 -116C26 -128 16 -134 4 -136H-24Z" fill="{c-}"/>
<path d="M32 -185L40 -188C46 -166 46 -138 36 -116L30 -122C37 -142 38 -166 32 -185Z" fill="#E7E9F3"/><path d="M-18 -170H4" stroke="{c++}" stroke-width="4" stroke-linecap="round" opacity=".7"/>
""", hold=(-11, -56), c="red", c2="#C98F62", desc="bolta, dastasi pastda, tig'i o'ngda")

prop("shovel", 64, 240, """
<rect x="-6" y="-216" width="12" height="146" fill="{c2}"/><path d="M1 -216H6V-70H1Z" fill="{c2-}"/><path d="M0 -212L-16 -228M0 -212L16 -228" stroke="{c}" stroke-width="8" stroke-linecap="round"/><rect x="-22" y="-240" width="44" height="13" rx="6" fill="{c}"/><path d="M-20 -230H20Q19 -227 16 -227H-16Q-19 -227 -20 -230Z" fill="{c-}"/>
<path d="M-32 -72Q-20 -80 0 -80Q20 -80 32 -72V-38C32 -14 12 -6 0 0C-12 -6 -32 -14 -32 -38Z" fill="{c3}"/><path d="M4 -80Q22 -79 32 -72V-38C32 -14 12 -6 0 0C10 -20 12 -50 4 -80Z" fill="{c3-}"/><path d="M-9 -96H9L6 -44Q0 -36 -6 -44Z" fill="{c3--}"/><path d="M-23 -64V-40" stroke="{c3++}" stroke-width="5" stroke-linecap="round"/>
""", hold=(0, -140), c="red", c2="#C98F62", c3="#A2A9C4", desc="belkurak, tig'i pastda")

prop("rake", 108, 244, """
<rect x="-5" y="-244" width="10" height="200" rx="5" fill="{c2}"/><path d="M1 -244Q5 -244 5 -239V-44H1Z" fill="{c2-}"/><path d="M0 -62L-28 -32M0 -62L28 -32" stroke="{c-}" stroke-width="6" stroke-linecap="round"/><rect x="-8" y="-74" width="16" height="42" rx="4" fill="{c}"/><path d="M2 -74H4Q8 -74 8 -70V-32H2Z" fill="{c-}"/>
<path d="M-48 -26V-4M-32 -26V-2M-16 -26V-2M0 -26V-2M16 -26V-2M32 -26V-2M48 -26V-4" stroke="{c-}" stroke-width="6" stroke-linecap="round"/><rect x="-54" y="-36" width="108" height="13" rx="6" fill="{c}"/><path d="M-46 -32H-14" stroke="{c++}" stroke-width="3" stroke-linecap="round"/><rect x="-6" y="-190" width="12" height="7" fill="{c}"/>
""", hold=(0, -140), c="green", c2="#C98F62", desc="xaskash, tishlari pastda")

prop("watering-can", 158, 122, """
<path d="M-28 -72C-32 -124 34 -124 26 -70" stroke="{c-}" stroke-width="9" fill="none"/><path d="M-34 -66C-78 -72 -78 -16 -40 -16" stroke="{c-}" stroke-width="9" stroke-linecap="round" fill="none"/>
<path d="M28 -34L58 -82L68 -76L36 -8Z" fill="{c-}"/><path d="M44 -90L78 -70L70 -64L42 -80Z" fill="{c2}" stroke="{c2}" stroke-width="4" stroke-linejoin="round"/>
<path d="M-38 -74H34L40 -8Q40 0 32 0H-36Q-44 0 -44 -8Z" fill="{c}"/><path d="M14 -74H34L40 -8Q40 0 32 0H12C22 -20 22 -50 14 -74Z" fill="{c-}"/><ellipse cx="-2" cy="-74" rx="36" ry="8" fill="{c+}"/><ellipse cx="-2" cy="-74" rx="29" ry="5" fill="{c--}"/>
<path d="M-42 -26Q0 -18 39 -26L40 -17Q0 -9 -43 -17Z" fill="{c2}"/><path d="M-28 -58L-30 -38" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
""", hold=(-1, -108), c="teal", c2="yellow", desc="gulga suv quyadigan idish, jo'mragi o'ngda")

prop("wheelbarrow", 246, 126, """
<path d="M-46 -60L-54 -6M-54 -4H-38" stroke="{c2}" stroke-width="9" stroke-linecap="round" fill="none"/><path d="M-118 -88L-54 -58H40" stroke="{c2}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M-118 -88L-92 -76" stroke="{c3}" stroke-width="13" stroke-linecap="round"/>
<circle cx="80" cy="-29" r="29" fill="#4A4763"/><circle cx="80" cy="-29" r="18" fill="#CFD2E0"/><path d="M80 -47V-11M62 -29H98" stroke="#8E94B0" stroke-width="4"/>
<path d="M36 -56L80 -29" stroke="{c2}" stroke-width="9" stroke-linecap="round"/><circle cx="80" cy="-29" r="6" fill="{c3}"/>
<path d="M-78 -116H112L70 -50H-42Z" fill="{c}"/><path d="M40 -116H112L70 -50H20Z" fill="{c-}"/><path d="M-84 -126H114Q120 -126 120 -120Q120 -114 114 -114H-84Q-90 -114 -90 -120Q-90 -126 -84 -126Z" fill="{c+}"/><path d="M-57 -104L-42 -70" stroke="{c++}" stroke-width="5" stroke-linecap="round" opacity=".7"/>
""", hold=(-106, -83), shadow=1, c="green", c2="#7E86A8", c3="red", desc="g'ildirakli arava (zambil); dastasi chapda, g'ildiragi o'ngda")

prop("paint-bucket", 96, 112, """
<path d="M-42 -66C-40 -122 40 -122 42 -66" stroke="#8E94B0" stroke-width="5" fill="none"/>
<path d="M-42 -68H42L37 -8Q36 0 28 0H-28Q-36 0 -37 -8Z" fill="{c2}"/><path d="M20 -68H42L37 -8Q36 0 28 0H14C22 -20 24 -46 20 -68Z" fill="{c2-}"/><path d="M-39 -40H39L37 -14H-37Z" fill="{c}"/><path d="M21 -40H39L37 -14H18Z" fill="{c-}"/>
<ellipse cx="0" cy="-68" rx="45" ry="11" fill="{c2+}"/><ellipse cx="0" cy="-68" rx="38" ry="8" fill="{c}"/><path d="M-36 -66H-4Q-2 -54 -6 -46Q-10 -44 -12 -50Q-14 -56 -18 -54Q-20 -36 -25 -36Q-30 -36 -30 -52Z" fill="{c}"/><path d="M-20 -71Q-6 -74 10 -72" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", hold=(0, -106), c="coral", c2="silver", desc="bo'yoq chelagi; c — bo'yoq rangi")

prop("paintbrush", 30, 138, """
<path d="M-6 -88H6L9 -56C9 -36 5 -20 3 -4Q0 2 -3 -4C-5 -20 -9 -36 -9 -56Z" fill="{c2}"/><path d="M2 -88H6L9 -56C9 -36 5 -20 3 -4Q1 0 0 0C4 -30 4 -60 2 -88Z" fill="{c2-}"/><rect x="-11" y="-104" width="22" height="20" rx="3" fill="#A9AFC8"/><path d="M4 -104H8Q11 -104 11 -101V-87Q11 -84 8 -84H4Z" fill="#7E86A8"/>
<path d="M-11 -102C-18 -118 -8 -126 0 -138C8 -126 18 -118 11 -102Z" fill="#E9CFA2"/><path d="M-13 -110C-16 -121 -7 -127 0 -138C7 -127 16 -121 13 -110Q7 -106 3 -112Q-1 -117 -5 -111Q-9 -106 -13 -110Z" fill="{c}"/><path d="M-7 -116Q-6 -121 -3 -125" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", hold=(0, -34), c="blue", c2="red", desc="mo'yqalam, tuki yuqorida; c — bo'yoq rangi")

prop("paint-palette", 134, 100, """
<path fill-rule="evenodd" d="M8 -98C46 -98 67 -72 67 -46C67 -16 38 2 0 0C-40 -2 -67 -22 -67 -46C-67 -58 -56 -62 -46 -58C-34 -54 -26 -62 -30 -72C-36 -90 -16 -98 8 -98ZM-30 -36A11 9 0 1 0 -30 -18A11 9 0 1 0 -30 -36Z" fill="{c}"/>
<path d="M67 -46C67 -16 38 2 0 0C-40 -2 -67 -22 -67 -46C-60 -22 -34 -10 0 -9C36 -8 62 -22 67 -46Z" fill="{c-}"/>
<circle cx="-2" cy="-80" r="10" fill="#E8596A"/><circle cx="26" cy="-76" r="10" fill="#FFD25E"/><circle cx="47" cy="-56" r="10" fill="#46AB79"/><circle cx="42" cy="-30" r="10" fill="#5B8DEF"/><circle cx="14" cy="-22" r="9" fill="#8A6BF7"/>
<path d="M-6 -84Q-4 -87 0 -87M22 -80Q24 -83 28 -83M43 -60Q45 -63 49 -63M38 -34Q40 -37 44 -37" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" fill="none" opacity=".7"/>
""", hold=(-30, -27), c="#E3B27C", desc="bo'yoqlar palitrasi")

_EASEL = ('<path d="M0 -270L6 -14" stroke="{c--}" stroke-width="9" stroke-linecap="round"/><path d="M-10 -262L-62 -4" stroke="{c}" stroke-width="10" stroke-linecap="round"/><path d="M10 -262L62 -4" stroke="{c-}" stroke-width="10" stroke-linecap="round"/><rect x="-12" y="-278" width="24" height="26" rx="5" fill="{c}"/>'
          '<rect x="-76" y="-250" width="152" height="126" rx="4" fill="{c2-}"/><rect x="-76" y="-250" width="146" height="122" rx="4" fill="{c2}"/>')
_EASEL2 = '<rect x="-84" y="-126" width="168" height="12" rx="5" fill="{c}"/><path d="M-84 -118H84Q83 -114 79 -114H-79Q-83 -114 -84 -118Z" fill="{c-}"/><rect x="-14" y="-262" width="28" height="14" rx="4" fill="{c-}"/>'

prop("easel", 170, 278, _EASEL + _EASEL2, shadow=1, c="#C98F62", c2="white", desc="molbert, bo'sh oq mato bilan (mato: x -76..70, y -250..-126)")

prop("easel-painting", 170, 278, _EASEL + """
<rect x="-68" y="-242" width="130" height="108" fill="#BFE3F7"/><circle cx="36" cy="-216" r="13" fill="#FFD25E"/><path d="M-68 -176L-34 -212L-2 -176L22 -194L62 -168V-134H-68Z" fill="{c3}"/><path d="M-68 -158C-30 -176 10 -146 62 -160V-134H-68Z" fill="#7CC59A"/><path d="M-34 -212L-46 -199L-36 -202L-30 -196L-22 -199Z" fill="#FFFFFF"/><path d="M-6 -134C4 -146 -8 -150 2 -158C6 -150 12 -146 14 -134Z" fill="#8FC7F0"/>
""" + _EASEL2, shadow=1, c="#C98F62", c2="white", c3="lilac", desc="molbertdagi manzara surati")

prop("toolbox", 156, 118, """
<path d="M-34 -84V-100Q-34 -112 -22 -112H22Q34 -112 34 -100V-84" stroke="{c2}" stroke-width="10" fill="none"/>
<path d="M-64 -86H64L76 -56H-76Z" fill="{c+}"/><path d="M36 -86H64L76 -56H44Z" fill="{c}"/><rect x="-78" y="-60" width="156" height="60" rx="6" fill="{c}"/><path d="M54 -60H72Q78 -60 78 -54V-6Q78 0 72 0H54Z" fill="{c-}"/><path d="M-78 -46H78V-40H-78Z" fill="{c--}"/>
<rect x="-52" y="-56" width="20" height="26" rx="4" fill="{c2}"/><rect x="32" y="-56" width="20" height="26" rx="4" fill="{c2}"/><path d="M-47 -44H-37M37 -44H47" stroke="#35314F" stroke-width="4" stroke-linecap="round"/><path d="M-64 -24V-12" stroke="{c++}" stroke-width="5" stroke-linecap="round" opacity=".8"/><path d="M-14 -26H14V-14H-14Z" fill="{c-}"/>
""", hold=(0, -112), c="red", c2="silver", desc="asboblar qutisi, yopiq")

prop("pliers", 72, 144, """
<path d="M-6 -84C10 -74 24 -50 28 -6Q24 2 17 -2C10 -36 0 -56 -16 -70Z" fill="{c-}"/><path d="M6 -84C-10 -74 -24 -50 -28 -6Q-24 2 -17 -2C-10 -36 0 -56 16 -70Z" fill="{c}"/><path d="M-22 -24C-19 -40 -13 -54 -5 -62" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-2 -70L-20 -84C-24 -106 -14 -130 -3 -144V-100Z" fill="{c2}"/><path d="M2 -70L20 -84C24 -106 14 -130 3 -144V-100Z" fill="{c2-}"/><path d="M-3 -136H-9M-3 -128H-11M-3 -120H-12M3 -136H9M3 -128H11M3 -120H12" stroke="{c2--}" stroke-width="2"/>
<circle cx="0" cy="-80" r="13" fill="{c2}"/><circle cx="0" cy="-80" r="6" fill="{c2--}"/><circle cx="-2" cy="-82" r="2" fill="{c2++}"/>
""", hold=(0, -30), c="red", c2="#A2A9C4", desc="ombir (ploskogubsi)")

prop("stepladder", 120, 306, """
<path d="M28 -296L56 -5" stroke="{c--}" stroke-width="9" stroke-linecap="round"/><path d="M30 -132L44 -126" stroke="#8E94B0" stroke-width="5"/>
<path d="M-24 -250H18M-28 -204H22M-34 -158H26M-38 -112H30M-43 -66H34M-48 -22H38" stroke="{c-}" stroke-width="12"/><path d="M-24 -254H18M-28 -208H22M-34 -162H26M-38 -116H30M-43 -70H34M-48 -26H38" stroke="{c+}" stroke-width="5"/>
<path d="M-20 -296L-50 -5M16 -296L42 -5" stroke="{c}" stroke-width="10" stroke-linecap="round"/><rect x="-32" y="-306" width="70" height="15" rx="5" fill="{c2}"/><path d="M22 -306H33Q38 -306 38 -301V-296Q38 -291 33 -291H22Z" fill="{c2-}"/>
""", shadow=1, c="#D99A5B", c2="red", desc="ikki oyoqli narvon")

# --- qurol-yarog' va tuzoq ------------------------------------------------------------------------------------

prop("bomb-cartoon", 92, 122, """
<path d="M16 -80C22 -100 36 -86 34 -104" stroke="#D9AE82" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M34 -122L37 -111L46 -114L40 -106L46 -98L36 -100L31 -92L30 -101L20 -102L28 -108L24 -117L33 -113Z" fill="{c2}"/><circle cx="34" cy="-106" r="5" fill="#FFF1D6"/>
<circle cx="-4" cy="-41" r="41" fill="{c}"/><path d="M14 -78A41 41 0 1 1 -28 -8C12 -8 30 -44 14 -78Z" fill="{c-}"/><path d="M2 -86L24 -78L19 -64L-4 -72Z" fill="{c}" stroke="{c}" stroke-width="4" stroke-linejoin="round"/><path d="M2 -86L24 -78L22 -72L0 -80Z" fill="{c+}" stroke="{c+}" stroke-width="3" stroke-linejoin="round"/>
<ellipse cx="-22" cy="-58" rx="7" ry="12" fill="#FFFFFF" opacity=".45" transform="rotate(38 -22 -58)"/>
""", c="#4A4668", c2="orange", desc="multfilm bombasi, pilta yonmoqda")

prop("cannon", 226, 138, """
<path d="M-18 -56L-104 -10L-96 0H-70L20 -38Z" fill="{c2}"/><path d="M-97 -5L20 -44V-38L-70 0H-96Z" fill="{c2-}"/>
<g transform="rotate(-16 0 -72)"><circle cx="-92" cy="-76" r="10" fill="{c-}"/><path d="M-68 -104C-94 -102 -94 -50 -68 -48L92 -58V-94Z" fill="{c}"/><path d="M-86 -68L92 -70V-58L-68 -48C-78 -49 -84 -58 -86 -68Z" fill="{c-}"/><path d="M-58 -105H-46V-48H-58ZM10 -101H20V-52H10Z" fill="{c3}"/><rect x="86" y="-102" width="16" height="52" rx="6" fill="{c+}"/><path d="M98 -102Q102 -100 102 -96V-56Q102 -51 98 -50Z" fill="{c--}"/><path d="M-38 -94H4" stroke="{c++}" stroke-width="5" stroke-linecap="round" opacity=".6"/></g>
<circle cx="-4" cy="-40" r="40" fill="{c2-}"/><circle cx="-4" cy="-40" r="30" fill="{c2++}"/><path d="M-4 -72V-8M-36 -40H28M-27 -63L19 -17M19 -63L-27 -17" stroke="{c2}" stroke-width="7"/><circle cx="-4" cy="-40" r="33" fill="none" stroke="{c2}" stroke-width="6"/><circle cx="-4" cy="-40" r="10" fill="{c3}"/><circle cx="-4" cy="-40" r="4" fill="{c3--}"/>
""", shadow=1, c="#5D5A7C", c2="#A56B43", c3="gold", desc="eski to'p (zambarak), o'ngga qaragan")

prop("toy-pistol", 118, 84, """
<path d="M-30 -66C-30 -86 14 -86 14 -66V-58H-30Z" fill="{c3}"/><path d="M-22 -68Q-20 -75 -10 -76" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M-14 -84H0V-76H-14Z" fill="{c2}"/>
<path d="M-50 -34H-18L-26 -4Q-27 0 -32 0H-52Q-59 0 -57 -7Z" fill="{c}"/><path d="M-28 -34H-18L-26 -4Q-27 0 -32 0H-40Z" fill="{c-}"/><path d="M-20 -36C-20 -14 2 -14 2 -36" stroke="{c-}" stroke-width="6" fill="none"/><path d="M-13 -36C-13 -28 -15 -26 -17 -23" stroke="{c2}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-50 -62H28Q36 -62 36 -54V-42Q36 -34 28 -34H-50Q-56 -34 -56 -42V-54Q-56 -62 -50 -62Z" fill="{c}"/><path d="M-56 -44H36V-42Q36 -34 28 -34H-50Q-56 -34 -56 -42Z" fill="{c-}"/><rect x="34" y="-56" width="14" height="16" rx="3" fill="{c2}"/><rect x="46" y="-53" width="12" height="10" rx="3" fill="{c2-}"/>
<path d="M-44 -54H-14" stroke="{c++}" stroke-width="4" stroke-linecap="round"/><circle cx="18" cy="-49" r="5" fill="{c2}"/>
""", hold=(-40, -18), c="green", c2="orange", c3="sky", desc="o'yinchoq suv to'pponchasi, uchi o'ngda")

prop("tank", 430, 196, """
<path d="M54 -152L196 -160V-146L54 -132Z" fill="{c}"/><path d="M54 -141L196 -152V-146L54 -132Z" fill="{c-}"/><rect x="192" y="-166" width="22" height="26" rx="5" fill="{c-}"/>
<path d="M-60 -178V-184Q-60 -192 -50 -192H-14Q-4 -192 -4 -184V-178Z" fill="{c-}"/><path d="M-84 -178V-196" stroke="{c--}" stroke-width="4" stroke-linecap="round"/>
<path d="M-122 -120C-122 -160 -108 -178 -78 -178H22C56 -178 72 -152 78 -120Z" fill="{c+}"/><path d="M-10 -178H22C56 -178 72 -152 78 -120H10C20 -140 14 -164 -10 -178Z" fill="{c}"/><path d="M-60 -166L-54 -154L-41 -153L-51 -144L-48 -131L-60 -138L-72 -131L-69 -144L-79 -153L-66 -154Z" fill="{c2}"/>
<path d="M-206 -92L-180 -122H122L176 -86L166 -58H-196Z" fill="{c}"/><path d="M-206 -92L-202 -96H161L176 -86L166 -58H-196Z" fill="{c-}"/><path d="M-160 -112H-110M-94 -112H-60" stroke="{c++}" stroke-width="5" stroke-linecap="round" opacity=".6"/>
<path d="M-160 -72H126C156 -72 176 -56 176 -40C172 -16 146 0 116 0H-150C-180 0 -206 -16 -208 -40C-208 -58 -190 -72 -160 -72Z" fill="#4A4763"/><path d="M-160 -60H126C146 -60 162 -50 162 -40C158 -22 138 -12 116 -12H-150C-172 -12 -192 -24 -194 -40C-194 -52 -180 -60 -160 -60Z" fill="#6C6888"/>
<g fill="{c-}"><circle cx="-164" cy="-40" r="19"/><circle cx="-118" cy="-32" r="22"/><circle cx="-68" cy="-32" r="22"/><circle cx="-18" cy="-32" r="22"/><circle cx="32" cy="-32" r="22"/><circle cx="82" cy="-32" r="22"/><circle cx="132" cy="-40" r="19"/></g>
<g fill="{c++}"><circle cx="-164" cy="-40" r="7"/><circle cx="-118" cy="-32" r="8"/><circle cx="-68" cy="-32" r="8"/><circle cx="-18" cy="-32" r="8"/><circle cx="32" cy="-32" r="8"/><circle cx="82" cy="-32" r="8"/><circle cx="132" cy="-40" r="7"/></g>
""", shadow=1, c="olive", c2="yellow", desc="tank, to'pi o'ngga qaragan")

prop("mousetrap", 160, 78, """
<path d="M-60 -48H60L80 -12H-80Z" fill="{c+}"/><path d="M-80 -12H80V-4Q80 0 76 0H-76Q-80 0 -80 -4Z" fill="{c-}"/><path d="M-50 -40H20M-20 -20H40" stroke="{c}" stroke-width="3" stroke-linecap="round"/>
<path d="M-4 -46L-56 -44L-66 -18L6 -16" stroke="#8E94B0" stroke-width="5" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<path d="M-6 -50L-2 -42M-4 -44L0 -36M-2 -38L2 -30M0 -32L4 -24M2 -26L6 -18M4 -20L8 -12" stroke="#6F7596" stroke-width="6" stroke-linecap="round"/><path d="M0 -30L-60 -32" stroke="#CFD2E0" stroke-width="3" stroke-linecap="round"/>
<path d="M18 -34H56L62 -20H20Z" fill="#CFD2E0"/><path d="M22 -30L60 -44V-24H22Z" fill="{c2}"/><path d="M22 -30L52 -60L60 -44Z" fill="{c2+}"/><circle cx="34" cy="-28" r="3" fill="{c2-}"/><circle cx="50" cy="-33" r="4" fill="{c2-}"/><circle cx="46" cy="-47" r="3" fill="{c2}"/>
""", c="#C98F62", c2="yellow", desc="sichqon qopqoni, pishloq bilan")

# --- bayram va sahna ------------------------------------------------------------------------------------------

prop("magic-wand", 92, 152, """
<g transform="rotate(14 0 0)"><rect x="-5" y="-114" width="11" height="112" rx="4" fill="{c}"/><path d="M1 -114H2Q6 -114 6 -110V-6Q6 -2 2 -2H1Z" fill="{c--}"/><path d="M-5 -114H6V-94H-5ZM-5 -18H6V-6Q6 -2 2 -2H-1Q-5 -2 -5 -6Z" fill="#FFFFFF"/><path d="M2 -114H6V-94H2ZM2 -18H6V-6Q6 -2 2 -2Z" fill="#D9D3E6"/></g>
<path d="M28 -152L33 -138L46 -134L33 -130L28 -116L23 -130L10 -134L23 -138Z" fill="{c2}"/><path d="M-6 -146L-3 -137L6 -134L-3 -131L-6 -122L-9 -131L-18 -134L-9 -137Z" fill="{c2}"/><path d="M-22 -112L-19 -104L-11 -101L-19 -98L-22 -90L-25 -98L-33 -101L-25 -104Z" fill="{c3}"/>
<circle cx="-30" cy="-126" r="4" fill="{c2}"/><circle cx="6" cy="-148" r="3" fill="{c3}"/><circle cx="40" cy="-108" r="4" fill="{c3}"/>
""", hold=(6, -24), c="#4A4668", c2="yellow", c3="pink", desc="sehrli tayoqcha, uchidan yulduzlar chiqyapti")

prop("magic-hat", 128, 172, """
<ellipse cx="0" cy="-84" rx="58" ry="15" fill="{c+}"/><ellipse cx="0" cy="-84" rx="44" ry="10" fill="{c--}"/>
<path d="M-14 -126C-30 -150 -26 -172 -18 -172C-8 -172 -4 -150 -4 -128Z" fill="#FFFFFF"/><path d="M14 -126C30 -150 26 -172 18 -172C8 -172 4 -150 4 -128Z" fill="#E9E5F3"/><path d="M-12 -134C-21 -150 -20 -163 -17 -163C-12 -163 -9 -148 -8 -134ZM12 -134C21 -150 20 -163 17 -163C12 -163 9 -148 8 -134Z" fill="#F7B7CC"/>
<path d="M-26 -78V-108C-26 -124 -14 -132 0 -132C14 -132 26 -124 26 -108V-78Z" fill="#FFFFFF"/><circle cx="-10" cy="-110" r="4" fill="#35314F"/><circle cx="10" cy="-110" r="4" fill="#35314F"/><path d="M-4 -102H4L0 -97Z" fill="#F08BA9"/><path d="M0 -97V-94M-6 -93Q-3 -90 0 -94Q3 -90 6 -93" stroke="#8E8AA8" stroke-width="2" stroke-linecap="round" fill="none"/><circle cx="-18" cy="-101" r="5" fill="#F7B7CC" opacity=".7"/><circle cx="18" cy="-101" r="5" fill="#F7B7CC" opacity=".7"/>
<path d="M-58 -84C-56 -70 56 -70 58 -84C58 -64 40 -66 38 -64L46 -10C44 4 -44 4 -46 -10L-38 -64C-40 -66 -58 -64 -58 -84Z" fill="{c}"/><path d="M58 -84C58 -64 40 -66 38 -64L46 -10C44 -4 32 -1 18 0C26 -20 26 -50 16 -74C40 -75 57 -78 58 -84Z" fill="{c-}"/>
<path d="M-38 -64Q0 -56 38 -64L40 -48Q0 -40 -40 -48Z" fill="{c2}"/><path d="M20 -61L38 -64L40 -48L23 -45Z" fill="{c2-}"/><ellipse cx="-20" cy="-76" rx="7" ry="5" fill="#FFFFFF"/><ellipse cx="20" cy="-76" rx="7" ry="5" fill="#FFFFFF"/>
<path d="M50 -140L53 -131L62 -128L53 -125L50 -116L47 -125L38 -128L47 -131ZM-50 -128L-47 -121L-40 -118L-47 -115L-50 -108L-53 -115L-60 -118L-53 -121Z" fill="{c3}"/>
""", c="#4A4668", c2="red", c3="yellow", desc="sehrgar shlyapasi, ichidan quyon chiqqan")

prop("theatre-masks", 158, 126, """
<path d="M66 -96C84 -84 62 -70 76 -52" stroke="{c3}" stroke-width="7" stroke-linecap="round" fill="none"/><path d="M-72 -84C-84 -66 -62 -54 -74 -34" stroke="{c3}" stroke-width="7" stroke-linecap="round" fill="none"/>
<g transform="translate(34 -66) rotate(12)"><path d="M-37 -46Q0 -34 37 -46C44 -4 26 42 0 50C-26 42 -44 -4 -37 -46Z" fill="{c2}"/><path d="M12 -39Q26 -41 37 -46C44 -4 26 42 0 50C16 24 20 -10 12 -39Z" fill="{c2-}"/><path d="M-25 -8Q-14 -20 -6 -6Q-16 -2 -25 -8ZM25 -8Q14 -20 6 -6Q16 -2 25 -8Z" fill="#35314F"/><path d="M-18 30Q0 2 18 30Q0 18 -18 30Z" fill="#35314F"/><path d="M-28 -18L-10 -26M28 -18L10 -26" stroke="{c2--}" stroke-width="4" stroke-linecap="round"/><path d="M16 0Q24 12 16 14Q8 12 16 0Z" fill="#FFFFFF" opacity=".9"/></g>
<g transform="translate(-30 -58) rotate(-10)"><path d="M-39 -48Q0 -34 39 -48C46 -4 28 44 0 52C-28 44 -46 -4 -39 -48Z" fill="{c}"/><path d="M14 -40Q28 -43 39 -48C46 -4 28 44 0 52C18 24 22 -10 14 -40Z" fill="{c-}"/><path d="M-27 -8Q-17 -24 -6 -8Q-17 -14 -27 -8ZM27 -8Q17 -24 6 -8Q17 -14 27 -8Z" fill="#35314F" stroke="#35314F" stroke-width="3" stroke-linejoin="round"/><path d="M-25 8Q0 18 25 8Q20 36 0 37Q-20 36 -25 8Z" fill="#35314F"/><path d="M-12 32Q0 22 12 32Q6 37 0 37Q-6 37 -12 32Z" fill="#E8596A"/><path d="M-30 -36C-31 -24 -31 -16 -30 -8" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/></g>
""", c="yellow", c2="periwinkle", c3="red", desc="teatr niqoblari: kulgan va yig'lagan")

prop("lantern", 82, 146, """
<circle cx="0" cy="-54" r="41" fill="#FFE9A8" opacity=".45"/><path d="M-26 -88C-30 -136 30 -136 26 -88" stroke="{c-}" stroke-width="5" fill="none"/><circle cx="0" cy="-134" r="9" fill="none" stroke="{c}" stroke-width="5"/>
<path d="M-24 -92H24L28 -16H-28Z" fill="#FFF3C9"/><path d="M10 -92H24L28 -16H12Z" fill="#FFE08A"/><path d="M0 -76C12 -60 17 -50 17 -40C17 -28 9 -22 0 -22C-9 -22 -17 -28 -17 -40C-17 -48 -7 -56 0 -76Z" fill="#FFA24A"/><path d="M1 -54C8 -44 10 -40 10 -35C10 -28 5 -24 0 -24C-5 -24 -10 -28 -10 -35C-10 -40 -2 -46 1 -54Z" fill="#FFF1A8"/>
<path d="M-24 -92L-28 -16M24 -92L28 -16" stroke="{c}" stroke-width="6" stroke-linecap="round"/><path d="M-29 -56H29" stroke="{c}" stroke-width="3" opacity=".7"/><path d="M-32 -90Q-18 -110 -14 -120H14Q18 -110 32 -90Z" fill="{c}"/><path d="M6 -120H14Q18 -110 32 -90H12Z" fill="{c-}"/><rect x="-35" y="-94" width="70" height="8" rx="4" fill="{c+}"/>
<path d="M-32 -20H32L37 -4Q37 0 32 0H-32Q-37 0 -37 -4Z" fill="{c}"/><path d="M14 -20H32L37 -4Q37 0 32 0H18Z" fill="{c-}"/>
""", hold=(0, -140), c="#5B6A9E", desc="qo'l fonari (chiroq), ichida olov")

prop("torch-light", 260, 128, """
<path d="M-10 -86L116 -128Q130 -108 130 -64Q130 -20 116 0L-10 -42Z" fill="{c2}" opacity=".35"/><path d="M-10 -80L96 -108Q106 -90 106 -64Q106 -38 96 -20L-10 -48Z" fill="{c2}" opacity=".45"/>
<path d="M-118 -80H-52V-48H-118Q-130 -48 -130 -58V-70Q-130 -80 -118 -80Z" fill="{c}"/><path d="M-130 -60H-52V-48H-118Q-130 -48 -130 -58Z" fill="{c-}"/><path d="M-54 -80L-26 -92V-36L-54 -48Z" fill="{c}"/><path d="M-54 -60H-26V-36L-54 -48Z" fill="{c-}"/>
<rect x="-28" y="-96" width="16" height="64" rx="6" fill="{c3}"/><path d="M-28 -52H-12V-38Q-12 -32 -18 -32H-22Q-28 -32 -28 -38Z" fill="{c3-}"/><ellipse cx="-11" cy="-64" rx="6" ry="25" fill="#FFF7D6"/>
<rect x="-90" y="-86" width="20" height="9" rx="4" fill="#E8596A"/><path d="M-112 -80V-48M-104 -80V-48" stroke="{c--}" stroke-width="3"/><path d="M-96 -72H-60" stroke="{c++}" stroke-width="4" stroke-linecap="round" opacity=".8"/>
""", hold=(-84, -62), c="#5B6A9E", c2="yellow", c3="silver", desc="qo'l fonari, nuri o'ngga tushyapti")

prop("bell", 92, 108, """
<circle cx="0" cy="-98" r="8" fill="none" stroke="{c-}" stroke-width="6"/><circle cx="4" cy="-10" r="10" fill="{c--}"/>
<path d="M0 -92C22 -92 30 -74 31 -54C32 -36 38 -28 45 -20Q46 -14 40 -14H-40Q-46 -14 -45 -20C-38 -28 -32 -36 -31 -54C-30 -74 -22 -92 0 -92Z" fill="{c}"/><path d="M8 -91C24 -88 30 -73 31 -54C32 -36 38 -28 45 -20Q46 -14 40 -14H16C20 -40 22 -70 8 -91Z" fill="{c-}"/>
<path d="M-41 -25H41L45 -20Q46 -14 40 -14H-40Q-46 -14 -45 -20Z" fill="{c+}"/><path d="M20 -25H41L45 -20Q46 -14 40 -14H18Z" fill="{c}"/><path d="M-20 -70C-22 -60 -22 -50 -25 -40" stroke="{c++}" stroke-width="6" stroke-linecap="round" fill="none"/>
""", hold=(0, -100), c="gold", desc="qo'ng'iroq")

prop("party-hat", 78, 116, """
<path d="M0 -102L36 -8Q0 4 -36 -8Z" fill="{c}"/><path d="M0 -102L36 -8Q24 -4 12 -3Q10 -50 0 -102Z" fill="{c-}"/><path d="M-9 -78L16 -60L20 -49L-14 -65ZM-20 -50L27 -31L31 -20L-25 -38ZM-30 -24L4 -3Q-16 -2 -36 -8Z" fill="{c2}"/><path d="M11 -64L16 -60L20 -49L12 -53ZM11 -38L27 -31L31 -20L12 -26Z" fill="{c2-}"/>
<path d="M-37 -10Q0 6 37 -10L39 -4Q0 12 -39 -4Z" fill="{c3}" transform="translate(0 -4)"/><circle cx="-7" cy="-104" r="8" fill="{c3}"/><circle cx="7" cy="-104" r="8" fill="{c3-}"/><circle cx="0" cy="-108" r="8" fill="{c3+}"/><circle cx="0" cy="-99" r="7" fill="{c3}"/>
""", c="violet", c2="yellow", c3="pink", desc="bayram qalpoqchasi; boshga pastki markazi bilan qo'yiladi")

prop("firework", 200, 200, """
<g transform="translate(0 -100)" stroke-linecap="round" fill="none"><path d="M24 0H68M21 12L59 34M12 21L34 59M0 24V68M-12 21L-34 59M-21 12L-59 34M-24 0H-68M-21 -12L-59 -34M-12 -21L-34 -59M0 -24V-68M12 -21L34 -59M21 -12L59 -34" stroke="{c}" stroke-width="6"/>
<path d="M29 8L52 14M21 21L38 38M8 29L14 52M-8 29L-14 52M-21 21L-38 38M-29 8L-52 14M-29 -8L-52 -14M-21 -21L-38 -38M-8 -29L-14 -52M8 -29L14 -52M21 -21L38 -38M29 -8L52 -14" stroke="{c2}" stroke-width="5"/>
<g fill="{c}"><circle cx="82" cy="0" r="6"/><circle cx="71" cy="41" r="6"/><circle cx="41" cy="71" r="6"/><circle cx="0" cy="82" r="6"/><circle cx="-41" cy="71" r="6"/><circle cx="-71" cy="41" r="6"/><circle cx="-82" cy="0" r="6"/><circle cx="-71" cy="-41" r="6"/><circle cx="-41" cy="-71" r="6"/><circle cx="0" cy="-82" r="6"/><circle cx="41" cy="-71" r="6"/><circle cx="71" cy="-41" r="6"/></g>
<g fill="{c3}"><circle cx="66" cy="18" r="4"/><circle cx="48" cy="48" r="4"/><circle cx="18" cy="66" r="4"/><circle cx="-18" cy="66" r="4"/><circle cx="-48" cy="48" r="4"/><circle cx="-66" cy="18" r="4"/><circle cx="-66" cy="-18" r="4"/><circle cx="-48" cy="-48" r="4"/><circle cx="-18" cy="-66" r="4"/><circle cx="18" cy="-66" r="4"/><circle cx="48" cy="-48" r="4"/><circle cx="66" cy="-18" r="4"/><circle r="9"/><circle cx="90" cy="26" r="3"/><circle cx="-90" cy="-26" r="3"/><circle cx="-26" cy="90" r="3"/><circle cx="26" cy="-92" r="3"/></g></g>
""", c="coral", c2="violet", c3="yellow", desc="osmondagi mushak (salyut) portlashi; tungi fonda juda chiroyli")

prop("confetti-popper", 156, 156, """
<path d="M-70 -4L-28 -78L14 -36Z" fill="{c}" stroke="{c}" stroke-width="8" stroke-linejoin="round"/><path d="M-70 -4L-4 -54L14 -36Z" fill="{c-}" stroke="{c-}" stroke-width="8" stroke-linejoin="round"/><path d="M-60 -22L-52 -36L-38 -22L-52 -12ZM-42 -53L-34 -67L3 -30L-10 -23Z" fill="{c2}"/>
<ellipse cx="-7" cy="-57" rx="33" ry="13" fill="{c--}" transform="rotate(45 -7 -57)"/><ellipse cx="-5" cy="-59" rx="25" ry="8" fill="{c2++}" transform="rotate(45 -5 -59)"/>
<path d="M-8 -62C-26 -84 6 -94 -10 -116C-18 -128 -10 -138 -4 -146" stroke="{c3}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M-2 -56C20 -40 28 -66 48 -52C60 -44 66 -50 72 -56" stroke="{c2}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M0 -64C10 -86 28 -76 34 -98C38 -112 52 -108 58 -124" stroke="#F59CBB" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M14 -128L24 -132L28 -122L18 -118ZM62 -88L72 -86L70 -76L60 -78ZM-44 -112L-36 -118L-30 -110L-38 -104ZM40 -28L50 -32L54 -22L44 -18Z" fill="{c}"/><path d="M8 -102L17 -106L20 -96L11 -93ZM66 -110L75 -106L71 -97L62 -101ZM-30 -140L-22 -144L-18 -136L-26 -132Z" fill="{c3}"/>
<circle cx="36" cy="-140" r="5" fill="{c2}"/><circle cx="46" cy="-76" r="5" fill="{c3}"/><circle cx="-30" cy="-92" r="5" fill="{c2}"/><circle cx="72" cy="-134" r="5" fill="#F59CBB"/><circle cx="66" cy="-34" r="4" fill="#F59CBB"/><circle cx="4" cy="-150" r="4" fill="{c}"/>
""", hold=(-46, -26), c="red", c2="yellow", c3="blue", desc="konfetti otadigan xlopushka")

# --- sport zali va maydon -------------------------------------------------------------------------------------

prop("trampoline", 290, 112, """
<path d="M-84 -84V-34M84 -84V-34M-84 -34H84" stroke="{c2--}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-124 -80V-6H-66V-66M124 -80V-6H66V-66" stroke="{c2}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M-120 -74V-10M128 -74V-10" stroke="{c2-}" stroke-width="3"/>
<path d="M-145 -88C-145 -52 145 -52 145 -88V-80C145 -44 -145 -44 -145 -80Z" fill="{c-}"/><ellipse cx="0" cy="-88" rx="145" ry="24" fill="{c}"/><path d="M-130 -92C-112 -104 -70 -109 -30 -110" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/><ellipse cx="0" cy="-88" rx="120" ry="17" fill="{c3}"/><path d="M-100 -91C-70 -99 -20 -101 30 -100" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" fill="none" opacity=".35"/>
""", shadow=1, c="blue", c2="silver", c3="charcoal", desc="batut; sakrash yuzasi y=-88")

prop("punching-bag", 92, 292, """
<rect x="-30" y="-292" width="60" height="10" rx="4" fill="#6F7596"/><circle cx="0" cy="-272" r="8" fill="none" stroke="#8E94B0" stroke-width="5"/><path d="M0 -264L-36 -214M0 -264L-12 -210M0 -264L12 -210M0 -264L36 -214" stroke="#8E94B0" stroke-width="4" stroke-dasharray="7 3"/>
<path d="M-42 -212V-18C-42 6 42 6 42 -18V-212Z" fill="{c}"/><path d="M16 -212H42V-18C42 -8 28 -2 12 0C20 -60 22 -150 16 -212Z" fill="{c-}"/><path d="M-42 -186C-42 -174 42 -174 42 -186V-166C42 -154 -42 -154 -42 -166ZM-42 -50C-42 -38 42 -38 42 -50V-32C42 -20 -42 -20 -42 -32Z" fill="{c2}"/><path d="M18 -178C32 -179 42 -182 42 -186V-166C42 -162 32 -159 18 -158ZM18 -42C32 -43 42 -46 42 -50V-32C42 -28 32 -25 17 -24Z" fill="{c2-}"/>
<ellipse cx="0" cy="-212" rx="42" ry="11" fill="{c+}"/><ellipse cx="0" cy="-212" rx="32" ry="7" fill="{c--}"/><path d="M-30 -146V-76" stroke="{c++}" stroke-width="6" stroke-linecap="round" opacity=".8"/>
""", c="red", c2="charcoal", desc="osma boks qopi; tepasi shiftga/ustunga ulanadi")

_GLOVE = ('<path d="M-25 -36C-35 -58 -36 -100 -2 -104C30 -108 42 -88 38 -64C36 -50 30 -42 26 -34Z" fill="{c%s}"/><path d="M12 -103C34 -102 42 -86 38 -64C36 -50 30 -42 26 -34H8C22 -52 26 -80 12 -103Z" fill="{c%s}"/>'
          '<path d="M-24 -40C-46 -50 -46 -84 -28 -86C-14 -86 -16 -66 -8 -58C-2 -50 -10 -38 -24 -40Z" fill="{c%s}"/><path d="M-26 -38H27L30 -6Q30 0 24 0H-22Q-28 0 -28 -6Z" fill="{c2}"/><path d="M12 -38H27L30 -6Q30 0 24 0H12Z" fill="{c2-}"/>')

prop("boxing-gloves", 160, 114, f"""
<g transform="translate(31 -4) rotate(8) scale(-1 1)">{_GLOVE % ("-", "-", "")}</g><g transform="translate(-30 -3) rotate(-6)">{_GLOVE % ("", "-", "+")}<path d="M-4 -94C6 -96 14 -94 20 -88" stroke="{{c++}}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M-20 -24H18M-20 -14H18" stroke="{{c}}" stroke-width="4" stroke-linecap="round"/></g>
""", c="red", c2="white", desc="bir juft boks qo'lqopi")

prop("finish-ribbon", 376, 330, """
<path d="M-188 0Q-186 -12 -174 -12H-152Q-140 -12 -138 0ZM138 0Q140 -12 152 -12H174Q186 -12 188 0Z" fill="{c2-}"/><rect x="-169" y="-326" width="12" height="318" rx="5" fill="{c2}"/><rect x="157" y="-326" width="12" height="318" rx="5" fill="{c2}"/><path d="M-161 -326V-10M165 -326V-10" stroke="{c2-}" stroke-width="4"/>
<rect x="-176" y="-322" width="352" height="66" rx="4" fill="#FFFFFF"/><path d="M-176 -311H176M-176 -267H176" stroke="#35314F" stroke-width="22" stroke-dasharray="22 22"/><path d="M-154 -289H176" stroke="#35314F" stroke-width="22" stroke-dasharray="22 22"/>
<path d="M-163 -152C-110 -132 -60 -130 0 -140C60 -150 110 -148 163 -154V-134C110 -128 60 -130 0 -120C-60 -110 -110 -112 -163 -132Z" fill="{c}"/><path d="M-163 -138C-110 -118 -60 -116 0 -126C60 -136 110 -134 163 -140V-134C110 -128 60 -130 0 -120C-60 -110 -110 -112 -163 -132Z" fill="{c-}"/>
<path d="M-163 -160L-180 -176M-163 -140L-182 -122M163 -160L180 -176M163 -140L182 -122" stroke="{c}" stroke-width="8" stroke-linecap="round"/>
""", shadow=1, c="red", c2="#8E94B0", desc="marra: shaxmat bannerli darvoza va qizil lenta (y=-140)")

prop("scoreboard-blank", 260, 236, """
<rect x="-92" y="-90" width="14" height="90" fill="{c3}"/><rect x="78" y="-90" width="14" height="90" fill="{c3}"/><path d="M-82 -90H-78V0H-82ZM88 -90H92V0H88Z" fill="{c3-}"/><path d="M-104 -8H-66V0H-104ZM66 -8H104V0H66Z" fill="{c3-}"/>
<rect x="-130" y="-236" width="260" height="158" rx="14" fill="{c}"/><path d="M110 -236H116Q130 -236 130 -222V-92Q130 -78 116 -78H110Z" fill="{c-}"/><rect x="-118" y="-224" width="236" height="30" rx="8" fill="{c+}"/>
<g fill="{c2}"><circle cx="-94" cy="-209" r="5"/><circle cx="-56" cy="-209" r="5"/><circle cx="-18" cy="-209" r="5"/><circle cx="18" cy="-209" r="5"/><circle cx="56" cy="-209" r="5"/><circle cx="94" cy="-209" r="5"/></g>
<rect x="-116" y="-182" width="98" height="90" rx="8" fill="#26233F"/><rect x="18" y="-182" width="98" height="90" rx="8" fill="#26233F"/><path d="M-106 -116V-172H-78ZM28 -116V-172H56Z" fill="#FFFFFF" opacity=".08"/><circle cx="0" cy="-152" r="6" fill="#E8596A"/><circle cx="0" cy="-122" r="6" fill="#E8596A"/>
""", shadow=1, c="navy", c2="yellow", c3="#7E86A8", desc="bo'sh hisob tablosi")

prop("ping-pong-table", 320, 172, """
<path d="M-84 -92V-20M110 -112V-34" stroke="{c2--}" stroke-width="8" stroke-linecap="round"/><path d="M-128 -86V-4M92 -86V-4" stroke="{c2}" stroke-width="10" stroke-linecap="round"/><path d="M-128 -30H92" stroke="{c2-}" stroke-width="5"/>
<path d="M-104 -140H160L116 -92H-160Z" fill="{c}"/><path d="M-160 -92H116L160 -140V-132L118 -82H-160Z" fill="{c-}"/><path d="M-101 -137H153L114 -95H-152Z" fill="none" stroke="#FFFFFF" stroke-width="4"/><path d="M-126 -116H134" stroke="#FFFFFF" stroke-width="2"/>
<path d="M-24 -92V-116L30 -164V-140Z" fill="#FFFFFF" opacity=".55"/><path d="M-24 -100L30 -148M-24 -108L30 -156M-13 -102V-126M-2 -112V-136M9 -122V-146M20 -131V-155" stroke="#8E94B0" stroke-width="1"/><path d="M-25 -88V-116L31 -165V-140" stroke="#FFFFFF" stroke-width="5" stroke-linejoin="round" stroke-linecap="round" fill="none"/>
<ellipse cx="66" cy="-113" rx="20" ry="9" fill="{c3-}"/><ellipse cx="66" cy="-116" rx="20" ry="9" fill="{c3}"/><path d="M50 -110L34 -102" stroke="#C98F62" stroke-width="7" stroke-linecap="round"/><circle cx="-70" cy="-120" r="7" fill="#FFFFFF"/><path d="M-66 -126A7 7 0 0 1 -74 -114C-68 -114 -64 -120 -66 -126Z" fill="#D9D3E6"/>
""", shadow=1, c="#3F78C9", c2="#7E86A8", c3="red", desc="stol tennisi stoli, to'r, raketka va to'p bilan")

prop("ping-pong-paddle", 72, 116, """
<path d="M-9 -44H9V-6Q9 0 3 0H-3Q-9 0 -9 -6Z" fill="{c2}"/><path d="M2 -44H9V-6Q9 0 3 0H2Z" fill="{c2-}"/><path d="M0 -116C22 -116 36 -100 36 -80C36 -62 24 -52 13 -42H-13C-24 -52 -36 -62 -36 -80C-36 -100 -22 -116 0 -116Z" fill="{c2+}"/>
<path d="M0 -112C20 -112 32 -98 32 -80C32 -67 25 -59 18 -52H-18C-25 -59 -32 -67 -32 -80C-32 -98 -20 -112 0 -112Z" fill="{c}"/><path d="M12 -110C26 -105 32 -94 32 -80C32 -67 25 -59 18 -52H4C18 -66 22 -90 12 -110Z" fill="{c-}"/><path d="M-22 -80C-22 -90 -17 -98 -9 -102" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", hold=(0, -20), c="red", c2="#C98F62", desc="stol tennisi raketkasi")

prop("golf-club", 62, 196, """
<path d="M16 -190L-4 -20" stroke="#A9AFC8" stroke-width="5" stroke-linecap="round"/><path d="M16 -190L9 -132" stroke="{c2}" stroke-width="10" stroke-linecap="round"/><path d="M18 -186L12 -134" stroke="{c2+}" stroke-width="3" stroke-dasharray="4 5"/>
<path d="M-6 -30L4 -28L2 -18C16 -20 30 -14 30 -6Q30 0 22 0H-6Q-14 0 -12 -8Z" fill="{c}"/><path d="M-12 -7H30Q30 0 22 0H-6Q-13 0 -12 -7Z" fill="{c-}"/><path d="M6 -13Q14 -14 20 -11" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", hold=(13, -164), c="#6C78A8", c2="charcoal", desc="golf tayog'i, boshi pastda")

prop("bowling", 188, 134, """
<g transform="translate(46 -16)"><path d="M-9 -78C-15 -92 -10 -112 0 -112C10 -112 15 -92 9 -78C7 -64 18 -54 18 -32C18 -16 14 -6 10 0H-10C-14 -6 -18 -16 -18 -32C-18 -54 -7 -64 -9 -78Z" fill="{c2-}"/><path d="M-9 -80H9L9 -70H-9Z" fill="{c-}"/></g>
<g transform="translate(-6 -8)"><path d="M-9 -78C-15 -92 -10 -112 0 -112C10 -112 15 -92 9 -78C7 -64 18 -54 18 -32C18 -16 14 -6 10 0H-10C-14 -6 -18 -16 -18 -32C-18 -54 -7 -64 -9 -78Z" fill="{c2}"/><path d="M4 -111C13 -106 14 -90 9 -78C7 -64 18 -54 18 -32C18 -16 14 -6 10 0H2C10 -30 6 -50 1 -66C2 -84 8 -98 4 -111Z" fill="{c2-}"/><path d="M-9 -80H9L9 -70H-9Z" fill="{c}"/></g>
<g transform="translate(74 0)"><path d="M-9 -78C-15 -92 -10 -112 0 -112C10 -112 15 -92 9 -78C7 -64 18 -54 18 -32C18 -16 14 -6 10 0H-10C-14 -6 -18 -16 -18 -32C-18 -54 -7 -64 -9 -78Z" fill="{c2}"/><path d="M4 -111C13 -106 14 -90 9 -78C7 -64 18 -54 18 -32C18 -16 14 -6 10 0H2C10 -30 6 -50 1 -66C2 -84 8 -98 4 -111Z" fill="{c2-}"/><path d="M-9 -80H9L9 -70H-9Z" fill="{c}"/></g>
<circle cx="-54" cy="-38" r="38" fill="{c3}"/><path d="M-36 -72A38 38 0 1 1 -78 -8C-40 -4 -20 -38 -36 -72Z" fill="{c3-}"/><circle cx="-62" cy="-54" r="5" fill="#35314F"/><circle cx="-47" cy="-56" r="5" fill="#35314F"/><circle cx="-53" cy="-42" r="5" fill="#35314F"/><path d="M-84 -42C-83 -52 -79 -60 -73 -65" stroke="{c3++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", c="red", c2="white", c3="violet", desc="bouling shari va kegllar")

prop("dartboard", 136, 136, """
<circle cx="0" cy="-68" r="68" fill="#35314F"/><circle cx="0" cy="-68" r="52" fill="{c3}"/>
<g transform="translate(0 -68)"><path d="M0 0L-8 -51A52 52 0 0 1 8 -51ZM0 0L24 -46A52 52 0 0 1 37 -37ZM0 0L46 -24A52 52 0 0 1 51 -8ZM0 0L51 8A52 52 0 0 1 46 24ZM0 0L37 37A52 52 0 0 1 24 46ZM0 0L8 51A52 52 0 0 1 -8 51ZM0 0L-24 46A52 52 0 0 1 -37 37ZM0 0L-46 24A52 52 0 0 1 -51 8ZM0 0L-51 -8A52 52 0 0 1 -46 -24ZM0 0L-37 -37A52 52 0 0 1 -24 -46Z" fill="#4A4668"/>
<circle r="50" fill="none" stroke="{c2}" stroke-width="7"/><circle r="50" fill="none" stroke="{c}" stroke-width="7" stroke-dasharray="15.71 15.71" transform="rotate(9)"/><circle r="30" fill="none" stroke="{c2}" stroke-width="6"/><circle r="30" fill="none" stroke="{c}" stroke-width="6" stroke-dasharray="9.42 9.42" transform="rotate(9)"/><circle r="9" fill="{c2}"/><circle r="4" fill="{c}"/>
<path d="M-60 -14A62 62 0 0 1 -26 -56" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none" opacity=".35"/>
<path d="M2 -2L16 -14" stroke="#CFD2E0" stroke-width="3" stroke-linecap="round"/><path d="M14 -12L34 -29" stroke="{c4}" stroke-width="7" stroke-linecap="round"/><path d="M30 -28L34 -44L48 -52L44 -40ZM33 -25L48 -27L56 -40L44 -40Z" fill="{c4}"/><path d="M33 -25L48 -27L56 -40L44 -40Z" fill="{c4-}"/></g>
""", c="red", c2="green", c3="cream", c4="blue", desc="darts taxtasi, markazga o'q tekkan")

prop("basket-ball-court-piece", 470, 356, """
<path d="M-196 -110H196L235 -8H-235Z" fill="{c}"/><path d="M-235 -8H235V0H-235Z" fill="{c--}"/><path d="M-150 -110L-180 -8M-100 -110L-120 -8M100 -110L120 -8M150 -110L180 -8M-206 -84H206M-218 -52H218" stroke="{c-}" stroke-width="2" opacity=".7"/>
<path d="M-54 -106H54L68 -50H-68Z" fill="{c2}"/><path d="M-54 -106H54L68 -50H-68Z" fill="none" stroke="#FFFFFF" stroke-width="4"/><path d="M-46 -50C-50 -26 50 -26 46 -50" fill="{c2+}" stroke="#FFFFFF" stroke-width="4"/><path d="M-152 -106C-190 10 190 10 152 -106" fill="none" stroke="#FFFFFF" stroke-width="4"/><path d="M-192 -106H192" stroke="#FFFFFF" stroke-width="4"/>
<path d="M-34 -104Q-32 -116 -20 -116H20Q32 -116 34 -104Z" fill="#6F7596"/><rect x="-6" y="-272" width="12" height="160" fill="#8E94B0"/><path d="M1 -272H6V-112H1Z" fill="#6F7596"/>
<rect x="-72" y="-356" width="144" height="96" rx="8" fill="#FFFFFF"/><path d="M60 -356H64Q72 -356 72 -348V-268Q72 -260 64 -260H60Z" fill="#D9D3E6"/><rect x="-65" y="-349" width="130" height="82" rx="4" fill="none" stroke="{c3}" stroke-width="4"/><rect x="-23" y="-322" width="46" height="36" fill="none" stroke="{c3}" stroke-width="4"/>
<path d="M-25 -268L-6 -224M-14 -264L6 -224M0 -262L15 -226M14 -264L17 -238M25 -268L6 -224M14 -264L-6 -224M0 -262L-15 -226M-14 -264L-17 -238M-15 -224H15" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" fill="none"/><ellipse cx="0" cy="-268" rx="28" ry="7" fill="none" stroke="{c3}" stroke-width="6"/>
<circle cx="126" cy="-44" r="20" fill="#F58B45"/><path d="M126 -64V-24M106 -44H146M112 -58C122 -50 122 -38 112 -30M140 -58C130 -50 130 -38 140 -30" stroke="#5A3348" stroke-width="2" fill="none" transform="rotate(20 126 -44)"/>
""", c="#E2A868", c2="#5E8FD8", c3="#F2703D", desc="basketbol maydonining bir qismi: savat, chiziqlar, to'p; ustida odam turishi mumkin")

# --- turli moslamalar -----------------------------------------------------------------------------------------

prop("tape-measure", 142, 88, """
<path d="M18 -20H64V-6H18Z" fill="{c2}"/><path d="M64 -22H70V2L64 0Z" fill="#7E86A8" transform="translate(0 -2)"/><path d="M26 -20V-14M34 -20V-11M42 -20V-14M50 -20V-11M58 -20V-14" stroke="#35314F" stroke-width="2"/>
<path d="M-62 0Q-70 0 -70 -8V-46C-70 -70 -54 -82 -32 -82H-14C10 -82 24 -66 24 -44V-6Q24 0 18 0Z" fill="{c}"/><path d="M-2 -81C14 -76 24 -62 24 -44V-6Q24 0 18 0H-4C10 -24 12 -56 -2 -81Z" fill="{c-}"/><circle cx="-25" cy="-42" r="26" fill="{c3}"/><circle cx="-25" cy="-42" r="16" fill="{c2}"/><path d="M-60 -48C-59 -60 -52 -69 -42 -73" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/><rect x="-8" y="-88" width="20" height="10" rx="4" fill="{c3}" transform="translate(0 2)"/>
""", hold=(-24, -42), c="red", c2="yellow", c3="charcoal", desc="o'lchov tasmasi (ruletka)")

prop("spanner-gears", 154, 138, """
<g transform="translate(-14 -80)"><g fill="{c}"><path d="M-11 -58H11L14 58H-14ZM58 -11V11L-58 14V-14Z"/><path d="M-11 -58H11L14 58H-14ZM58 -11V11L-58 14V-14Z" transform="rotate(45)"/><circle r="45"/></g><path d="M18 -41A45 45 0 0 1 -26 37C16 34 32 -8 18 -41Z" fill="{c-}"/><circle r="27" fill="{c-}"/><circle r="19" fill="{c++}"/></g>
<g transform="translate(50 -28)"><g fill="{c3}"><path d="M-6 -28H6L8 28H-8ZM28 -6V6L-28 8V-8Z"/><path d="M-6 -28H6L8 28H-8ZM28 -6V6L-28 8V-8Z" transform="rotate(45)"/><circle r="21"/></g><circle r="9" fill="{c3++}"/></g>
<g transform="translate(-54 -8) rotate(43)"><path d="M-8 -96H8L7 -12H-7Z" fill="{c2}"/><path d="M2 -96H8L7 -12H2Z" fill="{c2-}"/><path d="M-9 -138V-118L0 -111L9 -118V-138C21 -132 26 -119 22 -108C18 -98 11 -93 5 -90H-5C-11 -93 -18 -98 -22 -108C-26 -119 -21 -132 -9 -138Z" fill="{c2}"/><circle cx="0" cy="-8" r="13" fill="{c2}"/><circle cx="0" cy="-8" r="5" fill="{c2--}"/></g>
""", c="periwinkle", c2="#6F7596", c3="amber", desc="tishli g'ildiraklar va gayka kaliti: sozlash, ta'mirlash")

_BAG = ('<path d="M-38 -34L-51 -40L-45 -24ZM38 -34L51 -40L45 -24ZM-40 -8L-51 -1L-36 0ZM40 -8L51 -1L36 0Z" fill="{c--}"/><path d="M-41 -34C-20 -41 20 -41 41 -34C48 -25 48 -11 41 -3C20 2 -20 2 -41 -3C-48 -11 -48 -25 -41 -34Z" fill="{c}"/>'
        '<path d="M-46 -18C-20 -8 24 -8 46 -20C46 -12 45 -7 41 -3C20 2 -20 2 -41 -3C-45 -7 -46 -12 -46 -18Z" fill="{c-}"/><path d="M33 -34C29 -24 29 -14 33 -4" stroke="{c--}" stroke-width="3" stroke-dasharray="5 4" fill="none"/>'
        '<path d="M-32 -30C-18 -33 0 -34 16 -32" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".8"/>')

prop("sandbag", 196, 78, f"""
<g transform="translate(-47 0)">{_BAG}</g><g transform="translate(47 0)">{_BAG}</g><g transform="translate(-2 -37) rotate(-2)">{_BAG}</g>
""", c="#D2B083", desc="qum to'ldirilgan qoplar, uchtasi ustma-ust")

prop("pulley", 124, 270, """
<rect x="-62" y="-270" width="124" height="16" rx="4" fill="{c2}"/><path d="M-62 -260H62V-258Q62 -254 58 -254H-58Q-62 -254 -62 -258Z" fill="{c2-}"/><path d="M-10 -256H10V-196H-10Z" fill="{c3-}"/>
<path d="M-34 -200V-76M34 -200V-28" stroke="#D9AE82" stroke-width="6" stroke-linecap="round"/><path d="M34 -28C36 -14 24 -10 28 0" stroke="#D9AE82" stroke-width="6" stroke-linecap="round" fill="none" transform="translate(0 -4)"/>
<circle cx="0" cy="-202" r="34" fill="{c}"/><path d="M14 -233A34 34 0 1 1 -20 -175C12 -176 28 -204 14 -233Z" fill="{c-}"/><path d="M-34 -202A34 34 0 0 1 34 -202" stroke="#D9AE82" stroke-width="6" fill="none"/><circle cx="0" cy="-202" r="22" fill="{c+}"/><path d="M-6 -250H6V-202H-6Z" fill="{c3}"/><circle cx="0" cy="-202" r="8" fill="{c3--}"/>
<path d="M-34 -78C-24 -78 -24 -62 -34 -62C-44 -62 -44 -78 -34 -78Z" fill="none" stroke="#6F7596" stroke-width="5"/><path d="M-50 -60H-18Q-14 -60 -13 -56L-4 -6Q-4 0 -10 0H-56Q-62 0 -62 -6L-55 -56Q-54 -60 -50 -60Z" fill="{c4}"/><path d="M-26 -60H-18Q-14 -60 -13 -56L-4 -6Q-4 0 -10 0H-22Z" fill="{c4-}"/><path d="M-48 -48L-51 -26" stroke="{c4++}" stroke-width="4" stroke-linecap="round"/>
""", c="amber", c2="wood", c3="#A2A9C4", c4="#6C688C", desc="blok (shkiv) va arqonda yuk; bo'sh uchi o'ngda, (34, -30) dan tortiladi")

prop("hook", 60, 114, """
<path d="M0 -114V-92" stroke="#D9AE82" stroke-width="7" stroke-linecap="round"/><path d="M-14 -94H14L18 -66Q18 -60 12 -60H-12Q-18 -60 -18 -66Z" fill="{c2}"/><path d="M4 -94H14L18 -66Q18 -60 12 -60H6Z" fill="{c2-}"/><circle cx="0" cy="-77" r="5" fill="{c2--}"/>
<path d="M-6 -62H6V-52C8 -46 28 -44 28 -24C28 -8 14 0 0 0C-16 0 -27 -10 -29 -28L-22 -34L-14 -26C-13 -18 -8 -13 0 -13C8 -13 14 -17 14 -24C14 -36 -6 -38 -6 -52Z" fill="{c}"/><path d="M2 -62H6V-52C8 -46 28 -44 28 -24C28 -8 14 0 0 0C-10 0 -18 -4 -23 -11C-10 -2 22 -4 21 -26C20 -40 2 -42 2 -54Z" fill="{c-}"/>
""", hold=(0, -110), c="#8E94B0", c2="amber", desc="ilgak (kran ilgagi), arqonda")

prop("bucket-rope", 104, 262, """
<path d="M0 -262V-146" stroke="#D9AE82" stroke-width="7" stroke-linecap="round"/><path d="M-3 -246L3 -240M-3 -228L3 -222M-3 -210L3 -204M-3 -192L3 -186M-3 -174L3 -168" stroke="#A9794A" stroke-width="3" stroke-linecap="round"/>
<path d="M-44 -78C-40 -126 -16 -146 0 -146C16 -146 40 -126 44 -78" stroke="#7E86A8" stroke-width="6" fill="none"/><path d="M-9 -152Q0 -158 9 -152L10 -138Q0 -132 -10 -138Z" fill="#C2935F"/><path d="M-9 -146H9" stroke="#A9794A" stroke-width="3"/>
<path d="M-50 -82H50L40 -6Q39 0 32 0H-32Q-39 0 -40 -6Z" fill="{c}"/><path d="M24 -82H50L40 -6Q39 0 32 0H16C24 -26 26 -56 24 -82Z" fill="{c-}"/><path d="M-25 -76L-20 0M0 -74V0M25 -76L20 0" stroke="{c--}" stroke-width="2" opacity=".7"/>
<path d="M-48 -64Q0 -54 48 -64L46 -52Q0 -42 -46 -52ZM-43 -26Q0 -16 43 -26L41 -14Q0 -4 -41 -14Z" fill="#7E86A8"/><ellipse cx="0" cy="-82" rx="50" ry="12" fill="{c+}"/><ellipse cx="0" cy="-82" rx="42" ry="9" fill="{c--}"/><ellipse cx="0" cy="-80" rx="38" ry="6" fill="{c2}"/><path d="M-20 -81H0" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity=".7"/>
""", hold=(0, -240), c="#C08552", c2="sky", desc="arqonga osilgan yog'och chelak (quduq), suvli")
