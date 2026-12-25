"""Telegram bot kodi orqali kirish: webhook, verify, check, register, link va cheklovlar."""
import re
from datetime import timedelta
from io import StringIO
from unittest import mock

import httpx
from django.contrib import admin
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.core.management import call_command
from django.core.management.base import CommandError
from django.db import IntegrityError
from django.test import SimpleTestCase, TestCase, override_settings
from django.utils import timezone
from rest_framework.test import APIClient

from accounts import errors
from accounts.models import LoginCode, TelegramAccount
from accounts.services import codes, limits, names, signup
from learning.models import UserProfile
from speaking import lang

User = get_user_model()
AUTH = "/api/v1/auth/"
TG = AUTH + "telegram/"
SECRET = "webhook-secret"
TEST_CODE = "424242"


@override_settings(TELEGRAM_WEBHOOK_SECRET=SECRET, TEST_LOGIN_CODE=TEST_CODE, TELEGRAM_LOGIN_BOT_TOKEN="1:fake")
class TelegramCase(TestCase):
    def setUp(self):
        cache.clear()
        self.api = APIClient()

    def webhook(self, text="/start", telegram_id=1001, chat="private", secret=SECRET, is_bot=False, **sender):
        body = {"update_id": 1, "message": {
            "message_id": 1, "text": text, "chat": {"id": telegram_id, "type": chat},
            "from": {"id": telegram_id, "is_bot": is_bot, "first_name": "Ali", **sender}}}
        headers = {"HTTP_X_TELEGRAM_BOT_API_SECRET_TOKEN": secret} if secret is not None else {}
        return self.api.post(TG + "webhook/", body, format="json", **headers)

    def code_for(self, telegram_id=1001, **sender):
        resp = self.webhook(telegram_id=telegram_id, **sender)
        return re.search(r"<code>(\d{6})</code>", resp.json()["text"]).group(1)

    def post(self, path, body, **headers):
        return self.api.post(TG + path, body, format="json", **headers)

    def verify(self, code, **headers):
        return self.post("verify/", {"code": code}, **headers)

    def token(self, telegram_id=1001, **sender):
        cache.clear()
        return self.verify(self.code_for(telegram_id, **sender)).json()["register_token"]

    def assertInvalidCode(self, resp):
        self.assertEqual((resp.status_code, resp.json()["code"]), (400, "invalid_code"), resp.content)

    def assertTokensWork(self, body, username):
        client = APIClient()
        client.credentials(HTTP_AUTHORIZATION=f"Bearer {body['access']}")
        me = client.get("/api/v1/me")
        self.assertEqual(me.status_code, 200)
        self.assertEqual(me.json()["username"], username)
        self.assertTrue(me.json()["telegram_linked"])
        return me.json()


