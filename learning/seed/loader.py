"""Seed yordamchilari: katalogni yaratish, dars kontentini (eslatma, topshiriq, savollar) yuklash va eksport qilish.

Qoidalar: idempotent; foydalanuvchi ma'lumotlarini hech qachon o'chirmaydi; mavjud kontentni faqat update=True
bo'lganda yangilaydi (admin tahrirlarini saqlab qolish uchun standart holatda tegmaydi).
"""
import json
from pathlib import Path

from django.core.files import File
from django.core.files.storage import default_storage
from django.db import transaction

from learning import validators
from learning.models import Category, Course, Lesson, Question, Task
from learning.seed import catalog

SEED_DIR = Path(__file__).resolve().parent
IMAGES_DIR = SEED_DIR / "images"


def fixture_path(slug):
    if slug == "general-english-a2":
        return SEED_DIR / "a2_lessons.json"
    return SEED_DIR / f"{slug.replace('-', '_')}_lessons.json"


def _ensure_image(instance, field_name, folder, filename):
    """Rasm maydoni bo'sh bo'lsa seed rasmini MEDIA/<folder>/ ga nusxalaydi."""
    field = getattr(instance, field_name)
    if field and field.name:
        return False
    source = IMAGES_DIR / filename
    if not source.exists():
        return False
    name = f"{folder}/{filename}"
    if not default_storage.exists(name):
        with source.open("rb") as fh:
            name = default_storage.save(name, File(fh, name=filename))
    field.name = name
    instance.save(update_fields=[field_name])
    return True


def ensure_categories():
    created = 0
    for data in catalog.CATEGORIES:
        _, was_created = Category.objects.get_or_create(
            slug=data["slug"], defaults={"name": data["name"], "order": data["order"]})
        created += int(was_created)
    return created


def ensure_course(spec, update=False):
    fields = {k: spec[k] for k in ("title", "level_label", "cefr", "description_uz", "tagline_uz", "badge_uz",
                                   "estimated_hours", "is_featured", "is_highlight", "order")}
    course, created = Course.objects.get_or_create(slug=spec["slug"], defaults=fields)
    if update and not created:
        for key, value in fields.items():
            setattr(course, key, value)
        course.save()
    if created or update:
        course.categories.add(*Category.objects.filter(slug__in=spec["categories"]))
    _ensure_image(course, "cover", "courses", spec["cover"])
    return course, created


def ensure_lessons(course, spec, update=False):
    created = 0
    thumbnails = spec.get("thumbnails", {})
    for number, title, minutes, _tasks, youtube_id, video_sec in spec["lessons"]:
        lesson, was_created = Lesson.objects.get_or_create(
            course=course, number=number,
            defaults={"title": title, "duration_minutes": minutes, "youtube_id": youtube_id,
                      "video_duration_sec": video_sec})
        created += int(was_created)
        if not was_created:
            changed = []
            if update:
                for key, value in (("title", title), ("duration_minutes", minutes)):
                    if getattr(lesson, key) != value:
                        setattr(lesson, key, value)
                        changed.append(key)
            if youtube_id and (update or not lesson.youtube_id) and lesson.youtube_id != youtube_id:
                lesson.youtube_id, lesson.video_duration_sec = youtube_id, video_sec
                changed += ["youtube_id", "video_duration_sec"]
            if changed:
                lesson.save(update_fields=changed)
        if number in thumbnails:
            _ensure_image(lesson, "thumbnail", "lessons", thumbnails[number])
    return created


