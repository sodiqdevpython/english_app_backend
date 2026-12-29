"""Tashqi joylar: ko'cha, tabiat, ob-havo, transport (fonlar xira, o'rtasi bo'sh)."""
from ..core import place

place("street", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFE3FA"/><stop offset="1" stop-color="#FBF1F0"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M300 110a20 20 0 0 1 4-40a30 30 0 0 1 58-6a24 24 0 0 1 28 46z" fill="#fff" opacity=".7"/>
<rect y="150" width="180" height="284" fill="{c}"/><path d="M-20 154L85 62L196 154Z" fill="{c-}"/>
<rect x="180" y="206" width="150" height="228" fill="#FBEBD0"/><rect x="174" y="194" width="162" height="16" rx="4" fill="#EBD3B4"/>
<rect x="330" y="232" width="140" height="202" fill="#E3DFF7"/><path d="M322 236L400 168L478 236Z" fill="#C6BFE8"/>
<rect x="470" y="200" width="150" height="234" fill="#D6EBDC"/><rect x="464" y="188" width="162" height="16" rx="4" fill="#B4D8C0"/>
<rect x="620" y="140" width="180" height="294" fill="{c2}"/><path d="M606 144L640 74H800V144Z" fill="{c2-}"/>
<path d="M26 182h44v56h-44zM108 182h44v56h-44zM206 232h36v50h-36zM268 232h36v50h-36zM382 262h36v48h-36zM496 226h36v50h-36zM558 226h36v50h-36zM646 174h44v56h-44zM728 174h44v56h-44z" fill="#D3E6FA" stroke="#fff" stroke-width="6"/>
<path d="M100 434V318a26 26 0 0 1 52 0V434Z" fill="{c--}"/><circle cx="142" cy="376" r="4" fill="#FFE9B8"/>
<rect x="22" y="300" width="54" height="70" rx="4" fill="#D3E6FA" stroke="#fff" stroke-width="6"/>
<rect x="206" y="322" width="98" height="72" fill="#DCEBFA" stroke="#fff" stroke-width="5"/><path d="M374 434V346h52V434ZM520 434V332h50V434Z" fill="#BDB4DD"/>
<rect x="648" y="318" width="124" height="80" fill="#DCEBFA" stroke="#fff" stroke-width="6"/>
<path d="M636 282H784L796 324H624Z" fill="#FFF7F0"/><path d="M673 282H710V324H667ZM747 282H784L796 324H753Z" fill="#F2A9A0"/>
<rect y="432" width="800" height="28" fill="#EDE7F2"/><rect y="458" width="800" height="50" fill="#BEBBD0"/>
<path d="M20 483H800" stroke="#F4F1FA" stroke-width="6" stroke-dasharray="54 40"/>
<rect y="506" width="800" height="10" fill="#F7F3FA"/><rect y="516" width="800" height="84" fill="#DDD6E8"/>
<path d="M0 556H800M110 516L70 600M270 516L250 600M530 516L550 600M690 516L730 600" stroke="#CBC2DA" stroke-width="3"/>
<path d="M224 510V262q0-26 26-26" fill="none" stroke="#8D86AE" stroke-width="8" stroke-linecap="round"/><path d="M236 240h32l8 18h-44z" fill="#8D86AE"/><ellipse cx="254" cy="260" rx="16" ry="6" fill="#FFF0BD"/>
""", c="#F6CDBB", c2="#C9D9F3", desc="shahar ko'chasi: qator uylar, yo'l va yo'lak; c — chap uy, c2 — o'ng uy")

place("city", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CBD8F8"/><stop offset="1" stop-color="#FDEFE8"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="560" cy="120" r="40" fill="#FFF3D6"/>
<path d="M200 440V250H250V210H300V280H340V190H352V160H358V190H372V270H420V230H470V300H510V200L555 180V280H620V440Z" fill="#D9D6F0"/>
<path d="M150 440V300H215V260H262V340H320V310H372V360H430V320H486V350H540V270H590V310H660V440Z" fill="#C8C6E8"/>
<rect x="-6" y="70" width="104" height="370" rx="6" fill="{c}"/><rect x="70" y="160" width="100" height="280" rx="6" fill="{c-}"/>
<path d="M40 70V26" stroke="{c-}" stroke-width="6"/><circle cx="40" cy="24" r="6" fill="#F59CBB"/>
<path d="M22 96V410M56 96V410" stroke="#fff" stroke-width="18" stroke-dasharray="22 16" opacity=".55"/>
<path d="M100 186V410M140 186V410" stroke="#FFF1C9" stroke-width="20" stroke-dasharray="14 18" opacity=".7"/>
<path d="M630 440V190L700 150V440Z" fill="{c2-}"/><path d="M690 440V60Q746 30 810 60V440Z" fill="{c2}"/>
<path d="M648 206V410M676 206V410" stroke="#fff" stroke-width="14" stroke-dasharray="18 16" opacity=".5"/>
<path d="M706 90H800M706 126H800M706 162H800M706 198H800M706 234H800M706 270H800M706 306H800M706 342H800M706 378H800" stroke="#fff" stroke-width="14" opacity=".45"/>
<rect y="434" width="800" height="34" fill="#E8E3F1"/>
<g fill="#A9D3B6"><circle cx="196" cy="412" r="24"/><circle cx="232" cy="420" r="18"/><circle cx="574" cy="414" r="22"/><circle cx="606" cy="420" r="18"/></g>
<rect y="466" width="800" height="134" fill="#C2BFD6"/><rect y="462" width="800" height="7" fill="#F7F4FB"/>
<path d="M10 584H800" stroke="#EFECF7" stroke-width="7" stroke-dasharray="70 50"/>
""", c="#A9B7EE", c2="#9FC7EA", desc="katta shahar: osmono'par binolar chap va o'ngda, keng yo'l; c, c2 — binolar")

place("village", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CDE6F8"/><stop offset="1" stop-color="#FFF6E8"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M470 120a20 20 0 0 1 4-40a30 30 0 0 1 58-6a24 24 0 0 1 28 46z" fill="#fff" opacity=".8"/>
<path d="M0 340C140 260 280 300 400 330C540 270 680 270 800 330V600H0Z" fill="#CFE7CF"/>
<path d="M0 420C200 370 560 370 800 410V600H0Z" fill="#B5DBB4"/>
<g fill="#FBF1E2"><path d="M322 340h50v36h-50zM432 332h44v34h-44zM500 344h46v34h-46z"/></g>
<path d="M314 342L347 312L380 342ZM425 334L454 308L483 334ZM493 346L523 320L553 346Z" fill="#E9B7A2"/>
<path d="M330 600C350 530 418 500 408 460C402 430 438 412 436 380C450 412 442 434 472 462C522 506 600 540 620 600Z" fill="#F1E0C4"/>
<rect x="24" y="290" width="176" height="164" fill="#FFF6E8"/><path d="M0 298L60 190H166L226 298Z" fill="{c}"/><path d="M0 298L6 286H220L226 298Z" fill="{c-}"/>
<rect x="140" y="176" width="26" height="50" fill="#D9A48F"/><path d="M152 164q-14-16 2-30t0-30" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".7"/>
<rect x="118" y="342" width="52" height="112" rx="6" fill="#B98B6C"/><rect x="48" y="330" width="46" height="46" rx="4" fill="#CBE3F5" stroke="#E3CDB2" stroke-width="6"/>
<rect x="622" y="312" width="150" height="140" fill="#FDEBDD"/><path d="M604 320L697 222L790 320Z" fill="{c2}"/>
<rect x="642" y="350" width="44" height="102" rx="6" fill="#A98268"/><rect x="708" y="346" width="42" height="42" rx="4" fill="#CBE3F5" stroke="#E3CDB2" stroke-width="6"/><circle cx="697" cy="284" r="13" fill="#CBE3F5"/>
<g fill="#8CC7A0"><circle cx="246" cy="398" r="34"/><circle cx="594" cy="410" r="28"/><circle cx="792" cy="380" r="36"/></g><path d="M246 398V452M594 410V452" stroke="#A98268" stroke-width="8"/>
<path d="M0 470H180M0 494H180M20 450V514M66 450V514M112 450V514M158 450V514M640 474H800M640 498H800M660 454V518M706 454V518M752 454V518" stroke="#E3CDB2" stroke-width="9" stroke-linecap="round"/>
""", c="#E7A18C", c2="#D79C7F", desc="qishloq: tomli uychalar, panjara, so'qmoq; c, c2 — tomlar")

place("market", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE6D2"/><stop offset="1" stop-color="#FFF8EE"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M210 440V262H270V230H330V270H390V240H460V276H520V236H590V440Z" fill="#F8DCC6"/>
<path d="M244 300H376L390 334H230ZM424 300H556L570 334H410Z" fill="#E9D4EA"/><path d="M288 300H332L336 334H284ZM468 300H512L516 334H464Z" fill="#fff" opacity=".7"/>
<path d="M240 334V440M380 334V440M420 334V440M560 334V440" stroke="#E0C0AC" stroke-width="6"/><rect x="236" y="394" width="148" height="46" fill="#EBCDB6"/><rect x="416" y="394" width="148" height="46" fill="#EBCDB6"/>
<rect y="436" width="800" height="164" fill="#EAD6CB"/><path d="M0 480H800M0 536H800M120 436V480M330 436V480M540 436V480M230 480V536M450 480V536M660 480V536M110 536V600M350 536V600M570 536V600" stroke="#DBC2B6" stroke-width="3"/>
<path d="M0 60Q200 130 400 70Q600 130 800 60" fill="none" stroke="#D9AFA6" stroke-width="4"/>
<path d="M60 78h44l-20 42zM230 96h44l-22 42zM526 92h44l-22 42zM690 84h44l-24 42z" fill="{c}"/><path d="M144 92h44l-20 42zM316 86h44l-22 42zM442 82h44l-22 42zM610 94h44l-24 42z" fill="{c2}"/>
<path d="M12 230H198V400H12ZM602 230H788V400H602Z" fill="#F3D3BE"/><path d="M12 230V500M198 230V500M602 230V500M788 230V500" stroke="#B98B6C" stroke-width="10"/>
<path d="M0 176H196L220 240H0Z" fill="#FFF8F0"/><path d="M40 176H80L82 240H36ZM120 176H158L174 240H128Z" fill="{c}"/><path d="M604 176H800V240H580Z" fill="#FFF8F0"/><path d="M642 176H680L672 240H626ZM720 176H760L764 240H718Z" fill="{c2}"/>
<path d="M0 392H208V500H0ZM592 392H800V500H592Z" fill="#D9AE82"/><path d="M0 392H208V406H0ZM592 392H800V406H592Z" fill="#C4946A"/><path d="M0 446H208M592 446H800" stroke="#C4946A" stroke-width="4"/>
<g fill="#F08C7C"><circle cx="22" cy="380" r="15"/><circle cx="52" cy="380" r="15"/><circle cx="37" cy="358" r="15"/><circle cx="730" cy="380" r="15"/><circle cx="760" cy="380" r="15"/><circle cx="745" cy="358" r="15"/></g>
<g fill="#FFC069"><circle cx="96" cy="380" r="14"/><circle cx="124" cy="380" r="14"/><circle cx="110" cy="359" r="14"/><circle cx="614" cy="380" r="14"/><circle cx="642" cy="380" r="14"/></g>
<g fill="#9CCB8B"><ellipse cx="172" cy="376" rx="24" ry="18"/><ellipse cx="688" cy="376" rx="22" ry="18"/></g>
""", c="#F2A08F", c2="#93C9C4", desc="bozor: ikki yonda meva rastalari, bayroqchalar; c, c2 — soyabon ranglari")

place("yard", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFE8F8"/><stop offset="1" stop-color="#F6F6FF"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M360 120a20 20 0 0 1 4-40a30 30 0 0 1 58-6a24 24 0 0 1 28 46z" fill="#fff" opacity=".8"/>
<g fill="#BFE0C6"><circle cx="290" cy="290" r="50"/><circle cx="360" cy="306" r="40"/><circle cx="560" cy="290" r="54"/></g>
<rect x="190" y="300" width="610" height="150" fill="{c2}"/><path d="M190 326H800M190 414H800" stroke="{c2-}" stroke-width="10"/>
<path d="M210 446V290l18-16 18 16V446ZM262 446V290l18-16 18 16V446ZM314 446V290l18-16 18 16V446ZM366 446V290l18-16 18 16V446ZM418 446V290l18-16 18 16V446ZM470 446V290l18-16 18 16V446ZM522 446V290l18-16 18 16V446ZM574 446V290l18-16 18 16V446ZM626 446V290l18-16 18 16V446ZM678 446V290l18-16 18 16V446ZM730 446V290l18-16 18 16V446Z" fill="{c2+}"/>
<path d="M0 446C240 432 560 432 800 446V600H0Z" fill="#AFD9B2"/><path d="M0 520C240 500 560 508 800 530V600H0Z" fill="#9CCFA4"/>
<rect y="110" width="196" height="346" fill="{c}"/><path d="M0 60H210L232 120H0Z" fill="#C89A8C"/><path d="M0 110H229L232 122H0Z" fill="#B28378"/>
<rect x="86" y="210" width="84" height="246" rx="6" fill="#fff"/><rect x="94" y="218" width="68" height="238" rx="4" fill="#A9C6B8"/><rect x="106" y="232" width="44" height="76" rx="4" fill="#DDEFFA"/><circle cx="150" cy="348" r="5" fill="#FFE9B8"/>
<rect x="6" y="224" width="58" height="80" rx="4" fill="#DDEFFA" stroke="#fff" stroke-width="7"/>
<path d="M70 454H188V476H56ZM56 476H202V498H40Z" fill="#E2D6DE"/><path d="M56 476H188M40 498H202" stroke="#CBBBC8" stroke-width="4"/>
<path d="M700 470V200M700 310q4-36 40-60M700 270q-4-30-36-50" fill="none" stroke="#A98268" stroke-width="20" stroke-linecap="round"/><g fill="#8CC7A0"><circle cx="650" cy="200" r="52"/><circle cx="750" cy="210" r="62"/><circle cx="700" cy="150" r="60"/></g>
<g fill="#F08C7C"><circle cx="670" cy="180" r="9"/><circle cx="730" cy="150" r="9"/><circle cx="762" cy="222" r="9"/><circle cx="640" cy="222" r="9"/></g>
<path d="M250 560l-6-16M256 560v-20M262 560l6-16M604 580l-6-16M610 580v-20M616 580l6-16" stroke="#6DB689" stroke-width="4" stroke-linecap="round"/>
""", c="#FBE9D3", c2="#E3C9A8", desc="hovli: chapda uy va eshik, orqada yog'och panjara, o'ngda daraxt; c — uy, c2 — panjara")

place("garden", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D3E7FB"/><stop offset="1" stop-color="#FFF3F4"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<g fill="#C3E3CB"><circle cx="60" cy="250" r="80"/><circle cx="170" cy="290" r="56"/><circle cx="640" cy="286" r="56"/><circle cx="750" cy="240" r="84"/></g>
<path d="M0 320Q60 296 120 318T250 318T400 320T540 318T680 318T800 316V460H0Z" fill="#A9D6B2"/>
<path d="M300 446V250a100 100 0 0 1 200 0V446" fill="none" stroke="#fff" stroke-width="12"/><path d="M322 446V252a78 78 0 0 1 156 0V446" fill="none" stroke="#fff" stroke-width="6"/>
<path d="M300 400h22M300 350h22M300 300h22M478 400h22M478 350h22M478 300h22M318 198l16 14M400 150v24M482 198l-16 14" stroke="#fff" stroke-width="6"/>
<g fill="{c}"><circle cx="300" cy="230" r="13"/><circle cx="326" cy="186" r="15"/><circle cx="368" cy="158" r="12"/><circle cx="446" cy="160" r="14"/><circle cx="484" cy="198" r="13"/><circle cx="502" cy="250" r="12"/><circle cx="306" cy="290" r="11"/></g>
<path d="M0 440H800V600H0Z" fill="#BCE0B6"/><path d="M330 600C360 540 372 490 374 440H426C428 490 440 540 470 600Z" fill="#F4E6D2"/>
<path d="M0 452Q120 430 236 462Q270 520 200 600H0ZM800 452Q680 430 564 462Q530 520 600 600H800Z" fill="#8FCB9D"/>
<path d="M30 520V480M80 500V462M130 520V484M180 500V470M50 580V546M110 590V552M170 576V542M620 500V470M670 520V484M720 500V462M770 520V480M640 576V542M700 590V552M756 580V546" stroke="#5FAE80" stroke-width="5" stroke-linecap="round"/>
<g fill="{c}"><circle cx="30" cy="474" r="16"/><circle cx="130" cy="478" r="16"/><circle cx="110" cy="546" r="18"/><circle cx="670" cy="478" r="16"/><circle cx="770" cy="474" r="16"/><circle cx="700" cy="546" r="18"/></g>
<g fill="{c2}"><circle cx="80" cy="456" r="15"/><circle cx="50" cy="540" r="17"/><circle cx="620" cy="464" r="14"/><circle cx="756" cy="540" r="17"/></g><g fill="#fff"><circle cx="180" cy="464" r="14"/><circle cx="170" cy="536" r="16"/><circle cx="720" cy="456" r="15"/><circle cx="640" cy="536" r="16"/></g>
<path d="M30 474h.1M130 478h.1M110 546h.1M670 478h.1M770 474h.1M700 546h.1M80 456h.1M50 540h.1M620 464h.1M756 540h.1M180 464h.1M170 536h.1M720 456h.1M640 536h.1" stroke="#FFD884" stroke-width="11" stroke-linecap="round"/>
""", c="#F5AFC4", c2="#C3B2F2", desc="gulzor bog': oq arka, ikki yonda gullar, so'qmoq; c, c2 — gul ranglari")

