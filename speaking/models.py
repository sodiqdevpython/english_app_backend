import uuid
from decimal import Decimal

from django.conf import settings
from django.db import models
from django.utils import timezone

from . import prompts
from .lang import tr


class Level(models.TextChoices):
    B1 = "B1", "B1"
    B2 = "B2", "B2"
    C1 = "C1", "C1"


class Topic(models.Model):
    title_en = models.CharField("Nomi (inglizcha)", max_length=120)
    title_uz = models.CharField("Nomi (o'zbekcha)", max_length=120)
    description_uz = models.TextField("Tavsif (o'zbekcha)", blank=True)
    level = models.CharField("Daraja", max_length=2, choices=Level.choices, default=Level.B2)
    cover_image = models.ImageField("Muqova rasmi", upload_to="topics/", blank=True)
    opening_line = models.TextField(
        "AI'ning birinchi gapi", help_text="Suhbat boshida AI aytadigan gap (inglizcha)."
    )
    ai_instructions = models.TextField(
        "AI uchun qo'shimcha ko'rsatma",
        blank=True,
        help_text="Faqat shu mavzuga xos ko'rsatma (inglizcha yozish tavsiya etiladi).",
    )
    duration_minutes = models.PositiveSmallIntegerField("Tavsiya etilgan davomiylik (daqiqa)", default=10)
    is_active = models.BooleanField("Faol", default=True)
    order = models.PositiveIntegerField("Tartib", default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Mavzu"
        verbose_name_plural = "Mavzular"

    def __str__(self):
        return f"{self.title_en} / {self.title_uz}"


class AISettings(models.Model):
    """Butun tizim uchun bitta yozuv (pk=1)."""

    EFFORT_CHOICES = [("low", "low"), ("medium", "medium"), ("high", "high")]

    laptop_enabled = models.BooleanField("Noutbuk STT yoqilgan", default=True)
    laptop_url = models.URLField("Noutbuk manzili", default="https://sodiqdevpython.ux.live")
    laptop_connect_timeout = models.FloatField("Noutbukka ulanish chegarasi (s)", default=2.0)
    laptop_chat_timeout = models.FloatField("Suhbat rejimi kutish chegarasi (s)", default=8.0)
    laptop_verbatim_timeout = models.FloatField("Verbatim rejimi kutish chegarasi (s)", default=60.0)
    laptop_offline_seconds = models.PositiveIntegerField("Xatodan keyin 'o'chiq' muddati (s)", default=30)

    verbatim_prompt = models.TextField("Verbatim uchun namunaviy matn", default=prompts.DEFAULT_VERBATIM_PROMPT)

    chat_model = models.CharField("Suhbat modeli", max_length=64, default="claude-haiku-5-5")
    chat_effort = models.CharField("Suhbat effort", max_length=8, choices=EFFORT_CHOICES, default="low",
                                   help_text="low — eng tez javob (~0.7 s); suhbat uchun yetarli.")
    report_model = models.CharField("Hisobot modeli", max_length=64, default="claude-haiku-5-5")
    report_effort = models.CharField(
        "Hisobot effort", max_length=8, choices=EFFORT_CHOICES, default="low",
        help_text="low — hisobot ~15 s; medium — ~30 s, sifati deyarli bir xil.",
    )
    report_band_allowance = models.FloatField(
        "Ballga qo'shimcha", default=0.25,
        help_text="Umumiy ball (va qism bali) yaxlitlanishidan oldin o'rtachaga qo'shiladi: telefon ba'zi so'zlarni "
                  "noto'g'ri yozib, matn o'quvchi aytganidan yomonroq ko'rinishi mumkin. 0.25 — biroz o'quvchi "
                  "foydasiga (6.0 -> 6.5, 6.33 -> 6.5); 0 — qo'shimchasiz. 0 dan 1 gacha.",
    )
    chat_system_prompt = models.TextField("Suhbat system prompt", default=prompts.DEFAULT_CHAT_SYSTEM_PROMPT)
    report_system_prompt = models.TextField("Hisobot system prompt", default=prompts.DEFAULT_REPORT_SYSTEM_PROMPT)
    max_reply_tokens = models.PositiveIntegerField(
        "Javob uzunligi (max tokens)", default=1024, help_text="Thinking ham shu limitga kiradi."
    )
    history_turns = models.PositiveSmallIntegerField("Tarixdagi navbatlar soni", default=20)

    max_utterance_seconds = models.PositiveSmallIntegerField("Bitta gapning maksimal uzunligi (s)", default=60)
    daily_limit_minutes = models.PositiveSmallIntegerField("Kunlik daqiqa limiti", default=30)
    audio_retention_days = models.PositiveSmallIntegerField("Audio saqlash muddati (kun)", default=30)
    daily_cost_alert_usd = models.DecimalField(
        "Kunlik xarajat ogohlantirish chegarasi ($)", max_digits=8, decimal_places=2, default=Decimal("5.00")
    )

    # B rejim — jonli qo'ng'iroq (LiveKit + Kokoro)
    live_enabled = models.BooleanField("Jonli rejim (B) yoqilgan", default=True)
    live_premium_only = models.BooleanField(
        "Faqat premium uchun", default=True,
        help_text="Premium = \"premium\" guruhidagi foydalanuvchilar va xodimlar (staff).",
    )
    live_tts_voice = models.CharField(
        "Kokoro ovozi", max_length=32, default="af_heart",
        help_text="a… — Amerika (af_heart, af_bella, am_michael), b… — Britaniya (bf_emma, bm_george).",
    )
    live_tts_speed = models.FloatField("Ovoz tezligi", default=0.95, help_text="1.0 — oddiy; 0.9 — sekinroq.")
    live_max_call_minutes = models.PositiveSmallIntegerField("Bitta qo'ng'iroq maksimal uzunligi (daqiqa)",
                                                             default=15)
    live_idle_seconds = models.PositiveSmallIntegerField(
        "Jimlik chegarasi (s)", default=90, help_text="O'quvchi shuncha vaqt gapirmasa, qo'ng'iroq tugatiladi."
    )

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "AI sozlamalari"
        verbose_name_plural = "AI sozlamalari"

    def __str__(self):
        return "AI sozlamalari"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class IeltsTopic(models.Model):
    """IELTS Speaking savollar bazasi: Part 1 mavzusi yoki Part 2 kartochkasi (Part 3 savollari shunga bog'lanadi)."""

    class Part(models.IntegerChoices):
        ONE = 1, "Part 1 — mavzu"
        TWO = 2, "Part 2 — kartochka"

    part = models.PositiveSmallIntegerField("Qism", choices=Part.choices)
    title = models.CharField(
        "Nomi", max_length=120,
        help_text="Part 1: \"Let's talk about ___\" gapiga mos (masalan: your hometown). Part 2: qisqa nom (A book).",
    )
    is_opening = models.BooleanField(
        "Ochilish mavzusi", default=False,
        help_text="Part 1 doim shulardan biri bilan boshlanadi (ish/o'qish, uy, tug'ilgan shahar).",
    )
    cue_card = models.CharField("Kartochka topshirig'i", max_length=300, blank=True,
                                help_text="Part 2: Describe a book you have read recently.")
    cue_points = models.JSONField("Kartochka bandlari", default=list, blank=True,
                                  help_text='Part 2: "You should say" bandlari ro\'yxati (JSON).')
    theme = models.CharField("Part 3 mavzusi", max_length=120, blank=True,
                             help_text="Part 2: \"Let's consider ___\" gapiga mos (masalan: books and reading).")
    is_active = models.BooleanField("Faol", default=True)

    class Meta:
        ordering = ["part", "id"]
        unique_together = [("part", "title")]
        verbose_name = "IELTS mavzusi"
        verbose_name_plural = "IELTS mavzulari"

    def __str__(self):
        return f"Part {self.part}: {self.title}"


class IeltsQuestion(models.Model):
    """Bitta imtihon savoli. Part 1 savoli Part 1 mavzusiga, Part 2 (kartochkadan keyingi) va Part 3 savollari
    kartochkaga bog'lanadi."""

    class Part(models.IntegerChoices):
        ONE = 1, "Part 1"
        TWO = 2, "Part 2 — kartochkadan keyingi savol"
        THREE = 3, "Part 3 — muhokama"

    topic = models.ForeignKey(IeltsTopic, on_delete=models.CASCADE, related_name="questions")
    part = models.PositiveSmallIntegerField("Qism", choices=Part.choices)
    text = models.CharField("Savol", max_length=300)
    order = models.PositiveSmallIntegerField("Tartib", default=0)
    is_active = models.BooleanField("Faol", default=True)

    class Meta:
        ordering = ["topic", "part", "order", "id"]
        verbose_name = "IELTS savoli"
        verbose_name_plural = "IELTS savollari"

    def __str__(self):
        return self.text


class PracticeTopic(models.Model):
    """Mavzu bo'yicha mashq: bitta qism (Part 1/2/3) uchun tayyor mavzu.

    Savollar IELTS bazasidagi `bank` yozuvidan olinadi (Part 1 — mavzu savollari, Part 2 — kartochka va undan keyingi
    savollar, Part 3 — shu kartochkaning muhokama savollari); so'z va iboralar (PracticePhrase) shu mavzuga yozilgan.
    """

    class Part(models.IntegerChoices):
        ONE = 1, "Part 1"
        TWO = 2, "Part 2"
        THREE = 3, "Part 3"

    part = models.PositiveSmallIntegerField("Qism", choices=Part.choices)
    bank = models.ForeignKey(
        IeltsTopic, on_delete=models.CASCADE, related_name="practice_topics", verbose_name="Savollar manbasi",
        help_text="Part 1 uchun Part 1 mavzusi, Part 2 va 3 uchun kartochka.",
    )
    title = models.CharField("Nomi (inglizcha)", max_length=80)
    title_uz = models.CharField("Nomi (o'zbekcha)", max_length=80)
    order = models.PositiveSmallIntegerField("Tartib", default=0)
    is_active = models.BooleanField("Faol", default=True)

    class Meta:
        ordering = ["part", "order", "id"]
        unique_together = [("part", "bank")]
        verbose_name = "Mashq mavzusi"
        verbose_name_plural = "Mashq mavzulari"

    def __str__(self):
        return f"Part {self.part}: {self.title}"


class PracticePhrase(models.Model):
    """Mavzuga mos 7+ darajadagi so'z yoki collocation (tarjimasi bilan). Suhbat paytida maslahat sifatida chiqadi."""

    class Kind(models.TextChoices):
        WORD = "word", "So'z"
        COLLOCATION = "collocation", "Collocation"

    topic = models.ForeignKey(PracticeTopic, on_delete=models.CASCADE, related_name="phrases")
    kind = models.CharField("Turi", max_length=12, choices=Kind.choices, default=Kind.WORD)
    text = models.CharField("Inglizcha", max_length=80)
    meaning_uz = models.CharField("Tarjimasi", max_length=120)
    order = models.PositiveSmallIntegerField("Tartib", default=0)

    class Meta:
        ordering = ["topic", "kind", "order", "id"]
        verbose_name = "Mashq so'zi"
        verbose_name_plural = "Mashq so'zlari"

    def __str__(self):
        return f"{self.text} — {self.meaning_uz}"


class Conversation(models.Model):
    class Kind(models.TextChoices):
        FREE = "free", "Erkin suhbat"
        IELTS = "ielts", "IELTS Speaking"
        TOPIC = "topic", "Mavzu bo'yicha mashq"

    class Mode(models.TextChoices):
        A = "A", "A — ratsiya"
        B = "B", "B — jonli qo'ng'iroq"

    class Status(models.TextChoices):
        ACTIVE = "active", "Davom etmoqda"
        REPORT_PENDING = "report_pending", "Hisobot tayyorlanmoqda"
        READY = "ready", "Tayyor"
        FAILED = "failed", "Xato"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="conversations")
    kind = models.CharField("Tur", max_length=8, choices=Kind.choices, default=Kind.FREE)
    topic = models.ForeignKey(
        Topic, on_delete=models.PROTECT, related_name="conversations", null=True, blank=True,
        help_text="Faqat eski (mavzuli) suhbatlarda. Erkin suhbat va IELTS'da bo'sh.",
    )
    practice_topic = models.ForeignKey(
        PracticeTopic, on_delete=models.SET_NULL, related_name="conversations", null=True, blank=True,
        verbose_name="Mashq mavzusi", help_text="Faqat mavzu bo'yicha mashqda.",
    )
    plan = models.JSONField(
        "IELTS rejasi", default=dict, blank=True,
        help_text="Suhbat boshida bazadan tasodifiy tanlangan savollar ketma-ketligi.",
    )
    hints = models.JSONField(
        "Maslahat so'zlar", default=dict, blank=True,
        help_text='Suhbat boshida belgilanadi: {"words": [...], "collocations": [...], "mine": [...]}. '
                  "`mine` — o'quvchi lug'at bo'limida yodlayotgan so'zlar.",
    )
    step = models.PositiveSmallIntegerField("IELTS qadami", default=0, help_text="Hozir javob kutilayotgan savol.")
    mode = models.CharField("Rejim", max_length=1, choices=Mode.choices, default=Mode.A)
    status = models.CharField("Holat", max_length=16, choices=Status.choices, default=Status.ACTIVE)
    started_at = models.DateTimeField("Boshlangan", default=timezone.now)
    ended_at = models.DateTimeField("Tugagan", null=True, blank=True)
    total_audio_seconds = models.FloatField("Umumiy audio (s)", default=0)
    live_seconds = models.FloatField(
        "Jonli qo'ng'iroq vaqti (s)", default=0, help_text="B rejim: kunlik limitga shu vaqt hisoblanadi."
    )
    focus_notes = models.TextField(
        "O'quvchining takrorlanuvchi xatolari", blank=True, help_text="Suhbat boshida oldingi hisobotlardan olinadi."
    )
    error_message = models.TextField(blank=True)

    class Meta:
        ordering = ["-started_at"]
        verbose_name = "Suhbat"
        verbose_name_plural = "Suhbatlar"
        indexes = [models.Index(fields=["user", "-started_at"])]

    def __str__(self):
        return f"#{self.pk} {self.user} — {self.title_en}"

    @property
    def is_scripted(self):
        """Savollar tayyor rejadan beriladi (imtihon yoki mavzu bo'yicha mashq): har javobga AI chaqirilmaydi."""
        return self.kind in (self.Kind.IELTS, self.Kind.TOPIC)

    @property
    def title_en(self):
        if self.topic_id:
            return self.topic.title_en
        if self.kind == self.Kind.TOPIC:
            practice = self.practice_topic
            return f"{practice.title} · Part {practice.part}" if practice else "Topic practice"
        return "IELTS Speaking" if self.kind == self.Kind.IELTS else "Free talk"

    @property
    def title_uz(self):
        if self.topic_id:
            return self.topic.title_uz
        if self.kind == self.Kind.TOPIC:
            return self.title_en if self.practice_topic_id else "Mavzu bo'yicha mashq"
        return "IELTS Speaking" if self.kind == self.Kind.IELTS else "Erkin suhbat"

    @property
    def title_local(self):
        """Ilovada ko'rsatiladigan nom — so'rov tilida (speaking.lang): «Erkin suhbat» / «Free talk»."""
        return tr(self.title_uz, self.title_en or self.title_uz)


