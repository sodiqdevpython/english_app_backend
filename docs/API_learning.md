# API — `learning` (profil, bosh sahifa, faollik, kurslar, darslar, topshiriqlar)

Screens: 01 Main, 02 Courses, 03 CourseDetail, 04 Lesson, 05 FillGaps, 06 MultipleChoice, 07 LessonDone.
This file is the contract. Where it differs from `design/DATA_REQUIREMENTS.md` §9, this file wins (it already applies `design/DECISIONS.md`).
All examples below are real responses from a seeded database (demo state: lessons 1–8 of A2 done) and were shortened only where marked with `…`.

## 0. Conventions

| | |
|---|---|
| Base URL | `https://oydinov.uz/api/v1` |
| Auth | `Authorization: Bearer <access JWT>` on every endpoint except `POST /auth/register/` and `POST /auth/token/`. Refresh: `POST /auth/token/refresh/` `{refresh}` → `{access}`. |
| Trailing slash | Every `learning` path works **with and without** a trailing `/` (`/me` = `/me/`). Auth paths need the slash (`/auth/register/`). |
| Body | JSON (`Content-Type: application/json`). |
| IDs | integers. |
| URLs | images are **absolute** (`https://…/media/…`). Course/lesson images are SVG (render with `flutter_svg`); an admin may upload PNG/JPG/WEBP — check the extension. |
| Times | ISO-8601 UTC (`2026-12-07T11:05:32.139178Z`). Local dates (`"2026-12-07"`) are in the user's timezone (`profile.timezone`, default `Asia/Tashkent`). |
| Uzbek text | Content strings (`*_uz`) come from the API and use the typographic apostrophes ‘ (o‘, g‘) and ’ (fe’l). UI copy stays in the app (SCREENS.md). |

### Errors
Every error has the shape `{"code": "...", "detail": "<Uzbek message>"}`. Validation errors additionally carry `fields` with DRF's per-field messages:

```json
{"code": "validation_error", "detail": "Ma'lumotlar noto'g'ri. Iltimos, tekshirib qayta yuboring.",
 "fields": {"daily_goal_minutes": ["Ensure this value is less than or equal to 120."]}}
```

| HTTP | code | When |
|---|---|---|
| 400 | `validation_error` | bad body / query (see `fields`) |
| 400 | `invalid_question` | `question_id` is not part of this attempt's task |
| 400 | `reveal_not_allowed` | reveal on a multiple-choice / review task |
| 400 | `tasks_required` | `PATCH /lessons/{id}/progress {"completed": true}` on a lesson that has required tasks |
| 401 | `not_authenticated` | missing / expired token |
| 403 | `lesson_locked` | lesson (or its task) is not unlocked yet for this user |
| 404 | `not_found` | unknown id, unpublished course, or an attempt of another user |
| 405 | `method_not_allowed` | |
| 409 | `attempt_finished` | answering / revealing on a completed attempt → start a new attempt |
| 409 | `already_answered` | reveal on a fill-gap question already answered correctly |
| 429 | `throttled` | (register only: 30/min per IP) |

`lesson_locked` example (403):
```json
{"code": "lesson_locked", "detail": "Bu dars hozircha yopiq. Avval oldingi darsdagi barcha majburiy topshiriqlarni bajaring."}
```

---

## 1. Registration

### `POST /auth/register/` (no auth)
Request — `first_name` is optional for old clients (default = `username`), new clients must send it:
```json
{"username": "aziz", "password": "secret123", "first_name": "Aziz"}
```
Response `201`:
```json
{"id": 2, "username": "aziz", "first_name": "Aziz"}
```
Errors: `400 validation_error` (`fields.username: ["Bu foydalanuvchi nomi band."]`, password shorter than 6, …).
A profile (level A2, timezone Asia/Tashkent, goal 20 min) is created automatically. Then log in with `POST /auth/token/` `{username, password}` → `{access, refresh}`.

---

## 2. Profile

### `GET /me`
```json
{
  "id": 2,
  "username": "aziz",
  "first_name": "Aziz",
  "initial": "A",
  "avatar_url": null,
  "level": "A2",
  "level_locked_until": null,
  "timezone": "Asia/Tashkent",
  "telegram_linked": false,
  "settings": {
    "daily_goal_minutes": 20,
    "interests": [],
    "playback_speed_default": 1.0,
    "subtitles_default": false,
    "vocab_new_per_day": 10,
    "vocab_reminder_enabled": true,
    "vocab_reminder_time": "20:00"
  }
}
```
`first_name` falls back to `username` when empty. `avatar_url` is always `null` for now (draw the initial on the gradient).

