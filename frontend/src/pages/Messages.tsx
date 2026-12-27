import { useInfiniteQuery } from '@tanstack/react-query'
import clsx from 'clsx'
import { ArrowLeft, Search, UserRound } from 'lucide-react'
import { useState } from 'react'
import { Link, useSearchParams } from 'react-router'
import { get } from '../lib/api'
import { useMe } from '../lib/auth'
import { ago } from '../lib/format'
import { useDebounced, useTitle } from '../lib/hooks'
import type { Page, Thread } from '../lib/types'
import { Chat } from '../ui/Chat'
import { Avatar, Button, buttonClass, Card, Empty, ErrorBox, PageHead, Segmented, Skeleton } from '../ui/kit'

export default function MessagesPage() {
  useTitle('Xabarlar')
  const me = useMe()
  const [url, setUrl] = useSearchParams()
  const [text, setText] = useState('')
  const q = useDebounced(text.trim())
  const unread = url.get('unread') ?? ''
  const current = Number(url.get('user')) || null
  const patch = (name: string, value: string) =>
    setUrl((old) => {
      const next = new URLSearchParams(old)
      if (value) next.set(name, value)
      else next.delete(name)
      return next
    }, { replace: true })
  const { data, error, refetch, hasNextPage, fetchNextPage, isFetchingNextPage } = useInfiniteQuery({
    queryKey: ['messages', 'threads', q, unread],
    queryFn: ({ pageParam, signal }) => get<Page<Thread>>('/messages/', { q, unread, page: pageParam }, signal),
    initialPageParam: 1,
    getNextPageParam: (last) => (last.page < last.pages ? last.page + 1 : undefined),
    refetchInterval: 15_000,
  })
  const threads = data?.pages.flatMap((p) => p.results)
  const open = threads?.find((t) => t.id === current)
  return (
    <>
      <PageHead title="Xabarlar" subtitle="O‘quvchilar bilan Telegram bot orqali yozishma" actions={me.can.send && <Link to="/users" className={buttonClass('outline')}>O‘quvchilarga yangi xabar</Link>} />
      <div className="grid items-start gap-6 lg:grid-cols-[360px_minmax(0,1fr)]">
        <Card flush className={clsx(current && 'max-lg:hidden')}>
          <div className="space-y-3 p-4">
            <div className="relative">
              <Search className="pointer-events-none absolute top-1/2 left-3 size-4 -translate-y-1/2 text-gray-400" aria-hidden />
              <input type="search" className="input h-9 py-1.5 pl-9" aria-label="Yozishma qidirish" placeholder="Ism yoki username…" value={text} onChange={(e) => setText(e.target.value)} />
            </div>
            <Segmented label="Holat" value={unread} options={[{ value: '', label: 'Hammasi' }, { value: '1', label: 'O‘qilmagan' }]} onChange={(value) => patch('unread', value)} />
          </div>
          {error && !data ? <ErrorBox error={error} retry={() => void refetch()} /> : !threads ? <div className="p-4"><Skeleton className="h-64" /></div> : !threads.length ? (
            <Empty title={unread ? 'Hamma javoblar o‘qilgan' : 'Yozishma yo‘q'} hint={unread || q ? undefined : 'Botga yozgan o‘quvchilar ham shu yerda chiqadi.'} />
          ) : (
            <ul className="max-h-[60dvh] overflow-y-auto rounded-b-2xl border-t border-gray-100 scroll-thin dark:border-gray-800">
              {threads.map((t) => (
                <li key={t.id}>
                  <button type="button" aria-current={t.id === current || undefined} onClick={() => patch('user', String(t.id))} className={clsx('flex w-full items-center gap-3 px-4 py-3 text-left', t.id === current ? 'bg-brand-50 dark:bg-brand-500/12' : 'hover:bg-gray-50 dark:hover:bg-white/3')}>
                    <Avatar id={t.id} name={t.name} />
                    <span className="min-w-0 flex-1">
                      <span className="flex items-baseline justify-between gap-2"><span className="heading truncate font-medium">{t.name}</span><span className="muted shrink-0 text-theme-xs">{ago(t.last.at)}</span></span>
                      <span className="flex items-center justify-between gap-2">
                        <span className={clsx('truncate', t.unread ? 'heading font-medium' : 'muted')}>{t.last.direction === 'out' && (t.last.status === 'failed' ? 'Yetib bormadi: ' : 'Siz: ')}{t.last.text}</span>
                        {t.unread > 0 && <span className="shrink-0 rounded-full bg-brand-500 px-2 py-0.5 text-theme-xs font-medium text-white tabular-nums">{t.unread}</span>}
                      </span>
                    </span>
                  </button>
                </li>
              ))}
              {hasNextPage && <li className="p-3 text-center"><Button variant="ghost" size="sm" busy={isFetchingNextPage} onClick={() => void fetchNextPage()}>Yana ko‘rsatish</Button></li>}
            </ul>
          )}
        </Card>
        <Card className={clsx(!current && 'max-lg:hidden')} title={current ? (
          <span className="flex items-center gap-2">
            <button type="button" className="lg:hidden" aria-label="Ro‘yxatga qaytish" onClick={() => patch('user', '')}><ArrowLeft className="size-5" /></button>
            {open?.name ?? 'Yozishma'}
          </span>
        ) : undefined} actions={current && <Link to={`/users/${current}`} className={buttonClass('outline', 'sm')}><UserRound className="size-4" /> Profili</Link>}>
          {current ? <Chat key={current} id={current} className="h-[60dvh]" /> : <Empty title="Yozishmani tanlang" hint="Chapdagi ro‘yxatdan o‘quvchini oching." />}
        </Card>
      </div>
    </>
  )
}
