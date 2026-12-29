from datetime import timedelta
from unittest import mock

from django.utils import timezone

from vocab.models import ReviewSession, ReviewStep, Story, UserWord, VocabSettings
from vocab.services import memory, sessions
from vocab.tasks import generate_story

from .helpers import FakeClaude, VocabTestCase, make_sense, save_word, set_due

URL = "/api/v1/reviews/sessions"


def word(user, name, i=0, **kw):
    """Har xil ma'noli so'z: «ma'nosini tanlang» savoliga noto'g'ri variant bo'la oladi."""
    return save_word(user, make_sense(name, meaning=f"ma’no {name}{i}", **kw))


class LadderTests(VocabTestCase):
    def test_intervals_climb_and_fall(self):
        uw = word(self.user, "alpha")
        self.assertEqual((memory.stage(uw), memory.mastery_level(uw)), (0, 0))
        self.assertTrue(memory.mark_learned(uw))
        self.assertFalse(memory.mark_learned(uw))  # ikkinchi marta tegilmaydi
        seen = [uw.recall_stability]
        for _ in range(8):
            seen.append(memory.apply_review(uw, True))
        self.assertEqual(seen, [1, 1 + 1, 4, 7, 15, 30, 60, 60, 60])
        self.assertTrue(memory.is_mastered(uw))
        self.assertEqual(memory.mastery_level(uw), 4)
        self.assertEqual(memory.apply_review(uw, False), 1)  # xato: yana ertaga
        uw.refresh_from_db()
        delta = uw.next_due_at - timezone.now()
        self.assertTrue(timedelta(hours=23) < delta <= timedelta(days=1))
        self.assertFalse(memory.is_mastered(uw))

    def test_old_fsrs_values_continue_on_the_ladder(self):
        uw = set_due(word(self.user, "alpha"), interval=2.3)  # eski algoritmdan qolgan qiymat
        self.assertEqual(memory.apply_review(uw, True), 4)
        uw = set_due(word(self.user, "beta"), interval=0)
        self.assertEqual(memory.apply_review(uw, True), 1)

    def test_labels(self):
        self.assertEqual([memory.interval_label(d) for d in (1, 2, 7, 15, 30, 60)],
                         ["ertaga", "2 kundan so‘ng", "1 haftadan so‘ng", "2 haftadan so‘ng", "1 oydan so‘ng",
                          "2 oydan so‘ng"])

    def test_use_in_conversation_counts_once_a_day(self):
        due = set_due(word(self.user, "alpha"), interval=2)
        self.assertTrue(memory.credit_use(due))
        self.assertEqual(due.recall_stability, 4)  # muddati kelgan: bir pog'ona yuqoriga
        self.assertFalse(memory.credit_use(due))  # shu kuni ikkinchi marta hisoblanmaydi
        self.assertEqual(due.recall_stability, 4)
        later = set_due(word(self.user, "beta"), days_ago=-1, interval=7)  # muddati ertaga
        self.assertTrue(memory.credit_use(later))
        later.refresh_from_db()
        self.assertEqual(later.recall_stability, 7)  # pog'ona o'zgarmaydi, sanoq bugundan boshlanadi
        self.assertGreater(later.next_due_at, timezone.now() + timedelta(days=6))
        fresh = word(self.user, "gamma")
        self.assertFalse(memory.credit_use(fresh))  # hali o'rganilmagan so'z
        self.assertIsNone(fresh.next_due_at)


