import json
import os
import shutil
import tempfile
from io import StringIO
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase, override_settings

from shadowing.models import Segment, ShadowingVideo
from shadowing.services import captions
from shadowing.services.importer import import_segments
from shadowing.services.seed import SEED_FILE, export_seed

PLAIN_STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
}

CAPTIONS = [
    {"text": "[Music]", "start": 0.0, "duration": 3.0},
    {"text": "Good morning! ", "start": 12.67, "duration": 1.66},
    {"text": "Can I get a coffee, please?", "start": 14.40, "duration": 3.07},
    {"text": "What type of coffee would you like?", "start": 21.95, "duration": 2.82},
    {"text": "I'll have a cappuccino, please. ", "start": 25.54, "duration": 2.94},
    {"text": "Thanks for watching, and please subscribe!", "start": 95.0, "duration": 3.0},
]


def unavailable(msg):
    return mock.Mock(side_effect=captions.TranscriptUnavailable(msg))


class ImportTests(TestCase):
    def setUp(self):
        self.video = ShadowingVideo.objects.create(youtube_id="9nq9ocivltk", clip_start_ms=12000, clip_end_ms=30000)

    def patch(self, manual=None, auto=None, stt=None, meta=None):
        def fetch(video_id, *, generated):
            source = auto if generated else manual
            if isinstance(source, Exception):
                raise source
            if source is None:
                raise captions.TranscriptUnavailable("yo'q")
            return source

        patches = [
            mock.patch.object(captions, "fetch_youtube_captions", side_effect=fetch),
            mock.patch.object(captions, "transcribe_with_stt",
                              side_effect=(lambda *a: stt) if stt else captions.TranscriptUnavailable("stt yo'q")),
            mock.patch.object(captions, "fetch_metadata",
                              return_value=meta or {"title": "Ordering at a Coffee Shop", "duration_sec": 112}),
        ]
        for p in patches:
            p.start()
            self.addCleanup(p.stop)

    def test_manual_captions_preferred_and_clip_applied(self):
        self.patch(manual=captions.RawTranscript("youtube_manual", snippets=CAPTIONS),
                   auto=captions.RawTranscript("youtube_auto", snippets=[{"text": "wrong", "start": 13, "duration": 1}]))
        result = import_segments(self.video)
        self.assertEqual(result.status, "imported")
        self.assertEqual(result.source, "youtube_manual")
        texts = list(self.video.segments.order_by("index").values_list("text", flat=True))
        self.assertEqual(texts, ["Good morning! Can I get a coffee, please?", "What type of coffee would you like?",
                                 "I'll have a cappuccino, please."])
        self.video.refresh_from_db()
        self.assertEqual(self.video.title, "Ordering at a Coffee Shop")  # metadata to'ldirildi
        self.assertEqual(self.video.duration_sec, 112)
        self.assertEqual(self.video.caption_source, "youtube_manual")
        self.assertIsNotNone(self.video.imported_at)
        self.assertEqual(self.video.segments.first().start_ms, 12670 - 150)

    def test_skip_existing_unless_force(self):
        Segment.objects.create(video=self.video, index=1, text="Edited by admin.", start_ms=1, end_ms=2)
        self.patch(manual=captions.RawTranscript("youtube_manual", snippets=CAPTIONS))
        result = import_segments(self.video)
        self.assertEqual(result.status, "skipped")
        self.assertEqual(self.video.segments.get().text, "Edited by admin.")
        result = import_segments(self.video, force=True)
        self.assertEqual(result.count, 3)
        self.assertFalse(self.video.segments.filter(text="Edited by admin.").exists())

    def test_falls_back_to_auto_then_stt(self):
        auto = captions.RawTranscript("youtube_auto", snippets=CAPTIONS)
        self.patch(manual=captions.TranscriptUnavailable("IpBlocked"), auto=auto)
        self.assertEqual(import_segments(self.video).source, "youtube_auto")

    def test_stt_fallback_builds_from_word_timestamps(self):
        words = [{"word": w, "start": 13 + i * 0.4, "end": 13.35 + i * 0.4}
                 for i, w in enumerate("Can I get a coffee, please? Sure, what size would you like?".split())]
        self.patch(stt=captions.RawTranscript("stt", words=words))
        result = import_segments(self.video)
        self.assertEqual(result.source, "stt")
        self.assertEqual(list(self.video.segments.values_list("text", flat=True)),
                         ["Can I get a coffee, please?", "Sure, what size would you like?"])

    def test_all_sources_fail(self):
        self.patch()
        result = import_segments(self.video)
        self.assertEqual(result.status, "failed")
        self.assertIn("stt", result.message)
        self.video.refresh_from_db()
        self.assertIn("youtube_manual", self.video.import_log)
        self.assertFalse(self.video.segments.exists())

    @override_settings(STORAGES=PLAIN_STORAGES)
    def test_management_command_and_admin_action(self):
        self.patch(manual=captions.RawTranscript("youtube_manual", snippets=CAPTIONS))
        out = StringIO()
        call_command("import_segments", self.video.id, stdout=out)
        self.assertIn("imported", out.getvalue())
        call_command("import_segments", "--all", stdout=out)
        self.assertIn("skipped", out.getvalue())
        with self.assertRaises(CommandError):
            call_command("import_segments", stdout=out)
        with self.assertRaises(CommandError):
            call_command("import_segments", 99999, stdout=out)

        admin = get_user_model().objects.create_superuser("boss", password="secret123")
        self.client.force_login(admin)
        resp = self.client.post("/admin/shadowing/shadowingvideo/", {
            "action": "reimport_force", "_selected_action": [self.video.id]}, follow=True)
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "3 ta segment yaratildi")
        resp = self.client.get(f"/admin/shadowing/shadowingvideo/{self.video.id}/change/")
        self.assertContains(resp, "Good morning! Can I get a coffee, please?")
        self.assertEqual(self.client.get("/admin/shadowing/shadowingsession/").status_code, 200)
        self.assertEqual(self.client.get("/admin/shadowing/usershadowingprogress/").status_code, 200)


