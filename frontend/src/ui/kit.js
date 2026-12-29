import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import clsx from 'clsx';
import { ChevronLeft, ChevronRight, Inbox, Loader2, TriangleAlert, X } from 'lucide-react';
import { createContext, use, useCallback, useEffect, useId, useMemo, useRef, useState, } from 'react';
import { createPortal } from 'react-dom';
// ---------------------------------------------------------------- tugma
const BUTTON = {
    primary: 'bg-brand-500 text-white shadow-theme-xs hover:bg-brand-600 disabled:bg-brand-300 dark:disabled:bg-brand-900',
    outline: 'border border-gray-300 bg-white text-gray-700 shadow-theme-xs hover:bg-gray-50 disabled:text-gray-400 dark:border-gray-700 dark:bg-gray-800 dark:text-gray-300 dark:hover:bg-white/5 dark:disabled:text-gray-600',
    danger: 'bg-error-600 text-white shadow-theme-xs hover:bg-error-700 disabled:opacity-50',
    ghost: 'text-gray-500 hover:bg-gray-100 hover:text-gray-700 dark:text-gray-400 dark:hover:bg-white/5 dark:hover:text-gray-200',
};
export function buttonClass(variant = 'primary', size = 'md') {
    return clsx('inline-flex shrink-0 items-center justify-center gap-2 rounded-lg font-medium whitespace-nowrap transition-colors', size === 'sm' && 'h-9 px-3 text-theme-sm', size === 'md' && 'h-11 px-4.5 text-theme-sm', size === 'icon' && 'size-9', BUTTON[variant]);
}
export function Button({ variant, size, busy, className, children, disabled, ...rest }) {
    return (_jsxs("button", { type: "button", className: clsx(buttonClass(variant, size), className), disabled: disabled || busy, ...rest, children: [busy && _jsx(Loader2, { className: "size-4 animate-spin", "aria-hidden": true }), children] }));
}
// ---------------------------------------------------------------- belgi, avatar, karta
const TONES = {
    brand: 'bg-brand-50 text-brand-600 dark:bg-brand-500/15 dark:text-brand-300',
    success: 'bg-success-50 text-success-700 dark:bg-success-500/15 dark:text-success-500',
    error: 'bg-error-50 text-error-700 dark:bg-error-500/15 dark:text-error-300',
    warning: 'bg-warning-50 text-warning-700 dark:bg-warning-500/15 dark:text-warning-400',
    gray: 'bg-gray-100 text-gray-700 dark:bg-white/5 dark:text-gray-300',
};
export function Badge({ tone = 'gray', children }) {
    return (_jsx("span", { className: clsx('inline-flex items-center gap-1 rounded-full px-2.5 py-0.5 text-theme-xs font-medium whitespace-nowrap', TONES[tone]), children: children }));
}
const AVATAR = [
    'bg-brand-100 text-brand-700 dark:bg-brand-500/20 dark:text-brand-300',
    'bg-success-50 text-success-700 dark:bg-success-500/20 dark:text-success-500',
    'bg-warning-50 text-warning-700 dark:bg-warning-500/20 dark:text-warning-400',
    'bg-error-50 text-error-700 dark:bg-error-500/20 dark:text-error-300',
];
export function Avatar({ id, name, size = 'md', online }) {
    return (_jsxs("span", { className: "relative inline-flex shrink-0", "aria-hidden": true, children: [_jsx("span", { className: clsx('inline-flex items-center justify-center rounded-full font-semibold uppercase', size === 'sm' && 'size-8 text-theme-xs', size === 'md' && 'size-10 text-theme-sm', size === 'lg' && 'size-18 text-2xl', AVATAR[id % AVATAR.length]), children: name.replace(/^@/, '').slice(0, size === 'sm' ? 1 : 2) }), online && (_jsx("span", { className: clsx('absolute rounded-full border-2 border-white bg-success-500 dark:border-gray-dark', size === 'lg' ? 'right-1 bottom-1 size-4' : 'right-0 bottom-0 size-3') }))] }));
}
export function Card({ title, subtitle, actions, children, className, flush }) {
    return (_jsxs("section", { className: clsx('card min-w-0', className), children: [(title || actions) && (_jsxs("header", { className: "flex flex-wrap items-start justify-between gap-3 px-5 pt-5 sm:px-6", children: [_jsxs("div", { className: "min-w-0 flex-1 basis-40", children: [_jsx("h2", { className: "heading text-base font-semibold", children: title }), subtitle && _jsx("p", { className: "muted mt-0.5 text-theme-sm", children: subtitle })] }), actions && _jsx("div", { className: "flex items-center gap-2", children: actions })] })), _jsx("div", { className: clsx(!flush && 'p-5 sm:p-6', flush && (title || actions) && 'pt-4'), children: children })] }));
}
export function PageHead({ title, subtitle, back, actions }) {
    return (_jsxs("div", { className: "mb-6 flex flex-wrap items-end justify-between gap-4", children: [_jsxs("div", { className: "min-w-0", children: [back, _jsx("h1", { className: "heading text-2xl font-semibold text-balance", children: title }), subtitle && _jsx("p", { className: "muted mt-1", children: subtitle })] }), actions && _jsx("div", { className: "flex flex-wrap items-center gap-2", children: actions })] }));
}
// ---------------------------------------------------------------- holatlar
export function Skeleton({ className }) {
    return _jsx("div", { className: clsx('animate-pulse rounded-lg bg-gray-100 dark:bg-white/5', className) });
}
export function Empty({ title = 'Hozircha ma’lumot yo‘q', hint, children }) {
    return (_jsxs("div", { className: "flex flex-col items-center px-6 py-12 text-center", children: [_jsx("span", { className: "mb-3 inline-flex size-12 items-center justify-center rounded-full bg-gray-100 text-gray-400 dark:bg-white/5", children: _jsx(Inbox, { className: "size-6", "aria-hidden": true }) }), _jsx("p", { className: "heading font-medium", children: title }), hint && _jsx("p", { className: "muted mt-1 max-w-sm", children: hint }), children && _jsx("div", { className: "mt-4", children: children })] }));
}
export function ErrorBox({ error, retry }) {
    return (_jsxs("div", { className: "flex flex-col items-center px-6 py-12 text-center", role: "alert", children: [_jsx(TriangleAlert, { className: "mb-3 size-8 text-error-500", "aria-hidden": true }), _jsx("p", { className: "heading font-medium", children: error?.message || 'Xatolik yuz berdi' }), retry && (_jsx(Button, { variant: "outline", size: "sm", className: "mt-4", onClick: retry, children: "Qayta urinish" }))] }));
}
// ---------------------------------------------------------------- sahifalash va tablar
export function Pagination({ page, pages, count, pageSize, onPage }) {
    if (count === 0)
        return null;
    return (_jsxs("div", { className: "flex flex-wrap items-center justify-between gap-3 border-t border-gray-100 px-5 py-3.5 dark:border-gray-800 sm:px-6", children: [_jsxs("p", { className: "muted text-theme-xs tabular-nums", children: [(page - 1) * pageSize + 1, "\u2013", Math.min(page * pageSize, count), " / ", count] }), pages > 1 && (_jsxs("div", { className: "flex items-center gap-2", children: [_jsx(Button, { variant: "outline", size: "icon", "aria-label": "Oldingi sahifa", disabled: page <= 1, onClick: () => onPage(page - 1), children: _jsx(ChevronLeft, { className: "size-4" }) }), _jsxs("span", { className: "px-1 text-theme-sm tabular-nums", children: [page, " / ", pages] }), _jsx(Button, { variant: "outline", size: "icon", "aria-label": "Keyingi sahifa", disabled: page >= pages, onClick: () => onPage(page + 1), children: _jsx(ChevronRight, { className: "size-4" }) })] }))] }));
}
export function Segmented({ value, options, onChange, label }) {
    return (_jsx("div", { role: "group", "aria-label": label, className: "inline-flex max-w-full flex-wrap gap-0.5 rounded-lg bg-gray-100 p-0.5 dark:bg-gray-800", children: options.map((o) => (_jsx("button", { type: "button", "aria-pressed": o.value === value, onClick: () => onChange(o.value), className: clsx('h-8 rounded-md px-3 text-theme-sm font-medium whitespace-nowrap transition-colors', o.value === value
                ? 'bg-white text-gray-900 shadow-theme-xs dark:bg-gray-700 dark:text-white'
                : 'text-gray-500 hover:text-gray-800 dark:text-gray-400 dark:hover:text-gray-200'), children: o.label }, o.value))) }));
}
export function Switch({ checked, onChange, disabled, label }) {
    return (_jsx("button", { type: "button", role: "switch", "aria-checked": checked, "aria-label": label, disabled: disabled, onClick: (event) => {
            event.stopPropagation();
            onChange(!checked);
        }, className: clsx('relative block h-6 w-11 shrink-0 rounded-full transition-colors disabled:opacity-50', checked ? 'bg-brand-500' : 'bg-gray-300 dark:bg-gray-700'), children: _jsx("span", { className: clsx('absolute top-0.5 left-0.5 size-5 rounded-full bg-white shadow-theme-xs transition-transform', checked && 'translate-x-5') }) }));
}
// ---------------------------------------------------------------- oyna
export function Modal({ title, open, onClose, children, footer, wide }) {
    const ref = useRef(null);
    const titleId = useId();
    useEffect(() => {
        const dialog = ref.current;
        if (open && dialog && !dialog.open)
            dialog.showModal();
    }, [open]);
    if (!open)
        return null;
    return createPortal(_jsx("dialog", { ref: ref, "aria-labelledby": titleId, onCancel: (event) => {
            event.preventDefault();
            onClose();
        }, onPointerDown: (event) => event.target === event.currentTarget && onClose(), className: clsx('card m-auto max-h-[92dvh] w-[calc(100%-2rem)] overflow-hidden p-0 text-gray-700 backdrop:bg-gray-950/50 backdrop:backdrop-blur-xs dark:text-gray-300', wide ? 'max-w-4xl' : 'max-w-lg'), children: _jsxs("div", { className: "pop-in flex max-h-[92dvh] flex-col", children: [_jsxs("header", { className: "flex items-center justify-between gap-4 border-b border-gray-100 px-6 py-4 dark:border-gray-800", children: [_jsx("h2", { id: titleId, className: "heading text-lg font-semibold", children: title }), _jsx(Button, { variant: "ghost", size: "icon", "aria-label": "Yopish", onClick: onClose, children: _jsx(X, { className: "size-5" }) })] }), _jsx("div", { className: "min-h-0 flex-1 overflow-y-auto px-6 py-5 scroll-thin", children: children }), footer && (_jsx("footer", { className: "flex flex-wrap justify-end gap-3 border-t border-gray-100 px-6 py-4 dark:border-gray-800", children: footer }))] }) }), document.body);
}
const FeedbackContext = createContext(null);
let toastId = 0;
export function FeedbackProvider({ children }) {
    const [toasts, setToasts] = useState([]);
    const [ask, setAsk] = useState(null);
    const toast = useCallback((text, tone = 'success') => {
        const id = ++toastId;
        setToasts((list) => [...list.slice(-3), { id, tone, text }]);
        setTimeout(() => setToasts((list) => list.filter((t) => t.id !== id)), tone === 'error' ? 7000 : 4000);
    }, []);
    const value = useMemo(() => ({
        toast,
        fail: (error) => toast(error?.message || 'Xatolik yuz berdi', 'error'),
        confirm: (next) => new Promise((resolve) => setAsk({ ...next, done: resolve })),
    }), [toast]);
    const answer = (ok) => {
        ask?.done(ok);
        setAsk(null);
    };
    return (_jsxs(FeedbackContext, { value: value, children: [children, _jsx(Modal, { open: ask !== null, onClose: () => answer(false), title: ask?.title, footer: _jsxs(_Fragment, { children: [_jsx(Button, { variant: "outline", onClick: () => answer(false), children: "Bekor qilish" }), _jsx(Button, { variant: ask?.danger ? 'danger' : 'primary', onClick: () => answer(true), children: ask?.action })] }), children: _jsx("div", { className: "leading-relaxed", children: ask?.text }) }), _jsx(ToastStack, { toasts: toasts })] }));
}
function ToastStack({ toasts }) {
    const ref = useRef(null);
    useEffect(() => {
        const node = ref.current;
        if (!node)
            return;
        if (node.matches(':popover-open'))
            node.hidePopover();
        if (toasts.length)
            node.showPopover();
    }, [toasts]);
    return (_jsx("div", { ref: ref, popover: "manual", role: "status", className: "fixed inset-auto top-20 right-4 m-0 w-88 max-w-[calc(100vw-2rem)] space-y-2 overflow-visible border-0 bg-transparent p-0", children: toasts.map((t) => (_jsx("div", { className: clsx('pop-in card border-l-4 px-4 py-3 whitespace-pre-line text-gray-800 shadow-theme-lg dark:text-white/90', t.tone === 'success' ? 'border-l-success-500' : 'border-l-error-500'), children: t.text }, t.id))) }));
}
export function useFeedback() {
    const value = use(FeedbackContext);
    if (!value)
        throw new Error('FeedbackProvider yo‘q');
    return value;
}
