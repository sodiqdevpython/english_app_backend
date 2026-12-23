from django.contrib import admin

from .models import TelegramAccount

# LoginCode ataylab ro'yxatga olinmagan: kirish kodlari admin'da ko'rinmasligi kerak.


@admin.register(TelegramAccount)
class TelegramAccountAdmin(admin.ModelAdmin):
    list_display = ["user", "telegram_id", "username", "created_at"]
    search_fields = ["user__username", "user__first_name", "telegram_id", "username"]
    autocomplete_fields = ["user"]
    list_select_related = ["user"]
