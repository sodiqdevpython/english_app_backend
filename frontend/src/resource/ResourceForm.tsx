import { useMutation, useQueryClient } from '@tanstack/react-query'
import clsx from 'clsx'
import { ImagePlus, Trash2 } from 'lucide-react'
import { useEffect, useId, useMemo, useRef, useState } from 'react'
import { ApiError, write } from '../lib/api'
import type { FormField, Meta, Ref, Row } from '../lib/types'
import { Button, Card, Switch, useFeedback } from '../ui/kit'
import { RelationSelect } from './RelationSelect'
import { emptyQuestion, JsonField } from './widgets'

type Values = Record<string, unknown>
const isRelation = (f: FormField) => f.type === 'fk' || f.type === 'm2m'
const isWide = (f: FormField) => f.type === 'textarea' || f.type === 'json' || f.type === 'm2m' || (f.max_length ?? 0) > 200
const isSide = (f: FormField) => f.type === 'boolean' || f.type === 'image'

function initialValues(meta: Meta, row: Row | null, preset: Values): Values {
  const values: Values = {}
  for (const f of meta.form) {
    if (f.name in preset) values[f.name] = preset[f.name]
    else if (row) values[f.name] = isRelation(f) ? (f.type === 'fk' ? (row[f.name] ? [row[f.name]] : []) : row[f.name]) : row[f.name]
    else if (isRelation(f)) values[f.name] = []
    else if (f.type === 'boolean') values[f.name] = f.default ?? false
    else values[f.name] = f.default ?? (f.type === 'json' ? {} : f.type === 'image' ? null : '')
  }
  return values
}

/** Forma qiymati -> API qiymati. `undefined` — yuborilmaydi (server standart qiymatni qo'yadi). */
function toApi(f: FormField, value: unknown): unknown {
  if (f.type === 'fk') return (value as Ref[])[0]?.id ?? null
  if (f.type === 'm2m') return (value as Ref[]).map((v) => v.id)
  if (f.type === 'number' || f.type === 'decimal') {
    if (value === '' || value === null) return f.nullable ? null : undefined
    return Number(value)
  }
  if (f.type === 'choice' && value === '') return f.required ? undefined : f.nullable ? null : ''
  return value
}

/** YouTube havolasi qo'yilsa ham ID ajratib olinadi. */
function youtubeId(value: string): string {
  return /(?:v=|youtu\.be\/|shorts\/|embed\/|live\/)([\w-]{11})/.exec(value)?.[1] ?? value.trim()
}

