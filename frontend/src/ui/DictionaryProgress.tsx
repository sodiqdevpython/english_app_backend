import { useQuery } from '@tanstack/react-query'
import { BookOpenCheck, Images, Layers, Timer } from 'lucide-react'
import { Link } from 'react-router'
import { get } from '../lib/api'
import { num } from '../lib/format'
import type { DictionaryProgress as Data } from '../lib/types'
import { Card, ErrorBox, Skeleton } from './kit'

const useProgress = () =>
  useQuery({
    queryKey: ['dictionary-progress'],
    queryFn: ({ signal }) => get<Data>('/dictionary/progress/', {}, signal),
    refetchInterval: (query) => (query.state.data?.complete ? 60_000 : 5000),
  })

const share = (added: number, target: number) => (target ? (added / target) * 100 : 0)

function Bar({ added, target, label, thick }: { added: number; target: number; label: string; thick?: boolean }) {
  const height = thick ? 'h-3' : 'h-2'
  return (
    <div className={`${height} overflow-hidden rounded-full bg-gray-100 dark:bg-white/5`} role="progressbar" aria-label={label} aria-valuemin={0} aria-valuemax={target} aria-valuenow={added}>
      <div className={`${height} rounded-full transition-[width] duration-700`} style={{ width: `${share(added, target)}%`, background: 'var(--chart-1)' }} />
    </div>
  )
}

/** Lug'at sahifasi tepasidagi jonli hisoblagich: nechta so'z qo'shildi, qaysi chastota guruhida, oxirgilari qaysilar. */
export function DictionaryProgress({ onBand }: { onBand: (band: number) => void }) {
  const { data, error, refetch } = useProgress()
  if (error && !data) return <Card><ErrorBox error={error} retry={() => void refetch()} /></Card>
  if (!data) return <Skeleton className="h-72" />
  const facts = [
    { icon: Timer, label: 'Oxirgi 1 soatda', value: data.last_hour },
    { icon: Layers, label: 'Ma’nolar', value: data.senses },
    { icon: Images, label: 'Rasmlar', value: data.images },
    { icon: BookOpenCheck, label: 'Lug‘atda jami so‘z', value: data.total },
  ]
  return (
    <Card title="3000 ta eng ko‘p ishlatiladigan so‘z" subtitle={data.complete ? 'Hammasi lug‘atga qo‘shilgan' : 'So‘zlar o‘zi qo‘shilib boradi, sahifa har 5 soniyada yangilanadi'}>
      <div className="grid gap-x-10 gap-y-8 xl:grid-cols-5">
        <div className="xl:col-span-2">
          <p className="flex items-baseline gap-2">
            <span className="heading text-4xl font-semibold" aria-live="polite">{num(data.added)}</span>
            <span className="muted">/ {num(data.target)} so‘z</span>
            <span className="heading ml-auto font-medium">{Math.floor(share(data.added, data.target))}%</span>
          </p>
          <div className="mt-3"><Bar thick label="Jami qo‘shilgan so‘zlar" added={data.added} target={data.target} /></div>
          <dl className="mt-6 grid grid-cols-2 gap-4">
            {facts.map(({ icon: Icon, label, value }) => (
              <div key={label}>
                <dt className="muted flex items-center gap-1.5 text-theme-xs"><Icon className="size-4" aria-hidden />{label}</dt>
                <dd className="heading text-xl font-semibold">{num(value)}</dd>
              </div>
            ))}
          </dl>
        </div>
        <div className="xl:col-span-3">
          <h3 className="heading mb-3 font-medium">Chastota guruhlari</h3>
          <ul className="space-y-2.5">
            {data.bands.map((b) => (
              <li key={b.band}>
                <button type="button" onClick={() => onBand(b.band)} title="Shu guruhdagi so‘zlarni ko‘rsatish" className="group grid w-full grid-cols-[minmax(0,1fr)_auto] items-center gap-x-3 gap-y-1.5 text-left sm:grid-cols-[13rem_minmax(0,1fr)_6rem]">
                  <span className="truncate group-hover:text-brand-500">{b.label}</span>
                  <span className="order-3 col-span-2 sm:order-none sm:col-span-1"><Bar label={b.label} added={b.added} target={b.target} /></span>
                  <span className="muted text-right tabular-nums"><b className="heading font-medium">{num(b.added)}</b> / {num(b.target)}</span>
                </button>
              </li>
            ))}
          </ul>
        </div>
      </div>
      {data.latest.length > 0 && (
        <div className="mt-8">
          <h3 className="heading mb-3 font-medium">Oxirgi qo‘shilganlar</h3>
          <ul className="grid grid-cols-2 gap-3 sm:grid-cols-4 2xl:grid-cols-8">
            {data.latest.map((w) => (
              <li key={w.id}>
                <Link to={`/r/entries/${w.id}`} className="block overflow-hidden rounded-xl border border-gray-200 hover:border-brand-300 dark:border-gray-800">
                  {w.image ? <img src={w.image} alt="" loading="lazy" className="aspect-4/3 w-full object-cover" /> : <div className="aspect-4/3 bg-gray-100 dark:bg-white/5" />}
                  <div className="px-3 py-2">
                    <p className="heading truncate font-medium">{w.word}</p>
                    <p className="muted truncate text-theme-xs">{w.meaning}</p>
                  </div>
                </Link>
              </li>
            ))}
          </ul>
        </div>
      )}
    </Card>
  )
}

/** Bosh sahifadagi qisqa ko'rinishi: hammasi qo'shib bo'lingach o'zi yo'qoladi. */
export function DictionaryStrip() {
  const { data } = useProgress()
  if (!data || data.complete) return null
  return (
    <Link to="/r/entries" className="card flex flex-wrap items-center gap-x-5 gap-y-2 px-5 py-4 hover:border-brand-300 sm:px-6">
      <span className="heading font-medium">Lug‘atga 3000 so‘z qo‘shilyapti</span>
      <span className="min-w-40 flex-1"><Bar label="Lug‘atga qo‘shilgan so‘zlar" added={data.added} target={data.target} /></span>
      <span className="muted tabular-nums"><b className="heading font-semibold">{num(data.added)}</b> / {num(data.target)}</span>
    </Link>
  )
}
