export type Id = number
export interface Ref {
  id: Id
  label: string
}
export interface Me {
  id: Id
  username: string
  name: string
  is_superuser: boolean
  can: { users: boolean; add_users: boolean; activity: boolean; costs: boolean }
  options: { levels: string[]; interests: string[] }
}
export interface Page<T> {
  count: number
  page: number
  pages: number
  page_size: number
  results: T[]
}
export interface Can {
  view: boolean
  add: boolean
  change: boolean
  delete: boolean
}
export interface ResourceInfo {
  key: string
  label: string
  group: string
  singleton: boolean
  can: Can
}
export type FieldType =
  | 'text' | 'textarea' | 'number' | 'decimal' | 'boolean' | 'datetime' | 'date' | 'json' | 'image' | 'choice' | 'fk'
  | 'm2m' | 'band'
export interface Choice {
  value: string | number
  label: string
}
export interface Column {
  name: string
  label: string
  type: FieldType
  sortable?: boolean
  choices?: Choice[]
  relation?: string | null
}
export interface FormField extends Column {
  required: boolean
  nullable: boolean
  help: string
  default: unknown
  max_length: number | null
  widget: string | null
}
export interface Meta {
  key: string
  label: string
  singular: string
  group: string
  singleton: boolean
  seeded: boolean
  searchable: boolean
  can: Can
  columns: Column[]
  form: FormField[]
  readonly: Column[]
  filters: Column[]
  children: { resource: string; field: string; label: string }[]
  actions: { key: string; label: string; confirm: string; tone: 'default' | 'danger' }[]
}
export type Row = { id: Id; _label: string } & Record<string, unknown>

export const MODULES = [
  { key: 'speaking', label: 'Speaking', color: 'var(--chart-1)' },
  { key: 'lesson_video', label: 'Dars videosi', color: 'var(--chart-2)' },
  { key: 'task', label: 'Topshiriqlar', color: 'var(--chart-3)' },
  { key: 'vocab', label: 'Lug‘at', color: 'var(--chart-4)' },
  { key: 'shadowing', label: 'Shadowing', color: 'var(--chart-5)' },
] as const
export type ModuleKey = (typeof MODULES)[number]['key']

export interface Metric {
  value: number | null
  previous: number | null
}
export type DayPoint = Record<ModuleKey, number> & { date: string }
export interface Overview {
  days: number
  kpi: Record<'users' | 'signups' | 'active_users' | 'minutes' | 'conversations' | 'band', Metric> & { cost?: Metric }
  online: number
  audience: { dau: number; wau: number; mau: number }
  series: (DayPoint & { active: number; signups: number; conversations: number })[]
  levels: { level: string; n: number }[]
  kinds: { kind: string; label: string; n: number }[]
  top_users: { id: Id; username: string; name: string; minutes: number; active_days: number }[]
  content: { courses: number; lessons: number; words: number; videos: number }
  attention: { failed_reports: number; pending_reports: number; draft_words: number; lessons_without_video: number }
  services: { name: string; is_up: boolean; last_check: string | null; down_since: string | null; last_error: string }[]
}
export interface Costs {
  days: number
  total: number
  stt: number
  llm: number
  previous: number
  calls: number
  failed: number
  audio_minutes: number
  stt_ms: number
  llm_ms: number
  series: { date: string; stt: number; llm: number; calls: number }[]
  purposes: { purpose: string; kind: string; usd: number; calls: number }[]
  models: { provider: string; model: string; usd: number; calls: number }[]
  users: { id: Id; username: string; name: string; usd: number; calls: number }[]
}
export interface FeedItem {
  key: string
  kind: string
  label: string
  object_id: Id
  at: string
  title: string
  info: string
  user: { id: Id; username: string; name: string }
}
export interface Feed {
  results: FeedItem[]
  next: string | null
  kinds: Choice[]
}
export interface UserRow {
  id: Id
  username: string
  first_name: string
  last_name: string
  email: string
  is_active: boolean
  is_staff: boolean
  is_superuser: boolean
  is_premium: boolean
  date_joined: string
  last_seen: string | null
  online: boolean
  level: string | null
  telegram: { id: number; username: string; first_name: string } | null
  minutes_7d: number
  minutes: number
  conversations: number
  words: number
  cost: number
}
export interface UserDetail extends UserRow {
  last_login: string | null
  has_password: boolean
  profile: { level: string; daily_goal_minutes: number; interests: string[]; timezone: string }
  streak: number
  goal: { today_minutes: number; goal_minutes: number; percent: number }
  speaking_limit: { used_minutes: number; limit_minutes: number }
  today: string
  totals: {
    minutes: number
    active_days: number
    lessons: number
    words_reviewed: number
    modules: Record<ModuleKey, number>
    conversations: number
    band_avg: number | null
    bands: { conversation_id: Id; overall_band: number; at: string }[]
    words: number
    attempts: number
    attempts_passed: number
    shadowing_sessions: number
    cost_usd: number
  }
  activity: (DayPoint & { minutes: number; lessons: number; words: number })[]
  can: { change: boolean; delete: boolean }
}
export interface Turn {
  id: Id
  order: number
  role: 'user' | 'ai'
  part: number
  text: string
  verbatim: string
  has_audio: boolean
  audio_seconds: number
  stt_provider: string
  stt_ms: number | null
  ai_ms: number | null
  at: string
}
export interface ReportContent {
  summary_uz?: string
  criteria?: { key: string; band: number; comment_uz?: string }[]
  parts?: { part: number; band: number; comment_uz?: string }[]
  errors?: { type: string; turn_order: number; original: string; corrected: string; explanation_uz: string }[]
  [key: string]: unknown
}
export interface ConversationDetail {
  id: Id
  user: Ref
  title: string
  kind: string
  kind_label: string
  mode: string
  status: string
  status_label: string
  started_at: string
  ended_at: string | null
  audio_seconds: number
  error_message: string
  focus_notes: string
  cost_usd: number
  turns: Turn[]
  report: {
    overall_band: number | null
    estimated_level: string
    model: string
    created_at: string
    content: ReportContent
  } | null
  can: { change: boolean; delete: boolean }
}