place("farm", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFE4FA"/><stop offset="1" stop-color="#FFF5E2"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="480" cy="120" r="42" fill="#FFECB8"/>
<path d="M0 370C200 310 330 330 460 350C600 310 720 320 800 350V600H0Z" fill="#CFE6C2"/>
<path d="M300 420C340 380 400 352 470 350C590 320 720 330 800 352V430Z" fill="#F2DFA6"/><path d="M380 412C420 384 460 366 500 350M480 416C510 384 550 362 590 338M590 420C610 384 640 360 670 334M700 424C710 390 730 360 750 340" fill="none" stroke="#E3C97F" stroke-width="5"/>
<path d="M0 440C240 410 560 410 800 430V600H0Z" fill="#B0D8A6"/>
<path d="M214 450V210a34 34 0 0 1 68 0V450Z" fill="#DAD9E8"/><path d="M214 210a34 34 0 0 1 68 0Z" fill="#B7B6CF"/><path d="M214 270H282M214 330H282M214 390H282" stroke="#C3C2D8" stroke-width="5"/>
<path d="M14 454V270L50 200L116 164L182 200L218 270V454Z" fill="{c}"/><path d="M2 276L42 194L116 152L190 194L230 276L214 282L178 208L116 174L54 208L18 282Z" fill="{c--}"/>
<rect x="66" y="330" width="100" height="124" fill="{c-}" stroke="#fff" stroke-width="7"/><path d="M66 330L166 454M166 330L66 454" stroke="#fff" stroke-width="7"/><rect x="92" y="226" width="48" height="48" rx="4" fill="{c--}" stroke="#fff" stroke-width="6"/>
<path d="M676 450L694 240H714L732 450Z" fill="#EFE6EE"/><path d="M676 450L679 414H729L732 450Z" fill="#D3C5D6"/><path d="M684 244a20 20 0 0 1 40 0Z" fill="#C89A8C"/>
<g transform="translate(704 236) rotate(28)"><path d="M0-104V104M-104 0H104" stroke="#C3ACB8" stroke-width="7"/><path d="M4-104H28V-26H4ZM104 4V28H26V4ZM-4 104H-28V26H-4ZM-104-4V-28H-26V-4Z" fill="#fff"/><circle r="10" fill="#B28378"/></g>
<path d="M560 474H800M560 502H800M580 452V524M640 452V524M700 452V524M760 452V524M0 482H160M0 508H160M20 460V530M80 460V530M140 460V530" stroke="#EAD5B8" stroke-width="10" stroke-linecap="round"/>
<ellipse cx="596" cy="428" rx="34" ry="28" fill="#EFD48D"/><path d="M596 428m-18 0a18 15 0 1 1 18 15" fill="none" stroke="#DDBB68" stroke-width="5"/>
""", c="#E0897B", desc="ferma: chapda ombor va silos, o'ngda shamol tegirmoni, dala; c — ombor rangi")

place("field", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFE3FA"/><stop offset="1" stop-color="#FFF3DF"/></linearGradient><linearGradient id="bgf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c+}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="640" cy="130" r="44" fill="#FFEDBE"/>
<path d="M120 150a22 22 0 0 1 4-44a34 34 0 0 1 64-8a26 26 0 0 1 34 52zM400 100a16 16 0 0 1 4-32a24 24 0 0 1 46-4a18 18 0 0 1 22 36z" fill="#fff" opacity=".8"/>
<path d="M0 360C140 300 260 310 400 350C540 300 680 300 800 350V460H0Z" fill="#CBE3CE"/>
<g fill="#A5D0AE"><circle cx="70" cy="350" r="26"/><circle cx="108" cy="360" r="20"/><circle cx="706" cy="346" r="22"/><circle cx="740" cy="352" r="28"/></g>
<path d="M0 378Q400 350 800 378V600H0Z" fill="url(#bgf)"/>
<path d="M400 364L-160 600M400 364L40 600M400 364L240 600M400 364L560 600M400 364L760 600M400 364L960 600M400 364L-600 600M400 364L1400 600" stroke="{c-}" stroke-width="5" opacity=".45"/>
<path d="M24 600Q30 520 16 440M66 600Q66 540 82 470M112 600Q112 560 100 500M154 600Q154 570 166 530M776 600Q770 520 786 440M734 600Q734 540 718 470M690 600Q690 560 702 500M646 600Q646 570 634 530" fill="none" stroke="{c-}" stroke-width="5" stroke-linecap="round"/>
<g fill="{c-}"><ellipse cx="14" cy="424" rx="11" ry="34" transform="rotate(-8 14 424)"/><ellipse cx="86" cy="454" rx="10" ry="32" transform="rotate(12 86 454)"/><ellipse cx="97" cy="486" rx="9" ry="28" transform="rotate(-10 97 486)"/><ellipse cx="169" cy="516" rx="9" ry="27" transform="rotate(12 169 516)"/><ellipse cx="788" cy="424" rx="11" ry="34" transform="rotate(8 788 424)"/><ellipse cx="714" cy="454" rx="10" ry="32" transform="rotate(-12 714 454)"/><ellipse cx="705" cy="486" rx="9" ry="28" transform="rotate(10 705 486)"/><ellipse cx="631" cy="516" rx="9" ry="27" transform="rotate(-12 631 516)"/></g>
""", c="#F0D58E", desc="bug'doy dalasi, uzoqda tepaliklar, quyosh; c — dala rangi")

place("forest", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CDE8DC"/><stop offset="1" stop-color="#F2FAEE"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M210 120L262 230H238L288 330H258L300 430H120L162 330H132L182 230H158ZM400 170L442 260H424L464 340H440L474 430H326L360 340H336L376 260H358ZM590 120L642 230H618L668 330H638L680 430H500L542 330H512L562 230H538Z" fill="{c++}"/>
<path d="M310 200L346 280H330L364 360H344L372 440H248L276 360H256L290 280H274ZM500 210L534 286H520L552 364H532L560 440H440L468 364H448L480 286H466Z" fill="{c++}" opacity=".7"/>
<path d="M0 430C200 400 600 400 800 430V600H0Z" fill="#B7DDB9"/>
<path d="M110 40L176 170H146L208 290H170L236 430H-16L50 290H12L74 170H44ZM690 40L756 170H726L788 290H750L816 430H564L630 290H592L654 170H624Z" fill="{c+}"/>
<path d="M98 430h24v36h-24zM678 430h24v36h-24z" fill="#A98268"/>
<path d="M0 0H52Q38 200 44 380Q48 470 90 516H0ZM800 0H748Q762 200 756 380Q752 470 710 516H800Z" fill="#B08C78"/>
<path d="M16 60Q24 200 14 340M34 160Q38 260 30 420M784 60Q776 200 786 340M768 160Q762 260 770 420" fill="none" stroke="#98755F" stroke-width="5" stroke-linecap="round"/>
<path d="M0 0H190Q180 44 140 40Q120 80 78 62Q50 100 0 84ZM800 0H610Q620 44 660 40Q680 80 722 62Q750 100 800 84Z" fill="{c}"/>
<path d="M0 510C200 480 600 480 800 510V600H0Z" fill="#9FD0A6"/>
<path d="M150 510v-22M640 516v-20" stroke="#FFF4E6" stroke-width="12" stroke-linecap="round"/><path d="M128 490a22 20 0 0 1 44 0ZM620 498a20 18 0 0 1 40 0Z" fill="#E8998A"/>
<path d="M230 566l-6-18M238 566v-24M246 566l6-18M560 580l-6-18M568 580v-24M576 580l6-18" stroke="#6DB689" stroke-width="4" stroke-linecap="round"/>
""", c="#7DBD97", desc="o'rmon: archalar, ikki yonda yo'g'on tanalar, qo'ziqorin; c — barg rangi")

place("jungle", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFE6D2"/><stop offset="1" stop-color="#F0F9DF"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M0 440V200Q60 150 110 200Q160 130 230 210Q290 170 330 240Q400 200 460 240Q500 170 570 210Q640 130 690 200Q750 150 800 200V440Z" fill="#BCE2C2"/>
<path d="M176 0Q206 200 176 450H206Q232 200 210 0ZM600 0Q570 200 604 450H634Q606 200 632 0Z" fill="#C9B79A"/>
<path d="M0 440Q400 400 800 440V600H0Z" fill="#A6D3A0"/>
<path d="M0 0H800V34Q740 80 690 40Q640 96 580 44Q520 80 470 36Q400 70 340 34Q290 82 230 42Q170 98 110 44Q60 84 0 40Z" fill="{c}"/>
<path d="M270 40Q290 130 262 220M540 40Q520 110 546 180M430 40Q440 80 428 120" fill="none" stroke="#7DB88A" stroke-width="6" stroke-linecap="round"/><g fill="#8CC99A"><ellipse cx="288" cy="110" rx="16" ry="8"/><ellipse cx="262" cy="160" rx="16" ry="8"/><ellipse cx="520" cy="100" rx="16" ry="8"/><ellipse cx="552" cy="150" rx="16" ry="8"/></g>
<g fill="{c}"><path d="M-20 420Q30 260 170 250Q150 380 -20 420Z"/><path d="M820 420Q770 260 630 250Q650 380 820 420Z"/></g>
<g fill="{c+}"><path d="M-10 330Q0 180 120 120Q140 260 -10 330Z"/><path d="M810 330Q800 180 680 120Q660 260 810 330Z"/></g>
<g fill="{c-}"><path d="M-20 560Q20 400 190 400Q160 540 -20 560Z"/><path d="M820 560Q780 400 610 400Q640 540 820 560Z"/></g>
<path d="M-10 412Q70 350 160 258M-6 322Q50 240 114 132M-14 554Q80 500 180 408M810 412Q730 350 640 258M806 322Q750 240 686 132M814 554Q720 500 620 408" fill="none" stroke="#fff" stroke-width="4" opacity=".45"/>
<path d="M0 540Q400 500 800 540V600H0Z" fill="#93C796"/>
<g fill="#F4A6A0"><circle cx="64" cy="546" r="12"/><circle cx="82" cy="556" r="12"/><circle cx="62" cy="566" r="12"/><circle cx="46" cy="554" r="12"/><circle cx="724" cy="546" r="12"/><circle cx="742" cy="556" r="12"/><circle cx="722" cy="566" r="12"/><circle cx="706" cy="554" r="12"/></g><circle cx="64" cy="556" r="7" fill="#FFE3A0"/><circle cx="724" cy="556" r="7" fill="#FFE3A0"/>
""", c="#77BE93", desc="jungli: katta barglar, lianalar, ikki yonda gullar; c — barg rangi")

place("mountains", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C6D9F8"/><stop offset="1" stop-color="#FFF0EA"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="420" cy="110" r="36" fill="#FFF3D0"/>
<path d="M-40 440L110 220L200 320L330 190L450 330L540 240L640 340L720 270L840 440Z" fill="{c++}"/>
<path d="M330 190L286 238L310 252L330 236L352 256L374 242ZM540 240L508 272L530 284L546 270L566 282L574 274Z" fill="#fff"/>
<path d="M-120 450L120 120L330 450Z" fill="{c}"/><path d="M120 120L330 450H190L150 330L170 250Z" fill="{c-}"/>
<path d="M120 120L58 206L86 230L112 204L138 236L160 210L190 230Z" fill="#fff"/>
<path d="M480 450L690 150L900 450Z" fill="{c}"/><path d="M690 150L900 450H770L720 340L740 260Z" fill="{c-}"/>
<path d="M690 150L632 232L660 252L684 226L712 254L732 232L752 240Z" fill="#fff"/>
<path d="M0 420Q200 380 400 416T800 410V600H0Z" fill="#B9DEBE"/><path d="M0 480Q260 440 500 470T800 468V600H0Z" fill="#A3D2AC"/>
<path d="M40 392l-24 44h12l-20 40h64l-20-40h12zM100 404l-18 34h9l-15 30h48l-15-30h9zM748 384l-24 44h12l-20 40h64l-20-40h12zM690 402l-18 34h9l-15 30h48l-15-30h9z" fill="#7DB894"/>
<path d="M180 566l-6-18M188 566v-24M196 566l6-18M610 578l-6-18M618 578v-24M626 578l6-18" stroke="#6DB689" stroke-width="4" stroke-linecap="round"/>
""", c="#A9AFDB", desc="qorli tog'lar, oldida yashil yaylov; c — tog' rangi")

place("lake", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CBDDF9"/><stop offset="1" stop-color="#FFF1E6"/></linearGradient><linearGradient id="bgw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c+}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M-40 330L120 170L230 270L340 190L470 310L590 200L690 280L780 210L860 330Z" fill="#CFCEEB"/><path d="M120 170L88 202L112 216L128 202L156 206ZM590 200L562 226L586 238L602 224L622 226Z" fill="#fff"/>
<path d="M0 330Q60 270 140 300Q210 280 270 330H540Q600 284 670 304Q740 270 800 310V340H0Z" fill="#A9D5B2"/>
<rect y="328" width="800" height="150" fill="url(#bgw)"/>
<path d="M90 330L120 380L200 344L230 366L270 330ZM560 330L590 368L640 342L700 376L760 330Z" fill="#8FC5C0" opacity=".45"/>
<path d="M300 360H380M420 382H520M250 410H340M560 404H640M360 432H470M160 396H210" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".6"/>
<path d="M0 470Q180 420 400 458T800 440V600H0Z" fill="#E9DDBD"/><path d="M0 490Q180 440 400 476T800 460V600H0Z" fill="#B2DAAE"/>
<path d="M560 414H800V432H540ZM572 432V490M640 432V494M720 432V494M784 432V494" fill="#D9B48F" stroke="#C09A78" stroke-width="6" stroke-linejoin="round"/><path d="M600 414V432M650 414V432M700 414V432M750 414V432" stroke="#C09A78" stroke-width="4"/>
<path d="M30 520Q34 420 20 350M58 524Q56 430 66 370M88 520Q90 450 106 400M120 516Q120 460 132 430M44 520Q20 450 0 430M74 520Q50 460 40 410" fill="none" stroke="#7DB894" stroke-width="6" stroke-linecap="round"/>
<path d="M20 372V336M66 392V354M106 420V386" stroke="#B08268" stroke-width="14" stroke-linecap="round"/>
<g fill="#D8D3E2"><ellipse cx="170" cy="508" rx="28" ry="14"/><ellipse cx="206" cy="516" rx="18" ry="10"/><ellipse cx="720" cy="524" rx="30" ry="14"/></g>
""", c="#8CC6E4", desc="ko'l, orqada tog'lar, chapda qamish, o'ngda ko'prikcha; c — suv rangi")

