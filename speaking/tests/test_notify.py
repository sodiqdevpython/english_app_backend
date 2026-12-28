"""Bildirishnomalar: matn variantlari, o'rinlar, qurilma tili, hisobot bali bo'yicha tur. FCM hech qachon chaqirilmaydi."""
import contextlib
from datetime import timedelta
from types import SimpleNamespace
from unittest import mock

from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.utils import timezone
from rest_framework.test import APIClient

from speaking.models import Conversation, Device, NotificationTemplate, Report
from speaking.seed import notifications as seed
from speaking.services import notify

User = get_user_model()


@contextlib.contextmanager
def fake_fcm(outcome=None, error=None):
    """FCM o'rniga soxta yuboruvchi: `sent` ro'yxatiga (tokenlar, sarlavha, matn, data) yozadi."""
    sent = []

    def deliver(tokens, title, body, data):
        if error:
            raise error
        sent.append(SimpleNamespace(tokens=list(tokens), title=title, body=body, data=data))
        return [(outcome or {}).get(token, (True, False)) for token in tokens]

    with mock.patch.object(notify, "_get_app", return_value=object()), \
            mock.patch.object(notify, "_deliver", side_effect=deliver):
        yield sent


def only(kind, **texts):
    """Shu turda bitta ma'lum variant qoldiradi (tasodifiy tanlov testga xalal bermasin)."""
    NotificationTemplate.objects.filter(kind=kind).delete()
    defaults = {"title_uz": "uz sarlavha", "title_en": "en title", "body_uz": "uz matn", "body_en": "en body"}
    return NotificationTemplate.objects.create(kind=kind, **{**defaults, **texts})


class TemplateTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("aziz", password="secret123", first_name="Aziz")

    def test_defaults_are_seeded(self):
        counts = {kind: NotificationTemplate.objects.filter(kind=kind, is_active=True).count()
                  for kind in NotificationTemplate.Kind.values}
        self.assertGreaterEqual(counts.pop("vocab_due"), 4)
        self.assertTrue(all(n >= 2 for n in counts.values()), counts)
        self.assertEqual(set(seed.TEMPLATES), set(NotificationTemplate.Kind.values))

    def test_every_default_renders_in_both_languages(self):
        context = {"count": 5, "word": "apple", "band": "6.5", "diff": "0.5", "title": {"uz": "Sayohat", "en": "Travel"}}
        for template in NotificationTemplate.objects.all():
            for lang in ("uz", "en"):
                for text in notify.render(self.user, template.kind, context, lang, template):
                    self.assertTrue(text)
                    self.assertNotIn("{", text)
                    self.assertNotIn("}", text)

    def test_placeholders_and_language(self):
        only("report_up", title_uz="{name}, ball {band}", body_uz="«{title}»: +{diff}",
             title_en="{name}, band {band}", body_en="“{title}”: +{diff}")
        context = {"band": "7.0", "diff": "0.5", "title": {"uz": "Sayohat", "en": "Travel"}}
        self.assertEqual(notify.render(self.user, "report_up", context, "uz"), ("Aziz, ball 7.0", "«Sayohat»: +0.5"))
        self.assertEqual(notify.render(self.user, "report_up", context, "en"), ("Aziz, band 7.0", "“Travel”: +0.5"))
        # noma'lum til — inglizcha
        self.assertEqual(notify.render(self.user, "report_up", context, "ru")[0], "Aziz, band 7.0")

    def test_missing_placeholders_never_crash(self):
        nameless = User.objects.create_user("noname", password="secret123")
        only("vocab_due", title_uz="{name}, so‘zlar unutilmasin!", body_uz="{count} ta so‘z: «{word}» {unknown}",
             title_en="Good start, {name}!", body_en="{0} {name.first} {word!r} { {{x}} } {")
        self.assertEqual(notify.render(nameless, "vocab_due", {"count": 3}, "uz"),
                         ("So‘zlar unutilmasin!", "3 ta so‘z: «»"))
        title, body = notify.render(nameless, "vocab_due", None, "en")
        self.assertEqual(title, "Good start!")
        self.assertIsInstance(body, str)
        self.assertEqual(notify.fill("Hechqisi yo‘q, {name}", {}, "uz"), "Hechqisi yo‘q")
        self.assertEqual(notify.fill(None, None, "uz"), "")

    def test_random_active_variant_or_fallback(self):
        NotificationTemplate.objects.filter(kind="word_ready").delete()
        for n in range(3):
            NotificationTemplate.objects.create(kind="word_ready", title_uz=f"v{n}", title_en=f"v{n}", body_uz="b",
                                                body_en="b", is_active=n != 2)
        seen = {notify.render(self.user, "word_ready", {}, "uz")[0] for _ in range(60)}
        self.assertEqual(seen, {"v0", "v1"})
        # hamma varianti o'chirilgan tur: kod ichidagi boshlang'ich matn
        NotificationTemplate.objects.filter(kind="word_ready").update(is_active=False)
        self.assertIsNone(notify.pick("word_ready").id)
        self.assertEqual(notify.render(self.user, "word_ready", {"word": "apple"}, "en")[0], "“apple” is ready!")
        self.assertEqual(notify.render(self.user, notify.REPORT_READY, {"title": "Travel"}, "en"),
                         ("Your report is ready!", "See your results for “Travel”."))


class SendTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("aziz", password="secret123", first_name="Aziz")
        only("vocab_due", title_uz="{count} ta so‘z", body_uz="«{word}»", title_en="{count} words", body_en="“{word}”")

    def test_no_devices(self):
        with fake_fcm() as sent:
            result = notify.send(self.user, "vocab_due", {"count": 2, "word": "apple"})
        self.assertEqual(result, {"sent": 0, "failed": 0, "devices": 0, "reason": "no_devices"})
        self.assertEqual(sent, [])

    @override_settings(FCM_CREDENTIALS_FILE="")
    def test_fcm_not_configured(self):
        Device.objects.create(user=self.user, token="t1")
        with mock.patch.object(notify, "_app", None), mock.patch.object(notify, "_deliver") as deliver:
            result = notify.send(self.user, "vocab_due", {"count": 2, "word": "apple"})
        self.assertEqual(result, {"sent": 0, "failed": 0, "devices": 1, "reason": "fcm_not_configured"})
        deliver.assert_not_called()
        self.assertFalse(notify.is_configured())

    def test_each_device_gets_its_language(self):
        Device.objects.create(user=self.user, token="uz-1", lang="uz")
        Device.objects.create(user=self.user, token="en-1", lang="en")
        Device.objects.create(user=self.user, token="en-2")  # standart — inglizcha
        Device.objects.create(user=User.objects.create_user("other"), token="other", lang="uz")
        with fake_fcm() as sent:
            result = notify.send(self.user, "vocab_due", {"count": 2, "word": "apple"})
        self.assertEqual(result, {"sent": 3, "failed": 0, "devices": 3, "reason": ""})
        by_title = {m.title: m for m in sent}
        self.assertEqual(by_title["2 ta so‘z"].tokens, ["uz-1"])
        self.assertEqual(by_title["2 ta so‘z"].body, "«apple»")
        self.assertEqual(sorted(by_title["2 words"].tokens), ["en-1", "en-2"])
        self.assertEqual({tuple(m.data.items()) for m in sent}, {(("type", "vocab_due"),)})

    def test_overrides_are_sent_as_is(self):
        Device.objects.create(user=self.user, token="uz-1", lang="uz")
        Device.objects.create(user=self.user, token="en-1", lang="en")
        with fake_fcm() as sent:
            notify.send(self.user, "vocab_due", {"count": 2}, title="Sinov {name}", body="Matn {x}")
        self.assertEqual({(m.title, m.body) for m in sent}, {("Sinov {name}", "Matn {x}")})

    def test_stale_tokens_are_removed_and_failures_counted(self):
        for token in ("ok", "gone", "bad"):
            Device.objects.create(user=self.user, token=token)
        with fake_fcm({"gone": (False, True), "bad": (False, False)}):
            result = notify.send(self.user, "vocab_due", {"count": 1, "word": "apple"})
        self.assertEqual(result, {"sent": 1, "failed": 2, "devices": 3, "reason": ""})
        self.assertEqual(sorted(Device.objects.values_list("token", flat=True)), ["bad", "ok"])
        with fake_fcm({"ok": (False, False), "bad": (False, False)}):
            self.assertEqual(notify.send(self.user, "vocab_due")["reason"], "send_failed")
        with fake_fcm(error=RuntimeError("tarmoq yo'q")):
            self.assertEqual(notify.send(self.user, "vocab_due"),
                             {"sent": 0, "failed": 2, "devices": 2, "reason": "fcm_error"})

    def test_word_ready_payload(self):
        only("word_ready", title_en="“{word}” is ready!")
        Device.objects.create(user=self.user, token="t1")
        job = SimpleNamespace(user=self.user, query="aple", result_entry=SimpleNamespace(pk=42, headword="apple"))
        with fake_fcm() as sent:
            notify.notify_word_ready(job)
        self.assertEqual(sent[0].title, "“apple” is ready!")
        self.assertEqual(sent[0].data, {"type": "word_ready", "entry_id": "42", "word": "apple"})

    def test_generation_job_success_sends_word_ready(self):
        from vocab.services import dictionary

        job = SimpleNamespace(pk=1, status="running", finished_at=None, user=self.user, query="apple",
                              result_entry=None)
        with mock.patch.object(dictionary, "_set_steps"), \
                mock.patch.object(notify, "notify_word_ready", side_effect=RuntimeError("FCM o'chiq")) as ready:
            self.assertIs(dictionary._succeed(job), job)  # bildirishnoma xatosi vazifani buzmaydi
        ready.assert_called_once_with(job)
        self.assertEqual(job.status, "succeeded")


