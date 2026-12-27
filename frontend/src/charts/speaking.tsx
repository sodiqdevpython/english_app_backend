import clsx from 'clsx'
import { useId, useState, type ReactNode } from 'react'
import { useNavigate } from 'react-router'
import {
  Bar, BarChart, CartesianGrid, ComposedChart, LabelList, Line, LineChart, ReferenceArea, ResponsiveContainer, Scatter, Tooltip, XAxis, YAxis,
} from 'recharts'
import { dateText, dayLabel, isoDay, minutesText, num } from '../lib/format'
import type { Change, SpeakingStats, Trend, UserSpeaking } from '../lib/types'
import { Delta, TREND } from '../ui/Trend'
import { axis, ChartCard, Legend, TipBox, TipRow, type Series } from './charts'

const GROUP = 5 // server ham "hozirgi daraja"ni shuncha suhbat o'rtachasidan oladi
const mean = (values: number[]) => values.reduce((a, b) => a + b, 0) / values.length

/** Qatordagi kichik chiziq: oxirgi ballar. */
export function Sparkline({ values, trend = 'flat' }: { values: number[]; trend?: Trend }) {
  if (values.length < 2) return <span className="inline-block w-20" />
  const low = Math.min(...values), high = Math.max(...values)
  const x = (i: number) => 3 + (i / (values.length - 1)) * 74
  const y = (v: number) => (high === low ? 12 : 21 - ((v - low) / (high - low)) * 18)
  const last = values.length - 1
  return (
    <svg width="80" height="24" role="img" aria-label={`Ballar: ${values.join(', ')}`} className="inline-block shrink-0">
      <polyline points={values.map((v, i) => `${x(i)},${y(v)}`).join(' ')} fill="none" stroke="var(--chart-past)" strokeWidth="1.5" strokeLinejoin="round" strokeLinecap="round" />
      <circle cx={x(last)} cy={y(values[last])} r="3" fill={TREND[trend].fill} />
    </svg>
  )
}

/** Band tarixi: har bir suhbat nuqta, ustidan 5 suhbatlik o'rtacha chiziq; solishtirilgan davrlar soya bilan. */
export function BandHistory({ report, height = 280 }: { report: UserSpeaking; height?: number }) {
  const navigate = useNavigate()
  const graded = report.conversations.filter((c) => c.band !== null)
  const data = graded.map((c, i) => ({
    id: c.id, t: new Date(c.at).getTime(), band: c.band!, title: c.title,
    average: Number(mean(graded.slice(Math.max(0, i - GROUP + 1), i + 1).map((g) => g.band!)).toFixed(2)),
  }))
  const values = data.map((d) => d.band)
  const low = Math.max(1, Math.floor(Math.min(...values) - 0.5)), high = Math.min(9, Math.ceil(Math.max(...values) + 0.5))
  const ticks = Array.from({ length: high - low + 1 }, (_, i) => low + i)
  const zone = (range: [string, string]) => range.map((at) => new Date(at).getTime()) as [number, number]
  const g = report.growth
  return (
    <>
      <ul className="muted mb-3 flex flex-wrap gap-x-4 gap-y-1.5 text-theme-xs">
        <li className="flex items-center gap-1.5"><span className="size-2 rounded-full" style={{ background: 'var(--chart-past)' }} aria-hidden /> Har bir suhbat</li>
        <li className="flex items-center gap-1.5"><span className="h-0.5 w-4" style={{ background: 'var(--chart-1)' }} aria-hidden /> O‘rtacha yo‘nalish (oxirgi {GROUP} suhbat)</li>
        {g && <li className="flex items-center gap-1.5"><span className="size-3 rounded-sm bg-gray-200 dark:bg-white/15" aria-hidden /> Solishtirilgan suhbatlar</li>}
      </ul>
      <ResponsiveContainer width="100%" height={height}>
        <ComposedChart data={data} margin={{ top: 18, right: 14, left: 0, bottom: 0 }}>
          <CartesianGrid vertical={false} stroke="var(--chart-grid)" />
          {g && ([['Avval', g.before], ['Hozir', g.now]] as const).map(([label, range]) => {
            const [x1, x2] = zone(range)
            return <ReferenceArea key={label} x1={x1} x2={x2} y1={low} y2={high} fill="var(--chart-past)" fillOpacity={0.13} label={{ value: label, position: 'insideTop', fontSize: 11, fill: 'var(--chart-text)' }} />
          })}
          <XAxis dataKey="t" type="number" domain={['dataMin', 'dataMax']} tickFormatter={(t: number) => dayLabel(isoDay(new Date(t)))} tick={axis} tickLine={false} axisLine={false} minTickGap={40} dy={6} />
          <YAxis domain={[low, high]} ticks={ticks} tick={axis} tickLine={false} axisLine={false} width={24} />
          <Tooltip
            isAnimationActive={false}
            cursor={{ stroke: 'var(--chart-text)', strokeWidth: 1 }}
            content={({ active, payload }) => {
              const point = payload?.[0]?.payload as (typeof data)[number] | undefined
              return active && point ? (
                <TipBox>
                  <p className="heading mb-1 font-semibold">{point.title}</p>
                  <TipRow label={dateText(isoDay(new Date(point.t)))}>{point.band.toFixed(1)}</TipRow>
                  <TipRow label="O‘rtacha yo‘nalish">{point.average.toFixed(1)}</TipRow>
                </TipBox>
              ) : null
            }}
          />
          <Scatter dataKey="band" fill="var(--chart-past)" fillOpacity={0.75} isAnimationActive={false} className="cursor-pointer" onClick={(point) => { const id = (point as { payload?: { id: number } }).payload?.id; if (id) navigate(`/conversations/${id}`) }} />
          <Line type="monotone" dataKey="average" stroke="var(--chart-1)" strokeWidth={2.5} dot={false} activeDot={{ r: 4, stroke: 'var(--chart-surface)', strokeWidth: 2 }} isAnimationActive={false} />
        </ComposedChart>
      </ResponsiveContainer>
    </>
  )
}

