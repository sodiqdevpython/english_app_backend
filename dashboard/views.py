"""Panelning maxsus sahifalari: kirish, bosh sahifa, faollik lentasi, suhbat, xarajatlar, qidiruv."""
from pathlib import Path

from django.conf import settings
from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.models import update_last_login
from django.db.models import Q, Sum
from django.http import FileResponse, Http404, HttpResponse
from django.shortcuts import get_object_or_404
from django.utils.dateparse import parse_datetime
from django.views.decorators.http import require_safe
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import SimpleRateThrottle
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from learning.models import CEFR, INTERESTS, Course, DailyActivity, Lesson
from shadowing.models import ShadowingVideo
from speaking.models import Conversation, CostLog, NotificationTemplate, Turn
from vocab.models import DictionaryEntry

from . import errors
from .crud import StaffView, label_of
from .models import Message
from .permissions import can, require
from .services import dictionary, feed, speaking, stats

User = get_user_model()
SPA_INDEX = Path(settings.DASHBOARD_DIST) / "index.html"


@require_safe
def spa(request, path=""):
    """React ilova: hamma /dashboard/... manzillari bitta index.html (sahifani brauzerdagi router tanlaydi)."""
    if not SPA_INDEX.is_file():
        return HttpResponse("Panel hali yig'ilmagan: cd frontend && npm ci && npm run build", status=503,
                            content_type="text/plain; charset=utf-8")
    response = HttpResponse(SPA_INDEX.read_bytes(), content_type="text/html; charset=utf-8")
    response["Cache-Control"] = "no-cache"  # yangi versiya chiqqach eski index.html qolib ketmasin
    response["X-Robots-Tag"] = "noindex"
    return response


class LoginThrottle(SimpleRateThrottle):
    scope = "dashboard_login"
    rate = "10/min"

    def get_cache_key(self, request, view):
        return self.cache_format % {"scope": self.scope, "ident": self.get_ident(request)}


def me(user):
    return {"id": user.pk, "username": user.username, "name": user.first_name or user.username,
            "is_superuser": user.is_superuser,
            "can": {"users": can(user, "view", User), "add_users": can(user, "add", User),
                    "activity": can(user, "view", DailyActivity), "costs": can(user, "view", CostLog),
                    "speaking": can(user, "view", User) and can(user, "view", Conversation),
                    "dictionary": can(user, "view", DictionaryEntry),
                    "messages": can(user, "view", Message), "send": can(user, "add", Message),
                    "notify": can(user, "view", User) and can(user, "change", NotificationTemplate)},
            "options": {"levels": CEFR.values, "interests": INTERESTS}}


class LoginView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]
    throttle_classes = [LoginThrottle]

    def post(self, request):
        username, password = request.data.get("username"), request.data.get("password")
        if not isinstance(username, str) or not isinstance(password, str):
            raise errors.LoginFailed
        user = authenticate(request, username=username.strip(), password=password)
        if user is None:
            raise errors.LoginFailed
        if not user.is_staff:
            raise errors.NotStaff
        update_last_login(None, user)
        refresh = RefreshToken.for_user(user)
        return Response({"access": str(refresh.access_token), "refresh": str(refresh), "user": me(user)})


class MeView(StaffView):
    def get(self, request):
        return Response(me(request.user))


def _days(request, default=30):
    try:
        return min(max(int(request.query_params.get("days", default)), 7), 365)
    except ValueError:
        return default


class OverviewView(StaffView):
    def get(self, request):
        require(request.user, "view", User, DailyActivity, Conversation)
        data = stats.overview(_days(request))
        if not can(request.user, "view", CostLog):
            data["kpi"].pop("cost")
        return Response(data)


class SpeakingView(StaffView):
    """Speaking tahlili: ball taqsimoti, vaqtlar, mavzular, xatolar, mashqning natijaga ta'siri."""

    def get(self, request):
        require(request.user, "view", User, Conversation)
        return Response(speaking.analysis(_days(request)))


class LeadersView(StaffView):
    """Kim qancha gapirdi. ?range=today | yesterday | week | month"""

    def get(self, request):
        require(request.user, "view", User, Conversation)
        name = request.query_params.get("range", "today")
        if name not in speaking.RANGES:
            raise ValidationError({"range": ["Noma'lum davr."]})
        return Response(speaking.leaders(name))


class DictionaryProgressView(StaffView):
    """3000 ta eng zarur so'zdan nechtasi lug'atga tushgani; panel buni har necha soniyada so'rab turadi."""

    def get(self, request):
        require(request.user, "view", DictionaryEntry)
        return Response(dictionary.progress())


class CostsView(StaffView):
    def get(self, request):
        require(request.user, "view", CostLog)
        return Response(stats.costs(_days(request)))


