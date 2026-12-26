/** JSON maydonlar uchun qulay tahrirlagichlar: xodim JSON yozmaydi. */
import { ArrowDown, ArrowUp, Code2, Plus, Trash2 } from 'lucide-react'
import { useId, useState, type ReactNode } from 'react'
import { Button } from '../ui/kit'

export interface WidgetProps {
  value: unknown
  onChange: (value: unknown) => void
  disabled?: boolean
  context: Record<string, unknown>
}
type Obj = Record<string, unknown>
const list = (value: unknown): unknown[] => (Array.isArray(value) ? value : [])
const obj = (value: unknown): Obj => (value && typeof value === 'object' && !Array.isArray(value) ? (value as Obj) : {})
const text = (value: unknown) => (typeof value === 'string' ? value : '')
const splitWords = (value: string) => value.split(',').map((w) => w.trim()).filter(Boolean)

function Labeled({ label, children, hint }: { label: string; children: (id: string) => ReactNode; hint?: string }) {
  const id = useId()
  return (
    <div>
      <label htmlFor={id} className="mb-1 block text-theme-xs font-medium">
        {label}
      </label>
      {children(id)}
      {hint && <p className="muted mt-1 text-theme-xs">{hint}</p>}
    </div>
  )
}

/** "goes, went" kabi vergul bilan yoziladigan ro'yxat: yozish paytida vergul yo'qolib qolmasligi uchun matn alohida. */
function WordsInput({ id, value, onChange, disabled }: { id: string; value: unknown; onChange: (v: string[]) => void; disabled?: boolean }) {
  const [draft, setDraft] = useState(() => list(value).join(', '))
  return (
    <input id={id} className="input" value={draft} disabled={disabled} onChange={(e) => { setDraft(e.target.value); onChange(splitWords(e.target.value)) }} />
  )
}

function useRows<T>(value: unknown, onChange: (v: unknown) => void) {
  const rows = list(value) as T[]
  return {
    rows,
    set: (i: number, row: T) => onChange(rows.map((r, n) => (n === i ? row : r))),
    add: (row: T) => onChange([...rows, row]),
    remove: (i: number) => onChange(rows.filter((_, n) => n !== i)),
    move: (i: number, by: number) => {
      const next = [...rows]
      ;[next[i], next[i + by]] = [next[i + by], next[i]]
      onChange(next)
    },
  }
}

export function StringList({ value, onChange, disabled }: WidgetProps) {
  const { rows, set, add, remove, move } = useRows<string>(value, onChange)
  return (
    <div className="space-y-2">
      {rows.map((row, i) => (
        <div key={i} className="flex items-center gap-1">
          <input className="input" aria-label={`${i + 1}-band`} value={text(row)} disabled={disabled} onChange={(e) => set(i, e.target.value)} />
          {!disabled && (
            <>
              <Button variant="ghost" size="icon" aria-label="Yuqoriga" disabled={i === 0} onClick={() => move(i, -1)}><ArrowUp className="size-4" /></Button>
              <Button variant="ghost" size="icon" aria-label="Pastga" disabled={i === rows.length - 1} onClick={() => move(i, 1)}><ArrowDown className="size-4" /></Button>
              <Button variant="ghost" size="icon" aria-label="O‘chirish" onClick={() => remove(i)}><Trash2 className="size-4" /></Button>
            </>
          )}
        </div>
      ))}
      {!disabled && <Button variant="outline" size="sm" onClick={() => add('')}><Plus className="size-4" /> Qo‘shish</Button>}
    </div>
  )
}

function Block({ title, onRemove, children }: { title: string; onRemove?: () => void; children: ReactNode }) {
  return (
    <fieldset className="rounded-xl border border-gray-200 p-4 dark:border-gray-700">
      <div className="mb-3 flex items-center justify-between">
        <span className="heading text-theme-sm font-medium">{title}</span>
        {onRemove && <Button variant="ghost" size="icon" aria-label={`${title}ni o‘chirish`} onClick={onRemove}><Trash2 className="size-4" /></Button>}
      </div>
      <div className="grid gap-3 sm:grid-cols-2">{children}</div>
    </fieldset>
  )
}

