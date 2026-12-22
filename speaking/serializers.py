from rest_framework import serializers

from .models import Conversation, Device, Report, Topic, Turn
from .services import ielts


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
        fields = ["id", "order", "role", "part", "text", "created_at"]


class UserTurnSerializer(serializers.ModelSerializer):
    class Meta:
        model = Turn
        fields = ["id", "order", "role", "part", "text", "audio_seconds", "stt_provider", "created_at"]


def _report(conversation):
    try:
        return conversation.report
    except Report.DoesNotExist:
        return None


class ConversationListSerializer(serializers.ModelSerializer):
    topic = TopicSerializer(read_only=True)
    title = serializers.CharField(source="title_uz", read_only=True)
    band = serializers.SerializerMethodField()
    parts = serializers.SerializerMethodField()
    scores = serializers.SerializerMethodField()

    class Meta:
        model = Conversation
        fields = ["id", "kind", "title", "topic", "mode", "status", "started_at", "ended_at", "total_audio_seconds",
                  "band", "parts", "scores"]

    def get_band(self, obj):
        """Umumiy IELTS ball (hisobot tayyor bo'lsa)."""
        report = _report(obj)
        return report.overall_band if report else None

    def get_parts(self, obj):
        """IELTS: baholangan qismlar ([1, 2, 3])."""
        report = _report(obj)
        return [p.get("part") for p in (report.content or {}).get("parts", [])] if report else []

    def get_scores(self, obj):
        """Eski (0-100) baholar: eski ilovalar va eski hisobotlar uchun."""
        report = _report(obj)
        if report is None:
            return None
        return {
            "grammar": report.grammar_score,
            "vocabulary": report.vocabulary_score,
            "fluency": report.fluency_score,
        }


class ConversationDetailSerializer(ConversationListSerializer):
    turns = TurnSerializer(many=True, read_only=True)
    has_report = serializers.SerializerMethodField()
    ielts = serializers.SerializerMethodField()

    class Meta(ConversationListSerializer.Meta):
        fields = ConversationListSerializer.Meta.fields + ["turns", "has_report", "ielts"]

    def get_has_report(self, obj):
        return Report.objects.filter(conversation=obj).exists()

    def get_ielts(self, obj):
        return ielts.state(obj)


class ConversationCreateSerializer(serializers.Serializer):
    """`kind` — "free" yoki "ielts". Eski ilovalar `topic_id` yuboradi (mavzuli erkin suhbat)."""

    kind = serializers.ChoiceField(choices=Conversation.Kind.choices, required=False)
    topic_id = serializers.IntegerField(required=False)
    mode = serializers.ChoiceField(choices=Conversation.Mode.choices, default=Conversation.Mode.A)

    def validate_topic_id(self, value):
        if not Topic.objects.filter(pk=value, is_active=True).exists():
            raise serializers.ValidationError("Mavzu topilmadi yoki faol emas.")
        return value

    def validate(self, attrs):
        if not attrs.get("kind") and not attrs.get("topic_id"):
            raise serializers.ValidationError({"kind": "Suhbat turi ko'rsatilmadi (free yoki ielts)."})
        return attrs


class DeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Device
        fields = ["token", "platform"]


class LiveTokenSerializer(serializers.Serializer):
    conversation_id = serializers.IntegerField()
