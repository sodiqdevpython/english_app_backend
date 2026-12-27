from unittest import mock

import httpx
from django.test import override_settings

from accounts.models import TelegramAccount
from accounts.services import bot
from accounts.services.removal import delete_account
from dashboard.models import Message
from dashboard.services import messaging
from learning.tests.helpers import make_user

from .test_dashboard import API, Base

TOKEN = "123:SECRET"


def telegram(ok=True, **body):
    data = {"ok": True, "result": {"message_id": 77}} if ok else {"ok": False, **body}
    return mock.Mock(json=mock.Mock(return_value=data))


def update(text="Salom", sender=555, message_id=10, **message):
    return {"update_id": 1, "message": {"message_id": message_id, "chat": {"id": sender, "type": "private"},
                                        "from": {"id": sender, "is_bot": False}, "text": text, **message}}


@override_settings(TELEGRAM_LOGIN_BOT_TOKEN=TOKEN)
class MessageTests(Base):
    def setUp(self):
        super().setUp()
        TelegramAccount.objects.create(user=self.user, telegram_id=555)
        self.url = f"{API}/users/{self.user.pk}/messages/"

    def send(self, url=None, **body):
        return self.api.post(url or self.url, {"text": "Salom, {ism}!", **body}, format="json")

    def test_message_goes_to_the_bot(self):
        with mock.patch("dashboard.services.messaging.httpx.post", return_value=telegram()) as post:
            r = self.send()
        self.assertEqual((r.status_code, r.json()["status"], r.json()["sender"]), (201, "sent", "Boss"))
        self.assertEqual(post.call_args.kwargs["json"], {"chat_id": 555, "text": "Salom, Aziz!"})
        self.assertEqual(self.api.get(self.url).json()["results"][0]["text"], "Salom, Aziz!")

    def test_failures_are_explained_without_the_token(self):
        cases = [(telegram(ok=False, error_code=403, description="Forbidden: bot was blocked by the user"), "bloklagan"),
                 (telegram(ok=False, error_code=400, description="Bad Request: chat not found"), "ochmagan"),
                 (httpx.ConnectError(f"https://api.telegram.org/bot{TOKEN}/"), "bog'lanib")]
        for outcome, words in cases:
            with mock.patch("dashboard.services.messaging.httpx.post", side_effect=[outcome]):
                r = self.send().json()
            self.assertEqual(r["status"], "failed")
            self.assertIn(words, r["error"])
            self.assertNotIn(TOKEN, r["error"])
        with override_settings(TELEGRAM_LOGIN_BOT_TOKEN=""):
            self.assertIn("sozlanmagan", self.send().json()["error"])

    def test_rejected_before_sending(self):
        with mock.patch("dashboard.services.messaging.httpx.post") as post:
            self.assertEqual(self.send(channel="app").json()["code"], "bad_action")
            self.assertEqual(self.send(channel="sms").status_code, 400)
            self.assertEqual(self.send(text="  ").status_code, 400)
            self.assertEqual(self.send(text="x" * 4001).status_code, 400)
            other = make_user("yangi", "Yangi")
            self.assertEqual(self.send(f"{API}/users/{other.pk}/messages/").status_code, 400)
            TelegramAccount.objects.create(user=other, telegram_id=-1)  # sinov akkaunti
            self.assertEqual(self.send(f"{API}/users/{other.pk}/messages/").status_code, 400)
        post.assert_not_called()
        self.assertFalse(Message.objects.exists())

    def test_reply_reaches_the_panel(self):
        reply = bot.handle_update(update("Rahmat <3"))
        self.assertEqual((reply["chat_id"], reply["text"]), (555, messaging.ACK_TEXT))
        self.assertIsNone(bot.handle_update(update("Rahmat <3")))  # Telegram takror yubordi
        self.assertIsNone(bot.handle_update(update("Yana", message_id=11)))  # tasdiq har xabarga qaytmaydi
        self.assertIsNone(bot.handle_update(update("", message_id=12, voice={"file_id": "x"})))
        self.assertEqual(list(Message.objects.order_by("id").values_list("text", flat=True)),
                         ["Rahmat <3", "Yana", "[ovozli xabar]"])
        self.assertEqual(self.api.get(f"{API}/messages/unread/").json(), {"unread": 3})
        thread = self.api.get(f"{API}/messages/?unread=1").json()["results"][0]
        self.assertEqual((thread["name"], thread["unread"], thread["last"]["text"]), ("Aziz", 3, "[ovozli xabar]"))
        self.assertEqual(self.api.post(f"{self.url}read/").json(), {"read": 3})
        self.assertEqual(self.api.get(f"{API}/messages/unread/").json(), {"unread": 0})
        self.assertEqual(self.api.get(f"{API}/messages/?unread=1").json()["count"], 0)

    def test_login_and_strangers_are_unchanged(self):
        self.assertIn("<code>", bot.handle_update(update("/start"))["text"])
        self.assertEqual(bot.handle_update(update("/help"))["text"], bot.HINT_TEXT)
        self.assertEqual(bot.handle_update(update("Salom", sender=999))["text"], bot.HINT_TEXT)
        self.assertFalse(Message.objects.exists())

    def test_inbox_is_capped(self):
        for i in range(messaging.INBOX_PER_MINUTE + 5):
            bot.handle_update(update(f"x{i}", message_id=100 + i))
        self.assertEqual(Message.objects.count(), messaging.INBOX_PER_MINUTE)

    def test_broadcast(self):
        second = make_user("malika", "Malika")
        TelegramAccount.objects.create(user=second, telegram_id=556)
        third = make_user("yangi", "Yangi")
        url = f"{API}/messages/broadcast/"
        ids = [self.user.pk, second.pk, third.pk]
        self.assertEqual(self.send(url, ids=ids, preview=True).json(), {"total": 3, "reachable": 2})
        outcomes = [telegram(ok=False, error_code=429, parameters={"retry_after": 1}), telegram(), telegram()]
        with (mock.patch("dashboard.services.messaging.httpx.post", side_effect=outcomes),
              mock.patch("dashboard.services.messaging.time.sleep") as sleep):
            r = self.send(url, ids=ids)
        self.assertEqual((r.status_code, r.json()), (202, {"queued": 2, "skipped": 1}))
        sleep.assert_any_call(1)
        self.assertEqual(sorted(Message.objects.values_list("text", "status")),
                         [("Salom, Aziz!", "sent"), ("Salom, Malika!", "sent")])
        self.assertEqual(self.send(url, filter={"q": "malika"}, preview=True).json(), {"total": 1, "reachable": 1})
        self.assertEqual(self.send(url, ids=[third.pk]).status_code, 400)
        self.assertEqual(self.send(url).status_code, 400)

    def test_permissions_and_account_removal(self):
        _, client = self.as_staff("view_user", "view_message")
        self.assertEqual(client.get(self.url).status_code, 200)
        self.assertEqual(client.post(self.url, {"text": "x"}, format="json").status_code, 403)
        self.assertEqual(client.post(f"{API}/messages/broadcast/", {"text": "x", "ids": [1]}, format="json").status_code,
                         403)
        bot.handle_update(update())
        delete_account(self.user)
        self.assertFalse(Message.objects.exists())
