"""Foydalanuvchilar: ro'yxat (faollik bilan), yaratish, tahrirlash, parol, o'chirish."""
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.validators import UnicodeUsernameValidator
from django.db import transaction
from django.db.models import Count, Exists, F, FloatField, OuterRef, Q, Subquery, Sum, Value
from django.db.models.functions import Coalesce
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import serializers, status
from rest_framework.exceptions import PermissionDenied, ValidationError
from rest_framework.response import Response

from accounts.services.removal import delete_account
from learning.models import CEFR, INTERESTS, DailyActivity
from learning.services import stats as learner_stats
from learning.services.profile import get_profile, is_valid_timezone, local_today
from speaking.models import AISettings, Conversation, CostLog
from speaking.services.usage import used_seconds_today

from .crud import EXPORT_LIMIT, OPTIONS_LIMIT, StaffView, csv_response, label_of, paginate
from .permissions import can, require
from .services import audit, speaking, stats

User = get_user_model()
PREMIUM = "premium"  # speaking.services.live: shu guruhdagilar premium
PROFILE_FIELDS = ["level", "daily_goal_minutes", "interests", "timezone"]
ORDERING = {"name": "first_name", "username": "username", "date_joined": "date_joined",
            "last_seen": "presence__last_seen", "level": "profile__level", "minutes_7d": "seconds_7d",
            "minutes": "seconds_total", "conversations": "n_conversations", "words": "n_words", "cost": "cost",
            "speaking_today": "talk_today", "speaking_7d": "talk_7d", "speaking": "talk_total"}
RANKED = ("band", "growth")  # bular bazada ustun emas: hisobotlardan hisoblanadi
SPARK = 12  # ro'yxatdagi kichik grafikda oxirgi nechta suhbat bali


def _total(qs, column):
    """Foydalanuvchi bo'yicha yig'indi — alohida quyi so'rovda (join'lar bir-birini ko'paytirmasin)."""
    inner = qs.filter(user=OuterRef("pk")).order_by().values("user").annotate(_t=column).values("_t")
    return Coalesce(Subquery(inner, output_field=FloatField()), Value(0.0))


def users_queryset():
    week = timezone.localdate() - timedelta(days=6)
    talks, spoken = Conversation.objects, Sum("total_audio_seconds")
    return User.objects.select_related("profile", "telegram", "presence").annotate(
        seconds_7d=_total(DailyActivity.objects.filter(date__gte=week), Sum("seconds")),
        seconds_total=_total(DailyActivity.objects, Sum("seconds")),
        talk_today=_total(talks.filter(started_at__gte=stats.start_of(timezone.localdate())), spoken),
        talk_7d=_total(talks.filter(started_at__gte=stats.start_of(week)), spoken),
        talk_total=_total(talks, spoken),
        n_conversations=_total(User.conversations.rel.related_model.objects, Count("id")),
        n_words=_total(User.vocab_words.rel.related_model.objects, Count("id")),
        cost=_total(CostLog.objects.filter(kind=CostLog.Kind.LLM), Sum("cost_usd")),
        is_premium=Exists(Group.objects.filter(name=PREMIUM, user=OuterRef("pk"))),
    )


