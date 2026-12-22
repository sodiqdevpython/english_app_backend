from django.core.management.base import BaseCommand

from speaking.models import IeltsQuestion, IeltsTopic, PracticePhrase, PracticeTopic
from speaking.seed import ielts_bank, loader


class Command(BaseCommand):
    help = ("IELTS Speaking savollar bazasini va mavzu bo'yicha mashq so'zlarini to'ldiradi "
            "(bor mavzu, savol va so'zlarni o'zgartirmaydi).")

    def handle(self, *args, **options):
        topics, questions = ielts_bank.load(IeltsTopic, IeltsQuestion)
        self.stdout.write(self.style.SUCCESS(
            f"IELTS bazasi: {topics} ta yangi mavzu, {questions} ta yangi savol qo'shildi. "
            f"Jami: {IeltsTopic.objects.count()} ta mavzu, {IeltsQuestion.objects.count()} ta savol."
        ))
        topics, phrases = loader.load_topics(IeltsTopic, PracticeTopic, PracticePhrase)
        self.stdout.write(self.style.SUCCESS(
            f"Mashq mavzulari: {topics} ta yangi mavzu, {phrases} ta yangi so'z qo'shildi. "
            f"Jami: {PracticeTopic.objects.count()} ta mavzu, {PracticePhrase.objects.count()} ta so'z."
        ))
