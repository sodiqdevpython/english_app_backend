import { keepPreviousData, useQuery } from '@tanstack/react-query'
import clsx from 'clsx'
import { BookA, CalendarDays, MessagesSquare, Mic, Timer, Trophy, Type, type LucideIcon } from 'lucide-react'
import { useState, type ReactNode } from 'react'
import { Link } from 'react-router'
import { BarList, DailyChart } from '../charts/charts'
import { BandHistory, BeforeAfter, DayHours, LinesCard } from '../charts/speaking'
import { get } from '../lib/api'
import { ago, dateText, dayLabel, isoDay, minutesText, num, secondsText } from '../lib/format'
import { ERROR_TYPES, extremes, KIND_COLORS } from '../lib/speaking'
import { CRITERIA, type Change, type Id, type UserSpeaking } from '../lib/types'
import { Badge, Card, Empty, ErrorBox, Segmented, Skeleton } from '../ui/kit'
import { Stat } from '../ui/Stat'
import { Delta, MistakeWords, TREND } from '../ui/Trend'

const PERIODS = [
  { value: 30, label: '1 oy' }, { value: 90, label: '3 oy' }, { value: 180, label: '6 oy' }, { value: 365, label: '1 yil' }, { value: 0, label: 'Hammasi' },
]
const PERIOD_TEXT: Record<number, string> = { 30: 'Oxirgi 1 oyda', 90: 'Oxirgi 3 oyda', 180: 'Oxirgi 6 oyda', 365: 'Oxirgi 1 yilda', 0: 'Boshlaganidan beri' }

export default function SpeakingReport({ id }: { id: Id }) {
  const [days, setDays] = useState(90)
  const { data, error, refetch, isPlaceholderData } = useQuery({
    queryKey: ['user', String(id), 'speaking', days],
    queryFn: ({ signal }) => get<UserSpeaking>(`/users/${id}/speaking/`, { days }, signal),
    placeholderData: keepPreviousData,
  })
  if (error && !data) return <Card><ErrorBox error={error} retry={() => void refetch()} /></Card>
  if (!data) return <Skeleton className="h-96" />
  if (!data.total_conversations) return <Card><Empty title="Hali speaking qilmagan" hint="Birinchi suhbatidan keyin o‘sish va statistika shu yerda chiqadi." /></Card>
  return (
    <div className={clsx('space-y-6', isPlaceholderData && 'opacity-60')}>
      <div className="flex flex-wrap items-center justify-between gap-3">
        <p className="muted">Birinchi suhbat {dateText(data.first_at)}, oxirgisi {ago(data.last_at)}. Jami {num(data.total_conversations)} ta.</p>
        <Segmented label="Davr" value={days} options={PERIODS} onChange={setDays} />
      </div>
      {data.now.conversations ? <Body r={data} /> : <Card><Empty title="Bu davrda gapirmagan" hint="Kattaroq davrni tanlang." /></Card>}
    </div>
  )
}

const day = (iso: string) => dayLabel(isoDay(new Date(iso)))

function Verdict({ r }: { r: UserSpeaking }) {
  const g = r.growth
  if (!g) {
    return (
      <div>
        <p className="muted">Hozirgi ball</p>
        <p className="heading text-5xl font-semibold">{r.current_band?.toFixed(1) ?? '—'}</p>
        <p className="mt-3 leading-relaxed">O‘sishni aniqlash uchun shu davrda kamida 4 ta baholangan suhbat kerak. Hozircha {r.conversations.filter((c) => c.band !== null).length} ta.</p>
      </div>
    )
  }
  const sides = extremes(g)
  const { trend } = g.band
  return (
    <div>
      <p className="muted">{PERIOD_TEXT[r.days]}</p>
      <p className="mt-1 flex flex-wrap items-baseline gap-x-3">
        <span className="muted text-3xl font-medium">{g.band.before.toFixed(1)}</span>
        <span className="muted text-2xl">→</span>
        <span className="heading text-5xl font-semibold">{g.band.now.toFixed(1)}</span>
      </p>
      <p className="mt-2 flex flex-wrap items-center gap-2 text-base"><Delta change={g.band} /> <b className={clsx('font-semibold', TREND[trend].text)}>{TREND[trend].label}</b></p>
      <p className="muted mt-1 text-theme-xs">{day(g.before[0])} – {day(g.before[1])} va {day(g.now[0])} – {day(g.now[1])}, {g.size} tadan suhbat o‘rtachasi</p>
      <ul className="mt-4 space-y-1.5 border-t border-gray-100 pt-4 leading-relaxed dark:border-gray-800">
        {sides && <li>Kuchli tomoni <b className="heading font-semibold">{sides.strong.label.toLowerCase()}</b> ({sides.strong.now.toFixed(1)}), zaifi <b className="heading font-semibold">{sides.weak.label.toLowerCase()}</b> ({sides.weak.now.toFixed(1)}).</li>}
        {r.standing.band !== null && <li>Bali o‘quvchilarning <b className="heading font-semibold">{r.standing.band} foizidan</b> yuqori.</li>}
        {r.standing.minutes !== null && <li>O‘quvchilarning <b className="heading font-semibold">{r.standing.minutes} foizidan</b> ko‘p gapiradi.</li>}
        {r.focus.kinds[0] && <li>Asosan <b className="heading font-semibold">{r.focus.kinds[0].label}</b> bilan shug‘ullanadi.</li>}
      </ul>
    </div>
  )
}