export function Examples({ value, onChange, disabled }: WidgetProps) {
  const { rows, set, add, remove } = useRows<Obj>(value, onChange)
  return (
    <div className="space-y-3">
      {rows.map((row, i) => (
        <Block key={i} title={`${i + 1}-misol`} onRemove={disabled ? undefined : () => remove(i)}>
          <div className="sm:col-span-2">
            <Labeled label="Gap (inglizcha)">{(id) => <input id={id} className="input" value={text(row.text)} disabled={disabled} onChange={(e) => set(i, { ...row, text: e.target.value })} />}</Labeled>
          </div>
          <Labeled label="Ajratiladigan so‘z">{(id) => <input id={id} className="input" value={text(row.highlight)} disabled={disabled} onChange={(e) => set(i, { ...row, highlight: e.target.value })} />}</Labeled>
          <Labeled label="Tarjima">{(id) => <input id={id} className="input" value={text(row.translation_uz)} disabled={disabled} onChange={(e) => set(i, { ...row, translation_uz: e.target.value })} />}</Labeled>
        </Block>
      ))}
      {!disabled && <Button variant="outline" size="sm" onClick={() => add({ text: '', highlight: '', translation_uz: '' })}><Plus className="size-4" /> Misol qo‘shish</Button>}
    </div>
  )
}

const FILL_GAP: [string, string, boolean?][] = [
  ['before', 'Bo‘sh joydan oldingi matn'], ['after', 'Bo‘sh joydan keyingi matn'],
  ['full_sentence', 'To‘liq to‘g‘ri gap', true], ['hint_uz', 'Yordam (ishora)', true],
  ['correct_feedback_uz', 'To‘g‘ri javobdagi izoh', true], ['wrong_feedback_uz', 'Noto‘g‘ri javobdagi izoh', true],
  ['reveal_title_uz', 'Javob ko‘rsatilgandagi sarlavha'], ['reveal_explanation_uz', 'Javob tushuntirishi', true],
]
export function emptyQuestion(taskType: unknown): Obj {
  if (taskType !== 'fill_gaps') return { prompt: '', options: ['', '', '', ''], correct_index: 0, explanation_uz: '' }
  return {
    ...Object.fromEntries(FILL_GAP.map(([name]) => [name, ''])),
    topic_tag: '', accepted_answers: [], full_sentence_bold: [], match: 'case_insensitive_trim',
  }
}