place("river", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFE6FB"/><stop offset="1" stop-color="#FFF6EA"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M100 130a20 20 0 0 1 4-40a30 30 0 0 1 58-6a24 24 0 0 1 28 46z" fill="#fff" opacity=".8"/>
<path d="M0 300C120 240 260 250 380 296C520 236 680 230 800 290V400H0Z" fill="#CBE5D0"/>
<path d="M0 330C200 290 600 290 800 330V600H0Z" fill="#B4DBB3"/>
<path d="M420 303C380 322 270 330 250 356C226 392 480 384 560 420C640 456 600 540 560 600H800V500C790 420 700 384 560 368C450 354 380 352 400 334C420 322 440 314 446 303Z" fill="#EBDDBB"/>
<path d="M426 303C390 324 284 332 266 356C250 384 480 374 576 412C664 448 640 540 600 600H800V516C786 430 690 392 556 376C440 362 366 354 388 334C408 322 430 314 438 303Z" fill="{c}"/>
<path d="M330 360Q400 372 470 380M560 392Q630 408 680 440M700 470Q724 510 720 560M650 480Q672 520 660 570M760 520Q770 550 766 580" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".6"/>
<path d="M0 470Q260 440 520 500Q560 540 540 600H0Z" fill="#A3D2A6"/>
<g fill="#8CC7A0"><circle cx="60" cy="300" r="46"/><circle cx="116" cy="316" r="34"/><circle cx="676" cy="306" r="34"/><circle cx="740" cy="296" r="46"/></g><path d="M60 300V372M740 300V360" stroke="#A98268" stroke-width="10"/>
<g fill="#D5D0E0"><ellipse cx="560" cy="500" rx="30" ry="17"/><ellipse cx="596" cy="548" rx="24" ry="14"/><ellipse cx="520" cy="478" rx="18" ry="10"/><ellipse cx="690" cy="420" rx="20" ry="9"/></g>
<path d="M100 540l-6-18M108 540v-24M116 540l6-18M230 580l-6-18M238 580v-24M246 580l6-18M40 470l-5-16M46 470v-20M52 470l5-16" stroke="#6DB689" stroke-width="4" stroke-linecap="round"/>
""", c="#93CBE8", desc="daryo tepaliklardan o'ng pastga oqadi, chap va o'rta qirg'oq; c — suv rangi")

place("sea", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9E1FB"/><stop offset="1" stop-color="#FFF3E4"/></linearGradient><linearGradient id="bgw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c+}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="250" cy="130" r="44" fill="#FFEFC2"/>
<path d="M400 120a22 22 0 0 1 4-44a34 34 0 0 1 64-8a26 26 0 0 1 34 52zM60 210a16 16 0 0 1 4-32a24 24 0 0 1 46-4a18 18 0 0 1 22 36z" fill="#fff" opacity=".85"/>
<rect y="300" width="800" height="300" fill="url(#bgw)"/>
<path d="M210 312H300M224 330H280M236 348H268" stroke="#FFF6DC" stroke-width="7" stroke-linecap="round" opacity=".8"/>
<path d="M600 310Q640 270 690 282Q760 262 800 290V318H590Z" fill="#C9BFD6"/><path d="M590 318Q690 296 800 304V326H580Z" fill="#DCD2E2"/>
<path d="M684 290L694 160H726L736 290Z" fill="#fff"/><path d="M690 212L692 184H728L730 212ZM686 264L688 238H732L734 264Z" fill="#F2A08F"/><rect x="686" y="150" width="48" height="10" rx="3" fill="#A79FC4"/><rect x="696" y="126" width="28" height="26" fill="#FFF0BD"/><path d="M690 128L710 106L730 128Z" fill="#F2A08F"/>
<path d="M90 316H150L140 332H100Z" fill="#B98B9A"/><path d="M118 312V256L150 306ZM112 312V268L88 306Z" fill="#fff"/>
<path d="M0 400Q40 380 80 400T160 400T240 400T320 400T400 400T480 400T560 400T640 400T720 400T800 400V600H0Z" fill="{c}" opacity=".6"/>
<path d="M-40 460Q10 434 60 460T160 460T260 460T360 460T460 460T560 460T660 460T760 460T860 460V600H-40Z" fill="{c-}" opacity=".4"/>
<path d="M0 536Q60 506 120 536T240 536T360 536T480 536T600 536T720 536T840 536V600H0Z" fill="{c-}" opacity=".5"/>
<path d="M340 360H420M500 372H560M60 372H120M430 340H480" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".5"/>
<path d="M330 200q14-16 26 0q14-16 26 0M560 170q11-13 21 0q11-13 21 0" fill="none" stroke="#8D9AC4" stroke-width="5" stroke-linecap="round"/>
""", c="#8AC3E6", desc="ochiq dengiz, to'lqinlar, o'ngda mayoq, chapda yelkan; c — suv rangi")

place("beach", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C4E3FA"/><stop offset="1" stop-color="#F9F6EE"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="560" cy="110" r="42" fill="#FFECB4"/>
<path d="M330 150a20 20 0 0 1 4-40a30 30 0 0 1 58-6a24 24 0 0 1 28 46z" fill="#fff" opacity=".85"/>
<rect y="296" width="800" height="160" fill="{c}"/><rect y="296" width="800" height="50" fill="{c-}" opacity=".5"/>
<path d="M260 366H350M430 350H520M560 384H640M340 396H420M180 340H230" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".6"/>
<path d="M0 440Q100 410 200 432T400 424T600 432T800 420V480H0Z" fill="#fff" opacity=".8"/>
<path d="M0 456Q100 426 200 448T400 440T600 448T800 436V600H0Z" fill="{c2}"/><path d="M0 540Q200 500 420 530T800 520V600H0Z" fill="{c2-}" opacity=".35"/>
<path d="M58 520Q70 380 134 250L154 258Q100 390 98 520Z" fill="#C49A78"/><path d="M66 470l34 6M74 420l36 8M86 372l34 10M102 326l32 12M120 286l24 10" stroke="#A98068" stroke-width="5"/>
<path d="M146 256Q80 190 0 250Q70 236 146 256ZM146 256Q110 150 20 150Q100 180 146 256ZM146 256Q160 140 250 140Q180 180 146 256ZM146 256Q230 190 290 270Q220 236 146 256ZM146 256Q210 260 236 340Q180 290 146 256ZM146 256Q70 270 50 340Q100 290 146 256Z" fill="#86C79A"/>
<circle cx="140" cy="268" r="11" fill="#B0826A"/><circle cx="160" cy="272" r="11" fill="#B0826A"/>
<path d="M690 520L668 270" stroke="#fff" stroke-width="8" stroke-linecap="round"/><path d="M540 320Q560 210 664 238Q770 210 806 296Q770 280 740 300Q706 276 672 304Q640 284 606 310Q570 296 540 320Z" fill="#F7A99A"/><path d="M606 310Q606 250 664 238Q676 260 672 304Q640 284 606 310ZM740 300Q730 250 664 238Q770 214 806 296Q770 280 740 300Z" fill="#FFF6EE"/>
<ellipse cx="690" cy="524" rx="52" ry="9" fill="{c2--}" opacity=".3"/>
<path d="M210 560l7 14l15 2l-11 11l3 15l-14-7l-14 7l3-15l-11-11l15-2z" fill="#F5A98C"/><path d="M590 578a18 18 0 0 1 36 0q-18 14-36 0z" fill="#fff"/><path d="M608 562v20M598 566l6 16M618 566l-6 16" stroke="#E3C6D0" stroke-width="3"/>
""", c="#9AD6E6", c2="#F6E3BF", desc="plyaj: chapda palma, o'ngda soyabon, dengiz; c — suv, c2 — qum")

place("underwater", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c++}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M180 0H280L160 470H-20ZM360 0H430L420 470H280ZM520 0H620L780 470H600Z" fill="#fff" opacity=".18"/>
<path d="M0 430Q80 330 180 400Q260 360 330 430T560 420Q660 330 800 390V600H0Z" fill="{c-}" opacity=".35"/>
<path d="M0 480Q180 450 380 478T800 466V600H0Z" fill="#F0E2C6"/><path d="M0 556Q200 530 420 556T800 544V600H0Z" fill="#E4D2B2"/>
<path d="M40 500Q10 440 44 390T36 280M92 506Q120 450 90 400T104 330M750 500Q784 440 748 390T760 270M700 500Q672 450 702 410T690 340" fill="none" stroke="#7FC4A4" stroke-width="16" stroke-linecap="round"/>
<path d="M160 520V440M160 490Q130 486 132 450M160 480Q190 474 188 436M160 460Q148 440 152 420" fill="none" stroke="#F4A9A0" stroke-width="15" stroke-linecap="round"/><path d="M630 514V430M630 484Q600 480 602 444M630 470Q662 464 660 424" fill="none" stroke="#C9A9E6" stroke-width="15" stroke-linecap="round"/>
<g fill="#BDB6D6"><ellipse cx="60" cy="520" rx="58" ry="28"/><ellipse cx="740" cy="520" rx="62" ry="32"/></g>
<path d="M560 200q26-24 52 0l18-14v28l-18-14q-26 24-52 0zM600 250q20-18 40 0l14-11v22l-14-11q-20 18-40 0zM250 160q-24-22-48 0l-16-13v26l16-13q24 22 48 0z" fill="#fff" opacity=".6"/>
<g fill="none" stroke="#fff" stroke-width="4" opacity=".75"><circle cx="140" cy="230" r="14"/><circle cx="168" cy="190" r="9"/><circle cx="130" cy="150" r="7"/><circle cx="674" cy="180" r="12"/><circle cx="700" cy="130" r="8"/><circle cx="480" cy="90" r="9"/></g>
<path d="M240 566l6 12l13 2l-10 9l3 13l-12-6l-12 6l3-13l-10-9l13-2z" fill="#F7B48F"/><circle cx="560" cy="572" r="8" fill="#fff" opacity=".8"/>
""", c="#8CCBE3", desc="suv osti: qumli tub, marjon, suv o'ti, pufakchalar; c — suv rangi")

place("island", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C6E2FB"/><stop offset="1" stop-color="#FFF4E8"/></linearGradient><linearGradient id="bgw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c+}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="640" cy="120" r="42" fill="#FFECB8"/>
<path d="M400 140a22 22 0 0 1 4-44a34 34 0 0 1 64-8a26 26 0 0 1 34 52z" fill="#fff" opacity=".85"/>
<rect y="310" width="800" height="290" fill="url(#bgw)"/>
<path d="M590 312Q640 282 690 296Q740 280 790 312Z" fill="#B4D8C4"/>
<path d="M330 340H400M470 360H560M640 350H720M60 370H130M700 400H760M20 430H70" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".6"/>
<path d="M20 536Q60 440 260 428Q420 404 560 430Q760 446 784 540Q700 600 400 604Q100 600 20 536Z" fill="#fff" opacity=".6"/>
<path d="M44 530Q90 446 270 438Q420 416 550 440Q730 454 758 532Q680 584 400 588Q120 584 44 530Z" fill="#F6E3BF"/>
<path d="M80 504Q140 440 280 432Q420 410 540 436Q680 446 720 500Q640 480 540 484Q400 500 260 482Q150 480 80 504Z" fill="#B5DBA8"/>
<path d="M150 480Q176 350 126 220L146 214Q206 340 190 480Z" fill="#C49A78"/><path d="M160 430l34 2M166 380l28-2M162 330l26-5M150 280l24-8" stroke="#A98068" stroke-width="5"/>
<path d="M136 220Q70 160 0 216Q70 200 136 220ZM136 220Q90 120 16 126Q90 150 136 220ZM136 220Q150 110 230 104Q170 150 136 220ZM136 220Q210 156 274 230Q206 200 136 220ZM136 220Q200 230 220 300Q170 254 136 220ZM136 220Q64 240 50 300Q90 256 136 220Z" fill="#86C79A"/><circle cx="130" cy="234" r="11" fill="#B0826A"/><circle cx="150" cy="238" r="11" fill="#B0826A"/>
<g fill="#8CC7A0"><circle cx="630" cy="440" r="34"/><circle cx="670" cy="452" r="26"/><circle cx="596" cy="454" r="22"/></g><g fill="#F5AFC4"><circle cx="622" cy="430" r="7"/><circle cx="650" cy="446" r="7"/><circle cx="672" cy="440" r="7"/></g>
<path d="M590 548l6 12l13 2l-10 9l3 13l-12-6l-12 6l3-13l-10-9l13-2z" fill="#F5A98C"/>
""", c="#83C8E2", desc="kichik orol: qum, chapda palma, atrofda dengiz; c — suv rangi")

place("desert", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBE0CB"/><stop offset="1" stop-color="#FFF6E4"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="570" cy="120" r="50" fill="#FFE2A0"/><circle cx="570" cy="120" r="72" fill="#FFE2A0" opacity=".35"/>
<path d="M40 380V290L70 270H170L190 300V380ZM610 380V310L640 292H700L712 250H770L790 380Z" fill="#EDC2AA"/><path d="M40 320H190M610 336H784" stroke="#E2B098" stroke-width="7"/>
<path d="M0 380Q140 320 300 366Q460 310 620 364Q720 340 800 360V600H0Z" fill="{c+}"/>
<path d="M0 440Q120 372 260 400Q360 420 400 440Q560 380 800 430V600H0Z" fill="{c}"/><path d="M260 400Q360 420 400 440Q300 460 180 520Q240 440 260 400Z" fill="{c-}" opacity=".35"/>
<path d="M0 520Q240 450 480 490T800 480V600H0Z" fill="{c+}"/>
<path d="M140 560Q220 540 300 556M440 530Q520 512 600 528M560 578Q640 562 720 576" fill="none" stroke="{c-}" stroke-width="5" stroke-linecap="round" opacity=".5"/>
<path d="M90 510V270" stroke="#8FC39B" stroke-width="42" stroke-linecap="round"/><path d="M90 420H40V350M90 390H142V320" fill="none" stroke="#8FC39B" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/><path d="M82 280V500M98 280V500" stroke="#77AE88" stroke-width="4" stroke-dasharray="14 12"/>
<circle cx="90" cy="246" r="11" fill="#F59CB0"/>
<path d="M710 500V350" stroke="#8FC39B" stroke-width="34" stroke-linecap="round"/><path d="M710 440H752V392M710 420H668V376" fill="none" stroke="#8FC39B" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/><path d="M710 356V490" stroke="#77AE88" stroke-width="4" stroke-dasharray="14 12"/>
<g fill="#D9BBAE"><ellipse cx="150" cy="512" rx="30" ry="16"/><ellipse cx="650" cy="504" rx="26" ry="13"/></g>
""", c="#F2D3A0", desc="cho'l: qum tepalari, kaktuslar, qoyalar, quyosh; c — qum rangi")

place("snow", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c++}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M-40 400L130 220L250 330L390 210L520 340L640 240L840 400V460H-40Z" fill="{c-}" opacity=".55"/><path d="M130 220L90 262L118 280L136 262L164 280L176 262ZM390 210L350 246L376 266L394 248L420 264L432 252ZM640 240L604 268L630 284L646 268L676 268Z" fill="#fff"/>
<path d="M0 400Q200 340 400 390T800 380V600H0Z" fill="#EAF0FC"/>
<g fill="#9DC7BE"><path d="M100 330l104 160h-208zM700 336l104 160h-208z"/></g><path d="M100 330l45 70q-15-10-24 0q-12-12-22 0q-12-12-22 0q-12-10-22 0zM700 336l45 70q-15-10-24 0q-12-12-22 0q-12-12-22 0q-12-10-22 0z" fill="#fff"/>
<path d="M100 260l84 140h-168zM700 266l84 140h-168z" fill="#A9D0C7"/><path d="M100 260l38 64q-12-10-20 0q-10-12-18 0q-10-12-18 0q-10-10-20 0zM700 266l38 64q-12-10-20 0q-10-12-18 0q-10-12-18 0q-10-10-20 0z" fill="#fff"/>
<path d="M100 180l64 120h-128zM700 186l64 120h-128z" fill="#B5D9D0"/><path d="M100 180l33 62q-10-9-17 0q-8-10-16 0q-8-10-16 0q-8-9-17 0zM700 186l33 62q-10-9-17 0q-8-10-16 0q-8-10-16 0q-8-9-17 0z" fill="#fff"/>
<path d="M0 480Q200 430 420 462T800 456V600H0Z" fill="#F8FAFF"/><path d="M0 556Q260 510 520 546Q660 566 800 540V600H0Z" fill="#E3EAF9"/>
<path d="M250 540q30-14 60 0M520 510q30-14 60 0" fill="none" stroke="#D3DDF3" stroke-width="5" stroke-linecap="round"/>
<g fill="#fff"><circle cx="60" cy="100" r="8"/><circle cx="180" cy="60" r="6"/><circle cx="250" cy="160" r="8"/><circle cx="330" cy="70" r="7"/><circle cx="450" cy="130" r="6"/><circle cx="540" cy="60" r="8"/><circle cx="600" cy="170" r="7"/><circle cx="740" cy="90" r="8"/><circle cx="290" cy="300" r="7"/><circle cx="520" cy="290" r="7"/><circle cx="240" cy="400" r="6"/><circle cx="580" cy="380" r="6"/></g>
""", c="#C3D3F2", desc="qorli dala: archalar, tog'lar, qor yog'moqda; c — osmon rangi")

place("winter-street", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9BFE6"/><stop offset="1" stop-color="#F3E6F2"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M220 440V280L275 226L330 280V260H410V300L455 256L500 300V270H580V440Z" fill="#BFBADF"/><path d="M212 286L275 218L338 286L275 246ZM326 254H414V268H326ZM402 306L455 248L508 306L455 274ZM496 264H584V278H496Z" fill="#fff"/>
<path d="M250 310h22v30h-22zM350 300h22v30h-22zM444 320h22v30h-22zM530 310h22v30h-22z" fill="#FFEFC2"/>
<rect x="-4" y="190" width="200" height="264" fill="{c}"/><path d="M-30 200L96 84L222 200Z" fill="{c-}"/><path d="M-30 206L96 80L222 206Q206 216 192 200Q176 212 160 194Q146 200 136 180Q116 176 96 156Q70 176 56 184Q46 204 30 198Q14 214 -4 204Z" fill="#fff"/>
<rect x="604" y="180" width="200" height="274" fill="{c2}"/><path d="M590 166H800V186H590Z" fill="{c2-}"/><path d="M582 168Q584 148 604 152H800V176Q780 190 762 176Q744 192 722 176Q700 188 680 176Q660 190 640 176Q600 190 582 168Z" fill="#fff"/>
<path d="M24 240h48v54h-48zM120 240h48v54h-48zM632 216h46v54h-46zM728 216h46v54h-46zM728 330h46v60h-46zM24 336h48v54h-48z" fill="#FFE9AE" stroke="#fff" stroke-width="6"/>
<path d="M116 454V346a28 28 0 0 1 56 0V454ZM628 454V346a28 28 0 0 1 56 0V454Z" fill="#A98E9E"/><circle cx="144" cy="360" r="15" fill="none" stroke="#8CC7A0" stroke-width="8"/><circle cx="656" cy="360" r="15" fill="none" stroke="#8CC7A0" stroke-width="8"/>
<path d="M0 450Q200 430 400 444T800 446V600H0Z" fill="#F5F7FF"/><path d="M250 600L340 446H460L560 600Z" fill="#DFE3F4"/>
<path d="M226 520V270M574 520V270" stroke="#8D86AE" stroke-width="8"/><path d="M208 236H244L238 272H214ZM556 236H592L586 272H562Z" fill="#FFEFB8" stroke="#8D86AE" stroke-width="5"/><path d="M200 238Q226 210 252 238ZM548 238Q574 210 600 238Z" fill="#fff"/>
<path d="M0 500Q80 470 160 510Q200 516 240 520Q200 560 0 560ZM800 500Q720 470 650 508Q600 514 560 520Q600 560 800 560Z" fill="#fff"/>
<g fill="#fff"><circle cx="270" cy="90" r="8"/><circle cx="350" cy="160" r="6"/><circle cx="440" cy="70" r="7"/><circle cx="530" cy="140" r="8"/><circle cx="300" cy="200" r="6"/><circle cx="560" cy="50" r="6"/><circle cx="720" cy="80" r="7"/><circle cx="30" cy="60" r="7"/><circle cx="200" cy="50" r="6"/><circle cx="480" cy="200" r="6"/></g>
""", c="#EBC0B9", c2="#BFCBEC", desc="qishki ko'cha: tomlari qorli uylar, chiroqlar, qor; c, c2 — uylar")

