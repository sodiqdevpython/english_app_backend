from datetime import timedelta
from unittest import mock

from django.utils import timezone

from vocab.models import MemoryTrack, ReviewSession, ReviewStep, Story, UserWord
from vocab.services import memory, sessions
from vocab.tasks import generate_story

from .helpers import FakeClaude, VocabTestCase, make_sense, save_word, set_due

URL = "/api/v1/reviews/sessions"


class SessionPlanTests(VocabTestCase):
    def create(self, **body):
        resp = self.api.post(URL, body, format="json")
        self.assertIn(resp.status_code, (200, 201), resp.content)
        return resp.json()

    def test_daily_new_words_only(self):
        for i in range(8):
            save_word(self.user, make_sense(f"new{i}"))
        data = self.create(mode="daily")
        self.assertEqual(data["total_steps"], 12)
        types = [s["type"] for s in data["steps"]]
        self.assertEqual(types, ["encoding", "active_recall"] * 6)
        self.assertEqual([s["index"] for s in data["steps"]], list(range(1, 13)))
        enc = data["steps"][0]["payload"]
        self.assertEqual([sc["kind"] for sc in enc["scenarios"]], ["funny", "general"])
        self.assertTrue(enc["scenarios"][0]["image_url"].startswith("http://testserver/media/"))
        self.assertEqual(enc["meaning_uz"], "Yaqqol, ayon")
        ar = data["steps"][1]["payload"]
        self.assertEqual(ar["rating_preview"], {"1": "tez orada yana", "2": "bugun yana",
                                                "3": "2 kundan so‘ng", "4": "1 haftadan so‘ng"})
        self.assertEqual(set(ar["rating_intervals"]), {"1", "2", "3", "4"})
        self.assertEqual(data["story"]["status"], "pending")

    def test_daily_mixes_due_and_new_with_cap(self):
        for i in range(8):
            save_word(self.user, make_sense(f"new{i}"))
        for i in range(10):
            set_due(save_word(self.user, make_sense(f"due{i}")), memory.RECALL, days_ago=i + 1, reps=2)
        data = self.create(mode="daily")
        types = [s["type"] for s in data["steps"]]
        self.assertEqual(len(types), 12)
        self.assertEqual(types.count("encoding"), 3)
        self.assertEqual(types.count("active_recall"), 3)
        self.assertEqual(types[:3], ["encoding", "reverse_recall", "active_recall"])
        self.assertEqual(sum(t in ("reverse_recall", "context_transfer") for t in types), 6)

    def test_due_step_type_by_track(self):
        a = set_due(save_word(self.user, make_sense("alpha")), memory.RECOGNITION, other_due_in_days=5)
        b = set_due(save_word(self.user, make_sense("beta")), memory.RECALL, reps=1, other_due_in_days=5)
        c = set_due(save_word(self.user, make_sense("gamma")), memory.RECALL, reps=2, other_due_in_days=5)
        end = memory.end_of_today(self.user)
        self.assertEqual(sessions.due_step_type(a, end), "active_recall")
        self.assertEqual(sessions.due_step_type(b, end), "context_transfer")  # alternates by recall reps
        self.assertEqual(sessions.due_step_type(c, end), "reverse_recall")

    def test_resume_today_daily_session(self):
        save_word(self.user, make_sense("one"))
        first = self.api.post(URL, {"mode": "daily"}, format="json")
        second = self.api.post(URL, {"mode": "daily"}, format="json")
        self.assertEqual((first.status_code, second.status_code), (201, 200))
        self.assertEqual(first.json()["session_id"], second.json()["session_id"])
        got = self.api.get(f"{URL}/{first.json()['session_id']}").json()
        self.assertEqual(got["steps"], first.json()["steps"])

    def test_nothing_to_review(self):
        resp = self.api.post(URL, {"mode": "daily"}, format="json")
        self.assertEqual((resp.status_code, resp.json()["code"]), (409, "nothing_to_review"))

    def test_single_word_new_and_known(self):
        uw = save_word(self.user, make_sense("obvious"))
        data = self.create(mode="single_word", user_word_id=uw.id)
        self.assertEqual([s["type"] for s in data["steps"]],
                         ["encoding", "active_recall", "reverse_recall", "context_transfer"])
        self.assertIsNone(data["story"])
        known = set_due(save_word(self.user, make_sense("known")), memory.RECALL)
        data = self.create(mode="single_word", user_word_id=known.id)
        self.assertEqual([s["type"] for s in data["steps"]], ["active_recall", "reverse_recall", "context_transfer"])
        rr = data["steps"][1]["payload"]
        self.assertEqual(rr["answer"], {"word": "known", "meaning_uz": "yaqqol, ayon"})
        self.assertEqual((rr["letters"], rr["max_hints"], rr["feedback"]["synonym_prefix_hint"]), (5, 2, "kn…"))
        ct = data["steps"][2]["payload"]
        self.assertEqual(ct["chip_uz"], "Yangi vaziyat")
        self.assertNotIn("scene_id", ct)
        bad = self.api.post(URL, {"mode": "single_word"}, format="json")
        self.assertEqual(bad.status_code, 400)

    def test_hard_words_mode(self):
        uw = set_due(save_word(self.user, make_sense("tricky")), memory.RECALL)
        session = ReviewSession.objects.create(user=self.user, mode="daily", total_steps=1)
        ReviewStep.objects.create(session=session, index=1, type="reverse_recall", user_word=uw, outcome="no_recall",
                                  rating=1, result={"outcome": "no_recall"}, answered_at=timezone.now())
        data = self.create(mode="hard_words")
        self.assertEqual([s["type"] for s in data["steps"]], ["reverse_recall", "context_transfer"])


