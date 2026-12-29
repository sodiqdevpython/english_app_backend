"""Ichimliklar, idish-tovoq, oshxona jihozlari va idishlar."""
from ..core import prop

# --- ichimliklar -----------------------------------------------------------------------------------------------

prop("glass-water", 46, 70, """
<path d="M-22 -66H22L17 -6C17 -2 14 0 10 0H-10C-14 0 -17 -2 -17 -6Z" fill="{c2}" opacity=".75"/>
<path d="M-20 -46H20L16 -9C16 -6 14 -4 11 -4H-11C-14 -4 -16 -6 -16 -9Z" fill="{c}"/>
<path d="M9 -46H20L16 -9C16 -6 14 -4 11 -4H3C8 -14 10 -30 9 -46Z" fill="{c-}" opacity=".7"/>
<ellipse cx="0" cy="-46" rx="20" ry="4" fill="{c+}"/>
<ellipse cx="0" cy="-66" rx="22" ry="4" fill="{c2++}"/>
<path d="M-14 -56L-11 -16" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".8"/>
""", hold=(0, -34), c="#7DBDF0", c2="#BCD6EE", desc="bir stakan suv; c — ichimlik rangi")

prop("glass-empty", 46, 70, """
<path d="M-22 -66H22L17 -6C17 -2 14 0 10 0H-10C-14 0 -17 -2 -17 -6Z" fill="{c}" opacity=".7"/>
<path d="M10 -66H22L17 -6C17 -2 14 0 10 0H3C9 -14 11 -44 10 -66Z" fill="{c-}" opacity=".5"/>
<path d="M-17 -8H17L17 -5C17 -2 14 0 10 0H-10C-14 0 -17 -2 -17 -5Z" fill="{c-}"/>
<ellipse cx="0" cy="-8" rx="17" ry="3" fill="{c+}"/>
<ellipse cx="0" cy="-66" rx="22" ry="4" fill="{c++}"/>
<path d="M-14 -56L-11 -18" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".9"/>
""", hold=(0, -34), c="#BCD6EE", desc="bo'sh stakan")

prop("glass-half", 46, 70, """
<path d="M-22 -66H22L17 -6C17 -2 14 0 10 0H-10C-14 0 -17 -2 -17 -6Z" fill="{c2}" opacity=".75"/>
<path d="M-18 -31H18L16 -9C16 -6 14 -4 11 -4H-11C-14 -4 -16 -6 -16 -9Z" fill="{c}"/>
<path d="M9 -31H18L16 -9C16 -6 14 -4 11 -4H3C7 -10 9 -20 9 -31Z" fill="{c-}" opacity=".7"/>
<ellipse cx="0" cy="-31" rx="18" ry="4" fill="{c+}"/>
<ellipse cx="0" cy="-66" rx="22" ry="4" fill="{c2++}"/>
<path d="M-14 -56L-11 -16" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".8"/>
""", hold=(0, -34), c="#7DBDF0", c2="#BCD6EE", desc="yarim stakan suv")

prop("juice", 68, 98, """
<path d="M0 -14L13 -88L25 -94" stroke="{c3}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
<path d="M-21 -66H23L18 -6C18 -2 15 0 11 0H-9C-13 0 -16 -2 -16 -6Z" fill="{c2}" opacity=".7"/>
<path d="M-19 -52H21L17 -9C17 -6 15 -4 12 -4H-10C-13 -4 -15 -6 -15 -9Z" fill="{c}"/>
<path d="M10 -52H21L17 -9C17 -6 15 -4 12 -4H4C9 -16 11 -34 10 -52Z" fill="{c-}"/>
<ellipse cx="1" cy="-52" rx="20" ry="4" fill="{c+}"/>
<path d="M-13 -40L-10 -16" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".6"/>
<circle cx="-19" cy="-68" r="15" fill="{c}"/><circle cx="-19" cy="-68" r="12" fill="{c++}"/>
<circle cx="-19" cy="-68" r="10" fill="{c+}"/>
<path d="M-29 -68H-9M-24 -77L-14 -59M-14 -77L-24 -59" stroke="{c++}" stroke-width="2"/>
""", hold=(1, -30), c="orange", c2="#BCD6EE", c3="coral", desc="sharbat; c — meva rangi")

prop("milk-carton", 64, 106, """
<path d="M-31 -72H9V0H-27C-29 0 -31 -2 -31 -4Z" fill="{c}"/>
<path d="M9 -72H31V-4C31 -2 29 0 27 0H9Z" fill="{c-}"/>
<path d="M-31 -34C-20 -44 -8 -24 9 -34V0H-27C-29 0 -31 -2 -31 -4Z" fill="{c2}"/>
<path d="M9 -34C17 -39 24 -30 31 -35V-4C31 -2 29 0 27 0H9Z" fill="{c2-}"/>
<path d="M-31 -72L-22 -94H18L9 -72Z" fill="{c2}"/><path d="M9 -72L18 -94L31 -72Z" fill="{c2-}"/>
<rect x="-23" y="-106" width="42" height="14" rx="3" fill="{c2+}"/>
<path d="M-11 -66C-6 -58 -2 -54 -2 -49C-2 -44 -6 -41 -11 -41C-16 -41 -20 -44 -20 -49C-20 -54 -16 -58 -11 -66Z" fill="{c2+}"/>
<rect x="-27" y="-66" width="4" height="24" rx="2" fill="{c2++}" opacity=".6"/>
""", c="white", c2="blue", desc="sut qutisi")

prop("milk-bottle", 48, 108, """
<path d="M-11 -98H11V-88C11 -76 23 -72 23 -56V-8C23 -3 20 0 15 0H-15C-20 0 -23 -3 -23 -8V-56C-23 -72 -11 -76 -11 -88Z" fill="{c3}"/>
<path d="M-11 -79C-6 -82 6 -82 11 -79C15 -73 20 -68 20 -56V-9C20 -5 18 -3 14 -3H-14C-18 -3 -20 -5 -20 -9V-56C-20 -68 -15 -73 -11 -79Z" fill="{c}"/>
<path d="M8 -81C14 -74 20 -68 20 -56V-9C20 -5 18 -3 14 -3H5C12 -14 13 -56 8 -81Z" fill="{c-}"/>
<rect x="-13" y="-108" width="26" height="13" rx="4" fill="{c2}"/><rect x="4" y="-108" width="9" height="13" rx="4" fill="{c2-}"/>
<path d="M-14 -54V-22" stroke="{c3+}" stroke-width="4" stroke-linecap="round"/>
""", hold=(0, -50), c="white", c2="blue", c3="#A9CBE8", desc="shisha idishda sut")

prop("water-bottle", 40, 114, """
<path d="M-8 -98H8C8 -86 19 -84 19 -70V-50C19 -45 16 -43 16 -39C16 -35 19 -33 19 -28V-7C19 -2 16 0 12 0H-12C-16 0 -19 -2 -19 -7V-28C-19 -33 -16 -35 -16 -39C-16 -43 -19 -45 -19 -50V-70C-19 -84 -8 -86 -8 -98Z" fill="{c}"/>
<path d="M4 -92C6 -86 19 -84 19 -70V-50C19 -45 16 -43 16 -39C16 -35 19 -33 19 -28V-7C19 -2 16 0 12 0H4C12 -20 12 -70 4 -92Z" fill="{c-}"/>
<rect x="-10" y="-114" width="20" height="17" rx="4" fill="{c2}"/><rect x="3" y="-114" width="7" height="17" rx="3" fill="{c2-}"/>
<rect x="-19" y="-70" width="38" height="24" fill="{c2}"/><path d="M-19 -52L-8 -64L0 -55L7 -61L19 -50V-46H-19Z" fill="{c2++}"/>
<path d="M-12 -28V-10M-12 -84V-76" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".8"/>
<path d="M-15 -14H15M-15 -22H15" stroke="{c+}" stroke-width="2" opacity=".6"/>
""", hold=(0, -40), c="#8CCBF3", c2="blue", desc="suv bakalashkasi")

prop("soda-can", 46, 80, """
<path d="M-22 -66L-16 -75H16L22 -66V-9L16 0H-16L-22 -9Z" fill="#B9BED3"/>
<rect x="-22" y="-67" width="44" height="58" fill="{c}"/>
<path d="M-22 -30C-8 -14 4 -54 22 -48V-36C8 -40 -6 -6 -22 -18Z" fill="{c2}"/>
<rect x="11" y="-67" width="11" height="58" fill="{c--}" opacity=".35"/>
<ellipse cx="0" cy="-75" rx="16" ry="4" fill="#E3E6F0"/><ellipse cx="2" cy="-76" rx="6" ry="2" fill="#A3A8C0"/>
<path d="M-15 -60V-38" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".55"/>
<circle cx="8" cy="-58" r="2" fill="{c+}"/><circle cx="2" cy="-52" r="3" fill="{c+}"/>
""", c="red", c2="white", desc="gazli ichimlik bankasi")

prop("wine-glass", 50, 106, """
<ellipse cx="0" cy="-4" rx="18" ry="4" fill="{c2}"/><ellipse cx="0" cy="-5" rx="12" ry="2" fill="{c2+}"/>
<path d="M-2 -52H2L3 -6H-3Z" fill="{c2-}"/>
<path d="M-20 -102C-27 -74 -20 -50 0 -48C20 -50 27 -74 20 -102Z" fill="{c2}" opacity=".7"/>
<path d="M-22 -80C-22 -62 -14 -52 0 -51C14 -52 22 -62 22 -80Z" fill="{c}"/>
<path d="M10 -80H22C22 -62 14 -52 0 -51C8 -58 11 -68 10 -80Z" fill="{c-}"/>
<ellipse cx="0" cy="-80" rx="22" ry="4" fill="{c+}"/>
<ellipse cx="0" cy="-102" rx="20" ry="4" fill="{c2++}"/>
<path d="M-15 -94C-17 -84 -17 -76 -14 -68" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity=".7" fill="none"/>
""", hold=(0, -28), c="#A93B57", c2="#B7CFE8", desc="qadah; c — ichimlik")

prop("teapot", 124, 88, """
<path d="M34 -58C62 -68 64 -18 30 -20" stroke="{c-}" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M-30 -20C-50 -22 -44 -52 -61 -62L-50 -70C-38 -64 -40 -52 -28 -50Z" fill="{c-}"/>
<rect x="-20" y="-8" width="40" height="8" rx="3" fill="{c--}"/>
<path d="M-40 -38C-40 -60 -22 -70 0 -70C22 -70 40 -60 40 -38C40 -16 26 -5 14 -5H-14C-26 -5 -40 -16 -40 -38Z" fill="{c}"/>
<path d="M12 -69C28 -66 40 -56 40 -38C40 -16 26 -5 14 -5H4C24 -18 28 -48 12 -69Z" fill="{c-}"/>
<path d="M-21 -67C-18 -78 18 -78 21 -67C10 -63 -10 -63 -21 -67Z" fill="{c2}"/><circle cx="0" cy="-81" r="6" fill="{c}"/>
<circle cx="-4" cy="-37" r="17" fill="{c2}"/>
<path d="M-4 -52C2 -46 2 -40 -4 -37C-10 -40 -10 -46 -4 -52ZM-19 -37C-13 -43 -7 -43 -4 -37C-7 -31 -13 -31 -19 -37ZM11 -37C5 -43 -1 -43 -4 -37C-1 -31 5 -31 11 -37ZM-4 -22C-10 -28 -10 -34 -4 -37C2 -34 2 -28 -4 -22Z" fill="{c}"/>
<path d="M-32 -48C-30 -54 -27 -57 -24 -59" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".7" fill="none"/>
""", hold=(54, -42), c="blue", c2="white", desc="choynak (naqshli)")

