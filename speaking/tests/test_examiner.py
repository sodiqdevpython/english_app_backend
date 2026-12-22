"""Imtihon va mavzu mashqi: o'quvchi gapi javobmi yoki "savolni qaytaring" so'rovimi — buni AI hal qiladi.

So'rov bo'lsa o'sha savolda qolinadi (keyingi savolga o'tilmaydi), javob bo'lsa odatdagidek davom etadi.
"""
from types import SimpleNamespace
from unittest import mock

import anthropic
import httpx2
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import TestCase, override_settings
from rest_framework.test import APIClient

from speaking import errors
from speaking.models import AISettings, Conversation, CostLog, PracticeTopic, Turn
from speaking.services import ielts
from speaking.services.llm.claude import ClaudeLLM

LONG_ANSWER = "I think it is really important for me because I do it almost every day with my friends."
URL = "/api/v1/speaking/conversations/"
EXAMINER = "speaking.services.llm.claude.ClaudeLLM.examiner_decision"


def decision(action, say=""):
    return {"action": action, "say": say}, 420


def analysis(sections):
    return {
        "sections": sections, "coherence_uz": "c", "lexical_uz": "l", "grammar_uz": "g", "errors": [],
        "new_vocabulary": [], "strengths_uz": ["a"], "next_steps_uz": ["b"], "summary_uz": "Yaxshi",
    }