export function Question({ value, onChange, disabled, context }: WidgetProps) {
  const content = obj(value)
  const fillGap = 'accepted_answers' in content || 'before' in content || (!('options' in content) && context.taskType === 'fill_gaps')
  const set = (name: string, next: unknown) => onChange({ ...content, [name]: next })
  const radio = useId()
  if (fillGap) {
    return (
      <div className="grid gap-4 sm:grid-cols-2">
        <p className="rounded-lg bg-gray-50 px-4 py-3 sm:col-span-2 dark:bg-white/5">
          {text(content.before)}
          <b className="mx-1 rounded bg-brand-50 px-2 py-0.5 text-brand-600 dark:bg-brand-500/15 dark:text-brand-300">{text(list(content.accepted_answers)[0]) || '___'}</b>
          {text(content.after)}
        </p>
        <Labeled label="Qabul qilinadigan javoblar" hint="Bir nechta bo‘lsa vergul bilan ajrating.">
          {(id) => <WordsInput id={id} value={content.accepted_answers} disabled={disabled} onChange={(v) => set('accepted_answers', v)} />}
        </Labeled>
        <Labeled label="To‘liq gapda ajratiladigan so‘zlar" hint="Vergul bilan.">
          {(id) => <WordsInput id={id} value={content.full_sentence_bold} disabled={disabled} onChange={(v) => set('full_sentence_bold', v)} />}
        </Labeled>
        {FILL_GAP.map(([name, label, wide]) => (
          <div key={name} className={wide ? 'sm:col-span-2' : ''}>
            <Labeled label={label}>{(id) => <input id={id} className="input" value={text(content[name])} disabled={disabled} onChange={(e) => set(name, e.target.value)} />}</Labeled>
          </div>
        ))}
        <Labeled label="Mavzu belgisi (ixtiyoriy)">{(id) => <input id={id} className="input" value={text(content.topic_tag)} disabled={disabled} onChange={(e) => set('topic_tag', e.target.value)} />}</Labeled>
      </div>
    )
  }
  const options = list(content.options) as string[]
  const correct = Number(content.correct_index ?? 0)
  return (
    <div className="space-y-4">
      <Labeled label="Savol">{(id) => <textarea id={id} rows={2} className="input" value={text(content.prompt)} disabled={disabled} onChange={(e) => set('prompt', e.target.value)} />}</Labeled>
      <fieldset>
        <legend className="mb-2 text-theme-xs font-medium">Variantlar — to‘g‘risini belgilang</legend>
        <div className="space-y-2">
          {options.map((option, i) => (
            <div key={i} className="flex items-center gap-2">
              <input type="radio" name={radio} className="size-4 accent-brand-500" aria-label={`${String.fromCharCode(65 + i)} to‘g‘ri javob`} checked={correct === i} disabled={disabled} onChange={() => set('correct_index', i)} />
              <span className="muted w-4 text-center font-medium">{String.fromCharCode(65 + i)}</span>
              <input className="input" aria-label={`${String.fromCharCode(65 + i)} variant`} value={option} disabled={disabled} onChange={(e) => set('options', options.map((o, n) => (n === i ? e.target.value : o)))} />
              {!disabled && options.length > 2 && (
                <Button variant="ghost" size="icon" aria-label="Variantni o‘chirish" onClick={() => onChange({ ...content, options: options.filter((_, n) => n !== i), correct_index: correct > i ? correct - 1 : correct === i ? 0 : correct })}>
                  <Trash2 className="size-4" />
                </Button>
              )}
            </div>
          ))}
        </div>
        {!disabled && options.length < 6 && <Button variant="outline" size="sm" className="mt-2" onClick={() => set('options', [...options, ''])}><Plus className="size-4" /> Variant</Button>}
      </fieldset>
      <Labeled label="Izoh (javobdan keyin)">{(id) => <textarea id={id} rows={2} className="input" value={text(content.explanation_uz)} disabled={disabled} onChange={(e) => set('explanation_uz', e.target.value)} />}</Labeled>
    </div>
  )
}

