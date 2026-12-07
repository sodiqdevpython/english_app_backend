# Speaking AI — AI bilan ovozli suhbat moduli

## Qisqacha

Bu ingliz tilini o'rganuvchilar uchun mobil ilovaning yangi qismi. O'quvchi tanlangan mavzu bo'yicha AI bilan ingliz tilida **ovozli suhbat** qiladi. Suhbat tugagach, **grammatika, so'z boyligi, talaffuz va ravonlik** bo'yicha o'zbek tilida hisobot oladi.

- **Foydalanuvchilar:** o'zbek tilida so'zlashuvchi, B2 atrofidagi ingliz tili o'rganuvchilar. Ular gapirganda xato qiladi va noto'g'ri talaffuz qiladi. Tizim aynan shu xatolarni ushlab qolishi kerak.
- **Hajm:** boshida ~50 foydalanuvchi, har biri kuniga ~20 daqiqa.
- **Backend:** Django va Django REST Framework. Kontent va sozlamalar Django admin orqali, kod yozmasdan boshqariladi.
- **Mobil ilova:** Flutter (iOS va Android).
- **Asosiy maqsad:** yuqori aniqlik va iloji boricha past narx.

---

## 1. Umumiy ilova va bu modulning o'rni

Umumiy ilovada to'rtta asosiy bo'lim bor:

- **Bosh sahifa** — kunlik o'qish uchun boshlang'ich nuqta.
- **Kurslar** — video darslar, mashqlar va testlar.
- **Lug'at** — shaxsiy vizual lug'at va takrorlash.
- **Speaking** — hozircha video **shadowing**, ya'ni videodagi gaplarni jumlama-jumla tinglab takrorlash.

**AI suhbat** yangi tab qo'shmaydi. U **Speaking** bo'limi ichida shadowing yonida ikkinchi mashq turi bo'ladi. Ilovaning umumiy dizayn tizimi (iris rang, Liquid Glass uslubidagi boshqaruv elementlari, mikrofon "orb"i) bu modulda ham ishlatiladi.

Muhim eslatma: ilovaning asl dizayn brifida Speaking "faqat shadowing" deb belgilangan edi. AI suhbat — keyin qo'shilgan yangi qism.

---

## 2. Muammo va yechim

**Muammo.** O'quvchiga gapirish amaliyoti kerak, lekin jonli suhbatdosh har doim topilmaydi. Gapirgandagi xatolarini esa hech kim tahlil qilib bermaydi.

**Yechim.** O'quvchi AI bilan erkin gaplashadi. Suhbat paytida AI o'quvchini to'xtatmaydi va xatosini tuzatmaydi, chunki u gapirishdan qo'rqmasligi kerak. Xatolar suhbat tugagach, alohida hisobotda tushuntiriladi.

---

## 3. Asosiy tamoyillar (o'zgartirilmaydi)

1. **Nutqni matnga aylantirish (STT) ikki xil vazifada ishlatiladi.**
   - **Suhbat paytida** tezlik muhim. Ozgina noaniqlik zarar qilmaydi, chunki AI baribir ma'noni tushunadi.
   - **Baholashda** aniqlik muhim. Matn **so'zma-so'z (verbatim)** bo'lishi kerak: o'quvchining grammatik xatolari, "um/uh" kabi to'ldiruvchi so'zlari, noto'g'ri shakllari saqlanib qolishi shart. Ko'p zamonaviy STT modellari xatolarni "tuzatib" yozadi, bu baholash uchun yaroqsiz.
2. **Lokal birinchi, bulut zaxira.** STT avval ishlab chiquvchining noutbukidagi Whisper modelida bepul bajariladi. Noutbuk o'chiq yoki band bo'lsa, so'rov avtomatik ravishda Groq'dagi Whisper'ga yuboriladi. O'quvchi farqni sezmaydi.
3. **Har bir tashqi servis almashtiriladigan bo'ladi.** STT, AI modeli va ovoz chiqarish (TTS) alohida, almashtirsa bo'ladigan qism sifatida quriladi. Provayder yoki model Django admin'dagi sozlama orqali o'zgartiriladi.
4. **Suhbat paytida xato tuzatilmaydi.** AI faqat to'g'ri shaklni tabiiy ravishda qayta aytib o'tadi (recast). To'liq tahlil suhbatdan keyin beriladi.
5. **Barcha API kalitlar faqat serverda turadi.** Mobil ilova faqat o'z backendi bilan gaplashadi.

---

## 4. Suhbat rejimlari

