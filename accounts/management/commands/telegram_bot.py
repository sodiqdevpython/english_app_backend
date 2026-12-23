"""Kirish kodi beradigan Telegram botni boshqarish: webhook o'rnatish / ko'rish / olib tashlash va lokal polling.

    python manage.py telegram_bot setup --url https://example.com
    python manage.py telegram_bot info | remove | poll

Token manzil (URL) ichida bo'lgani uchun URL va httpx xato matnlari hech qachon chiqarilmaydi.
"""
import time

import httpx
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from accounts.services import bot

WEBHOOK_PATH = "/api/v1/auth/telegram/webhook/"
POLL_SECONDS = 25


class Command(BaseCommand):
    help = "Telegram bot: setup --url https://… | info | remove | poll (poll — faqat lokal ishlab chiqish uchun)"

    def add_arguments(self, parser):
        sub = parser.add_subparsers(dest="action", required=True)
        setup = sub.add_parser("setup", help="Webhook o'rnatish (setWebhook)")
        setup.add_argument("--url", required=True, help="Serverning ochiq manzili, masalan https://example.com")
        sub.add_parser("info", help="Webhook holati (getWebhookInfo)")
        sub.add_parser("remove", help="Webhook'ni olib tashlash (deleteWebhook)")
        sub.add_parser("poll", help="Faqat lokal: getUpdates bilan ishlash. Webhook o'rnatilgan bo'lsa ishlamaydi.")

    def handle(self, *args, **options):
        if not settings.TELEGRAM_LOGIN_BOT_TOKEN:
            raise CommandError("TELEGRAM_LOGIN_BOT_TOKEN sozlanmagan (.env).")
        getattr(self, options["action"])(options)

    def call(self, method, http_timeout=15, **params):
        try:
            resp = httpx.post(f"https://api.telegram.org/bot{settings.TELEGRAM_LOGIN_BOT_TOKEN}/{method}",
                              json=params, timeout=http_timeout)
            data = resp.json()
        except (httpx.HTTPError, ValueError) as exc:
            # `from None` va faqat xato turi: xato matnida tokenli URL bo'lishi mumkin
            raise CommandError(f"Telegram bilan bog'lanib bo'lmadi: {method} ({type(exc).__name__})") from None
        if not data.get("ok"):
            raise CommandError(f"Telegram xatosi ({method}): {data.get('description', 'noma’lum')}")
        return data.get("result")

    def setup(self, options):
        base = options["url"].rstrip("/")
        if not base.startswith("https://"):
            raise CommandError("--url https:// bilan boshlanishi kerak (Telegram talabi).")
        if not settings.TELEGRAM_WEBHOOK_SECRET:
            raise CommandError("TELEGRAM_WEBHOOK_SECRET sozlanmagan (.env): webhook usiz so'rovlarni rad etadi.")
        url = base + WEBHOOK_PATH
        self.call("setWebhook", url=url, secret_token=settings.TELEGRAM_WEBHOOK_SECRET,
                  allowed_updates=["message"], drop_pending_updates=True)
        self.stdout.write(self.style.SUCCESS(
            f"Webhook o'rnatildi: {url}\nBot: https://t.me/{settings.TELEGRAM_BOT_USERNAME}"))

    def info(self, options):
        result = self.call("getWebhookInfo")
        self.stdout.write(f"URL: {result.get('url') or '(o‘rnatilmagan)'}")
        self.stdout.write(f"Kutayotgan xabarlar: {result.get('pending_update_count', 0)}")
        self.stdout.write(f"Oxirgi xato: {result.get('last_error_message') or 'yo‘q'}")

    def remove(self, options):
        self.call("deleteWebhook")
        self.stdout.write(self.style.SUCCESS("Webhook olib tashlandi."))

    def poll(self, options):
        if self.call("getWebhookInfo").get("url"):
            raise CommandError("Webhook o'rnatilgan — poll u bilan birga ishlamaydi. Avval: telegram_bot remove "
                               "(diqqat: shu bot serverda ishlayotgan bo'lsa, u to'xtaydi).")
        self.stdout.write("Polling boshlandi (faqat lokal ishlab chiqish uchun). To'xtatish: Ctrl+C")
        offset = 0
        try:
            while True:
                try:
                    updates = self.call("getUpdates", http_timeout=POLL_SECONDS + 10, timeout=POLL_SECONDS,
                                        offset=offset, allowed_updates=["message"])
                    for update in updates:
                        offset = update["update_id"] + 1
                        reply = bot.handle_update(update)
                        if reply:
                            self.call("sendMessage", **reply)
                except CommandError as exc:  # tarmoq uzildi — birozdan keyin davom etamiz
                    self.stderr.write(str(exc))
                    time.sleep(3)
        except KeyboardInterrupt:
            self.stdout.write("To'xtatildi.")
