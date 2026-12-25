"""Ochiq sahifalar: maxfiylik siyosati va hisobni o'chirish yo'riqnomasi (Google Play ikkalasining manzilini so'raydi)."""
from django.conf import settings
from django.shortcuts import render


def _context() -> dict:
    return {
        "app_name": settings.APP_NAME,
        "support_email": settings.SUPPORT_EMAIL,
        "bot": settings.TELEGRAM_BOT_USERNAME,
    }


def privacy(request):
    return render(request, "accounts/privacy.html", _context())


def delete_account(request):
    return render(request, "accounts/delete_account.html", _context())
