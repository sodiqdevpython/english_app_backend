import type { SpeakingStats, UserSpeaking } from './types'
import { CRITERIA } from './types'

export const ERROR_TYPES: Record<string, string> = { grammar: 'Grammatika', vocabulary: 'Lug‘at', word_choice: 'So‘z tanlash' }
export const KIND_COLORS: Record<string, string> = { free: 'var(--chart-1)', ielts: 'var(--chart-2)', topic: 'var(--chart-3)' }
export const MEDALS = ['🥇', '🥈', '🥉']

/** Eng ko'p gapiriladigan hafta kuni va soat. */
export function peak(hours: SpeakingStats['hours']) {
  return hours.reduce<SpeakingStats['hours'][number] | null>((best, h) => (!best || h.minutes > best.minutes ? h : best), null)
}

/** Kuchli va zaif mezon (hozirgi holat bo'yicha). */
export function extremes(growth: UserSpeaking['growth']) {
  const known = growth ? CRITERIA.flatMap((c) => (growth[c.key] ? [{ ...c, now: growth[c.key]!.now }] : [])) : []
  if (known.length < 2) return null
  known.sort((a, b) => b.now - a.now)
  const strong = known[0], weak = known[known.length - 1]
  return strong.now - weak.now >= 0.2 ? { strong, weak } : null
}