### `PATCH /me`
Any subset of:
| field | type | rule |
|---|---|---|
| `first_name` | string | 1–150 chars |
| `level` | string | `A1` `A2` `B1` `B2` `C1` `C2`; once every 24 h, otherwise `409 level_locked` (see `level_locked_until`) |
| `timezone` | string | IANA name, e.g. `Asia/Tashkent` |

Response `200`: same body as `GET /me`.

### `GET /me/settings` · `PATCH /me/settings`
PATCH body, any subset:
| field | type | rule |
|---|---|---|
| `daily_goal_minutes` | int | 5–120 |
| `interests` | string[] | each one of `IT`, `Gaming`, `Futbol`, `Sayohat`, `Biznes`, `Kino`, `Musiqa` (duplicates removed, order kept) |
| `playback_speed_default` | number | `0.75` or `1` |
| `subtitles_default` | bool | |
| `vocab_new_per_day` | int | `5`, `10` or `15` — new vocabulary words per day |
| `vocab_reminder_enabled` | bool | daily “time to review your words” push on/off |
| `vocab_reminder_time` | string | `"HH:MM"` in the user's time zone (seconds are dropped); the push is sent once a day after this time, only if words are due today and no vocabulary session was completed today |

Request `{"interests": ["IT", "Gaming"]}` → `200`:
```json
{"daily_goal_minutes": 20, "interests": ["IT", "Gaming"], "playback_speed_default": 1.0, "subtitles_default": false,
 "vocab_new_per_day": 10, "vocab_reminder_enabled": true, "vocab_reminder_time": "20:00"}
```

### `GET /me/notifications/unread-count`
```json
{"count": 1}
```
= number of the user's Speaking AI reports that became ready in the last 24 hours (bell dot when `count > 0`).

---

## 3. Home (screen 01)

### `GET /home?tz=Asia/Tashkent`
`tz` is optional. If it is a valid IANA name different from the profile's, the profile timezone is updated (send the device timezone).
```json
{
  "today": "2026-12-07",
  "timezone": "Asia/Tashkent",
  "user": {"first_name": "Aziz", "initial": "A", "level": "A2", "unread_notifications": 0},
  "goal": {"today_minutes": 15, "goal_minutes": 20, "percent": 75, "remaining_minutes": 5},
  "streak_days": 7,
  "continue_lesson": {
    "course": {"id": 1, "title": "General English — A2"},
    "lesson": {
      "id": 9, "number": 9, "title": "Present Simple", "duration_minutes": 12, "tasks_count": 3,
      "thumbnail_url": "https://oydinov.uz/media/lessons/lesson_present_simple_video_thumb.svg"
    },
    "progress": {"completed": 8, "total": 24, "percent": 33},
    "is_started": true
  },
  "today_practice": {
    "estimated_minutes": 13,
    "vocab": {"due_count": 24, "new_count": 6, "review_count": 18, "estimated_minutes": 8,
              "preview_images": ["https://…/a.svg", "https://…/b.svg", "https://…/c.svg"]},
    "speaking": {"video_id": 3, "title": "Climate Change Speech", "level": "Intermediate", "completed_segments": 4,
                 "segments_count": 9, "estimated_minutes": 5, "cover_url": "https://…/cover.svg", "orientation": "portrait"}
  },
  "week": {
    "week_start": "2026-11-23",
    "days": [
      {"date": "2026-11-23", "label": "Du", "minutes": 22, "is_today": false, "is_future": false},
      {"date": "2026-11-24", "label": "Se", "minutes": 18, "is_today": false, "is_future": false},
      {"date": "2026-11-25", "label": "Ch", "minutes": 31, "is_today": false, "is_future": false},
      {"date": "2026-11-26", "label": "Pa", "minutes": 15, "is_today": true, "is_future": false},
      {"date": "2026-11-27", "label": "Ju", "minutes": 0, "is_today": false, "is_future": true},
      {"date": "2026-11-28", "label": "Sh", "minutes": 0, "is_today": false, "is_future": true},
      {"date": "2026-11-29", "label": "Ya", "minutes": 0, "is_today": false, "is_future": true}
    ],
    "total_minutes": 86, "max_minutes": 31, "lessons": 3, "words_reviewed": 64, "shadowing_sessions": 2
  }
}
```
Rules:
- `goal.percent = min(100, round(today_minutes / goal_minutes · 100))`, `remaining_minutes = max(0, goal − today)`. Minutes are whole minutes (seconds ÷ 60, rounded down).
- `streak_days`: consecutive local days with ≥ 1 minute of any activity, ending today or yesterday (0 otherwise).
- `continue_lesson`: the current lesson of the most recently opened in-progress course; for a new user, lesson 1 of the featured course (`is_started: false`). `null` only if no course is published or every course is finished. Hero thumbnail = `lesson.thumbnail_url` (falls back to the course cover). Tag «9-dars · 12 daq» = `number` + `duration_minutes`; «12 daqiqalik video va 3 ta topshiriq» = `duration_minutes` + `tasks_count`.
- `today_practice.vocab` comes from the vocab app (zeros if it has nothing); `speaking` is the shadowing resume card or `null` (hide the card). `estimated_minutes` = vocab + speaking («~13 daqiqa»).
- `week`: Monday–Sunday of the current local week. Bar height = `minutes / max_minutes`. Footer «3 ta dars · 64 so‘z takrorlandi · 2 ta shadowing» = `lessons`, `words_reviewed`, `shadowing_sessions`.
- The greeting and the date label are computed on the client (DECISIONS.md).