prop("tea-bowl", 64, 40, """
<rect x="-13" y="-6" width="26" height="6" rx="2" fill="{c--}"/>
<path d="M-32 -35C-30 -14 -18 -4 -9 -4H9C18 -4 30 -14 32 -35Z" fill="{c}"/>
<path d="M-31 -30C-30 -24 -28 -20 -25 -16C-10 -12 10 -12 25 -16C28 -20 30 -24 31 -30Z" fill="{c3}"/>
<path d="M-18 -29C-13 -25 -13 -20 -18 -15C-23 -20 -23 -25 -18 -29ZM0 -28C5 -24 5 -18 0 -13C-5 -18 -5 -24 0 -28ZM18 -29C23 -25 23 -20 18 -15C13 -20 13 -25 18 -29Z" fill="{c}"/>
<path d="M18 -35H32C30 -14 18 -4 9 -4H2C14 -12 18 -24 18 -35Z" fill="{c--}" opacity=".3"/>
<ellipse cx="0" cy="-35" rx="32" ry="5" fill="{c3}"/><ellipse cx="0" cy="-34" rx="27" ry="3" fill="{c2}"/>
""", c="blue", c2="#C9803C", c3="white", desc="piyola; c2 — choy rangi")

prop("coffee-pot", 104, 104, """
<path d="M22 -78C56 -86 54 -24 30 -24" stroke="{c2}" stroke-width="9" fill="none" stroke-linecap="round"/>
<path d="M-26 -80H24L37 -20C39 -7 33 0 23 0H-23C-33 0 -39 -7 -37 -20Z" fill="#BCD6EE" opacity=".8"/>
<path d="M-31 -50H31L35 -20C37 -8 31 -4 22 -4H-22C-31 -4 -37 -8 -35 -20Z" fill="{c}"/>
<path d="M16 -50H31L35 -20C37 -8 31 -4 22 -4H8C18 -16 20 -34 16 -50Z" fill="{c-}"/>
<ellipse cx="0" cy="-50" rx="31" ry="4" fill="{c+}"/>
<path d="M-28 -88L-40 -92L-28 -74H26V-88Z" fill="{c2}"/><path d="M-24 -88C-20 -98 18 -98 22 -88Z" fill="{c2+}"/>
<rect x="-7" y="-104" width="12" height="9" rx="4" fill="{c2}"/>
<path d="M-24 -64L-30 -26" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".55"/>
""", hold=(45, -54), c="#7B4A32", c2="charcoal", desc="qahva choynagi (shisha)")

prop("thermos", 62, 120, """
<path d="M18 -74H22C32 -74 32 -30 22 -30H18" stroke="{c--}" stroke-width="6" fill="none"/>
<rect x="-23" y="-88" width="46" height="88" rx="8" fill="{c}"/>
<path d="M8 -88H15C20 -88 23 -85 23 -80V-8C23 -3 20 0 15 0H8Z" fill="{c-}"/>
<rect x="-23" y="-92" width="46" height="8" rx="3" fill="#B9BED3"/><rect x="-23" y="-14" width="46" height="6" fill="#B9BED3"/>
<path d="M-18 -92V-113C-18 -118 -15 -120 -10 -120H10C15 -120 18 -118 18 -113V-92Z" fill="{c2}"/>
<path d="M7 -120H10C15 -120 18 -118 18 -113V-92H7Z" fill="{c2-}"/>
<rect x="-16" y="-78" width="6" height="52" rx="3" fill="{c++}" opacity=".7"/>
""", hold=(26, -52), c="teal", c2="cream", desc="termos")

prop("jug", 100, 100, """
<path d="M22 -80C56 -88 52 -30 30 -32" stroke="{c-}" stroke-width="9" fill="none" stroke-linecap="round"/>
<path d="M-24 -90C-20 -74 -24 -66 -31 -54C-42 -32 -34 0 -16 0H14C32 0 40 -32 29 -54C23 -66 20 -74 24 -92Z" fill="{c}"/>
<path d="M8 -90L24 -92C20 -74 23 -66 29 -54C40 -32 32 0 14 0H4C22 -18 20 -48 12 -62C7 -72 7 -82 8 -90Z" fill="{c-}"/>
<path d="M-41 -98C-30 -96 22 -100 25 -91C24 -83 -20 -80 -24 -84C-27 -88 -34 -92 -41 -98Z" fill="{c+}"/>
<path d="M-28 -93C-14 -95 16 -95 19 -91C16 -87 -16 -85 -20 -87Z" fill="{c--}"/>
<path d="M-35 -40C-20 -34 16 -34 34 -40C35 -34 35 -28 34 -24C16 -18 -20 -18 -35 -24C-36 -28 -36 -34 -35 -40Z" fill="{c2}"/>
<path d="M-22 -58C-26 -52 -28 -48 -28 -46" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
""", hold=(44, -58), c="coral", c2="cream", desc="ko'za, grafin")

prop("mug-steam", 72, 100, """
<path d="M-14 -62C-22 -72 -6 -78 -14 -90M4 -62C-4 -74 12 -82 4 -96M20 -62C13 -72 27 -76 21 -88" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" fill="none" opacity=".9"/>
<path d="M24 -44C42 -48 42 -16 22 -18" stroke="{c-}" stroke-width="8" fill="none"/>
<path d="M-30 -52H26V-10C26 -3 22 0 16 0H-20C-26 0 -30 -3 -30 -10Z" fill="{c}"/>
<path d="M12 -52H26V-10C26 -3 22 0 16 0H4C12 -12 14 -32 12 -52Z" fill="{c-}"/>
<ellipse cx="-2" cy="-52" rx="28" ry="6" fill="{c+}"/><ellipse cx="-2" cy="-52" rx="23" ry="4" fill="{c2}"/>
<path d="M-10 -18C-20 -26 -16 -34 -10 -30C-4 -34 0 -26 -10 -18Z" fill="{c++}"/>
<rect x="-26" y="-40" width="5" height="22" rx="2" fill="{c++}" opacity=".7"/>
""", hold=(30, -31), c="coral", c2="#8A5639", desc="bug'i chiqib turgan issiq ichimlik")

prop("takeaway-cup", 48, 88, """
<path d="M-20 -72H20L15 -5C15 -2 13 0 10 0H-10C-13 0 -15 -2 -15 -5Z" fill="{c}"/>
<path d="M8 -72H20L15 -5C15 -2 13 0 10 0H4C8 -20 9 -50 8 -72Z" fill="{c-}"/>
<path d="M-19 -54H19L17 -24H-17Z" fill="{c2}"/><path d="M8 -54H19L17 -24H6Z" fill="{c2-}"/>
<path d="M-6 -44C-1 -48 6 -42 2 -36C-2 -32 -8 -36 -6 -44Z" fill="{c2++}"/>
<rect x="-23" y="-77" width="46" height="8" rx="4" fill="{c3}"/><path d="M-19 -76L-16 -87H16L19 -76Z" fill="{c3}"/>
<path d="M7 -87H16L19 -77H23V-73C23 -70 21 -69 19 -69H8Z" fill="{c3-}"/>
""", c="ivory", c2="brown", c3="charcoal", desc="qog'oz stakanda qahva")

prop("ice-cube", 56, 52, """
<path d="M-26 -38L2 -30V-3C2 0 0 0 -3 -1L-23 -7C-25 -8 -26 -9 -26 -12Z" fill="{c}"/>
<path d="M2 -30L27 -40V-14C27 -11 26 -10 24 -9L6 -1C3 0 2 0 2 -3Z" fill="{c-}"/>
<path d="M-24 -40C-26 -39 -26 -37 -23 -36L0 -29C2 -29 3 -29 5 -30L25 -38C28 -39 28 -41 25 -42L4 -50C2 -51 0 -51 -2 -50Z" fill="{c++}"/>
<path d="M-19 -30V-16M-13 -28V-22" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".9"/>
<path d="M10 -12L20 -26" stroke="{c+}" stroke-width="3" stroke-linecap="round"/>
<ellipse cx="3" cy="-41" rx="9" ry="3" fill="#FFFFFF" opacity=".7"/>
""", c="#8FD0F2", desc="muz bo'lagi")

prop("spilled-glass", 170, 48, """
<path d="M-82 -7C-84 -14 -60 -15 -46 -13C-30 -18 6 -16 14 -12C24 -10 20 -2 4 -2C-10 2 -34 0 -46 -2C-62 2 -80 0 -82 -7Z" fill="{c}"/>
<path d="M-60 -8C-46 -12 -20 -11 -10 -9" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M10 -46L72 -40C78 -39 80 -36 80 -32V-14C80 -10 78 -7 72 -6L10 0Z" fill="{c2}" opacity=".8"/>
<path d="M10 -18L74 -16V-6L10 0Z" fill="{c}"/>
<path d="M68 -41L72 -40C78 -39 80 -36 80 -32V-14C80 -10 78 -7 72 -6L68 -6Z" fill="{c2-}"/>
<ellipse cx="10" cy="-23" rx="6" ry="23" fill="{c2++}"/><path d="M6 -8C8 -14 12 -14 15 -14C14 -4 12 0 10 0C8 0 7 -4 6 -8Z" fill="{c}"/>
<path d="M22 -38L58 -34" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".9"/>
<ellipse cx="-70" cy="-22" rx="4" ry="3" fill="{c}"/>
""", hold=(44, -23), c="#7DBDF0", c2="#B4D0EA", desc="ag'darilgan stakan, to'kilgan suv")

prop("straw", 36, 104, """
<path d="M-12 -5V-72" stroke="{c}" stroke-width="10" fill="none"/><path d="M-12 -80L10 -98" stroke="{c}" stroke-width="10" fill="none"/>
<path d="M-17 -8L-7 -15V-7L-17 0ZM-17 -26L-7 -33V-25L-17 -18ZM-17 -44L-7 -51V-43L-17 -36ZM-17 -62L-7 -69V-61L-17 -54Z" fill="{c2}"/>
<path d="M-5 -86L1 -91M8 -96L14 -101" stroke="{c2}" stroke-width="10"/>
<path d="M-10 -5V-70" stroke="{c--}" stroke-width="4" opacity=".2"/>
<path d="M-18 -71L-6 -71M-18 -76L-5 -75M-16 -82L-5 -78" stroke="{c-}" stroke-width="4" stroke-linecap="round"/>
""", hold=(-12, -40), c="white", c2="coral", desc="ichimlik naychasi")

# --- idish-tovoq va anjomlar ------------------------------------------------------------------------------------

prop("plate", 108, 38, """
<path d="M-54 -24C-52 -10 -28 0 0 0C28 0 52 -10 54 -24Z" fill="{c--}"/>
<ellipse cx="0" cy="-23" rx="54" ry="15" fill="{c}"/>
<ellipse cx="0" cy="-23" rx="48" ry="12" fill="none" stroke="{c2}" stroke-width="2"/>
<ellipse cx="0" cy="-22" rx="35" ry="8" fill="{c-}"/><ellipse cx="0" cy="-20" rx="32" ry="6" fill="{c+}"/>
""", hold=(48, -20), c="white", c2="periwinkle", desc="bo'sh likopcha, ustiga ovqat qo'yiladi (y=-20)")

prop("place-setting", 172, 104, """
<ellipse cx="0" cy="-49" rx="50" ry="49" fill="{c--}" opacity=".45"/><circle cx="0" cy="-53" r="50" fill="{c}"/>
<circle cx="0" cy="-53" r="45" fill="none" stroke="{c2}" stroke-width="3"/>
<circle cx="0" cy="-53" r="33" fill="{c-}"/><circle cx="1" cy="-51" r="31" fill="{c+}"/>
<path d="M-83 -98h4v24h3v-24h4v24h3v-24h4V-68C-65 -58 -69 -56 -70 -50L-69 -8C-69 -2 -79 -2 -79 -8L-78 -50C-79 -56 -83 -58 -83 -68Z" fill="{c3}"/>
<path d="M68 -48V-98C78 -98 84 -76 80 -48Z" fill="{c3}"/><path d="M69 -50H79L80 -8C80 -2 69 -2 69 -8Z" fill="{c3-}"/>
""", c="white", c2="periwinkle", c3="#A9AFC8", desc="tepadan ko'rinish: likopcha, vilka, pichoq")