### A rejim — "ratsiya" (birinchi bosqichda quriladi)

O'quvchi mikrofon tugmasini bosib turib gapiradi va qo'yib yuboradi. AI javobi 1.5–3 soniyada keladi.

Bitta suhbat qanday o'tadi:

1. O'quvchi Speaking bo'limida mavzu tanlaydi (masalan, "Sayohat").
2. Server yangi suhbat ochadi. AI birinchi savolni beradi va telefon uni ovoz chiqarib o'qiydi.
3. O'quvchi tugmani bosib turib javob beradi va qo'yib yuboradi.
4. Telefon yozilgan audioni serverga yuboradi.
5. Server audioni matnga aylantiradi: avval noutbukda, kerak bo'lsa Groq'da.
6. Server shu matnni va oldingi suhbat tarixini AI modeliga (Claude Haiku) beradi. AI qisqa javob yozadi.
7. Javob matni telefonga qaytadi va telefonning o'zi uni ovoz chiqarib o'qiydi.
8. 3–7 qadamlar suhbat tugaguncha takrorlanadi.
9. O'quvchi "Tugatish"ni bosadi. Server fonda hisobot tayyorlaydi. Hisobot tayyor bo'lgach, telefonga bildirishnoma keladi.

### B rejim — jonli qo'ng'iroq (keyingi bosqichda)

ChatGPT voice kabi ishlaydi: tugma yo'q, o'quvchi erkin gapiradi va AI gapirayotganda uni bo'lishi ham mumkin. Ovoz uzluksiz oqim bo'lib **LiveKit** orqali uzatiladi. AI javobini serverda **Kokoro** modeli ovozga aylantiradi. Suhbat davomida o'quvchi audiosi yozib boriladi va hisobot qismi A rejim bilan bir xil ishlaydi. Bu rejim premium funksiya sifatida rejalashtirilgan.

---

## 5. Tizim qismlari va ularning vazifasi

**Mobil ilova (Flutter)**
- O'quvchi ovozini yozadi: m4a formatida, 16 kHz, mono.
- Audioni serverga yuboradi.
- AI javobini telefonning o'rnatilgan ovoz sintezi (TTS) bilan o'qib beradi.
- Suhbatni matn ko'rinishida ko'rsatadi.
- Hisobotni chiroyli ko'rinishda ko'rsatadi.

**Asosiy server — VPS (4 yadro, 8 GB RAM)**
- Django va DRF: API va admin panel.
- STT tanlovchi: audioni noutbukka yoki Groq'ga yo'naltiradi.
- AI bilan aloqa: Claude'ga so'rov yuboradi.
- Fon vazifalari (Celery + Redis): hisobot tayyorlash va talaffuz tahlili.
- PostgreSQL ma'lumotlar bazasi va audio fayllar ombori.
- B rejimda: LiveKit server va Kokoro ovoz modeli.

**Noutbuk — STT ishchisi (birinchi tanlov, bepul)**
- Intel i7-11800H, 16 GB RAM, NVIDIA RTX 3050 Laptop (4 GB video xotira), Windows + WSL2.
- Whisper large-v3-turbo modeli GPU'da ishlaydi. Taxminan 1.5 GB video xotira va 1.5 GB RAM oladi.
- Kichik alohida servis sifatida ishlaydi va faqat ikki narsani qiladi: audioni matnga aylantiradi va "ishlayapman" degan holat haqida javob beradi.
- Internetga `https://sodiqdevpython.ux.live` tunneli orqali chiqadi.
- Past ustuvorlikda ishlaydi, shuning uchun noutbuk egasi bir vaqtda o'z ishini bemalol qila oladi.

**Groq (zaxira STT, pullik, juda arzon)**
- Bulutdagi Whisper large-v3. Faqat noutbuk javob bermaganda ishlatiladi.

**Claude Haiku 5.5 (AI modeli)**
- Suhbatda AI javoblarini yozadi va suhbatdan keyin hisobot tuzadi.
- API kaliti Claude obunasidan alohida, platform.claude.com'da olinadi.

