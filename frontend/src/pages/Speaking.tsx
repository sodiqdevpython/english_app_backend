import { MessagesSquare, Mic, Star, Timer, Users } from 'lucide-react'
import { useState } from 'react'
import { Link } from 'react-router'
import { BarList } from '../charts/charts'
import { BandDistribution, Columns, HourMap, LinesCard } from '../charts/speaking'
import { minutesText, num, secondsText } from '../lib/format'
import { useTitle } from '../lib/hooks'
import { ERROR_TYPES, KIND_COLORS } from '../lib/speaking'
import { CRITERIA, type SpeakingStats } from '../lib/types'
import { Badge, Card, Empty, ErrorBox, PageHead, Segmented, Skeleton } from '../ui/kit'
import { Stat } from '../ui/Stat'
import { MistakeWords, signed } from '../ui/Trend'
import { GrowthCard, PERIODS, useSpeaking } from './Overview'

const LONG = [...PERIODS, { value: 180, label: '6 oy' }, { value: 365, label: '1 yil' }]
const FUNNEL: Record<string, string> = { signup: 'Ro‘yxatdan o‘tgan', 1: 'Bir marta gapirib ko‘rgan', 3: 'Kamida 3 ta suhbat', 10: 'Kamida 10 ta suhbat', 30: 'Kamida 30 ta suhbat' }

export default function SpeakingPage() {
  useTitle('Speaking tahlili')
  const [days, setDays] = useState(90)
  const { data, error, refetch } = useSpeaking(days)
  return (
    <>
      <PageHead title="Speaking tahlili" subtitle="Natijalar qanday o‘zgaryapti, qayerda qiynalishyapti, qachon gapirishadi" actions={<Segmented label="Davr" value={days} options={LONG} onChange={setDays} />} />
      {error && !data ? <Card><ErrorBox error={error} retry={() => void refetch()} /></Card> : data ? <Body s={data} /> : <Skeleton className="h-96" />}
    </>
  )
}

