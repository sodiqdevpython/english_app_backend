import { useQuery } from '@tanstack/react-query'
import clsx from 'clsx'
import { ChevronDown, ExternalLink, LogOut, Menu, Moon, Search, Sun, X, type LucideIcon } from 'lucide-react'
import { Suspense, useEffect, useRef, useState } from 'react'
import { Link, NavLink, Outlet, useLocation, useNavigate } from 'react-router'
import { get } from '../lib/api'
import { useAuth, useMe } from '../lib/auth'
import { useDebounced, useDismiss, useUnread } from '../lib/hooks'
import type { ResourceInfo } from '../lib/types'
import { Boundary } from '../ui/Boundary'
import { Avatar, Button, Skeleton } from '../ui/kit'
import { CONTENT, MAIN, SETTINGS, SYSTEM, type NavGroup } from './nav'

export const useResources = () =>
  useQuery({ queryKey: ['resources'], queryFn: () => get<ResourceInfo[]>('/resources/'), staleTime: 5 * 60_000 })

const itemClass = (active: boolean) =>
  clsx(
    'flex w-full items-center gap-3 rounded-lg px-3 py-2.5 text-left font-medium transition-colors',
    active
      ? 'bg-brand-50 text-brand-600 dark:bg-brand-500/12 dark:text-brand-300'
      : 'text-gray-700 hover:bg-gray-100 dark:text-gray-300 dark:hover:bg-white/5',
  )

function Item({ to, icon: Icon, label, end, count = 0 }: { to: string; icon: LucideIcon; label: string; end?: boolean; count?: number }) {
  return (
    <NavLink to={to} end={end} className={({ isActive }) => itemClass(isActive)}>
      <Icon className="size-5 shrink-0" aria-hidden />
      {label}
      {count > 0 && <span className="ml-auto rounded-full bg-brand-500 px-2 py-0.5 text-theme-xs font-medium text-white tabular-nums" aria-label={`${count} ta o‘qilmagan`}>{count}</span>}
    </NavLink>
  )
}

