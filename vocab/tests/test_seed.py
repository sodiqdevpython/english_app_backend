import io
import json
from pathlib import Path

from django.core.files.storage import default_storage
from django.core.management import call_command

from vocab.models import ContextScene, DictionaryEntry, Illustration, Scenario, Sense

from .helpers import VocabTestCase

SEED = Path(__file__).resolve().parents[1] / "seed"


class SeedTests(VocabTestCase):
    def counts(self):
        return [m.objects.count() for m in (DictionaryEntry, Sense, Scenario, ContextScene, Illustration)]

    def test_seed_is_idempotent_and_complete(self):
        call_command("seed_vocab", stdout=io.StringIO())
        first = self.counts()
        out = io.StringIO()
        call_command("seed_vocab", stdout=out)
        self.assertEqual(self.counts(), first)
        self.assertIn("Yangi: 0 yozuv, 0 ma'no, 0 ssenariy, 0 sahna, 0 rasm", out.getvalue())

        data = json.loads((SEED / "entries.json").read_text(encoding="utf-8"))
        self.assertEqual(first[0], len(data["entries"]))
        self.assertFalse(DictionaryEntry.objects.exclude(status="published").exists())
        for ill in Illustration.objects.all():
            self.assertTrue(ill.file.name.startswith("vocab/img/seed/"))
            self.assertTrue(default_storage.exists(ill.file.name), ill.file.name)

    def test_design_word_obvious_matches_design(self):
        call_command("seed_vocab", stdout=io.StringIO())
        entry = DictionaryEntry.objects.get(headword="obvious")
        self.assertEqual(entry.source, "curated")
        sense = entry.senses.get()
        self.assertEqual(sense.meaning_uz_short, "yaqqol, ayon")
        self.assertIsNotNone(sense.thumbnail)
        kinds = set(sense.scenarios.values_list("kind", flat=True))
        self.assertEqual(kinds, {"general", "personal", "funny"})
        self.assertTrue(sense.context_scenes.exists())
        issue = DictionaryEntry.objects.get(headword="issue")
        self.assertEqual(issue.senses.count(), 3)

    def test_update_flag_restores_texts(self):
        call_command("seed_vocab", stdout=io.StringIO())
        sense = Sense.objects.get(entry__headword="obvious")
        original = sense.meaning_uz_short
        Sense.objects.filter(pk=sense.pk).update(meaning_uz_short="o'zgartirilgan")
        call_command("seed_vocab", stdout=io.StringIO())
        sense.refresh_from_db()
        self.assertEqual(sense.meaning_uz_short, "o'zgartirilgan")  # admin tahriri saqlanadi
        call_command("seed_vocab", "--update", stdout=io.StringIO())
        sense.refresh_from_db()
        self.assertEqual(sense.meaning_uz_short, original)