prop("bowl", 92, 50, """
<rect x="-18" y="-7" width="36" height="7" rx="3" fill="{c--}"/>
<path d="M-46 -41C-44 -16 -26 -4 -14 -4H14C26 -4 44 -16 46 -41Z" fill="{c}"/>
<path d="M-44 -30C-43 -25 -41 -21 -38 -18C-16 -12 16 -12 38 -18C41 -21 43 -25 44 -30C18 -22 -18 -22 -44 -30Z" fill="{c2}"/>
<path d="M28 -41H46C44 -16 26 -4 14 -4H4C20 -12 28 -24 28 -41Z" fill="{c--}" opacity=".4"/>
<ellipse cx="0" cy="-41" rx="46" ry="9" fill="{c+}"/><ellipse cx="0" cy="-40" rx="40" ry="7" fill="{c-}"/>
<path d="M-36 -38C-22 -34 22 -34 36 -38C24 -32 -24 -32 -36 -38Z" fill="{c+}" opacity=".8"/>
""", hold=(40, -28), c="mint", c2="cream", desc="kosa, bo'sh")

prop("fork", 22, 94, """
<path d="M-10 -92C-10 -95 -6 -95 -6 -92V-70H-4V-92C-4 -95 0 -95 0 -92V-70H2V-92C2 -95 6 -95 6 -92V-70H7V-92C7 -95 11 -95 11 -92V-64C11 -54 5 -52 4 -44L6 -6C6 0 -5 0 -5 -6L-3 -44C-4 -52 -10 -54 -10 -64Z" fill="{c}"/>
<path d="M7 -92C7 -95 11 -95 11 -92V-64C11 -54 5 -52 4 -44L6 -6C6 -2 3 -1 1 -1C3 -20 1 -36 1 -46C2 -54 7 -56 7 -66Z" fill="{c-}"/>
<path d="M-1 -30V-8" stroke="{c++}" stroke-width="3" stroke-linecap="round"/>
""", hold=(0, -20), c="#A9AFC8", desc="vilka, tishlari yuqorida")

prop("knife", 20, 100, """
<path d="M-7 -40V-96C-7 -99 -4 -100 -2 -98C8 -86 9 -62 8 -40Z" fill="{c}"/>
<path d="M4 -88C8 -76 9 -60 8 -40H2C5 -58 6 -74 4 -88Z" fill="{c++}"/>
<path d="M-8 -41H8L9 -7C9 -2 6 0 2 0H-2C-6 0 -8 -2 -8 -7Z" fill="{c2}"/>
<path d="M2 -41H8L9 -7C9 -2 6 0 2 0Z" fill="{c2-}"/><rect x="-9" y="-44" width="18" height="6" rx="2" fill="{c-}"/>
<circle cx="0" cy="-29" r="2" fill="{c2++}"/><circle cx="0" cy="-13" r="2" fill="{c2++}"/>
""", hold=(0, -20), c="#A9AFC8", c2="charcoal", desc="oshxona pichog'i, tig'i yuqorida")

