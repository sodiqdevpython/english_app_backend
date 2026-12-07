from django.core.management.base import BaseCommand

from learning.seed import loader


class Command(BaseCommand):
    help = ("Toifalar, kurslar, darslar (A2 videolari bilan), 9-dars kontenti va seed/*.json fayllardagi dars "
            "kontentini yuklaydi. Idempotent: qayta ishga tushirish xavfsiz, foydalanuvchi ma'lumotlarini o'chirmaydi.")

    def add_arguments(self, parser):
        parser.add_argument("--update", action="store_true",
                            help="Mavjud kurs/dars/savollarni ham seed qiymatlari bilan yangilash (admin tahrirlari ustidan yoziladi).")

    def handle(self, *args, **options):
        loader.seed_all(update=options["update"], log=self.stdout.write)
        self.stdout.write(self.style.SUCCESS("Seed tugadi."))