place("night", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c++}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="630" cy="130" r="96" fill="#fff" opacity=".1"/><circle cx="630" cy="130" r="72" fill="#fff" opacity=".12"/>
<path d="M650 74A58 58 0 1 0 686 156A48 48 0 0 1 650 74Z" fill="#FFEFBE"/>
<path d="M70 70h.1M160 150h.1M250 60h.1M330 170h.1M420 80h.1M500 180h.1M530 50h.1M90 240h.1M740 230h.1M220 260h.1M760 60h.1" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".85"/>
<path d="M120 100h.1M200 110h.1M300 110h.1M380 40h.1M460 140h.1M40 170h.1M560 260h.1M700 280h.1M290 300h.1M470 270h.1" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".7"/>
<path d="M380 118l5 13l13 5l-13 5l-5 13l-5-13l-13-5l13-5zM130 190l4 11l11 4l-11 4l-4 11l-4-11l-11-4l11-4z" fill="#FFF3CF"/>
<path d="M60 330a18 18 0 0 1 4-36a28 28 0 0 1 54-6a22 22 0 0 1 28 42zM600 250a16 16 0 0 1 4-32a24 24 0 0 1 46-4a18 18 0 0 1 22 36z" fill="#fff" opacity=".18"/>
<path d="M0 410Q160 330 330 390Q520 320 800 390V600H0Z" fill="#8C95C6"/>
<path d="M0 440Q240 400 460 440T800 430V600H0Z" fill="#7B8DBB"/><path d="M0 520Q240 480 460 510T800 500V600H0Z" fill="#6F84B0"/>
<g fill="#6C7BAF"><circle cx="70" cy="380" r="48"/><circle cx="126" cy="400" r="34"/><circle cx="730" cy="376" r="46"/></g><path d="M70 390V466M730 390V456" stroke="#5F6699" stroke-width="10"/>
<path d="M190 570l-6-18M198 570v-24M206 570l6-18M600 560l-6-18M608 560v-24M616 560l6-18" stroke="#8FA6CC" stroke-width="4" stroke-linecap="round"/>
""", c="#5E62A6", desc="tun: oy, yulduzlar, tepaliklar; c — osmon rangi")

place("night-city", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="#E3BFDC"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="290" cy="100" r="40" fill="#FFF1C8"/><circle cx="278" cy="92" r="8" fill="#F3DDA8"/><circle cx="302" cy="112" r="6" fill="#F3DDA8"/>
<path d="M220 60h.1M360 60h.1M430 120h.1M500 50h.1M560 110h.1M210 150h.1M380 170h.1M620 40h.1M480 180h.1" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".8"/>
<path d="M180 440V300H230V240H276V290H320V220H336V200H344V220H360V320H410V270H456V330H500V230L540 210V300H580V260H630V440Z" fill="#9C93CC"/>
<path d="M250 256V400M340 240V400M432 286V400M520 244V400M606 276V400" stroke="#FFE7AE" stroke-width="10" stroke-dasharray="10 22" opacity=".55"/>
<rect x="-6" y="110" width="110" height="340" fill="#7470B4"/><rect x="88" y="200" width="96" height="250" fill="#827DBF"/><path d="M50 110V60" stroke="#7470B4" stroke-width="6"/><circle cx="50" cy="58" r="6" fill="#F59CBB"/>
<path d="M616 450V180H706V450Z" fill="#827DBF"/><path d="M696 450V90L800 60V450Z" fill="#7470B4"/>
<path d="M22 136V420M76 160V420M636 206V420M720 124V420" stroke="{c2}" stroke-width="18" stroke-dasharray="20 38"/><path d="M50 160V420M114 226V420M158 246V420M686 220V420M776 116V420" stroke="{c2}" stroke-width="18" stroke-dasharray="20 20" opacity=".55"/>
<rect y="440" width="800" height="26" fill="#B3A9D6"/><rect y="464" width="800" height="136" fill="#8D88BC"/><rect y="460" width="800" height="7" fill="#CFC6E6"/>
<path d="M10 584H800" stroke="#CFC6E6" stroke-width="7" stroke-dasharray="70 50"/>
<path d="M206 306L140 466H290ZM594 306L520 466H660Z" fill="#FFF0BD" opacity=".22"/><path d="M206 464V290M594 464V290" stroke="#5E5A96" stroke-width="8"/><path d="M188 290H224L216 308H196ZM576 290H612L604 308H584Z" fill="#FFEDB0"/>
""", c="#6A66B0", c2="#FFE3A1", desc="tungi shahar: yorug' derazali binolar, chiroqlar, oy; c — osmon, c2 — derazalar")

place("night-forest", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c++}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="400" cy="130" r="96" fill="#fff" opacity=".12"/><circle cx="400" cy="130" r="54" fill="#FFF4D2"/><circle cx="384" cy="118" r="9" fill="#EFE0B4"/><circle cx="416" cy="146" r="12" fill="#EFE0B4"/>
<path d="M250 60h.1M300 180h.1M520 70h.1M560 170h.1M340 40h.1M480 200h.1M220 130h.1" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".8"/>
<path d="M240 200L290 310H266L316 410H294L320 440H160L186 410H164L214 310H190ZM560 190L610 300H586L636 410H614L640 440H480L506 410H484L534 300H510ZM400 280L434 350H420L456 430H344L380 350H366Z" fill="#fff" opacity=".22"/>
<path d="M0 430Q400 390 800 430V600H0Z" fill="#86A9B8"/>
<path d="M90 90L160 230H130L196 350H160L220 470H-40L20 350H-16L50 230H20ZM710 80L780 220H750L816 340H780L840 470H580L640 340H604L670 220H640Z" fill="#5F8A9E"/><path d="M78 470h24v34h-24zM698 470h24v34h-24z" fill="#5B5F86"/>
<path d="M0 0H36Q26 220 32 400Q36 490 70 530H0ZM800 0H764Q774 220 768 400Q764 490 730 530H800Z" fill="#5B5F86"/>
<path d="M0 510Q400 480 800 510V600H0Z" fill="#7599AB"/>
<path d="M190 380h.1M250 460h.1M600 400h.1M540 340h.1M160 300h.1M620 300h.1M300 360h.1" stroke="#FFF0A8" stroke-width="20" stroke-linecap="round" opacity=".25"/><path d="M190 380h.1M250 460h.1M600 400h.1M540 340h.1M160 300h.1M620 300h.1M300 360h.1" stroke="#FFF0A8" stroke-width="8" stroke-linecap="round"/>
<path d="M150 560l-6-18M158 560v-24M166 560l6-18M630 566l-6-18M638 566v-24M646 566l6-18" stroke="#9BBFC9" stroke-width="4" stroke-linecap="round"/>
""", c="#5C6FA3", desc="tungi o'rmon: oy, archalar, yaltiroq qo'ng'izlar; c — osmon rangi")

place("space", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c-}"/><stop offset="1" stop-color="{c+}"/></linearGradient><radialGradient id="bgn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#E7A8E0" stop-opacity=".5"/><stop offset="1" stop-color="#E7A8E0" stop-opacity="0"/></radialGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<ellipse cx="260" cy="300" rx="340" ry="200" fill="url(#bgn)"/><ellipse cx="640" cy="420" rx="300" ry="200" fill="url(#bgn)"/>
<path d="M60 60h.1M190 40h.1M300 100h.1M420 50h.1M520 130h.1M590 60h.1M760 60h.1M40 330h.1M210 230h.1M560 300h.1M770 330h.1M240 430h.1M330 210h.1M480 220h.1M700 380h.1M600 460h.1" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".9"/>
<path d="M120 30h.1M250 160h.1M360 150h.1M460 100h.1M30 240h.1M170 300h.1M620 250h.1M740 270h.1M90 420h.1M660 330h.1M300 330h.1M510 380h.1M180 470h.1" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".7"/>
<path d="M400 100l5 14l14 5l-14 5l-5 14l-5-14l-14-5l14-5zM200 360l4 11l11 4l-11 4l-4 11l-4-11l-11-4l11-4z" fill="#FFF3CF"/>
<circle cx="120" cy="150" r="62" fill="#F3B49F"/><path d="M61 132Q120 160 180 134Q184 148 181 164Q120 190 60 164Q56 148 61 132Z" fill="#E59A8C"/><circle cx="100" cy="112" r="9" fill="#FBD0BE"/>
<g transform="translate(660 140) rotate(-24)" fill="none"><path d="M-94 0A94 24 0 0 1 94 0" stroke="#E3C08E" stroke-width="12"/><circle r="54" fill="#A9D8DB"/><path d="M-46-20Q0-6 46-20M-42 28Q0 42 42 28" stroke="#8CC4CC" stroke-width="9"/><path d="M-94 0A94 24 0 0 0 94 0" stroke="#FFE2A8" stroke-width="12"/></g>
<path d="M520 260L440 300M534 268L470 316" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".35"/><circle cx="534" cy="256" r="11" fill="#fff"/>
<circle cx="400" cy="1170" r="674" fill="#fff" opacity=".12"/><circle cx="400" cy="1170" r="654" fill="{c2}"/>
<path d="M80 600Q120 566 200 556Q260 550 280 572Q300 600 240 600ZM480 600Q470 556 540 546Q620 548 660 576Q690 590 700 600Z" fill="{c2-}" opacity=".6"/>
""", c="#6660B2", c2="#8FBFE0", desc="koinot: sayyoralar, yulduzlar, pastda sayyora yoyi; c — koinot, c2 — pastki sayyora")

place("moon-surface", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c+}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M60 60h.1M160 120h.1M260 50h.1M340 160h.1M440 60h.1M520 140h.1M60 230h.1M220 220h.1M760 50h.1M420 220h.1M580 40h.1M740 250h.1" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".85"/>
<path d="M110 90h.1M210 80h.1M310 100h.1M390 110h.1M480 100h.1M130 270h.1M300 270h.1M540 230h.1M30 130h.1M770 160h.1" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".7"/>
<circle cx="650" cy="140" r="82" fill="#fff" opacity=".1"/><circle cx="650" cy="140" r="64" fill="#8FC4EC"/><path d="M604 96Q640 70 668 82Q672 104 646 108Q640 130 616 128Q600 118 604 96ZM660 130Q700 120 712 144Q706 180 676 196Q660 190 664 168Q650 150 660 130ZM600 160Q620 158 630 178Q628 194 620 196Q600 184 600 160Z" fill="#A5D8B0"/><path d="M596 140Q640 150 690 112M610 184Q650 176 700 180" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".7"/>
<path d="M0 400L70 340L130 380L220 320L300 390L390 360L480 400L590 340L680 384L740 350L800 390V480H0Z" fill="{c2-}"/><path d="M70 340L130 380L96 420ZM220 320L300 390L250 420ZM590 340L680 384L640 420Z" fill="{c2--}" opacity=".35"/>
<path d="M0 440Q200 400 400 430T800 420V600H0Z" fill="{c2}"/>
<g fill="{c2-}"><ellipse cx="120" cy="480" rx="78" ry="22"/><ellipse cx="590" cy="486" rx="62" ry="17"/><ellipse cx="620" cy="566" rx="84" ry="22"/><ellipse cx="240" cy="566" rx="54" ry="15"/><ellipse cx="470" cy="456" rx="34" ry="9"/></g>
<path d="M42 480a78 22 0 0 1 156 0a78 16 0 0 0-156 0zM528 486a62 17 0 0 1 124 0a62 11 0 0 0-124 0zM536 566a84 22 0 0 1 168 0a84 15 0 0 0-168 0zM186 566a54 15 0 0 1 108 0a54 10 0 0 0-108 0z" fill="{c2--}" opacity=".5"/>
<g fill="{c2+}"><ellipse cx="40" cy="550" rx="30" ry="15"/><ellipse cx="760" cy="530" rx="26" ry="13"/></g>
<path d="M700 466V330" stroke="#F4F1FA" stroke-width="7" stroke-linecap="round"/><path d="M702 334Q730 324 752 336T796 334V384Q776 390 754 382T702 384Z" fill="{c3}"/>
""", c="#5A5C9C", c2="#CBC9DE", c3="#F4A79C", desc="oy yuzasi: kraterlar, osmonda Yer, o'ngda bayroqcha; c — osmon, c2 — tuproq, c3 — bayroq")

place("sky", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c++}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="650" cy="120" r="78" fill="#FFF1C2" opacity=".5"/><circle cx="650" cy="120" r="50" fill="#FFE9A9"/>
<path d="M60 200a34 34 0 0 1 6-68a52 52 0 0 1 98-12a40 40 0 0 1 52 80z" fill="#fff" opacity=".9"/>
<path d="M340 130a22 22 0 0 1 4-44a34 34 0 0 1 64-8a26 26 0 0 1 34 52zM600 300a28 28 0 0 1 5-56a42 42 0 0 1 80-10a33 33 0 0 1 43 66z" fill="#fff" opacity=".7"/>
<path d="M120 350a20 20 0 0 1 4-40a30 30 0 0 1 58-6a24 24 0 0 1 28 46z" fill="#fff" opacity=".55"/>
<path d="M480 210q15-17 28 0q15-17 28 0M540 170q11-13 21 0q11-13 21 0M250 250q12-14 23 0q12-14 23 0" fill="none" stroke="#8D9AC4" stroke-width="5" stroke-linecap="round"/>
<path d="M0 520Q20 450 90 460Q120 400 200 430Q250 470 260 500Q300 460 360 486Q420 450 480 490Q520 460 560 490Q590 420 670 430Q730 440 740 480Q780 470 800 490V600H0Z" fill="#fff" opacity=".6"/>
<path d="M0 570Q40 510 110 530Q160 490 220 530Q270 520 300 556Q360 520 430 550Q490 520 550 550Q600 500 670 526Q740 510 800 550V600H0Z" fill="#fff" opacity=".85"/>
""", c="#A9D3F7", desc="faqat osmon: bulutlar, quyosh, qushlar; c — osmon rangi")

