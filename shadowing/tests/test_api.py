import shutil
import tempfile
from datetime import timedelta
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.test import TestCase, override_settings
from django.utils import timezone
from rest_framework.test import APIClient

from shadowing.models import ProgressStatus, Segment, ShadowingSession, ShadowingVideo, UserShadowingProgress
from shadowing.services.home import home_card

MEDIA = tempfile.mkdtemp()
SVG = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><rect width="10" height="10"/></svg>'


def make_video(title, *, level="Intermediate", orientation="portrait", segments=5, order=0, featured=False,
               published=True, **extra):
    video = ShadowingVideo.objects.create(
        title=title, level=level, orientation=orientation, category="Famous Speeches", youtube_id=f"yt{title[:8]}",
        duration_sec=200, is_published=published, is_featured=featured, order=order, **extra)
    for i in range(1, segments + 1):
        Segment.objects.create(video=video, index=i, text=f"{title} sentence number {i}.", start_ms=i * 3000,
                               end_ms=i * 3000 + 2500)
    return video


@override_settings(MEDIA_ROOT=MEDIA)
class ShadowingApiTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(MEDIA, ignore_errors=True)

    def setUp(self):
        self.user = get_user_model().objects.create_user("ali", password="secret123")
        self.client = APIClient()
        self.client.force_authenticate(self.user)
        self.cc = make_video("Climate", segments=9, order=1, featured=True, clip_start_ms=207200, clip_end_ms=236800)
        self.cc.cover.save("cc.svg", ContentFile(SVG), save=True)
        self.nat = make_video("Naturally", segments=4, order=2)
        self.coffee = make_video("Coffee", level="Beginner", orientation="landscape", segments=10, order=3)
        self.job = make_video("Job", level="Advanced", orientation="landscape", segments=6, order=4)
        make_video("Hidden", published=False, order=5)
        make_video("Empty", segments=0, order=6)

    # --- ro'yxat --------------------------------------------------------------------------------------------
    def test_list_shapes_levels_and_featured_resume(self):
        resp = self.client.get("/api/v1/shadowing/videos")
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual([v["title"] for v in data["portrait"]], ["Climate", "Naturally"])
        self.assertEqual([v["title"] for v in data["landscape"]], ["Coffee", "Job"])
        self.assertEqual(data["levels"], [{"level": "Beginner", "count": 1}, {"level": "Intermediate", "count": 2},
                                          {"level": "Advanced", "count": 1}])
        self.assertEqual(data["resume"]["id"], self.cc.id)
        self.assertEqual(data["resume"]["resume_kind"], "featured")
        card = data["portrait"][0]
        self.assertEqual(card["duration_sec"], 30)  # clip oynasi: 207.2 s → 236.8 s
        self.assertEqual(card["segments_count"], 9)
        self.assertEqual(card["estimated_minutes"], 4)
        self.assertTrue(card["cover_url"].startswith("http://testserver/media/shadowing/"))
        self.assertEqual(card["user"], {"current_segment_index": 1, "completed_segments": 0, "percent": 0,
                                        "status": "not_started"})
        self.assertIsNone(data["landscape"][0]["cover_url"])

    def test_list_level_filter_and_invalid_level(self):
        data = self.client.get("/api/v1/shadowing/videos/?level=beginner").json()
        self.assertEqual(data["portrait"], [])
        self.assertEqual([v["title"] for v in data["landscape"]], ["Coffee"])
        self.assertEqual(data["resume"]["id"], self.cc.id)  # resume filtrga bog'liq emas
        resp = self.client.get("/api/v1/shadowing/videos?level=Expert")
        self.assertEqual(resp.status_code, 400)
        self.assertEqual(resp.json()["code"], "invalid_level")

    def test_resume_is_most_recent_in_progress(self):
        now = timezone.now()
        UserShadowingProgress.objects.create(user=self.user, video=self.nat, current_segment_index=2,
                                             completed_segments=2, status="in_progress",
                                             last_session_at=now - timedelta(days=1))
        UserShadowingProgress.objects.create(user=self.user, video=self.coffee, current_segment_index=5,
                                             completed_segments=4, status="in_progress", last_session_at=now)
        UserShadowingProgress.objects.create(user=self.user, video=self.job, completed_segments=6,
                                             status="completed", last_session_at=now + timedelta(minutes=1))
        data = self.client.get("/api/v1/shadowing/videos").json()
        self.assertEqual(data["resume"]["id"], self.coffee.id)
        self.assertEqual(data["resume"]["resume_kind"], "continue")
        self.assertEqual(data["resume"]["user"], {"current_segment_index": 5, "completed_segments": 4,
                                                  "percent": 40, "status": "in_progress"})
        job = next(v for v in data["landscape"] if v["id"] == self.job.id)
        self.assertEqual(job["user"]["status"], "completed")

    def test_requires_auth(self):
        resp = APIClient().get("/api/v1/shadowing/videos")
        self.assertEqual(resp.status_code, 401)
        self.assertEqual(resp.json()["code"], "not_authenticated")

    # --- tafsilot -------------------------------------------------------------------------------------------
    def test_detail(self):
        resp = self.client.get(f"/api/v1/shadowing/videos/{self.cc.id}")
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data["source"], {"provider": "youtube", "video_id": self.cc.youtube_id, "start_ms": 207200,
                                          "end_ms": 236800, "video_duration_sec": 200})
        self.assertEqual(len(data["segments"]), 9)
        self.assertEqual(data["segments"][0], {"index": 1, "text": "Climate sentence number 1.", "start_ms": 3000,
                                               "end_ms": 5500})
        self.assertEqual(data["user"]["current_segment_index"], 1)
        self.assertEqual(data["level"], "Intermediate")

        nat = self.client.get(f"/api/v1/shadowing/videos/{self.nat.id}/").json()
        self.assertEqual(nat["source"]["start_ms"], 3000)  # clip yo'q → birinchi/oxirgi segment
        self.assertEqual(nat["source"]["end_ms"], 14500)

    def test_detail_hidden_videos_404(self):
        hidden = ShadowingVideo.objects.get(title="Hidden")
        empty = ShadowingVideo.objects.get(title="Empty")
        for pk in (hidden.id, empty.id, 99999):
            resp = self.client.get(f"/api/v1/shadowing/videos/{pk}")
            self.assertEqual(resp.status_code, 404)
            self.assertEqual(resp.json()["code"], "not_found")

    # --- progress -------------------------------------------------------------------------------------------
    def test_progress_put_and_clamp(self):
        url = f"/api/v1/shadowing/videos/{self.cc.id}/progress"
        resp = self.client.put(url, {"current_segment_index": 4, "completed_segments": 4}, format="json")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json(), {"ok": True, "user": {"current_segment_index": 4, "completed_segments": 4,
                                                            "percent": 44, "status": "in_progress"}})
        resp = self.client.put(url, {"current_segment_index": 50, "completed_segments": 50}, format="json")
        self.assertEqual(resp.json()["user"], {"current_segment_index": 9, "completed_segments": 9, "percent": 100,
                                               "status": "completed"})
        progress = UserShadowingProgress.objects.get(user=self.user, video=self.cc)
        self.assertEqual(progress.status, ProgressStatus.COMPLETED)
        self.assertEqual(progress.times_completed, 1)

        resp = self.client.put(url, {"current_segment_index": 0}, format="json")
        self.assertEqual(resp.status_code, 400)
        self.assertEqual(resp.json()["code"], "validation_error")
        self.assertIn("completed_segments", resp.json()["fields"])

    # --- mashg'ulot -----------------------------------------------------------------------------------------
    def start(self, video):
        resp = self.client.post("/api/v1/shadowing/sessions", {"video_id": video.id}, format="json")
        self.assertEqual(resp.status_code, 201)
        return resp.json()["session_id"]

    def events(self, sid, events, **extra):
        return self.client.post(f"/api/v1/shadowing/sessions/{sid}/events", {"events": events, **extra},
                                format="json")

    @mock.patch("learning.services.activity.record_activity")
    def test_full_session_flow(self, record_activity):
        sid = self.start(self.cc)
        self.assertEqual(UserShadowingProgress.objects.get(user=self.user, video=self.cc).status, "in_progress")
        evs = []
        for i in range(1, 10):
            evs += [{"type": "segment_listened", "segment_index": i}, {"type": "segment_repeated", "segment_index": i}]
        evs += [{"type": "replay", "segment_index": 2}] * 3 + [{"type": "replay", "segment_index": 4}] * 2
        evs += [{"type": "replay", "segment_index": 5}, {"type": "replay", "segment_index": 7},
                {"type": "recorded", "segment_index": 3}]
        resp = self.events(sid, evs[:8], speed=0.75)
        self.assertEqual(resp.json(), {"completed_segments": 4, "current_segment_index": 4, "segments_total": 9})
        resp = self.events(sid, evs[8:])
        self.assertEqual(resp.json()["completed_segments"], 9)

        ShadowingSession.objects.filter(pk=sid).update(started_at=timezone.now() - timedelta(minutes=10))
        resp = self.client.post(f"/api/v1/shadowing/sessions/{sid}/complete", {"seconds": 370}, format="json")
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data["segments_completed"], 9)
        self.assertEqual(data["segments_total"], 9)
        self.assertEqual(data["segments_practiced"], 9)
        self.assertEqual(data["minutes"], 6)
        self.assertEqual(data["seconds"], 370)
        self.assertEqual(data["speed"], 0.75)
        self.assertEqual(data["replayed_count"], 4)
        self.assertEqual(data["recorded_count"], 1)
        self.assertEqual([(m["index"], m["replay_count"]) for m in data["most_replayed"]], [(2, 3), (4, 2), (5, 1)])
        self.assertEqual(data["most_replayed"][0]["text"], "Climate sentence number 2.")
        self.assertEqual(data["video"]["title"], "Climate")
        self.assertTrue(data["video"]["cover_url"].startswith("http://testserver/"))
        # tavsiya: tugatilmagan, darajasi eng yaqin (Intermediate) → Naturally
        self.assertEqual(data["recommendation"]["id"], self.nat.id)
        record_activity.assert_called_once_with(self.user, "shadowing", seconds=370, count=1)

        # takroriy complete: o'sha natija, faollik ikki marta yozilmaydi
        again = self.client.post(f"/api/v1/shadowing/sessions/{sid}/complete", format="json").json()
        self.assertEqual(again["minutes"], 6)
        self.assertEqual(again["most_replayed"], data["most_replayed"])
        record_activity.assert_called_once()

        resp = self.events(sid, [{"type": "replay", "segment_index": 1}])
        self.assertEqual(resp.status_code, 409)
        self.assertEqual(resp.json()["code"], "session_finished")

        progress = UserShadowingProgress.objects.get(user=self.user, video=self.cc)
        self.assertEqual(progress.status, "completed")
        # yakunlangan videoni qayta boshlash → 1-segmentdan yangi aylanish
        resp = self.client.post("/api/v1/shadowing/sessions", {"video_id": self.cc.id}, format="json")
        self.assertEqual(resp.json()["user"], {"current_segment_index": 1, "completed_segments": 0, "percent": 0,
                                               "status": "in_progress"})

    @mock.patch("learning.services.activity.record_activity")
    def test_complete_seconds_capped_by_wall_clock(self, record_activity):
        sid = self.start(self.coffee)
        ShadowingSession.objects.filter(pk=sid).update(started_at=timezone.now() - timedelta(seconds=100))
        data = self.client.post(f"/api/v1/shadowing/sessions/{sid}/complete", {"seconds": 5000},
                                format="json").json()
        self.assertLessEqual(data["seconds"], 165)
        self.assertEqual(data["most_replayed"], [])
        self.assertEqual(data["replayed_count"], 0)
        self.assertEqual(data["segments_completed"], 0)

    @mock.patch("learning.services.activity.record_activity", side_effect=RuntimeError("boom"))
    def test_activity_failure_does_not_break_complete(self, _record):
        sid = self.start(self.coffee)
        resp = self.client.post(f"/api/v1/shadowing/sessions/{sid}/complete", format="json")
        self.assertEqual(resp.status_code, 200)

    def test_events_validation_and_ownership(self):
        sid = self.start(self.nat)
        resp = self.events(sid, [{"type": "segment_listened", "segment_index": 5}])  # 4 ta segment bor
        self.assertEqual(resp.status_code, 400)
        resp = self.events(sid, [{"type": "dance", "segment_index": 1}])
        self.assertEqual(resp.status_code, 400)
        resp = self.client.post("/api/v1/shadowing/sessions", {"video_id": 99999}, format="json")
        self.assertEqual(resp.status_code, 404)

        other = APIClient()
        other.force_authenticate(get_user_model().objects.create_user("vali", password="secret123"))
        resp = other.post(f"/api/v1/shadowing/sessions/{sid}/events",
                          {"events": [{"type": "replay", "segment_index": 1}]}, format="json")
        self.assertEqual(resp.status_code, 404)
        resp = other.post(f"/api/v1/shadowing/sessions/{sid}/complete", format="json")
        self.assertEqual(resp.status_code, 404)

    def test_events_do_not_lower_completed(self):
        UserShadowingProgress.objects.create(user=self.user, video=self.coffee, current_segment_index=7,
                                             completed_segments=7, status="in_progress")
        sid = self.start(self.coffee)
        data = self.events(sid, [{"type": "segment_repeated", "segment_index": 2}]).json()
        self.assertEqual(data["completed_segments"], 7)
        self.assertEqual(data["current_segment_index"], 2)

    # --- Bosh sahifa kartasi --------------------------------------------------------------------------------
    def test_home_card(self):
        card = home_card(self.user)
        self.assertEqual(card["video_id"], self.cc.id)  # hali mashq yo'q → tavsiya etilgan
        self.assertEqual(set(card), {"video_id", "title", "level", "completed_segments", "segments_count",
                                     "estimated_minutes", "cover_url", "orientation"})
        self.assertEqual(card["completed_segments"], 0)
        self.assertEqual(card["cover_url"], self.cc.cover.url)  # request yo'q → nisbiy

        UserShadowingProgress.objects.create(user=self.user, video=self.coffee, completed_segments=3,
                                             status="in_progress", last_session_at=timezone.now())
        request = mock.Mock()
        request.build_absolute_uri = lambda url: "https://oydinov.uz" + url
        card = home_card(self.user, request)
        self.assertEqual(card["video_id"], self.coffee.id)
        self.assertEqual(card["completed_segments"], 3)
        self.assertEqual(card["segments_count"], 10)
        self.assertIsNone(card["cover_url"])
        self.assertEqual(card["orientation"], "landscape")

        self.coffee.is_published = False
        self.coffee.save()
        self.assertEqual(home_card(self.user, request)["video_id"], self.cc.id)
        self.assertTrue(home_card(self.user, request)["cover_url"].startswith("https://oydinov.uz/media/"))

    def test_home_card_none_without_videos(self):
        ShadowingVideo.objects.update(is_published=False)
        self.assertIsNone(home_card(self.user))
        data = self.client.get("/api/v1/shadowing/videos").json()
        self.assertEqual(data, {"resume": None, "portrait": [], "landscape": [],
                                "levels": [{"level": "Beginner", "count": 0}, {"level": "Intermediate", "count": 0},
                                           {"level": "Advanced", "count": 0}]})
