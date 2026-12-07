import copy
import io
import json
import shutil
import tempfile
from types import SimpleNamespace
from unittest import mock

from django.core.management import call_command
from django.test import TestCase, override_settings

from learning import validators
from learning.models import Course, Lesson, Question, Task
from learning.seed import catalog, lesson9, loader
from learning.services import content_gen
from learning.tests.helpers import client_for, make_user

MEDIA = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=MEDIA)
class SeedTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(MEDIA, ignore_errors=True)

    def test_seed_is_idempotent_and_keeps_user_data(self):
        call_command("seed_learning", stdout=io.StringIO())
        a2 = Course.objects.get(slug="general-english-a2")
        self.assertEqual(Course.objects.count(), 5)
        self.assertEqual(a2.lessons.count(), 24)
        for spec in catalog.COURSES:
            self.assertEqual(Course.objects.get(slug=spec["slug"]).lessons.count(), len(spec["lessons"]))
        lesson = a2.lessons.get(number=9)
        self.assertEqual(lesson.youtube_id, "nvVdIJ0las0")
        self.assertTrue(lesson.thumbnail.name.startswith("lessons/"))
        self.assertTrue(a2.cover.name.startswith("courses/"))
        self.assertEqual([t.type for t in lesson.tasks.order_by("order")], ["fill_gaps", "multiple_choice", "lesson_review"])
        self.assertEqual([t.questions.count() for t in lesson.tasks.order_by("order")], [8, 10, 2])
        design_q = lesson.tasks.get(order=1).questions.get(order=3).content
        self.assertEqual((design_q["before"], design_q["after"], design_q["accepted_answers"]),
                         ("She ", " to school every morning.", ["goes"]))
        self.assertTrue(Course.objects.get(slug="everyday-english").is_featured)
        self.assertTrue(Course.objects.get(slug="ielts-foundation").is_highlight)
        counts = (Course.objects.count(), Lesson.objects.count(), Task.objects.count(), Question.objects.count())

        # admin tahriri va foydalanuvchi ma'lumoti qayta seed'dan keyin saqlanadi
        q = lesson.tasks.get(order=2).questions.get(order=1)
        edited = {**q.content, "explanation_uz": "Admin tahriri"}
        Question.objects.filter(pk=q.pk).update(content=edited)
        user = make_user()
        client = client_for(user)
        attempt = client.post(f"/api/v1/tasks/{lesson.tasks.get(order=2).id}/attempts")
        self.assertEqual(attempt.status_code, 403)  # 9-dars hali yopiq
        first = a2.lessons.get(number=1)
        self.assertEqual(client.get(f"/api/v1/lessons/{first.id}").status_code, 200)

        call_command("seed_learning", stdout=io.StringIO())
        self.assertEqual((Course.objects.count(), Lesson.objects.count(), Task.objects.count(), Question.objects.count()),
                         counts)
        self.assertEqual(Question.objects.get(pk=q.pk).content["explanation_uz"], "Admin tahriri")
        self.assertTrue(user.enrollments.exists())

    def test_seed_fixture_is_valid(self):
        path = loader.fixture_path("general-english-a2")
        if not path.exists():
            self.skipTest("a2_lessons.json hali yaratilmagan")
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data["course"], "general-english-a2")
        numbers = [lesson["number"] for lesson in data["lessons"]]
        self.assertNotIn(9, numbers)
        for lesson in data["lessons"]:
            validators.validate_notes(lesson["notes"])
            spec = catalog.lesson_spec("general-english-a2", lesson["number"])
            self.assertEqual([t["type"] for t in lesson["tasks"]], catalog.task_plan(spec[3]), lesson["number"])
            for task in lesson["tasks"]:
                self.assertEqual(len(task["questions"]), catalog.TASK_TEMPLATES[task["type"]]["questions"])
                for content in task["questions"]:
                    validators.validate_question_content(content, task_type=task["type"])

    @override_settings(STORAGES={"default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
                                 "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"}})
    def test_admin_pages_render(self):
        from django.contrib.auth import get_user_model

        call_command("seed_learning", stdout=io.StringIO())
        admin = get_user_model().objects.create_superuser("boss", "b@example.com", "secret123")
        self.client.force_login(admin)
        lesson = Lesson.objects.get(course__slug="general-english-a2", number=9)
        for url in ["/admin/learning/course/", f"/admin/learning/course/{lesson.course_id}/change/",
                    f"/admin/learning/lesson/{lesson.id}/change/", f"/admin/learning/task/{lesson.tasks.first().id}/change/",
                    "/admin/learning/dailyactivity/", "/admin/learning/taskattempt/", "/admin/learning/question/"]:
            self.assertEqual(self.client.get(url).status_code, 200, url)


