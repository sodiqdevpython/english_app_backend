"""Panel bo'limlari reyestri: qaysi model qanday ko'rinadi, nimasi tahrirlanadi, qanday amallari bor.

Yangi modelni panelga qo'shish uchun shu yerga bitta `register(Resource(...))` yozish kifoya: API (ro'yxat, qidiruv,
filtr, CRUD) va frontend formasi (maydon nomi, turi, izohi modeldan olinadi) o'zi paydo bo'ladi.
"""
from dataclasses import dataclass, field
from typing import Callable

from django.contrib.admin.models import LogEntry
from django.core.exceptions import ValidationError
from django.core.files.base import ContentFile
from django.db.models import Count, F

from accounts.models import TelegramAccount
from learning.models import (
    Category, Course, DailyActivity, Enrollment, Lesson, LessonProgress, Question, Task, TaskAttempt,
)
from learning.validators import KIND_FOR_TASK
from shadowing.models import Segment, ShadowingSession, ShadowingVideo, UserShadowingProgress
from speaking.models import (
    AISettings, Conversation, CostLog, DailyCost, Device, IeltsQuestion, IeltsTopic, NotificationTemplate,
    PracticePhrase, PracticeTopic, Report, Topic,
)
from vocab.models import (
    ContextScene, DictionaryEntry, GenerationJob, Illustration, RecentSearch, ReviewSession, Scenario, Sense, Story,
    UserWord, VocabPack, VocabSettings,
)
from vocab.services.present import sense_image

from .errors import BadAction
from .models import Message

IMAGE_EXTENSIONS = ("svg", "png", "jpg", "jpeg", "webp")
MAX_IMAGE_BYTES = 4 * 1024 * 1024


@dataclass
class Action:
    label: str
    run: Callable  # run(queryset, request) -> xabar matni
    confirm: str = ""
    tone: str = "default"  # default | danger


@dataclass
class Resource:
    key: str
    model: type
    group: str
    list: list  # ro'yxat ustunlari (maydon yoki `extra` nomi)
    form: list = field(default_factory=list)  # tahrirlanadigan maydonlar; bo'sh — faqat o'qish
    readonly: list = field(default_factory=list)  # yozuv sahifasida ko'rinadigan, lekin o'zgarmaydigan maydonlar
    search: list = field(default_factory=list)
    filters: list = field(default_factory=list)
    ordering: list = field(default_factory=lambda: ["-id"])
    select: list = field(default_factory=list)
    prefetch: list = field(default_factory=list)
    base: dict = field(default_factory=dict)  # doimiy filtr: bo'limda faqat shu shartga mos yozuvlar ko'rinadi
    annotate: dict = field(default_factory=dict)
    extra: dict = field(default_factory=dict)  # nom -> (sarlavha, tur, funksiya(obj))
    widgets: dict = field(default_factory=dict)  # maydon -> maxsus tahrirlagich nomi
    children: list = field(default_factory=list)  # [(resurs kaliti, bog'lovchi maydon)]
    actions: dict = field(default_factory=dict)
    create: bool = True
    delete: bool = True
    singleton: bool = False
    seeded: bool = False  # o'chirilsa server qayta ishga tushganda seed buyrug'i qayta yaratadi
    clean: Callable | None = None  # clean(attrs, instance) -> attrs
    on_delete: Callable | None = None
    chart: tuple | None = None  # (vaqt maydoni, taqsimot maydoni[, yig'iladigan maydon]) yoki ("top", son ustuni)
    label: str = ""

    @property
    def editable(self):
        return bool(self.form)

    @property
    def title(self):
        return self.label or str(self.model._meta.verbose_name_plural)


REGISTRY: dict[str, Resource] = {}


def register(resource: Resource):
    REGISTRY[resource.key] = resource
    return resource


# ---------------------------------------------------------------- umumiy yordamchilar


def _set_flag(name, value, message):
    def run(queryset, request):
        return message.format(n=queryset.update(**{name: value}))
    return run


def _publish_actions(name="is_published", on="E'lon qilish", off="Yashirish"):
    return {
        "enable": Action(on, _set_flag(name, True, "{n} ta yozuv yoqildi.")),
        "disable": Action(off, _set_flag(name, False, "{n} ta yozuv yashirildi.")),
    }


