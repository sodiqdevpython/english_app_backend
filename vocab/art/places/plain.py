"""Sokin, oddiy fonlar: ramziy rasmlar uchun yumshoq gradient, xira katta shakllar va pol."""
from ..core import place

# --- bir rangli fonlar -----------------------------------------------------------------------------------------

place("plain-lilac", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c++}"/></linearGradient>
<linearGradient id="bgf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c2}"/><stop offset="1" stop-color="{c2+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<circle cx="110" cy="130" r="170" fill="#fff" opacity=".2"/><circle cx="700" cy="250" r="210" fill="#fff" opacity=".22"/>
<circle cx="700" cy="250" r="140" fill="#fff" opacity=".2"/>
<path d="M0 455C200 432 600 432 800 455V600H0Z" fill="url(#bgf)"/>
<ellipse cx="400" cy="535" rx="290" ry="42" fill="#fff" opacity=".22"/>
""", c="#D9CFFB", c2="#C6B9F2", desc="xira binafsha fon, yumshoq doiralar va pol; c — devor, c2 — pol")

place("plain-peach", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c++}"/></linearGradient>
<linearGradient id="bgf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c2}"/><stop offset="1" stop-color="{c2+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<circle cx="400" cy="440" r="370" fill="#fff" opacity=".18"/><circle cx="400" cy="440" r="280" fill="#fff" opacity=".22"/>
<circle cx="400" cy="440" r="190" fill="#fff" opacity=".25"/>
<rect y="445" width="800" height="155" fill="url(#bgf)"/>
<ellipse cx="400" cy="535" rx="290" ry="40" fill="#fff" opacity=".22"/>
""", c="#FFD9C2", c2="#F6C3A6", desc="shaftoli rang fon, o'rtada quyoshdek yarim doiralar; c — devor, c2 — pol")

place("plain-mint", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c++}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<path d="M0 0H250C260 90 200 120 150 170C95 225 60 290 0 290Z" fill="{c}" opacity=".6"/>
<path d="M800 0H620C600 60 650 100 690 150C735 205 720 290 800 330Z" fill="{c}" opacity=".6"/>
<path d="M800 0H710C700 50 740 80 760 120C775 150 770 190 800 210Z" fill="{c2}" opacity=".45"/>
<path d="M0 0H130C140 50 100 80 70 110C45 135 30 160 0 160Z" fill="{c2}" opacity=".45"/>
<path d="M0 440C180 462 330 428 480 440C620 452 700 462 800 444V600H0Z" fill="{c2}"/>
<ellipse cx="400" cy="535" rx="290" ry="38" fill="#fff" opacity=".2"/>
""", c="#CFEBDA", c2="#AFDCC1", desc="yalpiz rang fon, burchaklarda yumshoq shakllar; c — devor, c2 — pol")

place("plain-sky", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c++}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<rect x="-60" y="90" width="300" height="70" rx="35" fill="#fff" opacity=".35"/><rect x="-60" y="140" width="210" height="60" rx="30" fill="#fff" opacity=".35"/>
<rect x="580" y="180" width="300" height="70" rx="35" fill="#fff" opacity=".35"/><rect x="660" y="130" width="220" height="66" rx="33" fill="#fff" opacity=".35"/>
<path d="M0 450C240 430 560 430 800 450V600H0Z" fill="{c2}"/>
<path d="M0 520C240 495 560 495 800 520V600H0Z" fill="#fff" opacity=".18"/>
""", c="#C3E0F8", c2="#A9CFEE", desc="havorang fon, chetlarda xira bulut shakllari; c — devor, c2 — pol")

place("plain-lemon", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c++}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<g fill="#fff" opacity=".28"><path d="M60 0H190L0 330V104Z"/><path d="M330 0H400L142 450H72Z"/><path d="M700 0H800V60L576 450H442Z"/><path d="M800 200V320L725 450H656Z"/></g>
<rect y="450" width="800" height="150" fill="{c2}"/><rect y="450" width="800" height="7" fill="{c2-}" opacity=".35"/>
<ellipse cx="400" cy="535" rx="290" ry="38" fill="#fff" opacity=".28"/>
""", c="#FCEBB0", c2="#F3DB94", desc="limon rang fon, qiya nur yo'llari; c — devor, c2 — pol")

place("plain-rose", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<path d="M150 450V300A250 250 0 0 1 650 300V450Z" fill="#fff" opacity=".28"/>
<path d="M210 450V305A190 190 0 0 1 590 305V450Z" fill="#fff" opacity=".28"/>
<circle cx="40" cy="80" r="110" fill="#fff" opacity=".18"/><circle cx="770" cy="110" r="90" fill="#fff" opacity=".18"/>
<rect y="450" width="800" height="150" fill="{c2}"/><rect y="450" width="800" height="7" fill="{c2-}" opacity=".35"/>
<ellipse cx="400" cy="535" rx="290" ry="38" fill="#fff" opacity=".24"/>
""", c="#F9D0DA", c2="#EDB6C5", desc="pushti fon, o'rtada yumshoq arka; c — devor, c2 — pol")