---

## 4. Activity

### `GET /me/activity/week?week_start=2026-11-23`
`week_start` optional (any date; it is moved back to that week's Monday). Response = the `week` object of `/home`:
```json
{"week_start": "2026-12-07",
 "days": [{"date": "2026-12-07", "label": "Du", "minutes": 22, "is_today": true, "is_future": false},
          {"date": "2026-12-08", "label": "Se", "minutes": 0, "is_today": false, "is_future": true}, …],
 "total_minutes": 22, "max_minutes": 22, "lessons": 1, "words_reviewed": 20, "shadowing_sessions": 1}
```
Errors: `400 validation_error` (`fields.week_start`) for a non-`YYYY-MM-DD` value.

### `POST /me/activity/events`
Client-measured time **only** for the YouTube lesson video (and shadowing playback if the shadowing API does not record it itself — see `API_shadowing.md`). Task, vocab and Speaking AI time is measured by the server; do not report it.
```json
{"events": [
  {"type": "lesson_video", "ref_id": 9, "seconds": 60, "at": "2026-12-07T10:59:00Z"},
  {"type": "shadowing", "ref_id": 3, "seconds": 45}
]}
```
| field | rule |
|---|---|
| `type` | `lesson_video` \| `shadowing` |
| `ref_id` | optional int (lesson id / video id), informational |
| `seconds` | ≥ 0; values above **600** are cut to 600 per event |
| `at` | optional ISO time of the watching (default now). Future → now. Older than 7 days → ignored |
| `events` | 1–50 items |

Per user, per local day and per type at most **4 hours** are accepted; the rest is ignored. Send events every ~30–60 s of actual playback (and on pause/exit).

Response `200`:
```json
{"accepted": 1, "ignored": 0, "today_minutes": 23, "goal_percent": 100, "streak_days": 1}
```

---

## 5. Courses (screens 02, 03)

### `CourseCard` (used in several responses)
```json
{
  "id": 5,
  "slug": "everyday-english",
  "title": "Everyday English",
  "level_label": "A1–A2",
  "cefr": "A1–A2",
  "lessons_count": 28,
  "estimated_hours": 7,
  "cover_url": "https://oydinov.uz/media/courses/course_everyday_english_market.svg",
  "tagline_uz": "Do‘konda, kafeda va yo‘lda kerak bo‘ladigan iboralar.",
  "badge_uz": null,
  "is_featured": true,
  "is_highlight": false,
  "categories": [{"id": 1, "name": "General English", "slug": "general-english"}],
  "user": {"status": "not_started", "completed": 0, "total": 28, "percent": 0, "current_lesson_id": 133}
}
```
- Row meta «Elementary · 24 dars» = `level_label · lessons_count`; card meta «A1–A2 · 28 dars · ~7 soat» = `cefr · lessons_count · ~estimated_hours`.
- `tagline_uz` / `badge_uz` are `null` when empty (badge = glass tag on the IELTS image).
- `user.status`: `not_started` («Boshlanmagan»), `in_progress` (show bar + «8/24»), `completed` («Yakunlangan · 32/32»). `current_lesson_id` = first not-done lesson (null when all done).

### `GET /categories`
```json
[{"id": 1, "name": "General English", "slug": "general-english"},
 {"id": 2, "name": "Grammar", "slug": "grammar"},
 {"id": 3, "name": "IELTS", "slug": "ielts"},
 {"id": 4, "name": "Listening", "slug": "listening"}]
```
«Barchasi» is a client-side chip.

### `GET /courses/catalog` (editorial mode: «Barchasi» and empty query)
```json
{
  "resume": {
    "course_id": 1, "title": "General English — A2", "lesson_id": 9, "lesson_number": 9,
    "lesson_title": "Present Simple",
    "thumbnail_url": "https://oydinov.uz/media/lessons/lesson_present_simple_video_thumb.svg",
    "completed": 8, "total": 24, "percent": 33
  },
  "featured": { CourseCard (Everyday English) },
  "highlight": { CourseCard (IELTS Foundation, badge_uz "B1 · imtihonga tayyorgarlik") },
  "all": [ CourseCard, … ]
}
```
- `resume` is `null` if the user has no in-progress course (hide the row). Ring = `completed/total`.
- `featured` → «Tavsiya etiladi» card; `highlight` → the big IELTS card; either can be `null`.
- `all` → every published course in admin order (the design lists the first three under «Barcha kurslar»).

### `GET /courses?category=<id|slug>&q=<text>` (list mode)
Both params optional. `category` accepts the id or the slug. `q` is a case-insensitive substring match on the title or a category name.
```json
{"total": 1, "items": [ CourseCard (English Grammar) ]}
```
Empty result → `{"total": 0, "items": []}` (show the empty state).

### `GET /courses/{id}` (CourseDetail)
```json
{
  "id": 1,
  "slug": "general-english-a2",
  "title": "General English — A2",
  "level_label": "Elementary",
  "cefr": "A2",
  "lessons_count": 24,
  "estimated_hours": 6,
  "description_uz": "Kundalik mavzular orqali grammatika, lug‘at va tinglab tushunishni mustahkamlaydigan video kurs. Har bir dars qisqa video va topshiriqlardan iborat.",
  "tagline_uz": "Kundalik mavzularda grammatika va lug‘atni mustahkamlang.",
  "badge_uz": null,
  "cover_url": "https://oydinov.uz/media/courses/lesson_present_simple_video_thumb.svg",
  "categories": [{"id": 1, "name": "General English", "slug": "general-english"}],
  "user": {"status": "in_progress", "completed": 8, "total": 24, "percent": 33, "current_lesson_id": 9},
  "lessons": [
    {"id": 1, "number": 1, "title": "Introduction", "duration_minutes": 6, "tasks_count": 1, "has_video": true, "status": "done"},
    {"id": 2, "number": 2, "title": "Personal Pronouns", "duration_minutes": 9, "tasks_count": 2, "has_video": true, "status": "done"},
    …
    {"id": 9, "number": 9, "title": "Present Simple", "duration_minutes": 12, "tasks_count": 3, "has_video": true, "status": "current"},
    {"id": 10, "number": 10, "title": "Present Continuous", "duration_minutes": 11, "tasks_count": 3, "has_video": true, "status": "locked"},
    …
  ]
}
```
- **All** lessons are returned; the app shows the first 12 and a «Barchasini ko‘rsatish» row.
- `status`: `done` | `current` | `locked`. Exactly one lesson is `current` (none when the course is finished). Row meta «{min} daqiqa · {n} ta topshiriq · yakunlangan».
- Toast for a locked row: the next lesson after `current` → «Avval {cur}-darsdagi barcha majburiy topshiriqlarni muvaffaqiyatli bajaring.», later ones → «Darslar ketma-ket ochiladi. Avval {cur}-darsni yakunlang.» (`cur` = number of the `current` lesson).
- CTA «O‘qishni davom ettirish» → `GET /lessons/{user.current_lesson_id}`.

### `POST /courses/{id}/enroll` («Boshlash»)
No body. `201` on first enroll, `200` if already enrolled:
```json
{"enrollment": {"course_id": 1, "status": "in_progress", "completed": 8, "total": 24, "percent": 33,
                "current_lesson_id": 9, "started_at": "2026-12-07T11:05:30.482417Z",
                "last_opened_at": "2026-12-07T11:05:32.091703Z"}}
```
Opening a lesson (`GET /lessons/{id}`) also enrolls automatically, so calling this is optional.

---

## 6. Lessons (screens 04, 07)

Unlocking is sequential: lesson N+1 opens when **all required tasks of lesson N are passed** (any attempt). Lesson 1 is always open; done lessons stay open for review.

### `GET /lessons/{id}` (403 `lesson_locked` if locked)
Opening the lesson marks the course as recently opened (drives `continue_lesson`).
```json
{
  "id": 9,
  "course": {"id": 1, "title": "General English — A2", "lessons_count": 24},
  "number": 9,
  "title": "Present Simple",
  "description_uz": "Odatiy harakatlar, kundalik tartib va doimiy haqiqatlar haqida gapirishni o‘rganasiz. Video so‘ng uchta topshiriqni bajaring.",
  "duration_minutes": 12,
  "video": {
    "provider": "youtube",
    "video_id": "nvVdIJ0las0",
    "duration_sec": 290,
    "thumbnail_url": "https://oydinov.uz/media/lessons/lesson_present_simple_video_thumb.svg"
  },
  "notes": {
    "rules": [
      {"label": "I / You / We / They", "rule_uz": "+ fe’l", "example": {"text": "They work here.", "bold": ["work"]}},
      {"label": "He / She / It", "rule_uz": "+ fe’l-s/-es", "accent": "-s/-es", "example": {"text": "She works here.", "bold": ["works"]}},
      {"label": "Inkor", "rule_uz": "don’t / doesn’t + fe’l"}
    ],
    "examples": [
      {"text": "My morning routine starts at seven.",
       "tokens": [{"start": 11, "end": 18, "text": "routine", "sense_id": null}]}
    ]
  },
  "tasks": [
    {"id": 1, "order": 1, "type": "fill_gaps", "title": "Fill in the Gaps", "subtitle_uz": "Bo‘sh joyni to‘ldirish", "question_count": 8, "required": true, "status": "pending"},
    {"id": 2, "order": 2, "type": "multiple_choice", "title": "Multiple Choice", "subtitle_uz": "Test", "question_count": 10, "required": true, "status": "pending"},
    {"id": 3, "order": 3, "type": "lesson_review", "title": "Lesson Review", "subtitle_uz": "Yakuniy takrorlash", "question_count": 2, "required": true, "status": "pending"}
  ],
  "tasks_done": 0,
  "tasks_total": 3,
  "status": "current",
  "next_lesson_unlocked": false,
  "next_lesson": {
    "id": 10, "number": 10, "title": "Present Continuous", "duration_minutes": 11, "tasks_count": 3,
    "thumbnail_url": "https://oydinov.uz/media/lessons/lesson_present_continuous_video_thumb.svg",
    "status": "locked", "unlocked": false
  },
  "user": {"video_watched_sec": 0, "completed_at": null}
}
```
- Header «General English — A2 · 12 daqiqa», counter chip «9 / 24» = `number / course.lessons_count`.
- **Video**: embed YouTube `video.video_id`. If `video_id` is `null`, show `thumbnail_url` with the «Video tez orada» state; tasks still work. `duration_sec` («4:50» badge) may be `null`.
- **Notes**: `rules[]` → the 2-column grid (`label` bold | `rule_uz`, highlight the `accent` substring in `#5030D9`, then «: *example.text*» with the `bold` words bold). `accent` and `example` are optional. `examples[].tokens` are tappable words (`text[start:end]`, `end` exclusive) → save-word sheet via the vocab API (`sense_id` is reserved, currently `null`: use the vocab disambiguation endpoint with the sentence and the token). `notes` is `{"rules": [], "examples": []}` when the lesson has none (hide the accordion).
- **Task status**: `passed` («Bajarildi · 8 savol»), `failed` («Qayta urinish kerak · 10 savol», last finished attempt failed and none passed), `pending` (subtitle). Counter «0 / 3 bajarildi» = `tasks_done / tasks_total` (required tasks).
- Tasks: `fill_gaps` → FillGaps screen; `multiple_choice` → MultipleChoice (test); `lesson_review` → MultipleChoice (review mode).
- Tray: «Keyingi mavzu» enabled when `status == "done"` (= `next_lesson_unlocked`, or no next lesson) → LessonDone (`GET /lessons/{id}/result`).
- `next_lesson` is `null` for the last lesson.

### `PATCH /lessons/{id}/progress`
```json
{"video_watched_sec": 290}
```
| field | rule |
|---|---|
| `video_watched_sec` | int ≥ 0; the furthest position reached. Stored as max(old, new), capped at the video length. Does **not** add activity minutes (use `/me/activity/events`). |
| `completed` | optional `true`: only for lessons **without** required tasks (some courses have lessons without tasks yet) → marks the lesson done and unlocks the next. On a lesson with tasks → `400 tasks_required`. |

Response `200`:
```json
{"ok": true, "video_watched_sec": 290, "completed": false}
```

### `GET /lessons/{id}/result` (LessonDone)
```json
{
  "lesson_id": 9,
  "lesson_number": 9,
  "lesson_title": "Present Simple",
  "course": {"id": 1, "title": "General English — A2"},
  "passed": true,
  "accuracy_percent": 90,
  "correct": 18,
  "total": 20,
  "time_minutes": 9,
  "review": {"correct": 2, "total": 2, "passed": true},
  "review_tip_uz": "he / she / it bilan inkor — doesn’t + fe’l, fe’lga -s qo‘shilmaydi. He doesn’t drink coffee.",
  "tasks": [
    {"id": 1, "type": "fill_gaps", "title": "Fill in the Gaps", "status": "passed", "correct": 7, "total": 8},
    {"id": 2, "type": "multiple_choice", "title": "Multiple Choice", "status": "passed", "correct": 9, "total": 10},
    {"id": 3, "type": "lesson_review", "title": "Lesson Review", "status": "passed", "correct": 2, "total": 2}
  ],
  "course_progress": {"completed": 9, "total": 24, "percent": 38},
  "mistakes": [
    {"task_id": 1, "task_title": "Fill in the Gaps", "question_id": 2, "question_number": 2,
     "prompt": "My brother ___ (play) football every Saturday.", "user_answer": null, "revealed": true, "correct_answer": "plays"},
    {"task_id": 2, "task_title": "Multiple Choice", "question_id": 15, "question_number": 7,
     "prompt": "Every Sunday he ___ his grandmother.", "user_answer": "visit", "revealed": false, "correct_answer": "visits"}
  ],
  "next_lesson": {
    "id": 10, "number": 10, "title": "Present Continuous", "duration_minutes": 11, "tasks_count": 3,
    "thumbnail_url": "https://oydinov.uz/media/lessons/lesson_present_continuous_video_thumb.svg",
    "status": "current", "unlocked": true
  }
}
```
- Per task the result uses the **latest passed attempt**, otherwise the latest finished attempt (tasks without any finished attempt count as `pending` and add nothing).
- `passed` = all required tasks passed (DECISIONS.md). Pass screen: metrics «95%» `accuracy_percent`, «19/20» `correct/total`, «18 daq» `time_minutes` (video position + task time). Fail screen: «1/2» from `review` (`null` if the lesson has no review task), `review_tip_uz` after «Takrorlash uchun:».
- «Xatolarni ko‘rib chiqish (N)» = `mistakes` («{task_title} · {question_number}-savol», «Siz: {user_answer}», «To‘g‘ri: {correct_answer}»). `user_answer` is `null` if the question was skipped or only revealed.
- `next_lesson.unlocked` → «OCHILDI» vs «YOPIQ · AVVAL 9-DARSNI YAKUNLANG»; `null` after the last lesson.
- «Qayta urinish» on fail → start a new attempt of the review task.

---

## 7. Tasks and attempts (screens 05, 06)

Answers are **never** sent to the client; every answer is checked on the server.

### `GET /tasks/{id}` (403 `lesson_locked` if its lesson is locked)
Fill in the Gaps:
```json
{
  "id": 1, "order": 1, "type": "fill_gaps", "title": "Fill in the Gaps", "subtitle_uz": "Bo‘sh joyni to‘ldirish",
  "question_count": 8, "required": true, "status": "pending", "lesson_id": 9, "pass_percent": 70, "allows_reveal": true,
  "questions": [
    {"id": 1, "number": 1, "kind": "fill_gap", "topic_tag": "Present Simple", "before": "I ", "after": " (drink) tea every morning.",
     "hint_uz": "ega “I”. Present Simple’da fe’lga biror narsa qo‘shiladimi?"},
    {"id": 3, "number": 3, "kind": "fill_gap", "topic_tag": "Present Simple", "before": "She ", "after": " to school every morning.",
     "hint_uz": "ega “she” — uchinchi shaxs birlik. Fe’lning qaysi shakli kerak?"},
    …
  ]
}
```
Multiple Choice / Lesson Review:
```json
{
  "id": 3, "order": 3, "type": "lesson_review", "title": "Lesson Review", "subtitle_uz": "Yakuniy takrorlash",
  "question_count": 2, "required": true, "status": "pending", "lesson_id": 9, "pass_percent": 100, "allows_reveal": false,
  "questions": [
    {"id": 19, "number": 1, "kind": "multiple_choice", "topic_tag": "Present Simple", "prompt": "He ___ coffee in the evening.",
     "options": ["don’t drink", "doesn’t drink", "doesn’t drinks", "not drink"]},
    …
  ]
}
```
- Fill gap: render `before` + gap field + `after` (either may be `""`; a word in parentheses after the gap is the base word to transform). Tag = `topic_tag`. `hint_uz` is shown when the user taps «Yordam» (then send `hint_used: true`).
- MC: options are lettered A–D by index. Counter «4 / 10» = position / `question_count`.
- `pass_percent`: `fill_gaps` and `multiple_choice` pass at ≥ 70 % correct, `lesson_review` only at 100 %.

### `POST /tasks/{id}/attempts`
No body. Every call starts a new attempt (retry = new attempt). Response `201`:
```json
{"attempt_id": 1, "task_id": 1, "started_at": "2026-12-07T11:05:32.139178Z", "question_count": 8}
```
Task time (start → complete, max 15 min) is added to the daily activity automatically.

### `POST /attempts/{id}/answers`
Fill gap: `{"question_id": 3, "answer": "goes", "hint_used": true}` (`answer` required, ≤ 200 chars).
MC: `{"question_id": 15, "option_index": 1}` (0-based).

Matching for fill gaps: trimmed, case-insensitive, repeated spaces collapsed, curly apostrophes/quotes normalised (`don’t` = `don't`), trailing `.,!?;:` ignored; any of the accepted answers counts.

Fill gap, wrong (user may retry the same question — just post again):
```json
{"question_id": 3, "kind": "fill_gap", "correct": false, "counts_as_correct": false, "assisted": false, "hint_used": true,
 "revealed": false, "attempts": 1, "user_answer": "go",
 "feedback_uz": "Ega “she” bo‘lganda Present Simple’da fe’l -s yoki -es oladi. “go” fe’li qaysi qo‘shimchani oladi?",
 "progress": {"answered": 1, "correct": 0, "total": 8}}
```
→ «Hali to‘g‘ri emas» / «Siz yozdingiz: “{user_answer}”.» + `feedback_uz`. Buttons «Javobni ko‘rish» (→ reveal) and «Qayta urinish».

Fill gap, correct:
```json
{"question_id": 3, "kind": "fill_gap", "correct": true, "counts_as_correct": true, "assisted": true, "hint_used": true,
 "revealed": false, "attempts": 2, "user_answer": "goes",
 "feedback_uz": "He, she, it bilan fe’lga -s yoki -es qo‘shiladi.",
 "full_sentence": "She goes to school every morning.", "full_sentence_bold": ["goes"],
 "progress": {"answered": 1, "correct": 1, "total": 8}}
```
→ «To‘g‘ri!» (+ «Yordam bilan» tag if `assisted`), `feedback_uz`, then `full_sentence` italic with `full_sentence_bold` words bold.

Multiple choice (one answer per question; repeating the request returns the first result unchanged):
```json
{"question_id": 15, "kind": "multiple_choice", "correct": false, "counts_as_correct": false, "assisted": false,
 "hint_used": false, "revealed": false, "attempts": 1, "selected_index": 0, "correct_index": 1, "correct_answer": "visits",
 "feedback_uz": "He bilan Present Simple’da fe’l -s oladi: visits. Har yakshanba takrorlanadigan odat.",
 "explanation_uz": "He bilan Present Simple’da fe’l -s oladi: visits. Har yakshanba takrorlanadigan odat.",
 "progress": {"answered": 7, "correct": 6, "total": 10}}
```
→ correct: «To‘g‘ri!» + `explanation_uz`; wrong: «Noto‘g‘ri — to‘g‘ri javob {letter(correct_index)}» + `explanation_uz`.

Field meanings: `correct` = this submitted answer is right; `counts_as_correct` = the question counts as correct for the score (false after a reveal); `assisted` = correct with the hint; `progress.answered/correct/total` = questions answered or revealed / counted correct / questions in the task.
Errors: `400 validation_error` (missing `answer` / bad `option_index`), `400 invalid_question`, `404 not_found` (not your attempt), `409 attempt_finished`.

### `POST /attempts/{id}/reveal` (fill gaps only — «Javobni ko‘rish»)
`{"question_id": 2}` → `200`:
```json
{"question_id": 2, "correct_answer": "plays", "reveal_title_uz": "To‘g‘ri javob: plays",
 "reveal_explanation_uz": "play → plays. Unli + y bilan tugagan fe’llarga shunchaki -s qo‘shiladi.",
 "full_sentence": "My brother plays football every Saturday.", "full_sentence_bold": ["plays"],
 "requeued": true, "progress": {"answered": 2, "correct": 1, "total": 8}}
```
→ «**{reveal_title_uz}**» / `reveal_explanation_uz` + «Bu savol keyinroq yana beriladi.» when `requeued`. Button «Tushundim».
A revealed question **counts as wrong**. When `requeued` is `true` the client appends the question once more at the end of the attempt; answering it again is accepted (feedback as usual) but the score stays wrong. A second reveal of the same question returns `requeued: false` (do not append again).
Errors: `400 reveal_not_allowed` (MC/review), `409 already_answered` (already answered correctly), `409 attempt_finished`, `400 invalid_question`.

### `POST /attempts/{id}/complete`
No body. Call after the last question (also allowed early: unanswered questions count as wrong). Idempotent: calling again returns the same result.
```json
{
  "attempt_id": 3, "task_id": 3, "task_type": "lesson_review",
  "passed": true, "correct": 2, "total": 2, "percent": 100, "pass_percent": 100, "assisted": 0, "duration_sec": 240,
  "lesson": {"id": 9, "tasks_done": 3, "tasks_total": 3, "completed": true, "just_completed": true,
             "unlocked_next": true, "next_lesson_id": 10},
  "course_progress": {"completed": 9, "total": 24, "percent": 38}
}
```
- `lesson.completed` = all required tasks are passed (the lesson is done); `just_completed` = it became done with this call (count it once: activity «lessons» +1); `unlocked_next` = lesson done and a next lesson exists.
- After a test → back to Lesson (refresh `GET /lessons/{id}`). After the review → «Natijani ko‘rish» → `GET /lessons/{id}/result`.

---

## 8. Flows

**Lesson 9 happy path**: `GET /home` → hero → `GET /lessons/9` → play video (send `/me/activity/events` every ~30–60 s, `PATCH /lessons/9/progress` on pause/exit) → task 1: `GET /tasks/1` → `POST /tasks/1/attempts` → for each question `POST /attempts/{a}/answers` (retry / `reveal` + re-queue) → `POST /attempts/{a}/complete` → task 2, task 3 the same → «Keyingi mavzu» → `GET /lessons/9/result` → «Keyingi mavzu» → `GET /lessons/10`.

**FillGaps question loop** (client queue = `questions` in order):
1. User types → `answers`. `correct` → show success → next question.
2. Wrong → show error; «Qayta urinish» → post again (same question); «Javobni ko‘rish» → `reveal`; if `requeued`, push the question to the end of the queue → «Tushundim» → next.
3. Queue empty → `complete`.

**Activity sources** (server side, for other apps): `learning.services.activity.record_activity(user, kind, seconds=0, count=0, at=None)` with `kind` ∈ `lesson_video`, `task`, `lesson_completed`, `vocab_review` (count = words), `shadowing` (count = sessions), `speaking_ai`. Aggregated into the user's local date.
