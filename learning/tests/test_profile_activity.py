from datetime import date, datetime, timedelta
from unittest import mock
from zoneinfo import ZoneInfo

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient

from learning.models import DailyActivity, UserProfile
from learning.services import stats
from learning.services.activity import record_activity
from learning.tests.helpers import client_for, make_course, make_user

TZ = ZoneInfo("Asia/Tashkent")


def at_local(y, m, d, hh=12, mm=0):
    return datetime(y, m, d, hh, mm, tzinfo=TZ)


class RegisterTests(TestCase):
    def test_register_with_first_name(self):
        resp = APIClient().post("/api/v1/auth/register/", {"username": "aziz", "password": "secret123", "first_name": "Aziz"},
                                format="json")
        self.assertEqual(resp.status_code, 201)
        self.assertEqual(resp.json()["first_name"], "Aziz")
        user = get_user_model().objects.get(username="aziz")
        self.assertEqual(user.first_name, "Aziz")
        self.assertTrue(UserProfile.objects.filter(user=user, timezone="Asia/Tashkent", daily_goal_minutes=20).exists())

    def test_register_without_first_name_defaults_to_username(self):
        resp = APIClient().post("/api/v1/auth/register/", {"username": "malika", "password": "secret123"}, format="json")
        self.assertEqual(resp.status_code, 201)
        self.assertEqual(resp.json(), {"id": resp.json()["id"], "username": "malika", "first_name": "malika"})

    def test_register_duplicate_still_rejected(self):
        make_user("ali")
        resp = APIClient().post("/api/v1/auth/register/", {"username": "ALI", "password": "secret123"}, format="json")
        self.assertEqual(resp.status_code, 400)


