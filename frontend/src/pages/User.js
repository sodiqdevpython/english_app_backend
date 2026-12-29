import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { Ban, Clock, Flame, Languages, Mic, Pencil, Target, Trash2, Wallet } from 'lucide-react';
import { useMemo, useState } from 'react';
import { useNavigate, useParams, useSearchParams } from 'react-router';
import { BarList, DailyChart, Heatmap } from '../charts/charts';
import { get, write } from '../lib/api';
import { useMe } from '../lib/auth';
import { ago, dateText, dateTimeText, isoDay, minutesText, num, parseDay, usd } from '../lib/format';
import { useTitle } from '../lib/hooks';
import { MODULES } from '../lib/types';
import { useResources } from '../layout/Shell';
import { ListChart } from '../resource/ListChart';
import { ResourceTable } from '../resource/ResourceTable';
import { BackLink } from '../ui/BackLink';
import { Chat, MessageButton } from '../ui/Chat';
import { FeedList, useFeed } from '../ui/Feed';
import { Avatar, Button, Card, Empty, ErrorBox, Segmented, Skeleton, useFeedback } from '../ui/kit';
import { Stat } from '../ui/Stat';
import { UserForm } from './UserForm';
import SpeakingReport from './UserSpeaking';
import { UserBadges } from './Users';
const RECORDS = [
    { value: 'conversations', label: 'Suhbatlar' }, { value: 'enrollments', label: 'Kurslar' },
    { value: 'lesson-progress', label: 'Darslar' }, { value: 'task-attempts', label: 'Topshiriqlar' }, { value: 'user-words', label: 'So‘zlari' },
    { value: 'review-sessions', label: 'Lug‘at mashqlari' }, { value: 'shadowing-sessions', label: 'Shadowing' },
    { value: 'searches', label: 'Qidiruvlari' }, { value: 'costs', label: 'Xarajat' },
];
export default function User() {
    const { id } = useParams();
    const { data: user, error, refetch } = useQuery({
        queryKey: ['user', id],
        queryFn: ({ signal }) => get(`/users/${id}/`, {}, signal),
        refetchInterval: 60_000,
    });
    useTitle(user ? user.first_name || user.username : 'Foydalanuvchi');
    return (_jsxs(_Fragment, { children: [_jsx(BackLink, { to: "/users", children: "Foydalanuvchilar" }), error && !user ? _jsx(Card, { children: _jsx(ErrorBox, { error: error, retry: () => void refetch() }) }) : user ? _jsx(Profile, { user: user }, user.id) : _jsx(Skeleton, { className: "h-96" })] }));
}
function Profile({ user }) {
    const me = useMe();
    const navigate = useNavigate();
    const [url, setUrl] = useSearchParams();
    const client = useQueryClient();
    const { toast, fail, confirm } = useFeedback();
    const [editing, setEditing] = useState(false);
    const name = user.first_name || user.username;
    // Xodim akkauntlarini faqat superadmin o'zgartiradi (server ham shuni tekshiradi)
    const allowed = me.is_superuser || !(user.is_staff || user.is_superuser);
    const block = useMutation({
        mutationFn: () => write('PATCH', `/users/${user.id}/`, { is_active: !user.is_active }),
        onSuccess: () => {
            toast(user.is_active ? 'Akkaunt bloklandi' : 'Akkaunt ochildi');
            return client.invalidateQueries();
        },
        onError: fail,
    });
    const remove = useMutation({
        mutationFn: () => write('DELETE', `/users/${user.id}/`),
        onSuccess: () => {
            toast('Foydalanuvchi o‘chirildi');
            navigate('/users', { replace: true });
            client.removeQueries({ queryKey: ['user', String(user.id)] });
            void client.invalidateQueries();
        },
        onError: fail,
    });
    const tabs = [
        ...(me.can.speaking ? [{ value: 'speaking', label: 'Speaking' }] : []),
        { value: 'activity', label: 'Umumiy faollik' },
        ...(me.can.messages ? [{ value: 'messages', label: 'Xabarlar' }] : []),
        { value: 'records', label: 'Yozuvlar' },
    ];
    const tab = tabs.find((t) => t.value === url.get('tab'))?.value ?? tabs[0].value;
    return (_jsxs("div", { className: "space-y-6", children: [_jsxs(Card, { children: [_jsxs("div", { className: "flex flex-wrap items-center gap-5", children: [_jsx(Avatar, { id: user.id, name: name, size: "lg", online: user.online }), _jsxs("div", { className: "min-w-0 flex-1", children: [_jsxs("h1", { className: "heading flex flex-wrap items-center gap-2 text-xl font-semibold", children: [name, " ", user.last_name, " ", _jsx(UserBadges, { user: user })] }), _jsxs("p", { className: "muted mt-1", children: ["@", user.username, user.email && ` · ${user.email}`] }), _jsx("p", { className: "mt-1", title: dateTimeText(user.last_seen), children: user.online ? _jsx("span", { className: "font-medium text-success-700 dark:text-success-500", children: "Hozir onlayn" }) : `Oxirgi faollik: ${ago(user.last_seen)}` })] }), _jsxs("div", { className: "flex flex-wrap gap-2", children: [_jsx(MessageButton, { id: user.id, name: name, children: "Xabar yozish" }), user.can.change && allowed && _jsxs(Button, { variant: "outline", size: "sm", onClick: () => setEditing(true), children: [_jsx(Pencil, { className: "size-4" }), " Tahrirlash"] }), user.can.change && allowed && user.id !== me.id && (_jsxs(Button, { variant: "outline", size: "sm", busy: block.isPending, onClick: async () => {
                                            if (!user.is_active || (await confirm({ title: 'Akkaunt bloklansinmi?', text: `${name} ilovaga kira olmaydi. Ma’lumotlari saqlanib qoladi.`, action: 'Bloklash', danger: true })))
                                                block.mutate();
                                        }, children: [_jsx(Ban, { className: "size-4" }), " ", user.is_active ? 'Bloklash' : 'Blokdan chiqarish'] })), user.can.delete && allowed && user.id !== me.id && (_jsxs(Button, { variant: "danger", size: "sm", busy: remove.isPending, onClick: async () => {
                                            if (await confirm({ title: 'Foydalanuvchi o‘chirilsinmi?', text: `${name} va uning hamma ma’lumotlari (suhbatlar, natijalar, so‘zlar) butunlay o‘chadi. Qaytarib bo‘lmaydi.`, action: 'Butunlay o‘chirish', danger: true }))
                                                remove.mutate();
                                        }, children: [_jsx(Trash2, { className: "size-4" }), " O\u2018chirish"] }))] })] }), _jsx("dl", { className: "mt-6 grid grid-cols-2 gap-x-6 gap-y-4 border-t border-gray-100 pt-5 sm:grid-cols-3 xl:grid-cols-6 dark:border-gray-800", children: [
                            ['Qo‘shilgan', dateText(user.date_joined)],
                            ['Telegram', user.telegram ? (user.telegram.username ? `@${user.telegram.username}` : String(user.telegram.id)) : 'ulanmagan'],
                            ['Daraja', user.profile.level],
                            ['Bugungi maqsad', `${user.goal.today_minutes} / ${user.goal.goal_minutes} daq`],
                            ['Bugungi speaking limiti', `${num(user.speaking_limit.used_minutes, 1)} / ${user.speaking_limit.limit_minutes} daq`],
                            ['Qiziqishlar', user.profile.interests.join(', ') || '—'],
                        ].map(([label, value]) => (_jsxs("div", { children: [_jsx("dt", { className: "muted text-theme-xs", children: label }), _jsx("dd", { className: "heading mt-0.5 font-medium", children: value })] }, label))) })] }), _jsx(Segmented, { label: "Bo\u2018lim", value: tab, options: tabs, onChange: (value) => setUrl(value === tabs[0].value ? {} : { tab: value }, { replace: true, preventScrollReset: true }) }), tab === 'speaking' && _jsx(SpeakingReport, { id: user.id }), tab === 'activity' && _jsx(ActivityTab, { user: user }), tab === 'messages' && _jsx(Card, { title: "Telegram bot orqali yozishma", children: _jsx(Chat, { id: user.id, className: "h-[min(40rem,70dvh)]" }) }), tab === 'records' && _jsx(Records, { user: user, label: name }), editing && _jsx(UserForm, { user: user, onClose: () => setEditing(false) })] }));
}
function ActivityTab({ user }) {
    const { totals } = user;
    const month = useMemo(() => {
        const rows = new Map(user.activity.map((a) => [a.date, a]));
        const end = parseDay(user.today);
        return Array.from({ length: 30 }, (_, i) => {
            const date = new Date(end);
            date.setDate(end.getDate() - 29 + i);
            const key = isoDay(date);
            return rows.get(key) ?? { date: key };
        });
    }, [user]);
    const modules = MODULES.map((m) => ({ key: m.key, label: m.label, value: totals.modules[m.key], color: m.color }));
    return (_jsxs("div", { className: "space-y-6", children: [_jsxs("div", { className: "grid grid-cols-2 gap-3 sm:gap-4 lg:grid-cols-3 xl:grid-cols-5", children: [_jsx(Stat, { icon: Clock, label: "Jami vaqt", value: minutesText(totals.minutes), note: `${num(totals.active_days)} kun faol` }), _jsx(Stat, { icon: Flame, label: "Ketma-ket kunlar", value: `${user.streak} kun` }), _jsx(Stat, { icon: Mic, label: "AI suhbatlar", value: num(totals.conversations) }), _jsx(Stat, { icon: Languages, label: "Saqlangan so\u2018zlar", value: num(totals.words), note: `${num(totals.words_reviewed)} marta takrorlagan` }), _jsx(Stat, { icon: Wallet, label: "Claude xarajati", value: usd(totals.cost_usd) })] }), _jsx(Card, { title: "Faollik xaritasi", subtitle: "Har bir katak \u2014 bir kun. Rang kunlik maqsadga nisbatan to\u2018qlashadi.", children: _jsx(Heatmap, { today: user.today, days: user.activity, goal: user.goal.goal_minutes }) }), _jsxs("div", { className: "grid gap-6 xl:grid-cols-3", children: [_jsx(DailyChart, { className: "xl:col-span-2", title: "Oxirgi 30 kun", subtitle: "Bo\u2018limlar bo\u2018yicha sarflangan vaqt", data: month, series: MODULES, format: minutesText, tick: (v) => `${num(v)} d` }), _jsxs(Card, { title: "Nimaga vaqt sarflaydi", subtitle: "Hamma vaqt bo\u2018yicha", children: [_jsx(BarList, { items: modules, format: minutesText }), _jsxs("p", { className: "muted mt-5 flex items-center gap-2 border-t border-gray-100 pt-4 dark:border-gray-800", children: [_jsx(Target, { className: "size-4", "aria-hidden": true }), totals.attempts ? `Topshiriqlar: ${totals.attempts} urinishdan ${totals.attempts_passed} tasi o‘tgan` : 'Hali topshiriq bajarmagan'] })] })] }), _jsx(Card, { title: "So\u2018nggi voqealar", flush: true, children: _jsx("div", { className: "max-h-160 overflow-y-auto scroll-thin", children: _jsx(UserFeed, { id: user.id }) }) })] }));
}
function Records({ user, label }) {
    const [url, setUrl] = useSearchParams();
    const { data: resources } = useResources();
    if (!resources)
        return _jsx(Skeleton, { className: "h-96" });
    const options = RECORDS.filter((t) => resources.some((r) => r.key === t.value));
    if (!options.length)
        return _jsx(Card, { children: _jsx(Empty, { title: "Yozuvlarni ko\u2018rishga ruxsat yo\u2018q" }) });
    const key = options.find((t) => t.value === url.get('list'))?.value ?? options[0].value;
    return (_jsxs(_Fragment, { children: [_jsx(ListChart, { resource: key, params: { user: user.id } }, `chart-${key}`), _jsxs(Card, { flush: true, children: [_jsx("div", { className: "p-4 sm:px-6", children: _jsx(Segmented, { label: "Yozuv turi", value: key, options: options, onChange: (value) => setUrl({ tab: 'records', list: value }, { replace: true, preventScrollReset: true }) }) }), _jsx(ResourceTable, { resource: key, fixed: { user: { id: user.id, label } } }, key)] })] }));
}
function UserFeed({ id }) {
    const me = useMe();
    const feed = useFeed({ user: id });
    if (!me.can.activity)
        return _jsx(Empty, { title: "Faollikni ko\u2018rishga ruxsat yo\u2018q" });
    return _jsx(FeedList, { feed: feed, showUser: false });
}
