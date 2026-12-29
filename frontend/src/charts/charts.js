import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import clsx from 'clsx';
import { ChartColumn, Table2 } from 'lucide-react';
import { useLayoutEffect, useRef, useState } from 'react';
import { Area, AreaChart, Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis, } from 'recharts';
import { dayLabel, isoDay, minutesText, monthLabel, num, parseDay } from '../lib/format';
import { Button, Card } from '../ui/kit';
export const axis = { fontSize: 12, fill: 'var(--chart-text)' };
const value = (point, key) => Number(point[key] ?? 0);
export function Legend({ series }) {
    return (_jsx("ul", { className: "mb-3 flex flex-wrap gap-x-4 gap-y-1.5", children: series.map((s) => (_jsxs("li", { className: "muted flex items-center gap-1.5 text-theme-xs", children: [_jsx("span", { className: "size-2.5 rounded-sm", style: { background: s.color }, "aria-hidden": true }), s.label] }, s.key))) }));
}
export function TipBox({ children }) {
    return (_jsx("div", { className: "rounded-lg border border-gray-200 bg-white px-3 py-2.5 text-theme-xs shadow-theme-lg dark:border-gray-700 dark:bg-gray-800", children: children }));
}
export function TipRow({ color, label, children }) {
    return (_jsxs("p", { className: "flex items-center gap-2 py-0.5", children: [color && _jsx("span", { className: "size-2 rounded-sm", style: { background: color } }), _jsx("span", { className: "muted", children: label }), _jsx("span", { className: "heading ml-auto pl-4 font-medium tabular-nums", children: children })] }));
}
/** Grafik kartasi: o'ng yuqoridagi tugma o'sha ma'lumotni jadval qilib ko'rsatadi. */
export function ChartCard({ title, subtitle, head, rows, height, className, children }) {
    const [table, setTable] = useState(false);
    return (_jsx(Card, { title: title, subtitle: subtitle, className: className, actions: _jsx(Button, { variant: "ghost", size: "icon", onClick: () => setTable(!table), "aria-label": table ? 'Grafik ko‘rinishi' : 'Jadval ko‘rinishi', title: table ? 'Grafik' : 'Jadval', children: table ? _jsx(ChartColumn, { className: "size-4.5" }) : _jsx(Table2, { className: "size-4.5" }) }), children: !table ? children : (_jsx("div", { className: "overflow-auto scroll-thin", style: { height }, children: _jsxs("table", { className: "w-full text-theme-xs tabular-nums", children: [_jsx("thead", { className: "sticky top-0 bg-white dark:bg-gray-dark", children: _jsx("tr", { className: "muted text-left", children: head.map((h, i) => _jsx("th", { className: clsx('py-2 font-medium', i > 0 && 'pl-3 text-right'), children: h }, h)) }) }), _jsx("tbody", { children: rows.map((cells, r) => (_jsx("tr", { className: "border-t border-gray-100 dark:border-gray-800", children: cells.map((cell, i) => _jsx("td", { className: i ? 'heading py-1.5 pl-3 text-right' : 'py-1.5', children: cell }, i)) }, r))) })] }) })) }));
}
function Tip({ active, label, data, series, format }) {
    const point = data.find((p) => p.date === label);
    if (!active || !point)
        return null;
    const total = series.reduce((sum, s) => sum + value(point, s.key), 0);
    return (_jsxs(TipBox, { children: [_jsx("p", { className: "heading mb-1.5 font-semibold", children: dayLabel(point.date) }), series.map((s) => _jsx(TipRow, { color: s.color, label: s.label, children: format(value(point, s.key)) }, s.key)), series.length > 1 && (_jsxs("p", { className: "mt-1 flex justify-between border-t border-gray-100 pt-1.5 dark:border-gray-700", children: [_jsx("span", { className: "muted", children: "Jami" }), _jsx("span", { className: "heading font-semibold tabular-nums", children: format(total) })] }))] }));
}
/** Kunma-kun ustunli yoki maydonli grafik. */
export function DailyChart({ title, subtitle, data, series, format = num, tick, kind = 'bar', className, height = 260 }) {
    const common = { data: data, margin: { top: 6, right: 6, left: 0, bottom: 0 } };
    const parts = (_jsxs(_Fragment, { children: [_jsx(CartesianGrid, { vertical: false, stroke: "var(--chart-grid)" }), _jsx(XAxis, { dataKey: "date", tickFormatter: dayLabel, tick: axis, tickLine: false, axisLine: false, minTickGap: 28, dy: 6 }), _jsx(YAxis, { tick: axis, tickLine: false, axisLine: false, width: 46, tickFormatter: tick ?? ((v) => num(v)), allowDecimals: !!tick }), _jsx(Tooltip, { cursor: kind === 'bar' ? { fill: 'var(--chart-grid)', opacity: 0.5 } : { stroke: 'var(--chart-text)', strokeWidth: 1 }, content: ({ active, label }) => _jsx(Tip, { active: active, label: label, data: data, series: series, format: format }), isAnimationActive: false })] }));
    return (_jsxs(ChartCard, { title: title, subtitle: subtitle, className: className, height: height, head: ['Kun', ...series.map((s) => s.label)], rows: [...data].reverse().map((p) => [dayLabel(p.date), ...series.map((s) => format(value(p, s.key)))]), children: [series.length > 1 && _jsx(Legend, { series: series }), _jsx(ResponsiveContainer, { width: "100%", height: height, children: kind === 'bar' ? (_jsxs(BarChart, { ...common, barCategoryGap: "25%", children: [parts, series.map((s, i) => (_jsx(Bar, { dataKey: s.key, stackId: "a", fill: s.color, maxBarSize: 24, stroke: "var(--chart-surface)", strokeWidth: series.length > 1 ? 1 : 0, radius: i === series.length - 1 ? [4, 4, 0, 0] : 0, isAnimationActive: false }, s.key)))] })) : (_jsxs(AreaChart, { ...common, children: [parts, series.map((s) => (_jsx(Area, { type: "monotone", dataKey: s.key, stroke: s.color, strokeWidth: 2, fill: s.color, fillOpacity: 0.1, activeDot: { r: 4, stroke: 'var(--chart-surface)', strokeWidth: 2 }, isAnimationActive: false }, s.key)))] })) })] }));
}
/** Nomlangan qiymatlar: bir rangli gorizontal ustunlar, qiymati uchida yozilgan. */
export function BarList({ items, format = num, color = 'var(--chart-1)', max: limit }) {
    const max = limit ?? Math.max(...items.map((i) => i.value), 0);
    return (_jsx("ul", { className: "space-y-3.5", children: items.map((item) => (_jsxs("li", { title: item.note, children: [_jsxs("div", { className: "mb-1.5 flex items-baseline justify-between gap-3", children: [_jsx("span", { className: "min-w-0 truncate", children: item.label }), _jsx("span", { className: "heading shrink-0 font-medium tabular-nums", children: format(item.value) })] }), _jsx("div", { className: "h-2 rounded-r-sm bg-gray-100 dark:bg-white/5", children: _jsx("div", { className: "h-2 rounded-r-sm", style: { width: `${max ? Math.max((item.value / max) * 100, item.value ? 1 : 0) : 0}%`, background: item.color ?? color } }) })] }, item.key))) }));
}
const WEEKDAYS = ['Du', '', 'Ch', '', 'Ju', '', ''];
/** Kunlik daqiqalar xaritasi (GitHub uslubida): har ustun — bir hafta. */
export function Heatmap({ today, days, goal, weeks = 52 }) {
    const [hover, setHover] = useState(null);
    const scroller = useRef(null);
    // Tor ekranda oxirgi haftalar ko'rinib tursin
    useLayoutEffect(() => {
        if (scroller.current)
            scroller.current.scrollLeft = scroller.current.scrollWidth;
    }, []);
    const minutes = new Map(days.map((d) => [d.date, d.minutes]));
    const end = parseDay(today);
    const start = new Date(end);
    start.setDate(end.getDate() - ((end.getDay() + 6) % 7) - (weeks - 1) * 7);
    const cells = Array.from({ length: weeks }, (_, w) => Array.from({ length: 7 }, (_, d) => {
        const date = new Date(start);
        date.setDate(start.getDate() + w * 7 + d);
        return date;
    }));
    const level = (m) => (m <= 0 ? 0 : m < goal * 0.5 ? 1 : m < goal ? 2 : m < goal * 2 ? 3 : 4);
    return (_jsxs("div", { children: [_jsx("div", { ref: scroller, className: "overflow-x-auto pb-2 scroll-thin", children: _jsxs("div", { className: "inline-flex gap-[3px]", onMouseLeave: () => setHover(null), children: [_jsxs("div", { className: "muted mr-1 grid grid-rows-[16px_repeat(7,13px)] gap-[3px] text-[10px] leading-[13px]", children: [_jsx("span", {}), WEEKDAYS.map((d, i) => (_jsx("span", { children: d }, i)))] }), cells.map((week, w) => (_jsxs("div", { className: "grid grid-rows-[16px_repeat(7,13px)] gap-[3px]", children: [_jsx("span", { className: "muted w-[13px] overflow-visible text-[10px] whitespace-nowrap", children: week[0].getDate() <= 7 ? monthLabel(week[0]) : '' }), week.map((date) => {
                                    const key = isoDay(date);
                                    if (key > today)
                                        return _jsx("span", { className: "size-[13px]" }, key);
                                    const m = minutes.get(key) ?? 0;
                                    const text = `${dayLabel(key)}: ${m ? minutesText(m) : 'faollik yo‘q'}`;
                                    return (_jsx("span", { title: text, onMouseEnter: () => setHover(text), className: clsx('size-[13px] rounded-[3px]', key === today && 'ring-1 ring-gray-400'), style: { background: `var(--heat-${level(m)})` } }, key));
                                })] }, w)))] }) }), _jsxs("div", { className: "muted mt-2 flex flex-wrap items-center justify-between gap-2 text-theme-xs", children: [_jsx("span", { children: hover ?? 'Kun ustiga olib boring' }), _jsxs("span", { className: "flex items-center gap-1", children: ["Kam", [0, 1, 2, 3, 4].map((l) => (_jsx("span", { className: "size-[11px] rounded-[3px]", style: { background: `var(--heat-${l})` } }, l))), "Ko\u2018p"] })] })] }));
}
