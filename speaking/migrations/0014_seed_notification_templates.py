from django.db import migrations


def seed_templates(apps, schema_editor):
    """Bildirishnoma matnlarining boshlang'ich variantlari. Jadvalda biror qator bo'lsa (qayta ishga tushirilgan
    migratsiya), hech narsa qo'shilmaydi — panelda tahrirlangan matnlarga tegilmaydi."""
    from speaking.seed.notifications import TEMPLATES

    Template = apps.get_model("speaking", "NotificationTemplate")
    if Template.objects.exists():
        return
    Template.objects.bulk_create([
        Template(kind=kind, title_uz=title_uz, title_en=title_en, body_uz=body_uz, body_en=body_en)
        for kind, variants in TEMPLATES.items()
        for title_uz, title_en, body_uz, body_en in variants
    ])


class Migration(migrations.Migration):

    dependencies = [
        ("speaking", "0013_notifications"),
    ]

    operations = [
        migrations.RunPython(seed_templates, migrations.RunPython.noop),
    ]
