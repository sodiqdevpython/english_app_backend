"""Kurs darslari uchun eslatma va topshiriq savollarini Claude bilan generatsiya qiladi (bir martalik ish)."""
from concurrent.futures import ThreadPoolExecutor, as_completed

from django.core.management.base import BaseCommand, CommandError

from learning.models import Course, Question
from learning.seed import catalog, loader
from learning.services import content_gen
from speaking.models import AISettings
from speaking.services import costs


class Command(BaseCommand):
    help = ("Darslar uchun eslatmalar va topshiriqlarni (8 bo‘sh joy, 10 test, 2 yakuniy savol) Claude bilan yaratadi "
            "va DB'ga yozadi. Kontenti bor darslar --force bo'lmasa o'tkazib yuboriladi.")

    def add_arguments(self, parser):
        parser.add_argument("--course", required=True, help="Kurs slug'i, masalan general-english-a2")
        parser.add_argument("--lesson", type=int, action="append", help="Faqat shu dars raqami(lari)")
        parser.add_argument("--first", type=int, help="Faqat birinchi N ta dars")
        parser.add_argument("--force", action="store_true", help="Mavjud kontentni qayta generatsiya qilish")
        parser.add_argument("--workers", type=int, default=4, help="Parallel so'rovlar soni")
        parser.add_argument("--model", help="Model (standart: AI sozlamalari → Suhbat modeli)")
        parser.add_argument("--effort", choices=["low", "medium", "high"], help="Effort (standart: AI sozlamalari)")

    def handle(self, *args, **opts):
        course = Course.objects.filter(slug=opts["course"]).first()
        if course is None:
            raise CommandError(f"Kurs topilmadi: {opts['course']} (avval `manage.py seed_learning`)")
        cfg = AISettings.load()
        model = opts.get("model") or cfg.chat_model
        effort = opts.get("effort") or cfg.report_effort  # kontent sifati muhim (suhbat effort tezlik uchun past)

        lessons = list(course.lessons.order_by("number"))
        all_titles = [(lesson.number, lesson.title) for lesson in lessons]
        if opts.get("lesson"):
            lessons = [lesson for lesson in lessons if lesson.number in opts["lesson"]]
        if opts.get("first"):
            lessons = lessons[: opts["first"]]
        todo = []
        for lesson in lessons:
            has_content = Question.objects.filter(task__lesson=lesson).exists()
            if has_content and not opts["force"]:
                self.stdout.write(f"{lesson.number}-dars: kontent bor, o'tkazildi")
                continue
            if (course.slug, lesson.number) in loader.HAND_WRITTEN and not opts["force"]:
                continue
            spec = catalog.lesson_spec(course.slug, lesson.number)
            existing_types = list(lesson.tasks.order_by("order").values_list("type", flat=True))
            plan = existing_types or catalog.task_plan(spec[3] if spec else 3)
            todo.append((lesson, plan))
        if not todo:
            self.stdout.write("Generatsiya qilinadigan dars yo'q.")
            return
        self.stdout.write(f"{len(todo)} ta dars, model={model}, effort={effort}, workers={opts['workers']}")

        ok = failed = 0
        with ThreadPoolExecutor(max_workers=max(1, opts["workers"])) as pool:
            futures = {pool.submit(content_gen.generate_lesson, course, lesson, plan, all_titles, model, effort): (lesson, plan)
                       for lesson, plan in todo}
            for future in as_completed(futures):
                lesson, plan = futures[future]
                result = future.result()
                for usage in result.usages or []:
                    costs.log_llm(model=model, purpose="lesson_content", usage=usage, latency_ms=result.latency_ms)
                if result.data is None:
                    failed += 1
                    self.stderr.write(f"{lesson.number}-dars «{lesson.title}»: XATO — " + "; ".join(result.errors or []))
                    continue
                stats = loader.apply_lesson_content(lesson, result.data, update=True)
                ok += 1
                tokens = sum(getattr(u, "output_tokens", 0) for u in result.usages)
                self.stdout.write(f"{lesson.number}-dars «{lesson.title}»: {stats} "
                                  f"({len(result.usages)} so'rov, {tokens} chiqish token, {result.latency_ms / 1000:.0f} s)")
        style = self.style.SUCCESS if not failed else self.style.WARNING
        self.stdout.write(style(f"Tayyor: {ok} ta muvaffaqiyatli, {failed} ta xato."))
