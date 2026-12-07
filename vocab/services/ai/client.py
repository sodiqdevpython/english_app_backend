"""Claude chaqiruvlari (lug'at uchun): JSON-schema javob yoki oddiy matn, xarajat jurnali bilan."""
import json
import logging
import time
from dataclasses import dataclass, field

import anthropic

from speaking.models import AISettings
from speaking.services import costs
from speaking.services.llm.claude import _text_of, get_client

logger = logging.getLogger(__name__)


class AIError(Exception):
    """AI javob bera olmadi (tarmoq, rad etish, kesilgan yoki yaroqsiz javob)."""

    def __init__(self, message="", code="ai_failed"):
        super().__init__(message or code)
        self.code = code


@dataclass
class AIResult:
    data: object
    model: str
    purpose: str
    usage: object = None
    latency_ms: int = 0
    extra: dict = field(default_factory=dict)


def log_result(result: AIResult, user=None):
    costs.log_llm(model=result.model, purpose=result.purpose, usage=result.usage, latency_ms=result.latency_ms,
                  user=user)


def call(*, purpose: str, system: list | str, prompt: str, schema: dict | None = None, max_tokens: int = 6000,
         timeout: float = 90.0, effort: str = "medium", user=None, max_retries: int = 1,
         defer_log: bool = False) -> AIResult:
    """Bitta so'rov. schema berilsa — JSON (dict) qaytaradi, aks holda matn."""
    model = AISettings.load().chat_model
    if isinstance(system, str):
        system = [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}]
    output_config = {"effort": effort}
    if schema is not None:
        output_config["format"] = {"type": "json_schema", "schema": schema}
    started = time.monotonic()
    try:
        response = get_client().with_options(max_retries=max_retries, timeout=timeout).messages.create(
            model=model,
            max_tokens=max_tokens,
            system=system,
            messages=[{"role": "user", "content": prompt}],
            output_config=output_config,
        )
    except anthropic.APIError as exc:
        latency = int((time.monotonic() - started) * 1000)
        logger.warning("Claude (%s) xatosi: %s", purpose, exc)
        costs.log_llm(model=model, purpose=purpose, latency_ms=latency, success=False, error=str(exc), user=user)
        code = "ai_timeout" if isinstance(exc, anthropic.APITimeoutError) else "ai_unavailable"
        raise AIError(str(exc), code) from exc
    except Exception as exc:  # kalit yo'q (TypeError), tarmoq va boshqa kutilmagan xatolar -> 503, 500 emas
        latency = int((time.monotonic() - started) * 1000)
        logger.exception("Claude (%s) kutilmagan xato", purpose)
        costs.log_llm(model=model, purpose=purpose, latency_ms=latency, success=False, error=str(exc), user=user)
        raise AIError(f"{exc.__class__.__name__}: {exc}", "ai_unavailable") from exc
    result = AIResult(data=None, model=model, purpose=purpose, usage=response.usage,
                      latency_ms=int((time.monotonic() - started) * 1000))
    if not defer_log:
        log_result(result, user)
    if response.stop_reason == "refusal":
        raise AIError("Claude so'rovni rad etdi", "ai_refused")
    if response.stop_reason == "max_tokens":
        raise AIError("Claude javobi max_tokens'da kesildi", "ai_truncated")
    text = _text_of(response)
    if schema is None:
        result.data = text
        return result
    try:
        result.data = json.loads(text)
    except (json.JSONDecodeError, TypeError) as exc:
        raise AIError("Claude JSON qaytarmadi", "ai_bad_output") from exc
    return result
