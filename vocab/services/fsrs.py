"""FSRS-6 rejalashtiruvchisi (sof funksiyalar, Django'ga bog'liq emas).

Formulalar va standart vaznlar py-fsrs 6.x (open-spaced-repetition) bilan bir xil:
  R(t, S) = (1 + F·t/S)^C,  C = -w20,  F = 0.9^(1/C) - 1
  I(r, S) = S/F · (r^(1/C) - 1)
  S0(G) = w[G-1];  D0(G) = w4 - e^(w5·(G-1)) + 1
  D' = w7·D0(4) + (1-w7)·(D + (10-D)·(-w6·(G-3))/9)
  S'r = S·(e^w8·(11-D)·S^-w9·(e^(w10·(1-R)) - 1)·hard·easy + 1)
  S'f = min(w11·D^-w12·((S+1)^w13 - 1)·e^(w14·(1-R)),  S / e^(w17·w18))
  S'short = S·e^(w17·(G-3+w18))·S^-w19   (G>=3 bo'lsa kamida 1 barobar)
O'rganish qadamlari standart holda 1 va 10 daqiqa, qayta o'rganish 10 daqiqa (py-fsrs standarti); ilova esa
qadamsiz ishlatadi (memory.APP_STEPS) — qisqa muddatli takror mashq ichida qayta berish orqali bo'ladi. Fuzz yo'q.
"""
import math
from dataclasses import dataclass, replace
from datetime import datetime, timedelta

DEFAULT_WEIGHTS = (
    0.212, 1.2931, 2.3065, 8.2956, 6.4133, 0.8334, 3.0194, 0.001, 1.8722, 0.1666, 0.796,
    1.4835, 0.0614, 0.2629, 1.6483, 0.6014, 1.8729, 0.5425, 0.0912, 0.0658, 0.1542,
)
LEARNING_STEPS = (timedelta(minutes=1), timedelta(minutes=10))
RELEARNING_STEPS = (timedelta(minutes=10),)
MAX_INTERVAL_DAYS = 36500
STABILITY_MIN = 0.001

AGAIN, HARD, GOOD, EASY = 1, 2, 3, 4
NEW, LEARNING, REVIEW, RELEARNING = "new", "learning", "review", "relearning"


@dataclass(frozen=True)
class CardState:
    state: str = NEW
    step: int | None = None
    stability: float | None = None
    difficulty: float | None = None
    due: datetime | None = None
    last_review: datetime | None = None
    reps: int = 0
    lapses: int = 0


def _decay(w):
    return -w[20]


def _factor(w):
    return 0.9 ** (1 / _decay(w)) - 1


def retrievability(elapsed_days: float, stability: float, w=DEFAULT_WEIGHTS) -> float:
    if stability is None or stability <= 0:
        return 0.0
    return (1 + _factor(w) * max(elapsed_days, 0) / stability) ** _decay(w)


def next_interval_days(stability: float, desired_retention: float = 0.9, w=DEFAULT_WEIGHTS) -> int:
    raw = stability / _factor(w) * (desired_retention ** (1 / _decay(w)) - 1)
    return int(min(max(round(raw), 1), MAX_INTERVAL_DAYS))


def _clamp_d(d):
    return min(max(d, 1.0), 10.0)


def initial_stability(rating: int, w=DEFAULT_WEIGHTS) -> float:
    return max(w[rating - 1], STABILITY_MIN)


def initial_difficulty(rating: int, w=DEFAULT_WEIGHTS, clamp=True) -> float:
    d = w[4] - math.e ** (w[5] * (rating - 1)) + 1
    return _clamp_d(d) if clamp else d


def next_difficulty(difficulty: float, rating: int, w=DEFAULT_WEIGHTS) -> float:
    delta = -(w[6] * (rating - 3))
    damped = difficulty + (10.0 - difficulty) * delta / 9.0
    reverted = w[7] * initial_difficulty(EASY, w, clamp=False) + (1 - w[7]) * damped
    return _clamp_d(reverted)


def short_term_stability(stability: float, rating: int, w=DEFAULT_WEIGHTS) -> float:
    inc = math.e ** (w[17] * (rating - 3 + w[18])) * stability ** -w[19]
    if rating in (GOOD, EASY):
        inc = max(inc, 1.0)
    return max(stability * inc, STABILITY_MIN)


