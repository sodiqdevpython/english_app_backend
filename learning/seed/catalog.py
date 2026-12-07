"""Boshlang'ich katalog: toifalar, kurslar (dizayn SCREENS.md §02–03) va darslar ro'yxati.

A2 kursi videolari — haqiqiy, embed qilinadigan YouTube darslari (oEmbed 200 bilan tekshirilgan).
Boshqa kurslar darslarida hozircha video yo'q (ilova «Video tez orada» holatini ko'rsatadi).
"""

CATEGORIES = [
    {"slug": "general-english", "name": "General English", "order": 1},
    {"slug": "grammar", "name": "Grammar", "order": 2},
    {"slug": "ielts", "name": "IELTS", "order": 3},
    {"slug": "listening", "name": "Listening", "order": 4},
]

# (raqam, nomi, daqiqa, topshiriqlar soni, youtube_id, video_uzunligi_s)
A2_LESSONS = [
    (1, "Introduction", 6, 1, "sp3xU5WvRjA", 684),
    (2, "Personal Pronouns", 9, 2, "PEGZNSNTzns", 835),
    (3, "Verb To Be", 11, 2, "LH57BAO9K88", 611),
    (4, "Articles", 10, 2, "RDkx4J__-QY", 433),
    (5, "Possessives", 8, 2, "rF070hPFbas", 414),
    (6, "Plurals", 9, 2, "8o-grcR8PWc", 659),
    (7, "There Is / There Are", 10, 2, "xCrsoRmPFok", 514),
    (8, "Prepositions", 12, 3, "92XBCRYZ1S8", 837),
    (9, "Present Simple", 12, 3, "nvVdIJ0las0", 290),
    (10, "Present Continuous", 11, 3, "0djfJqWhnpY", 775),
    (11, "Past Simple", 13, 3, "PgsG98vByiw", 371),
    (12, "Future Simple", 10, 3, "fiuc8ae0YjA", 665),
    (13, "Comparatives", 10, 3, "wXiD0FdON7k", 291),
    (14, "Superlatives", 9, 3, "K1Rs793CjqE", 300),
    (15, "Countable and Uncountable Nouns", 11, 3, "KJCKugsb9jw", 560),
    (16, "Some and Any", 9, 3, "rRk9EhDcQp4", 565),
    (17, "Much, Many, A Lot Of", 10, 3, "sOzZbvciraI", 536),
    (18, "Can and Could", 10, 3, "j8brjlHycW0", 894),
    (19, "Must and Have To", 11, 3, "HUXXgVElADg", 359),
    (20, "Going To", 10, 3, "IpmmTWcjVbM", 295),
    (21, "Present Perfect", 13, 3, "tLaiUarjNj8", 550),
    (22, "Past Continuous", 11, 3, "RlEF3-onNWU", 394),
    (23, "Adverbs of Frequency", 9, 3, "voQLMgJE-QE", 358),
    (24, "Question Words", 10, 3, "x_4AjSwTXdc", 323),
]

A2_THUMBNAILS = {9: "lesson_present_simple_video_thumb.svg", 10: "lesson_present_continuous_video_thumb.svg"}

A1_TITLES = [
    "Hello and Goodbye", "The Alphabet and Spelling", "Numbers 1–100", "Countries and Nationalities", "Jobs",
    "Family Members", "Colours and Clothes", "Days and Months", "Telling the Time", "My Daily Routine",
    "Food and Drinks", "In the Classroom", "My House", "Rooms and Furniture", "The Weather", "Parts of the Body",
    "Likes and Dislikes", "Hobbies", "Animals", "In the City", "Asking for Directions", "Shopping", "At the Café",
    "Transport", "Seasons", "Feelings", "Describing People", "Sports", "At the Doctor’s", "Holidays",
    "Making Plans", "Review: Talking About Yourself",
]

