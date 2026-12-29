import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { keepPreviousData, useQuery } from '@tanstack/react-query';
import { Clock, MessagesSquare, Phone, Timer, Users, Wallet, Zap } from 'lucide-react';
import { useState } from 'react';
import { Link } from 'react-router';
import { BarList, DailyChart } from '../charts/charts';
import { get } from '../lib/api';
import { num, usd } from '../lib/format';
import { useTitle } from '../lib/hooks';
import { Card, Empty, ErrorBox, PageHead, Segmented, Skeleton } from '../ui/kit';
import { Stat } from '../ui/Stat';
import { PERIODS } from './Overview';
const PURPOSE = { chat: 'Suhbatdagi javoblar', report: 'Hisobot va baholash' };
const purpose = (key) => PURPOSE[key] ?? (key || 'Boshqa');
export default function CostsPage() {
    useTitle('Xarajatlar');
    const [days, setDays] = useState(30);
    const { data, error, refetch } = useQuery({
        queryKey: ['costs', days],
        queryFn: ({ signal }) => get('/costs/', { days }, signal),
        placeholderData: keepPreviousData,
    });
    return (_jsxs(_Fragment, { children: [_jsx(PageHead, { title: "Xarajatlar", subtitle: "Pul faqat Claude\u2019ga ketadi. Nutqni matnga telefonning o\u2018zi bepul aylantiradi.", actions: _jsxs(_Fragment, { children: [_jsx(Link, { to: "/r/costs", className: "mr-2 font-medium text-brand-500 hover:underline", children: "Batafsil jurnal" }), _jsx(Segmented, { label: "Davr", value: days, options: PERIODS, onChange: setDays })] }) }), error && !data ? _jsx(Card, { children: _jsx(ErrorBox, { error: error, retry: () => void refetch() }) }) : !data ? _jsx(Skeleton, { className: "h-96" }) : (_jsxs("div", { className: "space-y-6", children: [_jsxs("div", { className: "grid grid-cols-2 gap-3 sm:gap-4 xl:grid-cols-4", children: [_jsx(Stat, { icon: Wallet, label: "Jami", value: usd(data.total), metric: { value: data.total, previous: data.previous }, goodUp: false, note: `O‘rtacha kuniga ${usd(data.total / data.days)}` }), _jsx(Stat, { icon: Clock, label: "1 daqiqa speaking", value: usd(data.per_minute), note: "O\u2018quvchi gapirgan har bir daqiqa" }), _jsx(Stat, { icon: MessagesSquare, label: "Bitta suhbat", value: usd(data.per_conversation), note: "Javoblar va hisobot bilan" }), _jsx(Stat, { icon: Users, label: "Bitta o\u2018quvchi", value: usd(data.per_learner), note: `${num(data.days)} kunda, gapirganlar bo‘yicha` }), _jsx(Stat, { icon: Phone, label: "So\u2018rovlar", value: num(data.calls), note: `${num(data.failed)} tasi xato bilan tugagan` }), _jsx(Stat, { icon: Timer, label: "Suhbatda javob tezligi", value: data.chat_ms ? `${num(data.chat_ms)} ms` : '—', note: "O\u2018rtacha kutish vaqti" }), _jsx(Stat, { icon: Zap, label: "Keshdan o\u2018qilgan", value: data.tokens.cached_percent === null ? '—' : `${num(data.tokens.cached_percent)}%`, note: "Keshdagi matn ancha arzon" }), _jsx(Stat, { icon: Zap, label: "Tokenlar", value: num(data.tokens.input + data.tokens.output), note: `${num(data.tokens.output)} tasi javob matni` })] }), _jsx(DailyChart, { title: "Kunlik xarajat", subtitle: "Claude", data: data.series, series: [{ key: 'usd', label: 'Claude', color: 'var(--chart-1)' }], format: usd, tick: (v) => `$${v < 1 ? Number(v.toFixed(3)) : num(v)}` }), _jsxs("div", { className: "grid items-start gap-6 lg:grid-cols-3", children: [_jsx(Card, { title: "Nima uchun", children: data.purposes.length ? _jsx(BarList, { format: usd, items: data.purposes.map((p) => ({ key: p.key, label: purpose(p.key), value: p.usd, note: `${num(p.calls)} so‘rov` })) }) : _jsx(Empty, {}) }), _jsx(Card, { title: "Qaysi model", children: data.models.length ? _jsx(BarList, { format: usd, items: data.models.map((m) => ({ key: m.key, label: m.key || 'Noma’lum', value: m.usd, note: `${num(m.calls)} so‘rov` })) }) : _jsx(Empty, {}) }), _jsx(Card, { title: "Kimga ko\u2018p ketgan", children: data.users.length ? _jsx(BarList, { format: usd, items: data.users.map((u) => ({ key: String(u.id), label: _jsx(Link, { to: `/users/${u.id}`, className: "hover:text-brand-500", children: u.name }), value: u.usd, note: `${num(u.calls)} so‘rov` })) }) : _jsx(Empty, {}) })] })] }))] }));
}
