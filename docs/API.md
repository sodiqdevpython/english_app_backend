# Speaking AI — API kontrakti (v1)

Base URL: `http://77.216.183.223:8100/api/v1` (VPS). Barcha so'rovlar (auth'dan tashqari) `Authorization: Bearer <access JWT>` bilan.

Xato javoblari doim bir xil ko'rinishda:

```json
{"code": "audio_too_long", "detail": "Audio juda uzun. Bitta gap 60 soniyadan oshmasligi kerak."}
```

| code | HTTP | Ma'nosi |
| --- | --- | --- |
| `audio_too_long` | 413 | audio juda uzun |
| `audio_too_short` | 400 | audio juda qisqa yoki bo'sh |
| `daily_limit_reached` | 429 | kunlik daqiqa limiti tugagan |
| `stt_unavailable` | 503 | STT vaqtincha ishlamayapti |
| `ai_unavailable` | 503 | AI vaqtincha ishlamayapti |
| `not_authenticated` / `permission_denied` | 401 / 403 | ruxsat yo'q |
| `conversation_closed` | 409 | suhbat allaqachon tugagan |
| `ielts_not_expected` | 409 | IELTS: hozir javob kutilmayapti (qism orasida) yoki keyingi qismga o'tib bo'lmaydi |
| `ielts_unavailable` | 503 | IELTS savollar bazasi bo'sh |
| `live_unavailable` | 503 | B rejim sozlanmagan yoki admin'da o'chirilgan |
| `live_not_allowed` | 403 | B rejim faqat premium foydalanuvchilar uchun |
| `live_wrong_mode` | 400 | jonli token A rejimdagi suhbatga so'raldi |
| `not_found` | 404 | topilmadi |
| `validation_error` | 400 | noto'g'ri ma'lumot |

### Xabarlar tili

Ilova har bir so'rovda `Accept-Language: en` yoki `Accept-Language: uz` yuboradi (ilovaning o'z tili; yangi
o'rnatilgan ilovada — `en`). Server shu tilda qaytaradi:

- xato xabarlarini (`detail`, `fields` ichidagi matnlar);
- o'zi yasaydigan yorliqlarni: takrorlash muddati (`label_uz`, `next_review_label`: «ertaga» / «tomorrow»,
  «2 kundan so‘ng» / «in 2 days»), suhbat nomi (`title`: «Erkin suhbat» / «Free talk»), hisobotdagi doimiy izoh
  (`disclaimer_uz`), so'z yaratish xatosi (`error.message_uz`).

