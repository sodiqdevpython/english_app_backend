from django.test import TestCase

from learning.models import Category, DailyActivity, Enrollment, LessonProgress, Task
from learning.tests.helpers import client_for, make_course, make_user


def solve_task(client, task, *, wrong=0, hint=False, reveal=0):
    """Topshiriqni bajaradi: birinchi `wrong` ta savolga xato, `reveal` ta savolga «javobni ko'rsatish»."""
    attempt_id = client.post(f"/api/v1/tasks/{task.id}/attempts").json()["attempt_id"]
    for i, q in enumerate(task.questions.order_by("order")):
        c = q.content
        if "options" in c:
            index = c["correct_index"] if i >= wrong else (c["correct_index"] + 1) % len(c["options"])
            client.post(f"/api/v1/attempts/{attempt_id}/answers", {"question_id": q.id, "option_index": index}, format="json")
        elif i < reveal:
            client.post(f"/api/v1/attempts/{attempt_id}/reveal", {"question_id": q.id}, format="json")
        else:
            answer = c["accepted_answers"][0] if i >= wrong else "zzz"
            client.post(f"/api/v1/attempts/{attempt_id}/answers",
                        {"question_id": q.id, "answer": answer, "hint_used": hint}, format="json")
    return client.post(f"/api/v1/attempts/{attempt_id}/complete").json()


class CatalogTests(TestCase):
    def setUp(self):
        self.user = make_user()
        self.client = client_for(self.user)
        self.a2 = make_course("a2")
        self.grammar = make_course("grammar", title="English Grammar", lessons=2, with_tasks=False)
        cat = Category.objects.create(slug="grammar", name="Grammar", order=2)
        listening = Category.objects.create(slug="listening", name="Listening", order=4)
        self.grammar.categories.set([cat])
        self.ielts = make_course("ielts", title="IELTS Foundation", lessons=1, with_tasks=False)
        self.ielts.is_highlight = True
        self.ielts.badge_uz = "B1 · imtihonga tayyorgarlik"
        self.ielts.save()
        self.ielts.categories.add(listening)
        self.hidden = make_course("hidden", title="Hidden", lessons=1, with_tasks=False)
        self.hidden.is_published = False
        self.hidden.save()

    def test_categories(self):
        names = [c["name"] for c in self.client.get("/api/v1/categories").json()]
        self.assertEqual(names, ["General English", "Grammar", "Listening"])

    def test_filter_and_search(self):
        data = self.client.get("/api/v1/courses?q=gram").json()
        self.assertEqual(data["total"], 1)
        self.assertEqual(data["items"][0]["title"], "English Grammar")
        self.assertEqual(self.client.get("/api/v1/courses?category=listening").json()["items"][0]["id"], self.ielts.id)
        by_id = self.client.get(f"/api/v1/courses?category={Category.objects.get(slug='general-english').id}").json()
        self.assertEqual({c["slug"] for c in by_id["items"]}, {"a2", "ielts"})  # make_course hammasiga general-english qo'shadi
        self.assertEqual(self.client.get("/api/v1/courses?q=nothing").json(), {"total": 0, "items": []})
        self.assertEqual(self.client.get("/api/v1/courses").json()["total"], 3)  # e'lon qilinmagan ko'rinmaydi

    def test_catalog_editorial(self):
        lesson = self.a2.lessons.get(number=1)
        self.client.get(f"/api/v1/lessons/{lesson.id}")
        data = self.client.get("/api/v1/courses/catalog").json()
        self.assertEqual(data["resume"]["course_id"], self.a2.id)
        self.assertEqual(data["resume"]["lesson_number"], 1)
        self.assertEqual((data["resume"]["completed"], data["resume"]["total"]), (0, 3))
        self.assertEqual(data["highlight"]["badge_uz"], "B1 · imtihonga tayyorgarlik")
        self.assertIsNone(data["featured"])
        card = data["all"][0]
        self.assertEqual(card["lessons_count"], 3)
        self.assertEqual(card["user"]["status"], "in_progress")
        self.assertEqual(data["all"][1]["user"]["status"], "not_started")

    def test_course_detail_and_enroll(self):
        resp = self.client.get(f"/api/v1/courses/{self.a2.id}")
        self.assertEqual(resp.status_code, 200)
        lessons = resp.json()["lessons"]
        self.assertEqual([l["status"] for l in lessons], ["current", "locked", "locked"])
        self.assertEqual(lessons[0]["tasks_count"], 3)
        enroll = self.client.post(f"/api/v1/courses/{self.a2.id}/enroll")
        self.assertEqual(enroll.status_code, 201)
        self.assertEqual(enroll.json()["enrollment"]["status"], "in_progress")
        self.assertEqual(self.client.post(f"/api/v1/courses/{self.a2.id}/enroll").status_code, 200)
        self.assertEqual(self.client.get(f"/api/v1/courses/{self.hidden.id}").status_code, 404)


