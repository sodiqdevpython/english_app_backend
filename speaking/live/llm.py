"""LLM adapteri: AgentSession'ning suhbat tarixini (ChatContext) A rejimdagi Turn ko'rinishiga aylantirib,
mavjud `ClaudeLLM.chat_reply` mantiqini (AISettings'dagi system prompt, mavzu bloki, keshlash, xarajat jurnali)
chaqiradi. Javob matni bitta bo'lak bo'lib qaytadi; TTS uni gaplarga bo'lib, birinchi gapni darhol o'qiydi.
"""
import logging
import re
from collections.abc import Awaitable, Callable
from types import SimpleNamespace
from typing import Any

from livekit.agents import Agent, llm, utils
from livekit.agents.types import DEFAULT_API_CONNECT_OPTIONS, NOT_GIVEN, APIConnectOptions, FlushSentinel, NotGivenOr

logger = logging.getLogger(__name__)

ReplyFn = Callable[[list], Awaitable[str]]


_SENTENCE_END = re.compile(r"(?<=[.!?])\s+")
_CLAUSE_BREAK = re.compile(r"(?<=[,;:])\s+|\s+(?=—)")


def _clause_split(sentence: str, min_head: int, min_tail: int, middle: bool) -> list[str]:
    """Gapni bitta tinish belgisida (, ; : —) ikkiga bo'ladi: birinchi mos joyda yoki o'rtaga eng yaqinida."""
    total = len(sentence.split())
    best = None
    for match in _CLAUSE_BREAK.finditer(sentence):
        head, tail = sentence[:match.start()].strip(), sentence[match.end():].strip()
        h, t = len(head.split()), len(tail.split())
        if h < min_head or t < min_tail:
            continue
        if not middle:
            return [head, tail]
        score = abs(h - total / 2)
        if best is None or score < best[0]:
            best = (score, [head, tail])
    return best[1] if best else [sentence]


def split_for_tts(text: str, long_first_words: int = 7, min_head_words: int = 2, long_words: int = 14) -> list[str]:
    """Javobni TTS bo'laklariga ajratadi (Kokoro bo'lakni to'liq sintez qilib bo'lgach eshittiriladi):
    - birinchi gap uzun bo'lsa birinchi mos vergulda bo'linadi — birinchi ovoz tezroq boshlanadi;
    - keyingi uzun gaplar o'rtadagi vergulda bo'linadi — bo'laklar bir tekis, keyingisi oldingisi
      o'ynalayotganda ulguradi (CPU sekin serverda gaplar orasidagi pauza kamayadi)."""
    text = re.sub(r"\s+", " ", text or "").strip()
    if not text:
        return []
    sentences = [s for s in _SENTENCE_END.split(text) if s.strip()]
    pieces = []
    for i, sentence in enumerate(sentences):
        words = len(sentence.split())
        if i == 0 and words > long_first_words:
            pieces += _clause_split(sentence, min_head_words, 3, middle=False)
        elif i > 0 and words > long_words:
            pieces += _clause_split(sentence, 4, 4, middle=True)
        else:
            pieces.append(sentence)
    return pieces


def turns_from_chat_ctx(chat_ctx: llm.ChatContext) -> list[SimpleNamespace]:
    """ChatContext -> [SimpleNamespace(role="ai"|"user", text=...)] (build_chat_messages uchun)."""
    turns = []
    for item in chat_ctx.items:
        if getattr(item, "type", None) != "message" or item.role not in ("user", "assistant"):
            continue
        text = (item.text_content or "").strip()
        if not text:
            continue
        turns.append(SimpleNamespace(role="ai" if item.role == "assistant" else "user", text=text))
    return turns


class TutorLLM(llm.LLM):
    def __init__(self, reply_fn: ReplyFn, model: str = "claude"):
        super().__init__()
        self._reply_fn = reply_fn
        self._model = model

    @property
    def model(self) -> str:
        return self._model

    @property
    def provider(self) -> str:
        return "anthropic"

    def chat(self, *, chat_ctx: llm.ChatContext, tools: list | None = None,
             conn_options: APIConnectOptions = DEFAULT_API_CONNECT_OPTIONS,
             parallel_tool_calls: NotGivenOr[bool] = NOT_GIVEN, tool_choice: NotGivenOr[Any] = NOT_GIVEN,
             extra_kwargs: NotGivenOr[dict[str, Any]] = NOT_GIVEN) -> "TutorLLMStream":
        return TutorLLMStream(self, chat_ctx=chat_ctx, tools=tools or [], conn_options=conn_options)


class TutorLLMStream(llm.LLMStream):
    async def _run(self) -> None:
        text = await self._llm._reply_fn(turns_from_chat_ctx(self._chat_ctx))
        if text:
            self._event_ch.send_nowait(
                llm.ChatChunk(id=utils.shortuuid(), delta=llm.ChoiceDelta(role="assistant", content=text))
            )


class TutorAgent(Agent):
    """LLM javobini TTS bo'laklariga bo'lib beradi (FlushSentinel — har bo'lak alohida sintez qilinadi,
    keyingisi oldingisi o'ynalayotganda tayyorlanadi)."""

    async def llm_node(self, chat_ctx, tools, model_settings):
        async for chunk in Agent.default.llm_node(self, chat_ctx, tools, model_settings):
            if isinstance(chunk, str):
                text = chunk
            elif isinstance(chunk, llm.ChatChunk) and chunk.delta and chunk.delta.content:
                text = chunk.delta.content
            else:
                continue
            pieces = split_for_tts(text)
            for i, piece in enumerate(pieces):
                if i:
                    yield FlushSentinel()
                yield piece if i == len(pieces) - 1 else piece + " "
