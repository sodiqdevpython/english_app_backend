from datetime import timedelta
from unittest import mock

from django.utils import timezone

from vocab.models import DictionaryEntry, MemoryTrack, RecentSearch, Scenario, UserWord
from vocab.services import home, memory

from .helpers import VocabTestCase, illustration, make_sense, save_word, set_due


class SearchTests(VocabTestCase):
    def setUp(self):
        super().setUp()
        self.n1 = make_sense("issue", "noun", "muammo, masala", content=False)
        self.n2 = make_sense("issue", "noun", "jurnal soni, nashr", content=False)
        self.v = make_sense("issue", "verb", "rasmiy ravishda chiqarmoq", content=False)
        self.obvious = make_sense("obvious")

    def test_found_with_senses_and_recent(self):
        resp = self.api.get("/api/v1/dictionary/search", {"q": "Issue"})
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data["status"], "found")
        self.assertEqual(data["entry"]["headword"], "issue")
        self.assertEqual([s["pos"] for s in data["entry"]["senses"]], ["noun", "noun", "verb"])
        self.assertEqual(data["entry"]["senses"][0]["example"]["highlight"], "issue")
        self.assertFalse(data["entry"]["senses"][0]["saved"])
        recent = self.api.get("/api/v1/me/recent-searches").json()
        self.assertEqual(recent[0]["query"], "issue")
        self.assertEqual(recent[0]["gloss_uz"], "3 ta ma’no")

    def test_lemma_and_prefix(self):
        self.assertEqual(self.api.get("/api/v1/dictionary/search", {"q": "issues"}).json()["status"], "found")
        data = self.api.get("/api/v1/dictionary/search", {"q": "obv"}).json()
        self.assertEqual(data["entry"]["headword"], "obvious")

    def test_in_library_when_all_senses_saved(self):
        uw = save_word(self.user, self.obvious)
        data = self.api.get("/api/v1/dictionary/search", {"q": "obvious"}).json()
        self.assertEqual(data["status"], "in_library")
        self.assertEqual(data["user_word_id"], uw.id)
        self.assertEqual(self.api.get("/api/v1/me/recent-searches").json()[0]["gloss_uz"], "yaqqol")
        save_word(self.user, self.n1)
        self.assertEqual(self.api.get("/api/v1/dictionary/search", {"q": "issue"}).json()["status"], "found")

    def test_not_found_and_invalid(self):
        data = self.api.get("/api/v1/dictionary/search", {"q": "gobsmacked"}).json()
        self.assertEqual(data["status"], "not_found")
        self.assertIsNone(data["entry"])
        self.assertFalse(RecentSearch.objects.filter(query="gobsmacked").exists())
        resp = self.api.get("/api/v1/dictionary/search", {"q": "12$"})
        self.assertEqual(resp.status_code, 400)
        self.assertEqual(resp.json()["code"], "invalid_query")

    def test_draft_hidden_from_others(self):
        make_sense("secretword", status=DictionaryEntry.Status.DRAFT)
        self.assertEqual(self.api.get("/api/v1/dictionary/search", {"q": "secretword"}).json()["status"], "not_found")

    def test_requires_auth(self):
        self.api.force_authenticate(None)
        resp = self.api.get("/api/v1/dictionary/search", {"q": "issue"})
        self.assertEqual(resp.status_code, 401)


