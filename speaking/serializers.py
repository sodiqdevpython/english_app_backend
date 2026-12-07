from rest_framework import serializers

from .models import Conversation, Device, Report, Topic, Turn


class TopicSerializer(serializers.ModelSerializer):
    cover_image = serializers.SerializerMethodField()

    class Meta:
        model = Topic
        fields = ["id", "title_en", "title_uz", "description_uz", "level", "cover_image", "duration_minutes", "order"]

    def get_cover_image(self, obj):
        if not obj.cover_image:
            return None
        request = self.context.get("request")
        url = obj.cover_image.url
        return request.build_absolute_uri(url) if request else url


class TurnSerializer(serializers.ModelSerializer):
    class Meta:
        model = Turn
        fields = ["id", "order", "role", "text", "created_at"]


class UserTurnSerializer(serializers.ModelSerializer):
    class Meta:
        model = Turn
        fields = ["id", "order", "role", "text", "audio_seconds", "stt_provider", "created_at"]


def _scores(conversation):
    report = getattr(conversation, "report", None)
    if report is None:
        return None
    return {
        "grammar": report.grammar_score,
        "vocabulary": report.vocabulary_score,
        "pronunciation": report.pronunciation_score,
        "fluency": report.fluency_score,
    }


class ConversationListSerializer(serializers.ModelSerializer):
    topic = TopicSerializer(read_only=True)
    scores = serializers.SerializerMethodField()

    class Meta:
        model = Conversation
        fields = ["id", "topic", "mode", "status", "started_at", "ended_at", "total_audio_seconds", "scores"]

    def get_scores(self, obj):
        try:
            return _scores(obj)
        except Report.DoesNotExist:
            return None


class ConversationDetailSerializer(ConversationListSerializer):
    turns = TurnSerializer(many=True, read_only=True)
    has_report = serializers.SerializerMethodField()

    class Meta(ConversationListSerializer.Meta):
        fields = ConversationListSerializer.Meta.fields + ["turns", "has_report"]

    def get_has_report(self, obj):
        return Report.objects.filter(conversation=obj).exists()


class ConversationCreateSerializer(serializers.Serializer):
    topic_id = serializers.IntegerField()
    mode = serializers.ChoiceField(choices=Conversation.Mode.choices, default=Conversation.Mode.A)

    def validate_topic_id(self, value):
        if not Topic.objects.filter(pk=value, is_active=True).exists():
            raise serializers.ValidationError("Mavzu topilmadi yoki faol emas.")
        return value


class DeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Device
        fields = ["token", "platform"]


class LiveTokenSerializer(serializers.Serializer):
    conversation_id = serializers.IntegerField()
