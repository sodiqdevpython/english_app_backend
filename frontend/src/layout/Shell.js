import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { useQuery } from '@tanstack/react-query';
import clsx from 'clsx';
import { ChevronDown, ExternalLink, LogOut, Menu, Moon, Search, Sun, X } from 'lucide-react';
import { Suspense, useEffect, useRef, useState } from 'react';
import { Link, NavLink, Outlet, useLocation, useNavigate } from 'react-router';
import { get } from '../lib/api';
import { useAuth, useMe } from '../lib/auth';
import { useDebounced, useDismiss, useUnread } from '../lib/hooks';
import { Boundary } from '../ui/Boundary';
import { Avatar, Button, Skeleton } from '../ui/kit';
import { CONTENT, MAIN, SETTINGS, SYSTEM } from './nav';
export const useResources = () => useQuery({ queryKey: ['resources'], queryFn: () => get('/resources/'), staleTime: 5 * 60_000 });
const itemClass = (active) => clsx('flex w-full items-center gap-3 rounded-lg px-3 py-2.5 text-left font-medium transition-colors', active
    ? 'bg-brand-50 text-brand-600 dark:bg-brand-500/12 dark:text-brand-300'
    : 'text-gray-700 hover:bg-gray-100 dark:text-gray-300 dark:hover:bg-white/5');
