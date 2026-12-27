import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import clsx from 'clsx'
import { CircleAlert, Clock3, MessageSquareText, Send } from 'lucide-react'
import { Fragment, useEffect, useRef, useState, type ReactNode } from 'react'
import { get, write } from '../lib/api'
import { useMe } from '../lib/auth'
import { dateText, num, timeText } from '../lib/format'
import type { Conversation, Id, Message } from '../lib/types'
import { Button, Empty, ErrorBox, Modal, Skeleton, useFeedback } from './kit'

const LIMIT = 4000
const TEMPLATES = [
  { label: 'Eslatma', text: 'Salom, {ism}! Bugun 5 daqiqa speaking qilib olamizmi? Muntazam mashq eng yaxshi natija beradi.' },
  { label: 'Maqtov', text: 'Barakalla, {ism}! Speaking natijalaringiz yaxshi ketyapti. Shu zaylda davom eting.' },
  { label: 'IELTS mock', text: '{ism}, ilovada IELTS Speaking imtihonini topshirib ko‘ring: hozirgi darajangiz aniq ko‘rinadi.' },
  { label: 'Yordam', text: 'Salom, {ism}! Ilovada biror narsa qiyin bo‘lyaptimi? Shu yerga yozing, yordam beramiz.' },
]

/** Matn maydoni, tayyor matnlar va kanal tanlovi: bitta va ommaviy xabar uchun umumiy. */
export function Composer({ onSend, busy, extra = [], tall, action = 'Yuborish', disabled }: {
  onSend: (text: string) => Promise<unknown>
  busy: boolean
  extra?: { label: string; text: string }[]
  tall?: boolean
  action?: string
  disabled?: boolean
}) {
  const [text, setText] = useState('')
  const area = useRef<HTMLTextAreaElement>(null)
  const ready = !!text.trim() && !busy && !disabled
  const send = async () => {
    if (!ready) return
    try {
      await onSend(text.trim())
      setText('')
    } catch {
      // xato oynada ko'rsatilgan, matn yo'qolmaydi
    }
  }
  return (
    <div>
      <div className="mb-2.5 flex flex-wrap items-center gap-1.5">
        {[...extra, ...TEMPLATES].map((t) => (
          <button key={t.label} type="button" onClick={() => { setText(t.text); area.current?.focus() }} className="rounded-full border border-gray-200 px-3 py-1 text-theme-xs font-medium text-gray-600 hover:border-brand-300 hover:text-brand-500 dark:border-gray-700 dark:text-gray-300">
            {t.label}
          </button>
        ))}
      </div>
      <textarea ref={area} className="input resize-y" rows={tall ? 5 : 3} maxLength={LIMIT} aria-label="Xabar matni" placeholder="Xabar yozing…" value={text} onChange={(e) => setText(e.target.value)} onKeyDown={(e) => {
        if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) void send()
      }} />
      <div className="mt-2.5 flex flex-wrap items-center gap-3">
        <fieldset className="flex items-center gap-4 text-theme-sm">
          <legend className="sr-only">Qayerga yuboriladi</legend>
          <label className="heading flex items-center gap-1.5"><input type="radio" name="channel" defaultChecked className="size-4 accent-brand-500" /> Telegram bot</label>
          <label className="flex items-center gap-1.5 text-gray-400" title="Ilova orqali yuborish keyin qo‘shiladi"><input type="radio" name="channel" disabled className="size-4" /> Ilova (tez orada)</label>
        </fieldset>
        <span className="muted ml-auto text-theme-xs tabular-nums">{text.length > LIMIT * 0.8 && `${num(text.length)} / ${num(LIMIT)}`}</span>
        <Button size="sm" busy={busy} disabled={!ready} onClick={() => void send()} title="Ctrl + Enter">{!busy && <Send className="size-4" />} {action}</Button>
      </div>
      <p className="muted mt-2 text-theme-xs">{'{ism}'} o‘rniga o‘quvchining ismi qo‘yiladi.</p>
    </div>
  )
}

function Bubble({ m }: { m: Message }) {
  const mine = m.direction === 'out'
  return (
    <li className={clsx('flex flex-col', mine ? 'items-end' : 'items-start')}>
      <p className={clsx('max-w-[85%] rounded-2xl px-4 py-2.5 leading-relaxed break-words whitespace-pre-wrap', mine ? 'rounded-br-sm bg-brand-500 text-white' : 'heading rounded-bl-sm bg-gray-100 dark:bg-white/5', m.status === 'failed' && 'opacity-60')}>{m.text}</p>
      <p className="muted mt-1 flex items-center gap-1 text-theme-xs">
        {mine && m.sender && `${m.sender} · `}{timeText(m.at)}
        {m.status === 'queued' && <><Clock3 className="ml-1 size-3.5" aria-hidden /> navbatda</>}
      </p>
      {m.status === 'failed' && <p className="mt-0.5 flex items-center gap-1 text-theme-xs text-error-700 dark:text-error-300"><CircleAlert className="size-3.5 shrink-0" aria-hidden /> Yetib bormadi: {m.error}</p>}
    </li>
  )
}

