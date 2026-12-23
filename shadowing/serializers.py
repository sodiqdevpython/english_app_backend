"""Kiruvchi ma'lumotlarni tekshirish. Javoblar services/catalog.py dagi lug'atlar bilan quriladi."""
from rest_framework import serializers

from speaking.lang import tr

EVENT_TYPES = ("segment_listened", "segment_repeated", "replay", "recorded")
MAX_EVENTS = 200
MAX_CLIENT_SECONDS = 2 * 60 * 60


class ProgressSerializer(serializers.Serializer):
    current_segment_index = serializers.IntegerField(min_value=1)
    completed_segments = serializers.IntegerField(min_value=0)


class SessionCreateSerializer(serializers.Serializer):
    video_id = serializers.IntegerField()


class EventSerializer(serializers.Serializer):
    type = serializers.ChoiceField(choices=EVENT_TYPES)
    segment_index = serializers.IntegerField(min_value=1)
    at = serializers.DateTimeField(required=False)


class EventsSerializer(serializers.Serializer):
    events = EventSerializer(many=True, allow_empty=True)
    speed = serializers.FloatField(required=False, min_value=0.5, max_value=2.0)

    def validate_events(self, value):
        if len(value) > MAX_EVENTS:
            raise serializers.ValidationError(tr(f"Bir so'rovda ko'pi bilan {MAX_EVENTS} ta hodisa yuboriladi.",
                                                 f"At most {MAX_EVENTS} events can be sent in one request."))
        return value


class CompleteSerializer(serializers.Serializer):
    seconds = serializers.IntegerField(required=False, min_value=0, max_value=MAX_CLIENT_SECONDS)
