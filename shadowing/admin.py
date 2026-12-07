from django import forms
from django.contrib import admin, messages
from django.core.validators import FileExtensionValidator
from django.db.models import Count
from django.utils.html import format_html

from .models import Segment, ShadowingSession, ShadowingVideo, UserShadowingProgress
from .services.importer import import_segments

COVER_EXTENSIONS = ["svg", "png", "jpg", "jpeg", "webp"]


def _fmt_ms(ms):
    if ms is None:
        return "—"
    seconds = ms / 1000
    return f"{int(seconds // 60)}:{seconds % 60:05.2f}"


class VideoAdminForm(forms.ModelForm):
    # ImageField forma maydoni SVG'ni rad etadi; dizayn muqovalari esa SVG.
    cover = forms.FileField(label="Muqova rasmi", required=False,
                            validators=[FileExtensionValidator(COVER_EXTENSIONS)],
                            help_text="SVG, PNG, JPG yoki WEBP. Vertikal video uchun 9:16, gorizontal uchun 16:9.")

    class Meta:
        model = ShadowingVideo
        fields = "__all__"

    def clean(self):
        data = super().clean()
        start, end = data.get("clip_start_ms"), data.get("clip_end_ms")
        if start is not None and end is not None and end <= start:
            self.add_error("clip_end_ms", "Mashq oynasi oxiri boshidan keyin bo'lishi kerak.")
        return data


class SegmentInlineForm(forms.ModelForm):
    class Meta:
        model = Segment
        fields = ["index", "text", "start_ms", "end_ms"]
        widgets = {"text": forms.Textarea(attrs={"rows": 2, "cols": 70})}

    def clean(self):
        data = super().clean()
        if data.get("start_ms") is not None and data.get("end_ms") is not None and data["end_ms"] <= data["start_ms"]:
            self.add_error("end_ms", "Tugash vaqti boshlanishdan keyin bo'lishi kerak.")
        return data


class SegmentInline(admin.TabularInline):
    model = Segment
    form = SegmentInlineForm
    extra = 0
    ordering = ["index"]
    fields = ["index", "text", "start_ms", "end_ms", "timing"]
    readonly_fields = ["timing"]

    @admin.display(description="Vaqt (m:ss)")
    def timing(self, obj):
        if not obj.pk:
            return "—"
        return f"{_fmt_ms(obj.start_ms)} – {_fmt_ms(obj.end_ms)}"


def _report(modeladmin, request, results):
    for result in results:
        name = str(result.video)
        if result.status == "imported":
            modeladmin.message_user(request, f"«{name}»: {result.message}", messages.SUCCESS)
        elif result.status == "skipped":
            modeladmin.message_user(request, f"«{name}»: {result.message}", messages.WARNING)
        else:
            modeladmin.message_user(request, f"«{name}»: import bo'lmadi — {result.message}", messages.ERROR)


@admin.register(ShadowingVideo)
class ShadowingVideoAdmin(admin.ModelAdmin):
    form = VideoAdminForm
    inlines = [SegmentInline]
    list_display = ["title", "level", "category", "orientation", "segments_total", "caption_source", "is_published",
                    "is_featured", "order", "cover_preview"]
    list_editable = ["is_published", "is_featured", "order"]
    list_filter = ["level", "orientation", "is_published", "caption_source"]
    search_fields = ["title", "category", "youtube_id"]
    ordering = ["order", "id"]
    actions = ["import_missing", "reimport_force"]
    readonly_fields = ["youtube_link", "cover_preview", "caption_source", "imported_at", "import_log", "created_at",
                       "updated_at"]
    fieldsets = [
        (None, {"fields": ["title", "youtube_id", "youtube_link", "level", "category", "orientation"]}),
        ("Mashq oynasi", {"fields": ["duration_sec", "clip_start_ms", "clip_end_ms", "estimated_minutes"],
                          "description": "Uzun videolardan 1–3 daqiqalik qism tanlang. Oyna o'zgarsa, segmentlarni "
                                         "qayta import qiling (\"Qayta import\" amali)."}),
        ("Muqova", {"fields": ["cover", "cover_preview"]}),
        ("Ko'rinish", {"fields": ["is_published", "is_featured", "order"]}),
        ("Import", {"fields": ["caption_source", "imported_at", "import_log", "created_at", "updated_at"]}),
    ]

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(n_segments=Count("segments"))

    @admin.display(description="Segmentlar", ordering="n_segments")
    def segments_total(self, obj):
        return obj.n_segments

    @admin.display(description="Muqova")
    def cover_preview(self, obj):
        if obj.cover:
            return format_html('<img src="{}" style="height:48px;border-radius:6px">', obj.cover.url)
        return "—"

    @admin.display(description="YouTube")
    def youtube_link(self, obj):
        if not obj.youtube_id:
            return "—"
        url = f"https://www.youtube.com/watch?v={obj.youtube_id}"
        if obj.clip_start_ms:
            url += f"&t={obj.clip_start_ms // 1000}s"
        return format_html('<a href="{}" target="_blank" rel="noopener">{}</a>', url, url)

    @admin.action(description="Segmentlarni import qilish (segmenti yo'qlar uchun)")
    def import_missing(self, request, queryset):
        _report(self, request, [import_segments(video) for video in queryset])

    @admin.action(description="Qayta import (mavjud segmentlar o'chiriladi)")
    def reimport_force(self, request, queryset):
        _report(self, request, [import_segments(video, force=True) for video in queryset])


class ReadOnlyAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False


@admin.register(UserShadowingProgress)
class UserShadowingProgressAdmin(ReadOnlyAdmin):
    list_display = ["user", "video", "current_segment_index", "completed_segments", "status", "times_completed",
                    "last_session_at"]
    list_filter = ["status", "video"]
    search_fields = ["user__username", "video__title"]
    list_select_related = ["user", "video"]


@admin.register(ShadowingSession)
class ShadowingSessionAdmin(ReadOnlyAdmin):
    list_display = ["user", "video", "started_at", "finished_at", "seconds", "speed", "replayed"]
    list_filter = ["video", "speed"]
    search_fields = ["user__username", "video__title"]
    list_select_related = ["user", "video"]
    date_hierarchy = "started_at"

    @admin.display(description="Qayta tinglangan segmentlar")
    def replayed(self, obj):
        return sum(1 for v in (obj.segments or {}).values() if v.get("replay", 0) > 0)
