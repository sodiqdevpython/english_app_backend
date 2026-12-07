import json

from django import forms
from django.contrib import admin, messages
from django.core.validators import FileExtensionValidator
from django.db import models
from django.urls import reverse
from django.utils.html import format_html

from . import validators
from .models import (
    Category, Course, DailyActivity, Enrollment, Lesson, LessonProgress, Question, QuestionAnswer, Task, TaskAttempt,
    UserProfile,
)


class PrettyJSONField(forms.JSONField):
    """JSON'ni chiroyli (indent=2, o'zbek harflari bilan) ko'rsatadi."""

    def prepare_value(self, value):
        if isinstance(value, forms.fields.InvalidJSONInput):
            return value
        return json.dumps(value, ensure_ascii=False, indent=2)


JSON_WIDGET = forms.Textarea(attrs={"rows": 16, "cols": 100,
                                    "style": "font-family: ui-monospace, Menlo, Consolas, monospace; font-size: 12px;"})


class ImageOrSvgField(forms.FileField):
    """Kontent rasmlari: SVG (dizayn uslubi) yoki PNG/JPG/WEBP."""

    default_validators = [FileExtensionValidator(["svg", "png", "jpg", "jpeg", "webp"])]


IMAGE_OVERRIDES = {models.ImageField: {"form_class": ImageOrSvgField}}
JSON_OVERRIDES = {models.JSONField: {"form_class": PrettyJSONField, "widget": JSON_WIDGET}, **IMAGE_OVERRIDES}


def _image_preview(field, height=40):
    if field:
        return format_html('<img src="{}" style="height:{}px;border-radius:6px">', field.url, height)
    return "—"


# ---------------------------------------------------------------- Kontent


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug", "order", "courses_count"]
    list_editable = ["order"]
    prepopulated_fields = {"slug": ["name"]}

    @admin.display(description="Kurslar")
    def courses_count(self, obj):
        return obj.courses.count()


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 0
    fields = ["number", "title", "duration_minutes", "youtube_id", "video_duration_sec", "tasks_info", "edit_link"]
    readonly_fields = ["tasks_info", "edit_link"]
    ordering = ["number"]
    show_change_link = True

    @admin.display(description="Topshiriqlar / savollar")
    def tasks_info(self, obj):
        if not obj.pk:
            return "—"
        tasks = obj.tasks.annotate(n=models.Count("questions"))
        return ", ".join(f"{t.title} ({t.n})" for t in tasks) or "yo'q"

    @admin.display(description="")
    def edit_link(self, obj):
        if not obj.pk:
            return ""
        return format_html('<a href="{}">Tahrirlash →</a>', reverse("admin:learning_lesson_change", args=[obj.pk]))


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ["title", "cefr", "level_label", "lessons_total", "estimated_hours", "is_featured", "is_highlight",
                    "is_published", "order", "cover_preview"]
    list_editable = ["is_published", "order"]
    list_filter = ["is_published", "is_featured", "categories"]
    search_fields = ["title", "slug"]
    prepopulated_fields = {"slug": ["title"]}
    filter_horizontal = ["categories"]
    inlines = [LessonInline]
    formfield_overrides = IMAGE_OVERRIDES
    fieldsets = [
        (None, {"fields": ["title", "slug", "level_label", "cefr", "categories", "cover"]}),
        ("Matnlar (uz)", {"fields": ["description_uz", "tagline_uz", "badge_uz"]}),
        ("Ko'rinish", {"fields": ["estimated_hours", "is_featured", "is_highlight", "order", "is_published"]}),
    ]

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(_lessons_count=models.Count("lessons"))

    @admin.display(description="Darslar", ordering="_lessons_count")
    def lessons_total(self, obj):
        return obj._lessons_count

    @admin.display(description="Muqova")
    def cover_preview(self, obj):
        return _image_preview(obj.cover)


