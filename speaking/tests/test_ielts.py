"""Erkin suhbat va IELTS imtihoni: savollar bazasi, qismlar ketma-ketligi, IELTS formatidagi baho."""
import random
from datetime import timedelta
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import TestCase, override_settings
from django.utils import timezone
from rest_framework.test import APIClient

from speaking import prompts
from speaking.models import Conversation, IeltsQuestion, IeltsTopic, Topic, Turn
from speaking.services import ielts
from speaking.services.llm.claude import _topic_block
from speaking.services.usage import used_seconds_today

LONG_ANSWER = "I think it is really important for me because I do it almost every day with my friends."
URL = "/api/v1/speaking/conversations/"


def analysis(sections):
    return {
        "sections": sections, "coherence_uz": "c", "lexical_uz": "l", "grammar_uz": "g", "errors": [],
        "new_vocabulary": [], "strengths_uz": ["a"], "next_steps_uz": ["b"], "summary_uz": "Yaxshi",
    }


class IeltsBankTests(TestCase):
    def test_bank_is_loaded_by_migration(self):
        part1 = IeltsTopic.objects.filter(part=1)
        cards = IeltsTopic.objects.filter(part=2)
        self.assertGreaterEqual(part1.count(), 30)
        self.assertEqual(part1.filter(is_opening=True).count(), 3)
        self.assertGreaterEqual(cards.count(), 30)
        for topic in part1:
            self.assertGreaterEqual(topic.questions.filter(part=1).count(), 5, topic.title)
        for card in cards:
            self.assertTrue(card.cue_card.startswith("Describe"), card.title)
            self.assertEqual(len(card.cue_points), 4, card.title)
            self.assertTrue(card.theme, card.title)
            self.assertGreaterEqual(card.questions.filter(part=2).count(), 1, card.title)
            self.assertGreaterEqual(card.questions.filter(part=3).count(), 5, card.title)

    def test_loading_twice_adds_nothing(self):
        from speaking.seed import ielts_bank

        self.assertEqual(ielts_bank.load(IeltsTopic, IeltsQuestion), (0, 0))

    def test_plan_follows_the_exam_and_avoids_recent_topics(self):
        user = get_user_model().objects.create_user("vali", password="secret123")
        plan = ielts.build_plan(user, random.Random(7))
        steps = plan["steps"]
        self.assertEqual([s["part"] for s in steps], [1] * 11 + [2] * 2 + [3] * 5)
        self.assertEqual([s["type"] for s in steps if s["part"] == 2], ["long", "answer"])
        self.assertTrue(steps[0]["text"].startswith("Hello, and welcome to your speaking test."))
        opening_topic = IeltsTopic.objects.get(pk=plan["topics"][0])
        self.assertTrue(opening_topic.is_opening)
        self.assertIn(f"Let's talk about {opening_topic.title}.", steps[0]["text"])
        card = IeltsTopic.objects.get(pk=plan["topics"][-1])
        self.assertEqual(plan["cue"], {"prompt": card.cue_card, "points": card.cue_points})
        self.assertIn(card.cue_card, steps[11]["text"])
        self.assertIn(f"Let's consider {card.theme}.", steps[13]["text"])
        # Part 3 savollari shu kartochkaniki
        own = set(card.questions.filter(part=3).values_list("text", flat=True))
        self.assertTrue(all(s["text"] in own for s in steps[14:]))

        # keyingi imtihonda shu mavzular qayta tushmaydi
        Conversation.objects.create(user=user, kind="ielts", plan=plan)
        for seed in range(5):
            again = ielts.build_plan(user, random.Random(seed))
            self.assertFalse(set(again["topics"]) & set(plan["topics"]), seed)

    def test_draws_differ(self):
        user = get_user_model().objects.create_user("vali", password="secret123")
        cards = {ielts.build_plan(user, random.Random(seed))["topics"][-1] for seed in range(12)}
        self.assertGreater(len(cards), 4)


