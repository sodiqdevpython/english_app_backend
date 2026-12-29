import { useQuery } from '@tanstack/react-query';
import { useEffect, useState } from 'react';
import { get } from './api';
import { useAuth } from './auth';
export function useDebounced(value, ms = 300) {
    const [debounced, setDebounced] = useState(value);
    useEffect(() => {
        const timer = setTimeout(() => setDebounced(value), ms);
        return () => clearTimeout(timer);
    }, [value, ms]);
    return debounced;
}
export function useTitle(title) {
    useEffect(() => {
        document.title = `${title} — ShokhAcademy`;
    }, [title]);
}
/** Tashqariga bosilganda yoki Esc'da yopiladi. */
export function useDismiss(ref, open, close) {
    useEffect(() => {
        if (!open)
            return;
        const onPointer = (event) => {
            if (!ref.current?.contains(event.target))
                close();
        };
        const onKey = (event) => event.key === 'Escape' && close();
        document.addEventListener('pointerdown', onPointer);
        document.addEventListener('keydown', onKey);
        return () => {
            document.removeEventListener('pointerdown', onPointer);
            document.removeEventListener('keydown', onKey);
        };
    });
}
/** O'qilmagan javoblar soni (menyu, sarlavha va bosh sahifada). */
export function useUnread() {
    const { me } = useAuth();
    return useQuery({
        queryKey: ['messages', 'unread'],
        queryFn: () => get('/messages/unread/').then((r) => r.unread),
        enabled: !!me?.can.messages,
        refetchInterval: 30_000,
    });
}
