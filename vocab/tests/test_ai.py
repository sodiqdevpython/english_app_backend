import io
from unittest import mock

from django.test import override_settings

from speaking import errors as speaking_errors
from speaking.services.stt.base import STTResult
from vocab.models import ContextScene, DictionaryEntry, GenerationJob, Illustration, Scenario
from vocab.services import content

from .helpers import SVG, FakeClaude, VocabTestCase, make_sense, save_word

GEN = "/api/v1/dictionary/generate"


def patch_claude(fake):
    return mock.patch("vocab.services.ai.generate.call", fake)


class GenerationTests(VocabTestCase):
    def run_job(self, body, fake):
        with patch_claude(fake), self.captureOnCommitCallbacks(execute=True):
            resp = self.api.post(GEN, body, format="json")
        self.assertEqual(resp.status_code, 202)
        self.assertEqual(resp.json()["status"], "queued")
        return self.api.get(f"{GEN}/{resp.json()['job_id']}").json()

    def test_happy_path(self):
        counter = iter(range(100))
        fake = FakeClaude({"vocab_image": lambda _p: SVG.replace('r="80"', f'r="{next(counter) + 10}"')})
        data = self.run_job({"query": "Gobsmacked", "context_sentence": "I was gobsmacked."}, fake)
        self.assertEqual(data["status"], "succeeded")
        self.assertEqual(data["steps"], {"meaning": "done", "example": "done", "scenario": "done"})
        self.assertIsNone(data["error"])
        entry = data["entry"]
        self.assertEqual((entry["headword"], entry["senses_count"]), ("gobsmacked", 1))
        sense = entry["senses"][0]
        self.assertEqual((sense["meaning_uz"], sense["pos"], sense["saved"]), ("hayratda qolgan", "adjective", False))
        self.assertTrue(sense["image_url"].startswith("http://testserver/media/vocab/img/"))
        db_entry = DictionaryEntry.objects.get(headword="gobsmacked")
        self.assertEqual((db_entry.source, db_entry.status, db_entry.created_by), ("ai", "published", self.user))
        s = db_entry.senses.get()
        self.assertEqual(s.synonyms, ["amazed", "astonished"])  # so'zning o'zi sinonimlardan chiqarildi
        self.assertEqual(set(s.scenarios.values_list("kind", flat=True)), {"general", "funny"})
        self.assertEqual(ContextScene.objects.filter(sense=s).count(), 1)
        self.assertEqual(Illustration.objects.filter(sense=s, source="ai").count(), 3)
        self.assertEqual(s.thumbnail, s.scenarios.get(kind="funny").illustration)
        purposes = [p for p, _ in fake.calls]
        self.assertEqual(purposes.count("vocab_entry"), 1)
        self.assertEqual(purposes.count("vocab_image"), 3)
        # endi qidiruvda topiladi va saqlash mumkin
        self.assertEqual(self.api.get("/api/v1/dictionary/search", {"q": "gobsmacked"}).json()["status"], "found")
        self.assertEqual(self.api.post("/api/v1/me/words", {"sense_id": s.id, "source": "ai_generated"},
                                       format="json").status_code, 201)

    def test_existing_word_is_not_regenerated(self):
        make_sense("obvious")
        fake = FakeClaude()
        data = self.run_job({"query": "obvious"}, fake)
        self.assertEqual(data["status"], "succeeded")
        self.assertEqual(fake.calls, [])

    def test_not_a_word_fails_with_uzbek_message(self):
        fake = FakeClaude({"vocab_entry": {"is_english_word": False, "headword": "", "ipa": "", "senses": [],
                                           "context_sense_index": None}})
        data = self.run_job({"query": "qwzx", "context_sentence": "qwzx here"}, fake)
        self.assertEqual(data["status"], "failed")
        self.assertEqual(data["error"]["code"], "not_a_word")
        self.assertIn("topilmadi", data["error"]["message_uz"])
        self.assertEqual(data["steps"]["meaning"], "failed")
        self.assertEqual((data["query"], data["context_sentence"]), ("qwzx", "qwzx here"))  # kiritilgan saqlanadi

    def test_ai_outage_fails_job(self):
        data = self.run_job({"query": "flabbergasted"}, FakeClaude(fail={"vocab_entry": "ai_unavailable"}))
        self.assertEqual((data["status"], data["error"]["code"]), ("failed", "ai_unavailable"))
        self.assertFalse(DictionaryEntry.objects.filter(headword="flabbergasted").exists())

    def test_image_failure_keeps_entry(self):
        data = self.run_job({"query": "gobsmacked"}, FakeClaude({"vocab_image": "<p>not svg</p>"}))
        self.assertEqual(data["status"], "succeeded")
        self.assertEqual(data["steps"]["scenario"], "partial")
        self.assertFalse(Scenario.objects.exclude(illustration=None).exists())

    def test_validation_and_daily_limit(self):
        self.assertEqual(self.api.post(GEN, {"query": "12$"}, format="json").json()["code"], "invalid_query")
        from vocab.models import VocabSettings

        VocabSettings.objects.update_or_create(pk=1, defaults={"ai_generations_per_day": 1})
        with mock.patch("vocab.tasks.run_generation_job.delay"):
            self.assertEqual(self.api.post(GEN, {"query": "alpha"}, format="json").status_code, 202)
            resp = self.api.post(GEN, {"query": "beta"}, format="json")
        self.assertEqual((resp.status_code, resp.json()["code"]), (429, "generation_limit"))

    def test_job_of_other_user_is_hidden(self):
        from django.contrib.auth import get_user_model

        other = get_user_model().objects.create_user("bob", password="x" * 8)
        job = GenerationJob.objects.create(user=other, query="x", steps={})
        self.assertEqual(self.api.get(f"{GEN}/{job.id}").status_code, 404)


