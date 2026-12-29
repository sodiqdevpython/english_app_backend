const API = '/api/v1/dashboard';
const REFRESH = '/api/v1/auth/token/refresh/';
const KEY = 'dashboard.tokens';
export class ApiError extends Error {
    status;
    code;
    fields;
    constructor(message, status, code = 'error', fields = {}) {
        super(message);
        this.status = status;
        this.code = code;
        this.fields = fields;
    }
}
export const tokens = {
    get() {
        try {
            return JSON.parse(localStorage.getItem(KEY) ?? 'null');
        }
        catch {
            return null;
        }
    },
    set(value) {
        if (value)
            localStorage.setItem(KEY, JSON.stringify(value));
        else
            localStorage.removeItem(KEY);
    },
};
/** Sessiya tugaganda (refresh ham o'tmasa) chaqiriladi; auth.tsx o'rnatadi. */
export const session = { onExpired: () => { } };
let refreshing = null;
/** Bir vaqtda kelgan 401'lar bitta yangilashni kutadi. */
function refreshTokens() {
    refreshing ??= (async () => {
        const current = tokens.get();
        if (!current)
            return false;
        const response = await fetch(REFRESH, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ refresh: current.refresh }),
        });
        if (response.status === 401 || response.status === 400)
            return false;
        if (!response.ok)
            throw new ApiError('Server vaqtincha javob bermayapti.', response.status);
        tokens.set({ ...current, ...(await response.json()) });
        return true;
    })().finally(() => {
        refreshing = null;
    });
    return refreshing;
}
/** DRF maydon xatolari: {maydon: ["matn"]} yoki ichma-ich — birinchi matn olinadi. */
function firstText(value) {
    if (typeof value === 'string')
        return value;
    if (Array.isArray(value))
        return firstText(value.find(Boolean));
    if (value && typeof value === 'object')
        return firstText(Object.values(value)[0]);
    return '';
}
async function toError(response) {
    const body = await response.json().catch(() => null);
    const fields = {};
    for (const [name, value] of Object.entries(body?.fields ?? {}))
        fields[name] = firstText(value);
    const general = fields.non_field_errors;
    const fallback = response.status >= 500 ? 'Serverda xatolik yuz berdi.' : 'So‘rov bajarilmadi.';
    return new ApiError(general || body?.detail || fallback, response.status, body?.code, fields);
}
async function send(path, init, retry = true) {
    const headers = new Headers(init.headers);
    const access = tokens.get()?.access;
    if (access)
        headers.set('Authorization', `Bearer ${access}`);
    headers.set('Accept-Language', 'uz');
    let response;
    try {
        response = await fetch(API + path, { ...init, headers });
    }
    catch (error) {
        if (error.name === 'AbortError')
            throw error;
        throw new ApiError('Server bilan aloqa yo‘q. Internetni tekshiring.', 0, 'network');
    }
    if (response.status === 401 && access) {
        if (retry && (await refreshTokens()))
            return send(path, init, false);
        session.onExpired();
    }
    if (!response.ok)
        throw await toError(response);
    return response;
}
export function query(params = {}) {
    const search = new URLSearchParams();
    for (const [name, value] of Object.entries(params)) {
        if (value !== undefined && value !== null && value !== '')
            search.set(name, String(value));
    }
    const text = search.toString();
    return text ? `?${text}` : '';
}
export async function get(path, params, signal) {
    return (await send(path + query(params), { signal })).json();
}
export async function write(method, path, body) {
    const form = body instanceof FormData;
    const response = await send(path, {
        method,
        headers: body && !form ? { 'Content-Type': 'application/json' } : {},
        body: body ? (form ? body : JSON.stringify(body)) : undefined,
    });
    return response.status === 204 ? undefined : response.json();
}
export async function blob(path) {
    return (await send(path, {})).blob();
}
export async function download(path, params, filename) {
    const url = URL.createObjectURL(await blob(path + query(params)));
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 10_000);
}
