from django.test import SimpleTestCase

from shadowing.services.normalize import build_segments, clean_text, fix_casing


def snip(start, duration, text):
    return {"start": start, "duration": duration, "text": text}


def texts(segments):
    return [s["text"] for s in segments]


class CleanTextTests(SimpleTestCase):
    def test_removes_noise_labels_and_breaks(self):
        self.assertEqual(clean_text("[Music]"), "")
        self.assertEqual(clean_text(">> How are you doing?"), "How are you doing?")
        self.assertEqual(clean_text("TK: Hello Ms. Smith,\xa0\nI’m Tom Kelley."), "Hello Ms. Smith, I’m Tom Kelley.")
        self.assertEqual(clean_text("— How are you?\n— I'm good too."), "How are you? I'm good too.")
        self.assertEqual(clean_text("comes (dun dun duuuuhn!) the ♪ la la ♪ interview"), "comes the interview")
        self.assertEqual(clean_text("<i>Well</i> , okay"), "Well, okay")

    def test_casing(self):
        self.assertEqual(fix_casing("i think i'm ready"), "I think I'm ready")
        self.assertEqual(fix_casing("THIS IS ALL CAPS. AND MORE"), "This is all caps. And more")
        self.assertEqual(fix_casing("as the hottest year", capitalize=False), "as the hottest year")


