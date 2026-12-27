"""Speaking tahlili: kim qancha gapirdi, kim o'syapti yoki pasayapti, qayerda ko'p xato qilyapti.

O'lchov birligi — o'quvchining O'ZI gapirgan vaqti (Conversation.total_audio_seconds, suhbat boshlangan kunga yoziladi)
va hisobotdagi IELTS band. O'sish kalendar bo'yicha emas, baholangan suhbatlar bo'yicha o'lchanadi: davrdagi birinchi
va oxirgi bir nechta suhbat o'rtachasi solishtiriladi — kam mashq qiladigan o'quvchida ham natija chiqadi, bitta
omadli suhbat esa rasmni buzmaydi.
"""
import re
from collections import Counter, defaultdict
from datetime import timedelta
from difflib import SequenceMatcher
from statistics import mean

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.db.models import Avg, Count, Q, Sum
from django.db.models.functions import ExtractHour, ExtractIsoWeekDay
from django.utils import timezone

from speaking.models import Conversation, Report, Turn

User = get_user_model()

GROWTH_DAYS = 90  # ro'yxat va bosh sahifadagi o'sish shu davrda o'lchanadi
GROUP = 5  # "avval" va "hozir" — ko'pi bilan shuncha suhbat o'rtachasi
MIN_GRADED = 4  # bundan kam baholangan suhbatda o'sish haqida xulosa qilinmaydi
STEP = 0.3  # shundan kichik farq — barqaror
ACTIVE_DAYS = 7  # shuncha kun gapirmagan (undan oldin gapirib yurgan) o'quvchi — "to'xtab qolgan"
STOPPED_DAYS = 37
MAX_REPORTS = 2000  # matnli tahlil uchun olinadigan oxirgi hisobotlar
CACHE_SECONDS = 300
CRITERIA = {"coherence": "fluency_score", "lexical": "vocabulary_score", "grammar": "grammar_score"}


def day_start(days_ago=0):
    from .stats import start_of

    return start_of(timezone.localdate() - timedelta(days=days_ago))


def _round(value, digits=1):
    return round(value, digits) if value is not None else None


def percent_to_band(score):
    """Hisobotdagi 0-100 baho banddan yasalgan (report.band_to_percent) — qaytarib bandga aylantiriladi."""
    return round(score * 9 / 100 * 2) / 2 if score else None


# ---------------------------------------------------------------- o'sish


def compare(first, last, digits=1, step=STEP, good_up=True):
    """{before, now, delta, trend}: trend — up (yaxshilandi) | down (yomonlashdi) | flat."""
    if first is None or last is None:
        return None
    before, now = round(first, digits), round(last, digits)
    delta = round(now - before, digits)
    trend = "flat" if abs(delta) < step else "up" if (delta > 0) == good_up else "down"
    return {"before": before, "now": now, "delta": delta, "trend": trend}


