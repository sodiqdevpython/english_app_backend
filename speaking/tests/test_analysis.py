from django.test import SimpleTestCase

from speaking import prompts
from speaking.services.analysis.report import (
    DISCLAIMER_UZ, REPORT_SCHEMA, allowance_of, band_to_cefr, disclaimer, filter_errors, half_band, mean_band, score,
)
from speaking.services.llm.claude import build_chat_messages, clean_spoken_text


class ReportHelpersTests(SimpleTestCase):
    def test_filter_errors_removes_noops_and_duplicates(self):
        errs = [
            {"original": "I goed", "corrected": "I went"},
            {"original": "it is cheap.", "corrected": "It is cheap"},
            {"original": "I goed", "corrected": "I went"},
        ]
        self.assertEqual(len(filter_errors(errs)), 1)

    def test_half_band_rounds_like_ielts(self):
        self.assertEqual([half_band(v) for v in (6.24, 6.25, 6.74, 6.75, 0, 12, "x", None, float("nan"))],
                         [6.0, 6.5, 6.5, 7.0, 1.0, 9.0, 1.0, 1.0, 1.0])
        self.assertEqual([band_to_cefr(b) for b in (9, 7, 6.5, 5.5, 5, 3.5, 2)],
                         ["C2", "C1", "B2", "B2", "B1", "A2", "A1"])

    def test_score_builds_part_criterion_and_overall_bands(self):
        analysis = {
            "sections": [
                {"part": 3, "coherence": 5, "lexical": 5, "grammar": 5, "comment_uz": "uch"},
                {"part": 1, "coherence": 7, "lexical": 6, "grammar": 6, "comment_uz": "bir"},
            ],
            "coherence_uz": "c", "lexical_uz": "l", "grammar_uz": "g",
        }
        result = score(analysis, [1, 3])
        self.assertEqual([(p["part"], p["band"], p["comment_uz"]) for p in result["parts"]],
                         [(1, 6.5, "bir"), (3, 5.0, "uch")])  # (7+6+6)/3 = 6.33 -> 6.5
        self.assertEqual([(c["key"], c["band"], c["comment_uz"]) for c in result["criteria"]],
                         [("coherence", 6.0, "c"), ("lexical", 5.5, "l"), ("grammar", 5.5, "g")])
        self.assertEqual(result["overall_band"], 5.5)  # (6 + 5.5 + 5.5) / 3 = 5.67 -> 5.5
        # model bo'lim bermasa ball ham yo'q
        self.assertEqual(score({"sections": []}, [0]),
                         {"overall_band": None, "criteria": [], "parts": [], "evidence": []})

    def test_score_keeps_what_the_bands_were_based_on(self):
        analysis = {"sections": [
            {"part": 1, "coherence": 8, "lexical": 8.5, "grammar": 8, "comment_uz": "",
             "evidence": {"less_common_items": ["got my foot in the door", "shot up", "", 7],
                          "complex_structures": ["relative clauses", "conditionals"],
                          "error_sentences": "none or almost none"}},
            # eski yoki buzuq javob: kuzatuvsiz ham ball chiqadi
            {"part": 2, "coherence": 6, "lexical": 6, "grammar": 6, "comment_uz": "", "evidence": "?"},
            {"part": 3, "coherence": 6, "lexical": 6, "grammar": 6, "comment_uz": "",
             "evidence": {"error_sentences": "lots"}},
        ]}
        result = score(analysis, [1, 2, 3])
        self.assertEqual(result["overall_band"], 6.5)  # (6.5 + 7 + 6.5) / 3 = 6.67 -> 6.5
        self.assertEqual(result["evidence"], [
            {"part": 1, "less_common_items": ["got my foot in the door", "shot up"],
             "complex_structures": ["relative clauses", "conditionals"], "error_sentences": "none or almost none"},
            {"part": 2, "less_common_items": [], "complex_structures": [], "error_sentences": ""},
            {"part": 3, "less_common_items": [], "complex_structures": [], "error_sentences": ""},
        ])
        self.assertNotIn("evidence", result["parts"][0])

    def test_the_allowance_lifts_the_overall_and_part_bands_only(self):
        """Tanigich xatolari uchun qo'shimcha: o'rtachaga qo'shilib yaxlitlanadi, mezon ballari o'zgarmaydi."""
        self.assertEqual([mean_band(v, 0.25) for v in ([6, 6, 6], [6, 6, 6.5], [6, 6.5, 6.5], [6.5, 6.5, 6.5])],
                         [6.5, 6.5, 6.5, 7.0])  # 6.0, 6.17, 6.33, 6.5 -> +0.25
        self.assertEqual([mean_band(v) for v in ([6, 6, 6], [6, 6, 6.5], [6, 6.5, 6.5], [6.5, 6.5, 6.5])],
                         [6.0, 6.0, 6.5, 6.5])
        self.assertEqual(mean_band([9, 9, 9], 0.25), 9.0)  # 9 dan oshmaydi
        analysis = {"sections": [
            {"part": 1, "coherence": 8, "lexical": 8, "grammar": 8, "comment_uz": ""},
            {"part": 3, "coherence": 7, "lexical": 7.5, "grammar": 7, "comment_uz": ""},
        ]}
        plain, lifted = score(analysis, [1, 3]), score(analysis, [1, 3], 0.25)
        self.assertEqual([c["band"] for c in plain["criteria"]], [7.5, 8.0, 7.5])
        self.assertEqual([c["band"] for c in lifted["criteria"]], [7.5, 8.0, 7.5])
        self.assertEqual(([p["band"] for p in plain["parts"]], plain["overall_band"]), ([8.0, 7.0], 7.5))
        self.assertEqual(([p["band"] for p in lifted["parts"]], lifted["overall_band"]), ([8.5, 7.5], 8.0))

    def test_the_allowance_setting_is_kept_within_bounds(self):
        class Cfg:
            def __init__(self, value):
                self.report_band_allowance = value

        self.assertEqual([allowance_of(Cfg(v)) for v in (0.25, 0, None, -1, 5, "0.5", "x", float("nan"))],
                         [0.25, 0.0, 0.0, 0.0, 1.0, 0.5, 0.0, 0.0])
        self.assertEqual(allowance_of(object()), 0.0)
        self.assertTrue(disclaimer(0.25).endswith("foydangizga yaxlitlanadi."))
        self.assertEqual(disclaimer(0), DISCLAIMER_UZ)
        self.assertTrue(disclaimer(0.25, english=True).endswith("in your favour."))

    def test_the_examiner_notes_evidence_before_choosing_bands(self):
        """Sxemada kuzatuvlar ballardan oldin turadi: model shu tartibda yozadi, ball dalilga tayanadi."""
        item = REPORT_SCHEMA["properties"]["sections"]["items"]
        order = list(item["properties"])
        self.assertLess(order.index("evidence"), order.index("coherence"))
        self.assertLess(order.index("evidence"), order.index("lexical"))
        self.assertIn("evidence", item["required"])
        self.assertEqual(item["properties"]["evidence"]["properties"]["error_sentences"]["enum"],
                         ["none or almost none", "a few", "about a third", "about half", "most"])

    def test_the_report_prompt_uses_the_whole_scale(self):
        prompt = prompts.DEFAULT_REPORT_SYSTEM_PROMPT
        # ballarni pastga tortgan gap yo'q, 8 va 9 tavsifi bor
        self.assertNotIn("between band 4.5 and 7", prompt)
        for needle in ("the whole scale from 1 to 9", "8: less common and idiomatic items appear in most answers",
                       "9: a full range of structures", "error_sentences", "less_common_items",
                       "Marking a strong speaker down is as serious a mistake as marking a weak one up",
                       "Answers that arrive in pieces"):
            self.assertIn(needle, prompt)
        # tanigich tushirib qoldirgan qo'shimchalar o'quvchining xatosi emas
        self.assertIn('drops or changes a final "-s", "-ed" or "-ing"', prompts.ASR_NOTE_REPORT)
        self.assertIn("never give a lower band because part of the transcript is hard to read",
                      prompts.ASR_NOTE_REPORT)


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
        # mavzusiz (erkin) suhbat
        self.assertIn("free conversation", build_chat_messages(turns, 20, "")[0]["content"])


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
