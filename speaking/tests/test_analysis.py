from django.test import SimpleTestCase

from speaking.services.analysis import fluency
from speaking.services.analysis.report import filter_errors
from speaking.services.llm.claude import build_chat_messages, clean_spoken_text


def w(word, start, end, p=0.9):
    return {"word": word, "start": start, "end": end, "probability": p}


class FluencyTests(SimpleTestCase):
    def test_counts_pauses_fillers_and_runs(self):
        words = [w("Um,", 0.0, 0.3), w("I", 0.4, 0.5), w("went", 0.5, 0.8), w("there", 0.8, 1.1),
                 w("uh", 1.9, 2.1), w("yesterday", 2.2, 2.8)]
        m = fluency.compute([words])
        self.assertEqual(m["filler_count"], 2)
        self.assertEqual(m["fillers"], {"um": 1, "uh": 1})
        self.assertEqual(m["long_pauses"], 1)  # 1.1 -> 1.9
        self.assertEqual(m["total_words"], 4)
        self.assertGreater(m["words_per_minute"], 0)
        self.assertTrue(0 <= m["score"] <= 100)

    def test_empty(self):
        m = fluency.compute([[], None])
        self.assertEqual(m["total_words"], 0)
        self.assertEqual(m["score"], 0)

    def test_like_is_filler_only_near_pause(self):
        words = [w("I", 0, 0.2), w("like", 0.2, 0.4), w("tea", 0.4, 0.7)]
        self.assertEqual(fluency.compute([words])["filler_count"], 0)
        words = [w("it", 0, 0.2), w("was", 0.2, 0.4), w("like", 0.4, 0.6), w("huge", 1.2, 1.5)]
        self.assertEqual(fluency.compute([words])["fillers"].get("like"), 1)


class ReportHelpersTests(SimpleTestCase):
    def test_filter_errors_removes_noops_and_duplicates(self):
        errs = [
            {"original": "I goed", "corrected": "I went"},
            {"original": "it is cheap.", "corrected": "It is cheap"},
            {"original": "I goed", "corrected": "I went"},
        ]
        self.assertEqual(len(filter_errors(errs)), 1)


class ChatHelpersTests(SimpleTestCase):
    def test_clean_spoken_text(self):
        self.assertEqual(clean_spoken_text("**Great!** 😀 Tell me\n- more"), "Great! Tell me more")

    def test_messages_start_with_user_and_alternate(self):
        class T:
            def __init__(self, role, text):
                self.role, self.text = role, text

        turns = [T("ai", "Hi! Where did you go?"), T("user", "I goed to park"), T("ai", "Oh nice?"), T("user", "yes")]
        msgs = build_chat_messages(turns, 20, "Travel")
        self.assertEqual(msgs[0]["role"], "user")
        self.assertEqual([m["role"] for m in msgs], ["user", "assistant", "user", "assistant", "user"])
        msgs = build_chat_messages(turns, 2, "Travel")
        self.assertEqual(msgs[0]["role"], "user")
        self.assertEqual(msgs[-1]["content"], "yes")


class GroqRequestTests(SimpleTestCase):
    def test_multipart_request_builds_for_both_modes(self):
        import httpx

        from speaking.models import AISettings
        from speaking.services.stt.groq import GROQ_URL, form_data

        cfg = AISettings()
        for mode in ("chat", "verbatim"):
            model, data = form_data(mode, cfg)
            request = httpx.Request("POST", GROQ_URL, data=data, files={"file": ("a.m4a", b"123", "audio/mp4")})
            body = request.read()
            self.assertIn(model.encode(), body)
            self.assertEqual(body.count(b'name="timestamp_granularities[]"'), 2 if mode == "verbatim" else 1)