GRAMMAR_TITLES = [
    "Parts of Speech", "Nouns", "Pronouns", "Verb To Be", "Articles", "Adjectives", "Adverbs", "Present Simple",
    "Present Continuous", "Present Simple vs Present Continuous", "Past Simple: Regular Verbs",
    "Past Simple: Irregular Verbs", "Past Continuous", "Present Perfect", "Present Perfect vs Past Simple",
    "Future with Will", "Future with Going To", "Modal Verbs: Can and Could", "Modal Verbs: Must and Have To",
    "Modal Verbs: Should", "Comparatives and Superlatives", "Countable and Uncountable Nouns", "Quantifiers",
    "Prepositions of Time", "Prepositions of Place", "Question Forms", "Negative Sentences", "Imperatives",
    "Gerunds and Infinitives", "Zero and First Conditional", "Second Conditional", "Passive Voice",
    "Relative Clauses", "Reported Speech", "Used To", "Phrasal Verbs", "Conjunctions", "Word Order",
    "Tag Questions", "Grammar Review",
]

IELTS_TITLES = [
    "Introduction to IELTS", "Listening: Section 1 Basics", "Listening: Form Completion",
    "Listening: Multiple Choice", "Listening: Maps and Plans", "Listening: Lectures", "Reading: Skimming and Scanning",
    "Reading: True / False / Not Given", "Reading: Matching Headings", "Reading: Sentence Completion",
    "Reading: Summary Completion", "Reading: Time Management", "Writing Task 1: Overview",
    "Writing Task 1: Line Graphs", "Writing Task 1: Bar Charts", "Writing Task 1: Processes",
    "Writing Task 2: Essay Types", "Writing Task 2: Planning", "Writing Task 2: Paragraphs",
    "Writing: Linking Words", "Writing: Common Mistakes", "Speaking Part 1: Familiar Topics",
    "Speaking Part 2: The Long Turn", "Speaking Part 3: Discussion", "Speaking: Fluency and Coherence",
    "Speaking: Pronunciation", "Vocabulary: Education", "Vocabulary: Environment", "Vocabulary: Technology",
    "Vocabulary: Health", "Vocabulary: Work", "Grammar for IELTS: Complex Sentences", "Grammar for IELTS: Tenses",
    "Band Descriptors Explained", "Exam Day Strategies", "Practice Test Review",
]

EVERYDAY_TITLES = [
    "Greetings and Small Talk", "Introducing Yourself", "At the Market", "At the Supermarket", "Ordering at a Café",
    "At the Restaurant", "Paying and Prices", "Asking for Directions", "Taking a Taxi", "Public Transport",
    "At the Airport", "At the Hotel", "Making a Phone Call", "At the Pharmacy", "At the Doctor’s", "At the Bank",
    "Buying Clothes", "Returning Items", "Making Plans with Friends", "Invitations", "Talking About the Weather",
    "Hobbies and Free Time", "At the Post Office", "Renting a Flat", "At Work", "Making a Complaint",
    "Apologies and Thanks", "Travel Problems",
]


def _simple_lessons(titles, minutes=(8, 9, 10, 11, 12)):
    return [(i, title, minutes[(i - 1) % len(minutes)], 3, "", 0) for i, title in enumerate(titles, start=1)]


