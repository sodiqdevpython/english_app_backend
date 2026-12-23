"""Topshiriq urinishlari: javobni serverda tekshirish, yordam, javobni ko'rsatish, yakunlash va dars natijasi."""
import re

from django.db import transaction
from django.utils import timezone

from learning import errors, validators
from learning.models import LessonProgress, QuestionAnswer, Task, TaskAttempt
from learning.services import progress
from learning.services.activity import record_activity

MAX_TASK_SECONDS = 15 * 60  # DECISIONS: start→complete, 15 daqiqa bilan cheklanadi

_APOSTROPHES = re.compile(r"[‘’ʼʻ`´′]")
_QUOTES = re.compile(r"[“”„\"]")


def normalize_answer(text):
    """Trim, kichik harf, egri apostroflarni ' ga, bo'shliqlarni bittaga, oxirgi tinish belgilarini olib tashlash."""
    text = _APOSTROPHES.sub("'", text or "")
    text = _QUOTES.sub("", text)
    text = re.sub(r"\s+", " ", text).strip().lower()
    return text.rstrip(".!?,;:").strip()


def matches(answer, accepted_answers):
    given = normalize_answer(answer)
    return bool(given) and any(given == normalize_answer(a) for a in accepted_answers)


def pass_percent(task):
    return task.pass_percent


def is_passed(task, correct, total):
    if total == 0:
        return True
    return correct * 100 >= task.pass_percent * total


def _progress(attempt):
    answers = list(attempt.answers.all())
    return {
        "answered": sum(1 for a in answers if a.attempts > 0 or a.revealed),
        "correct": sum(1 for a in answers if a.correct),
        "total": attempt.task.questions.count(),
    }


def _check_open(attempt):
    if attempt.is_finished:
        raise errors.AttemptFinished()


def _get_question(attempt, question_id):
    try:
        return attempt.task.questions.get(pk=int(question_id))
    except (ValueError, TypeError, attempt.task.questions.model.DoesNotExist):
        raise errors.InvalidQuestion()


def _fill_gap_payload(qa, question, is_right):
    c = question.content
    payload = {
        "question_id": question.id,
        "kind": validators.FILL_GAP,
        "correct": is_right,
        "counts_as_correct": qa.correct,
        "assisted": qa.assisted,
        "hint_used": qa.hint_used,
        "revealed": qa.revealed,
        "attempts": qa.attempts,
        "user_answer": qa.answer,
    }
    if is_right:
        payload.update({
            "feedback_uz": c["correct_feedback_uz"],
            "full_sentence": c["full_sentence"],
            "full_sentence_bold": c.get("full_sentence_bold", []),
        })
    else:
        payload["feedback_uz"] = c["wrong_feedback_uz"]
    return payload


def _mc_payload(qa, question):
    c = question.content
    return {
        "question_id": question.id,
        "kind": validators.MULTIPLE_CHOICE,
        "correct": qa.correct,
        "counts_as_correct": qa.correct,
        "assisted": False,
        "hint_used": False,
        "revealed": False,
        "attempts": qa.attempts,
        "selected_index": qa.selected_index,
        "correct_index": c["correct_index"],
        "correct_answer": c["options"][c["correct_index"]],
        "feedback_uz": c["explanation_uz"],
        "explanation_uz": c["explanation_uz"],
    }