def _regenerate(ids):
    from speaking.tasks import generate_report

    Conversation.objects.filter(id__in=ids).update(status=Conversation.Status.REPORT_PENDING, error_message="")
    for pk in ids:
        generate_report.delay(pk)
    return f"{len(ids)} ta hisobot qayta yaratish navbatiga qo'yildi."


def regenerate_conversations(queryset, request):
    ids = list(queryset.exclude(status=Conversation.Status.ACTIVE).values_list("id", flat=True))
    if not ids:
        raise BadAction("Davom etayotgan suhbat uchun hisobot yaratib bo'lmaydi.")
    return _regenerate(ids)


def _fill_sense(queryset, request):
    from vocab.tasks import ensure_sense_content

    ids = list(queryset.values_list("id", flat=True))
    for pk in ids:
        ensure_sense_content.delay(pk)
    return f"{len(ids)} ta ma'no uchun AI kontent yaratish navbatga qo'yildi."


def _import_segments(force):
    def run(queryset, request):
        from shadowing.services.importer import import_segments

        videos = list(queryset[:4])
        if len(videos) > 3:  # import sinxron: HTTP so'rov vaqtidan oshib ketmasin
            raise BadAction("Bir martada ko'pi bilan 3 ta videoni import qiling.")
        return "\n".join(f"«{r.video}»: {r.message}" for r in (import_segments(v, force=force) for v in videos))
    return run


def _recompute_costs(queryset, request):
    from speaking.services.costs import compute_daily_cost

    days = list(queryset.values_list("date", flat=True)[:400])
    for day in days:
        compute_daily_cost(day)
    return f"{len(days)} kun qayta hisoblandi."


def _clean_clip(attrs, instance):
    def value(name):
        return attrs[name] if name in attrs else getattr(instance, name, None)

    start, end = value("clip_start_ms"), value("clip_end_ms")
    if start is not None and end is not None and end <= start:
        raise ValidationError({"clip_end_ms": "Mashq oynasi oxiri boshidan keyin bo'lishi kerak."})
    return attrs


def _clean_segment(attrs, instance):
    def value(name):
        return attrs[name] if name in attrs else getattr(instance, name, None)

    start, end = value("start_ms"), value("end_ms")
    if start is not None and end is not None and end <= start:
        raise ValidationError({"end_ms": "Tugash vaqti boshlanishdan keyin bo'lishi kerak."})
    return attrs


def _clean_illustration(attrs, instance):
    from vocab.services.svg import SVGRejected, sanitize_svg

    upload = attrs.get("file")
    if upload is not None and upload.name.lower().endswith(".svg"):
        try:
            clean = sanitize_svg(upload.read())
        except SVGRejected as exc:
            raise ValidationError({"file": f"SVG qabul qilinmadi: {exc}"}) from None
        attrs["file"] = ContentFile(clean.encode("utf-8"), name=upload.name.rsplit("/", 1)[-1])
    return attrs


def _clean_ai_settings(attrs, instance):
    allowance = attrs.get("report_band_allowance")
    if allowance is not None and not 0 <= allowance <= 1:
        raise ValidationError({"report_band_allowance": "0 dan 1 gacha bo'lishi kerak."})
    return attrs


def _clean_task(attrs, instance):
    new_type = attrs.get("type")
    if instance and new_type and KIND_FOR_TASK[new_type] != KIND_FOR_TASK[instance.type] and instance.questions.exists():
        raise ValidationError({"type": "Savollari bor topshiriqning turini bunga o'zgartirib bo'lmaydi: avval savollarni "
                                       "o'chiring."})
    return attrs


def _delete_conversation(obj):
    from .services.removal import delete_conversation

    delete_conversation(obj)


USER_SEARCH = ["user__username", "user__first_name"]

# ---------------------------------------------------------------- kurslar