def filter_users(qs, params):
    q = (params.get("q") or "").strip()[:100]
    if q:
        qs = qs.filter(Q(username__icontains=q) | Q(first_name__icontains=q) | Q(last_name__icontains=q)
                       | Q(email__icontains=q) | Q(telegram__username__icontains=q)
                       | Q(telegram__telegram_id__icontains=q))
    if params.get("level") in CEFR.values:
        qs = qs.filter(profile__level=params["level"])
    now = timezone.now()
    segment = params.get("segment")
    if segment == "online":
        qs = qs.filter(presence__last_seen__gte=now - timedelta(minutes=stats.ONLINE_MINUTES))
    elif segment == "active7":
        qs = qs.filter(presence__last_seen__gte=now - timedelta(days=7))
    elif segment == "inactive14":
        qs = qs.filter(Q(presence__isnull=True) | Q(presence__last_seen__lt=now - timedelta(days=14)))
    elif segment == "new7":
        qs = qs.filter(date_joined__gte=now - timedelta(days=7))
    elif segment == "premium":
        qs = qs.filter(is_premium=True)
    elif segment == "staff":
        qs = qs.filter(is_staff=True)
    elif segment == "blocked":
        qs = qs.filter(is_active=False)
    elif segment == "today":
        qs = qs.filter(talk_today__gt=0)
    elif segment == "stopped":
        qs = qs.filter(pk__in=speaking.stopped_user_ids())
    elif segment in ("up", "down"):
        qs = qs.filter(pk__in=[u for u, bands in speaking.bands_by_user().items()
                               if (g := speaking.growth(bands)) and g["trend"] == segment])
    elif segment == "silent":
        qs = qs.filter(talk_total=0)
    return qs


class Ranked:
    """Hisoblangan qiymat bo'yicha tartiblangan ro'yxat (paginate va eksport uchun queryset o'rnida)."""

    def __init__(self, qs, ids):
        self.qs, self.ids = qs, ids

    def count(self):
        return len(self.ids)

    def __getitem__(self, window):
        ids = self.ids[window]
        found = {u.pk: u for u in self.qs.order_by().filter(pk__in=ids)}
        return [found[i] for i in ids if i in found]


def ordered_users(qs, params):
    raw = params.get("ordering") or "-last_seen"
    if (name := raw.lstrip("-")) in RANKED:
        def value(bands):
            if name == "band":
                return speaking.current_band(bands)
            growth = speaking.growth(bands)
            return growth["delta"] if growth else None

        values = {u: v for u, bands in speaking.bands_by_user().items() if (v := value(bands)) is not None}
        sign = -1 if raw.startswith("-") else 1
        # Bali yo'qlar har ikki tartibda ham oxirida
        return Ranked(qs, sorted(qs.order_by().values_list("pk", flat=True),
                                 key=lambda pk: (pk not in values, sign * values.get(pk, 0), -pk)))
    column = ORDERING.get(raw.lstrip("-"), "presence__last_seen")
    expr = F(column).desc(nulls_last=True) if raw.startswith("-") else F(column).asc(nulls_last=True)
    return qs.order_by(expr, "-pk")


def _related(user, name):
    try:
        return getattr(user, name)
    except User._meta.get_field(name).related_model.DoesNotExist:
        return None


def with_speaking(users):
    """Ro'yxat qatorlari: har bir o'quvchining hozirgi bali, o'sishi va oxirgi ballari bilan."""
    data = speaking.bands_by_user(user_ids=[u.pk for u in users])
    return [{**user_row(u), "band": speaking.current_band(data.get(u.pk, [])),
             "growth": speaking.growth(data.get(u.pk, [])),
             "bands": [b for _, b in data.get(u.pk, [])][-SPARK:]} for u in users]


def user_row(user):
    profile, telegram, presence = (_related(user, n) for n in ("profile", "telegram", "presence"))
    last_seen = presence.last_seen if presence else None
    return {
        "id": user.pk, "username": user.username, "first_name": user.first_name, "last_name": user.last_name,
        "email": user.email, "is_active": user.is_active, "is_staff": user.is_staff,
        "is_superuser": user.is_superuser, "is_premium": user.is_premium, "date_joined": user.date_joined,
        "last_seen": last_seen,
        "online": bool(last_seen and last_seen >= timezone.now() - timedelta(minutes=stats.ONLINE_MINUTES)),
        "level": profile.level if profile else None,
        "telegram": {"id": telegram.telegram_id, "username": telegram.username, "first_name": telegram.first_name}
        if telegram else None,
        "minutes_7d": round(user.seconds_7d / 60), "minutes": round(user.seconds_total / 60),
        "speaking_today": round(user.talk_today / 60, 1), "speaking_7d": round(user.talk_7d / 60, 1),
        "speaking": round(user.talk_total / 60, 1),
        "conversations": int(user.n_conversations), "words": int(user.n_words), "cost": round(user.cost, 4),
    }