class WebhookTests(TelegramCase):
    def test_rejects_wrong_or_missing_secret(self):
        for secret in ("nope", "", None, "é"):
            self.assertEqual(self.webhook(secret=secret).status_code, 403, secret)
        with override_settings(TELEGRAM_WEBHOOK_SECRET=""):
            self.assertEqual(self.webhook(secret="").status_code, 403)
        self.assertFalse(LoginCode.objects.exists())

    def test_start_returns_and_stores_a_code(self):
        resp = self.webhook(username="ali_dev")
        body = resp.json()
        self.assertEqual(resp.status_code, 200)
        self.assertEqual((body["method"], body["chat_id"], body["parse_mode"]), ("sendMessage", 1001, "HTML"))
        self.assertNotIn("reply_markup", body)
        self.assertIn("60 soniya", body["text"])
        self.assertIn("60 seconds", body["text"])
        row = LoginCode.objects.get()
        self.assertIn(f"<code>{row.code}</code>", body["text"])
        self.assertRegex(row.code, r"^\d{6}$")
        self.assertEqual((row.telegram_id, row.username, row.first_name), (1001, "ali_dev", "Ali"))
        self.assertEqual(row.expires_at - row.created_at, timedelta(seconds=60))

    def test_second_start_replaces_the_first_code(self):
        first, second = self.code_for(), self.code_for()
        self.assertEqual(LoginCode.objects.count(), 1)
        self.assertInvalidCode(self.verify(first))
        self.assertEqual(self.verify(second).json()["status"], "register")

    def test_other_text_gets_a_hint(self):
        for text in ("salom", "/help", ""):
            body = self.webhook(text=text).json()
            self.assertIn("/start", body["text"])
            self.assertNotIn("<code>", body["text"])
        self.assertFalse(LoginCode.objects.exists())

    def test_ignores_groups_bots_and_odd_updates(self):
        for resp in (self.webhook(chat="group"), self.webhook(chat="channel"), self.webhook(is_bot=True)):
            self.assertEqual((resp.status_code, resp.content), (200, b""))
        for body in ({}, [], {"message": None}, {"message": "x"}, {"edited_message": {}}):
            resp = self.api.post(TG + "webhook/", body, format="json", HTTP_X_TELEGRAM_BOT_API_SECRET_TOKEN=SECRET)
            self.assertEqual(resp.status_code, 200, body)
        resp = self.api.post(TG + "webhook/", "{oops", content_type="application/json",
                             HTTP_X_TELEGRAM_BOT_API_SECRET_TOKEN=SECRET)
        self.assertEqual(resp.status_code, 200)
        self.assertFalse(LoginCode.objects.exists())

    def test_handler_failure_still_answers_200(self):
        with mock.patch("accounts.services.bot.codes.issue_code", side_effect=RuntimeError("x")):
            with self.assertLogs("accounts.views", "ERROR"):
                self.assertEqual(self.webhook().status_code, 200)

    def test_five_codes_per_minute_per_user(self):
        for _ in range(5):
            last = self.code_for()
        body = self.webhook().json()
        self.assertNotIn("<code>", body["text"])
        self.assertIn("Too many requests", body["text"])
        self.assertEqual(LoginCode.objects.get().code, last)  # oxirgi kod ishlashda davom etadi
        self.code_for(telegram_id=2002)  # boshqa odamga ta'sir qilmaydi

    def test_generator_never_gives_the_test_code_or_a_used_one(self):
        LoginCode.objects.create(telegram_id=5, code="555555", expires_at=timezone.now() + timedelta(seconds=30))
        values = [int(TEST_CODE) - 100_000, 455_555, 23_456]
        with mock.patch("accounts.services.codes.secrets.randbelow", side_effect=values):
            self.assertEqual(self.code_for(), "123456")