register(Resource(
    "courses", Course, "Kurslar",
    list=["cover", "title", "cefr", "level_label", "n_lessons", "n_students", "is_featured", "is_published", "order"],
    form=["title", "slug", "level_label", "cefr", "categories", "cover", "description_uz", "tagline_uz", "badge_uz",
          "estimated_hours", "is_featured", "is_highlight", "is_published", "order"],
    readonly=["created_at", "updated_at"],
    search=["title", "slug"], filters=["is_published", "is_featured", "categories"], ordering=["order", "id"],
    annotate={"n_lessons": Count("lessons", distinct=True), "n_students": Count("enrollments", distinct=True)},
    extra={"n_lessons": ("Darslar", "number", None), "n_students": ("O'quvchilar", "number", None)},
    chart=("top", "n_students"), children=[("lessons", "course"), ("enrollments", "course")], actions=_publish_actions(), seeded=True,
))
register(Resource(
    "lessons", Lesson, "Kurslar",
    list=["number", "title", "course", "duration_minutes", "youtube_id", "n_tasks", "n_questions"],
    form=["course", "number", "title", "description_uz", "duration_minutes", "youtube_id", "video_duration_sec",
          "thumbnail", "notes", "review_tip_uz"],
    readonly=["created_at", "updated_at"],
    search=["title", "course__title", "youtube_id"], filters=["course"], ordering=["course__order", "number"],
    select=["course"], widgets={"notes": "notes", "youtube_id": "youtube"},
    annotate={"n_tasks": Count("tasks", distinct=True), "n_questions": Count("tasks__questions", distinct=True)},
    extra={"n_tasks": ("Topshiriqlar", "number", None), "n_questions": ("Savollar", "number", None)},
    children=[("tasks", "lesson"), ("lesson-progress", "lesson")], seeded=True,
))
register(Resource(
    "tasks", Task, "Kurslar",
    list=["order", "title", "type", "lesson", "required", "n_questions"],
    form=["lesson", "order", "type", "title", "subtitle_uz", "required"],
    search=["title", "lesson__title"], filters=["type", "lesson__course"],
    ordering=["lesson__course__order", "lesson__number", "order"], select=["lesson__course"],
    annotate={"n_questions": Count("questions")}, extra={"n_questions": ("Savollar", "number", None)},
    children=[("questions", "task"), ("task-attempts", "task")], clean=_clean_task,
))
register(Resource(
    "questions", Question, "Kurslar",
    list=["order", "prompt", "task"], form=["task", "order", "content"], widgets={"content": "question"},
    search=["content"], filters=["task__type", "task__lesson__course"], ordering=["task", "order", "id"],
    select=["task__lesson__course"],
    extra={"prompt": ("Savol", "text", lambda o: str(o).split(". ", 1)[-1])},
))
register(Resource(
    "categories", Category, "Kurslar",
    list=["name", "slug", "n_courses", "order"], form=["name", "slug", "order"], search=["name"],
    ordering=["order", "id"], annotate={"n_courses": Count("courses")},
    extra={"n_courses": ("Kurslar", "number", None)}, seeded=True,
))
register(Resource(
    "enrollments", Enrollment, "Kurslar",
    list=["user", "course", "status", "completed_lessons", "current_lesson", "started_at", "last_opened_at"],
    search=USER_SEARCH + ["course__title"], filters=["status", "course", "user"], ordering=["-last_opened_at"],
    select=["user", "course", "current_lesson__course"], chart=("started_at", "course"),
))
register(Resource(
    "lesson-progress", LessonProgress, "Kurslar",
    list=["user", "lesson", "status", "video_watched_sec", "started_at", "last_opened_at", "completed_at"],
    search=USER_SEARCH + ["lesson__title"], filters=["status", "lesson__course", "lesson", "user"],
    ordering=["-last_opened_at"], select=["user", "lesson__course"], chart=("last_opened_at", "status"),
))
register(Resource(
    "task-attempts", TaskAttempt, "Kurslar",
    list=["user", "task", "passed", "correct", "total", "duration_sec", "started_at", "finished_at"],
    search=USER_SEARCH, filters=["passed", "task__type", "task__lesson__course", "task", "user"],
    ordering=["-started_at"], select=["user", "task__lesson__course"], chart=("started_at", "passed"),
))

# ---------------------------------------------------------------- speaking