class MeTests(TestCase):
    def setUp(self):
        self.user = make_user()
        self.client = client_for(self.user)

    def test_me(self):
        resp = self.client.get("/api/v1/me")
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data["first_name"], "Aziz")
        self.assertEqual(data["initial"], "A")
        self.assertIsNone(data["avatar_url"])
        self.assertEqual(data["settings"], {"daily_goal_minutes": 20, "interests": [], "playback_speed_default": 1.0,
                                            "subtitles_default": False, "vocab_new_per_day": 10,
                                            "vocab_reminder_enabled": True, "vocab_reminder_time": "20:00"})
        self.assertEqual(self.client.get("/api/v1/me/").status_code, 200)  # trailing slash ham ishlaydi

    def test_patch_me(self):
        resp = self.client.patch("/api/v1/me", {"first_name": "Bobur", "level": "B1", "timezone": "Europe/London"}, format="json")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual((resp.json()["first_name"], resp.json()["level"], resp.json()["timezone"]), ("Bobur", "B1", "Europe/London"))
        bad = self.client.patch("/api/v1/me", {"level": "Z9", "timezone": "Mars/Base"}, format="json")
        self.assertEqual(bad.status_code, 400)
        self.assertEqual(bad.json()["code"], "validation_error")
        self.assertIn("timezone", bad.json()["fields"])

    def test_level_can_change_once_a_day(self):
        me = self.client.get("/api/v1/me").json()
        self.assertEqual((me["level_locked_until"], me["telegram_linked"]), (None, False))
        start = timezone.now()

        def patch(after=timedelta(0), lang="uz", **body):
            with mock.patch("django.utils.timezone.now", return_value=start + after):
                return self.client.patch("/api/v1/me", body, format="json", HTTP_ACCEPT_LANGUAGE=lang)

        self.assertIsNone(patch(level="A2").json()["level_locked_until"])  # o'sha daraja — qulflamaydi
        self.assertIsNone(patch(first_name="Aziz").json()["level_locked_until"])
        first = patch(level="B1")
        self.assertEqual((first.status_code, first.json()["level"]), (200, "B1"))
        self.assertEqual(datetime.fromisoformat(first.json()["level_locked_until"]), start + timedelta(hours=24))

        locked = patch(timedelta(hours=23), level="C1", first_name="Bobur", timezone="Europe/London")
        self.assertEqual(locked.status_code, 409)
        self.assertEqual(locked.json(), {"code": "level_locked",
                                         "detail": "Darajani 24 soatda bir marta o'zgartirish mumkin."})
        self.assertEqual(patch(level="C1", lang="en").json()["detail"], "You can change your level once every 24 hours.")
        self.user.refresh_from_db()
        profile = UserProfile.objects.get(user=self.user)
        self.assertEqual((self.user.first_name, profile.level, profile.timezone), ("Aziz", "B1", "Asia/Tashkent"))
        self.assertEqual(patch(timedelta(hours=1), level="B1").status_code, 200)  # o'sha daraja — mumkin

        again = patch(timedelta(hours=24), level="C1")
        self.assertEqual((again.status_code, again.json()["level"]), (200, "C1"))
        self.assertIsNotNone(again.json()["level_locked_until"])

    def test_patch_settings(self):
        resp = self.client.patch("/api/v1/me/settings", {"daily_goal_minutes": 30, "interests": ["IT", "Gaming", "IT"],
                                                         "playback_speed_default": 0.75, "subtitles_default": True}, format="json")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json(), {"daily_goal_minutes": 30, "interests": ["IT", "Gaming"], "playback_speed_default": 0.75,
                                       "subtitles_default": True, "vocab_new_per_day": 10,
                                       "vocab_reminder_enabled": True, "vocab_reminder_time": "20:00"})
        for payload in ({"daily_goal_minutes": 3}, {"daily_goal_minutes": 121}, {"interests": ["Chess"]},
                        {"playback_speed_default": 1.5}):
            self.assertEqual(self.client.patch("/api/v1/me/settings", payload, format="json").status_code, 400, payload)

    def test_vocab_settings(self):
        url = "/api/v1/me/settings"
        resp = self.client.patch(url, {"vocab_new_per_day": 15, "vocab_reminder_enabled": False,
                                       "vocab_reminder_time": "07:30"}, format="json")
        self.assertEqual(resp.status_code, 200)
        saved = self.client.get(url).json()
        self.assertEqual((saved["vocab_new_per_day"], saved["vocab_reminder_enabled"], saved["vocab_reminder_time"]),
                         (15, False, "07:30"))
        self.assertEqual(self.client.get("/api/v1/me").json()["settings"]["vocab_reminder_time"], "07:30")
        # soniyali vaqt ham qabul qilinadi, lekin daqiqagacha saqlanadi
        self.assertEqual(self.client.patch(url, {"vocab_reminder_time": "21:15:40"}, format="json").json()
                         ["vocab_reminder_time"], "21:15")
        for payload in ({"vocab_new_per_day": 7}, {"vocab_new_per_day": 0}, {"vocab_new_per_day": "ko'p"},
                        {"vocab_reminder_time": "25:00"}, {"vocab_reminder_time": "kechqurun"},
                        {"vocab_reminder_enabled": "balki"}):
            self.assertEqual(self.client.patch(url, payload, format="json").status_code, 400, payload)
        self.assertEqual(self.client.get(url).json()["vocab_new_per_day"], 15)

    def test_unread_count_counts_recent_ready_reports(self):
        from speaking.models import Conversation, Report, Topic

        topic = Topic.objects.create(title_en="Travel", title_uz="Sayohat", opening_line="Hi")
        ready = Conversation.objects.create(user=self.user, topic=topic, status=Conversation.Status.READY)
        Report.objects.create(conversation=ready)
        old = Conversation.objects.create(user=self.user, topic=topic, status=Conversation.Status.READY)
        report = Report.objects.create(conversation=old)
        Report.objects.filter(pk=report.pk).update(created_at=timezone.now() - timedelta(days=2))
        other = Conversation.objects.create(user=make_user("x"), topic=topic, status=Conversation.Status.READY)
        Report.objects.create(conversation=other)
        self.assertEqual(self.client.get("/api/v1/me/notifications/unread-count").json(), {"count": 1})

    def test_requires_auth(self):
        resp = APIClient().get("/api/v1/me")
        self.assertEqual(resp.status_code, 401)
        self.assertEqual(resp.json()["code"], "not_authenticated")