function Group({ group, resources }: { group: NavGroup; resources: ResourceInfo[] }) {
  const { pathname } = useLocation()
  const items = group.resources.flatMap((key) => resources.find((r) => r.key === key) ?? [])
  const active = items.some((r) => pathname === `/r/${r.key}` || pathname.startsWith(`/r/${r.key}/`)) ||
    (pathname.startsWith('/conversations/') && group.resources.includes('conversations'))
  const [open, setOpen] = useState(active)
  useEffect(() => {
    if (active) setOpen(true)
  }, [active])
  if (!items.length) return null
  const Icon = group.icon
  return (
    <div>
      <button type="button" aria-expanded={open} onClick={() => setOpen(!open)} className={itemClass(active && !open)}>
        <Icon className="size-5 shrink-0" aria-hidden />
        {group.label}
        <ChevronDown className={clsx('ml-auto size-4 transition-transform', open && 'rotate-180')} aria-hidden />
      </button>
      {open && (
        <ul className="mt-1 ml-5.5 space-y-0.5 border-l border-gray-200 pl-3 dark:border-gray-800">
          {items.map((r) => (
            <li key={r.key}>
              <NavLink
                to={`/r/${r.key}`}
                className={({ isActive }) =>
                  clsx(
                    'block rounded-lg px-3 py-2 transition-colors',
                    isActive || (r.key === 'conversations' && pathname.startsWith('/conversations/'))
                      ? 'bg-brand-50 font-medium text-brand-600 dark:bg-brand-500/12 dark:text-brand-300'
                      : 'text-gray-600 hover:bg-gray-100 dark:text-gray-400 dark:hover:bg-white/5',
                  )
                }
              >
                {r.label}
              </NavLink>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}

function Heading({ children }: { children: string }) {
  return <p className="px-3 pt-6 pb-2 text-theme-xs text-gray-400">{children}</p>
}

function Sidebar({ open, close }: { open: boolean; close: () => void }) {
  const me = useMe()
  const { data: resources } = useResources()
  const { data: unread } = useUnread()
  return (
    <>
      {open && <div className="fixed inset-0 z-40 bg-gray-950/50 lg:hidden" onClick={close} />}
      <aside
        className={clsx(
          'fixed inset-y-0 left-0 z-50 flex w-72 flex-col border-r border-gray-200 bg-white transition-transform dark:border-gray-800 dark:bg-gray-900',
          !open && 'max-lg:invisible max-lg:-translate-x-full',
        )}
      >
        <div className="flex h-18 shrink-0 items-center justify-between px-6">
          <Link to="/" className="heading flex items-center gap-3 text-lg font-semibold">
            <img src={`${import.meta.env.BASE_URL}favicon.svg`} alt="" className="size-8" />
            ShokhAcademy
          </Link>
          <Button variant="ghost" size="icon" className="lg:hidden" aria-label="Menyuni yopish" onClick={close}>
            <X className="size-5" />
          </Button>
        </div>
        <nav aria-label="Asosiy menyu" className="flex-1 space-y-1 overflow-y-auto px-4 pt-2 pb-6 scroll-thin">
          {MAIN.filter((i) => i.show(me)).map((i) => (
            <Item key={i.to} {...i} end={i.to === '/'} count={i.to === '/messages' ? unread : 0} />
          ))}
          {!resources ? (
            <div className="space-y-2 pt-6">
              {[1, 2, 3, 4].map((i) => (
                <Skeleton key={i} className="h-10" />
              ))}
            </div>
          ) : (
            <>
              <Heading>Kontent</Heading>
              {CONTENT.map((g) => (
                <Group key={g.label} group={g} resources={resources} />
              ))}
              <Heading>Boshqaruv</Heading>
              {SYSTEM.map((g) => (
                <Group key={g.label} group={g} resources={resources} />
              ))}
              {resources.some((r) => r.singleton) && <Item {...SETTINGS} />}
            </>
          )}
        </nav>
      </aside>
    </>
  )
}

interface Found {
  label: string
  items: { id: number; label: string; url: string }[]
}

function GlobalSearch() {
  const navigate = useNavigate()
  const box = useRef<HTMLDivElement>(null)
  const input = useRef<HTMLInputElement>(null)
  const [open, setOpen] = useState(false)
  const [text, setText] = useState('')
  const q = useDebounced(text.trim())
  useDismiss(box, open, () => setOpen(false))
  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'k') {
        event.preventDefault()
        input.current?.focus()
      }
    }
    document.addEventListener('keydown', onKey)
    return () => document.removeEventListener('keydown', onKey)
  }, [])
  const { data, isFetching, error } = useQuery({
    queryKey: ['search', q],
    queryFn: ({ signal }) => get<Found[]>('/search/', { q }, signal),
    enabled: q.length >= 2,
  })
  const go = (url: string) => {
    navigate(url)
    setOpen(false)
    setText('')
    input.current?.blur()
  }
  return (
    <div ref={box} className="relative w-full max-w-md">
      <Search className="pointer-events-none absolute top-1/2 left-3.5 size-4.5 -translate-y-1/2 text-gray-400" aria-hidden />
      <input
        ref={input}
        type="search"
        aria-label="Umumiy qidiruv"
        placeholder="Foydalanuvchi, dars, so‘z…"
        className="input h-11 pr-16 pl-10.5"
        value={text}
        onFocus={() => setOpen(true)}
        onChange={(e) => {
          setText(e.target.value)
          setOpen(true)
        }}
        onKeyDown={(e) => {
          const first = data?.[0]?.items[0]
          if (e.key === 'Enter' && first && q === text.trim()) go(first.url)
        }}
      />
      <kbd className="muted pointer-events-none absolute top-1/2 right-3 hidden -translate-y-1/2 rounded border border-gray-200 px-1.5 font-sans text-theme-xs sm:block dark:border-gray-700">
        Ctrl K
      </kbd>
      {open && q.length >= 2 && (
        <div className="pop-in card absolute z-30 mt-2 max-h-96 w-full overflow-y-auto p-2 shadow-theme-lg scroll-thin">
          {data?.map((group) => (
            <div key={group.label}>
              <p className="muted px-3 pt-2 pb-1 text-theme-xs">{group.label}</p>
              {group.items.map((item) => (
                <button key={item.id} type="button" onClick={() => go(item.url)} className="block w-full truncate rounded-lg px-3 py-2 text-left hover:bg-gray-100 dark:hover:bg-white/5">
                  {item.label}
                </button>
              ))}
            </div>
          ))}
          {!data?.length && <p className="muted px-3 py-2">{error ? error.message : isFetching ? 'Qidirilmoqda…' : 'Hech narsa topilmadi'}</p>}
        </div>
      )}
    </div>
  )
}

function ThemeButton() {
  const [dark, setDark] = useState(() => document.documentElement.classList.contains('dark'))
  return (
    <Button
      variant="outline"
      size="icon"
      className="size-11 rounded-full"
      aria-label={dark ? 'Yorug‘ rejim' : 'Qorong‘i rejim'}
      onClick={() => {
        document.documentElement.classList.toggle('dark', !dark)
        localStorage.setItem('theme', dark ? 'light' : 'dark')
        setDark(!dark)
      }}
    >
      {dark ? <Sun className="size-5" /> : <Moon className="size-5" />}
    </Button>
  )
}

function AccountMenu() {
  const me = useMe()
  const { logout } = useAuth()
  const [open, setOpen] = useState(false)
  const box = useRef<HTMLDivElement>(null)
  useDismiss(box, open, () => setOpen(false))
  const item = 'flex w-full items-center gap-2 rounded-lg px-3 py-2 text-left hover:bg-gray-100 dark:hover:bg-white/5'
  return (
    <div ref={box} className="relative">
      <button type="button" aria-expanded={open} aria-label="Akkaunt" onClick={() => setOpen(!open)} className="flex items-center gap-2.5 rounded-full">
        <Avatar id={me.id} name={me.name} />
        <span className="heading hidden max-w-32 truncate font-medium sm:block">{me.name}</span>
        <ChevronDown className="hidden size-4 text-gray-400 sm:block" aria-hidden />
      </button>
      {open && (
        <div className="pop-in card absolute right-0 z-30 mt-3 w-60 p-2 shadow-theme-lg">
          <div className="px-3 py-2">
            <p className="heading font-medium">{me.name}</p>
            <p className="muted text-theme-xs">
              @{me.username} · {me.is_superuser ? 'superadmin' : 'xodim'}
            </p>
          </div>
          <a href="/admin/" className={item}>
            <ExternalLink className="size-4" /> Eski Django admin
          </a>
          <button type="button" className={item} onClick={logout}>
            <LogOut className="size-4" /> Chiqish
          </button>
        </div>
      )}
    </div>
  )
}

export function Shell() {
  const [menu, setMenu] = useState(false)
  const { pathname } = useLocation()
  useEffect(() => {
    setMenu(false)
    window.scrollTo(0, 0)
  }, [pathname])
  return (
    <div className="min-h-dvh">
      <Sidebar open={menu} close={() => setMenu(false)} />
      <div className="lg:pl-72">
        <header className="sticky top-0 z-20 flex h-18 items-center gap-3 border-b border-gray-200 bg-white px-4 sm:px-6 dark:border-gray-800 dark:bg-gray-900">
          <Button variant="outline" size="icon" className="size-11 lg:hidden" aria-label="Menyuni ochish" onClick={() => setMenu(true)}>
            <Menu className="size-5" />
          </Button>
          <GlobalSearch />
          <div className="ml-auto flex items-center gap-3">
            <ThemeButton />
            <AccountMenu />
          </div>
        </header>
        <main className="mx-auto max-w-384 p-4 sm:p-6">
          <Suspense fallback={<Skeleton className="h-96" />}>
            <Boundary key={pathname}>
              <Outlet />
            </Boundary>
          </Suspense>
        </main>
      </div>
    </div>
  )
}