export function ResourceForm({ meta, row, preset = {}, context = {}, compact, onSaved, onCancel }: {
  meta: Meta
  row: Row | null
  preset?: Values
  context?: Record<string, unknown>
  compact?: boolean
  onSaved: (row: Row) => void
  onCancel?: () => void
}) {
  const client = useQueryClient()
  const { toast } = useFeedback()
  const [initial] = useState(() => {
    const values = initialValues(meta, row, preset)
    if (meta.key === 'questions' && !row) values.content = emptyQuestion(context.taskType)
    return values
  })
  const [values, setValues] = useState(initial)
  const [saved, setSaved] = useState(initial)
  const [errors, setErrors] = useState<Record<string, string>>({})
  const root = useRef<HTMLFormElement>(null)
  const readOnly = row ? !meta.can.change : !meta.can.add
  const changed = useMemo(
    () => meta.form.filter((f) => JSON.stringify(values[f.name]) !== JSON.stringify(saved[f.name]) || values[f.name] instanceof File),
    [meta, values, saved],
  )

  useEffect(() => {
    if (!changed.length) return
    const warn = (event: BeforeUnloadEvent) => event.preventDefault()
    window.addEventListener('beforeunload', warn)
    return () => window.removeEventListener('beforeunload', warn)
  }, [changed.length])

  const mutation = useMutation({
    mutationFn: () => {
      const data: Values = {}
      const files: [string, File][] = []
      for (const f of row ? changed : meta.form) {
        const value = values[f.name]
        if (value instanceof File) files.push([f.name, value])
        else if (f.type !== 'image' || (row && value === null)) {
          const ready = toApi(f, value)
          if (ready !== undefined) data[f.name] = ready
        }
      }
      let body: object = data
      if (files.length) {
        const form = new FormData()
        form.set('_data', JSON.stringify(data))
        for (const [name, file] of files) form.set(name, file)
        body = form
      }
      const path = `/resources/${meta.key}/`
      return row ? write<Row>('PATCH', `${path}${row.id}/`, body) : write<Row>('POST', path, body)
    },
    onSuccess: async (next) => {
      setErrors({})
      const fresh = initialValues(meta, next, {})
      setValues(fresh)
      setSaved(fresh)
      toast(row ? 'Saqlandi' : 'Yaratildi')
      await client.invalidateQueries()
      onSaved(next)
    },
    onError: (error) => {
      const fields = error instanceof ApiError ? error.fields : {}
      setErrors(fields)
      const known = Object.keys(fields).filter((name) => meta.form.some((f) => f.name === name))
      const other = Object.entries(fields).filter(([name]) => !known.includes(name)).map(([, message]) => message)
      toast(known.length && !other.length ? 'Ba’zi maydonlarni tekshiring' : other[0] || error.message, 'error')
      requestAnimationFrame(() => root.current?.querySelector('[data-error]')?.scrollIntoView({ block: 'center', behavior: 'smooth' }))
    },
  })

  const field = (f: FormField) => (
    <FieldRow
      key={f.name}
      field={f}
      value={values[f.name]}
      error={errors[f.name]}
      disabled={readOnly}
      context={{ ...context, taskType: row?._task_type ?? context.taskType }}
      onChange={(value) => {
        setValues((v) => ({ ...v, [f.name]: value }))
        setErrors(({ [f.name]: _, ...rest }) => rest)
      }}
    />
  )
  const hidden = new Set(compact ? Object.keys(preset).filter((name) => isRelation(meta.form.find((f) => f.name === name) ?? ({} as FormField))) : [])
  const visible = meta.form.filter((f) => !hidden.has(f.name))
  const side = compact ? [] : visible.filter(isSide)
  const main = compact ? visible : visible.filter((f) => !isSide(f))

  return (
    <form
      ref={root}
      noValidate
      onSubmit={(event) => {
        event.preventDefault()
        event.stopPropagation()
        const missing = Object.fromEntries(
          meta.form.filter((f) => f.required && f.type !== 'json' && isBlank(values[f.name])).map((f) => [f.name, 'Bu maydonni to‘ldiring.']),
        )
        if (Object.keys(missing).length) {
          setErrors(missing)
          toast('Majburiy maydonlarni to‘ldiring', 'error')
        } else mutation.mutate()
      }}
    >
      <div className={clsx('grid items-start gap-6', side.length > 0 && 'lg:grid-cols-[minmax(0,1fr)_320px]')}>
        {compact ? (
          <div className="grid gap-5 sm:grid-cols-2">{main.map(field)}</div>
        ) : (
          <Card title="Ma’lumotlar">
            <div className="grid gap-5 sm:grid-cols-2">{main.map(field)}</div>
          </Card>
        )}
        {side.length > 0 && (
          <Card title="Ko‘rinish">
            <div className="space-y-5">{side.map(field)}</div>
          </Card>
        )}
      </div>
      {!readOnly && (
        <div className={clsx('flex items-center justify-end gap-3', 'mt-6', !compact && (!row || changed.length > 0) && 'sticky bottom-0 z-10 -mx-1 bg-gray-50/90 px-1 py-4 backdrop-blur-sm dark:bg-gray-900/90')}>
          {changed.length > 0 && row && <span className="muted mr-auto">Saqlanmagan o‘zgarishlar bor</span>}
          {onCancel && <Button variant="outline" onClick={onCancel}>Bekor qilish</Button>}
          <Button type="submit" busy={mutation.isPending} disabled={row !== null && !changed.length}>
            {row ? 'Saqlash' : 'Yaratish'}
          </Button>
        </div>
      )}
    </form>
  )
}

const isBlank = (value: unknown) => value === '' || value === null || value === undefined || (Array.isArray(value) && !value.length)