class LessonFlowTests(TestCase):
    def setUp(self):
        self.user = make_user()
        self.client = client_for(self.user)
        self.course = make_course("a2")
        self.l1, self.l2, self.l3 = self.course.lessons.order_by("number")

    def test_locked_lesson(self):
        resp = self.client.get(f"/api/v1/lessons/{self.l2.id}")
        self.assertEqual(resp.status_code, 403)
        self.assertEqual(resp.json()["code"], "lesson_locked")
        task = self.l2.tasks.first()
        self.assertEqual(self.client.get(f"/api/v1/tasks/{task.id}").json()["code"], "lesson_locked")
        self.assertEqual(self.client.post(f"/api/v1/tasks/{task.id}/attempts").status_code, 403)

    def test_lesson_detail(self):
        data = self.client.get(f"/api/v1/lessons/{self.l1.id}").json()
        self.assertEqual(data["video"]["provider"], "youtube")
        self.assertEqual(data["video"]["video_id"], "abcdefghijk")
        self.assertEqual([t["status"] for t in data["tasks"]], ["pending", "pending", "pending"])
        self.assertEqual([t["question_count"] for t in data["tasks"]], [4, 10, 2])
        self.assertEqual((data["tasks_done"], data["tasks_total"], data["next_lesson_unlocked"]), (0, 3, False))
        self.assertEqual(data["next_lesson"]["status"], "locked")
        self.assertTrue(Enrollment.objects.filter(user=self.user, course=self.course).exists())

    def test_task_payload_has_no_answers(self):
        fg = self.l1.tasks.get(type="fill_gaps")
        data = self.client.get(f"/api/v1/tasks/{fg.id}").json()
        q = data["questions"][0]
        self.assertEqual(set(q), {"id", "number", "kind", "topic_tag", "before", "after", "hint_uz"})
        self.assertTrue(data["allows_reveal"])
        mct = self.l1.tasks.get(type="multiple_choice")
        q = self.client.get(f"/api/v1/tasks/{mct.id}").json()["questions"][0]
        self.assertEqual(set(q), {"id", "number", "kind", "topic_tag", "prompt", "options"})

    def test_full_unlock_flow_and_activity(self):
        tasks = list(self.l1.tasks.order_by("order"))
        result = solve_task(self.client, tasks[0])
        self.assertTrue(result["passed"])
        self.assertEqual(result["lesson"]["tasks_done"], 1)
        self.assertFalse(result["lesson"]["unlocked_next"])
        solve_task(self.client, tasks[1], wrong=3)  # 7/10 = 70% → o'tdi
        result = solve_task(self.client, tasks[2])
        self.assertTrue(result["passed"])
        self.assertTrue(result["lesson"]["completed"])
        self.assertTrue(result["lesson"]["just_completed"])
        self.assertTrue(result["lesson"]["unlocked_next"])
        self.assertEqual(result["lesson"]["next_lesson_id"], self.l2.id)
        self.assertEqual(result["course_progress"], {"completed": 1, "total": 3, "percent": 33})
        self.assertEqual(self.client.get(f"/api/v1/lessons/{self.l2.id}").status_code, 200)
        self.assertEqual(self.client.get(f"/api/v1/lessons/{self.l3.id}").status_code, 403)
        detail = self.client.get(f"/api/v1/courses/{self.course.id}").json()
        self.assertEqual([l["status"] for l in detail["lessons"]], ["done", "current", "locked"])
        self.assertEqual(LessonProgress.objects.get(user=self.user, lesson=self.l1).status, "done")
        self.assertEqual(DailyActivity.objects.get(user=self.user).lessons_completed, 1)
        enrollment = Enrollment.objects.get(user=self.user, course=self.course)
        self.assertEqual((enrollment.completed_lessons, enrollment.current_lesson_id), (1, self.l2.id))
        # qayta o'tish darsni ikki marta hisoblamaydi
        again = solve_task(self.client, tasks[2])
        self.assertFalse(again["lesson"]["just_completed"])
        self.assertEqual(DailyActivity.objects.get(user=self.user).lessons_completed, 1)

    def test_pass_rules(self):
        tasks = {t.type: t for t in self.l1.tasks.all()}
        self.assertFalse(solve_task(self.client, tasks["multiple_choice"], wrong=4)["passed"])  # 6/10
        self.assertTrue(solve_task(self.client, tasks["multiple_choice"], wrong=3)["passed"])   # 7/10
        self.assertFalse(solve_task(self.client, tasks["lesson_review"], wrong=1)["passed"])    # 1/2 < 100%
        self.assertTrue(solve_task(self.client, tasks["fill_gaps"], hint=True)["passed"])        # yordam bilan ham o'tadi
        revealed = solve_task(self.client, tasks["fill_gaps"], reveal=2)                          # 2/4 = 50%
        self.assertFalse(revealed["passed"])
        self.assertEqual(revealed["correct"], 2)
        statuses = {t["type"]: t["status"] for t in self.client.get(f"/api/v1/lessons/{self.l1.id}").json()["tasks"]}
        self.assertEqual(statuses, {"fill_gaps": "passed", "multiple_choice": "passed", "lesson_review": "failed"})

    def test_lesson_without_tasks_completed_by_progress(self):
        bare = make_course("bare", lessons=2, with_tasks=False, title="Bare")
        first = bare.lessons.get(number=1)
        resp = self.client.patch(f"/api/v1/lessons/{first.id}/progress", {"video_watched_sec": 9999, "completed": True},
                                 format="json")
        self.assertEqual(resp.json(), {"ok": True, "video_watched_sec": 600, "completed": True})
        resp = self.client.patch(f"/api/v1/lessons/{self.l1.id}/progress", {"completed": True}, format="json")
        self.assertEqual(resp.json()["code"], "tasks_required")
        ok = self.client.patch(f"/api/v1/lessons/{self.l1.id}/progress", {"video_watched_sec": 120}, format="json")
        self.assertEqual(ok.json()["video_watched_sec"], 120)
        lower = self.client.patch(f"/api/v1/lessons/{self.l1.id}/progress", {"video_watched_sec": 60}, format="json")
        self.assertEqual(lower.json()["video_watched_sec"], 120)