place("plain-grey", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<g fill="#fff" opacity=".28"><rect x="40" y="50" width="200" height="350" rx="24"/><rect x="280" y="50" width="240" height="350" rx="24"/><rect x="560" y="50" width="200" height="350" rx="24"/></g>
<rect y="436" width="800" height="16" fill="#fff" opacity=".45"/>
<rect y="452" width="800" height="148" fill="{c2}"/>
<ellipse cx="400" cy="535" rx="290" ry="38" fill="#fff" opacity=".24"/>
""", c="#DCDDE8", c2="#C5C6D6", desc="kulrang fon, devorda uchta xira panel; c — devor, c2 — pol")

place("plain-night", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<circle cx="640" cy="130" r="190" fill="#fff" opacity=".05"/><circle cx="640" cy="130" r="120" fill="#fff" opacity=".06"/>
<circle cx="90" cy="340" r="180" fill="#fff" opacity=".04"/>
<g fill="#FFF3D0" opacity=".6"><circle cx="80" cy="80" r="4"/><circle cx="190" cy="150" r="3"/><circle cx="270" cy="60" r="3"/><circle cx="420" cy="100" r="4"/><circle cx="520" cy="50" r="3"/><circle cx="740" cy="260" r="4"/><circle cx="60" cy="230" r="3"/><circle cx="700" cy="60" r="3"/></g>
<path d="M0 455C200 432 600 432 800 455V600H0Z" fill="{c3}"/>
<ellipse cx="400" cy="535" rx="290" ry="40" fill="#fff" opacity=".08"/>
""", c="#393468", c2="#5D5795", c3="#4B457F", desc="to'q ko'k-binafsha tun foni, mayda yulduzlar; c/c2 — osmon, c3 — pol")

place("plain-cream", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<path d="M0 0H800V110C680 170 560 60 400 110C250 156 130 90 0 140Z" fill="{c2}" opacity=".35"/>
<path d="M0 0H800V50C680 110 560 10 400 55C250 98 130 40 0 80Z" fill="{c2}" opacity=".35"/>
<circle cx="60" cy="330" r="120" fill="#fff" opacity=".4"/><circle cx="750" cy="310" r="140" fill="#fff" opacity=".4"/>
<rect y="450" width="800" height="150" fill="{c2}"/><rect y="450" width="800" height="7" fill="{c2-}" opacity=".35"/>
<ellipse cx="400" cy="535" rx="290" ry="38" fill="#fff" opacity=".3"/>
""", c="#FBF1DE", c2="#EBD9BC", desc="sutrang fon, tepada yumshoq to'lqin; c — devor, c2 — pol")

place("plain-teal", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<g fill="none" stroke="#fff" opacity=".22"><circle cx="0" cy="450" r="110" stroke-width="36"/><circle cx="0" cy="450" r="200" stroke-width="36"/><circle cx="800" cy="0" r="120" stroke-width="36"/><circle cx="800" cy="0" r="210" stroke-width="36"/></g>
<path d="M0 446C220 436 580 462 800 442V600H0Z" fill="{c2}"/>
<ellipse cx="400" cy="535" rx="290" ry="38" fill="#fff" opacity=".18"/>
""", c="#A9D8D6", c2="#86C2C1", desc="moviy-yashil fon, burchaklarda halqalar; c — devor, c2 — pol")

# --- naqshli va kayfiyatli fonlar ------------------------------------------------------------------------------

place("sunburst", """
<defs><radialGradient id="bgr" cx=".5" cy=".5" r=".62"><stop offset="0" stop-color="#fff" stop-opacity=".85"/><stop offset=".45" stop-color="#fff" stop-opacity=".3"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>
<rect width="800" height="600" fill="{c+}"/>
<path d="M400 300L341 -216L458 -216ZM400 300L571 -190L676 -140ZM400 300L767 -67L840 23ZM400 300L890 128L916 241ZM400 300L916 358L890 471ZM400 300L840 576L767 667ZM400 300L676 740L571 790ZM400 300L458 816L341 816ZM400 300L228 790L123 740ZM400 300L32 667L-40 576ZM400 300L-90 471L-116 358ZM400 300L-116 241L-90 128ZM400 300L-40 23L32 -67ZM400 300L123 -140L228 -190Z" fill="{c}"/>
<rect width="800" height="600" fill="url(#bgr)"/>
""", c="#FFDFA0", desc="markazdan tarqalgan yumshoq nurlar, pol yo'q; c — nurlar rangi")

