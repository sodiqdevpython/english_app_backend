import clsx from 'clsx'
import { ChevronLeft, ChevronRight, Inbox, Loader2, TriangleAlert, X } from 'lucide-react'
import {
  createContext, use, useCallback, useEffect, useId, useMemo, useRef, useState, type ButtonHTMLAttributes,
  type ReactNode,
} from 'react'
import { createPortal } from 'react-dom'

// ---------------------------------------------------------------- tugma

const BUTTON = {
  primary: 'bg-brand-500 text-white shadow-theme-xs hover:bg-brand-600 disabled:bg-brand-300 dark:disabled:bg-brand-900',
  outline:
    'border border-gray-300 bg-white text-gray-700 shadow-theme-xs hover:bg-gray-50 disabled:text-gray-400 dark:border-gray-700 dark:bg-gray-800 dark:text-gray-300 dark:hover:bg-white/5 dark:disabled:text-gray-600',
  danger: 'bg-error-600 text-white shadow-theme-xs hover:bg-error-700 disabled:opacity-50',
  ghost:
    'text-gray-500 hover:bg-gray-100 hover:text-gray-700 dark:text-gray-400 dark:hover:bg-white/5 dark:hover:text-gray-200',
}
interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: keyof typeof BUTTON
  size?: 'sm' | 'md' | 'icon'
  busy?: boolean
}
export function buttonClass(variant: keyof typeof BUTTON = 'primary', size: 'sm' | 'md' | 'icon' = 'md') {
  return clsx(
    'inline-flex shrink-0 items-center justify-center gap-2 rounded-lg font-medium whitespace-nowrap transition-colors',
    size === 'sm' && 'h-9 px-3 text-theme-sm',
    size === 'md' && 'h-11 px-4.5 text-theme-sm',
    size === 'icon' && 'size-9',
    BUTTON[variant],
  )
}
export function Button({ variant, size, busy, className, children, disabled, ...rest }: ButtonProps) {
  return (
    <button type="button" className={clsx(buttonClass(variant, size), className)} disabled={disabled || busy} {...rest}>
      {busy && <Loader2 className="size-4 animate-spin" aria-hidden />}
      {children}
    </button>
  )
}

// ---------------------------------------------------------------- belgi, avatar, karta

const TONES = {
  brand: 'bg-brand-50 text-brand-600 dark:bg-brand-500/15 dark:text-brand-300',
  success: 'bg-success-50 text-success-700 dark:bg-success-500/15 dark:text-success-500',
  error: 'bg-error-50 text-error-700 dark:bg-error-500/15 dark:text-error-300',
  warning: 'bg-warning-50 text-warning-700 dark:bg-warning-500/15 dark:text-warning-400',
  gray: 'bg-gray-100 text-gray-700 dark:bg-white/5 dark:text-gray-300',
}
export type Tone = keyof typeof TONES
export function Badge({ tone = 'gray', children }: { tone?: Tone; children: ReactNode }) {
  return (
    <span
      className={clsx(
        'inline-flex items-center gap-1 rounded-full px-2.5 py-0.5 text-theme-xs font-medium whitespace-nowrap',
        TONES[tone],
      )}
    >
      {children}
    </span>
  )
}

const AVATAR = [
  'bg-brand-100 text-brand-700 dark:bg-brand-500/20 dark:text-brand-300',
  'bg-success-50 text-success-700 dark:bg-success-500/20 dark:text-success-500',
  'bg-warning-50 text-warning-700 dark:bg-warning-500/20 dark:text-warning-400',
  'bg-error-50 text-error-700 dark:bg-error-500/20 dark:text-error-300',
]
export function Avatar({ id, name, size = 'md', online }: {
  id: number
  name: string
  size?: 'sm' | 'md' | 'lg'
  online?: boolean
}) {
  return (
    <span className="relative inline-flex shrink-0" aria-hidden>
      <span
        className={clsx(
          'inline-flex items-center justify-center rounded-full font-semibold uppercase',
          size === 'sm' && 'size-8 text-theme-xs',
          size === 'md' && 'size-10 text-theme-sm',
          size === 'lg' && 'size-18 text-2xl',
          AVATAR[id % AVATAR.length],
        )}
      >
        {name.replace(/^@/, '').slice(0, size === 'sm' ? 1 : 2)}
      </span>
      {online && (
        <span
          className={clsx(
            'absolute rounded-full border-2 border-white bg-success-500 dark:border-gray-dark',
            size === 'lg' ? 'right-1 bottom-1 size-4' : 'right-0 bottom-0 size-3',
          )}
        />
      )}
    </span>
  )
}

