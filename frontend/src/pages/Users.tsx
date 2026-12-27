import { keepPreviousData, useMutation, useQuery } from '@tanstack/react-query'
import clsx from 'clsx'
import { ArrowDown, ArrowUp, Download, MessageSquareText, Plus, Search } from 'lucide-react'
import { useEffect, useState } from 'react'
import { useNavigate, useSearchParams } from 'react-router'
import { Sparkline } from '../charts/speaking'
import { download, get } from '../lib/api'
import { useMe } from '../lib/auth'
import { ago, dateText, dateTimeText, minutesText, num, usd } from '../lib/format'
import { useDebounced, useTitle } from '../lib/hooks'
import type { Page, UserRow } from '../lib/types'
import { TableSkeleton } from '../resource/ResourceTable'
import { BroadcastDialog } from '../ui/Chat'
import { Avatar, Badge, Button, Card, Empty, ErrorBox, PageHead, Pagination, Segmented, useFeedback } from '../ui/kit'
import { Delta } from '../ui/Trend'
import { UserForm } from './UserForm'

const SPEAKING = [
  { value: '', label: 'Hammasi' }, { value: 'today', label: 'Bugun gapirgan' }, { value: 'up', label: 'O‘sayotgan' },
  { value: 'down', label: 'Pasayayotgan' }, { value: 'stopped', label: 'To‘xtab qolgan' }, { value: 'silent', label: 'Hali gapirmagan' },
]
const SEGMENTS = [
  { value: 'online', label: 'Onlayn' }, { value: 'active7', label: '7 kunda faol' },
  { value: 'new7', label: 'Yangi' }, { value: 'inactive14', label: '14 kun kirmagan' }, { value: 'premium', label: 'Premium' },
  { value: 'staff', label: 'Xodimlar' }, { value: 'blocked', label: 'Bloklangan' },
]
const COLUMNS: { key: string; label: string; right?: boolean; hint?: string }[] = [
  { key: 'name', label: 'Foydalanuvchi' },
  { key: 'speaking_today', label: 'Bugun gapirdi', right: true }, { key: 'speaking_7d', label: '7 kunda', right: true, hint: 'Speaking vaqti, oxirgi 7 kun' },
  { key: 'speaking', label: 'Jami speaking', right: true }, { key: 'conversations', label: 'Suhbatlar', right: true },
  { key: 'band', label: 'Ball', hint: 'Oxirgi 5 ta suhbat o‘rtachasi' }, { key: 'growth', label: 'O‘sish (90 kun)', hint: 'Dastlabki va oxirgi suhbatlar bali farqi' },
  { key: 'last_seen', label: 'Oxirgi faollik' }, { key: 'level', label: 'Daraja' },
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
  const [picked, setPicked] = useState<Set<number>>(new Set())
  const [writing, setWriting] = useState<'picked' | 'all' | null>(null)
  const [text, setText] = useState(url.get('q') ?? '')
  const q = useDebounced(text)
  const ordering = url.get('ordering') ?? '-speaking_today'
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
  const rows = data?.results ?? []
  const allPicked = rows.length > 0 && rows.every((u) => picked.has(u.id))
  const pick = (ids: number[], on: boolean) =>
    setPicked((old) => {
      const next = new Set(old)
      for (const id of ids) {
        if (on) next.add(id)
        else next.delete(id)
      }
      return next
    })
  const weekMax = Math.max(...rows.map((u) => u.speaking_7d), 0)
  const exporting = useMutation({ mutationFn: () => download('/users/export/', params, 'foydalanuvchilar.csv'), onError: fail })
  return (
    <>
      <PageHead
        title="Foydalanuvchilar"
        subtitle={data && `${num(data.count)} ta foydalanuvchi`}
        actions={
          <>
            {me.can.send && !!data?.count && <Button variant="outline" onClick={() => setWriting('all')}><MessageSquareText className="size-4" /> {num(data.count)} kishiga xabar</Button>}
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
          <select className="input h-9 w-auto py-1.5" aria-label="Guruh" value={SEGMENTS.some((s) => s.value === params.segment) ? params.segment! : ''} onChange={(e) => patch({ segment: e.target.value })}>
            <option value="">Boshqa guruhlar</option>
            {SEGMENTS.map((s) => <option key={s.value} value={s.value}>{s.label}</option>)}
          </select>
          <Segmented label="Speaking holati" value={params.segment ?? ''} options={SPEAKING} onChange={(segment) => patch({ segment })} />
        </div>
        {picked.size > 0 && (
          <div className="mx-4 mb-4 flex flex-wrap items-center gap-2 rounded-xl bg-brand-50 px-4 py-2.5 sm:mx-6 dark:bg-brand-500/10">
            <span className="heading mr-2 font-medium">{picked.size} kishi tanlandi</span>
            <Button size="sm" onClick={() => setWriting('picked')}><MessageSquareText className="size-4" /> Xabar yuborish</Button>
            <Button size="sm" variant="ghost" onClick={() => setPicked(new Set())}>Bekor qilish</Button>
          </div>
        )}
        {error && !data ? <ErrorBox error={error} retry={() => void refetch()} /> : !data ? <TableSkeleton /> : !data.results.length ? <Empty title="Foydalanuvchi topilmadi" /> : (
          <div className={clsx('overflow-x-auto scroll-thin', isPlaceholderData && 'opacity-60')}>
            <table className="w-full min-w-max text-left">
              <thead>
                <tr className="border-y border-gray-100 dark:border-gray-800">
                  {me.can.send && <th className="w-10 py-3 pl-5 sm:pl-6"><input type="checkbox" className="block size-4 accent-brand-500" aria-label="Sahifadagi hammasini tanlash" checked={allPicked} onChange={() => pick(rows.map((u) => u.id), !allPicked)} /></th>}
                  {COLUMNS.map((c) => (
                    <th key={c.key} title={c.hint} className={clsx('muted px-4 py-3 text-theme-xs font-medium first:pl-5 sm:first:pl-6', c.right && 'text-right')} aria-sort={ordering === c.key ? 'ascending' : ordering === `-${c.key}` ? 'descending' : undefined}>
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
                  <tr key={u.id} tabIndex={0} onClick={() => navigate(`/users/${u.id}`)} onKeyDown={(e) => e.key === 'Enter' && e.target === e.currentTarget && navigate(`/users/${u.id}`)} className={clsx('cursor-pointer border-b border-gray-100 last:border-0 hover:bg-gray-50 dark:border-gray-800 dark:hover:bg-white/3', picked.has(u.id) && 'bg-brand-25 dark:bg-brand-500/5')}>
                    {me.can.send && <td className="py-3 pl-5 sm:pl-6" onClick={(e) => e.stopPropagation()}><input type="checkbox" className="block size-4 accent-brand-500" aria-label={`${u.first_name || u.username}ni tanlash`} checked={picked.has(u.id)} onChange={(e) => pick([u.id], e.target.checked)} /></td>}
                    <td className={clsx('py-3 pr-4', me.can.send ? 'pl-4' : 'pl-5 sm:pl-6')}>
                      <div className="flex items-center gap-3">
                        <Avatar id={u.id} name={u.first_name || u.username} online={u.online} />
                        <div>
                          <p className="heading flex items-center gap-2 font-medium">{u.first_name || u.username} <UserBadges user={u} /></p>
                          <p className="muted text-theme-xs">@{u.username}{u.telegram?.username && u.telegram.username !== u.username && ` · tg: @${u.telegram.username}`}</p>
                        </div>
                      </div>
                    </td>
                    <td className={clsx('px-4 py-3 text-right', u.speaking_today ? 'heading font-semibold' : 'muted')}>{u.speaking_today ? minutesText(u.speaking_today) : '—'}</td>
                    <td className="px-4 py-3"><Bar value={u.speaking_7d} max={weekMax} /></td>
                    <td className="px-4 py-3 text-right">{minutesText(u.speaking)}</td>
                    <td className="px-4 py-3 text-right">{num(u.conversations)}</td>
                    <td className="px-4 py-3">{u.band ? <Badge tone="brand">{u.band.toFixed(1)}</Badge> : <span className="muted">—</span>}</td>
                    <td className="px-4 py-3">{u.growth ? <span className="flex items-center gap-3"><Sparkline values={u.bands ?? []} trend={u.growth.trend} /><Delta change={u.growth} /></span> : <span className="muted text-theme-xs">suhbat kam</span>}</td>
                    <td className="px-4 py-3" title={dateTimeText(u.last_seen)}>{u.online ? <Badge tone="success">Onlayn</Badge> : ago(u.last_seen)}</td>
                    <td className="px-4 py-3">{u.level ? <Badge>{u.level}</Badge> : '—'}</td>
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
      {writing && (
        <BroadcastDialog
          target={writing === 'picked' ? { ids: [...picked] } : { filter: { q: params.q ?? '', segment: params.segment ?? '', level: params.level ?? '' } }}
          onClose={() => setWriting(null)}
          onSent={() => { setWriting(null); setPicked(new Set()) }}
        />
      )}
      {creating && <UserForm onClose={() => setCreating(false)} onSaved={(u) => navigate(`/users/${u.id}`)} />}
    </>
  )
}

function Bar({ value, max }: { value: number; max: number }) {
  return (
    <span className="flex items-center justify-end gap-2.5">
      <span className="h-1.5 w-16 rounded-full bg-gray-100 dark:bg-white/5"><span className="block h-1.5 rounded-full" style={{ width: `${max ? (value / max) * 100 : 0}%`, background: 'var(--chart-1)' }} /></span>
      <span className={clsx('min-w-12 text-right', !value && 'muted')}>{value ? minutesText(value) : '—'}</span>
    </span>
  )
}
