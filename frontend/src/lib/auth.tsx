import { useQueryClient } from '@tanstack/react-query'
import { createContext, use, useEffect, useMemo, useState, type ReactNode } from 'react'
import { ApiError, get, session, tokens, write } from './api'
import type { Me } from './types'

interface Auth {
  me: Me | null
  loading: boolean
  error: string | null
  login: (username: string, password: string) => Promise<void>
  logout: () => void
  retry: () => void
}
const AuthContext = createContext<Auth | null>(null)

export function AuthProvider({ children }: { children: ReactNode }) {
  const client = useQueryClient()
  const [me, setMe] = useState<Me | null>(null)
  const [loading, setLoading] = useState(() => tokens.get() !== null)
  const [error, setError] = useState<string | null>(null)
  const [attempt, setAttempt] = useState(0)

  useEffect(() => {
    if (!tokens.get()) return
    let cancelled = false
    setLoading(true)
    setError(null)
    get<Me>('/me/')
      .then((value) => !cancelled && setMe(value))
      .catch((reason) => {
        if (cancelled) return
        // Server o'chiq bo'lsa sessiya yo'qolmaydi; faqat huquq bo'lmasa chiqariladi
        if (reason instanceof ApiError && (reason.status === 401 || reason.status === 403)) tokens.set(null)
        else setError((reason as Error).message)
      })
      .finally(() => !cancelled && setLoading(false))
    return () => {
      cancelled = true
    }
  }, [attempt])

  const value = useMemo<Auth>(() => {
    const logout = () => {
      tokens.set(null)
      client.clear()
      setMe(null)
    }
    session.onExpired = logout
    return {
      me,
      loading,
      error,
      logout,
      retry: () => setAttempt((n) => n + 1),
      async login(username, password) {
        const data = await write<{ access: string; refresh: string; user: Me }>('POST', '/login/', { username, password })
        tokens.set({ access: data.access, refresh: data.refresh })
        setError(null)
        setMe(data.user)
      },
    }
  }, [me, loading, error, client])

  return <AuthContext value={value}>{children}</AuthContext>
}

export function useAuth(): Auth {
  const value = use(AuthContext)
  if (!value) throw new Error('AuthProvider yo‘q')
  return value
}
/** Faqat kirgan foydalanuvchi ko'radigan sahifalarda. */
export function useMe(): Me {
  const { me } = useAuth()
  if (!me) throw new Error('Kirilmagan')
  return me
}