function FieldRow({ field: f, value, error, disabled, context, onChange }: {
  field: FormField
  value: unknown
  error?: string
  disabled: boolean
  context: Record<string, unknown>
  onChange: (value: unknown) => void
}) {
  const id = useId()
  const help = f.type !== 'json' || !f.widget ? f.help.replace(/<[^>]+>/g, '') : ''
  const common = { id, disabled, 'aria-invalid': !!error, 'aria-describedby': error || help ? `${id}-note` : undefined }
  if (f.type === 'boolean') {
    return (
      <div className="flex items-start justify-between gap-4">
        <div>
          <p className="heading font-medium">{f.label}</p>
          {help && <p className="muted mt-0.5 text-theme-xs">{help}</p>}
          {error && <p data-error className="text-theme-xs text-error-600 dark:text-error-300">{error}</p>}
        </div>
        <Switch label={f.label} checked={Boolean(value)} disabled={disabled} onChange={onChange} />
      </div>
    )
  }
  return (
    <div className={clsx('min-w-0', isWide(f) && 'sm:col-span-2')} data-error={error ? '' : undefined}>
      <label htmlFor={id} className="heading mb-1.5 block font-medium">
        {f.label}
        {f.required && <span className="text-error-500" aria-hidden> *</span>}
      </label>
      {isRelation(f) ? (
        disabled ? (
          <p className="input bg-gray-100 dark:bg-gray-800">{(value as Ref[]).map((v) => v.label).join(', ') || '—'}</p>
        ) : (
          <RelationSelect id={id} relation={f.relation!} multiple={f.type === 'm2m'} value={value as Ref[]} onChange={onChange} invalid={!!error} clearable={!f.required} />
        )
      ) : f.type === 'choice' ? (
        <select {...common} className="input" value={String(value ?? '')} onChange={(e) => onChange(f.choices!.find((c) => String(c.value) === e.target.value)?.value ?? '')}>
          {(!f.required || isBlank(value)) && <option value="">{f.required ? 'Tanlang…' : '—'}</option>}
          {f.choices!.map((c) => <option key={c.value} value={c.value}>{c.label}</option>)}
        </select>
      ) : f.type === 'textarea' ? (
        <textarea {...common} className="input leading-relaxed" rows={String(value ?? '').length > 400 ? 12 : 4} value={String(value ?? '')} onChange={(e) => onChange(e.target.value)} />
      ) : f.type === 'json' ? (
        <JsonField widget={f.widget} value={value} onChange={onChange} disabled={disabled} context={context} />
      ) : f.type === 'image' ? (
        <ImageInput id={id} value={value as string | File | null} disabled={disabled} required={f.required} onChange={onChange} />
      ) : (
        <input
          {...common}
          className="input"
          type={f.type === 'number' || f.type === 'decimal' ? 'number' : 'text'}
          step={f.type === 'decimal' ? 'any' : undefined}
          maxLength={f.widget === 'youtube' ? undefined : (f.max_length ?? undefined)}
          value={String(value ?? '')}
          onChange={(e) => onChange(e.target.value)}
          onBlur={f.widget === 'youtube' ? (e) => onChange(youtubeId(e.target.value)) : undefined}
        />
      )}
      {f.widget === 'youtube' && typeof value === 'string' && /^[\w-]{11}$/.test(value) && (
        <a className="mt-1 inline-block text-theme-xs text-brand-500 hover:underline" href={`https://www.youtube.com/watch?v=${value}`} target="_blank" rel="noreferrer">
          Videoni YouTube’da ochish
        </a>
      )}
      {(error || help) && (
        <p id={`${id}-note`} className={clsx('mt-1 text-theme-xs', error ? 'text-error-600 dark:text-error-300' : 'muted')}>
          {error || help}
        </p>
      )}
    </div>
  )
}

function ImageInput({ id, value, disabled, required, onChange }: {
  id: string
  value: string | File | null
  disabled: boolean
  required: boolean
  onChange: (value: File | null) => void
}) {
  const [preview, setPreview] = useState<string | null>(null)
  useEffect(() => {
    if (!(value instanceof File)) return setPreview(value)
    const url = URL.createObjectURL(value)
    setPreview(url)
    return () => URL.revokeObjectURL(url)
  }, [value])
  return (
    <div>
      <label
        htmlFor={id}
        className={clsx(
          'flex aspect-video w-full max-w-80 items-center justify-center overflow-hidden rounded-xl border border-dashed border-gray-300 bg-gray-50 dark:border-gray-700 dark:bg-gray-900',
          !disabled && 'cursor-pointer hover:border-brand-500',
        )}
        onDragOver={(e) => e.preventDefault()}
        onDrop={(e) => {
          e.preventDefault()
          if (!disabled && e.dataTransfer.files[0]) onChange(e.dataTransfer.files[0])
        }}
      >
        {preview ? (
          <img src={preview} alt="Tanlangan rasm" className="size-full object-contain" />
        ) : (
          <span className="muted flex flex-col items-center gap-2 p-4 text-center text-theme-xs">
            <ImagePlus className="size-6" aria-hidden />
            Rasm tanlang yoki shu yerga tashlang (SVG, PNG, JPG, WEBP)
          </span>
        )}
      </label>
      <input id={id} type="file" accept=".svg,.png,.jpg,.jpeg,.webp" className="sr-only" disabled={disabled} onChange={(e) => { if (e.target.files?.[0]) onChange(e.target.files[0]); e.target.value = '' }} />
      {preview && !disabled && !required && (
        <Button variant="ghost" size="sm" className="mt-1" onClick={() => onChange(null)}>
          <Trash2 className="size-4" /> Rasmni olib tashlash
        </Button>
      )}
    </div>
  )
}
