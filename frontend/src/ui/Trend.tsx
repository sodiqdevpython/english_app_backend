import clsx from 'clsx'
import { ArrowDown, ArrowUp, Equal } from 'lucide-react'
import type { Change, Mistake, Trend } from '../lib/types'

export const TREND: Record<Trend, { label: string; text: string; fill: string }> = {
  up: { label: 'O‘smoqda', text: 'text-success-700 dark:text-success-500', fill: 'var(--color-success-500)' },
  flat: { label: 'Barqaror', text: 'muted', fill: 'var(--chart-past)' },
  down: { label: 'Pasaymoqda', text: 'text-error-700 dark:text-error-300', fill: 'var(--color-error-500)' },
}
export const signed = (value: number, digits = 1) => `${value > 0 ? '+' : value < 0 ? '−' : ''}${Math.abs(value).toFixed(digits)}`

/** Belgi yo'nalishni (o'sdi/kamaydi), rang esa yaxshi-yomonligini bildiradi. */
export function Delta({ change, digits = 1, unit = '', className }: { change: Change; digits?: number; unit?: string; className?: string }) {
  const Icon = change.trend === 'flat' ? Equal : change.delta > 0 ? ArrowUp : ArrowDown
  return (
    <span className={clsx('inline-flex items-center gap-0.5 font-medium whitespace-nowrap tabular-nums', TREND[change.trend].text, className)} title={`${change.before.toFixed(digits)} → ${change.now.toFixed(digits)}`}>
      <Icon className="size-3.5" aria-hidden />
      {signed(change.delta, digits)}{unit}
    </span>
  )
}

/** "go → went", "+ the" (tushib qolgan), "− to" (ortiqcha) */
export function MistakeWords({ mistake: m }: { mistake: Mistake }) {
  const wrong = <span className="text-error-700 line-through dark:text-error-300">{m.wrong}</span>
  const right = <span className="font-semibold text-success-700 dark:text-success-500">{m.right}</span>
  if (m.kind === 'missing') return <>{right} <span className="muted text-theme-xs">tushib qoladi</span></>
  if (m.kind === 'extra') return <>{wrong} <span className="muted text-theme-xs">ortiqcha</span></>
  return <>{wrong} <span className="muted">→</span> {right}</>
}