def turn_audio_path(instance, filename):
    ext = (filename.rsplit(".", 1)[-1] if "." in filename else "m4a").lower()[:5]
    now = timezone.now()
    return f"turns/{now:%Y/%m/%d}/{uuid.uuid4().hex}.{ext}"


class UsageCarry(models.Model):
    """O'chirilgan gaplarning kunlik limitdagi ulushi.

    Kunlik limit bugungi gaplar vaqtidan hisoblanadi. O'quvchi javobini qayta bersa yoki suhbatni o'chirsa, o'sha
    gaplar bazadan ketadi — vaqti shu yerda qoladi, aks holda o'chirish limitni qaytarib berardi.
    """

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="usage_carry")
    day = models.DateField("Sana (mahalliy)")
    seconds = models.FloatField("Vaqt (s)", default=0)

    class Meta:
        unique_together = [("user", "day")]
        verbose_name = "O'chirilgan gaplar vaqti"
        verbose_name_plural = "O'chirilgan gaplar vaqti"

    def __str__(self):
        return f"{self.user} {self.day}: {self.seconds:.0f}s"


class Turn(models.Model):
    class Role(models.TextChoices):
        USER = "user", "O'quvchi"
        AI = "ai", "AI"

    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name="turns")
    order = models.PositiveIntegerField("Tartib")
    role = models.CharField("Kim", max_length=4, choices=Role.choices)
    part = models.PositiveSmallIntegerField("IELTS qismi", default=0, help_text="1, 2, 3; boshqa suhbatlarda 0.")
    audio = models.FileField("Audio", upload_to=turn_audio_path, blank=True, null=True)
    text = models.TextField("Matn (tez transkript yoki AI javobi)")
    verbatim_text = models.TextField("Verbatim transkript", blank=True)
    verbatim_words = models.JSONField("Verbatim so'zlar (vaqtlar bilan)", default=list, blank=True)
    audio_seconds = models.FloatField("Audio davomiyligi (s)", default=0)
    stt_provider = models.CharField("STT provayderi", max_length=32, blank=True)
    stt_ms = models.PositiveIntegerField("STT vaqti (ms)", null=True, blank=True)
    verbatim_provider = models.CharField("Verbatim provayderi", max_length=32, blank=True)
    ai_ms = models.PositiveIntegerField("AI vaqti (ms)", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["conversation", "order"]
        unique_together = [("conversation", "order")]
        verbose_name = "Navbat"
        verbose_name_plural = "Navbatlar"

    def __str__(self):
        return f"{self.get_role_display()} #{self.order}: {self.text[:50]}"


class Report(models.Model):
    conversation = models.OneToOneField(Conversation, on_delete=models.CASCADE, related_name="report")
    grammar_score = models.PositiveSmallIntegerField("Grammatika", default=0)
    vocabulary_score = models.PositiveSmallIntegerField("So'z boyligi", default=0)
    pronunciation_score = models.PositiveSmallIntegerField("Talaffuz", default=0)
    fluency_score = models.PositiveSmallIntegerField("Ravonlik", default=0)
    estimated_level = models.CharField("Taxminiy daraja", max_length=8, blank=True)
    overall_band = models.FloatField("Umumiy ball (IELTS band)", null=True, blank=True)
    content = models.JSONField("Hisobot mazmuni", default=dict)
    model = models.CharField("Model", max_length=64, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Hisobot"
        verbose_name_plural = "Hisobotlar"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Hisobot #{self.conversation_id}"


class CostLog(models.Model):
    class Kind(models.TextChoices):
        STT = "stt", "STT"
        LLM = "llm", "AI"

    created_at = models.DateTimeField(default=timezone.now, db_index=True)
    kind = models.CharField(max_length=4, choices=Kind.choices)
    provider = models.CharField(max_length=32)
    model = models.CharField(max_length=64, blank=True)
    purpose = models.CharField(max_length=32, blank=True)
    audio_seconds = models.FloatField(default=0)
    input_tokens = models.PositiveIntegerField(default=0)
    output_tokens = models.PositiveIntegerField(default=0)
    cache_read_tokens = models.PositiveIntegerField(default=0)
    cache_write_tokens = models.PositiveIntegerField(default=0)
    cost_usd = models.DecimalField(max_digits=10, decimal_places=6, default=Decimal("0"))
    latency_ms = models.PositiveIntegerField(null=True, blank=True)
    success = models.BooleanField(default=True)
    error = models.CharField(max_length=255, blank=True)
    conversation = models.ForeignKey(Conversation, null=True, blank=True, on_delete=models.SET_NULL)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Xarajat yozuvi"
        verbose_name_plural = "Xarajatlar jurnali"

    def __str__(self):
        return f"{self.created_at:%Y-%m-%d %H:%M} {self.provider} ${self.cost_usd}"


class DailyCost(models.Model):
    date = models.DateField(unique=True)
    total_usd = models.DecimalField("Jami ($)", max_digits=10, decimal_places=4, default=0)
    stt_usd = models.DecimalField("STT ($)", max_digits=10, decimal_places=4, default=0)
    llm_usd = models.DecimalField("AI ($)", max_digits=10, decimal_places=4, default=0)
    laptop_requests = models.PositiveIntegerField("Noutbuk so'rovlari", default=0)
    # Groq olib tashlangan: bu ustunlar faqat eski kunlar tarixi
    groq_requests = models.PositiveIntegerField("Groq so'rovlari", default=0)
    laptop_audio_seconds = models.FloatField("Noutbuk audio (s)", default=0)
    groq_audio_seconds = models.FloatField("Groq audio (s)", default=0)
    llm_calls = models.PositiveIntegerField("AI chaqiruvlari", default=0)
    avg_stt_ms = models.PositiveIntegerField("O'rtacha STT (ms)", default=0)
    avg_ai_ms = models.PositiveIntegerField("O'rtacha AI (ms)", default=0)
    conversations = models.PositiveIntegerField("Suhbatlar", default=0)

    class Meta:
        ordering = ["-date"]
        verbose_name = "Kunlik xarajat"
        verbose_name_plural = "Kunlik xarajatlar"

    def __str__(self):
        return f"{self.date}: ${self.total_usd}"

    @property
    def laptop_share(self):
        total = self.laptop_requests + self.groq_requests
        return round(100 * self.laptop_requests / total, 1) if total else 0.0


class ServiceStatus(models.Model):
    """Tashqi servislarning holati (kuzatuv va ogohlantirishlar uchun)."""

    name = models.CharField(max_length=32, unique=True)
    is_up = models.BooleanField(default=True)
    last_check = models.DateTimeField(null=True, blank=True)
    last_up = models.DateTimeField(null=True, blank=True)
    down_since = models.DateTimeField(null=True, blank=True)
    consecutive_failures = models.PositiveIntegerField(default=0)
    last_error = models.CharField(max_length=255, blank=True)
    alert_sent = models.BooleanField(default=False)
    info = models.JSONField(default=dict, blank=True)

    class Meta:
        verbose_name = "Servis holati"
        verbose_name_plural = "Servislar holati"

    def __str__(self):
        return f"{self.name}: {'ishlayapti' if self.is_up else 'o`chiq'}"


class Device(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="devices")
    token = models.CharField(max_length=512, unique=True)
    platform = models.CharField(max_length=16, default="android")
    lang = models.CharField(
        "Ilova tili", max_length=2, choices=[("uz", "O'zbekcha"), ("en", "Inglizcha")], default="en",
        help_text="Bildirishnoma shu tilda yuboriladi. Token ro'yxatdan o'tganda so'rov tilidan olinadi.",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Qurilma"
        verbose_name_plural = "Qurilmalar"


class NotificationTemplate(models.Model):
    """Bildirishnoma matni. Bir tur uchun bir nechta variant bo'lishi mumkin: yuborishda faollaridan tasodifiy
    bittasi tanlanadi (speaking.services.notify)."""

    class Kind(models.TextChoices):
        VOCAB_DUE = "vocab_due", "Lug'at: takrorlash vaqti keldi"
        WORD_READY = "word_ready", "Lug'at: so'z tayyor bo'ldi"
        REPORT_FIRST = "report_first", "Hisobot: birinchi natija"
        REPORT_UP = "report_up", "Hisobot: ball oshdi"
        REPORT_SAME = "report_same", "Hisobot: ball o'sha darajada"
        REPORT_DOWN = "report_down", "Hisobot: ball pasaydi"

    PLACEHOLDERS = (
        "Matnga qo'yish mumkin: {name} — ism; {count} — takrorlanadigan so'zlar soni; {word} — inglizcha so'z; "
        "{band} — ball; {diff} — ball farqi (ishorasiz); {title} — suhbat nomi. Qiymati yo'q o'rin bo'sh qoladi."
    )

    kind = models.CharField("Turi", max_length=16, choices=Kind.choices, db_index=True)
    title_uz = models.CharField("Sarlavha (o'zbekcha)", max_length=120, help_text=PLACEHOLDERS)
    title_en = models.CharField("Sarlavha (inglizcha)", max_length=120)
    body_uz = models.TextField("Matn (o'zbekcha)", max_length=300, help_text=PLACEHOLDERS)
    body_en = models.TextField("Matn (inglizcha)", max_length=300)
    is_active = models.BooleanField("Faol", default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["kind", "id"]
        verbose_name = "Bildirishnoma matni"
        verbose_name_plural = "Bildirishnoma matnlari"

    def __str__(self):
        return f"{self.get_kind_display()}: {self.title_uz}"
