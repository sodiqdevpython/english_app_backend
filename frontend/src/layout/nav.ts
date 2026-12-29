import {
  Activity, BellRing, BookOpen, Clapperboard, Database, Home, Languages, MessageSquareText, Mic, ServerCog, Settings, TrendingUp, Users,
  Wallet,
  type LucideIcon,
} from 'lucide-react'
import type { Me } from '../lib/types'

export interface NavLinkItem {
  label: string
  to: string
  icon: LucideIcon
  show: (me: Me) => boolean
}
export interface NavGroup {
  label: string
  icon: LucideIcon
  resources: string[]
}

export const MAIN: NavLinkItem[] = [
  { label: 'Bosh sahifa', to: '/', icon: Home, show: () => true },
  { label: 'Foydalanuvchilar', to: '/users', icon: Users, show: (me) => me.can.users },
  { label: 'Speaking tahlili', to: '/speaking', icon: TrendingUp, show: (me) => me.can.speaking },
  { label: 'Xabarlar', to: '/messages', icon: MessageSquareText, show: (me) => me.can.messages },
  { label: 'Bildirishnoma sinovi', to: '/notifications', icon: BellRing, show: (me) => me.can.notify },
  { label: 'Faollik', to: '/activity', icon: Activity, show: (me) => me.can.users && me.can.activity },
  { label: 'Xarajatlar', to: '/costs', icon: Wallet, show: (me) => me.can.costs },
]
export const CONTENT: NavGroup[] = [
  { label: 'Kurslar', icon: BookOpen, resources: ['courses', 'lessons', 'tasks', 'questions', 'categories'] },
  {
    label: 'Speaking',
    icon: Mic,
    resources: ['conversations', 'reports', 'practice-topics', 'practice-phrases', 'ielts-topics', 'ielts-questions', 'topics'],
  },
  { label: 'Lug‘at', icon: Languages, resources: ['entries', 'senses', 'scenarios', 'context-scenes', 'illustrations', 'packs'] },
  { label: 'Shadowing', icon: Clapperboard, resources: ['videos', 'segments'] },
]
export const SYSTEM: NavGroup[] = [
  {
    label: 'O‘quvchi yozuvlari',
    icon: Database,
    resources: [
      'daily-activity', 'enrollments', 'lesson-progress', 'task-attempts', 'user-words', 'review-sessions', 'stories',
      'generation-jobs', 'searches', 'shadowing-sessions', 'shadowing-progress',
    ],
  },
  { label: 'Tizim', icon: ServerCog, resources: ['costs', 'daily-costs', 'messages', 'telegram', 'devices', 'notification-templates', 'audit'] },
]
export const SETTINGS = { label: 'Sozlamalar', to: '/settings', icon: Settings }
