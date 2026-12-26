"""Suhbatni o'chirish: audio fayllar bilan; bugungi vaqti kunlik limitda qoladi (ilovadagi o'chirish bilan bir xil)."""
from django.db import transaction

from speaking.models import Conversation
from speaking.services import usage


def delete_conversation(conversation):
    with transaction.atomic():
        conversation = Conversation.objects.select_for_update().get(pk=conversation.pk)
        usage.carry(conversation.user, conversation=conversation)
        for turn in conversation.turns.all():
            if turn.audio:
                turn.audio.delete(save=False)
        conversation.delete()
