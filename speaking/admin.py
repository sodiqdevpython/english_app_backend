from datetime import timedelta

from django.contrib import admin, messages
from django.db.models import Count, Sum
from django.urls import reverse
from django.utils import timezone
from django.utils.html import format_html, format_html_join

from .models import (
    AISettings,
    Conversation,
    CostLog,
    DailyCost,
    Device,
    IeltsQuestion,
    IeltsTopic,
    NotificationTemplate,
    PracticePhrase,
    PracticeTopic,
    Report,
    ServiceStatus,
    Topic,
    Turn,
)


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ["title_en", "title_uz", "level", "duration_minutes", "is_active", "order", "cover_preview"]
    list_editable = ["is_active", "order"]
    list_filter = ["level", "is_active"]
    search_fields = ["title_en", "title_uz"]
    ordering = ["order", "id"]
    fieldsets = [
        (None, {"fields": ["title_en", "title_uz", "description_uz", "level", "cover_image"]}),
        ("AI", {"fields": ["opening_line", "ai_instructions"]}),
        ("Ko'rinish", {"fields": ["duration_minutes", "is_active", "order"]}),
    ]

    @admin.display(description="Rasm")
    def cover_preview(self, obj):
        if obj.cover_image:
            return format_html('<img src="{}" style="height:40px;border-radius:6px">', obj.cover_image.url)
        return "—"


class IeltsQuestionInline(admin.TabularInline):
    model = IeltsQuestion
    extra = 1
    fields = ["part", "text", "order", "is_active"]
    ordering = ["part", "order", "id"]


@admin.register(IeltsTopic)
class IeltsTopicAdmin(admin.ModelAdmin):
    """IELTS savollar bazasi. Imtihon shu yerdagi faol mavzu va savollardan tasodifiy tuziladi."""

    list_display = ["title", "part", "is_opening", "cue_card", "question_count", "is_active"]
    list_editable = ["is_active"]
    list_filter = ["part", "is_opening", "is_active"]
    search_fields = ["title", "cue_card", "questions__text"]
    inlines = [IeltsQuestionInline]
    fieldsets = [
        (None, {"fields": ["part", "title", "is_active"]}),
        ("Part 1", {"fields": ["is_opening"]}),
        ("Part 2 kartochkasi (Part 3 savollari ham shu yerga qo'shiladi)",
         {"fields": ["cue_card", "cue_points", "theme"]}),
    ]

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(n_questions=Count("questions"))

    @admin.display(description="Savollar", ordering="n_questions")
    def question_count(self, obj):
        return obj.n_questions


class PracticePhraseInline(admin.TabularInline):
    model = PracticePhrase
    extra = 1
    fields = ["kind", "text", "meaning_uz", "order"]
    ordering = ["kind", "order", "id"]


@admin.register(PracticeTopic)
class PracticeTopicAdmin(admin.ModelAdmin):
    """Mavzu bo'yicha mashq: ilovadagi «Mavzular» ro'yxati. Savollar `Savollar manbasi`dagi IELTS mavzusidan
    olinadi, so'z va collocation'lar shu yerda yoziladi."""

    list_display = ["title", "title_uz", "part", "bank", "phrase_count", "order", "is_active"]
    list_editable = ["order", "is_active"]
    list_filter = ["part", "is_active"]
    search_fields = ["title", "title_uz", "phrases__text"]
    autocomplete_fields = ["bank"]
    inlines = [PracticePhraseInline]

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("bank").annotate(n_phrases=Count("phrases"))

    @admin.display(description="So'zlar", ordering="n_phrases")
    def phrase_count(self, obj):
        return obj.n_phrases


