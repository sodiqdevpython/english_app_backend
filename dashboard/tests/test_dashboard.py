import json
from datetime import timedelta
from unittest import mock

from django.contrib.admin.models import LogEntry
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.core.cache import cache
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.utils import timezone
from rest_framework.test import APIClient

from dashboard.models import UserPresence
from dashboard.resources import REGISTRY
from learning.models import DailyActivity, Enrollment, Lesson, Question, Task, TaskAttempt
from learning.tests.helpers import make_course, make_user, mc
from speaking.models import Conversation, CostLog, Report, Topic, Turn
from vocab.models import DictionaryEntry, Sense, UserWord

User = get_user_model()
API = "/api/v1/dashboard"


class Base(TestCase):
    def setUp(self):
        cache.clear()
        self.admin = User.objects.create_superuser("boss", password="secret123", first_name="Boss")
        self.user = make_user("aziz", "Aziz")
        self.api = APIClient()
        self.api.force_authenticate(self.admin)

    def as_staff(self, *perms):
        staff = User.objects.create_user("xodim", password="secret123", is_staff=True)
        staff.user_permissions.add(*Permission.objects.filter(codename__in=perms))
        client = APIClient()
        client.force_authenticate(staff)
        return staff, client


class AuthTests(Base):
    def test_login_only_for_staff(self):
        client = APIClient()
        self.assertEqual(client.post(f"{API}/login/", {"username": "boss", "password": "x"}, format="json").json()["code"],
                         "login_failed")
        r = client.post(f"{API}/login/", {"username": "aziz", "password": "secret123"}, format="json")
        self.assertEqual((r.status_code, r.json()["code"]), (403, "not_staff"))
        r = client.post(f"{API}/login/", {"username": "boss", "password": "secret123"}, format="json")
        self.assertEqual(r.status_code, 200)
        client.credentials(HTTP_AUTHORIZATION=f"Bearer {r.json()['access']}")
        self.assertTrue(client.get(f"{API}/me/").json()["is_superuser"])

    def test_login_is_throttled(self):
        client = APIClient()
        codes = [client.post(f"{API}/login/", {"username": "boss", "password": "x"}, format="json").status_code
                 for _ in range(11)]
        self.assertEqual(codes[-1], 429)

    def test_everything_closed_for_learners_and_anonymous(self):
        learner = APIClient()
        learner.force_authenticate(self.user)
        paths = ["me/", "overview/", "costs/", "activity/", "users/", f"users/{self.user.pk}/", "users/export/",
                 "users/options/", "search/?q=az", "resources/", "resources/courses/", "resources/courses/meta/",
                 "resources/courses/export/", "resources/courses/options/", "conversations/1/", "turns/1/audio/", "speaking/", "speaking/leaders/", "messages/", "messages/unread/",
                 f"users/{self.user.pk}/speaking/", f"users/{self.user.pk}/messages/",
                 "resources/conversations/chart/"]
        for path in paths:
            self.assertEqual(learner.get(f"{API}/{path}").status_code, 403, path)
            self.assertEqual(APIClient().get(f"{API}/{path}").status_code, 401, path)
        self.assertEqual(learner.post(f"{API}/resources/courses/", {}, format="json").status_code, 403)
        self.assertEqual(learner.delete(f"{API}/users/{self.user.pk}/").status_code, 403)

    def test_staff_limited_by_model_permissions(self):
        _, client = self.as_staff("view_course")
        course = make_course(lessons=1)
        self.assertEqual([r["key"] for r in client.get(f"{API}/resources/").json()], ["courses"])
        self.assertEqual(client.get(f"{API}/resources/courses/{course.pk}/").status_code, 200)
        self.assertEqual(client.patch(f"{API}/resources/courses/{course.pk}/", {"title": "x"}, format="json").status_code,
                         403)
        for action in ("disable", "delete"):
            r = client.post(f"{API}/resources/courses/actions/", {"action": action, "ids": [course.pk]}, format="json")
            self.assertEqual(r.status_code, 403)
        for path in ("resources/ai-settings/1/", "users/", "costs/", "overview/", "activity/"):
            self.assertEqual(client.get(f"{API}/{path}").status_code, 403, path)

    def test_presence_is_stamped_from_app_requests(self):
        client = APIClient()
        token = client.post("/api/v1/auth/token/", {"username": "aziz", "password": "secret123"}, format="json").json()
        client.credentials(HTTP_AUTHORIZATION=f"Bearer {token['access']}")
        self.assertEqual(client.get("/api/v1/me/").status_code, 200)
        self.assertTrue(UserPresence.objects.filter(user=self.user).exists())
        self.assertTrue(self.api.get(f"{API}/users/?segment=online").json()["results"][0]["online"])


