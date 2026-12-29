import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { useQuery } from '@tanstack/react-query';
import { useSearchParams } from 'react-router';
import { get } from '../lib/api';
import { useTitle } from '../lib/hooks';
import { useResources } from '../layout/Shell';
import { ResourceForm } from '../resource/ResourceForm';
import { useMeta } from '../resource/ResourceTable';
import { Card, ErrorBox, PageHead, Segmented, Skeleton } from '../ui/kit';
/** Sozlamalar uzun: mavzusi bo'yicha guruhlanadi. Hech qaysi guruhga tushmagan (yangi) maydon oxirida chiqadi. */
const GROUPS = {
    'ai-settings': [
        ['Limitlar', /^daily_/],
        ['Suhbat', /^(chat_(?!system)|max_reply|history)/],
        ['Hisobot', /^report_(?!system)/],
        ['Promptlar', /prompt/],
    ],
    'vocab-settings': [
        ['AI bilan yaratish', /ai/],
        ['Takrorlash', /./],
    ],
};
export default function SettingsPage() {
    useTitle('Sozlamalar');
    const { data: resources } = useResources();
    const [url, setUrl] = useSearchParams();
    const tabs = resources?.filter((r) => r.singleton) ?? [];
    const tab = tabs.find((t) => t.key === url.get('tab'))?.key ?? tabs[0]?.key;
    return (_jsxs(_Fragment, { children: [_jsx(PageHead, { title: "Sozlamalar", subtitle: "O\u2018zgarishlar ilovada darhol kuchga kiradi.", actions: tabs.length > 1 && tab && _jsx(Segmented, { label: "Bo\u2018lim", value: tab, options: tabs.map((t) => ({ value: t.key, label: t.label })), onChange: (value) => setUrl({ tab: value }, { replace: true }) }) }), tab ? _jsx(SettingsForms, { resource: tab }, tab) : _jsx(Skeleton, { className: "h-96" })] }));
}
function SettingsForms({ resource }) {
    const { data: meta, error: metaError } = useMeta(resource);
    const { data: row, error } = useQuery({ queryKey: ['row', resource, '1'], queryFn: () => get(`/resources/${resource}/1/`) });
    if (metaError || error)
        return _jsx(Card, { children: _jsx(ErrorBox, { error: metaError ?? error }) });
    if (!meta || !row)
        return _jsx(Skeleton, { className: "h-96" });
    const rest = [...meta.form];
    const groups = [...(GROUPS[resource] ?? []), ['Boshqa', /./]].flatMap(([title, pattern]) => {
        const form = [];
        for (const f of [...rest])
            if (pattern.test(f.name))
                form.push(...rest.splice(rest.indexOf(f), 1));
        return form.length ? [{ title, meta: { ...meta, form } }] : [];
    });
    return (_jsx("div", { className: "space-y-6", children: groups.map((g) => (_jsx(Card, { title: g.title, children: _jsx(ResourceForm, { compact: true, meta: g.meta, row: row, onSaved: () => { } }) }, g.title))) }));
}