@admin.register(AISettings)
class AISettingsAdmin(admin.ModelAdmin):
    readonly_fields = ["laptop_status", "updated_at"]
    fieldsets = [
        ("Noutbuk STT", {"fields": ["laptop_status", "laptop_enabled", "laptop_url", "laptop_connect_timeout",
                                    "laptop_chat_timeout", "laptop_verbatim_timeout", "laptop_offline_seconds"]}),
        ("Verbatim transkript", {"fields": ["verbatim_prompt"]}),
        ("AI modellari", {"fields": ["chat_model", "chat_effort", "report_model", "report_effort",
                                     "report_band_allowance",
                                     "max_reply_tokens", "history_turns"]}),
        ("Promptlar", {"fields": ["chat_system_prompt", "report_system_prompt"]}),
        ("Limitlar", {"fields": ["max_utterance_seconds", "daily_limit_minutes", "audio_retention_days",
                                 "daily_cost_alert_usd"]}),
        ("LiveKit qo'ng'iroq (eski, o'chirilgan; B rejim endi qo'llarsiz chat)", {"fields": ["live_enabled", "live_premium_only", "live_tts_voice",
                                                         "live_tts_speed", "live_max_call_minutes",
                                                         "live_idle_seconds"]}),
        (None, {"fields": ["updated_at"]}),
    ]

    def has_add_permission(self, request):
        return not AISettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        from django.shortcuts import redirect

        obj = AISettings.load()
        return redirect(reverse("admin:speaking_aisettings_change", args=[obj.pk]))

    @admin.display(description="Noutbuk holati")
    def laptop_status(self, obj):
        status = ServiceStatus.objects.filter(name="laptop").first()
        if not status:
            return "Hali tekshirilmagan"
        color = "#1a7f37" if status.is_up else "#cf222e"
        label = "Ishlayapti" if status.is_up else "O'chiq"
        when = timezone.localtime(status.last_check).strftime("%H:%M:%S") if status.last_check else "—"
        extra = f" — {status.last_error}" if status.last_error and not status.is_up else ""
        return format_html('<b style="color:{}">{}</b> (oxirgi tekshiruv {}){}', color, label, when, extra)


class TurnInline(admin.TabularInline):
    model = Turn
    extra = 0
    can_delete = False
    fields = ["order", "role", "part", "text", "audio_player", "verbatim_text", "stt_provider", "verbatim_provider",
              "audio_seconds", "stt_ms", "ai_ms"]
    readonly_fields = fields
    ordering = ["order"]

    def has_add_permission(self, request, obj=None):
        return False

    @admin.display(description="Audio")
    def audio_player(self, obj):
        if obj.audio:
            return format_html('<audio controls preload="none" src="{}" style="width:220px"></audio>', obj.audio.url)
        return "—"


@admin.action(description="Tanlangan suhbatlar uchun hisobotni qayta yaratish")
def regenerate_reports(modeladmin, request, queryset):
    from .tasks import generate_report

    if queryset.model is Report:
        ids = list(queryset.values_list("conversation_id", flat=True))
    else:
        ids = list(queryset.exclude(status=Conversation.Status.ACTIVE).values_list("id", flat=True))
    Conversation.objects.filter(id__in=ids).update(status=Conversation.Status.REPORT_PENDING)
    for cid in ids:
        generate_report.delay(cid)
    messages.success(request, f"{len(ids)} ta hisobot qayta yaratish navbatiga qo'yildi.")


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "kind", "topic", "status", "started_at", "total_audio_seconds", "turn_count",
                    "stt_summary", "report_link"]
    list_filter = ["status", "kind", "mode", "topic", ("started_at", admin.DateFieldListFilter)]
    search_fields = ["user__username", "topic__title_en", "practice_topic__title"]
    readonly_fields = ["user", "kind", "topic", "practice_topic", "mode", "status", "started_at", "ended_at",
                       "total_audio_seconds", "live_seconds", "focus_notes", "error_message", "latency_summary",
                       "step", "plan", "hints"]
    inlines = [TurnInline]
    actions = [regenerate_reports]
    date_hierarchy = "started_at"

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("user", "topic").annotate(n_turns=Count("turns"))

    @admin.display(description="Navbatlar", ordering="n_turns")
    def turn_count(self, obj):
        return obj.n_turns

    @admin.display(description="STT")
    def stt_summary(self, obj):
        counts = obj.turns.filter(role=Turn.Role.USER).values("stt_provider").annotate(n=Count("id"))
        return ", ".join(f"{c['stt_provider'] or '?'}: {c['n']}" for c in counts) or "—"

    @admin.display(description="Hisobot")
    def report_link(self, obj):
        report = Report.objects.filter(conversation=obj).first()
        if not report:
            return "—"
        url = reverse("admin:speaking_report_change", args=[report.pk])
        if report.overall_band is not None:
            return format_html('<a href="{}">Band {}</a>', url, report.overall_band)
        return format_html('<a href="{}">G{} S{}</a>', url, report.grammar_score, report.vocabulary_score)

    @admin.display(description="Kechikishlar")
    def latency_summary(self, obj):
        turns = list(obj.turns.all())
        stt = [t.stt_ms for t in turns if t.stt_ms]
        ai = [t.ai_ms for t in turns if t.ai_ms]
        avg = lambda xs: int(sum(xs) / len(xs)) if xs else 0  # noqa: E731
        return f"STT o'rtacha {avg(stt)} ms (max {max(stt, default=0)}), AI o'rtacha {avg(ai)} ms (max {max(ai, default=0)})"


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ["conversation", "user", "overall_band", "estimated_level", "model", "created_at"]
    list_filter = ["estimated_level", "model"]
    search_fields = ["conversation__user__username"]
    readonly_fields = ["conversation", "overall_band", "grammar_score", "vocabulary_score", "pronunciation_score",
                       "fluency_score", "estimated_level", "model", "created_at", "updated_at", "pretty_report"]
    exclude = ["content"]
    actions = [regenerate_reports]

    @admin.display(description="O'quvchi")
    def user(self, obj):
        return obj.conversation.user

    @admin.display(description="Hisobot")
    def pretty_report(self, obj):
        c = obj.content or {}
        errors_html = format_html_join(
            "", "<li><b>[{}] {}</b>: <s>{}</s> → <span style='color:#1a7f37'>{}</span><br><small>{}</small></li>",
            ((e.get("turn_order"), e.get("type"), e.get("original"), e.get("corrected"), e.get("explanation_uz"))
             for e in c.get("errors", [])),
        )
        bands_html = format_html_join(
            "", "<li><b>{}</b>: {} <small>{}</small></li>",
            [(c.get("key"), c.get("band"), c.get("comment_uz", "")) for c in c.get("criteria", [])]
            + [(f"Part {p.get('part')}", p.get("band"), p.get("comment_uz", "")) for p in c.get("parts", [])],
        )
        return format_html(
            "<p>{}</p><h4>Ballar (IELTS band)</h4><ul>{}</ul><h4>Xatolar</h4><ul>{}</ul>",
            c.get("summary_uz", ""), bands_html or "—", errors_html or "—",
        )