class SessionPlanTests(VocabTestCase):
    def create(self, **body):
        resp = self.api.post(URL, body, format="json")
        self.assertIn(resp.status_code, (200, 201), resp.content)
        return resp.json()

    def test_daily_new_words_chain(self):
        for i in range(8):
            word(self.user, f"new{i}")
        data = self.create(mode="daily")
        types = [s["type"] for s in data["steps"]]
        # 5 ta yangi so'z: tanishuvlar orasida oldingi so'zning savoli, keyin yozish/aytish, oxirida gap tuzish
        self.assertEqual(types, ["encoding", "encoding", "active_recall", "encoding", "active_recall", "encoding",
                                 "active_recall", "encoding", "active_recall", "active_recall"]
                         + ["reverse_recall"] * 5 + ["sentence"] * 5)
        self.assertEqual(data["total_steps"], 20)
        self.assertEqual([s["index"] for s in data["steps"]], list(range(1, 21)))
        enc = data["steps"][0]["payload"]
        self.assertEqual([sc["kind"] for sc in enc["scenarios"]], ["general", "funny"])
        self.assertTrue(enc["scenarios"][0]["image_url"].startswith("http://testserver/media/"))
        self.assertEqual(enc["meaning_uz"], "Ma’no new00")
        choice = data["steps"][2]
        self.assertEqual(choice["user_word_id"], data["steps"][0]["user_word_id"])  # birinchi so'zning savoli
        payload = choice["payload"]
        self.assertEqual((payload["ask"], payload["practice"], len(payload["options"])), ("choice", True, 2))
        self.assertNotIn(payload["word"], [o["word"] for o in payload["options"]])
        self.assertNotIn("rating_preview", payload)
        self.assertNotIn("schedule_options", payload)
        write = data["steps"][10]["payload"]
        self.assertEqual((write["ask"], write["practice"], write["answer"]["word"]), ("input", True, "new0"))
        gap = data["steps"][15]["payload"]
        self.assertEqual((gap["word"], gap["min_words"]), ("new0", 5))
        self.assertIsNone(data["story"])  # hikoya sukut bo'yicha o'chiq

    def test_reviews_first_one_question_each(self):
        for i in range(3):
            word(self.user, f"new{i}")
        a = set_due(word(self.user, "alpha"), days_ago=3, interval=1)
        b = set_due(word(self.user, "beta"), days_ago=2, interval=2)
        c = set_due(word(self.user, "gamma"), days_ago=1, interval=4)
        data = self.create(mode="daily")
        first = data["steps"][:3]
        self.assertEqual([(s["user_word_id"], s["type"]) for s in first],
                         [(a.id, "active_recall"), (b.id, "reverse_recall"), (c.id, "context_transfer")])
        self.assertTrue(all(s["payload"]["ask"] == "self" and not s["payload"]["practice"] for s in first))
        self.assertEqual(first[0]["progress"], {"remembered": 0, "level": 1, "next_if_correct_uz": "2 kundan so‘ng"})
        self.assertEqual([s["type"] for s in data["steps"][3:]].count("encoding"), 3)

    def test_backlog_of_reviews_holds_new_words_back(self):
        VocabSettings.objects.update_or_create(pk=1, defaults={"session_max_reviews": 2})
        word(self.user, "fresh")
        for i in range(3):
            set_due(word(self.user, f"due{i}"), days_ago=i + 1)
        data = self.create(mode="daily")
        self.assertEqual([s["type"] for s in data["steps"]], ["reverse_recall", "reverse_recall"])

    def test_daily_quota_follows_the_profile(self):
        for i in range(8):
            word(self.user, f"new{i}")
        with mock.patch("vocab.services.memory.daily_new_words", return_value=2):
            data = self.create(mode="daily")
        self.assertEqual([s["type"] for s in data["steps"]].count("encoding"), 2)

    def test_ready_words_fill_an_empty_queue(self):
        for i in range(7):
            make_sense(f"ready{i}", meaning=f"tayyor {i}", ready=True, level="A2")
        make_sense("hard", meaning="qiyin", ready=True, level="C1")
        make_sense("notready", meaning="tayyor emas")
        summary = self.api.get("/api/v1/me/words/summary").json()
        self.assertEqual((summary["new_count"], summary["due_count"]), (8, 8))
        self.assertEqual(UserWord.objects.count(), 0)  # sanash so'z qo'shmaydi
        data = self.create(mode="daily")
        mine = UserWord.objects.filter(user=self.user)
        self.assertEqual(mine.count(), 5)  # bir mashqqa 5 ta yangi so'z
        self.assertEqual(set(mine.values_list("source", flat=True)), {"suggested"})
        self.assertNotIn("hard", set(mine.values_list("sense__word_display", flat=True)))  # avval o'z darajasi
        self.assertEqual([s["type"] for s in data["steps"]].count("encoding"), 5)
        choice = next(s for s in data["steps"] if s["type"] == "active_recall")["payload"]
        self.assertEqual(len(choice["options"]), 2)  # noto'g'ri variantlar tayyor lug'atdan

    def test_ready_words_come_by_level_then_frequency(self):
        for name, pos, level in (("the", "determiner", "A2"), ("borrow", "verb", "A2"), ("time", "noun", "A2"),
                                 ("water", "noun", "A1"), ("year", "noun", "B1")):
            make_sense(name, pos=pos, meaning=f"{name} ma’nosi", ready=True, level=level)
        from vocab.services import suggest

        with mock.patch("vocab.services.present.user_level", return_value="A2"):
            added = suggest.top_up(self.user, 5)
        self.assertEqual([uw.sense.word_display for uw in added], ["time", "borrow", "the", "water", "year"])

    def test_resume_today_daily_session(self):
        word(self.user, "one")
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
        uw = word(self.user, "obvious")
        data = self.create(mode="single_word", user_word_id=uw.id)
        # boshqa so'zi yo'q: noto'g'ri variant topilmaydi, «tanlang» savoli tushib qoladi
        self.assertEqual([s["type"] for s in data["steps"]], ["encoding", "reverse_recall", "sentence"])
        known = set_due(word(self.user, "known"))
        word(self.user, "third")
        data = self.create(mode="single_word", user_word_id=known.id)
        self.assertEqual([s["type"] for s in data["steps"]], ["active_recall", "reverse_recall", "sentence"])
        self.assertTrue(all(s["payload"].get("practice", True) for s in data["steps"]))
        rr = data["steps"][1]["payload"]
        self.assertEqual(rr["answer"], {"word": "known", "meaning_uz": "ma’no known0"})
        self.assertEqual((rr["letters"], rr["max_hints"], rr["feedback"]["synonym_prefix_hint"]), (5, 2, "kn…"))
        bad = self.api.post(URL, {"mode": "single_word"}, format="json")
        self.assertEqual(bad.status_code, 400)

    def test_hard_words_mode(self):
        uw = set_due(word(self.user, "tricky"))
        session = ReviewSession.objects.create(user=self.user, mode="daily", total_steps=1)
        ReviewStep.objects.create(session=session, index=1, type="reverse_recall", user_word=uw, outcome="no_recall",
                                  rating=1, result={"outcome": "no_recall"}, answered_at=timezone.now())
        data = self.create(mode="hard_words")
        self.assertEqual([(s["type"], s["payload"]["ask"], s["payload"]["practice"]) for s in data["steps"]],
                         [("reverse_recall", "input", True)])

    def test_context_scene_is_not_exposed(self):
        set_due(word(self.user, "gamma"), interval=4)
        ct = self.create(mode="daily")["steps"][0]
        self.assertEqual((ct["type"], ct["payload"]["chip_uz"]), ("context_transfer", "Yangi vaziyat"))
        self.assertNotIn("scene_id", ct["payload"])