@transaction.atomic
def apply_lesson_content(lesson, data, update=False):
    """data = {description_uz?, review_tip_uz?, notes?, tasks: [{order, type, title?, subtitle_uz?, required?,
    questions: [content, ...]}]}. Qaytaradi: {"tasks": n_yangi, "questions": n_yangi, "updated": n}."""
    stats = {"tasks": 0, "questions": 0, "updated": 0, "kept": 0}
    changed = []
    for key in ("description_uz", "review_tip_uz"):
        value = data.get(key)
        if value and (update or not getattr(lesson, key)):
            if getattr(lesson, key) != value:
                setattr(lesson, key, value)
                changed.append(key)
    notes = data.get("notes")
    if notes and (update or not lesson.notes):
        validators.validate_notes(notes)
        if lesson.notes != notes:
            lesson.notes = notes
            changed.append("notes")
    if changed:
        lesson.save(update_fields=changed)

    for task_data in data.get("tasks", []):
        template = catalog.TASK_TEMPLATES[task_data["type"]]
        task = lesson.tasks.filter(order=task_data["order"]).first()
        if task is None:
            task = Task.objects.create(
                lesson=lesson, order=task_data["order"], type=task_data["type"],
                title=task_data.get("title") or template["title"],
                subtitle_uz=task_data.get("subtitle_uz") or template["subtitle_uz"],
                required=task_data.get("required", True))
            stats["tasks"] += 1
        elif update:
            task.type = task_data["type"]
            task.title = task_data.get("title") or template["title"]
            task.subtitle_uz = task_data.get("subtitle_uz") or template["subtitle_uz"]
            task.required = task_data.get("required", True)
            task.save()

        existing = {q.order: q for q in task.questions.all()}
        if existing and not update:
            stats["kept"] += len(existing)
            continue
        orders = set()
        for order, content in enumerate(task_data["questions"], start=1):
            content = validators.validate_question_content(content, task_type=task.type)
            orders.add(order)
            question = existing.get(order)
            if question is None:
                Question.objects.create(task=task, order=order, content=content)
                stats["questions"] += 1
            elif question.content != content:
                question.content = content
                question.save(update_fields=["content"])
                stats["updated"] += 1
        for order, question in existing.items():
            # ortiqcha savollar faqat hech kim javob bermagan bo'lsa o'chiriladi
            if order not in orders and not question.answers.exists():
                question.delete()
    return stats


def export_lesson(lesson):
    return {
        "number": lesson.number,
        "title": lesson.title,
        "description_uz": lesson.description_uz,
        "review_tip_uz": lesson.review_tip_uz,
        "notes": lesson.notes,
        "tasks": [
            {"order": task.order, "type": task.type, "title": task.title, "subtitle_uz": task.subtitle_uz,
             "required": task.required,
             "questions": [q.content for q in task.questions.order_by("order", "id")]}
            for task in lesson.tasks.order_by("order", "id")
        ],
    }


def export_course(course, exclude_numbers=()):
    lessons = [export_lesson(lesson) for lesson in course.lessons.order_by("number")
               if lesson.number not in exclude_numbers and lesson.tasks.exists()]
    return {"version": 1, "course": course.slug, "lessons": lessons}


def load_fixture(course, path, update=False):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if data.get("course") != course.slug:
        raise ValueError(f"{path}: kurs mos emas ({data.get('course')} != {course.slug})")
    totals = {"tasks": 0, "questions": 0, "updated": 0, "kept": 0}
    for lesson_data in data["lessons"]:
        lesson = course.lessons.filter(number=lesson_data["number"]).first()
        if lesson is None:
            continue
        for key, value in apply_lesson_content(lesson, lesson_data, update=update).items():
            totals[key] += value
    return totals


HAND_WRITTEN = {("general-english-a2", 9)}


def seed_all(update=False, log=print):
    from learning.seed import lesson9

    log(f"Toifalar: {ensure_categories()} ta yangi")
    for spec in catalog.COURSES:
        course, created = ensure_course(spec, update=update)
        new_lessons = ensure_lessons(course, spec, update=update)
        log(f"{course.title}: {'yaratildi' if created else 'mavjud'}, {new_lessons} ta yangi dars")
        if spec["slug"] == "general-english-a2":
            lesson = course.lessons.get(number=9)
            stats = apply_lesson_content(lesson, lesson9.LESSON, update=update)
            log(f"  9-dars (qo‘lda yozilgan): {stats}")
        path = fixture_path(spec["slug"])
        if path.exists():
            log(f"  {path.name}: {load_fixture(course, path, update=update)}")
