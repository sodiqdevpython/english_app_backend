"""Kurslar, darslar, topshiriqlar, foydalanuvchi profili va kunlik faollik."""
import datetime

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

from . import validators


class CEFR(models.TextChoices):
    A1 = "A1", "A1"
    A2 = "A2", "A2"
    B1 = "B1", "B1"
    B2 = "B2", "B2"
    C1 = "C1", "C1"
    C2 = "C2", "C2"


INTERESTS = ["IT", "Gaming", "Futbol", "Sayohat", "Biznes", "Kino", "Musiqa"]
PLAYBACK_SPEEDS = [0.75, 1.0]
VOCAB_NEW_PER_DAY = [5, 10, 15]


def _empty_list():
    return []


def _empty_dict():
    return {}


# ---------------------------------------------------------------- Profil va faollik


class UserProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile",
                                verbose_name="Foydalanuvchi")
    level = models.CharField("Daraja (CEFR)", max_length=2, choices=CEFR.choices, default=CEFR.A2)
    level_changed_at = models.DateTimeField("Daraja o'zgartirilgan vaqt", null=True, blank=True,
                                            help_text="Foydalanuvchi keyingi marta 24 soatdan so'ng o'zgartira oladi.")
    timezone = models.CharField("Vaqt mintaqasi", max_length=64, default="Asia/Tashkent")
    daily_goal_minutes = models.PositiveSmallIntegerField("Kunlik maqsad (daqiqa)", default=20)
    interests = models.JSONField("Qiziqishlar", default=_empty_list, blank=True,
                                 help_text="Ro'yxat: " + ", ".join(INTERESTS))
    playback_speed_default = models.FloatField("Standart tezlik", default=1.0,
                                               choices=[(0.75, "0.75x"), (1.0, "1x")])
    subtitles_default = models.BooleanField("Subtitrlar standart yoqilgan", default=False)
    vocab_new_per_day = models.PositiveSmallIntegerField("Kuniga yangi so'zlar", default=10,
                                                         choices=[(n, str(n)) for n in VOCAB_NEW_PER_DAY])
    vocab_reminder_enabled = models.BooleanField("Lug'at eslatmasi yoqilgan", default=True)
    vocab_reminder_time = models.TimeField("Lug'at eslatmasi vaqti (mahalliy)", default=datetime.time(20, 0))
    vocab_reminded_on = models.DateField("Oxirgi eslatma sanasi (mahalliy)", null=True, blank=True,
                                         help_text="Kuniga bitta eslatma: yuborilgach shu yerga bugungi sana yoziladi.")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Foydalanuvchi profili"
        verbose_name_plural = "Foydalanuvchi profillari"

    def __str__(self):
        return f"{self.user} ({self.level})"