class ActivityTests(TestCase):
    def setUp(self):
        self.user = make_user()

    def test_aggregates_into_local_date(self):
        # 23:30 UTC = ertasi kuni 04:30 Toshkentda
        utc_late = datetime(2026, 11, 25, 23, 30, tzinfo=ZoneInfo("UTC"))
        record_activity(self.user, "lesson_video", seconds=120, at=utc_late)
        record_activity(self.user, "vocab_review", seconds=60, count=5, at=utc_late)
        record_activity(self.user, "shadowing", seconds=30, count=1, at=utc_late)
        record_activity(self.user, "speaking_ai", seconds=45, at=utc_late)
        record_activity(self.user, "lesson_completed", at=utc_late)
        row = DailyActivity.objects.get(user=self.user)
        self.assertEqual(row.date, date(2026, 11, 26))
        self.assertEqual(row.seconds, 255)
        self.assertEqual((row.words_reviewed, row.shadowing_sessions, row.lessons_completed), (5, 1, 1))
        self.assertEqual((row.lesson_video_seconds, row.speaking_seconds, row.vocab_seconds), (120, 45, 60))

    def test_ignores_bad_values(self):
        record_activity(self.user, "task", seconds=-50)
        record_activity(self.user, "task", seconds="abc")
        record_activity(None, "task", seconds=10)
        self.assertFalse(DailyActivity.objects.exists())

    @mock.patch("learning.services.profile.timezone.now")
    def test_goal_streak_and_week(self, now):
        now.return_value = at_local(2026, 11, 26, 9)  # payshanba
        for day, minutes in ((23, 22), (24, 18), (25, 31), (26, 15), (20, 10)):
            record_activity(self.user, "task", seconds=minutes * 60, at=at_local(2026, 11, day))
        record_activity(self.user, "task", seconds=30, at=at_local(2026, 11, 19))  # <1 daqiqa — streakni uzadi
        self.assertEqual(stats.goal(self.user), {"today_minutes": 15, "goal_minutes": 20, "percent": 75, "remaining_minutes": 5})
        self.assertEqual(stats.streak_days(self.user), 4)  # 21–22 faollik yo‘q → 23, 24, 25, 26
        week = stats.week(self.user)
        self.assertEqual([d["minutes"] for d in week["days"]], [22, 18, 31, 15, 0, 0, 0])
        self.assertEqual([d["label"] for d in week["days"]], ["Du", "Se", "Ch", "Pa", "Ju", "Sh", "Ya"])
        self.assertEqual([d["is_today"] for d in week["days"]].index(True), 3)
        self.assertEqual([d["is_future"] for d in week["days"]], [False] * 4 + [True] * 3)
        self.assertEqual(week["total_minutes"], 86)
        self.assertEqual(week["week_start"], "2026-11-23")

    @mock.patch("learning.services.profile.timezone.now")
    def test_streak_from_yesterday_and_gap(self, now):
        now.return_value = at_local(2026, 11, 26, 9)
        self.assertEqual(stats.streak_days(self.user), 0)
        record_activity(self.user, "task", seconds=120, at=at_local(2026, 11, 25))
        record_activity(self.user, "task", seconds=120, at=at_local(2026, 11, 24))
        record_activity(self.user, "task", seconds=120, at=at_local(2026, 11, 22))
        self.assertEqual(stats.streak_days(self.user), 2)

    def test_events_endpoint_validates_and_caps(self):
        client = client_for(self.user)
        resp = client.post("/api/v1/me/activity/events", {"events": [
            {"type": "lesson_video", "ref_id": 1, "seconds": 5000},
            {"type": "shadowing", "seconds": 90},
            {"type": "lesson_video", "seconds": 30, "at": (timezone.now() - timedelta(days=30)).isoformat()},
        ]}, format="json")
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual((data["accepted"], data["ignored"]), (2, 1))
        self.assertEqual(data["today_minutes"], 11)  # 600 + 90 s
        self.assertEqual(data["goal_percent"], 55)
        self.assertEqual(data["streak_days"], 1)
        bad = client.post("/api/v1/me/activity/events", {"events": [{"type": "vocab_review", "seconds": 10}]}, format="json")
        self.assertEqual(bad.status_code, 400)
        self.assertEqual(client.post("/api/v1/me/activity/events", {"events": []}, format="json").status_code, 400)

    def test_events_daily_cap(self):
        client = client_for(self.user)
        DailyActivity.objects.create(user=self.user, date=timezone.localdate(), seconds=4 * 3600 - 100,
                                     lesson_video_seconds=4 * 3600 - 100)
        resp = client.post("/api/v1/me/activity/events", {"events": [{"type": "lesson_video", "seconds": 300},
                                                                     {"type": "lesson_video", "seconds": 300}]}, format="json")
        self.assertEqual((resp.json()["accepted"], resp.json()["ignored"]), (1, 1))
        self.assertEqual(DailyActivity.objects.get(user=self.user).lesson_video_seconds, 4 * 3600)

    def test_week_endpoint(self):
        client = client_for(self.user)
        resp = client.get("/api/v1/me/activity/week?week_start=2026-11-25")
        self.assertEqual(resp.json()["week_start"], "2026-11-23")
        self.assertEqual(len(resp.json()["days"]), 7)
        self.assertEqual(client.get("/api/v1/me/activity/week?week_start=bad").status_code, 400)


