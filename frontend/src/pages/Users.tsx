import { keepPreviousData, useMutation, useQuery } from '@tanstack/react-query'
import clsx from 'clsx'
import { ArrowDown, ArrowUp, Download, Plus, Search } from 'lucide-react'
import { useEffect, useState } from 'react'
import { useNavigate, useSearchParams } from 'react-router'
import { download, get } from '../lib/api'
import { useMe } from '../lib/auth'
import { ago, dateText, dateTimeText, minutesText, num, usd } from '../lib/format'
import { useDebounced, useTitle } from '../lib/hooks'
import type { Page, UserRow } from '../lib/types'
import { TableSkeleton } from '../resource/ResourceTable'
import { Avatar, Badge, Button, Card, Empty, ErrorBox, PageHead, Pagination, Segmented, useFeedback } from '../ui/kit'
import { UserForm } from './UserForm'

const SEGMENTS = [
  { value: '', label: 'Hammasi' }, { value: 'online', label: 'Onlayn' }, { value: 'active7', label: '7 kunda faol' },
  { value: 'new7', label: 'Yangi' }, { value: 'inactive14', label: '14 kun kirmagan' }, { value: 'premium', label: 'Premium' },
  { value: 'staff', label: 'Xodimlar' }, { value: 'blocked', label: 'Bloklangan' },
]
const COLUMNS: { key: string; label: string; right?: boolean }[] = [
  { key: 'name', label: 'Foydalanuvchi' }, { key: 'last_seen', label: 'Oxirgi faollik' }, { key: 'level', label: 'Daraja' },
  { key: 'minutes_7d', label: '7 kun', right: true }, { key: 'minutes', label: 'Jami vaqt', right: true },
  { key: 'conversations', label: 'Suhbatlar', right: true }, { key: 'words', label: 'So‘zlar', right: true },
  { key: 'cost', label: 'Xarajat', right: true }, { key: 'date_joined', label: 'Qo‘shilgan' },
]

export function UserBadges({ user }: { user: UserRow }) {
  return (
    <>
      {user.is_superuser ? <Badge tone="brand">Superadmin</Badge> : user.is_staff && <Badge tone="brand">Xodim</Badge>}
      {user.is_premium && <Badge tone="warning">Premium</Badge>}
      {!user.is_active && <Badge tone="error">Bloklangan</Badge>}
    </>
  )
}

