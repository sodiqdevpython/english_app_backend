import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import clsx from 'clsx';
import { Loader2, Play, RefreshCw, Trash2 } from 'lucide-react';
import { useEffect, useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router';
import { blob, get, write } from '../lib/api';
import { dateTimeText, num, secondsText, timeText, usd } from '../lib/format';
import { useTitle } from '../lib/hooks';
import { ERROR_TYPES } from '../lib/speaking';
import { CRITERIA as NAMES } from '../lib/types';
import { BackLink } from '../ui/BackLink';
import { Badge, Button, Card, Empty, ErrorBox, PageHead, Skeleton, useFeedback } from '../ui/kit';
import { Delta } from '../ui/Trend';
const TONE = { ready: 'success', active: 'brand', report_pending: 'warning', failed: 'error' };
const CRITERIA = Object.fromEntries(NAMES.map((c) => [c.key, c.label]));
export default function Conversation() {
    const { id } = useParams();
    const navigate = useNavigate();
    const client = useQueryClient();
    const { toast, fail, confirm } = useFeedback();
    const { data: c, error, refetch } = useQuery({
        queryKey: ['conversation', id],
        queryFn: ({ signal }) => get(`/conversations/${id}/`, {}, signal),
        refetchInterval: (query) => (['active', 'report_pending'].includes(query.state.data?.status ?? '') ? 8000 : false),
    });
    useTitle(c ? `${c.title} — ${c.user.label}` : 'Suhbat');
    const regenerate = useMutation({
        mutationFn: () => write('POST', '/resources/conversations/actions/', { action: 'regenerate', ids: [Number(id)] }),
        onSuccess: (r) => {
            toast(r.detail);
            return client.invalidateQueries({ queryKey: ['conversation', id] });
        },
        onError: fail,
    });
    const remove = useMutation({
        mutationFn: () => write('DELETE', `/resources/conversations/${id}/`),
        onSuccess: () => {
            toast('Suhbat o‘chirildi');
            navigate('/r/conversations', { replace: true });
            client.removeQueries({ queryKey: ['conversation', id] });
            void client.invalidateQueries();
        },
        onError: fail,
    });
    if (error && !c)
        return _jsx(Card, { children: _jsx(ErrorBox, { error: error, retry: () => void refetch() }) });
    if (!c)
        return _jsx(Skeleton, { className: "h-96" });
    const spoken = c.turns.filter((t) => t.role === 'user');
    const words = spoken.reduce((sum, t) => sum + t.words, 0);
    const timed = spoken.filter((t) => t.audio_seconds > 0);
    const seconds = timed.reduce((sum, t) => sum + t.audio_seconds, 0);
    const replies = c.turns.flatMap((t) => (t.ai_ms ? [t.ai_ms] : []));
    const errors = c.report?.content.errors?.length ?? 0;
    return (_jsxs(_Fragment, { children: [_jsx(PageHead, { back: _jsx(BackLink, { to: "/r/conversations", children: "Suhbatlar" }), title: c.title, subtitle: _jsxs(_Fragment, { children: [_jsx(Link, { to: `/users/${c.user.id}`, className: "font-medium text-brand-500 hover:underline", children: c.user.label }), " \u00B7 ", dateTimeText(c.started_at)] }), actions: _jsxs(_Fragment, { children: [_jsx(Badge, { tone: TONE[c.status], children: c.status_label }), c.can.change && c.status !== 'active' && spoken.length > 0 && (_jsxs(Button, { variant: "outline", size: "sm", busy: regenerate.isPending, disabled: c.status === 'report_pending', onClick: async () => {
                                if (await confirm({ title: 'Hisobot qayta yaratilsinmi?', text: 'Suhbat AI bilan qayta baholanadi, eski hisobot almashtiriladi.', action: 'Qayta yaratish' }))
                                    regenerate.mutate();
                            }, children: [!regenerate.isPending && _jsx(RefreshCw, { className: "size-4" }), " Qayta baholash"] })), c.can.delete && (_jsxs(Button, { variant: "danger", size: "sm", busy: remove.isPending, onClick: async () => {
                                if (await confirm({ title: 'Suhbat o‘chirilsinmi?', text: 'Suhbat, ovozlar va hisobot butunlay o‘chadi.', action: 'O‘chirish', danger: true }))
                                    remove.mutate();
                            }, children: [_jsx(Trash2, { className: "size-4" }), " O\u2018chirish"] }))] }) }), _jsxs("div", { className: "grid items-start gap-6 xl:grid-cols-[minmax(0,1fr)_420px]", children: [_jsx(Card, { title: "Suhbat matni", subtitle: `${c.turns.length} ta gap`, children: c.turns.length ? (_jsx("ol", { className: "space-y-4", children: c.turns.map((t, i) => _jsx(Bubble, { turn: t, newPart: t.part > 0 && t.part !== c.turns[i - 1]?.part }, t.id)) })) : _jsx(Empty, { title: "Hali gap yo\u2018q" }) }), _jsxs("div", { className: "space-y-6", children: [c.error_message && (_jsx(Card, { title: "Xato", children: _jsx("p", { className: "break-words text-error-700 dark:text-error-300", children: c.error_message }) })), _jsx(ReportCard, { c: c }), _jsx(Card, { title: "Qanday gapirdi", children: _jsx(Facts, { rows: [
                                        ['Gapirgan vaqti', secondsText(c.audio_seconds)], ['Aytgan so‘zlari', num(words)],
                                        ['Bitta javobda', spoken.length ? `${num(words / spoken.length)} so‘z` : '—'],
                                        ['Tezligi', seconds ? `${num(timed.reduce((sum, t) => sum + t.words, 0) / (seconds / 60))} so‘z/daq` : '—'],
                                        ['100 so‘zga xato', c.report && words ? num((errors / words) * 100, 1) : '—'],
                                    ] }) }), _jsx(Card, { title: "Suhbat haqida", children: _jsx(Facts, { rows: [
                                        ['Tur', c.kind_label], ['Tugagan', dateTimeText(c.ended_at)],
                                        ['AI javobi (o‘rtacha)', replies.length ? `${num(replies.reduce((x, y) => x + y, 0) / replies.length)} ms` : '—'],
                                        ['Claude xarajati', usd(c.cost_usd)],
                                    ] }) }), c.focus_notes && _jsx(Card, { title: "Takrorlanuvchi xatolari", children: _jsx("p", { className: "whitespace-pre-line", children: c.focus_notes }) })] })] })] }));
}
function Facts({ rows }) {
    return (_jsx("dl", { className: "space-y-2.5", children: rows.map(([label, value]) => (_jsxs("div", { className: "flex justify-between gap-4", children: [_jsx("dt", { className: "muted", children: label }), _jsx("dd", { className: "heading text-right font-medium", children: value })] }, label))) }));
}
function Bubble({ turn, newPart }) {
    const mine = turn.role === 'user';
    return (_jsxs(_Fragment, { children: [newPart && _jsxs("li", { className: "muted text-center text-theme-xs font-medium", children: ["Part ", turn.part] }), _jsxs("li", { id: `turn-${turn.order}`, className: clsx('flex scroll-mt-24 flex-col', mine ? 'items-end' : 'items-start'), children: [_jsxs("div", { className: clsx('max-w-[85%] rounded-2xl px-4 py-2.5 leading-relaxed', mine ? 'rounded-br-sm bg-brand-500 text-white' : 'heading rounded-bl-sm bg-gray-100 dark:bg-white/5'), children: [turn.text, mine && turn.has_audio && _jsx(AudioButton, { id: turn.id })] }), _jsxs("p", { className: "muted mt-1 text-theme-xs", children: [mine ? 'O‘quvchi' : 'AI', " \u00B7 ", timeText(turn.at), mine && turn.audio_seconds > 0 && ` · ${secondsText(turn.audio_seconds)}`] }), mine && turn.verbatim && turn.verbatim !== turn.text && (_jsxs("details", { className: "mt-1 max-w-[85%] text-theme-xs", children: [_jsx("summary", { className: "muted", children: "Aynan aytgani" }), _jsx("p", { className: "mt-1", children: turn.verbatim })] }))] })] }));
}
function AudioButton({ id }) {
    const { fail } = useFeedback();
    const [src, setSrc] = useState(null);
    const load = useMutation({ mutationFn: () => blob(`/turns/${id}/audio/`), onSuccess: (b) => setSrc(URL.createObjectURL(b)), onError: fail });
    useEffect(() => () => { if (src)
        URL.revokeObjectURL(src); }, [src]);
    if (src)
        return _jsx("audio", { controls: true, autoPlay: true, src: src, className: "mt-2 h-9 w-64 max-w-full" });
    return (_jsxs("button", { type: "button", onClick: () => load.mutate(), disabled: load.isPending, className: "mt-2 flex items-center gap-1.5 rounded-full bg-white/20 px-3 py-1 text-theme-xs font-medium hover:bg-white/30", children: [load.isPending ? _jsx(Loader2, { className: "size-3.5 animate-spin" }) : _jsx(Play, { className: "size-3.5" }), " Ovozni tinglash"] }));
}
function ReportCard({ c }) {
    if (!c.report)
        return _jsx(Card, { title: "Hisobot", children: _jsx("p", { className: "muted", children: c.status === 'report_pending' ? 'Tayyorlanmoqda…' : 'Hisobot yo‘q.' }) });
    const { content, overall_band, estimated_level, model } = c.report;
    const gap = overall_band !== null && c.usual_band !== null ? overall_band - c.usual_band : null;
    const usual = gap === null ? null : { before: c.usual_band, now: overall_band, delta: gap, trend: Math.abs(gap) < 0.3 ? 'flat' : gap > 0 ? 'up' : 'down' };
    return (_jsxs(Card, { title: "Hisobot", subtitle: model, children: [_jsxs("div", { className: "flex items-center gap-4", children: [_jsx("span", { className: "heading text-5xl font-semibold", children: overall_band?.toFixed(1) ?? '—' }), _jsxs("span", { children: [_jsx("span", { className: "heading block font-medium", children: "IELTS band" }), estimated_level && _jsxs("span", { className: "muted block", children: ["Daraja: ", estimated_level] }), usual && _jsxs("span", { className: "muted flex items-center gap-1.5", children: ["Odatda ", usual.before.toFixed(1), " ", _jsx(Delta, { change: usual })] })] })] }), content.summary_uz && _jsx("p", { className: "mt-4 leading-relaxed", children: content.summary_uz }), [
                ...(content.criteria ?? []).map((k) => ({ key: k.key, label: CRITERIA[k.key] ?? k.key, band: k.band, text: k.comment_uz })),
                ...(content.parts ?? []).filter((p) => p.part > 0).map((p) => ({ key: `part-${p.part}`, label: `Part ${p.part}`, band: p.band, text: p.comment_uz })),
            ].map((row) => (_jsxs("div", { className: "mt-4", children: [_jsxs("div", { className: "flex justify-between", children: [_jsx("span", { className: "heading font-medium", children: row.label }), _jsx("span", { className: "heading font-semibold tabular-nums", children: Number(row.band).toFixed(1) })] }), _jsx("div", { className: "mt-1.5 h-2 rounded-full bg-brand-50 dark:bg-white/5", children: _jsx("div", { className: "h-2 rounded-full bg-brand-500", style: { width: `${(Number(row.band) / 9) * 100}%` } }) }), row.text && _jsx("p", { className: "muted mt-1.5 text-theme-xs leading-relaxed", children: row.text })] }, row.key))), !!content.errors?.length && (_jsxs("div", { className: "mt-6 border-t border-gray-100 pt-5 dark:border-gray-800", children: [_jsxs("p", { className: "heading mb-3 font-medium", children: ["Xatolar (", content.errors.length, ")"] }), _jsx("ul", { className: "space-y-4", children: content.errors.map((e, i) => (_jsxs("li", { children: [_jsx("a", { href: `#turn-${e.turn_order}`, className: "inline-block", children: _jsx(Badge, { children: ERROR_TYPES[e.type] ?? e.type }) }), _jsx("p", { className: "mt-1.5 text-error-700 line-through dark:text-error-300", children: e.original }), _jsx("p", { className: "font-medium text-success-700 dark:text-success-500", children: e.corrected }), _jsx("p", { className: "muted mt-0.5 text-theme-xs", children: e.explanation_uz })] }, i))) })] }))] }));
}
