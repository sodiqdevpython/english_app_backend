from datetime import timedelta

from django.core.cache import cache
from django.utils import timezone

from dashboard.services import speaking
from learning.tests.helpers import make_user
from speaking.models import Conversation, IeltsTopic, PracticeTopic, Report, Turn

from .test_dashboard import API, Base


def talk(user, days_ago, band=None, seconds=120, text="I went to the park and I saw a bird", errors=(), **fields):
    at = timezone.now() - timedelta(days=days_ago)
    c = Conversation.objects.create(user=user, status="ready", started_at=at, total_audio_seconds=seconds, **fields)
    Turn.objects.create(conversation=c, order=1, role="user", text=text, audio_seconds=seconds)
    if band:
        score = round(band / 9 * 100)
        Report.objects.create(conversation=c, overall_band=band, grammar_score=score, vocabulary_score=score,
                              fluency_score=score, content={"errors": list(errors)})
    return c


GO = {"type": "grammar", "original": "I go there yesterday", "corrected": "I went there yesterday",
      "explanation_uz": "O'tgan zamon"}
THE = {"type": "grammar", "original": "I saw bird", "corrected": "I saw the bird", "explanation_uz": "Artikl"}


class GrowthTests(Base):
    def test_growth_compares_first_and_last_conversations(self):
        now = timezone.now()
        bands = [(now, b) for b in (4, 4.5, 5, 5, 6, 6.5)]
        self.assertEqual(speaking.growth(bands), {"before": 4.5, "now": 5.8, "delta": 1.3, "trend": "up"})
        self.assertEqual(speaking.growth(bands[::-1])["trend"], "down")
        self.assertEqual(speaking.growth([(now, 5)] * 6)["trend"], "flat")
        self.assertIsNone(speaking.growth(bands[:3]))  # kam ma'lumotdan xulosa chiqarilmaydi

    def test_error_patterns(self):
        self.assertEqual(speaking.patterns_of(GO), [("replace", "go", "went")])
        self.assertEqual(speaking.patterns_of(THE), [("missing", "", "the")])
        self.assertEqual(speaking.patterns_of({"original": "I went to home", "corrected": "I went home"}),
                         [("extra", "to", "")])
        self.assertEqual(speaking.patterns_of({}), [])

    def test_percent_to_band_reverses_the_report(self):
        from speaking.services.analysis.report import band_to_percent

        for half in range(2, 19):
            self.assertEqual(speaking.percent_to_band(band_to_percent(half / 2)), half / 2)