class VerifyTests(TelegramCase):
    def test_new_user_gets_register_token_and_suggestions(self):
        body = self.verify(self.code_for(username="ali_dev", first_name="🔥 Ali77 Valiyev")).json()
        self.assertEqual(set(body), {"status", "register_token", "first_name", "username"})
        self.assertEqual((body["status"], body["first_name"], body["username"]), ("register", "Ali", "ali_dev"))
        self.assertFalse(User.objects.exists())

    def test_taken_username_gets_a_variant(self):
        User.objects.create_user("ALI_dev")
        User.objects.create_user("ali_dev2")
        self.assertEqual(self.verify(self.code_for(username="ali_dev")).json()["username"], "ali_dev3")

    def test_missing_username(self):
        self.assertEqual(self.verify(self.code_for(first_name="Og‘abek")).json()["username"], "ogabek")
        body = self.verify(self.code_for(first_name="Алишер")).json()
        self.assertRegex(body["username"], r"^user\d{6}$")
        self.assertEqual(body["first_name"], "Алишер")
        self.assertEqual(self.verify(self.code_for(first_name="77")).json()["first_name"], "")

    def test_registered_user_logs_in(self):
        user = User.objects.create_user("malika")
        TelegramAccount.objects.create(user=user, telegram_id=1001)
        body = self.verify(self.code_for()).json()
        self.assertEqual(set(body), {"status", "access", "refresh"})
        self.assertEqual(body["status"], "ok")
        self.assertTokensWork(body, "malika")

    def test_disabled_user_gets_no_tokens(self):
        user = User.objects.create_user("malika", is_active=False)
        TelegramAccount.objects.create(user=user, telegram_id=1001)
        self.assertEqual(self.verify(self.code_for()).status_code, 403)

    def test_code_is_single_use_and_spaces_are_ignored(self):
        code = self.code_for()
        self.assertEqual(self.verify(f" {code[:3]} {code[3:]} ").status_code, 200)
        self.assertInvalidCode(self.verify(code))

    def test_code_expires_after_a_minute(self):
        code, start = self.code_for(), timezone.now()
        with mock.patch("django.utils.timezone.now", return_value=start + timedelta(seconds=61)):
            self.assertInvalidCode(self.verify(code))
            self.code_for(telegram_id=2002)  # muddati o'tgan qatorlar tozalanadi
        self.assertEqual(list(LoginCode.objects.values_list("telegram_id", flat=True)), [2002])
        code, start = self.code_for(), timezone.now()
        with mock.patch("django.utils.timezone.now", return_value=start + timedelta(seconds=55)):
            self.assertEqual(self.verify(code).status_code, 200)

    def test_malformed_codes(self):
        for code in ("12345", "1234567", "abcdef", "١٢٣٤٥٦", None, ["1"]):
            cache.clear()
            self.assertInvalidCode(self.verify(code))
        cache.clear()
        self.assertInvalidCode(self.post("verify/", []))

    def test_messages_follow_the_language(self):
        self.assertEqual(self.verify("111111").json()["detail"],
                         "Kod noto'g'ri yoki muddati o'tgan. Botdan yangi kod oling.")
        self.assertEqual(self.verify("111111", HTTP_ACCEPT_LANGUAGE="en").json()["detail"],
                         "The code is wrong or has expired. Get a new one from the bot.")

    def test_stale_authorization_header_does_not_block_login(self):
        self.assertEqual(self.verify(self.code_for(), HTTP_AUTHORIZATION="Bearer old").status_code, 200)

    def test_five_attempts_per_minute(self):
        for _ in range(5):
            self.assertInvalidCode(self.verify("111111"))
        resp = self.verify(self.code_for())
        self.assertEqual((resp.status_code, resp.json()["code"]), (429, "throttled"))
        self.assertEqual(self.verify(TEST_CODE).status_code, 429)
        self.assertEqual(self.verify("111111", REMOTE_ADDR="10.0.0.9").status_code, 400)  # boshqa mijoz
        self.assertEqual(self.post("check/", {}).json()["code"], "register_expired")  # alohida hisoblagich

    def test_global_failure_cap(self):
        for n in range(61):  # har safar boshqa «mijoz» (soxta X-Forwarded-For)
            self.assertInvalidCode(self.verify("111111", HTTP_X_FORWARDED_FOR=f"10.1.0.{n}"))
        code = self.code_for()
        for value in (code, TEST_CODE):
            resp = self.verify(value, HTTP_X_FORWARDED_FOR="10.2.0.1")
            self.assertEqual((resp.status_code, resp.json()["code"]), (429, "throttled"))
        self.api.force_authenticate(User.objects.create_user("old"))
        self.assertEqual(self.post("link/", {"code": code}).status_code, 429)
        self.api.force_authenticate(None)
        cache.delete(limits.FAILURES_KEY)  # daqiqa o'tdi
        self.assertEqual(self.verify(code, HTTP_X_FORWARDED_FOR="10.2.0.1").status_code, 200)

    def test_failure_window_is_not_extended(self):
        with mock.patch("accounts.services.limits.cache") as fake:
            fake.incr.side_effect = [1, ValueError]
            self.assertEqual((limits.bump("k"), limits.bump("k")), (1, 1))
            fake.add.assert_called_with("k", 0, 60)


class TestCodeTests(TelegramCase):
    def test_logs_in_the_tester_repeatedly(self):
        for _ in range(2):
            body = self.verify(TEST_CODE).json()
            self.assertEqual(body["status"], "ok")
            self.assertEqual(self.assertTokensWork(body, "tester")["first_name"], "Tester")
        self.assertEqual(TelegramAccount.objects.get().telegram_id, -1)

    def test_tester_name_taken(self):
        User.objects.create_user("tester")
        self.assertTokensWork(self.verify(TEST_CODE).json(), "tester2")

    def test_several_codes(self):
        with override_settings(TEST_LOGIN_CODE=f"4242, 135790,{TEST_CODE}"):
            self.assertTokensWork(self.verify("135790").json(), "tester")
            self.assertTokensWork(self.verify(TEST_CODE).json(), "tester")
            self.assertInvalidCode(self.verify("4242"))
        self.assertEqual(User.objects.count(), 1)

    def test_switched_off(self):
        for value in ("", "4242"):
            with override_settings(TEST_LOGIN_CODE=value):
                self.assertInvalidCode(self.verify(TEST_CODE))
        self.assertFalse(User.objects.exists())