place("hills-soft", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset=".75" stop-color="{c++}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<circle cx="640" cy="130" r="80" fill="#fff" opacity=".25"/><circle cx="640" cy="130" r="50" fill="#fff" opacity=".45"/>
<path d="M0 330C110 230 220 240 330 320C430 390 560 250 660 260C730 266 770 300 800 320V600H0Z" fill="{c2++}"/>
<path d="M0 400C120 330 260 350 390 400C520 446 660 340 800 380V600H0Z" fill="{c2+}"/>
<path d="M0 470C180 420 380 440 520 455C640 466 730 446 800 435V600H0Z" fill="{c2}"/>
<path d="M0 540C220 500 520 520 800 560V600H0Z" fill="#fff" opacity=".12"/>
""", c="#CFE0FA", c2="#A9D6B5", desc="uch qavat yumshoq tepalik va xira quyosh; c — osmon, c2 — tepaliklar")

place("dots-soft", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<path d="M40 40h1M120 40h1M200 40h1M280 40h1M360 40h1M440 40h1M520 40h1M600 40h1M680 40h1M760 40h1M80 110h1M160 110h1M240 110h1M320 110h1M400 110h1M480 110h1M560 110h1M640 110h1M720 110h1M40 180h1M120 180h1M200 180h1M280 180h1M360 180h1M440 180h1M520 180h1M600 180h1M680 180h1M760 180h1M80 250h1M160 250h1M240 250h1M320 250h1M400 250h1M480 250h1M560 250h1M640 250h1M720 250h1M40 320h1M120 320h1M200 320h1M280 320h1M360 320h1M440 320h1M520 320h1M600 320h1M680 320h1M760 320h1M80 390h1M160 390h1M240 390h1M320 390h1M400 390h1M480 390h1M560 390h1M640 390h1M720 390h1" stroke="#fff" stroke-width="20" stroke-linecap="round" opacity=".5"/>
<rect y="444" width="800" height="12" fill="#fff" opacity=".6"/><rect y="456" width="800" height="144" fill="{c2}"/>
<ellipse cx="400" cy="535" rx="290" ry="36" fill="#fff" opacity=".22"/>
""", c="#F6D9E6", c2="#D9BFE3", desc="oq nuqtali devor va pol; c — devor, c2 — pol")

place("waves-soft", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c++}"/><stop offset="1" stop-color="{c+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<path d="M0 140C100 90 180 90 270 130S450 180 540 130S710 80 800 130V600H0Z" fill="{c}" opacity=".25"/>
<path d="M0 230C90 270 180 270 270 225S450 180 540 225S710 270 800 220V600H0Z" fill="{c}" opacity=".3"/>
<path d="M0 330C100 285 180 285 270 325S450 370 540 325S710 280 800 325V600H0Z" fill="{c}" opacity=".4"/>
<path d="M0 440C90 470 180 470 270 440S450 415 540 440S710 470 800 436V600H0Z" fill="{c}"/>
<path d="M0 540C100 515 180 515 270 538S450 560 540 538S710 515 800 536V600H0Z" fill="{c-}" opacity=".35"/>
""", c="#A5CDEB", desc="qavatma-qavat yumshoq to'lqinlar; c — to'lqin rangi")

place("clouds-soft", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c++}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<g fill="#fff" opacity=".75"><path d="M40 170a34 34 0 0 1 6 -67a52 52 0 0 1 98 -14a42 42 0 0 1 60 26a28 28 0 0 1 2 55Z"/><path d="M590 130a28 28 0 0 1 4 -55a44 44 0 0 1 82 -10a34 34 0 0 1 50 22a22 22 0 0 1 0 43Z"/></g>
<g fill="#fff" opacity=".45"><path d="M330 90a18 18 0 0 1 3 -36a28 28 0 0 1 52 -6a22 22 0 0 1 32 14a14 14 0 0 1 0 28Z"/><path d="M640 300a26 26 0 0 1 4 -52a42 42 0 0 1 78 -10a34 34 0 0 1 48 22a20 20 0 0 1 0 40Z"/><path d="M-20 330a26 26 0 0 1 4 -50a40 40 0 0 1 76 -8a32 32 0 0 1 46 20a19 19 0 0 1 0 38Z"/></g>
<path d="M0 470C10 420 70 400 120 430C150 390 230 390 260 432C310 408 370 414 400 440C440 408 510 410 540 434C580 390 660 394 690 432C730 402 790 420 800 456V600H0Z" fill="#fff" opacity=".7"/>
<path d="M0 520C40 470 110 470 150 500C200 466 280 470 320 502C370 474 450 474 500 502C550 468 630 470 670 500C710 474 770 476 800 506V600H0Z" fill="#fff"/>
""", c="#B9D9F7", desc="osmon va bulutlar, pastda bulutdan pol; c — osmon")

place("spotlight-dark", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c2}" stop-opacity=".75"/><stop offset="1" stop-color="{c2}" stop-opacity=".22"/></linearGradient>
<radialGradient id="bgr" cx=".5" cy=".5" r=".7"><stop offset="0" stop-color="{c+}"/><stop offset="1" stop-color="{c}"/></radialGradient></defs>
<rect width="800" height="600" fill="url(#bgr)"/>
<rect y="450" width="800" height="150" fill="{c-}" opacity=".75"/>
<path d="M362 40L170 530A230 44 0 0 0 630 530L438 40Z" fill="url(#bga)"/>
<ellipse cx="400" cy="530" rx="230" ry="44" fill="{c2}" opacity=".5"/>
<rect x="394" width="12" height="14" fill="#8B86AE"/><path d="M366 14H434L446 44H354Z" fill="#8B86AE"/><ellipse cx="400" cy="44" rx="46" ry="8" fill="{c2}"/>
""", c="#3F3A66", c2="#FFF0C4", desc="qorong'i xona, o'rtada bitta yorug'lik konusi; c — xona, c2 — nur")

place("split-day-night", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE0FA"/><stop offset="1" stop-color="#F3F8FF"/></linearGradient>
<linearGradient id="bgb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B3670"/><stop offset="1" stop-color="#7A72B5"/></linearGradient></defs>
<rect width="400" height="600" fill="url(#bga)"/><rect x="400" width="400" height="600" fill="url(#bgb)"/>
<circle cx="110" cy="110" r="74" fill="#FFE7A3" opacity=".5"/><circle cx="110" cy="110" r="50" fill="#FFD978"/>
<path d="M230 150a22 22 0 0 1 3 -44a34 34 0 0 1 64 -8a28 28 0 0 1 40 18a17 17 0 0 1 0 34Z" fill="#fff" opacity=".85"/>
<circle cx="690" cy="110" r="74" fill="#fff" opacity=".07"/>
<path d="M704 60A52 52 0 1 0 744 134A44 44 0 0 1 704 60Z" fill="#FFF0C4"/>
<g fill="#FFF0C4" opacity=".8"><circle cx="450" cy="70" r="4"/><circle cx="530" cy="130" r="3"/><circle cx="590" cy="50" r="4"/><circle cx="480" cy="210" r="3"/><circle cx="620" cy="220" r="3"/><circle cx="760" cy="230" r="4"/></g>
<path d="M0 400C110 340 270 360 400 410V600H0Z" fill="#CBE7D2"/><path d="M400 410C530 440 680 350 800 380V600H400Z" fill="#5F5A98"/>
<path d="M0 460C140 430 280 440 400 450V600H0Z" fill="#A9D6B5"/><path d="M400 450C540 462 690 440 800 445V600H400Z" fill="#4C477F"/>
<rect x="398" width="4" height="600" fill="#fff" opacity=".5"/>
""", desc="chap yarmi — kunduz (quyosh), o'ng yarmi — tun (oy, yulduzlar)")