class AttemptTests(TestCase):
    def setUp(self):
        self.user = make_user()
        self.client = client_for(self.user)
        self.course = make_course("a2")
        self.lesson = self.course.lessons.get(number=1)
        self.fg = self.lesson.tasks.get(type=Task.Type.FILL_GAPS)
        self.mc = self.lesson.tasks.get(type=Task.Type.MULTIPLE_CHOICE)
        self.q1 = self.fg.questions.get(order=1)  # She ___ to school. → goes

    def start(self, task):
        resp = self.client.post(f"/api/v1/tasks/{task.id}/attempts")
        self.assertEqual(resp.status_code, 201)
        return resp.json()["attempt_id"]

    def answer(self, attempt, question, **payload):
        return self.client.post(f"/api/v1/attempts/{attempt}/answers", {"question_id": question.id, **payload}, format="json")

    def test_fill_gap_matching_and_retry(self):
        attempt = self.start(self.fg)
        wrong = self.answer(attempt, self.q1, answer="go").json()
        self.assertFalse(wrong["correct"])
        self.assertEqual(wrong["feedback_uz"], "Qayta o‘ylang.")
        self.assertNotIn("full_sentence", wrong)
        right = self.answer(attempt, self.q1, answer="  GOES. ").json()
        self.assertTrue(right["correct"])
        self.assertTrue(right["counts_as_correct"])
        self.assertFalse(right["assisted"])
        self.assertEqual(right["attempts"], 2)
        self.assertEqual(right["full_sentence"], "She goes to school.")
        self.assertEqual(right["progress"], {"answered": 1, "correct": 1, "total": 4})
        q4 = self.fg.questions.get(order=4)  # don't like
        self.assertTrue(self.answer(attempt, q4, answer="Don’t  like").json()["correct"])

    def test_hint_marks_assisted(self):
        attempt = self.start(self.fg)
        data = self.answer(attempt, self.q1, answer="goes", hint_used=True).json()
        self.assertTrue(data["correct"] and data["assisted"])

    def test_reveal_requeues_once_and_counts_wrong(self):
        attempt = self.start(self.fg)
        self.answer(attempt, self.q1, answer="go")
        data = self.client.post(f"/api/v1/attempts/{attempt}/reveal", {"question_id": self.q1.id}, format="json").json()
        self.assertEqual(data["correct_answer"], "goes")
        self.assertEqual(data["reveal_title_uz"], "To‘g‘ri javob: goes")
        self.assertTrue(data["requeued"])
        later = self.answer(attempt, self.q1, answer="goes").json()  # qayta berilgan savol
        self.assertTrue(later["correct"])
        self.assertFalse(later["counts_as_correct"])
        again = self.client.post(f"/api/v1/attempts/{attempt}/reveal", {"question_id": self.q1.id}, format="json").json()
        self.assertFalse(again["requeued"])
        result = self.client.post(f"/api/v1/attempts/{attempt}/complete").json()
        self.assertEqual((result["correct"], result["total"]), (0, 4))

    def test_reveal_errors(self):
        attempt = self.start(self.fg)
        self.answer(attempt, self.q1, answer="goes")
        resp = self.client.post(f"/api/v1/attempts/{attempt}/reveal", {"question_id": self.q1.id}, format="json")
        self.assertEqual((resp.status_code, resp.json()["code"]), (409, "already_answered"))
        mc_attempt = self.start(self.mc)
        resp = self.client.post(f"/api/v1/attempts/{mc_attempt}/reveal",
                                {"question_id": self.mc.questions.first().id}, format="json")
        self.assertEqual(resp.json()["code"], "reveal_not_allowed")

    def test_multiple_choice_single_answer(self):
        attempt = self.start(self.mc)
        q = self.mc.questions.get(order=1)  # correct_index 1
        first = self.answer(attempt, q, option_index=0).json()
        self.assertFalse(first["correct"])
        self.assertEqual((first["correct_index"], first["correct_answer"]), (1, "b"))
        self.assertEqual(first["explanation_uz"], "Izoh.")
        second = self.answer(attempt, q, option_index=1).json()  # takroriy so'rov natijani o'zgartirmaydi
        self.assertFalse(second["correct"])
        self.assertEqual(self.answer(attempt, q, option_index=9).status_code, 400)
        self.assertEqual(self.answer(attempt, q, answer="b").status_code, 400)

    def test_validation_and_ownership(self):
        attempt = self.start(self.fg)
        other_q = self.mc.questions.first()
        self.assertEqual(self.answer(attempt, other_q, answer="x").json()["code"], "invalid_question")
        self.assertEqual(self.answer(attempt, self.q1, answer="   ").status_code, 400)
        stranger = client_for(make_user("stranger"))
        resp = stranger.post(f"/api/v1/attempts/{attempt}/answers", {"question_id": self.q1.id, "answer": "goes"}, format="json")
        self.assertEqual(resp.status_code, 404)
        self.client.post(f"/api/v1/attempts/{attempt}/complete")
        resp = self.answer(attempt, self.q1, answer="goes")
        self.assertEqual((resp.status_code, resp.json()["code"]), (409, "attempt_finished"))
        again = self.client.post(f"/api/v1/attempts/{attempt}/complete")  # idempotent
        self.assertEqual(again.status_code, 200)

    def test_task_time_recorded_as_activity(self):
        attempt = self.start(self.fg)
        from learning.models import TaskAttempt
        from django.utils import timezone
        from datetime import timedelta

        TaskAttempt.objects.filter(pk=attempt).update(started_at=timezone.now() - timedelta(hours=1))
        result = self.client.post(f"/api/v1/attempts/{attempt}/complete").json()
        self.assertEqual(result["duration_sec"], 900)  # 15 daqiqa bilan cheklangan
        self.assertEqual(DailyActivity.objects.get(user=self.user).task_seconds, 900)