class LearningResultTests(VocabTestCase):
    """Yangi so'zning birinchi kuni: tanishuv sanani belgilaydi, qolgan qadamlar — mashq."""

    def setUp(self):
        super().setUp()
        self.uw = save_word(self.user, make_sense("obvious", synonyms=["clear", "evident"]))
        word(self.user, "other")
        word(self.user, "third")
        resp = self.api.post(URL, {"mode": "single_word", "user_word_id": self.uw.id}, format="json")
        self.session = resp.json()
        self.steps = {s["type"]: s for s in self.session["steps"]}

    def post(self, step, **body):
        return self.api.post(f"{URL}/{self.session['session_id']}/steps/{step['id']}/result", body, format="json")

    def test_encoding_schedules_tomorrow(self):
        self.assertEqual(list(self.steps), ["encoding", "active_recall", "reverse_recall", "sentence"])
        resp = self.post(self.steps["encoding"], seen=True, scenario_kinds_viewed=["general"]).json()
        self.assertFalse(resp["requeued"])
        self.uw.refresh_from_db()
        self.assertIsNotNone(self.uw.introduced_at)
        self.assertEqual(self.uw.recall_stability, 1)
        delta = self.uw.next_due_at - timezone.now()
        self.assertTrue(timedelta(hours=23) < delta <= timedelta(days=1), delta)
        enc = self.steps["encoding"]["payload"]
        self.assertEqual((enc["definition_en"], enc["synonyms"]), ("Definition of obvious.", ["clear", "evident"]))

    def test_practice_answers_do_not_move_the_date(self):
        self.post(self.steps["encoding"], seen=True)
        self.uw.refresh_from_db()
        due = self.uw.next_due_at
        right = self.post(self.steps["active_recall"], rating=3, next_review_days=30).json()  # eski ilova maydoni
        self.assertFalse(right["requeued"])
        wrong = self.post(self.steps["reverse_recall"], outcome="wrong", input_mode="keyboard").json()
        self.assertTrue(wrong["requeued"])
        self.assertEqual(wrong["total_steps"], 5)
        again = wrong["requeued_step"]
        self.assertEqual((again["type"], again["index"], again["requeued_from"]),
                         ("reverse_recall", 5, self.steps["reverse_recall"]["id"]))
        self.assertEqual((again["payload"]["ask"], again["payload"]["practice"]), ("input", True))
        self.assertNotEqual(again["payload"]["scenario_kind"], self.steps["reverse_recall"]["payload"]["scenario_kind"])
        self.uw.refresh_from_db()
        self.assertEqual((self.uw.next_due_at, self.uw.recall_stability), (due, 1))
        self.assertEqual(ReviewStep.objects.get(pk=self.steps["active_recall"]["id"]).result, {"rating": 3})
        # qayta berilgan qadam boshqa qayta berilmaydi
        third = self.api.post(f"{URL}/{self.session['session_id']}/steps/{again['id']}/result",
                              {"outcome": "no_recall"}, format="json").json()
        self.assertFalse(third["requeued"])

    def test_wrong_choice_is_asked_again_with_the_same_options(self):
        resp = self.post(self.steps["active_recall"], rating=1, elapsed_ms=4000).json()
        self.assertTrue(resp["requeued"])
        self.assertEqual(resp["requeued_step"]["payload"]["options"], self.steps["active_recall"]["payload"]["options"])
        dup = self.post(self.steps["active_recall"], rating=4).json()
        self.assertTrue(dup["duplicate"])

    def test_sentence_step_keeps_no_text(self):
        resp = self.post(self.steps["sentence"], done=True, input_mode="voice",
                         text="It was obvious that he was tired").json()
        self.assertEqual((resp["accepted"], resp["requeued"]), (True, False))
        step = ReviewStep.objects.get(pk=self.steps["sentence"]["id"])
        self.assertEqual(step.result, {"done": True, "input_mode": "voice"})
        self.assertIsNone(step.rating)

    def test_old_app_can_skip_the_sentence_step(self):
        resp = self.post(self.steps["sentence"], skipped=True)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(ReviewStep.objects.get(pk=self.steps["sentence"]["id"]).result,
                         {"done": False, "input_mode": None})

    def test_invalid_rating(self):
        resp = self.post(self.steps["active_recall"], rating=7)
        self.assertEqual((resp.status_code, resp.json()["code"]), (400, "invalid_result"))

    def test_exact_with_hint_is_assisted_and_requeued(self):
        resp = self.post(self.steps["reverse_recall"], outcome="exact", hints_used=1, input_mode="voice",
                         heard_text="obvious").json()
        step = ReviewStep.objects.get(pk=self.steps["reverse_recall"]["id"])
        self.assertEqual((step.outcome, step.rating), ("assisted", 2))
        self.assertTrue(resp["requeued"])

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


