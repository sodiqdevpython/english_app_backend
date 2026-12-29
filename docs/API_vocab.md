# Vocab API: lug'at, takrorlash, AI kontent

This document is for the mobile developers. It covers the dictionary, "Mening lug'atim", review sessions (a fixed review ladder), stories and speech-to-text.

## General rules

- Base URL: `/api/v1/`. There is **no trailing slash** at the end of the URL.
- Every endpoint requires `Authorization: Bearer <access JWT>`. Without it the API returns 401 `{"code":"not_authenticated",...}`.
- Requests and responses are JSON, except `speech/transcribe`, which takes multipart.
- Times are ISO-8601 in UTC with a `Z` suffix, for example `"2026-12-08T04:00:00Z"`.
- Labels such as `next_review_label` are already computed in the user's local timezone.
- Labels the server makes itself (`next_review_label`, `label_uz`, rating labels, `error.message_uz`) and error messages come in the request's language — `Accept-Language: en` or `uz`; no header means Uzbek. The examples below show the Uzbek texts; in English they read `"today"`, `"tomorrow"`, `"in 3 days"`, `"in 2 weeks"`, `"again soon"`. Field names did not change. Word meanings and explanations stay Uzbek. See `API.md` → «Xabarlar tili».
- `image_url` is always an absolute URL and points to an SVG (800×600, `viewBox="0 0 800 600"`). The SVGs are sanitised.
  - On Flutter, use `flutter_svg`, for example `SvgPicture.network`.
  - The images contain no text.
  - `image_alt*` fields hold the Uzbek alt text for screen readers.
- `audio_url` and `narration_audio_url` are always `null`. Pronunciation and narration are produced on the device with TTS from `word` / `narration_en`.
- Uzbek text uses the correct apostrophes: o‘ and g‘ are U+2018, the tutuq belgisi (’) is U+2019.

### Error format

All errors have this shape:

```json
{"code": "nothing_to_review", "detail": "Hozircha takrorlash uchun so‘z yo‘q. ..."}
```

`detail` is ready-made Uzbek text that you can show to the user as-is. Validation errors also carry `fields`:

```json
{"code": "validation_error", "detail": "Ma'lumotlar noto'g'ri...", "fields": {"sense_id": ["Ma’no tanlanmagan."]}}
```

| HTTP | code | When |
|---|---|---|
| 400 | `validation_error` | Invalid field (see `fields`) |
| 400 | `invalid_query` | The search or generate query is not valid Latin-letter English, or is longer than 40 characters / 4 words |
| 400 | `invalid_result` | Wrong `rating` / `outcome` sent to a step result |
| 400 | `check_not_supported` | `check` was called on a step that cannot be checked (encoding or active_recall) |
| 400 | `audio_too_short` | No audio file, or shorter than 0.3 s |
| 404 | `not_found` | Not found, or belongs to another user |
| 404 | `word_not_found` | The `user_word_id` sent for `single_word` does not exist |
| 409 | `nothing_to_review` | There are no words for the session |
| 409 | `session_closed` | A result was sent to a session that is already completed |
| 413 | `audio_too_long` | Audio is longer than 15 s or larger than 5 MB |
| 422 | `no_speech` | STT returned empty text |
| 429 | `generation_limit` | The daily AI generation limit is used up (20 by default) |
| 429 | `throttled` | Too many requests: disambiguate 30/min, check and transcribe 40/min |
| 503 | `ai_unavailable` | Disambiguate: AI did not answer within ~10 s |
| 503 | `stt_unavailable` | The speech recognition service is down |

---

## 1. Dictionary

### GET `dictionary/search?q=<word>`

Light normalisation is applied: case, punctuation, plural and past forms (`issues` finds `issue`). If there is no exact match, the closest entry by prefix is returned (`obv` finds `obvious`). Every successful search (status other than `not_found`) is written to recent searches.

Response 200:

```json
{
  "status": "found",
  "query": "issue",
  "entry": {
    "id": 12, "headword": "issue", "ipa": "/ˈɪʃ.uː/", "audio_url": null,
    "frequency_rank": 258, "frequency_band": 500, "senses_count": 3,
    "senses": [
      {
        "id": 31, "pos": "noun", "pos_short": "n.", "word": "issue", "level": "B1",
        "meaning_uz": "muammo, masala", "meaning_uz_full": "muammo, masala; muhokama mavzusi",
        "example": {"text": "Climate change is a serious issue.", "highlight": "issue",
                    "translation_uz": "Iqlim o‘zgarishi jiddiy muammo."},
        "image_url": "https://api.example.uz/media/vocab/img/seed/issue-n1-funny.svg",
        "saved": false, "user_word_id": null
      }
    ]
  },
  "user_word_id": null,
  "suggestions": ["issued"]
}
```