class ResultTests(TestCase):
    def setUp(self):
        self.user = make_user()
        self.client = client_for(self.user)
        self.course = make_course("a2")
        self.lesson = self.course.lessons.get(number=1)

    def test_result_pass_with_mistakes(self):
        tasks = {t.type: t for t in self.lesson.tasks.all()}
        solve_task(self.client, tasks["fill_gaps"])
        solve_task(self.client, tasks["multiple_choice"], wrong=1)
        solve_task(self.client, tasks["lesson_review"])
        self.client.patch(f"/api/v1/lessons/{self.lesson.id}/progress", {"video_watched_sec": 540}, format="json")
        data = self.client.get(f"/api/v1/lessons/{self.lesson.id}/result").json()
        self.assertTrue(data["passed"])
        self.assertEqual((data["correct"], data["total"], data["accuracy_percent"]), (15, 16, 94))
        self.assertEqual(data["review"], {"correct": 2, "total": 2, "passed": True})
        self.assertEqual(data["time_minutes"], 9)
        self.assertEqual(len(data["mistakes"]), 1)
        mistake = data["mistakes"][0]
        self.assertEqual((mistake["task_title"], mistake["question_number"], mistake["prompt"]),
                         ("Multiple Choice", 1, "Q1 ___?"))
        self.assertEqual((mistake["user_answer"], mistake["correct_answer"]), ("c", "b"))
        self.assertEqual(data["course_progress"], {"completed": 1, "total": 3, "percent": 33})
        self.assertTrue(data["next_lesson"]["unlocked"])
        self.assertEqual(data["next_lesson"]["number"], 2)

    def test_result_fail(self):
        tasks = {t.type: t for t in self.lesson.tasks.all()}
        solve_task(self.client, tasks["fill_gaps"], wrong=1)
        solve_task(self.client, tasks["multiple_choice"])
        solve_task(self.client, tasks["lesson_review"], wrong=1)
        data = self.client.get(f"/api/v1/lessons/{self.lesson.id}/result").json()
        self.assertFalse(data["passed"])
        self.assertEqual(data["review"], {"correct": 1, "total": 2, "passed": False})
        self.assertFalse(data["next_lesson"]["unlocked"])
        self.assertEqual({m["prompt"] for m in data["mistakes"]}, {"She ___ to school.", "He ___ coffee."})
        fg_mistake = next(m for m in data["mistakes"] if m["task_title"] == "Fill in the Gaps")
        self.assertEqual((fg_mistake["user_answer"], fg_mistake["correct_answer"]), ("zzz", "goes"))