function Body({ s }: { s: SpeakingStats }) {
  const metric = (key: 'minutes' | 'learners' | 'conversations' | 'band') => ({ value: s.now[key], previous: s.previous[key] })
  const start = s.funnel[0].n
  return (
    <div className="space-y-6">
      <div className="grid grid-cols-2 gap-3 sm:gap-4 lg:grid-cols-3 xl:grid-cols-5">
        <Stat icon={Mic} label="Gapirilgan vaqt" value={minutesText(s.now.minutes)} metric={metric('minutes')} />
        <Stat icon={Users} label="Gapirgan o‘quvchilar" value={num(s.now.learners)} metric={metric('learners')} />
        <Stat icon={MessagesSquare} label="Suhbatlar" value={num(s.now.conversations)} metric={metric('conversations')} />
        <Stat icon={Star} label="O‘rtacha ball" value={s.now.band?.toFixed(1) ?? '—'} metric={metric('band')} absolute />
        <Stat icon={Timer} label="Bitta javob uzunligi" value={secondsText(s.answer_seconds)} note={`Jami ${num(s.answers)} ta javob`} />
      </div>

      <div className="grid items-start gap-6 xl:grid-cols-3">
        <LinesCard className="xl:col-span-2" height={300} title="Mezonlar bo‘yicha o‘rtacha ball" subtitle={s.days > 31 ? 'Hamma o‘quvchilar, hafta bo‘yicha' : 'Hamma o‘quvchilar, kun bo‘yicha'} data={s.criteria} series={CRITERIA} />
        <GrowthCard growth={s.growth} limit={2} />
      </div>

      <div className="grid gap-6 xl:grid-cols-3">
        <Card className="xl:col-span-2" title="Qachon gapirishadi" subtitle="Hafta kuni va soat (Toshkent vaqti)"><HourMap data={s.hours} /></Card>
        <BandDistribution data={s.bands} height={215} />
      </div>

      <div className="grid items-start gap-6 xl:grid-cols-3">
        <Card className="xl:col-span-2" title="Eng ko‘p takrorlanadigan xatolar" subtitle={`${num(s.mistakes.reports)} ta hisobot tahlil qilindi`}>
          {s.mistakes.patterns.length ? (
            <ol className="grid gap-x-8 gap-y-4 sm:grid-cols-2">
              {s.mistakes.patterns.map((m, i) => (
                <li key={`${m.kind}-${m.wrong}-${m.right}`} className="flex gap-3">
                  <span className="muted w-5 shrink-0 text-right tabular-nums">{i + 1}</span>
                  <div className="min-w-0 flex-1">
                    <p className="flex justify-between gap-3"><span className="text-base"><MistakeWords mistake={m} /></span><span className="heading shrink-0 font-medium tabular-nums">{num(m.n)} marta</span></p>
                    <p className="muted mt-0.5 text-theme-xs">{m.corrected} · {num(m.learners)} o‘quvchida</p>
                  </div>
                </li>
              ))}
            </ol>
          ) : <Empty title="Takrorlangan xato topilmadi" />}
        </Card>
        <div className="space-y-6">
          <Card title="Xato turlari">{s.mistakes.types.length ? <BarList items={s.mistakes.types.map((t) => ({ key: t.type, label: ERROR_TYPES[t.type] ?? t.type, value: t.n }))} /> : <Empty />}</Card>
          <Card title="Mashq turlari" subtitle="Gapirilgan vaqt">
            {s.kinds.length ? <BarList format={minutesText} items={s.kinds.map((k) => ({ key: k.kind, value: k.minutes, color: KIND_COLORS[k.kind], label: <>{k.label}{k.band !== null && <span className="muted ml-2 text-theme-xs">band {k.band.toFixed(1)}</span>}</> }))} /> : <Empty />}
          </Card>
        </div>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <Card title="Ko‘proq gapirgan ko‘proq o‘sadimi?" subtitle={`Haftasiga gapirgan daqiqasi bo‘yicha guruhlar: ballning o‘rtacha o‘zgarishi (${s.growth.days} kun)`}>
          {s.effect.some((e) => e.n) ? <Columns format={(v) => signed(v)} data={s.effect.filter((e) => e.n).map((e) => ({ label: e.high ? `${e.low}–${e.high} daq` : `${e.low}+ daq`, value: e.delta, hint: `${e.n} o‘quvchi, o‘rtacha ${signed(e.delta ?? 0, 2)}` }))} hint={<p className="muted mt-3 text-theme-xs">Ustun ustiga olib borsangiz, guruhda nechta o‘quvchi borligi chiqadi. Guruh kichik bo‘lsa, xulosa taxminiy.</p>} /> : <Empty title="Hali baholangan suhbat kam" />}
        </Card>
        <Card title="Kimlar odatga aylantiryapti" subtitle="Hamma vaqt: o‘quvchilar qayerda to‘xtab qoladi">
          <ul className="space-y-3">
            {s.funnel.map((f) => (
              <li key={f.key}>
                <p className="mb-1 flex justify-between gap-3"><span>{FUNNEL[f.key]}</span><span className="tabular-nums"><b className="heading font-semibold">{num(f.n)}</b> <span className="muted text-theme-xs">{start ? Math.round((f.n / start) * 100) : 0}%</span></span></p>
                <div className="h-6 rounded-md bg-gray-100 dark:bg-white/5"><div className="h-6 rounded-md" style={{ width: `${start ? Math.max((f.n / start) * 100, f.n ? 1 : 0) : 0}%`, background: 'var(--chart-1)' }} /></div>
              </li>
            ))}
          </ul>
        </Card>
      </div>

      <div className="grid items-start gap-6 lg:grid-cols-3">
        {([['Ommabop mavzular', 'Ko‘p tanlanganlari', s.topics, 'n'], ['Qiyin mavzular', 'O‘rtacha bali eng past (kamida 3 suhbat)', s.hardest, 'band']] as const).map(([title, subtitle, topics, key]) => (
          <Card key={title} title={title} subtitle={subtitle}>
            {topics.length ? <BarList format={(v) => (key === 'band' ? v.toFixed(1) : num(v))} items={topics.map((t) => ({ key: String(t.id), value: t[key] ?? 0, note: `${t.n} suhbat, ${t.learners} o‘quvchi`, label: <Link to={`/r/practice-topics/${t.id}`} className="hover:text-brand-500"><Badge>Part {t.part}</Badge> {t.title}</Link> }))} /> : <Empty />}
          </Card>
        ))}
        <Card title="IELTS qismlari" subtitle="Imtihonda qaysi qism qiyin">
          {s.parts.length ? <Columns height={260} format={(v) => v.toFixed(1)} data={s.parts.map((p) => ({ label: `Part ${p.part}`, value: p.band, hint: `${p.n} ta imtihon` }))} /> : <Empty title="Hali imtihon topshirilmagan" />}
        </Card>
      </div>
    </div>
  )
}
