import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { useQuery } from '@tanstack/react-query';
import { BookOpenCheck, Images, Layers, Timer } from 'lucide-react';
import { Link } from 'react-router';
import { get } from '../lib/api';
import { num } from '../lib/format';
import { Card, ErrorBox, Skeleton } from './kit';
const useProgress = () => useQuery({
    queryKey: ['dictionary-progress'],
    queryFn: ({ signal }) => get('/dictionary/progress/', {}, signal),
    refetchInterval: (query) => (query.state.data?.complete ? 60_000 : 5000),
});
const share = (added, target) => (target ? (added / target) * 100 : 0);
function Bar({ added, target, label, thick }) {
    const height = thick ? 'h-3' : 'h-2';
    return (_jsx("div", { className: `${height} overflow-hidden rounded-full bg-gray-100 dark:bg-white/5`, role: "progressbar", "aria-label": label, "aria-valuemin": 0, "aria-valuemax": target, "aria-valuenow": added, children: _jsx("div", { className: `${height} rounded-full transition-[width] duration-700`, style: { width: `${share(added, target)}%`, background: 'var(--chart-1)' } }) }));
}
/** Lug'at sahifasi tepasidagi jonli hisoblagich: nechta so'z qo'shildi, qaysi chastota guruhida, oxirgilari qaysilar. */
export function DictionaryProgress({ onBand }) {
    const { data, error, refetch } = useProgress();
    if (error && !data)
        return _jsx(Card, { children: _jsx(ErrorBox, { error: error, retry: () => void refetch() }) });
    if (!data)
        return _jsx(Skeleton, { className: "h-72" });
    const facts = [
        { icon: Timer, label: 'Oxirgi 1 soatda', value: data.last_hour },
        { icon: Layers, label: 'Ma’nolar', value: data.senses },
        { icon: Images, label: 'Rasmlar', value: data.images },
        { icon: BookOpenCheck, label: 'Lug‘atda jami so‘z', value: data.total },
    ];
    return (_jsxs(Card, { title: "3000 ta eng ko\u2018p ishlatiladigan so\u2018z", subtitle: data.complete ? 'Hammasi lug‘atga qo‘shilgan' : 'So‘zlar o‘zi qo‘shilib boradi, sahifa har 5 soniyada yangilanadi', children: [_jsxs("div", { className: "grid gap-x-10 gap-y-8 xl:grid-cols-5", children: [_jsxs("div", { className: "xl:col-span-2", children: [_jsxs("p", { className: "flex items-baseline gap-2", children: [_jsx("span", { className: "heading text-4xl font-semibold", "aria-live": "polite", children: num(data.added) }), _jsxs("span", { className: "muted", children: ["/ ", num(data.target), " so\u2018z"] }), _jsxs("span", { className: "heading ml-auto font-medium", children: [Math.floor(share(data.added, data.target)), "%"] })] }), _jsx("div", { className: "mt-3", children: _jsx(Bar, { thick: true, label: "Jami qo\u2018shilgan so\u2018zlar", added: data.added, target: data.target }) }), _jsx("dl", { className: "mt-6 grid grid-cols-2 gap-4", children: facts.map(({ icon: Icon, label, value }) => (_jsxs("div", { children: [_jsxs("dt", { className: "muted flex items-center gap-1.5 text-theme-xs", children: [_jsx(Icon, { className: "size-4", "aria-hidden": true }), label] }), _jsx("dd", { className: "heading text-xl font-semibold", children: num(value) })] }, label))) })] }), _jsxs("div", { className: "xl:col-span-3", children: [_jsx("h3", { className: "heading mb-3 font-medium", children: "Chastota guruhlari" }), _jsx("ul", { className: "space-y-2.5", children: data.bands.map((b) => (_jsx("li", { children: _jsxs("button", { type: "button", onClick: () => onBand(b.band), title: "Shu guruhdagi so\u2018zlarni ko\u2018rsatish", className: "group grid w-full grid-cols-[minmax(0,1fr)_auto] items-center gap-x-3 gap-y-1.5 text-left sm:grid-cols-[13rem_minmax(0,1fr)_6rem]", children: [_jsx("span", { className: "truncate group-hover:text-brand-500", children: b.label }), _jsx("span", { className: "order-3 col-span-2 sm:order-none sm:col-span-1", children: _jsx(Bar, { label: b.label, added: b.added, target: b.target }) }), _jsxs("span", { className: "muted text-right tabular-nums", children: [_jsx("b", { className: "heading font-medium", children: num(b.added) }), " / ", num(b.target)] })] }) }, b.band))) })] })] }), data.latest.length > 0 && (_jsxs("div", { className: "mt-8", children: [_jsx("h3", { className: "heading mb-3 font-medium", children: "Oxirgi qo\u2018shilganlar" }), _jsx("ul", { className: "grid grid-cols-2 gap-3 sm:grid-cols-4 2xl:grid-cols-8", children: data.latest.map((w) => (_jsx("li", { children: _jsxs(Link, { to: `/r/entries/${w.id}`, className: "block overflow-hidden rounded-xl border border-gray-200 hover:border-brand-300 dark:border-gray-800", children: [w.image ? _jsx("img", { src: w.image, alt: "", loading: "lazy", className: "aspect-4/3 w-full object-cover" }) : _jsx("div", { className: "aspect-4/3 bg-gray-100 dark:bg-white/5" }), _jsxs("div", { className: "px-3 py-2", children: [_jsx("p", { className: "heading truncate font-medium", children: w.word }), _jsx("p", { className: "muted truncate text-theme-xs", children: w.meaning })] })] }) }, w.id))) })] }))] }));
}
/** Bosh sahifadagi qisqa ko'rinishi: hammasi qo'shib bo'lingach o'zi yo'qoladi. */
export function DictionaryStrip() {
    const { data } = useProgress();
    if (!data || data.complete)
        return null;
    return (_jsxs(Link, { to: "/r/entries", className: "card flex flex-wrap items-center gap-x-5 gap-y-2 px-5 py-4 hover:border-brand-300 sm:px-6", children: [_jsx("span", { className: "heading font-medium", children: "Lug\u2018atga 3000 so\u2018z qo\u2018shilyapti" }), _jsx("span", { className: "min-w-40 flex-1", children: _jsx(Bar, { label: "Lug\u2018atga qo\u2018shilgan so\u2018zlar", added: data.added, target: data.target }) }), _jsxs("span", { className: "muted tabular-nums", children: [_jsx("b", { className: "heading font-semibold", children: num(data.added) }), " / ", num(data.target)] })] }));
}
