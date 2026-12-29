import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import clsx from 'clsx';
import { ArrowDown, ArrowUp, Equal } from 'lucide-react';
export const TREND = {
    up: { label: 'O‘smoqda', text: 'text-success-700 dark:text-success-500', fill: 'var(--color-success-500)' },
    flat: { label: 'Barqaror', text: 'muted', fill: 'var(--chart-past)' },
    down: { label: 'Pasaymoqda', text: 'text-error-700 dark:text-error-300', fill: 'var(--color-error-500)' },
};
export const signed = (value, digits = 1) => `${value > 0 ? '+' : value < 0 ? '−' : ''}${Math.abs(value).toFixed(digits)}`;
/** Belgi yo'nalishni (o'sdi/kamaydi), rang esa yaxshi-yomonligini bildiradi. */
export function Delta({ change, digits = 1, unit = '', className }) {
    const Icon = change.trend === 'flat' ? Equal : change.delta > 0 ? ArrowUp : ArrowDown;
    return (_jsxs("span", { className: clsx('inline-flex items-center gap-0.5 font-medium whitespace-nowrap tabular-nums', TREND[change.trend].text, className), title: `${change.before.toFixed(digits)} → ${change.now.toFixed(digits)}`, children: [_jsx(Icon, { className: "size-3.5", "aria-hidden": true }), signed(change.delta, digits), unit] }));
}
/** "go → went", "+ the" (tushib qolgan), "− to" (ortiqcha) */
export function MistakeWords({ mistake: m }) {
    const wrong = _jsx("span", { className: "text-error-700 line-through dark:text-error-300", children: m.wrong });
    const right = _jsx("span", { className: "font-semibold text-success-700 dark:text-success-500", children: m.right });
    if (m.kind === 'missing')
        return _jsxs(_Fragment, { children: [right, " ", _jsx("span", { className: "muted text-theme-xs", children: "tushib qoladi" })] });
    if (m.kind === 'extra')
        return _jsxs(_Fragment, { children: [wrong, " ", _jsx("span", { className: "muted text-theme-xs", children: "ortiqcha" })] });
    return _jsxs(_Fragment, { children: [wrong, " ", _jsx("span", { className: "muted", children: "\u2192" }), " ", right] });
}