@transaction.atomic
def answer(attempt, question_id, *, answer_text=None, option_index=None, hint_used=False):
    attempt = TaskAttempt.objects.select_for_update().select_related("task").get(pk=attempt.pk)
    _check_open(attempt)
    question = _get_question(attempt, question_id)
    qa, _ = QuestionAnswer.objects.get_or_create(attempt=attempt, question=question)
    kind = validators.KIND_FOR_TASK[attempt.task.type]

    if kind == validators.FILL_GAP:
        if answer_text is None or not str(answer_text).strip():
            from rest_framework.exceptions import ValidationError

            raise ValidationError({"answer": ["Javobni yozing."]})
        if qa.correct:  # allaqachon to'g'ri javob berilgan — qayta yuborish natijani o'zgartirmaydi
            payload = _fill_gap_payload(qa, question, True)
        else:
            is_right = matches(answer_text, question.content["accepted_answers"])
            qa.attempts += 1
            qa.answer = str(answer_text).strip()[:200]
            qa.hint_used = qa.hint_used or bool(hint_used)
            qa.answered_at = timezone.now()
            if is_right and not qa.revealed:
                qa.correct = True
                qa.assisted = qa.hint_used
            qa.save()
            payload = _fill_gap_payload(qa, question, is_right)
    else:
        options = question.content["options"]
        if option_index is None or not isinstance(option_index, int) or not 0 <= option_index < len(options):
            from rest_framework.exceptions import ValidationError

            from speaking.lang import tr

            last = len(options) - 1
            raise ValidationError({"option_index": [tr(f"0 dan {last} gacha bo'lgan variant raqamini yuboring.",
                                                       f"Send an option number from 0 to {last}.")]})
        if qa.attempts == 0:  # testda har bir savolga bitta javob; takroriy so'rov oldingi natijani qaytaradi
            qa.attempts = 1
            qa.selected_index = option_index
            qa.answer = options[option_index][:200]
            qa.correct = option_index == question.content["correct_index"]
            qa.answered_at = timezone.now()
            qa.save()
        payload = _mc_payload(qa, question)
    payload["progress"] = _progress(attempt)
    return payload


@transaction.atomic
def reveal(attempt, question_id):
    attempt = TaskAttempt.objects.select_for_update().select_related("task").get(pk=attempt.pk)
    _check_open(attempt)
    question = _get_question(attempt, question_id)
    if validators.KIND_FOR_TASK[attempt.task.type] != validators.FILL_GAP:
        raise errors.RevealNotAllowed()
    qa, _ = QuestionAnswer.objects.get_or_create(attempt=attempt, question=question)
    if qa.correct:
        raise errors.AlreadyAnswered()
    requeued = not qa.requeued  # faqat bir marta oxiriga qayta qo'yiladi
    qa.revealed = True
    qa.correct = False
    qa.assisted = False
    qa.requeued = True
    qa.answered_at = timezone.now()
    qa.save()
    c = question.content
    return {
        "question_id": question.id,
        "correct_answer": c["accepted_answers"][0],
        "reveal_title_uz": c["reveal_title_uz"],
        "reveal_explanation_uz": c["reveal_explanation_uz"],
        "full_sentence": c["full_sentence"],
        "full_sentence_bold": c.get("full_sentence_bold", []),
        "requeued": requeued,
        "progress": _progress(attempt),
    }


def complete(attempt):
    with transaction.atomic():
        attempt = TaskAttempt.objects.select_for_update().select_related("task__lesson__course").get(pk=attempt.pk)
        first_time = not attempt.is_finished
        if first_time:
            task = attempt.task
            total = task.questions.count()
            correct = attempt.answers.filter(correct=True).count()
            now = timezone.now()
            attempt.total = total
            attempt.correct = correct
            attempt.passed = is_passed(task, correct, total)
            attempt.finished_at = now
            attempt.duration_sec = int(min(max((now - attempt.started_at).total_seconds(), 0), MAX_TASK_SECONDS))
            attempt.save(update_fields=["total", "correct", "passed", "finished_at", "duration_sec"])
    task = attempt.task
    lesson = task.lesson
    if first_time and attempt.duration_sec:
        record_activity(attempt.user, "task", seconds=attempt.duration_sec)
    lesson_done, just_completed = progress.complete_lesson_if_ready(attempt.user, lesson)
    state = progress.course_state(attempt.user, lesson.course)
    statuses = progress.task_statuses(attempt.user, lesson)
    required = [t for t in lesson.tasks.all() if t.required]
    next_lesson = state.next_after(lesson)
    return {
        "attempt_id": attempt.id,
        "task_id": task.id,
        "task_type": task.type,
        "passed": bool(attempt.passed),
        "correct": attempt.correct,
        "total": attempt.total,
        "percent": round(attempt.correct / attempt.total * 100) if attempt.total else 100,
        "pass_percent": task.pass_percent,
        "assisted": attempt.answers.filter(assisted=True).count(),
        "duration_sec": attempt.duration_sec,
        "lesson": {
            "id": lesson.id,
            "tasks_done": sum(1 for t in required if statuses.get(t.id) == "passed"),
            "tasks_total": len(required),
            "completed": lesson_done,
            "just_completed": just_completed,
            "unlocked_next": bool(lesson_done and next_lesson),
            "next_lesson_id": next_lesson.id if next_lesson else None,
        },
        "course_progress": {"completed": state.completed, "total": state.total, "percent": state.percent},
    }


