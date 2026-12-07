"""Kurs va dars progressi: ketma-ket ochilish, topshiriq holatlari, darsni yakunlash (DECISIONS.md: Courses)."""
from dataclasses import dataclass, field

from django.db import transaction
from django.db.models import Count
from django.utils import timezone

from learning.models import Course, Enrollment, Lesson, LessonProgress, Task, TaskAttempt
from learning.services.activity import record_activity


def published_courses():
    return Course.objects.filter(is_published=True).annotate(_lessons_count=Count("lessons", distinct=True))


@dataclass
class CourseState:
    course: Course
    lessons: list
    done_ids: set
    enrollment: Enrollment = None
    current: Lesson = None
    extra: dict = field(default_factory=dict)

    @property
    def total(self):
        return len(self.lessons)

    @property
    def completed(self):
        return len(self.done_ids)

    @property
    def percent(self):
        return round(self.completed / self.total * 100) if self.total else 0

    @property
    def status(self):
        if self.total and self.completed >= self.total:
            return Enrollment.Status.COMPLETED
        if self.enrollment is None:
            return Enrollment.Status.NOT_STARTED
        return self.enrollment.status

    def lesson_status(self, lesson):
        if lesson.id in self.done_ids:
            return "done"
        if self.current is not None and lesson.id == self.current.id:
            return "current"
        return "locked"

    def is_unlocked(self, lesson):
        return self.lesson_status(lesson) != "locked"

    def next_after(self, lesson):
        for candidate in self.lessons:
            if candidate.number > lesson.number:
                return candidate
        return None


def course_state(user, course, lessons=None, enrollment=None):
    if lessons is None:
        lessons = list(course.lessons.order_by("number").annotate(_tasks_count=Count("tasks")))
    done_ids = set(
        LessonProgress.objects.filter(user=user, lesson__course=course, status=LessonProgress.Status.DONE)
        .values_list("lesson_id", flat=True)
    )
    if enrollment is None:
        enrollment = Enrollment.objects.filter(user=user, course=course).first()
    current = next((lesson for lesson in lessons if lesson.id not in done_ids), None)
    return CourseState(course=course, lessons=lessons, done_ids=done_ids, enrollment=enrollment, current=current)


def course_states(user, courses):
    """Bir nechta kurs uchun (kartalar ro'yxati) — kam so'rov bilan."""
    courses = list(courses)
    course_ids = [c.id for c in courses]
    done = {}
    for course_id, lesson_id in LessonProgress.objects.filter(
        user=user, lesson__course_id__in=course_ids, status=LessonProgress.Status.DONE
    ).values_list("lesson__course_id", "lesson_id"):
        done.setdefault(course_id, set()).add(lesson_id)
    enrollments = {e.course_id: e for e in Enrollment.objects.filter(user=user, course_id__in=course_ids)}
    lessons_by_course = {}
    for lesson in Lesson.objects.filter(course_id__in=course_ids).order_by("number").annotate(_tasks_count=Count("tasks")):
        lessons_by_course.setdefault(lesson.course_id, []).append(lesson)
    states = {}
    for course in courses:
        lessons = lessons_by_course.get(course.id, [])
        done_ids = done.get(course.id, set())
        current = next((lesson for lesson in lessons if lesson.id not in done_ids), None)
        states[course.id] = CourseState(course=course, lessons=lessons, done_ids=done_ids,
                                        enrollment=enrollments.get(course.id), current=current)
    return states


def touch_enrollment(user, course):
    """Darsni ochish / «Boshlash»: yozilishni yaratadi va oxirgi ochilgan vaqtni yangilaydi."""
    now = timezone.now()
    enrollment, created = Enrollment.objects.get_or_create(
        user=user, course=course, defaults={"status": Enrollment.Status.IN_PROGRESS, "last_opened_at": now}
    )
    if not created:
        enrollment.last_opened_at = now
        if enrollment.status == Enrollment.Status.NOT_STARTED:
            enrollment.status = Enrollment.Status.IN_PROGRESS
        enrollment.save(update_fields=["last_opened_at", "status"])
    return enrollment, created


def sync_enrollment(user, course):
    state = course_state(user, course)
    enrollment, _ = Enrollment.objects.get_or_create(user=user, course=course)
    enrollment.completed_lessons = state.completed
    enrollment.current_lesson = state.current
    if state.total and state.completed >= state.total:
        enrollment.status = Enrollment.Status.COMPLETED
        enrollment.completed_at = enrollment.completed_at or timezone.now()
    elif enrollment.status != Enrollment.Status.IN_PROGRESS:
        enrollment.status = Enrollment.Status.IN_PROGRESS
    enrollment.save(update_fields=["completed_lessons", "current_lesson", "status", "completed_at"])
    state.enrollment = enrollment
    return state


def passed_task_ids(user, lesson):
    return set(
        TaskAttempt.objects.filter(user=user, task__lesson=lesson, passed=True).values_list("task_id", flat=True)
    )


def task_statuses(user, lesson, tasks=None):
    """{task_id: "passed" | "failed" | "pending"} — o'tgan urinish bo'lsa passed, aks holda oxirgi yakunlangani."""
    tasks = tasks if tasks is not None else list(lesson.tasks.all())
    passed = passed_task_ids(user, lesson)
    finished = set(
        TaskAttempt.objects.filter(user=user, task__lesson=lesson, finished_at__isnull=False)
        .values_list("task_id", flat=True)
    )
    result = {}
    for task in tasks:
        if task.id in passed:
            result[task.id] = "passed"
        elif task.id in finished:
            result[task.id] = "failed"
        else:
            result[task.id] = "pending"
    return result


def required_tasks_passed(user, lesson):
    required = set(lesson.tasks.filter(required=True).values_list("id", flat=True))
    return required.issubset(passed_task_ids(user, lesson)), len(required)


def mark_lesson_done(user, lesson):
    """Darsni yakunlangan deb belgilaydi. Birinchi marta bo'lsa True qaytaradi."""
    with transaction.atomic():
        progress, _ = LessonProgress.objects.select_for_update().get_or_create(user=user, lesson=lesson)
        if progress.status == LessonProgress.Status.DONE:
            return False
        progress.status = LessonProgress.Status.DONE
        progress.completed_at = timezone.now()
        progress.save(update_fields=["status", "completed_at"])
    sync_enrollment(user, lesson.course)
    record_activity(user, "lesson_completed", count=1)
    return True


def complete_lesson_if_ready(user, lesson):
    ready, _ = required_tasks_passed(user, lesson)
    just_completed = mark_lesson_done(user, lesson) if ready else False
    return ready, just_completed


def continue_lesson(user, fallback_to_featured=True):
    """Oxirgi ochilgan davom etayotgan kursning joriy darsi; bo'lmasa tavsiya etilgan kursning 1-darsi."""
    enrollments = (
        Enrollment.objects.filter(user=user, status=Enrollment.Status.IN_PROGRESS, course__is_published=True)
        .select_related("course").order_by("-last_opened_at")
    )
    for enrollment in enrollments:
        state = course_state(user, enrollment.course, enrollment=enrollment)
        if state.current is not None:
            return state
    if not fallback_to_featured:
        return None
    courses = published_courses()
    course = courses.filter(is_featured=True).order_by("order", "id").first() or courses.order_by("order", "id").first()
    if course is None:
        return None
    state = course_state(user, course)
    return state if state.current is not None else None


def lesson_tasks(lesson):
    return list(Task.objects.filter(lesson=lesson).annotate(_question_count=Count("questions")).order_by("order", "id"))
