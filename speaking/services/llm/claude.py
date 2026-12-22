"""Claude (Anthropic) bilan aloqa: suhbat javoblari va hisobot tahlili.

Provayder almashtiriladigan: boshqa LLM qo'shish uchun shu interfeysdagi (chat_reply, analyze_transcript)
yangi klass yozib, get_llm() ichida tanlash kifoya.
"""
import json
import logging
import re
import time

import anthropic
from django.conf import settings

from speaking import errors, prompts
from speaking.services import costs

logger = logging.getLogger(__name__)

_client = None

REFUSAL_REPLY = "Let's talk about something a little different. What else would you like to tell me about this topic?"

# Imtihonchi qarori (examiner_decision): o'quvchi gapidan keyin imtihonchi nima qiladi
EXAMINER_ACTIONS = ("answer", "repeat", "explain", "skip")
EXAMINER_SCHEMA = {
    "type": "object",
    "properties": {
        "action": {"type": "string", "enum": list(EXAMINER_ACTIONS)},
        "say": {"type": "string"},
    },
    "required": ["action", "say"],
    "additionalProperties": False,
}
EXAMINER_MAX_TOKENS = 600
EXAMINER_TIMEOUT = 8.0  # soniya; o'tib ketsa suhbat AI'siz davom etadi


def get_client():
    global _client
    if _client is None:
        _client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY or None, max_retries=1, timeout=30.0)
    return _client


_MD_CHARS = re.compile(r"[*_#`>~]|^\s*[-•]\s+", re.MULTILINE)
_EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002700-\U000027BF\U0001F000-\U0001F2FF☀-⛿]")


def clean_spoken_text(text: str) -> str:
    """Javob ovoz chiqarib o'qiladi: markdown va emojilarni olib tashlaymiz."""
    text = _MD_CHARS.sub("", text)
    text = _EMOJI.sub("", text)
    return re.sub(r"\s+", " ", text).strip()


def _text_of(response) -> str:
    return "".join(block.text for block in response.content if getattr(block, "type", "") == "text").strip()


_NAME_JUNK = re.compile(r"[^\w .'\-]", re.UNICODE)


def learner_name(user) -> str:
    """O'quvchining profildagi ismi (ilova ham shuni ko'rsatadi): ism, bo'lmasa login. Promptga qo'yilgani uchun
    ortiqcha belgilardan tozalanadi."""
    if user is None:
        return ""
    raw = (getattr(user, "first_name", "") or "").strip() or (getattr(user, "username", "") or "")
    return " ".join(_NAME_JUNK.sub(" ", raw).split())[:60]


def _topic_block(conversation) -> str:
    """Shu suhbatga xos ko'rsatma: mavzuli suhbatda mavzu, erkin suhbatda "mavzu yo'q" bloki."""
    topic = conversation.topic
    if topic is None:
        lines = [prompts.FREE_TALK_BLOCK]
    else:
        lines = [
            f"Conversation topic: {topic.title_en}",
            f"Topic level: {topic.level}",
            f"Planned length: about {topic.duration_minutes} minutes.",
            f"You opened the conversation with: \"{topic.opening_line}\"",
        ]
        if topic.ai_instructions:
            lines.append(f"Topic-specific instructions: {topic.ai_instructions}")
    blocks = ["\n".join(lines), prompts.ASR_NOTE_CHAT]
    name = learner_name(conversation.user)
    if name:
        blocks.append(prompts.LEARNER_NAME_BLOCK.format(name=name))
    mine = [str(item.get("text") or "") for item in (conversation.hints or {}).get("mine") or []]
    if any(mine):
        blocks.append(prompts.LEARNER_WORDS_BLOCK.format(words=", ".join(word for word in mine if word)))
    if conversation.focus_notes:
        blocks.append(
            "The learner's recurring mistakes from previous sessions (create natural chances to use these "
            "structures correctly, never mention them): " + conversation.focus_notes
        )
    return "\n\n".join(blocks)


def build_chat_messages(turns, history_turns, topic_title):
    """Navbatlarni Claude messages formatiga aylantiradi (oxirgi N ta navbat)."""
    recent = list(turns)[-history_turns:] if history_turns else list(turns)
    messages = []
    for turn in recent:
        role = "assistant" if turn.role == "ai" else "user"
        text = turn.text.strip() or "(silence)"
        if messages and messages[-1]["role"] == role:
            messages[-1]["content"] += "\n" + text
        else:
            messages.append({"role": role, "content": text})
    if not messages or messages[0]["role"] != "user":
        opened = f"a speaking practice about \"{topic_title}\"" if topic_title else "a free conversation practice"
        messages.insert(0, {"role": "user", "content": f"(The learner opened {opened}.)"})
    return messages