/** Avval → hozir: bitta shkalada ikki nuqta (kulrang — avval, rangli — hozir). */
export function BeforeAfter({ rows, min, max }: { rows: { key: string; label: ReactNode; change: Change }[]; min?: number; max?: number }) {
  const values = rows.flatMap((r) => [r.change.before, r.change.now])
  const low = min ?? Math.max(1, Math.floor(Math.min(...values) - 0.25)), high = max ?? Math.min(9, Math.ceil(Math.max(...values) + 0.25))
  const at = (v: number) => ((v - low) / (high - low)) * 100
  return (
    <ul className="space-y-4">
      {rows.map(({ key, label, change }) => (
        <li key={key}>
          <div className="mb-1.5 flex items-center justify-between gap-3">
            <span className="min-w-0 truncate">{label}</span>
            <span className="flex shrink-0 items-center gap-2 tabular-nums">
              <span><span className="muted">{change.before.toFixed(1)}</span> <span className="muted">→</span> <b className="heading font-semibold">{change.now.toFixed(1)}</b></span>
              <Delta change={change} className="w-12 justify-end text-theme-xs" />
            </span>
          </div>
          <div className="relative mx-1.5 h-3">
            <span className="absolute inset-x-0 top-1/2 h-px bg-gray-200 dark:bg-gray-700" />
            <span className="absolute top-1/2 h-1 -translate-y-1/2 opacity-40" style={{ left: `${at(Math.min(change.before, change.now))}%`, width: `${Math.abs(at(change.now) - at(change.before))}%`, background: TREND[change.trend].fill }} />
            <Dot at={at(change.before)} color="var(--chart-past)" />
            <Dot at={at(change.now)} color={TREND[change.trend === 'flat' ? 'flat' : change.trend].fill} big />
          </div>
        </li>
      ))}
    </ul>
  )
}
const Dot = ({ at, color, big }: { at: number; color: string; big?: boolean }) => (
  <span className={clsx('absolute top-1/2 -translate-x-1/2 -translate-y-1/2 rounded-full ring-2 ring-white dark:ring-gray-dark', big ? 'size-3' : 'size-2.5')} style={{ left: `${at}%`, background: color }} />
)

