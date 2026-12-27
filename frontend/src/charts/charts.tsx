import clsx from 'clsx'
import { ChartColumn, Table2 } from 'lucide-react'
import { useLayoutEffect, useRef, useState, type ReactNode } from 'react'
import {
  Area, AreaChart, Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis,
} from 'recharts'
import { dayLabel, isoDay, minutesText, monthLabel, num, parseDay } from '../lib/format'
import { Button, Card } from '../ui/kit'

export interface Series {
  key: string
  label: string
  color: string
}
type Point = { date: string }
type Format = (value: number) => string

export const axis = { fontSize: 12, fill: 'var(--chart-text)' }
const value = (point: Point, key: string) => Number((point as unknown as Record<string, unknown>)[key] ?? 0)

export function Legend({ series }: { series: readonly Series[] }) {
  return (
    <ul className="mb-3 flex flex-wrap gap-x-4 gap-y-1.5">
      {series.map((s) => (
        <li key={s.key} className="muted flex items-center gap-1.5 text-theme-xs">
          <span className="size-2.5 rounded-sm" style={{ background: s.color }} aria-hidden />
          {s.label}
        </li>
      ))}
    </ul>
  )
}

export function TipBox({ children }: { children: ReactNode }) {
  return (
    <div className="rounded-lg border border-gray-200 bg-white px-3 py-2.5 text-theme-xs shadow-theme-lg dark:border-gray-700 dark:bg-gray-800">
      {children}
    </div>
  )
}
export function TipRow({ color, label, children }: { color?: string; label: string; children: ReactNode }) {
  return (
    <p className="flex items-center gap-2 py-0.5">
      {color && <span className="size-2 rounded-sm" style={{ background: color }} />}
      <span className="muted">{label}</span>
      <span className="heading ml-auto pl-4 font-medium tabular-nums">{children}</span>
    </p>
  )
}

