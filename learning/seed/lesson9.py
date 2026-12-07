"""General English — A2, 9-dars «Present Simple»: dizayndagi (SCREENS.md §04–07) qo'lda yozilgan kontent."""

DESCRIPTION_UZ = ("Odatiy harakatlar, kundalik tartib va doimiy haqiqatlar haqida gapirishni o‘rganasiz. "
                  "Video so‘ng uchta topshiriqni bajaring.")

REVIEW_TIP_UZ = "he / she / it bilan inkor — doesn’t + fe’l, fe’lga -s qo‘shilmaydi. He doesn’t drink coffee."

NOTES = {
    "rules": [
        {"label": "I / You / We / They", "rule_uz": "+ fe’l", "example": {"text": "They work here.", "bold": ["work"]}},
        {"label": "He / She / It", "rule_uz": "+ fe’l-s/-es", "accent": "-s/-es",
         "example": {"text": "She works here.", "bold": ["works"]}},
        {"label": "Inkor", "rule_uz": "don’t / doesn’t + fe’l"},
    ],
    "examples": [
        {"text": "My morning routine starts at seven.",
         "tokens": [{"start": 11, "end": 18, "text": "routine", "sense_id": None}]},
    ],
}


def _fg(before, after, answers, hint, correct_fb, full, bold, wrong_fb, reveal_expl):
    return {
        "topic_tag": "Present Simple", "before": before, "after": after, "accepted_answers": answers,
        "match": "case_insensitive_trim", "hint_uz": hint, "correct_feedback_uz": correct_fb,
        "full_sentence": full, "full_sentence_bold": bold, "wrong_feedback_uz": wrong_fb,
        "reveal_title_uz": f"To‘g‘ri javob: {bold[0]}", "reveal_explanation_uz": reveal_expl,
    }


def _mc(prompt, options, correct_index, explanation):
    return {"topic_tag": "Present Simple", "prompt": prompt, "options": options, "correct_index": correct_index,
            "explanation_uz": explanation}


FILL_GAPS = [
    _fg("I ", " (drink) tea every morning.", ["drink"],
        "ega “I”. Present Simple’da fe’lga biror narsa qo‘shiladimi?",
        "I, you, we, they bilan fe’l o‘zgarmaydi.",
        "I drink tea every morning.", ["drink"],
        "Ega “I” bo‘lganda Present Simple’da fe’lga hech narsa qo‘shilmaydi. “drink” fe’lini o‘zgartirmasdan yozing.",
        "I + fe’l: I drink. -s/-es faqat he, she, it bilan qo‘shiladi."),
    _fg("My brother ", " (play) football every Saturday.", ["plays"],
        "“my brother” — bu he. Fe’lga nima qo‘shiladi?",
        "He, she, it bilan fe’lga -s qo‘shiladi: plays.",
        "My brother plays football every Saturday.", ["plays"],
        "“My brother” — uchinchi shaxs birlik (he). Present Simple’da fe’l -s oladi. “play” qanday o‘zgaradi?",
        "play → plays. Unli + y bilan tugagan fe’llarga shunchaki -s qo‘shiladi."),
    # Dizayndagi savol (FillGaps 3 / 8)
    _fg("She ", " to school every morning.", ["goes"],
        "ega “she” — uchinchi shaxs birlik. Fe’lning qaysi shakli kerak?",
        "He, she, it bilan fe’lga -s yoki -es qo‘shiladi.",
        "She goes to school every morning.", ["goes"],
        "Ega “she” bo‘lganda Present Simple’da fe’l -s yoki -es oladi. “go” fe’li qaysi qo‘shimchani oladi?",
        "go → goes. Fe’l -o, -s, -sh, -ch, -x bilan tugasa, -es qo‘shiladi."),
    _fg("We ", " (not / like) cold weather.", ["don't like", "do not like"],
        "ega “we”. Inkorda qaysi biri kerak: don’t yoki doesn’t?",
        "I, you, we, they bilan inkorda don’t + fe’l ishlatiladi.",
        "We don’t like cold weather.", ["don’t like"],
        "Ega “we” bo‘lganda inkor don’t (do not) bilan yasaladi, fe’l esa o‘zgarmaydi.",
        "We + don’t + fe’l: We don’t like. doesn’t faqat he, she, it bilan ishlatiladi."),
    _fg("The shop ", " (open) at nine o’clock.", ["opens"],
        "“the shop” — bu it. Uchinchi shaxs birlik.",
        "It bilan fe’lga -s qo‘shiladi: opens. Jadval va ish vaqti Present Simple bilan aytiladi.",
        "The shop opens at nine o’clock.", ["opens"],
        "“The shop” — bu it. Present Simple’da it bilan fe’l -s oladi.",
        "open → opens. Jadval va doimiy holatlar haqida Present Simple ishlatiladi."),
    _fg("", " your parents live in Tashkent?", ["do"],
        "“your parents” — bu they. Savol do yoki does bilan boshlanadimi?",
        "I, you, we, they bilan savol Do bilan boshlanadi.",
        "Do your parents live in Tashkent?", ["Do"],
        "“Your parents” ko‘plikda (they). they bilan savolda does emas, do ishlatiladi.",
        "Do + they + fe’l? → Do your parents live in Tashkent? Does faqat he, she, it bilan."),
    _fg("My cat ", " (sleep) on the sofa every afternoon.", ["sleeps"],
        "“my cat” — bu it. Fe’lga nima qo‘shiladi?",
        "It bilan fe’lga -s qo‘shiladi: sleeps.",
        "My cat sleeps on the sofa every afternoon.", ["sleeps"],
        "“My cat” — bu it. Present Simple’da it bilan fe’l -s oladi.",
        "sleep → sleeps. Ko‘pchilik fe’llarga shunchaki -s qo‘shiladi."),
    _fg("She ", " (study) English every evening.", ["studies"],
        "ega “she”, fe’l esa undosh + y bilan tugaydi.",
        "Undosh + y bilan tugagan fe’llarda y → -ies bo‘ladi: studies.",
        "She studies English every evening.", ["studies"],
        "Ega “she” bo‘lganda fe’l -s/-es oladi. “study” undosh + y bilan tugaydi — y qanday o‘zgaradi?",
        "study → studies. Fe’l undosh + y bilan tugasa, y tushib qoladi va -ies qo‘shiladi."),
]

