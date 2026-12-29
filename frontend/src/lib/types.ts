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
  can: Record<'users' | 'add_users' | 'activity' | 'costs' | 'speaking' | 'dictionary' | 'messages' | 'send' | 'notify', boolean>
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
  chart: boolean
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
export interface Person {
  id: Id
  username: string
  name: string
}
export type Trend = 'up' | 'flat' | 'down'
/** Avval → hozir. `trend` yaxshilanishni bildiradi: xato kamaysa ham "up". */
export interface Change {
  before: number
  now: number
  delta: number
  trend: Trend
}
export interface Overview {
  days: number
  kpi: Record<'users' | 'signups' | 'active_users' | 'speaking_minutes' | 'speakers' | 'conversations' | 'band', Metric> & { cost?: Metric }
  online: number
  audience: { dau: number; wau: number; mau: number }
  series: (DayPoint & { active: number; signups: number; conversations: number; speakers: number; talk: Record<string, number> })[]
  kinds: { value: string; label: string }[]
  attention: { failed_reports: number; pending_reports: number; draft_words: number; lessons_without_video: number }
}
export interface Totals {
  minutes: number
  conversations: number
  learners: number
  band: number | null
}
export interface Leaders {
  range: string
  now: Totals
  previous: Totals
  learners: (Person & { minutes: number; conversations: number; live: boolean; band: number | null; usual: Change | null })[]
}
export interface Growth {
  days: number
  counts: Record<Trend, number>
  unrated: number
  up: (Person & Change)[]
  down: (Person & Change)[]
  stopped: (Person & { minutes: number; last_at: string; band: number | null })[]
  stopped_count: number
}
export interface Mistake {
  kind: 'replace' | 'missing' | 'extra'
  wrong: string
  right: string
  n: number
  original: string
  corrected: string
  explanation: string
}
export const CRITERIA = [
  { key: 'coherence', label: 'Bog‘lanish', color: 'var(--chart-1)' },
  { key: 'lexical', label: 'So‘z boyligi', color: 'var(--chart-2)' },
  { key: 'grammar', label: 'Grammatika', color: 'var(--chart-3)' },
] as const
export type Criterion = (typeof CRITERIA)[number]['key']
type Bands = Record<Criterion | 'band', number | null>
interface TopicStat {
  id: Id
  title: string
  part: number
  n: number
  learners: number
  band: number | null
}
export interface SpeakingStats {
  days: number
  now: Totals
  previous: Totals
  answer_seconds: number | null
  answers: number
  criteria: (Bands & { date: string; n: number })[]
  bands: { band: number; now: number; previous: number }[]
  hours: { day: number; hour: number; minutes: number; n: number }[]
  kinds: { kind: string; label: string; minutes: number; n: number; band: number | null }[]
  parts: { part: number; band: number; n: number }[]
  topics: TopicStat[]
  hardest: TopicStat[]
  mistakes: { reports: number; types: { type: string; n: number }[]; patterns: (Mistake & { learners: number })[] }
  effect: { low: number; high: number | null; n: number; delta: number | null }[]
  funnel: { key: string; n: number }[]
  growth: Growth
}
interface PeriodStats {
  minutes: number
  conversations: number
  days: number
  words: number
  new_words: number
  band: number | null
}
export interface UserSpeaking {
  days: number
  total_conversations: number
  first_at: string | null
  last_at: string | null
  current_band: number | null
  best: { band: number; conversation: Id; at: string; title: string } | null
  longest: { seconds: number; conversation: Id; at: string } | null
  standing: { band: number | null; minutes: number | null }
  now: PeriodStats
  previous: PeriodStats | null
  growth: ({ size: number; before: [string, string]; now: [string, string]; band: Change } & Record<
    Criterion | 'pace' | 'answer_words' | 'error_rate', Change | null>) | null
  conversations: (Bands & { id: Id; at: string; title: string; kind: string; seconds: number; words: number; errors: number })[]
  series: {
    date: string
    minutes: number
    conversations: number
    band: number | null
    vocabulary: number
    pace: number | null
    answer_words: number | null
    error_rate: number | null
  }[]
  focus: {
    kinds: { kind: string; label: string; minutes: number; n: number; band: number | null }[]
    parts: { part: number; minutes: number }[]
    topics: { title: string; n: number; band: number | null }[]
    topics_count: number
    hours: { hour: number; minutes: number }[]
  }
  mistakes: {
    types: { type: string; n: number }[]
    repeating: (Mistake & { before: number; now: number })[]
    fixed: (Mistake & { before: number; now: number })[]
  }
  vocabulary: { total: number; strong: string[]; strong_count: number }
}
export interface Message {
  id: Id
  direction: 'in' | 'out'
  channel: 'bot' | 'app'
  text: string
  status: 'queued' | 'sent' | 'failed' | 'received'
  status_label: string
  error: string
  at: string
  sender: string | null
}
export interface Conversation {
  user: Person
  bot: boolean
  unread: number
  results: Message[]
}
export type Thread = Person & { unread: number; last: Message }
export type ResourceChart =
  | { kind: 'top'; label: string; items: { id: Id; label: string; value: number }[] }
  | {
      kind: 'days'
      unit: 'count' | 'minutes' | 'usd'
      label: string
      field: string
      total: number
      days: { date: string; value: number }[]
      items: { id: string; label: string; value: number }[]
    }
interface Spending {
  key: string
  usd: number
  calls: number
}
export interface Costs {
  days: number
  total: number
  previous: number
  calls: number
  failed: number
  chat_ms: number
  tokens: { input: number; output: number; cached_percent: number | null }
  per_minute: number | null
  per_conversation: number | null
  per_learner: number | null
  series: { date: string; usd: number; calls: number }[]
  purposes: Spending[]
  models: Spending[]
  users: (Person & { usd: number; calls: number })[]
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
  speaking_today: number
  speaking_7d: number
  speaking: number
  minutes_7d: number
  minutes: number
  conversations: number
  words: number
  cost: number
  // Faqat ro'yxatda
  band?: number | null
  growth?: Change | null
  bands?: number[]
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
  words: number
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
  usual_band: number | null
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

/** 3000 ta eng zarur so'zning lug'atga qo'shilib borishi */
export interface DictionaryProgress {
  target: number
  added: number
  total: number
  complete: boolean
  last_hour: number
  senses: number
  images: number
  bands: { band: number; label: string; target: number; added: number }[]
  latest: { id: number; word: string; meaning: string; image: string | null }[]
}

export type NotifyKind = 'vocab_due' | 'word_ready' | 'report_first' | 'report_up' | 'report_same' | 'report_down'
export interface NotifyText {
  title: string
  body: string
}
export interface NotifyPreview {
  user: Ref
  kind: NotifyKind
  kind_label: string
  template_id: Id | null
  uz: NotifyText
  en: NotifyText
  sample: boolean
  data: Record<string, string>
  devices: { count: number; langs: ('uz' | 'en')[] }
  fcm_configured: boolean
}
export interface NotifyResult {
  sent: number
  failed: number
  devices: number
  reason: '' | 'no_devices' | 'fcm_not_configured' | 'fcm_error' | 'send_failed'
}
