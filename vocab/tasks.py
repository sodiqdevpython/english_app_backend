"""Lug'at Celery vazifalari (standart "celery" navbati). Endpointlar Claude'ni kutmaydi — hammasi shu yerda."""
import logging

from celery import shared_task

logger = logging.getLogger(__name__)


@shared_task(acks_late=True, soft_time_limit=600, time_limit=660)
def run_generation_job(job_id):
    from vocab.models import GenerationJob
    from vocab.services import dictionary

    job = GenerationJob.objects.select_related("user").filter(pk=job_id).first()
    if job is not None:
        dictionary.run_job(job)


@shared_task(acks_late=True, soft_time_limit=180, time_limit=240)
def generate_story(story_id):
    from vocab.models import Story
    from vocab.services import story as story_service

    story = Story.objects.select_related("session__user").filter(pk=story_id).first()
    if story is not None and story.status == Story.Status.PENDING:
        story_service.generate_for(story)


@shared_task(acks_late=True, soft_time_limit=600, time_limit=660)
def ensure_sense_content(sense_id, user_id=None):
    from django.contrib.auth import get_user_model

    from vocab.models import Sense
    from vocab.services import content
    from vocab.services.ai.client import AIError

    sense = Sense.objects.filter(pk=sense_id).first()
    if sense is None:
        return
    user = get_user_model().objects.filter(pk=user_id).first() if user_id else None
    try:
        content.ensure_sense_content(sense, user=user)
    except AIError as exc:
        logger.warning("Ma'no kontenti yaratilmadi (sense=%s): %s", sense_id, exc)


@shared_task(acks_late=True, soft_time_limit=300, time_limit=360)
def generate_personal_scenario(sense_id, interest, user_id=None):
    from django.contrib.auth import get_user_model

    from vocab.models import Sense
    from vocab.services import content

    sense = Sense.objects.filter(pk=sense_id).first()
    if sense is not None:
        user = get_user_model().objects.filter(pk=user_id).first() if user_id else None
        content.ensure_personal_scenario(sense, interest, user=user)


@shared_task(soft_time_limit=300, time_limit=360)
def sync_packs():
    """Har daqiqada: yangi tayyor so'zlar bo'lsa, lug'atga qo'shadi (rasmlarni o'zi chizadi, AI chaqirilmaydi)."""
    from vocab.services import packs

    result = packs.sync()
    if result.get("loaded") or result.get("pending"):
        logger.info("So'z to'plamlari: %s", result)
