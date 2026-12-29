import copy
import hashlib
import json
import random
from unittest import mock

import httpx
from django.core.cache import cache
from django.core.files.storage import default_storage
from django.test import override_settings

from vocab.models import DictionaryEntry, Illustration, Scenario, Sense, UserWord, VocabPack
from vocab.services import frequency, pack_format, packs
from vocab.services.content import sense_needs_content

from .helpers import VocabTestCase, make_sense

PIC = ["bg park", "boy 300 530 happy", "apple 500 530"]
APPLE = {
    "word": "apple", "ipa": "/ˈæp.əl/", "senses": [{
        "pos": "noun", "show": "apple", "level": "A1", "short": "olma", "full": "olma (meva)",
        "def": "A round fruit with red, green or yellow skin.",
        "examples": [["I eat an apple every day.", "apple", "Men har kuni olma yeyman."],
                     ["These apples are sweet.", "apples", "Bu olmalar shirin."]],
        "synonyms": ["fruit"],
        "general": {"pic": PIC, "alt": "Bola olma yonida turibdi.", "en": "The boy has a red apple.", "hl": "apple",
                    "uz": "Bolada qizil olma bor.", "explain": "Rasmdagi vaziyat: bola yonida qizil meva turibdi.",
                    "clue": "Rasmga yana qarang: bola yonidagi qizil mevaning nomi nima?"},
        "funny": {"pic": PIC + ["mr-cat 600 530 surprised"], "alt": "Mushuk olmaga hayron qarab turibdi.",
                  "en": "The cat is afraid of the apple.", "hl": "apple", "uz": "Mushuk olmadan qo'rqadi.",
                  "explain": "Rasmdagi vaziyat: mushuk mevadan qo'rqib qoldi.",
                  "clue": "Rasmga yana qarang: mushuk qaysi mevadan qo'rqyapti?"},
        "scene": {"pic": ["bg kitchen", "girl 300 530 smile", "apple 420 530 n=3"], "alt": "Qiz oshxonada turibdi.",
                  "story": "Nora wants a healthy snack. She takes a red fruit.", "answer": "Nora eats an apple.",
                  "hl": "apple", "explain": "Qizil meva — “apple”: xuddi mushuk qo'rqqan meva kabi.",
                  "hint": "Yordam: bu so'zni avval qo'rqoq mushuk rasmi bilan o'rgangansiz."},
    }],
}


def raw(*words):
    return json.dumps({"words": words}, ensure_ascii=False).encode()


class PackTests(VocabTestCase):
    def setUp(self):
        super().setUp()
        cache.clear()

    def test_word_is_complete_and_never_needs_ai(self):
        self.assertTrue(packs.load_pack("0001.json", raw(APPLE)))
        entry = DictionaryEntry.objects.get(headword="apple")
        self.assertEqual((entry.source, entry.status, entry.frequency_band), ("pack", "published", 2000))
        sense = entry.senses.get()
        self.assertFalse(sense_needs_content(sense))
        self.assertEqual(sense.thumbnail, sense.scenarios.get(kind="funny").illustration)
        self.assertEqual(sense.scenarios.get(kind="funny").translation_uz, "Mushuk olmadan qo‘rqadi.")
        for ill in Illustration.objects.all():
            self.assertTrue(default_storage.exists(ill.file.name))

    def test_reload_changes_only_edited_words(self):
        packs.load_pack("0001.json", raw(APPLE))
        ids = list(Illustration.objects.order_by("id").values_list("id", flat=True))
        with mock.patch.object(packs, "load_word") as load:
            packs.load_pack("0001.json", raw(APPLE))
        load.assert_not_called()
        edited = copy.deepcopy(APPLE)
        edited["senses"][0]["short"] = "olma mevasi"
        edited["senses"][0]["scene"]["pic"][1] = "girl 300 530 laugh"
        packs.load_pack("0001.json", raw(edited))
        sense = Sense.objects.get()
        self.assertEqual(sense.meaning_uz_short, "olma mevasi")
        self.assertEqual(sense.context_scenes.count(), 1)
        self.assertEqual(list(Illustration.objects.order_by("id").values_list("id", flat=True)), ids)

    def test_word_created_earlier_by_ai_is_improved_not_duplicated(self):
        entry = DictionaryEntry.objects.create(headword="apple", source="ai", status="draft")
        old = make_sense("apple", "noun", "olma, meva", entry=entry)
        other = make_sense("apple", "noun", "kompaniya nomi", entry=entry)
        saved = UserWord.objects.create(user=self.user, sense=old)
        packs.load_pack("0001.json", raw(APPLE))
        saved.refresh_from_db()
        self.assertEqual(saved.sense.meaning_uz_short, "olma")
        self.assertEqual(saved.sense.scenarios.get(kind="general").source, "pack")
        self.assertEqual([s.pk for s in entry.senses.order_by("order")], [old.pk, other.pk])
        entry.refresh_from_db()
        self.assertEqual((entry.source, entry.status), ("pack", "published"))

    def test_bad_word_does_not_stop_the_others(self):
        bad = copy.deepcopy(APPLE)
        bad["word"], bad["senses"][0]["general"]["pic"] = "pear", ["bg park", "unknown-thing 400 500"]
        self.assertTrue(packs.load_pack("0001.json", raw(bad, APPLE)))
        pack = VocabPack.objects.get()
        self.assertEqual(list(pack.words), ["apple"])
        self.assertIn("pear", pack.error)

    @override_settings(VOCAB_PACKS_URL="https://example.test/packs")
    def test_sync_takes_new_packs_from_repository(self):
        body = raw(APPLE)
        manifest = {"packs": {"0001.json": {"sha1": hashlib.sha1(body).hexdigest(), "words": 1},
                              "../x.json": {"sha1": "0" * 40, "words": 1}}, "complete": True}

        def download(name):
            return json.dumps(manifest).encode() if name == "manifest.json" else body

        with mock.patch.object(packs, "_download", side_effect=download) as get:
            self.assertEqual(packs.sync(), {"loaded": 1, "pending": 0})
            self.assertEqual(packs.sync(), {"loaded": 0, "pending": 0})  # hammasi joyida: qayta so'ralmaydi
        self.assertEqual([c.args[0] for c in get.call_args_list], ["manifest.json", "0001.json"])
        self.assertTrue(DictionaryEntry.objects.filter(headword="apple").exists())

    @override_settings(VOCAB_PACKS_URL="https://example.test/packs")
    def test_sync_survives_network_errors(self):
        with mock.patch.object(packs, "_download", side_effect=httpx.ConnectError("x")), \
                mock.patch.object(packs, "local_manifest", return_value={"packs": {}}):
            self.assertEqual(packs.sync(), {"loaded": 0, "pending": 0})

    def test_time_budget_is_resumed(self):
        pear = {**copy.deepcopy(APPLE), "word": "pear"}
        pear["senses"][0]["show"] = "pear"
        self.assertFalse(packs.load_pack("0001.json", raw(APPLE, pear), deadline=0))
        self.assertTrue(packs.load_pack("0001.json", raw(APPLE, pear)))
        self.assertEqual(DictionaryEntry.objects.count(), 2)

    def test_checker_finds_mistakes(self):
        self.assertEqual(pack_format.check_word(pack_format.normalize_word(copy.deepcopy(APPLE)))[0], [])
        bad = copy.deepcopy(APPLE)
        s = bad["senses"][0]
        s["general"]["hl"], s["scene"]["story"], s["short"] = "pear", "She takes an apple from the table.", "çok olma"
        text = "\n".join(pack_format.check_word(bad)[0])
        for part in ("aynan uchramaydi", "so'zning o'zi", "turkcha"):
            self.assertIn(part, text)


