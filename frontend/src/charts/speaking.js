import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import clsx from 'clsx';
import { useId, useState } from 'react';
import { useNavigate } from 'react-router';
import { Bar, BarChart, CartesianGrid, ComposedChart, LabelList, Line, LineChart, ReferenceArea, ResponsiveContainer, Scatter, Tooltip, XAxis, YAxis, } from 'recharts';
import { dateText, dayLabel, isoDay, minutesText, num } from '../lib/format';
import { Delta, TREND } from '../ui/Trend';
import { axis, ChartCard, Legend, TipBox, TipRow } from './charts';
const GROUP = 5; // server ham "hozirgi daraja"ni shuncha suhbat o'rtachasidan oladi
const mean = (values) => values.reduce((a, b) => a + b, 0) / values.length;
/** Qatordagi kichik chiziq: oxirgi ballar. */
export function Sparkline({ values, trend = 'flat' }) {
    if (values.length < 2)
        return _jsx("span", { className: "inline-block w-20" });
    const low = Math.min(...values), high = Math.max(...values);
    const x = (i) => 3 + (i / (values.length - 1)) * 74;
    const y = (v) => (high === low ? 12 : 21 - ((v - low) / (high - low)) * 18);
    const last = values.length - 1;
    return (_jsxs("svg", { width: "80", height: "24", role: "img", "aria-label": `Ballar: ${values.join(', ')}`, className: "inline-block shrink-0", children: [_jsx("polyline", { points: values.map((v, i) => `${x(i)},${y(v)}`).join(' '), fill: "none", stroke: "var(--chart-past)", strokeWidth: "1.5", strokeLinejoin: "round", strokeLinecap: "round" }), _jsx("circle", { cx: x(last), cy: y(values[last]), r: "3", fill: TREND[trend].fill })] }));
}
/** Band tarixi: har bir suhbat nuqta, ustidan 5 suhbatlik o'rtacha chiziq; solishtirilgan davrlar soya bilan. */
export function BandHistory({ report, height = 280 }) {
    const navigate = useNavigate();
    const graded = report.conversations.filter((c) => c.band !== null);
    const data = graded.map((c, i) => ({
        id: c.id, t: new Date(c.at).getTime(), band: c.band, title: c.title,
        average: Number(mean(graded.slice(Math.max(0, i - GROUP + 1), i + 1).map((g) => g.band)).toFixed(2)),
    }));
    const values = data.map((d) => d.band);
    const low = Math.max(1, Math.floor(Math.min(...values) - 0.5)), high = Math.min(9, Math.ceil(Math.max(...values) + 0.5));
    const ticks = Array.from({ length: high - low + 1 }, (_, i) => low + i);
    const zone = (range) => range.map((at) => new Date(at).getTime());
    const g = report.growth;
    return (_jsxs(_Fragment, { children: [_jsxs("ul", { className: "muted mb-3 flex flex-wrap gap-x-4 gap-y-1.5 text-theme-xs", children: [_jsxs("li", { className: "flex items-center gap-1.5", children: [_jsx("span", { className: "size-2 rounded-full", style: { background: 'var(--chart-past)' }, "aria-hidden": true }), " Har bir suhbat"] }), _jsxs("li", { className: "flex items-center gap-1.5", children: [_jsx("span", { className: "h-0.5 w-4", style: { background: 'var(--chart-1)' }, "aria-hidden": true }), " O\u2018rtacha yo\u2018nalish (oxirgi ", GROUP, " suhbat)"] }), g && _jsxs("li", { className: "flex items-center gap-1.5", children: [_jsx("span", { className: "size-3 rounded-sm bg-gray-200 dark:bg-white/15", "aria-hidden": true }), " Solishtirilgan suhbatlar"] })] }), _jsx(ResponsiveContainer, { width: "100%", height: height, children: _jsxs(ComposedChart, { data: data, margin: { top: 18, right: 14, left: 0, bottom: 0 }, children: [_jsx(CartesianGrid, { vertical: false, stroke: "var(--chart-grid)" }), g && [['Avval', g.before], ['Hozir', g.now]].map(([label, range]) => {
                            const [x1, x2] = zone(range);
                            return _jsx(ReferenceArea, { x1: x1, x2: x2, y1: low, y2: high, fill: "var(--chart-past)", fillOpacity: 0.13, label: { value: label, position: 'insideTop', fontSize: 11, fill: 'var(--chart-text)' } }, label);
                        }), _jsx(XAxis, { dataKey: "t", type: "number", domain: ['dataMin', 'dataMax'], tickFormatter: (t) => dayLabel(isoDay(new Date(t))), tick: axis, tickLine: false, axisLine: false, minTickGap: 40, dy: 6 }), _jsx(YAxis, { domain: [low, high], ticks: ticks, tick: axis, tickLine: false, axisLine: false, width: 24 }), _jsx(Tooltip, { isAnimationActive: false, cursor: { stroke: 'var(--chart-text)', strokeWidth: 1 }, content: ({ active, payload }) => {
                                const point = payload?.[0]?.payload;
                                return active && point ? (_jsxs(TipBox, { children: [_jsx("p", { className: "heading mb-1 font-semibold", children: point.title }), _jsx(TipRow, { label: dateText(isoDay(new Date(point.t))), children: point.band.toFixed(1) }), _jsx(TipRow, { label: "O\u2018rtacha yo\u2018nalish", children: point.average.toFixed(1) })] })) : null;
                            } }), _jsx(Scatter, { dataKey: "band", fill: "var(--chart-past)", fillOpacity: 0.75, isAnimationActive: false, className: "cursor-pointer", onClick: (point) => { const id = point.payload?.id; if (id)
                                navigate(`/conversations/${id}`); } }), _jsx(Line, { type: "monotone", dataKey: "average", stroke: "var(--chart-1)", strokeWidth: 2.5, dot: false, activeDot: { r: 4, stroke: 'var(--chart-surface)', strokeWidth: 2 }, isAnimationActive: false })] }) })] }));
}
/** Avval → hozir: bitta shkalada ikki nuqta (kulrang — avval, rangli — hozir). */
export function BeforeAfter({ rows, min, max }) {
    const values = rows.flatMap((r) => [r.change.before, r.change.now]);
    const low = min ?? Math.max(1, Math.floor(Math.min(...values) - 0.25)), high = max ?? Math.min(9, Math.ceil(Math.max(...values) + 0.25));
    const at = (v) => ((v - low) / (high - low)) * 100;
    return (_jsx("ul", { className: "space-y-4", children: rows.map(({ key, label, change }) => (_jsxs("li", { children: [_jsxs("div", { className: "mb-1.5 flex items-center justify-between gap-3", children: [_jsx("span", { className: "min-w-0 truncate", children: label }), _jsxs("span", { className: "flex shrink-0 items-center gap-2 tabular-nums", children: [_jsxs("span", { children: [_jsx("span", { className: "muted", children: change.before.toFixed(1) }), " ", _jsx("span", { className: "muted", children: "\u2192" }), " ", _jsx("b", { className: "heading font-semibold", children: change.now.toFixed(1) })] }), _jsx(Delta, { change: change, className: "w-12 justify-end text-theme-xs" })] })] }), _jsxs("div", { className: "relative mx-1.5 h-3", children: [_jsx("span", { className: "absolute inset-x-0 top-1/2 h-px bg-gray-200 dark:bg-gray-700" }), _jsx("span", { className: "absolute top-1/2 h-1 -translate-y-1/2 opacity-40", style: { left: `${at(Math.min(change.before, change.now))}%`, width: `${Math.abs(at(change.now) - at(change.before))}%`, background: TREND[change.trend].fill } }), _jsx(Dot, { at: at(change.before), color: "var(--chart-past)" }), _jsx(Dot, { at: at(change.now), color: TREND[change.trend === 'flat' ? 'flat' : change.trend].fill, big: true })] })] }, key))) }));
}
const Dot = ({ at, color, big }) => (_jsx("span", { className: clsx('absolute top-1/2 -translate-x-1/2 -translate-y-1/2 rounded-full ring-2 ring-white dark:ring-gray-dark', big ? 'size-3' : 'size-2.5'), style: { left: `${at}%`, background: color } }));
/** Bir yoki bir nechta chiziq; ma'lumot yo'q kun yoki haftalar ustidan chiziq ulanib ketadi. */
export function LinesCard({ title, subtitle, data, series, format = (v) => num(v, 1), height = 240, className, zero, note }) {
    const read = (point, key) => point[key];
    const known = data.filter((p) => series.some((s) => typeof read(p, s.key) === 'number'));
    return (_jsxs(ChartCard, { title: title, subtitle: subtitle, className: className, height: height, head: ['Sana', ...series.map((s) => s.label)], rows: [...known].reverse().map((p) => [dayLabel(p.date), ...series.map((s) => { const v = read(p, s.key); return typeof v === 'number' ? format(v) : '—'; })]), children: [note, series.length > 1 && _jsx(Legend, { series: series }), known.length < 2 ? _jsx("p", { className: "muted flex items-center justify-center text-center", style: { height }, children: "Chizish uchun ma\u2019lumot hali kam" }) : (_jsx(ResponsiveContainer, { width: "100%", height: height, children: _jsxs(LineChart, { data: data, margin: { top: 8, right: 12, left: 0, bottom: 0 }, children: [_jsx(CartesianGrid, { vertical: false, stroke: "var(--chart-grid)" }), _jsx(XAxis, { dataKey: "date", tickFormatter: dayLabel, tick: axis, tickLine: false, axisLine: false, minTickGap: 36, dy: 6 }), _jsx(YAxis, { domain: zero ? [0, 'auto'] : ['auto', 'auto'], tick: axis, tickLine: false, axisLine: false, width: 38, tickFormatter: (v) => num(v, Number.isInteger(v) ? 0 : 1) }), _jsx(Tooltip, { isAnimationActive: false, cursor: { stroke: 'var(--chart-text)', strokeWidth: 1 }, content: ({ active, payload }) => {
                                const point = payload?.[0]?.payload;
                                return active && point ? (_jsxs(TipBox, { children: [_jsx("p", { className: "heading mb-1 font-semibold", children: dayLabel(point.date) }), series.map((s) => { const v = read(point, s.key); return typeof v === 'number' && _jsx(TipRow, { color: s.color, label: s.label, children: format(v) }, s.key); })] })) : null;
                            } }), series.map((s) => (_jsx(Line, { type: "monotone", dataKey: s.key, stroke: s.color, strokeWidth: 2, connectNulls: true, dot: known.length <= 14 ? { r: 3, fill: s.color, strokeWidth: 0 } : false, activeDot: { r: 4, stroke: 'var(--chart-surface)', strokeWidth: 2 }, isAnimationActive: false }, s.key)))] }) }))] }));
}
/** Ballar taqsimoti: shu davr va oldingi davr (ulush bo'yicha, chunki suhbatlar soni har xil). */
export function BandDistribution({ data, height = 240 }) {
    const total = { now: data.reduce((s, b) => s + b.now, 0), previous: data.reduce((s, b) => s + b.previous, 0) };
    const share = (n, of) => (of ? (n / of) * 100 : 0);
    const used = data.map((b, i) => (b.now || b.previous ? i : -1)).filter((i) => i >= 0);
    const shown = data.slice(used[0], used[used.length - 1] + 1).map((b) => ({ band: b.band.toFixed(1), n: b, now: share(b.now, total.now), previous: share(b.previous, total.previous) }));
    const series = [{ key: 'previous', label: 'Oldingi davr', color: 'var(--chart-past)' }, { key: 'now', label: 'Shu davr', color: 'var(--chart-1)' }];
    const percent = (v) => `${num(v, v && v < 10 ? 1 : 0)}%`;
    return (_jsxs(ChartCard, { title: "Ballar taqsimoti", subtitle: "Suhbatlarning necha foizi qaysi ballni olgan", height: height, head: ['Ball', 'Oldingi davr', 'Shu davr'], rows: shown.map((b) => [b.band, percent(b.previous), percent(b.now)]), children: [_jsx(Legend, { series: series }), !used.length ? _jsx("p", { className: "muted flex items-center justify-center", style: { height }, children: "Baholangan suhbat yo\u2018q" }) : (_jsx(ResponsiveContainer, { width: "100%", height: height, children: _jsxs(BarChart, { data: shown, margin: { top: 6, right: 6, left: 0, bottom: 0 }, barGap: 2, barCategoryGap: "22%", children: [_jsx(CartesianGrid, { vertical: false, stroke: "var(--chart-grid)" }), _jsx(XAxis, { dataKey: "band", tick: axis, tickLine: false, axisLine: false, dy: 6, interval: 0 }), _jsx(YAxis, { tick: axis, tickLine: false, axisLine: false, width: 40, tickFormatter: (v) => `${v}%` }), _jsx(Tooltip, { isAnimationActive: false, cursor: { fill: 'var(--chart-grid)', opacity: 0.5 }, content: ({ active, payload }) => {
                                const point = payload?.[0]?.payload;
                                return active && point ? (_jsxs(TipBox, { children: [_jsxs("p", { className: "heading mb-1 font-semibold", children: ["Band ", point.band] }), series.map((s) => _jsxs(TipRow, { color: s.color, label: s.label, children: [percent(point[s.key]), " \u00B7 ", num(point.n[s.key]), " ta"] }, s.key))] })) : null;
                            } }), series.map((s) => _jsx(Bar, { dataKey: s.key, fill: s.color, maxBarSize: 18, radius: [4, 4, 0, 0], isAnimationActive: false }, s.key))] }) }))] }));
}
export const WEEKDAYS = ['Dushanba', 'Seshanba', 'Chorshanba', 'Payshanba', 'Juma', 'Shanba', 'Yakshanba'];
/** Hafta kuni × soat: qachon ko'proq gapirishadi. */
export function HourMap({ data }) {
    const [hover, setHover] = useState(null);
    const cells = new Map(data.map((h) => [`${h.day}-${h.hour}`, h]));
    const max = Math.max(...data.map((h) => h.minutes), 0);
    const level = (m) => (m <= 0 ? 0 : Math.min(4, Math.ceil((m / max) * 4)));
    return (_jsxs("div", { onMouseLeave: () => setHover(null), children: [_jsx("div", { className: "overflow-x-auto pb-1 scroll-thin", children: _jsxs("div", { className: "grid min-w-136 grid-cols-[2.25rem_repeat(24,minmax(0,1fr))] gap-[3px]", children: [WEEKDAYS.map((name, d) => (_jsxs("div", { className: "contents", children: [_jsx("span", { className: "muted self-center text-[11px]", children: name.slice(0, 2) }), Array.from({ length: 24 }, (_, h) => {
                                    const cell = cells.get(`${d + 1}-${h}`);
                                    const text = `${name}, ${h}:00–${h + 1}:00 — ${cell ? `${minutesText(cell.minutes)}, ${cell.n} suhbat` : 'suhbat yo‘q'}`;
                                    return _jsx("span", { title: text, onMouseEnter: () => setHover(text), className: "h-6 rounded-[4px]", style: { background: `var(--heat-${level(cell?.minutes ?? 0)})` } }, h);
                                })] }, name))), _jsx("span", {}), Array.from({ length: 24 }, (_, h) => _jsx("span", { className: "muted text-center text-[10px]", children: h % 3 === 0 ? h : '' }, h))] }) }), _jsxs("div", { className: "muted mt-3 flex flex-wrap items-center justify-between gap-2 text-theme-xs", children: [_jsx("span", { children: hover ?? 'Katak ustiga olib boring' }), _jsxs("span", { className: "flex items-center gap-1", children: ["Kam", [0, 1, 2, 3, 4].map((l) => _jsx("span", { className: "size-[11px] rounded-[3px]", style: { background: `var(--heat-${l})` } }, l)), "Ko\u2018p"] })] })] }));
}
/** O'quvchilarning nechtasi o'smoqda / barqaror / pasaymoqda. */
export function TrendShare({ counts }) {
    const total = counts.up + counts.flat + counts.down;
    const order = ['up', 'flat', 'down'];
    return (_jsxs("div", { children: [_jsx("div", { className: "flex h-3 gap-0.5 overflow-hidden rounded-full", role: "img", "aria-label": order.map((t) => `${TREND[t].label}: ${counts[t]}`).join(', '), children: total ? order.map((t) => counts[t] > 0 && _jsx("span", { title: `${TREND[t].label}: ${counts[t]} kishi`, style: { width: `${(counts[t] / total) * 100}%`, background: TREND[t].fill } }, t)) : _jsx("span", { className: "w-full bg-gray-100 dark:bg-white/5" }) }), _jsx("dl", { className: "mt-3 grid grid-cols-3 gap-2", children: order.map((t) => (_jsxs("div", { children: [_jsxs("dt", { className: "muted flex items-center gap-1.5 text-theme-xs", children: [_jsx("span", { className: "size-2 shrink-0 rounded-full", style: { background: TREND[t].fill }, "aria-hidden": true }), TREND[t].label] }), _jsx("dd", { className: "heading text-xl font-semibold", children: counts[t] })] }, t))) })] }));
}
/** Toifalar bo'yicha ustunlar, qiymati ustida (kategoriya kam bo'lganda). */
export function Columns({ data, format, height = 220, hint }) {
    const id = useId();
    return (_jsxs(_Fragment, { children: [_jsx(ResponsiveContainer, { width: "100%", height: height, children: _jsxs(BarChart, { data: data, margin: { top: 22, right: 6, left: 6, bottom: 0 }, children: [_jsx(CartesianGrid, { vertical: false, stroke: "var(--chart-grid)" }), _jsx(XAxis, { dataKey: "label", tick: axis, tickLine: false, axisLine: false, dy: 6, interval: 0 }), _jsx(YAxis, { hide: true, domain: [(low) => Math.min(0, low), 'auto'] }), _jsx(Tooltip, { isAnimationActive: false, cursor: { fill: 'var(--chart-grid)', opacity: 0.5 }, content: ({ active, payload }) => {
                                const point = payload?.[0]?.payload;
                                return active && point ? _jsxs(TipBox, { children: [_jsx("p", { className: "heading font-semibold", children: point.label }), _jsx("p", { className: "muted", children: point.hint })] }) : null;
                            } }), _jsx(Bar, { dataKey: "value", fill: "var(--chart-1)", maxBarSize: 36, radius: [4, 4, 0, 0], isAnimationActive: false, children: _jsx(LabelList, { dataKey: "value", position: "top", formatter: (v) => (typeof v === 'number' ? format(v) : ''), style: { fontSize: 12, fontWeight: 600, fill: 'var(--chart-text)' } }, id) })] }) }), hint] }));
}
/** Sutka soatlari bo'yicha kichik ustunlar. */
export function DayHours({ data }) {
    const max = Math.max(...data.map((h) => h.minutes), 0);
    return (_jsxs("div", { children: [_jsx("div", { className: "flex h-16 items-end gap-0.5", children: data.map((h) => _jsx("span", { title: `${h.hour}:00 — ${minutesText(h.minutes)}`, className: "flex h-full flex-1 items-end", children: _jsx("span", { className: "w-full rounded-t-[3px]", style: { height: `${max && h.minutes ? Math.max(6, (h.minutes / max) * 100) : 3}%`, background: h.minutes ? 'var(--chart-1)' : 'var(--chart-grid)' } }) }, h.hour)) }), _jsxs("div", { className: "muted mt-1 flex justify-between text-[10px]", children: [_jsx("span", { children: "0:00" }), _jsx("span", { children: "6:00" }), _jsx("span", { children: "12:00" }), _jsx("span", { children: "18:00" }), _jsx("span", { children: "24:00" })] })] }));
}
