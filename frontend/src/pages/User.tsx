import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { Ban, Clock, Flame, Languages, Mic, Pencil, Star, Target, Trash2, Wallet } from 'lucide-react'
import { useMemo, useState } from 'react'
import { useNavigate, useParams, useSearchParams } from 'react-router'
import { BandTrend, BarList, DailyChart, Heatmap } from '../charts/charts'
import { get, write } from '../lib/api'
import { useMe } from '../lib/auth'
import { ago, dateText, dateTimeText, isoDay, minutesText, num, parseDay, usd } from '../lib/format'
import { useTitle } from '../lib/hooks'
import { MODULES, type UserDetail } from '../lib/types'
import { useResources } from '../layout/Shell'
import { ResourceTable } from '../resource/ResourceTable'
import { BackLink } from '../ui/BackLink'
import { FeedList, useFeed } from '../ui/Feed'
import { Avatar, Button, Card, Empty, ErrorBox, Segmented, Skeleton, useFeedback } from '../ui/kit'
import { Stat } from '../ui/Stat'
import { UserForm } from './UserForm'
import { UserBadges } from './Users'

const TABS = [
  { value: 'feed', label: 'Voqealar' }, { value: 'conversations', label: 'Suhbatlar' }, { value: 'enrollments', label: 'Kurslar' },
  { value: 'lesson-progress', label: 'Darslar' }, { value: 'task-attempts', label: 'Topshiriqlar' }, { value: 'user-words', label: 'So‘zlari' },
  { value: 'review-sessions', label: 'Lug‘at mashqlari' }, { value: 'shadowing-sessions', label: 'Shadowing' },
  { value: 'searches', label: 'Qidiruvlari' }, { value: 'costs', label: 'Xarajat' },
]

export default function User() {
  const { id } = useParams()
  const { data: user, error, refetch } = useQuery({
    queryKey: ['user', id],
    queryFn: ({ signal }) => get<UserDetail>(`/users/${id}/`, {}, signal),
    refetchInterval: 60_000,
  })
  useTitle(user ? user.first_name || user.username : 'Foydalanuvchi')
  return (
    <>
      <BackLink to="/users">Foydalanuvchilar</BackLink>
      {error && !user ? <Card><ErrorBox error={error} retry={() => void refetch()} /></Card> : user ? <Profile key={user.id} user={user} /> : <Skeleton className="h-96" />}
    </>
  )
}