class ValidatorTests(TestCase):
    def test_question_shapes(self):
        fg = copy.deepcopy(lesson9.FILL_GAPS[2])
        self.assertEqual(validators.validate_question_content(fg, "fill_gaps")["accepted_answers"], ["goes"])
        with self.assertRaises(ValueError):
            validators.validate_question_content(fg, "multiple_choice")
        with self.assertRaises(ValueError):
            validators.validate_question_content({**fg, "accepted_answers": []}, "fill_gaps")
        mc = copy.deepcopy(lesson9.MULTIPLE_CHOICE[0])
        validators.validate_question_content(mc, "lesson_review")
        for bad in ({**mc, "correct_index": 4}, {**mc, "options": ["a"]}, {**mc, "options": ["a", "A"]},
                    {**mc, "extra": 1}, {**mc, "correct_index": True}):
            with self.assertRaises(ValueError):
                validators.validate_question_content(bad, "multiple_choice")

    def test_model_clean(self):
        from django.core.exceptions import ValidationError

        lesson = Lesson(notes={"rules": [{"label": "x"}]})
        with self.assertRaises(ValidationError):
            lesson.clean()
        Lesson(notes=lesson9.NOTES).clean()


def fake_raw(plan, bad_first=False):
    raw = {
        "description_uz": "Hozir davom etayotgan harakatlarni o'rganasiz. Videodan so'ng uchta topshiriqni bajaring.",
        "review_tip_uz": "am / is / are + fe'l-ing. She is cooking now.",
        "notes": {"rules": [{"label": "He / She / It", "rule_uz": "is + fe'l-ing", "accent": "fe'l-ing",
                             "example_text": "She's reading.", "example_bold": ["reading"]}],
                  "example": {"text": "The kids are playing outside.", "token": "outside"}},
    }
    if "fill_gaps" in plan:
        raw["fill_gaps"] = [{
            "topic_tag": "Present Continuous", "before": f"Tom{i} ", "after": " (run) now.", "accepted_answers": ["is running"],
            "hint_uz": "ega “Tom” — he.", "correct_feedback_uz": "is + fe'l-ing.", "full_sentence": f"Tom{i} is running now.",
            "full_sentence_bold": ["is running"], "wrong_feedback_uz": "Qayta o'ylang.", "reveal_title_uz": "x",
            "reveal_explanation_uz": "run → running.",
        } for i in range(8)]
        if bad_first:
            raw["fill_gaps"][0]["full_sentence"] = "Something else entirely."
    for task_type, n in (("multiple_choice", 10), ("lesson_review", 2)):
        if task_type in plan:
            raw[task_type] = [{"topic_tag": "Present Continuous", "prompt": f"Q{i} ___ now.",
                               "options": ["is going", "goes", "go", "going"], "correct_index": 0,
                               "explanation_uz": "To'g'ri javob is going."} for i in range(n)]
    return raw


