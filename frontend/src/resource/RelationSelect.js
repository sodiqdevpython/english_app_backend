import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { useQuery } from '@tanstack/react-query';
import clsx from 'clsx';
import { Check, ChevronDown, X } from 'lucide-react';
import { useRef, useState } from 'react';
import { get } from '../lib/api';
import { useDebounced, useDismiss } from '../lib/hooks';
export const optionsPath = (relation) => relation === 'users' ? '/users/options/' : `/resources/${relation}/options/`;
/** Bog'langan yozuvni qidirib tanlash (bitta yoki bir nechta). */
export function RelationSelect({ relation, value, onChange, multiple, placeholder = 'Tanlang…', id, invalid, clearable = true }) {
    const [open, setOpen] = useState(false);
    const [text, setText] = useState('');
    const q = useDebounced(text, 250);
    const box = useRef(null);
    useDismiss(box, open, () => setOpen(false));
    const { data, isFetching, error } = useQuery({
        queryKey: ['options', relation, q],
        queryFn: ({ signal }) => get(optionsPath(relation), { q }, signal),
        enabled: open,
    });
    const selected = new Set(value.map((v) => v.id));
    const pick = (option) => {
        if (!multiple) {
            onChange([option]);
            setOpen(false);
            setText('');
        }
        else
            onChange(selected.has(option.id) ? value.filter((v) => v.id !== option.id) : [...value, option]);
    };
    return (_jsxs("div", { ref: box, className: "relative", children: [_jsxs("div", { className: clsx('input flex min-h-11 cursor-pointer flex-wrap items-center gap-1.5 py-1.5 pr-9', invalid && 'border-error-300'), onClick: () => setOpen(true), children: [multiple
                        ? value.map((v) => (_jsxs("span", { className: "inline-flex items-center gap-1 rounded-md bg-gray-100 px-2 py-0.5 text-theme-xs dark:bg-white/10", children: [v.label, _jsx("button", { type: "button", "aria-label": `${v.label}ni olib tashlash`, onClick: (e) => { e.stopPropagation(); onChange(value.filter((x) => x.id !== v.id)); }, children: _jsx(X, { className: "size-3" }) })] }, v.id)))
                        : value[0] && !open && _jsx("span", { className: "truncate", children: value[0].label }), _jsx("input", { id: id, role: "combobox", "aria-expanded": open, "aria-invalid": invalid, autoComplete: "off", value: text, onFocus: () => setOpen(true), onChange: (e) => setText(e.target.value), placeholder: value.length && !open ? '' : open ? 'Qidirish…' : placeholder, className: clsx('min-w-16 flex-1 bg-transparent outline-none placeholder:text-gray-400', !multiple && value[0] && !open && 'absolute inset-0 opacity-0') }), !multiple && clearable && value[0] ? (_jsx("button", { type: "button", "aria-label": "Tozalash", className: "absolute right-3 z-1 text-gray-400 hover:text-gray-600", onClick: (e) => { e.stopPropagation(); onChange([]); }, children: _jsx(X, { className: "size-4" }) })) : (_jsx(ChevronDown, { className: "pointer-events-none absolute right-3 size-4 text-gray-400", "aria-hidden": true }))] }), open && (_jsxs("ul", { role: "listbox", className: "pop-in absolute z-30 mt-1 max-h-64 w-full min-w-56 overflow-y-auto rounded-lg border border-gray-200 bg-white p-1 shadow-theme-lg scroll-thin dark:border-gray-700 dark:bg-gray-800", children: [data?.map((option) => (_jsx("li", { role: "option", "aria-selected": selected.has(option.id), children: _jsxs("button", { type: "button", onClick: () => pick(option), className: "flex w-full items-center justify-between gap-2 rounded-md px-3 py-2 text-left hover:bg-gray-100 dark:hover:bg-white/5", children: [_jsx("span", { className: "min-w-0 truncate", children: option.label }), selected.has(option.id) && _jsx(Check, { className: "size-4 shrink-0 text-brand-500" })] }) }, option.id))), !data?.length && (_jsx("li", { className: "muted px-3 py-2", children: error ? error.message : isFetching ? 'Qidirilmoqda…' : 'Topilmadi' }))] }))] }));
}