class UserTests(Base):
    def test_list_counts_do_not_multiply(self):
        today = timezone.localdate()
        for i in range(3):
            DailyActivity.objects.create(user=self.user, date=today - timedelta(days=i), seconds=600)
        DailyActivity.objects.create(user=self.user, date=today - timedelta(days=30), seconds=600)
        for _ in range(2):
            Conversation.objects.create(user=self.user)
        CostLog.objects.create(kind="llm", provider="anthropic", cost_usd="0.5", user=self.user)
        row = next(u for u in self.api.get(f"{API}/users/?q=aziz").json()["results"])
        self.assertEqual((row["minutes_7d"], row["minutes"], row["conversations"], row["cost"]), (30, 40, 2, 0.5))
        for name in ("name", "last_seen", "level", "minutes_7d", "cost", "words", "date_joined"):
            self.assertEqual(self.api.get(f"{API}/users/?ordering=-{name}").status_code, 200, name)
        for segment in ("online", "active7", "inactive14", "new7", "premium", "staff", "blocked"):
            self.assertEqual(self.api.get(f"{API}/users/?segment={segment}").status_code, 200, segment)

    def test_crud(self):
        r = self.api.post(f"{API}/users/", {"username": "vali", "password": "parol123", "first_name": "Vali",
                                            "level": "B1", "is_premium": True}, format="json")
        self.assertEqual(r.status_code, 201, r.content)
        user = User.objects.get(username="vali")
        self.assertTrue(user.check_password("parol123"))
        self.assertEqual((r.json()["profile"]["level"], r.json()["is_premium"]), ("B1", True))
        url = f"{API}/users/{user.pk}/"
        r = self.api.patch(url, {"is_active": False, "is_premium": False, "interests": ["IT"]}, format="json")
        self.assertEqual((r.json()["is_active"], r.json()["is_premium"], r.json()["profile"]["interests"]),
                         (False, False, ["IT"]))
        self.assertIn("username", self.api.patch(url, {"username": "AZIZ"}, format="json").json()["fields"])
        self.assertEqual(self.api.delete(url).status_code, 204)
        self.assertFalse(User.objects.filter(pk=user.pk).exists())
        self.assertEqual(LogEntry.objects.filter(object_id=str(user.pk)).count(), 3)

    def test_staff_cannot_escalate(self):
        staff, client = self.as_staff("view_user", "add_user", "change_user", "delete_user")
        self.assertEqual(client.patch(f"{API}/users/{self.user.pk}/", {"first_name": "A"}, format="json").status_code, 200)
        for target, data in ((self.user, {"is_staff": True}), (self.user, {"is_superuser": True}),
                             (staff, {"is_superuser": True}), (self.admin, {"password": "hacked123"})):
            r = client.patch(f"{API}/users/{target.pk}/", data, format="json")
            self.assertEqual(r.status_code, 403, data)
        self.assertEqual(client.delete(f"{API}/users/{self.admin.pk}/").status_code, 403)
        r = client.post(f"{API}/users/", {"username": "root2", "is_superuser": True}, format="json")
        self.assertEqual(r.status_code, 403)

    def test_admin_cannot_lock_himself_out(self):
        url = f"{API}/users/{self.admin.pk}/"
        for flag in ("is_active", "is_staff", "is_superuser"):
            self.assertEqual(self.api.patch(url, {flag: False}, format="json").status_code, 400)
        self.assertEqual(self.api.delete(url).status_code, 400)

    def test_export(self):
        self.user.first_name = "=HYPERLINK(1)"
        self.user.save()
        text = self.api.get(f"{API}/users/export/").content.decode("utf-8-sig")
        self.assertIn("'=HYPERLINK(1)", text)


