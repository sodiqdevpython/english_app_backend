import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { useParams, useSearchParams } from 'react-router';
import { useTitle } from '../lib/hooks';
import { ListChart } from '../resource/ListChart';
import { ResourceTable, useMeta } from '../resource/ResourceTable';
import { DictionaryProgress } from '../ui/DictionaryProgress';
import { Card, PageHead } from '../ui/kit';
const RESERVED = new Set(['q', 'page', 'ordering']);
/** Qidiruv, filtr va sahifa manzil satrida turadi: "orqaga" bosilganda ro'yxat o'z holatiga qaytadi. */
export default function ResourceList() {
    const { resource = '' } = useParams();
    const [url, setUrl] = useSearchParams();
    const { data: meta } = useMeta(resource);
    useTitle(meta?.label ?? 'Bo‘lim');
    const state = {
        q: url.get('q') ?? '',
        page: Number(url.get('page') ?? 1),
        ordering: url.get('ordering') ?? '',
        filters: Object.fromEntries([...url].filter(([name]) => !RESERVED.has(name))),
    };
    const onState = (next) => {
        const params = new URLSearchParams(next.filters);
        if (next.q)
            params.set('q', next.q);
        if (next.page > 1)
            params.set('page', String(next.page));
        if (next.ordering)
            params.set('ordering', next.ordering);
        setUrl(params, { replace: true });
    };
    return (_jsxs(_Fragment, { children: [_jsx(PageHead, { title: meta?.label ?? '…' }), resource === 'entries' && (_jsx("div", { className: "mb-6", children: _jsx(DictionaryProgress, { onBand: (band) => onState({ ...state, page: 1, filters: { ...state.filters, frequency_band: String(band) } }) }) })), meta?.chart && _jsx("div", { className: "mb-6", children: _jsx(ListChart, { resource: resource, params: { ...state.filters, q: state.q } }, resource) }), _jsx(Card, { flush: true, className: "pt-5", children: _jsx(ResourceTable, { resource: resource, state: state, onState: onState }, resource) })] }));
}
