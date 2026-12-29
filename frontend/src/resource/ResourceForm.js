import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { useMutation, useQueryClient } from '@tanstack/react-query';
import clsx from 'clsx';
import { ImagePlus, Trash2 } from 'lucide-react';
import { useEffect, useId, useMemo, useRef, useState } from 'react';
import { ApiError, write } from '../lib/api';
import { Button, Card, Switch, useFeedback } from '../ui/kit';
import { RelationSelect } from './RelationSelect';
import { emptyQuestion, JsonField } from './widgets';
const isRelation = (f) => f.type === 'fk' || f.type === 'm2m';
const isWide = (f) => f.type === 'textarea' || f.type === 'json' || f.type === 'm2m' || (f.max_length ?? 0) > 200;
const isSide = (f) => f.type === 'boolean' || f.type === 'image';
function initialValues(meta, row, preset) {
    const values = {};
    for (const f of meta.form) {
        if (f.name in preset)
            values[f.name] = preset[f.name];
        else if (row)
            values[f.name] = isRelation(f) ? (f.type === 'fk' ? (row[f.name] ? [row[f.name]] : []) : row[f.name]) : row[f.name];
        else if (isRelation(f))
            values[f.name] = [];
        else if (f.type === 'boolean')
            values[f.name] = f.default ?? false;
        else
            values[f.name] = f.default ?? (f.type === 'json' ? {} : f.type === 'image' ? null : '');
    }
    return values;
}
/** Forma qiymati -> API qiymati. `undefined` — yuborilmaydi (server standart qiymatni qo'yadi). */
function toApi(f, value) {
    if (f.type === 'fk')
        return value[0]?.id ?? null;
    if (f.type === 'm2m')
        return value.map((v) => v.id);
    if (f.type === 'number' || f.type === 'decimal') {
        if (value === '' || value === null)
            return f.nullable ? null : undefined;
        return Number(value);
    }
    if (f.type === 'choice' && value === '')
        return f.required ? undefined : f.nullable ? null : '';
    return value;
}
/** YouTube havolasi qo'yilsa ham ID ajratib olinadi. */
function youtubeId(value) {
    return /(?:v=|youtu\.be\/|shorts\/|embed\/|live\/)([\w-]{11})/.exec(value)?.[1] ?? value.trim();
}
export function ResourceForm({ meta, row, preset = {}, context = {}, compact, onSaved, onCancel }) {
    const client = useQueryClient();
    const { toast } = useFeedback();
    const [initial] = useState(() => {
        const values = initialValues(meta, row, preset);
        if (meta.key === 'questions' && !row)
            values.content = emptyQuestion(context.taskType);
        return values;
    });
    const [values, setValues] = useState(initial);
    const [saved, setSaved] = useState(initial);
    const [errors, setErrors] = useState({});
    const root = useRef(null);
    const readOnly = row ? !meta.can.change : !meta.can.add;
    const changed = useMemo(() => meta.form.filter((f) => JSON.stringify(values[f.name]) !== JSON.stringify(saved[f.name]) || values[f.name] instanceof File), [meta, values, saved]);
    useEffect(() => {
        if (!changed.length)
            return;
        const warn = (event) => event.preventDefault();
        window.addEventListener('beforeunload', warn);
        return () => window.removeEventListener('beforeunload', warn);
    }, [changed.length]);
    const mutation = useMutation({
        mutationFn: () => {
            const data = {};
            const files = [];
            for (const f of row ? changed : meta.form) {
                const value = values[f.name];
                if (value instanceof File)
                    files.push([f.name, value]);
                else if (f.type !== 'image' || (row && value === null)) {
                    const ready = toApi(f, value);
                    if (ready !== undefined)
                        data[f.name] = ready;
                }
            }
            let body = data;
            if (files.length) {
                const form = new FormData();
                form.set('_data', JSON.stringify(data));
                for (const [name, file] of files)
                    form.set(name, file);
                body = form;
            }
            const path = `/resources/${meta.key}/`;
            return row ? write('PATCH', `${path}${row.id}/`, body) : write('POST', path, body);
        },
        onSuccess: async (next) => {
            setErrors({});
            const fresh = initialValues(meta, next, {});
            setValues(fresh);
            setSaved(fresh);
            toast(row ? 'Saqlandi' : 'Yaratildi');
            await client.invalidateQueries();
            onSaved(next);
        },
        onError: (error) => {
            const fields = error instanceof ApiError ? error.fields : {};
            setErrors(fields);
            const known = Object.keys(fields).filter((name) => meta.form.some((f) => f.name === name));
            const other = Object.entries(fields).filter(([name]) => !known.includes(name)).map(([, message]) => message);
            toast(known.length && !other.length ? 'Ba’zi maydonlarni tekshiring' : other[0] || error.message, 'error');
            requestAnimationFrame(() => root.current?.querySelector('[data-error]')?.scrollIntoView({ block: 'center', behavior: 'smooth' }));
        },
    });
    const field = (f) => (_jsx(FieldRow, { field: f, value: values[f.name], error: errors[f.name], disabled: readOnly, context: { ...context, taskType: row?._task_type ?? context.taskType }, onChange: (value) => {
            setValues((v) => ({ ...v, [f.name]: value }));
            setErrors(({ [f.name]: _, ...rest }) => rest);
        } }, f.name));
    const hidden = new Set(compact ? Object.keys(preset).filter((name) => isRelation(meta.form.find((f) => f.name === name) ?? {})) : []);
    const visible = meta.form.filter((f) => !hidden.has(f.name));
    const side = compact ? [] : visible.filter(isSide);
    const main = compact ? visible : visible.filter((f) => !isSide(f));
    return (_jsxs("form", { ref: root, noValidate: true, onSubmit: (event) => {
            event.preventDefault();
            event.stopPropagation();
            const missing = Object.fromEntries(meta.form.filter((f) => f.required && f.type !== 'json' && isBlank(values[f.name])).map((f) => [f.name, 'Bu maydonni to‘ldiring.']));
            if (Object.keys(missing).length) {
                setErrors(missing);
                toast('Majburiy maydonlarni to‘ldiring', 'error');
            }
            else
                mutation.mutate();
        }, children: [_jsxs("div", { className: clsx('grid items-start gap-6', side.length > 0 && 'lg:grid-cols-[minmax(0,1fr)_320px]'), children: [compact ? (_jsx("div", { className: "grid gap-5 sm:grid-cols-2", children: main.map(field) })) : (_jsx(Card, { title: "Ma\u2019lumotlar", children: _jsx("div", { className: "grid gap-5 sm:grid-cols-2", children: main.map(field) }) })), side.length > 0 && (_jsx(Card, { title: "Ko\u2018rinish", children: _jsx("div", { className: "space-y-5", children: side.map(field) }) }))] }), !readOnly && (_jsxs("div", { className: clsx('flex items-center justify-end gap-3', 'mt-6', !compact && (!row || changed.length > 0) && 'sticky bottom-0 z-10 -mx-1 bg-gray-50/90 px-1 py-4 backdrop-blur-sm dark:bg-gray-900/90'), children: [changed.length > 0 && row && _jsx("span", { className: "muted mr-auto", children: "Saqlanmagan o\u2018zgarishlar bor" }), onCancel && _jsx(Button, { variant: "outline", onClick: onCancel, children: "Bekor qilish" }), _jsx(Button, { type: "submit", busy: mutation.isPending, disabled: row !== null && !changed.length, children: row ? 'Saqlash' : 'Yaratish' })] }))] }));
}
const isBlank = (value) => value === '' || value === null || value === undefined || (Array.isArray(value) && !value.length);
function FieldRow({ field: f, value, error, disabled, context, onChange }) {
    const id = useId();
    const help = f.type !== 'json' || !f.widget ? f.help.replace(/<[^>]+>/g, '') : '';
    const common = { id, disabled, 'aria-invalid': !!error, 'aria-describedby': error || help ? `${id}-note` : undefined };
    if (f.type === 'boolean') {
        return (_jsxs("div", { className: "flex items-start justify-between gap-4", children: [_jsxs("div", { children: [_jsx("p", { className: "heading font-medium", children: f.label }), help && _jsx("p", { className: "muted mt-0.5 text-theme-xs", children: help }), error && _jsx("p", { "data-error": true, className: "text-theme-xs text-error-600 dark:text-error-300", children: error })] }), _jsx(Switch, { label: f.label, checked: Boolean(value), disabled: disabled, onChange: onChange })] }));
    }
    return (_jsxs("div", { className: clsx('min-w-0', isWide(f) && 'sm:col-span-2'), "data-error": error ? '' : undefined, children: [_jsxs("label", { htmlFor: id, className: "heading mb-1.5 block font-medium", children: [f.label, f.required && _jsx("span", { className: "text-error-500", "aria-hidden": true, children: " *" })] }), isRelation(f) ? (disabled ? (_jsx("p", { className: "input bg-gray-100 dark:bg-gray-800", children: value.map((v) => v.label).join(', ') || '—' })) : (_jsx(RelationSelect, { id: id, relation: f.relation, multiple: f.type === 'm2m', value: value, onChange: onChange, invalid: !!error, clearable: !f.required }))) : f.type === 'choice' ? (_jsxs("select", { ...common, className: "input", value: String(value ?? ''), onChange: (e) => onChange(f.choices.find((c) => String(c.value) === e.target.value)?.value ?? ''), children: [(!f.required || isBlank(value)) && _jsx("option", { value: "", children: f.required ? 'Tanlang…' : '—' }), f.choices.map((c) => _jsx("option", { value: c.value, children: c.label }, c.value))] })) : f.type === 'textarea' ? (_jsx("textarea", { ...common, className: "input leading-relaxed", rows: String(value ?? '').length > 400 ? 12 : 4, value: String(value ?? ''), onChange: (e) => onChange(e.target.value) })) : f.type === 'json' ? (_jsx(JsonField, { widget: f.widget, value: value, onChange: onChange, disabled: disabled, context: context })) : f.type === 'image' ? (_jsx(ImageInput, { id: id, value: value, disabled: disabled, required: f.required, onChange: onChange })) : (_jsx("input", { ...common, className: "input", type: f.type === 'number' || f.type === 'decimal' ? 'number' : 'text', step: f.type === 'decimal' ? 'any' : undefined, maxLength: f.widget === 'youtube' ? undefined : (f.max_length ?? undefined), value: String(value ?? ''), onChange: (e) => onChange(e.target.value), onBlur: f.widget === 'youtube' ? (e) => onChange(youtubeId(e.target.value)) : undefined })), f.widget === 'youtube' && typeof value === 'string' && /^[\w-]{11}$/.test(value) && (_jsx("a", { className: "mt-1 inline-block text-theme-xs text-brand-500 hover:underline", href: `https://www.youtube.com/watch?v=${value}`, target: "_blank", rel: "noreferrer", children: "Videoni YouTube\u2019da ochish" })), (error || help) && (_jsx("p", { id: `${id}-note`, className: clsx('mt-1 text-theme-xs', error ? 'text-error-600 dark:text-error-300' : 'muted'), children: error || help }))] }));
}
function ImageInput({ id, value, disabled, required, onChange }) {
    const [preview, setPreview] = useState(null);
    useEffect(() => {
        if (!(value instanceof File))
            return setPreview(value);
        const url = URL.createObjectURL(value);
        setPreview(url);
        return () => URL.revokeObjectURL(url);
    }, [value]);
    return (_jsxs("div", { children: [_jsx("label", { htmlFor: id, className: clsx('flex aspect-video w-full max-w-80 items-center justify-center overflow-hidden rounded-xl border border-dashed border-gray-300 bg-gray-50 dark:border-gray-700 dark:bg-gray-900', !disabled && 'cursor-pointer hover:border-brand-500'), onDragOver: (e) => e.preventDefault(), onDrop: (e) => {
                    e.preventDefault();
                    if (!disabled && e.dataTransfer.files[0])
                        onChange(e.dataTransfer.files[0]);
                }, children: preview ? (_jsx("img", { src: preview, alt: "Tanlangan rasm", className: "size-full object-contain" })) : (_jsxs("span", { className: "muted flex flex-col items-center gap-2 p-4 text-center text-theme-xs", children: [_jsx(ImagePlus, { className: "size-6", "aria-hidden": true }), "Rasm tanlang yoki shu yerga tashlang (SVG, PNG, JPG, WEBP)"] })) }), _jsx("input", { id: id, type: "file", accept: ".svg,.png,.jpg,.jpeg,.webp", className: "sr-only", disabled: disabled, onChange: (e) => { if (e.target.files?.[0])
                    onChange(e.target.files[0]); e.target.value = ''; } }), preview && !disabled && !required && (_jsxs(Button, { variant: "ghost", size: "sm", className: "mt-1", onClick: () => onChange(null), children: [_jsx(Trash2, { className: "size-4" }), " Rasmni olib tashlash"] }))] }));
}
