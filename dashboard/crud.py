"""Reyestrdagi (`dashboard.resources`) har bir bo'lim uchun umumiy ro'yxat / qidiruv / filtr / CRUD API."""
import copy
import csv
import datetime
import decimal
import json
import re

from django.contrib.auth import get_user_model
from django.core.exceptions import FieldDoesNotExist
from django.core.validators import FileExtensionValidator
from django.db import IntegrityError, models, transaction
from django.db.models import F, ProtectedError, Q
from django.db.models.functions import TruncDate
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import serializers, status
from rest_framework.exceptions import ParseError, PermissionDenied, ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView

from . import errors
from .permissions import IsStaff, can, require
from .resources import IMAGE_EXTENSIONS, MAX_IMAGE_BYTES, REGISTRY, Resource
from .services import audit

User = get_user_model()
PAGE_SIZE, MAX_PAGE_SIZE, EXPORT_LIMIT, OPTIONS_LIMIT = 20, 100, 20_000, 30
CHART_DAYS, TOP = 30, 8


# ---------------------------------------------------------------- ko'rinish


def label_of(obj) -> str:
    if isinstance(obj, User):
        return f"{obj.first_name} (@{obj.username})" if obj.first_name else f"@{obj.username}"
    return str(obj)


def resource_for(model):
    if model is User:
        return "users"
    return next((r.key for r in REGISTRY.values() if r.model is model), None)


def plain(value):
    if isinstance(value, decimal.Decimal):
        return float(value)
    if isinstance(value, float):
        return round(value, 4)
    if isinstance(value, models.Model):
        return {"id": value.pk, "label": label_of(value)}
    if isinstance(value, models.fields.files.FieldFile):
        return value.url if value else None
    return value


def field_value(obj, name, resource):
    if name in resource.extra:
        getter = resource.extra[name][2]
        return plain(getter(obj) if getter else getattr(obj, name))
    model_field = resource.model._meta.get_field(name)
    if model_field.many_to_many:
        return [plain(item) for item in getattr(obj, name).all()]
    return plain(getattr(obj, name))


def row(obj, resource, names):
    data = {"id": obj.pk, "_label": label_of(obj)}
    for name in names:
        data[name] = field_value(obj, name, resource)
    return data


def _choices(model_field):
    return [{"value": value, "label": str(label)} for value, label in (model_field.flatchoices or []) if value != ""]


def field_type(model_field) -> str:
    if model_field.many_to_many:
        return "m2m"
    if model_field.is_relation:
        return "fk"
    if model_field.choices:
        return "choice"
    for cls, name in ((models.FileField, "image"), (models.JSONField, "json"), (models.BooleanField, "boolean"),
                      (models.DateTimeField, "datetime"), (models.DateField, "date"), (models.TextField, "textarea"),
                      ((models.FloatField, models.DecimalField), "decimal"), (models.IntegerField, "number")):
        if isinstance(model_field, cls):
            return name
    return "text"


# Modelda verbose_name berilmagan maydonlar: Django ularni inglizcha nomidan yasaydi.
LABELS = {
    "audio_seconds": "Audio (s)", "consecutive_failures": "Ketma-ket xatolar", "conversation": "Suhbat",
    "cost_usd": "Narxi ($)", "created_at": "Vaqt", "date": "Sana", "down_since": "O'chgan vaqti",
    "input_tokens": "Kirish tokenlari", "is_up": "Ishlayapti", "kind": "Turi", "last_check": "Oxirgi tekshiruv",
    "last_error": "Oxirgi xato", "last_up": "Oxirgi ishlagan vaqti", "latency_ms": "Javob vaqti (ms)",
    "name": "Nomi", "output_tokens": "Chiqish tokenlari", "platform": "Platforma", "provider": "Provayder",
    "purpose": "Maqsadi", "success": "Muvaffaqiyatli", "topic": "Mavzu", "updated_at": "Yangilangan",
    "user": "Foydalanuvchi",
}


def label_for(f) -> str:
    text = re.sub(r" (\(JSON\)|\[\{.*\}\])$", "", str(f.verbose_name))
    if text == f.name.replace("_", " ") and f.name in LABELS:
        return LABELS[f.name]
    return text[:1].upper() + text[1:]