class ResourceTests(Base):
    def test_every_resource_responds(self):
        make_course(lessons=1)
        for key, r in REGISTRY.items():
            for path in ("meta/", "", "export/", "options/", "?q=a", "1/" if r.singleton else ""):
                response = self.api.get(f"{API}/resources/{key}/{path}")
                self.assertEqual(response.status_code, 200, f"{key}/{path}")
            for column in r.list:
                response = self.api.get(f"{API}/resources/{key}/?ordering=-{column}")
                self.assertEqual(response.status_code, 200, f"{key} {column}")
            meta = self.api.get(f"{API}/resources/{key}/meta/").json()
            for f in [*meta["columns"], *meta["form"], *meta["filters"]]:
                if f["type"] in ("fk", "m2m"):
                    self.assertTrue(f.get("relation") or f["name"] == "content_type", f"{key}.{f['name']}")

    def test_course_crud_with_svg_cover(self):
        svg = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1 1"/>'
        data = {"title": "Yangi", "slug": "yangi", "level_label": "Beginner", "cefr": "A1", "categories": []}
        with override_settings(MEDIA_ROOT=self.enterContext(__import__("tempfile").TemporaryDirectory())):
            r = self.api.post(f"{API}/resources/courses/",
                              {"_data": json.dumps(data), "cover": SimpleUploadedFile("c.svg", svg)}, format="multipart")
            self.assertEqual(r.status_code, 201, r.content)
            self.assertIn("/media/courses/", r.json()["cover"])
            media = self.client.get(r.json()["cover"])
            self.assertIn("sandbox", media["Content-Security-Policy"])
            b"".join(media.streaming_content)  # faylni yopadi, baza ulanishiga tegmaydi
            url = f"{API}/resources/courses/{r.json()['id']}/"
            r = self.api.patch(url, {"cover": None, "is_published": False}, format="json")
            self.assertEqual((r.json()["cover"], r.json()["is_published"]), (None, False))
            bad = self.api.post(f"{API}/resources/courses/",
                                {"_data": json.dumps(data | {"slug": "b"}), "cover": SimpleUploadedFile("c.html", svg)},
                                format="multipart")
            self.assertIn("cover", bad.json()["fields"])
        self.assertIn("slug", self.api.post(f"{API}/resources/courses/", data, format="json").json()["fields"])
        self.assertEqual(self.api.delete(url).status_code, 204)

    def test_question_content_is_validated_and_cleaned(self):
        make_course(lessons=1)
        task = Task.objects.get(type="multiple_choice")
        url = f"{API}/resources/questions/"
        bad = self.api.post(url, {"task": task.pk, "order": 11, "content": mc("Q", ["a", "a"], 0)}, format="json")
        self.assertIn("content", bad.json()["fields"])
        r = self.api.post(url, {"task": task.pk, "order": 11, "content": mc(" Q ", ["a ", "b"], 1)}, format="json")
        self.assertEqual(r.status_code, 201, r.content)
        self.assertEqual(Question.objects.get(pk=r.json()["id"]).content["options"], ["a", "b"])
        self.assertEqual(r.json()["_task_type"], "multiple_choice")
        r = self.api.patch(f"{API}/resources/tasks/{task.pk}/", {"type": "fill_gaps"}, format="json")
        self.assertIn("type", r.json()["fields"])

    def test_counts_filters_and_search(self):
        course = make_course(lessons=2)
        make_course(slug="b", lessons=1, title="Boshqa")
        Enrollment.objects.create(user=self.user, course=course)
        row = self.api.get(f"{API}/resources/courses/?q=general").json()["results"][0]
        self.assertEqual((row["n_lessons"], row["n_students"]), (2, 1))
        self.assertEqual(self.api.get(f"{API}/resources/lessons/?course={course.pk}").json()["count"], 2)
        self.assertEqual(self.api.get(f"{API}/resources/lessons/?course=abc").status_code, 400)
        self.assertEqual(self.api.get(f"{API}/resources/tasks/?lesson__course={course.pk}&type=fill_gaps").json()["count"], 2)

    def test_protected_delete_and_bulk_actions(self):
        topic = Topic.objects.create(title_en="T", title_uz="T", opening_line="Hi")
        Conversation.objects.create(user=self.user, topic=topic)
        self.assertEqual(self.api.delete(f"{API}/resources/topics/{topic.pk}/").status_code, 409)
        self.assertTrue(Topic.objects.filter(pk=topic.pk).exists())
        entry = DictionaryEntry.objects.create(headword="zzz", status="draft")
        r = self.api.post(f"{API}/resources/entries/actions/", {"action": "publish", "ids": [entry.pk]}, format="json")
        self.assertEqual(r.status_code, 200)
        entry.refresh_from_db()
        self.assertEqual(entry.status, "published")
        r = self.api.post(f"{API}/resources/entries/", {"headword": "ZZZ"}, format="json")
        self.assertEqual(r.status_code, 409)
        r = self.api.post(f"{API}/resources/entries/actions/", {"action": "delete", "ids": [entry.pk]}, format="json")
        self.assertFalse(DictionaryEntry.objects.filter(pk=entry.pk).exists())

    def test_readonly_resources_reject_writes(self):
        course = make_course(lessons=1)
        enrollment = Enrollment.objects.create(user=self.user, course=course)
        self.assertEqual(self.api.post(f"{API}/resources/enrollments/", {}, format="json").status_code, 403)
        r = self.api.patch(f"{API}/resources/enrollments/{enrollment.pk}/", {"status": "completed"}, format="json")
        self.assertEqual(r.status_code, 403)

    def test_settings_singleton(self):
        r = self.api.patch(f"{API}/resources/ai-settings/1/", {"daily_limit_minutes": 45}, format="json")
        self.assertEqual(r.json()["daily_limit_minutes"], 45)
        r = self.api.patch(f"{API}/resources/ai-settings/1/", {"report_band_allowance": 3}, format="json")
        self.assertIn("report_band_allowance", r.json()["fields"])


