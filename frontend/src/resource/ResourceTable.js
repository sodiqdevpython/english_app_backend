import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { keepPreviousData, useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import clsx from 'clsx';
import { ArrowDown, ArrowUp, Download, Plus, Search, SlidersHorizontal, Trash2 } from 'lucide-react';
import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router';
import { download, get, write } from '../lib/api';
import { useDebounced } from '../lib/hooks';
import { Button, Empty, ErrorBox, Modal, Pagination, Skeleton, Switch, useFeedback } from '../ui/kit';
import { Cell, linkTo } from './Cell';
import { RelationSelect } from './RelationSelect';
import { ResourceForm } from './ResourceForm';
export const useMeta = (key) => useQuery({ queryKey: ['meta', key], queryFn: () => get(`/resources/${key}/meta/`), staleTime: 5 * 60_000 });
const EMPTY = { q: '', page: 1, ordering: '', filters: {} };
/**
 * Istalgan bo'limning jadvali. `fixed` — o'zgarmas filtr (masalan, {course: 5}): shu ustun yashiriladi,
 * yangi yozuv shu qiymat bilan yaratiladi.
 */
export function ResourceTable({ resource, fixed, state: controlled, onState, context }) {
    const navigate = useNavigate();
    const client = useQueryClient();
    const { toast, fail, confirm } = useFeedback();
    const [local, setLocal] = useState(EMPTY);
    const state = controlled ?? local;
    const setState = onState ?? setLocal;
    const [text, setText] = useState(state.q);
    const search = useDebounced(text);
    const [picked, setPicked] = useState(new Set());
    const [filtersOpen, setFiltersOpen] = useState(Object.keys(state.filters).length > 0);
    const [editing, setEditing] = useState(null);
    const { data: meta, error: metaError, refetch: refetchMeta } = useMeta(resource);
    useEffect(() => {
        if (search !== state.q)
            setState({ ...state, q: search, page: 1 });
        // faqat yozilgan matn o'zgarganda
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, [search]);
    const params = {
        ...state.filters,
        ...Object.fromEntries(Object.entries(fixed ?? {}).map(([name, ref]) => [name, ref.id])),
        q: state.q,
        ordering: state.ordering,
    };
    const list = useQuery({
        queryKey: ['list', resource, params, state.page],
        queryFn: ({ signal }) => get(`/resources/${resource}/`, { ...params, page: state.page }, signal),
        placeholderData: keepPreviousData,
        enabled: !!meta,
    });
    const listKey = JSON.stringify([params, state.page]);
    useEffect(() => setPicked(new Set()), [listKey]);
    const toggle = useMutation({
        mutationFn: ({ row, name, value }) => write('PATCH', `/resources/${resource}/${row.id}/`, { [name]: value }),
        onError: fail,
        onSettled: () => client.invalidateQueries({ queryKey: ['list', resource] }),
    });
    const act = useMutation({
        mutationFn: (action) => write('POST', `/resources/${resource}/actions/`, { action, ids: [...picked] }),
        onSuccess: (result) => {
            toast(result.detail);
            setPicked(new Set());
            void client.invalidateQueries();
        },
        onError: fail,
    });
    const exporting = useMutation({
        mutationFn: () => download(`/resources/${resource}/export/`, params, `${resource}.csv`),
        onError: fail,
    });
    if (metaError)
        return _jsx(ErrorBox, { error: metaError, retry: () => void refetchMeta() });
    if (!meta)
        return _jsx(TableSkeleton, {});
    const columns = meta.columns.filter((c) => !fixed || !(c.name in fixed));
    const filters = meta.filters.filter((f) => !fixed || !(f.name in fixed));
    const selectable = meta.actions.length > 0 || meta.can.delete;
    const editable = new Set(meta.can.change ? meta.form.map((f) => f.name) : []);
    const rows = list.data?.results ?? [];
    const allPicked = rows.length > 0 && rows.every((r) => picked.has(r.id));
    const activeFilters = Object.values(state.filters).filter(Boolean).length;
    // Ichida o'z bo'limlari bor yozuv alohida sahifada, qolganlari shu yerning o'zida oynada ochiladi
    const inModal = !!fixed && meta.children.length === 0 && resource !== 'conversations';
    const open = (row) => (inModal ? void openModal(row) : navigate(linkTo(resource, row.id)));
    const openModal = async (row) => {
        try {
            setEditing({ row: await get(`/resources/${resource}/${row.id}/`) });
        }
        catch (error) {
            fail(error);
        }
    };
    const sort = (c) => setState({ ...state, page: 1, ordering: state.ordering === c.name ? `-${c.name}` : state.ordering === `-${c.name}` ? '' : c.name });
    const orderField = ['order', 'number', 'index'].find((name) => meta.form.some((f) => f.name === name));
    const preset = Object.fromEntries(Object.entries(fixed ?? {}).map(([name, ref]) => [name, [ref]]));
    if (fixed && orderField)
        preset[orderField] = (list.data?.count ?? 0) + 1;
    return (_jsxs("div", { children: [_jsxs("div", { className: "flex flex-wrap items-center gap-2 px-5 pb-4 sm:px-6", children: [meta.searchable && (_jsxs("div", { className: "relative min-w-52 flex-1 sm:max-w-xs", children: [_jsx(Search, { className: "pointer-events-none absolute top-1/2 left-3 size-4 -translate-y-1/2 text-gray-400", "aria-hidden": true }), _jsx("input", { type: "search", "aria-label": "Qidirish", placeholder: "Qidirish\u2026", className: "input h-9 py-1.5 pl-9", value: text, onChange: (e) => setText(e.target.value) })] })), _jsxs("div", { className: "ml-auto flex flex-wrap gap-2", children: [filters.length > 0 && (_jsxs(Button, { variant: "outline", size: "sm", "aria-expanded": filtersOpen, onClick: () => setFiltersOpen(!filtersOpen), children: [_jsx(SlidersHorizontal, { className: "size-4" }), " Filtr", activeFilters > 0 && ` (${activeFilters})`] })), _jsxs(Button, { variant: "outline", size: "sm", busy: exporting.isPending, onClick: () => exporting.mutate(), children: [!exporting.isPending && _jsx(Download, { className: "size-4" }), " CSV"] }), meta.can.add && (_jsxs(Button, { size: "sm", onClick: () => (fixed ? setEditing({ row: null }) : navigate(`/r/${resource}/new`)), children: [_jsx(Plus, { className: "size-4" }), " Qo\u2018shish"] }))] })] }), filtersOpen && filters.length > 0 && (_jsxs("div", { className: "mx-5 mb-4 grid gap-3 rounded-xl bg-gray-50 p-4 sm:mx-6 sm:grid-cols-2 lg:grid-cols-4 dark:bg-white/3", children: [filters.map((f) => (_jsx(FilterInput, { filter: f, value: state.filters[f.name] ?? '', onChange: (value) => {
                            const { [f.name]: _, ...rest } = state.filters;
                            setState({ ...state, page: 1, filters: value ? { ...rest, [f.name]: value } : rest });
                        } }, f.name))), activeFilters > 0 && (_jsx(Button, { variant: "ghost", size: "sm", className: "self-end justify-self-start", onClick: () => setState({ ...state, page: 1, filters: {} }), children: "Filtrlarni tozalash" }))] })), picked.size > 0 && (_jsxs("div", { className: "mx-5 mb-4 flex flex-wrap items-center gap-2 rounded-xl bg-brand-50 px-4 py-2.5 sm:mx-6 dark:bg-brand-500/10", children: [_jsxs("span", { className: "heading mr-2 font-medium", children: [picked.size, " ta tanlandi"] }), meta.actions.map((a) => (_jsx(Button, { size: "sm", variant: "outline", busy: act.isPending && act.variables === a.key, disabled: act.isPending, onClick: async () => {
                            if (!a.confirm || (await confirm({ title: a.label, text: a.confirm, action: 'Davom etish', danger: a.tone === 'danger' })))
                                act.mutate(a.key);
                        }, children: a.label }, a.key))), meta.can.delete && (_jsxs(Button, { size: "sm", variant: "danger", disabled: act.isPending, onClick: async () => {
                            if (await confirm(deleteQuestion(meta, `${picked.size} ta yozuv`)))
                                act.mutate('delete');
                        }, children: [_jsx(Trash2, { className: "size-4" }), " O\u2018chirish"] }))] })), list.error ? (_jsx(ErrorBox, { error: list.error, retry: () => void list.refetch() })) : !list.data ? (_jsx(TableSkeleton, {})) : rows.length === 0 ? (_jsx(Empty, { title: state.q || activeFilters ? 'Hech narsa topilmadi' : 'Hozircha bo‘sh', hint: state.q || activeFilters ? 'Qidiruv yoki filtrni o‘zgartirib ko‘ring.' : undefined })) : (_jsx("div", { className: clsx('overflow-x-auto scroll-thin transition-opacity', list.isPlaceholderData && 'opacity-60'), children: _jsxs("table", { className: "w-full min-w-max text-left", children: [_jsx("thead", { children: _jsxs("tr", { className: "border-y border-gray-100 dark:border-gray-800", children: [selectable && (_jsx("th", { className: "w-10 py-3 pl-5 sm:pl-6", children: _jsx("input", { type: "checkbox", className: "block size-4 accent-brand-500", "aria-label": "Hammasini tanlash", checked: allPicked, onChange: () => setPicked(allPicked ? new Set() : new Set(rows.map((r) => r.id))) }) })), columns.map((c) => (_jsx("th", { className: "muted px-4 py-3 text-theme-xs font-medium first:pl-5 sm:first:pl-6", "aria-sort": state.ordering === c.name ? 'ascending' : state.ordering === `-${c.name}` ? 'descending' : undefined, children: c.sortable ? (_jsxs("button", { type: "button", className: "inline-flex items-center gap-1 hover:text-gray-800 dark:hover:text-gray-200", onClick: () => sort(c), children: [heading(c), state.ordering === c.name && _jsx(ArrowUp, { className: "size-3.5", "aria-hidden": true }), state.ordering === `-${c.name}` && _jsx(ArrowDown, { className: "size-3.5", "aria-hidden": true })] })) : (heading(c)) }, c.name)))] }) }), _jsx("tbody", { children: rows.map((row) => (_jsxs("tr", { tabIndex: 0, onClick: () => open(row), onKeyDown: (e) => e.key === 'Enter' && e.target === e.currentTarget && open(row), className: clsx('cursor-pointer border-b border-gray-100 last:border-0 hover:bg-gray-50 dark:border-gray-800 dark:hover:bg-white/3', picked.has(row.id) && 'bg-brand-25 dark:bg-brand-500/5'), children: [selectable && (_jsx("td", { className: "py-3 pl-5 sm:pl-6", onClick: (e) => e.stopPropagation(), children: _jsx("input", { type: "checkbox", className: "block size-4 accent-brand-500", "aria-label": `${row._label}ni tanlash`, checked: picked.has(row.id), onChange: () => setPicked((old) => {
                                                const next = new Set(old);
                                                if (!next.delete(row.id))
                                                    next.add(row.id);
                                                return next;
                                            }) }) })), columns.map((c, i) => (_jsx("td", { className: clsx('px-4 py-3 first:pl-5 sm:first:pl-6', i <= 1 && c.type === 'text' && 'heading font-medium'), children: c.type === 'boolean' && editable.has(c.name) ? (_jsx(Switch, { label: `${c.label}: ${row._label}`, checked: toggle.isPending && toggle.variables.row.id === row.id && toggle.variables.name === c.name ? toggle.variables.value : Boolean(row[c.name]), onChange: (value) => toggle.mutate({ row, name: c.name, value }) })) : (_jsx(Cell, { column: c, value: row[c.name] })) }, c.name)))] }, row.id))) })] }) })), list.data && _jsx(Pagination, { page: list.data.page, pages: list.data.pages, count: list.data.count, pageSize: list.data.page_size, onPage: (page) => setState({ ...state, page }) }), _jsxs(Modal, { wide: true, open: editing !== null, onClose: () => setEditing(null), title: editing?.row ? editing.row._label : `${meta.singular}: yangi`, children: [editing && meta.form.length > 0 && (_jsx(ResourceForm, { compact: true, meta: meta, row: editing.row, preset: editing.row ? {} : preset, context: context, onCancel: () => setEditing(null), onSaved: (saved) => {
                            const created = !editing.row;
                            setEditing(null);
                            if (created && meta.children.length)
                                navigate(`/r/${resource}/${saved.id}`);
                        } })), editing?.row && meta.form.length === 0 && _jsx(Details, { columns: meta.readonly, row: editing.row })] })] }));
}
export function deleteQuestion(meta, what) {
    return {
        title: 'O‘chirilsinmi?',
        danger: true,
        action: 'O‘chirish',
        text: (_jsxs(_Fragment, { children: [_jsx("b", { children: what }), " butunlay o\u2018chiriladi, unga bog\u2018langan ma\u2019lumotlar (o\u2018quvchilar natijasi ham) bilan birga. Qaytarib bo\u2018lmaydi.", meta.seeded && (_jsx("p", { className: "mt-3 rounded-lg bg-warning-50 px-3 py-2 text-warning-700 dark:bg-warning-500/10 dark:text-warning-400", children: "Boshlang\u2018ich to\u2018plamdan kelgan yozuv server qayta ishga tushganda yana paydo bo\u2018ladi. Uni ilovadan olib tashlash uchun o\u2018chirish o\u2018rniga yashirib qo\u2018ying." }))] })),
    };
}
export function Details({ columns, row }) {
    return (_jsx("dl", { className: "grid gap-x-6 gap-y-4 sm:grid-cols-2", children: columns.map((c) => (_jsxs("div", { className: clsx('min-w-0', c.type === 'json' && 'sm:col-span-2'), children: [_jsx("dt", { className: "muted mb-1 text-theme-xs", children: heading(c) }), _jsx("dd", { className: "heading", children: c.type === 'textarea' ? _jsx("span", { className: "whitespace-pre-line", children: String(row[c.name] || '—') }) : _jsx(Cell, { column: c, value: row[c.name] }) })] }, c.name))) }));
}
function FilterInput({ filter: f, value, onChange }) {
    const [picked, setPicked] = useState(value ? [{ id: Number(value), label: `#${value}` }] : []);
    useEffect(() => {
        if (!value)
            setPicked([]);
    }, [value]);
    return (_jsxs("div", { className: "min-w-0", children: [_jsx("label", { className: "muted mb-1 block text-theme-xs font-medium", htmlFor: `filter-${f.name}`, children: f.label }), f.relation ? (_jsx(RelationSelect, { id: `filter-${f.name}`, relation: f.relation, value: picked, placeholder: "Hammasi", onChange: (next) => { setPicked(next); onChange(next[0] ? String(next[0].id) : ''); } })) : (_jsxs("select", { id: `filter-${f.name}`, className: "input", value: value, onChange: (e) => onChange(e.target.value), children: [_jsx("option", { value: "", children: "Hammasi" }), f.type === 'boolean' ? (_jsxs(_Fragment, { children: [_jsx("option", { value: "true", children: "Ha" }), _jsx("option", { value: "false", children: "Yo\u2018q" })] })) : (f.choices?.map((c) => _jsx("option", { value: c.value, children: c.label }, c.value)))] }))] }));
}
/** Qiymat birligi bilan chiqadi ("10 daq"), shuning uchun sarlavhadagi "(s)" ortiqcha. */
const heading = (c) => c.label.replace(/ \((s|ms|soniya|\$)\)$/, '');
export function TableSkeleton() {
    return (_jsx("div", { className: "space-y-3 p-5 sm:p-6", "aria-label": "Yuklanmoqda", children: Array.from({ length: 6 }, (_, i) => (_jsx(Skeleton, { className: "h-10" }, i))) }));
}
