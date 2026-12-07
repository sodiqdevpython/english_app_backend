"""Kurs darslari kontentini seed JSON fayliga eksport qiladi (learning/seed/<slug>_lessons.json)."""
import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError

from learning.models import Course
from learning.seed import loader


class Command(BaseCommand):
    help = "Dars eslatmalari, topshiriqlar va savollarni seed_learning yuklaydigan JSON fixture'ga yozadi."

    def add_arguments(self, parser):
        parser.add_argument("--course", required=True)
        parser.add_argument("--out", help="Fayl yo'li (standart: learning/seed/<slug>_lessons.json)")

    def handle(self, *args, **opts):
        course = Course.objects.filter(slug=opts["course"]).first()
        if course is None:
            raise CommandError(f"Kurs topilmadi: {opts['course']}")
        exclude = {number for slug, number in loader.HAND_WRITTEN if slug == course.slug}
        data = loader.export_course(course, exclude_numbers=exclude)
        path = Path(opts.get("out") or loader.fixture_path(course.slug))
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        questions = sum(len(t["questions"]) for lesson in data["lessons"] for t in lesson["tasks"])
        self.stdout.write(self.style.SUCCESS(f"{path}: {len(data['lessons'])} ta dars, {questions} ta savol"))
