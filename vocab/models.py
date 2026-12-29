"""Lug'at: vizual so'zlar, oraliqli takrorlash va AI kontent."""
from django.conf import settings
from django.db import models


class VocabSettings(models.Model):
    """Lug'at moduli sozlamalari (yagona yozuv, pk=1)."""

    new_words_per_day = models.PositiveSmallIntegerField(
        "Kuniga yangi so'zlar", default=10,
        help_text="Foydalanuvchi profilida o'z tezligini tanlamagan bo'lsa ishlatiladi.")
    session_new_words = models.PositiveSmallIntegerField("Bir mashqdagi yangi so'zlar", default=5)
    session_max_reviews = models.PositiveSmallIntegerField("Bir mashqdagi takrorlar (eng ko'pi)", default=20)
    mastered_threshold_days = models.FloatField(
        "O'zlashtirilgan chegarasi (kun)", default=60,
        help_text="So'zning takrorlash oralig'i shu kunga yetganda o'zlashtirilgan hisoblanadi.")
    seconds_per_word = models.PositiveSmallIntegerField("Bir so'zga taxminiy vaqt (soniya)", default=20)
    ai_generations_per_day = models.PositiveSmallIntegerField("Kuniga AI bilan yaratish limiti (foydalanuvchi)",
                                                              default=5)
    auto_publish_ai = models.BooleanField(
        "AI yaratgan so'zlarni darhol e'lon qilish", default=True,
        help_text="O'chirilsa, AI yozuvlari qoralama bo'lib qoladi va faqat so'ragan foydalanuvchiga ko'rinadi.",
    )
    story_enabled = models.BooleanField(
        "Mashq oxirida hikoya", default=False,
        help_text="Yoqilsa, har bir mashq uchun AI hikoya yozadi (har foydalanuvchiga alohida so'rov).")
    updated_at = models.DateTimeField("Yangilangan", auto_now=True)

    class Meta:
        verbose_name = "Lug'at sozlamalari"
        verbose_name_plural = "Lug'at sozlamalari"

    def __str__(self):
        return "Lug'at sozlamalari"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Source(models.TextChoices):
    CURATED = "curated", "Qo'lda tayyorlangan"
    AI = "ai", "AI"
    PACK = "pack", "3000 so'z to'plami"


class Illustration(models.Model):
    class Kind(models.TextChoices):
        SCENARIO = "scenario", "Ssenariy"
        SCENE = "scene", "Yangi vaziyat"
        THUMBNAIL = "thumbnail", "Kichik rasm"
        STORY = "story", "Hikoya"

    file = models.FileField("Fayl (SVG/PNG/JPG)", upload_to="vocab/img/", max_length=255)
    kind = models.CharField("Turi", max_length=16, choices=Kind.choices, default=Kind.SCENARIO)
    sense = models.ForeignKey("Sense", verbose_name="Ma'no", null=True, blank=True, on_delete=models.SET_NULL,
                              related_name="illustrations")
    alt_uz = models.CharField("Tavsif (o'zbekcha)", max_length=300, blank=True)
    prompt = models.TextField("Rasm tavsifi (prompt)", blank=True)
    source = models.CharField("Manba", max_length=16, choices=Source.choices, default=Source.CURATED)
    created_at = models.DateTimeField("Yaratilgan", auto_now_add=True)

    class Meta:
        verbose_name = "Rasm"
        verbose_name_plural = "Rasmlar"
        ordering = ["-id"]

    def __str__(self):
        return self.file.name.rsplit("/", 1)[-1] if self.file else f"Rasm #{self.pk}"

    @property
    def is_svg(self):
        return bool(self.file) and self.file.name.lower().endswith(".svg")