@override_settings(CELERY_TASK_ALWAYS_EAGER=True)
class IeltsFlowTests(TestCase):
    def setUp(self):
        cache.clear()
        self.user = get_user_model().objects.create_user("ali", password="secret123")
        self.client = APIClient()
        self.client.force_authenticate(self.user)
        # imtihonchi qarori (AI): bu testlarda har gap javob deb olinadi; so'rovlar test_examiner.py'da
        patcher = mock.patch("speaking.services.llm.claude.ClaudeLLM.examiner_decision",
                             return_value=({"action": "answer", "say": ""}, 5))
        patcher.start()
        self.addCleanup(patcher.stop)

    def start(self):
        resp = self.client.post(URL, {"kind": "ielts"}, format="json")
        self.assertEqual(resp.status_code, 201, resp.content)
        return resp.json()

    def say(self, cid, text=LONG_ANSWER):
        resp = self.client.post(f"{URL}{cid}/turns/", {"text": text, "audio_seconds": 6}, format="json")
        self.assertEqual(resp.status_code, 201, resp.content)
        return resp.json()

    def next_part(self, cid):
        resp = self.client.post(f"{URL}{cid}/next-part/")
        self.assertEqual(resp.status_code, 201, resp.content)
        return resp.json()

    @mock.patch("speaking.services.llm.claude.ClaudeLLM.analyze_transcript")
    @mock.patch("speaking.services.llm.claude.ClaudeLLM.chat_reply")
    def test_full_test_part_by_part(self, chat, analyze):
        analyze.return_value = analysis([
            {"part": 1, "coherence": 6, "lexical": 6, "grammar": 6, "comment_uz": "bir"},
            {"part": 2, "coherence": 7, "lexical": 6.5, "grammar": 6, "comment_uz": "ikki"},
            {"part": 3, "coherence": 5.5, "lexical": 5.5, "grammar": 5, "comment_uz": "uch"},
        ])
        body = self.start()
        cid = body["id"]
        self.assertEqual((body["kind"], body["title"], body["topic"]), ("ielts", "IELTS Speaking", None))
        self.assertEqual(body["turns"][0]["part"], 1)
        self.assertEqual(body["ielts"], {
            "part": 1, "stage": "answer", "next_part": None, "question": 1, "questions": 11,
            "cue_card": None, "prep_seconds": 0, "speak_seconds": 0,
        })
        plan = Conversation.objects.get(pk=cid).plan

        # Part 1: 11 ta savol, keyingi savol darhol rejadan keladi
        for number in range(1, 11):
            body = self.say(cid)
            self.assertEqual(body["ai_turn"]["text"], plan["steps"][number]["text"])
            self.assertEqual((body["user_turn"]["part"], body["ai_turn"]["part"]), (1, 1))
            self.assertEqual((body["ielts"]["stage"], body["ielts"]["question"]), ("answer", number + 1))
        body = self.say(cid)
        self.assertEqual(body["ai_turn"]["text"], "Thank you. That is the end of Part 1.")
        self.assertEqual((body["ielts"]["stage"], body["ielts"]["part"], body["ielts"]["next_part"]),
                         ("part_done", 1, 2))
        self.assertEqual(body["status"], "active")
        # qism orasida javob kutilmaydi
        resp = self.client.post(f"{URL}{cid}/turns/", {"text": LONG_ANSWER}, format="json")
        self.assertEqual((resp.status_code, resp.json()["code"]), (409, "ielts_not_expected"))

        # Part 2: kartochka, 1 daqiqa tayyorgarlik, 2 daqiqagacha gapirish
        body = self.next_part(cid)
        self.assertTrue(body["ai_turn"]["text"].startswith("Now I'm going to give you a topic"))
        self.assertEqual(body["ai_turn"]["part"], 2)
        self.assertEqual(body["ielts"], {
            "part": 2, "stage": "long", "next_part": None, "question": 1, "questions": 2,
            "cue_card": plan["cue"], "prep_seconds": 60, "speak_seconds": 120,
        })
        resp = self.client.post(f"{URL}{cid}/next-part/")  # ikki marta bosib bo'lmaydi
        self.assertEqual((resp.status_code, resp.json()["code"]), (409, "ielts_not_expected"))
        # juda qisqa gapirsa imtihonchi yana so'raydi (tayyorgarliksiz)
        body = self.say(cid, "It was a good book.")
        self.assertEqual(body["ai_turn"]["text"], "Can you tell me anything more about that?")
        self.assertEqual((body["ielts"]["stage"], body["ielts"]["prep_seconds"]), ("long", 0))
        body = self.say(cid, "I liked it.")
        self.assertEqual(body["ai_turn"]["text"], "Thank you. " + plan["steps"][12]["text"])
        self.assertEqual((body["ielts"]["stage"], body["ielts"]["cue_card"]), ("answer", None))
        body = self.say(cid)
        self.assertEqual(body["ai_turn"]["text"], "Thank you. That is the end of Part 2.")
        self.assertEqual((body["ielts"]["stage"], body["ielts"]["next_part"]), ("part_done", 3))

        # Part 3: shu mavzudagi muhokama; oxirgi javobdan keyin baholash o'zi boshlanadi
        body = self.next_part(cid)
        self.assertTrue(body["ai_turn"]["text"].startswith("We've been talking about"))
        for number in range(14, 18):
            body = self.say(cid)
            self.assertEqual(body["ai_turn"]["text"], plan["steps"][number]["text"])
        with self.captureOnCommitCallbacks(execute=True):
            body = self.say(cid)
        self.assertEqual(body["ai_turn"]["text"], "Thank you very much. That is the end of the speaking test.")
        self.assertEqual((body["status"], body["ielts"]["stage"]), ("report_pending", "finished"))
        chat.assert_not_called()  # imtihonchi gaplarini AI yozmaydi: savollar tayyor

        # natija IELTS formatida: qismlar bo'yicha va umumiy ball
        prompt = analyze.call_args.args[1]
        self.assertIn("mock IELTS Speaking test", prompt)
        self.assertIn("part = 1, 2, 3", prompt)
        self.assertIn("=== Part 2 (long turn on a cue card) ===", prompt)
        self.assertIn(f"Cue card: {plan['cue']['prompt']}", prompt)
        self.assertIn("EXAMINER: Thank you. That is the end of Part 1.", prompt)
        self.assertNotIn("asked to hear a question again", prompt)  # bunday so'rov bo'lmagan
        report = self.client.get(f"{URL}{cid}/report/").json()["report"]
        self.assertEqual((report["format"], report["kind"]), ("ielts", "ielts"))
        self.assertEqual([(p["part"], p["band"], p["comment_uz"]) for p in report["parts"]],
                         [(1, 6.0, "bir"), (2, 6.5, "ikki"), (3, 5.5, "uch")])
        self.assertEqual([(c["key"], c["band"]) for c in report["criteria"]],
                         [("coherence", 6.0), ("lexical", 6.0), ("grammar", 5.5)])
        self.assertEqual(report["overall_band"], 6.0)
        self.assertIn("Talaffuz baholanmaydi", report["disclaimer_uz"])

        item = self.client.get(URL + "?days=30").json()[0]
        self.assertEqual((item["kind"], item["title"], item["band"], item["parts"], item["status"]),
                         ("ielts", "IELTS Speaking", 6.0, [1, 2, 3], "ready"))
        detail = self.client.get(f"{URL}{cid}/").json()
        self.assertEqual(detail["ielts"]["stage"], "finished")

    def test_short_answer_gets_one_follow_up(self):
        cid = self.start()["id"]
        body = self.say(cid, "Yes, I do.")
        self.assertIn(body["ai_turn"]["text"], ielts.PROBES[1])
        self.assertEqual(body["ielts"]["question"], 1)  # o'sha savolda qoladi
        body = self.say(cid, "Because I like.")
        self.assertEqual(body["ai_turn"]["text"], Conversation.objects.get(pk=cid).plan["steps"][1]["text"])
        self.assertEqual(body["ielts"]["question"], 2)

    @mock.patch("speaking.services.llm.claude.ClaudeLLM.analyze_transcript")
    def test_can_stop_after_a_part_and_be_assessed(self, analyze):
        analyze.return_value = analysis([{"part": 1, "coherence": 5, "lexical": 5, "grammar": 4.5, "comment_uz": "x"}])
        cid = self.start()["id"]
        for _ in range(11):
            body = self.say(cid)
        self.assertEqual(body["ielts"]["stage"], "part_done")
        with self.captureOnCommitCallbacks(execute=True):
            self.assertEqual(self.client.post(f"{URL}{cid}/finish/").status_code, 202)
        prompt = analyze.call_args.args[1]
        self.assertIn("part = 1.", prompt)
        self.assertNotIn("=== Part 2", prompt)
        report = self.client.get(f"{URL}{cid}/report/").json()["report"]
        self.assertEqual([(p["part"], p["band"]) for p in report["parts"]], [(1, 5.0)])
        self.assertEqual(report["overall_band"], 5.0)
        resp = self.client.post(f"{URL}{cid}/next-part/")
        self.assertEqual(resp.json()["code"], "conversation_closed")

    def test_empty_bank(self):
        IeltsTopic.objects.all().delete()
        resp = self.client.post(URL, {"kind": "ielts"}, format="json")
        self.assertEqual((resp.status_code, resp.json()["code"]), (503, "ielts_unavailable"))
        self.assertFalse(Conversation.objects.exists())