function Item({ to, icon: Icon, label, end, count = 0 }) {
    return (_jsxs(NavLink, { to: to, end: end, className: ({ isActive }) => itemClass(isActive), children: [_jsx(Icon, { className: "size-5 shrink-0", "aria-hidden": true }), label, count > 0 && _jsx("span", { className: "ml-auto rounded-full bg-brand-500 px-2 py-0.5 text-theme-xs font-medium text-white tabular-nums", "aria-label": `${count} ta o‘qilmagan`, children: count })] }));
}
function Group({ group, resources }) {
    const { pathname } = useLocation();
    const items = group.resources.flatMap((key) => resources.find((r) => r.key === key) ?? []);
    const active = items.some((r) => pathname === `/r/${r.key}` || pathname.startsWith(`/r/${r.key}/`)) ||
        (pathname.startsWith('/conversations/') && group.resources.includes('conversations'));
    const [open, setOpen] = useState(active);
    useEffect(() => {
        if (active)
            setOpen(true);
    }, [active]);
    if (!items.length)
        return null;
    const Icon = group.icon;
    return (_jsxs("div", { children: [_jsxs("button", { type: "button", "aria-expanded": open, onClick: () => setOpen(!open), className: itemClass(active && !open), children: [_jsx(Icon, { className: "size-5 shrink-0", "aria-hidden": true }), group.label, _jsx(ChevronDown, { className: clsx('ml-auto size-4 transition-transform', open && 'rotate-180'), "aria-hidden": true })] }), open && (_jsx("ul", { className: "mt-1 ml-5.5 space-y-0.5 border-l border-gray-200 pl-3 dark:border-gray-800", children: items.map((r) => (_jsx("li", { children: _jsx(NavLink, { to: `/r/${r.key}`, className: ({ isActive }) => clsx('block rounded-lg px-3 py-2 transition-colors', isActive || (r.key === 'conversations' && pathname.startsWith('/conversations/'))
                            ? 'bg-brand-50 font-medium text-brand-600 dark:bg-brand-500/12 dark:text-brand-300'
                            : 'text-gray-600 hover:bg-gray-100 dark:text-gray-400 dark:hover:bg-white/5'), children: r.label }) }, r.key))) }))] }));
}
function Heading({ children }) {
    return _jsx("p", { className: "px-3 pt-6 pb-2 text-theme-xs text-gray-400", children: children });
}
function Sidebar({ open, close }) {
    const me = useMe();
    const { data: resources } = useResources();
    const { data: unread } = useUnread();
    return (_jsxs(_Fragment, { children: [open && _jsx("div", { className: "fixed inset-0 z-40 bg-gray-950/50 lg:hidden", onClick: close }), _jsxs("aside", { className: clsx('fixed inset-y-0 left-0 z-50 flex w-72 flex-col border-r border-gray-200 bg-white transition-transform dark:border-gray-800 dark:bg-gray-900', !open && 'max-lg:invisible max-lg:-translate-x-full'), children: [_jsxs("div", { className: "flex h-18 shrink-0 items-center justify-between px-6", children: [_jsxs(Link, { to: "/", className: "heading flex items-center gap-3 text-lg font-semibold", children: [_jsx("img", { src: `${import.meta.env.BASE_URL}favicon.svg`, alt: "", className: "size-8" }), "ShokhAcademy"] }), _jsx(Button, { variant: "ghost", size: "icon", className: "lg:hidden", "aria-label": "Menyuni yopish", onClick: close, children: _jsx(X, { className: "size-5" }) })] }), _jsxs("nav", { "aria-label": "Asosiy menyu", className: "flex-1 space-y-1 overflow-y-auto px-4 pt-2 pb-6 scroll-thin", children: [MAIN.filter((i) => i.show(me)).map((i) => (_jsx(Item, { ...i, end: i.to === '/', count: i.to === '/messages' ? unread : 0 }, i.to))), !resources ? (_jsx("div", { className: "space-y-2 pt-6", children: [1, 2, 3, 4].map((i) => (_jsx(Skeleton, { className: "h-10" }, i))) })) : (_jsxs(_Fragment, { children: [_jsx(Heading, { children: "Kontent" }), CONTENT.map((g) => (_jsx(Group, { group: g, resources: resources }, g.label))), _jsx(Heading, { children: "Boshqaruv" }), SYSTEM.map((g) => (_jsx(Group, { group: g, resources: resources }, g.label))), resources.some((r) => r.singleton) && _jsx(Item, { ...SETTINGS })] }))] })] })] }));
}
function GlobalSearch() {
    const navigate = useNavigate();
    const box = useRef(null);
    const input = useRef(null);
    const [open, setOpen] = useState(false);
    const [text, setText] = useState('');
    const q = useDebounced(text.trim());
    useDismiss(box, open, () => setOpen(false));
    useEffect(() => {
        const onKey = (event) => {
            if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'k') {
                event.preventDefault();
                input.current?.focus();
            }
        };
        document.addEventListener('keydown', onKey);
        return () => document.removeEventListener('keydown', onKey);
    }, []);
    const { data, isFetching, error } = useQuery({
        queryKey: ['search', q],
        queryFn: ({ signal }) => get('/search/', { q }, signal),
        enabled: q.length >= 2,
    });
    const go = (url) => {
        navigate(url);
        setOpen(false);
        setText('');
        input.current?.blur();
    };
    return (_jsxs("div", { ref: box, className: "relative w-full max-w-md", children: [_jsx(Search, { className: "pointer-events-none absolute top-1/2 left-3.5 size-4.5 -translate-y-1/2 text-gray-400", "aria-hidden": true }), _jsx("input", { ref: input, type: "search", "aria-label": "Umumiy qidiruv", placeholder: "Foydalanuvchi, dars, so\u2018z\u2026", className: "input h-11 pr-16 pl-10.5", value: text, onFocus: () => setOpen(true), onChange: (e) => {
                    setText(e.target.value);
                    setOpen(true);
                }, onKeyDown: (e) => {
                    const first = data?.[0]?.items[0];
                    if (e.key === 'Enter' && first && q === text.trim())
                        go(first.url);
                } }), _jsx("kbd", { className: "muted pointer-events-none absolute top-1/2 right-3 hidden -translate-y-1/2 rounded border border-gray-200 px-1.5 font-sans text-theme-xs sm:block dark:border-gray-700", children: "Ctrl K" }), open && q.length >= 2 && (_jsxs("div", { className: "pop-in card absolute z-30 mt-2 max-h-96 w-full overflow-y-auto p-2 shadow-theme-lg scroll-thin", children: [data?.map((group) => (_jsxs("div", { children: [_jsx("p", { className: "muted px-3 pt-2 pb-1 text-theme-xs", children: group.label }), group.items.map((item) => (_jsx("button", { type: "button", onClick: () => go(item.url), className: "block w-full truncate rounded-lg px-3 py-2 text-left hover:bg-gray-100 dark:hover:bg-white/5", children: item.label }, item.id)))] }, group.label))), !data?.length && _jsx("p", { className: "muted px-3 py-2", children: error ? error.message : isFetching ? 'Qidirilmoqda…' : 'Hech narsa topilmadi' })] }))] }));
}
function ThemeButton() {
    const [dark, setDark] = useState(() => document.documentElement.classList.contains('dark'));
    return (_jsx(Button, { variant: "outline", size: "icon", className: "size-11 rounded-full", "aria-label": dark ? 'Yorug‘ rejim' : 'Qorong‘i rejim', onClick: () => {
            document.documentElement.classList.toggle('dark', !dark);
            localStorage.setItem('theme', dark ? 'light' : 'dark');
            setDark(!dark);
        }, children: dark ? _jsx(Sun, { className: "size-5" }) : _jsx(Moon, { className: "size-5" }) }));
}
function AccountMenu() {
    const me = useMe();
    const { logout } = useAuth();
    const [open, setOpen] = useState(false);
    const box = useRef(null);
    useDismiss(box, open, () => setOpen(false));
    const item = 'flex w-full items-center gap-2 rounded-lg px-3 py-2 text-left hover:bg-gray-100 dark:hover:bg-white/5';
    return (_jsxs("div", { ref: box, className: "relative", children: [_jsxs("button", { type: "button", "aria-expanded": open, "aria-label": "Akkaunt", onClick: () => setOpen(!open), className: "flex items-center gap-2.5 rounded-full", children: [_jsx(Avatar, { id: me.id, name: me.name }), _jsx("span", { className: "heading hidden max-w-32 truncate font-medium sm:block", children: me.name }), _jsx(ChevronDown, { className: "hidden size-4 text-gray-400 sm:block", "aria-hidden": true })] }), open && (_jsxs("div", { className: "pop-in card absolute right-0 z-30 mt-3 w-60 p-2 shadow-theme-lg", children: [_jsxs("div", { className: "px-3 py-2", children: [_jsx("p", { className: "heading font-medium", children: me.name }), _jsxs("p", { className: "muted text-theme-xs", children: ["@", me.username, " \u00B7 ", me.is_superuser ? 'superadmin' : 'xodim'] })] }), _jsxs("a", { href: "/admin/", className: item, children: [_jsx(ExternalLink, { className: "size-4" }), " Eski Django admin"] }), _jsxs("button", { type: "button", className: item, onClick: logout, children: [_jsx(LogOut, { className: "size-4" }), " Chiqish"] })] }))] }));
}
export function Shell() {
    const [menu, setMenu] = useState(false);
    const { pathname } = useLocation();
    useEffect(() => {
        setMenu(false);
        window.scrollTo(0, 0);
    }, [pathname]);
    return (_jsxs("div", { className: "min-h-dvh", children: [_jsx(Sidebar, { open: menu, close: () => setMenu(false) }), _jsxs("div", { className: "lg:pl-72", children: [_jsxs("header", { className: "sticky top-0 z-20 flex h-18 items-center gap-3 border-b border-gray-200 bg-white px-4 sm:px-6 dark:border-gray-800 dark:bg-gray-900", children: [_jsx(Button, { variant: "outline", size: "icon", className: "size-11 lg:hidden", "aria-label": "Menyuni ochish", onClick: () => setMenu(true), children: _jsx(Menu, { className: "size-5" }) }), _jsx(GlobalSearch, {}), _jsxs("div", { className: "ml-auto flex items-center gap-3", children: [_jsx(ThemeButton, {}), _jsx(AccountMenu, {})] })] }), _jsx("main", { className: "mx-auto max-w-384 p-4 sm:p-6", children: _jsx(Suspense, { fallback: _jsx(Skeleton, { className: "h-96" }), children: _jsx(Boundary, { children: _jsx(Outlet, {}) }, pathname) }) })] })] }));
}