class DictionaryEntry(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "Qoralama"
        PUBLISHED = "published", "E'lon qilingan"

    class Band(models.IntegerChoices):
        """Chastota guruhi: qiymat — guruhdagi eng katta o'rin."""

        TOP_500 = 500, "1–500 (eng ko'p uchraydigan)"
        TOP_1000 = 1000, "501–1000"
        TOP_2000 = 2000, "1001–2000"
        TOP_3000 = 3000, "2001–3000"
        TOP_5000 = 5000, "3001–5000"
        TOP_10000 = 10000, "5001–10 000"

    headword = models.CharField("So'z", max_length=64, unique=True)
    ipa = models.CharField("Talaffuz (IPA)", max_length=64, blank=True)
    frequency_rank = models.PositiveIntegerField(
        "Chastota o'rni", null=True, blank=True, db_index=True,
        help_text="1 — ingliz tilida eng ko'p uchraydigan so'z. Bo'sh qoldirilsa, ro'yxatdan o'zi topiladi.")
    frequency_pm = models.FloatField("1 mln so'zda (marta)", null=True, blank=True)
    frequency_band = models.PositiveIntegerField("Chastota", choices=Band.choices, null=True, blank=True, db_index=True,
                                                 editable=False)
    source = models.CharField("Manba", max_length=16, choices=Source.choices, default=Source.CURATED)
    status = models.CharField("Holat", max_length=16, choices=Status.choices, default=Status.PUBLISHED)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="Yaratgan", null=True, blank=True,
                                   on_delete=models.SET_NULL, related_name="+")
    created_at = models.DateTimeField("Yaratilgan", auto_now_add=True)
    updated_at = models.DateTimeField("Yangilangan", auto_now=True)

    class Meta:
        verbose_name = "Lug'at yozuvi"
        verbose_name_plural = "Lug'at yozuvlari"
        ordering = ["headword"]

    def __str__(self):
        return self.headword

    def save(self, *args, **kwargs):
        from .services import frequency

        self.headword = (self.headword or "").strip().lower()
        if self.frequency_rank is None:
            self.frequency_rank, self.frequency_pm = frequency.lookup(self.headword)
        self.frequency_band = frequency.band(self.frequency_rank)
        super().save(*args, **kwargs)


class Sense(models.Model):
    POS_CHOICES = [
        ("noun", "noun"), ("verb", "verb"), ("adjective", "adjective"), ("adverb", "adverb"),
        ("phrasal verb", "phrasal verb"), ("phrase", "phrase"), ("idiom", "idiom"), ("preposition", "preposition"),
        ("conjunction", "conjunction"), ("pronoun", "pronoun"), ("determiner", "determiner"),
        ("interjection", "interjection"),
    ]
    entry = models.ForeignKey(DictionaryEntry, verbose_name="Yozuv", on_delete=models.CASCADE, related_name="senses")
    order = models.PositiveSmallIntegerField("Tartib", default=0)
    pos = models.CharField("So'z turkumi", max_length=20, choices=POS_CHOICES)
    word_display = models.CharField("Ko'rinadigan so'z", max_length=64)
    ipa = models.CharField("Talaffuz (agar yozuvdan farq qilsa)", max_length=64, blank=True)
    level = models.CharField("Daraja", max_length=4, blank=True)
    meaning_uz_short = models.CharField("Qisqa ma'no", max_length=120)
    meaning_uz_full = models.CharField("To'liq ma'no", max_length=255, blank=True)
    definition_en = models.CharField("Inglizcha ta'rif", max_length=255, blank=True)
    examples = models.JSONField("Misollar [{text, highlight, translation_uz}]", default=list, blank=True)
    synonyms = models.JSONField("Sinonimlar", default=list, blank=True)
    thumbnail = models.ForeignKey(Illustration, verbose_name="Kichik rasm", null=True, blank=True,
                                  on_delete=models.SET_NULL, related_name="+")
    seed_key = models.CharField("Seed kaliti", max_length=64, null=True, blank=True, unique=True)
    created_at = models.DateTimeField("Yaratilgan", auto_now_add=True)

    class Meta:
        verbose_name = "Ma'no"
        verbose_name_plural = "Ma'nolar"
        ordering = ["entry_id", "order", "id"]

    def __str__(self):
        return f"{self.word_display} ({self.pos}) — {self.meaning_uz_short}"

    @property
    def ipa_display(self):
        return self.ipa or self.entry.ipa