class SpeakingApiTests(Base):
    def setUp(self):
        super().setUp()
        self.other = make_user("malika", "Malika")
        for days_ago, band in ((60, 4.5), (50, 5), (20, 6), (0, 6.5)):
            talk(self.user, days_ago, band, errors=[GO, THE] if band < 6 else [THE], seconds=300)
        for days_ago, band in ((40, 7), (35, 7), (20, 5.5), (10, 5)):
            talk(self.other, days_ago, band)

    def test_leaders(self):
        d = self.api.get(f"{API}/speaking/leaders/").json()
        self.assertEqual([(r["name"], r["minutes"], r["conversations"], r["band"]) for r in d["learners"]],
                         [("Aziz", 5.0, 1, 6.5)])
        self.assertEqual((d["now"]["learners"], d["learners"][0]["usual"]["trend"]), (1, "up"))
        month = self.api.get(f"{API}/speaking/leaders/?range=month").json()
        self.assertEqual([r["name"] for r in month["learners"]], ["Aziz", "Malika"])
        self.assertEqual(self.api.get(f"{API}/speaking/leaders/?range=x").status_code, 400)

    def test_analysis(self):
        d = self.api.get(f"{API}/speaking/?days=90").json()
        self.assertEqual((d["now"]["conversations"], d["now"]["learners"]), (8, 2))
        self.assertEqual(sum(b["now"] for b in d["bands"]), 8)
        the = d["mistakes"]["patterns"][0]
        self.assertEqual((the["kind"], the["right"], the["n"], the["learners"]), ("missing", "the", 4, 1))
        self.assertEqual(d["growth"]["counts"], {"up": 1, "flat": 0, "down": 1})
        self.assertEqual([p["name"] for p in d["growth"]["stopped"]], ["Malika"])
        self.assertEqual([f["n"] for f in d["funnel"]], [2, 2, 2, 0, 0])
        self.assertEqual(sum(e["n"] for e in d["effect"]), 2)
        self.assertEqual(round(sum(h["minutes"] for h in d["hours"])), 28)
        for days in (7, 30, 365):
            cache.clear()
            self.assertEqual(self.api.get(f"{API}/speaking/?days={days}").status_code, 200)

    def test_user_list_segments_and_order(self):
        def names(query):
            return [u["first_name"] for u in self.api.get(f"{API}/users/?{query}").json()["results"]]

        self.assertEqual(names("ordering=-growth"), ["Aziz", "Malika", "Boss"])
        self.assertEqual(names("ordering=growth"), ["Malika", "Aziz", "Boss"])
        self.assertEqual(names("ordering=-band"), ["Malika", "Aziz", "Boss"])
        self.assertEqual(names("ordering=-speaking_today")[0], "Aziz")
        for segment, expected in (("up", ["Aziz"]), ("down", ["Malika"]), ("stopped", ["Malika"]),
                                  ("today", ["Aziz"]), ("silent", ["Boss"])):
            self.assertEqual(names(f"segment={segment}"), expected, segment)
        row = self.api.get(f"{API}/users/?q=aziz").json()["results"][0]
        self.assertEqual((row["speaking_today"], row["bands"], row["growth"]["trend"]), (5, [4.5, 5, 6, 6.5], "up"))
        self.assertIn("5.5", self.api.get(f"{API}/users/export/?ordering=-growth").content.decode())

    def test_user_report(self):
        topic = PracticeTopic.objects.create(part=1, title="Weather", title_uz="Ob-havo",
                                             bank=IeltsTopic.objects.create(part=1, title="the weather test"))
        talk(self.user, 1, 7, kind="topic", practice_topic=topic, text="Umbrella weather", seconds=60)
        d = self.api.get(f"{API}/users/{self.user.pk}/speaking/?days=90").json()
        self.assertEqual((d["growth"]["band"]["before"], d["growth"]["band"]["now"]), (4.8, 6.8))
        self.assertEqual((d["growth"]["grammar"]["trend"], d["growth"]["size"]), ("up", 2))
        self.assertEqual((d["best"]["band"], d["now"]["conversations"], d["total_conversations"]), (7, 5, 5))
        self.assertEqual([m["wrong"] for m in d["mistakes"]["fixed"]], ["go"])
        self.assertEqual([m["right"] for m in d["mistakes"]["repeating"]], ["the"])
        self.assertEqual(d["focus"]["topics"], [{"title": "Weather", "n": 1, "band": 7.0}])
        self.assertEqual(d["vocabulary"]["total"], d["series"][-1]["vocabulary"])
        self.assertGreater(d["now"]["new_words"], 5)
        short = self.api.get(f"{API}/users/{self.user.pk}/speaking/?days=30").json()
        self.assertEqual((short["now"]["conversations"], short["previous"]["conversations"], short["growth"]), (3, 1, None))
        self.assertEqual(self.api.get(f"{API}/users/{self.user.pk}/speaking/?days=0").json()["now"]["conversations"], 5)

    def test_report_of_a_learner_who_never_spoke(self):
        silent = make_user("jim", "Jim")
        d = self.api.get(f"{API}/users/{silent.pk}/speaking/").json()
        self.assertEqual((d["total_conversations"], d["series"], d["best"], d["growth"]), (0, [], None, None))

    def test_resource_charts(self):
        d = self.api.get(f"{API}/resources/conversations/chart/").json()
        self.assertEqual((d["unit"], len(d["days"]), d["days"][-1]["value"], d["total"]), ("minutes", 30, 5, 14))
        d = self.api.get(f"{API}/resources/conversations/chart/?user={self.other.pk}").json()
        self.assertEqual((d["total"], d["items"][0]["label"]), (4, "Erkin suhbat"))
        from dashboard.resources import REGISTRY

        for key, resource in REGISTRY.items():
            expected = 200 if resource.chart else 404
            self.assertEqual(self.api.get(f"{API}/resources/{key}/chart/").status_code, expected, key)