export function Card({ title, subtitle, actions, children, className, flush }: {
  title?: ReactNode
  subtitle?: ReactNode
  actions?: ReactNode
  children: ReactNode
  className?: string
  flush?: boolean
}) {
  return (
    <section className={clsx('card min-w-0', className)}>
      {(title || actions) && (
        <header className="flex flex-wrap items-start justify-between gap-3 px-5 pt-5 sm:px-6">
          <div className="min-w-0 flex-1 basis-40">
            <h2 className="heading text-base font-semibold">{title}</h2>
            {subtitle && <p className="muted mt-0.5 text-theme-sm">{subtitle}</p>}
          </div>
          {actions && <div className="flex items-center gap-2">{actions}</div>}
        </header>
      )}
      <div className={clsx(!flush && 'p-5 sm:p-6', flush && (title || actions) && 'pt-4')}>{children}</div>
    </section>
  )
}

export function PageHead({ title, subtitle, back, actions }: {
  title: ReactNode
  subtitle?: ReactNode
  back?: ReactNode
  actions?: ReactNode
}) {
  return (
    <div className="mb-6 flex flex-wrap items-end justify-between gap-4">
      <div className="min-w-0">
        {back}
        <h1 className="heading text-2xl font-semibold text-balance">{title}</h1>
        {subtitle && <p className="muted mt-1">{subtitle}</p>}
      </div>
      {actions && <div className="flex flex-wrap items-center gap-2">{actions}</div>}
    </div>
  )
}

// ---------------------------------------------------------------- holatlar

export function Skeleton({ className }: { className?: string }) {
  return <div className={clsx('animate-pulse rounded-lg bg-gray-100 dark:bg-white/5', className)} />
}
export function Empty({ title = 'Hozircha ma’lumot yo‘q', hint, children }: {
  title?: string
  hint?: string
  children?: ReactNode
}) {
  return (
    <div className="flex flex-col items-center px-6 py-12 text-center">
      <span className="mb-3 inline-flex size-12 items-center justify-center rounded-full bg-gray-100 text-gray-400 dark:bg-white/5">
        <Inbox className="size-6" aria-hidden />
      </span>
      <p className="heading font-medium">{title}</p>
      {hint && <p className="muted mt-1 max-w-sm">{hint}</p>}
      {children && <div className="mt-4">{children}</div>}
    </div>
  )
}
export function ErrorBox({ error, retry }: { error: unknown; retry?: () => void }) {
  return (
    <div className="flex flex-col items-center px-6 py-12 text-center" role="alert">
      <TriangleAlert className="mb-3 size-8 text-error-500" aria-hidden />
      <p className="heading font-medium">{(error as Error)?.message || 'Xatolik yuz berdi'}</p>
      {retry && (
        <Button variant="outline" size="sm" className="mt-4" onClick={retry}>
          Qayta urinish
        </Button>
      )}
    </div>
  )
}

// ---------------------------------------------------------------- sahifalash va tablar