@override_settings(CELERY_TASK_ALWAYS_EAGER=True)
class ExaminerDecisionTests(TestCase):
    def setUp(self):
        cache.clear()
        self.user = get_user_model().objects.create_user("ali", password="secret123")
        self.client = APIClient()
        self.client.force_authenticate(self.user)
        patcher = mock.patch(EXAMINER, return_value=decision("answer"))
        self.examiner = patcher.start()
        self.addCleanup(patcher.stop)

    def start(self, **body):
        resp = self.client.post(URL, body or {"kind": "ielts"}, format="json")
        self.assertEqual(resp.status_code, 201, resp.content)
        return resp.json()

    def start_topic(self, part):
        topic = PracticeTopic.objects.filter(part=part).select_related("bank").first()
        return topic, self.start(kind="topic", practice_topic_id=topic.id)

    def say(self, cid, text=LONG_ANSWER):
        resp = self.client.post(f"{URL}{cid}/turns/", {"text": text, "audio_seconds": 6}, format="json")
        self.assertEqual(resp.status_code, 201, resp.content)
        return resp.json()

    def test_repeat_request_stays_on_the_same_question(self):
        body = self.start()
        cid, opening = body["id"], body["turns"][0]["text"]
        plan = Conversation.objects.get(pk=cid).plan
        question = plan["steps"][0]["q"]
        self.assertTrue(opening.endswith(question))
        self.assertNotEqual(opening, question)  # birinchi gapda kirish ham bor, savolning o'zi alohida saqlanadi

        self.examiner.return_value = decision("repeat", f"Of course. {question}")
        body = self.say(cid, "Sorry, can you repeat the question?")
        self.assertEqual(body["ai_turn"]["text"], f"Of course. {question}")
        self.assertEqual((body["user_turn"]["part"], body["ai_turn"]["part"]), (1, 1))
        self.assertEqual((body["status"], body["ielts"]["stage"], body["ielts"]["question"]), ("active", "answer", 1))
        conversation = Conversation.objects.get(pk=cid)
        self.assertEqual((conversation.step, conversation.plan["holds"]), (0, {"0": 1}))
        self.assertEqual(Turn.objects.get(pk=body["ai_turn"]["id"]).ai_ms, 420)
        # AI ga savolning o'zi, imtihonchining oxirgi gapi va o'quvchi so'zlari boradi
        kwargs = self.examiner.call_args.kwargs
        self.assertEqual(
            (kwargs["part"], kwargs["question"], kwargs["last_line"], kwargs["text"], kwargs["long_turn"]),
            (1, question, opening, "Sorry, can you repeat the question?", False))

        # endi javob beradi: keyingi savolga o'tiladi
        self.examiner.return_value = decision("answer")
        body = self.say(cid)
        self.assertEqual(body["ai_turn"]["text"], plan["steps"][1]["text"])
        self.assertEqual(body["ielts"]["question"], 2)
        self.assertEqual(self.examiner.call_args.kwargs["last_line"], f"Of course. {question}")

    def test_explanation_uses_the_ais_words(self):
        cid = self.start()["id"]
        question = Conversation.objects.get(pk=cid).plan["steps"][0]["q"]
        self.examiner.return_value = decision("explain", "Sure. I mean, what is your town like?")
        body = self.say(cid, "What does it mean?")
        self.assertEqual(body["ai_turn"]["text"], "Sure. I mean, what is your town like?")
        self.assertEqual(body["ielts"]["question"], 1)
        # AI gap yozmagan bo'lsa savolning o'zi qaytariladi
        self.examiner.return_value = decision("explain")
        body = self.say(cid, "I am not sure what you asked.")
        self.assertEqual(body["ai_turn"]["text"], f"Of course. {question}")
        self.assertEqual(body["ielts"]["question"], 1)

    def test_skip_moves_on_without_a_follow_up(self):
        cid = self.start()["id"]
        plan = Conversation.objects.get(pk=cid).plan
        self.examiner.return_value = decision("skip")
        body = self.say(cid, "I have no idea.")  # qisqa gap, lekin "nega?" deb so'ralmaydi
        self.assertEqual(body["ai_turn"]["text"], "No problem, let's move on. " + plan["steps"][1]["text"])
        self.assertEqual(body["ielts"]["question"], 2)
        self.assertEqual(Conversation.objects.get(pk=cid).plan["probed"], [])

    def test_skip_before_a_new_topic_does_not_say_move_on_twice(self):
        conversation = Conversation.objects.create(user=self.user, kind="ielts", plan=ielts.build_plan(self.user),
                                                   step=2)
        following = conversation.plan["steps"][3]["text"]
        self.assertTrue(following.startswith("Let's move on to talk about "))
        _, line, _, _ = ielts.answer(conversation, "Next question please",
                                     decision={"step": 2, "action": "skip", "say": ""})
        self.assertEqual((line, conversation.step), (f"No problem. {following}", 3))

    def test_asking_again_and_again_moves_on(self):
        cid = self.start()["id"]
        plan = Conversation.objects.get(pk=cid).plan
        self.examiner.return_value = decision("repeat", "Of course. Here it is again.")
        for _ in range(ielts.MAX_HOLDS):
            body = self.say(cid, "Repeat, please.")
            self.assertEqual((body["ai_turn"]["text"], body["ielts"]["question"]),
                             ("Of course. Here it is again.", 1))
        body = self.say(cid, "Repeat, please.")
        self.assertEqual(body["ai_turn"]["text"], "No problem, let's move on. " + plan["steps"][1]["text"])
        self.assertEqual(body["ielts"]["question"], 2)

    def test_long_answers_do_not_wait_for_the_ai(self):
        cid = self.start()["id"]
        body = self.say(cid, " ".join([LONG_ANSWER] * 3))
        self.examiner.assert_not_called()
        self.assertEqual(body["ielts"]["question"], 2)
        self.assertIsNone(Turn.objects.get(pk=body["ai_turn"]["id"]).ai_ms)

    def test_practice_goes_on_when_the_ai_is_down(self):
        cid = self.start()["id"]
        plan = Conversation.objects.get(pk=cid).plan
        self.examiner.side_effect = errors.AIUnavailable()
        # eng aniq "qaytaring" iboralari AI'siz ham taniladi
        body = self.say(cid, "Can you repeat the question, please?")
        self.assertEqual(body["ai_turn"]["text"], "Of course. " + plan["steps"][0]["q"])
        self.assertEqual(body["ielts"]["question"], 1)
        # qolgani javob deb olinadi: qisqa javobga odatdagi qo'shimcha savol
        body = self.say(cid, "Yes, I do.")
        self.assertIn(body["ai_turn"]["text"], ielts.PROBES[1])
        self.assertEqual(body["ielts"]["question"], 1)
        # kutilmagan xato ham mashqni to'xtatmaydi
        self.examiner.side_effect = RuntimeError("boom")
        with self.assertLogs("speaking.services.ielts", level="ERROR"):
            body = self.say(cid)
        self.assertEqual(body["ielts"]["question"], 2)

    def test_long_turn_is_explained_without_new_preparation_time(self):
        topic, body = self.start_topic(2)
        cid = body["id"]
        self.assertEqual((body["ielts"]["stage"], body["ielts"]["prep_seconds"]), ("long", 60))
        self.examiner.return_value = decision("explain", "Sure. Tell me about one thing like that.")
        body = self.say(cid, "Sorry, what should I talk about?")
        self.assertEqual(body["ai_turn"]["text"], "Sure. Tell me about one thing like that.")
        self.assertEqual(
            (body["ielts"]["stage"], body["ielts"]["question"], body["ielts"]["prep_seconds"],
             body["ielts"]["speak_seconds"]), ("long", 1, 0, 120))
        self.assertEqual(body["ielts"]["cue_card"]["prompt"], topic.bank.cue_card)
        kwargs = self.examiner.call_args.kwargs
        self.assertTrue(kwargs["long_turn"])
        self.assertTrue(kwargs["question"].startswith(f"{topic.bank.cue_card} You should say: "))
        # endi gapiradi: odatdagidek davom etadi
        self.examiner.return_value = decision("answer")
        body = self.say(cid, " ".join([LONG_ANSWER] * 3))
        self.assertTrue(body["ai_turn"]["text"].startswith("Thank you. "))
        self.assertEqual((body["ielts"]["stage"], body["ielts"]["question"]), ("answer", 2))

    @mock.patch("speaking.services.llm.claude.ClaudeLLM.analyze_transcript")
    def test_result_is_told_that_such_requests_are_normal(self, analyze):
        analyze.return_value = analysis([{"part": 1, "coherence": 6, "lexical": 6, "grammar": 6, "comment_uz": "x"}])
        _, body = self.start_topic(1)
        cid = body["id"]
        self.examiner.return_value = decision("repeat", "Of course. Where is it?")
        self.say(cid, "Pardon?")
        self.examiner.return_value = decision("answer")
        for _ in range(5):
            body = self.say(cid)
        self.assertEqual(body["status"], "active")
        with self.captureOnCommitCallbacks(execute=True):
            body = self.say(cid)
        self.assertEqual(body["status"], "report_pending")
        prompt = analyze.call_args.args[1]
        self.assertIn("LEARNER: Pardon?", prompt)
        self.assertIn("EXAMINER: Of course. Where is it?", prompt)
        self.assertIn("asked to hear a question again", prompt)

    def test_a_decision_for_another_question_is_ignored(self):
        conversation = Conversation.objects.create(user=self.user, kind="ielts", plan=ielts.build_plan(self.user))
        stale = {"step": 5, "action": "repeat", "say": "Of course."}
        _, line, _, finished = ielts.answer(conversation, LONG_ANSWER, decision=stale)
        self.assertEqual((line, conversation.step, finished), (conversation.plan["steps"][1]["text"], 1, False))

    def test_plans_made_before_this_change_still_work(self):
        plan = ielts.build_plan(self.user)
        for step in plan["steps"]:
            step.pop("q")  # eski rejalarda savolning o'zi alohida saqlanmagan
        conversation = Conversation.objects.create(user=self.user, kind="ielts", plan=plan)
        held = {"step": 0, "action": "repeat", "say": ""}
        _, line, _, _ = ielts.answer(conversation, "Repeat please", decision=held)
        self.assertEqual((line, conversation.step), ("Of course. " + plan["steps"][0]["text"], 0))

    def test_nothing_is_decided_between_parts(self):
        conversation = Conversation.objects.create(user=self.user, kind="ielts", plan=ielts.build_plan(self.user))
        conversation.plan["wait"] = True
        self.assertIsNone(ielts.decide(conversation, "Repeat please", AISettings.load()))
        self.examiner.assert_not_called()


