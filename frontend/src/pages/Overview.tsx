import { keepPreviousData, useQuery } from '@tanstack/react-query'
import {
  AlertTriangle, BookOpen, Clapperboard, Clock, FileClock, FileWarning, Languages, Mic, PlayCircle, Star, UserPlus, Users, Video, Wallet,
} from 'lucide-react'
import { useState } from 'react'
import { Link } from 'react-router'
import { BarList, DailyChart } from '../charts/charts'
import { get } from '../lib/api'
import { useMe } from '../lib/auth'
import { ago, minutesText, num, usd } from '../lib/format'
import { useTitle } from '../lib/hooks'
import { MODULES, type Overview as Data } from '../lib/types'
import { FeedList, useFeed } from '../ui/Feed'
import { Avatar, Badge, Card, Empty, ErrorBox, PageHead, Segmented, Skeleton } from '../ui/kit'
import { Stat } from '../ui/Stat'

export const PERIODS = [
  { value: 7, label: '7 kun' },
  { value: 30, label: '30 kun' },
  { value: 90, label: '90 kun' },
]

export default function Overview() {
  useTitle('Bosh sahifa')
  const me = useMe()
  const [days, setDays] = useState(30)
  const { data, error, refetch } = useQuery({
    queryKey: ['overview', days],
    queryFn: ({ signal }) => get<Data>('/overview/', { days }, signal),
    placeholderData: keepPreviousData,
    refetchInterval: 60_000,
  })
  return (
    <>
      <PageHead
        title={`Salom, ${me.name}`}
        subtitle={data && (data.online ? `Hozir ilovada ${data.online} kishi bor` : 'Hozir ilovada hech kim yo‘q')}
        actions={<Segmented label="Davr" value={days} options={PERIODS} onChange={setDays} />}
      />
      {error && !data ? <Card><ErrorBox error={error} retry={() => void refetch()} /></Card> : data ? <Body data={data} /> : <Loading />}
    </>
  )
}

function Loading() {
  return (
    <div className="space-y-6">
      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">{Array.from({ length: 8 }, (_, i) => <Skeleton key={i} className="h-28" />)}</div>
      <Skeleton className="h-80" />
    </div>
  )
}