@admin.register(CostLog)
class CostLogAdmin(admin.ModelAdmin):
    list_display = ["created_at", "kind", "provider", "model", "purpose", "audio_seconds", "input_tokens",
                    "output_tokens", "cache_read_tokens", "cost_usd", "latency_ms", "success"]
    list_filter = ["kind", "provider", "purpose", "success", ("created_at", admin.DateFieldListFilter)]
    date_hierarchy = "created_at"

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        response = super().changelist_view(request, extra_context)
        try:
            qs = response.context_data["cl"].queryset
        except (AttributeError, KeyError):
            return response
        totals = qs.aggregate(total=Sum("cost_usd"), audio=Sum("audio_seconds"))
        response.context_data["title"] = (
            f"Xarajatlar jurnali — tanlanganlar: ${totals['total'] or 0:.4f}, audio {int(totals['audio'] or 0)} s"
        )
        return response


@admin.register(DailyCost)
class DailyCostAdmin(admin.ModelAdmin):
    list_display = ["date", "total_usd", "stt_usd", "llm_usd", "laptop_share_display", "laptop_requests",
                    "groq_requests", "llm_calls", "avg_stt_ms", "avg_ai_ms", "conversations"]
    readonly_fields = [f.name for f in DailyCost._meta.fields]
    actions = ["recompute"]

    def has_add_permission(self, request):
        return False

    @admin.display(description="Noutbuk ulushi")
    def laptop_share_display(self, obj):
        return f"{obj.laptop_share}%"

    @admin.action(description="Qayta hisoblash")
    def recompute(self, request, queryset):
        from .services.costs import compute_daily_cost

        for obj in queryset:
            compute_daily_cost(obj.date)
        messages.success(request, "Qayta hisoblandi.")

    def changelist_view(self, request, extra_context=None):
        from .services.costs import compute_daily_cost

        today = timezone.localdate()
        compute_daily_cost(today)
        if not DailyCost.objects.filter(date=today - timedelta(days=1)).exists():
            compute_daily_cost(today - timedelta(days=1))
        return super().changelist_view(request, extra_context)


@admin.register(ServiceStatus)
class ServiceStatusAdmin(admin.ModelAdmin):
    list_display = ["name", "is_up", "last_check", "last_up", "down_since", "consecutive_failures", "last_error"]
    readonly_fields = [f.name for f in ServiceStatus._meta.fields]

    def has_add_permission(self, request):
        return False


@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ["user", "platform", "lang", "created_at"]
    search_fields = ["user__username"]


@admin.register(NotificationTemplate)
class NotificationTemplateAdmin(admin.ModelAdmin):
    list_display = ["kind", "title_uz", "title_en", "is_active"]
    list_filter = ["kind", "is_active"]
    search_fields = ["title_uz", "title_en", "body_uz", "body_en"]