class HomeTests(TestCase):
    def setUp(self):
        self.user = make_user()
        self.client = client_for(self.user)

    def test_home_shape_for_new_user_uses_featured_course(self):
        make_course("a2")
        featured = make_course("everyday", featured=True, title="Everyday English")
        record_activity(self.user, "task", seconds=15 * 60)
        resp = self.client.get("/api/v1/home?tz=Asia/Tashkent")
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(set(data), {"today", "timezone", "user", "goal", "streak_days", "continue_lesson", "today_practice", "week"})
        self.assertEqual(data["user"], {"first_name": "Aziz", "initial": "A", "level": "A2", "unread_notifications": 0})
        self.assertEqual(data["goal"]["percent"], 75)
        self.assertEqual(data["streak_days"], 1)
        self.assertEqual(data["continue_lesson"]["course"]["id"], featured.id)
        self.assertEqual(data["continue_lesson"]["lesson"]["number"], 1)
        self.assertEqual(data["continue_lesson"]["progress"], {"completed": 0, "total": 3, "percent": 0})
        self.assertFalse(data["continue_lesson"]["is_started"])
        self.assertEqual(data["today_practice"]["vocab"]["due_count"], 0)
        self.assertIsNone(data["today_practice"]["speaking"])
        self.assertEqual(len(data["week"]["days"]), 7)

    def test_home_continue_uses_last_opened_enrollment_and_hooks(self):
        a2 = make_course("a2")
        make_course("everyday", featured=True, title="Everyday English")
        lesson = a2.lessons.get(number=1)
        self.client.get(f"/api/v1/lessons/{lesson.id}")
        vocab = {"due_count": 24, "new_count": 6, "review_count": 18, "estimated_minutes": 8, "preview_images": []}
        speaking = {"video_id": 1, "title": "Climate Change Speech", "level": "Intermediate", "completed_segments": 4,
                    "segments_count": 9, "estimated_minutes": 5, "cover_url": "http://x/c.svg", "orientation": "portrait"}
        with mock.patch("vocab.services.home.home_summary", return_value=vocab), \
                mock.patch("shadowing.services.home.home_card", return_value=speaking):
            data = self.client.get("/api/v1/home").json()
        self.assertEqual(data["continue_lesson"]["course"]["id"], a2.id)
        self.assertTrue(data["continue_lesson"]["is_started"])
        self.assertEqual(data["today_practice"]["estimated_minutes"], 13)
        self.assertEqual(data["today_practice"]["vocab"]["due_count"], 24)
        self.assertEqual(data["today_practice"]["speaking"]["title"], "Climate Change Speech")

    def test_home_survives_hook_errors_and_updates_tz(self):
        with mock.patch("vocab.services.home.home_summary", side_effect=RuntimeError("boom")):
            data = self.client.get("/api/v1/home?tz=Europe/London").json()
        self.assertIsNone(data["continue_lesson"])
        self.assertEqual(data["today_practice"]["vocab"]["due_count"], 0)
        self.assertEqual(data["timezone"], "Europe/London")
