from dataclasses import asdict, dataclass, field


class STTError(Exception):
    """Provayder audioni matnga aylantira olmadi."""


@dataclass
class Word:
    word: str
    start: float
    end: float
    probability: float | None = None


@dataclass
class STTResult:
    """Har qanday provayder natijasi shu ko'rinishda qaytadi."""

    text: str
    words: list = field(default_factory=list)  # list[Word]
    duration: float = 0.0
    provider: str = ""
    model: str = ""
    elapsed_ms: int = 0

    def words_as_dicts(self):
        return [asdict(w) if isinstance(w, Word) else dict(w) for w in self.words]


class STTProvider:
    name = "base"

    def transcribe(self, audio_path: str, mode: str, cfg) -> STTResult:  # mode: "chat" | "verbatim"
        raise NotImplementedError

    def health(self, cfg) -> tuple[bool, dict]:
        return True, {}
