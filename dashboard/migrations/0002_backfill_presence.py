"""Mavjud foydalanuvchilarning oxirgi faolligini bor ma'lumotlardan tiklaydi (keyin uni dashboard.auth yozib boradi)."""
from django.db import migrations
from django.db.models import Max

SOURCES = [("speaking", "Conversation", "started_at"), ("learning", "LessonProgress", "last_opened_at"),
           ("learning", "TaskAttempt", "started_at"), ("vocab", "ReviewSession", "created_at"),
           ("vocab", "UserWord", "saved_at"), ("vocab", "RecentSearch", "searched_at"),
           ("shadowing", "ShadowingSession", "started_at")]


def forwards(apps, schema_editor):
    User = apps.get_model("auth", "User")
    Presence = apps.get_model("dashboard", "UserPresence")
    seen = {pk: max(joined, login or joined) for pk, joined, login in
            User.objects.values_list("pk", "date_joined", "last_login")}
    for app, model, column in SOURCES:
        rows = apps.get_model(app, model).objects.order_by().values_list("user").annotate(at=Max(column))
        for user_id, at in rows:
            if at and user_id in seen and at > seen[user_id]:
                seen[user_id] = at
    Presence.objects.bulk_create([Presence(user_id=pk, last_seen=at) for pk, at in seen.items()],
                                 ignore_conflicts=True, batch_size=1000)


class Migration(migrations.Migration):
    dependencies = [
        ("dashboard", "0001_user_presence"),
        ("auth", "0012_alter_user_first_name_max_length"),
        ("learning", "0002_userprofile_level_changed_at"),
        ("shadowing", "0001_initial"),
        ("speaking", "0011_report_band_allowance"),
        ("vocab", "0001_initial"),
    ]
    operations = [migrations.RunPython(forwards, migrations.RunPython.noop)]
