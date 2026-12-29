import { jsx as _jsx } from "react/jsx-runtime";
import { useQueryClient } from '@tanstack/react-query';
import { createContext, use, useEffect, useMemo, useState } from 'react';
import { ApiError, get, session, tokens, write } from './api';
const AuthContext = createContext(null);
export function AuthProvider({ children }) {
    const client = useQueryClient();
    const [me, setMe] = useState(null);
    const [loading, setLoading] = useState(() => tokens.get() !== null);
    const [error, setError] = useState(null);
    const [attempt, setAttempt] = useState(0);
    useEffect(() => {
        if (!tokens.get())
            return;
        let cancelled = false;
        setLoading(true);
        setError(null);
        get('/me/')
            .then((value) => !cancelled && setMe(value))
            .catch((reason) => {
            if (cancelled)
                return;
            // Server o'chiq bo'lsa sessiya yo'qolmaydi; faqat huquq bo'lmasa chiqariladi
            if (reason instanceof ApiError && (reason.status === 401 || reason.status === 403))
                tokens.set(null);
            else
                setError(reason.message);
        })
            .finally(() => !cancelled && setLoading(false));
        return () => {
            cancelled = true;
        };
    }, [attempt]);
    const value = useMemo(() => {
        const logout = () => {
            tokens.set(null);
            client.clear();
            setMe(null);
        };
        session.onExpired = logout;
        return {
            me,
            loading,
            error,
            logout,
            retry: () => setAttempt((n) => n + 1),
            async login(username, password) {
                const data = await write('POST', '/login/', { username, password });
                tokens.set({ access: data.access, refresh: data.refresh });
                setError(null);
                setMe(data.user);
            },
        };
    }, [me, loading, error, client]);
    return _jsx(AuthContext, { value: value, children: children });
}
export function useAuth() {
    const value = use(AuthContext);
    if (!value)
        throw new Error('AuthProvider yo‘q');
    return value;
}
/** Faqat kirgan foydalanuvchi ko'radigan sahifalarda. */
export function useMe() {
    const { me } = useAuth();
    if (!me)
        throw new Error('Kirilmagan');
    return me;
}
