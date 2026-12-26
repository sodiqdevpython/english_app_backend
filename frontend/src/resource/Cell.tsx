import { Check, ImageOff, Minus, X } from 'lucide-react'
import { Link } from 'react-router'
import { clock, dateText, dateTimeText, num, secondsText, usd } from '../lib/format'
import type { Column, Ref } from '../lib/types'
import { Badge, type Tone } from '../ui/kit'

const TONE: Record<string, Tone> = {
  ready: 'success', completed: 'success', done: 'success', published: 'success', succeeded: 'success',
  in_progress: 'brand', active: 'brand', running: 'brand',
  report_pending: 'warning', pending: 'warning', queued: 'warning', draft: 'warning',
  failed: 'error', '3': 'error', '1': 'success',
}
const TONED = new Set(['status', 'action_flag'])

export function linkTo(resource: string | null | undefined, id: number): string | null {
  if (!resource) return null
  if (resource === 'users') return `/users/${id}`
  if (resource === 'conversations') return `/conversations/${id}`
  return `/r/${resource}/${id}`
}

export function Cell({ column, value }: { column: Column; value: unknown }) {
  const { name, type } = column
  if (type === 'image') {
    return value ? (
      <img src={value as string} alt="" loading="lazy" className="h-10 w-16 rounded-md bg-gray-100 object-cover dark:bg-white/5" />
    ) : (
      <span className="flex h-10 w-16 items-center justify-center rounded-md bg-gray-100 text-gray-400 dark:bg-white/5">
        <ImageOff className="size-4" aria-label="Rasm yo‘q" />
      </span>
    )
  }
  if (type === 'boolean') {
    if (value === null || value === undefined) return <Minus className="size-4 text-gray-400" aria-label="Noma’lum" />
    return value ? <Check className="size-4.5 text-success-500" aria-label="Ha" /> : <X className="size-4.5 text-gray-400" aria-label="Yo‘q" />
  }
  if (value === null || value === undefined || value === '') return <span className="text-gray-400">—</span>
  if (type === 'band') return <Badge tone="brand">{Number(value).toFixed(1)}</Badge>
  if (type === 'choice') {
    const label = column.choices?.find((c) => c.value === value)?.label ?? String(value)
    return <Badge tone={TONED.has(name) ? TONE[String(value)] : 'gray'}>{label}</Badge>
  }
  if (type === 'fk') {
    const ref = value as Ref
    const to = linkTo(column.relation, ref.id)
    return to ? (
      <Link to={to} onClick={(e) => e.stopPropagation()} className="line-clamp-2 max-w-72 hover:text-brand-500 hover:underline">
        {ref.label}
      </Link>
    ) : (
      <span className="line-clamp-2">{ref.label}</span>
    )
  }
  if (type === 'm2m') return <span>{(value as Ref[]).map((v) => v.label).join(', ') || '—'}</span>
  if (type === 'datetime') return <span className="whitespace-nowrap">{dateTimeText(value as string)}</span>
  if (type === 'date') return <span className="whitespace-nowrap">{dateText(value as string)}</span>
  if (type === 'json') {
    return <pre className="max-h-72 overflow-auto rounded-lg bg-gray-50 p-3 font-mono text-theme-xs whitespace-pre-wrap scroll-thin dark:bg-gray-900">{JSON.stringify(value, null, 2)}</pre>
  }
  if (typeof value === 'number') {
    let text: string
    if (name.endsWith('_usd')) text = usd(value)
    else if (name === 'start_ms' || name === 'end_ms') text = clock(value)
    else if (name === 'seconds' || name.endsWith('_seconds') || name.endsWith('_sec')) text = secondsText(value)
    else if (name.endsWith('_ms')) text = `${num(value)} ms`
    else if (name === 'telegram_id') text = String(value)
    else text = num(value, Number.isInteger(value) ? 0 : 2)
    return <span className="whitespace-nowrap tabular-nums">{text}</span>
  }
  return <span className="line-clamp-2 max-w-80 break-words">{String(value)}</span>
}