function Body({ data }: { data: Data }) {
  const { kpi, audience, attention, content } = data
  const feed = useFeed({}, true)
  const stickiness = audience.mau ? Math.round((audience.dau / audience.mau) * 100) : 0
  const alerts = [
    { n: attention.failed_reports, text: 'ta hisobot xato bilan to‘xtagan', to: '/r/conversations?status=failed', icon: FileWarning },
    { n: attention.pending_reports, text: 'ta hisobot tayyorlanmoqda', to: '/r/conversations?status=report_pending', icon: FileClock },
    { n: attention.draft_words, text: 'ta so‘z tekshiruvni kutmoqda', to: '/r/entries?status=draft', icon: Languages },
    { n: attention.lessons_without_video, text: 'ta darsda video yo‘q', to: '/r/lessons', icon: Video },
  ].filter((a) => a.n > 0)
  return (
    <div className="space-y-6">
      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <Stat icon={Users} label="Jami foydalanuvchilar" value={num(kpi.users.value)} note={`${num(kpi.signups.value)} tasi shu davrda qo‘shildi`} />
        <Stat icon={UserPlus} label="Yangi foydalanuvchilar" value={num(kpi.signups.value)} metric={kpi.signups} />
        <Stat icon={PlayCircle} label="Faol foydalanuvchilar" value={num(kpi.active_users.value)} metric={kpi.active_users} />
        <Stat icon={Clock} label="Mashq vaqti" value={minutesText(kpi.minutes.value ?? 0)} metric={kpi.minutes} />
        <Stat icon={Mic} label="AI suhbatlar" value={num(kpi.conversations.value)} metric={kpi.conversations} />
        <Stat icon={Star} label="O‘rtacha ball (band)" value={kpi.band.value?.toFixed(1) ?? '—'} metric={kpi.band} absolute />
        {kpi.cost && <Stat icon={Wallet} label="AI xarajati" value={usd(kpi.cost.value)} metric={kpi.cost} goodUp={false} />}
        <Stat icon={Users} label="Bugun / hafta / oy" value={`${num(audience.dau)} / ${num(audience.wau)} / ${num(audience.mau)}`} note={`Oylik faollarning ${stickiness}% bugun kirdi`} />
      </div>

      {alerts.length > 0 && (
        <Card title="E’tibor kerak" flush>
          <ul className="grid gap-px overflow-hidden rounded-b-2xl sm:grid-cols-2 xl:grid-cols-4">
            {alerts.map(({ n, text, to, icon: Icon }) => (
              <li key={to}>
                <Link to={to} className="flex items-center gap-3 px-5 pb-5 hover:text-brand-500 sm:px-6">
                  <Icon className="size-5 shrink-0 text-warning-500" aria-hidden />
                  <span><b className="heading font-semibold">{num(n)}</b> {text}</span>
                </Link>
              </li>
            ))}
          </ul>
        </Card>
      )}

      <div className="grid gap-6 xl:grid-cols-3">
        <DailyChart className="xl:col-span-2" height={390} title="Mashq vaqti" subtitle="Har kuni hamma foydalanuvchilar sarflagan vaqt" data={data.series} series={MODULES} format={minutesText} tick={(v) => `${num(v)} d`} />
        <Card title="Eng faol o‘quvchilar" subtitle={`So‘nggi ${data.days} kun`}>
          {data.top_users.length ? (
            <BarList format={minutesText} items={data.top_users.map((u) => ({
              key: String(u.id), value: u.minutes, note: `${u.active_days} kun faol`,
              label: <Link to={`/users/${u.id}`} className="inline-flex items-center gap-2 hover:text-brand-500"><Avatar id={u.id} name={u.name} size="sm" />{u.name}</Link>,
            }))} />
          ) : <Empty title="Bu davrda faollik yo‘q" />}
        </Card>
      </div>

      <div className="grid gap-6 lg:grid-cols-2 xl:grid-cols-3">
        <DailyChart title="Faol foydalanuvchilar" subtitle="Kun bo‘yicha" kind="area" height={210} data={data.series} series={[{ key: 'active', label: 'Faol', color: 'var(--chart-1)' }]} />
        <DailyChart title="Yangi foydalanuvchilar" subtitle="Kun bo‘yicha" height={210} data={data.series} series={[{ key: 'signups', label: 'Yangi', color: 'var(--chart-1)' }]} />
        <DailyChart title="AI suhbatlar" subtitle="Kun bo‘yicha" height={210} data={data.series} series={[{ key: 'conversations', label: 'Suhbatlar', color: 'var(--chart-1)' }]} />
      </div>

      <div className="grid items-start gap-6 xl:grid-cols-3">
        <Card className="xl:col-span-2" title="So‘nggi faollik" actions={<Link to="/activity" className="text-theme-sm font-medium text-brand-500 hover:underline">Hammasi</Link>} flush>
          <div className="max-h-160 overflow-y-auto scroll-thin"><FeedList feed={feed} /></div>
        </Card>
        <div className="space-y-6">
          <Card title="Darajalar" subtitle="Hamma foydalanuvchilar">
            <BarList items={data.levels.map((l) => ({ key: l.level, label: l.level, value: l.n }))} />
          </Card>
          <Card title="Kontent">
            <dl className="grid grid-cols-2 gap-4">
              {[
                { icon: BookOpen, label: 'Kurslar', n: content.courses, to: '/r/courses' },
                { icon: PlayCircle, label: 'Darslar', n: content.lessons, to: '/r/lessons' },
                { icon: Languages, label: 'So‘zlar', n: content.words, to: '/r/entries' },
                { icon: Clapperboard, label: 'Videolar', n: content.videos, to: '/r/videos' },
              ].map(({ icon: Icon, label, n, to }) => (
                <Link key={to} to={to} className="flex items-center gap-3 hover:text-brand-500">
                  <Icon className="muted size-5" aria-hidden />
                  <span>
                    <dt className="muted text-theme-xs">{label}</dt>
                    <dd className="heading font-semibold">{num(n)}</dd>
                  </span>
                </Link>
              ))}
            </dl>
          </Card>
          <Card title="Servislar">
            {data.services.length ? (
              <ul className="space-y-3">
                {data.services.map((s) => (
                  <li key={s.name} className="flex items-center justify-between gap-3">
                    <span>
                      <span className="heading block font-medium">{SERVICE[s.name] ?? s.name}</span>
                      <span className="muted text-theme-xs">{s.is_up ? `tekshirildi: ${ago(s.last_check)}` : `o‘chgan: ${ago(s.down_since)}`}</span>
                    </span>
                    <Badge tone={s.is_up ? 'success' : 'error'}>{!s.is_up && <AlertTriangle className="size-3" aria-hidden />}{s.is_up ? 'Ishlayapti' : 'O‘chiq'}</Badge>
                  </li>
                ))}
              </ul>
            ) : <p className="muted">Hali tekshirilmagan.</p>}
          </Card>
        </div>
      </div>
    </div>
  )
}
const SERVICE: Record<string, string> = { laptop: 'Noutbuk STT', groq: 'Groq STT', anthropic: 'Claude AI' }
