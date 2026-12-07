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
| `live_unavailable` | 503 | B rejim hali sozlanmagan |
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

`POST /speaking/conversations/{id}/finish/` → 202 `{"id": 12, "status": "report_pending"}`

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
   "scores": {"grammar": 72, "vocabulary": 68, "pronunciation": 61, "fluency": 70},
   "estimated_level": "B1+",
   "fluency": {"words_per_minute": 96.4, "long_pauses": 5, "filler_count": 7,
               "fillers": {"um": 4, "uh": 2, "like": 1}, "mean_length_of_run": 5.3,
               "speaking_seconds": 182.0, "total_words": 290},
   "errors": [{"type": "grammar", "turn_order": 1, "original": "I goed to Samarkand",
               "corrected": "I went to Samarkand", "explanation_uz": "\"go\" noto'g'ri fe'l..."}],
   "pronunciation": [{"word": "think", "turn_order": 3, "expected_ipa": "θɪŋk", "heard_ipa": "tɪŋk",
                      "issues": [{"op": "substitute", "expected": "θ", "heard": "t"}],
                      "low_confidence": false, "tip_uz": "\"th\" tovushini aytishda..."}],
   "new_vocabulary": [{"word": "breathtaking", "meaning_uz": "hayratlanarli", "example": "The view was breathtaking."}],
   "strengths_uz": ["..."],
   "next_steps_uz": ["..."],
   "summary_uz": "...",
   "disclaimer_uz": "Talaffuz bahosi taxminiy..."
 },
 "model": "claude-haiku-5-5", "created_at": "..."}
```

`errors[].type` qiymatlari: `grammar`, `vocabulary`, `word_choice`.
`pronunciation[].issues[].op`: `substitute`, `delete` (tovush tushib qolgan), `insert` (ortiqcha tovush).

## Qurilma (bildirishnoma)

`POST /speaking/devices/` `{"token": "<FCM token>", "platform": "android"|"ios"}` → 201.
Hisobot tayyor bo'lganda FCM data: `{"type": "report_ready", "conversation_id": "12"}`.

## B rejim

`POST /speaking/live-token/` `{"conversation_id": 12}` → `{"url": "wss://...", "token": "...", "room": "conv-12"}` yoki 503 `live_unavailable`.
