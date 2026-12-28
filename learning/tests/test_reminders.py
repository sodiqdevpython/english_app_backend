"""Kunlik lug'at eslatmasi: kimga ketadi, kimga ketmaydi. FCM soxta (speaking.tests.test_notify.fake_fcm)."""
from datetime import date, datetime, time, timedelta, timezone as dt_timezone

from django.test import TestCase, override_settings

from learning.models import UserProfile
from learning.services import reminders
from learning.tests.helpers import make_user
from speaking.models import Device
from speaking.tests.test_notify import fake_fcm, only
from vocab.models import DictionaryEntry, ReviewSession, Sense, UserWord

NOW = datetime(2026, 6, 10, 15, 30, tzinfo=dt_timezone.utc)  # Toshkentda 20:30, Londonda 16:30
TODAY = date(2026, 6, 10)


@override_settings(FCM_CREDENTIALS_FILE="fcm-test.json")
class VocabReminderTests(TestCase):
    def setUp(self):
        only("vocab_due", title_uz="{name}: {count}", body_uz="{word}", title_en="{name}: {count}", body_en="{word}")

    def word(self, user, text, due_at):
        sense = Sense.objects.create(entry=DictionaryEntry.objects.create(headword=text), pos="noun",
                                     word_display=text, meaning_uz_short="ma’no")
        return UserWord.objects.create(user=user, sense=sense, next_due_at=due_at)

    def learner(self, name, due=1, device=True, tz="Asia/Tashkent", **profile):
        user = make_user(name, name.title())
        UserProfile.objects.filter(user=user).update(timezone=tz, **profile)
        if device:
            Device.objects.create(user=user, token=name, lang="uz")
        for i in range(due):
            self.word(user, f"{name}{i}", NOW - timedelta(days=1))
        return user

    def session(self, user, finished_at, status=ReviewSession.Status.COMPLETED):
        return ReviewSession.objects.create(user=user, mode=ReviewSession.Mode.DAILY, status=status,
                                            finished_at=finished_at)

    def run_task(self, now=NOW):
        with fake_fcm() as sent:
            delivered = reminders.send_vocab_reminders(now)
        self.assertEqual(delivered, len(sent))
        return {m.tokens[0]: m for m in sent}

    def reminded_on(self, user):
        return UserProfile.objects.get(user=user).vocab_reminded_on

    def test_selection_rules(self):
        ready = self.learner("ready", due=3)
        self.word(ready, "tomorrow", NOW + timedelta(days=1))  # ertangi so'z sanalmaydi
        tonight = self.learner("tonight", due=0)
        self.word(tonight, "late", NOW + timedelta(hours=2))  # bugun kechroq, lekin bugungi kun ichida
        yesterday = self.learner("yesterday", vocab_reminded_on=TODAY - timedelta(days=1))
        self.session(yesterday, NOW - timedelta(days=1))  # kechagi mashq bugungi eslatmaga to'sqinlik qilmaydi
        self.session(yesterday, None, ReviewSession.Status.ACTIVE)  # boshlangan, lekin tugatilmagan mashq ham
        london = self.learner("london", tz="Europe/London", vocab_reminder_time=time(16, 0))

        self.learner("later", vocab_reminder_time=time(21, 0))  # vaqti hali kelmagan
        self.learner("london-evening", tz="Europe/London")  # Londonda hali 16:30
        self.learner("off", vocab_reminder_enabled=False)
        self.learner("no-device", device=False)
        self.learner("nothing-due", due=0)
        self.word(self.learner("future", due=0), "next", NOW + timedelta(days=1))
        self.learner("already", vocab_reminded_on=TODAY)
        self.session(self.learner("practised"), NOW - timedelta(hours=3))  # bugun mashqni tugatgan
        blocked = self.learner("blocked")
        blocked.is_active = False
        blocked.save(update_fields=["is_active"])

        sent = self.run_task()
        self.assertEqual(sorted(sent), ["london", "ready", "tonight", "yesterday"])
        self.assertEqual((sent["ready"].title, sent["ready"].data), ("Ready: 3", {"type": "vocab_due"}))
        self.assertIn(sent["ready"].body, {"ready0", "ready1", "ready2"})
        self.assertEqual((sent["tonight"].title, sent["tonight"].body), ("Tonight: 1", "late"))
        for user in (ready, tonight, yesterday, london):
            self.assertEqual(self.reminded_on(user), TODAY)
        self.assertEqual(UserProfile.objects.filter(vocab_reminded_on=TODAY).count(), 5)  # + «already»

        self.assertEqual(self.run_task(NOW + timedelta(minutes=10)), {})  # kuniga bitta
        later = self.run_task(NOW + timedelta(minutes=40))  # 21:10 — «later» ning vaqti keldi
        self.assertEqual(list(later), ["later"])
        tomorrow = self.run_task(NOW + timedelta(days=1))
        self.assertIn("ready", tomorrow)
        self.assertEqual(self.reminded_on(ready), TODAY + timedelta(days=1))

    def test_local_date_is_the_users_own(self):
        # 19:30 UTC: Toshkentda ertasi kuni 00:30 — 20:00 hali kelmagan; Londonda 20:30 — vaqti kelgan
        tashkent, london = self.learner("tashkent"), self.learner("london", tz="Europe/London")
        sent = self.run_task(NOW + timedelta(hours=4))
        self.assertEqual(list(sent), ["london"])
        self.assertEqual((self.reminded_on(london), self.reminded_on(tashkent)), (TODAY, None))

    def test_unknown_timezone_falls_back(self):
        user = self.learner("odd", tz="Mars/Base")
        self.assertEqual(list(self.run_task()), ["odd"])
        self.assertIsNotNone(self.reminded_on(user))

    def test_nothing_is_marked_when_fcm_is_unavailable(self):
        user = self.learner("ready")
        with override_settings(FCM_CREDENTIALS_FILE=""), fake_fcm() as sent:
            self.assertEqual(reminders.send_vocab_reminders(NOW), 0)
        with fake_fcm(error=RuntimeError("tarmoq yo'q")):
            self.assertEqual(reminders.send_vocab_reminders(NOW), 0)
        self.assertEqual(sent, [])
        self.assertIsNone(self.reminded_on(user))
        self.assertEqual(list(self.run_task()), ["ready"])  # FCM qaytgach yuboriladi

    def test_rejected_tokens_do_not_repeat_all_evening(self):
        user = self.learner("ready")
        with fake_fcm({"ready": (False, True)}):
            self.assertEqual(reminders.send_vocab_reminders(NOW), 0)
        self.assertEqual(self.reminded_on(user), TODAY)
        self.assertFalse(Device.objects.filter(user=user).exists())

    def test_users_are_not_loaded_one_by_one(self):
        for n in range(6):
            self.learner(f"user{n}", due=2)
        with self.assertNumQueries(3):  # mintaqalar, namuna profil, shu mintaqadagi hamma tayyor profillar
            found = reminders.due_now(NOW)
        self.assertEqual(sorted((p.user.username, p.due_count) for p, _ in found), [(f"user{n}", 2) for n in range(6)])

    def test_task_is_scheduled(self):
        from django.conf import settings

        from learning import tasks

        entry = settings.CELERY_BEAT_SCHEDULE["vocab-reminders-every-10m"]
        self.assertEqual((entry["task"], entry["schedule"]), (tasks.send_vocab_reminders.name, 600.0))
        with override_settings(FCM_CREDENTIALS_FILE=""):
            self.assertEqual(tasks.send_vocab_reminders(), 0)