register(Resource(
    "conversations", Conversation, "Speaking",
    list=["user", "title", "kind", "status", "band", "n_turns", "total_audio_seconds", "started_at"],
    search=USER_SEARCH + ["practice_topic__title", "topic__title_en", "turns__text"],
    filters=["status", "kind", "mode", "user"], ordering=["-started_at"],
    select=["user", "topic", "practice_topic", "report"], annotate={"n_turns": Count("turns", distinct=True)},
    extra={"title": ("Mavzu", "text", lambda o: o.title_uz), "n_turns": ("Gaplar", "number", None),
           "band": ("Ball", "band", lambda o: o.report.overall_band if hasattr(o, "report") else None)},
    actions={"regenerate": Action("Hisobotni qayta yaratish", regenerate_conversations,
                                  "Tanlangan suhbatlar AI bilan qayta baholanadi. Davom etilsinmi?")},
    create=False, on_delete=_delete_conversation, chart=("started_at", "kind", "total_audio_seconds"),
))
register(Resource(
    "reports", Report, "Speaking",
    list=["user", "conversation", "overall_band", "estimated_level", "model", "created_at"],
    search=["conversation__user__username", "conversation__user__first_name"], filters=["estimated_level", "model"],
    ordering=["-created_at"], select=["conversation__user", "conversation__topic", "conversation__practice_topic"],
    extra={"user": ("Foydalanuvchi", "text", lambda o: o.conversation.user.first_name or o.conversation.user.username)},
    create=False, delete=False, chart=("created_at", "overall_band"),
))
register(Resource(
    "ielts-topics", IeltsTopic, "Speaking",
    list=["title", "part", "is_opening", "cue_card", "n_questions", "is_active"],
    form=["part", "title", "is_opening", "cue_card", "cue_points", "theme", "is_active"],
    search=["title", "cue_card", "questions__text"], filters=["part", "is_opening", "is_active"],
    ordering=["part", "id"], widgets={"cue_points": "string_list"},
    annotate={"n_questions": Count("questions", distinct=True)},
    extra={"n_questions": ("Savollar", "number", None)},
    children=[("ielts-questions", "topic"), ("practice-topics", "bank")],
    actions=_publish_actions("is_active", "Yoqish", "O'chirib qo'yish"),
))
register(Resource(
    "ielts-questions", IeltsQuestion, "Speaking",
    list=["order", "text", "part", "topic", "is_active"], form=["topic", "part", "text", "order", "is_active"],
    search=["text", "topic__title"], filters=["part", "is_active", "topic"],
    ordering=["topic", "part", "order", "id"], select=["topic"],
    actions=_publish_actions("is_active", "Yoqish", "O'chirib qo'yish"),
))
register(Resource(
    "practice-topics", PracticeTopic, "Speaking",
    list=["title", "title_uz", "part", "bank", "n_phrases", "n_conversations", "order", "is_active"],
    form=["part", "bank", "title", "title_uz", "order", "is_active"],
    search=["title", "title_uz", "phrases__text"], filters=["part", "is_active", "bank"],
    ordering=["part", "order", "id"], select=["bank"],
    annotate={"n_phrases": Count("phrases", distinct=True), "n_conversations": Count("conversations", distinct=True)},
    extra={"n_phrases": ("So'zlar", "number", None), "n_conversations": ("Suhbatlar", "number", None)},
    chart=("top", "n_conversations"), children=[("practice-phrases", "topic")], actions=_publish_actions("is_active", "Yoqish", "O'chirib qo'yish"),
))
register(Resource(
    "practice-phrases", PracticePhrase, "Speaking",
    list=["order", "text", "meaning_uz", "kind", "topic"], form=["topic", "kind", "text", "meaning_uz", "order"],
    search=["text", "meaning_uz", "topic__title"], filters=["kind", "topic"],
    ordering=["topic", "kind", "order", "id"], select=["topic"],
))
register(Resource(
    "topics", Topic, "Speaking", label="Eski mavzular",
    list=["cover_image", "title_en", "title_uz", "level", "duration_minutes", "is_active", "order"],
    form=["title_en", "title_uz", "description_uz", "level", "cover_image", "opening_line", "ai_instructions",
          "duration_minutes", "is_active", "order"],
    search=["title_en", "title_uz"], filters=["level", "is_active"], ordering=["order", "id"],
    actions=_publish_actions("is_active", "Yoqish", "O'chirib qo'yish"), seeded=True,
))

