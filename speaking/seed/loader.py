"""Mavzu bo'yicha mashq bankini (`topic_bank`) bazaga yuklaydi.

`0007` migratsiyasi va `python manage.py seed_ielts` chaqiradi; keyin hammasi admin'da tahrirlanadi.
"""

WORD, COLLOCATION = "word", "collocation"


def load_topics(bank_model, topic_model, phrase_model):
    """Mashq mavzulari va so'zlarini qo'shadi; bor mavzu va so'zlar o'zgartirilmaydi.

    Mavzu IELTS bazasidagi yozuvga (`bank`) nomi bo'yicha bog'lanadi: Part 1 — Part 1 mavzusi, Part 2 va 3 —
    kartochka. Bazada shu nomli yozuv bo'lmasa (admin o'chirgan), mavzu tashlab ketiladi.
    (yaratilgan mavzular, yaratilgan so'zlar) qaytaradi.
    """
    from . import topic_bank

    made_topics = made_phrases = 0
    for part, topics in ((1, topic_bank.PART1), (2, topic_bank.PART2), (3, topic_bank.PART3)):
        for order, item in enumerate(topics):
            bank = bank_model.objects.filter(part=1 if part == 1 else 2, title=item["bank"]).first()
            if bank is None:
                continue
            topic, created = topic_model.objects.get_or_create(
                part=part, bank=bank,
                defaults={"title": item["title"], "title_uz": item["title_uz"], "order": order},
            )
            made_topics += created
            have = set(phrase_model.objects.filter(topic=topic).values_list("text", flat=True))
            for kind, rows in ((WORD, item["words"]), (COLLOCATION, item["collocations"])):
                for n, (text, meaning_uz) in enumerate(rows):
                    if text not in have:
                        phrase_model.objects.create(topic=topic, kind=kind, text=text, meaning_uz=meaning_uz,
                                                    order=n)
                        made_phrases += 1
    return made_topics, made_phrases
