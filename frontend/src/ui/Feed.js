import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { useInfiniteQuery } from '@tanstack/react-query';
import { BookOpen, ClipboardCheck, Clapperboard, Mic, PlayCircle, RotateCcw, Search, Sparkles, Star, UserPlus, } from 'lucide-react';
import { Fragment } from 'react';
import { Link } from 'react-router';
import { get } from '../lib/api';
import { ago, dateText, dateTimeText, timeText } from '../lib/format';
import { Avatar, Button, Empty, ErrorBox, Skeleton } from './kit';
const ICONS = {
    signup: UserPlus, speaking: Mic, course: BookOpen, lesson: PlayCircle, task: ClipboardCheck, word: Star,
    review: RotateCcw, search: Search, ai_word: Sparkles, shadowing: Clapperboard,
};
export function useFeed(params, live = false) {
    return useInfiniteQuery({
        queryKey: ['feed', params],
        queryFn: ({ pageParam, signal }) => get('/activity/', { ...params, before: pageParam }, signal),
        initialPageParam: null,
        getNextPageParam: (last) => last.next,
        refetchInterval: live ? 30_000 : false,
    });
}
function Line({ item, showUser }) {
    const Icon = ICONS[item.kind] ?? Star;
    const title = item.kind === 'speaking' ? (_jsx(Link, { to: `/conversations/${item.object_id}`, className: "hover:text-brand-500 hover:underline", children: item.title })) : (item.title);
    return (_jsxs("li", { className: "flex gap-3.5 px-5 py-3 sm:px-6", children: [showUser ? (_jsx(Link, { to: `/users/${item.user.id}`, tabIndex: -1, children: _jsx(Avatar, { id: item.user.id, name: item.user.name }) })) : (_jsx("span", { className: "flex size-10 shrink-0 items-center justify-center rounded-full bg-gray-100 text-gray-500 dark:bg-white/5 dark:text-gray-400", children: _jsx(Icon, { className: "size-4.5", "aria-hidden": true }) })), _jsxs("div", { className: "min-w-0 flex-1", children: [_jsxs("p", { className: "muted flex flex-wrap items-center gap-x-1.5", children: [showUser && (_jsxs(_Fragment, { children: [_jsx(Link, { to: `/users/${item.user.id}`, className: "heading font-medium hover:underline", children: item.user.name }), _jsx(Icon, { className: "size-3.5", "aria-hidden": true })] })), _jsx("span", { children: item.label })] }), _jsx("p", { className: "heading truncate", children: title }), item.info && _jsx("p", { className: "muted truncate text-theme-xs", children: item.info })] }), _jsx("time", { dateTime: item.at, title: dateTimeText(item.at), className: "muted shrink-0 text-theme-xs tabular-nums", children: Date.now() - new Date(item.at).getTime() < 86_400_000 ? ago(item.at) : timeText(item.at) })] }));
}
export function FeedList({ feed, showUser = true }) {
    if (feed.error && !feed.data)
        return _jsx(ErrorBox, { error: feed.error, retry: () => void feed.refetch() });
    if (!feed.data) {
        return (_jsx("div", { className: "space-y-3 p-6", children: [1, 2, 3, 4, 5].map((i) => _jsx(Skeleton, { className: "h-12" }, i)) }));
    }
    const items = feed.data.pages.flatMap((p) => p.results);
    if (!items.length)
        return _jsx(Empty, { title: "Hali faollik yo\u2018q" });
    return (_jsxs("div", { className: "pb-3", children: [_jsx("ol", { children: items.map((item, i) => {
                    const day = dateText(item.at);
                    return (_jsxs(Fragment, { children: [(i === 0 || dateText(items[i - 1].at) !== day) && (_jsx("li", { className: "muted bg-gray-50 px-5 py-1.5 text-theme-xs font-medium sm:px-6 dark:bg-white/3", children: day === dateText(new Date().toISOString()) ? 'Bugun' : day })), _jsx(Line, { item: item, showUser: showUser })] }, item.key));
                }) }), feed.hasNextPage && (_jsx("div", { className: "mt-3 text-center", children: _jsx(Button, { variant: "outline", size: "sm", busy: feed.isFetchingNextPage, onClick: () => void feed.fetchNextPage(), children: "Yana ko\u2018rsatish" }) }))] }));
}
