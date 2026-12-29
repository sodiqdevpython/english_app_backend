import { jsx as _jsx } from "react/jsx-runtime";
import { Check, ImageOff, Minus, X } from 'lucide-react';
import { Link } from 'react-router';
import { clock, dateText, dateTimeText, num, secondsText, usd } from '../lib/format';
import { Badge } from '../ui/kit';
const TONE = {
    ready: 'success', completed: 'success', done: 'success', published: 'success', succeeded: 'success',
    in_progress: 'brand', active: 'brand', running: 'brand',
    report_pending: 'warning', pending: 'warning', queued: 'warning', draft: 'warning',
    failed: 'error', '3': 'error', '1': 'success',
};
const TONED = new Set(['status', 'action_flag']);
export function linkTo(resource, id) {
    if (!resource)
        return null;
    if (resource === 'users')
        return `/users/${id}`;
    if (resource === 'conversations')
        return `/conversations/${id}`;
    return `/r/${resource}/${id}`;
}
export function Cell({ column, value }) {
    const { name, type } = column;
    if (type === 'image') {
        return value ? (_jsx("img", { src: value, alt: "", loading: "lazy", className: "h-10 w-16 rounded-md bg-gray-100 object-cover dark:bg-white/5" })) : (_jsx("span", { className: "flex h-10 w-16 items-center justify-center rounded-md bg-gray-100 text-gray-400 dark:bg-white/5", children: _jsx(ImageOff, { className: "size-4", "aria-label": "Rasm yo\u2018q" }) }));
    }
    if (type === 'boolean') {
        if (value === null || value === undefined)
            return _jsx(Minus, { className: "size-4 text-gray-400", "aria-label": "Noma\u2019lum" });
        return value ? _jsx(Check, { className: "size-4.5 text-success-500", "aria-label": "Ha" }) : _jsx(X, { className: "size-4.5 text-gray-400", "aria-label": "Yo\u2018q" });
    }
    if (value === null || value === undefined || value === '')
        return _jsx("span", { className: "text-gray-400", children: "\u2014" });
    if (type === 'band')
        return _jsx(Badge, { tone: "brand", children: Number(value).toFixed(1) });
    if (type === 'choice') {
        const label = column.choices?.find((c) => c.value === value)?.label ?? String(value);
        return _jsx(Badge, { tone: TONED.has(name) ? TONE[String(value)] : 'gray', children: label });
    }
    if (type === 'fk') {
        const ref = value;
        const to = linkTo(column.relation, ref.id);
        return to ? (_jsx(Link, { to: to, onClick: (e) => e.stopPropagation(), className: "line-clamp-2 max-w-72 hover:text-brand-500 hover:underline", children: ref.label })) : (_jsx("span", { className: "line-clamp-2", children: ref.label }));
    }
    if (type === 'm2m')
        return _jsx("span", { children: value.map((v) => v.label).join(', ') || '—' });
    if (type === 'datetime')
        return _jsx("span", { className: "whitespace-nowrap", children: dateTimeText(value) });
    if (type === 'date')
        return _jsx("span", { className: "whitespace-nowrap", children: dateText(value) });
    if (type === 'json') {
        return _jsx("pre", { className: "max-h-72 overflow-auto rounded-lg bg-gray-50 p-3 font-mono text-theme-xs whitespace-pre-wrap scroll-thin dark:bg-gray-900", children: JSON.stringify(value, null, 2) });
    }
    if (typeof value === 'number') {
        let text;
        if (name.endsWith('_usd'))
            text = usd(value);
        else if (name === 'start_ms' || name === 'end_ms')
            text = clock(value);
        else if (name === 'seconds' || name.endsWith('_seconds') || name.endsWith('_sec'))
            text = secondsText(value);
        else if (name.endsWith('_ms'))
            text = `${num(value)} ms`;
        else if (name === 'telegram_id')
            text = String(value);
        else
            text = num(value, Number.isInteger(value) ? 0 : 2);
        return _jsx("span", { className: "whitespace-nowrap tabular-nums", children: text });
    }
    return _jsx("span", { className: "line-clamp-2 max-w-80 break-words", children: String(value) });
}