class DeviceLanguageTests(TestCase):
    def test_language_comes_from_the_request(self):
        user = User.objects.create_user("aziz", password="secret123")
        client = APIClient()
        client.force_authenticate(user)
        url = "/api/v1/speaking/devices/"
        self.assertEqual(client.post(url, {"token": "abc"}, format="json", HTTP_ACCEPT_LANGUAGE="en").status_code, 201)
        self.assertEqual(Device.objects.get(token="abc").lang, "en")
        client.post(url, {"token": "abc"}, format="json", HTTP_ACCEPT_LANGUAGE="uz")  # ilova tili o'zgardi
        self.assertEqual(Device.objects.get(token="abc").lang, "uz")
        client.post(url, {"token": "old"}, format="json")  # sarlavhasiz (eski ilova) — o'zbekcha
        self.assertEqual(Device.objects.get(token="old").lang, "uz")
        self.assertEqual(Device.objects.count(), 2)


class ReportKindTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("aziz", password="secret123", first_name="Aziz")
        Device.objects.create(user=self.user, token="uz-1", lang="uz")
        for kind in ("report_first", "report_up", "report_same", "report_down"):
            only(kind, title_uz=kind, body_uz="{band}|{diff}|{title}", title_en=kind, body_en="{band}|{diff}|{title}")
        self.at = timezone.now() - timedelta(days=30)

    def report(self, band, kind=Conversation.Kind.FREE, user=None):
        conversation = Conversation.objects.create(user=user or self.user, kind=kind, status=Conversation.Status.READY)
        report = Report.objects.create(conversation=conversation, overall_band=band)
        self.at += timedelta(days=1)
        Report.objects.filter(pk=report.pk).update(created_at=self.at)
        return conversation

    def test_band_comparison(self):
        cases = [(6.0, [], "report_first", 0.0), (6.0, [None, 0], "report_first", 0.0),
                 (6.5, [6.0], "report_up", 0.5), (7.0, [6.0, 6.5], "report_up", 0.75),
                 (5.5, [6.0], "report_down", -0.5), (5.0, [6.5, 6.0, 6.0], "report_down", -1.17),
                 (6.0, [6.0], "report_same", 0.0), (6.5, [6.0, 6.5, 6.0], "report_same", 0.33),
                 (6.0, [6.0, 6.5, 6.5], "report_same", -0.33), (6.5, [6.1, 6.0, 5.9], "report_up", 0.5)]
        for band, previous, kind, diff in cases:
            self.assertEqual(notify.report_kind(band, previous), (kind, diff), (band, previous))

    def send(self, conversation):
        with fake_fcm() as sent:
            result = notify.notify_report_ready(conversation)
        self.assertTrue(result["sent"])
        self.assertEqual(sent[0].data, {"type": "report_ready", "conversation_id": str(conversation.pk)})
        return sent[0].title, sent[0].body

    def test_report_push_depends_on_previous_results(self):
        self.report(9.0, user=User.objects.create_user("other"))  # boshqa o'quvchining natijasi hisobga olinmaydi
        self.assertEqual(self.send(self.report(6.0)), ("report_first", "6.0|0.0|Erkin suhbat"))
        self.assertEqual(self.send(self.report(6.5)), ("report_up", "6.5|0.5|Erkin suhbat"))
        self.assertEqual(self.send(self.report(6.5, Conversation.Kind.IELTS)), ("report_same", "6.5|0.2|IELTS Speaking"))
        self.assertEqual(self.send(self.report(5.0)), ("report_down", "5.0|1.3|Erkin suhbat"))

    def test_only_last_five_reports_count(self):
        for band in (4.0, 4.0, 4.0, 7.0, 7.0, 7.0, 7.0, 7.0):
            self.report(band)
        self.assertEqual(self.send(self.report(7.0))[0], "report_same")  # eski 4.0 lar o'rtachaga kirmaydi

    def test_report_without_band_uses_generic_text(self):
        Device.objects.create(user=self.user, token="en-1", lang="en")
        self.report(6.0)
        conversation = self.report(None)
        with fake_fcm() as sent:
            notify.notify_report_ready(conversation)
        self.assertEqual({(m.title, m.body) for m in sent},
                         {("Hisobot tayyor!", "«Erkin suhbat» bo‘yicha natijalaringizni ko‘ring."),
                          ("Your report is ready!", "See your results for “Free talk”.")})
        self.assertEqual(self.send(self.report(6.0))[0], "report_same")  # balsiz hisobot «oldingi natija» emas