export function Notes({ value, onChange, disabled }: WidgetProps) {
  const notes = obj(value)
  const update = (part: 'rules' | 'examples', rows: unknown) => {
    const next = { ...notes, [part]: rows }
    onChange(list(next.rules).length || list(next.examples).length ? next : {})
  }
  const rules = useRows<Obj>(notes.rules, (v) => update('rules', v))
  const examples = useRows<Obj>(notes.examples, (v) => update('examples', v))
  return (
    <div className="space-y-5">
      <div className="space-y-3">
        <p className="heading font-medium">Qoidalar</p>
        {rules.rows.map((rule, i) => {
          const example = obj(rule.example)
          // Misol bo'sh qoldirilsa "example" umuman yuborilmaydi (server bo'sh misolni qabul qilmaydi)
          const setExample = (next: Obj) => {
            const { example: _, ...rest } = rule
            rules.set(i, text(next.text) ? { ...rest, example: { ...next, bold: list(next.bold) } } : rest)
          }
          return (
            <Block key={i} title={`${i + 1}-qoida`} onRemove={disabled ? undefined : () => rules.remove(i)}>
              <Labeled label="Kim / nima">{(id) => <input id={id} className="input" value={text(rule.label)} disabled={disabled} onChange={(e) => rules.set(i, { ...rule, label: e.target.value })} />}</Labeled>
              <Labeled label="Qoida">{(id) => <input id={id} className="input" value={text(rule.rule_uz)} disabled={disabled} onChange={(e) => rules.set(i, { ...rule, rule_uz: e.target.value })} />}</Labeled>
              <Labeled label="Ajratiladigan qismi (ixtiyoriy)">
                {(id) => <input id={id} className="input" value={text(rule.accent)} disabled={disabled} onChange={(e) => {
                  const { accent: _, ...rest } = rule
                  rules.set(i, e.target.value ? { ...rest, accent: e.target.value } : rest)
                }} />}
              </Labeled>
              <Labeled label="Misol gap (ixtiyoriy)">{(id) => <input id={id} className="input" value={text(example.text)} disabled={disabled} onChange={(e) => setExample({ ...example, text: e.target.value })} />}</Labeled>
              {text(example.text) && (
                <Labeled label="Misolda ajratiladigan so‘zlar" hint="Vergul bilan.">{(id) => <WordsInput id={id} value={example.bold} disabled={disabled} onChange={(bold) => setExample({ ...example, bold })} />}</Labeled>
              )}
            </Block>
          )
        })}
        {!disabled && <Button variant="outline" size="sm" onClick={() => rules.add({ label: '', rule_uz: '' })}><Plus className="size-4" /> Qoida qo‘shish</Button>}
      </div>
      <div className="space-y-3">
        <p className="heading font-medium">Misollar</p>
        {examples.rows.map((example, i) => {
          const sentence = text(example.text)
          const tokens = list(example.tokens) as { start: number; end: number; text: string; sense_id: number | null }[]
          // So'zlar matndagi o'rni bilan saqlanadi: gap yoki so'z o'zgarsa o'rinlar qayta topiladi
          const tokenize = (next: string, words: string[]) =>
            words.flatMap((word) => {
              const start = next.toLowerCase().indexOf(word.toLowerCase())
              if (start < 0) return []
              const old = tokens.find((t) => t.text.toLowerCase() === word.toLowerCase())
              return [{ start, end: start + word.length, text: next.slice(start, start + word.length), sense_id: old?.sense_id ?? null }]
            })
          return (
            <Block key={i} title={`${i + 1}-misol`} onRemove={disabled ? undefined : () => examples.remove(i)}>
              <div className="sm:col-span-2">
                <Labeled label="Gap">{(id) => <input id={id} className="input" value={sentence} disabled={disabled} onChange={(e) => examples.set(i, { ...example, text: e.target.value, tokens: tokenize(e.target.value, tokens.map((t) => t.text)) })} />}</Labeled>
              </div>
              <div className="sm:col-span-2">
                <Labeled label="Bosiladigan so‘zlar" hint="Vergul bilan. Gapda uchramagan so‘z saqlanmaydi.">
                  {(id) => <WordsInput id={id} value={tokens.map((t) => t.text)} disabled={disabled} onChange={(words) => examples.set(i, { ...example, tokens: tokenize(sentence, words) })} />}
                </Labeled>
              </div>
            </Block>
          )
        })}
        {!disabled && <Button variant="outline" size="sm" onClick={() => examples.add({ text: '', tokens: [] })}><Plus className="size-4" /> Misol qo‘shish</Button>}
      </div>
    </div>
  )
}

export function JsonEditor({ value, onChange, disabled }: WidgetProps) {
  const [draft, setDraft] = useState(() => JSON.stringify(value ?? null, null, 2))
  const [bad, setBad] = useState(false)
  return (
    <div>
      <textarea
        rows={12}
        spellCheck={false}
        aria-label="JSON"
        aria-invalid={bad}
        className="input font-mono text-theme-xs"
        value={draft}
        disabled={disabled}
        onChange={(e) => {
          setDraft(e.target.value)
          try {
            onChange(JSON.parse(e.target.value))
            setBad(false)
          } catch {
            setBad(true)
          }
        }}
      />
      {bad && <p className="mt-1 text-theme-xs text-error-600 dark:text-error-300">JSON noto‘g‘ri yozilgan — oxirgi to‘g‘ri holati saqlanadi.</p>}
    </div>
  )
}

const WIDGETS: Record<string, (props: WidgetProps) => ReactNode> = {
  string_list: StringList, examples: Examples, question: Question, notes: Notes,
}

export function JsonField({ widget, ...props }: WidgetProps & { widget: string | null }) {
  const [raw, setRaw] = useState(false)
  const Friendly = widget ? WIDGETS[widget] : undefined
  if (!Friendly) return <JsonEditor {...props} />
  return (
    <div>
      {raw ? <JsonEditor {...props} /> : <Friendly {...props} />}
      <button type="button" onClick={() => setRaw(!raw)} className="muted mt-2 inline-flex items-center gap-1 text-theme-xs hover:text-brand-500">
        <Code2 className="size-3.5" /> {raw ? 'Oddiy ko‘rinish' : 'JSON ko‘rinishi'}
      </button>
    </div>
  )
}
