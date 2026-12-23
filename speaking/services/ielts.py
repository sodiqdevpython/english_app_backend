"""IELTS Speaking imtihon ketma-ketligi.

Savollar «Mavzular» bo'limidagi mavzulardan (PracticeTopic va uning IeltsTopic / IeltsQuestion bazasi) tasodifiy
tanlanadi — imtihonda ham o'sha mavzularning savollari tushadi va o'sha mavzuning so'zlari ko'rsatiladi. Imtihonchi
gaplari esa tayyor skript: haqiqiy imtihonda ham imtihonchi savollarni o'qib beradi. Savol matnlarini AI yozmaydi, lekin o'quvchi gapidan keyin
imtihonchi nima qilishini AI hal qiladi (`decide`): gap javob bo'lsa — keyingi savol; o'quvchi savolni qaytarishni
yoki tushuntirishni so'rasa — o'sha savolda qolinadi (AI qaytaradi yoki sodda so'zlar bilan aytib beradi); "bilmayman,
keyingisi" desa — keyingi savolga o'tiladi. Uzun gap aniq javob, unda AI'dan so'ralmaydi. Bahoni oxirida AI qo'yadi.

Suhbat boshida reja tuziladi va `Conversation.plan`da saqlanadi:

    {"steps": [{"part": 1, "type": "answer", "text": "..."}, ...],
     "cue": {"prompt": "...", "points": [...]},   # Part 2 kartochkasi
     "topics": [12, 30, 7, 41],                   # tanlangan IeltsTopic id'lari (keyingi safar takrorlanmasin)
     "practice": [3, 9, 14, 25, 47],              # tanlangan mashq mavzulari (PracticeTopic) — so'zlari ko'rsatiladi
     "wait": False,                               # qism tugadi, o'quvchi "keyingi qism"ni bosishi kutilmoqda
     "probed": [3],                               # qisqa javobdan keyin "yana ayting" deyilgan qadamlar
     "holds": {"3": 1}}                           # qadam -> necha marta qaytarildi/tushuntirildi

Qadamdagi `q` — savolning o'zi (kirish gapisiz): qaytarib aytish va AI uchun; `t` — savol qaysi mashq mavzusidan
(imtihonda): ilova shu mavzuning so'zlarini ko'rsatadi.

`Conversation.step` — hozir javob kutilayotgan qadam. Tartib: Part 1 (to'liq) -> Part 2 -> Part 3.

Mavzu bo'yicha mashq (`Conversation.Kind.TOPIC`) ham shu mexanizmda ishlaydi, faqat rejada bitta qism va bitta mavzu
bo'ladi (`build_topic_plan`): o'quvchi mavzuni o'zi tanlaydi, savollar shu mavzudan beriladi.
"""
import logging
import random
import re

from speaking import errors
from speaking.lang import tr
from speaking.models import Conversation, IeltsQuestion, IeltsTopic, PracticeTopic, Turn

logger = logging.getLogger(__name__)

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
# Part 3 mavzusi kartochkaga bog'lanmagan bo'lsa (kartochkaning muhokamasi «Mavzular»da yo'q)
PART3_INTRO_OTHER = ("Now I'd like to discuss with you some more general questions. Let's consider {theme}. "
                     "{question}")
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

# O'quvchi gapidan keyin imtihonchi nima qiladi (AI qarori, `decide`)
ANSWERED, REPEAT, EXPLAIN, SKIP = "answer", "repeat", "explain", "skip"
HOLD_ACTIONS = (REPEAT, EXPLAIN)   # o'sha savolda qolinadi
MAX_HOLDS = 3                      # bitta savol shuncha marta qaytariladi/tushuntiriladi, keyin imtihonchi davom etadi
DECIDE_MAX_WORDS = 35              # bundan uzun gap — aniq javob: AI'dan so'ralmaydi
REPEAT_LINE = "Of course. {question}"
MOVE_ON = "No problem, let's move on. {line}"
MOVE_ON_INTRO = "No problem. {line}"  # keyingi gapning o'zida kirish bor ("Let's move on to talk about ...")
# AI javob bermagan paytdagi zaxira: faqat eng aniq "qaytaring" iboralari
_ASKS_AGAIN = re.compile(
    r"\b(repeat|pardon|once more|one more time|(say|ask) (it|that|this) again|question again"
    r"|did ?n[o']?t (hear|catch)|(do|did|ca) ?n[o']?t understand|cannot understand)\b", re.IGNORECASE)
_ASKS_AGAIN_MAX_WORDS = 12


