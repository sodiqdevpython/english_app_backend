import shutil
import tempfile
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.core.files.base import ContentFile
from django.test import TestCase, override_settings
from django.utils import timezone
from rest_framework.test import APIClient

from vocab.models import ContextScene, DictionaryEntry, Illustration, Scenario, Sense, UserWord
from vocab.services.ai.client import AIResult

MEDIA = tempfile.mkdtemp(prefix="vocab-test-media-")
SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600"><rect width="800" height="600" fill="#DCD3FF"/>'
       '<circle cx="400" cy="300" r="80" fill="#6542F5"/><ellipse cx="400" cy="520" rx="200" ry="20" fill="#A3D5B3"/>'
       '</svg>')


def illustration(name="img", kind="scenario"):
    ill = Illustration(kind=kind, alt_uz=f"{name} rasmi")
    ill.file.save(f"{name}.svg", ContentFile(SVG.encode()), save=False)
    ill.save()
    return ill


def make_sense(word, pos="adjective", meaning="yaqqol, ayon", synonyms=("clear", "evident"), content=True,
               entry=None, status=DictionaryEntry.Status.PUBLISHED, ready=False, level=""):
    """ready=True — tayyor lug'at so'zi (seed bilan kelgandek): tavsiya va noto'g'ri variantlarga tushadi."""
    entry = entry or DictionaryEntry.objects.get_or_create(headword=word, defaults={"ipa": f"/{word}/",
                                                                                    "status": status})[0]
    sense = Sense.objects.create(entry=entry, order=entry.senses.count(), pos=pos, word_display=word,
                                 meaning_uz_short=meaning, meaning_uz_full=meaning + ", aniq",
                                 definition_en=f"Definition of {word}.", level=level,
                                 examples=[{"text": f"It was {word}.", "highlight": word,
                                            "translation_uz": "Bu edi."}],
                                 synonyms=list(synonyms), seed_key=f"{word}:{pos}" if ready else None)
    if content:
        for kind in ("general", "funny"):
            Scenario.objects.create(sense=sense, kind=kind, illustration=illustration(f"{word}-{pos}-{kind}"),
                                    example_en=f"A {kind} {word} example.", highlight=word,
                                    translation_uz=f"{kind} tarjima", explain_uz=f"Rasmdagi vaziyat: {kind}.",
                                    clue_uz=f"Rasmga yana qarang: {kind}?")
        ContextScene.objects.create(sense=sense, illustration=illustration(f"{word}-{pos}-scene", "scene"),
                                    narration_en=f"Something happened ({word}).",
                                    answer_sentence_en=f"It was {word} to everyone.", highlight=word,
                                    explanation_uz="Izoh.", hint_uz="Yordam: fil rasmi.", image_alt_uz="Sahna")
    return sense


def set_due(uw, days_ago=1, interval=2):
    """So'zni zinapoyaga qo'yadi: hozirgi oralig'i `interval` kun, muddati `days_ago` kun oldin kelgan."""
    now = timezone.now()
    uw.introduced_at = now - timedelta(days=5)
    uw.next_due_at = now - timedelta(days=days_ago)
    uw.recall_stability = interval
    uw.save(update_fields=["introduced_at", "next_due_at", "recall_stability"])
    return uw


def save_word(user, sense):
    return UserWord.objects.create(user=user, sense=sense)


# --- soxta Claude ---------------------------------------------------------------------------------------------

ENTRY = {
    "is_english_word": True, "headword": "gobsmacked", "ipa": "/ˈɡɒb.smækt/", "context_sense_index": None,
    "senses": [{
        "pos": "adjective", "word_display": "gobsmacked", "level": "C1", "meaning_uz_short": "hayratda qolgan",
        "meaning_uz_full": "hayratda qolgan, lol qolgan", "definition_en": "Extremely surprised.",
        "example": {"text": "I was gobsmacked by the news.", "highlight": "gobsmacked",
                    "translation_uz": "Yangilikdan lol qoldim."},
        "synonyms": ["amazed", "astonished", "gobsmacked"],
    }],
}
SCENARIO = {"example_en": "She was gobsmacked when the cat spoke.", "highlight": "gobsmacked",
            "translation_uz": "Mushuk gapirganda u lol qoldi.", "image_description": "A woman stares at a cat.",
            "image_alt_uz": "Ayol mushukka qarab qolgan.", "explain_uz": "Rasmdagi vaziyat: ayol hayratda.",
            "clue_uz": "Rasmga yana qarang: ayolning yuziga qarang. Qaysi so‘z?"}
SENSE_CONTENT = {
    "general": SCENARIO, "funny": {**SCENARIO, "example_en": "The dog was gobsmacked by a flying fish."},
    "context_scene": {"narration_en": "He opened the door. Everyone shouted surprise.",
                      "answer_sentence_en": "He was gobsmacked by the party.", "highlight": "gobsmacked",
                      "explanation_uz": "U kutmagan edi — xuddi mushuk rasmi kabi.", "hint_uz": "Yordam: mushuk.",
                      "image_description": "A surprise party.", "image_alt_uz": "Kutilmagan bayram."},
}


class FakeClaude:
    """vocab.services.ai.client.call o'rnini bosadi; purpose bo'yicha javob qaytaradi."""

    def __init__(self, overrides=None, fail=None):
        self.overrides = overrides or {}
        self.fail = fail or {}
        self.calls = []

    def __call__(self, *, purpose, system, prompt, schema=None, **kw):
        from vocab.services.ai.client import AIError

        self.calls.append((purpose, prompt))
        if purpose in self.fail:
            raise AIError("soxta xato", self.fail[purpose])
        defaults = {"vocab_entry": ENTRY, "vocab_scenarios": SENSE_CONTENT, "vocab_image": SVG}
        data = self.overrides.get(purpose, defaults.get(purpose))
        if callable(data):
            data = data(prompt)
        return AIResult(data=data, model="claude-haiku-5-5", purpose=purpose)


@override_settings(MEDIA_ROOT=MEDIA, CELERY_TASK_ALWAYS_EAGER=True)
class VocabTestCase(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(MEDIA, ignore_errors=True)

    def setUp(self):
        cache.clear()
        self.user = get_user_model().objects.create_user("aziz", password="secret123")
        self.api = APIClient()
        self.api.force_authenticate(self.user)
