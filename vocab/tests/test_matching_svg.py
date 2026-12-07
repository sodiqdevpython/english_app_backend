from django.test import SimpleTestCase

from vocab.services.ai.generate import fix_highlight, fix_uz
from vocab.services.matching import grade, lemma
from vocab.services.svg import SVGRejected, sanitize_svg

SYN = ["clear", "evident", "apparent", "plain"]


class GradeTests(SimpleTestCase):
    def test_exact_with_light_normalisation(self):
        for text in ["obvious", "Obvious.", "  OBVIOUS!", "it was obvious", "obvius"]:
            self.assertEqual(grade(text, "obvious", SYN), ("exact", None), text)

    def test_lemma_matching(self):
        self.assertEqual(grade("attempts", "attempt")[0], "exact")
        self.assertEqual(grade("attempted", "attempt")[0], "exact")
        self.assertEqual(grade("concealing", "conceal")[0], "exact")
        self.assertEqual(grade("hides", "hide")[0], "exact")
        self.assertEqual(grade("gave up", "give up")[0], "exact")
        self.assertEqual(lemma("stopped"), "stop")

    def test_synonym_and_wrong(self):
        self.assertEqual(grade("evident", "obvious", SYN), ("synonym", "evident"))
        self.assertEqual(grade("it's clear", "obvious", SYN), ("synonym", "clear"))
        self.assertEqual(grade("hidden", "obvious", SYN), ("wrong", None))
        self.assertEqual(grade("", "obvious", SYN), ("wrong", None))


class UzbekTextTests(SimpleTestCase):
    def test_apostrophes(self):
        self.assertEqual(fix_uz("so'z o`rganmoq ma'no g'alaba"), "so‘z o‘rganmoq ma’no g‘alaba")
        self.assertEqual(fix_uz("o‘z ma’no"), "o‘z ma’no")

    def test_highlight_found_in_sentence(self):
        self.assertEqual(fix_highlight("He attempted to reach it.", "attempt", "attempt"), "attempted")
        self.assertEqual(fix_highlight("She hides it.", "hiding", "hide"), "hides")


EVIL = """<?xml version="1.0"?>
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 800 600"
     width="800" height="600" onload="alert(1)">
  <script>alert('x')</script>
  <style>rect{fill:url(http://evil/x)}</style>
  <defs><linearGradient id="g" xlink:href="http://evil/g"><stop offset="0" stop-color="#fff"/></linearGradient></defs>
  <rect width="800" height="600" fill="url(#g)" onclick="steal()"/>
  <rect width="10" height="10" fill="url(http://evil/p)" style="stroke:#000;fill:url(javascript:x)"/>
  <foreignObject><div xmlns="http://www.w3.org/1999/xhtml">hi</div></foreignObject>
  <image href="https://evil/img.png" width="10" height="10"/>
  <a xlink:href="javascript:alert(1)"><circle r="5"/></a>
  <text x="10" y="10">obvious</text>
  <circle cx="5" cy="5" r="3" fill="#6542F5"/>
  <use href="#g"/>
  <path d="M0 0 L10 10" stroke="#000" transform="rotate(10 5 5)"/>
</svg>"""


class SanitizerTests(SimpleTestCase):
    def test_strips_scripts_handlers_and_external_refs(self):
        out = sanitize_svg(EVIL)
        for bad in ("script", "onload", "onclick", "evil", "xlink", "javascript", "foreignObject", "<image", "<a ", "<text",
                    "<style", "<use"):
            self.assertNotIn(bad, out, bad)
        self.assertIn('fill="url(#g)"', out)  # ichki gradient havolasi qoladi
        self.assertIn('stroke="#000"', out)  # style ichidagi xavfsiz xususiyat atributga aylandi
        self.assertIn('transform="rotate(10 5 5)"', out)
        self.assertTrue(out.startswith('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600">'))

    def test_rejects_entities_and_garbage(self):
        with self.assertRaises(SVGRejected):
            sanitize_svg('<!DOCTYPE svg [<!ENTITY x "y">]><svg viewBox="0 0 1 1"><rect/><rect/><rect/></svg>')
        with self.assertRaises(SVGRejected):
            sanitize_svg("no svg here")
        with self.assertRaises(SVGRejected):
            sanitize_svg('<svg xmlns="http://www.w3.org/2000/svg"><rect/><rect/><rect/></svg>')  # viewBox yo'q

    def test_size_limit(self):
        big = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">' + '<rect width="1" height="1"/>' * 800 + "</svg>"
        with self.assertRaises(SVGRejected):
            sanitize_svg(big, max_bytes=5000)

    def test_design_assets_survive(self):
        from pathlib import Path

        folder = Path(__file__).resolve().parents[1] / "seed" / "images"
        for path in folder.glob("word_*.svg"):
            raw = path.read_text(encoding="utf-8")
            out = sanitize_svg(raw)
            self.assertEqual(raw.count("<path"), out.count("<path"), path.name)
            self.assertEqual(raw.count("Gradient"), out.count("Gradient"), path.name)