class FreeTalkTests(TestCase):
    def setUp(self):
        cache.clear()
        self.user = get_user_model().objects.create_user("ali", password="secret123")
        self.client = APIClient()
        self.client.force_authenticate(self.user)

    @mock.patch("speaking.services.llm.claude.ClaudeLLM.chat_reply", return_value=("Sounds fun! Who with?", 600))
    def test_free_talk_has_no_topic(self, chat):
        resp = self.client.post(URL, {"kind": "free"}, format="json")
        self.assertEqual(resp.status_code, 201, resp.content)
        body = resp.json()
        self.assertEqual((body["kind"], body["title"], body["topic"], body["ielts"]),
                         ("free", "Erkin suhbat", None, None))
        self.assertIn(body["turns"][0]["text"], prompts.FREE_OPENERS)
        resp = self.client.post(f"{URL}{body['id']}/turns/", {"text": "I went fishing yesterday."}, format="json")
        self.assertEqual(resp.status_code, 201, resp.content)
        self.assertEqual(resp.json()["ai_turn"]["text"], "Sounds fun! Who with?")
        self.assertIsNone(resp.json()["ielts"])
        conversation = chat.call_args.args[0]
        block = _topic_block(conversation)
        self.assertIn("there is no set topic", block)
        self.assertIn("speech recogniser", block)  # o'xshash so'z bilan almashgan so'zlarga e'tibor berilmaydi

    def test_old_clients_still_start_by_topic(self):
        topic = Topic.objects.create(title_en="Travel", title_uz="Sayohat", opening_line="Hi! Where did you go?")
        body = self.client.post(URL, {"topic_id": topic.id}, format="json").json()
        self.assertEqual((body["kind"], body["title"], body["topic"]["title_en"]), ("free", "Sayohat", "Travel"))
        self.assertEqual(body["turns"][0]["text"], "Hi! Where did you go?")
        block = _topic_block(Conversation.objects.get(pk=body["id"]))
        self.assertIn("Conversation topic: Travel", block)
        self.assertIn("speech recogniser", block)

    def test_kind_is_required(self):
        resp = self.client.post(URL, {}, format="json")
        self.assertEqual(resp.status_code, 400)
        resp = self.client.post(URL, {"kind": "exam"}, format="json")
        self.assertEqual(resp.status_code, 400)

    def test_history_can_be_limited_to_last_days(self):
        recent = Conversation.objects.create(user=self.user, kind="free")
        old = Conversation.objects.create(user=self.user, kind="ielts",
                                          started_at=timezone.now() - timedelta(days=40))
        self.assertEqual([c["id"] for c in self.client.get(URL + "?days=30").json()], [recent.id])
        self.assertEqual({c["id"] for c in self.client.get(URL).json()}, {recent.id, old.id})
        self.assertEqual(len(self.client.get(URL + "?days=abc").json()), 2)

    def test_device_turns_count_towards_daily_limit_in_any_mode(self):
        for mode in ("A", "B"):
            conv = Conversation.objects.create(user=self.user, kind="free", mode=mode)
            Turn.objects.create(conversation=conv, order=1, role="user", text="x", audio_seconds=10,
                                stt_provider="device")
        live = Conversation.objects.create(user=self.user, kind="free", mode="B", live_seconds=30)
        Turn.objects.create(conversation=live, order=1, role="user", text="x", audio_seconds=7, stt_provider="groq")
        self.assertEqual(used_seconds_today(self.user), 50)