place("split-warm-cold", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFCB9A"/><stop offset="1" stop-color="#FFF0DC"/></linearGradient>
<linearGradient id="bgb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B4D0EE"/><stop offset="1" stop-color="#EAF3FC"/></linearGradient></defs>
<rect width="400" height="600" fill="url(#bga)"/><rect x="400" width="400" height="600" fill="url(#bgb)"/>
<circle cx="120" cy="120" r="86" fill="#fff" opacity=".25"/><circle cx="120" cy="120" r="56" fill="#FFB067"/>
<path d="M0 410C120 350 280 370 400 420V600H0Z" fill="#F9D7A8"/><path d="M0 465C140 435 290 445 400 455V600H0Z" fill="#F1C48C"/>
<g fill="none" stroke="#93B98A" stroke-linecap="round" stroke-linejoin="round"><path d="M70 480V330" stroke-width="30"/><path d="M70 430H28V385M70 410H112V365" stroke-width="20"/></g><path d="M8 496C30 470 110 470 134 496Z" fill="#F1C48C"/>
<path d="M400 420L520 300L590 370L690 260L800 370V600H400Z" fill="#CBDDF0"/>
<path d="M520 300L484 336L506 330L520 344L536 328L552 332ZM690 260L648 306L672 300L692 318L712 300L732 302Z" fill="#fff"/>
<path d="M740 330L700 400H718L686 466H794L762 400H780Z" fill="#8DB5BE"/><path d="M740 330L716 372L730 366L742 376L754 366L764 372Z" fill="#fff"/><rect x="732" y="466" width="16" height="22" fill="#A08D91"/>
<path d="M400 455C540 470 690 440 800 460V600H400Z" fill="#F4F9FE"/>
<path d="M450 60h1M540 120h1M610 50h1M700 110h1M770 60h1M470 190h1M610 200h1M770 200h1M430 280h1" stroke="#fff" stroke-width="12" stroke-linecap="round"/>
<rect x="398" width="4" height="600" fill="#fff" opacity=".6"/>
""", desc="chap yarmi — issiq cho'l (quyosh, kaktus), o'ng yarmi — sovuq qish (tog', qor, archa)")

place("split-green-grey", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C2E4F7"/><stop offset="1" stop-color="#F2FAF6"/></linearGradient>
<linearGradient id="bgb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BDBDCB"/><stop offset="1" stop-color="#E2E1E8"/></linearGradient></defs>
<rect width="400" height="600" fill="url(#bga)"/><rect x="400" width="400" height="600" fill="url(#bgb)"/>
<circle cx="300" cy="90" r="42" fill="#FFE08F"/>
<path d="M0 400C120 350 280 370 400 415V600H0Z" fill="#C6E8CC"/><path d="M400 415C530 370 680 350 800 400V600H400Z" fill="#CBCAD5"/>
<path d="M0 460C140 436 280 444 400 452V600H0Z" fill="#9FD3AC"/><path d="M400 452C540 444 680 436 800 460V600H400Z" fill="#B5B3C2"/>
<path d="M82 480L88 300H104L110 480Z" fill="#B58D74"/><g fill="#86C795"><circle cx="96" cy="200" r="72"/><circle cx="44" cy="258" r="50"/><circle cx="150" cy="258" r="52"/><circle cx="96" cy="270" r="50"/></g>
<g fill="#F4A3B4"><circle cx="60" cy="210" r="8"/><circle cx="120" cy="180" r="8"/><circle cx="150" cy="260" r="8"/><circle cx="80" cy="270" r="8"/></g>
<path d="M680 482C694 470 694 420 693 340L682 178H692L714 300L716 340C716 420 718 470 734 482Z" fill="#8F8A9E"/><g fill="none" stroke="#8F8A9E" stroke-linecap="round"><path d="M702 356L640 260M706 316L764 220" stroke-width="12"/><path d="M664 294L624 290M654 280L658 226M738 260L778 262M744 250L738 200M690 224L660 180M686 182L694 150" stroke-width="7"/></g>
<path d="M450 130a24 24 0 0 1 3 -48a36 36 0 0 1 68 -8a30 30 0 0 1 42 19a18 18 0 0 1 0 37Z" fill="#A5A4B5"/>
<g fill="#fff"><circle cx="30" cy="540" r="8"/><circle cx="150" cy="565" r="8"/><circle cx="210" cy="490" r="7"/></g><g fill="#FFD25E"><circle cx="30" cy="540" r="4"/><circle cx="150" cy="565" r="4"/><circle cx="210" cy="490" r="3"/></g>
<path d="M610 600L640 570L620 548L660 520M640 570L690 580M740 520L770 535L760 560" fill="none" stroke="#9896A8" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="398" width="4" height="600" fill="#fff" opacity=".6"/>
""", desc="chap yarmi — yashil, jonli (daraxt, gul), o'ng yarmi — kulrang, so'lg'in (quruq daraxt, yoriq yer)")

