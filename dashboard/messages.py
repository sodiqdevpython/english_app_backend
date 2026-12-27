"""Yozishmalar API'si: o'quvchi bilan suhbat, kelgan javoblar, ommaviy xabar."""
from django.contrib.auth import get_user_model
from django.db.models import Count, Max, Q
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response

from . import errors
from .crud import StaffView, paginate
from .models import Message
from .permissions import require
from .services import messaging
from .services.speaking import person
from .tasks import deliver_messages
from .users import filter_users, users_queryset

User = get_user_model()
HISTORY, BULK_LIMIT, BATCH = 200, 5000, 200


def message_data(m):
    sender = m.sender
    return {"id": m.pk, "direction": m.direction, "channel": m.channel, "text": m.text, "status": m.status,
            "status_label": m.get_status_display(), "error": m.error, "at": m.created_at,
            "sender": (sender.first_name or sender.username) if sender else None}


def read_message(request):
    """So'rovdagi {text, channel} ni tekshiradi."""
    channel = request.data.get("channel", Message.Channel.BOT)
    if channel == Message.Channel.APP:
        raise errors.BadAction("Ilova orqali xabar hali ishga tushmagan. Hozircha Telegram bot orqali yuboring.")
    if channel != Message.Channel.BOT:
        raise ValidationError({"channel": ["Noma'lum kanal."]})
    text = request.data.get("text")
    text = text.strip() if isinstance(text, str) else ""
    if not text:
        raise ValidationError({"text": ["Xabar matnini yozing."]})
    if len(text) > messaging.MAX_TEXT:
        raise ValidationError({"text": [f"Xabar {messaging.MAX_TEXT} belgidan oshmasin."]})
    return text, channel


class ThreadListView(StaffView):
    """Yozishmalar: oxirgi xabari yangi turgani yuqorida. ?unread=1 — faqat o'qilmaganlar, ?q= — ism bo'yicha."""

    def get(self, request):
        require(request.user, "view", Message)
        unread = Q(messages__direction=Message.Direction.IN, messages__read_at__isnull=True)
        users = User.objects.annotate(last_id=Max("messages__id"), unread=Count("messages", filter=unread)).filter(
            last_id__isnull=False)
        q = (request.query_params.get("q") or "").strip()[:100]
        if q:
            users = users.filter(Q(username__icontains=q) | Q(first_name__icontains=q))
        if request.query_params.get("unread") == "1":
            users = users.filter(unread__gt=0)
        response = paginate(request, users.order_by("-last_id"), lambda u: u)
        rows = response.data["results"]
        last = Message.objects.select_related("sender").in_bulk([u.last_id for u in rows])
        response.data["results"] = [{**person(u.pk, u.username, u.first_name), "unread": u.unread,
                                     "last": message_data(last[u.last_id])} for u in rows if u.last_id in last]
        return response


class UnreadView(StaffView):
    def get(self, request):
        require(request.user, "view", Message)
        return Response({"unread": messaging.unread().count()})


class UserMessagesView(StaffView):
    def get(self, request, pk):
        require(request.user, "view", User, Message)
        user = get_object_or_404(User, pk=pk)
        items = list(user.messages.select_related("sender").order_by("-id")[:HISTORY])
        return Response({"user": person(user.pk, user.username, user.first_name),
                         "bot": messaging.telegram_id_of(user) is not None,
                         "unread": messaging.unread().filter(user=user).count(),
                         "results": [message_data(m) for m in reversed(items)]})

    def post(self, request, pk):
        require(request.user, "view", User)
        require(request.user, "add", Message)
        user = get_object_or_404(User, pk=pk)
        text, channel = read_message(request)
        if messaging.telegram_id_of(user) is None:
            raise errors.BadAction("Bu foydalanuvchiga Telegram ulanmagan, bot unga yoza olmaydi.")
        message = messaging.deliver(messaging.create(user, text, request.user, channel))
        return Response(message_data(message), status=status.HTTP_201_CREATED)


class UserMessagesReadView(StaffView):
    def post(self, request, pk):
        require(request.user, "view", Message)
        return Response({"read": messaging.unread().filter(user=pk).update(read_at=timezone.now())})


class BroadcastView(StaffView):
    """Ommaviy xabar: {"text", "ids": [...]} yoki {"text", "filter": {foydalanuvchilar ro'yxati filtri}}.

    `"preview": true` — hech narsa yubormaydi, faqat nechta odamga borishini aytadi.
    """

    def post(self, request):
        require(request.user, "view", User)
        require(request.user, "add", Message)
        ids, params = request.data.get("ids"), request.data.get("filter")
        if isinstance(ids, list) and ids and all(isinstance(i, int) for i in ids):
            users = User.objects.filter(pk__in=ids)
        elif isinstance(params, dict):
            users = User.objects.filter(
                pk__in=filter_users(users_queryset(), {k: str(v) for k, v in params.items() if v}).values("pk"))
        else:
            raise ValidationError({"ids": ["Kimga yuborishni tanlang."]})
        total = users.count()
        reachable = users.filter(telegram__telegram_id__gt=0, is_active=True).order_by("pk")
        count = reachable.count()
        if request.data.get("preview") is True:
            return Response({"total": total, "reachable": count})
        text, channel = read_message(request)
        if count > BULK_LIMIT:
            raise errors.BadAction(f"Bir martada ko'pi bilan {BULK_LIMIT} kishiga yuborish mumkin.")
        if not count:
            raise errors.BadAction("Tanlanganlarning hech biriga Telegram ulanmagan.")
        messages = Message.objects.bulk_create([
            Message(user=u, sender=request.user, channel=channel, direction=Message.Direction.OUT,
                    text=messaging.personalize(text, u)) for u in reachable.iterator(chunk_size=1000)], batch_size=500)
        queue = [m.pk for m in messages]
        for i in range(0, len(queue), BATCH):  # uzun ro'yxat bitta vazifada worker'ni band qilib qo'ymasin
            deliver_messages.delay(queue[i:i + BATCH])
        return Response({"queued": count, "skipped": total - count}, status=status.HTTP_202_ACCEPTED)
