# Shadowing — API kontrakti (v1)

Ekranlar: **17 Speaking** (katalog), **18 Shadowing pleer**, **19 ShadowDone**, **01 Main** dagi Speaking kartasi.
Asos: `DATA_REQUIREMENTS.md` §9.5 + `DECISIONS.md`. Ushbu fayl — mobil ilova uchun yakuniy kontrakt.

- Base URL: `https://oydinov.uz/api/v1` (dev: `--dart-define=API_BASE_URL=...`).
- Auth: `Authorization: Bearer <access JWT>` (barcha endpointlar). Yo'q/eskirgan token → `401 not_authenticated`.
- Barcha `id` lar — butun son. Rasm URL lari — absolyut. Vaqt — ISO-8601 (UTC).
- Yo'l oxiridagi `/` ixtiyoriy (`/shadowing/videos` ham, `/shadowing/videos/` ham ishlaydi).
- Vaqt belgilari (`start_ms`, `end_ms`) — **YouTube videosining boshidan** millisekundlarda (clip boshidan emas).
- Ball (score) yo'q, yozuvlar serverga yuklanmaydi (dizayn bo'yicha).

## Xatolar

```json
{"code": "invalid_level", "detail": "Daraja noto'g'ri. Beginner, Intermediate yoki Advanced bo'lishi kerak."}
```

| code | HTTP | Qachon |
| --- | --- | --- |
| `not_authenticated` | 401 | token yo'q yoki eskirgan |
| `not_found` | 404 | video e'lon qilinmagan / segmenti yo'q / mavjud emas; mashg'ulot boshqa foydalanuvchiniki |
| `invalid_level` | 400 | `?level=` noto'g'ri |
| `validation_error` | 400 | so'rov tanasi noto'g'ri (`fields` ichida maydonlar bo'yicha xabarlar) |
| `session_finished` | 409 | yakunlangan mashg'ulotga hodisa yuborildi |
| `throttled` | 429 | juda ko'p so'rov (120/daqiqa) |

`validation_error` namunasi:

```json
{
  "code": "validation_error",
  "detail": "Ma'lumotlar noto'g'ri. Iltimos, tekshirib qayta yuboring.",
  "fields": {
    "current_segment_index": ["Ensure this value is greater than or equal to 1."],
    "completed_segments": ["Ushbu maydon to'ldirilishi shart."]
  }
}
```

## Umumiy obyektlar

### VideoCard

```json
{
  "id": 1,
  "title": "Climate Change Speech",
  "level": "Intermediate",
  "category": "Famous Speeches",
  "duration_sec": 30,
  "orientation": "portrait",
  "cover_url": "https://oydinov.uz/media/shadowing/shadow_climate_change_speech.svg",
  "segments_count": 9,
  "estimated_minutes": 4,
  "user": {"current_segment_index": 5, "completed_segments": 4, "percent": 44, "status": "in_progress"}
}
```

| Maydon | Izoh |
| --- | --- |
| `level` | `Beginner` \| `Intermediate` \| `Advanced` |
| `orientation` | `portrait` → «Nutqlar va kliplar» (9:16 karta), `landscape` → «Suhbatlar va intervyular» (16:9 qator) |
| `duration_sec` | mashq oynasi (clip) davomiyligi — karta burchagidagi «0:30» belgisi |
| `cover_url` | SVG (asosan) yoki PNG/JPG/WEBP — `flutter_svg` / `Image.network`; `null` bo'lishi mumkin |
| `estimated_minutes` | «~4 daqiqa» |
| `user.current_segment_index` | 1 dan boshlanadi; pleer shu segmentdan davom etadi |
| `user.completed_segments` | erishilgan eng katta segment raqami («4/9», segment chiziqlari) |
| `user.percent` | `round(completed / segments_count · 100)` |
| `user.status` | `not_started` \| `in_progress` \| `completed` |

Karta meta matni (ilova yasaydi): boshlangan bo'lsa «{level} · {completed}/{total} segment», aks holda «{level} · {total} segment».

## 1. Katalog — `GET /shadowing/videos?level=`