`status` values:

- `found`: the word is in the dictionary. Use `senses[].saved` to show which senses are already saved.
- `in_library`: every sense of the entry is already saved. `user_word_id` points to the first saved sense. Show the "Bu so‘z lug‘atingizda bor" ("This word is in your vocabulary") screen.
- `not_found`: `entry` is `null`. Show the "AI bilan yaratish" ("Create with AI") button, which calls `dictionary/generate`. `suggestions` may still contain similar headwords.

`image_url` may be `null` while a sense has no images yet. In that case show a placeholder.

`frequency_rank` is the word's place among English words by how often they are used (1 is the most frequent). `frequency_band` is its group: `500` (1–500), `1000` (501–1000), `2000`, `3000`, `5000` or `10000`. Both are `null` for rare words. `level` is the CEFR level of the sense (`A1` … `C1`) or an empty string. American spellings find the British headword (`color` finds `colour`). The word detail (`senses/{sense_id}`, `me/words/{id}`) returns `level`, `frequency_rank` and `frequency_band` too.

### GET `dictionary/words`

Browse the dictionary. The 3000 most useful English words are prepared in advance, with meanings, examples and pictures, so opening one costs nothing and needs no waiting.

Query parameters (all optional; separate several values with commas):

- `band`: `500`, `1000`, `2000`, `3000`, `5000`, `10000`. `band=500,1000` gives the 1000 most frequent words.
- `level`: `A1` … `C2`. `pos`: `noun`, `verb`, `adjective`, …
- `saved`: `false` hides words the learner already has, `true` shows only those.
- `q`: beginning of the English word, or part of the Uzbek meaning.
- `ordering`: `frequency` (default, most frequent first) or `alphabet`.
- `page` (from 1), `page_size` (default 20, maximum 100).

An unknown `band`, `level`, `pos` or `ordering` returns 400.

```json
{
  "count": 498, "page": 1, "page_size": 20, "has_next": true,
  "items": [
    {"id": 90, "headword": "time", "word": "time", "ipa": "/taɪm/", "frequency_rank": 57, "frequency_band": 500,
     "level": "A1", "sense_id": 120, "pos": "noun", "pos_short": "n.", "meaning_uz": "vaqt",
     "image_url": "https://api.example.uz/media/vocab/img/packs/time-1-funny-3f2a91c0de.svg",
     "senses_count": 2, "saved": false}
  ]
}
```

`sense_id` is the main sense: save it with `POST me/words` or open it with the word detail endpoint.

### GET `dictionary/bands`

The frequency groups with the number of words in each and how many of them the learner has saved. Use it for the filter chips and progress ("212 of 500").

```json
[{"band": 500, "from": 1, "to": 500, "words": 498, "saved": 212},
 {"band": 1000, "from": 501, "to": 1000, "words": 487, "saved": 35}]
```

### GET `me/recent-searches?limit=4`

`limit` is 1–20 and defaults to 4. Results are sorted newest first.

```json
[{"query": "issue", "gloss_uz": "3 ta ma’no", "entry_id": 12, "searched_at": "2026-12-07T09:10:00Z"},
 {"query": "obvious", "gloss_uz": "yaqqol", "entry_id": 3, "searched_at": "2026-12-07T09:00:00Z"}]
```

### POST `dictionary/disambiguate`

This call finds the meaning of a word inside a sentence: a lesson sentence, a shadowing segment, or text pasted by the user. It is the only synchronous AI call. It takes about 2–4 s, with a maximum of about 10 s. Show a loader while it runs. Identical requests are cached for 24 hours.

Request:

```json
{"sentence": "The company will issue a statement tomorrow.", "token": "issue"}
```

Response 200:

```json
{
  "sense_id": 33, "entry_id": 12, "headword": "issue", "pos": "verb",
  "meaning_uz": "rasmiy ravishda chiqarmoq", "note_uz": "Gapdagi “will issue a statement” ma’noni aniqlab berdi.",
  "confidence": 0.92, "needs_choice": false,
  "alternatives": [],
  "in_library": false, "user_word_id": null, "can_generate": false
}
```