class ResultTests(VocabTestCase):
    def setUp(self):
        super().setUp()
        self.uw = save_word(self.user, make_sense("obvious", synonyms=["clear", "evident"]))
        resp = self.api.post(URL, {"mode": "single_word", "user_word_id": self.uw.id}, format="json")
        self.session = resp.json()
        self.steps = {s["type"]: s for s in self.session["steps"]}

    def post(self, step, **body):
        return self.api.post(f"{URL}/{self.session['session_id']}/steps/{step['id']}/result", body, format="json")

    def test_encoding_marks_introduced(self):
        resp = self.post(self.steps["encoding"], seen=True, scenario_kinds_viewed=["funny", "general"])
        self.assertEqual(resp.json()["requeued"], False)
        self.uw.refresh_from_db()
        self.assertIsNotNone(self.uw.introduced_at)

    def test_active_recall_again_updates_fsrs_and_requeues(self):
        resp = self.post(self.steps["active_recall"], rating=1, elapsed_ms=4000).json()
        self.assertTrue(resp["requeued"])
        self.assertEqual(resp["total_steps"], 5)
        self.assertEqual(resp["requeued_step"]["type"], "active_recall")
        self.assertEqual(resp["requeued_step"]["index"], 5)
        self.assertEqual(resp["requeued_step"]["requeued_from"], self.steps["active_recall"]["id"])
        rec = MemoryTrack.objects.get(user_word=self.uw, track="recognition")
        self.assertEqual((rec.reps, rec.state), (1, "review"))
        self.assertGreater(rec.due_at, timezone.now() + timedelta(hours=20))
        recall = MemoryTrack.objects.get(user_word=self.uw, track="recall")
        self.assertEqual(recall.due_at, rec.due_at)  # recall birinchi marta shu bilan rejalashtiriladi
        dup = self.post(self.steps["active_recall"], rating=4).json()
        self.assertTrue(dup["duplicate"])
        self.assertEqual(MemoryTrack.objects.get(user_word=self.uw, track="recognition").reps, 1)
        # qayta berilgan qadam boshqa qayta berilmaydi
        again = self.api.post(f"{URL}/{self.session['session_id']}/steps/{resp['requeued_step_id']}/result",
                              {"rating": 1}, format="json").json()
        self.assertFalse(again["requeued"])

    def test_good_rating_not_requeued(self):
        resp = self.post(self.steps["active_recall"], rating=3).json()
        self.assertFalse(resp["requeued"])
        self.assertIsNotNone(resp["next_due_at"])

    def test_schedule_options_progress_and_encoding_extras(self):
        ar = self.steps["active_recall"]
        opts = ar["payload"]["schedule_options"]
        self.assertEqual(opts[0], {"days": None, "label_uz": "2 kundan so‘ng", "recommended": True})
        # tavsiya bilan bir xil muddat (2 kun) ro'yxatda takrorlanmaydi
        self.assertEqual([(o["days"], o["label_uz"]) for o in opts[1:]],
                         [(1, "ertaga"), (7, "1 haftadan so‘ng"), (30, "1 oydan so‘ng")])
        # ilova inglizcha bo'lsa — yorliqlar ham inglizcha (maydon nomi o'zgarmaydi)
        resp = self.api.post(URL, {"mode": "single_word", "user_word_id": self.uw.id}, format="json",
                             HTTP_ACCEPT_LANGUAGE="en")
        opts = {s["type"]: s for s in resp.json()["steps"]}["active_recall"]["payload"]["schedule_options"]
        self.assertEqual([(o["days"], o["label_uz"]) for o in opts],
                         [(None, "in 2 days"), (1, "tomorrow"), (7, "in 1 week"), (30, "in 1 month")])
        self.assertEqual(ar["progress"], {"remembered": 0, "level": 0})
        self.assertIn("schedule_options", self.steps["reverse_recall"]["payload"])
        self.assertIn("schedule_options", self.steps["context_transfer"]["payload"])
        enc = self.steps["encoding"]["payload"]
        self.assertNotIn("schedule_options", enc)
        self.assertEqual((enc["definition_en"], enc["synonyms"]), ("Definition of obvious.", ["clear", "evident"]))

    def test_chosen_interval_overrides_fsrs(self):
        resp = self.post(self.steps["active_recall"], rating=3, next_review_days=7).json()
        rec = MemoryTrack.objects.get(user_word=self.uw, track="recognition")
        recall = MemoryTrack.objects.get(user_word=self.uw, track="recall")
        delta = rec.due_at - timezone.now()
        self.assertTrue(timedelta(days=6, hours=23) < delta <= timedelta(days=7), delta)
        self.assertEqual(rec.stability, 7.0)
        self.assertEqual(recall.due_at, rec.due_at)  # so'z ikkinchi yo'nalish orqali ham bundan oldin qaytmaydi
        self.uw.refresh_from_db()
        self.assertEqual(self.uw.next_due_at, rec.due_at)
        self.assertEqual(resp["next_due_at"], memory.utc_iso(rec.due_at))
        step = ReviewStep.objects.get(pk=self.steps["active_recall"]["id"])
        self.assertEqual(step.result, {"rating": 3, "next_review_days": 7})
        # javob berilgan qadamda tanlov yo'q; so'z endi 1 marta eslangan
        got = {s["type"]: s for s in self.api.get(f"{URL}/{self.session['session_id']}").json()["steps"]}
        self.assertNotIn("schedule_options", got["active_recall"]["payload"])
        self.assertEqual(got["reverse_recall"]["progress"]["remembered"], 1)

    def test_chosen_interval_for_recall_marks_long_memory(self):
        self.post(self.steps["reverse_recall"], outcome="exact", next_review_days=30)
        recall = MemoryTrack.objects.get(user_word=self.uw, track="recall")
        self.assertEqual(recall.stability, 30.0)
        self.assertGreater(recall.due_at, timezone.now() + timedelta(days=29))
        self.uw.refresh_from_db()
        self.assertEqual(memory.mastery_level(self.uw), 4)

    def test_chosen_interval_ignored_when_forgotten_or_out_of_range(self):
        self.post(self.steps["active_recall"], rating=1, next_review_days=30)
        rec = MemoryTrack.objects.get(user_word=self.uw, track="recognition")
        self.assertLess(rec.due_at, timezone.now() + timedelta(days=3))
        self.assertEqual(ReviewStep.objects.get(pk=self.steps["active_recall"]["id"]).result, {"rating": 1})
        self.post(self.steps["reverse_recall"], outcome="exact", next_review_days=999)
        self.assertNotIn("next_review_days", ReviewStep.objects.get(pk=self.steps["reverse_recall"]["id"]).result)
        self.post(self.steps["context_transfer"], outcome="no_recall", next_review_days=7)
        self.assertNotIn("next_review_days", ReviewStep.objects.get(pk=self.steps["context_transfer"]["id"]).result)

    def test_review_scenario_rotates_with_repetitions(self):
        fresh = sessions._words_qs(self.user).get(pk=self.uw.pk)
        self.assertEqual(sessions.build_payload("active_recall", fresh, self.user)["reveal"]["example_en"],
                         "A funny obvious example.")
        self.assertEqual(sessions.build_payload("reverse_recall", fresh, self.user)["scenario_kind"], "funny")
        set_due(self.uw, memory.RECOGNITION, reps=1)
        seen = sessions._words_qs(self.user).get(pk=self.uw.pk)
        self.assertEqual(sessions.build_payload("active_recall", seen, self.user)["reveal"]["example_en"],
                         "A general obvious example.")
        self.assertEqual(sessions.build_payload("reverse_recall", seen, self.user)["scenario_kind"], "funny")
        set_due(self.uw, memory.RECOGNITION, reps=2)
        again = sessions._words_qs(self.user).get(pk=self.uw.pk)
        self.assertEqual(sessions.build_payload("active_recall", again, self.user)["reveal"]["example_en"],
                         "A funny obvious example.")

    def test_invalid_rating(self):
        resp = self.post(self.steps["active_recall"], rating=7)
        self.assertEqual((resp.status_code, resp.json()["code"]), (400, "invalid_result"))

    def test_exact_with_hint_is_assisted_hard_and_requeued_with_other_scenario(self):
        resp = self.post(self.steps["reverse_recall"], outcome="exact", hints_used=1, input_mode="voice",
                         heard_text="obvious").json()
        step = ReviewStep.objects.get(pk=self.steps["reverse_recall"]["id"])
        self.assertEqual((step.outcome, step.rating), ("assisted", 2))
        self.assertTrue(resp["requeued"])
        self.assertEqual(resp["requeued_step"]["type"], "reverse_recall")
        self.assertNotEqual(resp["requeued_step"]["payload"]["scenario_kind"],
                            self.steps["reverse_recall"]["payload"]["scenario_kind"])

    def test_recognition_failed_is_not_a_lapse(self):
        set_due(self.uw, memory.RECALL, stability=10, reps=4)
        before = MemoryTrack.objects.get(user_word=self.uw, track="recall")
        resp = self.post(self.steps["reverse_recall"], outcome="recognition_failed").json()
        after = MemoryTrack.objects.get(user_word=self.uw, track="recall")
        self.assertFalse(resp["requeued"])
        self.assertEqual((after.reps, after.lapses, after.stability, after.due_at),
                         (before.reps, 0, before.stability, before.due_at))

    def test_no_recall_is_a_lapse(self):
        set_due(self.uw, memory.RECALL, stability=10, reps=4)
        self.post(self.steps["context_transfer"], outcome="no_recall")
        after = MemoryTrack.objects.get(user_word=self.uw, track="recall")
        self.assertEqual((after.reps, after.lapses), (5, 1))
        self.assertLess(after.stability, 10)

    def test_check_endpoint(self):
        url = f"/api/v1/reviews/steps/{self.steps['reverse_recall']['id']}/check"
        self.assertEqual(self.api.post(url, {"text": "Obvious!"}, format="json").json(), {"outcome": "exact"})
        self.assertEqual(self.api.post(url, {"text": "evident"}, format="json").json(),
                         {"outcome": "synonym", "matched_synonym": "evident"})
        self.assertEqual(self.api.post(url, {"text": "hidden"}, format="json").json(), {"outcome": "wrong"})
        self.assertEqual(len(ReviewStep.objects.get(pk=self.steps["reverse_recall"]["id"]).checks), 3)
        enc = f"/api/v1/reviews/steps/{self.steps['encoding']['id']}/check"
        self.assertEqual(self.api.post(enc, {"text": "x"}, format="json").json()["code"], "check_not_supported")

    def test_closed_session_rejects_results(self):
        self.api.post(f"{URL}/{self.session['session_id']}/complete")
        resp = self.post(self.steps["active_recall"], rating=3)
        self.assertEqual((resp.status_code, resp.json()["code"]), (409, "session_closed"))


