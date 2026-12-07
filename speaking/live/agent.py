"""LiveKit agent worker: `python -m speaking.live.agent start`.

- agent_name = "lingvo-tutor" (explicit dispatch: token ichidagi RoomAgentDispatch orqali chaqiriladi);
- ish oqimlarda (THREAD executor); Kokoro esa alohida bola jarayonda (kokoro_engine), barcha qo'ng'iroqlar
  uni bo'lishadi — agent jarayonida torch yuklanmaydi, audio sikli va VAD CPU/GIL uchun to'qnashmaydi;
- bir vaqtdagi qo'ng'iroqlar soni LIVE_MAX_CONCURRENT_CALLS bilan cheklanadi;
- LiveKit'ga LIVEKIT_INTERNAL_URL (masalan ws://livekit:7880) orqali ulanadi, bo'lmasa LIVEKIT_URL.
"""
import json
import logging
import os
import sys
import time

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django  # noqa: E402

django.setup()

from django.conf import settings  # noqa: E402
from livekit.agents import AgentServer, JobContext, JobExecutorType, JobProcess, cli  # noqa: E402

from speaking.live import protocol  # noqa: E402
from speaking.live.call import LiveCall, load_vad  # noqa: E402
from speaking.live.kokoro_engine import DEFAULT_VOICE, KokoroProcess  # noqa: E402

logger = logging.getLogger("speaking.live")


def _load(server: AgentServer) -> float:
    return min(1.0, len(server.active_jobs) / max(1, settings.LIVE_MAX_CONCURRENT_CALLS))


server = AgentServer(
    job_executor_type=JobExecutorType.THREAD,
    num_idle_processes=1,
    load_fnc=_load,
    load_threshold=0.99,
    initialize_process_timeout=300.0,
    shutdown_process_timeout=45.0,
    drain_timeout=int(os.environ.get("LIVE_DRAIN_TIMEOUT", "25")),
    port=int(os.environ.get("LIVE_AGENT_HTTP_PORT", "8081")),
)


def prewarm(proc: JobProcess) -> None:
    proc.userdata["vad"] = load_vad()
    KokoroProcess.get().start()


server.setup_fnc = prewarm


def conversation_id_from_job(metadata: str, room_name: str) -> int | None:
    try:
        cid = json.loads(metadata or "{}").get("conversation_id")
        if cid:
            return int(cid)
    except (ValueError, TypeError, AttributeError):
        pass
    if room_name.startswith("conv-") and room_name[5:].isdigit():
        return int(room_name[5:])
    return None


@server.rtc_session(agent_name=protocol.AGENT_NAME)
async def entrypoint(ctx: JobContext) -> None:
    cid = conversation_id_from_job(ctx.job.metadata, ctx.job.room.name)
    if cid is None:
        logger.error("Dispatch metadata'da conversation_id yo'q (xona %s)", ctx.job.room.name)
        return
    await ctx.connect()
    call = LiveCall(ctx, cid, vad=ctx.proc.userdata.get("vad"))
    await call.run()


def preload() -> None:
    """Worker ro'yxatdan o'tishidan oldin Kokoro jarayonini ishga tushirib, ovozlarni "isitib" olamiz."""
    from speaking.models import AISettings

    started = time.perf_counter()
    voice = DEFAULT_VOICE
    try:
        voice = AISettings.load().live_tts_voice or DEFAULT_VOICE
    except Exception:
        logger.warning("AISettings o'qilmadi, standart ovoz bilan isitamiz", exc_info=True)
    engine = KokoroProcess.get(warm_voices=(voice, DEFAULT_VOICE))
    engine.start()
    load_vad()
    try:  # birinchi Claude so'rovi sekin bo'lmasin (anthropic importi va klient)
        from speaking.services.llm.claude import get_client

        get_client()
    except Exception:
        logger.warning("Claude klientini oldindan yaratib bo'lmadi", exc_info=True)
    if not engine.wait_ready():
        logger.error("Kokoro jarayoni tayyor bo'lmadi — birinchi qo'ng'iroqda qayta uriniladi")
    logger.info("Modellar tayyor: %.1f s", time.perf_counter() - started)


def main() -> None:
    url = settings.LIVEKIT_INTERNAL_URL or settings.LIVEKIT_URL
    if not (url and settings.LIVEKIT_API_KEY and settings.LIVEKIT_API_SECRET):
        sys.exit("LIVEKIT_INTERNAL_URL/LIVEKIT_URL, LIVEKIT_API_KEY va LIVEKIT_API_SECRET kerak")
    # CLI LIVEKIT_URL'ni o'qiydi: agent ichki manzilga ulansin (ommaviy wss emas)
    os.environ["LIVEKIT_URL"] = url
    os.environ["LIVEKIT_API_KEY"] = settings.LIVEKIT_API_KEY
    os.environ["LIVEKIT_API_SECRET"] = settings.LIVEKIT_API_SECRET
    if len(sys.argv) > 1 and sys.argv[1] in ("start", "dev"):
        # agent jarayoni (audio, VAD, WebRTC) Kokoro'ning yadrolariga tushmasin — LiveKit oqimlaridan oldin
        from speaking.live.kokoro_engine import pin_to_cpus

        pin_to_cpus("LIVE_AGENT_CPUS")
        preload()
    # livekit CLI o'z log handlerini o'rnatadi — Django'ning konsol handleri loglarni ikki marta yozmasin
    logging.getLogger().handlers.clear()
    cli.run_app(server)


if __name__ == "__main__":
    main()
