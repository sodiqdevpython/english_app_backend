from datetime import timedelta

from django.contrib.admin.models import LogEntry
from django.test import override_settings
from django.utils import timezone
from rest_framework.test import APIClient

from speaking.models import Conversation, Device, NotificationTemplate, Report
from speaking.tests.test_notify import fake_fcm, only
from vocab.models import DictionaryEntry, GenerationJob, Sense, UserWord

from .test_dashboard import API, Base

PREVIEW, TEST = f"{API}/notifications/preview/", f"{API}/notifications/test/"


@override_settings(FCM_CREDENTIALS_FILE="")
class NotificationTests(Base):
    def setUp(self):
        super().setUp()
        only("vocab_due", title_uz="{name}: {count} ta so‘z", body_uz="«{word}»", title_en="{name}: {count} words",
             body_en="“{word}”")

    def due_word(self, text="apple"):
        entry = DictionaryEntry.objects.create(headword=text)
        sense = Sense.objects.create(entry=entry, pos="noun", word_display=text, meaning_uz_short="olma")
        return UserWord.objects.create(user=self.user, sense=sense, next_due_at=timezone.now() - timedelta(hours=1))

    def preview(self, kind, client=None, **params):
        return (client or self.api).get(PREVIEW, {"user_id": self.user.pk, "kind": kind, **params})

    def test_preview_uses_the_users_real_words(self):
        self.due_word()
        Device.objects.create(user=self.user, token="t1", lang="uz")
        Device.objects.create(user=self.user, token="t2", lang="uz")
        Device.objects.create(user=self.user, token="t3", lang="en")
        d = self.preview("vocab_due").json()
        self.assertEqual(d["uz"], {"title": "Aziz: 1 ta so‘z", "body": "«apple»"})
        self.assertEqual(d["en"], {"title": "Aziz: 1 words", "body": "“apple”"})
        self.assertEqual((d["sample"], d["data"], d["devices"]), (False, {"type": "vocab_due"},
                                                                {"count": 3, "langs": ["en", "uz"]}))
        self.assertEqual((d["user"], d["kind"], d["fcm_configured"]),
                         ({"id": self.user.pk, "label": "Aziz (@aziz)"}, "vocab_due", False))
        self.assertEqual(d["template_id"], NotificationTemplate.objects.get(kind="vocab_due").pk)

    def test_preview_falls_back_to_sample_values(self):
        d = self.preview("vocab_due").json()
        self.assertEqual((d["uz"], d["sample"], d["devices"]),
                         ({"title": "Aziz: 7 ta so‘z", "body": "«resilient»"}, True, {"count": 0, "langs": []}))
        only("word_ready", title_uz="«{word}» tayyor!", title_en="“{word}” is ready!")
        d = self.preview("word_ready").json()
        self.assertEqual((d["uz"]["title"], d["sample"], d["data"]),
                         ("«serendipity» tayyor!", True, {"type": "word_ready", "word": "serendipity"}))
        only("report_down", body_uz="{band}|{diff}|{title}", body_en="{band}|{diff}|{title}")
        d = self.preview("report_down").json()
        self.assertEqual((d["uz"]["body"], d["en"]["body"], d["sample"], d["data"]),
                         ("6.5|0.5|Erkin suhbat", "6.5|0.5|Free talk", True, {"type": "report_ready"}))

    def test_preview_of_real_word_and_report(self):
        entry = DictionaryEntry.objects.create(headword="pear")
        GenerationJob.objects.create(user=self.user, query="pear", status=GenerationJob.Status.SUCCEEDED,
                                     result_entry=entry)
        only("word_ready", title_en="“{word}” is ready!")
        d = self.preview("word_ready").json()
        self.assertEqual((d["en"]["title"], d["sample"], d["data"]),
                         ("“pear” is ready!", False, {"type": "word_ready", "entry_id": str(entry.pk), "word": "pear"}))
        conversation = Conversation.objects.create(user=self.user, kind="ielts", status="ready")
        Report.objects.create(conversation=conversation, overall_band=7.0)
        only("report_first", body_en="{band}|{diff}|{title}")
        d = self.preview("report_first").json()
        self.assertEqual((d["en"]["body"], d["sample"], d["data"]),
                         ("7.0|0.0|IELTS Speaking", False,
                          {"type": "report_ready", "conversation_id": str(conversation.pk)}))

    def test_validation_and_access(self):
        for params in ({}, {"user_id": self.user.pk}, {"user_id": self.user.pk, "kind": "nope"},
                       {"user_id": "abc", "kind": "vocab_due"}):
            self.assertEqual(self.api.get(PREVIEW, params).status_code, 400, params)
            self.assertEqual(self.api.post(TEST, params, format="json").status_code, 400, params)
        missing = {"user_id": 999999, "kind": "vocab_due"}
        self.assertEqual((self.api.get(PREVIEW, missing).status_code, self.api.post(TEST, missing, format="json").status_code),
                         (404, 404))
        long_title = {"user_id": self.user.pk, "kind": "vocab_due", "title": "x" * 121}
        self.assertEqual(self.api.post(TEST, long_title, format="json").status_code, 400)
        self.assertEqual(self.api.post(TEST, {**long_title, "title": 5}, format="json").status_code, 400)

        learner = APIClient()
        learner.force_authenticate(self.user)
        body = {"user_id": self.user.pk, "kind": "vocab_due"}
        for client, code in ((learner, 403), (APIClient(), 401)):
            self.assertEqual(client.get(PREVIEW, body).status_code, code)
            self.assertEqual(client.post(TEST, body, format="json").status_code, code)
        # ko'ra oladigan, lekin yubora olmaydigan xodim
        _, viewer = self.as_staff("view_user", "view_notificationtemplate")
        Device.objects.create(user=self.user, token="t1")
        with fake_fcm() as sent:
            self.assertEqual(self.preview("vocab_due", viewer).status_code, 200)
            self.assertEqual(viewer.post(TEST, body, format="json").status_code, 403)
        self.assertEqual(sent, [])
        self.assertFalse(viewer.get(f"{API}/me/").json()["can"]["notify"])
        self.assertTrue(self.api.get(f"{API}/me/").json()["can"]["notify"])

    def test_send_edited_text(self):
        self.due_word()
        Device.objects.create(user=self.user, token="uz-1", lang="uz")
        Device.objects.create(user=self.user, token="en-1", lang="en")
        with fake_fcm() as sent:
            r = self.api.post(TEST, {"user_id": self.user.pk, "kind": "vocab_due", "title": " Sinov ",
                                     "body": "Bu sinov xabari"}, format="json")
        self.assertEqual((r.status_code, r.json()), (200, {"sent": 2, "failed": 0, "devices": 2, "reason": ""}))
        self.assertEqual({(m.title, m.body) for m in sent}, {("Sinov", "Bu sinov xabari")})
        self.assertEqual({m.data["type"] for m in sent}, {"vocab_due"})
        log = LogEntry.objects.get(object_id=str(self.user.pk), user=self.admin)
        self.assertIn("2/2", log.change_message)

    def test_send_without_text_uses_each_devices_language(self):
        self.due_word()
        Device.objects.create(user=self.user, token="uz-1", lang="uz")
        Device.objects.create(user=self.user, token="en-1", lang="en")
        with fake_fcm() as sent:
            r = self.api.post(TEST, {"user_id": self.user.pk, "kind": "vocab_due"}, format="json")
        self.assertEqual(r.json()["sent"], 2)
        self.assertEqual({m.tokens[0]: (m.title, m.body) for m in sent},
                         {"uz-1": ("Aziz: 1 ta so‘z", "«apple»"), "en-1": ("Aziz: 1 words", "“apple”")})

    def test_send_reports_why_nothing_was_sent(self):
        body = {"user_id": self.user.pk, "kind": "report_up"}
        self.assertEqual(self.api.post(TEST, body, format="json").json(),
                         {"sent": 0, "failed": 0, "devices": 0, "reason": "no_devices"})
        Device.objects.create(user=self.user, token="t1")
        with self.settings(FCM_CREDENTIALS_FILE=""):
            self.assertEqual(self.api.post(TEST, body, format="json").json(),
                             {"sent": 0, "failed": 0, "devices": 1, "reason": "fcm_not_configured"})
        with fake_fcm({"t1": (False, True)}):
            self.assertEqual(self.api.post(TEST, body, format="json").json()["reason"], "send_failed")
        self.assertIn("no_devices", LogEntry.objects.filter(object_id=str(self.user.pk)).order_by("pk").first().change_message)

    def test_templates_are_editable_in_the_panel(self):
        url = f"{API}/resources/notification-templates/"
        meta = self.api.get(f"{url}meta/").json()
        self.assertEqual([f["name"] for f in meta["form"]],
                         ["kind", "title_uz", "body_uz", "title_en", "body_en", "is_active"])
        r = self.api.post(url, {"kind": "vocab_due", "title_uz": "Yangi", "body_uz": "{count} ta", "title_en": "New",
                                "body_en": "{count} due"}, format="json")
        self.assertEqual(r.status_code, 201)
        pk = r.json()["id"]
        self.assertEqual(self.api.patch(f"{url}{pk}/", {"is_active": False}, format="json").status_code, 200)
        self.assertFalse(NotificationTemplate.objects.get(pk=pk).is_active)
        self.assertEqual(self.api.post(url, {"kind": "nope", "title_uz": "a", "body_uz": "b", "title_en": "c",
                                             "body_en": "d"}, format="json").status_code, 400)
        devices = self.api.get(f"{API}/resources/devices/meta/").json()
        self.assertIn("lang", [c["name"] for c in devices["columns"]])
