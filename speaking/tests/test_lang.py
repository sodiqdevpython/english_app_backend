"""Xabarlar tili: ilova `Accept-Language` yuboradi — server xato va yorliqlarni o'sha tilda qaytaradi."""
import string
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import SimpleTestCase, TestCase
from django.utils import timezone
from rest_framework.test import APIClient

import learning.errors  # noqa: F401  (AppError vorislari ro'yxatga tushishi uchun)
import shadowing.errors  # noqa: F401
import vocab.errors
from speaking import errors, lang
from speaking.services import ielts  # noqa: F401
from speaking.services.analysis import report
from vocab.services import memory

CONVERSATIONS = "/api/v1/speaking/conversations/"


def all_errors(cls=errors.AppError):
    for sub in cls.__subclasses__():
        yield sub
        yield from all_errors(sub)


def fields(text):
    return sorted(name for _, name, _, _ in string.Formatter().parse(text) if name)


class LanguageTests(SimpleTestCase):
    def test_header_picks_the_language(self):
        for header, expected in [(None, "uz"), ("", "uz"), ("uz", "uz"), ("ru", "uz"), ("uz, en;q=0.5", "uz"),
                                 ("en", "en"), ("EN", "en"), ("en-US,en;q=0.9", "en"), ("en;q=1", "en")]:
            self.assertEqual(lang.from_header(header), expected, header)

    def test_default_is_uzbek_and_use_is_scoped(self):
        self.assertEqual(lang.tr("salom", "hello"), "salom")
        with lang.use("en"):
            self.assertEqual(lang.tr("salom", "hello"), "hello")
            with lang.use("xx"):  # noma'lum til — o'zbekcha
                self.assertEqual(lang.current(), "uz")
            self.assertEqual(lang.current(), "en")
        self.assertEqual(lang.current(), "uz")

    def test_every_error_has_both_languages(self):
        classes = list(all_errors())
        self.assertGreater(len(classes), 20)
        for cls in classes:
            if "message" not in cls.__dict__:
                continue
            self.assertIn("message_en", cls.__dict__, f"{cls.__name__}: inglizcha xabar yo'q")
            self.assertTrue(cls.message_en.strip(), cls.__name__)
            self.assertNotEqual(cls.message_en, cls.message, cls.__name__)
            self.assertEqual(fields(cls.message_en), fields(cls.message), cls.__name__)

    def test_error_text_follows_the_language(self):
        self.assertEqual(str(errors.ConversationClosed().detail), "Bu suhbat allaqachon tugagan.")
        self.assertIn("45 soniyadan", str(errors.AudioTooLong(45).detail))
        with lang.use("en"):
            self.assertEqual(str(errors.ConversationClosed().detail), "This conversation has already ended.")
            self.assertIn("at most 45 seconds", str(errors.AudioTooLong(45).detail))
            self.assertIn("20-minute", str(errors.DailyLimitReached(20).detail))
            self.assertEqual(str(vocab.errors.WordNotFound().detail), "This word was not found in your vocabulary.")

    def test_generation_errors_in_both_languages(self):
        self.assertEqual(set(vocab.errors.GENERATION_ERRORS_EN), set(vocab.errors.GENERATION_ERRORS))
        self.assertEqual(vocab.errors.generation_error("not_a_word"), vocab.errors.GENERATION_ERRORS["not_a_word"])
        with lang.use("en"):
            self.assertIn("Check the spelling", vocab.errors.generation_error("not_a_word"))
            self.assertEqual(vocab.errors.generation_error("something_else"),
                             vocab.errors.GENERATION_ERRORS_EN["failed"])

    def test_review_labels_in_both_languages(self):
        cases = [(timedelta(minutes=5), "tez orada yana", "again soon"),
                 (timedelta(hours=5), "bugun yana", "again today"),
                 (timedelta(days=1), "ertaga", "tomorrow"),
                 (timedelta(days=3), "3 kundan so‘ng", "in 3 days"),
                 (timedelta(days=7), "1 haftadan so‘ng", "in 1 week"),
                 (timedelta(days=20), "3 haftadan so‘ng", "in 3 weeks"),
                 (timedelta(days=30), "1 oydan so‘ng", "in 1 month"),
                 (timedelta(days=200), "7 oydan so‘ng", "in 7 months"),
                 (timedelta(days=800), "2 yildan so‘ng", "in 2 years")]
        for delta, uz, en in cases:
            self.assertEqual(memory.interval_label(delta), uz)
            with lang.use("en"):
                self.assertEqual(memory.interval_label(delta), en)

    def test_report_note_follows_the_language(self):
        stored = {"overall": 6.0, "summary_uz": "Yaxshi", "disclaimer_uz": report.DISCLAIMER_UZ}
        self.assertEqual(report.localized(stored), stored)
        with lang.use("en"):
            shown = report.localized(stored)
            self.assertEqual(shown["disclaimer_uz"], report.DISCLAIMER_EN)
            self.assertEqual(shown["summary_uz"], "Yaxshi")  # AI yozgan matn o'zgarmaydi
            self.assertEqual(stored["disclaimer_uz"], report.DISCLAIMER_UZ)  # saqlangani ham
            self.assertEqual(report.localized({"overall": 6.0}), {"overall": 6.0})
            # umumiy ballga qo'shimcha berilgan hisobot: bu ham inglizcha aytiladi
            lifted = {"disclaimer_uz": report.disclaimer(0.25), "band_allowance": 0.25}
            self.assertEqual(report.localized(lifted)["disclaimer_uz"],
                             report.DISCLAIMER_EN + report.ALLOWANCE_NOTE_EN)
            self.assertIsNone(report.localized(None))


class ApiLanguageTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user("lola", password="x")
        self.api = APIClient()

    def test_errors_come_in_the_app_language(self):
        uz = "Iltimos, avval tizimga kiring."
        self.assertEqual(self.api.get(CONVERSATIONS).json()["detail"], uz)  # sarlavhasiz (eski ilova)
        self.assertEqual(self.api.get(CONVERSATIONS, HTTP_ACCEPT_LANGUAGE="uz").json()["detail"], uz)
        self.assertEqual(self.api.get(CONVERSATIONS, HTTP_ACCEPT_LANGUAGE="en").json(),
                         {"code": "not_authenticated", "detail": "Please log in first."})
        # til keyingi so'rovga «yopishib» qolmaydi
        self.assertEqual(self.api.get(CONVERSATIONS).json()["detail"], uz)

    def test_validation_and_not_found_in_english(self):
        self.api.force_authenticate(self.user)
        body = self.api.post(CONVERSATIONS, {}, format="json", HTTP_ACCEPT_LANGUAGE="en-US,en;q=0.9").json()
        self.assertEqual(body["code"], "validation_error")
        self.assertEqual(body["detail"], "The data is invalid. Please check it and send again.")
        self.assertEqual(body["fields"]["kind"], ["The conversation kind is missing (free, ielts or topic)."])
        body = self.api.post(CONVERSATIONS, {}, format="json").json()
        self.assertEqual(body["fields"]["kind"], ["Suhbat turi ko'rsatilmadi (free, ielts yoki topic)."])
        missing = self.api.get(f"{CONVERSATIONS}999999/report/", HTTP_ACCEPT_LANGUAGE="en").json()
        self.assertEqual(missing, {"code": "not_found", "detail": "The requested item was not found."})

    def test_conversation_titles_follow_the_language(self):
        from speaking.models import Conversation

        Conversation.objects.create(user=self.user, kind=Conversation.Kind.FREE)
        Conversation.objects.create(user=self.user, kind=Conversation.Kind.TOPIC)
        self.api.force_authenticate(self.user)

        def titles(**headers):
            body = self.api.get(CONVERSATIONS, **headers).json()
            return sorted(c["title"] for c in (body["results"] if isinstance(body, dict) else body))

        self.assertEqual(titles(), ["Erkin suhbat", "Mavzu bo'yicha mashq"])
        self.assertEqual(titles(HTTP_ACCEPT_LANGUAGE="en"), ["Free talk", "Topic practice"])

    def test_due_label_in_english(self):
        now = timezone.now()
        self.assertEqual(memory.due_label(now + timedelta(days=2), self.user, now), "2 kundan so‘ng")
        with lang.use("en"):
            self.assertEqual(memory.due_label(now + timedelta(days=2), self.user, now), "in 2 days")
            self.assertEqual(memory.due_label(now - timedelta(days=1), self.user, now), "today")
            self.assertEqual(memory.due_label(now + timedelta(days=1), self.user, now), "tomorrow")
