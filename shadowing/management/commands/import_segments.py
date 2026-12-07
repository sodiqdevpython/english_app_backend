from django.core.management.base import BaseCommand, CommandError

from shadowing.models import ShadowingVideo
from shadowing.services.importer import import_segments


class Command(BaseCommand):
    help = ("YouTube subtitrlaridan (yo'q bo'lsa yt-dlp + STT orqali) shadowing segmentlarini import qiladi. "
            "Misol: manage.py import_segments 3 5  |  manage.py import_segments --all --force")

    def add_arguments(self, parser):
        parser.add_argument("video_ids", nargs="*", type=int, help="ShadowingVideo id lari")
        parser.add_argument("--all", action="store_true", help="Barcha videolar")
        parser.add_argument("--force", action="store_true", help="Mavjud segmentlarni o'chirib, qayta import qilish")

    def handle(self, *args, video_ids, all, force, **options):
        if not video_ids and not all:
            raise CommandError("Video id(lar)ini yoki --all ni bering.")
        qs = ShadowingVideo.objects.order_by("order", "id")
        if not all:
            qs = qs.filter(pk__in=video_ids)
            missing = set(video_ids) - set(qs.values_list("pk", flat=True))
            if missing:
                raise CommandError(f"Bunday video yo'q: {sorted(missing)}")
        failed = 0
        for video in qs:
            result = import_segments(video, force=force)
            line = f"[{video.pk}] {video}: {result.status} — {result.message}"
            if result.status == "imported":
                self.stdout.write(self.style.SUCCESS(line))
            elif result.status == "skipped":
                self.stdout.write(self.style.WARNING(line))
            else:
                failed += 1
                self.stderr.write(self.style.ERROR(line))
        if failed:
            raise CommandError(f"{failed} ta video import qilinmadi.")
