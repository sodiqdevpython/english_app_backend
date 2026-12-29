# Speaking AI — backend

Ingliz tilini o'rganuvchilar uchun ilova (ShoxAcademy) backendi: AI bilan ovozli suhbat, kurslar, lug'at, shadowing. Asl texnik topshiriq: [docs/SPEC.md](docs/SPEC.md), mobil ilova uchun API: [docs/API.md](docs/API.md).

> **Joriy holat (2026-12-20), topshiriqdan farqlar:** talaffuz baholanmaydi (wav2vec2 olib tashlangan); B rejim — LiveKit qo'ng'irog'i emas, A rejim bilan bir xil HTTP endpointdagi "qo'llarsiz" chat (telefonda VAD + telefon TTS); LiveKit/Kokoro `live` profili ortida o'chiq; suhbat va hisobot Claude `low` effort (javob ~2 s, hisobot ~15 s); tugagan/tashlab ketilgan suhbat davom ettirilmaydi (`close_stale_conversations`). Kutilayotgan: Telegram token va FCM fayllari.

## Tarkib

| Qism | Texnologiya | Qayerda |
| --- | --- | --- |
| API + admin panel | Django 5 + DRF + SimpleJWT | VPS, `web` konteyneri |
| Boshqaruv paneli (`/dashboard/`) | React 19 + TypeScript + Tailwind 4 (Vite) | `web` konteyneri, `frontend/` |
| Fon vazifalari | Celery + Redis (`worker`, `analysis`, `beat`) | VPS |
| Baza | PostgreSQL 17 (+ har kecha zaxira nusxa) | VPS |
| Nutqni matnga aylantirish | telefonning o'zida (TinyASR), bepul | ilova |
| STT (faqat eski ilovalar uchun) | faster-whisper large-v3-turbo, GPU | noutbuk, `stt_worker/` + jprq tunneli |
| AI suhbatdosh va hisobot | Claude Haiku 5.5 (`claude-haiku-5-5`, effort `low`, prompt caching) | bulut |
| B rejim (qo'llarsiz chat) | A rejim bilan bir xil `turns/` endpoint; VAD va TTS telefonda | — |
| (o'chiq) eski B rejim | LiveKit server + LiveKit Agents (Silero VAD, Kokoro TTS), compose profili `live` | VPS, `livekit`, `live_agent` |

```
speaking/
  models.py              Topic, Conversation, Turn, Report, AISettings, CostLog, DailyCost, ServiceStatus, Device
  views.py               API (docs/API.md)
  admin.py               Django admin: mavzular, sozlamalar, suhbatlar (audio pleer), hisobotlar, xarajatlar
  tasks.py               Celery: hisobot, noutbuk tekshiruvi (15 s), tashlab ketilgan suhbatlarni yopish (5 daq), audio tozalash, xarajatlar, ogohlantirishlar
  services/stt/          laptop.py, router.py (faqat noutbuk; pullik bulut STT yo'q)
  services/llm/claude.py suhbat javobi va hisobot tahlili (structured output)
  services/analysis/     fluency.py, report.py (verbatim STT parallel -> ravonlik -> Claude)
  services/live.py       (eski) LiveKit token, premium tekshiruvi
  live/                  (eski, o'chiq) LiveKit agenti: agent.py (worker), call.py (qo'ng'iroq), stt.py, llm.py, tts.py (Kokoro),
                         persistence.py (Turn'larni saqlash), protocol.py (ilova bilan data xabarlar)
learning/                profil, kunlik faollik/streak, /home, kurslar, darslar (YouTube), topshiriqlar, natijalar (docs/API_learning.md)
vocab/                   lug'at: qidiruv, AI bilan so'z yaratish (Claude + SVG rasm), zich takrorlash zinapoyasi (1→2→4→7→15→30→60 kun), takrorlash sessiyalari, hikoya (docs/API_vocab.md)
shadowing/               shadowing videolari va segmentlari (YouTube subtitrlari / STT importi), sessiyalar (docs/API_shadowing.md)
dashboard/               boshqaruv paneli API'si: statistika, faollik lentasi, foydalanuvchilar, reyestrga asoslangan CRUD (resources.py)
frontend/                boshqaruv paneli (React): yig'ilgani /dashboard/ dan beriladi
stt_worker/              noutbukdagi Whisper servisi (FastAPI) + start.ps1 (jprq tunneli bilan)
```

Seed buyruqlari (`web` ishga tushganda avtomatik, idempotent, tarmoqsiz): `seed_topics`, `seed_learning`, `seed_shadowing`, `seed_vocab`.
Lug'atdagi 3000 ta eng ko'p ishlatiladigan so'z — quyidagi «Tayyor so'zlar to'plamlari» bo'limida.
IELTS Speaking savollar bazasi (36 ta Part 1 mavzusi, 32 ta kartochka + Part 3 savollari) `speaking` `0006` migratsiyasida bir marta yuklanadi va admin'da («IELTS mavzulari») tahrirlanadi; `seed_ielts` — yetishmayotganlarini qo'lda qayta yuklash.
Mavzu bo'yicha mashq (ilovadagi «Mavzular»): har bir qism uchun 20 tadan mavzu, har biriga 20 ta so'z va 10 ta collocation/ibora (`speaking/seed/topic_bank.py`) `0007` migratsiyasida yuklanadi (ikkinchi yarmini ishlab turgan bazaga `0008` qo'shadi), admin'da «Mashq mavzulari»da tahrirlanadi; savollar IELTS bazasidagi mavzudan olinadi. Suhbat paytida ko'rsatiladigan maslahat so'zlar (mavzu so'zlari + o'quvchi lug'at bo'limida yodlayotgan so'zlar) va ularni gapdan topish — `speaking/services/hints.py`. Erkin suhbatda AI o'quvchi yodlayotgan so'zlarni vaqti-vaqti bilan o'zi ishlatadi va unga profildagi ismi bilan murojaat qiladi (`prompts.LEARNER_WORDS_BLOCK`, `LEARNER_NAME_BLOCK`).
Kontent yaratish (lokal, Claude bilan): `generate_lesson_content --course <slug>`, `import_segments <video_id>`; natijani `export_lesson_content` / `export_shadowing_seed` bilan seed fayliga yozing.

## Tayyor so'zlar to'plamlari (3000 so'z, API'siz)

Eng ko'p ishlatiladigan 3000 ta inglizcha so'z oldindan tayyorlanadi: ma'nolari, misollari va har ma'noga uchta rasm.
Matn va rasm tavsiflari `vocab/seed/packs/NNNN.json` fayllarida (yozish qoidalari: `vocab/seed/PACKS.md`), rasmlarni
server o'zi chizadi — `vocab/art/` (odamlar, hayvonlar, 900 dan ortiq buyum va joylar; tavsif tili: `vocab/art/GUIDE.md`,
ro'yxat: `CATALOG.md`). Claude API chaqirilmaydi.

- **Yuklash:** Celery har daqiqada `vocab.tasks.sync_packs` ni ishga tushiradi: kod bilan kelgan va GitHub'dagi
  (`VOCAB_PACKS_URL`, `main` shoxi) yangi to'plamlar bazaga qo'shiladi, serverni qayta yig'ish shart emas. Bo'sh qiymat
  GitHub'dan olishni o'chiradi. Qo'lda: `python manage.py load_packs [--remote] [--redraw]`.
- **Borishi:** paneldagi «Lug'at yozuvlari» sahifasining tepasida jonli hisoblagich, xatolar — «So'zlar to'plamlari».
- **Chastota:** `vocab/seed/frequency.json` (7500 so'z). Yozuvga o'rni va guruhi (500, 1000, 2000, 3000 …) o'zi qo'yiladi;
  API: `GET dictionary/words?band=500`, `GET dictionary/bands`, panelda — «Chastota» filtri.
- **Tekshirish:** `python vocab/seed/packs_tool.py check|sheet|catalog|manifest` (Django kerak emas; `sheet` uchun cairosvg).

Manbalar: chastota — [wordfreq](https://github.com/rspeer/wordfreq) (Robyn Speer, ma'lumotlari CC BY-SA 4.0);
so'z tanlashda daraja — CEFR-J Vocabulary Profile 1.5 (Yukio Tono, Tokyo University of Foreign Studies) va Octanove
Vocabulary Profile C1/C2 (CC BY-SA 4.0).

## Xabarlar tili (o'zbekcha / inglizcha)

Ilova interfeysi ikki tilda (asosiysi — inglizcha). Ilova `Accept-Language: en|uz` yuboradi, server xato xabarlari va
o'zi yasaydigan yorliqlarni shu tilda qaytaradi (`speaking/lang.py`: `LanguageMiddleware`, `tr(uz, en)`). Sarlavhasiz
so'rov — o'zbekcha. Yangi xato qo'shganda `message` bilan birga `message_en` ham yoziladi (test:
`speaking/tests/test_lang.py`). O'quv kontenti (ma'nolar, tarjimalar, AI izohlari) va admin panel o'zbekcha qoladi.
Batafsil: `docs/API.md` → «Xabarlar tili».

## Kirish: Telegram bot kodi

Foydalanuvchi botga `/start` yuboradi, 60 soniyalik 6 xonali kodni ilovaga kiritadi (`accounts/`). Deploy'dan keyin bir
marta: `.env` da `TELEGRAM_LOGIN_BOT_TOKEN` va `TELEGRAM_WEBHOOK_SECRET`, so'ng
`python manage.py telegram_bot setup --url https://oydinov.uz`. Endpointlar, cheklovlar, sinov kodi:
[docs/API_auth.md](docs/API_auth.md).

## Server STT'si

Ilova nutqni telefonning o'zida matnga aylantirib yuboradi, server STT'si ishlamaydi. Ovozni serverga yuboradigan eski
ilovalar (`turns/` ga `audio`), lug'atdagi `speech/transcribe` va shadowing importining zaxirasi uchun faqat noutbukdagi
Whisper bor, pullik bulut xizmati yo'q:

1. `beat` har 15 soniyada noutbukning `/health` manzilini tekshiradi.
2. Noutbuk ishlayotgan bo'lsa audio unga yuboriladi (ulanish 2 s, suhbat rejimi 8 s, verbatim 60 s chegarasi).
3. Noutbuk o'chiq bo'lsa, xato bersa yoki kechiksa ilovaga `stt_unavailable` (503) qaytadi.

Noutbuk manzili, modellar, promptlar va limitlar Django admin'dagi **AI sozlamalari** bo'limida.

## Noutbuk STT ishchisi (Windows)

```powershell
cd stt_worker
.\install.ps1     # bir marta: venv, paketlar, .env (STT_API_KEY yaratiladi)
.\start.ps1       # ishchi (port 8000, past ustuvorlik) + jprq http 8000 -> https://sodiqdevpython.ux.live
```

* `.env` dagi `STT_API_KEY` serverdagi `LAPTOP_STT_SECRET` bilan bir xil bo'lishi shart. Kalitsiz so'rovlar 401 oladi.
* Daqiqasiga 60 so'rov va 5 MB fayl cheklovi bor. Jarayon "BelowNormal" ustuvorlikda ishlaydi.
* GPU boshqa ishga kerak bo'lsa `Ctrl+C` bilan to'xtating: shu vaqtda serverga audio yuborgan so'rovlar `stt_unavailable` oladi, ilovaning o'zidagi STT'ga ta'siri yo'q.
* Hozirgi NVIDIA drayveri (511, CUDA 11.6) uchun CTranslate2 3.24 + cuBLAS 11 + cuDNN 8 ishlatiladi.
  Drayver yangilansa (>= 525), `requirements.txt` dagi izohga qarab CUDA 12 to'plamiga o'tsa bo'ladi.

## Serverga o'rnatish (VPS)

Stack boshqa loyihalardan ajratilgan: o'z Docker tarmog'i, o'z PostgreSQL va Redis'i. Tashqariga faqat `8100` port chiqadi, 80/443 portlarga tegilmaydi.

```bash
git clone https://github.com/sodiqdevpython/english_app_backend.git /opt/english_app
cd /opt/english_app
cp .env.example .env     # kalitlarni yozing
docker compose up -d --build
docker compose exec web python manage.py createsuperuser
```

* API: `https://oydinov.uz/api/v1/`, boshqaruv paneli: `https://oydinov.uz/dashboard/`, Django admin: `https://oydinov.uz/admin/` (zaxira: `http://<server>:8100/...`)
* HTTPS: akm loyihasining Caddy'si (80/443) `/opt/akm/deploy/Caddyfile` oxiridagi alohida `oydinov.uz` bloki orqali `172.18.0.1:8100` ga proksi qiladi (zaxira nusxa `/root/Caddyfile.akm.bak-*`). O'zgartirgandan keyin: `docker exec akm-caddy-1 caddy reload --config /etc/caddy/Caddyfile`.
* Yangilash: `git pull && nohup sh -c "docker compose build web && docker compose up -d web worker analysis beat" > /tmp/english_deploy.log 2>&1 &`
  ("exporting layers" 10–15 daqiqa davom etadi — image'da torch bor; `nohup` SSH uzilsa ham to'xtatmaydi)
* Loglar: `docker compose logs -f web analysis`
* Zaxira nusxalar: `backups` volume (`docker compose exec backup ls /backups`)

## Boshqaruv paneli (dashboard)

`https://oydinov.uz/dashboard/` — faqat xodimlar (`is_staff`) kiradi, login va parol Django admin'niki bilan bir xil. API bilan bitta domenda, shuning uchun alohida port, CORS yoki Caddy sozlamasi kerak emas.

* **Speaking**: bosh sahifada bugun kim qancha gapirgani va natijasi, kim o'syapti / pasayapti / to'xtab qoldi; "Speaking tahlili" (mezonlar, ballar taqsimoti, soatlar, takroriy xatolar, qiyin mavzular). O'sish = davrdagi dastlabki va oxirgi (ko'pi bilan 5 tadan) baholangan suhbatlar o'rtachasi farqi, kamida 4 ta suhbat kerak (`dashboard/services/speaking.py`).
* **Profil**: 1 oy – hamma vaqt bo'yicha ball tarixi, tezlik, javob uzunligi, xatolar, so'z boyligi, nimaga urg'u berayotgani, takrorlanayotgan va qutulgan xatolari.
* **Xabarlar**: bitta, tanlangan yoki filtrga mos hamma o'quvchiga kirish boti (`TELEGRAM_LOGIN_BOT_TOKEN`) orqali yoziladi. O'quvchi botga yozgan javob panelga tushadi. "Ilova" kanali hozircha o'chiq (`dashboard/services/messaging.py`).
* **Xarajat**: faqat Claude hisoblanadi, nutqni matnga telefonning o'zi bepul aylantiradi.
* **Kuzatuv**: faollik lentasi, har bir foydalanuvchining to'liq sahifasi, suhbat matni, audiosi va hisoboti, AI xarajatlari.
* **Boshqaruv**: foydalanuvchilar va hamma kontent uchun qo'shish / tahrirlash / o'chirish, qidiruv, filtr, CSV, ommaviy amallar, AI va lug'at sozlamalari.
* **Huquqlar**: har bir bo'lim Django ruxsatlariga bo'ysunadi (superadmin — hammasi; oddiy xodimga kerakli ruxsatlar `/admin/` da beriladi). Xodim akkauntlarini faqat superadmin o'zgartiradi. Har bir o'zgarish «O'zgarishlar tarixi»ga yoziladi.
* **Onlayn holat**: `dashboard.auth.PresenceJWTAuthentication` har bir foydalanuvchi uchun ko'pi bilan daqiqada bir marta `UserPresence` ga vaqt yozadi.
* Seed'dan kelgan kurs, dars va so'zlar o'chirilsa, `web` qayta ishga tushganda yana paydo bo'ladi — ularni o'chirish o'rniga yashiring (`E'lon qilingan` / `Faol`).

Yangi model qo'shish: `dashboard/resources.py` ga bitta `register(Resource(...))` yozing — API, jadval, filtr va forma o'zi paydo bo'ladi (menyudagi guruhlar: `frontend/src/layout/nav.ts`).

```bash
cd frontend && npm ci
npm run dev      # http://localhost:5173/dashboard/ — /api so'rovlari lokal Django'ga (8000) uzatiladi
npm run build    # frontend/dist (serverda Dockerfile o'zi yig'adi)
python manage.py test dashboard
```

## Lokal ishlab chiqish

```bash
python -m venv .venv && .venv/Scripts/pip install -r requirements.txt
cp .env.example .env    # POSTGRES_* va REDIS_URL bo'sh qolsa: SQLite + Celery eager rejimi
python manage.py migrate && python manage.py seed_topics && python manage.py runserver
python manage.py test speaking
```

## Ixtiyoriy sozlamalar

* **Telegram ogohlantirishlari** (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`): kunlik xarajat chegaradan oshsa yoki hisobotlar tiqilib qolsa xabar yuboriladi.
* **Bildirishnomalar** (`FCM_CREDENTIALS_FILE`): Firebase service account JSON fayli. Hisobot tayyor bo'lganda, AI so'zni yaratib bo'lganda va kunlik lug'at eslatmasi uchun yuboriladi (eslatma Celery beat'da: `learning.tasks.send_vocab_reminders`, har 10 daqiqada). Matnlar panelda: «Tizim → Bildirishnoma matnlari»; sinab ko'rish: «Bildirishnoma sinovi».
* **Eski LiveKit B rejimi** (`LIVEKIT_*`): ishlatilmaydi; sozlanmasa `live-token` `live_unavailable` qaytaradi. B (qo'llarsiz) suhbat yaratish bunga bog'liq emas.

## Eski B rejim — LiveKit jonli qo'ng'iroq (o'chirilgan, faqat tarix uchun)

> Production'da o'chiq: Kokoro CPU'da juda sekin edi (javob 9–13 s). Yoqish kerak bo'lsa: `docker compose --profile live up -d`.

Quvur: ilova mikrofoni → LiveKit → `live_agent` (Silero VAD: navbat va AI'ni bo'lish → STT: noutbuk →
Claude, A rejimdagi prompt → Kokoro TTS, CPU) → ilova. Har bir gap `Turn` bo'lib saqlanadi (o'quvchi audiosi
OGG/Opus), hisobot A rejimdagidek. Xabarlar protokoli: [docs/API.md](docs/API.md#b-rejim--jonli-qongiroq-livekit).

* `.env`: `LIVEKIT_URL=wss://oydinov.uz` (ilovaga), `LIVEKIT_INTERNAL_URL=ws://livekit:7880` (agentga),
  `LIVEKIT_API_KEY`/`LIVEKIT_API_SECRET` (`LIVEKIT_KEYS` dagi juftlik bilan bir xil), ixtiyoriy `LIVE_MAX_CONCURRENT_CALLS` (standart 3).
* Ishga tushirish: `docker compose up -d --build web live_agent` → `docker compose logs -f live_agent`
  (`registered worker` chiqishi kerak). Birinchi ishga tushishda Kokoro modeli (~350 MB) `models` volume'ga yuklanadi.
* Admin → AI sozlamalari → "Jonli rejim (B)": yoqish/o'chirish, faqat premium, Kokoro ovozi (`af_heart` — en-US,
  `bf_emma` — en-GB), tezlik, bitta qo'ng'iroq chegarasi, jimlik chegarasi.
* Premium foydalanuvchi: admin → Users → foydalanuvchini `premium` guruhiga qo'shing (xodimlar avtomatik premium).
* Kunlik limit A va B rejimlar uchun umumiy: B rejimda qo'ng'iroq davomiyligi hisoblanadi.
* Resurslar: `live_agent` 2 GB. Kokoro alohida bola jarayonda (`speaking/live/kokoro_engine.py`), 2-3 yadrolarga bog'langan (`LIVE_TTS_CPUS`), agent jarayoni 0-1 da (`LIVE_AGENT_CPUS`), `analysis` ham 0-1 da (`cpuset`) — aks holda OpenMP oqimlari to'xtab sintez 2-4 barobar sekinlashadi. 4 vCPU VPS'da Kokoro ~realtime (RTF ~1.2): birinchi ovoz Claude'dan ~3 s keyin, uzun javobda gaplar orasida pauza bo'lishi mumkin; bir vaqtda 1-2 qo'ng'iroq. Loglarda har bo'lak uchun `TTS: ... RTF` qatori bor.
* Lokal sinov: `livekit-server --dev` + `LIVEKIT_URL=ws://127.0.0.1:7880 LIVEKIT_API_KEY=devkey LIVEKIT_API_SECRET=secret python -m speaking.live.agent start`.