COURSES = [
    {
        "slug": "general-english-a2",
        "title": "General English — A2",
        "level_label": "Elementary",
        "cefr": "A2",
        "description_uz": "Kundalik mavzular orqali grammatika, lug‘at va tinglab tushunishni mustahkamlaydigan video kurs. "
                          "Har bir dars qisqa video va topshiriqlardan iborat.",
        "tagline_uz": "Kundalik mavzularda grammatika va lug‘atni mustahkamlang.",
        "badge_uz": "",
        "estimated_hours": 6,
        "categories": ["general-english"],
        "cover": "lesson_present_simple_video_thumb.svg",
        "is_featured": False,
        "is_highlight": False,
        "order": 1,
        "lessons": A2_LESSONS,
        "thumbnails": A2_THUMBNAILS,
    },
    {
        "slug": "general-english-a1",
        "title": "General English — A1",
        "level_label": "Beginner",
        "cefr": "A1",
        "description_uz": "Ingliz tilini noldan boshlaganlar uchun: salomlashish, o‘zingiz haqingizda gapirish, "
                          "raqamlar, vaqt va kundalik so‘zlar. Har bir dars qisqa va topshiriqlar bilan.",
        "tagline_uz": "Noldan boshlab kundalik muloqotgacha.",
        "badge_uz": "",
        "estimated_hours": 8,
        "categories": ["general-english"],
        "cover": "course_general_english_a1.svg",
        "is_featured": False,
        "is_highlight": False,
        "order": 2,
        "lessons": _simple_lessons(A1_TITLES),
    },
    {
        "slug": "english-grammar",
        "title": "English Grammar",
        "level_label": "A1–B1",
        "cefr": "A1–B1",
        "description_uz": "Asosiy grammatik mavzular bosqichma-bosqich: zamonlar, modal fe’llar, shart gaplar va "
                          "boshqalar. Har bir qoida misollar va mashqlar bilan mustahkamlanadi.",
        "tagline_uz": "Zamonlardan shart gaplargacha — qoidalar va mashqlar.",
        "badge_uz": "",
        "estimated_hours": 9,
        "categories": ["grammar"],
        "cover": "course_english_grammar.svg",
        "is_featured": False,
        "is_highlight": False,
        "order": 3,
        "lessons": _simple_lessons(GRAMMAR_TITLES),
    },
    {
        "slug": "ielts-foundation",
        "title": "IELTS Foundation",
        "level_label": "B1",
        "cefr": "B1",
        "description_uz": "IELTS imtihoniga tayyorgarlikning birinchi bosqichi: Listening, Reading, Writing va "
                          "Speaking bo‘limlari uchun asosiy strategiyalar va mashqlar.",
        "tagline_uz": "To‘rt ko‘nikma bo‘yicha asosiy strategiyalar va mashqlar.",
        "badge_uz": "B1 · imtihonga tayyorgarlik",
        "estimated_hours": 10,
        "categories": ["ielts", "listening"],
        "cover": "course_ielts_foundation.svg",
        "is_featured": False,
        "is_highlight": True,
        "order": 4,
        "lessons": _simple_lessons(IELTS_TITLES),
    },
    {
        "slug": "everyday-english",
        "title": "Everyday English",
        "level_label": "A1–A2",
        "cefr": "A1–A2",
        "description_uz": "Kundalik vaziyatlar uchun tayyor iboralar: do‘kon, kafe, transport, mehmonxona va "
                          "shifokor qabulida qanday gapirishni o‘rganasiz.",
        "tagline_uz": "Do‘konda, kafeda va yo‘lda kerak bo‘ladigan iboralar.",
        "badge_uz": "",
        "estimated_hours": 7,
        "categories": ["general-english"],
        "cover": "course_everyday_english_market.svg",
        "is_featured": True,
        "is_highlight": False,
        "order": 5,
        "lessons": _simple_lessons(EVERYDAY_TITLES),
    },
]

TASK_TEMPLATES = {
    "fill_gaps": {"title": "Fill in the Gaps", "subtitle_uz": "Bo‘sh joyni to‘ldirish", "questions": 8},
    "multiple_choice": {"title": "Multiple Choice", "subtitle_uz": "Test", "questions": 10},
    "lesson_review": {"title": "Lesson Review", "subtitle_uz": "Yakuniy takrorlash", "questions": 2},
}


def task_plan(tasks_count):
    """Dizayndagi topshiriqlar soni bo'yicha turlar: 1 → test; 2 → bo'sh joy + test; 3 → + yakuniy takrorlash."""
    if tasks_count <= 1:
        return ["multiple_choice"]
    if tasks_count == 2:
        return ["fill_gaps", "multiple_choice"]
    return ["fill_gaps", "multiple_choice", "lesson_review"]


def course_spec(slug):
    return next((c for c in COURSES if c["slug"] == slug), None)


def lesson_spec(slug, number):
    course = course_spec(slug)
    if not course:
        return None
    return next((row for row in course["lessons"] if row[0] == number), None)