class BuildSegmentsTests(SimpleTestCase):
    def test_merges_fragments_into_sentences_and_keeps_continuations_lowercase(self):
        # UN nutqi subtitrlaridan (qo'lda yozilgan): gap bo'laklarga bo'lingan
        snippets = [
            snip(41.80, 1.77, "As an actor,"),
            snip(43.57, 3.50, "I pretend for a living. I play fictitious characters, often"),
            snip(47.62, 2.00, "solving fictitious problems."),
            snip(50.08, 4.22, "I believe that mankind has looked at climate change in that same way."),
        ]
        segs = build_segments(snippets)
        self.assertEqual(texts(segs), [
            "As an actor, I pretend for a living.",
            "I play fictitious characters, often solving fictitious problems.",
            "I believe that mankind has looked at climate change in that same way.",
        ])
        for seg in segs:
            self.assertLess(seg["start_ms"], seg["end_ms"])
        self.assertEqual([s["start_ms"] for s in segs], sorted(s["start_ms"] for s in segs))

    def test_long_sentence_split_at_punctuation_or_conjunction(self):
        snippets = [
            snip(73.20, 6.28, "Droughts are intensifying, our oceans are acidifying with methane plumes rising up from "
                              "the ocean floor,"),
            snip(79.72, 7.08, "we are seeing extreme weather events, and the West Antarctic and Greenland ice sheets "
                              "melting at unprecedented rates,"),
            snip(87.06, 2.66, "decades ahead of scientific projections."),
        ]
        segs = build_segments(snippets)
        self.assertGreater(len(segs), 2)
        for seg in segs:
            n = len(seg["text"].split())
            self.assertLessEqual(n, 14, seg["text"])
            self.assertGreaterEqual(n, 3, seg["text"])
        self.assertEqual(segs[0]["text"], "Droughts are intensifying,")
        self.assertTrue(segs[1]["text"].startswith("our oceans"))  # davomi kichik harf bilan
        self.assertTrue(segs[-1]["text"].endswith("projections."))
        self.assertEqual(" ".join(texts(segs)).split(), " ".join(s["text"] for s in snippets).split())

    def test_split_does_not_end_on_function_word(self):
        snippets = [snip(41.94, 12.96, "and 'well' is typically used when we're thinking about what to say next or "
                                       "when there is some doubt.")]
        segs = build_segments(snippets)
        for seg in segs:
            self.assertNotRegex(seg["text"], r"\b(or|and|to|the)$")

    def test_short_dialogue_lines_are_merged_but_not_across_long_pauses(self):
        snippets = [
            snip(12.67, 1.66, "Good morning! "),
            snip(14.40, 3.07, "Can I get a coffee, please?"),
            snip(25.0, 1.5, "Sure thing."),  # oldidan 7 s pauza — qo'shilmaydi
            snip(36.22, 3.46, "Would you like it for here or to go?"),
        ]
        segs = build_segments(snippets)
        self.assertEqual(texts(segs), ["Good morning! Can I get a coffee, please?", "Sure thing.",
                                       "Would you like it for here or to go?"])

    def test_noise_and_speaker_labels(self):
        snippets = [
            snip(0.0, 2.0, "[Music]"),
            snip(128.0, 1.5, ">> How are you doing?"),
            snip(129.5, 3.0, ">> I’m great, thank you, and you?"),
            snip(178.0, 4.0, "TK: Hello Ms. Smith, I’m Tom Kelley.  Thanks so much for coming in."),
        ]
        segs = build_segments(snippets)
        joined = " ".join(texts(segs))
        self.assertNotIn("Music", joined)
        self.assertNotIn(">>", joined)
        self.assertNotIn("TK:", joined)
        self.assertIn("Hello Ms. Smith, I’m Tom Kelley.", joined)  # "Ms." gap oxiri emas

    def test_padding_within_bounds_and_no_overlap(self):
        snippets = [
            snip(1.0, 2.0, "This is the first full sentence here."),
            snip(3.1, 2.0, "This is the second full sentence here."),
            snip(9.0, 2.0, "And this is the third one, at the end."),
        ]
        segs = build_segments(snippets, duration_ms=11100)
        self.assertEqual(segs[0]["start_ms"], 850)  # −150 ms
        self.assertLessEqual(segs[0]["end_ms"], segs[1]["start_ms"])  # 100 ms bo'shliq bo'linadi
        self.assertEqual(segs[1]["end_ms"], 5100 + 250)
        self.assertEqual(segs[2]["start_ms"], 9000 - 150)
        self.assertEqual(segs[2]["end_ms"], 11100)  # video oxiridan oshmaydi

    def test_clip_window(self):
        snippets = [snip(i * 3.0, 2.8, f"Sentence number {i} is right here.") for i in range(20)]
        segs = build_segments(snippets, clip_start_ms=15000, clip_end_ms=30000)
        self.assertEqual(texts(segs)[0], "Sentence number 5 is right here.")
        self.assertEqual(texts(segs)[-1], "Sentence number 9 is right here.")

    def test_auto_captions_without_punctuation_split_on_pauses(self):
        words = "so today we are going to talk about coffee and why people love it".split()
        words2 = "i usually drink two cups every morning before work".split()
        snippets = [snip(0.0, 4.0, " ".join(words[:7])), snip(4.0, 3.0, " ".join(words[7:])),
                    snip(8.5, 4.0, " ".join(words2)), snip(13.5, 3.0, "it helps me wake up and focus on my tasks"),
                    snip(17.5, 3.0, "but too much coffee is not good for you")]
        segs = build_segments(snippets)
        self.assertEqual(segs[0]["text"], "So today we are going to talk about coffee and why people love it.")
        self.assertTrue(segs[1]["text"].startswith("I usually drink"))
        for seg in segs:
            self.assertTrue(seg["text"][0].isupper())
            self.assertTrue(seg["text"].endswith("."))

    def test_stt_words_input(self):
        words = [
            {"word": " Climate", "start": 221.9, "end": 222.3}, {"word": " change", "start": 222.3, "end": 222.7},
            {"word": " is", "start": 222.7, "end": 222.9}, {"word": " real.", "start": 222.9, "end": 223.5},
            {"word": " It", "start": 223.7, "end": 223.9}, {"word": " is", "start": 223.9, "end": 224.1},
            {"word": " happening", "start": 224.1, "end": 224.8}, {"word": " right", "start": 224.8, "end": 225.2},
            {"word": " now.", "start": 225.2, "end": 225.8},
        ]
        segs = build_segments(words=words)
        self.assertEqual(texts(segs), ["Climate change is real.", "It is happening right now."])
        self.assertEqual(segs[0]["start_ms"], 221750)
        self.assertLessEqual(segs[0]["end_ms"], segs[1]["start_ms"])

    def test_empty_input(self):
        self.assertEqual(build_segments([]), [])
        self.assertEqual(build_segments([snip(0, 2, "[Applause]")]), [])
