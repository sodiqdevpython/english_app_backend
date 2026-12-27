# Kirish va ro'yxatdan o'tish — API

Base URL: `https://oydinov.uz/api/v1`. Asosiy yo'l — **Telegram bot kodi**: parol yo'q, foydalanuvchi Telegram id'si
bo'yicha ajratiladi. Xato ko'rinishi va tillar (`Accept-Language: en|uz`) — [API.md](API.md) dagidek.

## Qanday ishlaydi

1. Foydalanuvchi botga (`https://t.me/shokhacademy_bot`) `/start` yuboradi, bot 6 xonali kod beradi (60 soniya, bir martalik).
2. Ilova kodni `verify/` ga yuboradi:
   - Telegram tanish → `status: "ok"` va tokenlar, tamom;
   - yangi odam → `status: "register"`, `register_token` (30 daqiqa) va taklif qilingan ism / username.
3. Yangi odam ism va username kiritadi (`check/`), keyin daraja, maqsad, qiziqishlar — va `register/` tokenlarni qaytaradi.
4. Ilova `refresh` ni saqlaydi. Har yangilashda **yangi** `refresh` ham keladi (90 kunlik) — eskisining o'rniga saqlang.

Har Telegram foydalanuvchisida bitta kod bo'ladi: yangi `/start` eskisini shu zahoti bekor qiladi.

## Endpointlar

Hammasi `POST`, JSON, `/auth/telegram/` ostida (oxiridagi `/` shart). `link/` dan boshqasiga token kerak emas.

### `POST /auth/telegram/verify/`

```json
{"code": "285501"}
```

Kod — satr; bo'shliqlar olib tashlanadi. Javob `200`, ikki xil:

```json
{"status": "ok", "access": "…", "refresh": "…"}
```
```json
{"status": "register", "register_token": "…", "first_name": "Ali", "username": "ali_dev"}
```

- `first_name` — Telegramdagi ismdan, qoidaga moslab; bo'sh (`""`) bo'lishi mumkin;
- `username` — Telegram username; band bo'lsa `ali_dev2`, `ali_dev3`…; Telegramda yo'q bo'lsa ismdan yoki `user123456`.