# --- sirtlar ---------------------------------------------------------------------------------------------------

place("desk-top", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c+}"/></linearGradient>
<linearGradient id="bgf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c2}"/><stop offset="1" stop-color="{c2+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<circle cx="130" cy="120" r="150" fill="#fff" opacity=".22"/><circle cx="700" cy="200" r="180" fill="#fff" opacity=".2"/>
<rect y="372" width="800" height="8" fill="{c2--}" opacity=".18"/>
<rect y="380" width="800" height="186" fill="url(#bgf)"/>
<path d="M0 418H800M0 464H800M0 516H800" stroke="{c2-}" stroke-width="3" opacity=".45"/>
<path d="M60 398C140 392 190 404 260 398M520 440C590 434 650 446 740 438M90 490C170 482 250 498 330 488M560 540C620 534 700 546 760 538M300 442C340 438 380 444 410 441" fill="none" stroke="{c2-}" stroke-width="3" stroke-linecap="round" opacity=".35"/>
<rect y="380" width="800" height="5" fill="#fff" opacity=".35"/>
<rect y="566" width="800" height="34" fill="{c2-}"/><rect y="566" width="800" height="6" fill="#fff" opacity=".25"/>
""", c="#DCE6F3", c2="#DDB993", desc="yog'och stol usti (y 380 dan past), bo'sh devor; c — devor, c2 — yog'och")

place("table-top", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<path d="M0 0H60V400H0ZM130 0H190V400H130ZM260 0H320V400H260ZM390 0H450V400H390ZM520 0H580V400H520ZM650 0H710V400H650ZM780 0H800V400H780Z" fill="#fff" opacity=".22"/>
<rect y="392" width="800" height="8" fill="{c-}" opacity=".3"/>
<rect y="400" width="800" height="150" fill="{c2++}"/>
<path d="M61 400H123L26 550H-58ZM215 400H277L234 550H150ZM369 400H431L442 550H358ZM523 400H585L650 550H566ZM677 400H739L858 550H774Z" fill="{c2}" opacity=".45"/>
<path d="M0 418H800V440H0ZM0 470H800V504H0Z" fill="{c2}" opacity=".4"/>
<path d="M0 550H800V584Q775 602 750 584Q725 602 700 584Q675 602 650 584Q625 602 600 584Q575 602 550 584Q525 602 500 584Q475 602 450 584Q425 602 400 584Q375 602 350 584Q325 602 300 584Q275 602 250 584Q225 602 200 584Q175 602 150 584Q125 602 100 584Q75 602 50 584Q25 602 0 584Z" fill="{c2+}"/>
<rect y="550" width="800" height="5" fill="#fff" opacity=".6"/>
""", c="#FBEAD6", c2="#F0A9A9", desc="katak dasturxonli stol usti (y 400 dan past), yo'l-yo'l devor; c — devor, c2 — dasturxon")

# --- oddiy xona va qurilmalar ----------------------------------------------------------------------------------

