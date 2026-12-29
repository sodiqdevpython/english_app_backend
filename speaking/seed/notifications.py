"""Bildirishnoma matnlarining boshlang'ich variantlari: tur -> [(sarlavha uz, sarlavha en, matn uz, matn en), ...].

Migratsiya (`0014_seed_notification_templates`) shularni bazaga yozadi; keyin ular panelda tahrirlanadi. Bazada biror
turning faol varianti qolmasa, `speaking.services.notify` shu yerdagi birinchi variantni ishlatadi.

O'rinlar: {name} — ism, {count} — takrorlanadigan so'zlar soni, {word} — inglizcha so'z, {band} — ball,
{diff} — ball farqi (ishorasiz), {title} — suhbat nomi.
"""

TEMPLATES = {
    "vocab_due": [
        ("«{word}» esingizdami?", "Still remember “{word}”?",
         "{count} ta so‘z sizni kutyapti. Takrorlashga bir necha daqiqa yetadi.",
         "Words waiting for you today: {count}. A few minutes is all it takes."),
        ("{name}, so‘zlar unutilmasin!", "{name}, don’t let them slip away!",
         "Bugun {count} ta so‘zni takrorlash vaqti keldi. «{word}»dan boshlaymizmi?",
         "Words due today: {count}. Shall we start with “{word}”?"),
        ("Takrorlash vaqti keldi", "Time for a quick review",
         "«{word}» xotirangizdan chiqib ketmoqchi. Bugungi takror: {count} ta so‘z.",
         "“{word}” is about to slip your mind. Due today: {count}."),
        ("3 daqiqangiz bormi?", "Got 3 minutes?",
         "{count} ta so‘zni hozir takrorlasangiz, ertaga eslash osonroq bo‘ladi. Birinchisi — «{word}».",
         "Review today’s words now and tomorrow gets easier. Due: {count}. First up: “{word}”."),
        ("«{word}» nima degani edi?", "What did “{word}” mean again?",
         "O‘zingizni tekshirib ko‘ring — bugun {count} ta so‘z takrorlanadi.",
         "Check yourself — {count} to review today."),
    ],
    "word_ready": [
        ("«{word}» tayyor!", "“{word}” is ready!",
         "Ma’nosi, misollari va rasmlari bilan — ochib ko‘ring.",
         "Meaning, examples and pictures — take a look."),
        ("So‘zingiz tayyor bo‘ldi", "Your word is ready",
         "{name}, «{word}» so‘zini endi lug‘atingizga qo‘shishingiz mumkin.",
         "{name}, you can now add “{word}” to your words."),
    ],
    "report_first": [
        ("Birinchi natijangiz tayyor!", "Your first result is in!",
         "«{title}» bo‘yicha ballingiz: {band}. Tahlilni ko‘ring.",
         "You scored {band} in “{title}”. See the full breakdown."),
        ("Boshlanishi yaxshi, {name}!", "Off to a good start, {name}!",
         "Birinchi suhbatingiz baholandi: {band}. Endi shu natijani birga yaxshilab boramiz.",
         "Your first conversation scored {band}. Let’s build on it from here."),
    ],
    "report_up": [
        ("Tabriklaymiz, ballingiz oshdi!", "Congrats — your score went up!",
         "«{title}»: {band} — odatdagi natijangizdan {diff} ball yuqori. Shunday davom eting!",
         "“{title}”: {band}, that’s {diff} above your recent average. Keep it up!"),
        ("Zo‘r natija, {name}!", "Great result, {name}!",
         "Bu safar {band} oldingiz — o‘sish +{diff}. Mehnatingiz ko‘rinib turibdi.",
         "You got {band} this time, up {diff}. Your practice is paying off."),
    ],
    "report_same": [
        ("Hisobot tayyor", "Your report is ready",
         "«{title}»: {band}. Barqaror natija — keyingi qadamlar tahlilda.",
         "“{title}”: {band}. Steady work — see your next steps in the report."),
        ("Barqaror ketyapsiz", "Holding steady",
         "Ballingiz {band} — odatdagi darajangizda. Xatolar tahlilini ko‘rib, bir pog‘ona ko‘tarilamiz.",
         "You scored {band}, right at your usual level. Check the feedback to move up a step."),
    ],
    "report_down": [
        ("Hisobot tayyor", "Your report is ready",
         "Bu safar {band}. Har kun bir xil bo‘lmaydi — tahlilni ko‘rib, keyingisida qaytarib olamiz.",
         "{band} this time. Not every day is the same — check the feedback and bounce back next time."),
        ("Hechqisi yo‘q, {name}", "No worries, {name}",
         "«{title}» biroz qiyin keldi: {band}. Qayerda qoqilganingizni ko‘ring — keyingi suhbat osonroq bo‘ladi.",
         "“{title}” was a tough one: {band}. See where it slipped — the next talk will be easier."),
    ],
}

# Ball qo'yilmagan hisobot (o'quvchi gapirmagan) va noma'lum tur uchun umumiy matn.
GENERIC = ("Hisobot tayyor!", "Your report is ready!",
           "«{title}» bo‘yicha natijalaringizni ko‘ring.", "See your results for “{title}”.")