def describe(name, resource) -> dict:
    if name in resource.extra:
        label, kind, _ = resource.extra[name]
        return {"name": name, "label": label, "type": kind, "sortable": name in resource.annotate}
    f = resource.model._meta.get_field(name)
    data = {"name": name, "label": label_for(f), "type": field_type(f),
            "sortable": not f.many_to_many and not isinstance(f, (models.FileField, models.JSONField))}
    if f.choices:
        data["choices"] = _choices(f)
    if f.is_relation:
        data["relation"] = resource_for(f.related_model)
    return data


def describe_form(name, resource) -> dict:
    f = resource.model._meta.get_field(name)
    default = None
    if f.has_default() and not f.is_relation:
        default = plain(f.get_default())
    required = not f.blank and not f.has_default() and not isinstance(f, models.BooleanField)
    return {**describe(name, resource), "required": required, "help": str(f.help_text or ""), "default": default,
            "nullable": f.null, "max_length": getattr(f, "max_length", None),
            "widget": resource.widgets.get(name)}


def resolve(model, path):
    """'task__lesson__course' -> oxirgi maydon."""
    parts = path.split("__")
    for i, part in enumerate(parts):
        f = model._meta.get_field(part)
        if i < len(parts) - 1:
            model = f.related_model
    return f


def describe_filter(path, resource) -> dict:
    f = resolve(resource.model, path)
    data = {"name": path, "label": label_for(f), "type": field_type(f)}
    if f.is_relation:
        data["relation"] = resource_for(f.related_model)
    elif f.choices:
        data["choices"] = _choices(f)
    elif data["type"] != "boolean":
        values = resource.model.objects.exclude(**{path: ""}).order_by(path).values_list(path, flat=True).distinct()
        data["type"] = "choice"
        data["choices"] = [{"value": v, "label": str(v)} for v in values[:50] if v is not None]
    return data


# ---------------------------------------------------------------- yozish


class UploadField(serializers.FileField):
    """Kontent rasmlari: SVG ham mumkin (Django'ning ImageField tekshiruvi SVG'ni rad etadi)."""

    default_validators = [FileExtensionValidator(IMAGE_EXTENSIONS)]

    def to_internal_value(self, data):
        upload = super().to_internal_value(data)
        if upload.size > MAX_IMAGE_BYTES:
            raise ValidationError(f"Rasm {MAX_IMAGE_BYTES // 1024 // 1024} MB dan oshmasligi kerak.")
        return upload


def serializer_class(resource):
    class ResourceSerializer(serializers.ModelSerializer):
        serializer_field_mapping = {**serializers.ModelSerializer.serializer_field_mapping,
                                    models.ImageField: UploadField, models.FileField: UploadField}

        class Meta:
            model = resource.model
            fields = resource.form

        def validate(self, attrs):
            if resource.clean:
                attrs = resource.clean(attrs, self.instance)
            probe = copy.copy(self.instance) if self.instance else resource.model()
            meta = resource.model._meta
            plain_names = [n for n in attrs if not meta.get_field(n).many_to_many]
            for name in plain_names:
                setattr(probe, name, attrs[name])
            probe.clean()
            for name in plain_names:  # clean() JSON'ni tozalab qaytarishi mumkin (savol mazmuni)
                if isinstance(meta.get_field(name), models.JSONField):
                    attrs[name] = getattr(probe, name)
            return attrs

    return ResourceSerializer


def read_payload(request):
    """JSON yoki multipart ({_data: JSON, <maydon>: fayl}) -> (qiymatlar, tozalanadigan fayl maydonlari uchun ham)."""
    if request.FILES or "_data" in request.data:
        try:
            data = json.loads(request.data.get("_data") or "{}")
        except (TypeError, ValueError):
            raise ParseError from None
        if isinstance(data, dict):
            data.update({name: upload for name, upload in request.FILES.items()})
    else:
        data = request.data
    if not isinstance(data, dict):
        raise ParseError
    return dict(data)


def save(resource, request, instance=None):
    data = read_payload(request)
    cleared = []
    for name in resource.form:
        f = resource.model._meta.get_field(name)
        if isinstance(f, models.FileField) and name in data and not data[name]:
            data.pop(name)
            if not f.blank:
                raise ValidationError({name: ["Fayl majburiy."]})
            cleared.append(name)
    serializer = serializer_class(resource)(instance, data=data, partial=instance is not None)
    serializer.is_valid(raise_exception=True)
    try:
        with transaction.atomic():
            obj = serializer.save(**{name: "" for name in cleared})
            changed = ", ".join(label_for(resource.model._meta.get_field(n)) for n in data if n in resource.form)
            audit.log(request.user, obj, "change" if instance else "add", changed if instance else "")
    except IntegrityError:
        raise errors.Conflict("Bunday yozuv allaqachon bor yoki bog'langan ma'lumotlarga zid.") from None
    return obj


