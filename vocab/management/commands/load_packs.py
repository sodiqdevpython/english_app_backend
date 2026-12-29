"""Tayyor so'zlar to'plamlarini bazaga yuklash (serverda buni Celery har daqiqada o'zi qiladi).

    python manage.py load_packs            # faqat kod bilan kelgan yangi yoki o'zgargan to'plamlar
    python manage.py load_packs --remote   # GitHub'dagi eng yangilari ham
    python manage.py load_packs --redraw   # hammasini qayta yozish (rasm chizuvchi kod o'zgarganda)
"""
from django.core.management.base import BaseCommand

from vocab.models import DictionaryEntry, VocabPack
from vocab.services import packs


class Command(BaseCommand):
    help = "So'z to'plamlarini (matn + rasmlar) yuklaydi."

    def add_arguments(self, parser):
        parser.add_argument("--remote", action="store_true")
        parser.add_argument("--redraw", action="store_true")

    def handle(self, *args, **opts):
        if opts["redraw"]:
            VocabPack.objects.update(sha1="", words={})
        result = packs.sync(budget=float("inf"), remote=opts["remote"])
        failed = VocabPack.objects.exclude(error="")
        for pack in failed:
            self.stderr.write(f"{pack.name}: {pack.error}")
        self.stdout.write(f"{result}. Lug'atda {DictionaryEntry.objects.count()} ta so'z, xatoli to'plam: {failed.count()}")
