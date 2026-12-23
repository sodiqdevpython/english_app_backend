from rest_framework import serializers

from .lang import tr
from .models import Conversation, Device, PracticeTopic, Report, Topic, Turn
from .services import hints, ielts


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
    """`vocab` — shu gapda ishlatilgan maslahat so'zlar ([{"text", "meaning_uz", "match"}]): AI gapida ilova so'zni
    ajratib tarjimasini ko'rsatadi, o'quvchi gapida esa "ishlatdingiz" deb belgilaydi. Suhbatning maslahat so'zlari
    serializer kontekstida (`hints`) beriladi."""

    vocab = serializers.SerializerMethodField()

    class Meta:
        model = Turn
        fields = ["id", "order", "role", "part", "text", "vocab", "created_at"]

    def get_vocab(self, obj):
        return hints.find_used(obj.text, self.context.get("hints"))


class UserTurnSerializer(TurnSerializer):
    class Meta:
        model = Turn
        fields = ["id", "order", "role", "part", "text", "vocab", "audio_seconds", "stt_provider", "created_at"]


class PracticeTopicBriefSerializer(serializers.ModelSerializer):
    class Meta:
        model = PracticeTopic
        fields = ["id", "part", "title", "title_uz"]


class PracticeTopicSerializer(serializers.ModelSerializer):
    """Mavzular ro'yxati: nechta savol, kartochka (Part 2), so'z va collocation'lar, o'quvchining oxirgi natijasi."""

    questions = serializers.SerializerMethodField()
    cue_card = serializers.SerializerMethodField()
    words = serializers.SerializerMethodField()
    collocations = serializers.SerializerMethodField()
    times = serializers.SerializerMethodField()
    band = serializers.SerializerMethodField()

    class Meta:
        model = PracticeTopic
        fields = ["id", "part", "title", "title_uz", "questions", "cue_card", "words", "collocations", "times", "band"]

    def get_questions(self, obj):
        return ielts.topic_question_count(obj)

    def get_cue_card(self, obj):
        return obj.bank.cue_card if obj.part == 2 else ""

    def _phrases(self, obj):
        cache = self.context.setdefault("_phrases", {})
        if obj.pk not in cache:
            cache[obj.pk] = hints.topic_phrases(obj)
        return cache[obj.pk]

    def get_words(self, obj):
        return self._phrases(obj)["words"]

    def get_collocations(self, obj):
        return self._phrases(obj)["collocations"]

    def get_times(self, obj):
        """O'quvchi shu mavzuni necha marta yakunlagan."""
        return (self.context.get("results") or {}).get(obj.pk, {}).get("times", 0)

    def get_band(self, obj):
        """Shu mavzudagi oxirgi natija (IELTS band) yoki null."""
        return (self.context.get("results") or {}).get(obj.pk, {}).get("band")


def _report(conversation):
    try:
        return conversation.report
    except Report.DoesNotExist:
        return None


class ConversationListSerializer(serializers.ModelSerializer):
    topic = TopicSerializer(read_only=True)
    practice_topic = PracticeTopicBriefSerializer(read_only=True)
    title = serializers.CharField(source="title_local", read_only=True)
    band = serializers.SerializerMethodField()
    parts = serializers.SerializerMethodField()
    scores = serializers.SerializerMethodField()

    class Meta:
        model = Conversation
        fields = ["id", "kind", "title", "topic", "practice_topic", "mode", "status", "started_at", "ended_at",
                  "total_audio_seconds", "band", "parts", "scores"]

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
    turns = serializers.SerializerMethodField()
    has_report = serializers.SerializerMethodField()
    ielts = serializers.SerializerMethodField()
    hints = serializers.SerializerMethodField()

    class Meta(ConversationListSerializer.Meta):
        fields = ConversationListSerializer.Meta.fields + ["turns", "has_report", "ielts", "hints"]

    def get_turns(self, obj):
        return TurnSerializer(obj.turns.all(), many=True, context={"hints": obj.hints}).data

    def get_hints(self, obj):
        """Suhbat paytida ko'rsatiladigan so'zlar: mavzu so'zlari, collocation'lar va o'quvchining o'z so'zlari."""
        saved = obj.hints or {}
        return {group: saved.get(group) or [] for group in hints.GROUPS}

    def get_has_report(self, obj):
        return Report.objects.filter(conversation=obj).exists()

    def get_ielts(self, obj):
        return ielts.state(obj)


class ConversationCreateSerializer(serializers.Serializer):
    """`kind` — "free", "ielts" yoki "topic" (`practice_topic_id` bilan). Eski ilovalar `topic_id` yuboradi."""

    kind = serializers.ChoiceField(choices=Conversation.Kind.choices, required=False)
    topic_id = serializers.IntegerField(required=False)
    practice_topic_id = serializers.IntegerField(required=False)
    mode = serializers.ChoiceField(choices=Conversation.Mode.choices, default=Conversation.Mode.A)

    def validate_topic_id(self, value):
        if not Topic.objects.filter(pk=value, is_active=True).exists():
            raise serializers.ValidationError(tr("Mavzu topilmadi yoki faol emas.",
                                                 "The topic was not found or is not active."))
        return value

    def validate(self, attrs):
        if not attrs.get("kind") and not attrs.get("topic_id"):
            raise serializers.ValidationError({"kind": tr(
                "Suhbat turi ko'rsatilmadi (free, ielts yoki topic).",
                "The conversation kind is missing (free, ielts or topic).")})
        if attrs.get("kind") == Conversation.Kind.TOPIC:
            topic = PracticeTopic.objects.filter(
                pk=attrs.get("practice_topic_id"), is_active=True, bank__is_active=True
            ).select_related("bank").first()
            if topic is None:
                raise serializers.ValidationError({"practice_topic_id": tr(
                    "Mavzu topilmadi yoki faol emas.", "The topic was not found or is not active.")})
            attrs["practice_topic"] = topic
        return attrs


class DeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Device
        fields = ["token", "platform"]


class LiveTokenSerializer(serializers.Serializer):
    conversation_id = serializers.IntegerField()
