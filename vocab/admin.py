from django import forms
from django.contrib import admin, messages
from django.core.files.base import ContentFile
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.html import format_html

from .models import (
    ContextScene, DictionaryEntry, GenerationJob, Illustration, MemoryTrack, RecentSearch, ReviewSession, ReviewStep,
    Scenario, Sense, Story, UserWord, VocabSettings,
)
from .services.svg import SVGRejected, sanitize_svg

RASTER_EXT = (".png", ".jpg", ".jpeg", ".webp")
MAX_RASTER_BYTES = 2 * 1024 * 1024


def image_preview(illustration, height=64):
    if illustration is None or not illustration.file:
        return "—"
    return format_html('<img src="{}" style="height:{}px;border-radius:8px;background:#E5E3F2" alt="">',
                       illustration.file.url, height)


# --- sozlamalar ---------------------------------------------------------------------------------------------

@admin.register(VocabSettings)
class VocabSettingsAdmin(admin.ModelAdmin):
    readonly_fields = ["updated_at"]
    fieldsets = [
        ("Takrorlash", {"fields": ["new_words_per_day", "session_max_steps", "mastered_threshold_days",
                                   "desired_retention", "seconds_per_word", "story_enabled"]}),
        ("AI", {"fields": ["ai_generations_per_day", "auto_publish_ai"]}),
        (None, {"fields": ["updated_at"]}),
    ]

    def has_add_permission(self, request):
        return not VocabSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        obj = VocabSettings.load()
        return redirect(reverse("admin:vocab_vocabsettings_change", args=[obj.pk]))


# --- rasmlar ------------------------------------------------------------------------------------------------

class IllustrationForm(forms.ModelForm):
    class Meta:
        model = Illustration
        fields = "__all__"

    def clean_file(self):
        f = self.cleaned_data.get("file")
        if not f or not hasattr(f, "content_type"):  # yangi yuklanmagan (mavjud fayl)
            return f
        name = (f.name or "").lower()
        if name.endswith(".svg"):
            try:
                clean = sanitize_svg(f.read())
            except SVGRejected as exc:
                raise forms.ValidationError(f"SVG qabul qilinmadi: {exc}")
            return ContentFile(clean.encode("utf-8"), name=f.name.rsplit("/", 1)[-1])
        if not name.endswith(RASTER_EXT):
            raise forms.ValidationError("Faqat SVG, PNG, JPG yoki WEBP yuklash mumkin.")
        if f.size > MAX_RASTER_BYTES:
            raise forms.ValidationError("Rasm 2 MB dan oshmasligi kerak.")
        return f


@admin.register(Illustration)
class IllustrationAdmin(admin.ModelAdmin):
    form = IllustrationForm
    list_display = ["id", "preview", "kind", "sense", "source", "alt_uz", "created_at"]
    list_filter = ["kind", "source"]
    search_fields = ["alt_uz", "prompt", "file", "sense__word_display"]
    readonly_fields = ["preview_large"]
    raw_id_fields = ["sense"]

    @admin.display(description="Rasm")
    def preview(self, obj):
        return image_preview(obj, 48)

    @admin.display(description="Ko‘rinishi")
    def preview_large(self, obj):
        return image_preview(obj, 240)


# --- lug'at yozuvlari ---------------------------------------------------------------------------------------

class ModerationFilter(admin.SimpleListFilter):
    title = "Moderatsiya"
    parameter_name = "moderation"

    def lookups(self, request, model_admin):
        return [("ai_draft", "AI · qoralama (tekshirish kerak)"), ("ai", "AI · barchasi"), ("curated", "Qo‘lda")]

    def queryset(self, request, queryset):
        prefix = "" if queryset.model is DictionaryEntry else "entry__"
        if self.value() == "ai_draft":
            return queryset.filter(**{f"{prefix}source": "ai", f"{prefix}status": "draft"})
        if self.value() == "ai":
            return queryset.filter(**{f"{prefix}source": "ai"})
        if self.value() == "curated":
            return queryset.filter(**{f"{prefix}source": "curated"})
        return queryset


class SenseInline(admin.TabularInline):
    model = Sense
    extra = 0
    fields = ["order", "pos", "word_display", "meaning_uz_short", "level", "thumb", "edit_link"]
    readonly_fields = ["thumb", "edit_link"]
    show_change_link = False

    @admin.display(description="Rasm")
    def thumb(self, obj):
        from .services.present import sense_image

        return image_preview(sense_image(obj), 40) if obj.pk else "—"

    @admin.display(description="")
    def edit_link(self, obj):
        if not obj.pk:
            return ""
        return format_html('<a href="{}">Ssenariylar →</a>', reverse("admin:vocab_sense_change", args=[obj.pk]))


@admin.action(description="E’lon qilish")
def publish(modeladmin, request, queryset):
    n = queryset.update(status=DictionaryEntry.Status.PUBLISHED)
    messages.success(request, f"{n} ta yozuv e’lon qilindi.")


@admin.action(description="Qoralamaga qaytarish (qidiruvdan yashirish)")
def unpublish(modeladmin, request, queryset):
    n = queryset.update(status=DictionaryEntry.Status.DRAFT)
    messages.success(request, f"{n} ta yozuv qoralamaga qaytarildi.")


@admin.register(DictionaryEntry)
class DictionaryEntryAdmin(admin.ModelAdmin):
    list_display = ["headword", "ipa", "senses_count", "source", "status", "created_by", "created_at"]
    list_filter = [ModerationFilter, "source", "status"]
    search_fields = ["headword", "senses__meaning_uz_short"]
    inlines = [SenseInline]
    actions = [publish, unpublish]
    readonly_fields = ["created_by", "created_at", "updated_at"]

    @admin.display(description="Ma’nolar")
    def senses_count(self, obj):
        return obj.senses.count()