class ReviewResultTests(VocabTestCase):
    """Takror kunlari: bitta savol, javobi so'zni zinapoyada ko'taradi yoki 1 kunga tushiradi."""

    def setUp(self):
        super().setUp()
        self.a = set_due(word(self.user, "alpha"), days_ago=3, interval=1)   # so'z → ma'no
        self.b = set_due(word(self.user, "beta"), days_ago=2, interval=2)    # rasm → so'z
        self.c = set_due(word(self.user, "gamma"), days_ago=1, interval=15)  # stage 5 → rasm → so'z
        self.session = self.api.post(URL, {"mode": "daily"}, format="json").json()
        self.by_word = {s["user_word_id"]: s for s in self.session["steps"]}

    def post(self, step_id, **body):
        return self.api.post(f"{URL}/{self.session['session_id']}/steps/{step_id}/result", body, format="json").json()

    def test_remembered_climbs_one_step(self):
        resp = self.post(self.by_word[self.a.id]["id"], rating=3)
        self.assertFalse(resp["requeued"])
        self.a.refresh_from_db()
        self.assertEqual(self.a.recall_stability, 2)
        self.assertEqual(resp["next_due_at"], memory.utc_iso(self.a.next_due_at))
        self.assertGreater(self.a.next_due_at, timezone.now() + timedelta(days=1, hours=23))
        self.post(self.by_word[self.c.id]["id"], outcome="exact")
        self.c.refresh_from_db()
        self.assertEqual(self.c.recall_stability, 30)
        # javob berilgan so'z endi 1 marta eslangan
        got = {s["user_word_id"]: s for s in self.api.get(f"{URL}/{self.session['session_id']}").json()["steps"]}
        self.assertEqual(got[self.a.id]["progress"]["remembered"], 1)

    def test_forgotten_falls_to_one_day_and_is_asked_again(self):
        resp = self.post(self.by_word[self.c.id]["id"], outcome="no_recall")
        self.assertTrue(resp["requeued"])
        self.c.refresh_from_db()
        self.assertEqual(self.c.recall_stability, 1)
        self.assertLess(self.c.next_due_at, timezone.now() + timedelta(days=1, minutes=1))
        # qayta so'ralganda to'g'ri javob berilsa ham bugun ko'tarilmaydi
        again = self.post(resp["requeued_step_id"], outcome="exact")
        self.assertFalse(again["requeued"])
        self.c.refresh_from_db()
        self.assertEqual(self.c.recall_stability, 1)

    def test_recognition_failed_is_not_a_lapse(self):
        resp = self.post(self.by_word[self.b.id]["id"], outcome="recognition_failed")
        self.assertFalse(resp["requeued"])
        before = self.b.next_due_at
        self.b.refresh_from_db()
        self.assertEqual((self.b.recall_stability, self.b.next_due_at), (2, before))

    def test_review_picture_rotates_with_the_stage(self):
        low = sessions._words_qs(self.user).get(pk=self.a.pk)
        high = sessions._words_qs(self.user).get(pk=self.b.pk)
        self.assertEqual(sessions.build_payload("active_recall", low, self.user)["reveal"]["example_en"],
                         "A general alpha example.")
        self.assertEqual(sessions.build_payload("active_recall", high, self.user)["reveal"]["example_en"],
                         "A funny beta example.")