# ---------------------------------------------------------------- lug'at

ENTRY = DictionaryEntry


def _entry_picture(entry):
    picture = next((ill for s in entry.senses.all() if (ill := sense_image(s))), None)
    return picture.file.url if picture and picture.file else None


register(Resource(
    "entries", ENTRY, "Lug'at",
    list=["frequency_rank", "picture", "headword", "meanings", "levels", "ipa", "n_senses", "n_learners", "source", "status", "created_at"],
    form=["headword", "ipa", "frequency_rank", "source", "status"],
    readonly=["frequency_band", "frequency_pm", "created_by", "created_at", "updated_at"],
    search=["headword", "senses__meaning_uz_short"],
    filters=["frequency_band", "senses__level", "senses__pos", "source", "status"],
    ordering=[F("frequency_rank").asc(nulls_last=True), "headword"], select=["created_by"],
    prefetch=["senses__thumbnail", "senses__scenarios__illustration"],
    annotate={"n_senses": Count("senses", distinct=True), "n_learners": Count("senses__user_words", distinct=True)},
    extra={"n_senses": ("Ma'nolar", "number", None), "n_learners": ("O'rganayotganlar", "number", None),
           "picture": ("Rasm", "image", _entry_picture),
           "meanings": ("Ma'nosi", "text", lambda o: "; ".join(s.meaning_uz_short for s in o.senses.all())),
           "levels": ("Daraja", "text", lambda o: ", ".join(sorted({s.level for s in o.senses.all() if s.level})))},
    chart=("top", "n_learners"), children=[("senses", "entry")],
    actions={
        "publish": Action("E'lon qilish", _set_flag("status", ENTRY.Status.PUBLISHED, "{n} ta so'z e'lon qilindi.")),
        "unpublish": Action("Qoralamaga qaytarish",
                            _set_flag("status", ENTRY.Status.DRAFT, "{n} ta so'z qoralamaga qaytarildi.")),
    }, seeded=True,
))
register(Resource(
    "senses", Sense, "Lug'at",
    list=["word_display", "pos", "meaning_uz_short", "level", "entry", "n_scenarios"],
    form=["entry", "order", "pos", "word_display", "ipa", "level", "meaning_uz_short", "meaning_uz_full",
          "definition_en", "examples", "synonyms", "thumbnail"],
    readonly=["seed_key", "created_at"],
    search=["word_display", "meaning_uz_short", "meaning_uz_full", "entry__headword"],
    filters=["pos", "level", "entry"], ordering=["entry__headword", "order", "id"], select=["entry", "thumbnail"],
    widgets={"examples": "examples", "synonyms": "string_list"},
    annotate={"n_scenarios": Count("scenarios", distinct=True)},
    extra={"n_scenarios": ("Ssenariylar", "number", None)},
    children=[("scenarios", "sense"), ("context-scenes", "sense"), ("illustrations", "sense")],
    actions={"fill": Action("Yetishmayotganini AI bilan yaratish", _fill_sense,
                            "Ssenariy, sahna va rasmlar AI bilan yaratiladi (pullik). Davom etilsinmi?")},
))
register(Resource(
    "scenarios", Scenario, "Lug'at",
    list=["sense", "kind", "interest", "example_en", "translation_uz", "source"],
    form=["sense", "kind", "interest", "illustration", "example_en", "highlight", "translation_uz", "explain_uz",
          "clue_uz", "source"],
    search=["sense__word_display", "example_en"], filters=["kind", "source", "sense"], ordering=["-id"],
    select=["sense", "illustration"],
))
register(Resource(
    "context-scenes", ContextScene, "Lug'at",
    list=["sense", "narration_en", "answer_sentence_en", "source"],
    form=["sense", "illustration", "narration_en", "answer_sentence_en", "highlight", "explanation_uz", "hint_uz",
          "image_alt_uz", "source"],
    search=["sense__word_display", "narration_en"], filters=["source", "sense"], ordering=["-id"],
    select=["sense", "illustration"],
))
register(Resource(
    "illustrations", Illustration, "Lug'at",
    list=["file", "kind", "sense", "alt_uz", "source", "created_at"],
    form=["file", "kind", "sense", "alt_uz", "prompt", "source"], readonly=["created_at"],
    search=["alt_uz", "prompt", "file", "sense__word_display"], filters=["kind", "source", "sense"],
    select=["sense"], clean=_clean_illustration,
))
register(Resource(
    "packs", VocabPack, "Lug'at", list=["name", "n_words", "error", "updated_at"], search=["name", "words"],
    ordering=["name"], create=False, delete=False,
    extra={"n_words": ("So'zlar", "number", lambda o: len(o.words))},
))
register(Resource(
    "user-words", UserWord, "Lug'at",
    list=["user", "sense", "source", "saved_at", "next_due_at", "recall_stability"],
    search=USER_SEARCH + ["sense__word_display"], filters=["source", "user"], select=["user", "sense"],
    chart=("saved_at", "source"),
))
register(Resource(
    "review-sessions", ReviewSession, "Lug'at",
    list=["user", "mode", "status", "total_steps", "active_seconds", "created_at", "finished_at"],
    search=USER_SEARCH, filters=["mode", "status", "user"], select=["user"], chart=("created_at", "mode"),
))
register(Resource(
    "stories", Story, "Lug'at",
    list=["user", "status", "level", "generated_by", "created_at"], readonly=["error", "content"],
    search=["session__user__username", "session__user__first_name"], filters=["status", "level", "generated_by"],
    select=["session__user"],
    extra={"user": ("Foydalanuvchi", "text", lambda o: o.session.user.first_name or o.session.user.username)},
))
register(Resource(
    "generation-jobs", GenerationJob, "Lug'at",
    list=["query", "user", "status", "result_entry", "error_code", "created_at", "finished_at"],
    readonly=["context_sentence", "steps", "error_message", "started_at"],
    search=["query"] + USER_SEARCH, filters=["status", "user"], select=["user", "result_entry"],
    chart=("created_at", "status"),
))
register(Resource(
    "searches", RecentSearch, "Lug'at",
    list=["user", "query", "gloss_uz", "searched_at"], search=USER_SEARCH + ["query"], filters=["user"],
    ordering=["-searched_at"], select=["user"], chart=("searched_at", "query"),
))