class RegisterTests(TelegramCase):
    def body(self, token, **extra):
        return {"register_token": token, "first_name": "Aziz", "username": "aziz_01", **extra}

    def test_check(self):
        User.objects.create_user("Band")
        token = self.token()
        resp = self.post("check/", self.body(token))
        self.assertEqual((resp.status_code, resp.json()), (200, {"ok": True}))
        for name in ("Oʻgʻiloy", "G'ani", "Sa’dulla", "Маъмур", " Li ", "A" * 30):
            self.assertEqual(self.post("check/", self.body(token, first_name=name)).status_code, 200, name)
        for name in ("Ali7", "Ali Vali", "Ali!", "'Ali", "Ali'", "A", "", None, "A" * 31):
            resp = self.post("check/", self.body(token, first_name=name))
            self.assertEqual((resp.status_code, list(resp.json()["fields"])), (400, ["first_name"]), name)
        cache.clear()
        for username in ("@aziz", "A_1", "a" * 30):
            self.assertEqual(self.post("check/", self.body(token, username=username)).status_code, 200, username)
        for username in ("ab", "1aziz", "_aziz", "aziz-1", "азиз", "a" * 31, "aziz\n1", "", None, "bAnd", "@band"):
            resp = self.post("check/", self.body(token, username=username))
            self.assertEqual((resp.status_code, list(resp.json()["fields"])), (400, ["username"]), username)
        self.assertEqual(resp.json()["fields"]["username"], ["Bu foydalanuvchi nomi band."])
        self.assertEqual(User.objects.count(), 1)

    def test_check_messages_in_english(self):
        body = self.post("check/", self.body(self.token(), first_name="Ali7", username="1"),
                         HTTP_ACCEPT_LANGUAGE="en").json()
        self.assertEqual(body["code"], "validation_error")
        self.assertEqual(body["fields"]["first_name"], ["A name can contain letters only."])
        self.assertIn("Latin letters", body["fields"]["username"][0])

    def test_register_creates_everything(self):
        token = self.token(username="aziz_tg")
        resp = self.post("register/", self.body(token, username="@aziz_01", level="B2", daily_goal_minutes=45,
                                                interests=["IT", "Kino", "IT"], timezone="Europe/London"))
        self.assertEqual(resp.status_code, 201)
        self.assertEqual(set(resp.json()), {"access", "refresh"})
        me = self.assertTokensWork(resp.json(), "aziz_01")
        self.assertEqual((me["first_name"], me["level"], me["timezone"]), ("Aziz", "B2", "Europe/London"))
        self.assertEqual((me["settings"]["daily_goal_minutes"], me["settings"]["interests"]), (45, ["IT", "Kino"]))
        self.assertIsNone(me["level_locked_until"])
        user = User.objects.get()
        self.assertFalse(user.has_usable_password())
        self.assertEqual((user.telegram.telegram_id, user.telegram.username), (1001, "aziz_tg"))
        self.assertEqual(self.verify(self.code_for()).json()["status"], "ok")

    def test_profile_fields_are_optional_and_validated(self):
        token = self.token()
        for field, value in (("level", "Z9"), ("daily_goal_minutes", 4), ("daily_goal_minutes", 121),
                             ("interests", ["Chess"]), ("timezone", "Mars/Base")):
            resp = self.post("register/", self.body(token, **{field: value}))
            self.assertEqual((resp.status_code, list(resp.json()["fields"])), (400, [field]))
        self.assertFalse(User.objects.exists())
        self.assertEqual(self.post("register/", self.body(token)).status_code, 201)
        profile = UserProfile.objects.get()
        self.assertEqual((profile.level, profile.daily_goal_minutes), ("A2", 20))

    def test_retry_returns_the_same_account(self):
        token = self.token()
        for _ in range(2):
            resp = self.post("register/", self.body(token))
            self.assertEqual(resp.status_code, 201)
            self.assertTokensWork(resp.json(), "aziz_01")
        self.assertEqual(User.objects.count(), 1)

    def test_username_race_is_a_validation_error(self):
        token = self.token()
        with mock.patch("accounts.services.signup._create_user", side_effect=IntegrityError):
            resp = self.post("register/", self.body(token))
        self.assertEqual((resp.status_code, resp.json()["fields"]), (400, {"username": ["Bu foydalanuvchi nomi band."]}))

    def test_double_tap_race_returns_the_winner(self):
        user = User.objects.create_user("winner")
        TelegramAccount.objects.create(user=user, telegram_id=7)
        got = signup.register({"id": 7, "username": "", "first_name": ""}, {"username": "loser", "first_name": "Ali"})
        self.assertEqual(got, user)
        self.assertFalse(User.objects.filter(username="loser").exists())

    def test_bad_or_expired_token(self):
        token = self.token()
        for path in ("check/", "register/"):
            for bad in ("garbage", "", None, 5, token + "x"):
                resp = self.post(path, self.body(bad))
                self.assertEqual((resp.status_code, resp.json()["code"]), (400, "register_expired"), bad)
            with mock.patch("django.core.signing.time.time", return_value=timezone.now().timestamp() + 31 * 60):
                resp = self.post(path, self.body(token), HTTP_ACCEPT_LANGUAGE="en")
            self.assertEqual(resp.json(), {"code": "register_expired",
                                           "detail": "Sign-up timed out. Get a new code from the bot."})