How to handle the response:

- `sense_id != null && !needs_choice`: show the meaning card. The "Saqlash" ("Save") button calls `POST me/words` with this `sense_id`.
- `needs_choice == true`: the model was not confident. Let the user pick one of `alternatives` (`[{sense_id, pos, meaning_uz}]`).
- `sense_id == null && can_generate`: the word or this sense is not in the dictionary. `meaning_uz` still holds the AI's short meaning. "AI bilan yaratish" calls `dictionary/generate` with `query=headword` and `context_sentence=sentence`.
- 503 `ai_unavailable`: show the error text and offer a fallback to `dictionary/search?q=<token>`.

### POST `dictionary/generate`

Starts AI generation. The work runs in the background.

Request:

```json
{"query": "gobsmacked", "context_sentence": "I was gobsmacked by the news."}
```

`context_sentence` is optional.

Response 202:

```json
{"job_id": 57, "status": "queued"}
```

If an identical job is already running, the same `job_id` is returned. If the word already exists, the job finishes as `succeeded` almost immediately and returns the existing entry.

### GET `dictionary/generate/{job_id}`

Poll this **every 1.5 s** until `status` is `succeeded` or `failed`. It usually takes 15–40 s. Stop after 90 s.

```json
{
  "job_id": 57, "status": "running", "query": "gobsmacked", "context_sentence": "I was gobsmacked by the news.",
  "steps": {"meaning": "done", "example": "done", "scenario": "running"},
  "entry": null, "context_sense_id": null, "error": null
}
```

- Job `status`: `queued`, `running`, `succeeded` or `failed`.
- `steps.*`: `pending`, `running`, `done` or `failed`. `scenario` can also be `partial`: the word is ready, but some images did not come out. Missing images are filled in automatically later.
- Use `steps` for the 3-step progress UI: "Ma’no", "Misol", "Ssenariy" ("Meaning", "Example", "Scenario").
- On `succeeded`, `entry` has the same shape as in `search`. `context_sense_id` is the sense that matches the context sentence; preselect it.
- On `failed`:
  - `error` is `{"code": "not_a_word" | "ai_unavailable" | "ai_timeout" | "ai_refused" | "failed", "message_uz": "..."}`.
  - `query` and `context_sentence` come back unchanged, so the form can be pre-filled again for "Qayta urinish" ("Try again").

---

## 2. My vocabulary

### POST `me/words`: save a word

Request:

```json
{"sense_id": 33, "source": "context", "context_sentence": "The company will issue a statement tomorrow.",
 "context_ref": {"type": "lesson", "id": 14, "title": "Business news"}}
```

- `source`: `dictionary_search` (default), `context`, `lesson`, `shadowing`, `ai_generated` or `story`.
- `context_ref` is optional. Fields:
  - `type` is one of `lesson`, `shadowing_segment`, `user_paste`, `story`;
  - `id`, `segment_index` and `title` are optional.

Response: 201 for a new word, 200 if it was already saved (idempotent).

```json
{"created": true, "user_word": {
  "id": 101, "sense_id": 33, "word": "issue", "pos": "verb", "pos_short": "v.",
  "meaning_uz_short": "rasmiy ravishda chiqarmoq", "image_url": "https://.../issue-v1-funny.svg",
  "status": "learning", "mastery_level": 0, "next_review_at": null, "next_review_label": null,
  "saved_at": "2026-12-07T09:12:00Z"}}
```

Below, this `user_word` shape is called a **word row**.

- `status`: `due` (due today), `learning` or `mastered` (recall stability ≥ 21 days).
- `mastery_level` is 0–4, for the progress dots. It is based on recall stability: 0 = new, 1 = <1 day, 2 = <7, 3 = <21, 4 = ≥21.
- `next_review_label` examples: `"bugun"` (today), `"ertaga"` (tomorrow), `"3 kundan so‘ng"` (in 3 days), `"2 haftadan so‘ng"` (in 2 weeks), `"1 oydan so‘ng"` (in 1 month).

### GET `me/words?state=all|due|learning|mastered&q=&limit=20&cursor=`

The list is sorted newest saved first. It uses cursor pagination: request the next page with `cursor=<next_cursor>`. `q` searches the word and its Uzbek meaning.

