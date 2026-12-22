"""IELTS Speaking imtihon ketma-ketligi.

Savollar bazadan (IeltsTopic / IeltsQuestion) tasodifiy tanlanadi, imtihonchi gaplari esa tayyor skript: haqiqiy
imtihonda ham imtihonchi savollarni o'qib beradi. Shu sabab IELTS suhbatida har javobga AI chaqirilmaydi — keyingi
savol darhol keladi; AI (Haiku) faqat oxirida baho qo'yadi.

Suhbat boshida reja tuziladi va `Conversation.plan`da saqlanadi:

    {"steps": [{"part": 1, "type": "answer", "text": "..."}, ...],
     "cue": {"prompt": "...", "points": [...]},   # Part 2 kartochkasi
     "topics": [12, 30, 7, 41],                   # tanlangan IeltsTopic id'lari (keyingi safar takrorlanmasin)
     "wait": False,                               # qism tugadi, o'quvchi "keyingi qism"ni bosishi kutilmoqda
     "probed": [3]}                               # qisqa javobdan keyin "yana ayting" deyilgan qadamlar

`Conversation.step` — hozir javob kutilayotgan qadam. Tartib: Part 1 (to'liq) -> Part 2 -> Part 3.

Mavzu bo'yicha mashq (`Conversation.Kind.TOPIC`) ham shu mexanizmda ishlaydi, faqat rejada bitta qism va bitta mavzu
bo'ladi (`build_topic_plan`): o'quvchi mavzuni o'zi tanlaydi, savollar shu mavzudan beriladi.
"""
import random

from speaking import errors
from speaking.models import Conversation, IeltsQuestion, IeltsTopic

PART1_OPENING_QUESTIONS = 3
PART1_TOPICS = 2
PART1_QUESTIONS = 4
PART2_FOLLOW_UPS = 1
PART3_QUESTIONS = 5
PREP_SECONDS = 60
SPEAK_SECONDS = 120
RECENT_PLANS = 6  # shuncha oxirgi imtihondagi mavzular qayta tushmaydi

ANSWER, LONG = "answer", "long"
PART_DONE, FINISHED = "part_done", "finished"

SHORT_ANSWER_WORDS = 5   # bundan qisqa javobdan keyin imtihonchi bir marta "yana ayting" deydi
SHORT_LONG_TURN_WORDS = 30

PART1_INTRO = ("Hello, and welcome to your speaking test. In this first part, I'd like to ask you some questions "
               "about yourself. Let's talk about {title}. {question}")
PART1_SWITCH = [
    "Let's move on to talk about {title}. {question}",
    "Now let's talk about {title}. {question}",
]
PART2_INTRO = ("Now I'm going to give you a topic, and I'd like you to talk about it for one to two minutes. "
               "Before you talk, you'll have one minute to think about what you're going to say. "
               "Here is your topic. {cue}")
PART3_INTRO = ("We've been talking about {title}, and I'd like to discuss with you some more general questions "
               "related to this. Let's consider {theme}. {question}")
PART_END = "Thank you. That is the end of Part {part}."
TEST_END = "Thank you very much. That is the end of the speaking test."

# Mavzu bo'yicha mashq: bitta qism, bitta mavzu
TOPIC_PART1_QUESTIONS = 6
TOPIC_PART2_FOLLOW_UPS = 2
TOPIC_PART3_QUESTIONS = 6
TOPIC_PART1_INTRO = "Let's talk about {title}. {question}"
TOPIC_PART3_INTRO = "Let's talk about {theme}. {question}"
TOPIC_END = "Thank you. That is the end of this practice."
PROBES = {
    1: ["Why is that?", "Can you tell me a little more about that?"],
    2: ["Can you tell me a little more about that?"],
    3: ["Why do you think that is?", "Could you explain that a little more?"],
}
LONG_TURN_PROBE = "Can you tell me anything more about that?"


class IeltsBankEmpty(errors.AppError):
    code = "ielts_unavailable"
    status_code = 503
    message = "IELTS savollari hali yuklanmagan. Birozdan so'ng qayta urinib ko'ring."


class IeltsNotExpected(errors.AppError):
    code = "ielts_not_expected"
    status_code = 409
    message = "Hozir javob kutilmayapti. Avval keyingi qismni boshlang."


def _recent_topic_ids(user) -> set:
    plans = (
        Conversation.objects.filter(user=user, kind=Conversation.Kind.IELTS)
        .order_by("-started_at").values_list("plan", flat=True)[:RECENT_PLANS]
    )
    return {tid for plan in plans for tid in (plan or {}).get("topics", [])}


def _pick(topics, count, recent, rng):
    """Tasodifiy `count` ta mavzu; yaqinda tushganlari iloji bo'lsa chetlab o'tiladi."""
    fresh = [t for t in topics if t.id not in recent]
    pool = fresh if len(fresh) >= count else topics
    return rng.sample(pool, min(count, len(pool)))