place("rain", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c++}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M0 390Q160 320 340 370Q540 310 800 370V600H0Z" fill="#B5D0CC"/><path d="M0 440Q240 400 460 434T800 424V600H0Z" fill="#A3C6BA"/>
<g fill="#92BBAA"><circle cx="70" cy="350" r="46"/><circle cx="124" cy="370" r="34"/><circle cx="736" cy="340" r="48"/><circle cx="684" cy="364" r="32"/></g><path d="M70 370V450M736 370V440" stroke="#93827F" stroke-width="10"/>
<path d="M-20 130a50 50 0 0 1 20-90a60 60 0 0 1 90-50h220a60 60 0 0 1 20 120a40 40 0 0 1-70 26a60 60 0 0 1-110 8a50 50 0 0 1-90 0a50 50 0 0 1-80-14z" fill="#A3AECB"/><path d="M820 120a50 50 0 0 0-20-90a60 60 0 0 0-90-50h-250a60 60 0 0 0-10 116a40 40 0 0 0 70 26a60 60 0 0 0 110 14a50 50 0 0 0 90 0a50 50 0 0 0 100-16z" fill="#B5BED8"/>
<path d="M70 190l-14 44M150 210l-14 44M230 180l-14 44M310 200l-14 44M390 170l-14 44M470 200l-14 44M550 190l-14 44M630 210l-14 44M710 180l-14 44M780 210l-14 44M110 290l-14 44M200 310l-14 44M280 290l-14 44M360 310l-14 44M440 290l-14 44M520 310l-14 44M600 290l-14 44M670 310l-14 44M760 300l-14 44M50 420l-14 44M170 400l-14 44M250 420l-14 44M340 400l-14 44M500 410l-14 44M580 400l-14 44M660 420l-14 44M740 400l-14 44" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".6"/>
<g fill="{c+}"><ellipse cx="160" cy="530" rx="110" ry="22"/><ellipse cx="640" cy="556" rx="124" ry="24"/><ellipse cx="560" cy="470" rx="60" ry="10"/></g>
<g fill="none" stroke="#fff" stroke-width="4" opacity=".8"><ellipse cx="130" cy="526" rx="34" ry="8"/><ellipse cx="206" cy="534" rx="20" ry="5"/><ellipse cx="600" cy="552" rx="30" ry="7"/><ellipse cx="690" cy="560" rx="40" ry="9"/></g>
<path d="M330 570l-6-18M338 570v-24M346 570l6-18M470 520l-5-15M476 520v-20M482 520l5-15" stroke="#7FAE9C" stroke-width="4" stroke-linecap="round"/>
""", c="#B9C5E0", desc="yomg'ir: bulutlar, tomchilar, ko'lmaklar; c — osmon rangi")

place("storm", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c++}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M0 400Q160 340 340 384Q540 330 800 380V600H0Z" fill="#9FB0BC"/><path d="M0 446Q240 410 460 440T800 430V600H0Z" fill="#8FA8AE"/>
<path d="M606 150L560 268H604L570 384L676 240H628L668 150Z" fill="#FFE9A0"/>
<path d="M-20 140a50 50 0 0 1 10-100a60 60 0 0 1 90-50h260a60 60 0 0 1 20 130a40 40 0 0 1-70 26a60 60 0 0 1-120 6a50 50 0 0 1-90 0a50 50 0 0 1-100-12z" fill="#7F84AB"/><path d="M820 130a50 50 0 0 0 0-90a60 60 0 0 0-90-50h-300a60 60 0 0 0-10 126a40 40 0 0 0 70 26a60 60 0 0 0 120 10a50 50 0 0 0 100 0a50 50 0 0 0 110-22z" fill="#8F94BA"/>
<path d="M90 470Q86 390 130 320M710 460Q704 390 746 330" fill="none" stroke="#7D717F" stroke-width="16" stroke-linecap="round"/>
<path d="M60 340Q80 260 160 270Q250 262 270 320Q220 310 210 340Q170 330 150 356Q100 330 60 340ZM670 348Q690 270 760 276Q820 270 850 310V360Q800 340 770 364Q720 340 670 348Z" fill="#7FA49E"/>
<path d="M330 220l-34 40M430 200l-34 40M520 240l-34 40M730 200l-34 40M60 210l-34 40M290 340l-34 40M390 320l-34 40M480 350l-34 40M560 380l-34 40M660 400l-34 40M320 440l-34 40M60 420l-34 40M220 400l-34 40M790 420l-34 40M450 440l-34 40" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".45"/>
<path d="M300 300H420Q450 296 446 276Q436 260 420 272M500 330H600Q624 326 620 310M560 520H700Q730 516 726 496Q716 482 700 492" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".5"/>
<path d="M0 540Q240 500 460 530T800 520V600H0Z" fill="#829CA3"/>
<path d="M240 574q4-16 24-22M250 574q6-20 30-24M620 580q4-16 24-22M630 580q6-20 30-24" fill="none" stroke="#6F8E90" stroke-width="4" stroke-linecap="round"/>
""", c="#9A9DC4", desc="bo'ron: qora bulutlar, chaqmoq, egilgan daraxtlar, shamol; c — osmon rangi")

place("sunset", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C3B0E6"/><stop offset=".45" stop-color="{c}"/><stop offset=".72" stop-color="{c2}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="400" cy="360" r="150" fill="#FFF3CF" opacity=".3"/><circle cx="400" cy="360" r="110" fill="#FFF3CF" opacity=".4"/><circle cx="400" cy="360" r="76" fill="#FFE4A0"/>
<path d="M80 150H230Q250 150 250 162T230 174H140Q126 174 126 184T140 194H190M560 110H700Q720 110 720 122T700 134H610M300 210H380M560 230H680" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".45"/>
<rect y="372" width="800" height="90" fill="#E7A9B4"/><path d="M330 386H470M346 404H454M362 422H438M376 440H424" stroke="#FFE4A0" stroke-width="8" stroke-linecap="round" opacity=".85"/><path d="M60 400H140M200 424H270M560 396H640M680 420H740" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".4"/>
<path d="M0 374V310Q60 280 120 316Q180 330 250 374ZM800 374V290Q730 270 670 310Q610 330 540 374Z" fill="#B99BC8"/>
<path d="M0 450Q200 420 400 446T800 440V600H0Z" fill="#C79CB6"/><path d="M0 520Q200 490 400 512T800 506V600H0Z" fill="#B78DB0"/>
<path d="M90 480V330M90 400Q60 390 50 360M90 380Q120 370 128 340" fill="none" stroke="#8E6E9E" stroke-width="11" stroke-linecap="round"/><g fill="#9E7DB0"><circle cx="90" cy="300" r="44"/><circle cx="46" cy="336" r="32"/><circle cx="134" cy="326" r="32"/></g>
<path d="M300 150q14-16 26 0q14-16 26 0M500 180q12-14 22 0q12-14 22 0M430 120q10-12 19 0q10-12 19 0" fill="none" stroke="#8E6E9E" stroke-width="5" stroke-linecap="round"/>
<path d="M700 520q-4-30-14-44M712 520V466M724 520q4-30 14-44M640 566l-6-18M648 566v-24M656 566l6-18" fill="none" stroke="#9E7DB0" stroke-width="5" stroke-linecap="round"/>
""", c="#F5B3B0", c2="#FFD9A8", desc="quyosh botishi: suv ustida quyosh, chapda daraxt; c, c2 — osmon ranglari")

place("road", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CBE2FB"/><stop offset="1" stop-color="#FFF4E8"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M520 130a22 22 0 0 1 4-44a34 34 0 0 1 64-8a26 26 0 0 1 34 52zM160 170a16 16 0 0 1 4-32a24 24 0 0 1 46-4a18 18 0 0 1 22 36z" fill="#fff" opacity=".85"/>
<path d="M0 330L120 220L230 320L330 250L430 330L560 230L680 320L760 270L820 330V360H0Z" fill="#D6D3EE"/>
<path d="M0 340Q200 290 400 336T800 330V600H0Z" fill="#C2E2C0"/><path d="M0 400Q200 340 400 346T800 390V600H0Z" fill="#AEDAAE"/>
<path d="M388 340H412L720 600H80Z" fill="{c}"/><path d="M386 340L60 600H92L391 340ZM414 340L740 600H708L409 340Z" fill="#F7F4FB"/>
<path d="M398 352H402L403 368H397ZM396 382H404L406 408H394ZM393 428H407L410 464H390ZM389 490H411L416 546H384ZM382 574H418L421 600H379Z" fill="#FFF6D9"/>
<path d="M250 396V430M190 432V476M110 486V546M550 396V430M610 432V476M690 486V546" stroke="#fff" stroke-width="12" stroke-linecap="round"/><path d="M250 402V408M190 440V448M110 498V510M550 402V408M610 440V448M690 498V510" stroke="#F2A08F" stroke-width="12"/>
<g fill="#8CC7A0"><circle cx="60" cy="340" r="50"/><circle cx="114" cy="364" r="34"/><circle cx="736" cy="330" r="52"/><circle cx="684" cy="360" r="32"/><circle cx="268" cy="336" r="18"/><circle cx="536" cy="334" r="18"/></g><path d="M60 360V430M736 350V424M268 344V364M536 342V362" stroke="#A98268" stroke-width="10"/>
<path d="M40 540l-6-18M48 540v-24M56 540l6-18M750 530l-6-18M758 530v-24M766 530l6-18" stroke="#6DB689" stroke-width="4" stroke-linecap="round"/>
""", c="#BDBAD0", desc="qishloq yo'li ufqqa ketgan, ikki yonda daraxtlar; c — yo'l rangi")

place("highway", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9DCFA"/><stop offset="1" stop-color="#FFF1E8"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M200 350V290H226V270H256V300H280V250H310V310H340V280H366V350ZM440 350V300H466V260H494V290H520V240H548V300H580V276H606V350Z" fill="#D2CFEC"/>
<path d="M0 340Q200 316 400 340T800 336V600H0Z" fill="#C2E2C0"/><path d="M0 380Q200 346 400 346T800 376V600H0Z" fill="#AEDAAE"/>
<path d="M372 344H428L1060 600H-260Z" fill="{c}"/>
<path d="M370 342L-300 600H-230L378 344ZM430 342L1100 600H1030L422 344Z" fill="#F1EDF8"/>
<path d="M388 346L170 600M412 346L630 600" stroke="#F1EDF8" stroke-width="9" stroke-dasharray="44 30"/><path d="M396 346L350 600H376L399 346ZM404 346L450 600H424L401 346Z" fill="#FFE3A6"/>
<path d="M372 338L0 440V474L372 344ZM428 338L800 440V474L428 344Z" fill="#DAD7EA"/><path d="M340 348V366M290 362V384M220 382V410M130 406V442M40 430V476M460 348V366M510 362V384M580 382V410M670 406V442M760 430V476" stroke="#A9A4C6" stroke-width="8"/>
<path d="M86 460V96M714 460V96" stroke="#A9A4C6" stroke-width="16"/><path d="M86 106H714M86 146H714M86 146L130 106L174 146L218 106L262 146L306 106L350 146L394 106L438 146L482 106L526 146L570 106L614 146L658 106L702 146" fill="none" stroke="#A9A4C6" stroke-width="7" stroke-linejoin="round"/>
<rect x="140" y="76" width="210" height="100" rx="10" fill="{c2}" stroke="#fff" stroke-width="6"/><rect x="450" y="76" width="210" height="100" rx="10" fill="{c2}" stroke="#fff" stroke-width="6"/>
<path d="M164 106H250M164 128H230M476 106H566M476 128H540" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".85"/><path d="M306 154V104M288 120L306 100L324 120M596 154V126Q596 112 624 112M612 98L628 112L612 126" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
""", c="#BCB9D0", c2="#86BFA6", desc="keng avtomagistral: ko'p qator, tepada yo'l ko'rsatkichlar; c — yo'l, c2 — taxta rangi")

place("bridge", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CADCFA"/><stop offset="1" stop-color="#FFEFE4"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="520" cy="110" r="38" fill="#FFF0C6"/>
<path d="M330 150a16 16 0 0 1 4-32a24 24 0 0 1 46-4a18 18 0 0 1 22 36z" fill="#fff" opacity=".8"/>
<path d="M0 340V280Q120 230 260 300Q330 320 400 324Q520 320 580 296Q700 240 800 280V340Z" fill="#C6E2C9"/><path d="M430 324V290H452V270H474V300H500V326ZM330 324V300H350V284H372V324Z" fill="#D6D2EC"/>
<rect y="324" width="800" height="150" fill="#A9D6EA"/><path d="M200 350H280M340 366H430M500 346H570M240 390H320M470 396H560M600 372H660" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".7"/>
<path d="M118 96Q240 330 400 330Q560 330 682 96M118 96Q60 220 -20 270M682 96Q740 220 820 270" fill="none" stroke="{c}" stroke-width="9"/>
<path d="M170 180V430M210 234V430M250 274V430M290 302V430M330 318V430M370 328V430M430 328V430M470 318V430M510 302V430M550 274V430M590 234V430M630 180V430M70 190V430M30 238V430M730 190V430M770 238V430" stroke="{c}" stroke-width="4"/>
<path d="M88 470V84q0-12 12-12h6V470ZM148 470V84q0-12-12-12h-6V470ZM652 470V84q0-12 12-12h6V470ZM712 470V84q0-12-12-12h-6V470Z" fill="{c-}"/><path d="M92 86H144M656 86H708M96 124H140M96 220H140M96 320H140M660 124H704M660 220H704M660 320H704" stroke="{c-}" stroke-width="18"/>
<path d="M0 396H800" stroke="{c}" stroke-width="12"/><path d="M0 428H800" stroke="{c}" stroke-width="7"/><path d="M4 396V460M50 396V460M190 396V460M230 396V460M270 396V460M310 396V460M350 396V460M450 396V460M490 396V460M400 396V460M530 396V460M570 396V460M610 396V460M750 396V460M796 396V460" stroke="{c}" stroke-width="7"/>
<rect y="454" width="800" height="146" fill="#D3CFE0"/><rect y="450" width="800" height="14" fill="#EFECF5"/>
<path d="M0 514H800M160 464L120 514M400 464V514M640 464L680 514M260 514L230 600M540 514L570 600M60 514L0 580M740 514L800 580" stroke="#C0BBD2" stroke-width="3"/>
""", c="#E9A594", desc="osma ko'prik ustida: ikki minora, arqonlar, panjara, ortida daryo; c — ko'prik rangi")

place("station", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D5E3FA"/><stop offset="1" stop-color="#FFF4EC"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M480 420V330Q520 290 570 320Q620 270 680 306Q740 270 800 300V420Z" fill="#C3E3C8"/>
<path d="M-10 190H440Q560 196 616 300Q640 350 630 402H-10Z" fill="#F7F4FB"/><path d="M-10 340H637Q640 370 630 402H-10Z" fill="{c}"/><path d="M-10 324H632L637 340H-10Z" fill="{c-}"/>
<path d="M480 226Q550 246 584 304H500Q484 304 480 288Z" fill="#B7D6F2"/><path d="M20 226H92V290H20ZM210 226H282V290H210ZM300 226H372V290H300ZM388 226H456V290H388Z" fill="#C6DFF5"/><rect x="112" y="220" width="78" height="172" rx="8" fill="#E9E4F2" stroke="#CFC8E0" stroke-width="4"/><path d="M151 222V390" stroke="#CFC8E0" stroke-width="4"/><path d="M122 236H142V296H122ZM160 236H180V296H160Z" fill="#C6DFF5"/>
<circle cx="600" cy="362" r="9" fill="#FFF3CF"/><path d="M40 408h.1M90 408h.1M230 408h.1M280 408h.1M400 408h.1M450 408h.1M560 408h.1" stroke="#8F8AB0" stroke-width="30" stroke-linecap="round"/><path d="M0 426H800" stroke="#A9A4C6" stroke-width="7"/>
<path d="M0 0H800V60L0 60Z" fill="{c2}"/><path d="M0 60H800V80H0Z" fill="{c2-}"/><path d="M100 0V60M250 0V60M400 0V60M550 0V60M700 0V60" stroke="{c2-}" stroke-width="5"/>
<path d="M56 80V476M744 80V476" stroke="#A9A4C6" stroke-width="18"/><path d="M56 150L126 80M744 150L674 80" stroke="#A9A4C6" stroke-width="9"/>
<path d="M650 80V112" stroke="#8F8AB0" stroke-width="7"/><circle cx="650" cy="142" r="34" fill="#fff" stroke="#8F8AB0" stroke-width="7"/><path d="M650 142V120M650 142L666 150" stroke="#6E6893" stroke-width="5" stroke-linecap="round"/>
<path d="M220 80V104M380 80V104" stroke="#8F8AB0" stroke-width="6"/><rect x="190" y="102" width="220" height="48" rx="8" fill="#7E8FC9"/><path d="M212 126H300M320 126H350" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".85"/><path d="M366 126H390M380 114L392 126L380 138" fill="none" stroke="#FFE3A1" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<rect y="446" width="800" height="154" fill="#DDD6E4"/><rect y="440" width="800" height="12" fill="#F3EFF7"/><rect y="466" width="800" height="13" fill="#FFDD8E"/>
<path d="M0 530H800M100 479L60 600M260 479L240 600M540 479L560 600M700 479L740 600M400 479V600" stroke="#CAC1D6" stroke-width="3"/>
""", c="#F0A595", c2="#BFC9EA", desc="temiryo'l bekati: platforma, orqada poyezd, soat; c — poyezd chizig'i, c2 — tom")

place("port", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CBE0FB"/><stop offset="1" stop-color="#FFF2E8"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M360 120a20 20 0 0 1 4-40a30 30 0 0 1 58-6a24 24 0 0 1 28 46z" fill="#fff" opacity=".8"/>
<rect y="330" width="800" height="130" fill="#9FD0E6"/><path d="M420 350H490M520 376H600M430 400H500M400 430H460M540 430H610" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".6"/>
<path d="M430 330Q480 312 540 330Z" fill="#C9DECF"/>
<path d="M60 230H112V190H60ZM10 230H56V190H10ZM116 230H168V190H116ZM10 272H56V234H10ZM60 272H112V234H60ZM116 272H168V234H116ZM172 272H224V234H172Z" fill="#F0B6A2"/><path d="M60 230H112V190H60ZM172 272H224V234H172ZM10 272H56V234H10Z" fill="#9CCDBB"/><path d="M116 230H168V190H116ZM60 272H112V234H60Z" fill="#F7D48F"/>
<path d="M240 330V190H310V214H326V330Z" fill="#fff"/><path d="M250 206H300M250 236H314" stroke="#A9CDEA" stroke-width="14"/><path d="M262 190V150H292V190Z" fill="{c}"/>
<path d="M-10 276H346L372 262L340 384H-10Z" fill="{c}"/><path d="M-10 352H349L340 392H-10Z" fill="{c-}"/><path d="M-10 296H362" stroke="#fff" stroke-width="7" opacity=".8"/>
<path d="M610 470V130M730 470V130M610 260H730M610 400L730 260M610 260L730 400" stroke="{c2}" stroke-width="13"/><path d="M420 130H800" stroke="{c2}" stroke-width="18"/><path d="M670 66L440 126M670 66L790 126M640 126L670 60L700 126" fill="none" stroke="{c2}" stroke-width="7"/>
<path d="M500 138V210M540 138V210" stroke="#8F8AB0" stroke-width="4"/><rect x="478" y="208" width="84" height="42" fill="#9CB8E6"/><path d="M499 212V246M520 212V246M541 212V246" stroke="#7E9ED6" stroke-width="4"/>
<rect y="456" width="800" height="144" fill="#D9D3DF"/><rect y="450" width="800" height="16" fill="#F0ECF4"/><path d="M0 524H800M200 466V524M560 466V524M360 524V600M700 524V600M80 524V600" stroke="#C6BECF" stroke-width="3"/>
<path d="M656 494H800V430H656Z" fill="#F0B6A2"/><path d="M690 430H800V366H690Z" fill="#9CCDBB"/><path d="M676 436V488M700 436V488M724 436V488M748 436V488M772 436V488M710 372V424M734 372V424M758 372V424M782 372V424" stroke="#fff" stroke-width="5" opacity=".45"/>
<path d="M60 490V462M170 490V462" stroke="#8F8AB0" stroke-width="22"/><path d="M42 460H78M152 460H188" stroke="#8F8AB0" stroke-width="14" stroke-linecap="round"/><path d="M60 470Q30 440 40 384M170 470Q220 440 240 390" fill="none" stroke="#EADBC6" stroke-width="5"/>
""", c="#8FA5DC", c2="#F2B179", desc="dengiz porti: chapda yuk kemasi, o'ngda kran va konteynerlar; c — kema, c2 — kran")

