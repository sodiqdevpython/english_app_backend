import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { keepPreviousData, useMutation, useQuery } from '@tanstack/react-query';
import clsx from 'clsx';
import { ArrowDown, ArrowUp, Download, MessageSquareText, Plus, Search } from 'lucide-react';
import { useEffect, useState } from 'react';
import { useNavigate, useSearchParams } from 'react-router';
import { Sparkline } from '../charts/speaking';
import { download, get } from '../lib/api';
import { useMe } from '../lib/auth';
import { ago, dateText, dateTimeText, minutesText, num, usd } from '../lib/format';
import { useDebounced, useTitle } from '../lib/hooks';
import { TableSkeleton } from '../resource/ResourceTable';
import { BroadcastDialog } from '../ui/Chat';
import { Avatar, Badge, Button, Card, Empty, ErrorBox, PageHead, Pagination, Segmented, useFeedback } from '../ui/kit';
import { Delta } from '../ui/Trend';
import { UserForm } from './UserForm';
const SPEAKING = [
    { value: '', label: 'Hammasi' }, { value: 'today', label: 'Bugun gapirgan' }, { value: 'up', label: 'O‘sayotgan' },
    { value: 'down', label: 'Pasayayotgan' }, { value: 'stopped', label: 'To‘xtab qolgan' }, { value: 'silent', label: 'Hali gapirmagan' },
];
const SEGMENTS = [
    { value: 'online', label: 'Onlayn' }, { value: 'active7', label: '7 kunda faol' },
    { value: 'new7', label: 'Yangi' }, { value: 'inactive14', label: '14 kun kirmagan' }, { value: 'premium', label: 'Premium' },
    { value: 'staff', label: 'Xodimlar' }, { value: 'blocked', label: 'Bloklangan' },
];
const COLUMNS = [
    { key: 'name', label: 'Foydalanuvchi' },
    { key: 'speaking_today', label: 'Bugun gapirdi', right: true }, { key: 'speaking_7d', label: '7 kunda', right: true, hint: 'Speaking vaqti, oxirgi 7 kun' },
    { key: 'speaking', label: 'Jami speaking', right: true }, { key: 'conversations', label: 'Suhbatlar', right: true },
    { key: 'band', label: 'Ball', hint: 'Oxirgi 5 ta suhbat o‘rtachasi' }, { key: 'growth', label: 'O‘sish (90 kun)', hint: 'Dastlabki va oxirgi suhbatlar bali farqi' },
    { key: 'last_seen', label: 'Oxirgi faollik' }, { key: 'level', label: 'Daraja' },
    { key: 'cost', label: 'Xarajat', right: true }, { key: 'date_joined', label: 'Qo‘shilgan' },
];
export function UserBadges({ user }) {
    return (_jsxs(_Fragment, { children: [user.is_superuser ? _jsx(Badge, { tone: "brand", children: "Superadmin" }) : user.is_staff && _jsx(Badge, { tone: "brand", children: "Xodim" }), user.is_premium && _jsx(Badge, { tone: "warning", children: "Premium" }), !user.is_active && _jsx(Badge, { tone: "error", children: "Bloklangan" })] }));
}
export default function Users() {
    useTitle('Foydalanuvchilar');
    const me = useMe();
    const navigate = useNavigate();
    const { fail } = useFeedback();
    const [url, setUrl] = useSearchParams();
    const [creating, setCreating] = useState(false);
    const [picked, setPicked] = useState(new Set());
    const [writing, setWriting] = useState(null);
    const [text, setText] = useState(url.get('q') ?? '');
    const q = useDebounced(text);
    const ordering = url.get('ordering') ?? '-speaking_today';
    const params = { q: url.get('q'), segment: url.get('segment'), level: url.get('level'), ordering };
    const page = Number(url.get('page') ?? 1);
    const patch = (values) => setUrl((old) => {
        const next = new URLSearchParams(old);
        next.delete('page');
        for (const [name, value] of Object.entries(values)) {
            if (value)
                next.set(name, value);
            else
                next.delete(name);
        }
        return next;
    }, { replace: true });
    useEffect(() => {
        if (q !== (url.get('q') ?? ''))
            patch({ q });
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, [q]);
    const { data, error, isPlaceholderData, refetch } = useQuery({
        queryKey: ['users', params, page],
        queryFn: ({ signal }) => get('/users/', { ...params, page }, signal),
        placeholderData: keepPreviousData,
        refetchInterval: 60_000,
    });
    const rows = data?.results ?? [];
    const allPicked = rows.length > 0 && rows.every((u) => picked.has(u.id));
    const pick = (ids, on) => setPicked((old) => {
        const next = new Set(old);
        for (const id of ids) {
            if (on)
                next.add(id);
            else
                next.delete(id);
        }
        return next;
    });
    const weekMax = Math.max(...rows.map((u) => u.speaking_7d), 0);
    const exporting = useMutation({ mutationFn: () => download('/users/export/', params, 'foydalanuvchilar.csv'), onError: fail });
    return (_jsxs(_Fragment, { children: [_jsx(PageHead, { title: "Foydalanuvchilar", subtitle: data && `${num(data.count)} ta foydalanuvchi`, actions: _jsxs(_Fragment, { children: [me.can.send && !!data?.count && _jsxs(Button, { variant: "outline", onClick: () => setWriting('all'), children: [_jsx(MessageSquareText, { className: "size-4" }), " ", num(data.count), " kishiga xabar"] }), _jsxs(Button, { variant: "outline", busy: exporting.isPending, onClick: () => exporting.mutate(), children: [!exporting.isPending && _jsx(Download, { className: "size-4" }), " CSV"] }), me.can.add_users && _jsxs(Button, { onClick: () => setCreating(true), children: [_jsx(Plus, { className: "size-4" }), " Qo\u2018shish"] })] }) }), _jsxs(Card, { flush: true, children: [_jsxs("div", { className: "flex flex-wrap items-center gap-3 p-4 sm:px-6", children: [_jsxs("div", { className: "relative min-w-56 flex-1 lg:max-w-xs", children: [_jsx(Search, { className: "pointer-events-none absolute top-1/2 left-3 size-4 -translate-y-1/2 text-gray-400", "aria-hidden": true }), _jsx("input", { type: "search", className: "input h-9 py-1.5 pl-9", "aria-label": "Foydalanuvchi qidirish", placeholder: "Ism, username, Telegram\u2026", value: text, onChange: (e) => setText(e.target.value) })] }), _jsxs("select", { className: "input h-9 w-auto py-1.5", "aria-label": "Daraja", value: params.level ?? '', onChange: (e) => patch({ level: e.target.value }), children: [_jsx("option", { value: "", children: "Hamma daraja" }), me.options.levels.map((l) => _jsx("option", { children: l }, l))] }), _jsxs("select", { className: "input h-9 w-auto py-1.5", "aria-label": "Guruh", value: SEGMENTS.some((s) => s.value === params.segment) ? params.segment : '', onChange: (e) => patch({ segment: e.target.value }), children: [_jsx("option", { value: "", children: "Boshqa guruhlar" }), SEGMENTS.map((s) => _jsx("option", { value: s.value, children: s.label }, s.value))] }), _jsx(Segmented, { label: "Speaking holati", value: params.segment ?? '', options: SPEAKING, onChange: (segment) => patch({ segment }) })] }), picked.size > 0 && (_jsxs("div", { className: "mx-4 mb-4 flex flex-wrap items-center gap-2 rounded-xl bg-brand-50 px-4 py-2.5 sm:mx-6 dark:bg-brand-500/10", children: [_jsxs("span", { className: "heading mr-2 font-medium", children: [picked.size, " kishi tanlandi"] }), _jsxs(Button, { size: "sm", onClick: () => setWriting('picked'), children: [_jsx(MessageSquareText, { className: "size-4" }), " Xabar yuborish"] }), _jsx(Button, { size: "sm", variant: "ghost", onClick: () => setPicked(new Set()), children: "Bekor qilish" })] })), error && !data ? _jsx(ErrorBox, { error: error, retry: () => void refetch() }) : !data ? _jsx(TableSkeleton, {}) : !data.results.length ? _jsx(Empty, { title: "Foydalanuvchi topilmadi" }) : (_jsx("div", { className: clsx('overflow-x-auto scroll-thin', isPlaceholderData && 'opacity-60'), children: _jsxs("table", { className: "w-full min-w-max text-left", children: [_jsx("thead", { children: _jsxs("tr", { className: "border-y border-gray-100 dark:border-gray-800", children: [me.can.send && _jsx("th", { className: "w-10 py-3 pl-5 sm:pl-6", children: _jsx("input", { type: "checkbox", className: "block size-4 accent-brand-500", "aria-label": "Sahifadagi hammasini tanlash", checked: allPicked, onChange: () => pick(rows.map((u) => u.id), !allPicked) }) }), COLUMNS.map((c) => (_jsx("th", { title: c.hint, className: clsx('muted px-4 py-3 text-theme-xs font-medium first:pl-5 sm:first:pl-6', c.right && 'text-right'), "aria-sort": ordering === c.key ? 'ascending' : ordering === `-${c.key}` ? 'descending' : undefined, children: _jsxs("button", { type: "button", className: "inline-flex items-center gap-1 hover:text-gray-800 dark:hover:text-gray-200", onClick: () => patch({ ordering: ordering === `-${c.key}` ? c.key : `-${c.key}` }), children: [c.label, ordering === c.key && _jsx(ArrowUp, { className: "size-3.5", "aria-hidden": true }), ordering === `-${c.key}` && _jsx(ArrowDown, { className: "size-3.5", "aria-hidden": true })] }) }, c.key)))] }) }), _jsx("tbody", { className: "tabular-nums", children: data.results.map((u) => (_jsxs("tr", { tabIndex: 0, onClick: () => navigate(`/users/${u.id}`), onKeyDown: (e) => e.key === 'Enter' && e.target === e.currentTarget && navigate(`/users/${u.id}`), className: clsx('cursor-pointer border-b border-gray-100 last:border-0 hover:bg-gray-50 dark:border-gray-800 dark:hover:bg-white/3', picked.has(u.id) && 'bg-brand-25 dark:bg-brand-500/5'), children: [me.can.send && _jsx("td", { className: "py-3 pl-5 sm:pl-6", onClick: (e) => e.stopPropagation(), children: _jsx("input", { type: "checkbox", className: "block size-4 accent-brand-500", "aria-label": `${u.first_name || u.username}ni tanlash`, checked: picked.has(u.id), onChange: (e) => pick([u.id], e.target.checked) }) }), _jsx("td", { className: clsx('py-3 pr-4', me.can.send ? 'pl-4' : 'pl-5 sm:pl-6'), children: _jsxs("div", { className: "flex items-center gap-3", children: [_jsx(Avatar, { id: u.id, name: u.first_name || u.username, online: u.online }), _jsxs("div", { children: [_jsxs("p", { className: "heading flex items-center gap-2 font-medium", children: [u.first_name || u.username, " ", _jsx(UserBadges, { user: u })] }), _jsxs("p", { className: "muted text-theme-xs", children: ["@", u.username, u.telegram?.username && u.telegram.username !== u.username && ` · tg: @${u.telegram.username}`] })] })] }) }), _jsx("td", { className: clsx('px-4 py-3 text-right', u.speaking_today ? 'heading font-semibold' : 'muted'), children: u.speaking_today ? minutesText(u.speaking_today) : '—' }), _jsx("td", { className: "px-4 py-3", children: _jsx(Bar, { value: u.speaking_7d, max: weekMax }) }), _jsx("td", { className: "px-4 py-3 text-right", children: minutesText(u.speaking) }), _jsx("td", { className: "px-4 py-3 text-right", children: num(u.conversations) }), _jsx("td", { className: "px-4 py-3", children: u.band ? _jsx(Badge, { tone: "brand", children: u.band.toFixed(1) }) : _jsx("span", { className: "muted", children: "\u2014" }) }), _jsx("td", { className: "px-4 py-3", children: u.growth ? _jsxs("span", { className: "flex items-center gap-3", children: [_jsx(Sparkline, { values: u.bands ?? [], trend: u.growth.trend }), _jsx(Delta, { change: u.growth })] }) : _jsx("span", { className: "muted text-theme-xs", children: "suhbat kam" }) }), _jsx("td", { className: "px-4 py-3", title: dateTimeText(u.last_seen), children: u.online ? _jsx(Badge, { tone: "success", children: "Onlayn" }) : ago(u.last_seen) }), _jsx("td", { className: "px-4 py-3", children: u.level ? _jsx(Badge, { children: u.level }) : '—' }), _jsx("td", { className: "px-4 py-3 text-right", children: usd(u.cost) }), _jsx("td", { className: "px-4 py-3 whitespace-nowrap", children: dateText(u.date_joined) })] }, u.id))) })] }) })), data && _jsx(Pagination, { page: data.page, pages: data.pages, count: data.count, pageSize: data.page_size, onPage: (p) => setUrl((old) => { const next = new URLSearchParams(old); next.set('page', String(p)); return next; }) })] }), writing && (_jsx(BroadcastDialog, { target: writing === 'picked' ? { ids: [...picked] } : { filter: { q: params.q ?? '', segment: params.segment ?? '', level: params.level ?? '' } }, onClose: () => setWriting(null), onSent: () => { setWriting(null); setPicked(new Set()); } })), creating && _jsx(UserForm, { onClose: () => setCreating(false), onSaved: (u) => navigate(`/users/${u.id}`) })] }));
}
function Bar({ value, max }) {
    return (_jsxs("span", { className: "flex items-center justify-end gap-2.5", children: [_jsx("span", { className: "h-1.5 w-16 rounded-full bg-gray-100 dark:bg-white/5", children: _jsx("span", { className: "block h-1.5 rounded-full", style: { width: `${max ? (value / max) * 100 : 0}%`, background: 'var(--chart-1)' } }) }), _jsx("span", { className: clsx('min-w-12 text-right', !value && 'muted'), children: value ? minutesText(value) : '—' })] }));
}