Xatolar: `400 invalid_code` (noto'g'ri, eskirgan, almashtirilgan, ishlatilgan yoki 6 ta raqam emas), `429 throttled`,
`403 permission_denied` (akkaunt admin tomonidan o'chirilgan).

### `POST /auth/telegram/check/`

Ism va username'ni tekshiradi, hech narsa yaratmaydi.

```json
{"register_token": "…", "first_name": "Ali", "username": "ali_dev"}
```

`200 {"ok": true}` yoki:

```json
{"code": "validation_error", "detail": "Ma'lumotlar noto'g'ri. …",
 "fields": {"first_name": ["Ism faqat harflardan iborat bo'lishi kerak."], "username": ["Bu foydalanuvchi nomi band."]}}
```

`fields` da faqat xato maydonlar bo'ladi. `400 register_expired` — `register_token` yaroqsiz yoki 30 daqiqa o'tgan: botdan yangi kod.

| Maydon | Qoida |
| --- | --- |
| `first_name` | 2–30 belgi, faqat harflar (istalgan alifbo); `'` `’` `ʻ` `ʼ` `` ` `` faqat so'z ichida; raqam va bo'shliq mumkin emas |
| `username` | 3–30 belgi: lotin harflari, raqam, `_`; harf bilan boshlanadi; boshidagi `@` olib tashlanadi; katta-kichik harf farqisiz yagona |

### `POST /auth/telegram/register/`

```json
{"register_token": "…", "first_name": "Ali", "username": "ali_dev",
 "level": "B1", "daily_goal_minutes": 20, "interests": ["IT", "Kino"], "timezone": "Asia/Tashkent"}
```

Oxirgi to'rttasi ixtiyoriy (standart: `A2`, 20, `[]`, `Asia/Tashkent`); qoidalari `/me` va `/me/settings` dagidek
([API_learning.md](API_learning.md)). Bu yerda daraja tanlash 24 soatlik qulfni boshlamaydi.

`201 {"access": "…", "refresh": "…"}`. So'rov takror yuborilsa (ikki marta bosish) — xato emas, shu Telegramning mavjud
akkaunti uchun tokenlar qaytadi. Xatolar: `400 validation_error`, `400 register_expired`.

### `POST /auth/telegram/link/` (Bearer token bilan)

Eski parolli akkauntga Telegram ulash. `{"code": "285501"}` → `200`, tanasi `GET /me` bilan bir xil.

| code | HTTP | Ma'nosi |
| --- | --- | --- |
| `invalid_code` | 400 | kod yaroqsiz |
| `telegram_taken` | 409 | bu Telegram boshqa akkauntga ulangan |
| `already_linked` | 409 | akkauntda Telegram allaqachon bor |
| `throttled` | 429 | urinishlar ko'p |

Admin ham qo'lda ulashi mumkin: admin → «Telegram akkauntlar».

### `/me` dagi yangi maydonlar

- `telegram_linked` — `true` / `false`;
- `level_locked_until` — daraja shu vaqtgacha qulflangan (ISO), hozir o'zgartirish mumkin bo'lsa `null`.

`PATCH /me` `{"level": "B2"}` 24 soatda bir marta ishlaydi; undan oldin — `409 level_locked` (boshqa maydonlar ham
saqlanmaydi, vaqtni `level_locked_until` dan oling). O'sha darajaning o'zi yuborilsa — hech narsa o'zgarmaydi.

### `DELETE /auth/account/` (Bearer token bilan)

Kirgan foydalanuvchi o'z hisobini butunlay o'chiradi (ilova: Profil → «Hisobni o'chirish»). Javob — `204`, tanasiz.
Hisob bilan birga uning suhbatlari, ovoz yozuvlari (fayllari ham), lug'ati, dars natijalari va Telegram ulanishi
o'chadi; qaytarib bo'lmaydi. Faqat xarajat yozuvlari (`CostLog`) egasiz holda qoladi.

| Xato | HTTP | Qachon |
| --- | --- | --- |
| `staff_account` | 403 | admin yoki xodim hisobi — faqat admin panelidan o'chiriladi |

### Ochiq sahifalar (tokensiz, API dan tashqarida)

- `GET /privacy/` — maxfiylik siyosati;
- `GET /delete-account/` — hisobni qanday o'chirish yo'riqnomasi.

Ikkalasi ham inglizcha, keyin o'zbekcha; Google Play shu manzillarni so'raydi. Ilova nomi `APP_NAME` dan, aloqa
emaili `SUPPORT_EMAIL` dan olinadi (`.env`; email bo'sh bo'lsa faqat bot ko'rsatiladi).

## Cheklovlar

| Nima | Chegara | Kim bo'yicha |
| --- | --- | --- |
| Botdan kod olish | 5 / daqiqa | Telegram id |
| `verify/` | 5 / daqiqa (to'g'rilari ham sanaladi) | IP (`X-Forwarded-For`, bo'lmasa ulanish manzili) |
| `link/` | 5 / daqiqa | foydalanuvchi |
| Noto'g'ri kodlar, hamma birgalikda | 60 dan oshsa `verify/` va `link/` daqiqa o'tguncha 429 | butun server |
| `check/`, `register/` | 30 / daqiqa (umumiy `anon`) | IP |

Umumiy chegara `X-Forwarded-For` soxtalashtirilganda ham kod terishni to'xtatadi. Raqamlar `config/settings.py` da (`LOGIN_*`).

## Sinov kodi

`.env` dagi `TEST_LOGIN_CODE` (6 raqam) bilan doimiy sinov akkauntiga (`tester`, `telegram_id = -1`) kiriladi: muddati
yo'q, qayta-qayta ishlaydi. Bot bu kodni hech kimga bermaydi, `link/` da ishlamaydi, cheklovlar unga ham tegishli.
Qiymati faqat `.env` da turadi — hujjat, kod yoki chatga yozilmaydi. Bo'sh qoldirilsa — o'chirilgan. Vergul bilan
bir nechta kod yozish mumkin (kodni almashtirayotganda eskisi ham bir muddat ishlab turishi uchun); hammasi o'sha bitta
akkauntga kiradi.

## Botni sozlash

`.env`: `TELEGRAM_LOGIN_BOT_TOKEN` (kirish botining tokeni; ogohlantirish botining `TELEGRAM_BOT_TOKEN`idan alohida), `TELEGRAM_BOT_USERNAME`, `TELEGRAM_WEBHOOK_SECRET` (uzun tasodifiy: `A-Z a-z 0-9 _ -`), so'ng:

```bash
python manage.py migrate
python manage.py telegram_bot setup --url https://oydinov.uz   # webhook o'rnatadi
python manage.py telegram_bot info                             # holati, oxirgi xato
python manage.py telegram_bot remove                           # webhook'ni olib tashlaydi
python manage.py telegram_bot poll                             # faqat lokal; webhook turganda ishlamaydi
```

Telegram `POST /auth/telegram/webhook/` ni `X-Telegram-Bot-Api-Secret-Token` sarlavhasi bilan chaqiradi (mos kelmasa 403).
Bot faqat shaxsiy chatda ishlaydi: `/start` → kod. Akkaunti bor odamning boshqa matni boshqaruv paneliga xabar bo'lib tushadi, begonaga bir qatorlik eslatma qaytadi.

## Eski endpointlar (eski ilovalar uchun qoladi)

- `POST /auth/register/` `{"username","password","first_name"?}` → `201 {"id","username","first_name"}`
- `POST /auth/token/` `{"username","password"}` → `{"access","refresh"}`
- `POST /auth/token/refresh/` `{"refresh"}` → `{"access","refresh"}` (`refresh` — yangi)
