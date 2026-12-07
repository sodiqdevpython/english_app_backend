from datetime import datetime, timedelta, timezone as dt_tz

from django.test import SimpleTestCase

from vocab.services import fsrs

NOW = datetime(2026, 12, 1, 9, 0, tzinfo=dt_tz.utc)
NO_STEPS = dict(learning_steps=(), relearning_steps=())


class FormulaTests(SimpleTestCase):
    def test_initial_stability_is_weight(self):
        self.assertAlmostEqual(fsrs.initial_stability(1), 0.212)
        self.assertAlmostEqual(fsrs.initial_stability(3), 2.3065)
        self.assertAlmostEqual(fsrs.initial_stability(4), 8.2956)

    def test_initial_difficulty(self):
        # D0(G) = w4 - e^(w5(G-1)) + 1
        self.assertAlmostEqual(fsrs.initial_difficulty(3), 6.4133 - 2.718281828 ** (0.8334 * 2) + 1, places=4)
        self.assertEqual(fsrs.initial_difficulty(1), 6.4133)  # e^0 = 1
        self.assertGreater(fsrs.initial_difficulty(1), fsrs.initial_difficulty(4))

    def test_retrievability_is_90_percent_at_stability(self):
        self.assertAlmostEqual(fsrs.retrievability(10, 10), 0.9, places=6)
        self.assertAlmostEqual(fsrs.retrievability(0, 10), 1.0)
        self.assertLess(fsrs.retrievability(30, 10), 0.9)

    def test_interval_equals_stability_at_default_retention(self):
        self.assertEqual(fsrs.next_interval_days(10), 10)
        self.assertEqual(fsrs.next_interval_days(0.2), 1)  # kamida 1 kun
        self.assertGreater(fsrs.next_interval_days(10, desired_retention=0.8), 10)
        self.assertLess(fsrs.next_interval_days(10, desired_retention=0.95), 10)

    def test_recall_increases_and_forget_decreases_stability(self):
        r = fsrs.retrievability(10, 10)
        self.assertGreater(fsrs.recall_stability(5, 10, r, fsrs.GOOD), 10)
        self.assertLess(fsrs.recall_stability(5, 10, r, fsrs.HARD), fsrs.recall_stability(5, 10, r, fsrs.GOOD))
        self.assertGreater(fsrs.recall_stability(5, 10, r, fsrs.EASY), fsrs.recall_stability(5, 10, r, fsrs.GOOD))
        self.assertLess(fsrs.forget_stability(5, 10, r), 10)

    def test_difficulty_moves_with_rating_and_stays_in_bounds(self):
        self.assertGreater(fsrs.next_difficulty(5, fsrs.AGAIN), 5)
        self.assertLess(fsrs.next_difficulty(5, fsrs.EASY), 5)
        self.assertLessEqual(fsrs.next_difficulty(10, fsrs.AGAIN), 10)
        self.assertGreaterEqual(fsrs.next_difficulty(1, fsrs.EASY), 1)


class SchedulerTests(SimpleTestCase):
    def test_new_card_with_default_learning_steps(self):
        card, iv = fsrs.review(fsrs.CardState(), fsrs.GOOD, NOW)
        self.assertEqual((card.state, card.step, iv), (fsrs.LEARNING, 1, timedelta(minutes=10)))
        card, iv = fsrs.review(fsrs.CardState(), fsrs.AGAIN, NOW)
        self.assertEqual((card.state, iv), (fsrs.LEARNING, timedelta(minutes=1)))
        card, iv = fsrs.review(fsrs.CardState(), fsrs.EASY, NOW)
        self.assertEqual((card.state, iv), (fsrs.REVIEW, timedelta(days=8)))

    def test_graduates_after_learning_steps(self):
        card, _ = fsrs.review(fsrs.CardState(), fsrs.GOOD, NOW)
        card, iv = fsrs.review(card, fsrs.GOOD, NOW + timedelta(minutes=10))
        self.assertEqual(card.state, fsrs.REVIEW)
        self.assertGreaterEqual(iv, timedelta(days=1))
        self.assertEqual(card.reps, 2)

    def test_app_mode_without_steps_schedules_days(self):
        card, iv = fsrs.review(fsrs.CardState(), fsrs.GOOD, NOW, **NO_STEPS)
        self.assertEqual((card.state, iv), (fsrs.REVIEW, timedelta(days=2)))
        self.assertAlmostEqual(card.stability, 2.3065)
        _c, iv_again = fsrs.review(fsrs.CardState(), fsrs.AGAIN, NOW, **NO_STEPS)
        self.assertEqual(iv_again, timedelta(days=1))

    def test_review_lapse(self):
        card = fsrs.CardState(state=fsrs.REVIEW, stability=10, difficulty=5, due=NOW, last_review=NOW - timedelta(days=10),
                              reps=3)
        again, iv = fsrs.review(card, fsrs.AGAIN, NOW)
        self.assertEqual(again.lapses, 1)
        self.assertEqual(again.state, fsrs.RELEARNING)
        self.assertLess(again.stability, 10)
        good, iv_good = fsrs.review(card, fsrs.GOOD, NOW)
        self.assertEqual(good.lapses, 0)
        self.assertGreater(good.stability, 10)
        self.assertGreater(iv_good, timedelta(days=10))

    def test_same_day_review_uses_short_term_stability(self):
        card, _ = fsrs.review(fsrs.CardState(), fsrs.GOOD, NOW, **NO_STEPS)
        again, _ = fsrs.review(card, fsrs.AGAIN, NOW + timedelta(minutes=5), **NO_STEPS)
        self.assertAlmostEqual(again.stability, fsrs.short_term_stability(card.stability, fsrs.AGAIN))
        self.assertLess(again.stability, card.stability)

    def test_preview_is_monotonic(self):
        card = fsrs.CardState(state=fsrs.REVIEW, stability=5, difficulty=5, last_review=NOW - timedelta(days=5), reps=2)
        p = fsrs.preview(card, NOW, **NO_STEPS)
        self.assertLessEqual(p[1], p[2])
        self.assertLessEqual(p[2], p[3])
        self.assertLess(p[3], p[4])

    def test_invalid_rating(self):
        with self.assertRaises(ValueError):
            fsrs.review(fsrs.CardState(), 5, NOW)