export default function Users() {
  useTitle('Foydalanuvchilar')
  const me = useMe()
  const navigate = useNavigate()
  const { fail } = useFeedback()
  const [url, setUrl] = useSearchParams()
  const [creating, setCreating] = useState(false)
  const [text, setText] = useState(url.get('q') ?? '')
  const q = useDebounced(text)
  const ordering = url.get('ordering') ?? '-last_seen'
  const params = { q: url.get('q'), segment: url.get('segment'), level: url.get('level'), ordering }
  const page = Number(url.get('page') ?? 1)
  const patch = (values: Record<string, string>) =>
    setUrl((old) => {
      const next = new URLSearchParams(old)
      next.delete('page')
      for (const [name, value] of Object.entries(values)) {
        if (value) next.set(name, value)
        else next.delete(name)
      }
      return next
    }, { replace: true })
  useEffect(() => {
    if (q !== (url.get('q') ?? '')) patch({ q })
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [q])
  const { data, error, isPlaceholderData, refetch } = useQuery({
    queryKey: ['users', params, page],
    queryFn: ({ signal }) => get<Page<UserRow>>('/users/', { ...params, page }, signal),
    placeholderData: keepPreviousData,
    refetchInterval: 60_000,
  })
  const exporting = useMutation({ mutationFn: () => download('/users/export/', params, 'foydalanuvchilar.csv'), onError: fail })
  return (
    <>
      <PageHead
        title="Foydalanuvchilar"
        subtitle={data && `${num(data.count)} ta foydalanuvchi`}
        actions={
          <>
            <Button variant="outline" busy={exporting.isPending} onClick={() => exporting.mutate()}>{!exporting.isPending && <Download className="size-4" />} CSV</Button>
            {me.can.add_users && <Button onClick={() => setCreating(true)}><Plus className="size-4" /> Qo‘shish</Button>}
          </>
        }
      />
      <Card flush>
        <div className="flex flex-wrap items-center gap-3 p-4 sm:px-6">
          <div className="relative min-w-56 flex-1 lg:max-w-xs">
            <Search className="pointer-events-none absolute top-1/2 left-3 size-4 -translate-y-1/2 text-gray-400" aria-hidden />
            <input type="search" className="input h-9 py-1.5 pl-9" aria-label="Foydalanuvchi qidirish" placeholder="Ism, username, Telegram…" value={text} onChange={(e) => setText(e.target.value)} />
          </div>
          <select className="input h-9 w-auto py-1.5" aria-label="Daraja" value={params.level ?? ''} onChange={(e) => patch({ level: e.target.value })}>
            <option value="">Hamma daraja</option>
            {me.options.levels.map((l) => <option key={l}>{l}</option>)}
          </select>
          <Segmented label="Guruh" value={params.segment ?? ''} options={SEGMENTS} onChange={(segment) => patch({ segment })} />
        </div>
        {error && !data ? <ErrorBox error={error} retry={() => void refetch()} /> : !data ? <TableSkeleton /> : !data.results.length ? <Empty title="Foydalanuvchi topilmadi" /> : (
          <div className={clsx('overflow-x-auto scroll-thin', isPlaceholderData && 'opacity-60')}>
            <table className="w-full min-w-max text-left">
              <thead>
                <tr className="border-y border-gray-100 dark:border-gray-800">
                  {COLUMNS.map((c) => (
                    <th key={c.key} className={clsx('muted px-4 py-3 text-theme-xs font-medium first:pl-5 sm:first:pl-6', c.right && 'text-right')} aria-sort={ordering === c.key ? 'ascending' : ordering === `-${c.key}` ? 'descending' : undefined}>
                      <button type="button" className="inline-flex items-center gap-1 hover:text-gray-800 dark:hover:text-gray-200" onClick={() => patch({ ordering: ordering === `-${c.key}` ? c.key : `-${c.key}` })}>
                        {c.label}
                        {ordering === c.key && <ArrowUp className="size-3.5" aria-hidden />}
                        {ordering === `-${c.key}` && <ArrowDown className="size-3.5" aria-hidden />}
                      </button>
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody className="tabular-nums">
                {data.results.map((u) => (
                  <tr key={u.id} tabIndex={0} onClick={() => navigate(`/users/${u.id}`)} onKeyDown={(e) => e.key === 'Enter' && navigate(`/users/${u.id}`)} className="cursor-pointer border-b border-gray-100 last:border-0 hover:bg-gray-50 dark:border-gray-800 dark:hover:bg-white/3">
                    <td className="py-3 pr-4 pl-5 sm:pl-6">
                      <div className="flex items-center gap-3">
                        <Avatar id={u.id} name={u.first_name || u.username} online={u.online} />
                        <div>
                          <p className="heading flex items-center gap-2 font-medium">{u.first_name || u.username} <UserBadges user={u} /></p>
                          <p className="muted text-theme-xs">@{u.username}{u.telegram?.username && u.telegram.username !== u.username && ` · tg: @${u.telegram.username}`}</p>
                        </div>
                      </div>
                    </td>
                    <td className="px-4 py-3" title={dateTimeText(u.last_seen)}>{u.online ? <Badge tone="success">Onlayn</Badge> : ago(u.last_seen)}</td>
                    <td className="px-4 py-3">{u.level ? <Badge>{u.level}</Badge> : '—'}</td>
                    <td className="px-4 py-3 text-right">{minutesText(u.minutes_7d)}</td>
                    <td className="px-4 py-3 text-right">{minutesText(u.minutes)}</td>
                    <td className="px-4 py-3 text-right">{num(u.conversations)}</td>
                    <td className="px-4 py-3 text-right">{num(u.words)}</td>
                    <td className="px-4 py-3 text-right">{usd(u.cost)}</td>
                    <td className="px-4 py-3 whitespace-nowrap">{dateText(u.date_joined)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
        {data && <Pagination page={data.page} pages={data.pages} count={data.count} pageSize={data.page_size} onPage={(p) => setUrl((old) => { const next = new URLSearchParams(old); next.set('page', String(p)); return next })} />}
      </Card>
      {creating && <UserForm onClose={() => setCreating(false)} onSaved={(u) => navigate(`/users/${u.id}`)} />}
    </>
  )
}
