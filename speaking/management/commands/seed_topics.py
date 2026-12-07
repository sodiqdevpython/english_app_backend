from pathlib import Path

from django.core.files import File
from django.core.management.base import BaseCommand

from speaking.models import AISettings, Topic

TOPICS = [
    {
        "title_en": "Travel", "title_uz": "Sayohat", "level": "B2", "duration_minutes": 10,
        "description_uz": "Sayohatlaringiz, sevimli joylaringiz va kelajakdagi rejalaringiz haqida suhbat.",
        "opening_line": "Hi! I'd love to hear about your travels. What's the most interesting place you've ever visited?",
        "ai_instructions": "Ask about past trips (past simple / present perfect), plans (future forms), comparisons between places.",
    },
    {
        "title_en": "Work and Study", "title_uz": "Ish va o'qish", "level": "B2", "duration_minutes": 10,
        "description_uz": "Ishingiz yoki o'qishingiz, kundalik vazifalaringiz va maqsadlaringiz haqida.",
        "opening_line": "Hello! Tell me a bit about what you do. Are you working, studying, or maybe both?",
        "ai_instructions": "Explore daily routines (present simple), current projects (present continuous), career goals.",
    },
    {
        "title_en": "Food and Cooking", "title_uz": "Taom va oshpazlik", "level": "B1", "duration_minutes": 8,
        "description_uz": "Sevimli taomlar, o'zbek oshxonasi va pishirish usullari haqida.",
        "opening_line": "Hi there! Let's talk about food. What's a dish you could eat every single day?",
        "ai_instructions": "Ask the learner to describe recipes step by step (sequencing, imperatives), compare Uzbek and foreign food.",
    },
    {
        "title_en": "Technology in Our Lives", "title_uz": "Hayotimizdagi texnologiya", "level": "B2", "duration_minutes": 10,
        "description_uz": "Smartfonlar, sun'iy intellekt va texnologiyaning kundalik hayotga ta'siri.",
        "opening_line": "Hey! Technology changes so fast these days. How has your phone changed the way you spend your day?",
        "ai_instructions": "Encourage opinions with reasons (I think..., because..., on the other hand...), conditionals about the future.",
    },
    {
        "title_en": "Hobbies and Free Time", "title_uz": "Qiziqishlar va bo'sh vaqt", "level": "B1", "duration_minutes": 8,
        "description_uz": "Bo'sh vaqtingizni qanday o'tkazishingiz va qiziqishlaringiz haqida.",
        "opening_line": "Hi! What do you usually do when you finally get some free time?",
        "ai_instructions": "Ask how long they have done hobbies (present perfect continuous), frequency adverbs.",
    },
    {
        "title_en": "Job Interview", "title_uz": "Ish suhbati", "level": "C1", "duration_minutes": 12,
        "description_uz": "Haqiqiy ish suhbatiga tayyorgarlik: o'zingiz, tajribangiz va kuchli tomonlaringiz haqida.",
        "opening_line": "Good morning, and thanks for coming in today. To start, could you tell me a little about yourself?",
        "ai_instructions": "Play a polite interviewer. Ask follow-up questions about experience, strengths, a challenge they solved. Stay in role.",
    },
]


COVERS_DIR = Path(__file__).resolve().parents[2] / "seed" / "topics"


def attach_cover(topic):
    """Muqovasi yo'q mavzuga dizayn uslubidagi SVG muqovani biriktiradi (admin yuklaganini almashtirmaydi)."""
    if topic.cover_image:
        return
    path = COVERS_DIR / (topic.title_en.lower().replace(" ", "_") + ".svg")
    if path.exists():
        with open(path, "rb") as fh:
            topic.cover_image.save(path.name, File(fh), save=True)


class Command(BaseCommand):
    help = "Boshlang'ich mavzular va AI sozlamalarini yaratadi (mavjudlarini o'zgartirmaydi)."

    def handle(self, *args, **options):
        AISettings.load()
        created = 0
        for order, data in enumerate(TOPICS, start=1):
            topic, was_created = Topic.objects.get_or_create(title_en=data["title_en"], defaults={**data, "order": order})
            created += int(was_created)
            attach_cover(topic)
        self.stdout.write(self.style.SUCCESS(f"{created} ta yangi mavzu yaratildi."))