class PersonalScenarioTests(VocabTestCase):
    def test_generates_personal_scenario_once(self):
        sense = make_sense("obvious")
        fake = FakeClaude()
        with patch_claude(fake):
            sc = content.ensure_personal_scenario(sense, "Gaming")
            again = content.ensure_personal_scenario(sense, "Gaming")
        self.assertEqual((sc.kind, sc.interest), ("personal", "Gaming"))
        self.assertIsNotNone(sc.illustration)
        self.assertIsNone(again)
        self.assertIn("video games", fake.calls[0][1])

    def test_ensure_sense_content_fills_missing(self):
        sense = make_sense("routine", "noun", "kundalik tartib", content=False)
        with patch_claude(FakeClaude()):
            content.ensure_sense_content(sense)
        self.assertFalse(content.sense_needs_content(sense))


class DisambiguateTests(VocabTestCase):
    URL = "/api/v1/dictionary/disambiguate"

    def setUp(self):
        super().setUp()
        self.n1 = make_sense("issue", "noun", "muammo, masala", content=False)
        self.n2 = make_sense("issue", "noun", "jurnal soni, nashr", content=False)
        self.v = make_sense("issue", "verb", "rasmiy ravishda chiqarmoq", content=False)

    def ai(self, **kw):
        base = {"headword": "issue", "pos": "verb", "meaning_uz": "rasmiy ravishda chiqarmoq / e'lon qilmoq",
                "note_uz": "Gapdagi “will issue a statement” ma’noni aniqlab berdi.", "confidence": 0.92,
                "matched_sense": 3, "alternatives": []}
        base.update(kw)
        return FakeClaude({"vocab_disambiguate": base})

    def test_matches_existing_sense(self):
        fake = self.ai()
        with patch_claude(fake):
            data = self.api.post(self.URL, {"sentence": "The company will issue a statement tomorrow.",
                                            "token": "issue"}, format="json").json()
            self.api.post(self.URL, {"sentence": "The company will issue a statement tomorrow.", "token": "issue"},
                          format="json")
        self.assertEqual(data["sense_id"], self.v.id)
        self.assertEqual((data["headword"], data["pos"], data["meaning_uz"]), ("issue", "verb",
                                                                              "rasmiy ravishda chiqarmoq"))
        self.assertFalse(data["needs_choice"])
        self.assertEqual(data["alternatives"], [])
        self.assertEqual(len(fake.calls), 1)  # ikkinchi so'rov keshdan

    def test_ambiguous_needs_choice(self):
        with patch_claude(self.ai(matched_sense=None, confidence=0.3, alternatives=[1, 2])):
            data = self.api.post(self.URL, {"sentence": "What an issue!", "token": "issue"}, format="json").json()
        self.assertIsNone(data["sense_id"])
        self.assertTrue(data["needs_choice"])
        self.assertEqual({a["sense_id"] for a in data["alternatives"]}, {self.n1.id, self.n2.id, self.v.id})

    def test_unknown_word_offers_generation(self):
        fake = FakeClaude({"vocab_disambiguate": {"headword": "relationship", "pos": "noun", "meaning_uz": "munosabat",
                                                  "note_uz": "Kontekstdan aniqlandi.", "confidence": 0.9,
                                                  "matched_sense": None, "alternatives": []}})
        with patch_claude(fake):
            data = self.api.post(self.URL, {"sentence": "Man's relationship to nature.", "token": "relationship"},
                                 format="json").json()
        self.assertEqual((data["sense_id"], data["entry_id"], data["can_generate"]), (None, None, True))
        self.assertEqual(data["meaning_uz"], "munosabat")

    def test_inflected_token_and_saved_flag(self):
        uw = save_word(self.user, self.v)
        with patch_claude(self.ai()):
            data = self.api.post(self.URL, {"sentence": "They issued a card.", "token": "issued,"},
                                 format="json").json()
        self.assertEqual((data["sense_id"], data["in_library"], data["user_word_id"]), (self.v.id, True, uw.id))

    def test_ai_failure_is_503(self):
        with patch_claude(FakeClaude(fail={"vocab_disambiguate": "ai_timeout"})):
            resp = self.api.post(self.URL, {"sentence": "Issue it.", "token": "issue"}, format="json")
        self.assertEqual((resp.status_code, resp.json()["code"]), (503, "ai_unavailable"))


