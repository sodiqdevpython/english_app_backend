import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import clsx from 'clsx';
import { CircleAlert, Clock3, MessageSquareText, Send } from 'lucide-react';
import { Fragment, useEffect, useRef, useState } from 'react';
import { get, write } from '../lib/api';
import { useMe } from '../lib/auth';
import { dateText, num, timeText } from '../lib/format';
import { Button, Empty, ErrorBox, Modal, Skeleton, useFeedback } from './kit';
const LIMIT = 4000;
const TEMPLATES = [
    { label: 'Eslatma', text: 'Salom, {ism}! Bugun 5 daqiqa speaking qilib olamizmi? Muntazam mashq eng yaxshi natija beradi.' },
    { label: 'Maqtov', text: 'Barakalla, {ism}! Speaking natijalaringiz yaxshi ketyapti. Shu zaylda davom eting.' },
    { label: 'IELTS mock', text: '{ism}, ilovada IELTS Speaking imtihonini topshirib ko‘ring: hozirgi darajangiz aniq ko‘rinadi.' },
    { label: 'Yordam', text: 'Salom, {ism}! Ilovada biror narsa qiyin bo‘lyaptimi? Shu yerga yozing, yordam beramiz.' },
];
/** Matn maydoni, tayyor matnlar va kanal tanlovi: bitta va ommaviy xabar uchun umumiy. */
export function Composer({ onSend, busy, extra = [], tall, action = 'Yuborish', disabled }) {
    const [text, setText] = useState('');
    const area = useRef(null);
    const ready = !!text.trim() && !busy && !disabled;
    const send = async () => {
        if (!ready)
            return;
        try {
            await onSend(text.trim());
            setText('');
        }
        catch {
            // xato oynada ko'rsatilgan, matn yo'qolmaydi
        }
    };
    return (_jsxs("div", { children: [_jsx("div", { className: "mb-2.5 flex flex-wrap items-center gap-1.5", children: [...extra, ...TEMPLATES].map((t) => (_jsx("button", { type: "button", onClick: () => { setText(t.text); area.current?.focus(); }, className: "rounded-full border border-gray-200 px-3 py-1 text-theme-xs font-medium text-gray-600 hover:border-brand-300 hover:text-brand-500 dark:border-gray-700 dark:text-gray-300", children: t.label }, t.label))) }), _jsx("textarea", { ref: area, className: "input resize-y", rows: tall ? 5 : 3, maxLength: LIMIT, "aria-label": "Xabar matni", placeholder: "Xabar yozing\u2026", value: text, onChange: (e) => setText(e.target.value), onKeyDown: (e) => {
                    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey))
                        void send();
                } }), _jsxs("div", { className: "mt-2.5 flex flex-wrap items-center gap-3", children: [_jsxs("fieldset", { className: "flex items-center gap-4 text-theme-sm", children: [_jsx("legend", { className: "sr-only", children: "Qayerga yuboriladi" }), _jsxs("label", { className: "heading flex items-center gap-1.5", children: [_jsx("input", { type: "radio", name: "channel", defaultChecked: true, className: "size-4 accent-brand-500" }), " Telegram bot"] }), _jsxs("label", { className: "flex items-center gap-1.5 text-gray-400", title: "Ilova orqali yuborish keyin qo\u2018shiladi", children: [_jsx("input", { type: "radio", name: "channel", disabled: true, className: "size-4" }), " Ilova (tez orada)"] })] }), _jsx("span", { className: "muted ml-auto text-theme-xs tabular-nums", children: text.length > LIMIT * 0.8 && `${num(text.length)} / ${num(LIMIT)}` }), _jsxs(Button, { size: "sm", busy: busy, disabled: !ready, onClick: () => void send(), title: "Ctrl + Enter", children: [!busy && _jsx(Send, { className: "size-4" }), " ", action] })] }), _jsxs("p", { className: "muted mt-2 text-theme-xs", children: ['{ism}', " o\u2018rniga o\u2018quvchining ismi qo\u2018yiladi."] })] }));
}
function Bubble({ m }) {
    const mine = m.direction === 'out';
    return (_jsxs("li", { className: clsx('flex flex-col', mine ? 'items-end' : 'items-start'), children: [_jsx("p", { className: clsx('max-w-[85%] rounded-2xl px-4 py-2.5 leading-relaxed break-words whitespace-pre-wrap', mine ? 'rounded-br-sm bg-brand-500 text-white' : 'heading rounded-bl-sm bg-gray-100 dark:bg-white/5', m.status === 'failed' && 'opacity-60'), children: m.text }), _jsxs("p", { className: "muted mt-1 flex items-center gap-1 text-theme-xs", children: [mine && m.sender && `${m.sender} · `, timeText(m.at), m.status === 'queued' && _jsxs(_Fragment, { children: [_jsx(Clock3, { className: "ml-1 size-3.5", "aria-hidden": true }), " navbatda"] })] }), m.status === 'failed' && _jsxs("p", { className: "mt-0.5 flex items-center gap-1 text-theme-xs text-error-700 dark:text-error-300", children: [_jsx(CircleAlert, { className: "size-3.5 shrink-0", "aria-hidden": true }), " Yetib bormadi: ", m.error] })] }));
}
/** Bitta o'quvchi bilan yozishma. Ochilganda kelgan xabarlar o'qilgan bo'ladi. */
export function Chat({ id, extra, className }) {
    const me = useMe();
    const client = useQueryClient();
    const { fail } = useFeedback();
    const list = useRef(null);
    const key = ['messages', 'user', id];
    const { data, error, refetch } = useQuery({
        queryKey: key,
        queryFn: ({ signal }) => get(`/users/${id}/messages/`, {}, signal),
        refetchInterval: 8000,
    });
    const unread = data?.unread ?? 0;
    const count = data?.results.length ?? 0;
    const { mutate: markRead } = useMutation({
        mutationFn: () => write('POST', `/users/${id}/messages/read/`),
        onSuccess: () => Promise.all([client.invalidateQueries({ queryKey: ['messages', 'unread'] }), client.invalidateQueries({ queryKey: ['messages', 'threads'] })]),
    });
    useEffect(() => {
        if (unread > 0)
            markRead();
    }, [unread, count, markRead]);
    useEffect(() => {
        if (list.current)
            list.current.scrollTop = list.current.scrollHeight;
    }, [count]);
    const send = useMutation({
        mutationFn: (text) => write('POST', `/users/${id}/messages/`, { text, channel: 'bot' }),
        onSuccess: (m) => {
            if (m.status === 'failed')
                fail(new Error(m.error));
            return client.invalidateQueries({ queryKey: ['messages'] });
        },
        onError: fail,
    });
    if (error && !data)
        return _jsx(ErrorBox, { error: error, retry: () => void refetch() });
    if (!data)
        return _jsx(Skeleton, { className: "h-64" });
    return (_jsxs("div", { className: clsx('flex flex-col', className), children: [_jsx("div", { ref: list, className: "min-h-40 flex-1 overflow-y-auto py-1 pr-1 scroll-thin", children: data.results.length ? (_jsx("ol", { className: "space-y-3", children: data.results.map((m, i) => (_jsxs(Fragment, { children: [(i === 0 || dateText(data.results[i - 1].at) !== dateText(m.at)) && _jsx("li", { className: "muted text-center text-theme-xs font-medium", children: dateText(m.at) }), _jsx(Bubble, { m: m })] }, m.id))) })) : _jsx(Empty, { title: "Hali yozishma yo\u2018q", hint: data.bot ? 'Xabar Telegram botdan boradi, o‘quvchining javobi shu yerda chiqadi.' : undefined }) }), me.can.send && (_jsx("div", { className: "mt-4 border-t border-gray-100 pt-4 dark:border-gray-800", children: data.bot ? _jsx(Composer, { busy: send.isPending, extra: extra, onSend: (text) => send.mutateAsync(text) }) : _jsxs("p", { className: "muted flex items-center gap-2", children: [_jsx(CircleAlert, { className: "size-4 shrink-0", "aria-hidden": true }), " Bu foydalanuvchiga Telegram ulanmagan, shuning uchun bot unga yoza olmaydi."] }) }))] }));
}
/** Yozishmani shu yerning o'zida oynada ochadigan tugma. */
export function MessageButton({ id, name, extra, children }) {
    const me = useMe();
    const [open, setOpen] = useState(false);
    if (!me.can.messages)
        return null;
    return (_jsxs("span", { className: "contents", onClick: (e) => e.stopPropagation(), onKeyDown: (e) => e.stopPropagation(), children: [_jsxs(Button, { variant: children ? 'primary' : 'ghost', size: children ? 'sm' : 'icon', "aria-label": children ? undefined : `${name}ga xabar`, title: "Xabar yozish", onClick: () => setOpen(true), children: [_jsx(MessageSquareText, { className: "size-4.5" }), " ", children] }), _jsx(Modal, { open: open, onClose: () => setOpen(false), title: `${name} bilan yozishma`, children: _jsx(Chat, { id: id, extra: extra, className: "h-[min(34rem,70dvh)]" }) })] }));
}
/** Bir nechta o'quvchiga birdan: tanlanganlar yoki filtrga mos hamma. */
export function BroadcastDialog({ target, onClose, onSent }) {
    const client = useQueryClient();
    const { toast, fail } = useFeedback();
    const { data, error } = useQuery({
        queryKey: ['broadcast', target],
        queryFn: () => write('POST', '/messages/broadcast/', { ...target, preview: true }),
        staleTime: 0,
    });
    const send = useMutation({
        mutationFn: (text) => write('POST', '/messages/broadcast/', { ...target, text, channel: 'bot' }),
        onSuccess: (r) => {
            toast(`${num(r.queued)} kishiga yuborilmoqda.${r.skipped ? ` ${num(r.skipped)} kishiga bot yoza olmaydi.` : ''}`);
            void client.invalidateQueries({ queryKey: ['messages'] });
            onSent();
        },
        onError: fail,
    });
    return (_jsx(Modal, { open: true, onClose: onClose, title: "Xabar yuborish", children: error ? _jsx(ErrorBox, { error: error }) : (_jsxs(_Fragment, { children: [_jsx("p", { className: "mb-4", children: data ? _jsxs(_Fragment, { children: [_jsxs("b", { className: "heading", children: [num(data.reachable), " kishi"] }), " oladi", data.total > data.reachable && `. Qolgan ${num(data.total - data.reachable)} kishiga Telegram ulanmagan yoki akkaunti bloklangan`, "."] }) : 'Hisoblanmoqda…' }), _jsx(Composer, { tall: true, busy: send.isPending, disabled: !data?.reachable, action: data?.reachable ? `${num(data.reachable)} kishiga yuborish` : 'Yuborish', onSend: (text) => send.mutateAsync(text) })] })) }));
}
