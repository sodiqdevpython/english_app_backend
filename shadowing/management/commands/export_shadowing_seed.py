from django.core.management.base import BaseCommand

from shadowing.services.seed import export_seed


class Command(BaseCommand):
    help = ("Bazadagi shadowing videolari va segmentlarini shadowing/seed/videos.json ga eksport qiladi "
            "(muqovalar shadowing/seed/images/ ga nusxalanadi). Lokal import → eksport → production seed.")

    def add_arguments(self, parser):
        parser.add_argument("video_ids", nargs="*", type=int, help="Faqat shu videolar (bo'sh — barchasi)")
        parser.add_argument("--output", help="Boshqa fayl yo'li (standart: shadowing/seed/videos.json)")

    def handle(self, *args, video_ids, output, **options):
        path, count = export_seed(video_ids or None, output)
        self.stdout.write(self.style.SUCCESS(f"{count} ta video eksport qilindi: {path}"))