export function Pagination({ page, pages, count, pageSize, onPage }: {
  page: number
  pages: number
  count: number
  pageSize: number
  onPage: (page: number) => void
}) {
  if (count === 0) return null
  return (
    <div className="flex flex-wrap items-center justify-between gap-3 border-t border-gray-100 px-5 py-3.5 dark:border-gray-800 sm:px-6">
      <p className="muted text-theme-xs tabular-nums">
        {(page - 1) * pageSize + 1}–{Math.min(page * pageSize, count)} / {count}
      </p>
      {pages > 1 && (
        <div className="flex items-center gap-2">
          <Button variant="outline" size="icon" aria-label="Oldingi sahifa" disabled={page <= 1} onClick={() => onPage(page - 1)}>
            <ChevronLeft className="size-4" />
          </Button>
          <span className="px-1 text-theme-sm tabular-nums">
            {page} / {pages}
          </span>
          <Button variant="outline" size="icon" aria-label="Keyingi sahifa" disabled={page >= pages} onClick={() => onPage(page + 1)}>
            <ChevronRight className="size-4" />
          </Button>
        </div>
      )}
    </div>
  )
}

export function Segmented<T extends string | number>({ value, options, onChange, label }: {
  value: T
  options: { value: T; label: string }[]
  onChange: (value: T) => void
  label: string
}) {
  return (
    <div role="group" aria-label={label} className="inline-flex max-w-full flex-wrap gap-0.5 rounded-lg bg-gray-100 p-0.5 dark:bg-gray-800">
      {options.map((o) => (
        <button
          key={o.value}
          type="button"
          aria-pressed={o.value === value}
          onClick={() => onChange(o.value)}
          className={clsx(
            'h-8 rounded-md px-3 text-theme-sm font-medium whitespace-nowrap transition-colors',
            o.value === value
              ? 'bg-white text-gray-900 shadow-theme-xs dark:bg-gray-700 dark:text-white'
              : 'text-gray-500 hover:text-gray-800 dark:text-gray-400 dark:hover:text-gray-200',
          )}
        >
          {o.label}
        </button>
      ))}
    </div>
  )
}

export function Switch({ checked, onChange, disabled, label }: {
  checked: boolean
  onChange: (value: boolean) => void
  disabled?: boolean
  label: string
}) {
  return (
    <button
      type="button"
      role="switch"
      aria-checked={checked}
      aria-label={label}
      disabled={disabled}
      onClick={(event) => {
        event.stopPropagation()
        onChange(!checked)
      }}
      className={clsx(
        'relative block h-6 w-11 shrink-0 rounded-full transition-colors disabled:opacity-50',
        checked ? 'bg-brand-500' : 'bg-gray-300 dark:bg-gray-700',
      )}
    >
      <span
        className={clsx(
          'absolute top-0.5 left-0.5 size-5 rounded-full bg-white shadow-theme-xs transition-transform',
          checked && 'translate-x-5',
        )}
      />
    </button>
  )
}

// ---------------------------------------------------------------- oyna

export function Modal({ title, open, onClose, children, footer, wide }: {
  title: ReactNode
  open: boolean
  onClose: () => void
  children: ReactNode
  footer?: ReactNode
  wide?: boolean
}) {
  const ref = useRef<HTMLDialogElement>(null)
  const titleId = useId()
  useEffect(() => {
    const dialog = ref.current
    if (open && dialog && !dialog.open) dialog.showModal()
  }, [open])
  if (!open) return null
  return createPortal(
    <dialog
      ref={ref}
      aria-labelledby={titleId}
      onCancel={(event) => {
        event.preventDefault()
        onClose()
      }}
      onPointerDown={(event) => event.target === event.currentTarget && onClose()}
      className={clsx(
        'card m-auto max-h-[92dvh] w-[calc(100%-2rem)] overflow-hidden p-0 text-gray-700 backdrop:bg-gray-950/50 backdrop:backdrop-blur-xs dark:text-gray-300',
        wide ? 'max-w-4xl' : 'max-w-lg',
      )}
    >
      <div className="pop-in flex max-h-[92dvh] flex-col">
        <header className="flex items-center justify-between gap-4 border-b border-gray-100 px-6 py-4 dark:border-gray-800">
          <h2 id={titleId} className="heading text-lg font-semibold">
            {title}
          </h2>
          <Button variant="ghost" size="icon" aria-label="Yopish" onClick={onClose}>
            <X className="size-5" />
          </Button>
        </header>
        <div className="min-h-0 flex-1 overflow-y-auto px-6 py-5 scroll-thin">{children}</div>
        {footer && (
          <footer className="flex flex-wrap justify-end gap-3 border-t border-gray-100 px-6 py-4 dark:border-gray-800">{footer}</footer>
        )}
      </div>
    </dialog>,
    document.body,
  )
}