/** Bir yoki bir nechta chiziq; ma'lumot yo'q kun yoki haftalar ustidan chiziq ulanib ketadi. */
export function LinesCard({ title, subtitle, data, series, format = (v) => num(v, 1), height = 240, className, zero, note }: {
  title: string
  subtitle?: ReactNode
  data: readonly { date: string }[]
  series: readonly Series[]
  format?: (value: number) => string
  height?: number
  className?: string
  zero?: boolean
  note?: ReactNode
}) {
  const read = (point: object, key: string) => (point as Record<string, number | null>)[key]
  const known = data.filter((p) => series.some((s) => typeof read(p, s.key) === 'number'))
  return (
    <ChartCard title={title} subtitle={subtitle} className={className} height={height} head={['Sana', ...series.map((s) => s.label)]} rows={[...known].reverse().map((p) => [dayLabel(p.date), ...series.map((s) => { const v = read(p, s.key); return typeof v === 'number' ? format(v) : '—' })])}>
      {note}
      {series.length > 1 && <Legend series={series} />}
      {known.length < 2 ? <p className="muted flex items-center justify-center text-center" style={{ height }}>Chizish uchun ma’lumot hali kam</p> : (
        <ResponsiveContainer width="100%" height={height}>
          <LineChart data={data as { date: string }[]} margin={{ top: 8, right: 12, left: 0, bottom: 0 }}>
            <CartesianGrid vertical={false} stroke="var(--chart-grid)" />
            <XAxis dataKey="date" tickFormatter={dayLabel} tick={axis} tickLine={false} axisLine={false} minTickGap={36} dy={6} />
            <YAxis domain={zero ? [0, 'auto'] : ['auto', 'auto']} tick={axis} tickLine={false} axisLine={false} width={38} tickFormatter={(v: number) => num(v, Number.isInteger(v) ? 0 : 1)} />
            <Tooltip
              isAnimationActive={false}
              cursor={{ stroke: 'var(--chart-text)', strokeWidth: 1 }}
              content={({ active, payload }) => {
                const point = payload?.[0]?.payload as { date: string } | undefined
                return active && point ? (
                  <TipBox>
                    <p className="heading mb-1 font-semibold">{dayLabel(point.date)}</p>
                    {series.map((s) => { const v = read(point, s.key); return typeof v === 'number' && <TipRow key={s.key} color={s.color} label={s.label}>{format(v)}</TipRow> })}
                  </TipBox>
                ) : null
              }}
            />
            {series.map((s) => (
              <Line key={s.key} type="monotone" dataKey={s.key} stroke={s.color} strokeWidth={2} connectNulls dot={known.length <= 14 ? { r: 3, fill: s.color, strokeWidth: 0 } : false} activeDot={{ r: 4, stroke: 'var(--chart-surface)', strokeWidth: 2 }} isAnimationActive={false} />
            ))}
          </LineChart>
        </ResponsiveContainer>
      )}
    </ChartCard>
  )
}

