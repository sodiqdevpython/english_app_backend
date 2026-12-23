"""Xabarlar tili: server ilovaga matnni so'rov tilida qaytaradi — o'zbekcha yoki inglizcha.

Ilova har bir so'rovda `Accept-Language: en` yoki `uz` yuboradi (ilovaning o'z tili — sozlamadan). Sarlavha
yo'q bo'lsa (eski ilova) yoki boshqa til bo'lsa — o'zbekcha, avvalgidek.

Faqat INTERFEYS matnlari ikki tilda: xato xabarlari va server yasaydigan yorliqlar («ertaga», «3 ta ma’no»).
O'quv kontenti (so'z ma'nolari, tarjimalar, AI izohlari) o'zbekcha qoladi.
"""
import contextvars

UZ, EN = "uz", "en"
_current = contextvars.ContextVar("app_language", default=UZ)


def current() -> str:
    return _current.get()


def tr(uz: str, en: str) -> str:
    """Matn joriy so'rov tilida: avval o'zbekchasi, keyin inglizchasi beriladi."""
    return en if _current.get() == EN else uz


def plural(n, one: str, many: str | None = None) -> str:
    """Inglizcha ko'plik: `plural(1, "day")` -> «day», `plural(3, "day")` -> «days»."""
    return one if n == 1 else (many or one + "s")


def from_header(value) -> str:
    """`Accept-Language` dagi birinchi til: «en…» — inglizcha, qolgan hammasi (yoki yo'q bo'lsa) — o'zbekcha."""
    first = (value or "").split(",")[0].split(";")[0].strip().lower()
    return EN if first == EN or first.startswith("en-") else UZ


class use:
    """`with lang.use("en"): ...` — shu blok ichida xabarlar berilgan tilda (middleware va testlar uchun)."""

    def __init__(self, code):
        self.code = code if code in (UZ, EN) else UZ

    def __enter__(self):
        self.token = _current.set(self.code)
        return self

    def __exit__(self, *exc):
        _current.reset(self.token)


class LanguageMiddleware:
    """So'rov tilini `Accept-Language` dan oladi va javob tayyor bo'lguncha ushlab turadi."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        with use(from_header(request.headers.get("Accept-Language"))):
            return self.get_response(request)