class IeltsBankEmpty(errors.AppError):
    code = "ielts_unavailable"
    status_code = 503
    message = "IELTS savollari hali yuklanmagan. Birozdan so'ng qayta urinib ko'ring."
    message_en = "The IELTS questions haven’t been loaded yet. Please try again in a moment."


class IeltsNotExpected(errors.AppError):
    code = "ielts_not_expected"
    status_code = 409
    message = "Hozir javob kutilmayapti. Avval keyingi qismni boshlang."
    message_en = "No answer is expected right now. Start the next part first."


def _recent_topic_ids(user) -> set:
    plans = (
        Conversation.objects.filter(user=user, kind=Conversation.Kind.IELTS)
        .order_by("-started_at").values_list("plan", flat=True)[:RECENT_PLANS]
    )
    return {tid for plan in plans for tid in (plan or {}).get("topics", [])}


def _pick(topics, count, recent, rng):
    """Tasodifiy `count` ta mashq mavzusi; bazasi (`bank`) yaqinda tushganlari iloji bo'lsa chetlab o'tiladi."""
    fresh = [t for t in topics if t.bank_id not in recent]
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
    """«Mavzular» bo'limidagi mavzulardan tasodifiy imtihon.

    Part 1 — 1 ta ochilish mavzusi + 2 ta mavzu; Part 2 — 1 ta kartochka; Part 3 — shu kartochkaning muhokamasi
    (u «Mavzular»da bo'lmasa — boshqa Part 3 mavzusi). Har qadamdagi `t` — mashq mavzusining id'si.
    """
    rng = rng or random.Random()
    topics = list(
        PracticeTopic.objects.filter(is_active=True, bank__is_active=True)
        .select_related("bank").prefetch_related("bank__questions").order_by("part", "order", "id")
    )
    has = lambda t, part: any(q.part == part and q.is_active for q in t.bank.questions.all())  # noqa: E731
    part1 = [t for t in topics if t.part == 1 and has(t, 1)]
    openings = [t for t in part1 if t.bank.is_opening]
    others = [t for t in part1 if not t.bank.is_opening]
    cards = [t for t in topics if t.part == 2 and t.bank.cue_card]
    discussions = [t for t in topics if t.part == 3 and has(t, 3)]
    if not part1 or not cards:
        raise IeltsBankEmpty()

    recent = _recent_topic_ids(user)
    used, practice, steps = [], [], []

    # Part 1
    first = _pick(openings or others, 1, recent, rng)[0]
    rest = _pick([t for t in others if t.id != first.id], PART1_TOPICS, recent, rng)
    for index, topic in enumerate([first] + rest):
        bank = topic.bank
        count = PART1_OPENING_QUESTIONS if index == 0 else PART1_QUESTIONS
        for n, question in enumerate(_questions(bank, 1, count, rng, keep_first=True)):
            if n:
                text = question
            elif index == 0:
                text = PART1_INTRO.format(title=bank.title, question=question)
            else:
                text = PART1_SWITCH[(index - 1) % len(PART1_SWITCH)].format(title=bank.title, question=question)
            steps.append({"part": 1, "type": ANSWER, "text": text, "q": question, "t": topic.id})
        used.append(bank.id)
        practice.append(topic.id)

    # Part 2: kartochka + qisqa savol
    card_topic = _pick(cards, 1, recent, rng)[0]
    card = card_topic.bank
    used.append(card.id)
    practice.append(card_topic.id)
    steps.append({"part": 2, "type": LONG, "text": PART2_INTRO.format(cue=card.cue_card), "q": card.cue_card,
                  "t": card_topic.id})
    for question in _questions(card, 2, PART2_FOLLOW_UPS, rng):
        steps.append({"part": 2, "type": ANSWER, "text": question, "q": question, "t": card_topic.id})

    # Part 3: shu kartochkaning muhokamasi; «Mavzular»da u bo'lmasa — boshqa Part 3 mavzusi
    same = next((t for t in discussions if t.bank_id == card.id), None)
    talk = same or (_pick(discussions, 1, recent | {card.id}, rng)[0] if discussions else None)
    if talk is not None:
        bank = talk.bank
        theme = bank.theme or _lower_first(bank.title)
        for n, question in enumerate(_questions(bank, 3, PART3_QUESTIONS, rng)):
            if n:
                text = question
            elif same is not None:
                text = PART3_INTRO.format(title=_lower_first(card.title), theme=theme, question=question)
            else:
                text = PART3_INTRO_OTHER.format(theme=theme, question=question)
            steps.append({"part": 3, "type": ANSWER, "text": text, "q": question, "t": talk.id})
        practice.append(talk.id)
        if bank.id not in used:
            used.append(bank.id)

    return {
        "steps": steps,
        "cue": {"prompt": card.cue_card, "points": list(card.cue_points or [])},
        "topics": used,
        "practice": practice,
        "wait": False,
        "probed": [],
    }


