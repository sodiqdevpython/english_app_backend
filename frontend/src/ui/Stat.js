import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import clsx from 'clsx';
import { ArrowDown, ArrowUp } from 'lucide-react';
/** Ko'rsatkich kartasi. `goodUp=false` — o'sishi yomon bo'lgan ko'rsatkichlar (xarajat) uchun. */
export function Stat({ icon: Icon, label, value, metric, goodUp = true, absolute, note }) {
    let delta = null;
    if (metric && metric.value !== null && metric.previous !== null) {
        if (absolute)
            delta = metric.value - metric.previous;
        else if (metric.previous > 0)
            delta = ((metric.value - metric.previous) / metric.previous) * 100;
    }
    const flat = delta !== null && Math.abs(delta) < (absolute ? 0.05 : 0.5);
    const good = delta !== null && delta > 0 === goodUp;
    return (_jsxs("div", { className: "card p-4 sm:p-5", children: [_jsxs("div", { className: "muted flex items-center gap-2", children: [_jsx(Icon, { className: "size-4.5", "aria-hidden": true }), _jsx("span", { children: label })] }), _jsxs("div", { className: "mt-2 flex flex-wrap items-end justify-between gap-x-3 gap-y-1", children: [_jsx("span", { className: "heading text-2xl font-semibold", children: value }), delta !== null && (_jsxs("span", { title: "Oldingi shuncha kunga nisbatan", className: clsx('inline-flex items-center gap-0.5 text-theme-xs font-medium', flat ? 'muted' : good ? 'text-success-700 dark:text-success-500' : 'text-error-700 dark:text-error-300'), children: [!flat && (delta > 0 ? _jsx(ArrowUp, { className: "size-3.5", "aria-label": "o\u2018sdi" }) : _jsx(ArrowDown, { className: "size-3.5", "aria-label": "kamaydi" })), Math.abs(delta).toFixed(absolute ? 1 : 0), !absolute && '%'] }))] }), note && _jsx("div", { className: "muted mt-1 text-theme-xs", children: note })] }));
}
