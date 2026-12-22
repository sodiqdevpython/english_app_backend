from django.core.management.base import BaseCommand

from speaking.models import IeltsQuestion, IeltsTopic
from speaking.seed import ielts_bank


class Command(BaseCommand):
    help = "IELTS Speaking savollar bazasini to'ldiradi (bor mavzu va savollarni o'zgartirmaydi)."

    def handle(self, *args, **options):
        topics, questions = ielts_bank.load(IeltsTopic, IeltsQuestion)
        self.stdout.write(self.style.SUCCESS(
            f"IELTS bazasi: {topics} ta yangi mavzu, {questions} ta yangi savol qo'shildi. "
            f"Jami: {IeltsTopic.objects.count()} ta mavzu, {IeltsQuestion.objects.count()} ta savol."
        ))