Maydon nomlari o'zgarmagan (`*_uz` — tarixiy nom, ichidagi matn so'rov tilida). Sarlavha bo'lmasa (eski ilova) yoki
boshqa til bo'lsa — o'zbekcha, avvalgidek. O'quv kontenti ikki tilga o'tkazilmagan: so'z ma'nolari, tarjimalar, AI
izohlari (`summary_uz`, `strengths_uz`, …), kurs matnlari o'zbekcha qoladi. Kod: `speaking/lang.py`
(`LanguageMiddleware`, `tr(uz, en)`); har bir `AppError` da `message` (o'zbekcha) va `message_en`.

## Auth

- `POST /auth/register/` `{"username","password"}` → `{"id","username"}` (sinov uchun)
- `POST /auth/token/` `{"username","password"}` → `{"access","refresh"}`
- `POST /auth/token/refresh/` `{"refresh"}` → `{"access"}`

## Mavzular

`GET /speaking/topics/` →

```json
[{"id": 1, "title_en": "Travel", "title_uz": "Sayohat", "description_uz": "...", "level": "B2",
  "cover_image": "http://.../media/topics/travel.jpg", "duration_minutes": 10, "order": 1}]
```

## Mavzu bo'yicha mashq

`GET /speaking/practice-topics/` → har bir qism (Part 1/2/3) uchun 20 tadan tayyor mavzu, so'z va collocation'lari
bilan (bitta so'rovda, sahifalanmaydi):

```json
[{"id": 3, "part": 1, "title": "Hometown", "title_uz": "Tug'ilgan shahar", "questions": 6, "cue_card": "",
  "words": [{"text": "bustling", "meaning_uz": "gavjum, serharakat"}],
  "collocations": [{"text": "a close-knit community", "meaning_uz": "ahil mahalla"}],
  "times": 2, "band": 6.5}]
```

- `questions` — mashqda beriladigan savollar soni (Part 2: kartochka + qisqa savollar); `cue_card` — faqat Part 2;
- har bir mavzuda 20 ta so'z va 10 ta collocation/ibora (admin: «Mashq mavzulari»; manba: `speaking/seed/topic_bank.py`);
- `times` / `band` — o'quvchi shu mavzuni necha marta yakunlagani va oxirgi natijasi (bo'lmasa 0 / `null`).

Mashq `POST /speaking/conversations/` `{"kind": "topic", "practice_topic_id": 3}` bilan boshlanadi (pastda).

## Suhbat

Uch xil suhbat bor (`kind`):

- `free` — **erkin suhbat**: mavzu oldindan berilmaydi, o'quvchi xohlagan narsasi haqida gapiradi, javobni Claude yozadi;
- `ielts` — **IELTS Speaking imtihoni**: Part 1 → Part 2 → Part 3. Savollar **«Mavzular» bo'limidagi mavzulardan**
  (`/speaking/practice-topics/`) tasodifiy tanlanadi: Part 1 — bitta ochilish mavzusi + 2 ta mavzu, Part 2 — bitta
  kartochka, Part 3 — shu kartochkaning muhokamasi («Mavzular»da u bo'lmasa — boshqa Part 3 mavzusi). Savollar tayyor
  skript, tushgan mavzularning so'zlari ham beriladi (`hints`). O'quvchi gapidan keyin imtihonchi nima qilishini AI hal qiladi
  (pastda «Savolni qaytarish»); uzun gap aniq javob — unda AI'dan so'ralmaydi, keyingi savol darhol keladi;
- `topic` — **mavzu bo'yicha mashq**: o'quvchi mavzuni o'zi tanlaydi (`practice_topic_id`), shu mavzuning savollari
  beriladi (bitta qism: Part 1 — 6 ta savol, Part 2 — kartochka + 2 ta qisqa savol, Part 3 — 6 ta savol). Imtihon
  kabi tayyor skript (`ielts` holati shu ko'rinishda keladi, `part_done` bo'lmaydi), oxirgi javobdan keyin baholanadi.

`POST /speaking/conversations/` `{"kind": "free"}`, `{"kind": "ielts"}` yoki
`{"kind": "topic", "practice_topic_id": 3}` → 201
(eski ilovalar `{"topic_id": 1}` yuboradi — mavzuli erkin suhbat, `topic` to'ladi)

```json
{"id": 12, "kind": "ielts", "title": "IELTS Speaking", "topic": null, "mode": "A", "status": "active",
 "started_at": "2026-12-22T10:00:00Z", "ended_at": null, "total_audio_seconds": 0,
 "band": null, "parts": [], "scores": null,
 "turns": [{"id": 50, "order": 0, "role": "ai", "part": 1,
            "text": "Hello, and welcome to your speaking test. ... Let's talk about your hometown. Where is your hometown?",
            "vocab": [], "created_at": "..."}],
 "has_report": false,
 "practice_topic": null,
 "hints": {"words": [{"text": "bustling", "meaning_uz": "gavjum, serharakat", "topic": 3}],
           "collocations": [{"text": "a close-knit community", "meaning_uz": "ahil jamoa", "topic": 3}],
           "mine": [{"text": "hectic", "meaning_uz": "tig'iz, band"}]},
 "ielts": {"part": 1, "stage": "answer", "next_part": null, "question": 1, "questions": 11,
           "cue_card": null, "prep_seconds": 0, "speak_seconds": 0, "topic": 3}}
```

`practice_topic` — mavzu bo'yicha mashqda `{"id", "part", "title", "title_uz"}` (`title` = «Hometown · Part 1»).

`hints` — suhbat paytida ekranda turadigan **maslahat so'zlar** (har biri `{"text", "meaning_uz"}`), suhbat boshida
bir marta belgilanadi:

- `words`, `collocations` — mavzu bo'yicha mashqda shu mavzuning 20 ta so'zi va 10 ta collocation'i (iborasi).
  IELTS imtihonida — tushgan **har bir** mavzuning so'zlari, har birida `topic` (mashq mavzusi id'si): ilova
  ulardan `ielts.topic`ga teng bo'lganlarini, ya'ni hozirgi savol mavzusinikini ko'rsatadi;
- `mine` — o'quvchi lug'at bo'limida **hozir yodlayotgan** so'zlardan 8 tagacha (o'zlashtirilmaganlari; yetmasa
  saqlab qo'ygan so'zlaridan). Erkin suhbatda Claude shu so'zlarni vaqti-vaqti bilan o'zi ishlatadi
  (`prompts.LEARNER_WORDS_BLOCK`).

Har bir gapdagi (`turns[]`, `user_turn`, `ai_turn`) `vocab` — shu gapda ishlatilgan maslahat so'zlar:
`[{"text": "hectic", "meaning_uz": "tig'iz, band", "match": "hectic"}]`. `match` — so'zning gapdagi aynan ko'rinishi
("commuting", "had a really hectic schedule"): ilova AI gapida shu bo'lakni ajratib, tarjimasini ko'rsatadi, o'quvchi
gapida esa so'zni «ishlatildi» deb belgilaydi. So'z shakllari (-s, -ed, -ing, noto'g'ri fe'llar) va ibora ichidagi
qo'shimcha so'zlar hisobga olinadi (`speaking/services/hints.py`). Ilova ekrandagi so'zni o'quvchi aytgan zahoti
yashil qiladi va keyingi savol kelguncha shunday qoldiradi; yangi savolda hammasi yana oddiy ko'rinishga qaytadi.

`ielts` — imtihon yoki mashq holati (erkin suhbatda `null`). U har bir javobda ham qaytadi:

| `stage` | ma'nosi | ilova nima qiladi |
|---|---|---|
| `answer` | oddiy savolga javob kutilmoqda | tinglaydi, 4 s jimlikdan keyin yuboradi |
| `long` | Part 2 uzun javobi | `cue_card`ni ko'rsatadi, `prep_seconds` (60) tayyorgarlik, so'ng `speak_seconds` (120) gacha tinglaydi; jimlikda yubormaydi |
| `part_done` | `part` tugadi, navbatda `next_part` | «Keyingi qism» yoki «Tugatib, baho olish» |
| `finished` | imtihon tugadi, baholash boshlandi | natija ekraniga o'tadi |

`question` / `questions` — shu qism ichidagi savol tartibi. Part 1: 11 ta savol (3 ta mavzu), Part 2: kartochka +
1 ta qisqa savol, Part 3: 5 ta savol. Juda qisqa javobdan keyin imtihonchi bir marta «yana ayting» deydi.
Oxirgi 6 ta imtihonda tushgan mavzular qayta tushmaydi. `topic` — hozirgi savol qaysi mashq mavzusidan
(imtihonda; mavzu bo'yicha mashqda `null`).

**Savolni qaytarish (`ielts` va `topic`).** O'quvchi javob bermay «savolni qaytaring», «tushunmadim», «bu so'z nima
degani?» desa, keyingi savolga o'tilmaydi: `ai_turn.text` — o'sha savolning qaytarilgani yoki sodda so'zlar bilan
tushuntirilgani, `ielts.question` va `ielts.stage` o'zgarmaydi (Part 2 kartochkasida `prep_seconds` qayta
berilmaydi — 0). «Bilmayman, keyingisi» desa imtihonchi «No problem, let's move on. …» deb keyingi savolni beradi.
Gap javobmi yoki shunday so'rovmi — buni AI (Claude Haiku, ~1 soniya) hal qiladi; 35 so'zdan uzun gap so'rovsiz
javob deb olinadi. Bitta savol ko'pi bilan 3 marta qaytariladi/tushuntiriladi, so'ng imtihonchi davom etadi. AI
javob bermasa mashq to'xtamaydi: eng aniq «repeat / pardon / don't understand» iboralarigina taniladi, qolgani javob.
Ilova uchun hech narsa o'zgarmaydi: u `ai_turn`ni ko'rsatib o'qiydi va `ielts` holatiga qaraydi.

`POST /speaking/conversations/{id}/turns/` — bitta gap, ikki xil ko'rinishda:

1. **Matn (amaldagi ilova).** Nutq telefonning o'zida matnga aylanadi (TinyASR), serverga ovoz kelmaydi va STT
   ishlamaydi. JSON:
   ```json
   {"text": "I goed to Samarkand last week.", "audio_seconds": 4.2,
    "words": [{"text": "I", "start": 0.31, "end": 0.42}, {"text": "goed", "start": 0.45, "end": 0.9}]}
   ```
   - `text` — majburiy (bo'sh bo'lsa 400 `audio_too_short`), 4000 belgigacha;
   - `audio_seconds` — gapirilgan vaqt (kunlik limit hisobi uchun; yo'q bo'lsa so'zlardan taxmin qilinadi, 0.5–300 s);
   - `words` — ixtiyoriy, so'zlar vaqtlari bilan (gap boshidan soniyalarda); saqlab qo'yiladi.
2. **Audio (eski ilovalar).** multipart: `audio` (m4a, 16 kHz, mono) — STT serverda (noutbuk); noutbuk o'chiq bo'lsa 503 `stt_unavailable`.

Javob ikkalasida bir xil:

```json
{"user_turn": {"id": 51, "order": 1, "role": "user", "part": 1, "text": "I goed to Samarkand last week", "audio_seconds": 4.2, "stt_provider": "device", "created_at": "..."},
 "ai_turn": {"id": 52, "order": 2, "role": "ai", "part": 1, "text": "What is your hometown known for?", "created_at": "..."},
 "usage": {"used_seconds_today": 340, "daily_limit_seconds": 1800},
 "status": "active",
 "ielts": {"part": 1, "stage": "answer", "next_part": null, "question": 2, "questions": 11,
           "cue_card": null, "prep_seconds": 0, "speak_seconds": 0}}
```

`part` — IELTS qismi (1, 2, 3; erkin suhbatda 0). IELTS'da qism orasida (`part_done`) gap yuborilsa:
409 `ielts_not_expected`. Imtihonning oxirgi savoliga javob berilganda `status` darhol `report_pending` bo'ladi —
`finish` chaqirish shart emas.

`POST /speaking/conversations/{id}/retry/` — **«Qayta javob berish»** (har qanday suhbat turida, faqat `active`
suhbatda; tugagan bo'lsa 409 `conversation_closed`). O'quvchining **oxirgi javobi** va undan keyingi AI gaplari
suhbatdan o'chiriladi, suhbat o'sha savolga qaytadi: AI ham, baho ham faqat yangi javobni ko'radi. Imtihonda holat
ham tiklanadi (savol raqami, «yana ayting» belgisi; javob qismni tugatgan bo'lsa — o'sha qismning oxirgi savoliga,
Part 2 kartochkasiga qaytilsa tayyorgarlik vaqti qayta berilmaydi). → 200

```json
{"removed": true,
 "conversation": {"id": 12, "status": "active", "turns": [...], "ielts": {...}, "hints": {...}},
 "usage": {"used_seconds_today": 340, "daily_limit_seconds": 1800}}
```

`conversation` — suhbatning yangi holati (`GET /speaking/conversations/{id}/` bilan bir xil); ilova oxirgi AI gapini
(savolni) qayta o'qib, mikrofonni ochadi. Faqat **eng oxirgi** javob qayta beriladi va bir marta: qaytaradigan javob
bo'lmasa `removed: false` keladi va hech narsa o'zgarmaydi (ilova savolni shunchaki qayta o'qiydi). O'chirilgan gap
vaqti kunlik limitda qoladi (`UsageCarry`). Hali yuborilmagan gapni (o'quvchi gapirayotgan payt) ilova o'zi tashlab
yuboradi — bu so'rovsiz.

`POST /speaking/conversations/{id}/next-part/` (IELTS, `stage = part_done` bo'lganda) → 201

```json
{"ai_turn": {"id": 75, "order": 23, "role": "ai", "part": 2, "text": "Now I'm going to give you a topic, ...", "created_at": "..."},
 "status": "active",
 "ielts": {"part": 2, "stage": "long", "next_part": null, "question": 1, "questions": 2,
           "cue_card": {"prompt": "Describe a book you have read recently.",
                        "points": ["what kind of book it is", "what it is about", "why you decided to read it",
                                   "and explain what you liked or disliked about it"]},
           "prep_seconds": 60, "speak_seconds": 120}}
```

`POST /speaking/conversations/{id}/finish/` → 202 `{"id": 12, "status": "report_pending"}`.
Istalgan payt chaqirish mumkin: IELTS'da shu paytgacha topshirilgan qismlar baholanadi (masalan faqat Part 1).
O'quvchi hech narsa demagan bo'lsa suhbat o'chiriladi: 200 `{"id": 12, "status": "discarded"}` (hisobot yo'q).
Tugagan suhbat davom ettirilmaydi, faqat hisoboti ko'riladi. 20 daqiqadan beri harakatsiz `active` suhbatlarni
server o'zi yakunlaydi (beat: `close_stale_conversations`, har 5 daqiqada).

`GET /speaking/conversations/?days=30` → suhbatlar ro'yxati (eng yangisi birinchi; `days` berilmasa oxirgi 100 ta):
`[{"id","kind","title","topic","practice_topic","mode","status","started_at","ended_at","total_audio_seconds","band": 6.0|null,"parts": [1,2,3],"scores"}]`
(`band` — umumiy IELTS ball; `scores` — eski 0–100 baholar, eski ilovalar uchun.)

`GET /speaking/conversations/{id}/` → suhbat to'liq (turns va `ielts` holati bilan).

`DELETE /speaking/conversations/{id}/` → 204. O'quvchi o'z suhbatini (gaplari va hisoboti bilan) butunlay o'chiradi;
istalgan holatdagi suhbat o'chiriladi, boshqa odamniki — 404. Bugungi gaplar vaqti kunlik limitda qoladi
(o'chirish limitni qaytarmaydi).

## Hisobot (IELTS formatida)

`GET /speaking/conversations/{id}/report/`

- tayyor emas: 202 `{"status": "report_pending"}` (yoki `"active"`, `"failed"`)
- tayyor: 200

```json
{"status": "ready",
 "report": {
   "format": "ielts",
   "kind": "ielts",
   "overall_band": 6.0,
   "criteria": [
     {"key": "coherence", "band": 6.0, "comment_uz": "Savollarga to'liq javob berdingiz..."},
     {"key": "lexical", "band": 6.0, "comment_uz": "..."},
     {"key": "grammar", "band": 5.5, "comment_uz": "..."}],
   "parts": [
     {"part": 1, "band": 6.0, "coherence": 6.0, "lexical": 6.0, "grammar": 6.0, "comment_uz": "..."},
     {"part": 2, "band": 6.5, "coherence": 7.0, "lexical": 6.5, "grammar": 6.0, "comment_uz": "..."},
     {"part": 3, "band": 5.5, "coherence": 5.5, "lexical": 5.5, "grammar": 5.0, "comment_uz": "..."}],
   "estimated_level": "B2",
   "errors": [{"type": "grammar", "turn_order": 1, "original": "I goed to Samarkand",
               "corrected": "I went to Samarkand", "explanation_uz": "\"go\" noto'g'ri fe'l..."}],
   "new_vocabulary": [{"word": "breathtaking", "meaning_uz": "hayratlanarli", "example": "The view was breathtaking."}],
   "strengths_uz": ["..."],
   "next_steps_uz": ["..."],
   "summary_uz": "...",
   "disclaimer_uz": "Ball taxminiy...",
   "used_phrases": [{"text": "bustling", "meaning_uz": "gavjum, serharakat"}],
   "shown_phrases": 16
 },
 "model": "claude-haiku-5-5", "created_at": "..."}
```

- Ballar — IELTS band (1–9, yarim ballar bilan). Bahoni Claude **faqat aytilgan gaplar mazmuniga** qarab qo'yadi:
  `coherence` (fikrni ochish va bog'lash — IELTS «Fluency and Coherence»ning matnda ko'rinadigan qismi),
  `lexical` (so'z boyligi), `grammar` (grammatika). Tezlik, pauza, to'ldiruvchi so'zlar hisoblanmaydi.
- **Talaffuz baholanmaydi** (matndan bilib bo'lmaydi) — umumiy ball shu uch mezonning o'rtachasi.
- `parts` — faqat IELTS'da: har bir topshirilgan qism alohida baholanadi (`band` — shu qismning o'rtachasi).
  Mezon bali — qismlar bo'yicha o'rtacha, `overall_band` — mezonlar o'rtachasi; hammasi IELTS qoidasi bo'yicha
  yarim ballga yaxlitlanadi (6.25 → 6.5, 6.75 → 7.0). Erkin suhbatda `parts` bo'sh.
- **Ballga qo'shimcha (`band_allowance`, standart 0.25).** Telefon ba'zi so'zlarni noto'g'ri yozadi, shuning uchun
  matn o'quvchi aytganidan biroz yomonroq ko'rinadi. Buni qoplash uchun `overall_band` va qism bali (`parts[].band`)
  o'rtachaga shu son qo'shilib yaxlitlanadi (o'rtacha 6.0 yoki 6.17 → 6.5; 6.33 → 6.5; 6.5 → 7.0). Mezon ballari
  (`criteria`) qo'shimchasiz — baholovchi qanday qo'ygan bo'lsa shunday. Miqdor admin panelda o'zgartiriladi
  (AI sozlamalari → «Ballga qo'shimcha», 0–1; 0 — qo'shimchasiz), hisobotda `band_allowance` da turadi va
  `disclaimer_uz` da aytiladi («…umumiy ball biroz foydangizga yaxlitlanadi»).
- **Ball dalildan chiqadi.** Baholovchi har bir bo'lim uchun avval nima ko'rganini yozadi, keyin shunga mos ballni
  qo'yadi (sxemada `evidence` ballardan oldin turadi — `report.EVIDENCE_SCHEMA`). Bu kuzatuvlar hisobotda
  `evidence` da saqlanadi: `[{"part": 1, "less_common_items": ["got my foot in the door"], "complex_structures":
  ["relative clauses"], "error_sentences": "none or almost none"}]` (`error_sentences`: `none or almost none`,
  `a few`, `about a third`, `about half`, `most`). Ilova buni ko'rsatmaydi — ball nega shunday chiqqanini tekshirish
  uchun. Prompt butun shkalani (1–9) ishlatadi: kuchli javob 8 va undan yuqori oladi, sodda-to'g'ri til 6–7.
  (Eski promptda «o'quvchilar odatda 4.5–7 oralig'ida» degan gap bor edi va 8+ javoblar ham 7 dan oshmas edi;
  `0010_fairer_report_bands` saqlangan promptni yangilaydi.)
- Nutqni telefon matnga aylantiradi va ~10% so'z o'xshash so'z bilan almashib qolishi mumkin. Claude'ga bu
  aytilgan (`prompts.ASR_NOTE_CHAT`, `ASR_NOTE_REPORT`): bunday so'zlar, tushib qolgan qo'shimchalar (-s, -ed, -ing)
  va qisqa so'zlar xato hisoblanmaydi va ballni tushirmaydi.
- Javob pauzada yuborilgani uchun bitta javob ikki-uch bo'lak bo'lib kelishi mumkin (orasida imtihonchining keyingi
  savoli bilan). Baholovchi bunday bo'laklarni bitta javob deb o'qiydi va buning uchun ball tushirmaydi.
- `used_phrases` — suhbat paytida ko'rsatilgan maslahat so'zlardan (`hints`) o'quvchi o'zi ishlatganlari;
  `shown_phrases` — jami nechta so'z ko'rsatilgan. Matndan topiladi (AI baholamaydi). Mavzu bo'yicha mashqda
  `kind` = `"topic"`, `parts` bo'sh (bitta qism), baholovchiga mavzu so'zlari ham aytiladi.
- `errors[].type` qiymatlari: `grammar`, `vocabulary`, `word_choice`.
- Eski hisobotlarda `format` yo'q: ularda `scores` (0–100) va `fluency` bor.
- Hisobot odatda 15–30 s da tayyor bo'ladi (Claude `low` effort).

## Qurilma (bildirishnoma)

`POST /speaking/devices/` `{"token": "<FCM token>", "platform": "android"|"ios"}` → 201.
Qurilma tili so'rovning `Accept-Language` sarlavhasidan olinadi va saqlanadi (`uz` yoki `en`): bildirishnoma matni
shu tilda keladi. Ilova tili o'zgarsa, tokenni qayta yuborish kerak (aynan shu so'rov).

Bildirishnoma matni (`notification.title` / `body`) serverda yasaladi: har tur uchun bir nechta variant bor
(paneldagi «Bildirishnoma matnlari»), har safar tasodifiy bittasi tanlanadi. FCM `data` (hamma qiymat — matn):

| Qachon | `data` |
|---|---|
| Hisobot tayyor bo'ldi | `{"type": "report_ready", "conversation_id": "12"}` |
| Lug'at takrorlash vaqti keldi (kunlik eslatma) | `{"type": "vocab_due"}` |
| AI so'zni yaratib bo'ldi | `{"type": "word_ready", "entry_id": "345", "word": "resilient"}` |

- **Hisobot** matni o'quvchining oldingi (ko'pi bilan 5 ta) natijasi o'rtachasiga qarab tanlanadi: oldingi natija
  yo'q — «birinchi natija»; ball 0.5 va undan ko'p yuqori — tabrik; 0.5 va undan ko'p past — dalda; qolgan holda —
  «barqaror». `data` to'rttala holatda ham bir xil.
- **Kunlik eslatma** `PATCH /me/settings` dagi `vocab_reminder_time` dan keyin (o'quvchining vaqt mintaqasida, 10
  daqiqa aniqlikda), kuniga bir marta ketadi — faqat bugun takrorlanadigan so'zi bor va bugun hali lug'at mashqini
  tugatmagan bo'lsa. `vocab_reminder_enabled: false` — umuman ketmaydi.
- **So'z tayyor** — `POST /vocab/dictionary/generate` bilan boshlangan AI yaratish vazifasi muvaffaqiyatli tugaganda; `entry_id` —
  lug'at yozuvi.

## B rejim — qo'llarsiz chat (amaldagi)

B rejim A rejim bilan bir xil HTTP endpoint'lardan foydalanadi: `POST /speaking/conversations/` `{"mode": "B"}`,
keyin har bir gap `POST /speaking/conversations/{id}/turns/`. Farqi ilovada: tugma bosib turilmaydi — ilova
o'quvchi gapini o'zi aniqlaydi (jimlik ~1 s), yuboradi, AI javobini telefon ovozida o'qiydi va yana tinglaydi.
Hammaga ochiq (premium shart emas). Amaldagi ilova gapni telefonning o'zida matnga aylantirib (`text`) yuboradi;
audio yuborilsa, uni faqat noutbukdagi server STT'si matnga aylantiradi (o'chiq bo'lsa 503 `stt_unavailable`).
Claude `chat_effort=low` (~0.7 s).

## (Eski, standart o'chiq) jonli qo'ng'iroq — LiveKit + Kokoro

Server `docker compose --profile live` bilan ishga tushirilsagina mavjud. Server ovoz sintezi (Kokoro) bu VPS'da
juda sekin bo'lgani uchun o'chirildi; quyidagi tavsif ma'lumot uchun.

Tugma yo'q: o'quvchi erkin gapiradi, AI gapirayotganda uni bo'lishi mumkin. Ovoz LiveKit orqali oqadi, AI javobini
serverda Kokoro o'qiydi. Barcha gaplar (o'quvchi audiosi bilan) A rejimdagi kabi `turns` sifatida saqlanadi va
hisobot xuddi A rejimdagidek ishlaydi. Premium funksiya: `premium` guruhidagi foydalanuvchilar va xodimlar
(admin'da `live_premium_only` o'chirilsa — hamma).

**Oqim:**

1. `POST /speaking/conversations/` `{"topic_id": 1, "mode": "B"}` → 201 (javob A rejimdagidek, `"mode": "B"`,
   `turns[0]` — AI'ning birinchi gapi). Xato: 429 `daily_limit_reached`.
2. `POST /speaking/live-token/` `{"conversation_id": 12}` → 200

   ```json
   {"url": "wss://oydinov.uz", "token": "<JWT, 15 daqiqa>", "room": "conv-12",
    "agent_name": "lingvo-tutor", "max_seconds": 840}
   ```

   `max_seconds` — shu qo'ng'iroqda qolgan vaqt: min(kunlik limitdan qolgan, bitta qo'ng'iroq chegarasi
   `live_max_call_minutes` − shu suhbatda o'tgan vaqt). Token ichida agent dispatch bor — xonaga kirilganda agent
   o'zi qo'shiladi. Faqat suhbat egasi, faqat B rejim, faqat `active` holatda. Xatolar: 404 `not_found`,
   400 `live_wrong_mode`, 409 `conversation_closed`, 403 `live_not_allowed`, 503 `live_unavailable`,
   429 `daily_limit_reached`.
3. Ilova `url` + `token` bilan xonaga ulanadi, mikrofon trekini e'lon qiladi va agentning audio trekini o'ynaydi.
   AI birinchi bo'lib mavzuning `opening_line` gapini aytadi.
4. Tugatish: ilova `{"type": "end"}` yuboradi → agent `ended` (reason `client`) va hammasi saqlangach `saved`
   yuboradi → ilova xonadan chiqadi va `POST /speaking/conversations/{id}/finish/` chaqiradi (hisobot A rejimdagidek).
   `saved` kelmasa ham 10 soniyadan keyin `finish` chaqirish mumkin. Agent o'zi tugatganda ham (`daily_limit`, `idle`,
   `error`) ilova `saved`ni kutib, keyin `finish` chaqiradi.

**Xona ichidagi xabarlar** — LiveKit data packet, `reliable`, `topic = "lingvo"`, UTF-8 JSON:

| Kimdan | Xabar | Qachon |
| --- | --- | --- |
| agent | `{"type":"state","state":"connecting\|listening\|thinking\|speaking"}` | holat o'zgarganda |
| agent | `{"type":"transcript","role":"user","turn":3,"text":"...","final":true}` | o'quvchi gapi tanilgach |
| agent | `{"type":"transcript","role":"ai","turn":4,"text":"...","final":true}` | AI gapira boshlaganda |
| agent | `{"type":"limit","remaining_seconds":60}` | 60 soniya qolganda (bir marta) |
| agent | `{"type":"ended","reason":"daily_limit\|idle\|error\|client"}` | qo'ng'iroq tugaganda |
| agent | `{"type":"saved"}` | `ended`dan keyin, hamma gaplar bazaga yozilgach; so'ng agent chiqadi |
| ilova | `{"type":"end"}` | o'quvchi "Tugatish"ni bosganda |

- `turn` — `turns[].order` bilan bir xil raqam (AI'ning birinchi gapi `turn: 0`). O'quvchi AI'ni bo'lsa, o'sha `turn`
  raqami bilan qisqartirilgan (aslida aytilgan) matn yana keladi — ilova matnni shu raqam bo'yicha almashtiradi.
- `ended.reason`: `client` — ilova tugatdi yoki uzildi; `daily_limit` — kunlik limit yoki bitta qo'ng'iroq chegarasi
  tugadi; `idle` — o'quvchi `live_idle_seconds` (standart 90 s) davomida gapirmadi; `error` — STT/AI qayta-qayta ishlamadi.
- Noma'lum `type` li xabarlarni e'tiborsiz qoldiring (kelajakda yangilari qo'shilishi mumkin). Agent LiveKit'ning
  o'z `lk.transcription` matn oqimini ham yuboradi — uni ishlatish shart emas.
- Kunlik limitga B rejimda qo'ng'iroq davomiyligi (devor soati) hisoblanadi, A rejimda — o'quvchi gapirgan vaqt;
  ikkalasi bitta kunlik limitni bo'lishadi.
- `POST /speaking/conversations/{id}/turns/` B rejim suhbatini ham qabul qiladi (qo'llarsiz chat).
