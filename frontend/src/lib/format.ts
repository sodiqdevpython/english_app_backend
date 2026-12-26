const MONTHS = ['yan', 'fev', 'mar', 'apr', 'may', 'iyn', 'iyl', 'avg', 'sen', 'okt', 'noy', 'dek']
const pad = (n: number) => String(n).padStart(2, '0')

/** "2026-12-26" — mahalliy kun (new Date() uni UTC deb o'qib, kunni surib yuborardi). */
export function parseDay(day: string): Date {
  const [y, m, d] = day.split('-').map(Number)
  return new Date(y, m - 1, d)
}
export function isoDay(date: Date): string {
  return `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}`
}
export function dayLabel(day: string): string {
  const date = parseDay(day)
  return `${date.getDate()}-${MONTHS[date.getMonth()]}`
}
export const monthLabel = (date: Date) => MONTHS[date.getMonth()]

export function dateText(iso: string | null | undefined): string {
  if (!iso) return '—'
  const date = iso.length === 10 ? parseDay(iso) : new Date(iso)
  return `${date.getDate()}-${MONTHS[date.getMonth()]} ${date.getFullYear()}`
}
export function timeText(iso: string): string {
  const date = new Date(iso)
  return `${pad(date.getHours())}:${pad(date.getMinutes())}`
}
export const dateTimeText = (iso: string | null | undefined) => (iso ? `${dateText(iso)}, ${timeText(iso)}` : '—')

export function ago(iso: string | null | undefined): string {
  if (!iso) return 'hech qachon'
  const seconds = (Date.now() - new Date(iso).getTime()) / 1000
  if (seconds < 60) return 'hozirgina'
  if (seconds < 3600) return `${Math.floor(seconds / 60)} daqiqa oldin`
  if (seconds < 86400) return `${Math.floor(seconds / 3600)} soat oldin`
  const days = Math.floor(seconds / 86400)
  if (days < 30) return `${days} kun oldin`
  return dateText(iso)
}
/** 12 840 — minglar orasida bo'shliq */
export function num(value: number | null | undefined, digits = 0): string {
  if (value === null || value === undefined) return '—'
  const [whole, fraction] = value.toFixed(digits).split('.')
  const grouped = whole.replace(/\B(?=(\d{3})+(?!\d))/g, ' ')
  return fraction ? `${grouped}.${fraction}` : grouped
}
export function usd(value: number | null | undefined): string {
  if (value === null || value === undefined) return '—'
  if (value !== 0 && Math.abs(value) < 0.01) return `$${value.toFixed(4)}`
  return `$${num(value, 2)}`
}
export function minutesText(minutes: number): string {
  if (minutes < 60) return `${Math.round(minutes)} daq`
  const hours = Math.floor(minutes / 60)
  const rest = Math.round(minutes % 60)
  return rest ? `${num(hours)} soat ${rest} daq` : `${num(hours)} soat`
}
export function secondsText(seconds: number | null | undefined): string {
  if (seconds === null || seconds === undefined) return '—'
  if (seconds < 60) return `${Math.round(seconds)} s`
  return minutesText(seconds / 60)
}
export function clock(ms: number): string {
  const seconds = ms / 1000
  return `${Math.floor(seconds / 60)}:${(seconds % 60).toFixed(1).padStart(4, '0')}`
}
