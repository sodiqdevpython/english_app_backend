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
| `live_unavailable` | 503 | B rejim sozlanmagan yoki admin'da o'chirilgan |
| `live_not_allowed` | 403 | B rejim faqat premium foydalanuvchilar uchun |
| `live_wrong_mode` | 400 | jonli token A rejimdagi suhbatga so'raldi |
| `not_found` | 404 | topilmadi |
| `validation_error` | 400 | noto'g'ri ma'lumot |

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

## Suhbat

`POST /speaking/conversations/` `{"topic_id": 1, "mode": "A"}` → 201

```json
{"id": 12, "topic": {...topic...}, "mode": "A", "status": "active",
 "started_at": "2026-12-07T10:00:00Z", "ended_at": null, "total_audio_seconds": 0,
 "turns": [{"id": 50, "order": 0, "role": "ai", "text": "Hi! Have you travelled anywhere interesting recently?", "created_at": "..."}],
 "has_report": false}
```

`POST /speaking/conversations/{id}/turns/` multipart: `audio` (m4a, 16 kHz, mono) →

```json
{"user_turn": {"id": 51, "order": 1, "role": "user", "text": "I goed to Samarkand last week", "audio_seconds": 4.2, "stt_provider": "laptop", "created_at": "..."},
 "ai_turn": {"id": 52, "order": 2, "role": "ai", "text": "Oh, you went to Samarkand? ...", "created_at": "..."},
 "usage": {"used_seconds_today": 340, "daily_limit_seconds": 1800}}
```

`POST /speaking/conversations/{id}/finish/` → 202 `{"id": 12, "status": "report_pending"}`.
O'quvchi hech narsa demagan bo'lsa suhbat o'chiriladi: 200 `{"id": 12, "status": "discarded"}` (hisobot yo'q).
Tugagan suhbat davom ettirilmaydi, faqat hisoboti ko'riladi. 20 daqiqadan beri harakatsiz `active` suhbatlarni
server o'zi yakunlaydi (beat: `close_stale_conversations`, har 5 daqiqada).

`GET /speaking/conversations/` → suhbatlar ro'yxati (eng yangisi birinchi):
`[{"id","topic","mode","status","started_at","ended_at","total_audio_seconds","scores": {"grammar":..}|null}]`

`GET /speaking/conversations/{id}/` → suhbat to'liq (turns bilan).

## Hisobot

`GET /speaking/conversations/{id}/report/`

- tayyor emas: 202 `{"status": "report_pending"}` (yoki `"active"`, `"failed"`)
- tayyor: 200

```json
{"status": "ready",
 "report": {
   "scores": {"grammar": 72, "vocabulary": 68, "fluency": 70},
   "estimated_level": "B1+",
   "fluency": {"words_per_minute": 96.4, "long_pauses": 5, "filler_count": 7,
               "fillers": {"um": 4, "uh": 2, "like": 1}, "mean_length_of_run": 5.3,
               "speaking_seconds": 182.0, "total_words": 290},
   "errors": [{"type": "grammar", "turn_order": 1, "original": "I goed to Samarkand",
               "corrected": "I went to Samarkand", "explanation_uz": "\"go\" noto'g'ri fe'l..."}],
   "new_vocabulary": [{"word": "breathtaking", "meaning_uz": "hayratlanarli", "example": "The view was breathtaking."}],
   "strengths_uz": ["..."],
   "next_steps_uz": ["..."],
   "summary_uz": "...",
   "disclaimer_uz": "Baholar taxminiy..."
 },
 "model": "claude-haiku-5-5", "created_at": "..."}
```

`errors[].type` qiymatlari: `grammar`, `vocabulary`, `word_choice`.
Talaffuz baholanmaydi (matnga aylantirilgan nutqdan ishonchli emas): `scores` da faqat grammatika, so'z boyligi va ravonlik.
Hisobot odatda 15–30 s da tayyor bo'ladi (verbatim STT parallel, Claude `low` effort).

## Qurilma (bildirishnoma)

`POST /speaking/devices/` `{"token": "<FCM token>", "platform": "android"|"ios"}` → 201.
Hisobot tayyor bo'lganda FCM data: `{"type": "report_ready", "conversation_id": "12"}`.

## B rejim — qo'llarsiz chat (amaldagi)

B rejim A rejim bilan bir xil HTTP endpoint'lardan foydalanadi: `POST /speaking/conversations/` `{"mode": "B"}`,
keyin har bir gap `POST /speaking/conversations/{id}/turns/`. Farqi ilovada: tugma bosib turilmaydi — ilova
o'quvchi gapini o'zi aniqlaydi (jimlik ~1 s), yuboradi, AI javobini telefon ovozida o'qiydi va yana tinglaydi.
Hammaga ochiq (premium shart emas). Suhbat gaplari standart bo'yicha avval Groq'da matnga aylanadi
(`chat_stt_cloud_first`, ~0.5 s), Claude `chat_effort=low` (~0.7 s).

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
