"""Hisobni o'chirish va ochiq sahifalar (Google Play talablari)."""
from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.test import TestCase, override_settings
from rest_framework.test import APIClient

from accounts.models import TelegramAccount
from learning.models import UserProfile
from speaking.models import Conversation, CostLog, Turn

User = get_user_model()
URL = "/api/v1/auth/account/"


class DeleteAccountTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="aziza", first_name="Aziza")
        self.api = APIClient()
        self.api.force_authenticate(self.user)

    def test_needs_a_signed_in_user(self):
        self.assertEqual(APIClient().delete(URL).status_code, 401)
        self.assertTrue(User.objects.filter(pk=self.user.pk).exists())

    def test_deletes_the_user_and_everything_of_theirs(self):
        other = User.objects.create_user(username="bobur")
        TelegramAccount.objects.create(user=self.user, telegram_id=1001)
        UserProfile.objects.get_or_create(user=self.user)
        mine = Conversation.objects.create(user=self.user)
        turn = Turn.objects.create(conversation=mine, order=1, role="user", text="hello")
        turn.audio.save("a.m4a", ContentFile(b"voice"))
        stored = turn.audio.name
        storage = turn.audio.storage
        theirs = Conversation.objects.create(user=other)
        cost = CostLog.objects.create(user=self.user, conversation=mine)

        self.assertEqual(self.api.delete(URL).status_code, 204)

        self.assertFalse(User.objects.filter(pk=self.user.pk).exists())
        self.assertFalse(TelegramAccount.objects.filter(telegram_id=1001).exists())
        self.assertFalse(UserProfile.objects.filter(user_id=self.user.pk).exists())
        self.assertFalse(Conversation.objects.filter(pk=mine.pk).exists())
        self.assertFalse(storage.exists(stored))  # ovoz fayli ham
        # boshqalarniki joyida; xarajat yozuvi egasiz qoladi
        self.assertTrue(Conversation.objects.filter(pk=theirs.pk).exists())
        cost.refresh_from_db()
        self.assertEqual((cost.user_id, cost.conversation_id), (None, None))

    def test_the_same_telegram_can_sign_up_again(self):
        TelegramAccount.objects.create(user=self.user, telegram_id=1001)
        self.api.delete(URL)
        again = User.objects.create_user(username="aziza")  # username ham bo'shaydi
        TelegramAccount.objects.create(user=again, telegram_id=1001)

    def test_an_administrator_is_not_deleted_from_the_app(self):
        self.user.is_staff = True
        self.user.save()
        resp = self.api.delete(URL, HTTP_ACCEPT_LANGUAGE="en")
        self.assertEqual(resp.status_code, 403)
        self.assertEqual(resp.json()["code"], "staff_account")
        self.assertIn("administrator", resp.json()["detail"])
        self.assertTrue(User.objects.filter(pk=self.user.pk).exists())


@override_settings(APP_NAME="ShokhAcademy", SUPPORT_EMAIL="help@example.com", TELEGRAM_BOT_USERNAME="some_bot")
class PublicPagesTests(TestCase):
    def test_privacy_policy_is_open_to_everyone(self):
        resp = self.client.get("/privacy/")
        self.assertEqual(resp.status_code, 200)
        page = resp.content.decode()
        for part in ("ShokhAcademy — Privacy Policy", "Maxfiylik siyosati", "help@example.com", "@some_bot",
                     "Profile → Delete account", 'href="/delete-account/"'):
            self.assertIn(part, page)

    def test_how_to_delete_an_account(self):
        resp = self.client.get("/delete-account/")
        self.assertEqual(resp.status_code, 200)
        page = resp.content.decode()
        for part in ("Delete your ShokhAcademy account", "Hisobni o‘chirish", "help@example.com", "within 30 days"):
            self.assertIn(part, page)

    @override_settings(SUPPORT_EMAIL="")
    def test_pages_work_without_a_contact_address(self):
        for path in ("/privacy/", "/delete-account/"):
            resp = self.client.get(path)
            self.assertEqual(resp.status_code, 200)
            self.assertNotIn("mailto:", resp.content.decode())