class TaskInline(admin.TabularInline):
    model = Task
    extra = 0
    fields = ["order", "type", "title", "subtitle_uz", "required", "questions_info"]
    readonly_fields = ["questions_info"]
    ordering = ["order"]
    show_change_link = True

    @admin.display(description="Savollar")
    def questions_info(self, obj):
        if not obj.pk:
            return "—"
        return format_html('<a href="{}">{} ta savol →</a>', reverse("admin:learning_task_change", args=[obj.pk]),
                           obj.questions.count())


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ["__str__", "number", "duration_minutes", "youtube_id", "has_notes", "tasks_count"]
    list_filter = ["course"]
    search_fields = ["title", "course__title", "youtube_id"]
    list_select_related = ["course"]
    ordering = ["course__order", "number"]
    inlines = [TaskInline]
    formfield_overrides = JSON_OVERRIDES
    readonly_fields = ["video_preview"]
    fieldsets = [
        (None, {"fields": ["course", "number", "title", "description_uz", "duration_minutes"]}),
        ("Video", {"fields": ["youtube_id", "video_duration_sec", "thumbnail", "video_preview"]}),
        ("Eslatmalar va maslahat", {"fields": ["notes", "review_tip_uz"]}),
    ]

    @admin.display(description="Eslatma", boolean=True)
    def has_notes(self, obj):
        return bool(obj.notes)

    @admin.display(description="Topshiriqlar")
    def tasks_count(self, obj):
        return obj.tasks.count()

    @admin.display(description="Ko'rinish")
    def video_preview(self, obj):
        if obj.youtube_id:
            return format_html('<a href="https://www.youtube.com/watch?v={0}" target="_blank">YouTube: {0}</a>',
                               obj.youtube_id)
        return _image_preview(obj.thumbnail, 80)


class QuestionInlineForm(forms.ModelForm):
    content = PrettyJSONField(widget=JSON_WIDGET, help_text=validators.QUESTION_HELP)

    class Meta:
        model = Question
        fields = ["order", "content"]


class QuestionInline(admin.StackedInline):
    model = Question
    form = QuestionInlineForm
    extra = 0
    ordering = ["order"]


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ["__str__", "type", "order", "required", "questions_count"]
    list_filter = ["type", "lesson__course"]
    search_fields = ["title", "lesson__title"]
    list_select_related = ["lesson__course"]
    inlines = [QuestionInline]

    @admin.display(description="Savollar")
    def questions_count(self, obj):
        return obj.questions.count()

    def save_formset(self, request, form, formset, change):
        # Inline savollar task turi bo'yicha qayta tekshiriladi (yangi topshiriqda task hali saqlanmagan bo'ladi)
        instances = formset.save(commit=False)
        for obj in instances:
            try:
                obj.content = validators.validate_question_content(obj.content, task_type=form.instance.type)
            except ValueError as exc:
                messages.error(request, f"{obj.order}-savol saqlanmadi: {exc}")
                continue
            obj.save()
        for obj in formset.deleted_objects:
            obj.delete()


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ["__str__", "task", "order"]
    list_filter = ["task__type", "task__lesson__course"]
    search_fields = ["content"]
    list_select_related = ["task__lesson__course"]
    formfield_overrides = JSON_OVERRIDES


# ---------------------------------------------------------------- Foydalanuvchi ma'lumotlari (asosan faqat o'qish)


class ReadOnlyAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ["user", "level", "timezone", "daily_goal_minutes", "updated_at"]
    list_filter = ["level"]
    search_fields = ["user__username", "user__first_name"]
    formfield_overrides = JSON_OVERRIDES


@admin.register(DailyActivity)
class DailyActivityAdmin(ReadOnlyAdmin):
    list_display = ["user", "date", "minutes_display", "lessons_completed", "words_reviewed", "shadowing_sessions",
                    "speaking_minutes"]
    list_filter = ["date"]
    search_fields = ["user__username"]
    date_hierarchy = "date"

    @admin.display(description="Daqiqa", ordering="seconds")
    def minutes_display(self, obj):
        return obj.minutes

    @admin.display(description="Speaking (daq)")
    def speaking_minutes(self, obj):
        return round((obj.speaking_seconds or 0) / 60, 1)


@admin.register(Enrollment)
class EnrollmentAdmin(ReadOnlyAdmin):
    list_display = ["user", "course", "status", "completed_lessons", "current_lesson", "last_opened_at"]
    list_filter = ["status", "course"]
    search_fields = ["user__username"]


@admin.register(LessonProgress)
class LessonProgressAdmin(ReadOnlyAdmin):
    list_display = ["user", "lesson", "status", "video_watched_sec", "completed_at", "last_opened_at"]
    list_filter = ["status", "lesson__course"]
    search_fields = ["user__username", "lesson__title"]
    list_select_related = ["user", "lesson__course"]


class QuestionAnswerInline(admin.TabularInline):
    model = QuestionAnswer
    extra = 0
    can_delete = False
    fields = ["question", "answer", "selected_index", "correct", "hint_used", "assisted", "attempts", "revealed"]
    readonly_fields = fields

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(TaskAttempt)
class TaskAttemptAdmin(ReadOnlyAdmin):
    list_display = ["id", "user", "task", "passed", "correct", "total", "duration_sec", "started_at"]
    list_filter = ["passed", "task__type", "task__lesson__course"]
    search_fields = ["user__username"]
    list_select_related = ["user", "task__lesson__course"]
    inlines = [QuestionAnswerInline]