/** Bitta o'quvchi bilan yozishma. Ochilganda kelgan xabarlar o'qilgan bo'ladi. */
export function Chat({ id, extra, className }: { id: Id; extra?: { label: string; text: string }[]; className?: string }) {
  const me = useMe()
  const client = useQueryClient()
  const { fail } = useFeedback()
  const list = useRef<HTMLDivElement>(null)
  const key = ['messages', 'user', id]
  const { data, error, refetch } = useQuery({
    queryKey: key,
    queryFn: ({ signal }) => get<Conversation>(`/users/${id}/messages/`, {}, signal),
    refetchInterval: 8000,
  })
  const unread = data?.unread ?? 0
  const count = data?.results.length ?? 0
  const { mutate: markRead } = useMutation({
    mutationFn: () => write('POST', `/users/${id}/messages/read/`),
    onSuccess: () => Promise.all([client.invalidateQueries({ queryKey: ['messages', 'unread'] }), client.invalidateQueries({ queryKey: ['messages', 'threads'] })]),
  })
  useEffect(() => {
    if (unread > 0) markRead()
  }, [unread, count, markRead])
  useEffect(() => {
    if (list.current) list.current.scrollTop = list.current.scrollHeight
  }, [count])
  const send = useMutation({
    mutationFn: (text: string) => write<Message>('POST', `/users/${id}/messages/`, { text, channel: 'bot' }),
    onSuccess: (m) => {
      if (m.status === 'failed') fail(new Error(m.error))
      return client.invalidateQueries({ queryKey: ['messages'] })
    },
    onError: fail,
  })
  if (error && !data) return <ErrorBox error={error} retry={() => void refetch()} />
  if (!data) return <Skeleton className="h-64" />
  return (
    <div className={clsx('flex flex-col', className)}>
      <div ref={list} className="min-h-40 flex-1 overflow-y-auto py-1 pr-1 scroll-thin">
        {data.results.length ? (
          <ol className="space-y-3">
            {data.results.map((m, i) => (
              <Fragment key={m.id}>
                {(i === 0 || dateText(data.results[i - 1].at) !== dateText(m.at)) && <li className="muted text-center text-theme-xs font-medium">{dateText(m.at)}</li>}
                <Bubble m={m} />
              </Fragment>
            ))}
          </ol>
        ) : <Empty title="Hali yozishma yo‘q" hint={data.bot ? 'Xabar Telegram botdan boradi, o‘quvchining javobi shu yerda chiqadi.' : undefined} />}
      </div>
      {me.can.send && (
        <div className="mt-4 border-t border-gray-100 pt-4 dark:border-gray-800">
          {data.bot ? <Composer busy={send.isPending} extra={extra} onSend={(text) => send.mutateAsync(text)} /> : <p className="muted flex items-center gap-2"><CircleAlert className="size-4 shrink-0" aria-hidden /> Bu foydalanuvchiga Telegram ulanmagan, shuning uchun bot unga yoza olmaydi.</p>}
        </div>
      )}
    </div>
  )
}

/** Yozishmani shu yerning o'zida oynada ochadigan tugma. */
export function MessageButton({ id, name, extra, children }: { id: Id; name: string; extra?: { label: string; text: string }[]; children?: ReactNode }) {
  const me = useMe()
  const [open, setOpen] = useState(false)
  if (!me.can.messages) return null
  return (
    // Oyna portal'da ochilsa ham React hodisalari shu yerdan jadval qatoriga ko'tariladi
    <span className="contents" onClick={(e) => e.stopPropagation()} onKeyDown={(e) => e.stopPropagation()}>
      <Button variant={children ? 'primary' : 'ghost'} size={children ? 'sm' : 'icon'} aria-label={children ? undefined : `${name}ga xabar`} title="Xabar yozish" onClick={() => setOpen(true)}>
        <MessageSquareText className="size-4.5" /> {children}
      </Button>
      <Modal open={open} onClose={() => setOpen(false)} title={`${name} bilan yozishma`}><Chat id={id} extra={extra} className="h-[min(34rem,70dvh)]" /></Modal>
    </span>
  )
}

/** Bir nechta o'quvchiga birdan: tanlanganlar yoki filtrga mos hamma. */
export function BroadcastDialog({ target, onClose, onSent }: { target: { ids: Id[] } | { filter: Record<string, string> }; onClose: () => void; onSent: () => void }) {
  const client = useQueryClient()
  const { toast, fail } = useFeedback()
  const { data, error } = useQuery({
    queryKey: ['broadcast', target],
    queryFn: () => write<{ total: number; reachable: number }>('POST', '/messages/broadcast/', { ...target, preview: true }),
    staleTime: 0,
  })
  const send = useMutation({
    mutationFn: (text: string) => write<{ queued: number; skipped: number }>('POST', '/messages/broadcast/', { ...target, text, channel: 'bot' }),
    onSuccess: (r) => {
      toast(`${num(r.queued)} kishiga yuborilmoqda.${r.skipped ? ` ${num(r.skipped)} kishiga bot yoza olmaydi.` : ''}`)
      void client.invalidateQueries({ queryKey: ['messages'] })
      onSent()
    },
    onError: fail,
  })
  return (
    <Modal open onClose={onClose} title="Xabar yuborish">
      {error ? <ErrorBox error={error} /> : (
        <>
          <p className="mb-4">
            {data ? <><b className="heading">{num(data.reachable)} kishi</b> oladi{data.total > data.reachable && `. Qolgan ${num(data.total - data.reachable)} kishiga Telegram ulanmagan yoki akkaunti bloklangan`}.</> : 'Hisoblanmoqda…'}
          </p>
          <Composer tall busy={send.isPending} disabled={!data?.reachable} action={data?.reachable ? `${num(data.reachable)} kishiga yuborish` : 'Yuborish'} onSend={(text) => send.mutateAsync(text)} />
        </>
      )}
    </Modal>
  )
}