class LibraryTests(VocabTestCase):
    def setUp(self):
        super().setUp()
        self.obvious = make_sense("obvious")

    def test_save_is_idempotent_and_creates_two_tracks(self):
        body = {"sense_id": self.obvious.id, "source": "lesson", "context_sentence": "It was obvious.",
                "context_ref": {"type": "lesson", "id": 9}}
        resp = self.api.post("/api/v1/me/words", body, format="json")
        self.assertEqual(resp.status_code, 201)
        row = resp.json()["user_word"]
        self.assertEqual((row["word"], row["pos_short"], row["status"], row["mastery_level"]),
                         ("obvious", "adj.", "learning", 0))
        self.assertTrue(row["image_url"].startswith("http://testserver/media/vocab/img/"))
        uw = UserWord.objects.get(pk=row["id"])
        self.assertEqual(set(uw.tracks.values_list("track", flat=True)), {"recognition", "recall"})
        again = self.api.post("/api/v1/me/words", body, format="json")
        self.assertEqual((again.status_code, again.json()["user_word"]["id"]), (200, row["id"]))

    def test_save_validation(self):
        self.assertEqual(self.api.post("/api/v1/me/words", {"sense_id": 99999}, format="json").status_code, 404)
        resp = self.api.post("/api/v1/me/words", {"sense_id": self.obvious.id, "source": "x"}, format="json")
        self.assertEqual(resp.status_code, 400)

    def test_delete(self):
        uw = save_word(self.user, self.obvious)
        self.assertEqual(self.api.delete(f"/api/v1/me/words/{uw.id}").status_code, 204)
        self.assertFalse(UserWord.objects.filter(pk=uw.id).exists())
        self.assertEqual(self.api.delete(f"/api/v1/me/words/{uw.id}").status_code, 404)

    def test_save_triggers_content_generation_when_missing(self):
        bare = make_sense("routine", "noun", "kundalik tartib", content=False)
        with mock.patch("vocab.tasks.ensure_sense_content.delay") as delay, \
                self.captureOnCommitCallbacks(execute=True):
            self.api.post("/api/v1/me/words", {"sense_id": bare.id}, format="json")
        delay.assert_called_once_with(bare.id, self.user.id)

    def test_list_counts_filters_and_cursor(self):
        words = [save_word(self.user, make_sense(f"word{i}", meaning=f"ma’no {i}")) for i in range(5)]
        set_due(words[0], memory.RECALL, days_ago=1)
        mastered = words[1]
        t = memory.ensure_tracks(mastered)[memory.RECALL]
        t.state, t.stability, t.reps, t.due_at = MemoryTrack.State.REVIEW, 30, 3, timezone.now() + timedelta(days=30)
        t.save()
        memory.refresh_denormalized(mastered)
        data = self.api.get("/api/v1/me/words", {"limit": 2}).json()
        self.assertEqual(data["counts"], {"saved": 5, "mastered": 1, "learning": 4, "due": 1, "mastered_ratio": 0.2})
        self.assertEqual([i["word"] for i in data["items"]], ["word4", "word3"])
        self.assertEqual(data["remaining"], 3)
        page2 = self.api.get("/api/v1/me/words", {"limit": 2, "cursor": data["next_cursor"]}).json()
        self.assertEqual([i["word"] for i in page2["items"]], ["word2", "word1"])
        page3 = self.api.get("/api/v1/me/words", {"limit": 2, "cursor": page2["next_cursor"]}).json()
        self.assertEqual(([i["word"] for i in page3["items"]], page3["next_cursor"], page3["remaining"]),
                         (["word0"], None, 0))
        due = self.api.get("/api/v1/me/words", {"state": "due"}).json()["items"]
        self.assertEqual([(i["word"], i["status"]) for i in due], [("word0", "due")])
        m = self.api.get("/api/v1/me/words", {"state": "mastered"}).json()["items"]
        self.assertEqual([(i["word"], i["status"], i["mastery_level"]) for i in m], [("word1", "mastered", 4)])
        self.assertEqual(len(self.api.get("/api/v1/me/words", {"state": "learning"}).json()["items"]), 4)
        self.assertEqual([i["word"] for i in self.api.get("/api/v1/me/words", {"q": "ma’no 3"}).json()["items"]],
                         ["word3"])

    def test_summary_and_home(self):
        new = [save_word(self.user, make_sense(f"new{i}")) for i in range(8)]
        due = save_word(self.user, make_sense("dueword"))
        set_due(due, memory.RECALL)
        data = self.api.get("/api/v1/me/words/summary").json()
        self.assertEqual((data["due_count"], data["new_count"], data["review_count"]), (7, 6, 1))
        self.assertEqual(data["estimated_minutes"], 3)  # 7 * 20 s
        self.assertEqual(len(data["preview_images"]), 3)
        self.assertEqual(data["counts"], {"saved": 9, "mastered": 0, "learning": 9, "due": 1})
        h = home.home_summary(self.user)
        self.assertEqual(set(h), {"due_count", "new_count", "review_count", "estimated_minutes", "preview_images"})
        # bugun 6 ta yangi so'z tanishtirildi -> yangi kvota tugadi
        UserWord.objects.filter(id__in=[w.id for w in new[:6]]).update(introduced_at=timezone.now())
        self.assertEqual(home.home_summary(self.user)["new_count"], 0)


class WordDetailTests(VocabTestCase):
    def setUp(self):
        super().setUp()
        self.sense = make_sense("obvious")
        Scenario.objects.create(sense=self.sense, kind="personal", interest="Gaming",
                                illustration=illustration("gaming"), example_en="His hiding spot was obvious.",
                                highlight="obvious", translation_uz="Yashiringan joyi yaqqol ko‘rinardi.")

    def test_detail_without_interests(self):
        uw = save_word(self.user, self.sense)
        data = self.api.get(f"/api/v1/me/words/{uw.id}").json()
        self.assertEqual([s["kind"] for s in data["scenarios"]], ["general", "funny"])
        self.assertEqual(data["personal"]["status"], "no_interest")
        self.assertEqual((data["saved"], data["status"], data["word"], data["pos"]), (True, "learning", "obvious",
                                                                                     "adjective"))
        self.assertEqual(data["meaning_uz"], "yaqqol, ayon, aniq")

    def test_detail_with_interest_picks_personal(self):
        uw = save_word(self.user, self.sense)
        with mock.patch("vocab.services.present.user_interests", return_value=["Gaming", "IT"]):
            data = self.api.get(f"/api/v1/me/words/{uw.id}").json()
        self.assertEqual([s["kind"] for s in data["scenarios"]], ["general", "personal", "funny"])
        self.assertEqual(data["scenarios"][1]["interest"], "Gaming")
        self.assertEqual(data["personal"]["status"], "ready")

    def test_missing_personal_is_generated_lazily(self):
        with mock.patch("vocab.services.present.user_interests", return_value=["Futbol"]), \
                mock.patch("vocab.tasks.generate_personal_scenario.delay") as delay, \
                self.captureOnCommitCallbacks(execute=True):
            data = self.api.get(f"/api/v1/senses/{self.sense.id}").json()
        self.assertEqual(data["personal"], {"interest": "Futbol", "status": "generating", "interests": ["Futbol"]})
        self.assertFalse(data["saved"])
        self.assertIsNone(data["status"])
        delay.assert_called_once_with(self.sense.id, "Futbol", self.user.id)

    def test_profile_interests_read_defensively(self):
        from vocab.services.present import user_interests

        class P:
            interests = ["Gaming", "Unknown"]

        user = mock.Mock(profile=P())
        self.assertEqual(user_interests(user), ["Gaming"])
        self.assertEqual(user_interests(self.user), [])
        user2 = mock.Mock(profile=mock.Mock(interests="IT, Kino"))
        self.assertEqual(user_interests(user2), ["IT", "Kino"])

    def test_other_users_word_is_404(self):
        from django.contrib.auth import get_user_model

        other = get_user_model().objects.create_user("bob", password="x" * 8)
        uw = save_word(other, self.sense)
        self.assertEqual(self.api.get(f"/api/v1/me/words/{uw.id}").status_code, 404)