class LinkTests(TelegramCase):
    def setUp(self):
        super().setUp()
        self.user = User.objects.create_user("eski", password="secret123")
        self.api.force_authenticate(self.user)

    def link(self, code):
        return self.post("link/", {"code": code})

    def test_success(self):
        self.assertFalse(self.api.get("/api/v1/me").json()["telegram_linked"])
        resp = self.link(self.code_for())
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(resp.json()["telegram_linked"])
        self.assertEqual(resp.json(), self.api.get("/api/v1/me").json())
        self.api.force_authenticate(None)
        self.assertTokensWork(self.verify(self.code_for()).json(), "eski")

    def test_requires_login(self):
        self.api.force_authenticate(None)
        self.assertEqual(self.link("111111").status_code, 401)

    def test_taken_and_already_linked(self):
        TelegramAccount.objects.create(user=User.objects.create_user("boshqa"), telegram_id=1001)
        resp = self.link(self.code_for())
        self.assertEqual((resp.status_code, resp.json()["code"]), (409, "telegram_taken"))
        self.assertEqual(self.link(self.code_for(2002)).status_code, 200)
        resp = self.link(self.code_for(3003))
        self.assertEqual((resp.status_code, resp.json()["code"]), (409, "already_linked"))

    def test_wrong_and_test_code(self):
        self.assertInvalidCode(self.link("111111"))
        self.assertInvalidCode(self.link(TEST_CODE))
        self.assertFalse(TelegramAccount.objects.exists())

    def test_throttled_per_user(self):
        for _ in range(5):
            self.link("111111")
        self.assertEqual(self.link("111111").status_code, 429)
        self.api.force_authenticate(User.objects.create_user("ikkinchi"))
        self.assertInvalidCode(self.link("111111"))


class OldLoginTests(TelegramCase):
    def test_password_login_and_rotating_refresh(self):
        User.objects.create_user("eski", password="secret123")
        tokens = self.api.post(AUTH + "token/", {"username": "eski", "password": "secret123"}, format="json").json()
        self.assertEqual(set(tokens), {"access", "refresh"})
        later = timezone.now() + timedelta(days=1)
        with mock.patch("rest_framework_simplejwt.tokens.aware_utcnow", return_value=later):
            fresh = self.api.post(AUTH + "token/refresh/", {"refresh": tokens["refresh"]}, format="json").json()
        self.assertEqual(set(fresh), {"access", "refresh"})
        self.assertNotEqual(fresh["refresh"], tokens["refresh"])