def edges(items):
    """Vaqt bo'yicha tartiblangan ro'yxatning boshi va oxiri (kesishmaydi). Kam bo'lsa — None."""
    if len(items) < MIN_GRADED:
        return None
    size = min(GROUP, len(items) // 2)
    return items[:size], items[-size:]


def growth(bands):
    """[(vaqt, band), ...] -> compare() natijasi yoki None."""
    pair = edges(bands)
    return compare(mean(b for _, b in pair[0]), mean(b for _, b in pair[1])) if pair else None


def bands_by_user(days=GROWTH_DAYS, user_ids=None):
    rows = Report.objects.filter(overall_band__isnull=False)
    if days:
        rows = rows.filter(conversation__started_at__gte=day_start(days - 1))
    if user_ids is not None:
        rows = rows.filter(conversation__user__in=user_ids)
    result = defaultdict(list)
    for user, at, band in rows.order_by("conversation__started_at").values_list(
            "conversation__user", "conversation__started_at", "overall_band"):
        result[user].append((at, band))
    return result


def current_band(bands):
    """Hozirgi daraja: oxirgi suhbatlar o'rtachasi."""
    return round(mean(b for _, b in bands[-GROUP:]), 1) if bands else None


def stopped_user_ids():
    """Yaqinda gapirib yurgan, lekin oxirgi haftada umuman gapirmaganlar."""
    recent = Conversation.objects.filter(started_at__gte=day_start(ACTIVE_DAYS - 1), total_audio_seconds__gt=0)
    before = Conversation.objects.filter(started_at__gte=day_start(STOPPED_DAYS - 1), total_audio_seconds__gt=0)
    return before.exclude(user__in=recent.values("user")).values("user")


def person(user_id, username, first_name):
    return {"id": user_id, "username": username, "name": first_name or username}


def people(ids):
    return {u["id"]: person(u["id"], u["username"], u["first_name"])
            for u in User.objects.filter(pk__in=ids).values("id", "username", "first_name")}


def growth_board(limit=6):
    """Hamma o'quvchilar o'sishi: nechta o'smoqda / barqaror / pasaymoqda, eng katta o'zgarishlar, to'xtab qolganlar."""
    data = bands_by_user()
    rated = {user: g for user, bands in data.items() if (g := growth(bands))}
    ranked = sorted(rated.items(), key=lambda item: item[1]["delta"], reverse=True)
    up = [r for r in ranked if r[1]["trend"] == "up"][:limit]
    down = [r for r in ranked[::-1] if r[1]["trend"] == "down"][:limit]
    stopped = (Conversation.objects.filter(user__in=stopped_user_ids(), total_audio_seconds__gt=0,
                                           started_at__gte=day_start(STOPPED_DAYS - 1))
               .values("user").annotate(seconds=Sum("total_audio_seconds")).order_by("-seconds"))
    idle = list(stopped[:limit])
    last = dict(Conversation.objects.filter(user__in=[r["user"] for r in idle]).order_by("started_at")
                .values_list("user", "started_at"))
    names = people([u for u, _ in up + down] + [r["user"] for r in idle])
    counts = Counter(g["trend"] for g in rated.values())
    return {
        "days": GROWTH_DAYS, "counts": {t: counts[t] for t in ("up", "flat", "down")},
        "unrated": len(data) - len(rated),
        "up": [{**names[u], **g} for u, g in up], "down": [{**names[u], **g} for u, g in down],
        "stopped": [{**names[r["user"]], "minutes": round(r["seconds"] / 60, 1), "last_at": last[r["user"]],
                     "band": current_band(data.get(r["user"], []))} for r in idle],
        "stopped_count": stopped.count(),
    }


# ---------------------------------------------------------------- bugun kim qancha gapirdi

RANGES = {"today": (0, 1), "yesterday": (1, 1), "week": (6, 7), "month": (29, 30)}  # (necha kun oldindan, uzunligi)


def _totals(start, end):
    talks = Conversation.objects.filter(started_at__gte=start, started_at__lt=end, total_audio_seconds__gt=0)
    agg = talks.aggregate(s=Sum("total_audio_seconds"), n=Count("id"), users=Count("user", distinct=True),
                          band=Avg("report__overall_band"))
    return {"minutes": round((agg["s"] or 0) / 60, 1), "conversations": agg["n"], "learners": agg["users"],
            "band": _round(agg["band"])}


def leaders(name, limit=50):
    ago, length = RANGES[name]
    start = day_start(ago)
    end = day_start(ago - length)
    # Bugun hali tugamagan: kecha bilan solishtirish adolatli bo'lishi uchun kechaning ham shu vaqtigacha olinadi
    now = timezone.now()
    previous_end = now - timedelta(days=length) if end > now else start
    rows = list(
        Conversation.objects.filter(started_at__gte=start, started_at__lt=end, total_audio_seconds__gt=0)
        .values("user", "user__username", "user__first_name")
        .annotate(seconds=Sum("total_audio_seconds"), n=Count("id"), band=Avg("report__overall_band"),
                  live=Count("id", filter=Q(status=Conversation.Status.ACTIVE)))
        .order_by("-seconds")[:limit])
    earlier = dict(Report.objects.filter(conversation__user__in=[r["user"] for r in rows], overall_band__isnull=False,
                                         conversation__started_at__lt=start)
                   .filter(conversation__started_at__gte=start - timedelta(days=GROWTH_DAYS))
                   .order_by().values_list("conversation__user").annotate(a=Avg("overall_band")))
    return {
        "range": name, "now": _totals(start, end),
        "previous": _totals(day_start(ago + length), previous_end),
        "learners": [{
            **person(r["user"], r["user__username"], r["user__first_name"]), "minutes": round(r["seconds"] / 60, 1),
            "conversations": r["n"], "live": r["live"] > 0, "band": _round(r["band"]),
            "usual": compare(earlier.get(r["user"]), r["band"]),
        } for r in rows],
    }


# ---------------------------------------------------------------- xatolar

WORD = re.compile(r"[a-z]+(?:'[a-z]+)*")


def words_of(text):
    return WORD.findall((text or "").lower().replace("’", "'"))


def patterns_of(error):
    """Xatodagi aniq o'zgarish: ("replace", "go", "went"), ("missing", "", "the"), ("extra", "to", "")."""
    wrong, right = words_of(error.get("original")), words_of(error.get("corrected"))
    changes = []
    for tag, a, b, c, d in SequenceMatcher(None, wrong, right, autojunk=False).get_opcodes():
        if tag == "equal" or b - a > 3 or d - c > 3:
            continue
        kind = {"replace": "replace", "insert": "missing", "delete": "extra"}[tag]
        changes.append((kind, " ".join(wrong[a:b]), " ".join(right[c:d])))
    return changes if len(changes) <= 4 else []  # gap butunlay qayta yozilgan — naqsh chiqarib bo'lmaydi


def errors_of(content):
    return [e for e in (content or {}).get("errors") or [] if isinstance(e, dict)]


def _pattern(key, n, example, **more):
    kind, wrong, right = key
    return {"kind": kind, "wrong": wrong, "right": right, "n": n, "original": example.get("original") or "",
            "corrected": example.get("corrected") or "", "explanation": example.get("explanation_uz") or "", **more}


# ---------------------------------------------------------------- umumiy tahlil


def _bucket(day, days):
    """Qisqa davr kunma-kun, uzuni haftama-hafta (dushanbadan) ko'rsatiladi."""
    return day if days <= 31 else day - timedelta(days=day.weekday())


def buckets(first, last, days):
    step = 1 if days <= 31 else 7
    day, result = _bucket(first, days), []
    while day <= last:
        result.append(day)
        day += timedelta(days=step)
    return result


def _band_shares(start, end=None):
    rows = Report.objects.filter(conversation__started_at__gte=start, overall_band__isnull=False)
    if end:
        rows = rows.filter(conversation__started_at__lt=end)
    return dict(rows.order_by().values_list("overall_band").annotate(n=Count("id")))


def _criteria_series(start, days):
    sums = defaultdict(lambda: defaultdict(list))
    rows = Report.objects.filter(conversation__started_at__gte=start, overall_band__isnull=False).values_list(
        "conversation__started_at", "overall_band", *CRITERIA.values())
    for at, band, *scores in rows:
        group = sums[_bucket(timezone.localtime(at).date(), days)]
        group["band"].append(band)
        for key, score in zip(CRITERIA, scores):
            if (value := percent_to_band(score)) is not None:
                group[key].append(value)
    return [{"date": day.isoformat(), "n": len(sums[day]["band"]),
             **{k: _round(mean(sums[day][k]), 2) if sums[day][k] else None for k in ("band", *CRITERIA)}}
            for day in buckets(timezone.localdate() - timedelta(days=days - 1), timezone.localdate(), days)]


EFFORT = [(0, 5), (5, 10), (10, 20), (20, 40), (40, None)]  # haftasiga necha daqiqa gapiradi


def _practice_effect():
    """Ko'proq gapirgan ko'proq o'sadimi: haftalik daqiqa bo'yicha guruhlarning o'rtacha o'sishi."""
    data = {u: b for u, b in bands_by_user().items() if len(b) >= MIN_GRADED}
    seconds = dict(Conversation.objects.filter(user__in=data, started_at__gte=day_start(GROWTH_DAYS - 1)).order_by()
                   .values_list("user").annotate(s=Sum("total_audio_seconds")))
    groups = defaultdict(list)
    for user, bands in data.items():
        weeks = max(1.0, (timezone.now() - bands[0][0]).days / 7)
        weekly = seconds.get(user, 0) / 60 / weeks
        index = next(i for i, (_, high) in enumerate(EFFORT) if high is None or weekly < high)
        groups[index].append(growth(bands)["delta"])
    return [{"low": low, "high": high, "n": len(groups[i]), "delta": _round(mean(groups[i]), 2) if groups[i] else None}
            for i, (low, high) in enumerate(EFFORT)]


def _funnel():
    counts = dict(Conversation.objects.filter(total_audio_seconds__gt=0).order_by().values_list("user")
                  .annotate(n=Count("id")))
    learners = User.objects.filter(is_staff=False).count()
    return [{"key": "signup", "n": max(learners, len(counts))},
            *({"key": str(least), "n": sum(n >= least for n in counts.values())} for least in (1, 3, 10, 30))]


def analysis(days):
    key = f"dashboard:speaking:{days}:{timezone.localdate()}"
    data = cache.get(key)
    if data is None:
        data = _analysis(days)
        cache.set(key, data, CACHE_SECONDS)
    return data


def _analysis(days):
    start, before = day_start(days - 1), day_start(2 * days - 1)
    now = timezone.now()
    talks = Conversation.objects.filter(started_at__gte=start, total_audio_seconds__gt=0)
    tz = timezone.get_current_timezone()
    hours = (talks.annotate(d=ExtractIsoWeekDay("started_at", tzinfo=tz), h=ExtractHour("started_at", tzinfo=tz))
             .order_by().values("d", "h").annotate(s=Sum("total_audio_seconds"), n=Count("id")))
    answers = Turn.objects.filter(conversation__in=talks, role=Turn.Role.USER).aggregate(
        n=Count("id"), avg=Avg("audio_seconds"))
    current, previous = _band_shares(start), _band_shares(before, start)
    topics = [
        {"id": r["practice_topic"], "title": r["practice_topic__title"], "part": r["practice_topic__part"], "n": r["n"],
         "learners": r["users"], "band": _round(r["band"])}
        for r in talks.filter(practice_topic__isnull=False).order_by()
        .values("practice_topic", "practice_topic__title", "practice_topic__part")
        .annotate(n=Count("id"), users=Count("user", distinct=True), band=Avg("report__overall_band")).order_by("-n")
    ]
    graded = [t for t in topics if t["band"] is not None and t["n"] >= 3]

    contents = (Report.objects.filter(conversation__started_at__gte=start, overall_band__isnull=False)
                .order_by("-created_at").values_list("content", "conversation__user")[:MAX_REPORTS])
    types, patterns, examples, who, parts, analysed = Counter(), Counter(), {}, defaultdict(set), defaultdict(list), 0
    for content, user in contents.iterator():
        analysed += 1
        content = content if isinstance(content, dict) else {}
        for error in errors_of(content):
            types[error.get("type") or "grammar"] += 1
            for pattern in patterns_of(error):
                patterns[pattern] += 1
                who[pattern].add(user)
                examples.setdefault(pattern, error)
        for part in content.get("parts") or []:
            if isinstance(part, dict) and part.get("part") and part.get("band"):
                parts[part["part"]].append(part["band"])
    return {
        "days": days, "now": _totals(start, now), "previous": _totals(before, start),
        "answer_seconds": _round(answers["avg"]), "answers": answers["n"],
        "criteria": _criteria_series(start, days),
        "bands": [{"band": b / 2, "now": current.get(b / 2, 0), "previous": previous.get(b / 2, 0)}
                  for b in range(2, 19)],
        "hours": [{"day": r["d"], "hour": r["h"], "minutes": round(r["s"] / 60, 1), "n": r["n"]} for r in hours],
        "kinds": [{"kind": r["kind"], "label": Conversation.Kind(r["kind"]).label, "minutes": round(r["s"] / 60, 1),
                   "n": r["n"], "band": _round(r["band"])}
                  for r in talks.order_by().values("kind").annotate(s=Sum("total_audio_seconds"), n=Count("id"),
                                                                    band=Avg("report__overall_band")).order_by("-s")],
        "parts": [{"part": p, "band": _round(mean(parts[p]), 2), "n": len(parts[p])} for p in sorted(parts)],
        "topics": topics[:8], "hardest": sorted(graded, key=lambda t: t["band"])[:8],
        "mistakes": {"reports": analysed, "types": [{"type": t, "n": n} for t, n in types.most_common()],
                     "patterns": [_pattern(k, n, examples[k], learners=len(who[k]))
                                  for k, n in patterns.most_common(12) if n > 1]},
        "effect": _practice_effect(), "funnel": _funnel(), "growth": growth_board(),
    }


# ---------------------------------------------------------------- bitta o'quvchi


def _percentile(value, others):
    """O'zidan pastdagilar ulushi (%). Solishtirish uchun kamida 5 kishi kerak."""
    if value is None or len(others) < 5:
        return None
    return round(100 * sum(o < value for o in others) / len(others))


def _standing(user):
    data = bands_by_user()
    mine = current_band(data.get(user.pk, []))
    seconds = dict(Conversation.objects.filter(started_at__gte=day_start(29), total_audio_seconds__gt=0).order_by()
                   .values_list("user").annotate(s=Sum("total_audio_seconds")))
    return {"band": _percentile(mine, [current_band(b) for u, b in data.items() if u != user.pk]),
            "minutes": _percentile(seconds.get(user.pk), [s for u, s in seconds.items() if u != user.pk])}


def _metrics(items):
    """Bir guruh suhbat bo'yicha: gapirish tezligi, javob uzunligi, xatolar zichligi."""
    words, seconds = sum(i["words"] for i in items), sum(i["seconds"] for i in items)
    answers, errors = sum(i["answers"] for i in items), sum(i["errors"] for i in items)
    return {"pace": words / (seconds / 60) if seconds else None,
            "answer_words": words / answers if answers else None,
            "error_rate": 100 * errors / words if words else None}


def user_report(user, days):
    """`days` = 0 — hamma vaqt. Tanlangan davrning boshi va oxiri solishtiriladi."""
    talks = list(user.conversations.filter(total_audio_seconds__gt=0).select_related("topic", "practice_topic", "report")
                 .order_by("started_at"))
    today = timezone.localdate()
    texts, by_part = defaultdict(list), defaultdict(float)
    longest = None
    start = day_start(days - 1) if days else None
    turns = (Turn.objects.filter(conversation__user=user, role=Turn.Role.USER)
             .order_by("conversation__started_at", "order")
             .values_list("conversation_id", "text", "verbatim_text", "audio_seconds", "part", "created_at"))
    for conversation_id, text, verbatim, seconds, part, at in turns.iterator():
        texts[conversation_id].append(words_of(verbatim or text))
        if start is None or at >= start:
            by_part[part] += seconds or 0
            if longest is None or (seconds or 0) > longest["seconds"]:
                longest = {"seconds": round(seconds or 0, 1), "conversation": conversation_id, "at": at}

    known, items = set(), []
    for c in talks:
        report = c.report if hasattr(c, "report") else None
        spoken = texts.get(c.pk, [])
        fresh = {w for answer in spoken for w in answer} - known
        known |= fresh
        items.append({
            "id": c.pk, "at": c.started_at, "day": timezone.localtime(c.started_at).date(), "title": c.title_uz,
            "kind": c.kind, "topic": c.practice_topic.title if c.practice_topic_id else None,
            "seconds": c.total_audio_seconds, "words": sum(map(len, spoken)), "answers": len(spoken),
            "new_words": len(fresh), "vocabulary": len(known), "band": report.overall_band if report else None,
            "content": report.content if report and isinstance(report.content, dict) else {},
            "errors": len(errors_of(report.content)) if report and isinstance(report.content, dict) else 0,
            **{k: percent_to_band(getattr(report, f)) if report and report.overall_band is not None else None
               for k, f in CRITERIA.items()},
        })
    period = [i for i in items if start is None or i["at"] >= start]
    earlier = [i for i in items if days and day_start(2 * days - 1) <= i["at"] < start]
    graded = [i for i in period if i["band"] is not None]
    pair = edges(graded)

    result = {
        "days": days, "total_conversations": len(items), "first_at": items[0]["at"] if items else None,
        "last_at": items[-1]["at"] if items else None,
        "current_band": round(mean(i["band"] for i in graded[-GROUP:]), 1) if graded else None,
        "best": max(({"band": i["band"], "conversation": i["id"], "at": i["at"], "title": i["title"]} for i in graded),
                    key=lambda b: (b["band"], b["at"]), default=None),
        "longest": longest, "standing": _standing(user),
        "now": _period(period), "previous": _period(earlier) if days else None, "growth": None,
        "conversations": [{k: i[k] for k in ("id", "at", "title", "kind", "seconds", "band", *CRITERIA, "words", "errors")}
                          for i in period],
    }
    if pair:
        first, last = pair
        before, now = _metrics(first), _metrics(last)
        result["growth"] = {
            "size": len(first), "before": [first[0]["at"], first[-1]["at"]], "now": [last[0]["at"], last[-1]["at"]],
            "band": compare(mean(i["band"] for i in first), mean(i["band"] for i in last)),
            **{k: compare(*(mean(v) if (v := [i[k] for i in side if i[k]]) else None for side in pair)) for k in CRITERIA},
            "pace": compare(before["pace"], now["pace"], digits=0, step=5),
            "answer_words": compare(before["answer_words"], now["answer_words"], digits=0, step=2),
            "error_rate": compare(before["error_rate"], now["error_rate"], step=0.5, good_up=False),
        }
    result["series"] = _user_series(period, items, start, today)
    result["focus"] = _focus(period, by_part)
    result["mistakes"] = _user_mistakes(graded)
    result["vocabulary"] = _user_vocabulary(period, items)
    return result


def _period(items):
    days = {i["day"] for i in items}
    bands = [i["band"] for i in items if i["band"] is not None]
    return {"minutes": round(sum(i["seconds"] for i in items) / 60, 1), "conversations": len(items), "days": len(days),
            "words": sum(i["words"] for i in items), "new_words": sum(i["new_words"] for i in items),
            "band": round(mean(bands), 1) if bands else None}


def _user_series(period, items, start, today):
    """Haftama-hafta: gapirgan vaqti, band, tezlik, javob uzunligi, xatolar, nutqdagi so'z boyligi (jamlanib boradi)."""
    if not period:
        return []
    first = timezone.localtime(start).date() if start else period[0]["day"]
    first = max(first, items[0]["day"])  # ilovaga qo'shilgunicha bo'lgan bo'sh haftalar grafikni siqib qo'ymasin
    weeks = defaultdict(list)
    for item in period:
        weeks[_bucket(item["day"], 365)].append(item)
    earlier = [i["vocabulary"] for i in items if i["day"] < _bucket(first, 365)]
    vocabulary, series = earlier[-1] if earlier else 0, []
    for day in buckets(first, today, 365):
        group = weeks.get(day, [])
        vocabulary = group[-1]["vocabulary"] if group else vocabulary
        metrics = _metrics([i for i in group if i["band"] is not None])
        bands = [i["band"] for i in group if i["band"] is not None]
        series.append({
            "date": day.isoformat(), "minutes": round(sum(i["seconds"] for i in group) / 60, 1),
            "conversations": len(group), "band": round(mean(bands), 2) if bands else None, "vocabulary": vocabulary,
            "pace": _round(metrics["pace"], 0), "answer_words": _round(metrics["answer_words"]),
            "error_rate": _round(metrics["error_rate"]),
        })
    return series


def _focus(period, by_part):
    kinds, topics, hours = defaultdict(lambda: [0, 0, []]), defaultdict(list), Counter()
    for item in period:
        row = kinds[item["kind"]]
        row[0] += item["seconds"]
        row[1] += 1
        if item["band"] is not None:
            row[2].append(item["band"])
        if item["topic"]:
            topics[item["topic"]].append(item["band"])
        hours[timezone.localtime(item["at"]).hour] += item["seconds"]
    return {
        "kinds": [{"kind": k, "label": Conversation.Kind(k).label, "minutes": round(s / 60, 1), "n": n,
                   "band": round(mean(bands), 1) if bands else None}
                  for k, (s, n, bands) in sorted(kinds.items(), key=lambda i: -i[1][0])],
        "parts": [{"part": p, "minutes": round(by_part[p] / 60, 1)} for p in (1, 2, 3) if by_part.get(p)],
        "topics": [{"title": title, "n": len(bands), "band": next((b for b in reversed(bands) if b is not None), None)}
                   for title, bands in sorted(topics.items(), key=lambda i: -len(i[1]))[:8]],
        "topics_count": len(topics),
        "hours": [{"hour": h, "minutes": round(hours[h] / 60, 1)} for h in range(24)],
    }


def _user_mistakes(graded):
    """Xato naqshlari va ularning taqdiri: davrning birinchi va ikkinchi yarmida necha martadan uchragan."""
    half = len(graded) // 2
    types, count, examples = Counter(), [Counter(), Counter()], {}
    for index, item in enumerate(graded):
        for error in errors_of(item["content"]):
            types[error.get("type") or "grammar"] += 1
            for pattern in patterns_of(error):
                count[index >= half][pattern] += 1
                examples[pattern] = error
    total = count[0] + count[1]
    rows = [_pattern(k, n, examples[k], before=count[0][k], now=count[1][k]) for k, n in total.most_common() if n > 1]
    return {"types": [{"type": t, "n": n} for t, n in types.most_common()],
            "repeating": [r for r in rows if r["now"]][:8],
            "fixed": [r for r in rows if not r["now"]][:8] if half else []}


def _user_vocabulary(period, items):
    """Hisobotlarda baholovchi ajratib ko'rsatgan kam uchraydigan so'z va iboralar (yangisidan)."""
    strong = {}
    for item in reversed(period):
        for section in item["content"].get("evidence") or []:
            for text in (section.get("less_common_items") or []) if isinstance(section, dict) else []:
                strong.setdefault(str(text).strip().lower(), str(text).strip())
    return {"total": items[-1]["vocabulary"] if items else 0, "strong": list(strong.values())[:24],
            "strong_count": len(strong)}