class AnalyticsTests(Base):
    def setUp(self):
        super().setUp()
        self.conv = Conversation.objects.create(user=self.user, status="ready", total_audio_seconds=90)
        Turn.objects.create(conversation=self.conv, order=1, role="ai", text="Hi")
        self.turn = Turn.objects.create(conversation=self.conv, order=2, role="user", text="Hello", audio_seconds=5)
        Report.objects.create(conversation=self.conv, overall_band=6.5, content={"summary_uz": "Yaxshi"})
        CostLog.objects.create(kind="llm", provider="anthropic", purpose="chat", cost_usd="0.25", user=self.user,
                               conversation=self.conv)
        DailyActivity.objects.create(user=self.user, date=timezone.localdate(), seconds=600, speaking_seconds=600)

    def test_overview(self):
        d = self.api.get(f"{API}/overview/?days=7").json()
        self.assertEqual(len(d["series"]), 7)
        self.assertEqual((d["series"][-1]["active"], d["series"][-1]["speaking"]), (1, 10))
        self.assertEqual((d["kpi"]["band"]["value"], d["kpi"]["cost"]["value"], d["audience"]["dau"]), (6.5, 0.25, 1))
        self.assertEqual((d["kpi"]["speaking_minutes"]["value"], d["kpi"]["speakers"]["value"]), (1.5, 1))
        self.assertEqual((d["series"][-1]["talk"]["free"], d["series"][-1]["speakers"]), (1.5, 1))

    def test_costs(self):
        d = self.api.get(f"{API}/costs/?days=7").json()
        self.assertEqual((d["total"], d["series"][-1]["usd"], d["users"][0]["usd"]), (0.25, 0.25, 0.25))
        self.assertAlmostEqual(d["per_minute"], 0.25 / 1.5)

    def test_speech_recognition_never_counts_as_cost(self):
        CostLog.objects.create(kind="stt", provider="groq", purpose="chat", cost_usd="3", user=self.user,
                               conversation=self.conv)
        d = self.api.get(f"{API}/costs/?days=7").json()
        self.assertEqual((d["total"], d["calls"]), (0.25, 1))
        self.assertEqual(self.api.get(f"{API}/overview/?days=7").json()["kpi"]["cost"]["value"], 0.25)
        self.assertEqual(self.api.get(f"{API}/users/{self.user.pk}/").json()["totals"]["cost_usd"], 0.25)
        self.assertEqual(self.api.get(f"{API}/conversations/{self.conv.pk}/").json()["cost_usd"], 0.25)
        self.assertEqual(self.api.get(f"{API}/resources/costs/").json()["count"], 1)
        self.assertEqual([k for k in REGISTRY if k == "services"], [])
        form = [f["name"] for f in self.api.get(f"{API}/resources/ai-settings/meta/").json()["form"]]
        self.assertFalse([n for n in form if "stt" in n or "groq" in n or "laptop" in n])

    def test_activity_feed_and_paging(self):
        course = make_course(lessons=1)
        task = Task.objects.first()
        now = timezone.now()
        for i in range(35):
            TaskAttempt.objects.create(user=self.user, task=task, started_at=now - timedelta(hours=1, minutes=i))
        Lesson.objects.filter(course=course)
        entry = DictionaryEntry.objects.create(headword="apple")
        UserWord.objects.create(user=self.user, sense=Sense.objects.create(
            entry=entry, pos="noun", word_display="apple", meaning_uz_short="olma"))
        page = self.api.get(f"{API}/activity/", {"user": self.user.pk}).json()
        self.assertEqual(len(page["results"]), 30)
        self.assertEqual({"word", "speaking", "signup"} - {i["kind"] for i in page["results"]}, set())
        rest = self.api.get(f"{API}/activity/", {"user": self.user.pk, "before": page["next"]}).json()
        self.assertEqual((len(rest["results"]), rest["next"]), (8, None))
        only = self.api.get(f"{API}/activity/?kinds=word").json()["results"]
        self.assertEqual([i["title"] for i in only], ["apple"])
        self.assertEqual(self.api.get(f"{API}/activity/?kinds=nope").status_code, 400)
        self.assertEqual(self.api.get(f"{API}/activity/?before=kecha").status_code, 400)

    def test_dictionary_progress_and_frequency_filters(self):
        cache.clear()
        for word, level, source in (("time", "A1", "pack"), ("borrow", "A2", "curated"), ("zzword", "", "ai")):
            Sense.objects.create(entry=DictionaryEntry.objects.create(headword=word, source=source), pos="noun",
                                 word_display=word, meaning_uz_short="ma’no", level=level)
        d = self.api.get(f"{API}/dictionary/progress/").json()
        self.assertEqual((d["target"], d["added"], d["total"], d["last_hour"]), (3000, 1, 3, 1))
        self.assertEqual((d["bands"][0]["band"], d["bands"][0]["added"]), (500, 1))
        self.assertEqual(sum(b["target"] for b in d["bands"]), 3000)
        self.assertEqual([w["word"] for w in d["latest"]], ["time"])
        rows = self.api.get(f"{API}/resources/entries/").json()["results"]
        self.assertEqual([r["headword"] for r in rows], ["time", "borrow", "zzword"])  # chastota tartibida
        self.assertEqual((rows[0]["levels"], rows[0]["meanings"]), ("A1", "ma’no"))
        for query, expected in (("frequency_band=500", ["time"]), ("senses__level=A2", ["borrow"]),
                                ("source=pack", ["time"])):
            found = self.api.get(f"{API}/resources/entries/?{query}").json()["results"]
            self.assertEqual([r["headword"] for r in found], expected, query)

    def test_conversation_detail_regenerate_and_delete(self):
        url = f"{API}/conversations/{self.conv.pk}/"
        d = self.api.get(url).json()
        self.assertEqual((len(d["turns"]), d["report"]["overall_band"], d["cost_usd"]), (2, 6.5, 0.25))
        self.assertEqual(self.api.get(f"{API}/turns/{self.turn.pk}/audio/").status_code, 404)
        with mock.patch("speaking.tasks.generate_report.delay") as delay:
            r = self.api.post(f"{API}/resources/conversations/actions/",
                              {"action": "regenerate", "ids": [self.conv.pk]}, format="json")
        self.assertEqual(r.status_code, 200)
        delay.assert_called_once_with(self.conv.pk)
        self.assertEqual(self.api.delete(f"{API}/resources/conversations/{self.conv.pk}/").status_code, 204)
        from speaking.services.usage import used_seconds_today

        self.assertEqual(used_seconds_today(self.user), 5)  # o'chirish kunlik limitni qaytarib bermaydi

    def test_user_detail_and_search(self):
        d = self.api.get(f"{API}/users/{self.user.pk}/").json()
        self.assertEqual((d["streak"], d["speaking_today"], d["totals"]["modules"]["speaking"]), (1, 1.5, 10))
        groups = self.api.get(f"{API}/search/?q=azi").json()
        self.assertEqual(groups[0]["items"][0]["url"], f"/users/{self.user.pk}")


class SpaTests(TestCase):
    def test_spa_serves_index_for_any_path(self):
        with mock.patch("dashboard.views.SPA_INDEX") as index:
            index.is_file.return_value = True
            index.read_bytes.return_value = b"<html></html>"
            for path in ("/dashboard/", "/dashboard/users/5"):
                self.assertEqual(self.client.get(path).status_code, 200)
            index.is_file.return_value = False
            self.assertEqual(self.client.get("/dashboard/").status_code, 503)