place("shelf-wall", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<rect y="450" width="800" height="150" fill="{c2+}"/><rect y="442" width="800" height="12" fill="#fff" opacity=".6"/>
<g fill="{c-}" opacity=".4"><rect x="60" y="136" width="680" height="8"/><rect x="20" y="256" width="170" height="8"/><rect x="610" y="256" width="170" height="8"/><rect x="20" y="376" width="170" height="8"/><rect x="610" y="376" width="170" height="8"/></g>
<g fill="{c2}"><rect x="50" y="120" width="700" height="16" rx="4"/><rect x="10" y="240" width="190" height="16" rx="4"/><rect x="600" y="240" width="190" height="16" rx="4"/><rect x="10" y="360" width="190" height="16" rx="4"/><rect x="600" y="360" width="190" height="16" rx="4"/></g>
<g fill="#B7C9EA"><rect x="80" y="52" width="20" height="68" rx="3"/><rect x="126" y="62" width="22" height="58" rx="3"/><rect x="620" y="172" width="22" height="68" rx="3"/><path d="M36 360L30 300H82L76 360Z"/></g>
<g fill="#F2BFC4"><rect x="102" y="44" width="22" height="76" rx="3"/><rect x="644" y="180" width="18" height="60" rx="3"/><rect x="700" y="312" width="66" height="48" rx="6"/><circle cx="60" cy="214" r="26"/></g>
<g fill="#F6DDA6"><rect x="664" y="168" width="24" height="72" rx="3"/><rect x="110" y="310" width="24" height="50" rx="3"/><rect x="136" y="300" width="20" height="60" rx="3"/><rect x="620" y="84" width="60" height="36" rx="6"/></g>
<path d="M694 312H772V324H694ZM614 76H686V88H614Z" fill="#fff" opacity=".6"/><rect x="622" y="308" width="42" height="12" rx="4" fill="{c2}"/>
<g fill="#A3CFB0"><circle cx="150" cy="190" r="18"/><circle cx="132" cy="204" r="14"/><circle cx="168" cy="204" r="14"/><circle cx="56" cy="284" r="18"/><circle cx="38" cy="292" r="12"/><circle cx="74" cy="292" r="12"/></g>
<path d="M130 210H170L164 240H136ZM730 240C712 216 726 206 730 190H750C754 206 768 216 750 240ZM624 360V326Q624 316 634 316H652Q662 316 662 326V360Z" fill="#fff" opacity=".85"/>
""", c="#E4DDF6", c2="#D8B898", desc="devorda javonlar (kitob, guldon, quti) chetlarda, o'rta bo'sh; c — devor, c2 — yog'och")

place("floor-only", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c+}"/></linearGradient>
<linearGradient id="bgf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c2}"/><stop offset="1" stop-color="{c2+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<path d="M0 0H330L90 450H0Z" fill="#fff" opacity=".14"/><path d="M430 0H560L320 450H190Z" fill="#fff" opacity=".14"/>
<rect y="450" width="800" height="150" fill="url(#bgf)"/>
<rect y="428" width="800" height="22" fill="#fff" opacity=".75"/><rect y="450" width="800" height="7" fill="{c2-}" opacity=".5"/>
<path d="M340 457L300 600M460 457L500 600M220 457L100 600M580 457L700 600M100 457L-100 600M700 457L900 600" stroke="{c2-}" stroke-width="3" opacity=".35"/>
""", c="#D9E9E4", c2="#E3C9AC", desc="bo'sh devor, plintus va taxta pol; c — devor, c2 — pol")

place("stage-simple", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c2}"/><stop offset="1" stop-color="{c2+}"/></linearGradient>
<linearGradient id="bgl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity=".12"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<rect y="440" width="800" height="130" fill="#E2BE98"/><rect y="440" width="800" height="6" fill="#C79F7E" opacity=".6"/>
<path d="M0 476H800M0 520H800" stroke="#C79F7E" stroke-width="3" opacity=".45"/>
<path d="M340 60L200 510H600L460 60Z" fill="url(#bgl)"/><ellipse cx="400" cy="512" rx="220" ry="36" fill="#FFF6DD" opacity=".55"/>
<rect y="566" width="800" height="34" fill="#B98F72"/><rect y="566" width="800" height="6" fill="#fff" opacity=".3"/>
<path d="M0 0H170C168 180 150 330 120 480H0Z" fill="{c}"/><path d="M800 0H630C632 180 650 330 680 480H800Z" fill="{c}"/>
<path d="M36 60C38 220 34 350 28 480H56C64 340 66 200 64 60ZM104 60C104 220 96 350 82 480H104C122 340 132 200 132 60ZM764 60C762 220 766 350 772 480H744C736 340 734 200 736 60ZM696 60C696 220 704 350 718 480H696C678 340 668 200 668 60Z" fill="{c-}" opacity=".5"/>
<path d="M0 0H800V62Q750 108 700 66Q650 108 600 66Q550 108 500 66Q450 108 400 66Q350 108 300 66Q250 108 200 66Q150 108 100 66Q50 108 0 62Z" fill="{c+}"/>
<path d="M0 62Q50 108 100 66Q150 108 200 66Q250 108 300 66Q350 108 400 66Q450 108 500 66Q550 108 600 66Q650 108 700 66Q750 108 800 62" fill="none" stroke="#F8DFA2" stroke-width="7"/>
""", c="#DB8E9C", c2="#CFC4EC", desc="yog'och sahna, yon pardalar, o'rtada yumshoq nur; c — parda, c2 — orqa devor")

place("horizon-road", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset=".6" stop-color="#FFF6EC"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<circle cx="400" cy="300" r="120" fill="#FFE3B0" opacity=".45"/><circle cx="400" cy="300" r="66" fill="#FFDC9A" opacity=".8"/>
<path d="M0 290C90 240 170 270 250 310C320 336 360 330 400 334C470 330 520 300 590 286C670 262 740 270 800 300V360H0Z" fill="{c2++}"/>
<path d="M0 340C200 322 600 322 800 340V600H0Z" fill="{c2+}"/>
<path d="M0 420C100 400 220 400 300 412L190 600H0ZM800 420C700 400 580 400 500 412L610 600H800Z" fill="{c2}" opacity=".7"/>
<path d="M388 329H412L690 600H110Z" fill="#B9B7C9"/>
<path d="M388 329L110 600H134L391 329ZM412 329L690 600H666L409 329Z" fill="#fff" opacity=".75"/>
<path d="M398 340H402L403 354H397ZM396 368H404L406 390H394ZM393 412H407L410 446H390ZM389 476H411L415 526H385ZM384 562H416L420 600H380Z" fill="#fff" opacity=".85"/>
<g fill="{c2-}" opacity=".6"><circle cx="60" cy="380" r="26"/><circle cx="96" cy="388" r="18"/><circle cx="742" cy="378" r="28"/><circle cx="704" cy="388" r="18"/></g>
""", c="#C9DAF8", c2="#A9D3AE", desc="ufqqa ketgan yo'l o'rtada, quyosh va tepaliklar; c — osmon, c2 — dala")

