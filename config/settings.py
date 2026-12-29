"""Django sozlamalari. Barcha maxfiy qiymatlar faqat muhit o'zgaruvchilaridan (.env) olinadi."""
import os
import re
from datetime import timedelta
from pathlib import Path

from celery.schedules import crontab

BASE_DIR = Path(__file__).resolve().parent.parent


def _load_dotenv(path):
    """Lokal ishlash uchun oddiy .env o'quvchi (Docker'da env_file ishlatiladi)."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_dotenv(BASE_DIR / ".env")


def env(name, default=None):
    return os.environ.get(name, default)


def env_bool(name, default=False):
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def env_list(name, default=""):
    return [item.strip() for item in os.environ.get(name, default).split(",") if item.strip()]


SECRET_KEY = env("DJANGO_SECRET_KEY", "dev-insecure-key-change-me")
DEBUG = env_bool("DJANGO_DEBUG", False)
ALLOWED_HOSTS = env_list("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1")
CSRF_TRUSTED_ORIGINS = env_list("DJANGO_CSRF_TRUSTED_ORIGINS", "")

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "rest_framework_simplejwt",
    "accounts",
    "speaking",
    "learning",
    "vocab",
    "shadowing",
    "dashboard",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "speaking.lang.LanguageMiddleware",  # xabarlar tili: Accept-Language (en / uz)
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

if env("POSTGRES_DB"):
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": env("POSTGRES_DB"),
            "USER": env("POSTGRES_USER", "postgres"),
            "PASSWORD": env("POSTGRES_PASSWORD", ""),
            "HOST": env("POSTGRES_HOST", "db"),
            "PORT": env("POSTGRES_PORT", "5432"),
            "CONN_MAX_AGE": 60,
            # So'rovlar kichik: JIT kompilyatsiyasi ularning o'zidan ~0.7 s qimmatga tushadi (ayniqsa panel ro'yxatlarida)
            "OPTIONS": {"options": "-c jit=off"},
        }
    }
else:
    DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": env("SQLITE_PATH", str(BASE_DIR / "db.sqlite3"))}}

REDIS_URL = env("REDIS_URL")
if REDIS_URL:
    CACHES = {
        "default": {
            "BACKEND": "django_redis.cache.RedisCache",
            "LOCATION": REDIS_URL,
            "OPTIONS": {"CLIENT_CLASS": "django_redis.client.DefaultClient"},
        }
    }
else:
    CACHES = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator", "OPTIONS": {"min_length": 6}},
]

LANGUAGE_CODE = "uz"
TIME_ZONE = env("TIME_ZONE", "Asia/Tashkent")
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
# Boshqaruv paneli (React): `npm run build` natijasi /static/dashboard/ dan, index.html esa /dashboard/ dan beriladi
DASHBOARD_DIST = BASE_DIR / "frontend" / "dist"
STATICFILES_DIRS = [("dashboard", DASHBOARD_DIST)] if DASHBOARD_DIST.is_dir() else []
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}


def _immutable_static(path, url):
    """Nomida hash bor fayllar o'zgarmaydi: brauzer ularni qayta so'ramasin (Django'niki va Vite yig'gani)."""
    return "/static/dashboard/assets/" in url or bool(re.search(r"\.[0-9a-f]{12}\.\w+$", url))


WHITENOISE_IMMUTABLE_FILE_TEST = _immutable_static
MEDIA_URL = "/media/"
MEDIA_ROOT = Path(env("MEDIA_ROOT", str(BASE_DIR / "media")))
DATA_UPLOAD_MAX_MEMORY_SIZE = 5 * 1024 * 1024
FILE_UPLOAD_MAX_MEMORY_SIZE = 5 * 1024 * 1024
MAX_AUDIO_UPLOAD_BYTES = int(env("MAX_AUDIO_UPLOAD_BYTES", str(4 * 1024 * 1024)))

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

USE_X_FORWARDED_HOST = env_bool("USE_X_FORWARDED_HOST", False)
if env_bool("SECURE_PROXY_SSL", False):
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": ["dashboard.auth.PresenceJWTAuthentication"],
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],
    "EXCEPTION_HANDLER": "speaking.errors.api_exception_handler",
    "DEFAULT_THROTTLE_RATES": {"anon": "30/min", "user": "120/min"},
}

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(hours=int(env("JWT_ACCESS_HOURS", "12"))),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=int(env("JWT_REFRESH_DAYS", "90"))),
    "ROTATE_REFRESH_TOKENS": True,  # har yangilashda yangi refresh: ishlatib turilgan telefon tizimdan chiqmaydi
}

# --- Tashqi servislar (kalitlar faqat serverda) ---
ANTHROPIC_API_KEY = env("ANTHROPIC_API_KEY", "")
LAPTOP_STT_SECRET = env("LAPTOP_STT_SECRET", "")
TELEGRAM_BOT_TOKEN = env("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = env("TELEGRAM_CHAT_ID", "")
# Kirish kodi beradigan bot (accounts): ogohlantirish botidan (TELEGRAM_BOT_TOKEN) alohida
TELEGRAM_LOGIN_BOT_TOKEN = env("TELEGRAM_LOGIN_BOT_TOKEN", "")
TELEGRAM_BOT_USERNAME = env("TELEGRAM_BOT_USERNAME", "shokhacademy_bot")
TELEGRAM_WEBHOOK_SECRET = env("TELEGRAM_WEBHOOK_SECRET", "")
# Ochiq sahifalar (/privacy/, /delete-account/): ilova nomi va foydalanuvchilar yozadigan aloqa manzili
APP_NAME = env("APP_NAME", "ShokhAcademy")
SUPPORT_EMAIL = env("SUPPORT_EMAIL", "")
FCM_CREDENTIALS_FILE = env("FCM_CREDENTIALS_FILE", "")
LIVEKIT_URL = env("LIVEKIT_URL", "")
LIVEKIT_API_KEY = env("LIVEKIT_API_KEY", "")
LIVEKIT_API_SECRET = env("LIVEKIT_API_SECRET", "")
# B rejim agenti (live_agent konteyneri) LiveKit'ga ichki tarmoq orqali ulanadi (masalan, ws://livekit:7880)
LIVEKIT_INTERNAL_URL = env("LIVEKIT_INTERNAL_URL", "")
LIVE_MAX_CONCURRENT_CALLS = int(env("LIVE_MAX_CONCURRENT_CALLS", "3"))

# --- Telegram bot kodi orqali kirish (docs/API_auth.md) ---
TEST_LOGIN_CODE = env("TEST_LOGIN_CODE", "")  # 6 raqamli kod(lar), vergul bilan: doimiy sinov akkaunti; bo'sh — o'chirilgan
LOGIN_CODE_TTL_SECONDS = 60
LOGIN_CODE_REQUESTS_PER_MINUTE = 5   # botdan kod olish: bitta Telegram foydalanuvchisi
LOGIN_CODE_ATTEMPTS_PER_MINUTE = 5   # kod kiritish: bitta mijoz
LOGIN_FAILURES_PER_MINUTE = 60       # noto'g'ri kodlar: hamma birgalikda (IP soxtalashtirilsa ham)

# Tayyor so'zlar to'plamlari shu manzildan yangilanib turadi (serverni qayta yig'ish shart emas). Bo'sh — o'chirilgan.
VOCAB_PACKS_URL = env("VOCAB_PACKS_URL", "https://raw.githubusercontent.com/sodiqdevpython/english_app_backend/main/"
                                         "vocab/seed/packs")

# --- Celery ---
CELERY_BROKER_URL = env("CELERY_BROKER_URL", REDIS_URL or "memory://")
CELERY_RESULT_BACKEND = None
CELERY_TASK_ALWAYS_EAGER = env_bool("CELERY_TASK_ALWAYS_EAGER", not bool(REDIS_URL))
CELERY_TASK_ACKS_LATE = True
CELERY_WORKER_PREFETCH_MULTIPLIER = 1
CELERY_TIMEZONE = TIME_ZONE
CELERY_TASK_ROUTES = {
    "speaking.tasks.generate_report": {"queue": "analysis"},
}
CELERY_BEAT_SCHEDULE = {
    "check-laptop-every-15s": {"task": "speaking.tasks.check_laptop_health", "schedule": 15.0},
    "check-alerts-every-5m": {"task": "speaking.tasks.check_alerts", "schedule": 300.0},
    "close-stale-conversations-5m": {"task": "speaking.tasks.close_stale_conversations", "schedule": 300.0},
    "cleanup-audio-nightly": {"task": "speaking.tasks.cleanup_old_audio", "schedule": crontab(hour=3, minute=0)},
    "daily-cost-nightly": {"task": "speaking.tasks.compute_daily_costs", "schedule": crontab(hour=0, minute=10)},
    "sync-vocab-packs-1m": {"task": "vocab.tasks.sync_packs", "schedule": 60.0, "options": {"expires": 55}},
    "daily-cost-hourly": {"task": "speaking.tasks.compute_today_costs", "schedule": crontab(minute=5)},
    "vocab-reminders-every-10m": {"task": "learning.tasks.send_vocab_reminders", "schedule": 600.0},
}

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {"simple": {"format": "%(asctime)s %(levelname)s %(name)s: %(message)s"}},
    "handlers": {"console": {"class": "logging.StreamHandler", "formatter": "simple"}},
    "root": {"handlers": ["console"], "level": env("LOG_LEVEL", "INFO")},
    "loggers": {"httpx": {"level": "WARNING"}},
}