class DailyActivity(models.Model):
    """Foydalanuvchining mahalliy sanasi bo'yicha bitta qator (record_activity yozadi)."""

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="daily_activity",
                             verbose_name="Foydalanuvchi")
    date = models.DateField("Sana (mahalliy)")
    seconds = models.FloatField("Jami vaqt (s)", default=0)
    lessons_completed = models.PositiveIntegerField("Yakunlangan darslar", default=0)
    words_reviewed = models.PositiveIntegerField("Takrorlangan so'zlar", default=0)
    shadowing_sessions = models.PositiveIntegerField("Shadowing mashg'ulotlari", default=0)
    speaking_seconds = models.FloatField("Speaking AI (s)", default=0)
    lesson_video_seconds = models.FloatField("Dars videosi (s)", default=0)
    task_seconds = models.FloatField("Topshiriqlar (s)", default=0)
    vocab_seconds = models.FloatField("Lug'at takrorlash (s)", default=0)
    shadowing_seconds = models.FloatField("Shadowing (s)", default=0)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Kunlik faollik"
        verbose_name_plural = "Kunlik faollik"
        ordering = ["-date"]
        constraints = [models.UniqueConstraint(fields=["user", "date"], name="uniq_daily_activity_user_date")]

    def __str__(self):
        return f"{self.user} — {self.date}: {self.minutes} daq"

    @property
    def minutes(self):
        return int((self.seconds or 0) // 60)


# ---------------------------------------------------------------- Kontent (admin)


class Category(models.Model):
    name = models.CharField("Nomi", max_length=64)
    slug = models.SlugField("Slug", max_length=64, unique=True)
    order = models.PositiveSmallIntegerField("Tartib", default=0)

    class Meta:
        verbose_name = "Toifa"
        verbose_name_plural = "Toifalar"
        ordering = ["order", "id"]

    def __str__(self):
        return self.name


class Course(models.Model):
    slug = models.SlugField("Slug", max_length=64, unique=True)
    title = models.CharField("Nomi", max_length=128)
    level_label = models.CharField("Daraja yorlig'i", max_length=32, help_text="Masalan: Elementary, Beginner, A1–B1")
    cefr = models.CharField("CEFR (ko'rinish)", max_length=16, help_text="Masalan: A2, A1–A2, A1–B1")
    description_uz = models.TextField("Tavsif (uz)", blank=True)
    tagline_uz = models.CharField("Qisqa shior (uz)", max_length=200, blank=True)
    badge_uz = models.CharField("Rasm ustidagi belgi (uz)", max_length=64, blank=True)
    cover = models.ImageField("Muqova (16:9)", upload_to="courses/", blank=True)
    estimated_hours = models.PositiveSmallIntegerField("Taxminiy soat", default=1)
    categories = models.ManyToManyField(Category, related_name="courses", blank=True, verbose_name="Toifalar")
    is_featured = models.BooleanField("«Tavsiya etiladi» kartasi", default=False)
    is_highlight = models.BooleanField("Katta tahririy karta", default=False)
    order = models.PositiveSmallIntegerField("Tartib", default=0)
    is_published = models.BooleanField("E'lon qilingan", default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Kurs"
        verbose_name_plural = "Kurslar"
        ordering = ["order", "id"]

    def __str__(self):
        return self.title

    @property
    def lessons_count(self):
        annotated = getattr(self, "_lessons_count", None)
        if annotated is not None:
            return annotated
        return self.lessons.count()


class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons", verbose_name="Kurs")
    number = models.PositiveSmallIntegerField("Dars raqami")
    title = models.CharField("Nomi", max_length=128)
    description_uz = models.TextField("Tavsif (uz)", blank=True)
    duration_minutes = models.PositiveSmallIntegerField("Davomiyligi (daqiqa)", default=10)
    youtube_id = models.CharField("YouTube video ID", max_length=32, blank=True,
                                  help_text="Masalan: dQw4w9WgXcQ. Bo'sh bo'lsa ilova «Video tez orada» holatini ko'rsatadi.")
    video_duration_sec = models.PositiveIntegerField("Video uzunligi (s)", default=0)
    thumbnail = models.ImageField("Video rasmi (16:9)", upload_to="lessons/", blank=True,
                                  help_text="Bo'sh bo'lsa kurs muqovasi ishlatiladi.")
    notes = models.JSONField("Dars eslatmalari", default=_empty_dict, blank=True, help_text=validators.NOTES_HELP)
    review_tip_uz = models.TextField("Takrorlash uchun maslahat (uz)", blank=True,
                                     help_text="Natija ekranida, yakuniy takrorlashdan o'tolmaganda ko'rsatiladi.")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Dars"
        verbose_name_plural = "Darslar"
        ordering = ["course", "number"]
        constraints = [models.UniqueConstraint(fields=["course", "number"], name="uniq_lesson_course_number")]

    def __str__(self):
        return f"{self.course.title} · {self.number}-dars · {self.title}"

    def clean(self):
        try:
            validators.validate_notes(self.notes or {})
        except ValueError as exc:
            raise ValidationError({"notes": str(exc)})


class Task(models.Model):
    class Type(models.TextChoices):
        FILL_GAPS = "fill_gaps", "Fill in the Gaps (bo'sh joy)"
        MULTIPLE_CHOICE = "multiple_choice", "Multiple Choice (test)"
        LESSON_REVIEW = "lesson_review", "Lesson Review (yakuniy takrorlash)"

    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="tasks", verbose_name="Dars")
    order = models.PositiveSmallIntegerField("Tartib", default=1)
    type = models.CharField("Turi", max_length=20, choices=Type.choices)
    title = models.CharField("Nomi (EN)", max_length=64)
    subtitle_uz = models.CharField("Izoh (uz)", max_length=64, blank=True)
    required = models.BooleanField("Majburiy", default=True, help_text="Keyingi dars faqat majburiy topshiriqlar bajarilgach ochiladi.")

    class Meta:
        verbose_name = "Topshiriq"
        verbose_name_plural = "Topshiriqlar"
        ordering = ["lesson", "order", "id"]

    def __str__(self):
        return f"{self.lesson.course.title} · {self.lesson.number}-dars · {self.title}"

    @property
    def question_kind(self):
        return validators.KIND_FOR_TASK[self.type]

    @property
    def pass_percent(self):
        return 100 if self.type == self.Type.LESSON_REVIEW else 70


class Question(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="questions", verbose_name="Topshiriq")
    order = models.PositiveSmallIntegerField("Tartib", default=1)
    content = models.JSONField("Mazmuni (JSON)", default=_empty_dict, help_text=validators.QUESTION_HELP)

    class Meta:
        verbose_name = "Savol"
        verbose_name_plural = "Savollar"
        ordering = ["task", "order", "id"]

    def __str__(self):
        return f"{self.order}. {validators.question_prompt(self.content)[:60]}"

    def clean(self):
        task_type = None
        if self.task_id:
            try:
                task_type = self.task.type
            except Task.DoesNotExist:
                task_type = None
        try:
            self.content = validators.validate_question_content(self.content, task_type=task_type)
        except ValueError as exc:
            raise ValidationError({"content": str(exc)})

    @property
    def kind(self):
        return validators.detect_kind(self.content)


# ---------------------------------------------------------------- Foydalanuvchi progressi


class Enrollment(models.Model):
    class Status(models.TextChoices):
        NOT_STARTED = "not_started", "Boshlanmagan"
        IN_PROGRESS = "in_progress", "Davom etmoqda"
        COMPLETED = "completed", "Yakunlangan"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="enrollments",
                             verbose_name="Foydalanuvchi")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="enrollments", verbose_name="Kurs")
    status = models.CharField("Holat", max_length=16, choices=Status.choices, default=Status.IN_PROGRESS)
    completed_lessons = models.PositiveSmallIntegerField("Yakunlangan darslar", default=0)
    current_lesson = models.ForeignKey(Lesson, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                       verbose_name="Joriy dars")
    started_at = models.DateTimeField("Boshlangan", default=timezone.now)
    last_opened_at = models.DateTimeField("Oxirgi ochilgan", default=timezone.now)
    completed_at = models.DateTimeField("Yakunlangan", null=True, blank=True)

    class Meta:
        verbose_name = "Kursga yozilish"
        verbose_name_plural = "Kursga yozilishlar"
        ordering = ["-last_opened_at"]
        constraints = [models.UniqueConstraint(fields=["user", "course"], name="uniq_enrollment_user_course")]

    def __str__(self):
        return f"{self.user} — {self.course}"