function Profile({ user }: { user: UserDetail }) {
  const me = useMe()
  const navigate = useNavigate()
  const client = useQueryClient()
  const { toast, fail, confirm } = useFeedback()
  const [editing, setEditing] = useState(false)
  const name = user.first_name || user.username
  const { totals } = user
  // Xodim akkauntlarini faqat superadmin o'zgartiradi (server ham shuni tekshiradi)
  const allowed = me.is_superuser || !(user.is_staff || user.is_superuser)
  const block = useMutation({
    mutationFn: () => write('PATCH', `/users/${user.id}/`, { is_active: !user.is_active }),
    onSuccess: () => {
      toast(user.is_active ? 'Akkaunt bloklandi' : 'Akkaunt ochildi')
      return client.invalidateQueries()
    },
    onError: fail,
  })
  const remove = useMutation({
    mutationFn: () => write('DELETE', `/users/${user.id}/`),
    onSuccess: () => {
      toast('Foydalanuvchi o‘chirildi')
      navigate('/users', { replace: true })
      client.removeQueries({ queryKey: ['user', String(user.id)] })
      void client.invalidateQueries()
    },
    onError: fail,
  })
  const month = useMemo(() => {
    const rows = new Map(user.activity.map((a) => [a.date, a]))
    const end = parseDay(user.today)
    return Array.from({ length: 30 }, (_, i) => {
      const date = new Date(end)
      date.setDate(end.getDate() - 29 + i)
      const key = isoDay(date)
      return rows.get(key) ?? { date: key }
    })
  }, [user])
  const modules = MODULES.map((m) => ({ key: m.key, label: m.label, value: totals.modules[m.key], color: m.color }))
  return (
    <div className="space-y-6">
      <Card>
        <div className="flex flex-wrap items-center gap-5">
          <Avatar id={user.id} name={name} size="lg" online={user.online} />
          <div className="min-w-0 flex-1">
            <h1 className="heading flex flex-wrap items-center gap-2 text-xl font-semibold">
              {name} {user.last_name} <UserBadges user={user} />
            </h1>
            <p className="muted mt-1">@{user.username}{user.email && ` · ${user.email}`}</p>
            <p className="mt-1" title={dateTimeText(user.last_seen)}>
              {user.online ? <span className="font-medium text-success-700 dark:text-success-500">Hozir onlayn</span> : `Oxirgi faollik: ${ago(user.last_seen)}`}
            </p>
          </div>
          <div className="flex flex-wrap gap-2">
            {user.can.change && allowed && <Button variant="outline" size="sm" onClick={() => setEditing(true)}><Pencil className="size-4" /> Tahrirlash</Button>}
            {user.can.change && allowed && user.id !== me.id && (
              <Button variant="outline" size="sm" busy={block.isPending} onClick={async () => {
                if (!user.is_active || (await confirm({ title: 'Akkaunt bloklansinmi?', text: `${name} ilovaga kira olmaydi. Ma’lumotlari saqlanib qoladi.`, action: 'Bloklash', danger: true }))) block.mutate()
              }}>
                <Ban className="size-4" /> {user.is_active ? 'Bloklash' : 'Blokdan chiqarish'}
              </Button>
            )}
            {user.can.delete && allowed && user.id !== me.id && (
              <Button variant="danger" size="sm" busy={remove.isPending} onClick={async () => {
                if (await confirm({ title: 'Foydalanuvchi o‘chirilsinmi?', text: `${name} va uning hamma ma’lumotlari (suhbatlar, natijalar, so‘zlar) butunlay o‘chadi. Qaytarib bo‘lmaydi.`, action: 'Butunlay o‘chirish', danger: true })) remove.mutate()
              }}>
                <Trash2 className="size-4" /> O‘chirish
              </Button>
            )}
          </div>
        </div>
        <dl className="mt-6 grid gap-x-6 gap-y-4 border-t border-gray-100 pt-5 sm:grid-cols-3 xl:grid-cols-6 dark:border-gray-800">
          {[
            ['Qo‘shilgan', dateText(user.date_joined)],
            ['Telegram', user.telegram ? (user.telegram.username ? `@${user.telegram.username}` : String(user.telegram.id)) : 'ulanmagan'],
            ['Daraja', user.profile.level],
            ['Bugungi maqsad', `${user.goal.today_minutes} / ${user.goal.goal_minutes} daq`],
            ['Bugungi speaking limiti', `${num(user.speaking_limit.used_minutes, 1)} / ${user.speaking_limit.limit_minutes} daq`],
            ['Qiziqishlar', user.profile.interests.join(', ') || '—'],
          ].map(([label, value]) => (
            <div key={label}>
              <dt className="muted text-theme-xs">{label}</dt>
              <dd className="heading mt-0.5 font-medium">{value}</dd>
            </div>
          ))}
        </dl>
      </Card>

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3 2xl:grid-cols-6">
        <Stat icon={Clock} label="Jami vaqt" value={minutesText(totals.minutes)} note={`${num(totals.active_days)} kun faol`} />
        <Stat icon={Flame} label="Ketma-ket kunlar" value={`${user.streak} kun`} />
        <Stat icon={Mic} label="AI suhbatlar" value={num(totals.conversations)} />
        <Stat icon={Star} label="O‘rtacha ball" value={totals.band_avg?.toFixed(1) ?? '—'} />
        <Stat icon={Languages} label="Saqlangan so‘zlar" value={num(totals.words)} note={`${num(totals.words_reviewed)} marta takrorlagan`} />
        <Stat icon={Wallet} label="AI xarajati" value={usd(totals.cost_usd)} />
      </div>

      <Card title="Faollik xaritasi" subtitle="Har bir katak — bir kun. Rang kunlik maqsadga nisbatan to‘qlashadi.">
        <Heatmap today={user.today} days={user.activity} goal={user.goal.goal_minutes} />
      </Card>

      <div className="grid gap-6 xl:grid-cols-3">
        <DailyChart className="xl:col-span-2" title="Oxirgi 30 kun" subtitle="Bo‘limlar bo‘yicha sarflangan vaqt" data={month} series={MODULES} format={minutesText} tick={(v) => `${num(v)} d`} />
        <Card title="Nimaga vaqt sarflaydi" subtitle="Hamma vaqt bo‘yicha">
          <BarList items={modules} format={minutesText} />
          <p className="muted mt-5 flex items-center gap-2 border-t border-gray-100 pt-4 dark:border-gray-800">
            <Target className="size-4" aria-hidden />
            {totals.attempts ? `Topshiriqlar: ${totals.attempts} urinishdan ${totals.attempts_passed} tasi o‘tgan` : 'Hali topshiriq bajarmagan'}
          </p>
        </Card>
      </div>

      {totals.bands.length > 1 && (
        <Card title="Speaking natijalari" subtitle="Oxirgi suhbatlardagi IELTS band"><BandTrend bands={totals.bands} /></Card>
      )}

      <Tabs user={user} label={name} />
      {editing && <UserForm user={user} onClose={() => setEditing(false)} />}
    </div>
  )
}

function Tabs({ user, label }: { user: UserDetail; label: string }) {
  const [url, setUrl] = useSearchParams()
  const { data: resources = [] } = useResources()
  const tabs = TABS.filter((t) => t.value === 'feed' || resources.some((r) => r.key === t.value))
  const tab = tabs.find((t) => t.value === url.get('tab'))?.value ?? 'feed'
  return (
    <Card flush>
      <div className="p-4 sm:px-6">
        <Segmented label="Bo‘lim" value={tab} options={tabs} onChange={(value) => setUrl(value === 'feed' ? {} : { tab: value }, { replace: true, preventScrollReset: true })} />
      </div>
      {tab === 'feed' ? <UserFeed id={user.id} /> : <ResourceTable key={tab} resource={tab} fixed={{ user: { id: user.id, label } }} />}
    </Card>
  )
}

function UserFeed({ id }: { id: number }) {
  const me = useMe()
  const feed = useFeed({ user: id })
  if (!me.can.activity) return <Empty title="Faollikni ko‘rishga ruxsat yo‘q" />
  return <FeedList feed={feed} showUser={false} />
}