MULTIPLE_CHOICE = [
    _mc("I ___ in Samarkand.", ["lives", "live", "living", "am live"], 1,
        "“I” bilan fe’l o‘zgarmaydi: I live. -s faqat he, she, it bilan qo‘shiladi."),
    _mc("Tom ___ to work by bus.", ["go", "goes", "going", "is go"], 1,
        "“Tom” — bu he. Present Simple’da fe’l -es oladi: goes."),
    _mc("___ she speak English?", ["Do", "Does", "Is", "Are"], 1,
        "She bilan savolda Does ishlatiladi, fe’l esa asosiy shaklda qoladi: Does she speak English?"),
    # Dizayndagi savol (Test 4 / 10)
    _mc("Which sentence is grammatically correct?",
        ["She go to work every day.", "She goes to work every day.", "She going to work every day.",
         "She is go to work every day."], 1,
        "“She” uchinchi shaxs birlik — Present Simple’da fe’lga -s/-es qo‘shiladi: goes. “going” va “is go” bu yerda noto‘g‘ri shakllar."),
    _mc("They ___ meat. They are vegetarians.", ["doesn’t eat", "don’t eat", "not eat", "don’t eats"], 1,
        "“They” bilan inkorda don’t + fe’l ishlatiladi: They don’t eat. Fe’lga -s qo‘shilmaydi."),
    _mc("Water ___ at 100 degrees Celsius.", ["boil", "boils", "is boil", "boiling"], 1,
        "Doimiy haqiqatlar Present Simple bilan aytiladi. Water — bu it, shuning uchun boils."),
    # Dizayndagi xato misoli (LessonDone: «Multiple Choice · 7-savol»)
    _mc("Every Sunday he ___ his grandmother.", ["visit", "visits", "visiting", "is visit"], 1,
        "He bilan Present Simple’da fe’l -s oladi: visits. Har yakshanba takrorlanadigan odat."),
    _mc("What time ___ you usually get up?", ["does", "do", "are", "is"], 1,
        "You bilan savolda do ishlatiladi: What time do you usually get up?"),
    _mc("My father ___ TV in the evening.", ["watch", "watchs", "watches", "watching"], 2,
        "Fe’l -ch bilan tugagani uchun -es qo‘shiladi: watches. “watchs” noto‘g‘ri shakl."),
    _mc("Which sentence is correct?",
        ["He don’t like tea.", "He doesn’t likes tea.", "He doesn’t like tea.", "He not like tea."], 2,
        "He bilan inkor: doesn’t + fe’l (asosiy shaklda), fe’lga -s qo‘shilmaydi: He doesn’t like tea."),
]

LESSON_REVIEW = [
    # Dizayndagi savol (Lesson Review 1 / 2)
    _mc("He ___ coffee in the evening.", ["don’t drink", "doesn’t drink", "doesn’t drinks", "not drink"], 1,
        "“He” bilan inkorda doesn’t ishlatiladi va undan keyin fe’l -s olmaydi: He doesn’t drink."),
    _mc("___ your brother work in an office?", ["Do", "Does", "Is", "Doing"], 1,
        "“Your brother” — bu he. He bilan savol Does bilan boshlanadi: Does your brother work in an office?"),
]

LESSON = {
    "number": 9,
    "description_uz": DESCRIPTION_UZ,
    "review_tip_uz": REVIEW_TIP_UZ,
    "notes": NOTES,
    "tasks": [
        {"order": 1, "type": "fill_gaps", "questions": FILL_GAPS},
        {"order": 2, "type": "multiple_choice", "questions": MULTIPLE_CHOICE},
        {"order": 3, "type": "lesson_review", "questions": LESSON_REVIEW},
    ],
}