@override_settings(MEDIA_ROOT=MEDIA)
class ContentGenerationTests(TestCase):
    def setUp(self):
        call_command("seed_learning", stdout=io.StringIO())
        self.course = Course.objects.get(slug="general-english-a2")
        # seed fixture'dan kelgan kontentni olib tashlaymiz — generatsiya bo'sh darslarda sinovdan o'tadi
        Task.objects.filter(lesson__course=self.course, lesson__number__in=[5, 10]).delete()

    def test_convert_normalizes_uzbek_and_validates(self):
        plan = ["fill_gaps", "multiple_choice", "lesson_review"]
        data, errors = content_gen.convert(fake_raw(plan), plan)
        self.assertEqual(errors, [])
        self.assertEqual(data["description_uz"],
                         "Hozir davom etayotgan harakatlarni o‘rganasiz. Videodan so‘ng uchta topshiriqni bajaring.")
        self.assertEqual(data["notes"]["rules"][0]["rule_uz"], "is + fe’l-ing")
        self.assertEqual(data["notes"]["rules"][0]["example"]["text"], "She’s reading.")
        self.assertEqual(data["notes"]["examples"][0]["tokens"][0]["text"], "outside")
        fg = data["tasks"][0]["questions"][0]
        self.assertEqual(fg["reveal_title_uz"], "To‘g‘ri javob: is running")
        self.assertEqual([len(t["questions"]) for t in data["tasks"]], [8, 10, 2])

    def test_convert_reports_errors(self):
        plan = ["fill_gaps", "multiple_choice"]
        raw = fake_raw(plan, bad_first=True)
        raw["multiple_choice"] = raw["multiple_choice"][:9]
        raw["review_tip_uz"] = "Fiil değil"
        _, errors = content_gen.convert(raw, plan)
        joined = " | ".join(errors)
        self.assertIn("full_sentence", joined)
        self.assertIn("exactly 10", joined)
        self.assertIn("Turkish", joined)

    def test_command_generates_with_mocked_claude(self):
        calls = []

        def fake_call(system, prompt, schema, model, effort):
            calls.append((model, effort, prompt))
            plan = [k for k in ("fill_gaps", "multiple_choice", "lesson_review") if k in schema["properties"]]
            usage = SimpleNamespace(input_tokens=1000, output_tokens=2000)
            return fake_raw(plan, bad_first=len(calls) == 1), usage

        with mock.patch.object(content_gen, "call_claude", side_effect=fake_call):
            call_command("generate_lesson_content", course=self.course.slug, lesson=[10], workers=1,
                         stdout=io.StringIO(), stderr=io.StringIO())
        self.assertEqual(len(calls), 2)  # birinchi javob rad etildi, xato sababi bilan qayta so'raldi
        self.assertIn("rejected", calls[1][2])
        self.assertEqual(calls[0][:2], ("claude-haiku-5-5", "medium"))
        lesson = self.course.lessons.get(number=10)
        self.assertEqual([t.questions.count() for t in lesson.tasks.order_by("order")], [8, 10, 2])
        self.assertTrue(lesson.notes["rules"])
        from speaking.models import CostLog

        self.assertEqual(CostLog.objects.filter(purpose="lesson_content").count(), 2)

        # 2 topshiriqli dars (dizayn: 5-dars) va kontenti bor dars o'tkazib yuboriladi
        with mock.patch.object(content_gen, "call_claude", side_effect=fake_call):
            call_command("generate_lesson_content", course=self.course.slug, lesson=[5, 10], workers=1,
                         stdout=io.StringIO(), stderr=io.StringIO())
        lesson5 = self.course.lessons.get(number=5)
        self.assertEqual([t.type for t in lesson5.tasks.order_by("order")], ["fill_gaps", "multiple_choice"])
        self.assertEqual(len(calls), 3)

    def test_export_roundtrip(self):
        out = tempfile.mktemp(suffix=".json")
        call_command("export_lesson_content", course=self.course.slug, out=out, stdout=io.StringIO())
        data = json.loads(open(out, encoding="utf-8").read())
        self.assertEqual(data["course"], self.course.slug)
        self.assertNotIn(9, [lesson["number"] for lesson in data["lessons"]])