def reply(text, stop_reason="end_turn"):
    usage = SimpleNamespace(input_tokens=300, output_tokens=20, cache_read_input_tokens=0,
                            cache_creation_input_tokens=0)
    return SimpleNamespace(content=[SimpleNamespace(type="text", text=text)], stop_reason=stop_reason, usage=usage)


class ExaminerCallTests(TestCase):
    """Claude'ga boradigan so'rovning o'zi (tarmoqsiz: mijoz soxta)."""

    def setUp(self):
        user = get_user_model().objects.create_user("ali", password="secret123")
        self.conversation = Conversation.objects.create(user=user, kind="ielts")
        self.cfg = AISettings.load()

    def call(self, response=None, error=None):
        client = mock.MagicMock()
        create = client.with_options.return_value.messages.create
        create.return_value, create.side_effect = response, error
        with mock.patch("speaking.services.llm.claude.get_client", return_value=client):
            result = ClaudeLLM().examiner_decision(
                self.conversation, part=1, question="Where do you live?",
                last_line='Let\'s talk about "home". Where do you live?', text="can you\nrepeat",
                long_turn=False, cfg=self.cfg)
        return result, client

    def test_asks_for_a_small_json_decision(self):
        (result, ms), client = self.call(reply('{"action": "repeat", "say": "**Of course.** Where do you live?"}'))
        self.assertEqual(result, {"action": "repeat", "say": "Of course. Where do you live?"})  # ovoz uchun tozalangan
        self.assertIsInstance(ms, int)
        client.with_options.assert_called_once_with(max_retries=0)  # kutish cho'zilmasin
        kwargs = client.with_options.return_value.messages.create.call_args.kwargs
        self.assertEqual(kwargs["model"], self.cfg.chat_model)
        self.assertEqual(kwargs["output_config"]["effort"], "low")
        schema = kwargs["output_config"]["format"]["schema"]
        self.assertEqual(schema["properties"]["action"]["enum"], ["answer", "repeat", "explain", "skip"])
        prompt = kwargs["messages"][0]["content"]
        self.assertIn("Part 1 of the test", prompt)
        self.assertIn('The question the learner has to answer: "Where do you live?"', prompt)
        self.assertIn("The examiner's last line: \"Let's talk about 'home'. Where do you live?\"", prompt)
        self.assertIn('The learner said: "can you repeat"', prompt)
        log = CostLog.objects.get(purpose="examiner")
        self.assertEqual((log.success, log.input_tokens, log.output_tokens, log.conversation_id),
                         (True, 300, 20, self.conversation.id))

    def test_unusable_replies_are_refused(self):
        for response in (
            reply("not json"),
            reply('{"action": "dance", "say": ""}'),
            reply('{"say": "Of course."}'),
            reply('{"action": "repeat", "say": ""}', stop_reason="refusal"),
            reply('{"action": "rep', stop_reason="max_tokens"),
        ):
            with self.assertRaises(errors.AIUnavailable), self.assertLogs("speaking.services.llm.claude"):
                self.call(response)

    def test_api_errors_are_logged_and_refused(self):
        error = anthropic.APIConnectionError(request=httpx2.Request("POST", "https://api.anthropic.com/v1/messages"))
        with self.assertRaises(errors.AIUnavailable), self.assertLogs("speaking.services.llm.claude", "WARNING"):
            self.call(error=error)
        log = CostLog.objects.get(purpose="examiner")
        self.assertFalse(log.success)
