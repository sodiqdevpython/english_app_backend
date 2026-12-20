"""B rejim (jonli qo'ng'iroq): token, ruxsatlar, limitlar, bazaga yozish, xabar protokoli, adapterlar.
STT, Claude va Kokoro mock qilinadi."""
import asyncio
import io
import json
import os
import shutil
import tempfile
from types import SimpleNamespace
from unittest import mock

import numpy as np
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.cache import cache
from django.test import SimpleTestCase, TestCase, override_settings
from rest_framework.test import APIClient

from speaking.live import audio, persistence, protocol
from speaking.models import AISettings, Conversation, Topic, Turn
from speaking.services import live as live_service
from speaking.services.llm.claude import build_chat_messages
from speaking.services.stt.base import STTResult
from speaking.services.usage import used_seconds_today

MEDIA = tempfile.mkdtemp()
LIVE = dict(LIVEKIT_URL="wss://oydinov.uz", LIVEKIT_API_KEY="devkey",
            LIVEKIT_API_SECRET="secret-secret-secret-secret-secret-0123")


def tone(seconds, sr=16000, freq=220.0):
    t = np.arange(int(seconds * sr)) / sr
    return (np.sin(2 * np.pi * freq * t) * 8000).astype(np.int16)


class LiveBase(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(MEDIA, ignore_errors=True)

    def setUp(self):
        cache.clear()
        os.makedirs(MEDIA, exist_ok=True)
        self.user = get_user_model().objects.create_user("ali", password="secret123")
        self.premium = Group.objects.get_or_create(name="premium")[0]
        self.user.groups.add(self.premium)
        self.client = APIClient()
        self.client.force_authenticate(self.user)
        self.topic = Topic.objects.create(title_en="Travel", title_uz="Sayohat", opening_line="Hi! Where did you go?")

    def create(self, mode="B", client=None):
        return (client or self.client).post("/api/v1/speaking/conversations/",
                                            {"topic_id": self.topic.id, "mode": mode}, format="json")

    def token(self, cid, client=None):
        return (client or self.client).post("/api/v1/speaking/live-token/", {"conversation_id": cid}, format="json")


@override_settings(MEDIA_ROOT=MEDIA, **LIVE)
class LiveApiTests(LiveBase):
    def test_create_live_conversation_premium(self):
        resp = self.create()
        self.assertEqual(resp.status_code, 201, resp.content)
        body = resp.json()
        self.assertEqual(body["mode"], "B")
        self.assertEqual(body["turns"][0]["text"], "Hi! Where did you go?")

    def test_create_hands_free_open_to_all(self):
        # B rejim endi qo'llarsiz chat (HTTP orqali) — hammaga ochiq; LiveKit token esa premium
        self.user.groups.clear()
        resp = self.create()
        self.assertEqual(resp.status_code, 201)
        resp = self.token(resp.json()["id"])
        self.assertEqual(resp.status_code, 403)
        self.assertEqual(resp.json()["code"], "live_not_allowed")
        self.assertEqual(self.create(mode="A").status_code, 201)

    def test_staff_is_premium_and_premium_only_can_be_disabled(self):
        self.user.groups.clear()
        self.user.is_staff = True
        self.user.save()
        cid = self.create().json()["id"]
        self.assertEqual(self.token(cid).status_code, 200)
        self.user.is_staff = False
        self.user.save()
        self.assertEqual(self.token(cid).status_code, 403)
        cfg = AISettings.load()
        cfg.live_premium_only = False
        cfg.save()
        self.assertEqual(self.token(cid).status_code, 200)

    def test_live_disabled_in_admin(self):
        cfg = AISettings.load()
        cfg.live_enabled = False
        cfg.save()
        resp = self.token(self.create().json()["id"])
        self.assertEqual(resp.status_code, 503)
        self.assertEqual(resp.json()["code"], "live_unavailable")

    @override_settings(LIVEKIT_URL="")
    def test_live_not_configured(self):
        self.assertEqual(self.token(self.create().json()["id"]).json()["code"], "live_unavailable")

    def test_create_daily_limit(self):
        conv = Conversation.objects.create(user=self.user, topic=self.topic, mode="B", live_seconds=1800)
        self.assertEqual(used_seconds_today(self.user), 1800)
        resp = self.create()
        self.assertEqual(resp.status_code, 429)
        self.assertEqual(resp.json()["code"], "daily_limit_reached")
        conv.delete()

    def test_token_dispatches_agent(self):
        from livekit import api

        cid = self.create().json()["id"]
        resp = self.token(cid)
        self.assertEqual(resp.status_code, 200, resp.content)
        body = resp.json()
        self.assertEqual(body["url"], "wss://oydinov.uz")
        self.assertEqual(body["room"], f"conv-{cid}")
        self.assertEqual(body["agent_name"], "lingvo-tutor")
        self.assertEqual(body["max_seconds"], 15 * 60)  # kunlik 30 daqiqa, bitta qo'ng'iroq 15 daqiqa
        claims = api.TokenVerifier(LIVE["LIVEKIT_API_KEY"], LIVE["LIVEKIT_API_SECRET"]).verify(body["token"])
        self.assertEqual(claims.identity, f"user-{self.user.pk}")
        self.assertEqual(claims.video.room, f"conv-{cid}")
        self.assertTrue(claims.video.room_join and claims.video.can_publish and claims.video.can_publish_data)
        dispatch = claims.room_config.agents[0]
        self.assertEqual(dispatch.agent_name, "lingvo-tutor")
        self.assertEqual(json.loads(dispatch.metadata), {"conversation_id": cid})

    def test_token_max_seconds_is_daily_remaining(self):
        cid = self.create().json()["id"]
        Conversation.objects.create(user=self.user, topic=self.topic, mode="B", live_seconds=1500)
        self.assertEqual(self.token(cid).json()["max_seconds"], 300)
        # A rejimdagi gaplar ham shu limitga kiradi
        conv_a = Conversation.objects.create(user=self.user, topic=self.topic, mode="A")
        Turn.objects.create(conversation=conv_a, order=1, role="user", text="x", audio_seconds=100)
        self.assertEqual(self.token(cid).json()["max_seconds"], 200)
        Turn.objects.create(conversation=conv_a, order=2, role="user", text="x", audio_seconds=200)
        resp = self.token(cid)
        self.assertEqual(resp.status_code, 429)
        self.assertEqual(resp.json()["code"], "daily_limit_reached")

    def test_token_only_owner_mode_b_active(self):
        cid = self.create().json()["id"]
        other = get_user_model().objects.create_user("vali", password="secret123")
        other.groups.add(self.premium)
        client = APIClient()
        client.force_authenticate(other)
        self.assertEqual(self.token(cid, client).status_code, 404)

        cid_a = self.create(mode="A").json()["id"]
        resp = self.token(cid_a)
        self.assertEqual((resp.status_code, resp.json()["code"]), (400, "live_wrong_mode"))

        Turn.objects.create(conversation_id=cid, order=1, role="user", text="hi")  # bo'sh suhbat o'chiriladi
        with self.captureOnCommitCallbacks(execute=False):
            self.client.post(f"/api/v1/speaking/conversations/{cid}/finish/")
        resp = self.token(cid)
        self.assertEqual((resp.status_code, resp.json()["code"]), (409, "conversation_closed"))

    def test_token_requires_premium(self):
        cid = self.create().json()["id"]
        self.user.groups.clear()
        resp = self.token(cid)
        self.assertEqual((resp.status_code, resp.json()["code"]), (403, "live_not_allowed"))

    @mock.patch("speaking.views.audio_duration", return_value=0.2)
    def test_turn_endpoint_accepts_hands_free_conversation(self, _d):
        # B rejim gaplari ham HTTP endpoint orqali keladi (qisqa audio — oddiy A-rejim tekshiruvi)
        cid = self.create().json()["id"]
        upload = io.BytesIO(b"\x00" * 2048)
        upload.name = "t.m4a"
        resp = self.client.post(f"/api/v1/speaking/conversations/{cid}/turns/", {"audio": upload},
                                format="multipart")
        self.assertEqual(resp.json()["code"], "audio_too_short")

    def test_live_turn_audio_not_double_counted(self):
        conv = Conversation.objects.create(user=self.user, topic=self.topic, mode="B", live_seconds=120)
        Turn.objects.create(conversation=conv, order=1, role="user", text="x", audio_seconds=40)
        self.assertEqual(used_seconds_today(self.user), 120)


@override_settings(MEDIA_ROOT=MEDIA, **LIVE)
class LivePersistenceTests(LiveBase):
    def setUp(self):
        super().setUp()
        self.conv = Conversation.objects.get(pk=self.create().json()["id"])

    def test_load_call(self):
        info = persistence.load_call(self.conv.pk)
        self.assertEqual(info.error, "")
        self.assertEqual(info.user_id, self.user.pk)
        self.assertEqual(info.next_order, 1)
        self.assertEqual(info.last_ai_turn, (0, "Hi! Where did you go?"))
        self.assertFalse(info.has_user_turns)
        self.assertEqual(info.remaining_seconds, 900)
        self.assertEqual(info.voice, "af_heart")
        self.assertEqual(info.idle_seconds, 90)

    def test_load_call_errors(self):
        self.assertEqual(persistence.load_call(999999).error, "not_found")
        conv_a = Conversation.objects.create(user=self.user, topic=self.topic, mode="A")
        self.assertEqual(persistence.load_call(conv_a.pk).error, "not_live")
        self.conv.live_seconds = 15 * 60
        self.conv.save()
        self.assertEqual(persistence.load_call(self.conv.pk).error, "daily_limit")
        self.user.groups.clear()
        self.assertEqual(persistence.load_call(self.conv.pk).error, "not_allowed")
        Conversation.objects.filter(pk=self.conv.pk).update(status="report_pending")
        self.assertEqual(persistence.load_call(self.conv.pk).error, "closed")

    def test_save_turns(self):
        user_turn = persistence.save_user_turn(self.conv.pk, 1, "I goed to park", tone(2.5), 16000, "laptop", 420)
        ai_turn = persistence.save_ai_turn(self.conv.pk, 2, "Oh, you went to the park?", 900)
        user_turn.refresh_from_db()
        self.assertEqual((user_turn.role, user_turn.order, user_turn.stt_provider, user_turn.stt_ms),
                         ("user", 1, "laptop", 420))
        self.assertAlmostEqual(user_turn.audio_seconds, 2.5, places=2)
        self.assertTrue(user_turn.audio.name.endswith((".ogg", ".wav")))
        self.assertTrue(os.path.isfile(user_turn.audio.path))
        self.assertEqual((ai_turn.role, ai_turn.ai_ms), ("ai", 900))
        self.conv.refresh_from_db()
        self.assertAlmostEqual(self.conv.total_audio_seconds, 2.5, places=2)
        info = persistence.load_call(self.conv.pk)
        self.assertEqual(info.next_order, 3)
        self.assertTrue(info.has_user_turns)
        self.assertEqual(info.last_ai_turn, (2, "Oh, you went to the park?"))

    def test_saved_audio_is_readable(self):
        import soundfile as sf

        turn = persistence.save_user_turn(self.conv.pk, 1, "hello", tone(3.0), 16000)
        data, sr = sf.read(turn.audio.path)
        self.assertAlmostEqual(len(data) / sr, 3.0, delta=0.1)

    def test_order_collision_moves_to_next_free(self):
        persistence.save_ai_turn(self.conv.pk, 1, "first")
        turn = persistence.save_ai_turn(self.conv.pk, 1, "second")
        self.assertEqual(turn.order, 2)
        self.assertEqual(list(self.conv.turns.values_list("order", flat=True)), [0, 1, 2])

    @mock.patch("learning.services.activity.record_activity")
    def test_finish_call_records_activity(self, record):
        persistence.finish_call(self.conv.pk, live_seconds=95.4, call_seconds=95.4)
        self.conv.refresh_from_db()
        self.assertAlmostEqual(self.conv.live_seconds, 95.4)
        record.assert_called_once_with(self.conv.user, "speaking_ai", seconds=95.4)
        persistence.update_live_seconds(self.conv.pk, 120)
        self.assertEqual(used_seconds_today(self.user), 120)

    @mock.patch("speaking.services.llm.claude.ClaudeLLM.chat_reply", return_value=("Nice! Why there?", 700))
    def test_generate_reply_uses_claude_tutor(self, chat_reply):
        turns = [SimpleNamespace(role="ai", text="Hi! Where did you go?"), SimpleNamespace(role="user", text="Paris")]
        self.assertEqual(persistence.generate_reply(self.conv, turns), ("Nice! Why there?", 700))
        conversation, passed_turns, cfg = chat_reply.call_args.args
        self.assertEqual(conversation.pk, self.conv.pk)
        self.assertEqual(passed_turns, turns)
        self.assertIsInstance(cfg, AISettings)
        self.assertTrue(cfg.chat_system_prompt.endswith(persistence.LIVE_STYLE_HINT))  # faqat jonli rejimda
        self.assertNotIn("live voice call", AISettings.load().chat_system_prompt)  # bazadagi prompt o'zgarmaydi

    @override_settings(LAPTOP_STT_SECRET="x" * 30, GROQ_API_KEY="g")
    def test_transcribe_pcm_uses_stt_router_with_wav(self):
        seen = {}

        def fake(path, mode, cfg):
            with open(path, "rb") as fh:
                seen["head"] = fh.read(4)
            seen["mode"] = mode
            return STTResult(text="hello there", duration=1.0, provider="laptop", elapsed_ms=300)

        with mock.patch("speaking.services.stt.router.LAPTOP.transcribe", side_effect=fake):
            result = persistence.transcribe_pcm(tone(1.0), 16000, self.conv)
        self.assertEqual(result.text, "hello there")
        self.assertEqual(seen, {"head": b"RIFF", "mode": "chat"})
        self.assertEqual(os.listdir(os.path.join(MEDIA, "tmp")), [])  # vaqtinchalik fayl o'chirildi


@override_settings(MEDIA_ROOT=MEDIA, LAPTOP_STT_SECRET="x" * 30, GROQ_API_KEY="g")
class LiveSttPreferenceTests(LiveBase):
    def test_cloud_first_uses_groq_then_laptop(self):
        from speaking.services.stt import router
        from speaking.services.stt.base import STTError

        path = os.path.join(MEDIA, "x.wav")
        audio.write_wav(path, tone(1.0), 16000)
        groq_ok = STTResult(text="groq", provider="groq", model="whisper-large-v3-turbo")
        with mock.patch("speaking.services.stt.groq.GroqWhisperProvider.transcribe", return_value=groq_ok),                 mock.patch("speaking.services.stt.router.LAPTOP.transcribe") as laptop:
            self.assertEqual(router.transcribe(path, "chat", prefer_cloud=True).provider, "groq")
            laptop.assert_not_called()
        with mock.patch("speaking.services.stt.groq.GroqWhisperProvider.transcribe", side_effect=STTError("down")),                 mock.patch("speaking.services.stt.router.LAPTOP.transcribe",
                           return_value=STTResult(text="lap", provider="laptop")):
            self.assertEqual(router.transcribe(path, "chat", prefer_cloud=True).provider, "laptop")


class LiveAudioTests(SimpleTestCase):
    def test_split_long_utterance(self):
        chunks = audio.split_pcm(tone(130.2), 16000, 60)
        self.assertEqual([round(len(c) / 16000, 1) for c in chunks], [60.0, 60.0, 10.2])
        chunks = audio.split_pcm(tone(60.3), 16000, 60)
        self.assertEqual(len(chunks), 1)  # 0.3 s qoldiq tashlanadi
        self.assertEqual(audio.split_pcm(np.zeros(0, dtype=np.int16), 16000, 60), [])

    def test_encode_for_storage(self):
        data, ext = audio.encode_for_storage(tone(1.0), 16000)
        self.assertIn(ext, ("ogg", "wav"))
        self.assertLess(len(data), 16000 * 2 + 100)
        data, ext = audio.encode_for_storage(tone(1.0, sr=44100), 44100)  # Opus bu chastotani qo'llamaydi
        self.assertEqual((ext, data[:4]), ("wav", b"RIFF"))

    def test_clean_transcript(self):
        self.assertEqual(audio.clean_transcript("  I   went  home ", 2.0), "I went home")
        self.assertEqual(audio.clean_transcript("Thank you.", 0.8), "")
        self.assertEqual(audio.clean_transcript("Thank you.", 3.0), "Thank you.")
        self.assertEqual(audio.clean_transcript("...", 3.0), "")

    def test_to_mono(self):
        stereo = np.array([100, 300, -100, -300], dtype=np.int16).tobytes()
        self.assertEqual(audio.to_mono_int16(stereo, 2).tolist(), [200, -200])


class LiveProtocolTests(SimpleTestCase):
    def test_encode(self):
        self.assertEqual(json.loads(protocol.state("listening")), {"type": "state", "state": "listening"})
        self.assertEqual(json.loads(protocol.transcript("ai", 2, "Oh, you went?")),
                         {"type": "transcript", "role": "ai", "turn": 2, "text": "Oh, you went?", "final": True})
        self.assertEqual(json.loads(protocol.limit(59.6)), {"type": "limit", "remaining_seconds": 60})
        self.assertEqual(json.loads(protocol.ended("idle")), {"type": "ended", "reason": "idle"})
        self.assertEqual(json.loads(protocol.saved()), {"type": "saved"})
        self.assertEqual(protocol.transcript("user", 1, "Men o'zbekman").decode(), '{"type":"transcript",'
                         '"role":"user","turn":1,"text":"Men o\'zbekman","final":true}')
        for bad in (lambda: protocol.state("sleeping"), lambda: protocol.ended("bored"),
                    lambda: protocol.transcript("bot", 1, "x")):
            self.assertRaises(ValueError, bad)

    def test_decode(self):
        self.assertTrue(protocol.is_end_request(b'{"type":"end"}'))
        self.assertTrue(protocol.is_end_request(protocol.end()))
        self.assertFalse(protocol.is_end_request(b'{"type":"state"}'))
        for bad in (b"\xff\xfe", b"not json", b"[1,2]", b'{"kind":"end"}', b""):
            self.assertIsNone(protocol.decode(bad))
        self.assertEqual(protocol.decode('{"type":"end","x":1}'), {"type": "end", "x": 1})

    def test_agent_state_mapping(self):
        self.assertEqual([protocol.map_agent_state(s) for s in
                          ("initializing", "listening", "thinking", "speaking", "idle", "away")],
                         ["connecting", "listening", "thinking", "speaking", "listening", None])


class LiveAdapterTests(SimpleTestCase):
    def test_turns_from_chat_ctx_and_message_building(self):
        from livekit.agents import llm

        from speaking.live.llm import turns_from_chat_ctx

        ctx = llm.ChatContext()
        ctx.add_message(role="system", content="instructions")
        ctx.add_message(role="assistant", content="Hi! Where did you go?")
        ctx.add_message(role="user", content="I goed to Paris")
        ctx.add_message(role="user", content="last summer")
        ctx.add_message(role="assistant", content="Oh, you went to Paris?", interrupted=True)
        ctx.add_message(role="user", content="   ")
        turns = turns_from_chat_ctx(ctx)
        self.assertEqual([(t.role, t.text) for t in turns],
                         [("ai", "Hi! Where did you go?"), ("user", "I goed to Paris"), ("user", "last summer"),
                          ("ai", "Oh, you went to Paris?")])
        messages = build_chat_messages(turns, 20, "Travel")
        self.assertEqual([m["role"] for m in messages], ["user", "assistant", "user", "assistant"])
        self.assertEqual(messages[2]["content"], "I goed to Paris\nlast summer")

    def test_split_for_tts(self):
        from speaking.live.llm import split_for_tts

        self.assertEqual(split_for_tts("Oh, nice! What did you do there?"), ["Oh, nice!", "What did you do there?"])
        long_first = ("That sounds like a really wonderful trip, and I can imagine the food was amazing too. "
                      "What did you enjoy most?")
        self.assertEqual(split_for_tts(long_first),
                         ["That sounds like a really wonderful trip,", "and I can imagine the food was amazing too.",
                          "What did you enjoy most?"])
        self.assertEqual(split_for_tts("  "), [])
        # birinchi gap: 2 so'zli bosh ham bo'linadi; keyingi uzun gap o'rtadagi vergulda
        self.assertEqual(split_for_tts("I haven't, not yet, though it's high on my list."),
                         ["I haven't,", "not yet, though it's high on my list."])
        later = ("Nice. Did you find a favourite restaurant in the old town, or was it more of a family thing at "
                 "home with everyone?")
        self.assertEqual(split_for_tts(later), [
            "Nice.", "Did you find a favourite restaurant in the old town,",
            "or was it more of a family thing at home with everyone?"])
        self.assertEqual(split_for_tts("Oh, you went to Samarkand last summer?"),
                         ["Oh, you went to Samarkand last summer?"])  # 7 so'z — bo'linmaydi

    def test_tutor_llm_stream(self):
        from livekit.agents import llm

        from speaking.live.llm import TutorLLM

        seen = {}

        async def reply(turns):
            seen["turns"] = [(t.role, t.text) for t in turns]
            return "Oh, you went to Paris? What did you see?"

        async def run():
            ctx = llm.ChatContext()
            ctx.add_message(role="user", content="I goed to Paris")
            out = []
            async with TutorLLM(reply).chat(chat_ctx=ctx) as stream:
                async for chunk in stream:
                    out.append(chunk.delta.content)
            return out

        self.assertEqual(asyncio.run(run()), ["Oh, you went to Paris? What did you see?"])
        self.assertEqual(seen["turns"], [("user", "I goed to Paris")])

    def test_router_stt_adapter(self):
        from livekit import rtc

        from speaking.live.stt import RouterSTT

        calls, saved = [], []

        async def transcribe(pcm, sr):
            calls.append(len(pcm) / sr)
            return STTResult(text=f" part {len(calls)} ", provider="groq", elapsed_ms=100)

        async def on_utterance(pcm, sr, result):
            saved.append((round(len(pcm) / sr, 1), result.text))

        async def run(seconds):
            stt = RouterSTT(transcribe=transcribe, on_utterance=on_utterance, max_utterance_seconds=10)
            pcm = tone(seconds)
            frame = rtc.AudioFrame(pcm.tobytes(), 16000, 1, len(pcm))
            event = await stt.recognize([frame])
            return event.alternatives[0].text

        self.assertEqual(asyncio.run(run(0.3)), "")  # juda qisqa — STT chaqirilmaydi
        self.assertEqual(calls, [])
        self.assertEqual(asyncio.run(run(14.0)), "part 1 part 2")  # 10 s dan uzun — ikki bo'lak
        self.assertEqual(saved, [(10.0, "part 1"), (4.0, "part 2")])

    def test_kokoro_tts_adapter(self):
        from speaking.live.tts import KokoroTTS, lang_for_voice

        class FakeEngine:
            def iter_synthesize(self, text, voice, speed, cancelled=None, stats=None):
                self.args = (text, voice, speed)
                yield tone(0.5, sr=24000)
                yield tone(0.25, sr=24000)

        engine = FakeEngine()

        async def run():
            tts = KokoroTTS(voice="bf_emma", speed=0.9, engine=engine)
            samples = 0
            async with tts.synthesize("Hello there.") as stream:
                async for ev in stream:
                    self.assertEqual(ev.frame.sample_rate, 24000)
                    samples += ev.frame.samples_per_channel
            return samples

        self.assertAlmostEqual(asyncio.run(run()), 18000, delta=480)  # emitter oxirgi kadrni to'ldirishi mumkin
        self.assertEqual(engine.args, ("Hello there.", "bf_emma", 0.9))
        self.assertEqual((lang_for_voice("bf_emma"), lang_for_voice("af_heart"), lang_for_voice("")),
                         ("b", "a", "a"))

    def test_conversation_id_from_job(self):
        from speaking.live.agent import conversation_id_from_job

        self.assertEqual(conversation_id_from_job('{"conversation_id": 12}', "conv-99"), 12)
        self.assertEqual(conversation_id_from_job("", "conv-99"), 99)
        self.assertIsNone(conversation_id_from_job("garbage", "room"))


class KokoroProcessTests(SimpleTestCase):
    """Bola jarayon protokoli (haqiqiy subprocess, lekin modelsiz: LIVE_TTS_FAKE=1 — so'z boshiga 0.2 s)."""

    def make(self, **env):
        from speaking.live.kokoro_engine import KokoroProcess

        proc = KokoroProcess(env={**os.environ, "LIVE_TTS_FAKE": "1", "LIVE_TTS_NICE": "0", **env})
        self.addCleanup(proc.stop)
        self.assertTrue(proc.wait_ready(60))
        return proc

    def test_synthesize_voice_and_errors(self):
        proc = self.make()
        stats = {}
        chunks = list(proc.iter_synthesize("one two three", "af_heart", 1.0, stats=stats))
        self.assertEqual(sum(len(c) for c in chunks), 3 * 4800)
        self.assertEqual(stats["engine"]["samples"], 3 * 4800)
        self.assertTrue(proc.check_voice("af_heart"))
        self.assertFalse(proc.check_voice("zz_missing"))
        with self.assertRaises(RuntimeError):
            proc.synthesize("FAIL", "af_heart")
        self.assertEqual(len(proc.synthesize("still works", "af_heart")), 2 * 4800)  # xatodan keyin ham ishlaydi

    def test_parse_cpus(self):
        from speaking.live.kokoro_engine import parse_cpus

        self.assertEqual(parse_cpus("1-3"), {1, 2, 3})
        self.assertEqual(parse_cpus("0, 2"), {0, 2})
        self.assertEqual(parse_cpus(""), set())
        self.assertEqual(parse_cpus("abc"), set())

    def test_restart_after_crash(self):
        proc = self.make()
        with self.assertRaises(RuntimeError):
            proc.synthesize("CRASH", "af_heart")
        self.assertEqual(len(proc.synthesize("back again", "af_heart")), 2 * 4800)
        self.assertEqual(proc.restarts, 1)

    def test_cancel(self):
        import threading

        proc = self.make(LIVE_TTS_FAKE_DELAY="0.2")
        cancelled = threading.Event()
        got = 0
        for _ in proc.iter_synthesize("a b c d e f g h", "af_heart", 1.0, cancelled):
            got += 1
            cancelled.set()
        self.assertEqual(got, 1)
        self.assertEqual(len(proc.synthesize("next", "af_heart")), 4800)  # bekor qilingan so'rov keyingisini buzmaydi


@override_settings(MEDIA_ROOT=MEDIA)
class LiveOpeningTests(SimpleTestCase):
    def test_opening_cache_and_frames(self):
        from speaking.live import call as call_mod

        class Engine:
            calls = []

            def synthesize(self, text, voice, speed):
                self.calls.append(text)
                return tone(0.3, sr=24000)

        live = call_mod.LiveCall.__new__(call_mod.LiveCall)
        live.cid = 1
        live._tasks = set()

        async def run():
            q = asyncio.Queue()
            live._opening_audio = q
            await live._prepare_opening("Hi there, nice to meet you! What's up?", "af_heart", 1.0, q)
            frames = await live._opening_frames()
            return [f async for f in frames]

        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ, {"HF_HOME": tmp}),                 mock.patch.object(call_mod.KokoroProcess, "get", return_value=Engine()):
            frames = asyncio.run(run())
            self.assertEqual(sum(f.samples_per_channel for f in frames), 2 * 7200)
            self.assertEqual(frames[0].sample_rate, 24000)
            self.assertEqual(len(Engine.calls), 2)
            frames = asyncio.run(run())  # ikkinchi marta — diskdagi keshdan, sintezsiz
            self.assertEqual(sum(f.samples_per_channel for f in frames), 2 * 7200)
            self.assertEqual(len(Engine.calls), 2)


class LiveServiceTests(LiveBase):
    def test_is_premium(self):
        self.assertTrue(live_service.is_premium(self.user))
        self.user.groups.clear()
        self.assertFalse(live_service.is_premium(self.user))