/** Grafik kartasi: o'ng yuqoridagi tugma o'sha ma'lumotni jadval qilib ko'rsatadi. */
export function ChartCard({ title, subtitle, head, rows, height, className, children }: {
  title: string
  subtitle?: ReactNode
  head: string[]
  rows: string[][]
  height: number
  className?: string
  children: ReactNode
}) {
  const [table, setTable] = useState(false)
  return (
    <Card
      title={title}
      subtitle={subtitle}
      className={className}
      actions={
        <Button variant="ghost" size="icon" onClick={() => setTable(!table)} aria-label={table ? 'Grafik ko‘rinishi' : 'Jadval ko‘rinishi'} title={table ? 'Grafik' : 'Jadval'}>
          {table ? <ChartColumn className="size-4.5" /> : <Table2 className="size-4.5" />}
        </Button>
      }
    >
      {!table ? children : (
        <div className="overflow-auto scroll-thin" style={{ height }}>
          <table className="w-full text-theme-xs tabular-nums">
            <thead className="sticky top-0 bg-white dark:bg-gray-dark">
              <tr className="muted text-left">
                {head.map((h, i) => <th key={h} className={clsx('py-2 font-medium', i > 0 && 'pl-3 text-right')}>{h}</th>)}
              </tr>
            </thead>
            <tbody>
              {rows.map((cells, r) => (
                <tr key={r} className="border-t border-gray-100 dark:border-gray-800">
                  {cells.map((cell, i) => <td key={i} className={i ? 'heading py-1.5 pl-3 text-right' : 'py-1.5'}>{cell}</td>)}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </Card>
  )
}

function Tip({ active, label, data, series, format }: {
  active?: boolean
  label?: string | number
  data: readonly Point[]
  series: readonly Series[]
  format: Format
}) {
  const point = data.find((p) => p.date === label)
  if (!active || !point) return null
  const total = series.reduce((sum, s) => sum + value(point, s.key), 0)
  return (
    <TipBox>
      <p className="heading mb-1.5 font-semibold">{dayLabel(point.date)}</p>
      {series.map((s) => <TipRow key={s.key} color={s.color} label={s.label}>{format(value(point, s.key))}</TipRow>)}
      {series.length > 1 && (
        <p className="mt-1 flex justify-between border-t border-gray-100 pt-1.5 dark:border-gray-700">
          <span className="muted">Jami</span>
          <span className="heading font-semibold tabular-nums">{format(total)}</span>
        </p>
      )}
    </TipBox>
  )
}

/** Kunma-kun ustunli yoki maydonli grafik. */
export function DailyChart({ title, subtitle, data, series, format = num, tick, kind = 'bar', className, height = 260 }: {
  title: string
  subtitle?: ReactNode
  data: readonly Point[]
  series: readonly Series[]
  format?: Format
  tick?: Format
  kind?: 'bar' | 'area'
  className?: string
  height?: number
}) {
  const common = { data: data as Point[], margin: { top: 6, right: 6, left: 0, bottom: 0 } }
  const parts = (
    <>
      <CartesianGrid vertical={false} stroke="var(--chart-grid)" />
      <XAxis dataKey="date" tickFormatter={dayLabel} tick={axis} tickLine={false} axisLine={false} minTickGap={28} dy={6} />
      <YAxis tick={axis} tickLine={false} axisLine={false} width={46} tickFormatter={tick ?? ((v: number) => num(v))} allowDecimals={!!tick} />
      <Tooltip
        cursor={kind === 'bar' ? { fill: 'var(--chart-grid)', opacity: 0.5 } : { stroke: 'var(--chart-text)', strokeWidth: 1 }}
        content={({ active, label }) => <Tip active={active} label={label} data={data} series={series} format={format} />}
        isAnimationActive={false}
      />
    </>
  )
  return (
    <ChartCard
      title={title}
      subtitle={subtitle}
      className={className}
      height={height}
      head={['Kun', ...series.map((s) => s.label)]}
      rows={[...data].reverse().map((p) => [dayLabel(p.date), ...series.map((s) => format(value(p, s.key)))])}
    >
      {series.length > 1 && <Legend series={series} />}
        <ResponsiveContainer width="100%" height={height}>
          {kind === 'bar' ? (
            <BarChart {...common} barCategoryGap="25%">
              {parts}
              {series.map((s, i) => (
                <Bar
                  key={s.key}
                  dataKey={s.key}
                  stackId="a"
                  fill={s.color}
                  maxBarSize={24}
                  stroke="var(--chart-surface)"
                  strokeWidth={series.length > 1 ? 1 : 0}
                  radius={i === series.length - 1 ? [4, 4, 0, 0] : 0}
                  isAnimationActive={false}
                />
              ))}
            </BarChart>
          ) : (
            <AreaChart {...common}>
              {parts}
              {series.map((s) => (
                <Area
                  key={s.key}
                  type="monotone"
                  dataKey={s.key}
                  stroke={s.color}
                  strokeWidth={2}
                  fill={s.color}
                  fillOpacity={0.1}
                  activeDot={{ r: 4, stroke: 'var(--chart-surface)', strokeWidth: 2 }}
                  isAnimationActive={false}
                />
              ))}
            </AreaChart>
          )}
        </ResponsiveContainer>
    </ChartCard>
  )
}

/** Nomlangan qiymatlar: bir rangli gorizontal ustunlar, qiymati uchida yozilgan. */
export function BarList({ items, format = num, color = 'var(--chart-1)', max: limit }: {
  items: { key: string; label: ReactNode; value: number; note?: string; color?: string }[]
  format?: Format
  color?: string
  max?: number
}) {
  const max = limit ?? Math.max(...items.map((i) => i.value), 0)
  return (
    <ul className="space-y-3.5">
      {items.map((item) => (
        <li key={item.key} title={item.note}>
          <div className="mb-1.5 flex items-baseline justify-between gap-3">
            <span className="min-w-0 truncate">{item.label}</span>
            <span className="heading shrink-0 font-medium tabular-nums">{format(item.value)}</span>
          </div>
          <div className="h-2 rounded-r-sm bg-gray-100 dark:bg-white/5">
            <div
              className="h-2 rounded-r-sm"
              style={{ width: `${max ? Math.max((item.value / max) * 100, item.value ? 1 : 0) : 0}%`, background: item.color ?? color }}
            />
          </div>
        </li>
      ))}
    </ul>
  )
}

const WEEKDAYS = ['Du', '', 'Ch', '', 'Ju', '', '']

/** Kunlik daqiqalar xaritasi (GitHub uslubida): har ustun — bir hafta. */
export function Heatmap({ today, days, goal, weeks = 52 }: {
  today: string
  days: { date: string; minutes: number }[]
  goal: number
  weeks?: number
}) {
  const [hover, setHover] = useState<string | null>(null)
  const scroller = useRef<HTMLDivElement>(null)
  // Tor ekranda oxirgi haftalar ko'rinib tursin
  useLayoutEffect(() => {
    if (scroller.current) scroller.current.scrollLeft = scroller.current.scrollWidth
  }, [])
  const minutes = new Map(days.map((d) => [d.date, d.minutes]))
  const end = parseDay(today)
  const start = new Date(end)
  start.setDate(end.getDate() - ((end.getDay() + 6) % 7) - (weeks - 1) * 7)
  const cells = Array.from({ length: weeks }, (_, w) =>
    Array.from({ length: 7 }, (_, d) => {
      const date = new Date(start)
      date.setDate(start.getDate() + w * 7 + d)
      return date
    }),
  )
  const level = (m: number) => (m <= 0 ? 0 : m < goal * 0.5 ? 1 : m < goal ? 2 : m < goal * 2 ? 3 : 4)
  return (
    <div>
      <div ref={scroller} className="overflow-x-auto pb-2 scroll-thin">
        <div className="inline-flex gap-[3px]" onMouseLeave={() => setHover(null)}>
          <div className="muted mr-1 grid grid-rows-[16px_repeat(7,13px)] gap-[3px] text-[10px] leading-[13px]">
            <span />
            {WEEKDAYS.map((d, i) => (
              <span key={i}>{d}</span>
            ))}
          </div>
          {cells.map((week, w) => (
            <div key={w} className="grid grid-rows-[16px_repeat(7,13px)] gap-[3px]">
              <span className="muted w-[13px] overflow-visible text-[10px] whitespace-nowrap">
                {week[0].getDate() <= 7 ? monthLabel(week[0]) : ''}
              </span>
              {week.map((date) => {
                const key = isoDay(date)
                if (key > today) return <span key={key} className="size-[13px]" />
                const m = minutes.get(key) ?? 0
                const text = `${dayLabel(key)}: ${m ? minutesText(m) : 'faollik yo‘q'}`
                return (
                  <span
                    key={key}
                    title={text}
                    onMouseEnter={() => setHover(text)}
                    className={clsx('size-[13px] rounded-[3px]', key === today && 'ring-1 ring-gray-400')}
                    style={{ background: `var(--heat-${level(m)})` }}
                  />
                )
              })}
            </div>
          ))}
        </div>
      </div>
      <div className="muted mt-2 flex flex-wrap items-center justify-between gap-2 text-theme-xs">
        <span>{hover ?? 'Kun ustiga olib boring'}</span>
        <span className="flex items-center gap-1">
          Kam
          {[0, 1, 2, 3, 4].map((l) => (
            <span key={l} className="size-[11px] rounded-[3px]" style={{ background: `var(--heat-${l})` }} />
          ))}
          Ko‘p
        </span>
      </div>
    </div>
  )
}
