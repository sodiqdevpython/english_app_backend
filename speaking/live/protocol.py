"""Ilova <-> agent o'rtasidagi xabarlar (LiveKit data packet, reliable, topic "lingvo", UTF-8 JSON).

Bu modul Django va livekit'ga bog'liq emas: token yaratishda ham, agentda ham, testlarda ham ishlatiladi.

agent -> ilova:
  {"type": "state", "state": "connecting|listening|thinking|speaking"}
  {"type": "transcript", "role": "user"|"ai", "turn": <order>, "text": "...", "final": true}
  {"type": "limit", "remaining_seconds": N}
  {"type": "ended", "reason": "daily_limit|idle|error|client"}
  {"type": "saved"}
ilova -> agent:
  {"type": "end"}
"""
import json

AGENT_NAME = "lingvo-tutor"
TOPIC = "lingvo"

STATES = ("connecting", "listening", "thinking", "speaking")
END_REASONS = ("daily_limit", "idle", "error", "client")

# livekit-agents AgentState -> ilovaga yuboriladigan holat
_AGENT_STATE_MAP = {
    "initializing": "connecting",
    "idle": "listening",
    "listening": "listening",
    "thinking": "thinking",
    "speaking": "speaking",
}


def _dump(payload: dict) -> bytes:
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def state(value: str) -> bytes:
    if value not in STATES:
        raise ValueError(f"unknown state: {value}")
    return _dump({"type": "state", "state": value})


def map_agent_state(agent_state: str) -> str | None:
    return _AGENT_STATE_MAP.get(agent_state)


def transcript(role: str, turn: int, text: str, final: bool = True) -> bytes:
    if role not in ("user", "ai"):
        raise ValueError(f"unknown role: {role}")
    return _dump({"type": "transcript", "role": role, "turn": int(turn), "text": text, "final": bool(final)})


def limit(remaining_seconds: float) -> bytes:
    return _dump({"type": "limit", "remaining_seconds": max(0, int(round(remaining_seconds)))})


def ended(reason: str) -> bytes:
    if reason not in END_REASONS:
        raise ValueError(f"unknown end reason: {reason}")
    return _dump({"type": "ended", "reason": reason})


def saved() -> bytes:
    return _dump({"type": "saved"})


def end() -> bytes:
    return _dump({"type": "end"})


def decode(data: bytes | str) -> dict | None:
    """Kelgan xabarni o'qiydi. Noto'g'ri JSON yoki "type"siz xabar -> None."""
    try:
        if isinstance(data, (bytes, bytearray, memoryview)):
            data = bytes(data).decode("utf-8")
        payload = json.loads(data)
    except (UnicodeDecodeError, ValueError):
        return None
    if not isinstance(payload, dict) or not isinstance(payload.get("type"), str):
        return None
    return payload


def is_end_request(data: bytes | str) -> bool:
    payload = decode(data)
    return bool(payload and payload["type"] == "end")
