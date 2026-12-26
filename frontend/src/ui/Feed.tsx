import { useInfiniteQuery } from '@tanstack/react-query'
import {
  BookOpen, ClipboardCheck, Clapperboard, Mic, PlayCircle, RotateCcw, Search, Sparkles, Star, UserPlus, type LucideIcon,
} from 'lucide-react'
import { Fragment } from 'react'
import { Link } from 'react-router'
import { get } from '../lib/api'
import { ago, dateText, dateTimeText, timeText } from '../lib/format'
import type { Feed as FeedPage, FeedItem } from '../lib/types'
import { Avatar, Button, Empty, ErrorBox, Skeleton } from './kit'

const ICONS: Record<string, LucideIcon> = {
  signup: UserPlus, speaking: Mic, course: BookOpen, lesson: PlayCircle, task: ClipboardCheck, word: Star,
  review: RotateCcw, search: Search, ai_word: Sparkles, shadowing: Clapperboard,
}

export function useFeed(params: { user?: number; kinds?: string }, live = false) {
  return useInfiniteQuery({
    queryKey: ['feed', params],
    queryFn: ({ pageParam, signal }) => get<FeedPage>('/activity/', { ...params, before: pageParam }, signal),
    initialPageParam: null as string | null,
    getNextPageParam: (last) => last.next,
    refetchInterval: live ? 30_000 : false,
  })
}

function Line({ item, showUser }: { item: FeedItem; showUser: boolean }) {
  const Icon = ICONS[item.kind] ?? Star
  const title = item.kind === 'speaking' ? (
    <Link to={`/conversations/${item.object_id}`} className="hover:text-brand-500 hover:underline">{item.title}</Link>
  ) : (
    item.title
  )
  return (
    <li className="flex gap-3.5 px-5 py-3 sm:px-6">
      {showUser ? (
        <Link to={`/users/${item.user.id}`} tabIndex={-1}><Avatar id={item.user.id} name={item.user.name} /></Link>
      ) : (
        <span className="flex size-10 shrink-0 items-center justify-center rounded-full bg-gray-100 text-gray-500 dark:bg-white/5 dark:text-gray-400">
          <Icon className="size-4.5" aria-hidden />
        </span>
      )}
      <div className="min-w-0 flex-1">
        <p className="muted flex flex-wrap items-center gap-x-1.5">
          {showUser && (
            <>
              <Link to={`/users/${item.user.id}`} className="heading font-medium hover:underline">{item.user.name}</Link>
              <Icon className="size-3.5" aria-hidden />
            </>
          )}
          <span>{item.label}</span>
        </p>
        <p className="heading truncate">{title}</p>
        {item.info && <p className="muted truncate text-theme-xs">{item.info}</p>}
      </div>
      <time dateTime={item.at} title={dateTimeText(item.at)} className="muted shrink-0 text-theme-xs tabular-nums">
        {Date.now() - new Date(item.at).getTime() < 86_400_000 ? ago(item.at) : timeText(item.at)}
      </time>
    </li>
  )
}

export function FeedList({ feed, showUser = true }: { feed: ReturnType<typeof useFeed>; showUser?: boolean }) {
  if (feed.error && !feed.data) return <ErrorBox error={feed.error} retry={() => void feed.refetch()} />
  if (!feed.data) {
    return (
      <div className="space-y-3 p-6">
        {[1, 2, 3, 4, 5].map((i) => <Skeleton key={i} className="h-12" />)}
      </div>
    )
  }
  const items = feed.data.pages.flatMap((p) => p.results)
  if (!items.length) return <Empty title="Hali faollik yo‘q" />
  return (
    <div className="pb-3">
      <ol>
        {items.map((item, i) => {
          const day = dateText(item.at)
          return (
            <Fragment key={item.key}>
              {(i === 0 || dateText(items[i - 1].at) !== day) && (
                <li className="muted bg-gray-50 px-5 py-1.5 text-theme-xs font-medium sm:px-6 dark:bg-white/3">
                  {day === dateText(new Date().toISOString()) ? 'Bugun' : day}
                </li>
              )}
              <Line item={item} showUser={showUser} />
            </Fragment>
          )
        })}
      </ol>
      {feed.hasNextPage && (
        <div className="mt-3 text-center">
          <Button variant="outline" size="sm" busy={feed.isFetchingNextPage} onClick={() => void feed.fetchNextPage()}>
            Yana ko‘rsatish
          </Button>
        </div>
      )}
    </div>
  )
}
