from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

from learning.models import Category, Course, Lesson, Question, Task


def fill_gap(before, answer, after, **extra):
    data = {
        "topic_tag": "Present Simple", "before": before, "after": after, "accepted_answers": [answer],
        "match": "case_insensitive_trim", "hint_uz": "yordam", "correct_feedback_uz": "To‘g‘ri qoida.",
        "full_sentence": f"{before}{answer}{after}", "full_sentence_bold": [answer], "wrong_feedback_uz": "Qayta o‘ylang.",
        "reveal_title_uz": f"To‘g‘ri javob: {answer}", "reveal_explanation_uz": "Tushuntirish.",
    }
    data.update(extra)
    return data


def mc(prompt, options, correct_index):
    return {"prompt": prompt, "options": options, "correct_index": correct_index, "explanation_uz": "Izoh."}


def make_user(username="aziz", first_name="Aziz"):
    return get_user_model().objects.create_user(username, password="secret123", first_name=first_name)


def client_for(user):
    client = APIClient()
    client.force_authenticate(user)
    return client


def make_course(slug="a2", lessons=3, featured=False, with_tasks=True, title="General English — A2"):
    category, _ = Category.objects.get_or_create(slug="general-english", defaults={"name": "General English", "order": 1})
    course = Course.objects.create(slug=slug, title=title, level_label="Elementary", cefr="A2",
                                   estimated_hours=6, is_featured=featured)
    course.categories.add(category)
    for n in range(1, lessons + 1):
        lesson = Lesson.objects.create(course=course, number=n, title=f"Lesson {n}", duration_minutes=10,
                                       youtube_id="abcdefghijk" if n == 1 else "", video_duration_sec=600)
        if with_tasks:
            fg = Task.objects.create(lesson=lesson, order=1, type="fill_gaps", title="Fill in the Gaps",
                                     subtitle_uz="Bo‘sh joyni to‘ldirish")
            for i, (b, a, af) in enumerate([("She ", "goes", " to school."), ("He ", "plays", " football."),
                                            ("It ", "rains", " a lot."), ("We ", "don't like", " tea.")], 1):
                Question.objects.create(task=fg, order=i, content=fill_gap(b, a, af))
            mct = Task.objects.create(lesson=lesson, order=2, type="multiple_choice", title="Multiple Choice", subtitle_uz="Test")
            for i in range(1, 11):
                Question.objects.create(task=mct, order=i, content=mc(f"Q{i} ___?", ["a", "b", "c", "d"], i % 4))
            rv = Task.objects.create(lesson=lesson, order=3, type="lesson_review", title="Lesson Review",
                                     subtitle_uz="Yakuniy takrorlash")
            Question.objects.create(task=rv, order=1, content=mc("He ___ coffee.", ["don’t drink", "doesn’t drink", "x", "y"], 1))
            Question.objects.create(task=rv, order=2, content=mc("___ he work?", ["Do", "Does", "Is", "Are"], 1))
    return course
