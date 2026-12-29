import { keepPreviousData, useQuery } from '@tanstack/react-query'
import clsx from 'clsx'
import {
  Clock, FileClock, FileWarning, Languages, Lightbulb, MessageSquareText, MessagesSquare, Mic, Star, TrendingUp, UserPlus, Users, Video, Wallet, type LucideIcon,
} from 'lucide-react'
import { useState, type ReactNode } from 'react'
import { Link } from 'react-router'
import { DailyChart } from '../charts/charts'
import { BeforeAfter, TrendShare, WEEKDAYS } from '../charts/speaking'
import { get } from '../lib/api'
import { useMe } from '../lib/auth'
import { ago, minutesText, num, usd } from '../lib/format'
import { useTitle, useUnread } from '../lib/hooks'
import { KIND_COLORS, MEDALS, peak } from '../lib/speaking'
import type { Growth, Leaders, Overview as Data, SpeakingStats } from '../lib/types'
import { MessageButton } from '../ui/Chat'
import { FeedList, useFeed } from '../ui/Feed'
import { Avatar, Badge, Button, buttonClass, Card, Empty, ErrorBox, PageHead, Segmented, Skeleton } from '../ui/kit'
import { DictionaryStrip } from '../ui/DictionaryProgress'
import { Stat } from '../ui/Stat'
import { Delta, MistakeWords, signed } from '../ui/Trend'

export const PERIODS = [
  { value: 7, label: '7 kun' },
  { value: 30, label: '30 kun' },
  { value: 90, label: '90 kun' },
]
const RANGES = [
  { value: 'today', label: 'Bugun', previous: 'kecha shu paytgacha' }, { value: 'yesterday', label: 'Kecha', previous: 'undan oldingi kun' },
  { value: 'week', label: '7 kun', previous: 'oldingi 7 kun' }, { value: 'month', label: '30 kun', previous: 'oldingi 30 kun' },
]

export const useSpeaking = (days: number, enabled = true) =>
  useQuery({ queryKey: ['speaking', days], queryFn: ({ signal }) => get<SpeakingStats>('/speaking/', { days }, signal), placeholderData: keepPreviousData, staleTime: 60_000, enabled })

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
  const { data: speaking } = useSpeaking(days, me.can.speaking)
  return (
    <>
      <PageHead title={`Salom, ${me.name}`} subtitle={data && (data.online ? `Hozir ilovada ${data.online} kishi bor` : 'Hozir ilovada hech kim yo‘q')} />
      <div className="space-y-6">
        {me.can.dictionary && <DictionaryStrip />}
        {me.can.speaking && (
          <div className="grid items-start gap-6 xl:grid-cols-3">
            <LeadersCard className="xl:col-span-2" />
            <div className="space-y-6">
              {speaking ? <GrowthCard growth={speaking.growth} /> : <Skeleton className="h-96" />}
              {speaking && speaking.growth.stopped.length > 0 && <StoppedCard growth={speaking.growth} />}
            </div>
          </div>
        )}
        <div className="flex flex-wrap items-center justify-between gap-3 pt-2">
          <h2 className="heading text-lg font-semibold">Davr bo‘yicha ko‘rsatkichlar</h2>
          <Segmented label="Davr" value={days} options={PERIODS} onChange={setDays} />
        </div>
        {error && !data ? <Card><ErrorBox error={error} retry={() => void refetch()} /></Card> : data ? <Body data={data} speaking={speaking} /> : <Skeleton className="h-96" />}
      </div>
    </>
  )
}

function Tile({ label, value, delta, title }: { label: string; value: string; delta: ReactNode; title: string }) {
  return (
    <div>
      <p className="muted text-theme-xs">{label}</p>
      <p className="flex flex-wrap items-baseline gap-x-2">
        <span className="heading text-2xl font-semibold">{value}</span>
        <span className="text-theme-xs" title={title}>{delta}</span>
      </p>
    </div>
  )
}

function difference(now: number | null, before: number | null, text: (v: number) => string) {
  if (now === null || before === null) return null
  const d = now - before
  if (Math.abs(d) < 0.05) return <span className="muted">o‘zgarmadi</span>
  return <span className={clsx('font-medium', d > 0 ? 'text-success-700 dark:text-success-500' : 'text-error-700 dark:text-error-300')}>{d > 0 ? '+' : '−'}{text(Math.abs(d))}</span>
}