/** Ballar taqsimoti: shu davr va oldingi davr (ulush bo'yicha, chunki suhbatlar soni har xil). */
export function BandDistribution({ data, height = 240 }: { data: SpeakingStats['bands']; height?: number }) {
  const total = { now: data.reduce((s, b) => s + b.now, 0), previous: data.reduce((s, b) => s + b.previous, 0) }
  const share = (n: number, of: number) => (of ? (n / of) * 100 : 0)
  const used = data.map((b, i) => (b.now || b.previous ? i : -1)).filter((i) => i >= 0)
  const shown = data.slice(used[0], used[used.length - 1] + 1).map((b) => ({ band: b.band.toFixed(1), n: b, now: share(b.now, total.now), previous: share(b.previous, total.previous) }))
  const series = [{ key: 'previous', label: 'Oldingi davr', color: 'var(--chart-past)' }, { key: 'now', label: 'Shu davr', color: 'var(--chart-1)' }] as const
  const percent = (v: number) => `${num(v, v && v < 10 ? 1 : 0)}%`
  return (
    <ChartCard title="Ballar taqsimoti" subtitle="Suhbatlarning necha foizi qaysi ballni olgan" height={height} head={['Ball', 'Oldingi davr', 'Shu davr']} rows={shown.map((b) => [b.band, percent(b.previous), percent(b.now)])}>
      <Legend series={series} />
      {!used.length ? <p className="muted flex items-center justify-center" style={{ height }}>Baholangan suhbat yo‘q</p> : (
        <ResponsiveContainer width="100%" height={height}>
          <BarChart data={shown} margin={{ top: 6, right: 6, left: 0, bottom: 0 }} barGap={2} barCategoryGap="22%">
            <CartesianGrid vertical={false} stroke="var(--chart-grid)" />
            <XAxis dataKey="band" tick={axis} tickLine={false} axisLine={false} dy={6} interval={0} />
            <YAxis tick={axis} tickLine={false} axisLine={false} width={40} tickFormatter={(v: number) => `${v}%`} />
            <Tooltip isAnimationActive={false} cursor={{ fill: 'var(--chart-grid)', opacity: 0.5 }} content={({ active, payload }) => {
              const point = payload?.[0]?.payload as (typeof shown)[number] | undefined
              return active && point ? (
                <TipBox>
                  <p className="heading mb-1 font-semibold">Band {point.band}</p>
                  {series.map((s) => <TipRow key={s.key} color={s.color} label={s.label}>{percent(point[s.key])} · {num(point.n[s.key])} ta</TipRow>)}
                </TipBox>
              ) : null
            }} />
            {series.map((s) => <Bar key={s.key} dataKey={s.key} fill={s.color} maxBarSize={18} radius={[4, 4, 0, 0]} isAnimationActive={false} />)}
          </BarChart>
        </ResponsiveContainer>
      )}
    </ChartCard>
  )
}

export const WEEKDAYS = ['Dushanba', 'Seshanba', 'Chorshanba', 'Payshanba', 'Juma', 'Shanba', 'Yakshanba']

/** Hafta kuni × soat: qachon ko'proq gapirishadi. */
export function HourMap({ data }: { data: SpeakingStats['hours'] }) {
  const [hover, setHover] = useState<string | null>(null)
  const cells = new Map(data.map((h) => [`${h.day}-${h.hour}`, h]))
  const max = Math.max(...data.map((h) => h.minutes), 0)
  const level = (m: number) => (m <= 0 ? 0 : Math.min(4, Math.ceil((m / max) * 4)))
  return (
    <div onMouseLeave={() => setHover(null)}>
      <div className="overflow-x-auto pb-1 scroll-thin">
        <div className="grid min-w-136 grid-cols-[2.25rem_repeat(24,minmax(0,1fr))] gap-[3px]">
          {WEEKDAYS.map((name, d) => (
            <div key={name} className="contents">
              <span className="muted self-center text-[11px]">{name.slice(0, 2)}</span>
              {Array.from({ length: 24 }, (_, h) => {
                const cell = cells.get(`${d + 1}-${h}`)
                const text = `${name}, ${h}:00–${h + 1}:00 — ${cell ? `${minutesText(cell.minutes)}, ${cell.n} suhbat` : 'suhbat yo‘q'}`
                return <span key={h} title={text} onMouseEnter={() => setHover(text)} className="h-6 rounded-[4px]" style={{ background: `var(--heat-${level(cell?.minutes ?? 0)})` }} />
              })}
            </div>
          ))}
          <span />
          {Array.from({ length: 24 }, (_, h) => <span key={h} className="muted text-center text-[10px]">{h % 3 === 0 ? h : ''}</span>)}
        </div>
      </div>
      <div className="muted mt-3 flex flex-wrap items-center justify-between gap-2 text-theme-xs">
        <span>{hover ?? 'Katak ustiga olib boring'}</span>
        <span className="flex items-center gap-1">Kam{[0, 1, 2, 3, 4].map((l) => <span key={l} className="size-[11px] rounded-[3px]" style={{ background: `var(--heat-${l})` }} />)}Ko‘p</span>
      </div>
    </div>
  )
}