place("airport", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C7DEFB"/><stop offset="1" stop-color="#FFF3EA"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M560 110a22 22 0 0 1 4-44a34 34 0 0 1 64-8a26 26 0 0 1 34 52zM200 90a16 16 0 0 1 4-32a24 24 0 0 1 46-4a18 18 0 0 1 22 36z" fill="#fff" opacity=".85"/>
<path d="M330 420V390Q420 370 520 388Q660 366 800 390V420Z" fill="#C3E1C6"/>
<path d="M150 432V330Q300 268 460 350V432Z" fill="#E9E5F4"/><path d="M150 330Q300 268 460 350V362Q300 290 150 346Z" fill="{c}"/><path d="M164 420V352Q230 324 300 326Q380 330 446 366V420Z" fill="#BFDCF3"/><path d="M200 332V424M250 322V424M300 320V424M350 326V424M400 340V424M160 384H450" stroke="#fff" stroke-width="5"/>
<path d="M56 432L70 210H122L136 432Z" fill="#F4F1FA"/><path d="M60 372L64 316H128L132 372Z" fill="{c}"/><path d="M34 212L22 146H170L158 212Z" fill="#A9CDEC"/><path d="M62 212L56 146M96 212V146M130 212L136 146" stroke="#fff" stroke-width="6"/><path d="M16 146Q18 122 40 122H152Q174 122 176 146ZM40 212H152V224H40Z" fill="{c-}"/><path d="M96 122V76" stroke="{c-}" stroke-width="6"/><circle cx="96" cy="74" r="7" fill="#F28C8C"/>
<rect y="430" width="800" height="170" fill="#CBC7DA"/><path d="M0 430H470L440 462H0Z" fill="#B9DDBD"/>
<path d="M560 438V414M716 438V414" stroke="#8F8AB0" stroke-width="8"/><circle cx="560" cy="444" r="13" fill="#7F7AA3"/><circle cx="706" cy="444" r="13" fill="#7F7AA3"/><circle cx="732" cy="444" r="13" fill="#7F7AA3"/>
<path d="M740 340L778 236H830V360Z" fill="{c}"/><path d="M504 388Q508 346 566 336H810V420H550Q508 414 504 388Z" fill="#fff"/><path d="M504 390Q600 400 810 392V420H550Q508 414 504 390Z" fill="{c+}"/>
<path d="M524 362Q536 346 560 344V364Z" fill="#8FB6DE"/><path d="M590 360H780" stroke="#9FC4E8" stroke-width="15" stroke-dasharray="13 12"/><path d="M650 398H734L790 446H752Z" fill="#CFC8E2"/><rect x="640" y="404" width="62" height="28" rx="14" fill="#A9A4C6"/>
<path d="M0 540H800" stroke="#FFE09A" stroke-width="8"/><path d="M40 584H800" stroke="#fff" stroke-width="8" stroke-dasharray="70 46" opacity=".8"/>
<path d="M320 190L396 164Q410 162 408 170L372 188L350 214H338L346 196L324 202L312 212H304L310 194L300 184H310Z" fill="#fff"/><path d="M296 206Q240 226 170 232" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".7"/>
""", c="#8FB4E8", desc="aeroport: chapda minora va terminal, o'ngda samolyot; c — bezak rangi")

place("stadium", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9DEFB"/><stop offset="1" stop-color="#F6F0FB"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M300 110a20 20 0 0 1 4-40a30 30 0 0 1 58-6a24 24 0 0 1 28 46z" fill="#fff" opacity=".85"/>
<path d="M100 240V60M700 240V60" stroke="#A9A4C6" stroke-width="10"/><rect x="50" y="30" width="100" height="54" rx="8" fill="#A9A4C6"/><rect x="650" y="30" width="100" height="54" rx="8" fill="#A9A4C6"/><path d="M68 46h.1M100 46h.1M132 46h.1M68 68h.1M100 68h.1M132 68h.1M668 46h.1M700 46h.1M732 46h.1M668 68h.1M700 68h.1M732 68h.1" stroke="#FFF6D6" stroke-width="17" stroke-linecap="round"/>
<path d="M0 150Q400 230 800 150V190Q400 266 0 190Z" fill="#E7E3F3"/><path d="M0 186Q400 262 800 186V400H0Z" fill="{c}"/><path d="M0 290Q400 330 800 290V306Q400 346 0 306Z" fill="#F4F1FA"/>
<g fill="none" stroke-width="13" stroke-linecap="round" opacity=".75"><path d="M12 212Q400 286 800 212M12 262Q400 318 800 262M12 352Q400 384 800 352" stroke="#F5B2A6" stroke-dasharray=".1 47"/><path d="M28 215Q400 289 800 215M20 237Q400 304 800 237M28 328Q400 366 800 328" stroke="#FFF3D6" stroke-dasharray=".1 39"/><path d="M36 240Q400 306 800 240M30 265Q400 321 800 265M20 326Q400 364 800 326" stroke="#8FA9E6" stroke-dasharray=".1 53"/><path d="M36 354Q400 386 800 354M44 218Q400 290 800 218" stroke="#9AD0B4" stroke-dasharray=".1 43"/></g>
<path d="M0 384H800V424H0Z" fill="{c2}"/><path d="M0 384H100V424H0ZM200 384H300V424H200ZM400 384H500V424H400ZM600 384H700V424H600Z" fill="{c2+}"/>
<rect y="424" width="800" height="176" fill="#A6D8A8"/><path d="M0 424H90L-30 600H0ZM190 424H290L230 600H70ZM390 424H490L530 600H370ZM590 424H690L830 600H690Z" fill="#B7E0B4"/>
<path d="M0 446H800M400 446V600M0 446" stroke="#fff" stroke-width="6" opacity=".9"/><ellipse cx="400" cy="560" rx="170" ry="52" fill="none" stroke="#fff" stroke-width="6" opacity=".9"/>
<path d="M0 392H40V500M40 392L64 412V512" fill="none" stroke="#fff" stroke-width="8" stroke-linejoin="round"/><path d="M800 392H760V500M760 392L736 412V512" fill="none" stroke="#fff" stroke-width="8" stroke-linejoin="round"/>
""", c="#C9C5E6", c2="#8FA9E6", desc="stadion: tribunalar, tomoshabinlar, chiroqlar, yashil maydon; c — tribuna, c2 — to'siq")

place("playground", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CDE7FA"/><stop offset="1" stop-color="#FFF7EC"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="420" cy="100" r="38" fill="#FFEFC0"/>
<g fill="#BFE2C6"><circle cx="20" cy="300" r="70"/><circle cx="290" cy="310" r="50"/><circle cx="360" cy="330" r="40"/><circle cx="500" cy="316" r="48"/><circle cx="780" cy="290" r="76"/></g>
<path d="M0 360H800M0 410H800" stroke="#fff" stroke-width="8"/><path d="M20 440V346M70 440V346M120 440V346M170 440V346M220 440V346M270 440V346M320 440V346M370 440V346M420 440V346M470 440V346M520 440V346M570 440V346M620 440V346M670 440V346M720 440V346M770 440V346" stroke="#fff" stroke-width="12" stroke-linecap="round"/>
<path d="M0 434Q400 414 800 434V600H0Z" fill="#B4DDB2"/><path d="M0 500Q400 440 800 500V600H0Z" fill="#F6DFC4"/>
<path d="M30 516V240M98 516V240" stroke="#8FA9E6" stroke-width="12" stroke-linecap="round"/><path d="M30 490H98M30 448H98M30 406H98M30 364H98M30 322H98" stroke="#8FA9E6" stroke-width="8"/>
<path d="M18 236L64 164L110 236Z" fill="{c}"/><rect x="24" y="282" width="82" height="16" rx="5" fill="#FFD98F"/>
<path d="M100 280Q150 290 176 380Q200 470 262 492H282V516H250Q176 506 146 400Q130 326 100 318Z" fill="{c}"/><path d="M100 280Q150 290 176 380Q200 470 262 492H282" fill="none" stroke="{c+}" stroke-width="9" stroke-linecap="round"/><path d="M196 460V516" stroke="#8FA9E6" stroke-width="9"/>
<g transform="translate(-16 0)"><path d="M556 520L584 212M612 520L584 212M744 520L772 212M800 520L772 212" stroke="{c2}" stroke-width="12" stroke-linecap="round"/><path d="M576 212H790" stroke="{c2-}" stroke-width="13" stroke-linecap="round"/>
<path d="M626 214V434M664 214V434M694 214V420M732 214V420" stroke="#A9A4C6" stroke-width="4"/><path d="M618 436H672M686 422H740" stroke="#F2A08F" stroke-width="12" stroke-linecap="round"/></g>
<circle cx="500" cy="572" r="16" fill="#fff"/><path d="M485 566Q500 576 515 566M500 556V588" fill="none" stroke="#F2A08F" stroke-width="5"/>
""", c="#F4A596", c2="#8CCBB9", desc="bolalar maydonchasi: chapda sirpanchiq, o'ngda arg'imchoq; c — sirpanchiq, c2 — arg'imchoq")

place("camp", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C5CDF3"/><stop offset="1" stop-color="#FFE6D8"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M90 60h.1M250 110h.1M380 50h.1M470 130h.1M700 70h.1M560 60h.1" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M640 84A36 36 0 1 0 662 134A30 30 0 0 1 640 84Z" fill="#FFF3CF"/>
<path d="M0 400L120 250L220 350L370 210L500 350L610 270L800 400V460H0Z" fill="#C6C4E6"/><path d="M370 210L328 249L354 268L374 250L398 268L410 253Z" fill="#fff"/>
<path d="M50 190L96 290H78L124 380H100L150 460H-50L0 380H-24L22 290H4ZM744 200L790 300H772L818 390H794L844 470H644L694 390H670L716 300H698ZM240 300L270 360H258L288 420H270L294 450H186L210 420H192L222 360H210ZM610 310L640 370H628L658 430H640L664 460H556L580 430H562L592 370H580Z" fill="#9CCBB2"/>
<path d="M0 436Q200 410 400 432T800 426V600H0Z" fill="#B3DAB2"/><path d="M0 520Q240 490 460 516T800 508V600H0Z" fill="#A2CFA6"/>
<path d="M10 516L126 300L250 516Z" fill="{c}"/><path d="M126 300L250 516H300L142 300Z" fill="{c-}"/><path d="M84 516L126 360L170 516Z" fill="{c--}"/><path d="M126 360L84 516L64 516ZM126 360L170 516H190Z" fill="{c++}"/><path d="M10 516L-10 530M300 516L322 530M126 300L134 284" stroke="#fff" stroke-width="5" stroke-linecap="round"/>
<path d="M570 470L632 366L700 470Z" fill="{c2}"/><path d="M632 366L700 470H728L642 366Z" fill="{c2-}"/><path d="M612 470L632 398L654 470Z" fill="{c2--}"/>
<ellipse cx="654" cy="546" rx="110" ry="24" fill="#FFE3A6" opacity=".45"/>
<path d="M610 550L696 530M612 530L698 550" stroke="#A97F68" stroke-width="15" stroke-linecap="round"/><path d="M654 446Q700 494 684 526Q654 548 624 526Q614 500 632 486Q636 498 644 498Q640 470 654 446Z" fill="#FFB27A"/><path d="M656 484Q676 508 668 526Q654 536 640 526Q636 510 646 502Q656 500 656 484Z" fill="#FFE59A"/>
<path d="M590 556h.1M622 566h.1M656 570h.1M690 566h.1M720 556h.1" stroke="#CFC7DC" stroke-width="20" stroke-linecap="round"/>
""", c="#F3A98F", c2="#8FB8E0", desc="lager: chapda chodir, o'ngda gulxan, archalar, tog'; c — katta chodir, c2 — kichik chodir")

place("construction", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFE2FA"/><stop offset="1" stop-color="#FFF3E2"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M330 440V330H372V300H420V350H466V290H510V340H560V440Z" fill="#DFDBEF"/>
<path d="M16 450V170M106 450V120M196 450V120M286 450V210" stroke="#C3BCD2" stroke-width="18"/><path d="M0 372H300M0 292H300M0 212H300M90 128H212" stroke="#D9D3E2" stroke-width="18"/><path d="M106 118V84M126 118V94M196 118V84M176 118V94" stroke="#D39F84" stroke-width="5"/>
<path d="M26 382H96V450H26ZM206 302H276V362H206ZM26 222H96V282H26Z" fill="#EFC0AA"/><path d="M26 242H96M26 262H96M60 222V242M44 242V262M78 242V262M60 262V282M26 404H96M26 428H96M60 382V404M44 404V428M78 404V428M60 428V450M206 322H276M206 342H276M240 302V322M224 322V342M258 322V342" stroke="#DDA58D" stroke-width="3"/>
<path d="M676 450V90M716 450V90M676 440L716 400L676 360L716 320L676 280L716 240L676 200L716 160L676 120" fill="none" stroke="{c}" stroke-width="8" stroke-linejoin="round"/><path d="M420 88H800M440 88L460 64H790L800 88M480 88L500 64L520 88L540 64L560 88L580 64L600 88L620 64L640 88L660 64" fill="none" stroke="{c}" stroke-width="7" stroke-linejoin="round"/><path d="M676 64L696 20L716 64M696 22L500 64M696 22L790 64" fill="none" stroke="{c-}" stroke-width="5"/><rect x="718" y="92" width="38" height="42" rx="5" fill="#BFDCF3" stroke="{c-}" stroke-width="6"/><rect x="766" y="84" width="34" height="44" fill="#B0AAC8"/>
<path d="M480 92V180" stroke="#8F8AB0" stroke-width="4"/><path d="M480 180q16 6 4 18q-14 4-12-8" fill="none" stroke="#8F8AB0" stroke-width="6" stroke-linecap="round"/><path d="M430 226H530M480 200L440 222M480 200L520 222" stroke="#D39F84" stroke-width="9"/>
<path d="M0 440Q200 426 400 438T800 434V600H0Z" fill="#EBD5B8"/><path d="M0 530Q240 500 460 526T800 518V600H0Z" fill="#E0C6A4"/>
<path d="M540 474Q590 400 640 430Q680 390 730 440Q780 446 810 480Z" fill="#D2B08E"/>
<path d="M20 520V446M190 520V446M610 536V462M780 536V462" stroke="#B0AAC8" stroke-width="10"/><path d="M4 440H206V476H4ZM594 456H796V492H594Z" fill="#fff"/><path d="M24 440H54L34 476H4ZM84 440H114L94 476H64ZM144 440H174L154 476H124ZM206 440V476H184ZM614 456H644L624 492H594ZM674 456H704L684 492H654ZM734 456H764L744 492H714ZM796 456V492H774Z" fill="#F5A27C"/>
<path d="M232 556L252 494H264L284 556Z" fill="#F5A27C"/><path d="M245 516H271L276 532H240Z" fill="#fff"/><rect x="220" y="554" width="76" height="11" rx="4" fill="#E58D68"/>
""", c="#F6C667", desc="qurilish: chapda bitmagan bino, o'ngda minora kran, to'siqlar; c — kran rangi")

place("cave", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CBE6F6"/><stop offset="1" stop-color="#FFF6DF"/></linearGradient><linearGradient id="bgr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c-}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgr)"/>
<path d="M210 460Q190 330 240 260Q280 180 370 170Q470 150 530 220Q600 290 590 460Z" fill="{c+}"/>
<path d="M250 460Q236 340 280 280Q320 212 390 208Q470 200 510 260Q556 320 546 460Z" fill="url(#bgs)"/>
<path d="M250 420Q330 380 400 404Q480 380 546 410V460H250Z" fill="#B7DDB8"/><circle cx="300" cy="390" r="20" fill="#A3D0A9"/><circle cx="510" cy="394" r="18" fill="#A3D0A9"/>
<path d="M0 0H800V60L770 70L744 190L716 74L670 60L640 130L616 56L560 46L536 100L512 44L440 40L420 78L402 40L330 44L300 120L272 48L220 56L190 160L158 62L110 66L70 230L30 80L0 90Z" fill="{c--}"/>
<path d="M0 90Q50 200 40 300Q80 380 60 480L0 500ZM800 80Q750 190 764 300Q720 390 744 480L800 500Z" fill="{c--}" opacity=".6"/>
<path d="M0 458Q200 440 400 452T800 446V600H0Z" fill="{c+}"/><path d="M0 530Q240 500 460 524T800 516V600H0Z" fill="{c}"/>
<path d="M270 454H530L600 600H200Z" fill="#FFF6DF" opacity=".3"/>
<path d="M30 520L70 370L112 520ZM104 524L132 440L162 524ZM640 520L668 430L698 520ZM688 524L734 360L780 524Z" fill="{c--}"/><path d="M70 370L112 520H84ZM132 440L162 524H142ZM668 430L698 520H678ZM734 360L780 524H750Z" fill="#2B1F5C" opacity=".12"/>
<path d="M170 540L182 496L196 540ZM190 546L210 480L228 546ZM590 550L606 490L622 550ZM612 554L634 512L646 554Z" fill="{c2}"/><path d="M210 480L228 546H212ZM606 490L622 550H608ZM182 496L196 540H184ZM634 512L646 554H634Z" fill="{c2-}"/>
<g fill="{c-}"><ellipse cx="80" cy="566" rx="44" ry="18"/><ellipse cx="730" cy="570" rx="50" ry="20"/></g>
""", c="#ABA2C8", c2="#A8E0E6", desc="g'or ichi: stalaktitlar, kristallar, o'rtada yorug' chiqish; c — tosh, c2 — kristall")

