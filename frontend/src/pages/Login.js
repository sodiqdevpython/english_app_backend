import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { Eye, EyeOff } from 'lucide-react';
import { useState } from 'react';
import { useAuth } from '../lib/auth';
import { useTitle } from '../lib/hooks';
import { Button } from '../ui/kit';
export function Login() {
    useTitle('Kirish');
    const { login } = useAuth();
    const [username, setUsername] = useState('');
    const [password, setPassword] = useState('');
    const [visible, setVisible] = useState(false);
    const [busy, setBusy] = useState(false);
    const [error, setError] = useState('');
    const submit = async (event) => {
        event.preventDefault();
        setBusy(true);
        setError('');
        try {
            await login(username, password);
        }
        catch (reason) {
            setError(reason.message);
            setBusy(false);
        }
    };
    return (_jsxs("main", { className: "grid min-h-dvh bg-white lg:grid-cols-2 dark:bg-gray-900", children: [_jsx("div", { className: "flex items-center justify-center p-6", children: _jsxs("form", { onSubmit: submit, className: "w-full max-w-md", children: [_jsx("img", { src: `${import.meta.env.BASE_URL}favicon.svg`, alt: "", className: "mb-8 size-11" }), _jsx("h1", { className: "heading text-title-sm font-semibold", children: "Boshqaruv paneliga kirish" }), _jsx("p", { className: "muted mt-2 mb-8", children: "Faqat ShokhAcademy xodimlari uchun." }), _jsx("label", { htmlFor: "username", className: "heading mb-1.5 block font-medium", children: "Login" }), _jsx("input", { id: "username", className: "input h-11", autoComplete: "username", autoFocus: true, required: true, value: username, onChange: (e) => setUsername(e.target.value) }), _jsx("label", { htmlFor: "password", className: "heading mt-5 mb-1.5 block font-medium", children: "Parol" }), _jsxs("div", { className: "relative", children: [_jsx("input", { id: "password", className: "input h-11 pr-12", type: visible ? 'text' : 'password', autoComplete: "current-password", required: true, value: password, onChange: (e) => setPassword(e.target.value) }), _jsx("button", { type: "button", className: "absolute top-1/2 right-3.5 -translate-y-1/2 text-gray-400 hover:text-gray-600", "aria-label": visible ? 'Parolni yashirish' : 'Parolni ko‘rsatish', onClick: () => setVisible(!visible), children: visible ? _jsx(EyeOff, { className: "size-5" }) : _jsx(Eye, { className: "size-5" }) })] }), error && (_jsx("p", { role: "alert", className: "mt-4 rounded-lg bg-error-50 px-4 py-3 text-error-700 dark:bg-error-500/10 dark:text-error-300", children: error })), _jsx(Button, { type: "submit", className: "mt-6 w-full", busy: busy, children: "Kirish" })] }) }), _jsx("div", { className: "hidden items-center justify-center overflow-hidden bg-brand-950 p-12 lg:flex dark:bg-gray-950", "aria-hidden": true, children: _jsx("div", { className: "flex h-56 items-center gap-3", children: [38, 62, 90, 54, 100, 72, 44, 84, 58, 30].map((h, i) => (_jsx("span", { className: "w-3.5 rounded-full bg-brand-500", style: { height: `${h}%`, opacity: 0.35 + h / 160 } }, i))) }) })] }));
}
