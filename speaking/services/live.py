"""B rejim (jonli qo'ng'iroq): ruxsatlar, limit va LiveKit xonasiga qisqa muddatli token.

Token ichida agent dispatch bor: o'quvchi xonaga kirganda LiveKit "lingvo-tutor" agentini o'sha xonaga chaqiradi
(metadata: {"conversation_id": N}). Agentning o'zi `speaking/live/` da.
"""
import json
from datetime import timedelta

from django.conf import settings

from speaking import errors
from speaking.live.protocol import AGENT_NAME
from speaking.services.usage import used_seconds_today

TOKEN_TTL = timedelta(minutes=15)
PREMIUM_GROUP = "premium"


def is_configured():
    return bool(settings.LIVEKIT_URL and settings.LIVEKIT_API_KEY and settings.LIVEKIT_API_SECRET)


def is_premium(user) -> bool:
    return bool(user.is_staff or user.groups.filter(name=PREMIUM_GROUP).exists())


def ensure_allowed(user, cfg):
    """503 — sozlanmagan yoki o'chirilgan; 403 — foydalanuvchiga ruxsat yo'q."""
    if not is_configured() or not cfg.live_enabled:
        raise errors.LiveUnavailable()
    if cfg.live_premium_only and not is_premium(user):
        raise errors.LiveNotAllowed()


def daily_remaining_seconds(user, cfg) -> float:
    return max(0.0, cfg.daily_limit_minutes * 60 - used_seconds_today(user))


def remaining_seconds(user, cfg, conversation=None) -> int:
    """Shu qo'ng'iroqda qolgan vaqt: kunlik limit va bitta qo'ng'iroq chegarasining kichigi."""
    remaining = daily_remaining_seconds(user, cfg)
    if conversation is not None:
        remaining = min(remaining, cfg.live_max_call_minutes * 60 - conversation.live_seconds)
    return int(max(0.0, remaining))


def room_name(conversation) -> str:
    return f"conv-{conversation.pk}"


def create_token(user, conversation, max_seconds: int):
    if not is_configured():
        raise errors.LiveUnavailable()
    from livekit import api

    room = room_name(conversation)
    dispatch = api.RoomAgentDispatch(
        agent_name=AGENT_NAME, metadata=json.dumps({"conversation_id": conversation.pk})
    )
    token = (
        api.AccessToken(settings.LIVEKIT_API_KEY, settings.LIVEKIT_API_SECRET)
        .with_identity(f"user-{user.pk}")
        .with_name(user.get_username())
        .with_ttl(TOKEN_TTL)
        .with_grants(api.VideoGrants(room_join=True, room=room, can_publish=True, can_subscribe=True,
                                     can_publish_data=True))
        .with_room_config(api.RoomConfiguration(agents=[dispatch]))
        .to_jwt()
    )
    return {
        "url": settings.LIVEKIT_URL,
        "token": token,
        "room": room,
        "agent_name": AGENT_NAME,
        "max_seconds": max_seconds,
    }