class SummaryAndStoryTests(VocabTestCase):
    def test_summary_numbers(self):
        a = set_due(save_word(self.user, make_sense("alpha")), memory.RECOGNITION, other_due_in_days=5)
        b = set_due(save_word(self.user, make_sense("beta")), memory.RECALL, reps=2, other_due_in_days=5)
        c = set_due(save_word(self.user, make_sense("gamma")), memory.RECALL, reps=1, other_due_in_days=5)
        data = self.api.post(URL, {"mode": "daily"}, format="json").json()
        by_word = {s["user_word_id"]: s for s in data["steps"]}
        self.assertEqual([by_word[w.id]["type"] for w in (a, b, c)],
                         ["active_recall", "reverse_recall", "context_transfer"])
        sid = data["session_id"]

        def post(step_id, **body):
            return self.api.post(f"{URL}/{sid}/steps/{step_id}/result", body, format="json").json()

        post(by_word[a.id]["id"], rating=3, elapsed_ms=5000)
        post(by_word[b.id]["id"], outcome="exact", elapsed_ms=8000)
        r = post(by_word[c.id]["id"], outcome="no_recall", elapsed_ms=9000)
        self.assertTrue(r["requeued"])
        post(r["requeued_step_id"], outcome="exact", elapsed_ms=6000)
        with mock.patch("learning.services.activity.record_activity") as rec:
            summary = self.api.post(f"{URL}/{sid}/complete").json()
        self.assertEqual(summary["total"], 3)
        self.assertEqual(summary["reviewed"], 3)
        self.assertEqual(summary["independently_recalled"], 2)
        self.assertEqual(summary["extra_practice"], 1)
        self.assertEqual(summary["minutes"], 1)
        self.assertEqual(summary["dimensions"], {"meaning": {"correct": 2, "total": 3},
                                                 "recall": {"correct": 1, "total": 2}})
        self.assertEqual(summary["hard_words"]["total"], 1)
        item = summary["hard_words"]["items"][0]
        self.assertEqual((item["word"], item["user_word_id"]), ("gamma", c.id))
        self.assertTrue(item["image_url"].startswith("http://testserver/"))
        self.assertIn(item["next_review_label"], ("ertaga", "bugun"))
        self.assertEqual(summary["next_review"]["label_uz"], "ertaga ertalab")
        self.assertGreaterEqual(summary["next_review"]["approx_count"], 1)
        rec.assert_called_once()
        self.assertEqual(rec.call_args.args[:2], (self.user, "vocab_review"))
        self.assertEqual(rec.call_args.kwargs, {"seconds": 28, "count": 3})
        # takroriy yakunlash: faollik ikki marta yozilmaydi
        with mock.patch("learning.services.activity.record_activity") as rec2:
            again = self.api.post(f"{URL}/{sid}/complete").json()
        rec2.assert_not_called()
        self.assertEqual(again, summary)
        # hard_words rejimi endi gamma'ni topadi
        hard = self.api.post(URL, {"mode": "hard_words"}, format="json").json()
        self.assertIn(c.id, {s["user_word_id"] for s in hard["steps"]})

    def test_story_flow_ai(self):
        words = [save_word(self.user, make_sense(w)) for w in ("enormous", "attempt", "obvious")]
        set_due(words[2], memory.RECALL, reps=2)  # obvious: takrorlanadigan so'z -> eslash bo'shlig'i
        data = self.api.post(URL, {"mode": "daily"}, format="json").json()
        self.assertEqual([s["type"] for s in data["steps"]][:3], ["encoding", "reverse_recall", "active_recall"])
        story_id = data["story"]["id"]
        pending = self.api.get(f"/api/v1/stories/{story_id}").json()
        self.assertEqual((pending["status"], pending["scenes"]), ("pending", []))

        story_ai = {"scene1": {"sentence": "An enormous elephant made an attempt to hide.",
                               "targets": [{"key": "w1", "surface": "enormous", "pos": "adjective"},
                                           {"key": "w3", "surface": "attempt", "pos": "noun"}]},
                    "scene2": {"before": "It was", "after": "that everyone could see him.", "answer_key": "w2",
                               "answer_surface": "obvious"},
                    "scene3": {"sentence": "His enormous plan failed.",
                               "targets": [{"key": "w1", "surface": "enormous", "pos": "adjective"}]}}
        noun = make_sense("attempt", "noun", "urinish", entry=words[1].sense.entry)
        fake = FakeClaude({"vocab_story": story_ai})
        with mock.patch("vocab.services.ai.client.call", fake), mock.patch("vocab.services.ai.generate.call", fake):
            generate_story(story_id)
        story = self.api.get(f"/api/v1/stories/{story_id}").json()
        self.assertEqual(story["status"], "ready")
        self.assertEqual(story["generated_by"], "ai")
        s1, s2, s3 = story["scenes"]
        self.assertEqual("".join(seg["t"] for seg in s1["segments"]), "An enormous elephant made an attempt to hide.")
        linked = {seg["t"]: seg.get("sense_id") for seg in s1["segments"] if seg.get("sense_id")}
        self.assertEqual(linked, {"enormous": words[0].sense_id, "attempt": noun.id})  # noun ma'noga bog'landi
        self.assertFalse(story["word_cards"][str(noun.id)]["in_library"])
        self.assertTrue(story["word_cards"][str(words[0].sense_id)]["in_library"])
        self.assertEqual(s2["recall"]["answer_sense_id"], words[2].sense_id)
        self.assertEqual(s2["recall"]["answer_word"], "obvious")
        self.assertTrue(s2["image_url"].startswith("http://testserver/media/"))
        # bo'shliqni tekshirish va natija
        step_id = story["step_id"]
        self.assertEqual(self.api.post(f"/api/v1/reviews/steps/{step_id}/check", {"text": "obvious"},
                                       format="json").json()["outcome"], "exact")
        reps_before = MemoryTrack.objects.get(user_word=words[2], track="recall").reps
        resp = self.api.post(f"{URL}/{data['session_id']}/steps/{step_id}/result",
                             {"recall_outcome": "shown", "words_opened": [noun.id]}, format="json")
        self.assertTrue(resp.json()["accepted"])
        story_step = ReviewStep.objects.get(pk=step_id)
        self.assertEqual((story_step.outcome, story_step.user_word_id), ("shown", words[2].id))
        recall = MemoryTrack.objects.get(user_word=words[2], track="recall")
        self.assertEqual(recall.reps, reps_before)  # hikoya o'zlashtirish hisoblanmaydi

    def test_story_falls_back_to_template(self):
        for w in ("enormous", "obvious"):
            save_word(self.user, make_sense(w))
        data = self.api.post(URL, {"mode": "daily"}, format="json").json()
        fake = FakeClaude(fail={"vocab_story": "ai_unavailable"})
        with mock.patch("vocab.services.ai.generate.call", fake):
            generate_story(data["story"]["id"])
        story = Story.objects.get(pk=data["story"]["id"])
        self.assertEqual((story.status, story.generated_by), ("ready", "template"))
        self.assertEqual(len(story.content["scenes"]), 3)
        self.assertIn("recall", story.content["scenes"][1])

    def test_story_step_not_counted(self):
        save_word(self.user, make_sense("solo"))
        data = self.api.post(URL, {"mode": "daily"}, format="json").json()
        self.assertEqual(data["total_steps"], 2)
        self.assertNotIn("story", [s["type"] for s in data["steps"]])
        self.assertEqual(UserWord.objects.count(), 1)