# ---------------------------------------------------------------- so'rovlar


def get_resource(key) -> Resource:
    try:
        return REGISTRY[key]
    except KeyError:
        raise Http404 from None


def queryset(resource):
    return (resource.model.objects.filter(**resource.base).select_related(*resource.select)
            .prefetch_related(*resource.prefetch).annotate(**resource.annotate))


def _filter_value(f, raw):
    if isinstance(f, models.BooleanField):
        return {"true": True, "false": False, "null": None}.get(raw.lower())
    return raw


def filtered(resource, params):
    """Qidiruv va filtrlar alohida quyi so'rovda: join'lar `Count` ustunlarini ko'paytirib yubormaydi."""
    base = resource.model.objects.filter(**resource.base)
    touched = False
    for path in resource.filters:
        raw = params.get(path)
        if raw in (None, ""):
            continue
        f = resolve(resource.model, path)
        try:
            if raw == "null" and f.null:
                base = base.filter(**{f"{path}__isnull": True})
            else:
                base = base.filter(**{path: _filter_value(f, raw)})
        except (ValueError, TypeError):
            raise ValidationError({path: ["Noto'g'ri qiymat."]}) from None
        touched = True
    query = (params.get("q") or "").strip()[:100]
    if query and resource.search:
        condition = Q()
        for path in resource.search:
            condition |= Q(**{f"{path}__icontains": query})
        base = base.filter(condition)
        touched = True
    qs = queryset(resource)
    return qs.filter(pk__in=base.order_by().values("pk")) if touched else qs


ORDER_ALIASES = {("conversations", "band"): "report__overall_band"}


def ordered(resource, qs, raw):
    name = (raw or "").lstrip("-")
    if name and name in resource.list:
        column = ORDER_ALIASES.get((resource.key, name), name)
        if column in resource.annotate or "__" in column or _is_column(resource.model, column):
            expr = F(column).desc(nulls_last=True) if raw.startswith("-") else F(column).asc(nulls_last=True)
            return qs.order_by(expr, "-pk")
    return qs.order_by(*resource.ordering)


def _is_column(model, name):
    try:
        return not model._meta.get_field(name).many_to_many
    except FieldDoesNotExist:
        return False


