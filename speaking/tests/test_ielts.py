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
from speaking.models import Conversation, IeltsQuestion, IeltsTopic, PracticeTopic, Topic, Turn, UsageCarry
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
        card = IeltsTopic.objects.get(pk=plan["topics"][3])
        self.assertEqual(plan["cue"], {"prompt": card.cue_card, "points": card.cue_points})
        self.assertIn(card.cue_card, steps[11]["text"])

        # Hamma savol «Mavzular» bo'limidagi mavzulardan: har qadam o'z mashq mavzusini biladi
        chosen = {t.id: t for t in PracticeTopic.objects.filter(pk__in=plan["practice"]).select_related("bank")}
        self.assertEqual(len(chosen), 5)
        self.assertEqual([chosen[i].part for i in plan["practice"]], [1, 1, 1, 2, 3])
        self.assertEqual([s["t"] for s in steps], [plan["practice"][0]] * 3 + [plan["practice"][1]] * 4
                         + [plan["practice"][2]] * 4 + [plan["practice"][3]] * 2 + [plan["practice"][4]] * 5)
        for step in steps:
            topic = chosen[step["t"]]
            self.assertEqual(topic.part, step["part"])
            if step["type"] == "answer":
                own = set(topic.bank.questions.filter(part=step["part"]).values_list("text", flat=True))
                self.assertIn(step["q"], own)
        # Part 3: shu kartochkaning muhokamasi «Mavzular»da bo'lsa — o'sha, bo'lmasa boshqa Part 3 mavzusi
        talk = chosen[plan["practice"][4]]
        self.assertIn(f"Let's consider {talk.bank.theme}.", steps[13]["text"])
        if PracticeTopic.objects.filter(part=3, bank=card).exists():
            self.assertEqual(talk.bank_id, card.id)
            self.assertTrue(steps[13]["text"].startswith("We've been talking about"))
        else:
            self.assertTrue(steps[13]["text"].startswith("Now I'd like to discuss"))

        # keyingi imtihonda shu mavzular qayta tushmaydi
        Conversation.objects.create(user=user, kind="ielts", plan=plan)
        for seed in range(5):
            again = ielts.build_plan(user, random.Random(seed))
            self.assertFalse(set(again["topics"]) & set(plan["topics"]), seed)

    def test_draws_differ(self):
        user = get_user_model().objects.create_user("vali", password="secret123")
        cards = {ielts.build_plan(user, random.Random(seed))["topics"][3] for seed in range(12)}
        self.assertGreater(len(cards), 4)

    def test_part_three_follows_the_card_or_takes_another_topic(self):
        user = get_user_model().objects.create_user("vali", password="secret123")
        with_talk = set(PracticeTopic.objects.filter(part=3).values_list("bank_id", flat=True))
        seen = set()
        for seed in range(40):
            plan = ielts.build_plan(user, random.Random(seed))
            card_topic, talk = (PracticeTopic.objects.select_related("bank").get(pk=pk)
                                for pk in plan["practice"][3:5])
            same = card_topic.bank_id in with_talk
            seen.add(same)
            self.assertEqual(talk.bank_id == card_topic.bank_id, same)
            self.assertEqual(talk.part, 3)
        self.assertEqual(seen, {True, False})  # ikkala hol ham uchraydi

    def test_only_topics_of_the_topics_tab_are_used(self):
        user = get_user_model().objects.create_user("vali", password="secret123")
        part1 = PracticeTopic.objects.filter(part=1).order_by("id")
        keep = [part1.filter(bank__is_opening=True).first(), *part1.filter(bank__is_opening=False)[:2],
                PracticeTopic.objects.filter(part=2).order_by("id").first()]
        PracticeTopic.objects.exclude(pk__in=[t.pk for t in keep]).update(is_active=False)
        plan = ielts.build_plan(user, random.Random(1))
        self.assertEqual(sorted(plan["practice"]), sorted(t.pk for t in keep))  # Part 3 mavzusi yo'q: Part 3 bo'lmaydi
        self.assertEqual({s["part"] for s in plan["steps"]}, {1, 2})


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
        plan = Conversation.objects.get(pk=cid).plan
        self.assertEqual(body["ielts"], {
            "part": 1, "stage": "answer", "next_part": None, "question": 1, "questions": 11,
            "cue_card": None, "prep_seconds": 0, "speak_seconds": 0, "topic": plan["practice"][0],
        })
        # imtihonda ham so'zlar bor: tushgan mavzularniki, har biri o'z mavzusi belgisi bilan
        self.assertEqual({w["topic"] for w in body["hints"]["words"]}, set(plan["practice"]))
        self.assertEqual({w["topic"] for w in body["hints"]["collocations"]}, set(plan["practice"]))
        first = PracticeTopic.objects.get(pk=plan["practice"][0])
        self.assertEqual([w["text"] for w in body["hints"]["words"] if w["topic"] == first.id],
                         list(first.phrases.filter(kind="word").values_list("text", flat=True)))

        # Part 1: 11 ta savol, keyingi savol darhol rejadan keladi
        for number in range(1, 11):
            body = self.say(cid)
            self.assertEqual(body["ai_turn"]["text"], plan["steps"][number]["text"])
            self.assertEqual((body["user_turn"]["part"], body["ai_turn"]["part"]), (1, 1))
            self.assertEqual((body["ielts"]["stage"], body["ielts"]["question"]), ("answer", number + 1))
            self.assertEqual(body["ielts"]["topic"], plan["steps"][number]["t"])  # mavzu almashsa so'zlar ham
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
            "cue_card": plan["cue"], "prep_seconds": 60, "speak_seconds": 120, "topic": plan["practice"][3],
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
        # kartochkaning muhokamasi «Mavzular»da bo'lsa — o'sha, bo'lmasa boshqa Part 3 mavzusi
        self.assertTrue(body["ai_turn"]["text"].startswith(("We've been talking about", "Now I'd like to discuss")))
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
                         [(1, 6.5, "bir"), (2, 7.0, "ikki"), (3, 5.5, "uch")])  # qism bali: o'rtacha + 0.25
        self.assertEqual([(c["key"], c["band"]) for c in report["criteria"]],
                         [("coherence", 6.0), ("lexical", 6.0), ("grammar", 5.5)])  # mezonlar qo'shimchasiz
        self.assertEqual(report["overall_band"], 6.0)  # (6 + 6 + 5.5) / 3 = 5.83, +0.25 -> 6.08 -> 6.0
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

    # ---------------------------------------------------------------- «Qayta javob berish»

    def retry(self, cid):
        resp = self.client.post(f"{URL}{cid}/retry/")
        self.assertEqual(resp.status_code, 200, resp.content)
        return resp.json()

    def test_retry_takes_the_last_answer_back(self):
        body = self.start()
        cid = body["id"]
        plan = Conversation.objects.get(pk=cid).plan
        first_question = body["turns"][0]["text"]

        # hali javob yo'q: hech narsa o'zgarmaydi, ilova savolni qayta o'qiydi
        again = self.retry(cid)
        self.assertFalse(again["removed"])
        self.assertEqual([t["text"] for t in again["conversation"]["turns"]], [first_question])

        self.say(cid)                      # 1-savolga javob
        self.say(cid, "I usually read books in the evening after work or meet my friends at the weekend.")
        self.assertEqual(Conversation.objects.get(pk=cid).step, 2)
        self.assertEqual(used_seconds_today(self.user), 12)

        again = self.retry(cid)            # 2-savolga qaytadan javob beradi
        self.assertTrue(again["removed"])
        turns = again["conversation"]["turns"]
        self.assertEqual([t["role"] for t in turns], ["ai", "user", "ai"])
        self.assertEqual(turns[-1]["text"], plan["steps"][1]["text"])
        self.assertEqual((again["conversation"]["ielts"]["question"], again["conversation"]["ielts"]["stage"]),
                         (2, "answer"))
        conversation = Conversation.objects.get(pk=cid)
        self.assertEqual((conversation.step, conversation.total_audio_seconds), (1, 6))
        self.assertNotIn("undo", conversation.plan)
        # o'chirilgan gap vaqti kunlik limitda qoladi
        self.assertEqual(used_seconds_today(self.user), 12)
        self.assertEqual(again["usage"]["used_seconds_today"], 12)
        self.assertEqual(UsageCarry.objects.get(user=self.user).seconds, 6)

        # faqat eng oxirgi javob: ikkinchi marta bosilsa hech narsa o'chmaydi
        again = self.retry(cid)
        self.assertFalse(again["removed"])
        self.assertEqual(len(again["conversation"]["turns"]), 3)

        # yangi javob o'sha savolga boradi va suhbat davom etadi
        body = self.say(cid, "Actually I prefer to stay at home and watch a film with my family at night.")
        self.assertEqual(body["ai_turn"]["text"], plan["steps"][2]["text"])
        self.assertEqual(body["ielts"]["question"], 3)
        texts = list(Turn.objects.filter(conversation_id=cid, role="user").values_list("text", flat=True))
        self.assertEqual(len(texts), 2)
        self.assertTrue(texts[-1].startswith("Actually I prefer"))

    def test_retry_undoes_a_probe_and_a_finished_part(self):
        body = self.start()
        cid = body["id"]
        plan = Conversation.objects.get(pk=cid).plan
        # qisqa javob: imtihonchi "yana ayting" deydi — qayta javobda bu ham bekor bo'ladi
        probe = self.say(cid, "Yes I do")
        self.assertIn(probe["ai_turn"]["text"], ielts.PROBES[1])
        self.assertEqual(Conversation.objects.get(pk=cid).plan["probed"], [0])
        again = self.retry(cid)
        self.assertTrue(again["removed"])
        conversation = Conversation.objects.get(pk=cid)
        self.assertEqual((conversation.step, conversation.plan["probed"]), (0, []))
        self.assertEqual(len(again["conversation"]["turns"]), 1)

        # Part 1 oxirgi javobi: qism tugadi -> keyingi qism boshlandi -> qayta javob oxirgi savolga qaytaradi
        for _ in range(11):
            body = self.say(cid)
        self.assertEqual(body["ielts"]["stage"], "part_done")
        self.next_part(cid)
        again = self.retry(cid)
        self.assertTrue(again["removed"])
        state = again["conversation"]["ielts"]
        self.assertEqual((state["part"], state["stage"], state["question"]), (1, "answer", 11))
        self.assertEqual(again["conversation"]["turns"][-1]["text"], plan["steps"][10]["text"])
        conversation = Conversation.objects.get(pk=cid)
        self.assertEqual((conversation.step, conversation.plan["wait"]), (10, False))
        body = self.say(cid)
        self.assertEqual(body["ielts"]["stage"], "part_done")

    def test_retry_needs_an_active_conversation_of_the_user(self):
        cid = self.start()["id"]
        self.say(cid)
        other = APIClient()
        other.force_authenticate(get_user_model().objects.create_user("begona", password="secret123"))
        self.assertEqual(other.post(f"{URL}{cid}/retry/").status_code, 404)
        Conversation.objects.filter(pk=cid).update(status="report_pending")
        resp = self.client.post(f"{URL}{cid}/retry/")
        self.assertEqual((resp.status_code, resp.json()["code"]), (409, "conversation_closed"))
        self.assertEqual(Turn.objects.filter(conversation_id=cid).count(), 3)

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

    @mock.patch("speaking.services.llm.claude.ClaudeLLM.chat_reply")
    def test_retry_in_a_free_talk(self, chat):
        chat.side_effect = [("Nice! What kind of music?", 5), ("Why jazz?", 5), ("Rock is great. Which band?", 5)]
        cid = self.client.post(URL, {"kind": "free"}, format="json").json()["id"]
        say = lambda text: self.client.post(  # noqa: E731
            f"{URL}{cid}/turns/", {"text": text, "audio_seconds": 4}, format="json").json()
        say("I like listening to music.")
        say("I like jazz... no wait")
        again = self.client.post(f"{URL}{cid}/retry/").json()
        self.assertTrue(again["removed"])
        turns = again["conversation"]["turns"]
        self.assertEqual([t["role"] for t in turns], ["ai", "user", "ai"])
        self.assertEqual(turns[-1]["text"], "Nice! What kind of music?")
        self.assertIsNone(again["conversation"]["ielts"])
        body = say("I like rock music.")
        self.assertEqual(body["ai_turn"]["text"], "Rock is great. Which band?")
        # AI faqat yangi javobni ko'radi
        history = [t.text for t in chat.call_args.args[1]]
        self.assertNotIn("I like jazz... no wait", history)
        self.assertEqual(history[-1], "I like rock music.")

    # ---------------------------------------------------------------- suhbatni o'chirish

    @mock.patch("speaking.services.llm.claude.ClaudeLLM.chat_reply", return_value=("Sounds fun! Who with?", 600))
    def test_the_learner_deletes_a_conversation(self, chat):
        cid = self.client.post(URL, {"kind": "free"}, format="json").json()["id"]
        self.client.post(f"{URL}{cid}/turns/", {"text": "I like football.", "audio_seconds": 5}, format="json")
        keep = self.client.post(URL, {"kind": "free"}, format="json").json()["id"]
        self.assertEqual(used_seconds_today(self.user), 5)

        other = APIClient()
        other.force_authenticate(get_user_model().objects.create_user("begona", password="secret123"))
        self.assertEqual(other.delete(f"{URL}{cid}/").status_code, 404)

        self.assertEqual(self.client.delete(f"{URL}{cid}/").status_code, 204)
        self.assertEqual([c["id"] for c in self.client.get(URL).json()], [keep])
        self.assertEqual(self.client.get(f"{URL}{cid}/").status_code, 404)
        self.assertEqual(self.client.get(f"{URL}{cid}/report/").status_code, 404)
        self.assertFalse(Turn.objects.filter(conversation_id=cid).exists())
        # o'chirish kunlik limitni qaytarmaydi
        self.assertEqual(used_seconds_today(self.user), 5)
        self.assertEqual(self.client.delete(f"{URL}{cid}/").status_code, 404)

    def test_deleting_an_old_conversation_carries_nothing(self):
        old = Conversation.objects.create(user=self.user, kind="free", status="ready",
                                          started_at=timezone.now() - timedelta(days=3))
        turn = Turn.objects.create(conversation=old, order=1, role="user", text="Hi", audio_seconds=30)
        Turn.objects.filter(pk=turn.pk).update(created_at=timezone.now() - timedelta(days=3))
        self.assertEqual(self.client.delete(f"{URL}{old.pk}/").status_code, 204)
        self.assertFalse(UsageCarry.objects.exists())
        self.assertEqual(used_seconds_today(self.user), 0)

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
        Turn.objects.create(conversation=live, order=1, role="user", text="x", audio_seconds=7, stt_provider="laptop")
        self.assertEqual(used_seconds_today(self.user), 50)