def recall_stability(difficulty: float, stability: float, r: float, rating: int, w=DEFAULT_WEIGHTS) -> float:
    hard_penalty = w[15] if rating == HARD else 1
    easy_bonus = w[16] if rating == EASY else 1
    s = stability * (
        math.e ** w[8] * (11 - difficulty) * stability ** -w[9] * (math.e ** ((1 - r) * w[10]) - 1)
        * hard_penalty * easy_bonus + 1
    )
    return max(s, STABILITY_MIN)


def forget_stability(difficulty: float, stability: float, r: float, w=DEFAULT_WEIGHTS) -> float:
    long_term = w[11] * difficulty ** -w[12] * ((stability + 1) ** w[13] - 1) * math.e ** ((1 - r) * w[14])
    short_term = stability / math.e ** (w[17] * w[18])
    return max(min(long_term, short_term), STABILITY_MIN)


def _update_memory(card: CardState, rating: int, now: datetime, w):
    if card.stability is None or card.difficulty is None or card.last_review is None:
        return initial_stability(rating, w), initial_difficulty(rating, w)
    elapsed = (now - card.last_review).total_seconds() / 86400
    if elapsed < 1:
        return short_term_stability(card.stability, rating, w), next_difficulty(card.difficulty, rating, w)
    r = retrievability(elapsed, card.stability, w)
    if rating == AGAIN:
        s = forget_stability(card.difficulty, card.stability, r, w)
    else:
        s = recall_stability(card.difficulty, card.stability, r, rating, w)
    return s, next_difficulty(card.difficulty, rating, w)


def review(card: CardState, rating: int, now: datetime, desired_retention: float = 0.9, w=DEFAULT_WEIGHTS,
           learning_steps=LEARNING_STEPS, relearning_steps=RELEARNING_STEPS) -> tuple[CardState, timedelta]:
    """Bitta baho: yangi holat va keyingi oraliqni qaytaradi."""
    if rating not in (AGAIN, HARD, GOOD, EASY):
        raise ValueError("rating 1..4 bo'lishi kerak")
    stability, difficulty = _update_memory(card, rating, now, w)
    state, step = card.state, card.step
    lapses = card.lapses

    def review_interval():
        return timedelta(days=next_interval_days(stability, desired_retention, w))

    if state in (NEW, LEARNING, RELEARNING):
        steps = relearning_steps if state == RELEARNING else learning_steps
        step = step or 0
        if not steps or (step >= len(steps) and rating in (HARD, GOOD, EASY)):
            state, step, interval = REVIEW, None, review_interval()
        elif rating == AGAIN:
            state, step, interval = (RELEARNING if state == RELEARNING else LEARNING), 0, steps[0]
        elif rating == HARD:
            if step == 0 and len(steps) == 1:
                interval = steps[0] * 1.5
            elif step == 0:
                interval = (steps[0] + steps[1]) / 2
            else:
                interval = steps[step]
            state = RELEARNING if state == RELEARNING else LEARNING
        elif rating == GOOD:
            if step + 1 >= len(steps):
                state, step, interval = REVIEW, None, review_interval()
            else:
                step += 1
                state, interval = (RELEARNING if state == RELEARNING else LEARNING), steps[step]
        else:  # EASY
            state, step, interval = REVIEW, None, review_interval()
    else:  # REVIEW
        if rating == AGAIN:
            lapses += 1
            if relearning_steps:
                state, step, interval = RELEARNING, 0, relearning_steps[0]
            else:
                interval = review_interval()
        else:
            interval = review_interval()

    new_card = replace(card, state=state, step=step, stability=stability, difficulty=difficulty,
                       due=now + interval, last_review=now, reps=card.reps + 1, lapses=lapses)
    return new_card, interval


def preview(card: CardState, now: datetime, desired_retention: float = 0.9, w=DEFAULT_WEIGHTS,
            learning_steps=LEARNING_STEPS, relearning_steps=RELEARNING_STEPS) -> dict:
    """Har bir baho uchun keyingi oraliq: {1: timedelta, 2: ..., 3: ..., 4: ...}."""
    return {rating: review(card, rating, now, desired_retention, w, learning_steps, relearning_steps)[1]
            for rating in (AGAIN, HARD, GOOD, EASY)}