class ActivityView(StaffView):
    """Faollik lentasi. ?kinds=speaking,task &user=<id> &before=<ISO vaqt> (keyingi sahifa)."""

    def get(self, request):
        require(request.user, "view", User, DailyActivity)
        params = request.query_params
        kinds = [k for k in params.get("kinds", "").split(",") if k]
        if any(k not in feed.SOURCES for k in kinds):
            raise ValidationError({"kinds": ["Noma'lum tur."]})
        times = {}
        for name in ("before", "since"):
            if params.get(name):
                try:
                    times[name] = parse_datetime(params[name])
                except ValueError:
                    times[name] = None
                if times[name] is None or times[name].tzinfo is None:
                    raise ValidationError({name: ["ISO formatdagi vaqt kerak (mintaqasi bilan)."]})
        user_id = params.get("user") or None
        if user_id and not user_id.isdigit():
            raise ValidationError({"user": ["Noto'g'ri qiymat."]})
        # Xodim ko'rishga ruxsati bo'lmagan bo'limlar lentada ham chiqmaydi
        allowed = [k for k in (kinds or feed.SOURCES) if can(request.user, "view", feed.SOURCES[k].model)]
        limit = 30
        items = feed.feed(kinds=allowed, user_id=user_id, limit=limit + 1, **times) if allowed else []
        more = len(items) > limit
        items = items[:limit]
        return Response({"results": items, "next": items[-1]["at"] if more else None,
                         "kinds": [{"value": k, "label": s.label} for k, s in feed.SOURCES.items()]})


class ConversationView(StaffView):
    def get(self, request, pk):
        require(request.user, "view", Conversation)
        c = get_object_or_404(Conversation.objects.select_related("user", "topic", "practice_topic", "report"), pk=pk)
        report = c.report if hasattr(c, "report") else None
        logs = CostLog.objects.filter(conversation=c, kind=CostLog.Kind.LLM)
        earlier = [(at, band) for at, band in speaking.bands_by_user(days=0, user_ids=[c.user_id])[c.user_id]
                   if at < c.started_at]
        return Response({
            "id": c.pk, "user": {"id": c.user_id, "label": label_of(c.user)}, "title": c.title_uz, "kind": c.kind,
            "kind_label": c.get_kind_display(), "mode": c.mode, "status": c.status,
            "status_label": c.get_status_display(), "started_at": c.started_at, "ended_at": c.ended_at,
            "audio_seconds": round(c.total_audio_seconds or 0, 1), "error_message": c.error_message,
            "focus_notes": c.focus_notes, "hints": c.hints,
            "cost_usd": float(logs.aggregate(s=Sum("cost_usd"))["s"] or 0),
            "turns": [{"id": t.pk, "order": t.order, "role": t.role, "part": t.part, "text": t.text,
                       "verbatim": t.verbatim_text, "has_audio": bool(t.audio), "audio_seconds": t.audio_seconds,
                       "words": len(speaking.words_of(t.verbatim_text or t.text)), "ai_ms": t.ai_ms, "at": t.created_at}
                      for t in c.turns.order_by("order")],
            "report": {"overall_band": report.overall_band, "estimated_level": report.estimated_level,
                       "model": report.model, "created_at": report.created_at, "content": report.content}
            if report else None,
            # O'quvchining shu suhbatgacha bo'lgan oxirgi natijalari bilan solishtirish uchun
            "usual_band": speaking.current_band(earlier),
            "can": {a: can(request.user, a, Conversation) for a in ("change", "delete")},
        })


class TurnAudioView(StaffView):
    """O'quvchi ovozi: faqat xodimlar uchun, JWT bilan (frontend blob qilib oladi)."""

    def get(self, request, pk):
        require(request.user, "view", Conversation)
        turn = get_object_or_404(Turn, pk=pk)
        if not turn.audio:
            raise Http404
        try:
            return FileResponse(turn.audio.open("rb"))
        except FileNotFoundError:
            raise Http404 from None


class SearchView(StaffView):
    """Yuqoridagi umumiy qidiruv."""

    SOURCES = [
        ("Foydalanuvchilar", User, ["username", "first_name", "telegram__username"], "/users/{}"),
        ("Kurslar", Course, ["title"], "/r/courses/{}"),
        ("Darslar", Lesson, ["title"], "/r/lessons/{}"),
        ("Lug'at", DictionaryEntry, ["headword", "senses__meaning_uz_short"], "/r/entries/{}"),
        ("Shadowing", ShadowingVideo, ["title", "youtube_id"], "/r/videos/{}"),
    ]

    def get(self, request):
        q = (request.query_params.get("q") or "").strip()[:100]
        groups = []
        for label, model, fields, url in self.SOURCES if len(q) >= 2 else []:
            if not can(request.user, "view", model):
                continue
            condition = Q()
            for name in fields:
                condition |= Q(**{f"{name}__icontains": q})
            found = model.objects.filter(pk__in=model.objects.filter(condition).order_by().values("pk"))[:5]
            if items := [{"id": obj.pk, "label": label_of(obj), "url": url.format(obj.pk)} for obj in found]:
                groups.append({"label": label, "items": items})
        return Response(groups)