place("stairs-place", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<circle cx="180" cy="150" r="80" fill="#fff" opacity=".35"/><circle cx="180" cy="150" r="54" fill="#fff" opacity=".45"/>
<rect y="450" width="800" height="150" fill="{c2++}"/><rect y="440" width="240" height="12" fill="#fff" opacity=".6"/>
<path d="M300 502L374 502L304 412L230 412ZM374 464L448 464L378 374L304 374ZM448 426L522 426L452 336L378 336ZM522 388L596 388L526 298L452 298ZM596 350L670 350L600 260L526 260ZM670 312L744 312L674 222L600 222ZM744 274L818 274L748 184L674 184Z" fill="{c2+}"/>
<path d="M300 540L300 502L230 412L230 450ZM374 502L374 464L304 374L304 412ZM448 464L448 426L378 336L378 374ZM522 426L522 388L452 298L452 336ZM596 388L596 350L526 260L526 298ZM670 350L670 312L600 222L600 260ZM744 312L744 274L674 184L674 222Z" fill="{c2-}" opacity=".8"/>
<path d="M300 540V502H374V464H448V426H522V388H596V350H670V312H744V274H818V600H300Z" fill="{c2}"/>
<path d="M300 505H374M374 467H448M448 429H522M522 391H596M596 353H670M670 315H744M744 277H818" stroke="#fff" stroke-width="6" opacity=".5"/>
<path d="M236 412V300M384 336V224M532 260V148M680 184V72" stroke="{c2-}" stroke-width="7" stroke-linecap="round" opacity=".7"/>
<path d="M236 300L810 5" stroke="{c2--}" stroke-width="12" stroke-linecap="round" opacity=".65"/>
""", c="#DDEBF7", c2="#CDBBDD", desc="o'ngga ko'tarilgan keng zina, tutqich bilan; zinadagi oyoq y: x340→480, x480→404, x630→328; c — devor, c2 — zina")

place("wall-door", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<circle cx="130" cy="180" r="170" fill="#fff" opacity=".18"/>
<rect y="450" width="800" height="150" fill="#E6D3BE"/><rect y="432" width="800" height="18" fill="#fff" opacity=".7"/><rect y="450" width="800" height="6" fill="#C9AF97" opacity=".6"/>
<path d="M562 450V126Q562 112 576 112H748Q762 112 762 126V450Z" fill="#fff"/>
<rect x="580" y="130" width="164" height="320" fill="{c2}"/><rect x="580" y="130" width="8" height="320" fill="{c2-}"/>
<g fill="{c2-}" opacity=".55"><rect x="606" y="154" width="112" height="120" rx="6"/><rect x="606" y="300" width="112" height="126" rx="6"/></g>
<g fill="{c2+}"><rect x="612" y="160" width="106" height="114" rx="5"/><rect x="612" y="306" width="106" height="120" rx="5"/></g>
<circle cx="600" cy="288" r="11" fill="#D9A94E"/><circle cx="598" cy="285" r="5" fill="#FBE3A8"/>
<path d="M556 474H756L776 508H534Z" fill="{c2}" opacity=".45"/>
""", c="#D5E6DB", c2="#D3A48A", desc="bo'sh devor, o'ngda yopiq eshik (x 580-744, y 130-450); c — devor, c2 — eshik")

