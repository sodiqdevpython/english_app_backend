from django.conf import settings
from django.db import models
from django.utils import timezone


class Level(models.TextChoices):
    BEGINNER = "Beginner", "Beginner"
    INTERMEDIATE = "Intermediate", "Intermediate"
    ADVANCED = "Advanced", "Advanced"


LEVEL_ORDER = [Level.BEGINNER, Level.INTERMEDIATE, Level.ADVANCED]


class Orientation(models.TextChoices):
    PORTRAIT = "portrait", "Vertikal (Nutqlar va kliplar)"
    LANDSCAPE = "landscape", "Gorizontal (Suhbatlar va intervyular)"


class CaptionSource(models.TextChoices):
    NONE = "", "—"
    MANUAL = "youtube_manual", "YouTube subtitri (qo'lda yozilgan)"
    AUTO = "youtube_auto", "YouTube avto-subtitri"
    STT = "stt", "Nutqni tanish (Whisper)"
    SEED = "seed", "Boshlang'ich ma'lumot (seed)"


class ShadowingVideo(models.Model):
    title = models.CharField("Nomi", max_length=200, blank=True,
                             help_text="Bo'sh qoldirilsa, import paytida YouTube'dan olinadi.")
    level = models.CharField("Daraja", max_length=16, choices=Level.choices, default=Level.INTERMEDIATE)
    category = models.CharField("Turkum", max_length=80, blank=True,
                                help_text="Masalan: Famous Speeches, Natural English, Everyday Conversations, Interviews")
    orientation = models.CharField("Ko'rinish", max_length=10, choices=Orientation.choices,
                                   default=Orientation.LANDSCAPE)
    youtube_id = models.CharField("YouTube ID", max_length=20, unique=True,
                                  help_text="Masalan: https://www.youtube.com/watch?v=<b>xpyrefzvTpI</b>")
    duration_sec = models.PositiveIntegerField("Videoning to'liq davomiyligi (soniya)", default=0,
                                               help_text="Bo'sh (0) bo'lsa, import paytida aniqlanadi.")
    clip_start_ms = models.PositiveIntegerField(
        "Mashq oynasi boshi (ms)", null=True, blank=True,
        help_text="Uzun videodan faqat 1–3 daqiqalik qismini olish uchun. Bo'sh — videoning boshidan.")
    clip_end_ms = models.PositiveIntegerField("Mashq oynasi oxiri (ms)", null=True, blank=True,
                                              help_text="Bo'sh — videoning oxirigacha.")
    cover = models.ImageField("Muqova rasmi", upload_to="shadowing/", blank=True,
                              help_text="Vertikal video uchun 9:16, gorizontal uchun 16:9. SVG, PNG, JPG yoki WEBP.")
    estimated_minutes = models.PositiveSmallIntegerField(
        "Taxminiy mashq vaqti (daqiqa)", default=0, help_text="0 bo'lsa, segmentlar soniga qarab hisoblanadi.")
    is_published = models.BooleanField("E'lon qilingan", default=False)
    is_featured = models.BooleanField("Tavsiya etilgan", default=False,
                                      help_text="Hali mashq boshlamagan foydalanuvchilarga Bosh sahifada ko'rsatiladi.")
    order = models.PositiveIntegerField("Tartib", default=0)
    caption_source = models.CharField("Matn manbai", max_length=20, choices=CaptionSource.choices, blank=True,
                                      default="")
    imported_at = models.DateTimeField("Segmentlar import qilingan vaqt", null=True, blank=True)
    import_log = models.TextField("Oxirgi import natijasi", blank=True)
    created_at = models.DateTimeField("Yaratilgan", auto_now_add=True)
    updated_at = models.DateTimeField("Yangilangan", auto_now=True)

    class Meta:
        verbose_name = "Shadowing videosi"
        verbose_name_plural = "Shadowing videolari"
        ordering = ["order", "id"]

    def __str__(self):
        return self.title or self.youtube_id

    @property
    def practice_start_ms(self):
        return self.clip_start_ms or 0

    @property
    def practice_end_ms(self):
        if self.clip_end_ms:
            return self.clip_end_ms
        return self.duration_sec * 1000 if self.duration_sec else None

    def computed_estimated_minutes(self, segments_count=None):
        if self.estimated_minutes:
            return self.estimated_minutes
        n = self.segments.count() if segments_count is None else segments_count
        # tinglash + takrorlash + qayta tinglash: bir segmentga ~25 soniya
        return max(2, round(n * 25 / 60))


