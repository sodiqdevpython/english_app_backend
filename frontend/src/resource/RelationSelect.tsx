import { useQuery } from '@tanstack/react-query'
import clsx from 'clsx'
import { Check, ChevronDown, X } from 'lucide-react'
import { useRef, useState } from 'react'
import { get } from '../lib/api'
import { useDebounced, useDismiss } from '../lib/hooks'
import type { Ref } from '../lib/types'

export const optionsPath = (relation: string) =>
  relation === 'users' ? '/users/options/' : `/resources/${relation}/options/`

/** Bog'langan yozuvni qidirib tanlash (bitta yoki bir nechta). */
export function RelationSelect({ relation, value, onChange, multiple, placeholder = 'Tanlang…', id, invalid, clearable = true }: {
  relation: string
  value: Ref[]
  onChange: (value: Ref[]) => void
  multiple?: boolean
  placeholder?: string
  id?: string
  invalid?: boolean
  clearable?: boolean
}) {
  const [open, setOpen] = useState(false)
  const [text, setText] = useState('')
  const q = useDebounced(text, 250)
  const box = useRef<HTMLDivElement>(null)
  useDismiss(box, open, () => setOpen(false))
  const { data, isFetching, error } = useQuery({
    queryKey: ['options', relation, q],
    queryFn: ({ signal }) => get<Ref[]>(optionsPath(relation), { q }, signal),
    enabled: open,
  })
  const selected = new Set(value.map((v) => v.id))
  const pick = (option: Ref) => {
    if (!multiple) {
      onChange([option])
      setOpen(false)
      setText('')
    } else onChange(selected.has(option.id) ? value.filter((v) => v.id !== option.id) : [...value, option])
  }
  return (
    <div ref={box} className="relative">
      <div
        className={clsx('input flex min-h-11 cursor-pointer flex-wrap items-center gap-1.5 py-1.5 pr-9', invalid && 'border-error-300')}
        onClick={() => setOpen(true)}
      >
        {multiple
          ? value.map((v) => (
              <span key={v.id} className="inline-flex items-center gap-1 rounded-md bg-gray-100 px-2 py-0.5 text-theme-xs dark:bg-white/10">
                {v.label}
                <button type="button" aria-label={`${v.label}ni olib tashlash`} onClick={(e) => { e.stopPropagation(); onChange(value.filter((x) => x.id !== v.id)) }}>
                  <X className="size-3" />
                </button>
              </span>
            ))
          : value[0] && !open && <span className="truncate">{value[0].label}</span>}
        <input
          id={id}
          role="combobox"
          aria-expanded={open}
          aria-invalid={invalid}
          autoComplete="off"
          value={text}
          onFocus={() => setOpen(true)}
          onChange={(e) => setText(e.target.value)}
          placeholder={value.length && !open ? '' : open ? 'Qidirish…' : placeholder}
          className={clsx('min-w-16 flex-1 bg-transparent outline-none placeholder:text-gray-400', !multiple && value[0] && !open && 'absolute inset-0 opacity-0')}
        />
        {!multiple && clearable && value[0] ? (
          <button type="button" aria-label="Tozalash" className="absolute right-3 z-1 text-gray-400 hover:text-gray-600" onClick={(e) => { e.stopPropagation(); onChange([]) }}>
            <X className="size-4" />
          </button>
        ) : (
          <ChevronDown className="pointer-events-none absolute right-3 size-4 text-gray-400" aria-hidden />
        )}
      </div>
      {open && (
        <ul role="listbox" className="pop-in absolute z-30 mt-1 max-h-64 w-full min-w-56 overflow-y-auto rounded-lg border border-gray-200 bg-white p-1 shadow-theme-lg scroll-thin dark:border-gray-700 dark:bg-gray-800">
          {data?.map((option) => (
            <li key={option.id} role="option" aria-selected={selected.has(option.id)}>
              <button type="button" onClick={() => pick(option)} className="flex w-full items-center justify-between gap-2 rounded-md px-3 py-2 text-left hover:bg-gray-100 dark:hover:bg-white/5">
                <span className="min-w-0 truncate">{option.label}</span>
                {selected.has(option.id) && <Check className="size-4 shrink-0 text-brand-500" />}
              </button>
            </li>
          ))}
          {!data?.length && (
            <li className="muted px-3 py-2">{error ? (error as Error).message : isFetching ? 'Qidirilmoqda…' : 'Topilmadi'}</li>
          )}
        </ul>
      )}
    </div>
  )
}
