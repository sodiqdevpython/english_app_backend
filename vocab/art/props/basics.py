"""Namuna buyumlar: yangi buyum chizganda shu uslubga qarang."""
from ..core import prop

prop("apple", 56, 62, """
<path d="M0 -50C-10 -58 -28 -54 -28 -30C-28 -10 -14 0 -6 0C-3 0 -2 -2 0 -2C2 -2 3 0 6 0C14 0 28 -10 28 -30C28 -54 10 -58 0 -50Z" fill="{c}"/>
<path d="M6 0C14 0 28 -10 28 -30C28 -42 22 -50 14 -52C22 -34 16 -10 0 -2C2 -2 3 0 6 0Z" fill="{c-}"/>
<ellipse cx="-14" cy="-38" rx="5" ry="8" fill="{c++}" opacity=".7" transform="rotate(20 -14 -38)"/>
<path d="M0 -50C0 -56 2 -60 5 -62" stroke="#7A4D33" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M5 -57C10 -66 20 -66 24 -62C20 -54 11 -53 5 -57Z" fill="#46AB79"/>
""", c="red")

prop("cup", 58, 50, """
<path d="M20 -40C36 -44 38 -16 18 -16" stroke="{c-}" stroke-width="7" fill="none"/>
<path d="M-24 -46H24L20 -6C19 -2 16 0 12 0H-12C-16 0 -19 -2 -20 -6Z" fill="{c}"/>
<path d="M10 -46H24L20 -6C19 -2 16 0 12 0H2C10 -10 12 -30 10 -46Z" fill="{c-}"/>
<ellipse cx="0" cy="-46" rx="24" ry="5" fill="{c+}"/>
<ellipse cx="0" cy="-46" rx="19" ry="3" fill="{c2}"/>
""", hold=(22, -26), c="white", c2="brown", desc="choy/qahva; c2 — ichimlik rangi")

prop("chair", 84, 150, """
<rect x="-36" y="-150" width="12" height="150" rx="5" fill="{c-}"/>
<rect x="-34" y="-146" width="8" height="74" rx="4" fill="{c}"/>
<rect x="30" y="-68" width="10" height="68" rx="5" fill="{c-}"/>
<rect x="-20" y="-68" width="9" height="62" rx="4" fill="{c--}"/>
<rect x="12" y="-68" width="9" height="62" rx="4" fill="{c--}"/>
<rect x="-40" y="-80" width="84" height="16" rx="8" fill="{c}"/>
<rect x="-34" y="-88" width="74" height="12" rx="6" fill="{c2}"/>
""", shadow=1, c="wood", c2="lilac", desc="yon tomondan, o'rindiq balandligi 80; sit pozasi bilan mos")

prop("table", 280, 124, """
<rect x="-120" y="-110" width="14" height="110" rx="6" fill="{c-}"/>
<rect x="106" y="-110" width="14" height="110" rx="6" fill="{c-}"/>
<rect x="-108" y="-108" width="216" height="16" fill="{c--}"/>
<rect x="-140" y="-124" width="280" height="18" rx="9" fill="{c}"/>
<rect x="-132" y="-122" width="264" height="5" rx="2" fill="{c+}"/>
""", shadow=1, c="#C98F62", desc="stol, usti y=-124; ustiga buyum qo'yish mumkin")

prop("tree", 170, 260, """
<path d="M-12 0C-6 -40 -8 -80 -8 -120H10C10 -80 8 -40 16 0Z" fill="#7A4D33"/>
<path d="M4 0C6 -40 4 -80 4 -120H10C10 -80 8 -40 16 0Z" fill="#623C27"/>
<circle cx="-40" cy="-140" r="44" fill="{c-}"/><circle cx="42" cy="-138" r="42" fill="{c-}"/>
<circle cx="0" cy="-190" r="64" fill="{c}"/><circle cx="-30" cy="-152" r="38" fill="{c}"/>
<circle cx="34" cy="-156" r="36" fill="{c}"/><circle cx="-22" cy="-214" r="20" fill="{c+}" opacity=".6"/>
""", shadow=1, c="green")