/** Kichik grafik ustidagi "hozir / avval" yozuvi. */
function Now({ change, digits = 0 }: { change?: Change | null; digits?: number }) {
  if (!change) return null
  return (
    <p className="mb-3 flex items-baseline gap-2" title="Davr boshi va oxiridagi suhbatlar solishtirildi">
      <span className="heading text-2xl font-semibold">{change.now.toFixed(digits)}</span>
      <Delta change={change} digits={digits} className="text-theme-xs" />
      <span className="muted text-theme-xs">avval {change.before.toFixed(digits)}</span>
    </p>
  )
}

function Record({ icon: Icon, label, to, children }: { icon: LucideIcon; label: string; to?: string; children: ReactNode }) {
  const body = (
    <>
      <Icon className="size-5 shrink-0 text-gray-400" aria-hidden />
      <span className="min-w-0"><span className="muted block text-theme-xs">{label}</span><span className="heading block font-medium">{children}</span></span>
    </>
  )
  const style = 'flex items-start gap-3 rounded-lg px-2 py-2'
  return to ? <Link to={to} className={clsx(style, 'hover:bg-gray-50 dark:hover:bg-white/3')}>{body}</Link> : <div className={style}>{body}</div>
}

function Body({ r }: { r: UserSpeaking }) {
  const { growth: g, now, previous, focus, mistakes, vocabulary, best, longest } = r
  const metric = (key: keyof typeof now) => (previous ? { value: now[key], previous: previous[key] } : undefined)
  const criteria = CRITERIA.flatMap((c) => (g?.[c.key] ? [{ key: c.key, label: c.label, change: g[c.key]! }] : []))
  const talk = r.series.map((w) => ({ date: w.date, minutes: w.minutes }))
  const graded = r.conversations.filter((c) => c.band !== null)
  return (
    <>
      <div className="grid gap-6 xl:grid-cols-3">
        <Card><Verdict r={r} /></Card>
        <Card className="xl:col-span-2" title="Ball qanday o‘zgardi" subtitle="Nuqtani bossangiz, o‘sha suhbat ochiladi">
          {graded.length > 1 ? <BandHistory report={r} height={250} /> : <Empty title="Chizish uchun baholangan suhbat kam" />}
        </Card>
      </div>

      <div className="grid grid-cols-2 gap-3 sm:gap-4 lg:grid-cols-3 2xl:grid-cols-6">
        <Stat icon={Mic} label="Gapirgan vaqti" value={minutesText(now.minutes)} metric={metric('minutes')} />
        <Stat icon={MessagesSquare} label="Suhbatlar" value={num(now.conversations)} metric={metric('conversations')} />
        <Stat icon={CalendarDays} label="Gapirgan kunlari" value={num(now.days)} metric={metric('days')} />
        <Stat icon={Timer} label="Suhbat uzunligi" value={secondsText((now.minutes * 60) / now.conversations)} note="O‘rtacha" />
        <Stat icon={Type} label="Aytgan so‘zlari" value={num(now.words)} metric={metric('words')} />
        <Stat icon={BookA} label="Yangi so‘zlar" value={num(now.new_words)} note="Shu davrda birinchi marta ishlatgan" />
      </div>

      <div className="grid gap-6 xl:grid-cols-3">
        {criteria.length > 0 && <Card title="Mezonlar: avval va hozir" subtitle="Kulrang nuqta avvalgi, ranglisi hozirgi ball"><BeforeAfter rows={criteria} /></Card>}
        <DailyChart className={criteria.length ? 'xl:col-span-2' : 'xl:col-span-3'} title="Har hafta qancha gapirgan" subtitle="Hafta boshidagi sana bo‘yicha" height={200} data={talk} series={[{ key: 'minutes', label: 'Speaking', color: 'var(--chart-1)' }]} format={minutesText} tick={(v) => `${num(v)} d`} />
      </div>
      <div className="grid gap-6 lg:grid-cols-2 2xl:grid-cols-4">
        <LinesCard title="Gapirish tezligi" subtitle="Daqiqada so‘z" height={170} note={<Now change={g?.pace} />} data={r.series} series={[{ key: 'pace', label: 'So‘z/daqiqa', color: 'var(--chart-1)' }]} format={(v) => num(v)} />
        <LinesCard title="Javob uzunligi" subtitle="Bitta javobdagi so‘zlar" height={170} note={<Now change={g?.answer_words} />} data={r.series} series={[{ key: 'answer_words', label: 'So‘z', color: 'var(--chart-1)' }]} />
        <LinesCard title="Xatolar" subtitle="100 so‘zga, kamaysa yaxshi" height={170} zero note={<Now change={g?.error_rate} digits={1} />} data={r.series} series={[{ key: 'error_rate', label: 'Xato', color: 'var(--chart-1)' }]} />
        <LinesCard title="So‘z boyligi" subtitle="Ishlatgan har xil so‘zlari, jamlanib boradi" height={170} note={<p className="heading mb-3 text-2xl font-semibold">{num(vocabulary.total)}</p>} data={r.series} series={[{ key: 'vocabulary', label: 'Har xil so‘zlar', color: 'var(--chart-1)' }]} format={(v) => num(v)} />
      </div>

      <div className="grid items-start gap-6 lg:grid-cols-3">
        <Card title="Nimaga urg‘u beryapti" subtitle="Mashq turi va IELTS qismi bo‘yicha vaqt">
          {focus.kinds.length > 0 && <BarList format={minutesText} items={focus.kinds.map((k) => ({ key: k.kind, value: k.minutes, note: `${k.n} suhbat`, color: KIND_COLORS[k.kind], label: <>{k.label}{k.band !== null && <span className="muted ml-2 text-theme-xs">band {k.band.toFixed(1)}</span>}</> }))} />}
          {focus.parts.length > 0 && <div className="mt-6 border-t border-gray-100 pt-5 dark:border-gray-800"><BarList format={minutesText} items={focus.parts.map((p) => ({ key: String(p.part), label: `Part ${p.part}`, value: p.minutes }))} /></div>}
        </Card>
        <Card title="Sevimli mavzulari" subtitle={`${num(focus.topics_count)} xil mavzuda gaplashgan`}>
          {focus.topics.length ? <BarList items={focus.topics.map((t) => ({ key: t.title, value: t.n, note: t.band !== null ? `band ${t.band.toFixed(1)}` : undefined, label: t.title }))} /> : <Empty title="Mavzu tanlamagan" />}
        </Card>
        <div className="space-y-6">
          <Card title="Qaysi soatda gapiradi"><DayHours data={focus.hours} /></Card>
          <Card title="Rekordlari">
            {best && <Record icon={Trophy} label="Eng yaxshi natija" to={`/conversations/${best.conversation}`}>Band {best.band.toFixed(1)}: {best.title}, {day(best.at)}</Record>}
            {longest && <Record icon={Timer} label="Eng uzun javob" to={`/conversations/${longest.conversation}`}>{secondsText(longest.seconds)}, {day(longest.at)}</Record>}
            <Record icon={BookA} label="Kuchli iboralar">{num(vocabulary.strong_count)} ta ishlatgan</Record>
            {vocabulary.strong.length > 0 && <p className="mt-2 flex flex-wrap gap-1.5 px-2">{vocabulary.strong.slice(0, 8).map((w) => <Badge key={w}>{w}</Badge>)}</p>}
          </Card>
        </div>
      </div>

      <div className="grid items-start gap-6 lg:grid-cols-3">
        <Card className="lg:col-span-2" title="Takrorlanayotgan xatolar" subtitle="Avval: davrning birinchi yarmi, hozir: ikkinchi yarmi">
          {mistakes.repeating.length ? (
            <ul className="grid gap-x-8 gap-y-4 sm:grid-cols-2">
              {mistakes.repeating.map((m) => (
                <li key={`${m.kind}-${m.wrong}-${m.right}`}>
                  <p className="flex justify-between gap-3"><span className="text-base"><MistakeWords mistake={m} /></span><span className="shrink-0 tabular-nums" title="Avval → hozir"><span className="muted">{m.before} →</span> <b className="heading font-semibold">{m.now}</b></span></p>
                  <p className="muted mt-0.5 text-theme-xs">{m.explanation || m.corrected}</p>
                </li>
              ))}
            </ul>
          ) : <Empty title="Takrorlangan xato yo‘q" />}
        </Card>
        <div className="space-y-6">
          <Card title="Qutulgan xatolari" subtitle="Avval bor edi, endi uchramayapti">
            {mistakes.fixed.length ? <ul className="space-y-2.5">{mistakes.fixed.map((m) => <li key={`${m.kind}-${m.wrong}-${m.right}`} className="flex justify-between gap-3"><span><MistakeWords mistake={m} /></span><span className="muted shrink-0 text-theme-xs">avval {m.before} marta</span></li>)}</ul> : <p className="muted">Hozircha aniqlanmadi.</p>}
          </Card>
          {mistakes.types.length > 0 && <Card title="Xato turlari"><BarList items={mistakes.types.map((t) => ({ key: t.type, label: ERROR_TYPES[t.type] ?? t.type, value: t.n }))} /></Card>}
        </div>
      </div>
    </>
  )
}