# ---------------------------------------------------------------- shadowing

register(Resource(
    "videos", ShadowingVideo, "Shadowing",
    list=["cover", "title", "level", "category", "orientation", "n_segments", "n_learners", "is_published",
          "is_featured", "order"],
    form=["title", "youtube_id", "level", "category", "orientation", "duration_sec", "clip_start_ms", "clip_end_ms",
          "estimated_minutes", "cover", "is_published", "is_featured", "order"],
    readonly=["caption_source", "imported_at", "import_log", "created_at", "updated_at"],
    search=["title", "category", "youtube_id"], filters=["level", "orientation", "is_published", "caption_source"],
    ordering=["order", "id"], widgets={"youtube_id": "youtube"}, clean=_clean_clip,
    annotate={"n_segments": Count("segments", distinct=True), "n_learners": Count("progress", distinct=True)},
    extra={"n_segments": ("Segmentlar", "number", None), "n_learners": ("O'quvchilar", "number", None)},
    chart=("top", "n_learners"), children=[("segments", "video"), ("shadowing-progress", "video")],
    actions={
        **_publish_actions(),
        "import": Action("Segmentlarni import qilish", _import_segments(False)),
        "reimport": Action("Qayta import qilish", _import_segments(True),
                           "Mavjud segmentlar o'chirilib, YouTube'dan qayta olinadi. Davom etilsinmi?", "danger"),
    }, seeded=True,
))
register(Resource(
    "segments", Segment, "Shadowing",
    list=["index", "text", "start_ms", "end_ms", "video"], form=["video", "index", "text", "start_ms", "end_ms"],
    search=["text", "video__title"], filters=["video"], ordering=["video__order", "index"], select=["video"],
    clean=_clean_segment,
))
register(Resource(
    "shadowing-sessions", ShadowingSession, "Shadowing",
    list=["user", "video", "seconds", "speed", "started_at", "finished_at"],
    search=USER_SEARCH + ["video__title"], filters=["video", "user"], ordering=["-started_at"],
    select=["user", "video"], chart=("started_at", "video", "seconds"),
))
register(Resource(
    "shadowing-progress", UserShadowingProgress, "Shadowing",
    list=["user", "video", "status", "completed_segments", "times_completed", "last_session_at"],
    search=USER_SEARCH + ["video__title"], filters=["status", "video", "user"], ordering=["-last_session_at"],
    select=["user", "video"],
))

