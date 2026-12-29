import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { useInfiniteQuery } from '@tanstack/react-query';
import clsx from 'clsx';
import { ArrowLeft, Search, UserRound } from 'lucide-react';
import { useState } from 'react';
import { Link, useSearchParams } from 'react-router';
import { get } from '../lib/api';
import { useMe } from '../lib/auth';
import { ago } from '../lib/format';
import { useDebounced, useTitle } from '../lib/hooks';
import { Chat } from '../ui/Chat';
import { Avatar, Button, buttonClass, Card, Empty, ErrorBox, PageHead, Segmented, Skeleton } from '../ui/kit';
export default function MessagesPage() {
    useTitle('Xabarlar');
    const me = useMe();
    const [url, setUrl] = useSearchParams();
    const [text, setText] = useState('');
    const q = useDebounced(text.trim());
    const unread = url.get('unread') ?? '';
    const current = Number(url.get('user')) || null;
    const patch = (name, value) => setUrl((old) => {
        const next = new URLSearchParams(old);
        if (value)
            next.set(name, value);
        else
            next.delete(name);
        return next;
    }, { replace: true });
    const { data, error, refetch, hasNextPage, fetchNextPage, isFetchingNextPage } = useInfiniteQuery({
        queryKey: ['messages', 'threads', q, unread],
        queryFn: ({ pageParam, signal }) => get('/messages/', { q, unread, page: pageParam }, signal),
        initialPageParam: 1,
        getNextPageParam: (last) => (last.page < last.pages ? last.page + 1 : undefined),
        refetchInterval: 15_000,
    });
    const threads = data?.pages.flatMap((p) => p.results);
    const open = threads?.find((t) => t.id === current);
    return (_jsxs(_Fragment, { children: [_jsx(PageHead, { title: "Xabarlar", subtitle: "O\u2018quvchilar bilan Telegram bot orqali yozishma", actions: me.can.send && _jsx(Link, { to: "/users", className: buttonClass('outline'), children: "O\u2018quvchilarga yangi xabar" }) }), _jsxs("div", { className: "grid items-start gap-6 lg:grid-cols-[360px_minmax(0,1fr)]", children: [_jsxs(Card, { flush: true, className: clsx(current && 'max-lg:hidden'), children: [_jsxs("div", { className: "space-y-3 p-4", children: [_jsxs("div", { className: "relative", children: [_jsx(Search, { className: "pointer-events-none absolute top-1/2 left-3 size-4 -translate-y-1/2 text-gray-400", "aria-hidden": true }), _jsx("input", { type: "search", className: "input h-9 py-1.5 pl-9", "aria-label": "Yozishma qidirish", placeholder: "Ism yoki username\u2026", value: text, onChange: (e) => setText(e.target.value) })] }), _jsx(Segmented, { label: "Holat", value: unread, options: [{ value: '', label: 'Hammasi' }, { value: '1', label: 'O‘qilmagan' }], onChange: (value) => patch('unread', value) })] }), error && !data ? _jsx(ErrorBox, { error: error, retry: () => void refetch() }) : !threads ? _jsx("div", { className: "p-4", children: _jsx(Skeleton, { className: "h-64" }) }) : !threads.length ? (_jsx(Empty, { title: unread ? 'Hamma javoblar o‘qilgan' : 'Yozishma yo‘q', hint: unread || q ? undefined : 'Botga yozgan o‘quvchilar ham shu yerda chiqadi.' })) : (_jsxs("ul", { className: "max-h-[60dvh] overflow-y-auto rounded-b-2xl border-t border-gray-100 scroll-thin dark:border-gray-800", children: [threads.map((t) => (_jsx("li", { children: _jsxs("button", { type: "button", "aria-current": t.id === current || undefined, onClick: () => patch('user', String(t.id)), className: clsx('flex w-full items-center gap-3 px-4 py-3 text-left', t.id === current ? 'bg-brand-50 dark:bg-brand-500/12' : 'hover:bg-gray-50 dark:hover:bg-white/3'), children: [_jsx(Avatar, { id: t.id, name: t.name }), _jsxs("span", { className: "min-w-0 flex-1", children: [_jsxs("span", { className: "flex items-baseline justify-between gap-2", children: [_jsx("span", { className: "heading truncate font-medium", children: t.name }), _jsx("span", { className: "muted shrink-0 text-theme-xs", children: ago(t.last.at) })] }), _jsxs("span", { className: "flex items-center justify-between gap-2", children: [_jsxs("span", { className: clsx('truncate', t.unread ? 'heading font-medium' : 'muted'), children: [t.last.direction === 'out' && (t.last.status === 'failed' ? 'Yetib bormadi: ' : 'Siz: '), t.last.text] }), t.unread > 0 && _jsx("span", { className: "shrink-0 rounded-full bg-brand-500 px-2 py-0.5 text-theme-xs font-medium text-white tabular-nums", children: t.unread })] })] })] }) }, t.id))), hasNextPage && _jsx("li", { className: "p-3 text-center", children: _jsx(Button, { variant: "ghost", size: "sm", busy: isFetchingNextPage, onClick: () => void fetchNextPage(), children: "Yana ko\u2018rsatish" }) })] }))] }), _jsx(Card, { className: clsx(!current && 'max-lg:hidden'), title: current ? (_jsxs("span", { className: "flex items-center gap-2", children: [_jsx("button", { type: "button", className: "lg:hidden", "aria-label": "Ro\u2018yxatga qaytish", onClick: () => patch('user', ''), children: _jsx(ArrowLeft, { className: "size-5" }) }), open?.name ?? 'Yozishma'] })) : undefined, actions: current && _jsxs(Link, { to: `/users/${current}`, className: buttonClass('outline', 'sm'), children: [_jsx(UserRound, { className: "size-4" }), " Profili"] }), children: current ? _jsx(Chat, { id: current, className: "h-[60dvh]" }, current) : _jsx(Empty, { title: "Yozishmani tanlang", hint: "Chapdagi ro\u2018yxatdan o\u2018quvchini oching." }) })] })] }));
}
