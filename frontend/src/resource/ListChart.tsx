import { keepPreviousData, useQuery } from '@tanstack/react-query'
import { Link } from 'react-router'
import { BarList, DailyChart } from '../charts/charts'
import { get, type Params } from '../lib/api'
import { minutesText, num, usd } from '../lib/format'
import type { ResourceChart } from '../lib/types'
import { Card } from '../ui/kit'
import { linkTo } from './Cell'

const FORMAT = { count: (v: number) => num(v), minutes: minutesText, usd }

/** Ro'yxat ustidagi grafik: qidiruv va filtr o'zgarsa, u ham o'zgaradi. Ma'lumot bo'lmasa chiqmaydi. */
export function ListChart({ resource, params }: { resource: string; params: Params }) {
  const { data } = useQuery({
    queryKey: ['chart', resource, params],
    queryFn: ({ signal }) => get<ResourceChart>(`/resources/${resource}/chart/`, params, signal),
    placeholderData: keepPreviousData,
  })
  if (!data?.items.length) return null
  if (data.kind === 'top') {
    const half = Math.ceil(data.items.length / 2)
    const items = data.items.map((i) => ({ key: String(i.id), value: i.value, label: <Link to={linkTo(resource, i.id) ?? '#'} className="hover:text-brand-500">{i.label}</Link> }))
    const max = data.items[0].value
    return (
      <Card title={`Eng ko‘pi: ${data.label.toLowerCase()}`}>
        <div className="grid gap-x-10 gap-y-4 lg:grid-cols-2">
          <BarList items={items.slice(0, half)} max={max} />
          {items.length > half && <BarList items={items.slice(half)} max={max} />}
        </div>
      </Card>
    )
  }
  const format = FORMAT[data.unit]
  const what = { count: 'Yozuvlar soni', minutes: 'Sarflangan vaqt', usd: 'Xarajat' }[data.unit]
  return (
    <div className="grid gap-6 xl:grid-cols-3">
      <DailyChart className="xl:col-span-2" height={200} title={`Oxirgi 30 kun: ${format(data.total)}`} subtitle={`${what}, kun bo‘yicha`} data={data.days} series={[{ key: 'value', label: what, color: 'var(--chart-1)' }]} format={format} tick={data.unit === 'usd' ? (v) => `$${v < 1 ? Number(v.toFixed(3)) : num(v)}` : data.unit === 'minutes' ? (v) => `${num(v)} d` : undefined} />
      <Card title={data.label} subtitle="Oxirgi 30 kun"><BarList format={format} items={data.items.slice(0, 6).map((i) => ({ key: i.id, label: i.label || 'Ko‘rsatilmagan', value: i.value }))} /></Card>
    </div>
  )
}