def _questions(topic, part, count, rng, keep_first=False):
    """Mavzudan `count` ta savol, bazadagi tartibi saqlanadi. keep_first: birinchi savol doim kiradi."""
    texts = [q.text for q in topic.questions.all() if q.part == part and q.is_active]
    if len(texts) <= count:
        return texts
    if keep_first:
        chosen = {0} | set(rng.sample(range(1, len(texts)), count - 1))
    else:
        chosen = set(rng.sample(range(len(texts)), count))
    return [text for i, text in enumerate(texts) if i in chosen]


def _lower_first(text):
    return text[:1].lower() + text[1:]


def build_plan(user, rng=None) -> dict:
    """Bazadan tasodifiy imtihon: 1 ta ochilish mavzusi + 2 ta mavzu (Part 1), 1 ta kartochka (Part 2 va 3)."""
    rng = rng or random.Random()
    topics = list(IeltsTopic.objects.filter(is_active=True).prefetch_related("questions"))
    has = lambda t, part: any(q.part == part and q.is_active for q in t.questions.all())  # noqa: E731
    openings = [t for t in topics if t.part == 1 and t.is_opening and has(t, 1)]
    others = [t for t in topics if t.part == 1 and not t.is_opening and has(t, 1)]
    cards = [t for t in topics if t.part == 2 and t.cue_card and has(t, 3)]
    if not (openings or others) or not cards:
        raise IeltsBankEmpty()

    recent = _recent_topic_ids(user)
    used, steps = [], []

    # Part 1
    first = _pick(openings or others, 1, recent, rng)[0]
    rest = _pick([t for t in others if t.id != first.id], PART1_TOPICS, recent, rng)
    for index, topic in enumerate([first] + rest):
        count = PART1_OPENING_QUESTIONS if index == 0 else PART1_QUESTIONS
        for n, question in enumerate(_questions(topic, 1, count, rng, keep_first=True)):
            if n:
                text = question
            elif index == 0:
                text = PART1_INTRO.format(title=topic.title, question=question)
            else:
                text = PART1_SWITCH[(index - 1) % len(PART1_SWITCH)].format(title=topic.title, question=question)
            steps.append({"part": 1, "type": ANSWER, "text": text})
        used.append(topic.id)

    # Part 2: kartochka + qisqa savol
    card = _pick(cards, 1, recent, rng)[0]
    used.append(card.id)
    steps.append({"part": 2, "type": LONG, "text": PART2_INTRO.format(cue=card.cue_card)})
    for question in _questions(card, 2, PART2_FOLLOW_UPS, rng):
        steps.append({"part": 2, "type": ANSWER, "text": question})

    # Part 3: shu kartochka mavzusidagi muhokama
    for n, question in enumerate(_questions(card, 3, PART3_QUESTIONS, rng)):
        text = question if n else PART3_INTRO.format(
            title=_lower_first(card.title), theme=card.theme or _lower_first(card.title), question=question)
        steps.append({"part": 3, "type": ANSWER, "text": text})

    return {
        "steps": steps,
        "cue": {"prompt": card.cue_card, "points": list(card.cue_points or [])},
        "topics": used,
        "wait": False,
        "probed": [],
    }


def _topic_steps(practice_topic, rng):
    """Mashq mavzusining qadamlari (tayyor reja qatorlari)."""
    bank, part = practice_topic.bank, practice_topic.part
    if part == 1:
        questions = _questions(bank, 1, TOPIC_PART1_QUESTIONS, rng, keep_first=True)
        return [
            {"part": 1, "type": ANSWER,
             "text": question if n else TOPIC_PART1_INTRO.format(title=bank.title, question=question)}
            for n, question in enumerate(questions)
        ]
    if part == 2:
        if not bank.cue_card:
            return []
        steps = [{"part": 2, "type": LONG, "text": PART2_INTRO.format(cue=bank.cue_card)}]
        return steps + [{"part": 2, "type": ANSWER, "text": question}
                        for question in _questions(bank, 2, TOPIC_PART2_FOLLOW_UPS, rng)]
    theme = bank.theme or _lower_first(bank.title)
    return [
        {"part": 3, "type": ANSWER,
         "text": question if n else TOPIC_PART3_INTRO.format(theme=theme, question=question)}
        for n, question in enumerate(_questions(bank, 3, TOPIC_PART3_QUESTIONS, rng))
    ]


def topic_question_count(practice_topic) -> int:
    """Mashqda nechta savol beriladi (ro'yxatda ko'rsatish uchun). `bank.questions` oldindan yuklangan bo'lsin."""
    bank, part = practice_topic.bank, practice_topic.part
    have = sum(1 for q in bank.questions.all() if q.part == part and q.is_active)
    if part == 1:
        return min(have, TOPIC_PART1_QUESTIONS)
    if part == 2:
        return (1 + min(have, TOPIC_PART2_FOLLOW_UPS)) if bank.cue_card else 0
    return min(have, TOPIC_PART3_QUESTIONS)


