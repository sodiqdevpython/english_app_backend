"""learning Celery vazifalari."""
from celery import shared_task


@shared_task(ignore_result=True)
def send_vocab_reminders():
    """Kunlik lug'at eslatmasi (har 10 daqiqada, config.settings.CELERY_BEAT_SCHEDULE)."""
    from learning.services import reminders

    return reminders.send_vocab_reminders()