place("cliff", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CADCFA"/><stop offset="1" stop-color="#FFF1E4"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="560" cy="130" r="42" fill="#FFEFC0"/>
<path d="M200 130a22 22 0 0 1 4-44a34 34 0 0 1 64-8a26 26 0 0 1 34 52z" fill="#fff" opacity=".85"/>
<rect y="340" width="800" height="260" fill="#9FD0E8"/><path d="M0 340Q80 300 170 316Q240 310 290 340Z" fill="#C3D9DC"/>
<path d="M330 364H410M460 390H540M560 362H620M600 440H660M640 520H710M660 410H700" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".6"/>
<path d="M716 600L700 520L712 440L690 380L704 300L696 232H800V600Z" fill="{c+}"/><path d="M684 236Q690 206 730 210Q770 196 810 204V250Q770 240 750 256Q730 238 712 254Q696 240 684 236Z" fill="#9CD0A2"/><path d="M704 330L760 322M698 400L770 412M712 470L790 460M760 322L752 270M770 412L790 380" stroke="{c-}" stroke-width="5" stroke-linecap="round" opacity=".45"/>
<path d="M712 600Q700 580 680 590Q660 576 640 592V600Z" fill="#fff" opacity=".8"/>
<path d="M560 456L612 466L650 486L632 530L654 566L644 600H520Z" fill="{c}"/><path d="M632 474L650 486L632 530L654 566L644 600H616L624 560L606 524Z" fill="{c-}"/><path d="M600 500L612 540L598 584" fill="none" stroke="{c-}" stroke-width="5" stroke-linecap="round" opacity=".6"/>
<path d="M0 440Q180 424 360 440Q500 442 628 466Q640 480 616 490Q620 516 594 522Q606 548 580 558Q590 580 566 600H0Z" fill="#B2DCB0"/><path d="M0 520Q200 490 400 514Q500 526 594 522Q606 548 580 558Q590 580 566 600H0Z" fill="#A2D1A5"/>
<path d="M60 446V300M60 380Q30 372 26 340M60 360Q92 350 96 320" fill="none" stroke="#A98268" stroke-width="12" stroke-linecap="round"/><g fill="#8CC7A0"><circle cx="60" cy="280" r="46"/><circle cx="20" cy="318" r="32"/><circle cx="106" cy="304" r="34"/></g>
<path d="M450 190q14-16 26 0q14-16 26 0M610 250q11-13 21 0q11-13 21 0" fill="none" stroke="#8D9AC4" stroke-width="5" stroke-linecap="round"/><path d="M220 480l-6-18M228 480v-24M236 480l6-18M500 566l-5-16M506 566v-20M512 566l5-16" stroke="#6DB689" stroke-width="4" stroke-linecap="round"/>
""", c="#C9AE9E", desc="jarlik: chapdan tekis qoya, o'ng chetida tik jar, pastda dengiz; c — tosh rangi")

place("waterfall-place", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CBE3FA"/><stop offset="1" stop-color="#F3FAF0"/></linearGradient><linearGradient id="bgw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c++}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M0 300Q120 200 240 250Q380 190 540 270V460H0Z" fill="#C6E4CB"/><path d="M0 360Q100 290 220 330Q360 296 540 350V460H0Z" fill="#B0D9B8"/>
<path d="M420 460L430 330L460 300L450 200L490 150L500 96H800V460Z" fill="{c2}"/><path d="M420 460L430 330L460 300L450 200L490 150L500 96H540L530 190L500 250L516 340L490 460ZM720 96H760L742 200L770 280L750 380L764 460H700Z" fill="{c2-}"/>
<path d="M470 100Q500 70 540 84Q560 60 590 84H670Q700 58 730 80Q770 62 800 76V130Q770 116 750 136Q720 120 690 124H560Q530 132 516 116Q490 124 470 100Z" fill="#9CD0A2"/>
<path d="M570 90H672Q690 92 690 120L700 440H550L560 120Q560 92 570 90Z" fill="url(#bgw)"/><path d="M590 110V300M616 130V380M642 108V260M668 140V400M584 340V430M640 300V430" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".65"/>
<path d="M300 440Q420 420 800 426V520H380Q280 500 300 440Z" fill="{c}"/><path d="M400 470H470M440 496H530M740 480H790M560 506H620" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".7"/>
<g fill="#fff" opacity=".85"><circle cx="556" cy="440" r="22"/><circle cx="592" cy="448" r="26"/><circle cx="634" cy="446" r="28"/><circle cx="676" cy="448" r="24"/><circle cx="706" cy="440" r="18"/></g>
<path d="M0 440Q160 410 300 440Q330 500 440 510Q620 530 800 500V600H0Z" fill="#A6D6A8"/><path d="M0 540Q240 520 460 548T800 540V600H0Z" fill="#98CC9E"/>
<g fill="#CFC9DC"><ellipse cx="330" cy="484" rx="34" ry="18"/><ellipse cx="376" cy="502" rx="24" ry="13"/><ellipse cx="750" cy="508" rx="40" ry="20"/><ellipse cx="700" cy="520" rx="24" ry="12"/></g>
<path d="M80 450V360M80 400Q50 390 46 366" fill="none" stroke="#A98268" stroke-width="12" stroke-linecap="round"/><g fill="#8CC7A0"><circle cx="80" cy="320" r="52"/><circle cx="34" cy="350" r="34"/><circle cx="130" cy="346" r="34"/></g>
<path d="M180 520l-6-18M188 520v-24M196 520l6-18M600 574l-6-18M608 574v-24M616 574l6-18" stroke="#6DB689" stroke-width="4" stroke-linecap="round"/>
""", c="#93CDEA", c2="#C6BFD8", desc="sharshara o'ngda qoyadan ko'lga tushadi, chapda qirg'oq; c — suv, c2 — qoya")

place("autumn", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D8DDF6"/><stop offset="1" stop-color="#FFF0DC"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M0 370Q140 300 300 350Q480 300 620 344Q720 320 800 340V600H0Z" fill="#F6DDB8"/>
<g fill="{c+}"><circle cx="250" cy="340" r="36"/><circle cx="300" cy="352" r="26"/><circle cx="540" cy="340" r="34"/></g><g fill="{c2+}"><circle cx="350" cy="346" r="30"/><circle cx="490" cy="352" r="26"/><circle cx="590" cy="346" r="30"/></g>
<path d="M0 430Q200 390 420 420T800 410V600H0Z" fill="#EFCF9E"/><path d="M330 600Q380 520 370 470Q362 430 400 412H412Q392 440 420 470Q470 520 520 600Z" fill="#FBEBD2"/>
<path d="M90 500V270M90 380Q42 360 34 280M90 350Q130 340 140 300M710 490V260M710 370Q664 350 656 270M710 350Q752 336 760 296" fill="none" stroke="#A07C6A" stroke-width="20" stroke-linecap="round"/>
<g fill="{c}"><circle cx="90" cy="190" r="76"/><circle cx="20" cy="250" r="60"/><circle cx="156" cy="252" r="52"/></g><g fill="{c+}"><circle cx="70" cy="160" r="30"/><circle cx="150" cy="236" r="22"/><circle cx="20" cy="236" r="24"/></g>
<g fill="{c2}"><circle cx="710" cy="180" r="74"/><circle cx="646" cy="248" r="50"/><circle cx="780" cy="244" r="60"/></g><g fill="{c2+}"><circle cx="692" cy="150" r="30"/><circle cx="640" cy="236" r="20"/><circle cx="780" cy="226" r="24"/></g>
<path d="M0 510Q100 480 200 506Q180 560 0 566ZM800 500Q700 470 600 498Q620 552 800 560Z" fill="{c}" opacity=".55"/>
<g fill="{c-}" opacity=".75"><path d="M240 180q16-14 28 4q-16 14-28-4zM330 100q16 2 14 20q-18 0-14-20zM460 220q18-8 24 10q-18 10-24-10zM230 460q16-14 28 4q-16 14-28-4zM560 540q16-14 28 4q-16 14-28-4zM120 540q18-8 24 10q-18 10-24-10zM60 516q16-14 28 4q-16 14-28-4z"/></g>
<g fill="{c2-}" opacity=".75"><path d="M530 110q16-14 28 4q-16 14-28-4zM410 60q18-8 24 10q-18 10-24-10zM290 290q18-8 24 10q-18 10-24-10zM560 270q16 2 14 20q-18 0-14-20zM640 520q18-8 24 10q-18 10-24-10zM260 560q18-8 24 10q-18 10-24-10zM720 510q16-14 28 4q-16 14-28-4z"/></g>
""", c="#F0A875", c2="#F3C56E", desc="kuz: sariq va to'q sariq daraxtlar, tushayotgan barglar; c, c2 — barg ranglari")

place("spring", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C6E2FB"/><stop offset="1" stop-color="#FFF4F6"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="430" cy="100" r="40" fill="#FFF0BF"/>
<path d="M270 170a16 16 0 0 1 4-32a24 24 0 0 1 46-4a18 18 0 0 1 22 36z" fill="#fff" opacity=".85"/>
<path d="M0 370Q150 300 320 354Q500 300 640 346Q730 320 800 336V600H0Z" fill="#CFEBC9"/><g fill="{c++}"><circle cx="270" cy="340" r="30"/><circle cx="310" cy="350" r="22"/><circle cx="540" cy="336" r="28"/><circle cx="578" cy="348" r="20"/></g>
<path d="M0 430Q200 390 420 420T800 410V600H0Z" fill="#B7E0AE"/><path d="M0 520Q200 490 420 516T800 506V600H0Z" fill="#A6D7A2"/>
<path d="M90 510Q100 400 84 280M90 390Q42 366 34 280M90 360Q130 344 144 300M714 500Q704 390 716 270M712 380Q664 354 656 270M712 350Q752 336 764 290" fill="none" stroke="#A98A80" stroke-width="18" stroke-linecap="round"/>
<g fill="{c}"><circle cx="86" cy="190" r="74"/><circle cx="20" cy="256" r="54"/><circle cx="154" cy="252" r="52"/><circle cx="716" cy="180" r="74"/><circle cx="650" cy="250" r="52"/><circle cx="784" cy="248" r="54"/></g>
<g fill="{c+}"><circle cx="64" cy="160" r="30"/><circle cx="146" cy="236" r="22"/><circle cx="16" cy="240" r="22"/><circle cx="694" cy="150" r="30"/><circle cx="640" cy="236" r="22"/><circle cx="776" cy="230" r="22"/></g>
<path d="M110 200h.1M90 236h.1M50 210h.1M130 280h.1M30 280h.1M120 150h.1M740 200h.1M710 236h.1M750 150h.1M670 270h.1M770 280h.1M690 200h.1" stroke="#fff" stroke-width="13" stroke-linecap="round" opacity=".85"/>
<g fill="{c-}" opacity=".6"><path d="M220 230q12-10 20 3q-12 10-20-3zM320 270q12-10 20 3q-12 10-20-3zM500 200q12-10 20 3q-12 10-20-3zM570 280q12-10 20 3q-12 10-20-3zM240 420q12-10 20 3q-12 10-20-3zM600 430q12-10 20 3q-12 10-20-3z"/></g>
<path d="M150 560V534M210 584V556M50 560V534M600 566V540M680 584V556M750 556V530" stroke="#6DB689" stroke-width="5" stroke-linecap="round"/>
<path d="M150 530q-14-4-13-20l7 6l6-10l6 10l7-6q1 16-13 20zM680 552q-14-4-13-20l7 6l6-10l6 10l7-6q1 16-13 20z" fill="#F28FA0"/><path d="M210 552q-14-4-13-20l7 6l6-10l6 10l7-6q1 16-13 20zM600 536q-14-4-13-20l7 6l6-10l6 10l7-6q1 16-13 20z" fill="#FFD27F"/><path d="M50 530q-14-4-13-20l7 6l6-10l6 10l7-6q1 16-13 20zM750 526q-14-4-13-20l7 6l6-10l6 10l7-6q1 16-13 20z" fill="#C3B2F2"/>
<path d="M500 140q12-14 23 0q12-14 23 0M350 210q11-13 21 0q11-13 21 0" fill="none" stroke="#8D9AC4" stroke-width="5" stroke-linecap="round"/>
""", c="#F8BFD0", desc="bahor: gullagan daraxtlar, lolalar, qushlar; c — gul rangi")

place("schoolyard", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CBE2FB"/><stop offset="1" stop-color="#FFF5EC"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M60 110a16 16 0 0 1 4-32a24 24 0 0 1 46-4a18 18 0 0 1 22 36z" fill="#fff" opacity=".85"/>
<rect x="60" y="210" width="680" height="226" fill="{c}"/><path d="M48 194H752V216H48Z" fill="{c2}"/><path d="M60 420H740V436H60Z" fill="{c-}"/>
<path d="M310 436V150H490V436Z" fill="{c+}"/><path d="M294 156L400 78L506 156Z" fill="{c2}"/><circle cx="400" cy="190" r="27" fill="#fff" stroke="{c2-}" stroke-width="6"/><path d="M400 190V174M400 190L411 196" stroke="#6E6893" stroke-width="5" stroke-linecap="round"/>
<path d="M88 240H132V296H88ZM156 240H200V296H156ZM224 240H268V296H224ZM88 332H132V388H88ZM156 332H200V388H156ZM224 332H268V388H224ZM532 240H576V296H532ZM600 240H644V296H600ZM668 240H712V296H668ZM532 332H576V388H532ZM600 332H644V388H600ZM668 332H712V388H668Z" fill="#CFE4F8" stroke="#fff" stroke-width="6"/>
<path d="M350 436V312a50 50 0 0 1 100 0V436Z" fill="#fff"/><path d="M360 436V314a40 40 0 0 1 80 0V436Z" fill="{c2+}"/><path d="M400 276V436M360 330H440" stroke="#fff" stroke-width="5"/>
<path d="M32 470V120" stroke="#A9A4C6" stroke-width="8" stroke-linecap="round"/><path d="M36 126Q66 114 90 128T134 126V180Q110 190 86 178T36 182Z" fill="{c3}"/>
<g fill="#A9D8B2"><circle cx="20" cy="416" r="30"/><circle cx="84" cy="424" r="20"/><circle cx="286" cy="426" r="16"/><circle cx="514" cy="426" r="16"/><circle cx="640" cy="424" r="18"/></g>
<rect y="434" width="800" height="166" fill="#E3D6DC"/><rect y="434" width="800" height="12" fill="#B4DDB2"/>
<path d="M800 500H560Q520 540 560 600M0 570H260Q300 570 300 600" fill="none" stroke="#fff" stroke-width="7"/>
<path d="M740 530V250" stroke="#A9A4C6" stroke-width="14" stroke-linecap="round"/><path d="M740 262H700" stroke="#A9A4C6" stroke-width="9"/><rect x="668" y="190" width="20" height="104" rx="4" fill="#fff" stroke="#F2A08F" stroke-width="6"/><path d="M618 272H668" stroke="#F28C72" stroke-width="8" stroke-linecap="round"/><path d="M620 276L630 320H656L666 276M632 276L644 320M654 276L642 320M625 298H661" fill="none" stroke="#fff" stroke-width="4"/>
""", c="#F6DCC2", c2="#D99C8C", c3="#8FA9E6", desc="maktab hovlisi: maktab binosi, soat, bayroq, o'ngda basketbol halqasi; c — bino, c2 — tom, c3 — bayroq")

place("rooftop", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C8CDF5"/><stop offset="1" stop-color="#FFE9DC"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="500" cy="180" r="46" fill="#FFE7B4"/>
<path d="M330 120a20 20 0 0 1 4-40a30 30 0 0 1 58-6a24 24 0 0 1 28 46z" fill="#fff" opacity=".7"/>
<path d="M0 430V300H60V250H130V320H190V230H250V300H300V270H350V340H400V240H414V200H422V240H440V320H500V280H560V340H610V250H670V300H730V230H800V430Z" fill="#D9D3EE"/>
<path d="M0 430V360H90V330H160V380H240V340H320V390H390V350H450V390H530V360H600V390H680V340H760V370H800V430Z" fill="#C5BFE3"/>
<path d="M100 346V400M124 346V400M256 356V400M290 356V400M410 366V400M550 376V400M700 356V400M730 356V400" stroke="#FFF3D6" stroke-width="10" stroke-dasharray="10 12" opacity=".8"/>
<rect y="404" width="800" height="60" fill="{c}"/><rect y="394" width="800" height="18" rx="3" fill="{c+}"/><path d="M0 438H800M100 412V438M260 412V438M420 412V438M580 412V438M740 412V438M180 438V464M340 438V464M500 438V464M660 438V464" stroke="{c-}" stroke-width="3" opacity=".7"/>
<rect y="462" width="800" height="138" fill="#D3CDDD"/><path d="M0 520H800M200 464L160 520M400 464V600M600 464L640 520M80 520L20 600M720 520L780 600" stroke="#BFB7CC" stroke-width="3"/>
<path d="M34 500V300M170 500V300M34 400L170 480M170 400L34 480M34 400H170" stroke="#A98A80" stroke-width="10"/><rect x="20" y="170" width="164" height="136" rx="6" fill="{c2}"/><path d="M52 170V306M86 170V306M120 170V306M152 170V306" stroke="{c2-}" stroke-width="4"/><path d="M20 204H184M20 272H184" stroke="{c2--}" stroke-width="7"/><path d="M8 174L102 104L196 174Z" fill="{c2--}"/><path d="M14 300H190V314H14Z" fill="{c2--}"/>
<rect x="624" y="410" width="156" height="100" rx="8" fill="#F1EEF6"/><rect x="624" y="490" width="156" height="20" rx="6" fill="#CFC8DC"/><circle cx="672" cy="452" r="32" fill="#CFC8DC"/><path d="M672 424V480M644 452H700M652 432L692 472M692 432L652 472" stroke="#A9A4C6" stroke-width="4"/><path d="M722 430H764M722 446H764M722 462H764" stroke="#CFC8DC" stroke-width="6" stroke-linecap="round"/>
<path d="M744 410V230M716 250H772M724 276H764M732 302H756" stroke="#A9A4C6" stroke-width="7" stroke-linecap="round"/>
""", c="#E4B9A8", c2="#CFA58C", desc="bino tomi: chapda suv baki, o'ngda konditsioner va antenna, ortida shahar; c — devor, c2 — bak")