prop("spoon", 28, 94, """
<path d="M-3 -58H3L6 -6C6 0 -6 0 -6 -6Z" fill="{c}"/><path d="M1 -58H3L6 -6C6 -2 3 -1 1 -1Z" fill="{c-}"/>
<path d="M0 -94C9 -94 14 -84 14 -73C14 -62 7 -54 0 -54C-7 -54 -14 -62 -14 -73C-14 -84 -9 -94 0 -94Z" fill="{c}"/>
<path d="M1 -90C8 -90 11 -82 11 -73C11 -64 6 -58 1 -58C-5 -58 -9 -64 -9 -73C-9 -82 -6 -90 1 -90Z" fill="{c-}"/>
<path d="M-4 -80C-5 -74 -5 -70 -3 -66" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", hold=(0, -20), c="#A9AFC8", desc="qoshiq, kosachasi yuqorida")

prop("pan", 168, 52, """
<path d="M28 -34L38 -42L76 -52C84 -53 86 -43 79 -40L38 -28Z" fill="{c2}"/>
<path d="M36 -31L82 -45C82 -43 81 -41 79 -40L38 -28Z" fill="{c2-}"/>
<path d="M-84 -34C-82 -10 -64 0 -46 0H-2C18 0 36 -10 38 -34Z" fill="{c}"/>
<path d="M16 -34H38C36 -10 18 0 -2 0H-12C6 -8 14 -20 16 -34Z" fill="{c-}"/>
<ellipse cx="-23" cy="-34" rx="61" ry="13" fill="{c+}"/><ellipse cx="-23" cy="-33" rx="54" ry="10" fill="{c-}"/>
<ellipse cx="-23" cy="-31" rx="46" ry="7" fill="{c}"/>
<path d="M-70 -20C-66 -12 -60 -8 -54 -6" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", hold=(66, -44), c="charcoal", c2="brown", desc="tova, dastasi o'ngda; ichi y=-31, x=-23")

prop("pot", 120, 88, """
<rect x="-60" y="-52" width="120" height="12" rx="6" fill="{c--}"/>
<path d="M-45 -60H45V-14C45 -5 39 0 30 0H-30C-39 0 -45 -5 -45 -14Z" fill="{c}"/>
<path d="M24 -60H45V-14C45 -5 39 0 30 0H12C22 -14 26 -38 24 -60Z" fill="{c-}"/>
<path d="M-44 -62C-42 -74 -22 -78 0 -78C22 -78 42 -74 44 -62Z" fill="{c2}"/>
<path d="M14 -78C30 -76 42 -72 44 -62H22C22 -68 20 -74 14 -78Z" fill="{c2-}"/>
<rect x="-49" y="-65" width="98" height="8" rx="4" fill="{c2+}"/>
<rect x="-3" y="-82" width="6" height="6" fill="{c--}"/><rect x="-12" y="-88" width="24" height="8" rx="4" fill="{c--}"/>
<rect x="-37" y="-48" width="7" height="32" rx="3" fill="{c++}" opacity=".6"/>
""", c="coral", c2="#B9BED3", desc="qopqoqli qozon")

prop("pot-open", 120, 104, """
<path d="M-20 -78C-28 -88 -12 -92 -20 -104M4 -78C-4 -88 12 -92 4 -104" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" fill="none" opacity=".85"/>
<rect x="-60" y="-54" width="120" height="12" rx="6" fill="{c--}"/>
<path d="M-46 -64H46V-14C46 -5 39 0 30 0H-30C-39 0 -46 -5 -46 -14Z" fill="{c}"/>
<path d="M24 -64H46V-14C46 -5 39 0 30 0H12C22 -14 26 -38 24 -64Z" fill="{c-}"/>
<ellipse cx="0" cy="-64" rx="46" ry="10" fill="{c+}"/><ellipse cx="0" cy="-63" rx="40" ry="7" fill="{c2}"/>
<circle cx="-18" cy="-63" r="4" fill="#FF8A73"/><circle cx="14" cy="-65" r="3" fill="#46AB79"/><ellipse cx="0" cy="-61" rx="6" ry="2" fill="{c2++}"/><circle cx="26" cy="-62" r="3" fill="#FF8A73"/>
<rect x="-38" y="-48" width="7" height="32" rx="3" fill="{c++}" opacity=".6"/>
""", c="teal", c2="amber", desc="ochiq qozon, sho'rva qaynayapti")

prop("kettle", 112, 108, """
<path d="M-28 -62C-36 -116 36 -116 28 -62" stroke="{c2}" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M-20 -102H20" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>
<path d="M-34 -22L-56 -58L-44 -64L-22 -44Z" fill="{c-}"/>
<path d="M-44 -12C-48 -48 -26 -66 0 -66C26 -66 48 -48 44 -12C43 -4 39 0 32 0H-32C-39 0 -43 -4 -44 -12Z" fill="{c}"/>
<path d="M12 -65C34 -60 47 -42 44 -12C43 -4 39 0 32 0H14C28 -18 28 -46 12 -65Z" fill="{c-}"/>
<path d="M-18 -63C-16 -72 16 -72 18 -63C6 -60 -6 -60 -18 -63Z" fill="{c+}"/><circle cx="0" cy="-75" r="6" fill="{c2}"/>
<path d="M-32 -26C-32 -38 -26 -46 -18 -51" stroke="{c++}" stroke-width="6" stroke-linecap="round" fill="none"/>
<path d="M-45 -14H45L44 -6C42 -2 39 0 32 0H-32C-39 0 -42 -2 -44 -6Z" fill="{c--}" opacity=".5"/>
""", hold=(0, -103), c="red", c2="charcoal", desc="choygum (gazga qo'yiladigan)")

prop("cutting-board", 78, 122, """
<path d="M-13 -84V-108C-13 -117 -8 -122 0 -122C8 -122 13 -117 13 -108V-84Z" fill="{c}"/>
<path d="M4 -121C10 -120 13 -115 13 -108V-84H4Z" fill="{c-}"/><circle cx="0" cy="-108" r="5" fill="{c--}"/>
<rect x="-39" y="-90" width="78" height="90" rx="13" fill="{c-}"/><rect x="-39" y="-90" width="72" height="90" rx="13" fill="{c}"/>
<path d="M-26 -68C-10 -62 8 -76 22 -70M-26 -48C-14 -44 -4 -52 4 -48M-26 -28C-8 -22 8 -34 22 -28M-20 -14H0" stroke="{c-}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-32 -76V-60" stroke="{c++}" stroke-width="4" stroke-linecap="round"/>
""", hold=(0, -104), c="tan", desc="taxta, tik turgan")

prop("cutting-board-flat", 168, 32, """
<path d="M-74 -10H64C68 -10 69 -9 70 -5C70 -2 68 0 64 0H-76C-80 0 -82 -2 -82 -5C-82 -8 -79 -10 -74 -10Z" fill="{c--}"/>
<path d="M-66 -32H50C54 -32 56 -31 58 -28L62 -23H76C84 -23 86 -13 78 -13H68L70 -10C71 -7 69 -6 65 -6H-76C-82 -6 -83 -9 -80 -13L-72 -28C-70 -31 -69 -32 -66 -32Z" fill="{c}"/>
<ellipse cx="74" cy="-18" rx="4" ry="2" fill="{c--}"/>
<path d="M-60 -25H-14M-2 -25H36M-68 -16H-36M-22 -16H50" stroke="{c-}" stroke-width="2" stroke-linecap="round"/>
<path d="M-64 -30H46" stroke="{c+}" stroke-width="2" stroke-linecap="round"/>
""", hold=(76, -17), c="tan", desc="stolda yotgan taxta; ustiga y=-16 ga masalliq qo'ying")

prop("rolling-pin", 144, 28, """
<rect x="-72" y="-20" width="34" height="12" rx="6" fill="{c2}"/><rect x="38" y="-20" width="34" height="12" rx="6" fill="{c2}"/>
<path d="M-68 -12H-40M40 -12H68" stroke="{c2-}" stroke-width="4" stroke-linecap="round"/>
<rect x="-48" y="-28" width="96" height="28" rx="9" fill="{c}"/>
<path d="M-48 -11H48V-9C48 -4 44 0 39 0H-39C-44 0 -48 -4 -48 -9Z" fill="{c-}"/>
<rect x="-40" y="-23" width="70" height="5" rx="2" fill="{c+}"/>
""", hold=(-60, -14), c="tan", c2="brown", desc="o'qlov, ikki dastasi chetda")

prop("chopsticks", 36, 100, """
<path d="M-18 -97L-11 -100L-1 -1L-4 0Z" fill="{c}"/><path d="M-13 -99L-11 -100L-1 -1L-3 -1Z" fill="{c--}"/>
<path d="M18 -96L11 -100L3 -2L6 0Z" fill="{c}"/><path d="M18 -96L15 -98L5 -1L6 0Z" fill="{c--}"/>
<path d="M-17 -88L-10 -91L-9 -84L-16 -81ZM17 -87L11 -91L10 -84L16 -80Z" fill="{c2}"/>
<path d="M-15 -76L-9 -78L-9 -75L-15 -73ZM15 -75L10 -78L10 -75L15 -72Z" fill="{c2}"/>
""", hold=(0, -66), c="red", c2="gold", desc="tayoqchalar, uchi pastda")

prop("whisk", 40, 108, """
<path d="M0 -44C-24 -62 -24 -106 0 -106C24 -106 24 -62 0 -44M0 -44C-11 -64 -12 -106 0 -106C12 -106 11 -64 0 -44M0 -44V-106" stroke="{c}" stroke-width="3" fill="none"/>
<path d="M0 -44C24 -62 24 -106 0 -106" stroke="{c-}" stroke-width="3" fill="none"/>
<rect x="-5" y="-50" width="10" height="10" rx="3" fill="{c-}"/>
<rect x="-6" y="-42" width="12" height="42" rx="6" fill="{c2}"/><path d="M1 -42H6V-6C6 -2 4 0 1 0Z" fill="{c2-}"/>
<path d="M-2 -34V-14" stroke="{c2++}" stroke-width="3" stroke-linecap="round"/>
""", hold=(0, -20), c="#9EA4C0", c2="coral", desc="ko'pirtirgich, simlari yuqorida")

prop("ladle", 52, 112, """
<path d="M18 -20V-98C18 -112 2 -112 3 -99" stroke="{c-}" stroke-width="6" stroke-linecap="round" fill="none"/>
<rect x="13" y="-88" width="10" height="38" rx="5" fill="{c2}"/>
<path d="M-26 -26H22C22 -8 12 0 -2 0C-16 0 -26 -8 -26 -26Z" fill="{c}"/>
<path d="M10 -26H22C22 -8 12 0 -2 0C6 -6 10 -14 10 -26Z" fill="{c-}"/>
<ellipse cx="-2" cy="-26" rx="24" ry="6" fill="{c+}"/><ellipse cx="-2" cy="-25" rx="19" ry="4" fill="{c--}"/>
<path d="M-19 -16C-17 -10 -14 -7 -11 -6" stroke="{c++}" stroke-width="3" stroke-linecap="round" fill="none"/>
""", hold=(18, -68), c="#A9AFC8", c2="charcoal", desc="cho'mich, kosachasi pastda")

prop("oven-glove", 72, 96, """
<path d="M-20 -20V-34C-34 -38 -40 -56 -32 -62C-26 -66 -20 -60 -17 -54V-70C-17 -88 -6 -96 8 -96C24 -96 34 -86 34 -68V-20Z" fill="{c}"/>
<path d="M14 -95C27 -93 34 -84 34 -68V-20H16C24 -40 26 -74 14 -95Z" fill="{c-}"/>
<path d="M-17 -54C-15 -48 -13 -44 -9 -42" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none"/>
<rect x="-24" y="-24" width="62" height="24" rx="7" fill="{c2}"/><path d="M18 -24H31C36 -24 38 -21 38 -17V-7C38 -2 36 0 31 0H14C18 -8 19 -16 18 -24Z" fill="{c2-}"/>
<path d="M-17 -12H30" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-dasharray="6 7"/>
<path d="M8 -48C-6 -58 -2 -70 8 -64C18 -70 22 -58 8 -48Z" fill="{c2}"/>
<path d="M-9 -70C-8 -78 -4 -84 2 -87" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", hold=(6, -12), c="red", c2="cream", desc="issiqdan saqlaydigan qo'lqop")

prop("bottle-opener", 34, 98, """
<path d="M0 -98C12 -98 17 -88 17 -78C17 -66 10 -58 6 -46H-6C-10 -58 -17 -66 -17 -78C-17 -88 -12 -98 0 -98ZM0 -89C-7 -89 -9 -83 -9 -78C-9 -74 -7 -71 -5 -68L-2 -72H2L5 -68C7 -71 9 -74 9 -78C9 -83 7 -89 0 -89Z" fill="{c}" fill-rule="evenodd"/>
<path d="M8 -95C14 -92 17 -85 17 -78C17 -66 10 -58 6 -46H1C4 -58 6 -64 7 -71C10 -78 10 -88 8 -95Z" fill="{c-}"/>
<path d="M-7 -50H7L9 -8C9 -3 6 0 2 0H-2C-6 0 -9 -3 -9 -8Z" fill="{c2}"/><path d="M2 -50H7L9 -8C9 -3 6 0 2 0C4 -16 4 -34 2 -50Z" fill="{c2-}"/>
<path d="M-4 -40L-5 -14" stroke="{c2++}" stroke-width="3" stroke-linecap="round"/>
""", hold=(0, -22), c="#A9AFC8", c2="red", desc="shisha ochgich")

prop("tray", 172, 30, """
<path d="M-80 -16H80L74 -4C72 -1 70 0 66 0H-66C-70 0 -72 -1 -74 -4Z" fill="{c--}"/>
<path d="M-68 -30H68C72 -30 74 -29 76 -26L85 -13C87 -9 85 -6 80 -6H-80C-85 -6 -87 -9 -85 -13L-76 -26C-74 -29 -72 -30 -68 -30Z" fill="{c}"/>
<path d="M-60 -26H60L68 -11H-68Z" fill="{c-}"/><path d="M-58 -23H58L64 -11H-64Z" fill="{c+}"/>
<path d="M-75 -21L-79 -14M75 -21L79 -14" stroke="{c--}" stroke-width="4" stroke-linecap="round"/>
""", hold=(0, -3), c="tan", desc="patnis; ustiga y=-14 ga idish qo'ying")

prop("napkin", 80, 76, """
<path d="M-8 -28C-22 -36 -34 -50 -40 -66C-34 -72 -28 -72 -24 -70C-18 -76 -10 -76 -7 -73C-2 -77 6 -77 9 -73C14 -76 22 -75 25 -70C30 -72 36 -71 40 -65C34 -50 22 -36 8 -28Z" fill="{c}"/>
<path d="M-24 -70C-18 -56 -12 -42 -6 -28L0 -28C-2 -42 -4 -58 -7 -73C-12 -76 -18 -76 -24 -70ZM9 -73C7 -58 4 -42 2 -28H8C16 -40 22 -54 25 -70C20 -75 14 -76 9 -73Z" fill="{c-}"/>
<path d="M-36 -58C-28 -62 -24 -60 -21 -60C-16 -65 -10 -65 -5 -62C0 -65 4 -65 7 -62C12 -64 18 -64 22 -60C28 -62 32 -61 36 -57" stroke="{c2}" stroke-width="4" stroke-linejoin="round" fill="none"/>
<path d="M-8 -24H8C10 -14 16 -6 24 -2C16 1 8 0 2 -2C-6 1 -16 1 -24 -2C-16 -8 -10 -14 -8 -24Z" fill="{c}"/><path d="M2 -24H8C10 -14 16 -6 24 -2C16 1 8 0 2 -2C3 -10 3 -16 2 -24Z" fill="{c-}"/>
<rect x="-12" y="-34" width="24" height="12" rx="5" fill="{c3}"/><path d="M4 -34H7C10 -34 12 -32 12 -29V-27C12 -24 10 -22 7 -22H4Z" fill="{c3-}"/>
""", c="white", c2="coral", c3="gold", desc="halqaga solingan salfetka")

prop("apron-item", 104, 132, """
<path d="M-19 -100C-22 -138 22 -138 19 -100" stroke="{c2}" stroke-width="5" fill="none"/>
<path d="M-32 -64C-44 -66 -46 -56 -51 -44M32 -64C44 -66 46 -56 51 -44" stroke="{c2}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-23 -104H23C23 -82 28 -72 38 -66L43 -8C43 -3 40 0 35 0H-35C-40 0 -43 -3 -43 -8L-38 -66C-28 -72 -23 -82 -23 -104Z" fill="{c}"/>
<path d="M12 -104H23C23 -82 28 -72 38 -66L43 -8C43 -3 40 0 35 0H20C28 -30 24 -74 12 -104Z" fill="{c-}"/>
<rect x="-23" y="-106" width="46" height="8" rx="3" fill="{c2}"/>
<path d="M-24 -52H24V-26C24 -20 20 -17 15 -17H-15C-20 -17 -24 -20 -24 -26Z" fill="{c+}"/><rect x="-24" y="-54" width="48" height="7" rx="3" fill="{c2}"/>
<path d="M-33 -30L-35 -12" stroke="{c+}" stroke-width="4" stroke-linecap="round"/>
""", hold=(0, -126), c="teal", c2="cream", desc="fartuk, osilgan")

prop("broken-plate", 150, 46, """
<path d="M-74 -10C-72 -26 -52 -38 -30 -40L-22 -30L-28 -22L-14 -12L-20 -2C-44 2 -66 0 -74 -10Z" fill="{c-}"/>
<path d="M-74 -14C-72 -30 -52 -42 -30 -44L-22 -34L-28 -26L-14 -16L-20 -6C-44 -2 -66 -4 -74 -14Z" fill="{c}"/>
<path d="M-68 -15C-64 -27 -48 -36 -31 -38M-65 -11C-54 -6 -38 -7 -22 -11" stroke="{c2}" stroke-width="3" fill="none"/>
<path d="M-50 -17C-46 -25 -38 -29 -29 -30L-27 -27L-28 -26L-17 -18C-30 -13 -46 -13 -50 -17Z" fill="{c-}"/>
<path d="M-6 -36C20 -40 58 -34 70 -18C68 -10 52 -4 34 -2L22 -10L10 -6L4 -18L8 -24Z" fill="{c-}"/>
<path d="M-6 -40C20 -44 58 -38 70 -22C68 -14 52 -8 34 -6L22 -14L10 -10L4 -22L8 -28Z" fill="{c}"/>
<path d="M2 -35C24 -38 52 -32 63 -22C58 -15 46 -12 36 -11" stroke="{c2}" stroke-width="3" fill="none"/>
<path d="M9 -27C24 -29 42 -26 47 -20C44 -17 38 -15 33 -15L22 -19L12 -15L8 -22Z" fill="{c-}"/>
<path d="M-10 -8L4 -12L8 -2L-4 0ZM46 -4L56 -6L58 0L48 0ZM-14 -40L-10 -46L-6 -40Z" fill="{c--}"/>
<path d="M64 -6L74 -9L72 -1Z" fill="{c}"/>
""", c="white", c2="periwinkle", desc="singan likopcha")

# --- oshxona jihozlari ------------------------------------------------------------------------------------------

prop("stove", 148, 134, """
<rect x="-62" y="-10" width="16" height="10" rx="3" fill="#4A4763"/><rect x="46" y="-10" width="16" height="10" rx="3" fill="#4A4763"/>
<rect x="-70" y="-122" width="140" height="116" rx="8" fill="{c}"/><path d="M54 -122H62C67 -122 70 -119 70 -114V-14C70 -9 67 -6 62 -6H54Z" fill="{c-}"/>
<rect x="-74" y="-126" width="148" height="10" rx="4" fill="#B9BED3"/>
<path d="M-60 -126V-132H-14V-126M-37 -132V-126M14 -126V-132H60V-126M37 -132V-126" stroke="#4A4763" stroke-width="5" stroke-linejoin="round" fill="none"/>
<path d="M-70 -92H70" stroke="{c--}" stroke-width="2" opacity=".6"/>
<circle cx="-50" cy="-104" r="7" fill="{c2}"/><circle cx="-26" cy="-104" r="7" fill="{c2}"/><circle cx="26" cy="-104" r="7" fill="{c2}"/><circle cx="50" cy="-104" r="7" fill="{c2}"/>
<path d="M-50 -109V-104M-26 -109V-104M26 -109V-104M50 -109V-104" stroke="{c2++}" stroke-width="3" stroke-linecap="round"/>
<rect x="-12" y="-110" width="24" height="12" rx="3" fill="#4A4763"/><path d="M-6 -104H6" stroke="#A3D5B3" stroke-width="3" stroke-linecap="round"/>
<rect x="-52" y="-84" width="104" height="7" rx="3" fill="#8E94AE"/>
<rect x="-54" y="-70" width="108" height="50" rx="9" fill="#4A4763"/><rect x="-47" y="-64" width="94" height="38" rx="6" fill="#FFB96B"/>
<path d="M-47 -42H47" stroke="#4A4763" stroke-width="3"/><path d="M-34 -64H-14L-34 -26H-47V-40Z" fill="#FFFFFF" opacity=".25"/>
""", shadow=1, c="ivory", c2="coral", desc="gaz plita va duxovka; ustiga y=-132 ga qozon qo'ying (x=-37 yoki 37)")

prop("fridge", 144, 294, """
<rect x="-58" y="-10" width="16" height="10" rx="3" fill="#4A4763"/><rect x="42" y="-10" width="16" height="10" rx="3" fill="#4A4763"/>
<rect x="-72" y="-294" width="144" height="288" rx="16" fill="{c}"/>
<path d="M52 -294H56C66 -294 72 -288 72 -278V-22C72 -12 66 -6 56 -6H52Z" fill="{c-}"/>
<rect x="-72" y="-202" width="144" height="5" fill="{c--}"/>
<rect x="-60" y="-250" width="9" height="38" rx="4" fill="{c3}"/><rect x="-60" y="-186" width="9" height="70" rx="4" fill="{c3}"/>
<rect x="-62" y="-284" width="64" height="7" rx="3" fill="{c++}" opacity=".8"/>
<rect x="-14" y="-178" width="44" height="50" rx="3" fill="#FFFFFF"/><path d="M-10 -136L2 -154L11 -143L17 -149L26 -136Z" fill="#46AB79"/><circle cx="16" cy="-163" r="6" fill="#FFD25E"/>
<circle cx="8" cy="-178" r="5" fill="{c2}"/><rect x="0" y="-250" width="28" height="24" rx="3" fill="#FFE9A8"/><path d="M5 -242H23M5 -235H17" stroke="#C99A3C" stroke-width="3" stroke-linecap="round"/><circle cx="14" cy="-250" r="4" fill="#5B8DEF"/>
<path d="M-50 -30H40" stroke="{c-}" stroke-width="3" stroke-linecap="round"/>
""", shadow=1, c="#BFE0E2", c2="coral", c3="#F5F7FB", desc="yopiq muzlatkich")

prop("fridge-open", 252, 296, """
<rect x="-10" y="-10" width="16" height="10" rx="3" fill="#4A4763"/><rect x="98" y="-10" width="16" height="10" rx="3" fill="#4A4763"/>
<rect x="-26" y="-292" width="152" height="286" rx="14" fill="{c-}"/><rect x="-16" y="-282" width="132" height="266" rx="8" fill="#F4F9FD"/>
<rect x="-16" y="-282" width="132" height="10" rx="5" fill="#FFF3C4"/>
<path d="M-16 -212H116M-16 -146H116M-16 -84H116" stroke="#B4CBE2" stroke-width="5"/>
<path d="M0 -214V-250L8 -260H22L30 -250V-214Z" fill="#5B8DEF"/><rect x="0" y="-242" width="30" height="16" fill="#FFFFFF"/>
<path d="M44 -236H100L94 -214H50Z" fill="#FFA24A"/><circle cx="58" cy="-240" r="9" fill="#46AB79"/><circle cx="74" cy="-243" r="10" fill="#B5D86A"/><circle cx="89" cy="-240" r="9" fill="#46AB79"/>
<path d="M-6 -148L44 -166V-148Z" fill="#FFD25E"/><circle cx="28" cy="-154" r="4" fill="#F2B632"/>
<rect x="60" y="-178" width="18" height="30" rx="4" fill="#E8596A"/><rect x="59" y="-182" width="20" height="7" rx="3" fill="#FFFFFF"/><rect x="84" y="-172" width="20" height="24" rx="4" fill="#A3D5B3"/><rect x="83" y="-177" width="22" height="7" rx="3" fill="#2F7D5B"/>
<circle cx="4" cy="-96" r="10" fill="#E8596A"/><circle cx="24" cy="-96" r="10" fill="#E8596A"/><circle cx="14" cy="-103" r="10" fill="#FF8A73"/><rect x="48" y="-112" width="56" height="26" rx="8" fill="{c}"/><rect x="44" y="-116" width="64" height="8" rx="4" fill="{c+}"/>
<rect x="-10" y="-72" width="58" height="48" rx="6" fill="#CFE3F4"/><rect x="52" y="-72" width="58" height="48" rx="6" fill="#CFE3F4"/><path d="M8 -60H28M71 -60H91" stroke="#8FAECB" stroke-width="5" stroke-linecap="round"/>
<path d="M-26 -290L-112 -296C-120 -296 -126 -292 -126 -284V-10C-126 -3 -120 0 -112 0L-26 -8Z" fill="{c}"/>
<path d="M-34 -280L-106 -285C-110 -285 -112 -283 -112 -279V-16C-112 -12 -110 -10 -106 -10L-34 -17Z" fill="#E6F0F8"/>
<path d="M-112 -196L-34 -194V-178L-112 -180ZM-112 -92L-34 -92V-76L-112 -76Z" fill="#B4CBE2"/>
<rect x="-100" y="-234" width="14" height="38" rx="5" fill="#FFB347"/><rect x="-79" y="-222" width="14" height="27" rx="5" fill="#8C9A4B"/><rect x="-58" y="-228" width="14" height="33" rx="5" fill="#E8596A"/>
<path d="M-101 -92V-126L-95 -136V-146H-85V-136L-79 -126V-92Z" fill="#7DBDF0"/><path d="M-68 -92V-122H-46V-92Z" fill="#FFFFFF"/><rect x="-69" y="-128" width="24" height="8" rx="3" fill="#F59CBB"/>
""", hold=(-122, -150), shadow=1, c="#BFE0E2", desc="eshigi ochiq muzlatkich, ichida mahsulotlar")

prop("sink", 180, 180, """
<rect x="-78" y="-8" width="156" height="8" fill="{c--}"/><rect x="-84" y="-116" width="168" height="110" rx="4" fill="{c}"/>
<rect x="-74" y="-74" width="70" height="60" rx="5" fill="{c+}"/><rect x="4" y="-74" width="70" height="60" rx="5" fill="{c+}"/>
<path d="M-14 -56V-40M14 -56V-40" stroke="{c--}" stroke-width="5" stroke-linecap="round"/>
<rect x="-90" y="-126" width="180" height="13" rx="4" fill="{c2}"/><rect x="-90" y="-117" width="180" height="4" rx="2" fill="{c2-}"/>
<path d="M12 -126V-156C12 -178 -20 -178 -20 -156V-150" stroke="#A9AFC8" stroke-width="9" stroke-linecap="round" fill="none"/>
<path d="M10 -150V-158C10 -172 -4 -174 -12 -170" stroke="#E3E6F0" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M26 -132H40" stroke="#A9AFC8" stroke-width="7" stroke-linecap="round"/><rect x="4" y="-134" width="22" height="8" rx="3" fill="#8E94AE"/>
<path d="M-52 -130H52V-94C52 -86 48 -82 40 -82H-40C-48 -82 -52 -86 -52 -94Z" fill="#FFFFFF"/>
<path d="M34 -130H52V-94C52 -86 48 -82 40 -82H22C32 -92 36 -110 34 -130Z" fill="#DDE1EE"/>
<rect x="-56" y="-133" width="112" height="9" rx="4" fill="#F4F6FB"/><path d="M-20 -146C-16 -140 -15 -138 -20 -136C-25 -138 -24 -140 -20 -146Z" fill="#7DBDF0"/>
<rect x="62" y="-144" width="14" height="18" rx="4" fill="#A3D5B3"/><path d="M69 -144V-150H62" stroke="#4A4763" stroke-width="4" stroke-linecap="round" fill="none"/>
""", shadow=1, c="#8FB8C9", c2="#E9D3B4", desc="oshxona rakovinasi jo'mrak bilan, usti y=-126")

prop("kitchen-counter", 260, 126, """
<rect x="-120" y="-8" width="240" height="8" fill="{c--}"/><rect x="-126" y="-116" width="252" height="110" rx="4" fill="{c}"/>
<rect x="-116" y="-104" width="72" height="24" rx="5" fill="{c+}"/><rect x="-36" y="-104" width="72" height="24" rx="5" fill="{c+}"/><rect x="44" y="-104" width="72" height="24" rx="5" fill="{c+}"/>
<rect x="-116" y="-74" width="72" height="60" rx="5" fill="{c+}"/><rect x="-36" y="-74" width="72" height="60" rx="5" fill="{c+}"/><rect x="44" y="-74" width="72" height="27" rx="5" fill="{c+}"/><rect x="44" y="-41" width="72" height="27" rx="5" fill="{c+}"/>
<path d="M-88 -92H-72M-8 -92H8M72 -92H88M72 -60H88M72 -28H88M-54 -56V-42M-26 -56V-42" stroke="{c--}" stroke-width="5" stroke-linecap="round"/>
<rect x="-130" y="-126" width="260" height="13" rx="4" fill="{c2}"/><rect x="-130" y="-117" width="260" height="5" rx="2" fill="{c2-}"/>
""", shadow=1, c="#8FB8C9", c2="#E9D3B4", desc="oshxona stoli-shkafi, usti y=-126; sink bilan bir xil rangda")

prop("microwave", 132, 80, """
<rect x="-54" y="-8" width="16" height="8" rx="3" fill="#4A4763"/><rect x="38" y="-8" width="16" height="8" rx="3" fill="#4A4763"/>
<rect x="-66" y="-80" width="132" height="75" rx="10" fill="{c}"/><path d="M32 -80H56C62 -80 66 -76 66 -70V-15C66 -9 62 -5 56 -5H32Z" fill="{c-}"/>
<rect x="-58" y="-71" width="82" height="57" rx="8" fill="#4A4763"/><rect x="-51" y="-64" width="68" height="43" rx="6" fill="#FFD9A0"/>
<path d="M-36 -40H0C0 -32 -6 -28 -12 -28H-24C-30 -28 -36 -32 -36 -40Z" fill="#FFFFFF"/><ellipse cx="-18" cy="-40" rx="18" ry="4" fill="#FF8A73"/><rect x="-44" y="-27" width="54" height="4" rx="2" fill="#C98F62"/>
<path d="M-40 -64H-26L-44 -21H-51V-40Z" fill="#FFFFFF" opacity=".35"/>
<rect x="38" y="-70" width="22" height="13" rx="3" fill="#4A4763"/><path d="M43 -63H53" stroke="#A3D5B3" stroke-width="3" stroke-linecap="round"/>
<path d="M42 -48H42M49 -48H49M56 -48H56M42 -40H42M49 -40H49M56 -40H56" stroke="{c++}" stroke-width="5" stroke-linecap="round"/><circle cx="49" cy="-23" r="8" fill="{c2}"/><path d="M49 -29V-23" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>
""", c="#C9CDDD", c2="coral", desc="mikroto'lqinli pech")

prop("toaster", 104, 88, """
<path d="M-28 -50V-72C-34 -78 -32 -88 -22 -88H2C12 -88 14 -78 8 -72V-50Z" fill="#C98F62"/><path d="M-24 -50V-72C-29 -78 -26 -84 -20 -84H0C6 -84 9 -78 4 -72V-50Z" fill="#F3CF97"/>
<path d="M-4 -46V-66C-10 -72 -8 -81 2 -81H24C34 -81 36 -72 30 -66V-46Z" fill="#B87C50"/><path d="M0 -46V-66C-5 -72 -2 -77 4 -77H22C28 -77 31 -72 26 -66V-46Z" fill="#E9BE84"/>
<rect x="-38" y="-8" width="76" height="8" rx="4" fill="#4A4763"/><rect x="40" y="-44" width="12" height="9" rx="4" fill="#4A4763"/>
<path d="M-46 -12V-34C-46 -50 -38 -58 -24 -58H24C38 -58 46 -50 46 -34V-12C46 -7 43 -4 38 -4H-38C-43 -4 -46 -7 -46 -12Z" fill="{c}"/>
<path d="M20 -58H24C38 -58 46 -50 46 -34V-12C46 -7 43 -4 38 -4H18C28 -18 30 -42 20 -58Z" fill="{c-}"/>
<path d="M-46 -20H46V-12C46 -7 43 -4 38 -4H-38C-43 -4 -46 -7 -46 -12Z" fill="{c--}" opacity=".45"/>
<path d="M-35 -32C-35 -42 -30 -47 -22 -48" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/><circle cx="26" cy="-30" r="7" fill="#FFFFFF"/><path d="M26 -34V-30" stroke="#4A4763" stroke-width="3" stroke-linecap="round"/>
""", c="mint", desc="toster, nonlari chiqib turgan")

prop("blender", 76, 136, """
<path d="M22 -112H36V-66H18" stroke="{c-}" stroke-width="7" stroke-linejoin="round" fill="none"/>
<path d="M-28 -118H28L19 -42H-19Z" fill="#BCD6EE" opacity=".8"/>
<path d="M-24 -88C-14 -94 -4 -84 8 -89C14 -92 20 -90 25 -88L19 -44H-19Z" fill="{c2}"/><path d="M12 -90C18 -92 22 -89 25 -88L19 -44H6C12 -56 14 -74 12 -90Z" fill="{c2-}"/>
<circle cx="-8" cy="-74" r="4" fill="{c2++}"/><circle cx="4" cy="-62" r="3" fill="{c2++}"/><circle cx="-6" cy="-56" r="2" fill="{c2++}"/>
<path d="M-21 -108L-16 -60" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".7"/>
<rect x="-31" y="-126" width="62" height="11" rx="5" fill="{c}"/><rect x="-10" y="-136" width="20" height="12" rx="4" fill="{c-}"/>
<path d="M-21 -44H21L30 -6C31 -2 29 0 25 0H-25C-29 0 -31 -2 -30 -6Z" fill="{c}"/><path d="M8 -44H21L30 -6C31 -2 29 0 25 0H12C16 -14 14 -30 8 -44Z" fill="{c-}"/>
<rect x="-23" y="-47" width="46" height="7" rx="3" fill="#4A4763"/><circle cx="0" cy="-20" r="9" fill="{c++}"/><path d="M0 -26V-20" stroke="#4A4763" stroke-width="3" stroke-linecap="round"/><circle cx="-18" cy="-14" r="3" fill="{c++}"/><circle cx="18" cy="-14" r="3" fill="{c++}"/>
""", c="violet", c2="pink", desc="blender, ichida smuzi")

prop("dishwasher", 164, 126, """
<rect x="-70" y="-126" width="140" height="122" rx="8" fill="{c}"/><path d="M58 -126H62C67 -126 70 -123 70 -118V-12C70 -7 67 -4 62 -4H58Z" fill="{c-}"/>
<circle cx="-54" cy="-114" r="5" fill="{c2}"/><path d="M-40 -114H-24" stroke="{c--}" stroke-width="4" stroke-linecap="round"/><rect x="26" y="-119" width="26" height="10" rx="3" fill="#4A4763"/>
<rect x="-60" y="-102" width="120" height="78" rx="5" fill="#5F5C7A"/><rect x="-60" y="-102" width="120" height="10" rx="5" fill="#4A4763"/>
<path d="M-46 -72V-82C-46 -86 -44 -88 -40 -88H-34C-30 -88 -28 -86 -28 -82V-72ZM-16 -72V-82C-16 -86 -14 -88 -10 -88H-4C0 -88 2 -86 2 -82V-72Z" fill="#FF8A73"/><path d="M-28 -83H-24V-76H-28M2 -83H6V-76H2" stroke="#FF8A73" stroke-width="3" stroke-linejoin="round" fill="none"/><path d="M14 -72L16 -89H28L30 -72ZM36 -72L38 -89H50L52 -72Z" fill="#BCD6EE"/>
<ellipse cx="-42" cy="-42" rx="7" ry="17" fill="#FFFFFF"/><ellipse cx="-26" cy="-42" rx="7" ry="17" fill="#DDE1EE"/><ellipse cx="-10" cy="-42" rx="7" ry="17" fill="#FFFFFF"/><ellipse cx="6" cy="-42" rx="7" ry="17" fill="#DDE1EE"/><ellipse cx="22" cy="-42" rx="7" ry="17" fill="#FFFFFF"/><ellipse cx="38" cy="-42" rx="7" ry="17" fill="#DDE1EE"/>
<path d="M-56 -70H56M-56 -34H56M-56 -26H56M-48 -34V-26M-32 -34V-26M-16 -34V-26M0 -34V-26M16 -34V-26M32 -34V-26M48 -34V-26" stroke="#B9BED3" stroke-width="3"/>
<path d="M-62 -24H62L80 -8H-80Z" fill="#E6EAF4"/><path d="M-50 -20H50L60 -12H-60Z" fill="#C3C9DC"/><path d="M-82 -9H82V-4C82 -1 80 0 76 0H-76C-80 0 -82 -1 -82 -4Z" fill="{c-}"/>
""", shadow=1, c="#DCE0EC", c2="teal", desc="idish yuvish mashinasi, eshigi ochiq, idishlar bilan")

prop("barbecue-grill", 156, 170, """
<path d="M-32 -76L-52 -4M32 -76L50 -14M-42 -40H42" stroke="#6E6A88" stroke-width="7" stroke-linecap="round"/>
<circle cx="50" cy="-13" r="13" fill="#4A4763"/><circle cx="50" cy="-13" r="5" fill="#B9BED3"/><rect x="-46" y="-44" width="86" height="7" rx="3" fill="#B9BED3"/>
<path d="M-6 -122C-16 -134 4 -140 -6 -154M18 -124C10 -138 28 -144 18 -166" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" fill="none" opacity=".85"/>
<path d="M58 -110H74" stroke="#7A4D33" stroke-width="8" stroke-linecap="round"/>
<path d="M-62 -112H62C62 -82 38 -64 14 -64H-14C-38 -64 -62 -82 -62 -112Z" fill="{c}"/><path d="M36 -112H62C62 -82 38 -64 14 -64H0C24 -72 36 -90 36 -112Z" fill="{c-}"/>
<path d="M-48 -98C-44 -86 -36 -78 -28 -74" stroke="{c++}" stroke-width="5" stroke-linecap="round" fill="none"/>
<path d="M-52 -118C-56 -130 -36 -134 -26 -128C-18 -126 -18 -118 -24 -116Z" fill="#9A4B3C"/><path d="M-44 -125L-38 -119M-34 -127L-28 -121" stroke="#6B2F2B" stroke-width="3" stroke-linecap="round"/>
<rect x="-8" y="-127" width="42" height="10" rx="5" fill="#D9694B"/><path d="M2 -126V-119M12 -126V-119M22 -126V-119" stroke="#8E3B2C" stroke-width="3"/><circle cx="46" cy="-122" r="6" fill="#46AB79"/>
<rect x="-68" y="-118" width="136" height="8" rx="4" fill="#4A4763"/>
""", shadow=1, c="red", desc="mangal-gril, go'sht pishayapti; panjarasi y=-118")

# --- idishlar, qadoqlar, savatlar -------------------------------------------------------------------------------

prop("jar", 60, 82, """
<path d="M-22 -68H22C22 -62 29 -60 29 -52V-10C29 -4 25 0 19 0H-19C-25 0 -29 -4 -29 -10V-52C-29 -60 -22 -62 -22 -68Z" fill="#BCD6EE"/>
<path d="M-26 -54H26V-11C26 -6 23 -3 18 -3H-18C-23 -3 -26 -6 -26 -11Z" fill="{c}"/><path d="M12 -54H26V-11C26 -6 23 -3 18 -3H6C13 -18 15 -38 12 -54Z" fill="{c-}"/>
<ellipse cx="0" cy="-54" rx="26" ry="4" fill="{c+}"/>
<rect x="-25" y="-82" width="50" height="15" rx="5" fill="{c2}"/><path d="M12 -82H20C23 -82 25 -80 25 -77V-72C25 -69 23 -67 20 -67H12Z" fill="{c2-}"/>
<rect x="-19" y="-42" width="38" height="27" rx="5" fill="#FFF8E8"/><path d="M0 -20C-10 -27 -8 -37 0 -34C8 -37 10 -27 0 -20Z" fill="{c}"/><path d="M-6 -36L0 -33L6 -36L0 -39Z" fill="#46AB79"/>
<path d="M-22 -50V-20" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity=".6"/>
""", c="red", c2="gold", desc="murabbo bankasi; c — ichidagi narsa rangi")

prop("jar-empty", 60, 82, """
<path d="M-22 -68H22C22 -62 29 -60 29 -52V-10C29 -4 25 0 19 0H-19C-25 0 -29 -4 -29 -10V-52C-29 -60 -22 -62 -22 -68Z" fill="{c}" opacity=".75"/>
<path d="M14 -64H22C23 -61 29 -59 29 -52V-10C29 -4 25 0 19 0H8C16 -20 18 -48 14 -64Z" fill="{c-}" opacity=".55"/>
<ellipse cx="0" cy="-8" rx="23" ry="4" fill="{c++}"/>
<rect x="-25" y="-82" width="50" height="15" rx="5" fill="{c2}"/><path d="M12 -82H20C23 -82 25 -80 25 -77V-72C25 -69 23 -67 20 -67H12Z" fill="{c2-}"/>
<path d="M-21 -48V-20M-13 -48V-38" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".9"/>
""", c="#BCD6EE", c2="gold", desc="bo'sh shisha banka")

prop("salt", 42, 66, """
<path d="M-14 -44H14L20 -7C21 -2 18 0 14 0H-14C-18 0 -21 -2 -20 -7Z" fill="{c}" opacity=".9"/>
<path d="M-15 -28C-6 -32 6 -26 15 -30L18 -8C18 -5 17 -4 14 -4H-14C-17 -4 -18 -5 -18 -8Z" fill="#FFFFFF"/>
<path d="M6 -44H14L20 -7C21 -2 18 0 14 0H8C12 -14 11 -32 6 -44Z" fill="{c--}" opacity=".3"/>
<path d="M-16 -42V-50C-16 -70 16 -70 16 -50V-42Z" fill="{c2}"/><path d="M6 -64C12 -62 16 -58 16 -50V-42H8C9 -50 9 -58 6 -64Z" fill="{c2-}"/>
<circle cx="-6" cy="-57" r="2" fill="#4A4763"/><circle cx="1" cy="-60" r="2" fill="#4A4763"/><circle cx="7" cy="-56" r="2" fill="#4A4763"/><circle cx="0" cy="-54" r="2" fill="#4A4763"/>
<path d="M-9 -36L-12 -14" stroke="{c++}" stroke-width="3" stroke-linecap="round"/>
""", c="#9CC6EA", c2="#B9BED3", desc="tuzdon")

prop("pepper-mill", 44, 106, """
<circle cx="0" cy="-101" r="5" fill="#B9BED3"/>
<path d="M-14 -74C-20 -90 -10 -97 0 -97C10 -97 20 -90 14 -74Z" fill="{c}"/><path d="M4 -97C12 -96 19 -88 14 -74H6C10 -82 10 -91 4 -97Z" fill="{c-}"/>
<rect x="-11" y="-76" width="22" height="6" fill="#B9BED3"/>
<path d="M-15 -71H15C17 -62 9 -56 9 -47C9 -36 21 -28 21 -10V-5C21 -2 19 0 16 0H-16C-19 0 -21 -2 -21 -5V-10C-21 -28 -9 -36 -9 -47C-9 -56 -17 -62 -15 -71Z" fill="{c}"/>
<path d="M7 -71H15C17 -62 9 -56 9 -47C9 -36 21 -28 21 -10V-5C21 -2 19 0 16 0H8C14 -16 6 -34 4 -46C3 -56 8 -62 7 -71Z" fill="{c-}"/>
<path d="M-21 -12H21M-10 -50H10" stroke="{c--}" stroke-width="3"/><path d="M-8 -88C-10 -85 -10 -82 -9 -80M-12 -24C-10 -30 -8 -33 -6 -36" stroke="{c+}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", hold=(0, -48), c="brown", desc="murch tegirmoni")

prop("sugar-bag", 84, 96, """
<path d="M-38 -80H26L30 -6C30 -2 28 0 24 0H-36C-40 0 -42 -2 -42 -6Z" fill="{c}"/><path d="M26 -80L34 -76L40 -6C40 -2 38 0 34 0H22C28 -20 28 -56 26 -80Z" fill="{c-}"/>
<path d="M-38 -80L-35 -96H25L34 -76L26 -80Z" fill="{c+}"/><path d="M-37 -86H28" stroke="{c-}" stroke-width="3"/>
<rect x="-32" y="-66" width="52" height="46" rx="8" fill="{c++}"/>
<path d="M-26 -38L-14 -34V-22L-26 -26ZM-14 -34L-3 -38V-26L-14 -22ZM-26 -38L-15 -42L-3 -38L-14 -34ZM-6 -36L5 -32V-22L-6 -26ZM5 -32L15 -36V-26L5 -22ZM-6 -36L4 -40L15 -36L5 -32ZM-17 -54L-6 -50V-39L-17 -43ZM-6 -50L5 -54V-43L-6 -39ZM-17 -54L-6 -58L5 -54L-6 -50Z" fill="#FFFFFF"/>
<path d="M-14 -34L-3 -38V-26L-14 -22ZM5 -32L15 -36V-26L5 -22ZM-6 -50L5 -54V-43L-6 -39Z" fill="{c+}"/>
<path d="M-34 -12H18" stroke="{c++}" stroke-width="4" stroke-linecap="round" opacity=".7"/>
""", c="periwinkle", desc="qog'oz xaltada shakar")

prop("flour-bag", 92, 108, """
<path d="M-38 -90C-44 -60 -46 -24 -42 -6C-41 -2 -38 0 -34 0H34C38 0 41 -2 42 -6C46 -24 44 -60 38 -90Z" fill="{c}"/>
<path d="M22 -90H38C44 -60 46 -24 42 -6C41 -2 38 0 34 0H20C30 -26 30 -64 22 -90Z" fill="{c-}"/>
<path d="M-32 -94C-26 -108 -10 -104 -4 -108C8 -108 26 -106 32 -94Z" fill="#FFFFFF"/>
<rect x="-43" y="-98" width="86" height="13" rx="6" fill="{c+}"/><path d="M24 -98H37C41 -98 43 -95 43 -92C43 -88 41 -85 37 -85H24Z" fill="{c-}"/>
<circle cx="-2" cy="-46" r="28" fill="#FFF8E8"/><path d="M-2 -24V-62" stroke="{c2-}" stroke-width="3" stroke-linecap="round"/>
<path d="M-2 -72C3 -68 3 -62 -2 -58C-7 -62 -7 -68 -2 -72ZM-3 -46C-11 -46 -14 -52 -13 -58C-6 -58 -2 -53 -3 -46ZM-1 -46C7 -46 10 -52 9 -58C2 -58 -2 -53 -1 -46ZM-3 -34C-11 -34 -14 -40 -13 -46C-6 -46 -2 -41 -3 -34ZM-1 -34C7 -34 10 -40 9 -46C2 -46 -2 -41 -1 -34Z" fill="{c2}"/>
<path d="M-36 -76C-38 -60 -39 -44 -39 -28" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", c="#E2C79E", c2="gold", desc="un xaltasi, bug'doy belgisi bilan")

prop("spice-jar", 44, 66, """
<path d="M-16 -50H16C16 -46 21 -44 21 -39V-7C21 -2 18 0 14 0H-14C-18 0 -21 -2 -21 -7V-39C-21 -44 -16 -46 -16 -50Z" fill="#BCD6EE"/>
<path d="M-18 -38C-8 -41 6 -35 18 -38V-8C18 -4 16 -3 13 -3H-13C-16 -3 -18 -4 -18 -8Z" fill="{c}"/><path d="M8 -37C12 -37 15 -37 18 -38V-8C18 -4 16 -3 13 -3H4C9 -12 10 -26 8 -37Z" fill="{c-}"/>
<rect x="-19" y="-66" width="38" height="17" rx="5" fill="{c2}"/><path d="M8 -66H14C17 -66 19 -64 19 -61V-54C19 -51 17 -49 14 -49H8Z" fill="{c2-}"/>
<rect x="-14" y="-30" width="28" height="20" rx="4" fill="#FFF8E8"/><path d="M-8 -24C-4 -14 4 -13 9 -14C5 -18 2 -21 -1 -26Z" fill="{c}"/><path d="M-5 -24L-8 -28" stroke="#46AB79" stroke-width="3" stroke-linecap="round"/>
<path d="M-12 -61V-54M-6 -61V-54M0 -61V-54" stroke="{c2+}" stroke-width="2" stroke-linecap="round"/>
""", c="#E0673C", c2="forest", desc="ziravor idishi")

prop("oil-bottle", 46, 124, """
<path d="M-8 -112H8V-94C8 -80 22 -78 22 -60V-8C22 -3 19 0 14 0H-14C-19 0 -22 -3 -22 -8V-60C-22 -78 -8 -80 -8 -94Z" fill="{c}"/>
<path d="M2 -112H8V-94C8 -80 22 -78 22 -60V-8C22 -3 19 0 14 0H6C14 -20 14 -56 8 -72C4 -82 2 -92 2 -112Z" fill="{c-}"/>
<path d="M-8 -112H8V-94C8 -91 7 -89 6 -86H-6C-7 -89 -8 -91 -8 -94Z" fill="{c++}"/>
<rect x="-10" y="-124" width="20" height="15" rx="4" fill="{c2}"/><rect x="2" y="-124" width="8" height="15" rx="4" fill="{c2-}"/>
<rect x="-22" y="-52" width="44" height="36" fill="#FFF8E8"/><path d="M10 -52H22V-16H9C11 -28 12 -40 10 -52Z" fill="#E6DDCB"/>
<ellipse cx="-4" cy="-32" rx="7" ry="9" fill="{c2}"/><path d="M-2 -41C2 -50 10 -48 13 -45C10 -39 3 -38 -2 -41Z" fill="#46AB79"/><circle cx="-6" cy="-36" r="2" fill="{c2++}"/>
<path d="M-15 -70C-14 -74 -12 -77 -10 -79" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none"/>
""", hold=(0, -64), c="#F0C040", c2="olive", desc="o'simlik yog'i")

prop("egg-carton", 148, 76, """
<path d="M-66 -76H66C70 -76 72 -74 72 -70L70 -36H-70L-72 -70C-72 -74 -70 -76 -66 -76Z" fill="{c-}"/><path d="M-60 -69H60L58 -38H-58Z" fill="{c--}"/>
<ellipse cx="-50" cy="-41" rx="13" ry="18" fill="{c2}"/><ellipse cx="-17" cy="-41" rx="13" ry="18" fill="{c2}"/><ellipse cx="17" cy="-41" rx="13" ry="18" fill="{c2}"/><ellipse cx="50" cy="-41" rx="13" ry="18" fill="{c2}"/>
<path d="M-46 -58C-38 -53 -36 -42 -38 -30H-48C-42 -38 -42 -50 -46 -58ZM-13 -58C-5 -53 -3 -42 -5 -30H-15C-9 -38 -9 -50 -13 -58ZM21 -58C29 -53 31 -42 29 -30H19C25 -38 25 -50 21 -58ZM54 -58C62 -53 64 -42 62 -30H52C58 -38 58 -50 54 -58Z" fill="{c2-}"/>
<path d="M-56 -47L-54 -51M-23 -47L-21 -51M11 -47L13 -51M44 -47L46 -51" stroke="{c2++}" stroke-width="4" stroke-linecap="round"/>
<path d="M-74 -36C-65 -40 -61 -31 -50 -31C-39 -31 -42 -40 -34 -40C-25 -40 -28 -31 -17 -31C-6 -31 -9 -40 0 -40C9 -40 6 -31 17 -31C28 -31 25 -40 34 -40C42 -40 39 -31 50 -31C61 -31 65 -40 74 -36L66 -5C65 -2 63 0 60 0H-60C-63 0 -65 -2 -66 -5Z" fill="{c}"/>
<path d="M-34 -24L-32 -4M0 -24V-4M34 -24L32 -4" stroke="{c-}" stroke-width="5" stroke-linecap="round"/><path d="M-62 -4H62" stroke="{c-}" stroke-width="4" stroke-linecap="round"/>
""", c="#A8B4C6", c2="peach", desc="tuxum qutisi, 4 ta tuxum ko'rinadi")

prop("lunchbox", 112, 88, """
<path d="M-22 -66V-74C-22 -80 -18 -83 -12 -83H12C18 -83 22 -80 22 -74V-66" stroke="{c--}" stroke-width="8" fill="none"/>
<rect x="-56" y="-68" width="112" height="68" rx="14" fill="{c}"/><path d="M34 -68H42C51 -68 56 -62 56 -54V-14C56 -5 51 0 42 0H28C38 -18 40 -48 34 -68Z" fill="{c-}"/>
<path d="M-56 -46H56" stroke="{c--}" stroke-width="4"/><rect x="-10" y="-53" width="20" height="15" rx="4" fill="{c2}"/><rect x="-5" y="-48" width="10" height="5" rx="2" fill="{c2--}"/>
<path d="M-31 -29C-37 -34 -47 -30 -46 -20C-45 -11 -37 -6 -31 -9C-25 -6 -17 -11 -16 -20C-15 -30 -25 -34 -31 -29Z" fill="#E8596A"/><path d="M-31 -30C-31 -36 -26 -39 -21 -38C-21 -34 -25 -30 -31 -30Z" fill="#8FD19E"/><path d="M-40 -23C-40 -26 -38 -27 -37 -27" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" fill="none" opacity=".7"/>
<path d="M-44 -58H-22" stroke="{c++}" stroke-width="5" stroke-linecap="round"/><circle cx="26" cy="-22" r="4" fill="{c+}"/><circle cx="38" cy="-28" r="3" fill="{c+}"/><circle cx="36" cy="-14" r="3" fill="{c+}"/>
""", hold=(0, -83), c="teal", c2="yellow", desc="ovqat qutisi (lanchboks)")

prop("basket", 128, 116, """
<path d="M-48 -52C-48 -132 48 -132 48 -52" stroke="{c-}" stroke-width="9" fill="none"/>
<path d="M-42 -72C-34 -108 -14 -112 0 -112" stroke="{c+}" stroke-width="3" stroke-linecap="round" fill="none"/>
<path d="M-56 -50H56L46 -7C45 -2 42 0 38 0H-38C-42 0 -45 -2 -46 -7Z" fill="{c}"/>
<path d="M-51 -34H51M-46 -11H46" stroke="{c-}" stroke-width="9" stroke-dasharray="12 10"/><path d="M-38 -23H48" stroke="{c+}" stroke-width="9" stroke-dasharray="12 10"/>
<path d="M36 -50H56L46 -7C45 -2 42 0 38 0H26C34 -16 38 -34 36 -50Z" fill="{c--}" opacity=".35"/>
<rect x="-64" y="-57" width="128" height="14" rx="7" fill="{c+}"/><path d="M-54 -46L-46 -54M-34 -46L-26 -54M-14 -46L-6 -54M6 -46L14 -54M26 -46L34 -54M46 -46L54 -54" stroke="{c-}" stroke-width="4" stroke-linecap="round"/>
""", hold=(0, -112), c="#CC965C", desc="to'qilgan savat; ichiga y=-55 dan narsa qo'ying")

prop("picnic-basket", 148, 120, """
<path d="M-44 -60C-44 -136 44 -136 44 -60" stroke="{c--}" stroke-width="9" fill="none"/>
<path d="M-66 -60H66L58 -8C57 -3 54 0 49 0H-49C-54 0 -57 -3 -58 -8Z" fill="{c}"/>
<path d="M-58 -20H58M-46 -6H46" stroke="{c-}" stroke-width="9" stroke-dasharray="13 11"/><path d="M-46 -34H60" stroke="{c-}" stroke-width="9" stroke-dasharray="13 11"/>
<path d="M44 -60H66L58 -8C57 -3 54 0 49 0H34C44 -18 48 -40 44 -60Z" fill="{c--}" opacity=".35"/>
<path d="M-60 -58H14L6 -26L-8 -38L-22 -22L-36 -38L-50 -28Z" fill="#FFFFFF"/>
<path d="M-55 -58H-45V-31L-50 -28ZM-32 -58H-22V-22L-32 -33ZM-8 -58H2V-30L-8 -38Z" fill="{c2}" opacity=".6"/><path d="M-59 -52H12V-44H-56Z" fill="{c2}" opacity=".6"/>
<path d="M-70 -70L-4 -76V-60H-74Z" fill="{c+}"/><path d="M70 -70L4 -76V-60H74Z" fill="{c}"/><rect x="-74" y="-64" width="148" height="9" rx="4" fill="{c-}"/>
<rect x="32" y="-60" width="16" height="16" rx="4" fill="{c--}"/><circle cx="40" cy="-50" r="3" fill="#FFD25E"/>
""", hold=(0, -116), c="#CC965C", c2="red", desc="piknik savati, katak dasturxon bilan")

prop("trash-bin", 92, 122, """
<path d="M-14 -108V-116C-14 -120 -12 -122 -8 -122H8C12 -122 14 -120 14 -116V-108" fill="{c--}"/>
<path d="M-38 -94H38L31 -7C31 -2 28 0 24 0H-24C-28 0 -31 -2 -31 -7Z" fill="{c}"/>
<path d="M18 -94H38L31 -7C31 -2 28 0 24 0H10C18 -30 20 -66 18 -94Z" fill="{c-}"/>
<path d="M-20 -76L-17 -16M0 -76V-16M20 -76L17 -16" stroke="{c--}" stroke-width="6" stroke-linecap="round" opacity=".7"/>
<path d="M-46 -96C-46 -106 -38 -112 -26 -112H26C38 -112 46 -106 46 -96C46 -93 44 -91 41 -91H-41C-44 -91 -46 -93 -46 -96Z" fill="{c+}"/>
<path d="M18 -112H26C38 -112 46 -106 46 -96C46 -93 44 -91 41 -91H20C24 -98 22 -106 18 -112Z" fill="{c}"/>
<path d="M-30 -104H-10" stroke="{c++}" stroke-width="5" stroke-linecap="round"/>
""", shadow=1, c="#7FB2A6", desc="axlat qutisi, qopqoqli")

prop("trash-bag", 100, 110, """
<path d="M-6 -84C-18 -92 -22 -106 -12 -109C-4 -110 -2 -102 0 -98C4 -108 12 -112 18 -107C22 -100 12 -90 6 -84Z" fill="{c+}"/>
<path d="M-8 -84C-14 -70 -38 -62 -46 -38C-52 -16 -44 -2 -30 -2C-20 2 -10 -1 0 0C12 2 22 0 32 -2C46 -4 52 -18 46 -40C38 -62 14 -70 8 -84Z" fill="{c}"/>
<path d="M8 -84C14 -70 38 -62 46 -40C52 -18 46 -4 32 -2C26 -1 20 0 14 0C30 -16 30 -44 14 -62C8 -70 4 -76 2 -84Z" fill="{c-}"/>
<rect x="-12" y="-89" width="24" height="8" rx="4" fill="{c2}"/>
<path d="M-8 -74C-14 -62 -24 -56 -28 -46M2 -74C2 -62 -4 -54 -4 -42M-36 -32C-39 -24 -39 -18 -36 -12" stroke="{c++}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".55"/>
""", hold=(0, -98), shadow=1, c="#5A5776", c2="coral", desc="bog'langan axlat qopi")

prop("recipe-card", 82, 106, """
<rect x="-37" y="-102" width="78" height="102" rx="8" fill="{c--}" opacity=".35"/><rect x="-41" y="-106" width="78" height="102" rx="8" fill="{c}"/>
<rect x="-33" y="-98" width="62" height="38" rx="5" fill="{c2}"/>
<path d="M-22 -78H18C18 -68 10 -64 4 -64H-8C-14 -64 -22 -68 -22 -78Z" fill="#FFFFFF"/><path d="M-19 -78C-16 -88 -6 -84 -2 -90C4 -84 14 -88 15 -78Z" fill="#FF8A73"/><circle cx="-9" cy="-82" r="3" fill="#46AB79"/><circle cx="5" cy="-82" r="3" fill="#FFF1D6"/>
<path d="M-20 -48H26M-20 -36H18M-20 -24H24M-20 -12H8" stroke="#A9A9BD" stroke-width="4" stroke-linecap="round"/>
<path d="M-30 -48H-29M-30 -36H-29M-30 -24H-29M-30 -12H-29" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>
""", hold=(30, -20), c="ivory", c2="mint", c3="coral", desc="retsept varag'i (yozuvsiz)")

prop("menu-board", 116, 164, """
<path d="M-44 -150L-56 -4M44 -150L56 -4" stroke="{c--}" stroke-width="8" stroke-linecap="round"/>
<path d="M-46 -164H46C49 -164 51 -162 51 -159L56 -24C56 -21 54 -19 51 -19H-51C-54 -19 -56 -21 -56 -24L-51 -159C-51 -162 -49 -164 -46 -164Z" fill="{c}"/>
<path d="M-42 -154H42L46 -29H-46Z" fill="{c2}"/><path d="M42 -154L46 -29H20Z" fill="{c2-}"/>
<path d="M-14 -136H12C12 -124 6 -120 0 -120H-4C-10 -120 -14 -124 -14 -136ZM12 -133C20 -134 20 -124 9 -125" stroke="#FFFFFF" stroke-width="3" stroke-linejoin="round" fill="none"/><path d="M-6 -142C-9 -146 -4 -147 -6 -150M4 -142C1 -146 6 -147 4 -150" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" fill="none"/>
<path d="M-24 -108H22" stroke="{c3}" stroke-width="5" stroke-linecap="round"/><path d="M-34 -92H8M-35 -76H0M-35 -60H12M-36 -44H4" stroke="#E9E6F5" stroke-width="4" stroke-linecap="round"/>
<path d="M24 -92H34M24 -76H35M24 -60H35M24 -44H36" stroke="{c3}" stroke-width="4" stroke-linecap="round"/>
""", shadow=1, c="brown", c2="#3F4A5A", c3="yellow", desc="kafe menyu doskasi (yozuvsiz)")

prop("barrel", 104, 124, """
<path d="M-38 -118H38C48 -96 52 -78 52 -60C52 -42 48 -22 38 -4C36 0 -36 0 -38 -4C-48 -22 -52 -42 -52 -60C-52 -78 -48 -96 -38 -118Z" fill="{c}"/>
<path d="M22 -118H38C48 -96 52 -78 52 -60C52 -42 48 -22 38 -4C37 -2 29 -2 19 -1C32 -36 32 -84 22 -118Z" fill="{c-}"/>
<path d="M-20 -114C-28 -78 -28 -40 -20 -4M0 -112V-2M20 -114C28 -78 28 -40 20 -4" stroke="{c--}" stroke-width="3" fill="none" opacity=".6"/>
<path d="M-46 -98C-20 -90 20 -90 46 -98L50 -84C20 -76 -20 -76 -50 -84ZM-50 -36C-20 -28 20 -28 50 -36L46 -22C20 -14 -20 -14 -46 -22Z" fill="{c2}"/>
<path d="M28 -94C36 -95 42 -96 46 -98L50 -84C44 -82 38 -81 30 -80ZM30 -32C38 -33 44 -34 50 -36L46 -22C42 -20 36 -19 28 -18Z" fill="{c2-}"/>
<ellipse cx="0" cy="-117" rx="38" ry="7" fill="{c+}"/><ellipse cx="0" cy="-116" rx="32" ry="5" fill="{c-}"/>
<path d="M-38 -72V-50" stroke="{c+}" stroke-width="5" stroke-linecap="round"/>
""", shadow=1, c="#B87B4B", c2="#8E94AE", desc="yog'och bochka")

prop("crate", 132, 88, """
<path d="M-58 -82H58V-6H-58Z" fill="{c--}"/>
<rect x="-64" y="-84" width="128" height="22" rx="4" fill="{c}"/><rect x="-64" y="-56" width="128" height="22" rx="4" fill="{c}"/><rect x="-64" y="-28" width="128" height="22" rx="4" fill="{c}"/>
<path d="M-40 -74H-12M8 -76H36M-34 -45H18M-30 -16H0M14 -18H38" stroke="{c-}" stroke-width="3" stroke-linecap="round"/>
<rect x="-66" y="-88" width="18" height="88" rx="4" fill="{c+}"/><rect x="48" y="-88" width="18" height="88" rx="4" fill="{c-}"/>
<circle cx="-57" cy="-73" r="3" fill="{c--}"/><circle cx="-57" cy="-45" r="3" fill="{c--}"/><circle cx="-57" cy="-17" r="3" fill="{c--}"/><circle cx="57" cy="-73" r="3" fill="{c--}"/><circle cx="57" cy="-45" r="3" fill="{c--}"/><circle cx="57" cy="-17" r="3" fill="{c--}"/>
<rect x="-16" y="-78" width="32" height="9" rx="4" fill="{c--}"/>
""", shadow=1, c="#CF9F69", desc="yog'och yashik; mevalarni ORQASIGA y=-80 dan qo'ying")

prop("sack", 104, 118, """
<path d="M-12 -92C-26 -98 -32 -110 -26 -116C-16 -112 -10 -118 0 -115C10 -118 18 -112 26 -116C32 -110 26 -98 12 -92Z" fill="{c+}"/><path d="M6 -92C10 -100 10 -108 8 -116C16 -115 20 -114 26 -116C32 -110 26 -98 12 -92Z" fill="{c-}"/>
<path d="M-12 -92C-20 -78 -44 -72 -49 -40C-53 -16 -48 -4 -38 -1C-20 1 20 1 38 -1C48 -4 53 -16 49 -40C44 -72 20 -78 12 -92Z" fill="{c}"/>
<path d="M12 -92C20 -78 44 -72 49 -40C53 -16 48 -4 38 -1C32 0 24 0 16 0C32 -20 32 -52 18 -70C12 -78 6 -84 4 -92Z" fill="{c-}"/>
<rect x="-17" y="-97" width="34" height="9" rx="4" fill="{c2}"/><path d="M12 -92C18 -86 22 -82 22 -74" stroke="{c2}" stroke-width="4" stroke-linecap="round" fill="none"/>
<path d="M-12 -82C-16 -74 -24 -70 -28 -62M-2 -82C-2 -76 -6 -70 -6 -64" stroke="{c--}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".6"/>
<path d="M-24 -42L-4 -46L0 -24L-20 -20Z" fill="{c+}"/><path d="M-24 -42L-4 -46L0 -24L-20 -20Z" stroke="{c--}" stroke-width="3" stroke-dasharray="4 4" fill="none"/>
""", hold=(0, -102), shadow=1, c="#D3AC78", c2="brown", desc="bog'langan qop")

prop("bucket", 92, 102, """
<path d="M-40 -60C-40 -108 40 -108 40 -60" stroke="#8E94AE" stroke-width="5" fill="none"/><path d="M-14 -96H14" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>
<path d="M-42 -60H42L32 -6C31 -2 29 0 25 0H-25C-29 0 -31 -2 -32 -6Z" fill="{c}"/>
<path d="M22 -60H42L32 -6C31 -2 29 0 25 0H12C20 -20 24 -40 22 -60Z" fill="{c-}"/>
<path d="M-39 -44H39L38 -36H-38Z" fill="{c--}" opacity=".45"/>
<ellipse cx="0" cy="-60" rx="44" ry="9" fill="{c+}"/><ellipse cx="0" cy="-59" rx="37" ry="6" fill="{c3}"/><path d="M-22 -60C-14 -62 -4 -62 4 -60" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" fill="none" opacity=".8"/>
<circle cx="-40" cy="-58" r="5" fill="#8E94AE"/><circle cx="40" cy="-58" r="5" fill="#8E94AE"/><path d="M-28 -30L-24 -12" stroke="{c++}" stroke-width="5" stroke-linecap="round" opacity=".8"/>
""", hold=(0, -96), c="blue", c2="cream", c3="#9ED2F5", desc="chelak; c3 — ichidagi suv")