class LessonProgress(models.Model):
    class Status(models.TextChoices):
        IN_PROGRESS = "in_progress", "Boshlangan"
        DONE = "done", "Yakunlangan"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="lesson_progress",
                             verbose_name="Foydalanuvchi")
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="progress", verbose_name="Dars")
    status = models.CharField("Holat", max_length=16, choices=Status.choices, default=Status.IN_PROGRESS)
    video_watched_sec = models.PositiveIntegerField("Ko'rilgan video (s)", default=0)
    started_at = models.DateTimeField("Boshlangan", default=timezone.now)
    last_opened_at = models.DateTimeField("Oxirgi ochilgan", default=timezone.now)
    completed_at = models.DateTimeField("Yakunlangan", null=True, blank=True)

    class Meta:
        verbose_name = "Dars progressi"
        verbose_name_plural = "Dars progresslari"
        ordering = ["-last_opened_at"]
        constraints = [models.UniqueConstraint(fields=["user", "lesson"], name="uniq_lesson_progress_user_lesson")]

    def __str__(self):
        return f"{self.user} — {self.lesson} ({self.get_status_display()})"


class TaskAttempt(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="task_attempts",
                             verbose_name="Foydalanuvchi")
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="attempts", verbose_name="Topshiriq")
    started_at = models.DateTimeField("Boshlangan", default=timezone.now)
    finished_at = models.DateTimeField("Yakunlangan", null=True, blank=True)
    passed = models.BooleanField("O'tdi", null=True, blank=True)
    correct = models.PositiveSmallIntegerField("To'g'ri", default=0)
    total = models.PositiveSmallIntegerField("Jami", default=0)
    duration_sec = models.PositiveIntegerField("Davomiyligi (s)", default=0)

    class Meta:
        verbose_name = "Topshiriq urinishi"
        verbose_name_plural = "Topshiriq urinishlari"
        ordering = ["-started_at"]
        indexes = [models.Index(fields=["user", "task", "-started_at"])]

    def __str__(self):
        return f"#{self.pk} {self.user} — {self.task}"

    @property
    def is_finished(self):
        return self.finished_at is not None


class QuestionAnswer(models.Model):
    attempt = models.ForeignKey(TaskAttempt, on_delete=models.CASCADE, related_name="answers", verbose_name="Urinish")
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="answers", verbose_name="Savol")
    answer = models.CharField("Javob", max_length=200, blank=True)
    selected_index = models.SmallIntegerField("Tanlangan variant", null=True, blank=True)
    correct = models.BooleanField("To'g'ri (hisobga olinadi)", default=False)
    hint_used = models.BooleanField("Yordam ishlatildi", default=False)
    assisted = models.BooleanField("Yordam bilan", default=False)
    attempts = models.PositiveSmallIntegerField("Urinishlar", default=0)
    revealed = models.BooleanField("Javob ko'rsatildi", default=False)
    requeued = models.BooleanField("Qayta navbatga qo'yildi", default=False)
    answered_at = models.DateTimeField("Javob vaqti", default=timezone.now)

    class Meta:
        verbose_name = "Savol javobi"
        verbose_name_plural = "Savol javoblari"
        ordering = ["attempt", "question__order"]
        constraints = [models.UniqueConstraint(fields=["attempt", "question"], name="uniq_answer_attempt_question")]

    def __str__(self):
        return f"{self.attempt_id}/{self.question_id}: {self.answer}"