def _topic_steps(practice_topic, rng):
    """Mashq mavzusining qadamlari (tayyor reja qatorlari)."""
    bank, part = practice_topic.bank, practice_topic.part
    if part == 1:
        questions = _questions(bank, 1, TOPIC_PART1_QUESTIONS, rng, keep_first=True)
        return [
            {"part": 1, "type": ANSWER, "q": question,
             "text": question if n else TOPIC_PART1_INTRO.format(title=bank.title, question=question)}
            for n, question in enumerate(questions)
        ]
    if part == 2:
        if not bank.cue_card:
            return []
        steps = [{"part": 2, "type": LONG, "text": PART2_INTRO.format(cue=bank.cue_card), "q": bank.cue_card}]
        return steps + [{"part": 2, "type": ANSWER, "text": question, "q": question}
                        for question in _questions(bank, 2, TOPIC_PART2_FOLLOW_UPS, rng)]
    theme = bank.theme or _lower_first(bank.title)
    return [
        {"part": 3, "type": ANSWER, "q": question,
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
        raise IeltsBankEmpty(tr("Bu mavzuda hali savollar yo'q. Boshqa mavzuni tanlang.",
                                "There are no questions for this topic yet. Choose another topic."))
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
    probed = index in plan.get("probed", []) or bool((plan.get("holds") or {}).get(str(index)))
    return {
        "part": part,
        "stage": stage,
        "next_part": next_part,
        # imtihonda: hozirgi savol qaysi mashq mavzusidan (ilova shu mavzuning so'zlarini ko'rsatadi)
        "topic": steps[current].get("t") if 0 <= current < len(steps) else None,
        "question": in_part.index(current) + 1 if current in in_part else len(in_part),
        "questions": len(in_part),
        "cue_card": plan.get("cue") if stage == LONG else None,
        "prep_seconds": PREP_SECONDS if stage == LONG and not probed else 0,
        "speak_seconds": SPEAK_SECONDS if stage == LONG else 0,
    }


def _question(plan, step) -> str:
    """Qadamdagi savolning o'zi (eski rejalarda `q` yo'q: unda butun gap)."""
    return step.get("q") or step["text"]


def decide(conversation, text: str, cfg):
    """O'quvchi gapi javobmi yoki savolni qaytarish/tushuntirish so'rovimi — AI hal qiladi.

    Tranzaksiyadan TASHQARIDA chaqiriladi (tarmoq so'rovi). `answer`ga beriladigan qarorni qaytaradi:
    {"step": qaysi qadam uchun, "action": answer|repeat|explain|skip, "say": imtihonchi gapi, "ms": AI vaqti};
    qaror kerak bo'lmasa (uzun gap — aniq javob; hozir javob kutilmayapti) None.

    Suhbatni hech qachon to'xtatmaydi: AI javob bermasa eng aniq "qaytaring" iboralarigina taniladi, qolgani javob
    deb olinadi.
    """
    steps, plan, index = _steps(conversation), conversation.plan or {}, conversation.step
    if index >= len(steps) or plan.get("wait") or len(text.split()) > DECIDE_MAX_WORDS:
        return None
    step = steps[index]
    long_turn = step["type"] == LONG
    question = _question(plan, step)
    points = (plan.get("cue") or {}).get("points") if long_turn else None
    if points:
        question = f"{question} You should say: {'; '.join(points)}."
    last_line = (conversation.turns.filter(role=Turn.Role.AI).order_by("-order").values_list("text", flat=True).first()
                 or step["text"])
    try:
        from speaking.services.llm.claude import get_llm

        result, ms = get_llm().examiner_decision(
            conversation, part=step["part"], question=question, last_line=last_line, text=text,
            long_turn=long_turn, cfg=cfg)
        return {"step": index, "action": result["action"], "say": result.get("say") or "", "ms": ms}
    except Exception as exc:  # noqa: BLE001 — imtihonchi qarori suhbatni hech qachon buzmasin
        if not isinstance(exc, errors.AIUnavailable):
            logger.exception("Imtihonchi qarorini olib bo'lmadi")
    asks = len(text.split()) <= _ASKS_AGAIN_MAX_WORDS and _ASKS_AGAIN.search(text)
    return {"step": index, "action": REPEAT if asks else ANSWERED, "say": "", "ms": None}


def answer(conversation, text: str, rng=None, decision=None):
    """O'quvchi gapidan keyingi imtihonchi gapi.

    `decision` — `decide` qaytargan AI qarori (yo'q bo'lsa gap javob deb olinadi). Suhbatning `plan` va `step`
    maydonlarini o'zgartiradi (saqlash chaqiruvchida). Qaytaradi:
    (gap qaysi qismga tegishli, imtihonchi gapi, shu gap qismi, imtihon tugadimi).
    """
    rng = rng or random
    steps, plan, index = _steps(conversation), dict(conversation.plan or {}), conversation.step
    if index >= len(steps) or plan.get("wait"):
        raise IeltsNotExpected()
    step = steps[index]
    part = step["part"]
    words = len(text.split())
    probed = list(plan.get("probed", []))
    # qaror boshqa qadam uchun chiqqan bo'lsa (ikki so'rov ketma-ket kelgan) hisobga olinmaydi
    action = decision["action"] if decision and decision.get("step") == index else ANSWERED

    if action in HOLD_ACTIONS:
        holds = dict(plan.get("holds") or {})
        if holds.get(str(index), 0) < MAX_HOLDS:  # o'sha savolda qolinadi: qadam ham, savol raqami ham o'zgarmaydi
            holds[str(index)] = holds.get(str(index), 0) + 1
            plan["holds"] = holds
            conversation.plan = plan
            line = decision.get("say") or REPEAT_LINE.format(question=_question(plan, step))
            return part, line, part, False
        action = SKIP  # juda ko'p so'raldi: imtihonchi davom etadi

    short = words < (SHORT_LONG_TURN_WORDS if step["type"] == LONG else SHORT_ANSWER_WORDS)
    if short and index not in probed and action != SKIP:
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
    if action == SKIP:
        has_intro = following.get("q") and following["text"] != following["q"]
        line = (MOVE_ON_INTRO if has_intro else MOVE_ON).format(line=following["text"])
    else:  # uzun javobdan keyin imtihonchi avval rahmat aytadi, so'ng qisqa savol beradi
        line = f"Thank you. {following['text']}" if step["type"] == LONG else following["text"]
    return part, line, part, False


# ---------------------------------------------------------------- oxirgi javobni qayta berish

def before_answer(conversation) -> dict:
    """Javobdan oldingi holat: `undo_answer` shunga qaytaradi."""
    plan = conversation.plan or {}
    return {"step": conversation.step, "wait": bool(plan.get("wait")), "probed": list(plan.get("probed", [])),
            "holds": dict(plan.get("holds") or {})}


def remember_answer(conversation, before: dict, order: int):
    """Oxirgi javobni eslab qoladi (`plan["undo"]`): `order` — o'quvchi gapining tartib raqami. Faqat bitta — eng
    oxirgi javob qayta beriladi."""
    plan = dict(conversation.plan or {})
    plan["undo"] = {**before, "order": order}
    conversation.plan = plan


def undo_answer(conversation):
    """Oxirgi javobdan oldingi holatni tiklaydi va o'chirilishi kerak bo'lgan birinchi gapning tartib raqamini
    qaytaradi (qayta beradigan javob bo'lmasa None). Saqlash va gaplarni o'chirish chaqiruvchida."""
    plan = dict(conversation.plan or {})
    saved = plan.pop("undo", None)
    conversation.plan = plan
    if not saved or not saved.get("order"):
        return None
    if conversation.is_scripted:
        conversation.step = saved.get("step", conversation.step)
        plan["wait"] = bool(saved.get("wait"))
        plan["probed"] = list(saved.get("probed") or [])
        plan["holds"] = dict(saved.get("holds") or {})
    return saved["order"]


def next_part(conversation):
    """"Keyingi qism" bosildi: navbatdagi qismning birinchi gapi. (gap, qism) qaytaradi."""
    steps, plan = _steps(conversation), dict(conversation.plan or {})
    if not plan.get("wait") or conversation.step >= len(steps):
        raise IeltsNotExpected(tr("Keyingi qismga o'tib bo'lmaydi: hozirgi qism hali tugamagan.",
                                  "You can’t move to the next part: the current part isn’t finished yet."))
    plan["wait"] = False
    conversation.plan = plan
    step = steps[conversation.step]
    return step["text"], step["part"]