class SmallTests(SimpleTestCase):
    def test_errors_in_both_languages(self):
        for cls in (errors.InvalidCode, errors.RegisterExpired, errors.TelegramTaken, errors.AlreadyLinked):
            self.assertEqual(str(cls().detail), cls.message)
            with lang.use("en"):
                self.assertEqual(str(cls().detail), cls.message_en)

    def test_login_codes_are_not_in_admin(self):
        self.assertTrue(admin.site.is_registered(TelegramAccount))
        self.assertFalse(admin.site.is_registered(LoginCode))

    def test_long_telegram_names_are_cut(self):
        self.assertEqual(names.suggest_first_name("A" * 60), "A" * 30)
        self.assertEqual(names.suggest_first_name("'' O'"), "")

    @override_settings(TEST_LOGIN_CODE="")
    def test_empty_test_code_never_matches(self):
        self.assertFalse(codes.is_test_code(""))


@override_settings(TELEGRAM_LOGIN_BOT_TOKEN="1:SECRETTOKEN", TELEGRAM_WEBHOOK_SECRET=SECRET)
class CommandTests(TestCase):
    """Buyruq — Telegram'ga haqiqiy so'rovsiz (httpx.post almashtirilgan)."""

    def setUp(self):
        cache.clear()

    def run_command(self, *args, results=None, **post):
        out, err = StringIO(), StringIO()
        if results is not None:
            post["side_effect"] = [r if isinstance(r, BaseException) else mock.Mock(json=lambda r=r: r) for r in results]
        with mock.patch("accounts.management.commands.telegram_bot.httpx.post", **post) as sent:
            call_command("telegram_bot", *args, stdout=out, stderr=err)
        self.assertNotIn("SECRETTOKEN", out.getvalue() + err.getvalue())
        return out.getvalue(), sent

    def test_setup(self):
        out, sent = self.run_command("setup", "--url", "https://example.com/", results=[{"ok": True, "result": True}])
        self.assertEqual(sent.call_args.kwargs["json"], {
            "url": "https://example.com/api/v1/auth/telegram/webhook/", "secret_token": SECRET,
            "allowed_updates": ["message"], "drop_pending_updates": True})
        self.assertNotIn(SECRET, out)
        with self.assertRaises(CommandError):
            self.run_command("setup", "--url", "http://example.com", results=[])

    def test_info_and_remove(self):
        out, _ = self.run_command("info", results=[{"ok": True, "result": {
            "url": "https://example.com/x", "pending_update_count": 3, "last_error_message": "Boom"}}])
        for part in ("https://example.com/x", "3", "Boom"):
            self.assertIn(part, out)
        _, sent = self.run_command("remove", results=[{"ok": True, "result": True}])
        self.assertTrue(sent.call_args.args[0].endswith("/deleteWebhook"))

    def test_errors_do_not_leak_the_token(self):
        with self.assertRaises(CommandError) as ctx:
            self.run_command("info", side_effect=httpx.ConnectError("https://api.telegram.org/bot1:SECRETTOKEN/x"))
        self.assertNotIn("SECRETTOKEN", str(ctx.exception))
        self.assertTrue(ctx.exception.__suppress_context__)

    def test_poll(self):
        with self.assertRaises(CommandError):
            self.run_command("poll", results=[{"ok": True, "result": {"url": "https://example.com"}}])
        update = {"update_id": 9, "message": {"text": "/start", "chat": {"id": 5, "type": "private"},
                                              "from": {"id": 5, "is_bot": False, "first_name": "Ali"}}}
        _, sent = self.run_command("poll", results=[
            {"ok": True, "result": {"url": ""}}, {"ok": True, "result": [update]}, {"ok": True, "result": {}},
            KeyboardInterrupt()])
        reply, after = sent.call_args_list[2], sent.call_args_list[3]
        self.assertIn(LoginCode.objects.get().code, reply.kwargs["json"]["text"])
        self.assertEqual(after.kwargs["json"]["offset"], 10)
