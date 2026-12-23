import io
import shutil
import tempfile
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import TestCase, override_settings
from rest_framework.test import APIClient

from speaking import errors
from speaking.models import AISettings, Conversation, CostLog, Topic, Turn
from speaking.services.stt.base import STTError, STTResult, Word
from speaking.services.stt import router

MEDIA = tempfile.mkdtemp()


def fake_audio():
    f = io.BytesIO(b"\x00" * 2048)
    f.name = "turn.m4a"
    return f


def analysis(sections, **extra):
    """Claude qaytaradigan hisobot (IELTS formatida) namunasi."""
    return {
        "sections": sections, "coherence_uz": "Fikr ochilgan", "lexical_uz": "So'z yetarli", "grammar_uz": "Xato bor",
        "errors": [], "new_vocabulary": [], "strengths_uz": ["a"], "next_steps_uz": ["b"], "summary_uz": "Yaxshi",
        **extra,
    }


@override_settings(MEDIA_ROOT=MEDIA, CELERY_TASK_ALWAYS_EAGER=True, LAPTOP_STT_SECRET="x" * 30, GROQ_API_KEY="g")
class ApiFlowTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(MEDIA, ignore_errors=True)

    def setUp(self):
        cache.clear()
        self.user = get_user_model().objects.create_user("ali", password="secret123")
        self.client = APIClient()
        self.client.force_authenticate(self.user)
        self.topic = Topic.objects.create(title_en="Travel", title_uz="Sayohat", opening_line="Hi! Where did you go?")
        Topic.objects.create(title_en="Hidden", title_uz="Yashirin", opening_line="x", is_active=False)
        # Quyidagi testlarning ko'pi noutbuk-birinchi tartibni tekshiradi; Groq-birinchi alohida test qilinadi
        cfg = AISettings.load()
        cfg.chat_stt_cloud_first = False
        cfg.save()

    def start(self):
        resp = self.client.post("/api/v1/speaking/conversations/", {"topic_id": self.topic.id}, format="json")
        self.assertEqual(resp.status_code, 201)
        return resp.json()["id"]

    def test_topics_only_active(self):
        resp = self.client.get("/api/v1/speaking/topics/")
        self.assertEqual([t["title_en"] for t in resp.json()], ["Travel"])

    def test_start_returns_opening_line(self):
        resp = self.client.post("/api/v1/speaking/conversations/", {"topic_id": self.topic.id}, format="json")
        self.assertEqual(resp.json()["turns"][0], {**resp.json()["turns"][0], "role": "ai", "text": "Hi! Where did you go?"})

    @mock.patch("speaking.views.audio_duration", return_value=3.0)
    @mock.patch("speaking.services.llm.claude.ClaudeLLM.chat_reply", return_value=("Oh, you went to the park?", 900))
    @mock.patch("speaking.services.stt.router.LAPTOP.transcribe")
    def test_turn_uses_laptop(self, laptop, _llm, _dur):
        laptop.return_value = STTResult(text="I goed to park", words=[], duration=3.0, provider="laptop", elapsed_ms=500)
        cid = self.start()
        resp = self.client.post(f"/api/v1/speaking/conversations/{cid}/turns/", {"audio": fake_audio()},
                                format="multipart")
        self.assertEqual(resp.status_code, 201, resp.content)
        body = resp.json()
        self.assertEqual(body["user_turn"]["text"], "I goed to park")
        self.assertEqual(body["user_turn"]["stt_provider"], "laptop")
        self.assertEqual(body["ai_turn"]["order"], 2)
        self.assertEqual(body["usage"]["daily_limit_seconds"], 1800)
        self.assertTrue(Turn.objects.get(order=1, conversation_id=cid).audio)

    @mock.patch("speaking.views.audio_duration", return_value=3.0)
    @mock.patch("speaking.services.llm.claude.ClaudeLLM.chat_reply", return_value=("Nice!", 900))
    @mock.patch("speaking.services.stt.groq.GroqWhisperProvider.transcribe")
    @mock.patch("speaking.services.stt.router.LAPTOP.transcribe")
    def test_default_cloud_first_for_both_modes(self, laptop, groq, _llm, _dur):
        """Standart: suhbat gaplari avval Groq'ga (tez); B (qo'llarsiz) rejim ham shu endpoint'dan foydalanadi."""
        cfg = AISettings.load()
        cfg.chat_stt_cloud_first = True
        cfg.save()
        groq.return_value = STTResult(text="hello", duration=3.0, provider="groq", model="whisper-large-v3-turbo")
        for mode in ("A", "B"):
            cid = self.client.post("/api/v1/speaking/conversations/", {"topic_id": self.topic.id, "mode": mode},
                                   format="json").json()["id"]
            resp = self.client.post(f"/api/v1/speaking/conversations/{cid}/turns/", {"audio": fake_audio()},
                                    format="multipart")
            self.assertEqual(resp.status_code, 201, resp.content)
            self.assertEqual(resp.json()["user_turn"]["stt_provider"], "groq")
            self.assertEqual(resp.json()["ai_turn"]["text"], "Nice!")
        laptop.assert_not_called()

    @mock.patch("speaking.views.audio_duration", return_value=3.0)
    @mock.patch("speaking.services.llm.claude.ClaudeLLM.chat_reply", return_value=("Nice!", 900))
    @mock.patch("speaking.services.stt.groq.GroqWhisperProvider.transcribe")
    @mock.patch("speaking.services.stt.router.LAPTOP.transcribe", side_effect=STTError("timeout"))
    def test_falls_back_to_groq_and_marks_laptop_offline(self, _laptop, groq, _llm, _dur):
        groq.return_value = STTResult(text="hello", duration=3.0, provider="groq", model="whisper-large-v3-turbo")
        cid = self.start()
        resp = self.client.post(f"/api/v1/speaking/conversations/{cid}/turns/", {"audio": fake_audio()},
                                format="multipart")
        self.assertEqual(resp.status_code, 201, resp.content)
        self.assertEqual(resp.json()["user_turn"]["stt_provider"], "groq")
        self.assertFalse(router.laptop_available(AISettings.load()))
        self.assertTrue(CostLog.objects.filter(provider="laptop", success=False).exists())
        self.assertTrue(CostLog.objects.filter(provider="groq", success=True, cost_usd__gt=0).exists())

    @mock.patch("speaking.views.audio_duration", return_value=3.0)
    @mock.patch("speaking.services.stt.groq.GroqWhisperProvider.transcribe", side_effect=STTError("down"))
    @mock.patch("speaking.services.stt.router.LAPTOP.transcribe", side_effect=STTError("down"))
    def test_all_stt_down_returns_uzbek_error(self, _l, groq, _d):
        cid = self.start()
        resp = self.client.post(f"/api/v1/speaking/conversations/{cid}/turns/", {"audio": fake_audio()},
                                format="multipart")
        self.assertEqual(resp.status_code, 503)
        self.assertEqual(resp.json()["code"], "stt_unavailable")
        self.assertEqual(groq.call_count, 2)  # bir marta qayta urinadi

    @mock.patch("speaking.services.stt.groq.GroqWhisperProvider.transcribe")
    @mock.patch("speaking.services.stt.router.LAPTOP.transcribe")
    @mock.patch("speaking.services.llm.claude.ClaudeLLM.chat_reply", return_value=("Oh, you went to the park?", 700))
    def test_text_turn_from_device_skips_stt(self, llm, laptop, groq):
        """Telefon nutqni o'zi matnga aylantirgan: server faqat Claude'ga boradi, audio saqlanmaydi."""
        cid = self.start()
        resp = self.client.post(
            f"/api/v1/speaking/conversations/{cid}/turns/",
            {"text": "  I goed   to park. ", "audio_seconds": 2.4,
             "words": [{"text": "I", "start": 0.2, "end": 0.4}, {"text": "goed", "start": 0.45, "end": 0.9},
                       {"text": "to", "start": 1.6, "end": 1.7}, {"text": "park.", "start": 1.7, "end": 2.2},
                       {"text": "", "start": 3, "end": 4}, {"start": 1}, "junk",
                       {"text": "x", "start": 5, "end": 4}]},
            format="json")
        self.assertEqual(resp.status_code, 201, resp.content)
        body = resp.json()
        self.assertEqual(body["user_turn"]["text"], "I goed to park.")
        self.assertEqual(body["user_turn"]["stt_provider"], "device")
        self.assertEqual(body["user_turn"]["audio_seconds"], 2.4)
        self.assertEqual(body["ai_turn"]["text"], "Oh, you went to the park?")
        self.assertEqual(body["usage"]["used_seconds_today"], 2)
        laptop.assert_not_called()
        groq.assert_not_called()
        self.assertEqual(llm.call_args.args[1][-1].text, "I goed to park.")  # Claude'ga shu matn boradi
        turn = Turn.objects.get(conversation_id=cid, order=1)
        self.assertFalse(turn.audio)
        self.assertEqual(turn.verbatim_text, "I goed to park.")
        self.assertEqual(turn.verbatim_provider, "device")
        self.assertEqual([w["word"] for w in turn.verbatim_words], ["I", "goed", "to", "park."])
        self.assertEqual(Conversation.objects.get(pk=cid).total_audio_seconds, 2.4)

    @mock.patch("speaking.services.llm.claude.ClaudeLLM.chat_reply", return_value=("Nice!", 700))
    def test_text_turn_validation(self, _llm):
        cid = self.start()
        url = f"/api/v1/speaking/conversations/{cid}/turns/"
        resp = self.client.post(url, {"text": "   "}, format="json")
        self.assertEqual((resp.status_code, resp.json()["code"]), (400, "audio_too_short"))
        self.assertFalse(Turn.objects.filter(conversation_id=cid, role="user").exists())
        # vaqt yuborilmasa so'zlar sonidan taxmin qilinadi; bema'ni qiymat chegaralanadi
        resp = self.client.post(url, {"text": "one two three four five"}, format="json")
        self.assertEqual(resp.json()["user_turn"]["audio_seconds"], 2.0)
        resp = self.client.post(url, {"text": "hello", "audio_seconds": 99999}, format="json")
        self.assertEqual(resp.json()["user_turn"]["audio_seconds"], 0.5)
        resp = self.client.post(url, {"text": "hello", "audio_seconds": 4000}, format="json")
        self.assertEqual(resp.json()["user_turn"]["audio_seconds"], 300.0)
        resp = self.client.post(url, {"text": "x" * 5000, "audio_seconds": "nan", "words": "oops"}, format="json")
        self.assertEqual(resp.status_code, 201, resp.content)
        self.assertEqual(len(resp.json()["user_turn"]["text"]), 4000)

    def test_text_turn_respects_daily_limit_and_closed_conversation(self):
        cid = self.start()
        url = f"/api/v1/speaking/conversations/{cid}/turns/"
        conv = Conversation.objects.get(pk=cid)
        Turn.objects.create(conversation=conv, order=1, role="user", text="x", audio_seconds=1800)
        resp = self.client.post(url, {"text": "hello there"}, format="json")
        self.assertEqual((resp.status_code, resp.json()["code"]), (429, "daily_limit_reached"))
        Conversation.objects.filter(pk=cid).update(status=Conversation.Status.READY)
        resp = self.client.post(url, {"text": "hello there"}, format="json")
        self.assertEqual(resp.json()["code"], "conversation_closed")

    @mock.patch("speaking.services.stt.groq.GroqWhisperProvider.transcribe")
    @mock.patch("speaking.services.stt.router.LAPTOP.transcribe")
    @mock.patch("speaking.services.llm.claude.ClaudeLLM.analyze_transcript")
    @mock.patch("speaking.services.llm.claude.ClaudeLLM.chat_reply", return_value=("Oh, you went?", 700))
    def test_report_for_device_turns_needs_no_stt(self, _llm, analyze, laptop, groq):
        analyze.return_value = analysis(
            [{"part": 0, "coherence": 6, "lexical": 5.5, "grammar": 5, "comment_uz": "Qisqa suhbat"}])
        cid = self.start()
        words = [{"text": "Um,", "start": 0.0, "end": 0.3}, {"text": "I", "start": 0.5, "end": 0.6},
                 {"text": "goed", "start": 0.6, "end": 1.0}, {"text": "home.", "start": 2.0, "end": 2.4}]
        resp = self.client.post(f"/api/v1/speaking/conversations/{cid}/turns/",
                                {"text": "Um, I goed home.", "audio_seconds": 2.4, "words": words}, format="json")
        self.assertEqual(resp.status_code, 201, resp.content)
        with self.captureOnCommitCallbacks(execute=True):
            self.assertEqual(self.client.post(f"/api/v1/speaking/conversations/{cid}/finish/").status_code, 202)
        resp = self.client.get(f"/api/v1/speaking/conversations/{cid}/report/")
        self.assertEqual(resp.status_code, 200, resp.content)
        report = resp.json()["report"]
        self.assertEqual(report["format"], "ielts")
        # mezonlar baholovchi qo'yganidek; umumiy ball: (6 + 5.5 + 5) / 3 = 5.5, +0.25 qo'shimcha -> 5.75 -> 6.0
        self.assertEqual(report["overall_band"], 6.0)
        self.assertEqual(report["band_allowance"], 0.25)
        self.assertIn("foydangizga yaxlitlanadi", report["disclaimer_uz"])
        self.assertEqual([(c["key"], c["band"]) for c in report["criteria"]],
                         [("coherence", 6.0), ("lexical", 5.5), ("grammar", 5.0)])
        self.assertEqual(report["parts"], [])  # erkin suhbatda qismlar yo'q
        self.assertNotIn("fluency", report)  # tezlik, pauza kabi o'lchovlar yo'q
        self.assertIn("LEARNER: Um, I goed home.", analyze.call_args.args[1])
        self.assertIn("part = 0", analyze.call_args.args[1])
        laptop.assert_not_called()
        groq.assert_not_called()

    @mock.patch("speaking.views.audio_duration", return_value=75.0)
    def test_audio_too_long(self, _d):
        cid = self.start()
        resp = self.client.post(f"/api/v1/speaking/conversations/{cid}/turns/", {"audio": fake_audio()},
                                format="multipart")
        self.assertEqual(resp.status_code, 413)
        self.assertEqual(resp.json()["code"], "audio_too_long")

    def test_daily_limit(self):
        cid = self.start()
        Turn.objects.create(conversation_id=cid, order=1, role="user", text="x", audio_seconds=1800)
        resp = self.client.post(f"/api/v1/speaking/conversations/{cid}/turns/", {"audio": fake_audio()},
                                format="multipart")
        self.assertEqual(resp.status_code, 429)
        self.assertEqual(resp.json()["code"], "daily_limit_reached")

    @mock.patch("speaking.views.audio_duration", return_value=3.0)
    @mock.patch("speaking.services.stt.router.LAPTOP.transcribe")
    def test_ai_unavailable_does_not_save_turn(self, laptop, _d):
        laptop.return_value = STTResult(text="hello", duration=3.0, provider="laptop")
        cid = self.start()
        with mock.patch("speaking.services.llm.claude.ClaudeLLM.chat_reply", side_effect=errors.AIUnavailable()):
            resp = self.client.post(f"/api/v1/speaking/conversations/{cid}/turns/", {"audio": fake_audio()},
                                    format="multipart")
        self.assertEqual(resp.status_code, 503)
        self.assertEqual(resp.json()["code"], "ai_unavailable")
        self.assertEqual(Turn.objects.filter(conversation_id=cid).count(), 1)

    @mock.patch("speaking.services.llm.claude.ClaudeLLM.analyze_transcript")
    @mock.patch("speaking.services.stt.router.LAPTOP.transcribe")
    def test_finish_generates_report(self, laptop, analyze):
        AISettings.objects.filter(pk=1).update(report_stt_cloud_first=False)
        laptop.return_value = STTResult(
            text="um I goed", duration=2.0, provider="laptop",
            words=[Word("um", 0, 0.3, 0.8), Word("I", 0.5, 0.6, 0.9), Word("goed", 0.6, 1.0, 0.2)],
        )
        analyze.return_value = analysis(
            [{"part": 0, "coherence": 15, "lexical": 6.2, "grammar": "x", "comment_uz": ""}],
            errors=[{"type": "grammar", "turn_order": 1, "original": "I goed", "corrected": "I went",
                     "explanation_uz": "go -> went"},
                    {"type": "grammar", "turn_order": 1, "original": "ok", "corrected": "ok",
                     "explanation_uz": "-"}],
        )
        cid = self.start()
        conv = Conversation.objects.get(pk=cid)
        audio_turn = Turn(conversation=conv, order=1, role="user", text="I go", audio_seconds=2)
        audio_turn.audio.save("t.m4a", fake_audio(), save=True)
        Turn.objects.create(conversation=conv, order=2, role="ai", text="Oh, you went?")

        with self.captureOnCommitCallbacks(execute=True):
            resp = self.client.post(f"/api/v1/speaking/conversations/{cid}/finish/")
        self.assertEqual(resp.status_code, 202)
        resp = self.client.get(f"/api/v1/speaking/conversations/{cid}/report/")
        self.assertEqual(resp.status_code, 200, resp.content)
        report = resp.json()["report"]
        bands = {c["key"]: c["band"] for c in report["criteria"]}
        self.assertEqual(bands, {"coherence": 9.0, "lexical": 6.0, "grammar": 1.0})  # 1-9 oralig'ida, yarim ballar
        self.assertEqual(report["overall_band"], 5.5)  # (9 + 6 + 1) / 3 = 5.33, +0.25 -> 5.58 -> 5.5
        self.assertEqual(report["estimated_level"], "B2")
        self.assertNotIn("pronunciation", report)  # talaffuz baholanmaydi
        self.assertEqual(len(report["errors"]), 1)
        self.assertEqual(Conversation.objects.get(pk=cid).report.overall_band, 5.5)
        self.assertEqual(Turn.objects.get(pk=audio_turn.pk).verbatim_text, "um I goed")
        # tugagan suhbatga gap yuborib bo'lmaydi
        resp = self.client.post(f"/api/v1/speaking/conversations/{cid}/turns/", {"audio": fake_audio()},
                                format="multipart")
        self.assertEqual(resp.json()["code"], "conversation_closed")

    def test_finish_without_speech_discards_conversation(self):
        cid = self.start()
        with self.captureOnCommitCallbacks(execute=True):
            resp = self.client.post(f"/api/v1/speaking/conversations/{cid}/finish/")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json(), {"id": cid, "status": "discarded"})
        self.assertFalse(Conversation.objects.filter(pk=cid).exists())

    @mock.patch("speaking.tasks.generate_report.delay")
    def test_stale_conversations_are_closed(self, delay):
        from datetime import timedelta

        from django.utils import timezone

        from speaking.tasks import close_stale_conversations

        old = timezone.now() - timedelta(hours=2)
        spoke = Conversation.objects.get(pk=self.start())
        Turn.objects.create(conversation=spoke, order=1, role="user", text="I like trains")
        Turn.objects.filter(conversation=spoke).update(created_at=old)
        silent = Conversation.objects.get(pk=self.start())
        Turn.objects.filter(conversation=silent).update(created_at=old)
        Conversation.objects.filter(pk__in=[spoke.pk, silent.pk]).update(started_at=old)
        fresh = Conversation.objects.get(pk=self.start())  # hozir ochilgan suhbatga tegilmaydi

        self.assertEqual(close_stale_conversations(), (1, 1))
        spoke.refresh_from_db()
        self.assertEqual(spoke.status, Conversation.Status.REPORT_PENDING)
        self.assertIsNotNone(spoke.ended_at)
        delay.assert_called_once_with(spoke.pk)
        self.assertFalse(Conversation.objects.filter(pk=silent.pk).exists())
        fresh.refresh_from_db()
        self.assertEqual(fresh.status, Conversation.Status.ACTIVE)

    def test_other_users_conversation_is_hidden(self):
        cid = self.start()
        other = get_user_model().objects.create_user("vali", password="secret123")
        client = APIClient()
        client.force_authenticate(other)
        resp = client.get(f"/api/v1/speaking/conversations/{cid}/report/")
        self.assertEqual(resp.status_code, 404)
        self.assertEqual(resp.json()["code"], "not_found")

    def test_unauthenticated(self):
        resp = APIClient().get("/api/v1/speaking/topics/")
        self.assertEqual(resp.status_code, 401)
        self.assertEqual(resp.json()["code"], "not_authenticated")

    def test_live_unconfigured(self):
        # B (qo'llarsiz chat) LiveKit'siz ham ishlaydi; faqat eski jonli token berilmaydi
        resp = self.client.post("/api/v1/speaking/conversations/", {"topic_id": self.topic.id, "mode": "B"},
                                format="json")
        self.assertEqual(resp.status_code, 201)
        resp = self.client.post("/api/v1/speaking/live-token/", {"conversation_id": resp.json()["id"]},
                                format="json")
        self.assertEqual(resp.status_code, 503)
        self.assertEqual(resp.json()["code"], "live_unavailable")
        cid = self.start()  # A rejim suhbatiga jonli token berilmaydi
        resp = self.client.post("/api/v1/speaking/live-token/", {"conversation_id": cid}, format="json")
        self.assertEqual(resp.status_code, 400)
        self.assertEqual(resp.json()["code"], "live_wrong_mode")


@override_settings(MEDIA_ROOT=MEDIA)
class MediaAccessTests(TestCase):
    def test_audio_requires_staff(self):
        resp = self.client.get("/media/turns/2026/01/01/x.m4a")
        self.assertEqual(resp.status_code, 404)