`level` ixtiyoriy (`Beginner` | `Intermediate` | `Advanced`, katta-kichik harf farqi yo'q). Bo'sh — «Barchasi».
Filtr faqat `portrait` / `landscape` ga ta'sir qiladi; `resume` va `levels` doim to'liq katalogdan.

Javob `200`:

```json
{
  "resume": {
    "id": 1,
    "title": "Climate Change Speech",
    "level": "Intermediate",
    "category": "Famous Speeches",
    "duration_sec": 30,
    "orientation": "portrait",
    "cover_url": "https://oydinov.uz/media/shadowing/shadow_climate_change_speech.svg",
    "segments_count": 9,
    "estimated_minutes": 4,
    "user": {"current_segment_index": 5, "completed_segments": 4, "percent": 44, "status": "in_progress"},
    "resume_kind": "continue"
  },
  "portrait": [
    {"id": 1, "title": "Climate Change Speech", "level": "Intermediate", "category": "Famous Speeches",
     "duration_sec": 30, "orientation": "portrait",
     "cover_url": "https://oydinov.uz/media/shadowing/shadow_climate_change_speech.svg",
     "segments_count": 9, "estimated_minutes": 4,
     "user": {"current_segment_index": 5, "completed_segments": 4, "percent": 44, "status": "in_progress"}}
  ],
  "landscape": [
    {"id": 6, "title": "A Conversation at a Coffee Shop", "level": "Beginner", "category": "Everyday Conversations",
     "duration_sec": 75, "orientation": "landscape",
     "cover_url": "https://oydinov.uz/media/shadowing/shadow_coffee_shop_conversation.svg",
     "segments_count": 13, "estimated_minutes": 5,
     "user": {"current_segment_index": 1, "completed_segments": 0, "percent": 0, "status": "not_started"}}
  ],
  "levels": [
    {"level": "Beginner", "count": 3},
    {"level": "Intermediate", "count": 3},
    {"level": "Advanced", "count": 2}
  ]
}
```

- `resume` — qorong'u header'dagi katta karta. `VideoCard` + `resume_kind`:
  - `"continue"` — foydalanuvchining eng oxirgi davom etayotgan videosi (teg «Davom ettirish»);
  - `"featured"` — hali boshlangan video yo'q: admin tanlagan tavsiya video (teg matnini ilova tanlaydi).
  - `null` — e'lon qilingan video umuman yo'q.
- `portrait` / `landscape` — admin tartibida (`order`). Bo'sh bo'lsa: «Bu darajada hozircha video yo‘q» + «Barchasini ko‘rish».
- `levels` — chiplar uchun (har doim 3 ta, `count` 0 bo'lishi mumkin).
- Segmentsiz yoki e'lon qilinmagan videolar ro'yxatga kirmaydi.

## 2. Pleer — `GET /shadowing/videos/{id}`

Javob `200`:

```json
{
  "id": 1,
  "title": "Climate Change Speech",
  "category": "Famous Speeches",
  "level": "Intermediate",
  "duration_sec": 30,
  "orientation": "portrait",
  "cover_url": "https://oydinov.uz/media/shadowing/shadow_climate_change_speech.svg",
  "segments_count": 9,
  "estimated_minutes": 4,
  "source": {
    "provider": "youtube",
    "video_id": "xpyrefzvTpI",
    "start_ms": 207200,
    "end_ms": 236800,
    "video_duration_sec": 270
  },
  "segments": [
    {"index": 1, "text": "Making The Revenant was about man's relationship to the natural world.", "start_ms": 207210, "end_ms": 211407},
    {"index": 2, "text": "A world that we collectively felt in 2015", "start_ms": 211407, "end_ms": 214480},
    {"index": 3, "text": "as the hottest year in recorded history.", "start_ms": 214480, "end_ms": 216720},
    {"index": 4, "text": "Our production needed to move to the southern tip", "start_ms": 216720, "end_ms": 219227},
    {"index": 5, "text": "of this planet just to be able to find snow.", "start_ms": 219227, "end_ms": 221834},
    {"index": 6, "text": "Climate change is real.", "start_ms": 221834, "end_ms": 223557},
    {"index": 7, "text": "It is happening right now.", "start_ms": 223557, "end_ms": 225883},
    {"index": 8, "text": "It is the most urgent threat facing our entire species.", "start_ms": 225883, "end_ms": 230327},
    {"index": 9, "text": "And we need to work collectively together and stop procrastinating.", "start_ms": 230327, "end_ms": 236762}
  ],
  "user": {"current_segment_index": 5, "completed_segments": 4, "percent": 44, "status": "in_progress"}
}
```

Pleer qoidalari:
- YouTube embed (`source.video_id`). Segmentni ijro etish: `seekTo(start_ms)` → `play` → `end_ms` da `pause` (tezlik 0.75× / 1× — `setPlaybackRate`).
- `source.start_ms` / `end_ms` — mashq oynasi (uzun videodan olingan 1–3 daqiqalik qism). Segmentlar shu oyna ichida.
- `segments` — 1 dan boshlanadigan, vaqt bo'yicha tartiblangan; qo'shni segmentlar ustma-ust tushmaydi
  (boshlanishi −150 ms, oxiri +250 ms zaxira bilan kesilgan).
- Ochilganda `user.current_segment_index` dan davom eting («ready» holat).
- Transkriptdan so'z saqlash: `POST /dictionary/disambiguate` + `POST /me/words` (`context_ref: {"type": "shadowing_segment", "id": <video id>, "segment_index": n}`) — vocab API.

## 3. Pozitsiyani saqlash — `PUT /shadowing/videos/{id}/progress`

Orqaga chiqishda va segment yakunida (TAKRORLANG fazasiga o'tganda) yuboriladi. Mijoz qiymati to'g'ridan-to'g'ri saqlanadi
(segmentlar soniga qisqartiriladi), shuning uchun «Qayta mashq qilish» uchun `{1, 0}` yuborish mumkin.

So'rov:

```json
{"current_segment_index": 5, "completed_segments": 4}
```

| Maydon | Turi | Qoida |
| --- | --- | --- |
| `current_segment_index` | int | majburiy, ≥ 1 |
| `completed_segments` | int | majburiy, ≥ 0 |

Javob `200`:

```json
{"ok": true, "user": {"current_segment_index": 5, "completed_segments": 4, "percent": 44, "status": "in_progress"}}
```

`completed_segments == segments_count` bo'lsa `status` → `completed`.

## 4. Mashg'ulotni boshlash — `POST /shadowing/sessions`

Pleer ochilganda bir marta. Video avval to'liq tugatilgan bo'lsa, progress 1-segmentga qaytariladi (yangi aylanish).

So'rov: `{"video_id": 1}`

Javob `201`:

```json
{
  "session_id": 12,
  "video_id": 1,
  "user": {"current_segment_index": 5, "completed_segments": 4, "percent": 44, "status": "in_progress"}
}
```

Xato: `404 not_found` (video yo'q/e'lon qilinmagan), `400 validation_error`.

## 5. Hodisalar — `POST /shadowing/sessions/{id}/events`

Hodisalarni to'plab yuboring (masalan, har segment yakunida yoki har 10 soniyada; bitta so'rovda ≤ 200 ta).

So'rov:

```json
{
  "speed": 0.75,
  "events": [
    {"type": "segment_listened", "segment_index": 1, "at": "2026-12-07T10:00:01Z"},
    {"type": "segment_repeated", "segment_index": 1, "at": "2026-12-07T10:00:06Z"},
    {"type": "replay", "segment_index": 2, "at": "2026-12-07T10:00:12Z"},
    {"type": "replay", "segment_index": 2, "at": "2026-12-07T10:00:16Z"},
    {"type": "segment_repeated", "segment_index": 2, "at": "2026-12-07T10:00:21Z"},
    {"type": "replay", "segment_index": 4, "at": "2026-12-07T10:00:30Z"},
    {"type": "recorded", "segment_index": 4, "at": "2026-12-07T10:00:35Z"},
    {"type": "segment_repeated", "segment_index": 4, "at": "2026-12-07T10:00:40Z"}
  ]
}
```

| `type` | Qachon | Ta'siri |
| --- | --- | --- |
| `segment_listened` | segment birinchi marta oxirigacha tinglandi (play) | `listened += 1` |
| `replay` | «Segmentni qayta tinglash» yoki repeat fazasida yana tinglash | `replay += 1` (ShadowDone «qayta tinglangan») |
| `segment_repeated` | TAKRORLANG fazasiga o'tildi — segment **bajarilgan** | `completed_segments = max(…, index)` |
| `recorded` | foydalanuvchi o'zini yozib oldi (fayl yuklanmaydi) | `recorded = true` |

- `segment_index` — 1..`segments_count` (oshsa → `400 validation_error`). `at` ixtiyoriy (tartiblash uchun).
- `speed` ixtiyoriy: 0.5–2.0 (ilovada 0.75 yoki 1).
- Progress (`current_segment_index` = oxirgi hodisa segmenti) avtomatik yangilanadi; `completed_segments` hech qachon kamaymaydi.

Javob `200`:

```json
{"completed_segments": 4, "current_segment_index": 4, "segments_total": 9}
```

Xato: `409 session_finished` (mashg'ulot yakunlangan), `404 not_found` (boshqa foydalanuvchiniki).

## 6. Yakunlash (ShadowDone) — `POST /shadowing/sessions/{id}/complete`

«Mashg‘ulotni yakunlash» bosilganda. Qayta chaqirish xavfsiz: o'sha natija qaytadi, faollik ikki marta yozilmaydi.

So'rov (ixtiyoriy tana): `{"seconds": 365}` — ilova o'lchagan faol mashq vaqti.
Server uni `boshlanishdan o'tgan vaqt + 60 s` va 60 daqiqa bilan cheklaydi; yuborilmasa — boshlanishdan o'tgan vaqt.
Natija Bosh sahifadagi kunlik daqiqalar / streak'ga `shadowing` faolligi sifatida yoziladi.

Javob `200`:

```json
{
  "session_id": 12,
  "segments_completed": 9,
  "segments_total": 9,
  "segments_practiced": 9,
  "minutes": 6,
  "seconds": 365,
  "speed": 1.0,
  "replayed_count": 3,
  "recorded_count": 1,
  "most_replayed": [
    {"index": 2, "text": "A world that we collectively felt in 2015", "start_ms": 211407, "end_ms": 214480, "replay_count": 3},
    {"index": 4, "text": "Our production needed to move to the southern tip", "start_ms": 216720, "end_ms": 219227, "replay_count": 2},
    {"index": 5, "text": "of this planet just to be able to find snow.", "start_ms": 219227, "end_ms": 221834, "replay_count": 1}
  ],
  "video": {
    "id": 1,
    "title": "Climate Change Speech",
    "level": "Intermediate",
    "category": "Famous Speeches",
    "orientation": "portrait",
    "cover_url": "https://oydinov.uz/media/shadowing/shadow_climate_change_speech.svg"
  },
  "recommendation": {
    "id": 2,
    "title": "Speak English More Naturally",
    "level": "Intermediate",
    "category": "Natural English",
    "duration_sec": 71,
    "orientation": "portrait",
    "cover_url": "https://oydinov.uz/media/shadowing/shadow_speak_naturally.svg",
    "segments_count": 15,
    "estimated_minutes": 6,
    "user": {"current_segment_index": 1, "completed_segments": 0, "percent": 0, "status": "not_started"}
  }
}
```

Ekranga bog'lash:
- «**9/9** segment · **6** daqiqa · **3** tasi qayta tinglangan» = `segments_completed`/`segments_total` · `minutes` · `replayed_count`.
- «Qayta tinglash uchun / Ko‘p takrorlangan» = `most_replayed` (≤ 3 ta, ko'p qayta tinglangani birinchi). Bo'sh bo'lsa bo'limni yashiring.
  Qatordagi tugma segmentni `start_ms`–`end_ms` oralig'ida ijro etadi.
- «Keyingi tavsiya» = `recommendation` (`VideoCard`; «{level} · ~{estimated_minutes} daqiqa · {segments_count} segment»).
  Tanlov: tugatilmagan videolar avval → darajasi yaqinroq → admin tartibi. Boshqa video bo'lmasa `null`.
- «Keyingi mashg‘ulot» → `recommendation.id` pleeri. «Qayta mashq qilish» → `PUT progress {1, 0}` + yangi `POST /shadowing/sessions`.
- `segments_practiced` — shu mashg'ulotda takrorlangan segmentlar soni; `minutes` — `round(seconds/60)`, kamida 1 (agar `seconds > 0`).

## 7. Bosh sahifa kartasi

`GET /home` (learning) ichidagi `today_practice.speaking` shu ilovadan keladi
(`shadowing.services.home.home_card`):

```json
{"video_id": 1, "title": "Climate Change Speech", "level": "Intermediate", "completed_segments": 4,
 "segments_count": 9, "estimated_minutes": 4,
 "cover_url": "https://oydinov.uz/media/shadowing/shadow_climate_change_speech.svg", "orientation": "portrait"}
```

Eng oxirgi davom etayotgan video; bo'lmasa tavsiya etilgan (featured) video; video yo'q bo'lsa `null`.

## Admin va kontent (ma'lumot uchun)

- Admin → «Shadowing videolari»: YouTube ID, daraja, turkum, ko'rinish, mashq oynasi (`clip_start_ms` / `clip_end_ms`),
  muqova; segmentlar inline tahrirlanadi. Amallar: «Segmentlarni import qilish», «Qayta import».
- Import: YouTube subtitri (qo'lda yozilgan → avto) → zaxira: `yt-dlp` audio + STT (Whisper) → 4–14 so'zli gaplarga normallashtirish.
  CLI: `manage.py import_segments <id ...> | --all [--force]`.
- Seed: `manage.py seed_shadowing` (tarmoqsiz, qayta ishga tushirish xavfsiz; `--update` — seed'dagidek qayta yozish),
  `manage.py export_shadowing_seed` — bazadan `shadowing/seed/videos.json` ga.
