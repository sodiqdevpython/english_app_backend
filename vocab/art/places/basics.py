"""Namuna fonlar: yangi joy chizganda shu uslubga qarang (rasmning o'rtasi bo'sh, ranglar xira)."""
from ..core import place

place("room", """
<defs><linearGradient id="bgw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgw)"/>
<rect y="450" width="800" height="150" fill="{c2}"/><rect y="450" width="800" height="8" fill="{c2-}"/>
<path d="M0 505H800M0 555H800M160 458V505M430 505V555M620 458V505M250 555V600" stroke="{c2-}" stroke-width="2" opacity=".5"/>
<rect x="70" y="90" width="170" height="170" rx="14" fill="#fff" opacity=".9"/>
<rect x="82" y="102" width="146" height="146" rx="8" fill="#CFE6FF"/>
<path d="M155 102V248M82 175H228" stroke="#fff" stroke-width="8"/>
<circle cx="112" cy="222" r="22" fill="#C9E6D3"/><circle cx="200" cy="228" r="26" fill="#C9E6D3"/>
""", c="#FFE9D6", c2="#EBCFB3", desc="oddiy xona, chapda deraza; c — devor, c2 — pol")

place("park", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#DCD3FF"/><stop offset="1" stop-color="#F5F0FF"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M0 420C140 350 280 360 420 400C560 440 680 380 800 370V600H0Z" fill="#C9E6D3"/>
<path d="M0 470C200 430 420 450 560 455C660 458 740 440 800 435V600H0Z" fill="#A3D5B3"/>
<g fill="#8CC7A0"><circle cx="60" cy="372" r="34"/><circle cx="98" cy="384" r="26"/><circle cx="742" cy="352" r="34"/><circle cx="704" cy="368" r="24"/></g>
<path d="M90 560l-5 -15M96 560v-19M102 560l5 -14M690 575l-5 -15M696 575v-19M702 575l5 -14" stroke="#46AB79" stroke-width="4" stroke-linecap="round"/>
""", desc="tepaliklar va o't, kunduz")