function LeadersCard({ className }: { className?: string }) {
  const [range, setRange] = useState('today')
  const [all, setAll] = useState(false)
  const { data, error, refetch, isPlaceholderData } = useQuery({
    queryKey: ['leaders', range],
    queryFn: ({ signal }) => get<Leaders>('/speaking/leaders/', { range }, signal),
    placeholderData: keepPreviousData,
    refetchInterval: 30_000,
  })
  const { label, previous } = RANGES.find((r) => r.value === range)!
  const max = data?.learners[0]?.minutes ?? 0
  const shown = all ? data?.learners : data?.learners.slice(0, 15)
  return (
    <Card className={className} flush title={`${label} kim qancha gapirdi`} subtitle="O‘quvchining o‘zi gapirgan vaqti va olgan bali" actions={<Segmented label="Kun" value={range} options={RANGES} onChange={(v) => { setRange(v); setAll(false) }} />}>
      {error && !data ? <ErrorBox error={error} retry={() => void refetch()} /> : !data ? <div className="p-6 pt-0"><Skeleton className="h-80" /></div> : (
        <div className={clsx(isPlaceholderData && 'opacity-60')}>
          <div className="grid grid-cols-2 gap-4 px-5 pb-5 sm:grid-cols-4 sm:px-6">
            <Tile label="Gapirilgan vaqt" value={minutesText(data.now.minutes)} title={previous} delta={difference(data.now.minutes, data.previous.minutes, minutesText)} />
            <Tile label="Gapirgan o‘quvchilar" value={num(data.now.learners)} title={previous} delta={difference(data.now.learners, data.previous.learners, num)} />
            <Tile label="Suhbatlar" value={num(data.now.conversations)} title={previous} delta={difference(data.now.conversations, data.previous.conversations, num)} />
            <Tile label="O‘rtacha ball" value={data.now.band?.toFixed(1) ?? '—'} title={previous} delta={difference(data.now.band, data.previous.band, (v) => v.toFixed(1))} />
          </div>
          {!shown?.length ? <Empty title={range === 'today' ? 'Bugun hali hech kim gapirmadi' : 'Bu davrda hech kim gapirmagan'} hint="Birinchi suhbat boshlanishi bilan shu yerda chiqadi." /> : (
            <ol className="border-t border-gray-100 dark:border-gray-800">
              {shown.map((u, i) => (
                <li key={u.id} className="flex items-center gap-3 border-b border-gray-100 px-5 py-2.5 last:border-0 hover:bg-gray-50 sm:px-6 dark:border-gray-800 dark:hover:bg-white/3">
                  <span className={clsx('w-6 shrink-0 text-center tabular-nums', i < 3 ? 'text-lg' : 'muted')}>{MEDALS[i] ?? i + 1}</span>
                  <Avatar id={u.id} name={u.name} size="sm" online={u.live} />
                  <div className="min-w-0 flex-1">
                    <div className="flex items-baseline justify-between gap-3">
                      <Link to={`/users/${u.id}`} className="heading truncate font-medium hover:text-brand-500">{u.name}{u.live && <span className="ml-2 text-theme-xs font-medium text-success-700 dark:text-success-500">hozir gapiryapti</span>}</Link>
                      <span className="shrink-0 tabular-nums"><b className="heading font-semibold">{minutesText(u.minutes)}</b> <span className="muted hidden text-theme-xs sm:inline">· {u.conversations} suhbat</span></span>
                    </div>
                    <div className="mt-1.5 h-1.5 rounded-full bg-gray-100 dark:bg-white/5"><div className="h-1.5 rounded-full" style={{ width: `${max ? Math.max(2, (u.minutes / max) * 100) : 0}%`, background: 'var(--chart-1)' }} /></div>
                  </div>
                  <span className="flex w-24 shrink-0 items-center justify-end gap-2" title="Ball va o‘zining odatdagi natijasidan farqi">
                    {u.usual && <Delta change={u.usual} className="text-theme-xs" />}
                    {u.band !== null ? <Badge tone="brand">{u.band.toFixed(1)}</Badge> : <span className="muted text-theme-xs">ball yo‘q</span>}
                  </span>
                </li>
              ))}
            </ol>
          )}
          {data.learners.length > 15 && <div className="py-3 text-center"><Button variant="ghost" size="sm" onClick={() => setAll(!all)}>{all ? 'Kamroq ko‘rsatish' : `Hammasi (${data.learners.length})`}</Button></div>}
        </div>
      )}
    </Card>
  )
}

const personRow = (p: Growth['up'][number]) => ({
  key: String(p.id), change: p,
  label: <Link to={`/users/${p.id}`} className="inline-flex items-center gap-2 hover:text-brand-500"><Avatar id={p.id} name={p.name} size="sm" />{p.name}</Link>,
})

