import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useId, useState } from 'react';
import { ApiError, write } from '../lib/api';
import { useMe } from '../lib/auth';
import { Button, Modal, Switch, useFeedback } from '../ui/kit';
function Row({ label, error, children }) {
    const id = useId();
    return (_jsxs("div", { children: [_jsx("label", { htmlFor: id, className: "heading mb-1.5 block font-medium", children: label }), children(id), error && _jsx("p", { className: "mt-1 text-theme-xs text-error-600 dark:text-error-300", children: error })] }));
}
/** Foydalanuvchi yaratish (`user` yo'q) yoki tahrirlash. Faqat o'zgargan maydonlar yuboriladi. */
export function UserForm({ user, onClose, onSaved }) {
    const me = useMe();
    const client = useQueryClient();
    const { toast } = useFeedback();
    const [initial] = useState(() => ({
        username: user?.username ?? '', first_name: user?.first_name ?? '', last_name: user?.last_name ?? '',
        email: user?.email ?? '', password: '', level: user?.profile.level ?? 'A2',
        daily_goal_minutes: String(user?.profile.daily_goal_minutes ?? 20), interests: user?.profile.interests ?? [],
        is_premium: user?.is_premium ?? false, is_active: user?.is_active ?? true, is_staff: user?.is_staff ?? false,
        is_superuser: user?.is_superuser ?? false,
    }));
    const [form, setForm] = useState(initial);
    const [errors, setErrors] = useState({});
    const set = (patch) => setForm((f) => ({ ...f, ...patch }));
    const save = useMutation({
        mutationFn: () => {
            const data = Object.fromEntries(Object.entries(form).filter(([name, value]) => name === 'password' ? value : !user || JSON.stringify(value) !== JSON.stringify(initial[name])));
            if (!me.is_superuser && !user)
                for (const flag of ['is_staff', 'is_superuser'])
                    delete data[flag];
            return write(user ? 'PATCH' : 'POST', user ? `/users/${user.id}/` : '/users/', data);
        },
        onSuccess: async (saved) => {
            toast(user ? 'Saqlandi' : 'Foydalanuvchi yaratildi');
            await client.invalidateQueries();
            onClose();
            onSaved?.(saved);
        },
        onError: (error) => {
            const fields = error instanceof ApiError ? error.fields : {};
            setErrors(fields);
            toast(Object.values(fields)[0] ?? error.message, 'error');
        },
    });
    const input = (name, label, type = 'text') => (_jsx(Row, { label: label, error: errors[name], children: (id) => _jsx("input", { id: id, type: type, className: "input", autoComplete: "off", value: form[name], onChange: (e) => set({ [name]: e.target.value }) }) }));
    const flag = (name, label, hint) => (_jsxs("div", { className: "flex items-center justify-between gap-4 py-3", children: [_jsxs("span", { children: [_jsx("span", { className: "heading block font-medium", children: label }), _jsx("span", { className: "muted text-theme-xs", children: hint })] }), _jsx(Switch, { label: label, checked: form[name], onChange: (value) => set({ [name]: value }) })] }));
    return (_jsx(Modal, { open: true, onClose: onClose, title: user ? 'Foydalanuvchini tahrirlash' : 'Yangi foydalanuvchi', footer: _jsxs(_Fragment, { children: [_jsx(Button, { variant: "outline", onClick: onClose, children: "Bekor qilish" }), _jsx(Button, { type: "submit", form: "user-form", busy: save.isPending, children: user ? 'Saqlash' : 'Yaratish' })] }), children: _jsxs("form", { id: "user-form", className: "space-y-5", onSubmit: (e) => { e.preventDefault(); save.mutate(); }, children: [_jsxs("div", { className: "grid gap-5 sm:grid-cols-2", children: [input('first_name', 'Ism'), input('last_name', 'Familiya'), input('username', 'Username'), input('email', 'Email', 'email'), _jsx(Row, { label: user ? 'Yangi parol' : 'Parol', error: errors.password, children: (id) => _jsx("input", { id: id, type: "password", className: "input", autoComplete: "new-password", placeholder: user ? 'O‘zgartirmaslik uchun bo‘sh qoldiring' : 'Kamida 6 belgi', value: form.password, onChange: (e) => set({ password: e.target.value }) }) }), _jsx(Row, { label: "Daraja", error: errors.level, children: (id) => _jsx("select", { id: id, className: "input", value: form.level, onChange: (e) => set({ level: e.target.value }), children: me.options.levels.map((l) => _jsx("option", { children: l }, l)) }) }), _jsx(Row, { label: "Kunlik maqsad (daqiqa)", error: errors.daily_goal_minutes, children: (id) => _jsx("input", { id: id, type: "number", min: 1, max: 600, className: "input", value: form.daily_goal_minutes, onChange: (e) => set({ daily_goal_minutes: e.target.value }) }) })] }), _jsxs("fieldset", { children: [_jsx("legend", { className: "heading mb-2 font-medium", children: "Qiziqishlar" }), _jsx("div", { className: "flex flex-wrap gap-2", children: me.options.interests.map((interest) => {
                                const on = form.interests.includes(interest);
                                return (_jsx(Button, { size: "sm", variant: on ? 'primary' : 'outline', "aria-pressed": on, onClick: () => set({ interests: on ? form.interests.filter((i) => i !== interest) : [...form.interests, interest] }), children: interest }, interest));
                            }) })] }), _jsxs("div", { className: "divide-y divide-gray-100 dark:divide-gray-800", children: [flag('is_premium', 'Premium', 'Premium imkoniyatlar ochiladi'), user?.id !== me.id && flag('is_active', 'Akkaunt faol', 'O‘chirilsa ilovaga kira olmaydi'), me.is_superuser && user?.id !== me.id && (_jsxs(_Fragment, { children: [flag('is_staff', 'Xodim', 'Boshqaruv paneliga kira oladi'), flag('is_superuser', 'Superadmin', 'Hamma bo‘limlarga to‘liq huquq')] }))] })] }) }));
}
