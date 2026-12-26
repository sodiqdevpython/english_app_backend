import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { Trash2 } from 'lucide-react'
import { useState } from 'react'
import { Navigate, useNavigate, useParams } from 'react-router'
import { get, write } from '../lib/api'
import { dateTimeText } from '../lib/format'
import { useTitle } from '../lib/hooks'
import type { Meta, Row } from '../lib/types'
import { deleteQuestion, Details, ResourceTable, useMeta } from '../resource/ResourceTable'
import { ResourceForm } from '../resource/ResourceForm'
import { BackLink } from '../ui/BackLink'
import { Button, Card, ErrorBox, PageHead, Segmented, Skeleton, useFeedback } from '../ui/kit'

export default function ResourceEdit() {
  const { resource = '', id = '' } = useParams()
  const isNew = id === 'new'
  const { data: meta, error: metaError } = useMeta(resource)
  const { data: row, error, refetch } = useQuery({
    queryKey: ['row', resource, id],
    queryFn: ({ signal }) => get<Row>(`/resources/${resource}/${id}/`, {}, signal),
    enabled: !isNew && resource !== 'conversations',
  })
  useTitle(row?._label ?? meta?.singular ?? '…')
  if (resource === 'conversations') return <Navigate to={`/conversations/${id}`} replace />
  if (metaError || error) return <Card><ErrorBox error={metaError ?? error} retry={() => void refetch()} /></Card>
  if (!meta || (!isNew && !row)) return <Skeleton className="h-96" />
  return <Editor key={`${resource}-${id}`} meta={meta} row={isNew ? null : row!} />
}

function Editor({ meta, row }: { meta: Meta; row: Row | null }) {
  const navigate = useNavigate()
  const client = useQueryClient()
  const { toast, fail, confirm } = useFeedback()
  const [child, setChild] = useState(meta.children[0]?.resource)
  const remove = useMutation({
    mutationFn: () => write('DELETE', `/resources/${meta.key}/${row!.id}/`),
    onSuccess: () => {
      toast('O‘chirildi')
      navigate(`/r/${meta.key}`, { replace: true })
      client.removeQueries({ queryKey: ['row', meta.key, String(row!.id)] })
      void client.invalidateQueries()
    },
    onError: fail,
  })
  const relation = meta.children.find((c) => c.resource === child)
  return (
    <>
      <PageHead
        back={<BackLink to={`/r/${meta.key}`}>{meta.label}</BackLink>}
        title={row ? row._label : `${meta.singular}: yangi`}
        subtitle={row && typeof row.updated_at === 'string' ? `Oxirgi o‘zgarish: ${dateTimeText(row.updated_at)}` : undefined}
        actions={row && meta.can.delete && (
          <Button variant="outline" size="sm" busy={remove.isPending} onClick={async () => {
            if (await confirm(deleteQuestion(meta, `«${row._label}»`))) remove.mutate()
          }}>
            <Trash2 className="size-4" /> O‘chirish
          </Button>
        )}
      />
      {meta.form.length > 0 ? (
        <ResourceForm meta={meta} row={row} onSaved={(saved) => !row && navigate(`/r/${meta.key}/${saved.id}`, { replace: true })} />
      ) : (
        row && <Card><Details columns={meta.readonly} row={row} /></Card>
      )}
      {row && relation && (
        <Card flush className="mt-6">
          <div className="p-4 sm:px-6">
            {meta.children.length > 1 ? (
              <Segmented label="Bog‘liq bo‘limlar" value={child} options={meta.children.map((c) => ({ value: c.resource, label: c.label }))} onChange={setChild} />
            ) : (
              <h2 className="heading text-base font-semibold">{relation.label}</h2>
            )}
          </div>
          <ResourceTable key={child} resource={relation.resource} fixed={{ [relation.field]: { id: row.id, label: row._label } }} context={{ taskType: row.type }} />
        </Card>
      )}
      {row && meta.form.length > 0 && meta.readonly.length > 0 && (
        <Card title="Qo‘shimcha ma’lumot" className="mt-6"><Details columns={meta.readonly} row={row} /></Card>
      )}
    </>
  )
}
