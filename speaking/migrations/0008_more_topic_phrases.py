from django.db import migrations


def add_more_phrases(apps, schema_editor):
    """Mavzu lug'ati ikki baravar: har mavzuga yana 10 ta so'z va 5 ta ibora (jami 20 + 10).

    Faqat yangi qatorlar va faqat bor mavzularga qo'shiladi — admin tahrirlagan eski so'zlarga tegilmaydi.
    Yangi o'rnatilgan bazada 0007 hammasini yuklab bo'lgan, bu yerda hech narsa qo'shilmaydi.
    """
    from speaking.seed import loader

    loader.load_topics(
        apps.get_model("speaking", "IeltsTopic"),
        apps.get_model("speaking", "PracticeTopic"),
        apps.get_model("speaking", "PracticePhrase"),
        additions_only=True,
    )


class Migration(migrations.Migration):

    dependencies = [
        ("speaking", "0007_practice_topics_and_hints"),
    ]

    operations = [
        migrations.RunPython(add_more_phrases, migrations.RunPython.noop),
    ]