// ---------------------------------------------------------------- xabarlar va tasdiqlash

interface Toast {
  id: number
  tone: 'success' | 'error'
  text: string
}
interface Ask {
  title: string
  text: ReactNode
  action: string
  danger?: boolean
}
interface Feedback {
  toast: (text: string, tone?: Toast['tone']) => void
  fail: (error: unknown) => void
  confirm: (ask: Ask) => Promise<boolean>
}
const FeedbackContext = createContext<Feedback | null>(null)
let toastId = 0

export function FeedbackProvider({ children }: { children: ReactNode }) {
  const [toasts, setToasts] = useState<Toast[]>([])
  const [ask, setAsk] = useState<(Ask & { done: (ok: boolean) => void }) | null>(null)

  const toast = useCallback((text: string, tone: Toast['tone'] = 'success') => {
    const id = ++toastId
    setToasts((list) => [...list.slice(-3), { id, tone, text }])
    setTimeout(() => setToasts((list) => list.filter((t) => t.id !== id)), tone === 'error' ? 7000 : 4000)
  }, [])
  const value = useMemo<Feedback>(
    () => ({
      toast,
      fail: (error) => toast((error as Error)?.message || 'Xatolik yuz berdi', 'error'),
      confirm: (next) => new Promise((resolve) => setAsk({ ...next, done: resolve })),
    }),
    [toast],
  )
  const answer = (ok: boolean) => {
    ask?.done(ok)
    setAsk(null)
  }
  return (
    <FeedbackContext value={value}>
      {children}
      <Modal
        open={ask !== null}
        onClose={() => answer(false)}
        title={ask?.title}
        footer={
          <>
            <Button variant="outline" onClick={() => answer(false)}>
              Bekor qilish
            </Button>
            <Button variant={ask?.danger ? 'danger' : 'primary'} onClick={() => answer(true)}>
              {ask?.action}
            </Button>
          </>
        }
      >
        <div className="leading-relaxed">{ask?.text}</div>
      </Modal>
      {/* popover: ochiq <dialog> ustida ham ko'rinadi */}
      <ToastStack toasts={toasts} />
    </FeedbackContext>
  )
}

function ToastStack({ toasts }: { toasts: Toast[] }) {
  const ref = useRef<HTMLDivElement>(null)
  useEffect(() => {
    const node = ref.current
    if (!node) return
    if (node.matches(':popover-open')) node.hidePopover()
    if (toasts.length) node.showPopover()
  }, [toasts])
  return (
    <div
      ref={ref}
      popover="manual"
      role="status"
      className="fixed inset-auto top-20 right-4 m-0 w-88 max-w-[calc(100vw-2rem)] space-y-2 overflow-visible border-0 bg-transparent p-0"
    >
      {toasts.map((t) => (
        <div
          key={t.id}
          className={clsx(
            'pop-in card border-l-4 px-4 py-3 whitespace-pre-line text-gray-800 shadow-theme-lg dark:text-white/90',
            t.tone === 'success' ? 'border-l-success-500' : 'border-l-error-500',
          )}
        >
          {t.text}
        </div>
      ))}
    </div>
  )
}

export function useFeedback(): Feedback {
  const value = use(FeedbackContext)
  if (!value) throw new Error('FeedbackProvider yo‘q')
  return value
}