def paginate(request, qs, render):
    def number(name, default, high):
        try:
            return min(max(int(request.query_params.get(name, default)), 1), high)
        except (TypeError, ValueError):
            return default

    size = number("page_size", PAGE_SIZE, MAX_PAGE_SIZE)
    total = qs.count()
    pages = max(1, -(-total // size))
    page = min(number("page", 1, 10**7), pages)
    items = qs[(page - 1) * size:page * size]
    return Response({"count": total, "page": page, "pages": pages, "page_size": size,
                     "results": [render(obj) for obj in items]})


def _csv_cell(value):
    if isinstance(value, dict):
        value = value.get("label", json.dumps(value, ensure_ascii=False))
    elif isinstance(value, list):
        value = ", ".join(str(v.get("label") if isinstance(v, dict) else v) for v in value)
    if isinstance(value, datetime.datetime):
        value = timezone.localtime(value).strftime("%Y-%m-%d %H:%M:%S")
    if isinstance(value, bool):
        value = "ha" if value else "yo'q"
    if isinstance(value, str) and value[:1] in ("=", "+", "-", "@", "\t", "\r"):
        value = "'" + value  # Excel formulasi sifatida bajarilib ketmasin
    return "" if value is None else value


def csv_response(filename, headers, rows):
    response = HttpResponse(content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = f'attachment; filename="{filename}.csv"'
    response.write("\ufeff")  # Excel UTF-8 ni tanishi uchun
    writer = csv.writer(response)
    writer.writerow(headers)
    writer.writerows([[_csv_cell(v) for v in values] for values in rows])
    return response


# ---------------------------------------------------------------- view'lar


def permissions_for(user, resource) -> dict:
    return {"view": can(user, "view", resource.model),
            "add": resource.create and resource.editable and can(user, "add", resource.model),
            "change": resource.editable and can(user, "change", resource.model),
            "delete": resource.delete and can(user, "delete", resource.model)}


class StaffView(APIView):
    permission_classes = [IsStaff]


class ResourceIndexView(StaffView):
    def get(self, request):
        return Response([
            {"key": r.key, "label": r.title, "group": r.group, "singleton": r.singleton,
             "can": permissions_for(request.user, r)}
            for r in REGISTRY.values() if can(request.user, "view", r.model)
        ])


class ResourceMetaView(StaffView):
    def get(self, request, key):
        r = get_resource(key)
        require(request.user, "view", r.model)
        return Response({
            "key": r.key, "label": r.title, "singular": str(r.model._meta.verbose_name), "group": r.group,
            "singleton": r.singleton, "seeded": r.seeded, "searchable": bool(r.search),
            "can": permissions_for(request.user, r),
            "columns": [describe(n, r) for n in r.list],
            "form": [describe_form(n, r) for n in r.form],
            "readonly": [describe(n, r) for n in (r.readonly if r.editable else [*r.list, *r.readonly])],
            "filters": [describe_filter(p, r) for p in r.filters],
            "children": [{"resource": k, "field": f, "label": REGISTRY[k].title} for k, f in r.children
                         if can(request.user, "view", REGISTRY[k].model)],
            "chart": r.chart is not None,
            "actions": [{"key": k, "label": a.label, "confirm": a.confirm, "tone": a.tone}
                        for k, a in r.actions.items()] if can(request.user, "change", r.model) else [],
        })


class ResourceListView(StaffView):
    def get(self, request, key):
        r = get_resource(key)
        require(request.user, "view", r.model)
        qs = ordered(r, filtered(r, request.query_params), request.query_params.get("ordering"))
        if any(r.model._meta.get_field(n).many_to_many for n in r.list if n not in r.extra):
            qs = qs.prefetch_related(*[n for n in r.list if n not in r.extra and r.model._meta.get_field(n).many_to_many])
        return paginate(request, qs, lambda obj: row(obj, r, r.list))

    def post(self, request, key):
        r = get_resource(key)
        if not (r.create and r.editable):
            raise PermissionDenied
        require(request.user, "add", r.model)
        obj = save(r, request)
        return Response(detail(r, obj.pk), status=status.HTTP_201_CREATED)


def _group_labels(f, keys) -> dict:
    """Taqsimotdagi qiymatlar nomi: tanlov, ha/yo'q, bog'langan yozuv yoki qiymatning o'zi."""
    if f.is_relation:
        found = f.related_model.objects.in_bulk([k for k in keys if k is not None])
        return {k: found[k].first_name or found[k].username if isinstance(found.get(k), User)
                else label_of(found[k]) if k in found else "—" for k in keys}
    if isinstance(f, models.BooleanField):
        words = {True: "Ha", False: "Yo'q", None: "Noma'lum"}
        return {k: words[k] for k in keys}
    choices = dict(f.flatchoices or [])
    return {k: str(choices.get(k, k if k not in ("", None) else "—")) for k in keys}


class ResourceChartView(StaffView):
    """Ro'yxat ustidagi grafik (o'sha qidiruv va filtrlar bilan): oxirgi 30 kun va taqsimot, yoki eng kattalari."""

    def get(self, request, key):
        r = get_resource(key)
        require(request.user, "view", r.model)
        if r.chart is None:
            raise Http404
        qs = filtered(r, request.query_params).order_by()
        if r.chart[0] == "top":
            name = r.chart[1]
            rows = [o for o in qs.order_by(f"-{name}", "pk")[:TOP] if getattr(o, name)]
            return Response({"kind": "top", "label": r.extra[name][0],
                             "items": [{"id": o.pk, "label": label_of(o), "value": getattr(o, name)} for o in rows]})
        time_field, group, *measure = r.chart
        today = timezone.localdate()
        first = today - datetime.timedelta(days=CHART_DAYS - 1)
        f = r.model._meta.get_field(time_field)
        if isinstance(f, models.DateTimeField):
            start = timezone.make_aware(datetime.datetime.combine(first, datetime.time.min))
            day = TruncDate(time_field, tzinfo=timezone.get_current_timezone())
        else:
            start, day = first, F(time_field)
        qs = qs.filter(**{f"{time_field}__gte": start})
        # select/annotate join'lari yig'indini ko'paytirmasin: faqat id'lar olinib, toza so'rovda sanaladi
        clean = r.model.objects.filter(pk__in=qs.values("pk")).annotate(_day=day).order_by()
        value = models.Sum(measure[0]) if measure else models.Count("pk")
        days = {row["_day"]: row["_v"] for row in clean.values("_day").annotate(_v=value)}
        groups = list(clean.values(group).annotate(_v=value).order_by("-_v")[:TOP])
        group_field = r.model._meta.get_field(group)
        labels = _group_labels(group_field, [g[group] for g in groups])
        unit = "usd" if measure and measure[0].endswith("_usd") else "minutes" if measure else "count"
        scale = (lambda v: round(float(v or 0) / 60, 1)) if unit == "minutes" else (lambda v: float(v or 0))
        return Response({
            "kind": "days", "unit": unit, "label": label_for(group_field), "field": group,
            "total": scale(sum(v or 0 for v in days.values())),
            "days": [{"date": (d := first + datetime.timedelta(days=i)).isoformat(), "value": scale(days.get(d))}
                     for i in range(CHART_DAYS)],
            "items": [{"id": str(g[group]), "label": labels[g[group]], "value": scale(g["_v"])} for g in groups if g["_v"]],
        })


class ResourceExportView(StaffView):
    def get(self, request, key):
        r = get_resource(key)
        require(request.user, "view", r.model)
        qs = ordered(r, filtered(r, request.query_params), request.query_params.get("ordering"))[:EXPORT_LIMIT]
        headers = ["ID"] + [describe(n, r)["label"] for n in r.list]
        return csv_response(r.key, headers, ([obj.pk] + [field_value(obj, n, r) for n in r.list] for obj in qs))


class ResourceOptionsView(StaffView):
    """Bog'lanish maydonlari uchun qidiruvli ro'yxat: [{id, label}]."""

    def get(self, request, key):
        r = get_resource(key)
        require(request.user, "view", r.model)
        qs = filtered(r, {"q": request.query_params.get("q")}).order_by(*r.ordering)[:OPTIONS_LIMIT]
        return Response([{"id": obj.pk, "label": label_of(obj)} for obj in qs])


def detail(r, pk):
    obj = r.model.load() if r.singleton else get_object_or_404(queryset(r), pk=pk)
    names = dict.fromkeys([*r.form, *r.readonly, *(r.list if not r.singleton else [])])
    data = row(obj, r, names)
    if r.key == "questions":
        data["_task_type"] = obj.task.type
    return data


class ResourceDetailView(StaffView):
    def get(self, request, key, pk):
        r = get_resource(key)
        require(request.user, "view", r.model)
        return Response(detail(r, pk))

    def patch(self, request, key, pk):
        r = get_resource(key)
        if not r.editable:
            raise PermissionDenied
        require(request.user, "change", r.model)
        instance = r.model.load() if r.singleton else get_object_or_404(r.model, pk=pk)
        save(r, request, instance)
        return Response(detail(r, pk))

    def delete(self, request, key, pk):
        r = get_resource(key)
        delete_objects(r, request, r.model.objects.filter(pk=get_object_or_404(r.model, pk=pk).pk))
        return Response(status=status.HTTP_204_NO_CONTENT)


def delete_objects(r, request, qs):
    if not r.delete:
        raise PermissionDenied
    require(request.user, "delete", r.model)
    try:
        with transaction.atomic():
            objects = list(qs)
            for obj in objects:
                audit.log(request.user, obj, "delete")
                if r.on_delete:
                    r.on_delete(obj)
                else:
                    obj.delete()
    except ProtectedError:
        raise errors.Conflict from None
    return len(objects)


class ResourceActionView(StaffView):
    """Tanlangan yozuvlar ustida ommaviy amal: {"action": "...", "ids": [...]}; "delete" — o'chirish."""

    def post(self, request, key):
        r = get_resource(key)
        ids = request.data.get("ids")
        name = request.data.get("action")
        if not isinstance(ids, list) or not 0 < len(ids) <= 500 or not all(isinstance(i, int) for i in ids):
            raise ValidationError({"ids": ["1 tadan 500 tagacha yozuv tanlang."]})
        qs = r.model.objects.filter(pk__in=ids)
        if name == "delete":
            return Response({"detail": f"{delete_objects(r, request, qs)} ta yozuv o'chirildi."})
        action = r.actions.get(name)
        if action is None:
            raise Http404
        require(request.user, "change", r.model)
        targets = list(qs)
        message = action.run(qs, request)
        for obj in targets:
            audit.log(request.user, obj, "change", action.label)
        return Response({"detail": message})