```json
{
  "counts": {"saved": 24, "mastered": 6, "learning": 18, "due": 4, "mastered_ratio": 0.25},
  "items": [ /* word rows */ ],
  "next_cursor": "88",
  "remaining": 4
}
```

- `remaining` is the number of items left after this page. Use it for the "Yana 4 ta so‘z" ("4 more words") button.
- `counts` always covers the whole vocabulary, regardless of the filter.

### GET `me/words/summary`: home / vocabulary card

```json
{"due_count": 7, "new_count": 6, "review_count": 1, "estimated_minutes": 3,
 "preview_images": ["https://.../a.svg", "https://.../b.svg", "https://.../c.svg"],
 "counts": {"saved": 9, "mastered": 0, "learning": 9, "due": 1}}
```

- `due_count` = `review_count` + `new_count`.
- `new_count` counts at most the learner's daily pace of new words (5, 10 or 15; ready dictionary words are counted when the own queue is empty).
- `estimated_minutes` assumes about 20 s per word.

### GET `me/words/{user_word_id}`: word detail

### GET `senses/{sense_id}`: same detail for an unsaved sense

Personal (interest-based) scenarios are switched off: `personal` is always `{"interest": null, "status": "no_interest", "interests": []}` and `?interest=` is ignored. The `personal` parts of the example below show the old shape only.

```json
{
  "user_word_id": 101, "sense_id": 3, "entry_id": 3, "word": "obvious", "ipa": "/ˈɒb.vi.əs/",
  "level": "B1", "frequency_rank": 1950, "frequency_band": 2000,
  "pos": "adjective", "pos_short": "adj.", "audio_url": null,
  "meaning_uz": "yaqqol, ayon, aniq ko‘rinib turgan", "meaning_uz_short": "yaqqol, ayon",
  "definition_en": "Easy to see or understand.",
  "examples": [{"text": "It was obvious that he was tired.", "highlight": "obvious", "translation_uz": "..."}],
  "synonyms": ["clear", "evident", "apparent"],
  "image_url": "https://.../word_obvious_elephant.svg",
  "scenarios": [
    {"kind": "general", "image_url": "...", "image_alt_uz": "...", "example_en": "...", "highlight": "obvious",
     "translation_uz": "..."},
    {"kind": "personal", "interest": "Gaming", "image_url": "...", "image_alt_uz": "...", "example_en": "...",
     "highlight": "obvious", "translation_uz": "..."},
    {"kind": "funny", "image_url": "...", "image_alt_uz": "...", "example_en": "...", "highlight": "obvious",
     "translation_uz": "..."}
  ],
  "personal": {"interest": "Gaming", "status": "ready", "interests": ["Gaming", "IT"]},
  "saved": true, "status": "learning", "mastery_level": 1,
  "next_review_at": "2026-12-09T04:00:00Z", "next_review_label": "2 kundan so‘ng",
  "context": {"sentence": "It was obvious ...", "source": "lesson", "ref": {"type": "lesson", "id": 14}}
}
```

- Scenario order: general, personal (if present), funny. `highlight` is the word form to highlight in `example_en`.
- `personal.status`:
  - `ready`: the personal scenario is present.
  - `generating`: it is being generated in the background. **Poll the same URL again after about 3–5 s, 2–3 times.**
  - `no_interest`: the profile has no interests set, so there is no personal scenario.
- `interests` is the list of user interests, for the chips. Valid values: `IT`, `Gaming`, `Futbol`, `Sayohat`, `Biznes`, `Kino`, `Musiqa`.
- For an unsaved sense (`senses/{id}`): `saved=false`, and `user_word_id`, `status` and `next_review_*` are `null`.
- If the sense has no content (images and scenarios) yet, generation starts automatically. Until it finishes, `scenarios` may be empty and `image_url` may be `null`.
- `context` is `null` if the word was not saved with a context.

### DELETE `me/words/{user_word_id}`

Response 204. The word's review history is deleted too.

---

## 3. Review sessions

### POST `reviews/sessions`

Request:

```json
{"mode": "daily"}
{"mode": "hard_words"}
{"mode": "single_word", "user_word_id": 101}
```

Modes:

- `daily`: daily practice.
  - Words that are **due** come first, one question each (`payload.ask = "self"`): the learner looks, recalls and
    presses «Eslayman» / «Eslay olmadim». The step type changes from rung to rung of the ladder: `active_recall`,
    `reverse_recall`, `context_transfer`, and round again. At most 20 reviews in a session.
  - If all due words fit, **new words** follow — at most 5 in a session and no more than the learner's daily pace
    (`vocab_new_per_day` in `me/settings`: 5, 10 or 15). When the learner's own queue is empty, the server adds
    ready dictionary words at their level.
  - Each new word is learned in four steps, with no self-rating: `encoding` (one page), `active_recall` with
    `ask = "choice"` (pick the meaning out of `options`), `reverse_recall` with `ask = "input"` (type or say the
    word) and `sentence` (make a sentence with it; optional). The words are interleaved:
    E(w1), E(w2), C(w1), E(w3), C(w2) …, then the input steps, then the sentence steps.
  - If an unfinished `daily` session already exists today, that session is returned with **200** (resume). A new
    session returns **201**.
- `hard_words`: words missed or answered with help in the last 7 days. One `reverse_recall` step each
  (`ask = "input"`, `practice = true`): extra practice that does not change the review dates.
- `single_word`: practice one word with the same four learning steps (`encoding` only if the word is new).
- If there are no words, the API returns 409 `nothing_to_review`.

Response (also returned by `GET reviews/sessions/{id}`):

```json
{
  "session_id": 9, "mode": "daily", "status": "active", "total_steps": 12, "answered_steps": 0,
  "next_step_id": 201,
  "steps": [ /* step objects */ ],
  "story": {"id": 4, "status": "pending", "step_id": 213},
  "created_at": "2026-12-07T09:20:00Z", "finished_at": null
}
```

- When the app reopens, continue from `next_step_id`. Each step's `result` shows whether it has already been answered.
- `story` is `null` unless the story is switched on in the admin (it is off by default; see §4).

### Step object

```json
{"id": 201, "index": 1, "total": 12, "type": "encoding", "user_word_id": 101, "sense_id": 3,
 "requeued_from": null, "payload": { ... }, "result": null,
 "progress": {"remembered": 2, "level": 1}}
```

- `index` / `total` drive the progress bar ("3/12"). `total` can grow when steps are requeued.
- `requeued_from`: if the step is a repeat, this is the id of the original step. Show the "yana bir bor" ("one more time") label.
- `progress`: how well the word is known so far. `remembered` is the number of successful answers (rating ≥ 3) over all sessions ("2 marta eslandi"); `level` is the same 0–4 value as `mastery_level`. It is `null` for steps without a word.

#### What every question payload carries (`ask`, `practice`, `options`)

- `ask`: how the app asks this step — `"choice"` (pick the meaning from `options`), `"input"` (type or say the
  English word) or `"self"` (look, recall, then «Eslayman» / «Eslay olmadim»). An old step without `ask` is asked
  the old way.
- `practice`: `true` when the answer does not move the word on the ladder (the steps of a word learned today, and
  repeats of a missed question). The app then hides the "next review" line.
- `options` (only with `ask = "choice"`): the wrong answers, taken from the ready dictionary; the right one is the
  step's own word. The app shuffles them.
- `progress` of the step object is `{"remembered", "level", "next_if_correct_uz"}`; the last one is the text for
  «Keyingi takrorlash» after a right answer ("ertaga", "4 kundan so‘ng" …).
- There is no choice of the next date any more: `schedule_options`, `rating_preview` and `rating_intervals` are
  gone, and a `next_review_days` sent by an old app is ignored.

#### `encoding`: introducing the word

```json
{"word": "obvious", "ipa": "/ˈɒb.vi.əs/", "pos": "adjective", "meaning_uz": "Yaqqol, ayon", "audio_url": null,
 "definition_en": "Easy to see or understand.", "synonyms": ["clear", "evident"],
 "scenarios": [
   {"kind": "funny", "image_url": "...", "image_alt": "...", "example_en": "The elephant thought ...",
    "highlight": "obvious", "translation_uz": "..."},
   {"kind": "general", "image_url": "...", "image_alt": "...", "example_en": "...", "highlight": "obvious",
    "translation_uz": "..."},
   {"kind": "personal", "interest": "Gaming", "image_url": "...", "image_alt": "...", "example_en": "...",
    "highlight": "obvious", "translation_uz": "..."}
 ]}
```