class Scenario(models.Model):
    class Kind(models.TextChoices):
        GENERAL = "general", "Umumiy"
        PERSONAL = "personal", "Shaxsiy"
        FUNNY = "funny", "Kulgili mnemonika"

    sense = models.ForeignKey(Sense, verbose_name="Ma'no", on_delete=models.CASCADE, related_name="scenarios")
    kind = models.CharField("Turi", max_length=16, choices=Kind.choices)
    interest = models.CharField("Qiziqish (shaxsiy uchun)", max_length=32, blank=True)
    illustration = models.ForeignKey(Illustration, verbose_name="Rasm", null=True, blank=True,
                                     on_delete=models.SET_NULL, related_name="scenarios")
    example_en = models.CharField("Misol (inglizcha)", max_length=255)
    highlight = models.CharField("Ajratiladigan so'z", max_length=64)
    translation_uz = models.CharField("Tarjima", max_length=300)
    explain_uz = models.CharField("Rasm izohi (to'g'ri javobdan keyin)", max_length=300, blank=True)
    clue_uz = models.CharField("Ishora (noto'g'ri javobdan keyin)", max_length=300, blank=True)
    source = models.CharField("Manba", max_length=16, choices=Source.choices, default=Source.CURATED)
    created_at = models.DateTimeField("Yaratilgan", auto_now_add=True)

    class Meta:
        verbose_name = "Ssenariy"
        verbose_name_plural = "Ssenariylar"
        ordering = ["sense_id", "kind", "interest"]
        constraints = [models.UniqueConstraint(fields=["sense", "kind", "interest"], name="vocab_scenario_unique")]

    def __str__(self):
        label = self.get_kind_display() + (f" · {self.interest}" if self.interest else "")
        return f"{self.sense.word_display}: {label}"


class ContextScene(models.Model):
    sense = models.ForeignKey(Sense, verbose_name="Ma'no", on_delete=models.CASCADE, related_name="context_scenes")
    illustration = models.ForeignKey(Illustration, verbose_name="Rasm", null=True, blank=True,
                                     on_delete=models.SET_NULL, related_name="context_scenes")
    narration_en = models.CharField("Vaziyat matni (inglizcha)", max_length=400)
    answer_sentence_en = models.CharField("Javob gapi", max_length=255)
    highlight = models.CharField("Ajratiladigan so'z", max_length=64, blank=True)
    explanation_uz = models.CharField("Izoh", max_length=400, blank=True)
    hint_uz = models.CharField("Yordam matni", max_length=300, blank=True)
    image_alt_uz = models.CharField("Rasm tavsifi", max_length=300, blank=True)
    source = models.CharField("Manba", max_length=16, choices=Source.choices, default=Source.CURATED)
    created_at = models.DateTimeField("Yaratilgan", auto_now_add=True)

    class Meta:
        verbose_name = "Yangi vaziyat sahnasi"
        verbose_name_plural = "Yangi vaziyat sahnalari"
        ordering = ["sense_id", "id"]

    def __str__(self):
        return f"{self.sense.word_display}: {self.narration_en[:50]}"


class VocabPack(models.Model):
    """Tayyor so'zlar to'plami (vocab/seed/packs/NNNN.json) qaysi holatda yuklangani."""

    name = models.CharField("Fayl", max_length=64, unique=True)
    sha1 = models.CharField("To'liq yuklangan nusxa (SHA-1)", max_length=40, blank=True)
    words = models.JSONField("Yuklangan so'zlar {so'z: hash}", default=dict, blank=True)
    error = models.TextField("Xatolar", blank=True)
    updated_at = models.DateTimeField("Yangilangan", auto_now=True)

    class Meta:
        verbose_name = "So'zlar to'plami"
        verbose_name_plural = "So'zlar to'plamlari"
        ordering = ["name"]

    def __str__(self):
        return self.name


class UserWord(models.Model):
    class WordSource(models.TextChoices):
        DICTIONARY = "dictionary_search", "Lug'atdan qidiruv"
        CONTEXT = "context", "Kontekst"
        LESSON = "lesson", "Dars"
        SHADOWING = "shadowing", "Shadowing"
        AI = "ai_generated", "AI yaratgan"
        STORY = "story", "Hikoya"
        SUGGESTED = "suggested", "Tayyor lug'atdan"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="Foydalanuvchi", on_delete=models.CASCADE,
                             related_name="vocab_words")
    sense = models.ForeignKey(Sense, verbose_name="Ma'no", on_delete=models.CASCADE, related_name="user_words")
    source = models.CharField("Qayerdan", max_length=24, choices=WordSource.choices, default=WordSource.DICTIONARY)
    context_sentence = models.CharField("Asl gap", max_length=500, blank=True)
    context_ref = models.JSONField("Kontekst manbasi", null=True, blank=True)
    saved_at = models.DateTimeField("Saqlangan", auto_now_add=True)
    introduced_at = models.DateTimeField("Tanishtirilgan", null=True, blank=True)
    # Takrorlash zinapoyasi (services/memory.py): keyingi sana va hozirgi oraliq; 0 — hali o'rganilmagan.
    next_due_at = models.DateTimeField("Keyingi takrorlash", null=True, blank=True, db_index=True)
    recall_stability = models.FloatField("Takrorlash oralig'i (kun)", default=0)

    class Meta:
        verbose_name = "Foydalanuvchi so'zi"
        verbose_name_plural = "Foydalanuvchi so'zlari"
        ordering = ["-id"]
        constraints = [models.UniqueConstraint(fields=["user", "sense"], name="vocab_userword_unique")]

    def __str__(self):
        return f"{self.user} — {self.sense.word_display}"