class Segment(models.Model):
    video = models.ForeignKey(ShadowingVideo, verbose_name="Video", on_delete=models.CASCADE, related_name="segments")
    index = models.PositiveSmallIntegerField("Tartib raqami", help_text="1 dan boshlanadi.")
    text = models.TextField("Gap (inglizcha)")
    start_ms = models.PositiveIntegerField("Boshlanishi (ms)")
    end_ms = models.PositiveIntegerField("Tugashi (ms)")

    class Meta:
        verbose_name = "Segment"
        verbose_name_plural = "Segmentlar"
        ordering = ["video", "index"]
        constraints = [models.UniqueConstraint(fields=["video", "index"], name="shadowing_segment_unique_index")]

    def __str__(self):
        return f"{self.index}. {self.text[:60]}"


class ProgressStatus(models.TextChoices):
    NOT_STARTED = "not_started", "Boshlanmagan"
    IN_PROGRESS = "in_progress", "Davom etmoqda"
    COMPLETED = "completed", "Yakunlangan"


class UserShadowingProgress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="Foydalanuvchi", on_delete=models.CASCADE,
                             related_name="shadowing_progress")
    video = models.ForeignKey(ShadowingVideo, verbose_name="Video", on_delete=models.CASCADE, related_name="progress")
    current_segment_index = models.PositiveSmallIntegerField("Joriy segment (1 dan)", default=1)
    completed_segments = models.PositiveSmallIntegerField("Bajarilgan segmentlar (eng uzog'i)", default=0)
    status = models.CharField("Holat", max_length=16, choices=ProgressStatus.choices,
                              default=ProgressStatus.NOT_STARTED)
    times_completed = models.PositiveSmallIntegerField("Necha marta yakunlangan", default=0)
    last_session_at = models.DateTimeField("Oxirgi mashg'ulot", null=True, blank=True)
    updated_at = models.DateTimeField("Yangilangan", auto_now=True)

    class Meta:
        verbose_name = "Shadowing progressi"
        verbose_name_plural = "Shadowing progresslari"
        constraints = [models.UniqueConstraint(fields=["user", "video"], name="shadowing_progress_unique_user_video")]

    def __str__(self):
        return f"{self.user} — {self.video} ({self.completed_segments})"


class ShadowingSession(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="Foydalanuvchi", on_delete=models.CASCADE,
                             related_name="shadowing_sessions")
    video = models.ForeignKey(ShadowingVideo, verbose_name="Video", on_delete=models.CASCADE, related_name="sessions")
    started_at = models.DateTimeField("Boshlangan", default=timezone.now)
    finished_at = models.DateTimeField("Yakunlangan", null=True, blank=True)
    speed = models.FloatField("Ijro tezligi", default=1.0)
    segments = models.JSONField(
        "Segmentlar statistikasi", default=dict, blank=True,
        help_text='{"1": {"listened": 2, "replay": 1, "repeated": true, "recorded": false}, ...}')
    seconds = models.PositiveIntegerField("Mashq vaqti (soniya)", default=0)
    summary = models.JSONField("Yakuniy natija", default=dict, blank=True)

    class Meta:
        verbose_name = "Shadowing mashg'uloti"
        verbose_name_plural = "Shadowing mashg'ulotlari"
        ordering = ["-started_at"]

    def __str__(self):
        return f"{self.user} — {self.video} ({timezone.localtime(self.started_at):%d.%m.%Y %H:%M})"