export function GrowthCard({ growth, limit = 3 }: { growth: Growth; limit?: number }) {
  const shown = [...growth.up.slice(0, limit), ...growth.down.slice(0, limit)]
  const values = shown.flatMap((p) => [p.before, p.now])
  const range = { min: Math.floor(Math.min(...values)), max: Math.ceil(Math.max(...values)) }
  return (
    <Card title="Kim o‘syapti, kim pasayapti" subtitle={`Oxirgi ${growth.days} kun: dastlabki va oxirgi suhbatlar bali`}>
      <TrendShare counts={growth.counts} />
      {([['Eng ko‘p o‘sganlar', growth.up, 'up'], ['Pasayayotganlar', growth.down, 'down']] as const).map(([title, people, segment]) => people.length > 0 && (
        <div key={segment} className="mt-5 border-t border-gray-100 pt-4 dark:border-gray-800">
          <p className="mb-3 flex justify-between"><span className="heading font-medium">{title}</span><Link to={`/users?segment=${segment}&ordering=${segment === 'up' ? '-' : ''}growth`} className="text-theme-xs font-medium text-brand-500 hover:underline">Hammasi</Link></p>
          <BeforeAfter rows={people.slice(0, limit).map(personRow)} {...range} />
        </div>
      ))}
      {!shown.length && <p className="muted mt-4">Xulosa uchun har bir o‘quvchida kamida 4 ta baholangan suhbat kerak.</p>}
    </Card>
  )
}

function StoppedCard({ growth }: { growth: Growth }) {
  return (
    <Card title="To‘xtab qolganlar" subtitle="Gapirib yurgan, lekin oxirgi 7 kunda jim" actions={<Link to="/users?segment=stopped" className="text-theme-xs font-medium text-brand-500 hover:underline">Hammasi ({growth.stopped_count})</Link>} flush>
      <ul className="pb-3">
        {growth.stopped.slice(0, 5).map((p) => (
          <li key={p.id} className="flex items-center gap-3 px-5 py-1.5 sm:px-6">
            <Avatar id={p.id} name={p.name} size="sm" />
            <Link to={`/users/${p.id}`} className="min-w-0 flex-1 hover:text-brand-500">
              <span className="heading block truncate font-medium">{p.name}</span>
              <span className="muted block text-theme-xs">oxirgi suhbat {ago(p.last_at)}{p.band !== null && ` · band ${p.band.toFixed(1)}`}</span>
            </Link>
            <MessageButton id={p.id} name={p.name} extra={[{ label: 'Qaytarish', text: 'Salom, {ism}! Bir necha kundan beri speaking qilmadingiz. Bugun 5 daqiqa gaplashib olamizmi? Natijangiz yo‘qolib ketmasin.' }]} />
          </li>
        ))}
      </ul>
    </Card>
  )
}

function Fact({ icon: Icon = Lightbulb, title, children }: { icon?: LucideIcon; title: string; children: ReactNode }) {
  return (
    <div className="card flex gap-3.5 p-5">
      <span className="flex size-10 shrink-0 items-center justify-center rounded-xl bg-brand-50 text-brand-500 dark:bg-brand-500/15 dark:text-brand-300"><Icon className="size-5" aria-hidden /></span>
      <div className="min-w-0"><p className="muted text-theme-xs">{title}</p><p className="heading mt-0.5 leading-snug">{children}</p></div>
    </div>
  )
}

function Facts({ s }: { s: SpeakingStats }) {
  const best = peak(s.hours)
  const mistake = s.mistakes.patterns[0]
  const effect = s.effect.filter((e) => e.delta !== null && e.n > 1)
  const hard = s.hardest[0]
  const low = effect[0], high = effect[effect.length - 1]
  return (
    <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
      {best && <Fact icon={Clock} title="Eng gavjum payt"><b>{WEEKDAYS[best.day - 1]}, {best.hour}:00–{best.hour + 1}:00</b>. Shu soatda {num(best.n)} ta suhbat bo‘lgan.</Fact>}
      {mistake && <Fact title="Eng ko‘p xato"><MistakeWords mistake={mistake} /> {num(mistake.n)} marta, {num(mistake.learners)} o‘quvchida.</Fact>}
      {effect.length > 1 && <Fact icon={TrendingUp} title="Ko‘proq gapirish foyda beryaptimi?">Haftasiga {high.low} daqiqadan ko‘p gapirganlar o‘zgarishi <b>{signed(high.delta!)}</b>, eng kam gapirganlarniki <b>{signed(low.delta!)}</b>.</Fact>}
      {hard && <Fact icon={Star} title="Eng qiyin mavzu"><Link to={`/r/practice-topics/${hard.id}`} className="font-semibold hover:text-brand-500">{hard.title}</Link>: o‘rtacha ball {hard.band!.toFixed(1)}, {num(hard.n)} suhbat.</Fact>}
    </div>
  )
}

