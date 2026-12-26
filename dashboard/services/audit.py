"""Paneldagi o'zgarishlar Django'ning standart jurnaliga (admin LogEntry) yoziladi: /admin/ tarixi bilan umumiy."""
from django.contrib.admin.models import ADDITION, CHANGE, DELETION, LogEntry
from django.contrib.contenttypes.models import ContentType

FLAGS = {"add": ADDITION, "change": CHANGE, "delete": DELETION}


def log(user, obj, action, message=""):
    LogEntry.objects.create(
        user_id=user.pk,
        content_type_id=ContentType.objects.get_for_model(obj, for_concrete_model=False).pk,
        object_id=str(obj.pk),
        object_repr=str(obj)[:200],
        action_flag=FLAGS[action],
        change_message=message,
    )