**wav2vec2 fonema modeli (talaffuz tahlili, serverda CPU'da)**
- Model nomi: facebook/wav2vec2-lv-60-espeak-cv-ft.
- So'zlarni emas, aslida aytilgan **tovushlarni** taniydi. Ichida til modeli yo'qligi uchun o'quvchi xatosini "tuzatib" yubormaydi.

---

## 6. STT qanday ishlaydi: avval noutbuk, keyin Groq

**Almashish qoidalari:**
- Server har 15 soniyada noutbukning ishlayotganini tekshiradi.
- Noutbuk ishlayotgan bo'lsa, audio unga yuboriladi.
- Noutbuk 2 soniyada ulanmasa, xato qaytarsa yoki belgilangan vaqtda javob bermasa, **o'sha so'rov darhol Groq'ga** yuboriladi. Noutbuk 30 soniyaga "o'chiq" deb belgilanadi va keyin yana tekshiriladi.
- Groq ham ishlamasa, bir marta qayta urinadi. Kelajakda uchinchi zaxira (masalan, OpenAI) qo'shish mumkin.
- Har bir natijada qaysi provayder ishlagani va qancha vaqt ketgani saqlanadi.
- Admin panelda noutbukni butunlay o'chirib qo'yish mumkin. Shunda hamma so'rov Groq'ga ketadi.
- Noutbuk egasi GPU'ni boshqa ishga ishlatmoqchi bo'lsa (o'yin, montaj), ishchini to'xtatadi va trafik o'zi Groq'ga o'tadi.

**Ikki ish rejimi:**
- **Suhbat rejimi:** tez ishlaydi, kutish chegarasi ~8 soniya.
- **Verbatim rejimi:** sekinroq, lekin aniqroq ishlaydi. Har bir so'zning boshlanish va tugash vaqtini qaytaradi. Whisper'ga "um, uh" kabi so'zlar bor namunaviy matn beriladi, shunda u bunday so'zlarni tashlab yubormaydi. Kutish chegarasi ~60 soniya.

**Natija har doim bir xil ko'rinishda qaytadi:** to'liq matn, so'zlar ro'yxati (vaqtlari va ishonch darajasi bilan), audio davomiyligi, ishlagan provayder nomi va ketgan vaqt. Groq so'zlar uchun ishonch darajasini bermaydi, bu holatda u bo'sh qoladi.

---

## 7. AI suhbatdosh qanday o'zini tutadi

- B2–C1 darajasidagi tabiiy ingliz tilida gapiradi.
- Har safar 1–3 qisqa jumla aytadi va bitta ochiq savol beradi. Javob ovoz chiqarib o'qilgani uchun unda ro'yxat, markdown va emoji bo'lmaydi.
- Xato tuzatmaydi va suhbatni to'xtatmaydi. O'quvchi aniq xato qilsa, to'g'ri shaklni tabiiy ravishda qayta aytadi. Masalan, o'quvchi "I goed to park" desa, AI "Oh, you went to the park? Nice!" deydi.
- O'quvchi qiynalsa, savolni soddalashtiradi.
- Mavzudan chetga chiqilsa, suhbatni yumshoq qilib mavzuga qaytaradi.
- O'quvchining oldingi hisobotlarida ko'p takrorlangan xatolarini biladi va suhbatni o'sha mavzularga burib, mashq qildiradi.
- Suhbat tarixidan oxirgi ~20 ta navbat yuboriladi.
- Narxni kamaytirish uchun doimiy matnlar (asosiy ko'rsatma va mavzu matni) keshlanadi (prompt caching).
- Asosiy ko'rsatma matni (system prompt) admin panelda tahrirlanadi.

---

## 8. Ovoz chiqarish (TTS)

- **A rejimda** AI javobini telefonning o'rnatilgan ovoz sintezi o'qiydi: bepul, internetsiz va darhol ishlaydi. Emotsiyasi yo'q, lekin talaffuzi aniq. Til o'rganuvchi uchun bu muhimroq.
- Ovoz tili en-US yoki en-GB, o'quvchi sozlamalarda tanlaydi. Tezlik biroz sekinroq qilib sozlanadi.
- iPhone'da yuqori sifatli ("Enhanced" yoki "Premium") ovoz o'rnatilmagan bo'lsa, ilova uni yuklab olishni taklif qiladi.
- **B rejimda** ovozni serverda Kokoro yaratadi. Bu bepul va ochiq model.
- Kelajakda premium tarif uchun emotsiyali bulutli ovoz qo'shish mumkin.

---

## 9. Suhbatdan keyingi hisobot

O'quvchi "Tugatish"ni bosganda server fonda ishlay boshlaydi va 1–3 daqiqada hisobot tayyorlaydi.

**Tahlil bosqichlari:**
1. **Aniq transkript.** O'quvchining har bir gapi Whisper'dan verbatim rejimida qayta o'tkaziladi. Suhbat paytidagi tez transkript baholash uchun ishlatilmaydi.
2. **Ravonlik.** So'zlarning vaqtidan quyidagilar hisoblanadi: gapirish tezligi (daqiqasiga so'z), 0.5 soniyadan uzun pauzalar soni, "um/uh/like" kabi so'zlar soni, pauzasiz gapirilgan o'rtacha so'zlar soni.
3. **Talaffuz.**
   - wav2vec2 modeli audiodan aslida aytilgan tovushlarni (IPA) aniqlaydi.
   - espeak-ng dasturi transkriptdagi so'zlar qanday talaffuz qilinishi kerakligini (IPA) beradi.
   - Ikkalasi solishtiriladi va har bir so'zda qaysi tovush almashgani, tushib qolgani yoki ortiqcha qo'shilgani topiladi.
   - Whisper ishonch darajasi past bo'lgan so'zlar ham "noaniq talaffuz" deb belgilanadi.
4. **Grammatika va so'z boyligi.** Claude transkriptni o'qib xatolarni topadi, to'g'ri variantni beradi va o'zbek tilida qisqa tushuntirish yozadi.
5. Hammasi bitta hisobotga yig'iladi va saqlanadi. O'quvchiga bildirishnoma yuboriladi.

**Hisobotda nimalar bo'ladi:**
- To'rtta ball (0–100): grammatika, so'z boyligi, talaffuz, ravonlik.
- Taxminiy daraja (masalan, B2).
- Ravonlik ko'rsatkichlari.
- Xatolar ro'yxati. Har birida: xato turi, suhbatning qaysi joyida bo'lgani, o'quvchi nima degani, to'g'ri varianti va o'zbekcha tushuntirish.
- Talaffuz xatolari. Har birida: so'z, kutilgan tovushlar, eshitilgan tovushlar va o'zbekcha maslahat (masalan, "th" tovushini qanday aytish).
- Suhbatda uchragan foydali yangi so'zlar.
- Kuchli tomonlar va keyingi qadamlar bo'yicha maslahat.

**Cheklov:** STT so'zni noto'g'ri eshitsa, talaffuz solishtiruvi ham xato bo'lishi mumkin. Shuning uchun talaffuz bahosi taxminiy hisoblanadi va o'quvchiga maslahat sifatida ko'rsatiladi.

**Lug'at moduli bilan bog'lanish (taklif):** hisobotdagi so'zni bir tugma bilan shaxsiy lug'atga qo'shish mumkin. Suhbatdagi jumla ham kontekst sifatida saqlanadi.

---

## 10. Ma'lumotlar (nimalar saqlanadi)

- **Mavzu.** Inglizcha va o'zbekcha nomi, o'zbekcha tavsifi, darajasi (B1/B2/C1), muqova rasmi, AI'ning birinchi gapi, AI uchun mavzuga xos qo'shimcha ko'rsatma, tavsiya etilgan davomiylik, faolligi, tartib raqami.
- **Suhbat.** Kim gaplashgani, mavzu, rejim (A yoki B), holati (davom etmoqda, hisobot tayyorlanmoqda, tayyor, xato), boshlanish va tugash vaqti, umumiy audio davomiyligi.
- **Navbat.** Suhbatning bitta gapi. Kim gapirgani (o'quvchi yoki AI), tartib raqami, audio fayl (faqat o'quvchi uchun), tez transkript yoki AI javobi, verbatim transkript (so'zlar va vaqtlar bilan), qaysi STT ishlagani, STT va AI'ga ketgan vaqt.
- **Hisobot.** Suhbatga bog'langan to'rtta ball va to'liq hisobot mazmuni, qaysi model yaratgani.
- **AI sozlamalari.** Butun tizim uchun bitta yozuv: noutbuk yoqilganmi, noutbuk manzili, Groq modeli, verbatim uchun namunaviy matn, suhbat va hisobot modellari, ikkala system prompt, javob uzunligi, tarixdagi navbatlar soni, bitta gapning maksimal uzunligi (60 soniya), kunlik daqiqa limiti, audio saqlash muddati (30 kun).
- **Xarajatlar jurnali.** Har bir STT va AI chaqiruvi: provayder, hajm (audio soniyalari yoki tokenlar) va taxminiy narx.

---

## 11. Django admin orqali nimalar qilinadi (kod yozmasdan)

- **Mavzular:** qo'shish, tahrirlash, yoqish/o'chirish, tartibini o'zgartirish, rasm yuklash.
- **AI sozlamalari:** noutbukni yoqish/o'chirish, manzilini o'zgartirish, modellarni almashtirish, promptlarni tahrirlash, limitlarni o'zgartirish.
- **Suhbatlar:** har bir suhbatni ko'rish (barcha gaplar bir jadvalda, o'quvchi audiosini tinglash), qaysi STT ishlagani va kechikishlarni ko'rish.
- **Hisobotlar:** ballar va to'liq hisobotni ko'rish. Kerak bo'lsa, tanlangan suhbatlar uchun hisobotni qayta yaratish.
- **Xarajatlar:** kunlik xarajat va noutbuk/Groq ulushini ko'rish.

---

## 12. Server imkoniyatlari (API, mazmunan)

Mobil ilova serverdan quyidagilarni so'ray oladi. Hammasi foydalanuvchi tokeni (JWT) bilan ishlaydi.

- Faol mavzular ro'yxatini olish.
- Yangi suhbat boshlash. Javobda AI'ning birinchi gapi qaytadi.
- Bitta gapni yuborish: audio yuboriladi, o'quvchi gapining matni va AI javobi qaytadi.
- Suhbatni tugatish va hisobot tayyorlashni boshlash.
- Hisobotni olish: tayyor bo'lmasa "tayyorlanmoqda" holati, tayyor bo'lsa hisobotning o'zi qaytadi.
- O'quvchining oldingi suhbatlari ro'yxatini olish.
- B rejim uchun jonli xonaga ulanish ruxsatini (token) olish.

**Xato holatlari:**
- audio juda uzun;
- kunlik limit tugagan;
- STT vaqtincha ishlamayapti;
- AI vaqtincha ishlamayapti;
- ruxsat yo'q.

Har bir xato uchun ilovaga tushunarli o'zbekcha xabar qaytariladi.

---

## 13. Mobil ilova (Flutter)

**Ekranlar:**
- **Mavzular** (Speaking bo'limi ichida): mavzular rasm, nom, daraja va taxminiy vaqt bilan. Pastda oldingi suhbatlar va ularning hisobotlariga havolalar.
- **Suhbat:** yuqorida mavzu nomi va vaqt, o'rtada AI va o'quvchi gaplari matn ko'rinishida, pastda katta mikrofon "orb"i va "Tugatish" tugmasi.
- **Hisobot:** to'rtta ball, xatolar ro'yxati ("aytilgan → to'g'risi" va tushuntirish), talaffuz kartalari (so'zni tinglash tugmasi bilan), so'zni lug'atga qo'shish tugmasi.

**Mikrofon holatlari:** kutish → yozish (ovoz to'lqini ko'rinadi) → yuborish → AI gapirmoqda → yana kutish.
- Juda qisqa bosish (yarim soniyadan kam) hisobga olinmaydi.
- AI gapirayotganda tugma bosilsa, AI ovozi to'xtaydi va yozish boshlanadi.
- Mikrofonga ruxsat berilmagan bo'lsa, tushuntirish va telefon sozlamalariga o'tish tugmasi ko'rsatiladi.
- Internet uzilsa, yozilgan gap yo'qolmaydi va "Qayta yuborish" tugmasi chiqadi.

**Tavsiya etilgan Flutter paketlari:**
- record — ovoz yozish;
- flutter_tts — ovoz chiqarish;
- dio — server bilan aloqa;
- flutter_riverpod — holat boshqaruvi;
- permission_handler — mikrofon ruxsati;
- firebase_messaging — bildirishnomalar;
- livekit_client — B rejim uchun.

---

## 14. Xavfsizlik va maxfiylik

- Noutbuk tunneli ochiq internetda turadi. Shuning uchun noutbukdagi servis faqat maxfiy kalit bilan kelgan so'rovlarga javob beradi, qolganlarini rad etadi.
- Noutbuk servisiga daqiqasiga so'rovlar soni va fayl hajmi bo'yicha cheklov qo'yiladi.
- Groq, Claude va boshqa kalitlar faqat serverda saqlanadi.
- Foydalanuvchilar tokenlar orqali kiradi. Jonli rejim ruxsatlari qisqa muddatli bo'ladi.
- O'quvchi audiolari 30 kun saqlanadi, keyin avtomatik o'chiriladi. Transkript va hisobotlar qoladi.
- Ilovada ovoz yozishga rozilik so'raladi va maxfiylik siyosati ko'rsatiladi.
- Ma'lumotlar bazasining har kecha zaxira nusxasi olinadi.

---

## 15. Davriy ishlar va kuzatuv

**Server o'zi muntazam bajaradigan ishlar:**
- har 15 soniyada noutbukni tekshirish;
- har kecha eski audiolarni o'chirish;
- har kecha kunlik xarajatni hisoblash.

**Kuzatib boriladigan ko'rsatkichlar:**
- STT qancha qismi noutbukda, qancha qismi Groq'da bajarilgani;
- STT va AI javob vaqti (maqsad: A rejimda bitta navbat 3 soniyadan kam);
- kunlik xarajat;
- navbatda kutayotgan hisobotlar soni.

**Ogohlantirishlar (masalan, Telegram bot orqali):**
- noutbuk 1 soatdan ko'p o'chiq turgan bo'lsa;
- Groq ketma-ket 5 marta xato qaytarsa;
- kunlik xarajat belgilangan chegaradan oshsa.

---

## 16. Xarajatlar

Hisob: 50 foydalanuvchi × kuniga 20 daqiqa ≈ oyiga 500 soat audio.

| Qism | Oyiga |
| --- | --- |
| STT — Groq (eng yomon holat: noutbuk umuman ishlamasa) | ~$20 |
| AI — Claude Haiku 5.5 (suhbat + hisobot) | ~$18 |
| Ovoz — telefon | $0 |
| Server (VPS) | Mavjud tarif |
| **Jami, A rejim** | **≤ ~$38** |
| B rejim qo'shilsa | +~$75 gacha |

- Noutbuk qancha ko'p ishlasa, STT xarajati shuncha kamayadi.
- Claude uchun mavjud $100 API krediti 5 oydan ko'proqqa yetadi.
- **Groq:** sinov bosqichida bepul tarif yetadi, karta kerak emas. Ishga tushirishdan oldin pullik tarifga o'tiladi: xalqaro Visa yoki Mastercard kerak bo'ladi. Konsolda oylik ~$30 xarajat chegarasi qo'yiladi.

---

## 17. Bosqichlar

1. **Prototip:** mavzular va admin panel, noutbuk + Groq STT, Claude bilan suhbat, Flutter'da mavzular va suhbat ekranlari (A rejim).
2. **Hisobot:** fonda tahlil (verbatim transkript, ravonlik, talaffuz, grammatika), hisobot ekrani, bildirishnoma. Natijalarni 20–30 ta haqiqiy yozuvda qo'lda tekshirish.
3. **Ishga tushirish:** 50 foydalanuvchiga ochish, limitlar, xarajat va tezlikni kuzatish, Groq pullik tarifiga o'tish.
4. **Jonli rejim:** LiveKit va Kokoro bilan B rejim.
5. **Keyinroq:** yig'ilgan yozuvlarda Whisper'ni o'z o'quvchilarimiz nutqiga moslab qo'shimcha o'qitish (fine-tune). Aniqlikni eng ko'p oshiradigan qadam shu bo'ladi.

---

## 18. Boshqa AI yoki dasturchi uchun ko'rsatmalar

**Bu qarorlar qabul qilingan, ularni o'zgartirmang:**
- backend: Django + DRF; fon vazifalari: Celery + Redis; baza: PostgreSQL;
- mobil: Flutter;
- STT: avval noutbukdagi Whisper, zaxira Groq Whisper;
- AI: Claude Haiku 5.5;
- talaffuz: wav2vec2 fonema modeli + espeak-ng;
- A rejimda TTS telefonning o'zida.

**Muhim talablar:**
- Baholash uchun transkript albatta so'zma-so'z bo'lsin, o'quvchi xatolari tuzatilmasin.
- Suhbat paytida AI xato tuzatmasin.
- Mavzular, promptlar, modellar va limitlar kod o'zgartirmasdan admin panel orqali boshqarilsin.
- Har bir tashqi servis almashtiriladigan bo'lsin.
- Noutbuk o'chganda tizim to'xtamasin.
- Hech qanday kalit mobil ilovaga tushmasin.

**Hali hal qilinmagan savollar:**
- AI suhbat Speaking bo'limida shadowing bilan qanday joylashadi: yuqorida almashtirgich bo'ladimi yoki bitta lentada alohida bo'lim?
- Kunlik limit 30 daqiqa yetarlimi?
- Ballar va taxminiy darajani o'quvchiga qanchalik ko'rsatamiz va ularning taxminiy ekanini qanday tushuntiramiz?
- Groq O'zbekiston kartasini qabul qilmasa, zaxira provayder qaysi bo'ladi?