def user_detail(pk):
    user = get_object_or_404(users_queryset(), pk=pk)
    profile = get_profile(user)
    today = local_today(user)
    cfg = AISettings.load()
    rows = DailyActivity.objects.filter(user=user, date__gt=today - timedelta(days=371))
    return {
        **user_row(user), "last_login": user.last_login, "has_password": user.has_usable_password(),
        "profile": {f: getattr(profile, f) for f in PROFILE_FIELDS},
        "streak": learner_stats.streak_days(user), "goal": learner_stats.goal(user),
        "speaking_limit": {"used_minutes": round(used_seconds_today(user) / 60, 1),
                           "limit_minutes": cfg.daily_limit_minutes},
        "totals": stats.user_totals(user), "today": today,
        "activity": [{"date": r.date, "minutes": round(r.seconds / 60, 1), "lessons": r.lessons_completed,
                      "words": r.words_reviewed,
                      **{m.removesuffix("_seconds"): round(getattr(r, m) / 60, 1) for m in stats.MODULES}}
                     for r in rows.order_by("date")],
    }


class UserSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150, validators=[UnicodeUsernameValidator()])
    first_name = serializers.CharField(max_length=150, required=False, allow_blank=True)
    last_name = serializers.CharField(max_length=150, required=False, allow_blank=True)
    email = serializers.EmailField(required=False, allow_blank=True)
    password = serializers.CharField(required=False, write_only=True, max_length=128)
    is_active = serializers.BooleanField(required=False)
    is_staff = serializers.BooleanField(required=False)
    is_superuser = serializers.BooleanField(required=False)
    is_premium = serializers.BooleanField(required=False)
    level = serializers.ChoiceField(CEFR.choices, required=False)
    daily_goal_minutes = serializers.IntegerField(min_value=1, max_value=600, required=False)
    interests = serializers.ListField(child=serializers.ChoiceField(INTERESTS), required=False)
    timezone = serializers.CharField(max_length=64, required=False)

    def validate_username(self, value):
        taken = User.objects.filter(username__iexact=value)
        if self.instance:
            taken = taken.exclude(pk=self.instance.pk)
        if taken.exists():
            raise serializers.ValidationError("Bu foydalanuvchi nomi band.")
        return value

    def validate_password(self, value):
        validate_password(value)
        return value

    def validate_timezone(self, value):
        if not is_valid_timezone(value):
            raise serializers.ValidationError("Bunday vaqt mintaqasi yo'q.")
        return value


def _guard(actor, target, data):
    """Huquqni oshirib olishning oldini oladi: xodim va admin akkauntlariga faqat superuser tegadi."""
    if actor.is_superuser:
        if target is not None and target.pk == actor.pk:
            for flag in ("is_active", "is_staff", "is_superuser"):
                if data.get(flag) is False:
                    raise ValidationError({flag: ["O'z akkauntingizdan bu huquqni olib tashlay olmaysiz."]})
        return
    if data.get("is_staff") or data.get("is_superuser"):
        raise PermissionDenied
    if target is not None and target.pk != actor.pk and (target.is_staff or target.is_superuser):
        raise PermissionDenied
    if target is not None and target.pk == actor.pk and "is_active" in data:
        raise PermissionDenied


def _apply(user, data):
    data = dict(data)
    premium = data.pop("is_premium", None)
    password = data.pop("password", None)
    profile_data = {f: data.pop(f) for f in PROFILE_FIELDS if f in data}
    for name, value in data.items():
        setattr(user, name, value)
    if password:
        user.set_password(password)
    user.save()
    if premium is not None:
        group, _ = Group.objects.get_or_create(name=PREMIUM)
        (user.groups.add if premium else user.groups.remove)(group)
    if profile_data:
        profile = get_profile(user)
        for name, value in profile_data.items():
            setattr(profile, name, value)
        profile.save(update_fields=[*profile_data, "updated_at"])