def _result_attempt(user, task):
    """Natija uchun urinish: oxirgi o'tgan urinish, bo'lmasa oxirgi yakunlangani."""
    finished = TaskAttempt.objects.filter(user=user, task=task, finished_at__isnull=False)
    return finished.filter(passed=True).order_by("-finished_at").first() or finished.order_by("-finished_at").first()


def lesson_result(user, lesson, request=None, serialize_next=None):
    tasks = progress.lesson_tasks(lesson)
    correct = total = 0
    review = None
    mistakes = []
    tasks_out = []
    for task in tasks:
        attempt = _result_attempt(user, task)
        status = "pending"
        if attempt is not None:
            status = "passed" if attempt.passed else "failed"
            correct += attempt.correct
            total += attempt.total
            answers = {a.question_id: a for a in attempt.answers.all()}
            for number, question in enumerate(task.questions.order_by("order", "id"), start=1):
                qa = answers.get(question.id)
                if qa is not None and qa.correct:
                    continue
                c = question.content
                if validators.detect_kind(c) == validators.FILL_GAP:
                    correct_answer = c["accepted_answers"][0]
                else:
                    correct_answer = c["options"][c["correct_index"]]
                mistakes.append({
                    "task_id": task.id,
                    "task_title": task.title,
                    "question_id": question.id,
                    "question_number": number,
                    "prompt": validators.question_prompt(c),
                    "user_answer": (qa.answer or None) if qa else None,
                    "revealed": bool(qa and qa.revealed),
                    "correct_answer": correct_answer,
                })
            if task.type == Task.Type.LESSON_REVIEW:
                review = {"correct": attempt.correct, "total": attempt.total, "passed": bool(attempt.passed)}
        tasks_out.append({"id": task.id, "type": task.type, "title": task.title, "status": status,
                          "correct": attempt.correct if attempt else 0, "total": attempt.total if attempt else task._question_count})

    required = [t for t in tasks if t.required]
    passed = all(t["status"] == "passed" for t, task in zip(tasks_out, tasks) if task.required) if required else (
        LessonProgress.objects.filter(user=user, lesson=lesson, status=LessonProgress.Status.DONE).exists())
    lp = LessonProgress.objects.filter(user=user, lesson=lesson).first()
    video_sec = lp.video_watched_sec if lp else 0
    task_sec = sum(TaskAttempt.objects.filter(user=user, task__lesson=lesson).values_list("duration_sec", flat=True))
    state = progress.course_state(user, lesson.course)
    next_lesson = state.next_after(lesson)
    return {
        "lesson_id": lesson.id,
        "lesson_number": lesson.number,
        "lesson_title": lesson.title,
        "course": {"id": lesson.course_id, "title": lesson.course.title},
        "passed": passed,
        "accuracy_percent": round(correct / total * 100) if total else 0,
        "correct": correct,
        "total": total,
        "time_minutes": round((video_sec + task_sec) / 60),
        "review": review,
        "review_tip_uz": lesson.review_tip_uz,
        "tasks": tasks_out,
        "course_progress": {"completed": state.completed, "total": state.total, "percent": state.percent},
        "mistakes": mistakes,
        "next_lesson": serialize_next(next_lesson, state) if (next_lesson and serialize_next) else None,
    }