class MemoryTrack(models.Model):
    """ESKI: FSRS davridagi xotira holati. Endi yozilmaydi va o'qilmaydi (zinapoya UserWord'da saqlanadi);
    eski ma'lumot yo'qolmasligi uchun jadval qoldirilgan."""

    class Track(models.TextChoices):
        RECOGNITION = "recognition", "So'z ma'nosini tushunish"
        RECALL = "recall", "So'zni mustaqil eslash"

    class State(models.TextChoices):
        NEW = "new", "Yangi"
        LEARNING = "learning", "O'rganilmoqda"
        REVIEW = "review", "Takrorlash"
        RELEARNING = "relearning", "Qayta o'rganish"

    user_word = models.ForeignKey(UserWord, verbose_name="So'z", on_delete=models.CASCADE, related_name="tracks")
    track = models.CharField("Yo'nalish", max_length=16, choices=Track.choices)
    state = models.CharField("Holat", max_length=16, choices=State.choices, default=State.NEW)
    step = models.PositiveSmallIntegerField("O'rganish qadami", null=True, blank=True)
    stability = models.FloatField("Barqarorlik (kun)", null=True, blank=True)
    difficulty = models.FloatField("Qiyinlik", null=True, blank=True)
    due_at = models.DateTimeField("Muddat", null=True, blank=True)
    last_review_at = models.DateTimeField("Oxirgi takrorlash", null=True, blank=True)
    reps = models.PositiveIntegerField("Takrorlashlar", default=0)
    lapses = models.PositiveIntegerField("Unutishlar", default=0)

    class Meta:
        verbose_name = "Xotira holati (FSRS)"
        verbose_name_plural = "Xotira holatlari (FSRS)"
        constraints = [models.UniqueConstraint(fields=["user_word", "track"], name="vocab_track_unique")]

    def __str__(self):
        return f"{self.user_word_id}:{self.track}"


class RecentSearch(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="Foydalanuvchi", on_delete=models.CASCADE,
                             related_name="vocab_searches")
    query = models.CharField("So'rov", max_length=64)
    gloss_uz = models.CharField("Qisqa ma'no", max_length=120, blank=True)
    entry = models.ForeignKey(DictionaryEntry, verbose_name="Yozuv", null=True, blank=True, on_delete=models.SET_NULL)
    searched_at = models.DateTimeField("Vaqt", auto_now=True)

    class Meta:
        verbose_name = "So'nggi qidiruv"
        verbose_name_plural = "So'nggi qidiruvlar"
        ordering = ["-searched_at"]
        constraints = [models.UniqueConstraint(fields=["user", "query"], name="vocab_recent_unique")]


class GenerationJob(models.Model):
    class Status(models.TextChoices):
        QUEUED = "queued", "Navbatda"
        RUNNING = "running", "Bajarilmoqda"
        SUCCEEDED = "succeeded", "Tayyor"
        FAILED = "failed", "Xato"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="Foydalanuvchi", on_delete=models.CASCADE,
                             related_name="vocab_jobs")
    query = models.CharField("So'z", max_length=64)
    context_sentence = models.CharField("Kontekst", max_length=500, blank=True)
    status = models.CharField("Holat", max_length=16, choices=Status.choices, default=Status.QUEUED)
    steps = models.JSONField("Bosqichlar", default=dict)
    result_entry = models.ForeignKey(DictionaryEntry, verbose_name="Natija", null=True, blank=True,
                                     on_delete=models.SET_NULL, related_name="jobs")
    context_sense = models.ForeignKey(Sense, verbose_name="Kontekstdagi ma'no", null=True, blank=True,
                                      on_delete=models.SET_NULL, related_name="+")
    error_code = models.CharField("Xato kodi", max_length=32, blank=True)
    error_message = models.CharField("Xato matni", max_length=500, blank=True)
    created_at = models.DateTimeField("Yaratilgan", auto_now_add=True)
    started_at = models.DateTimeField("Boshlangan", null=True, blank=True)
    finished_at = models.DateTimeField("Tugagan", null=True, blank=True)

    class Meta:
        verbose_name = "AI yaratish vazifasi"
        verbose_name_plural = "AI yaratish vazifalari"
        ordering = ["-id"]

    def __str__(self):
        return f"{self.query} ({self.status})"