Personal (interest-based) scenarios are no longer generated. The app shows one page: the word, its picture, the meaning and one example. Answering this step puts the word on the first rung: its first review is due the next day. `synonyms` holds at most 4. Result request:

```json
{"seen": true, "scenario_kinds_viewed": ["funny", "general"], "elapsed_ms": 9000}
```

#### `active_recall`: word → meaning (recognition)

```json
{"word": "obvious", "ipa": "/ˈɒb.vi.əs/", "pos": "adjective", "audio_url": null,
 "reveal": {"image_url": "...", "image_alt": "...", "meaning_uz": "Yaqqol, ayon",
            "example_en": "The elephant thought ...", "highlight": "obvious"},
 "rating_preview": {"1": "tez orada yana", "2": "bugun yana", "3": "2 kundan so‘ng", "4": "1 haftadan so‘ng"},
 "rating_intervals": {"1": 86400, "2": 86400, "3": 172800, "4": 691200}}
```

- `rating_preview` / `rating_intervals` shown in the example above are no longer sent; `ask` and (for `"choice"`)
  `options` are.
- `ask = "choice"`: the learner picks the meaning; `ask = "self"`: they recall it and press «Eslayman» (`rating` 3)
  or «Eslay olmadim» (`rating` 1).
- The `reveal` scenario changes from review to review. `reverse_recall` rotates its picture the same way.

Result request (`rating` ≥ 3 counts as remembered):

```json
{"rating": 3, "elapsed_ms": 5200}
```

#### `reverse_recall`: picture → word (recall)

```json
{"image_url": "...", "image_alt": "...", "scenario_kind": "funny",
 "answer": {"word": "obvious", "meaning_uz": "yaqqol, ayon"},
 "letters": 7, "max_hints": 2, "synonyms": ["clear", "evident", "apparent"],
 "feedback": {"exact_uz": "Rasmdagi vaziyat: ...", "wrong_uz": "Rasmga yana qarang: ...",
              "synonym_prefix_hint": "ob…"}}
```

The answer is included in the payload because the hints and the reveal need it. Do not show it until the user answers. UI flow:

1. The user answers by voice or keyboard.
   - Voice: `POST speech/transcribe` returns `text`, then call `POST reviews/steps/{id}/check` with `{"text": ...}`.
   - Keyboard: call `check` directly with the typed text.
2. Use the `check` result (`exact`, `synonym` or `wrong`) to show feedback:
   - `exact`: show `feedback.exact_uz`.
   - `synonym`: "Yaqin! Bu ma’nodosh so‘z — boshqa so‘zni eslang" ("Close! That is a synonym — think of another word") plus `synonym_prefix_hint`.
   - `wrong`: show `feedback.wrong_uz`.
3. Hints: first `letters` (the number of letters / underscores), then the first letter. There are at most `max_hints` hints.
4. "Bilmayman, ko‘rsat" ("I don't know, show me") gives the outcome `no_recall`.

Result request:

```json
{"outcome": "exact", "hints_used": 0, "input_mode": "voice", "heard_text": "obvious", "attempts": 1,
 "elapsed_ms": 8000}
```

`outcome` values:

| outcome | meaning | counts as |
|---|---|---|
| `exact` | recalled the word itself | remembered (if `hints_used > 0`, the server turns it into `assisted`) |
| `assisted` | recalled with a hint | not remembered |
| `synonym` | gave only a synonym, then gave up | not remembered |
| `wrong` | gave a wrong answer and gave up | not remembered |
| `no_recall` | "Bilmayman" ("I don't know") | not remembered |
| `recognition_failed` | did not recognise the word even after seeing it (UI's "Tanimadim", "I didn't recognise it") | **not counted** (the schedule is unchanged) |

With `ask = "input"` the app checks the typed or spoken word on the phone (speech is recognised on the device) and
sends the outcome; a word the recogniser misheard is not a miss — the learner says it again or types it. With
`ask = "self"` the app sends `exact` for «Eslayman» and `no_recall` for «Eslay olmadim».

#### `sentence`: make a sentence with the word (optional)

```json
{"word": "obvious", "ipa": "/ˈɒb.vi.əs/", "pos": "adjective", "meaning_uz": "Yaqqol, ayon", "min_words": 5,
 "example_en": "It was obvious where the elephant was hiding.", "highlight": "obvious"}
```

The learner types or says a sentence of at least `min_words` words that contains the word. It is checked on the
phone only: the sentence is not sent to the server or to the AI and is not stored. Result request:

```json
{"done": true, "input_mode": "voice", "elapsed_ms": 9000}
```

`done: false` means the step was skipped. The step never changes the schedule.

#### `context_transfer`: new situation → word (recall)

```json
{"image_url": "...", "image_alt": "...", "chip_uz": "Yangi vaziyat",
 "narration_en": "Tom hid behind a thin tree ...", "narration_audio_url": null,
 "hint_uz": "Yordam: bu so‘zni avval ... rasmi bilan o‘rgangansiz.",
 "answer": {"word": "obvious", "meaning_uz": "yaqqol, ayon", "sentence_en": "It was obvious where Tom was.",
            "highlight": "obvious", "explanation_uz": "..."},
 "synonyms": ["clear", "evident"]}
```

- Play `narration_en` with device TTS. The user names the word that fits the situation. Answer checking and results work exactly as in `reverse_recall` (same `outcome` values).
- `hint_uz` is the hint that leads back to the original image.
- After answering, show `answer.sentence_en` (with `highlight`) and `explanation_uz`.

### POST `reviews/steps/{step_id}/check`

Checks an answer without saving it. Use it for `reverse_recall`, `context_transfer` and `story` steps.

Request:

```json
{"text": "it was obvious"}
```

Responses:

```json
{"outcome": "exact"}
{"outcome": "synonym", "matched_synonym": "evident"}
{"outcome": "wrong"}
```

Matching is lenient:

- case, punctuation, and the articles a/an/the/to are ignored;
- word forms are accepted (attempts/attempted → attempt);
- for words of 6 or more letters, a single-letter typo is accepted;
- the target word inside a longer phrase also matches.

The check does not change the schedule. The final result always goes through `result`.

### POST `reviews/sessions/{id}/steps/{step_id}/result`

The request body depends on the step type (see above). The endpoint is idempotent: sending the same step again returns `duplicate: true` and changes nothing.

```json
{"accepted": true, "requeued": true, "duplicate": false,
 "next_due_at": "2026-12-08T09:21:00Z", "total_steps": 13,
 "requeued_step_id": 214,
 "requeued_step": { /* step object: append it to the end of the queue */ }}
```

- Ratings of 1 or 2 (Again/Hard), and recall outcomes `assisted`, `synonym`, `wrong` or `no_recall`, append the word **once** more to the end of the session. For `reverse_recall`, the repeat uses a different picture.
- Add `requeued_step` to your local list and update `total`.
- Requeued steps are not requeued again.
- `recognition_failed` is not requeued.
- `next_due_at` is the word's next review time.

### POST `reviews/sessions/{id}/complete`

Call this when the last step (and the story, if any) is finished. It is idempotent: a repeated call returns the same summary.

```json
{
  "session_id": 9,
  "independently_recalled": 2, "total": 3, "reviewed": 3, "extra_practice": 1, "minutes": 1,
  "dimensions": {"meaning": {"correct": 2, "total": 3}, "recall": {"correct": 1, "total": 2}},
  "hard_words": {"total": 1, "items": [
    {"user_word_id": 103, "word": "conceal", "meaning_uz_short": "yashirmoq", "image_url": "...",
     "next_review_at": "2026-12-08T09:22:00Z", "next_review_label": "ertaga"}]},
  "next_review": {"at": "2026-12-08T09:21:00Z", "date": "2026-12-08", "label_uz": "ertaga ertalab",
                  "approx_count": 5},
  "story_recall": "exact"
}
```

- `independently_recalled`: words whose first recall answer was `exact` with no hint (or, for words with no recall step, `active_recall` ≥ 3). Displayed as "3 tadan 2 tasini mustaqil esladingiz" ("You recalled 2 of 3 on your own").
- `dimensions.meaning`: words whose meaning was recognised (`active_recall` ≥ 2, or a recall outcome of exact/assisted/synonym).
- `dimensions.recall`: number of words recalled `exact` on the first attempt, out of words that had a recall step.
- `next_review` is `null` when no reviews are scheduled.
- `story_recall` is `null` when there was no story.
- Completing a session writes `vocab_review` to the learning-activity log (streak / weekly time).

---

## 4. Story

After a `daily` or `hard_words` session is created, the story is generated in the background (about 5–15 s). If the AI fails, a simple template story is built instead, so the status always ends up `ready`. The story step is not counted in `index`/`total`.

### GET `stories/{story_id}`

Poll every 2 s while `status` is `pending`. A good moment to start is from the middle of the session; by the end of the session it is usually ready. If it is still `pending` after 30 s, skip the story and call `complete`.

```json
{
  "id": 4, "status": "ready", "level": "A2", "session_id": 9, "step_id": 213, "generated_by": "ai",
  "target_words": ["enormous", "attempt", "obvious"],
  "scenes": [
    {"index": 1, "image_url": "...", "image_focus": "50% 50%",
     "narration_en": "An enormous elephant made an attempt to hide.",
     "segments": [{"t": "An "}, {"t": "enormous", "sense_id": 5}, {"t": " elephant made an "},
                  {"t": "attempt", "sense_id": 8}, {"t": " to hide."}]},
    {"index": 2, "image_url": "...", "image_focus": "50% 50%", "narration_en": "It was ... that everyone could see him.",
     "recall": {"before": "It was", "after": "that everyone could see him.", "answer_sense_id": 3,
                "answer_word": "obvious", "meaning_uz": "yaqqol, ayon", "synonyms": ["clear", "evident"]}},
    {"index": 3, "image_url": "...", "image_focus": "50% 50%", "narration_en": "...", "segments": [ ... ]}
  ],
  "word_cards": {
    "5": {"word": "enormous", "ipa": "/ɪˈnɔː.məs/", "pos": "adjective", "meaning_uz": "ulkan, juda katta",
          "in_library": true},
    "8": {"word": "attempt", "ipa": "/əˈtempt/", "pos": "noun", "meaning_uz": "urinish", "in_library": false}
  }
}
```

`status` is `pending`, `ready` or `failed`. While pending, `scenes` is `[]`.

**Scenes 1 and 3: tappable words.** Render `segments` in order. Segments that have a `sense_id` are highlighted and tappable. Tapping one opens a mini card from `word_cards[str(sense_id)]`. If `in_library=false`, the card shows a "Saqlash" ("Save") button, which calls `POST me/words` with `{sense_id, source: "story"}`.

**Scene 2: fill-the-gap recall.** Show `before ___ after`. The user's answer is checked with `POST reviews/steps/{step_id}/check`. "Ko‘rsat" ("Show") reveals `answer_word`.

When the story is finished, send its result. It does not change the schedule:

```json
POST reviews/sessions/{session_id}/steps/{step_id}/result
{"recall_outcome": "exact", "words_opened": [8], "elapsed_ms": 40000}
```

`recall_outcome` is `exact` or `shown`.

---

## 5. Speech to text

### POST `speech/transcribe` (multipart)

The form field is `audio`. Accepted formats are m4a, aac, wav, ogg, webm and mp3. Limits: ≤ 15 s and ≤ 5 MB. Throttle: 40/min.

```json
{"text": "obvious", "duration": 1.4}
```

Errors:

- 400 `audio_too_short`
- 413 `audio_too_long`
- 422 `no_speech`: nothing was heard. Offer "Qayta gapiring" ("Speak again") or keyboard input.
- 503 `stt_unavailable`: switch to keyboard input.

Send the returned `text` to `check` for grading.

---

## 6. The review ladder and statuses (for reference)

- Every learned word has one interval (`recall_stability`, in days) on a fixed ladder:
  **1 → 2 → 4 → 7 → 15 → 30 → 60** days.
- Learning a new word (`encoding`) puts it on the first rung: it is due the next day. The other steps of that day
  are practice and do not move it.
- On a review day a remembered word moves one rung up; a missed word goes back to 1 day and is asked once more in
  the same session as practice (at most 15 repeats in a session).
- A word is **due** when its time falls before the end of today (user's timezone).
- A word is **mastered** once it has passed the 30-day review (interval ≥ 60 days).
- Using an own word in the AI conversation counts as one remembered review, once per word per day: a due word
  moves one rung up, a word that is not due yet starts its current interval again from today.
- Parameters are configured in the admin under "Lug‘at sozlamalari" ("Vocabulary settings"):
  - new words per day (used when the profile has no pace of its own): 10
  - new words per session: 5
  - reviews per session: 20
  - mastered threshold: 60 days
  - AI generations per day: 5
  - story after a session: off