class ScenarioInline(admin.StackedInline):
    model = Scenario
    extra = 0
    fields = [("kind", "interest", "source"), ("illustration", "preview"), "example_en", "highlight",
              "translation_uz", "explain_uz", "clue_uz"]
    readonly_fields = ["preview"]
    raw_id_fields = ["illustration"]

    @admin.display(description="Rasm")
    def preview(self, obj):
        return image_preview(obj.illustration, 120)


class ContextSceneInline(admin.StackedInline):
    model = ContextScene
    extra = 0
    fields = [("illustration", "preview", "source"), "narration_en", "answer_sentence_en", "highlight",
              "explanation_uz", "hint_uz", "image_alt_uz"]
    readonly_fields = ["preview"]
    raw_id_fields = ["illustration"]

    @admin.display(description="Rasm")
    def preview(self, obj):
        return image_preview(obj.illustration, 120)


@admin.action(description="Yetishmayotgan ssenariy/sahna/rasmlarni AI bilan yaratish")
def fill_content(modeladmin, request, queryset):
    from .tasks import ensure_sense_content

    ids = list(queryset.values_list("id", flat=True))
    for sid in ids:
        ensure_sense_content.delay(sid)
    messages.success(request, f"{len(ids)} ta ma’no navbatga qo‘yildi.")


@admin.register(Sense)
class SenseAdmin(admin.ModelAdmin):
    list_display = ["word_display", "pos", "meaning_uz_short", "thumb", "entry_source", "entry_status", "level"]
    list_filter = [ModerationFilter, "pos", "level"]
    search_fields = ["word_display", "meaning_uz_short", "meaning_uz_full", "entry__headword"]
    inlines = [ScenarioInline, ContextSceneInline]
    raw_id_fields = ["entry", "thumbnail"]
    actions = [fill_content]
    fieldsets = [
        (None, {"fields": ["entry", "order", ("pos", "level"), ("word_display", "ipa")]}),
        ("Ma’no", {"fields": ["meaning_uz_short", "meaning_uz_full", "definition_en", "examples", "synonyms"]}),
        ("Rasm", {"fields": [("thumbnail", "thumb_large")]}),
        ("Texnik", {"fields": ["seed_key"], "classes": ["collapse"]}),
    ]
    readonly_fields = ["thumb_large"]

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("entry", "thumbnail")

    @admin.display(description="Rasm")
    def thumb(self, obj):
        from .services.present import sense_image

        return image_preview(sense_image(obj), 40)

    @admin.display(description="Ko‘rinishi")
    def thumb_large(self, obj):
        from .services.present import sense_image

        return image_preview(sense_image(obj), 160) if obj.pk else "—"

    @admin.display(description="Manba", ordering="entry__source")
    def entry_source(self, obj):
        return obj.entry.get_source_display()

    @admin.display(description="Holat", ordering="entry__status")
    def entry_status(self, obj):
        return obj.entry.get_status_display()


# --- AI vazifalari ------------------------------------------------------------------------------------------

@admin.register(GenerationJob)
class GenerationJobAdmin(admin.ModelAdmin):
    list_display = ["id", "query", "user", "status", "steps", "result_entry", "error_code", "created_at",
                    "finished_at"]
    list_filter = ["status", "error_code"]
    search_fields = ["query", "user__username"]
    readonly_fields = [f.name for f in GenerationJob._meta.fields]

    def has_add_permission(self, request):
        return False


@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ["id", "session", "status", "level", "generated_by", "created_at"]
    list_filter = ["status", "generated_by"]
    readonly_fields = ["session", "status", "level", "generated_by", "error", "created_at", "content"]

    def has_add_permission(self, request):
        return False


# --- foydalanuvchi ma'lumotlari (faqat o'qish) ---------------------------------------------------------------

class ReadOnlyInline(admin.TabularInline):
    extra = 0
    can_delete = False

    def has_add_permission(self, request, obj=None):
        return False

    def has_change_permission(self, request, obj=None):
        return False


class MemoryTrackInline(ReadOnlyInline):
    model = MemoryTrack
    fields = ["track", "state", "stability", "difficulty", "due_at", "last_review_at", "reps", "lapses"]
    readonly_fields = fields


class ReadOnlyAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False


@admin.register(UserWord)
class UserWordAdmin(ReadOnlyAdmin):
    list_display = ["id", "user", "word", "source", "saved_at", "next_due_at", "recall_stability"]
    list_filter = ["source"]
    search_fields = ["user__username", "sense__word_display"]
    inlines = [MemoryTrackInline]

    @admin.display(description="So‘z")
    def word(self, obj):
        return f"{obj.sense.word_display} ({obj.sense.pos})"


class ReviewStepInline(ReadOnlyInline):
    model = ReviewStep
    fields = ["index", "type", "user_word", "counted", "rating", "outcome", "result", "answered_at", "requeue_of"]
    readonly_fields = fields
    ordering = ["index", "id"]


@admin.register(ReviewSession)
class ReviewSessionAdmin(ReadOnlyAdmin):
    list_display = ["id", "user", "mode", "status", "total_steps", "active_seconds", "created_at", "finished_at"]
    list_filter = ["mode", "status"]
    search_fields = ["user__username"]
    inlines = [ReviewStepInline]


@admin.register(RecentSearch)
class RecentSearchAdmin(ReadOnlyAdmin):
    list_display = ["user", "query", "gloss_uz", "searched_at"]
    search_fields = ["user__username", "query"]
