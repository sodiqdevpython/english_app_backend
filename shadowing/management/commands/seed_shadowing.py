from django.core.management.base import BaseCommand

from shadowing.services.seed import load_seed


class Command(BaseCommand):
    help = ("shadowing/seed/videos.json dan boshlang'ich videolar, segmentlar va muqovalarni yaratadi. "
            "Tarmoq kerak emas; qayta ishga tushirish xavfsiz (mavjud videolar va admin tahrirlari o'zgarmaydi).")

    def add_arguments(self, parser):
        parser.add_argument("--update", action="store_true",
                            help="Mavjud seed videolarining maydonlari va segmentlarini ham seed'dagidek qayta yozish")

    def handle(self, *args, update, **options):
        stats = load_seed(update=update)
        self.stdout.write(self.style.SUCCESS(
            f"Shadowing seed: {stats['created']} ta yangi video, {stats['updated']} ta yangilandi, "
            f"{stats['unchanged']} ta o'zgarishsiz, {stats['segments']} ta segment yozildi, "
            f"{stats['covers']} ta muqova nusxalandi."))
