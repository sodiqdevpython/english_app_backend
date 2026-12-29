import { Fragment as _Fragment, jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { Trash2 } from 'lucide-react';
import { useState } from 'react';
import { Navigate, useNavigate, useParams } from 'react-router';
import { get, write } from '../lib/api';
import { dateTimeText } from '../lib/format';
import { useTitle } from '../lib/hooks';
import { deleteQuestion, Details, ResourceTable, useMeta } from '../resource/ResourceTable';
import { ResourceForm } from '../resource/ResourceForm';
import { BackLink } from '../ui/BackLink';
import { Button, Card, ErrorBox, PageHead, Segmented, Skeleton, useFeedback } from '../ui/kit';
export default function ResourceEdit() {
    const { resource = '', id = '' } = useParams();
    const isNew = id === 'new';
    const { data: meta, error: metaError } = useMeta(resource);
    const { data: row, error, refetch } = useQuery({
        queryKey: ['row', resource, id],
        queryFn: ({ signal }) => get(`/resources/${resource}/${id}/`, {}, signal),
        enabled: !isNew && resource !== 'conversations',
    });
    useTitle(row?._label ?? meta?.singular ?? '…');
    if (resource === 'conversations')
        return _jsx(Navigate, { to: `/conversations/${id}`, replace: true });
    if (metaError || error)
        return _jsx(Card, { children: _jsx(ErrorBox, { error: metaError ?? error, retry: () => void refetch() }) });
    if (!meta || (!isNew && !row))
        return _jsx(Skeleton, { className: "h-96" });
    return _jsx(Editor, { meta: meta, row: isNew ? null : row }, `${resource}-${id}`);
}
function Editor({ meta, row }) {
    const navigate = useNavigate();
    const client = useQueryClient();
    const { toast, fail, confirm } = useFeedback();
    const [child, setChild] = useState(meta.children[0]?.resource);
    const remove = useMutation({
        mutationFn: () => write('DELETE', `/resources/${meta.key}/${row.id}/`),
        onSuccess: () => {
            toast('O‘chirildi');
            navigate(`/r/${meta.key}`, { replace: true });
            client.removeQueries({ queryKey: ['row', meta.key, String(row.id)] });
            void client.invalidateQueries();
        },
        onError: fail,
    });
    const relation = meta.children.find((c) => c.resource === child);
    return (_jsxs(_Fragment, { children: [_jsx(PageHead, { back: _jsx(BackLink, { to: `/r/${meta.key}`, children: meta.label }), title: row ? row._label : `${meta.singular}: yangi`, subtitle: row && typeof row.updated_at === 'string' ? `Oxirgi o‘zgarish: ${dateTimeText(row.updated_at)}` : undefined, actions: row && meta.can.delete && (_jsxs(Button, { variant: "outline", size: "sm", busy: remove.isPending, onClick: async () => {
                        if (await confirm(deleteQuestion(meta, `«${row._label}»`)))
                            remove.mutate();
                    }, children: [_jsx(Trash2, { className: "size-4" }), " O\u2018chirish"] })) }), meta.form.length > 0 ? (_jsx(ResourceForm, { meta: meta, row: row, onSaved: (saved) => !row && navigate(`/r/${meta.key}/${saved.id}`, { replace: true }) })) : (row && _jsx(Card, { children: _jsx(Details, { columns: meta.readonly, row: row }) })), row && relation && (_jsxs(Card, { flush: true, className: "mt-6", children: [_jsx("div", { className: "p-4 sm:px-6", children: meta.children.length > 1 ? (_jsx(Segmented, { label: "Bog\u2018liq bo\u2018limlar", value: child, options: meta.children.map((c) => ({ value: c.resource, label: c.label })), onChange: setChild })) : (_jsx("h2", { className: "heading text-base font-semibold", children: relation.label })) }), _jsx(ResourceTable, { resource: relation.resource, fixed: { [relation.field]: { id: row.id, label: row._label } }, context: { taskType: row.type } }, child)] })), row && meta.form.length > 0 && meta.readonly.length > 0 && (_jsx(Card, { title: "Qo\u2018shimcha ma\u2019lumot", className: "mt-6", children: _jsx(Details, { columns: meta.readonly, row: row }) }))] }));
}
