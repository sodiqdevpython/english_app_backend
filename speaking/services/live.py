"""B rejim (jonli qo'ng'iroq) uchun LiveKit xonasiga qisqa muddatli ruxsat (token)."""
from datetime import timedelta

from django.conf import settings

from speaking import errors

TOKEN_TTL = timedelta(minutes=15)


def is_configured():
    return bool(settings.LIVEKIT_URL and settings.LIVEKIT_API_KEY and settings.LIVEKIT_API_SECRET)


def create_token(user, conversation):
    if not is_configured():
        raise errors.LiveUnavailable()
    from livekit import api

    room = f"conv-{conversation.pk}"
    token = (
        api.AccessToken(settings.LIVEKIT_API_KEY, settings.LIVEKIT_API_SECRET)
        .with_identity(f"user-{user.pk}")
        .with_name(user.get_username())
        .with_ttl(TOKEN_TTL)
        .with_grants(api.VideoGrants(room_join=True, room=room, can_publish=True, can_subscribe=True))
        .to_jwt()
    )
    return {"url": settings.LIVEKIT_URL, "token": token, "room": room}