class RepositoryPacksTests(VocabTestCase):
    """Repodagi haqiqiy to'plamlar: ro'yxat fayllarga mos, so'zlar takrorlanmagan, namunalar chiziladi."""

    def test_packs_are_valid(self):
        manifest = packs.local_manifest()
        files = {p.name for p in packs.PACK_DIR.glob("[0-9]*.json")}
        self.assertEqual(set(manifest["packs"]), files)
        seen, target = {}, set(frequency.target())
        for name, info in manifest["packs"].items():
            body = (packs.PACK_DIR / name).read_bytes()
            self.assertEqual(hashlib.sha1(body).hexdigest(), info["sha1"], name)
            for word in json.loads(body)["words"]:
                self.assertNotIn(word["word"], seen)
                self.assertIn(word["word"], target)
                seen[word["word"]] = word
        for word in random.Random(1).sample(sorted(seen), min(40, len(seen))):
            self.assertEqual(pack_format.check_word(pack_format.normalize_word(seen[word]))[0], [], word)


class BrowseTests(VocabTestCase):
    def setUp(self):
        super().setUp()
        for word, pos, level in (("time", "noun", "A1"), ("borrow", "verb", "A2"), ("run", "verb", "A1")):
            Sense.objects.filter(pk=make_sense(word, pos, f"{word} ma’nosi").pk).update(level=level)
        make_sense("zzword")

    def words(self, **params):
        r = self.api.get("/api/v1/dictionary/words", params)
        self.assertEqual(r.status_code, 200, r.content)
        return [i["headword"] for i in r.json()["items"]]

    def test_order_and_filters(self):
        self.assertEqual(self.words(), ["time", "run", "borrow", "zzword"])
        self.assertEqual(self.words(ordering="alphabet"), ["borrow", "run", "time", "zzword"])
        self.assertEqual(self.words(band="500"), ["time", "run"])
        self.assertEqual(self.words(level="A2,B1"), ["borrow"])
        self.assertEqual(self.words(pos="verb", band="500"), ["run"])
        self.assertEqual(self.words(q="bor"), ["borrow"])
        self.assertEqual(self.api.get("/api/v1/dictionary/words?band=7").status_code, 400)
        page = self.api.get("/api/v1/dictionary/words?page_size=2").json()
        self.assertEqual((page["count"], page["has_next"], len(page["items"])), (4, True, 2))

    def test_saved_and_bands(self):
        UserWord.objects.create(user=self.user, sense=Sense.objects.get(entry__headword="run"))
        self.assertEqual(self.words(saved="true"), ["run"])
        self.assertEqual(self.words(saved="false", band="500"), ["time"])
        first = self.api.get("/api/v1/dictionary/bands").json()[0]
        self.assertEqual(first, {"band": 500, "from": 1, "to": 500, "words": 2, "saved": 1})

    def test_search_has_rank_and_american_spelling(self):
        make_sense("colour", "noun", "rang")
        data = self.api.get("/api/v1/dictionary/search?q=color").json()
        self.assertEqual(data["entry"]["headword"], "colour")
        self.assertEqual(data["entry"]["frequency_rank"], frequency.lookup("colour")[0])
        self.assertEqual(Scenario.objects.filter(sense__entry__headword="colour").count(), 2)