class ClaudeLLM:
    name = "anthropic"

    def chat_reply(self, conversation, turns, cfg):
        system = [
            {"type": "text", "text": cfg.chat_system_prompt},
            {"type": "text", "text": _topic_block(conversation), "cache_control": {"type": "ephemeral"}},
        ]
        messages = build_chat_messages(turns, cfg.history_turns,
                                       conversation.topic.title_en if conversation.topic else "")
        started = time.monotonic()
        try:
            response = get_client().messages.create(
                model=cfg.chat_model,
                max_tokens=cfg.max_reply_tokens,
                system=system,
                messages=messages,
                output_config={"effort": cfg.chat_effort},
                cache_control={"type": "ephemeral"},
                timeout=25.0,
            )
        except anthropic.APIError as exc:
            latency = int((time.monotonic() - started) * 1000)
            logger.warning("Claude suhbat xatosi: %s", exc)
            costs.log_llm(model=cfg.chat_model, purpose="chat", latency_ms=latency, success=False, error=str(exc),
                          conversation=conversation, user=conversation.user)
            raise errors.AIUnavailable() from exc
        latency = int((time.monotonic() - started) * 1000)
        costs.log_llm(model=cfg.chat_model, purpose="chat", usage=response.usage, latency_ms=latency,
                      conversation=conversation, user=conversation.user)
        if response.stop_reason == "refusal":
            return REFUSAL_REPLY, latency
        reply = clean_spoken_text(_text_of(response))
        if not reply:
            if response.stop_reason == "max_tokens":
                logger.warning("Claude javobi max_tokens'da kesildi (max_reply_tokens=%s)", cfg.max_reply_tokens)
            raise errors.AIUnavailable()
        return reply, latency

    def analyze_transcript(self, conversation, user_prompt: str, schema: dict, cfg):
        started = time.monotonic()
        try:
            response = get_client().messages.create(
                model=cfg.report_model,
                max_tokens=16000,
                system=[
                    {"type": "text", "text": cfg.report_system_prompt},
                    {"type": "text", "text": prompts.ASR_NOTE_REPORT, "cache_control": {"type": "ephemeral"}},
                ],
                messages=[{"role": "user", "content": user_prompt}],
                output_config={"effort": cfg.report_effort, "format": {"type": "json_schema", "schema": schema}},
                timeout=180.0,
            )
        except anthropic.APIError as exc:
            costs.log_llm(model=cfg.report_model, purpose="report", success=False, error=str(exc),
                          latency_ms=int((time.monotonic() - started) * 1000),
                          conversation=conversation, user=conversation.user)
            raise
        costs.log_llm(model=cfg.report_model, purpose="report", usage=response.usage,
                      latency_ms=int((time.monotonic() - started) * 1000),
                      conversation=conversation, user=conversation.user)
        if response.stop_reason == "refusal":
            raise RuntimeError("Claude hisobot so'rovini rad etdi")
        if response.stop_reason == "max_tokens":
            raise RuntimeError("Claude hisobot javobi max_tokens'da kesildi")
        return json.loads(_text_of(response))

    def examiner_decision(self, conversation, *, part, question, last_line, text, long_turn, cfg):
        """Skriptli suhbat (imtihon, mavzu mashqi): o'quvchi gapi javobmi yoki savolni qaytarish/tushuntirish
        so'rovimi — shuni AI aniqlaydi. ({"action": ..., "say": ...}, ms) qaytaradi.

        Kichik va tez so'rov: bitta gap, qisqa JSON javob. Har qanday nosozlikda AIUnavailable — chaqiruvchi
        (ielts.decide) bunda suhbatni to'xtatmaydi.
        """
        where = prompts.EXAMINER_WHERE_LONG if long_turn else prompts.EXAMINER_WHERE_ANSWER.format(part=part)
        user_prompt = prompts.EXAMINER_DECISION_USER.format(
            where=where, question=_one_line(question), last_line=_one_line(last_line), text=_one_line(text))
        started = time.monotonic()
        try:
            response = get_client().with_options(max_retries=0).messages.create(
                model=cfg.chat_model,
                max_tokens=EXAMINER_MAX_TOKENS,
                system=prompts.EXAMINER_DECISION_PROMPT,
                messages=[{"role": "user", "content": user_prompt}],
                output_config={"effort": "low", "format": {"type": "json_schema", "schema": EXAMINER_SCHEMA}},
                timeout=EXAMINER_TIMEOUT,
            )
        except anthropic.APIError as exc:
            latency = int((time.monotonic() - started) * 1000)
            logger.warning("Claude imtihonchi qarori xatosi: %s", exc)
            costs.log_llm(model=cfg.chat_model, purpose="examiner", latency_ms=latency, success=False,
                          error=str(exc), conversation=conversation, user=conversation.user)
            raise errors.AIUnavailable() from exc
        latency = int((time.monotonic() - started) * 1000)
        costs.log_llm(model=cfg.chat_model, purpose="examiner", usage=response.usage, latency_ms=latency,
                      conversation=conversation, user=conversation.user)
        if response.stop_reason != "end_turn":  # refusal, max_tokens, schema_enforcement_failed: javob yaroqsiz
            logger.warning("Claude imtihonchi qarori yaroqsiz: stop_reason=%s", response.stop_reason)
            raise errors.AIUnavailable()
        try:
            data = json.loads(_text_of(response))
            action = data["action"]
        except (ValueError, KeyError, TypeError) as exc:
            raise errors.AIUnavailable() from exc
        if action not in EXAMINER_ACTIONS:
            raise errors.AIUnavailable()
        return {"action": action, "say": clean_spoken_text(str(data.get("say") or ""))}, latency


def _one_line(text) -> str:
    """Promptdagi qo'shtirnoq ichiga qo'yiladigan matn: bir satr, ichki qo'shtirnoqlar oddiy tirnoqqa."""
    return " ".join(str(text or "").split()).replace('"', "'")


def get_llm():
    return ClaudeLLM()