function Body({ data, speaking }: { data: Data; speaking?: SpeakingStats }) {
  const { kpi, audience, attention } = data
  const me = useMe()
  const feed = useFeed({}, me.can.activity)
  const { data: unread = 0 } = useUnread()
  const minutes = kpi.speaking_minutes.value ?? 0
  const talk = data.series.map((d) => ({ date: d.date, ...d.talk }))
  const alerts = [
    { n: unread, text: 'ta javob o‘qilmagan', to: '/messages?unread=1', icon: MessageSquareText },
    { n: attention.failed_reports, text: 'ta hisobot xato bilan to‘xtagan', to: '/r/conversations?status=failed', icon: FileWarning },
    { n: attention.pending_reports, text: 'ta hisobot tayyorlanmoqda', to: '/r/conversations?status=report_pending', icon: FileClock },
    { n: attention.draft_words, text: 'ta so‘z tekshiruvni kutmoqda', to: '/r/entries?status=draft', icon: Languages },
    { n: attention.lessons_without_video, text: 'ta darsda video yo‘q', to: '/r/lessons', icon: Video },
  ].filter((a) => a.n > 0)
  return (
    <>
      <div className="grid grid-cols-2 gap-3 sm:gap-4 xl:grid-cols-4">
        <Stat icon={Mic} label="Speaking vaqti" value={minutesText(minutes)} metric={kpi.speaking_minutes} note={kpi.speakers.value ? `Har bir o‘quvchiga ${minutesText(minutes / kpi.speakers.value)}` : undefined} />
        <Stat icon={Users} label="Gapirgan o‘quvchilar" value={num(kpi.speakers.value)} metric={kpi.speakers} note={`Ilovaga kirganlar: ${num(kpi.active_users.value)}`} />
        <Stat icon={MessagesSquare} label="AI suhbatlar" value={num(kpi.conversations.value)} metric={kpi.conversations} note={kpi.conversations.value ? `Bittasi o‘rtacha ${num(minutes / kpi.conversations.value, 1)} daqiqa` : undefined} />
        <Stat icon={Star} label="O‘rtacha ball (band)" value={kpi.band.value?.toFixed(1) ?? '—'} metric={kpi.band} absolute />
        <Stat icon={UserPlus} label="Yangi foydalanuvchilar" value={num(kpi.signups.value)} metric={kpi.signups} note={`Jami ${num(kpi.users.value)} kishi`} />
        <Stat icon={Users} label="Bugun / hafta / oy" value={`${num(audience.dau)} / ${num(audience.wau)} / ${num(audience.mau)}`} note="Ilovada mashq qilganlar" />
        {kpi.cost && <Stat icon={Wallet} label="Claude xarajati" value={usd(kpi.cost.value)} metric={kpi.cost} goodUp={false} />}
        {kpi.cost && <Stat icon={Clock} label="1 daqiqa speaking narxi" value={minutes ? usd((kpi.cost.value ?? 0) / minutes) : '—'} note="Nutqni matnga aylantirish bepul" />}
      </div>

      {alerts.length > 0 && (
        <Card title="E’tibor kerak" flush>
          <ul className="flex flex-wrap">
            {alerts.map(({ n, text, to, icon: Icon }) => (
              <li key={to}><Link to={to} className="flex items-center gap-3 px-5 pb-5 hover:text-brand-500 sm:px-6"><Icon className="size-5 shrink-0 text-warning-500" aria-hidden /><span><b className="heading font-semibold">{num(n)}</b> {text}</span></Link></li>
            ))}
          </ul>
        </Card>
      )}

      {speaking && <Facts s={speaking} />}

      <DailyChart height={300} title="Kunlik speaking" subtitle="Hamma o‘quvchilar gapirgan vaqt, mashq turi bo‘yicha" data={talk} series={data.kinds.map((k) => ({ key: k.value, label: k.label, color: KIND_COLORS[k.value] ?? 'var(--chart-4)' }))} format={minutesText} tick={(v) => `${num(v)} d`} />

      <div className="grid gap-6 lg:grid-cols-3">
        <DailyChart title="Gapirgan o‘quvchilar" subtitle="Kun bo‘yicha" kind="area" height={200} data={data.series} series={[{ key: 'speakers', label: 'O‘quvchilar', color: 'var(--chart-1)' }]} />
        <DailyChart title="AI suhbatlar" subtitle="Kun bo‘yicha" height={200} data={data.series} series={[{ key: 'conversations', label: 'Suhbatlar', color: 'var(--chart-1)' }]} />
        <DailyChart title="Yangi foydalanuvchilar" subtitle="Kun bo‘yicha" height={200} data={data.series} series={[{ key: 'signups', label: 'Yangi', color: 'var(--chart-1)' }]} />
      </div>
      {me.can.speaking && <p className="text-center"><Link to="/speaking" className={buttonClass('outline')}><TrendingUp className="size-4" /> To‘liq speaking tahlili</Link></p>}

      <Card title="So‘nggi faollik" actions={<Link to="/activity" className="text-theme-sm font-medium text-brand-500 hover:underline">Hammasi</Link>} flush>
        <div className="max-h-120 overflow-y-auto scroll-thin"><FeedList feed={feed} /></div>
      </Card>
    </>
  )
}