class SeedTests(TestCase):
    def setUp(self):
        self.media = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.media, ignore_errors=True)
        override = override_settings(MEDIA_ROOT=self.media)
        override.enable()
        self.addCleanup(override.disable)

    def seed(self, *args):
        out = StringIO()
        call_command("seed_shadowing", *args, stdout=out)
        return out.getvalue()

    def test_seed_file_quality(self):
        data = json.loads(SEED_FILE.read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(data["videos"]), 6)
        self.assertEqual(sum(1 for v in data["videos"] if v["is_featured"]), 1)
        for video in data["videos"]:
            self.assertIn(video["level"], ["Beginner", "Intermediate", "Advanced"])
            self.assertIn(video["orientation"], ["portrait", "landscape"])
            self.assertTrue(os.path.isfile(SEED_FILE.parent / "images" / video["cover"]), video["cover"])
            segments = video["segments"]
            self.assertTrue(8 <= len(segments) <= 15, video["title"])
            self.assertEqual([s["index"] for s in segments], list(range(1, len(segments) + 1)))
            for prev, seg in zip([None] + segments, segments):
                self.assertLess(seg["start_ms"], seg["end_ms"])
                self.assertTrue(seg["text"].strip())
                if prev:
                    self.assertLessEqual(prev["end_ms"], seg["start_ms"])

    @mock.patch.object(captions, "fetch_youtube_captions", side_effect=AssertionError("tarmoq ishlatilmasin"))
    @mock.patch.object(captions, "fetch_metadata", side_effect=AssertionError("tarmoq ishlatilmasin"))
    def test_seed_is_idempotent_and_offline(self, *_):
        data = json.loads(SEED_FILE.read_text(encoding="utf-8"))
        total_segments = sum(len(v["segments"]) for v in data["videos"])

        out = self.seed()
        self.assertIn(f"{len(data['videos'])} ta yangi video", out)
        self.assertEqual(ShadowingVideo.objects.count(), len(data["videos"]))
        self.assertEqual(Segment.objects.count(), total_segments)
        self.assertTrue(ShadowingVideo.objects.filter(is_featured=True, is_published=True).exists())
        video = ShadowingVideo.objects.get(youtube_id=data["videos"][0]["youtube_id"])
        self.assertTrue(video.cover.name.startswith("shadowing/"))
        self.assertTrue(os.path.isfile(video.cover.path))

        # admin tahriri ikkinchi ishga tushirishda saqlanadi
        Segment.objects.filter(video=video, index=1).update(text="Admin edited.")
        ShadowingVideo.objects.filter(pk=video.pk).update(title="Admin title")
        out = self.seed()
        self.assertIn("0 ta yangi video", out)
        self.assertEqual(ShadowingVideo.objects.count(), len(data["videos"]))
        self.assertEqual(Segment.objects.count(), total_segments)
        self.assertEqual(len(os.listdir(os.path.join(self.media, "shadowing"))), len(data["videos"]))
        video.refresh_from_db()
        self.assertEqual(video.title, "Admin title")
        self.assertEqual(video.segments.get(index=1).text, "Admin edited.")

        self.seed("--update")
        video.refresh_from_db()
        self.assertEqual(video.title, data["videos"][0]["title"])
        self.assertEqual(video.segments.get(index=1).text, data["videos"][0]["segments"][0]["text"])
        self.assertEqual(Segment.objects.count(), total_segments)

    def test_export_roundtrip(self):
        self.seed()
        target = os.path.join(self.media, "export.json")
        _, count = export_seed(output=target)
        exported = json.loads(open(target, encoding="utf-8").read())
        original = json.loads(SEED_FILE.read_text(encoding="utf-8"))
        self.assertEqual(count, len(original["videos"]))
        self.assertEqual([v["segments"] for v in exported["videos"]], [v["segments"] for v in original["videos"]])