class UserListView(StaffView):
    def get(self, request):
        require(request.user, "view", User)
        params = request.query_params
        response = paginate(request, ordered_users(filter_users(users_queryset(), params), params), lambda user: user)
        response.data["results"] = with_speaking(response.data["results"])
        return response

    def post(self, request):
        require(request.user, "add", User)
        serializer = UserSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        _guard(request.user, None, data)
        user = User()
        if not data.get("password"):
            user.set_unusable_password()
        with transaction.atomic():
            _apply(user, data)
            audit.log(request.user, user, "add")
        return Response(user_detail(user.pk), status=status.HTTP_201_CREATED)


class UserExportView(StaffView):
    def get(self, request):
        require(request.user, "view", User)
        params = request.query_params
        users = list(ordered_users(filter_users(users_queryset(), params), params)[:EXPORT_LIMIT])
        headers = ["ID", "Username", "Ism", "Daraja", "Telegram", "Ro'yxatdan o'tgan", "Oxirgi faollik",
                   "Speaking bugun (daq)", "Speaking 7 kun (daq)", "Speaking jami (daq)", "Hozirgi band", "O'sish",
                   "Ilovada 7 kun (daq)", "Ilovada jami (daq)", "Suhbatlar", "So'zlar", "Xarajat ($)", "Premium", "Faol"]
        rows = []
        for u in with_speaking(users):
            telegram = u["telegram"] or {}
            rows.append([u["id"], u["username"], u["first_name"], u["level"], telegram.get("username", ""),
                         u["date_joined"], u["last_seen"], u["speaking_today"], u["speaking_7d"], u["speaking"], u["band"],
                         u["growth"]["delta"] if u["growth"] else None, u["minutes_7d"], u["minutes"],
                         u["conversations"], u["words"], u["cost"], u["is_premium"], u["is_active"]])
        return csv_response("foydalanuvchilar", headers, rows)


class UserOptionsView(StaffView):
    def get(self, request):
        require(request.user, "view", User)
        q = (request.query_params.get("q") or "").strip()[:100]
        qs = User.objects.filter(Q(username__icontains=q) | Q(first_name__icontains=q)).order_by("first_name", "username")
        return Response([{"id": u.pk, "label": label_of(u)} for u in qs[:OPTIONS_LIMIT]])


class UserSpeakingView(StaffView):
    """O'quvchining speaking hisoboti. ?days=30 | 90 | 180 | 365; 0 — hamma vaqt."""

    def get(self, request, pk):
        require(request.user, "view", User, Conversation)
        try:
            days = min(max(int(request.query_params.get("days", speaking.GROWTH_DAYS)), 0), 730)
        except ValueError:
            days = speaking.GROWTH_DAYS
        return Response(speaking.user_report(get_object_or_404(User, pk=pk), days))


class UserDetailView(StaffView):
    def get(self, request, pk):
        require(request.user, "view", User)
        return Response({**user_detail(pk), "can": {a: can(request.user, a, User) for a in ("change", "delete")}})

    def patch(self, request, pk):
        require(request.user, "change", User)
        user = get_object_or_404(User, pk=pk)
        serializer = UserSerializer(user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        _guard(request.user, user, serializer.validated_data)
        with transaction.atomic():
            _apply(user, serializer.validated_data)
            audit.log(request.user, user, "change", ", ".join(serializer.validated_data))
        return self.get(request, pk)

    def delete(self, request, pk):
        require(request.user, "delete", User)
        user = get_object_or_404(User, pk=pk)
        if user.pk == request.user.pk:
            raise ValidationError({"id": ["O'z akkauntingizni o'chira olmaysiz."]})
        _guard(request.user, user, {})
        with transaction.atomic():
            audit.log(request.user, user, "delete")
            delete_account(user)
        return Response(status=status.HTTP_204_NO_CONTENT)
