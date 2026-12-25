from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.urls import path
from rest_framework import serializers, status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from accounts import views

User = get_user_model()


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(write_only=True, min_length=6)
    first_name = serializers.CharField(max_length=150, required=False, allow_blank=True, default="")

    def validate_username(self, value):
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError("Bu foydalanuvchi nomi band.")
        return value

    def validate_password(self, value):
        validate_password(value)
        return value


class RegisterView(APIView):
    permission_classes = [AllowAny]
    throttle_classes = [AnonRateThrottle]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        first_name = (data.get("first_name") or "").strip() or data["username"]
        user = User.objects.create_user(username=data["username"], password=data["password"], first_name=first_name)
        return Response({"id": user.id, "username": user.username, "first_name": user.first_name},
                        status=status.HTTP_201_CREATED)


urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("token/", TokenObtainPairView.as_view(), name="token"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    # Telegram bot kodi orqali kirish (docs/API_auth.md)
    path("telegram/webhook/", views.TelegramWebhookView.as_view(), name="telegram-webhook"),
    path("telegram/verify/", views.TelegramVerifyView.as_view(), name="telegram-verify"),
    path("telegram/check/", views.TelegramCheckView.as_view(), name="telegram-check"),
    path("telegram/register/", views.TelegramRegisterView.as_view(), name="telegram-register"),
    path("telegram/link/", views.TelegramLinkView.as_view(), name="telegram-link"),
    path("account/", views.AccountView.as_view(), name="account"),
]
