import { keepPreviousData, useQuery } from '@tanstack/react-query'
import { Mic, Phone, Timer, Wallet } from 'lucide-react'
import { useState } from 'react'
import { Link } from 'react-router'
import { BarList, DailyChart } from '../charts/charts'
import { get } from '../lib/api'
import { num, usd } from '../lib/format'
import { useTitle } from '../lib/hooks'
import type { Costs } from '../lib/types'
import { Card, Empty, ErrorBox, PageHead, Segmented, Skeleton } from '../ui/kit'
import { Stat } from '../ui/Stat'
import { PERIODS } from './Overview'

const PURPOSE: Record<string, string> = { chat: 'Suhbat', report: 'Hisobot', verbatim: 'Hisobot uchun transkript' }
const SERIES = [
  { key: 'llm', label: 'AI (Claude)', color: 'var(--chart-1)' },
  { key: 'stt', label: 'Nutqni tanish', color: 'var(--chart-2)' },
]

export default function CostsPage() {
  useTitle('Xarajatlar')
  const [days, setDays] = useState(30)
  const { data, error, refetch } = useQuery({
    queryKey: ['costs', days],
    queryFn: ({ signal }) => get<Costs>('/costs/', { days }, signal),
    placeholderData: keepPreviousData,
  })
  return (
    <>
      <PageHead
        title="Xarajatlar"
        subtitle="AI va nutqni tanish xizmatlariga sarflangan pul"
        actions={
          <>
            <Link to="/r/costs" className="mr-2 font-medium text-brand-500 hover:underline">Batafsil jurnal</Link>
            <Segmented label="Davr" value={days} options={PERIODS} onChange={setDays} />
          </>
        }
      />
      {error && !data ? <Card><ErrorBox error={error} retry={() => void refetch()} /></Card> : !data ? <Skeleton className="h-96" /> : (
        <div className="space-y-6">
          <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
            <Stat icon={Wallet} label="Jami" value={usd(data.total)} metric={{ value: data.total, previous: data.previous }} goodUp={false} note={`O‘rtacha kuniga ${usd(data.total / data.days)}`} />
            <Stat icon={Phone} label="So‘rovlar" value={num(data.calls)} note={`${num(data.failed)} tasi xato bilan tugagan`} />
            <Stat icon={Timer} label="AI javob vaqti" value={data.llm_ms ? `${num(data.llm_ms)} ms` : '—'} note={`Nutqni tanish: ${data.stt_ms ? `${num(data.stt_ms)} ms` : '—'}`} />
            <Stat icon={Mic} label="Tanilgan audio" value={`${num(data.audio_minutes)} daq`} />
          </div>
          <DailyChart title="Kunlik xarajat" data={data.series} series={SERIES} format={usd} tick={(v) => `$${v < 1 ? Number(v.toFixed(3)) : num(v)}`} />
          <div className="grid items-start gap-6 lg:grid-cols-3">
            <Card title="Nima uchun">
              {data.purposes.length ? <BarList format={usd} items={data.purposes.map((p) => ({ key: p.purpose + p.kind, label: `${PURPOSE[p.purpose] ?? (p.purpose || 'Boshqa')} · ${p.kind === 'llm' ? 'AI' : 'STT'}`, value: p.usd, note: `${p.calls} so‘rov` }))} /> : <Empty />}
            </Card>
            <Card title="Qaysi model">
              {data.models.length ? <BarList format={usd} items={data.models.map((m) => ({ key: m.provider + m.model, label: m.model || m.provider, value: m.usd, note: `${m.calls} so‘rov` }))} /> : <Empty />}
            </Card>
            <Card title="Kim ko‘p sarflagan">
              {data.users.length ? <BarList format={usd} items={data.users.map((u) => ({ key: String(u.id), label: <Link to={`/users/${u.id}`} className="hover:text-brand-500">{u.name}</Link>, value: u.usd, note: `${u.calls} so‘rov` }))} /> : <Empty />}
            </Card>
          </div>
        </div>
      )}
    </>
  )
}