place("battlefield", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFD9F6"/><stop offset="1" stop-color="#FFEEDD"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M340 130a22 22 0 0 1 4-44a34 34 0 0 1 64-8a26 26 0 0 1 34 52z" fill="#fff" opacity=".8"/>
<path d="M0 350L130 260L240 340L380 270L520 345L660 260L800 340V420H0Z" fill="#D3CFE8"/>
<path d="M0 380Q200 340 400 366T800 356V600H0Z" fill="#DCE3B8"/>
<path d="M250 392L280 350L310 392ZM322 386L346 354L370 386Z" fill="{c+}"/><path d="M430 386L456 352L482 386ZM496 392L526 348L556 392Z" fill="{c2+}"/><path d="M280 350V328M346 354V334M456 352V332M526 348V326" stroke="#A98A80" stroke-width="4"/><path d="M280 328L302 335L280 342ZM346 334L364 340L346 346Z" fill="{c}"/><path d="M456 332L438 338L456 344ZM526 326L504 333L526 340Z" fill="{c2}"/>
<path d="M0 440Q200 410 400 430T800 424V600H0Z" fill="#CBD9A0"/><path d="M0 530Q240 500 460 524T800 516V600H0Z" fill="#BCCD93"/>
<path d="M16 340L110 230L204 340L192 470H28Z" fill="{c}"/><path d="M110 230L150 340L146 470H192L204 340Z" fill="{c-}"/><path d="M110 236L76 340L82 470H28L16 340Z" fill="{c+}"/><path d="M10 336H210L200 362Q184 374 170 360Q154 376 138 360Q124 376 110 360Q96 376 80 360Q66 376 50 360Q34 374 20 362Z" fill="#FFF6E8"/><path d="M92 470L110 380L128 470Z" fill="{c--}"/>
<path d="M596 344L690 234L784 344L772 470H608Z" fill="{c2}"/><path d="M690 234L730 344L726 470H772L784 344Z" fill="{c2-}"/><path d="M690 240L656 344L662 470H608L596 344Z" fill="{c2+}"/><path d="M590 340H790L780 366Q764 378 750 364Q734 380 718 364Q704 380 690 364Q676 380 660 364Q646 380 630 364Q614 378 600 366Z" fill="#FFF6E8"/><path d="M672 470L690 384L708 470Z" fill="{c2--}"/>
<path d="M110 234V130M690 238V134M222 520V270M578 520V274" stroke="#A98A80" stroke-width="8" stroke-linecap="round"/><path d="M114 134L184 152L114 176Z" fill="{c}"/><path d="M686 138L616 156L686 180Z" fill="{c2}"/><path d="M226 276H286V352L256 336L226 352Z" fill="{c}"/><path d="M574 280H514V356L544 340L574 356Z" fill="{c2}"/><circle cx="256" cy="306" r="12" fill="#FFF6E8"/><circle cx="544" cy="310" r="12" fill="#FFF6E8"/>
<path d="M20 540L50 480M50 540L20 480M80 544L110 484M110 544L80 484M10 512H124M690 540L720 480M720 540L690 480M750 544L780 484M780 544L750 484M680 512H796" stroke="#B79A84" stroke-width="9" stroke-linecap="round"/>
<path d="M330 572l-6-18M338 572v-24M346 572l6-18M470 560l-6-18M478 560v-24M486 560l6-18" stroke="#9DB277" stroke-width="4" stroke-linecap="round"/>
""", c="#E9A192", c2="#93A9DE", desc="jang maydoni (tinch): ikki lager chodirlari va bayroqlari; c — chap lager, c2 — o'ng lager")

place("samarkand", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9DDFA"/><stop offset="1" stop-color="#FFEFDC"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<circle cx="400" cy="110" r="38" fill="#FFEFC0"/>
<path d="M270 440V336H530V440Z" fill="#F3E0C8"/><path d="M352 440V266H448V440Z" fill="#F6E6D0"/><path d="M364 440V326Q369 296 400 282Q431 296 436 326V440Z" fill="{c+}"/><path d="M378 440V344Q381 320 400 310Q419 320 422 344V440Z" fill="#E3CDB6"/>
<path d="M288 310H344V338H288ZM456 310H512V338H456Z" fill="#F0DCC4"/><path d="M282 312C270 270 298 250 316 228C334 250 362 270 350 312ZM450 312C438 270 466 250 484 228C502 250 530 270 518 312Z" fill="{c+}"/><path d="M316 232V310M302 254Q296 280 302 310M330 254Q336 280 330 310M484 232V310M470 254Q464 280 470 310M498 254Q504 280 498 310" fill="none" stroke="#fff" stroke-width="3" opacity=".6"/>
<path d="M292 440V384q0-14 12-20q12 6 12 20V440ZM322 440V384q0-14 12-20q12 6 12 20V440ZM454 440V384q0-14 12-20q12 6 12 20V440ZM484 440V384q0-14 12-20q12 6 12 20V440Z" fill="#DCE6EE"/>
<path d="M176 206H234V240H176ZM566 206H624V240H566Z" fill="#EFD9BE"/><path d="M168 208C150 160 186 138 205 104C224 138 260 160 242 208ZM558 208C540 160 576 138 595 104C614 138 650 160 632 208Z" fill="{c}"/><path d="M205 108V206M186 140Q176 172 186 206M224 140Q234 172 224 206M595 108V206M576 140Q566 172 576 206M614 140Q624 172 614 206" fill="none" stroke="#fff" stroke-width="4" opacity=".55"/>
<path d="M0 236H270V446H0ZM530 236H800V446H530Z" fill="#F1DCC0"/><path d="M172 440V384q0-14 14-20q14 6 14 20V440ZM210 440V384q0-14 14-20q14 6 14 20V440ZM562 440V384q0-14 14-20q14 6 14 20V440ZM600 440V384q0-14 14-20q14 6 14 20V440ZM172 336V286q0-14 14-20q14 6 14 20V336ZM210 336V286q0-14 14-20q14 6 14 20V336ZM562 336V286q0-14 14-20q14 6 14 20V336ZM600 336V286q0-14 14-20q14 6 14 20V336Z" fill="#D9C7B8"/>
<path d="M40 446V160H160V446ZM640 446V160H760V446Z" fill="#F7E7CF"/><path d="M34 446V154H166V446H154V166H46V446ZM634 446V154H766V446H754V166H646V446Z" fill="{c2}"/>
<path d="M56 446V270Q62 216 100 192Q138 216 144 270V446ZM656 446V270Q662 216 700 192Q738 216 744 270V446Z" fill="{c}"/><path d="M70 446V290Q75 246 100 230Q125 246 130 290V446ZM670 446V290Q675 246 700 230Q725 246 730 290V446Z" fill="#E6CFB4"/><path d="M84 446V370q0-16 16-26q16 10 16 26V446ZM684 446V370q0-16 16-26q16 10 16 26V446Z" fill="#B9987F"/>
<path d="M0 446L4 130H26L30 446ZM246 446L250 130H272L276 446ZM524 446L528 130H550L554 446ZM770 446L774 130H796L800 446Z" fill="#F4E2C9"/><path d="M0 114H30L26 134H4ZM246 114H276L272 134H250ZM524 114H554L550 134H528ZM770 114H800L796 134H774Z" fill="{c2}"/>
<path d="M4 170H26M3 220H27M2 270H28M2 320H28M1 370H29M250 170H272M249 220H273M248 270H274M248 320H274M247 370H275M528 170H550M527 220H551M526 270H552M526 320H552M525 370H553M774 170H796M773 220H797M772 270H798M772 320H798M771 370H799" stroke="{c}" stroke-width="9" opacity=".7"/>
<rect y="440" width="800" height="160" fill="#EBDCCB"/><path d="M0 440H800V450H0Z" fill="#D9C5B0"/><path d="M0 482H800M0 536H800M400 450V600M240 450L130 600M560 450L670 600M90 450L-60 600M710 450L860 600" stroke="#D9C5B0" stroke-width="3"/>
""", c="#6FBFCB", c2="#7F9BDB", desc="Samarqand, Registonga o'xshash maydon: moviy gumbazlar, minoralar, peshtoqlar; c — gumbaz, c2 — koshin")

place("ruins-place", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFDCF8"/><stop offset="1" stop-color="#FFF0E0"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M430 130a22 22 0 0 1 4-44a34 34 0 0 1 64-8a26 26 0 0 1 34 52z" fill="#fff" opacity=".8"/>
<path d="M0 360Q160 290 340 344Q520 290 800 340V600H0Z" fill="#D5E4C4"/>
<path d="M330 400V330H344V400ZM366 400V310H380V400ZM440 400V320H454V400ZM476 400V350H490V400ZM322 306H396V318H322Z" fill="{c+}"/>
<path d="M0 420Q200 380 420 408T800 398V600H0Z" fill="#C3DBAE"/>
<path d="M20 200H62V450H20ZM106 200H148V450H106ZM192 270L206 256L218 274L234 262V450H192Z" fill="{c}"/><path d="M50 200H62V450H50ZM136 200H148V450H136ZM222 270L234 262V450H222Z" fill="{c-}"/><path d="M32 204V450M42 204V450M118 204V450M128 204V450M204 274V450M213 274V450" stroke="{c-}" stroke-width="3" opacity=".6"/>
<path d="M10 184H72V204H10ZM96 184H158V204H96ZM10 446H72V466H10ZM96 446H158V466H96ZM182 446H244V466H182Z" fill="{c+}"/><path d="M-10 140H150L172 160L156 184H-10Z" fill="{c}"/><path d="M-10 140H150L160 150H-10Z" fill="{c+}"/>
<path d="M590 460V270Q596 190 680 182Q712 180 736 196L722 220L738 236Q700 220 676 226Q640 236 640 290V460Z" fill="{c}"/><path d="M590 330H640M590 390H640M592 270H640M612 216L648 246M660 184L668 226" stroke="{c-}" stroke-width="4"/><path d="M746 460V330L764 316L776 334L800 322V460Z" fill="{c}"/><path d="M746 380H800M770 334V380M784 380V430M746 430H800" stroke="{c-}" stroke-width="4"/>
<path d="M0 480Q200 450 420 476T800 466V600H0Z" fill="#B5D4A4"/>
<path d="M60 520H190V562H60Z" fill="{c}"/><path d="M60 532H190M60 548H190" stroke="{c-}" stroke-width="4" opacity=".7"/><ellipse cx="190" cy="541" rx="12" ry="21" fill="{c+}"/><ellipse cx="60" cy="541" rx="12" ry="21" fill="{c-}"/>
<path d="M620 530L640 494L690 488L704 526ZM710 540L722 510L760 508L774 542Z" fill="{c+}"/><path d="M620 530L704 526L700 544H624ZM710 540H774V554H712Z" fill="{c-}"/>
<path d="M596 280Q580 330 600 380Q586 410 604 440M146 160Q160 200 140 230" fill="none" stroke="#8CC092" stroke-width="7" stroke-linecap="round"/><g fill="#8CC092"><circle cx="590" cy="310" r="9"/><circle cx="600" cy="350" r="9"/><circle cx="590" cy="400" r="9"/><circle cx="152" cy="190" r="8"/><circle cx="140" cy="222" r="8"/><circle cx="668" cy="186" r="12"/><circle cx="690" cy="184" r="9"/><circle cx="40" cy="140" r="12"/><circle cx="60" cy="140" r="9"/></g>
<path d="M260 560l-6-18M268 560v-24M276 560l6-18M540 580l-6-18M548 580v-24M556 580l6-18" stroke="#7DB689" stroke-width="4" stroke-linecap="round"/>
""", c="#DDCBBE", desc="qadimiy xarobalar: chapda ustunlar, o'ngda singan ravoq, toshlar; c — tosh rangi")

place("crossroads", """
<defs><linearGradient id="bgs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CBE2FB"/><stop offset="1" stop-color="#FFF4E8"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bgs)"/>
<path d="M300 130a22 22 0 0 1 4-44a34 34 0 0 1 64-8a26 26 0 0 1 34 52z" fill="#fff" opacity=".85"/>
<path d="M0 340Q200 270 400 326Q600 270 800 330V600H0Z" fill="#C6E4C6"/><path d="M0 370Q200 336 400 344T800 364V600H0Z" fill="#B0DAB0"/>
<path d="M386 344H414L488 436Q492 442 502 442H800V524H600Q590 524 594 534L640 600H160L206 534Q210 524 200 524H0V442H298Q308 442 312 436Z" fill="{c}"/>
<path d="M386 344L312 436Q308 442 298 442H0M414 344L488 436Q492 442 502 442H800M0 524H200Q210 524 206 534L160 600M800 524H600Q590 524 594 534L640 600" fill="none" stroke="#F7F4FB" stroke-width="7"/>
<path d="M398 352H402L403 368H397ZM396 382H404L406 404H394Z" fill="#FFF6D9"/><path d="M20 483H230M550 483H800" stroke="#FFF6D9" stroke-width="7" stroke-dasharray="46 30"/>
<path d="M326 420H342L334 438H316ZM358 420H374L370 438H352ZM392 420H408V438H392ZM426 420H442L448 438H430ZM458 420H474L484 438H466ZM232 544H262L244 580H210ZM296 544H326L314 580H280ZM360 544H386L382 580H350ZM414 544H440L450 580H418ZM474 544H504L520 580H486ZM538 544H568L590 580H556Z" fill="#F7F4FB"/>
<path d="M120 432V150" stroke="#A98268" stroke-width="14" stroke-linecap="round"/><path d="M60 170H186L210 192L186 214H60Z" fill="{c2}"/><path d="M180 230H56L32 252L56 274H180Z" fill="{c3}"/><path d="M84 192H166M76 252H158" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".85"/>
<path d="M690 432V270" stroke="#8F8AB0" stroke-width="12"/><rect x="664" y="150" width="52" height="132" rx="14" fill="#8480A8"/><circle cx="690" cy="176" r="15" fill="#F28C8C"/><circle cx="690" cy="216" r="15" fill="#FFD98F"/><circle cx="690" cy="256" r="15" fill="#8FD3A4"/>
<g fill="#8CC7A0"><circle cx="30" cy="350" r="40"/><circle cx="240" cy="350" r="26"/><circle cx="272" cy="360" r="18"/><circle cx="556" cy="350" r="24"/><circle cx="776" cy="340" r="44"/></g><path d="M30 366V426M776 360V424" stroke="#A98268" stroke-width="9"/>
<path d="M40 576l-6-18M48 576v-24M56 576l6-18M740 580l-6-18M748 580v-24M756 580l6-18" stroke="#6DB689" stroke-width="4" stroke-linecap="round"/>
""", c="#BDBAD0", c2="#F2A890", c3="#8FB9E6", desc="chorraha: kesishgan yo'llar, chapda ko'rsatkich, o'ngda svetofor; c — yo'l, c2, c3 — taxtalar")