class SummaryAndStoryTests(VocabTestCase):
    def test_summary_numbers(self):
        a = set_due(word(self.user, "alpha"), interval=1)
        b = set_due(word(self.user, "beta"), interval=2)
        c = set_due(word(self.user, "gamma"), interval=4)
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
        self.assertEqual(item["next_review_label"], "ertaga")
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

    def test_learning_steps_do_not_count_as_reviewed_words(self):
        """Faqat tanishuv va gap tuzilgan mashqda baholangan so'z yo'q — hisobot bo'sh, lekin xatosiz."""
        uw = word(self.user, "solo")
        data = self.api.post(URL, {"mode": "single_word", "user_word_id": uw.id}, format="json").json()
        sid = data["session_id"]
        steps = {s["type"]: s for s in data["steps"]}
        self.api.post(f"{URL}/{sid}/steps/{steps['encoding']['id']}/result", {"seen": True}, format="json")
        self.api.post(f"{URL}/{sid}/steps/{steps['sentence']['id']}/result", {"done": False}, format="json")
        summary = self.api.post(f"{URL}/{sid}/complete").json()
        self.assertEqual((summary["total"], summary["minutes"]), (0, 0))


class StoryTests(VocabTestCase):
    """Hikoya sukut bo'yicha o'chiq; admin yoqsa, avvalgidek ishlaydi."""

    def setUp(self):
        super().setUp()
        VocabSettings.objects.update_or_create(pk=1, defaults={"story_enabled": True})

    def test_story_flow_ai(self):
        words = [save_word(self.user, make_sense(w)) for w in ("enormous", "attempt", "obvious")]
        set_due(words[2], interval=2)  # obvious: takrorlanadigan so'z -> eslash bo'shlig'i
        data = self.api.post(URL, {"mode": "daily"}, format="json").json()
        self.assertEqual(data["steps"][0]["user_word_id"], words[2].id)
        story_id = data["story"]["id"]
        pending = self.api.get(f"/api/v1/stories/{story_id}").json()
        self.assertEqual((pending["status"], pending["scenes"]), ("pending", []))

        # so'zlar mashq tartibida: w1 — takrorlanadigan obvious, w2 — enormous, w3 — attempt
        story_ai = {"scene1": {"sentence": "An enormous elephant made an attempt to hide.",
                               "targets": [{"key": "w2", "surface": "enormous", "pos": "adjective"},
                                           {"key": "w3", "surface": "attempt", "pos": "noun"}]},
                    "scene2": {"before": "It was", "after": "that everyone could see him.", "answer_key": "w1",
                               "answer_surface": "obvious"},
                    "scene3": {"sentence": "His enormous plan failed.",
                               "targets": [{"key": "w2", "surface": "enormous", "pos": "adjective"}]}}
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
        resp = self.api.post(f"{URL}/{data['session_id']}/steps/{step_id}/result",
                             {"recall_outcome": "shown", "words_opened": [noun.id]}, format="json")
        self.assertTrue(resp.json()["accepted"])
        story_step = ReviewStep.objects.get(pk=step_id)
        self.assertEqual((story_step.outcome, story_step.user_word_id), ("shown", words[2].id))
        words[2].refresh_from_db()
        self.assertEqual(words[2].recall_stability, 2)  # hikoya takrorlash hisoblanmaydi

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
        self.assertEqual(data["total_steps"], 3)  # tanishuv, yozish, gap
        self.assertNotIn("story", [s["type"] for s in data["steps"]])
        self.assertEqual(UserWord.objects.count(), 1)
