"""Faollik hisobi (kunlik daqiqalar, streak, haftalik grafik) — barcha modullar uchun yagona kirish nuqtasi.

Boshqa ilovalar faqat shu funksiyani chaqiradi:
    from learning.services.activity import record_activity
    record_activity(user, "vocab_review", seconds=95, count=1)

kind: "lesson_video" | "task" | "lesson_completed" | "vocab_review" | "shadowing" | "speaking_ai"
count: so'zlar soni (vocab_review), tugatilgan darslar (lesson_completed) yoki shadowing sessiyalari (shadowing).
Implementatsiyani `learning` ilovasi yozadi (DailyActivity modeli bilan). Bu fayl imzoni belgilaydi.
"""


def record_activity(user, kind: str, seconds: float = 0, count: int = 0, at=None) -> None:
    from learning.services import activity_impl

    activity_impl.record_activity(user, kind, seconds=seconds, count=count, at=at)