def build_topic_plan(practice_topic, rng=None) -> dict:
    """Bitta mavzu bo'yicha mashq rejasi: shu mavzuning savollari, bitta qism."""
    steps = _topic_steps(practice_topic, rng or random.Random())
    if not steps:
        raise IeltsBankEmpty("Bu mavzuda hali savollar yo'q. Boshqa mavzuni tanlang.")
    bank = practice_topic.bank
    cue = {"prompt": bank.cue_card, "points": list(bank.cue_points or [])} if practice_topic.part == 2 else None
    return {"steps": steps, "cue": cue, "topics": [bank.id], "wait": False, "probed": [], "end": TOPIC_END}


def opening(plan) -> str:
    return plan["steps"][0]["text"]


def _steps(conversation):
    return (conversation.plan or {}).get("steps") or []


def parts_spoken(turns) -> list:
    """O'quvchi gapirgan qismlar (hisobot shu qismlar bo'yicha baholaydi)."""
    return sorted({t.part for t in turns if t.role == "user" and t.part})


def state(conversation):
    """Ilovaga beriladigan holat: qaysi qism, nima kutilmoqda. Erkin suhbatda None."""
    if not conversation.is_scripted:
        return None
    steps, plan, index = _steps(conversation), conversation.plan or {}, conversation.step
    if not steps:
        return None
    done = index >= len(steps) or conversation.status != Conversation.Status.ACTIVE
    if done:
        part, stage, next_part = steps[min(index, len(steps)) - 1]["part"] if index else 1, FINISHED, None
    elif plan.get("wait"):
        part, stage, next_part = steps[index - 1]["part"], PART_DONE, steps[index]["part"]
    else:
        part, stage, next_part = steps[index]["part"], steps[index]["type"], None

    in_part = [i for i, step in enumerate(steps) if step["part"] == part]
    current = index if stage in (ANSWER, LONG) else in_part[-1]
    probed = index in plan.get("probed", [])
    return {
        "part": part,
        "stage": stage,
        "next_part": next_part,
        "question": in_part.index(current) + 1 if current in in_part else len(in_part),
        "questions": len(in_part),
        "cue_card": plan.get("cue") if stage == LONG else None,
        "prep_seconds": PREP_SECONDS if stage == LONG and not probed else 0,
        "speak_seconds": SPEAK_SECONDS if stage == LONG else 0,
    }


def answer(conversation, text: str, rng=None):
    """O'quvchi javobidan keyingi imtihonchi gapi.

    Suhbatning `plan` va `step` maydonlarini o'zgartiradi (saqlash chaqiruvchida). Qaytaradi:
    (javob qaysi qismga tegishli, imtihonchi gapi, shu gap qismi, imtihon tugadimi).
    """
    rng = rng or random
    steps, plan, index = _steps(conversation), dict(conversation.plan or {}), conversation.step
    if index >= len(steps) or plan.get("wait"):
        raise IeltsNotExpected()
    step = steps[index]
    part = step["part"]
    words = len(text.split())
    probed = list(plan.get("probed", []))

    short = words < (SHORT_LONG_TURN_WORDS if step["type"] == LONG else SHORT_ANSWER_WORDS)
    if short and index not in probed:
        probed.append(index)
        plan["probed"] = probed
        conversation.plan = plan
        line = LONG_TURN_PROBE if step["type"] == LONG else rng.choice(PROBES[part])
        return part, line, part, False

    conversation.step = index + 1
    if index + 1 >= len(steps):
        conversation.plan = plan
        return part, plan.get("end") or TEST_END, part, True
    following = steps[index + 1]
    if following["part"] != part:
        plan["wait"] = True
        conversation.plan = plan
        return part, PART_END.format(part=part), part, False
    conversation.plan = plan
    # Uzun javobdan keyin imtihonchi avval rahmat aytadi, so'ng qisqa savol beradi
    line = f"Thank you. {following['text']}" if step["type"] == LONG else following["text"]
    return part, line, part, False


def next_part(conversation):
    """"Keyingi qism" bosildi: navbatdagi qismning birinchi gapi. (gap, qism) qaytaradi."""
    steps, plan = _steps(conversation), dict(conversation.plan or {})
    if not plan.get("wait") or conversation.step >= len(steps):
        raise IeltsNotExpected("Keyingi qismga o'tib bo'lmaydi: hozirgi qism hali tugamagan.")
    plan["wait"] = False
    conversation.plan = plan
    step = steps[conversation.step]
    return step["text"], step["part"]