/** O'quvchilarning nechtasi o'smoqda / barqaror / pasaymoqda. */
export function TrendShare({ counts }: { counts: Record<Trend, number> }) {
  const total = counts.up + counts.flat + counts.down
  const order = ['up', 'flat', 'down'] as const
  return (
    <div>
      <div className="flex h-3 gap-0.5 overflow-hidden rounded-full" role="img" aria-label={order.map((t) => `${TREND[t].label}: ${counts[t]}`).join(', ')}>
        {total ? order.map((t) => counts[t] > 0 && <span key={t} title={`${TREND[t].label}: ${counts[t]} kishi`} style={{ width: `${(counts[t] / total) * 100}%`, background: TREND[t].fill }} />) : <span className="w-full bg-gray-100 dark:bg-white/5" />}
      </div>
      <dl className="mt-3 grid grid-cols-3 gap-2">
        {order.map((t) => (
          <div key={t}>
            <dt className="muted flex items-center gap-1.5 text-theme-xs"><span className="size-2 shrink-0 rounded-full" style={{ background: TREND[t].fill }} aria-hidden />{TREND[t].label}</dt>
            <dd className="heading text-xl font-semibold">{counts[t]}</dd>
          </div>
        ))}
      </dl>
    </div>
  )
}

/** Toifalar bo'yicha ustunlar, qiymati ustida (kategoriya kam bo'lganda). */
export function Columns({ data, format, height = 220, hint }: { data: { label: string; value: number | null; hint: string }[]; format: (v: number) => string; height?: number; hint?: ReactNode }) {
  const id = useId()
  return (
    <>
      <ResponsiveContainer width="100%" height={height}>
        <BarChart data={data} margin={{ top: 22, right: 6, left: 6, bottom: 0 }}>
          <CartesianGrid vertical={false} stroke="var(--chart-grid)" />
          <XAxis dataKey="label" tick={axis} tickLine={false} axisLine={false} dy={6} interval={0} />
          <YAxis hide domain={[(low: number) => Math.min(0, low), 'auto']} />
          <Tooltip isAnimationActive={false} cursor={{ fill: 'var(--chart-grid)', opacity: 0.5 }} content={({ active, payload }) => {
            const point = payload?.[0]?.payload as (typeof data)[number] | undefined
            return active && point ? <TipBox><p className="heading font-semibold">{point.label}</p><p className="muted">{point.hint}</p></TipBox> : null
          }} />
          <Bar dataKey="value" fill="var(--chart-1)" maxBarSize={36} radius={[4, 4, 0, 0]} isAnimationActive={false}>
            <LabelList key={id} dataKey="value" position="top" formatter={(v) => (typeof v === 'number' ? format(v) : '')} style={{ fontSize: 12, fontWeight: 600, fill: 'var(--chart-text)' }} />
          </Bar>
        </BarChart>
      </ResponsiveContainer>
      {hint}
    </>
  )
}

/** Sutka soatlari bo'yicha kichik ustunlar. */
export function DayHours({ data }: { data: { hour: number; minutes: number }[] }) {
  const max = Math.max(...data.map((h) => h.minutes), 0)
  return (
    <div>
      <div className="flex h-16 items-end gap-0.5">
        {data.map((h) => <span key={h.hour} title={`${h.hour}:00 — ${minutesText(h.minutes)}`} className="flex h-full flex-1 items-end"><span className="w-full rounded-t-[3px]" style={{ height: `${max && h.minutes ? Math.max(6, (h.minutes / max) * 100) : 3}%`, background: h.minutes ? 'var(--chart-1)' : 'var(--chart-grid)' }} /></span>)}
      </div>
      <div className="muted mt-1 flex justify-between text-[10px]"><span>0:00</span><span>6:00</span><span>12:00</span><span>18:00</span><span>24:00</span></div>
    </div>
  )
}