place("window-big", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BBDCF8"/><stop offset="1" stop-color="#F1F8FF"/></linearGradient></defs>
<rect width="800" height="600" fill="{c}"/>
<rect y="450" width="800" height="150" fill="#E8D5C2"/><rect y="436" width="800" height="14" fill="#fff" opacity=".6"/>
<path d="M250 456H550L620 600H180Z" fill="#fff" opacity=".28"/>
<rect x="180" y="50" width="440" height="336" rx="12" fill="#fff"/><rect x="196" y="66" width="408" height="304" fill="url(#bga)"/>
<path d="M196 330C260 296 330 300 400 326C470 344 540 300 604 312V370H196Z" fill="#C9E6D3"/>
<g fill="#fff" opacity=".85"><path d="M240 160a18 18 0 0 1 3 -36a28 28 0 0 1 52 -6a22 22 0 0 1 32 14a14 14 0 0 1 0 28Z"/><path d="M462 262a20 20 0 0 1 3 -40a30 30 0 0 1 56 -7a24 24 0 0 1 36 16a15 15 0 0 1 0 31Z"/></g>
<path d="M400 66V370M196 176H604" stroke="#fff" stroke-width="12"/>
<rect x="164" y="380" width="472" height="18" rx="6" fill="#fff"/><rect x="172" y="398" width="456" height="7" fill="{c-}" opacity=".4"/>
<path d="M112 34H214C214 150 190 260 130 300C138 350 134 390 128 428H76C92 300 104 160 112 34Z" fill="{c2}"/><path d="M688 34H586C586 150 610 260 670 300C662 350 666 390 672 428H724C708 300 696 160 688 34Z" fill="{c2}"/>
<path d="M146 40C146 150 134 240 112 296M180 40C180 150 164 230 130 290M654 40C654 150 666 240 688 296M620 40C620 150 636 230 670 290" fill="none" stroke="{c2-}" stroke-width="5" opacity=".5"/>
<rect x="84" y="24" width="632" height="12" rx="6" fill="#C9A58B"/><circle cx="84" cy="30" r="12" fill="#C9A58B"/><circle cx="716" cy="30" r="12" fill="#C9A58B"/>
<path d="M100 292Q118 306 142 300" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".8"/><path d="M700 292Q682 306 658 300" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".8"/>
""", c="#F6E3DC", c2="#C9BCEB", desc="orqada katta deraza (osmon, bulut), pardalar; c — devor, c2 — parda")

place("paper-grid", """
<defs><linearGradient id="bga" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bga)"/>
<path d="M0 40H800M0 80H800M0 120H800M0 160H800M0 200H800M0 240H800M0 280H800M0 320H800M0 360H800M0 400H800M0 440H800M0 480H800M0 520H800M0 560H800M40 0V600M80 0V600M120 0V600M160 0V600M200 0V600M240 0V600M280 0V600M320 0V600M360 0V600M400 0V600M440 0V600M480 0V600M520 0V600M560 0V600M600 0V600M640 0V600M680 0V600M720 0V600M760 0V600" stroke="{c2}" stroke-width="2" opacity=".55"/>
<path d="M100 0V600" stroke="#F2A7B0" stroke-width="4" opacity=".7"/>
<g fill="{c2}" stroke="{c2-}" stroke-width="3"><circle cx="50" cy="100" r="15"/><circle cx="50" cy="300" r="15"/><circle cx="50" cy="500" r="15"/></g>
<path d="M800 490V600H690Z" fill="{c2}"/><path d="M800 490L690 600L704 512Q706 500 718 500Z" fill="#fff"/><path d="M800 490L690 600L704 512Q706 500 718 500Z" fill="{c2}" opacity=".45"/>
""", c="#FBFAF4", c2="#C5D8EE", desc="katakli daftar varag'i, chapda teshiklar va qizil hoshiya, pol yo'q; c — qog'oz, c2 — katak")

place("map-paper", """
<defs><radialGradient id="bgr" cx=".5" cy=".5" r=".72"><stop offset="0" stop-color="{c+}"/><stop offset=".7" stop-color="{c}"/><stop offset="1" stop-color="{c-}"/></radialGradient></defs>
<rect width="800" height="600" fill="url(#bgr)"/>
<path d="M0 150H800M0 300H800M0 450H800M160 0V600M320 0V600M480 0V600M640 0V600" stroke="{c-}" stroke-width="2" opacity=".35"/>
<g fill="{c2}" opacity=".6">
<path d="M60 110C90 80 150 86 190 78C230 70 262 90 250 116C240 136 262 150 244 170C226 184 222 206 206 218C196 232 206 246 218 254C228 264 214 268 202 260C180 246 164 226 150 206C134 184 132 160 112 146C92 140 66 134 60 110Z"/>
<path d="M268 62C290 48 326 52 330 70C330 90 306 108 292 104C278 98 262 76 268 62Z"/>
<path d="M222 274C246 262 274 278 288 296C308 306 318 322 304 342C296 366 280 378 270 402C262 430 252 462 242 458C230 440 234 400 226 370C216 346 202 334 206 308C208 292 212 280 222 274Z"/>
<path d="M382 170C378 150 396 146 402 130C414 104 440 88 456 100C478 92 500 100 520 90C560 72 620 76 670 92C710 98 744 104 740 122C730 140 706 134 700 154C706 176 690 194 676 206C672 230 654 236 640 244C642 268 632 284 624 268C616 252 610 240 596 240C586 258 582 280 570 266C560 246 552 232 536 226C520 224 508 212 496 200C480 204 470 186 456 184C440 190 430 176 416 178C404 190 384 188 382 170Z"/>
<path d="M388 214C412 198 446 204 470 212C490 216 496 238 510 252C530 256 528 268 514 284C500 302 500 326 490 350C480 376 464 398 450 388C436 366 442 336 432 312C426 294 404 296 388 284C370 266 372 230 388 214Z"/>
<path d="M618 350C640 330 664 336 676 326C688 334 700 346 708 366C712 388 694 406 674 402C654 392 636 402 622 394C610 380 610 362 618 350Z"/>
<path d="M640 290Q660 284 672 300Q656 306 640 290ZM526 330Q538 332 530 358Q518 356 526 330ZM398 116Q412 108 410 130Q398 136 398 116Z"/></g>
<g stroke="{c2-}" fill="none" opacity=".55"><circle cx="100" cy="480" r="52" stroke-width="4"/><circle cx="100" cy="480" r="38" stroke-width="2"/></g>
<path d="M100 416L110 470L164 480L110 490L100 544L90 490L36 480L90 470Z" fill="{c2-}" opacity=".6"/>
<path d="M0 0H800V600H0ZM16 18L14 300L20 582L400 586L784 580L788 300L782 16L400 12Z" fill="{c-}" fill-rule="evenodd" opacity=".55"/>
""", c="#F1E0BE", c2="#CDB78C", desc="eski xarita qog'ozi: xira qit'alar, chapda kompas guli, pol yo'q; c — qog'oz, c2 — qit'alar")