class ReviewSession(models.Model):
    class Mode(models.TextChoices):
        DAILY = "daily", "Kunlik"
        HARD = "hard_words", "Qiyin so'zlar"
        SINGLE = "single_word", "Bitta so'z"

    class Status(models.TextChoices):
        ACTIVE = "active", "Davom etmoqda"
        COMPLETED = "completed", "Yakunlangan"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="Foydalanuvchi", on_delete=models.CASCADE,
                             related_name="vocab_sessions")
    mode = models.CharField("Rejim", max_length=16, choices=Mode.choices)
    status = models.CharField("Holat", max_length=16, choices=Status.choices, default=Status.ACTIVE)
    target_word = models.ForeignKey(UserWord, verbose_name="So'z (bitta so'z rejimi)", null=True, blank=True,
                                    on_delete=models.SET_NULL, related_name="+")
    total_steps = models.PositiveSmallIntegerField("Qadamlar soni", default=0)
    summary = models.JSONField("Yakun", null=True, blank=True)
    active_seconds = models.PositiveIntegerField("Faol vaqt (soniya)", default=0)
    created_at = models.DateTimeField("Boshlangan", auto_now_add=True)
    finished_at = models.DateTimeField("Yakunlangan", null=True, blank=True)

    class Meta:
        verbose_name = "Takrorlash mashqi"
        verbose_name_plural = "Takrorlash mashqlari"
        ordering = ["-id"]

    def __str__(self):
        return f"#{self.pk} {self.user} {self.mode}"


class ReviewStep(models.Model):
    class Type(models.TextChoices):
        ENCODING = "encoding", "Tanishuv"
        ACTIVE_RECALL = "active_recall", "So'z → ma'no"
        REVERSE_RECALL = "reverse_recall", "Rasm → so'z"
        CONTEXT_TRANSFER = "context_transfer", "Yangi vaziyat"
        SENTENCE = "sentence", "Gap tuzish"
        STORY = "story", "Hikoya"

    session = models.ForeignKey(ReviewSession, verbose_name="Mashq", on_delete=models.CASCADE, related_name="steps")
    index = models.PositiveSmallIntegerField("Tartib raqami")
    type = models.CharField("Turi", max_length=20, choices=Type.choices)
    user_word = models.ForeignKey(UserWord, verbose_name="So'z", null=True, blank=True, on_delete=models.SET_NULL,
                                  related_name="steps")
    counted = models.BooleanField("Qadamlar hisobiga kiradi", default=True)
    payload = models.JSONField("Kontent", default=dict)
    result = models.JSONField("Natija", null=True, blank=True)
    rating = models.PositiveSmallIntegerField("Baho (1 — xato, 3 — to'g'ri)", null=True, blank=True)
    outcome = models.CharField("Natija turi", max_length=24, blank=True)
    requeue_of = models.ForeignKey("self", verbose_name="Qayta berilgan qadam", null=True, blank=True,
                                   on_delete=models.SET_NULL, related_name="requeues")
    checks = models.JSONField("Tekshiruvlar", default=list, blank=True)
    elapsed_ms = models.PositiveIntegerField("Sarflangan vaqt (ms)", null=True, blank=True)
    answered_at = models.DateTimeField("Javob vaqti", null=True, blank=True)

    class Meta:
        verbose_name = "Mashq qadami"
        verbose_name_plural = "Mashq qadamlari"
        ordering = ["session_id", "index"]

    def __str__(self):
        return f"{self.session_id}/{self.index} {self.type}"


class Story(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Tayyorlanmoqda"
        READY = "ready", "Tayyor"
        FAILED = "failed", "Xato"

    session = models.OneToOneField(ReviewSession, verbose_name="Mashq", on_delete=models.CASCADE,
                                   related_name="story")
    status = models.CharField("Holat", max_length=16, choices=Status.choices, default=Status.PENDING)
    level = models.CharField("Daraja", max_length=4, default="A2")
    content = models.JSONField("Kontent", default=dict, blank=True)
    generated_by = models.CharField("Kim yaratgan", max_length=16, blank=True)
    error = models.CharField("Xato", max_length=255, blank=True)
    created_at = models.DateTimeField("Yaratilgan", auto_now_add=True)

    class Meta:
        verbose_name = "Hikoya"
        verbose_name_plural = "Hikoyalar"
        ordering = ["-id"]

    def __str__(self):
        return f"Hikoya #{self.pk} ({self.status})"
