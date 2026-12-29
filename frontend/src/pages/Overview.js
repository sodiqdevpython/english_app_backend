import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { keepPreviousData, useQuery } from '@tanstack/react-query';
import clsx from 'clsx';
import { Clock, FileClock, FileWarning, Languages, Lightbulb, MessageSquareText, MessagesSquare, Mic, Star, TrendingUp, UserPlus, Users, Video, Wallet, } from 'lucide-react';
import { useState } from 'react';
import { Link } from 'react-router';
import { DailyChart } from '../charts/charts';
import { BeforeAfter, TrendShare, WEEKDAYS } from '../charts/speaking';
import { get } from '../lib/api';
import { useMe } from '../lib/auth';
import { ago, minutesText, num, usd } from '../lib/format';
import { useTitle, useUnread } from '../lib/hooks';
import { KIND_COLORS, MEDALS, peak } from '../lib/speaking';
import { MessageButton } from '../ui/Chat';
import { FeedList, useFeed } from '../ui/Feed';
import { Avatar, Badge, Button, buttonClass, Card, Empty, ErrorBox, PageHead, Segmented, Skeleton } from '../ui/kit';
import { DictionaryStrip } from '../ui/DictionaryProgress';
import { Stat } from '../ui/Stat';
import { Delta, MistakeWords, signed } from '../ui/Trend';
export const PERIODS = [
    { value: 7, label: '7 kun' },
    { value: 30, label: '30 kun' },
    { value: 90, label: '90 kun' },
];
const RANGES = [
    { value: 'today', label: 'Bugun', previous: 'kecha shu paytgacha' }, { value: 'yesterday', label: 'Kecha', previous: 'undan oldingi kun' },
    { value: 'week', label: '7 kun', previous: 'oldingi 7 kun' }, { value: 'month', label: '30 kun', previous: 'oldingi 30 kun' },
];
export const useSpeaking = (days, enabled = true) => useQuery({ queryKey: ['speaking', days], queryFn: ({ signal }) => get('/speaking/', { days }, signal), placeholderData: keepPreviousData, staleTime: 60_000, enabled });
export default function Overview() {
    useTitle('Bosh sahifa');
    const me = useMe();
    const [days, setDays] = useState(30);
    const { data, error, refetch } = useQuery({
        queryKey: ['overview', days],
        queryFn: ({ signal }) => get('/overview/', { days }, signal),
        placeholderData: keepPreviousData,
        refetchInterval: 60_000,
    });
    const { data: speaking } = useSpeaking(days, me.can.speaking);
    return (_jsxs(_Fragment, { children: [_jsx(PageHead, { title: `Salom, ${me.name}`, subtitle: data && (data.online ? `Hozir ilovada ${data.online} kishi bor` : 'Hozir ilovada hech kim yo‘q') }), _jsxs("div", { className: "space-y-6", children: [me.can.dictionary && _jsx(DictionaryStrip, {}), me.can.speaking && (_jsxs("div", { className: "grid items-start gap-6 xl:grid-cols-3", children: [_jsx(LeadersCard, { className: "xl:col-span-2" }), _jsxs("div", { className: "space-y-6", children: [speaking ? _jsx(GrowthCard, { growth: speaking.growth }) : _jsx(Skeleton, { className: "h-96" }), speaking && speaking.growth.stopped.length > 0 && _jsx(StoppedCard, { growth: speaking.growth })] })] })), _jsxs("div", { className: "flex flex-wrap items-center justify-between gap-3 pt-2", children: [_jsx("h2", { className: "heading text-lg font-semibold", children: "Davr bo\u2018yicha ko\u2018rsatkichlar" }), _jsx(Segmented, { label: "Davr", value: days, options: PERIODS, onChange: setDays })] }), error && !data ? _jsx(Card, { children: _jsx(ErrorBox, { error: error, retry: () => void refetch() }) }) : data ? _jsx(Body, { data: data, speaking: speaking }) : _jsx(Skeleton, { className: "h-96" })] })] }));
}
function Tile({ label, value, delta, title }) {
    return (_jsxs("div", { children: [_jsx("p", { className: "muted text-theme-xs", children: label }), _jsxs("p", { className: "flex flex-wrap items-baseline gap-x-2", children: [_jsx("span", { className: "heading text-2xl font-semibold", children: value }), _jsx("span", { className: "text-theme-xs", title: title, children: delta })] })] }));
}
function difference(now, before, text) {
    if (now === null || before === null)
        return null;
    const d = now - before;
    if (Math.abs(d) < 0.05)
        return _jsx("span", { className: "muted", children: "o\u2018zgarmadi" });
    return _jsxs("span", { className: clsx('font-medium', d > 0 ? 'text-success-700 dark:text-success-500' : 'text-error-700 dark:text-error-300'), children: [d > 0 ? '+' : '−', text(Math.abs(d))] });
}
function LeadersCard({ className }) {
    const [range, setRange] = useState('today');
    const [all, setAll] = useState(false);
    const { data, error, refetch, isPlaceholderData } = useQuery({
        queryKey: ['leaders', range],
        queryFn: ({ signal }) => get('/speaking/leaders/', { range }, signal),
        placeholderData: keepPreviousData,
        refetchInterval: 30_000,
    });
    const { label, previous } = RANGES.find((r) => r.value === range);
    const max = data?.learners[0]?.minutes ?? 0;
    const shown = all ? data?.learners : data?.learners.slice(0, 15);
    return (_jsx(Card, { className: className, flush: true, title: `${label} kim qancha gapirdi`, subtitle: "O\u2018quvchining o\u2018zi gapirgan vaqti va olgan bali", actions: _jsx(Segmented, { label: "Kun", value: range, options: RANGES, onChange: (v) => { setRange(v); setAll(false); } }), children: error && !data ? _jsx(ErrorBox, { error: error, retry: () => void refetch() }) : !data ? _jsx("div", { className: "p-6 pt-0", children: _jsx(Skeleton, { className: "h-80" }) }) : (_jsxs("div", { className: clsx(isPlaceholderData && 'opacity-60'), children: [_jsxs("div", { className: "grid grid-cols-2 gap-4 px-5 pb-5 sm:grid-cols-4 sm:px-6", children: [_jsx(Tile, { label: "Gapirilgan vaqt", value: minutesText(data.now.minutes), title: previous, delta: difference(data.now.minutes, data.previous.minutes, minutesText) }), _jsx(Tile, { label: "Gapirgan o\u2018quvchilar", value: num(data.now.learners), title: previous, delta: difference(data.now.learners, data.previous.learners, num) }), _jsx(Tile, { label: "Suhbatlar", value: num(data.now.conversations), title: previous, delta: difference(data.now.conversations, data.previous.conversations, num) }), _jsx(Tile, { label: "O\u2018rtacha ball", value: data.now.band?.toFixed(1) ?? '—', title: previous, delta: difference(data.now.band, data.previous.band, (v) => v.toFixed(1)) })] }), !shown?.length ? _jsx(Empty, { title: range === 'today' ? 'Bugun hali hech kim gapirmadi' : 'Bu davrda hech kim gapirmagan', hint: "Birinchi suhbat boshlanishi bilan shu yerda chiqadi." }) : (_jsx("ol", { className: "border-t border-gray-100 dark:border-gray-800", children: shown.map((u, i) => (_jsxs("li", { className: "flex items-center gap-3 border-b border-gray-100 px-5 py-2.5 last:border-0 hover:bg-gray-50 sm:px-6 dark:border-gray-800 dark:hover:bg-white/3", children: [_jsx("span", { className: clsx('w-6 shrink-0 text-center tabular-nums', i < 3 ? 'text-lg' : 'muted'), children: MEDALS[i] ?? i + 1 }), _jsx(Avatar, { id: u.id, name: u.name, size: "sm", online: u.live }), _jsxs("div", { className: "min-w-0 flex-1", children: [_jsxs("div", { className: "flex items-baseline justify-between gap-3", children: [_jsxs(Link, { to: `/users/${u.id}`, className: "heading truncate font-medium hover:text-brand-500", children: [u.name, u.live && _jsx("span", { className: "ml-2 text-theme-xs font-medium text-success-700 dark:text-success-500", children: "hozir gapiryapti" })] }), _jsxs("span", { className: "shrink-0 tabular-nums", children: [_jsx("b", { className: "heading font-semibold", children: minutesText(u.minutes) }), " ", _jsxs("span", { className: "muted hidden text-theme-xs sm:inline", children: ["\u00B7 ", u.conversations, " suhbat"] })] })] }), _jsx("div", { className: "mt-1.5 h-1.5 rounded-full bg-gray-100 dark:bg-white/5", children: _jsx("div", { className: "h-1.5 rounded-full", style: { width: `${max ? Math.max(2, (u.minutes / max) * 100) : 0}%`, background: 'var(--chart-1)' } }) })] }), _jsxs("span", { className: "flex w-24 shrink-0 items-center justify-end gap-2", title: "Ball va o\u2018zining odatdagi natijasidan farqi", children: [u.usual && _jsx(Delta, { change: u.usual, className: "text-theme-xs" }), u.band !== null ? _jsx(Badge, { tone: "brand", children: u.band.toFixed(1) }) : _jsx("span", { className: "muted text-theme-xs", children: "ball yo\u2018q" })] })] }, u.id))) })), data.learners.length > 15 && _jsx("div", { className: "py-3 text-center", children: _jsx(Button, { variant: "ghost", size: "sm", onClick: () => setAll(!all), children: all ? 'Kamroq ko‘rsatish' : `Hammasi (${data.learners.length})` }) })] })) }));
}
const personRow = (p) => ({
    key: String(p.id), change: p,
    label: _jsxs(Link, { to: `/users/${p.id}`, className: "inline-flex items-center gap-2 hover:text-brand-500", children: [_jsx(Avatar, { id: p.id, name: p.name, size: "sm" }), p.name] }),
});
export function GrowthCard({ growth, limit = 3 }) {
    const shown = [...growth.up.slice(0, limit), ...growth.down.slice(0, limit)];
    const values = shown.flatMap((p) => [p.before, p.now]);
    const range = { min: Math.floor(Math.min(...values)), max: Math.ceil(Math.max(...values)) };
    return (_jsxs(Card, { title: "Kim o\u2018syapti, kim pasayapti", subtitle: `Oxirgi ${growth.days} kun: dastlabki va oxirgi suhbatlar bali`, children: [_jsx(TrendShare, { counts: growth.counts }), [['Eng ko‘p o‘sganlar', growth.up, 'up'], ['Pasayayotganlar', growth.down, 'down']].map(([title, people, segment]) => people.length > 0 && (_jsxs("div", { className: "mt-5 border-t border-gray-100 pt-4 dark:border-gray-800", children: [_jsxs("p", { className: "mb-3 flex justify-between", children: [_jsx("span", { className: "heading font-medium", children: title }), _jsx(Link, { to: `/users?segment=${segment}&ordering=${segment === 'up' ? '-' : ''}growth`, className: "text-theme-xs font-medium text-brand-500 hover:underline", children: "Hammasi" })] }), _jsx(BeforeAfter, { rows: people.slice(0, limit).map(personRow), ...range })] }, segment))), !shown.length && _jsx("p", { className: "muted mt-4", children: "Xulosa uchun har bir o\u2018quvchida kamida 4 ta baholangan suhbat kerak." })] }));
}
function StoppedCard({ growth }) {
    return (_jsx(Card, { title: "To\u2018xtab qolganlar", subtitle: "Gapirib yurgan, lekin oxirgi 7 kunda jim", actions: _jsxs(Link, { to: "/users?segment=stopped", className: "text-theme-xs font-medium text-brand-500 hover:underline", children: ["Hammasi (", growth.stopped_count, ")"] }), flush: true, children: _jsx("ul", { className: "pb-3", children: growth.stopped.slice(0, 5).map((p) => (_jsxs("li", { className: "flex items-center gap-3 px-5 py-1.5 sm:px-6", children: [_jsx(Avatar, { id: p.id, name: p.name, size: "sm" }), _jsxs(Link, { to: `/users/${p.id}`, className: "min-w-0 flex-1 hover:text-brand-500", children: [_jsx("span", { className: "heading block truncate font-medium", children: p.name }), _jsxs("span", { className: "muted block text-theme-xs", children: ["oxirgi suhbat ", ago(p.last_at), p.band !== null && ` · band ${p.band.toFixed(1)}`] })] }), _jsx(MessageButton, { id: p.id, name: p.name, extra: [{ label: 'Qaytarish', text: 'Salom, {ism}! Bir necha kundan beri speaking qilmadingiz. Bugun 5 daqiqa gaplashib olamizmi? Natijangiz yo‘qolib ketmasin.' }] })] }, p.id))) }) }));
}
function Fact({ icon: Icon = Lightbulb, title, children }) {
    return (_jsxs("div", { className: "card flex gap-3.5 p-5", children: [_jsx("span", { className: "flex size-10 shrink-0 items-center justify-center rounded-xl bg-brand-50 text-brand-500 dark:bg-brand-500/15 dark:text-brand-300", children: _jsx(Icon, { className: "size-5", "aria-hidden": true }) }), _jsxs("div", { className: "min-w-0", children: [_jsx("p", { className: "muted text-theme-xs", children: title }), _jsx("p", { className: "heading mt-0.5 leading-snug", children: children })] })] }));
}
function Facts({ s }) {
    const best = peak(s.hours);
    const mistake = s.mistakes.patterns[0];
    const effect = s.effect.filter((e) => e.delta !== null && e.n > 1);
    const hard = s.hardest[0];
    const low = effect[0], high = effect[effect.length - 1];
    return (_jsxs("div", { className: "grid gap-4 sm:grid-cols-2 xl:grid-cols-4", children: [best && _jsxs(Fact, { icon: Clock, title: "Eng gavjum payt", children: [_jsxs("b", { children: [WEEKDAYS[best.day - 1], ", ", best.hour, ":00\u2013", best.hour + 1, ":00"] }), ". Shu soatda ", num(best.n), " ta suhbat bo\u2018lgan."] }), mistake && _jsxs(Fact, { title: "Eng ko\u2018p xato", children: [_jsx(MistakeWords, { mistake: mistake }), " ", num(mistake.n), " marta, ", num(mistake.learners), " o\u2018quvchida."] }), effect.length > 1 && _jsxs(Fact, { icon: TrendingUp, title: "Ko\u2018proq gapirish foyda beryaptimi?", children: ["Haftasiga ", high.low, " daqiqadan ko\u2018p gapirganlar o\u2018zgarishi ", _jsx("b", { children: signed(high.delta) }), ", eng kam gapirganlarniki ", _jsx("b", { children: signed(low.delta) }), "."] }), hard && _jsxs(Fact, { icon: Star, title: "Eng qiyin mavzu", children: [_jsx(Link, { to: `/r/practice-topics/${hard.id}`, className: "font-semibold hover:text-brand-500", children: hard.title }), ": o\u2018rtacha ball ", hard.band.toFixed(1), ", ", num(hard.n), " suhbat."] })] }));
}
function Body({ data, speaking }) {
    const { kpi, audience, attention } = data;
    const me = useMe();
    const feed = useFeed({}, me.can.activity);
    const { data: unread = 0 } = useUnread();
    const minutes = kpi.speaking_minutes.value ?? 0;
    const talk = data.series.map((d) => ({ date: d.date, ...d.talk }));
    const alerts = [
        { n: unread, text: 'ta javob o‘qilmagan', to: '/messages?unread=1', icon: MessageSquareText },
        { n: attention.failed_reports, text: 'ta hisobot xato bilan to‘xtagan', to: '/r/conversations?status=failed', icon: FileWarning },
        { n: attention.pending_reports, text: 'ta hisobot tayyorlanmoqda', to: '/r/conversations?status=report_pending', icon: FileClock },
        { n: attention.draft_words, text: 'ta so‘z tekshiruvni kutmoqda', to: '/r/entries?status=draft', icon: Languages },
        { n: attention.lessons_without_video, text: 'ta darsda video yo‘q', to: '/r/lessons', icon: Video },
    ].filter((a) => a.n > 0);
    return (_jsxs(_Fragment, { children: [_jsxs("div", { className: "grid grid-cols-2 gap-3 sm:gap-4 xl:grid-cols-4", children: [_jsx(Stat, { icon: Mic, label: "Speaking vaqti", value: minutesText(minutes), metric: kpi.speaking_minutes, note: kpi.speakers.value ? `Har bir o‘quvchiga ${minutesText(minutes / kpi.speakers.value)}` : undefined }), _jsx(Stat, { icon: Users, label: "Gapirgan o\u2018quvchilar", value: num(kpi.speakers.value), metric: kpi.speakers, note: `Ilovaga kirganlar: ${num(kpi.active_users.value)}` }), _jsx(Stat, { icon: MessagesSquare, label: "AI suhbatlar", value: num(kpi.conversations.value), metric: kpi.conversations, note: kpi.conversations.value ? `Bittasi o‘rtacha ${num(minutes / kpi.conversations.value, 1)} daqiqa` : undefined }), _jsx(Stat, { icon: Star, label: "O\u2018rtacha ball (band)", value: kpi.band.value?.toFixed(1) ?? '—', metric: kpi.band, absolute: true }), _jsx(Stat, { icon: UserPlus, label: "Yangi foydalanuvchilar", value: num(kpi.signups.value), metric: kpi.signups, note: `Jami ${num(kpi.users.value)} kishi` }), _jsx(Stat, { icon: Users, label: "Bugun / hafta / oy", value: `${num(audience.dau)} / ${num(audience.wau)} / ${num(audience.mau)}`, note: "Ilovada mashq qilganlar" }), kpi.cost && _jsx(Stat, { icon: Wallet, label: "Claude xarajati", value: usd(kpi.cost.value), metric: kpi.cost, goodUp: false }), kpi.cost && _jsx(Stat, { icon: Clock, label: "1 daqiqa speaking narxi", value: minutes ? usd((kpi.cost.value ?? 0) / minutes) : '—', note: "Nutqni matnga aylantirish bepul" })] }), alerts.length > 0 && (_jsx(Card, { title: "E\u2019tibor kerak", flush: true, children: _jsx("ul", { className: "flex flex-wrap", children: alerts.map(({ n, text, to, icon: Icon }) => (_jsx("li", { children: _jsxs(Link, { to: to, className: "flex items-center gap-3 px-5 pb-5 hover:text-brand-500 sm:px-6", children: [_jsx(Icon, { className: "size-5 shrink-0 text-warning-500", "aria-hidden": true }), _jsxs("span", { children: [_jsx("b", { className: "heading font-semibold", children: num(n) }), " ", text] })] }) }, to))) }) })), speaking && _jsx(Facts, { s: speaking }), _jsx(DailyChart, { height: 300, title: "Kunlik speaking", subtitle: "Hamma o\u2018quvchilar gapirgan vaqt, mashq turi bo\u2018yicha", data: talk, series: data.kinds.map((k) => ({ key: k.value, label: k.label, color: KIND_COLORS[k.value] ?? 'var(--chart-4)' })), format: minutesText, tick: (v) => `${num(v)} d` }), _jsxs("div", { className: "grid gap-6 lg:grid-cols-3", children: [_jsx(DailyChart, { title: "Gapirgan o\u2018quvchilar", subtitle: "Kun bo\u2018yicha", kind: "area", height: 200, data: data.series, series: [{ key: 'speakers', label: 'O‘quvchilar', color: 'var(--chart-1)' }] }), _jsx(DailyChart, { title: "AI suhbatlar", subtitle: "Kun bo\u2018yicha", height: 200, data: data.series, series: [{ key: 'conversations', label: 'Suhbatlar', color: 'var(--chart-1)' }] }), _jsx(DailyChart, { title: "Yangi foydalanuvchilar", subtitle: "Kun bo\u2018yicha", height: 200, data: data.series, series: [{ key: 'signups', label: 'Yangi', color: 'var(--chart-1)' }] })] }), me.can.speaking && _jsx("p", { className: "text-center", children: _jsxs(Link, { to: "/speaking", className: buttonClass('outline'), children: [_jsx(TrendingUp, { className: "size-4" }), " To\u2018liq speaking tahlili"] }) }), _jsx(Card, { title: "So\u2018nggi faollik", actions: _jsx(Link, { to: "/activity", className: "text-theme-sm font-medium text-brand-500 hover:underline", children: "Hammasi" }), flush: true, children: _jsx("div", { className: "max-h-120 overflow-y-auto scroll-thin", children: _jsx(FeedList, { feed: feed }) }) })] }));
}
