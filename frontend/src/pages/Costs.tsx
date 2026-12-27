import { keepPreviousData, useQuery } from '@tanstack/react-query'
import { CircleAlert, Clock, MessagesSquare, Phone, Timer, Users, Wallet, Zap } from 'lucide-react'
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

const PURPOSE: Record<string, string> = { chat: 'Suhbatdagi javoblar', report: 'Hisobot va baholash' }
const purpose = (key: string) => PURPOSE[key] ?? (key || 'Boshqa')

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
        subtitle="Pul faqat Claude’ga ketadi. Nutqni matnga telefonning o‘zi bepul aylantiradi."
        actions={
          <>
            <Link to="/r/costs" className="mr-2 font-medium text-brand-500 hover:underline">Batafsil jurnal</Link>
            <Segmented label="Davr" value={days} options={PERIODS} onChange={setDays} />
          </>
        }
      />
      {error && !data ? <Card><ErrorBox error={error} retry={() => void refetch()} /></Card> : !data ? <Skeleton className="h-96" /> : (
        <div className="space-y-6">
          {data.speech_api && (
            <Card>
              <p className="flex gap-3"><CircleAlert className="size-5 shrink-0 text-warning-500" aria-hidden /><span><b className="heading font-semibold">Pullik nutq xizmati hali ishlatilyapti:</b> oxirgi 7 kunda {num(data.speech_api.calls)} marta, {usd(data.speech_api.usd)}. Ilovaning eski versiyasi ovozni serverga yuborayotgan bo‘lishi mumkin. Bu pul pastdagi hisobga kirmagan.</span></p>
            </Card>
          )}
          <div className="grid grid-cols-2 gap-3 sm:gap-4 xl:grid-cols-4">
            <Stat icon={Wallet} label="Jami" value={usd(data.total)} metric={{ value: data.total, previous: data.previous }} goodUp={false} note={`O‘rtacha kuniga ${usd(data.total / data.days)}`} />
            <Stat icon={Clock} label="1 daqiqa speaking" value={usd(data.per_minute)} note="O‘quvchi gapirgan har bir daqiqa" />
            <Stat icon={MessagesSquare} label="Bitta suhbat" value={usd(data.per_conversation)} note="Javoblar va hisobot bilan" />
            <Stat icon={Users} label="Bitta o‘quvchi" value={usd(data.per_learner)} note={`${num(data.days)} kunda, gapirganlar bo‘yicha`} />
            <Stat icon={Phone} label="So‘rovlar" value={num(data.calls)} note={`${num(data.failed)} tasi xato bilan tugagan`} />
            <Stat icon={Timer} label="Suhbatda javob tezligi" value={data.chat_ms ? `${num(data.chat_ms)} ms` : '—'} note="O‘rtacha kutish vaqti" />
            <Stat icon={Zap} label="Keshdan o‘qilgan" value={data.tokens.cached_percent === null ? '—' : `${num(data.tokens.cached_percent)}%`} note="Keshdagi matn ancha arzon" />
            <Stat icon={Zap} label="Tokenlar" value={num(data.tokens.input + data.tokens.output)} note={`${num(data.tokens.output)} tasi javob matni`} />
          </div>
          <DailyChart title="Kunlik xarajat" subtitle="Claude" data={data.series} series={[{ key: 'usd', label: 'Claude', color: 'var(--chart-1)' }]} format={usd} tick={(v) => `$${v < 1 ? Number(v.toFixed(3)) : num(v)}`} />
          <div className="grid items-start gap-6 lg:grid-cols-3">
            <Card title="Nima uchun">
              {data.purposes.length ? <BarList format={usd} items={data.purposes.map((p) => ({ key: p.key, label: purpose(p.key), value: p.usd, note: `${num(p.calls)} so‘rov` }))} /> : <Empty />}
            </Card>
            <Card title="Qaysi model">
              {data.models.length ? <BarList format={usd} items={data.models.map((m) => ({ key: m.key, label: m.key || 'Noma’lum', value: m.usd, note: `${num(m.calls)} so‘rov` }))} /> : <Empty />}
            </Card>
            <Card title="Kimga ko‘p ketgan">
              {data.users.length ? <BarList format={usd} items={data.users.map((u) => ({ key: String(u.id), label: <Link to={`/users/${u.id}`} className="hover:text-brand-500">{u.name}</Link>, value: u.usd, note: `${num(u.calls)} so‘rov` }))} /> : <Empty />}
            </Card>
          </div>
        </div>
      )}
    </>
  )
}