def audio():
    f = io.BytesIO(b"\x00" * 4096)
    f.name = "answer.m4a"
    return f


@mock.patch("speaking.views.audio_duration", return_value=1.4)
class TranscribeTests(VocabTestCase):
    URL = "/api/v1/speech/transcribe"

    @mock.patch("vocab.views.stt_router.transcribe")
    def test_returns_text(self, transcribe, _dur):
        transcribe.return_value = STTResult(text=" Obvious. ", duration=1.4, provider="laptop", model="whisper")
        resp = self.api.post(self.URL, {"audio": audio()}, format="multipart")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json(), {"text": "Obvious.", "duration": 1.4})
        self.assertEqual(transcribe.call_args.args[1], "chat")
        self.assertEqual(transcribe.call_args.kwargs["user"], self.user)

    @mock.patch("vocab.views.stt_router.transcribe")
    def test_empty_text_is_no_speech(self, transcribe, _dur):
        transcribe.return_value = STTResult(text="  ", duration=1.0, provider="laptop")
        resp = self.api.post(self.URL, {"audio": audio()}, format="multipart")
        self.assertEqual((resp.status_code, resp.json()["code"]), (422, "no_speech"))

    @mock.patch("vocab.views.stt_router.transcribe", side_effect=speaking_errors.STTUnavailable())
    def test_stt_unavailable(self, _t, _dur):
        resp = self.api.post(self.URL, {"audio": audio()}, format="multipart")
        self.assertEqual((resp.status_code, resp.json()["code"]), (503, "stt_unavailable"))

    def test_too_long_and_missing(self, dur):
        dur.return_value = 20.0
        resp = self.api.post(self.URL, {"audio": audio()}, format="multipart")
        self.assertEqual((resp.status_code, resp.json()["code"]), (413, "audio_too_long"))
        resp = self.api.post(self.URL, {}, format="multipart")
        self.assertEqual((resp.status_code, resp.json()["code"]), (400, "audio_too_short"))

    @override_settings(DATA_UPLOAD_MAX_MEMORY_SIZE=10 * 1024 * 1024, FILE_UPLOAD_MAX_MEMORY_SIZE=10 * 1024 * 1024)
    def test_too_big(self, _dur):
        big = io.BytesIO(b"\x00" * (5 * 1024 * 1024 + 10))
        big.name = "big.m4a"
        resp = self.api.post(self.URL, {"audio": big}, format="multipart")
        self.assertEqual(resp.status_code, 413)


class SvgSaveTests(VocabTestCase):
    def test_saved_once_per_content(self):
        a = content.save_illustration(SVG, kind="scenario", name_hint="x")
        b = content.save_illustration(SVG, kind="scenario", name_hint="x")
        self.assertEqual(a.pk, b.pk)
        self.assertTrue(a.file.name.startswith("vocab/img/"))
