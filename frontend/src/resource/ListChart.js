import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { keepPreviousData, useQuery } from '@tanstack/react-query';
import { Link } from 'react-router';
import { BarList, DailyChart } from '../charts/charts';
import { get } from '../lib/api';
import { minutesText, num, usd } from '../lib/format';
import { Card } from '../ui/kit';
import { linkTo } from './Cell';
const FORMAT = { count: (v) => num(v), minutes: minutesText, usd };
/** Ro'yxat ustidagi grafik: qidiruv va filtr o'zgarsa, u ham o'zgaradi. Ma'lumot bo'lmasa chiqmaydi. */
export function ListChart({ resource, params }) {
    const { data } = useQuery({
        queryKey: ['chart', resource, params],
        queryFn: ({ signal }) => get(`/resources/${resource}/chart/`, params, signal),
        placeholderData: keepPreviousData,
    });
    if (!data?.items.length)
        return null;
    if (data.kind === 'top') {
        const half = Math.ceil(data.items.length / 2);
        const items = data.items.map((i) => ({ key: String(i.id), value: i.value, label: _jsx(Link, { to: linkTo(resource, i.id) ?? '#', className: "hover:text-brand-500", children: i.label }) }));
        const max = data.items[0].value;
        return (_jsx(Card, { title: `Eng ko‘pi: ${data.label.toLowerCase()}`, children: _jsxs("div", { className: "grid gap-x-10 gap-y-4 lg:grid-cols-2", children: [_jsx(BarList, { items: items.slice(0, half), max: max }), items.length > half && _jsx(BarList, { items: items.slice(half), max: max })] }) }));
    }
    const format = FORMAT[data.unit];
    const what = { count: 'Yozuvlar soni', minutes: 'Sarflangan vaqt', usd: 'Xarajat' }[data.unit];
    return (_jsxs("div", { className: "grid gap-6 xl:grid-cols-3", children: [_jsx(DailyChart, { className: "xl:col-span-2", height: 200, title: `Oxirgi 30 kun: ${format(data.total)}`, subtitle: `${what}, kun bo‘yicha`, data: data.days, series: [{ key: 'value', label: what, color: 'var(--chart-1)' }], format: format, tick: data.unit === 'usd' ? (v) => `$${v < 1 ? Number(v.toFixed(3)) : num(v)}` : data.unit === 'minutes' ? (v) => `${num(v)} d` : undefined }), _jsx(Card, { title: data.label, subtitle: "Oxirgi 30 kun", children: _jsx(BarList, { format: format, items: data.items.slice(0, 6).map((i) => ({ key: i.id, label: i.label || 'Ko‘rsatilmagan', value: i.value })) }) })] }));
}
