import { keepPreviousData, useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import clsx from 'clsx'
import { ArrowDown, ArrowUp, Download, Plus, Search, SlidersHorizontal, Trash2 } from 'lucide-react'
import { useEffect, useState } from 'react'
import { useNavigate } from 'react-router'
import { download, get, write, type Params } from '../lib/api'
import { useDebounced } from '../lib/hooks'
import type { Column, Meta, Page, Ref, Row } from '../lib/types'
import { Button, Empty, ErrorBox, Modal, Pagination, Skeleton, Switch, useFeedback } from '../ui/kit'
import { Cell, linkTo } from './Cell'
import { RelationSelect } from './RelationSelect'
import { ResourceForm } from './ResourceForm'

export const useMeta = (key: string) =>
  useQuery({ queryKey: ['meta', key], queryFn: () => get<Meta>(`/resources/${key}/meta/`), staleTime: 5 * 60_000 })

export interface TableState {
  q: string
  page: number
  ordering: string
  filters: Record<string, string>
}
const EMPTY: TableState = { q: '', page: 1, ordering: '', filters: {} }

/**
 * Istalgan bo'limning jadvali. `fixed` — o'zgarmas filtr (masalan, {course: 5}): shu ustun yashiriladi,
 * yangi yozuv shu qiymat bilan yaratiladi.
 */
export function ResourceTable({ resource, fixed, state: controlled, onState, context }: {
  resource: string
  fixed?: Record<string, Ref>
  state?: TableState
  onState?: (state: TableState) => void
  context?: Record<string, unknown>
}) {
  const navigate = useNavigate()
  const client = useQueryClient()
  const { toast, fail, confirm } = useFeedback()
  const [local, setLocal] = useState(EMPTY)
  const state = controlled ?? local
  const setState = onState ?? setLocal
  const [text, setText] = useState(state.q)
  const search = useDebounced(text)
  const [picked, setPicked] = useState<Set<number>>(new Set())
  const [filtersOpen, setFiltersOpen] = useState(Object.keys(state.filters).length > 0)
  const [editing, setEditing] = useState<{ row: Row | null } | null>(null)
  const { data: meta, error: metaError, refetch: refetchMeta } = useMeta(resource)

  useEffect(() => {
    if (search !== state.q) setState({ ...state, q: search, page: 1 })
    // faqat yozilgan matn o'zgarganda
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [search])

  const params: Params = {
    ...state.filters,
    ...Object.fromEntries(Object.entries(fixed ?? {}).map(([name, ref]) => [name, ref.id])),
    q: state.q,
    ordering: state.ordering,
  }
  const list = useQuery({
    queryKey: ['list', resource, params, state.page],
    queryFn: ({ signal }) => get<Page<Row>>(`/resources/${resource}/`, { ...params, page: state.page }, signal),
    placeholderData: keepPreviousData,
    enabled: !!meta,
  })
  const listKey = JSON.stringify([params, state.page])
  useEffect(() => setPicked(new Set()), [listKey])

  const toggle = useMutation({
    mutationFn: ({ row, name, value }: { row: Row; name: string; value: boolean }) =>
      write('PATCH', `/resources/${resource}/${row.id}/`, { [name]: value }),
    onError: fail,
    onSettled: () => client.invalidateQueries({ queryKey: ['list', resource] }),
  })
  const act = useMutation({
    mutationFn: (action: string) =>
      write<{ detail: string }>('POST', `/resources/${resource}/actions/`, { action, ids: [...picked] }),
    onSuccess: (result) => {
      toast(result.detail)
      setPicked(new Set())
      void client.invalidateQueries()
    },
    onError: fail,
  })
  const exporting = useMutation({
    mutationFn: () => download(`/resources/${resource}/export/`, params, `${resource}.csv`),
    onError: fail,
  })

  if (metaError) return <ErrorBox error={metaError} retry={() => void refetchMeta()} />
  if (!meta) return <TableSkeleton />

  const columns = meta.columns.filter((c) => !fixed || !(c.name in fixed))
  const filters = meta.filters.filter((f) => !fixed || !(f.name in fixed))
  const selectable = meta.actions.length > 0 || meta.can.delete
  const editable = new Set(meta.can.change ? meta.form.map((f) => f.name) : [])
  const rows = list.data?.results ?? []
  const allPicked = rows.length > 0 && rows.every((r) => picked.has(r.id))
  const activeFilters = Object.values(state.filters).filter(Boolean).length
  // Ichida o'z bo'limlari bor yozuv alohida sahifada, qolganlari shu yerning o'zida oynada ochiladi
  const inModal = !!fixed && meta.children.length === 0 && resource !== 'conversations'
  const open = (row: Row) => (inModal ? void openModal(row) : navigate(linkTo(resource, row.id)!))
  const openModal = async (row: Row) => {
    try {
      setEditing({ row: await get<Row>(`/resources/${resource}/${row.id}/`) })
    } catch (error) {
      fail(error)
    }
  }
  const sort = (c: Column) =>
    setState({ ...state, page: 1, ordering: state.ordering === c.name ? `-${c.name}` : state.ordering === `-${c.name}` ? '' : c.name })
  const orderField = ['order', 'number', 'index'].find((name) => meta.form.some((f) => f.name === name))
  const preset: Record<string, unknown> = Object.fromEntries(Object.entries(fixed ?? {}).map(([name, ref]) => [name, [ref]]))
  if (fixed && orderField) preset[orderField] = (list.data?.count ?? 0) + 1

  return (
    <div>
      <div className="flex flex-wrap items-center gap-2 px-5 pb-4 sm:px-6">
        {meta.searchable && (
          <div className="relative min-w-52 flex-1 sm:max-w-xs">
            <Search className="pointer-events-none absolute top-1/2 left-3 size-4 -translate-y-1/2 text-gray-400" aria-hidden />
            <input type="search" aria-label="Qidirish" placeholder="Qidirish…" className="input h-9 py-1.5 pl-9" value={text} onChange={(e) => setText(e.target.value)} />
          </div>
        )}
        <div className="ml-auto flex flex-wrap gap-2">
          {filters.length > 0 && (
            <Button variant="outline" size="sm" aria-expanded={filtersOpen} onClick={() => setFiltersOpen(!filtersOpen)}>
              <SlidersHorizontal className="size-4" /> Filtr{activeFilters > 0 && ` (${activeFilters})`}
            </Button>
          )}
          <Button variant="outline" size="sm" busy={exporting.isPending} onClick={() => exporting.mutate()}>
            {!exporting.isPending && <Download className="size-4" />} CSV
          </Button>
          {meta.can.add && (
            <Button size="sm" onClick={() => (fixed ? setEditing({ row: null }) : navigate(`/r/${resource}/new`))}>
              <Plus className="size-4" /> Qo‘shish
            </Button>
          )}
        </div>
      </div>

      {filtersOpen && filters.length > 0 && (
        <div className="mx-5 mb-4 grid gap-3 rounded-xl bg-gray-50 p-4 sm:mx-6 sm:grid-cols-2 lg:grid-cols-4 dark:bg-white/3">
          {filters.map((f) => (
            <FilterInput key={f.name} filter={f} value={state.filters[f.name] ?? ''} onChange={(value) => {
              const { [f.name]: _, ...rest } = state.filters
              setState({ ...state, page: 1, filters: value ? { ...rest, [f.name]: value } : rest })
            }} />
          ))}
          {activeFilters > 0 && (
            <Button variant="ghost" size="sm" className="self-end justify-self-start" onClick={() => setState({ ...state, page: 1, filters: {} })}>
              Filtrlarni tozalash
            </Button>
          )}
        </div>
      )}

      {picked.size > 0 && (
        <div className="mx-5 mb-4 flex flex-wrap items-center gap-2 rounded-xl bg-brand-50 px-4 py-2.5 sm:mx-6 dark:bg-brand-500/10">
          <span className="heading mr-2 font-medium">{picked.size} ta tanlandi</span>
          {meta.actions.map((a) => (
            <Button key={a.key} size="sm" variant="outline" busy={act.isPending && act.variables === a.key} disabled={act.isPending} onClick={async () => {
              if (!a.confirm || (await confirm({ title: a.label, text: a.confirm, action: 'Davom etish', danger: a.tone === 'danger' }))) act.mutate(a.key)
            }}>
              {a.label}
            </Button>
          ))}
          {meta.can.delete && (
            <Button size="sm" variant="danger" disabled={act.isPending} onClick={async () => {
              if (await confirm(deleteQuestion(meta, `${picked.size} ta yozuv`))) act.mutate('delete')
            }}>
              <Trash2 className="size-4" /> O‘chirish
            </Button>
          )}
        </div>
      )}

      {list.error ? (
        <ErrorBox error={list.error} retry={() => void list.refetch()} />
      ) : !list.data ? (
        <TableSkeleton />
      ) : rows.length === 0 ? (
        <Empty title={state.q || activeFilters ? 'Hech narsa topilmadi' : 'Hozircha bo‘sh'} hint={state.q || activeFilters ? 'Qidiruv yoki filtrni o‘zgartirib ko‘ring.' : undefined} />
      ) : (
        <div className={clsx('overflow-x-auto scroll-thin transition-opacity', list.isPlaceholderData && 'opacity-60')}>
          <table className="w-full min-w-max text-left">
            <thead>
              <tr className="border-y border-gray-100 dark:border-gray-800">
                {selectable && (
                  <th className="w-10 py-3 pl-5 sm:pl-6">
                    <input type="checkbox" className="block size-4 accent-brand-500" aria-label="Hammasini tanlash" checked={allPicked} onChange={() => setPicked(allPicked ? new Set() : new Set(rows.map((r) => r.id)))} />
                  </th>
                )}
                {columns.map((c) => (
                  <th key={c.name} className="muted px-4 py-3 text-theme-xs font-medium first:pl-5 sm:first:pl-6" aria-sort={state.ordering === c.name ? 'ascending' : state.ordering === `-${c.name}` ? 'descending' : undefined}>
                    {c.sortable ? (
                      <button type="button" className="inline-flex items-center gap-1 hover:text-gray-800 dark:hover:text-gray-200" onClick={() => sort(c)}>
                        {heading(c)}
                        {state.ordering === c.name && <ArrowUp className="size-3.5" aria-hidden />}
                        {state.ordering === `-${c.name}` && <ArrowDown className="size-3.5" aria-hidden />}
                      </button>
                    ) : (
                      heading(c)
                    )}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {rows.map((row) => (
                <tr key={row.id} tabIndex={0} onClick={() => open(row)} onKeyDown={(e) => e.key === 'Enter' && e.target === e.currentTarget && open(row)} className={clsx('cursor-pointer border-b border-gray-100 last:border-0 hover:bg-gray-50 dark:border-gray-800 dark:hover:bg-white/3', picked.has(row.id) && 'bg-brand-25 dark:bg-brand-500/5')}>
                  {selectable && (
                    <td className="py-3 pl-5 sm:pl-6" onClick={(e) => e.stopPropagation()}>
                      <input type="checkbox" className="block size-4 accent-brand-500" aria-label={`${row._label}ni tanlash`} checked={picked.has(row.id)} onChange={() => setPicked((old) => {
                        const next = new Set(old)
                        if (!next.delete(row.id)) next.add(row.id)
                        return next
                      })} />
                    </td>
                  )}
                  {columns.map((c, i) => (
                    <td key={c.name} className={clsx('px-4 py-3 first:pl-5 sm:first:pl-6', i <= 1 && c.type === 'text' && 'heading font-medium')}>
                      {c.type === 'boolean' && editable.has(c.name) ? (
                        <Switch label={`${c.label}: ${row._label}`} checked={toggle.isPending && toggle.variables.row.id === row.id && toggle.variables.name === c.name ? toggle.variables.value : Boolean(row[c.name])} onChange={(value) => toggle.mutate({ row, name: c.name, value })} />
                      ) : (
                        <Cell column={c} value={row[c.name]} />
                      )}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
      {list.data && <Pagination page={list.data.page} pages={list.data.pages} count={list.data.count} pageSize={list.data.page_size} onPage={(page) => setState({ ...state, page })} />}

      <Modal wide open={editing !== null} onClose={() => setEditing(null)} title={editing?.row ? editing.row._label : `${meta.singular}: yangi`}>
        {editing && meta.form.length > 0 && (
          <ResourceForm compact meta={meta} row={editing.row} preset={editing.row ? {} : preset} context={context} onCancel={() => setEditing(null)} onSaved={(saved) => {
            const created = !editing.row
            setEditing(null)
            if (created && meta.children.length) navigate(`/r/${resource}/${saved.id}`)
          }} />
        )}
        {editing?.row && meta.form.length === 0 && <Details columns={meta.readonly} row={editing.row} />}
      </Modal>
    </div>
  )
}

export function deleteQuestion(meta: Meta, what: string) {
  return {
    title: 'O‘chirilsinmi?',
    danger: true,
    action: 'O‘chirish',
    text: (
      <>
        <b>{what}</b> butunlay o‘chiriladi, unga bog‘langan ma’lumotlar (o‘quvchilar natijasi ham) bilan birga. Qaytarib bo‘lmaydi.
        {meta.seeded && (
          <p className="mt-3 rounded-lg bg-warning-50 px-3 py-2 text-warning-700 dark:bg-warning-500/10 dark:text-warning-400">
            Boshlang‘ich to‘plamdan kelgan yozuv server qayta ishga tushganda yana paydo bo‘ladi. Uni ilovadan olib tashlash
            uchun o‘chirish o‘rniga yashirib qo‘ying.
          </p>
        )}
      </>
    ),
  }
}

export function Details({ columns, row }: { columns: Column[]; row: Row }) {
  return (
    <dl className="grid gap-x-6 gap-y-4 sm:grid-cols-2">
      {columns.map((c) => (
        <div key={c.name} className={clsx('min-w-0', c.type === 'json' && 'sm:col-span-2')}>
          <dt className="muted mb-1 text-theme-xs">{heading(c)}</dt>
          <dd className="heading">
            {c.type === 'textarea' ? <span className="whitespace-pre-line">{String(row[c.name] || '—')}</span> : <Cell column={c} value={row[c.name]} />}
          </dd>
        </div>
      ))}
    </dl>
  )
}

function FilterInput({ filter: f, value, onChange }: { filter: Column; value: string; onChange: (value: string) => void }) {
  const [picked, setPicked] = useState<Ref[]>(value ? [{ id: Number(value), label: `#${value}` }] : [])
  useEffect(() => {
    if (!value) setPicked([])
  }, [value])
  return (
    <div className="min-w-0">
      <label className="muted mb-1 block text-theme-xs font-medium" htmlFor={`filter-${f.name}`}>
        {f.label}
      </label>
      {f.relation ? (
        <RelationSelect id={`filter-${f.name}`} relation={f.relation} value={picked} placeholder="Hammasi" onChange={(next) => { setPicked(next); onChange(next[0] ? String(next[0].id) : '') }} />
      ) : (
        <select id={`filter-${f.name}`} className="input" value={value} onChange={(e) => onChange(e.target.value)}>
          <option value="">Hammasi</option>
          {f.type === 'boolean' ? (
            <>
              <option value="true">Ha</option>
              <option value="false">Yo‘q</option>
            </>
          ) : (
            f.choices?.map((c) => <option key={c.value} value={c.value}>{c.label}</option>)
          )}
        </select>
      )}
    </div>
  )
}

/** Qiymat birligi bilan chiqadi ("10 daq"), shuning uchun sarlavhadagi "(s)" ortiqcha. */
const heading = (c: Column) => c.label.replace(/ \((s|ms|soniya|\$)\)$/, '')

export function TableSkeleton() {
  return (
    <div className="space-y-3 p-5 sm:p-6" aria-label="Yuklanmoqda">
      {Array.from({ length: 6 }, (_, i) => (
        <Skeleton key={i} className="h-10" />
      ))}
    </div>
  )
}
