import clsx from 'clsx'
import { ArrowDown, ArrowUp, type LucideIcon } from 'lucide-react'
import type { ReactNode } from 'react'
import type { Metric } from '../lib/types'

/** Ko'rsatkich kartasi. `goodUp=false` — o'sishi yomon bo'lgan ko'rsatkichlar (xarajat) uchun. */
export function Stat({ icon: Icon, label, value, metric, goodUp = true, absolute, note }: {
  icon: LucideIcon
  label: string
  value: ReactNode
  metric?: Metric
  goodUp?: boolean
  absolute?: boolean
  note?: ReactNode
}) {
  let delta: number | null = null
  if (metric && metric.value !== null && metric.previous !== null) {
    if (absolute) delta = metric.value - metric.previous
    else if (metric.previous > 0) delta = ((metric.value - metric.previous) / metric.previous) * 100
  }
  const flat = delta !== null && Math.abs(delta) < (absolute ? 0.05 : 0.5)
  const good = delta !== null && delta > 0 === goodUp
  return (
    <div className="card p-4 sm:p-5">
      <div className="muted flex items-center gap-2">
        <Icon className="size-4.5" aria-hidden />
        <span>{label}</span>
      </div>
      <div className="mt-2 flex flex-wrap items-end justify-between gap-x-3 gap-y-1">
        <span className="heading text-2xl font-semibold">{value}</span>
        {delta !== null && (
          <span
            title="Oldingi shuncha kunga nisbatan"
            className={clsx(
              'inline-flex items-center gap-0.5 text-theme-xs font-medium',
              flat ? 'muted' : good ? 'text-success-700 dark:text-success-500' : 'text-error-700 dark:text-error-300',
            )}
          >
            {!flat && (delta > 0 ? <ArrowUp className="size-3.5" aria-label="o‘sdi" /> : <ArrowDown className="size-3.5" aria-label="kamaydi" />)}
            {Math.abs(delta).toFixed(absolute ? 1 : 0)}
            {!absolute && '%'}
          </span>
        )}
      </div>
      {note && <div className="muted mt-1 text-theme-xs">{note}</div>}
    </div>
  )
}
