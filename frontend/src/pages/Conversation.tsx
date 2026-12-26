import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import clsx from 'clsx'
import { Loader2, Play, RefreshCw, Trash2 } from 'lucide-react'
import { useEffect, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router'
import { blob, get, write } from '../lib/api'
import { dateTimeText, num, secondsText, timeText, usd } from '../lib/format'
import { useTitle } from '../lib/hooks'
import type { ConversationDetail, Turn } from '../lib/types'
import { BackLink } from '../ui/BackLink'
import { Badge, Button, Card, Empty, ErrorBox, PageHead, Skeleton, useFeedback, type Tone } from '../ui/kit'

const TONE: Record<string, Tone> = { ready: 'success', active: 'brand', report_pending: 'warning', failed: 'error' }
const CRITERIA: Record<string, string> = { coherence: 'Bog‘lanish', lexical: 'So‘z boyligi', grammar: 'Grammatika' }
const ERRORS: Record<string, string> = { grammar: 'Grammatika', vocabulary: 'Lug‘at', word_choice: 'So‘z tanlash' }

export default function Conversation() {
  const { id } = useParams()
  const navigate = useNavigate()
  const client = useQueryClient()
  const { toast, fail, confirm } = useFeedback()
  const { data: c, error, refetch } = useQuery({
    queryKey: ['conversation', id],
    queryFn: ({ signal }) => get<ConversationDetail>(`/conversations/${id}/`, {}, signal),
    refetchInterval: (query) => (['active', 'report_pending'].includes(query.state.data?.status ?? '') ? 8000 : false),
  })
  useTitle(c ? `${c.title} — ${c.user.label}` : 'Suhbat')
  const regenerate = useMutation({
    mutationFn: () => write<{ detail: string }>('POST', '/resources/conversations/actions/', { action: 'regenerate', ids: [Number(id)] }),
    onSuccess: (r) => {
      toast(r.detail)
      return client.invalidateQueries({ queryKey: ['conversation', id] })
    },
    onError: fail,
  })
  const remove = useMutation({
    mutationFn: () => write('DELETE', `/resources/conversations/${id}/`),
    onSuccess: () => {
      toast('Suhbat o‘chirildi')
      navigate('/r/conversations', { replace: true })
      client.removeQueries({ queryKey: ['conversation', id] })
      void client.invalidateQueries()
    },
    onError: fail,
  })
  if (error && !c) return <Card><ErrorBox error={error} retry={() => void refetch()} /></Card>
  if (!c) return <Skeleton className="h-96" />
  const spoken = c.turns.filter((t) => t.role === 'user')
  const average = (values: (number | null)[]) => {
    const known = values.filter((v): v is number => !!v)
    return known.length ? `${num(known.reduce((a, b) => a + b, 0) / known.length)} ms` : '—'
  }
  return (
    <>
      <PageHead
        back={<BackLink to="/r/conversations">Suhbatlar</BackLink>}
        title={c.title}
        subtitle={<><Link to={`/users/${c.user.id}`} className="font-medium text-brand-500 hover:underline">{c.user.label}</Link> · {dateTimeText(c.started_at)}</>}
        actions={
          <>
            <Badge tone={TONE[c.status]}>{c.status_label}</Badge>
            {c.can.change && c.status !== 'active' && spoken.length > 0 && (
              <Button variant="outline" size="sm" busy={regenerate.isPending} disabled={c.status === 'report_pending'} onClick={async () => {
                if (await confirm({ title: 'Hisobot qayta yaratilsinmi?', text: 'Suhbat AI bilan qayta baholanadi, eski hisobot almashtiriladi.', action: 'Qayta yaratish' })) regenerate.mutate()
              }}>
                {!regenerate.isPending && <RefreshCw className="size-4" />} Qayta baholash
              </Button>
            )}
            {c.can.delete && (
              <Button variant="danger" size="sm" busy={remove.isPending} onClick={async () => {
                if (await confirm({ title: 'Suhbat o‘chirilsinmi?', text: 'Suhbat, ovozlar va hisobot butunlay o‘chadi.', action: 'O‘chirish', danger: true })) remove.mutate()
              }}>
                <Trash2 className="size-4" /> O‘chirish
              </Button>
            )}
          </>
        }
      />
      <div className="grid items-start gap-6 xl:grid-cols-[minmax(0,1fr)_420px]">
        <Card title="Suhbat matni" subtitle={`${c.turns.length} ta gap`}>
          {c.turns.length ? (
            <ol className="space-y-4">{c.turns.map((t, i) => <Bubble key={t.id} turn={t} newPart={t.part > 0 && t.part !== c.turns[i - 1]?.part} />)}</ol>
          ) : <Empty title="Hali gap yo‘q" />}
        </Card>
        <div className="space-y-6">
          {c.error_message && (
            <Card title="Xato"><p className="break-words text-error-700 dark:text-error-300">{c.error_message}</p></Card>
          )}
          <ReportCard c={c} />
          <Card title="Texnik ma’lumot">
            <dl className="space-y-2.5">
              {[
                ['Tur', c.kind_label], ['Gapirgan vaqti', secondsText(c.audio_seconds)], ['Tugagan', dateTimeText(c.ended_at)],
                ['AI javobi (o‘rtacha)', average(c.turns.map((t) => t.ai_ms))], ['Nutqni tanish (o‘rtacha)', average(c.turns.map((t) => t.stt_ms))],
                ['Xarajat', usd(c.cost_usd)],
              ].map(([label, value]) => (
                <div key={label} className="flex justify-between gap-4"><dt className="muted">{label}</dt><dd className="heading text-right font-medium">{value}</dd></div>
              ))}
            </dl>
          </Card>
          {c.focus_notes && <Card title="Takrorlanuvchi xatolari"><p className="whitespace-pre-line">{c.focus_notes}</p></Card>}
        </div>
      </div>
    </>
  )
}

function Bubble({ turn, newPart }: { turn: Turn; newPart: boolean }) {
  const mine = turn.role === 'user'
  return (
    <>
      {newPart && <li className="muted text-center text-theme-xs font-medium">Part {turn.part}</li>}
      <li id={`turn-${turn.order}`} className={clsx('flex scroll-mt-24 flex-col', mine ? 'items-end' : 'items-start')}>
        <div className={clsx('max-w-[85%] rounded-2xl px-4 py-2.5 leading-relaxed', mine ? 'rounded-br-sm bg-brand-500 text-white' : 'heading rounded-bl-sm bg-gray-100 dark:bg-white/5')}>
          {turn.text}
          {mine && turn.has_audio && <AudioButton id={turn.id} />}
        </div>
        <p className="muted mt-1 text-theme-xs">
          {mine ? 'O‘quvchi' : 'AI'} · {timeText(turn.at)}
          {mine && turn.audio_seconds > 0 && ` · ${secondsText(turn.audio_seconds)}`}
        </p>
        {mine && turn.verbatim && turn.verbatim !== turn.text && (
          <details className="mt-1 max-w-[85%] text-theme-xs">
            <summary className="muted">Aynan aytgani</summary>
            <p className="mt-1">{turn.verbatim}</p>
          </details>
        )}
      </li>
    </>
  )
}

function AudioButton({ id }: { id: number }) {
  const { fail } = useFeedback()
  const [src, setSrc] = useState<string | null>(null)
  const load = useMutation({ mutationFn: () => blob(`/turns/${id}/audio/`), onSuccess: (b) => setSrc(URL.createObjectURL(b)), onError: fail })
  useEffect(() => () => { if (src) URL.revokeObjectURL(src) }, [src])
  if (src) return <audio controls autoPlay src={src} className="mt-2 h-9 w-64 max-w-full" />
  return (
    <button type="button" onClick={() => load.mutate()} disabled={load.isPending} className="mt-2 flex items-center gap-1.5 rounded-full bg-white/20 px-3 py-1 text-theme-xs font-medium hover:bg-white/30">
      {load.isPending ? <Loader2 className="size-3.5 animate-spin" /> : <Play className="size-3.5" />} Ovozni tinglash
    </button>
  )
}

function ReportCard({ c }: { c: ConversationDetail }) {
  if (!c.report) return <Card title="Hisobot"><p className="muted">{c.status === 'report_pending' ? 'Tayyorlanmoqda…' : 'Hisobot yo‘q.'}</p></Card>
  const { content, overall_band, estimated_level, model } = c.report
  return (
    <Card title="Hisobot" subtitle={model}>
      <div className="flex items-center gap-4">
        <span className="heading text-5xl font-semibold">{overall_band?.toFixed(1) ?? '—'}</span>
        <span>
          <span className="heading block font-medium">IELTS band</span>
          {estimated_level && <span className="muted">Daraja: {estimated_level}</span>}
        </span>
      </div>
      {content.summary_uz && <p className="mt-4 leading-relaxed">{content.summary_uz}</p>}
      {[
        ...(content.criteria ?? []).map((k) => ({ key: k.key, label: CRITERIA[k.key] ?? k.key, band: k.band, text: k.comment_uz })),
        ...(content.parts ?? []).filter((p) => p.part > 0).map((p) => ({ key: `part-${p.part}`, label: `Part ${p.part}`, band: p.band, text: p.comment_uz })),
      ].map((row) => (
        <div key={row.key} className="mt-4">
          <div className="flex justify-between">
            <span className="heading font-medium">{row.label}</span>
            <span className="heading font-semibold tabular-nums">{Number(row.band).toFixed(1)}</span>
          </div>
          <div className="mt-1.5 h-2 rounded-full bg-brand-50 dark:bg-white/5"><div className="h-2 rounded-full bg-brand-500" style={{ width: `${(Number(row.band) / 9) * 100}%` }} /></div>
          {row.text && <p className="muted mt-1.5 text-theme-xs leading-relaxed">{row.text}</p>}
        </div>
      ))}
      {!!content.errors?.length && (
        <div className="mt-6 border-t border-gray-100 pt-5 dark:border-gray-800">
          <p className="heading mb-3 font-medium">Xatolar ({content.errors.length})</p>
          <ul className="space-y-4">
            {content.errors.map((e, i) => (
              <li key={i}>
                <a href={`#turn-${e.turn_order}`} className="inline-block"><Badge>{ERRORS[e.type] ?? e.type}</Badge></a>
                <p className="mt-1.5 text-error-700 line-through dark:text-error-300">{e.original}</p>
                <p className="font-medium text-success-700 dark:text-success-500">{e.corrected}</p>
                <p className="muted mt-0.5 text-theme-xs">{e.explanation_uz}</p>
              </li>
            ))}
          </ul>
        </div>
      )}
    </Card>
  )
}