# ---------------------------------------------------------------- tizim

register(Resource(
    "costs", CostLog, "Tizim",
    list=["created_at", "purpose", "user", "model", "input_tokens", "output_tokens", "cost_usd", "latency_ms",
          "success"],
    readonly=["cache_read_tokens", "cache_write_tokens", "error", "conversation"],
    search=["error", "model"] + USER_SEARCH, filters=["purpose", "model", "success", "user"],
    ordering=["-created_at"], select=["user", "conversation"], create=False, delete=False,
    base={"kind": CostLog.Kind.LLM}, label="Claude xarajatlari jurnali", chart=("created_at", "purpose", "cost_usd"),
))
register(Resource(
    "daily-costs", DailyCost, "Tizim",
    list=["date", "llm_usd", "llm_calls", "avg_ai_ms", "conversations"],
    ordering=["-date"], create=False, delete=False,
    actions={"recompute": Action("Qayta hisoblash", _recompute_costs)},
))
register(Resource(
    "telegram", TelegramAccount, "Tizim",
    list=["user", "telegram_id", "username", "first_name", "created_at"],
    search=USER_SEARCH + ["telegram_id", "username", "first_name"], filters=["user"], select=["user"], create=False,
))
register(Resource(
    "messages", Message, "Tizim", label="Xabarlar jurnali",
    list=["created_at", "user", "direction", "text", "status", "sender", "error"],
    search=USER_SEARCH + ["text"], filters=["direction", "status", "user"], select=["user", "sender"], create=False,
    delete=False, chart=("created_at", "direction"),
))
register(Resource(
    "devices", Device, "Tizim", list=["user", "platform", "lang", "created_at"], search=USER_SEARCH,
    filters=["platform", "lang", "user"], select=["user"], create=False,
))
register(Resource(
    "notification-templates", NotificationTemplate, "Tizim",
    list=["kind", "title_uz", "title_en", "is_active", "updated_at"],
    form=["kind", "title_uz", "body_uz", "title_en", "body_en", "is_active"], readonly=["created_at", "updated_at"],
    search=["title_uz", "title_en", "body_uz", "body_en"], filters=["kind", "is_active"], ordering=["kind", "id"],
    actions=_publish_actions("is_active", "Yoqish", "O'chirib qo'yish"),
))
register(Resource(
    "daily-activity", DailyActivity, "Tizim",
    list=["user", "date", "seconds", "speaking_seconds", "lesson_video_seconds", "task_seconds", "vocab_seconds",
          "shadowing_seconds", "lessons_completed", "words_reviewed"],
    search=USER_SEARCH, filters=["user"], ordering=["-date", "-seconds"], select=["user"], create=False, delete=False,
    chart=("date", "user", "seconds"),
))
register(Resource(
    "audit", LogEntry, "Tizim", label="O'zgarishlar tarixi",
    list=["action_time", "user", "action_flag", "content_type", "object_repr", "change_message"],
    search=["object_repr", "user__username"], filters=["action_flag", "user"], ordering=["-action_time"],
    select=["user", "content_type"], create=False, delete=False,
))
register(Resource(
    "ai-settings", AISettings, "Sozlamalar", list=["updated_at"], singleton=True, create=False, delete=False,
    form=["daily_limit_minutes", "daily_cost_alert_usd", "chat_model", "chat_effort", "max_reply_tokens",
          "history_turns", "report_model", "report_effort", "report_band_allowance", "chat_system_prompt",
          "report_system_prompt"],
    readonly=["updated_at"], clean=_clean_ai_settings,
))
register(Resource(
    "vocab-settings", VocabSettings, "Sozlamalar", list=["updated_at"], singleton=True, create=False, delete=False,
    form=["new_words_per_day", "session_new_words", "session_max_reviews", "mastered_threshold_days",
          "seconds_per_word", "story_enabled", "ai_generations_per_day", "auto_publish_ai"],
    readonly=["updated_at"],
))

