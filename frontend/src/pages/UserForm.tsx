import { useMutation, useQueryClient } from '@tanstack/react-query'
import { useId, useState, type ReactNode } from 'react'
import { ApiError, write } from '../lib/api'
import { useMe } from '../lib/auth'
import type { UserDetail } from '../lib/types'
import { Button, Modal, Switch, useFeedback } from '../ui/kit'

function Row({ label, error, children }: { label: string; error?: string; children: (id: string) => ReactNode }) {
  const id = useId()
  return (
    <div>
      <label htmlFor={id} className="heading mb-1.5 block font-medium">{label}</label>
      {children(id)}
      {error && <p className="mt-1 text-theme-xs text-error-600 dark:text-error-300">{error}</p>}
    </div>
  )
}

/** Foydalanuvchi yaratish (`user` yo'q) yoki tahrirlash. Faqat o'zgargan maydonlar yuboriladi. */
export function UserForm({ user, onClose, onSaved }: {
  user?: UserDetail
  onClose: () => void
  onSaved?: (user: UserDetail) => void
}) {
  const me = useMe()
  const client = useQueryClient()
  const { toast } = useFeedback()
  const [initial] = useState(() => ({
    username: user?.username ?? '', first_name: user?.first_name ?? '', last_name: user?.last_name ?? '',
    email: user?.email ?? '', password: '', level: user?.profile.level ?? 'A2',
    daily_goal_minutes: String(user?.profile.daily_goal_minutes ?? 20), interests: user?.profile.interests ?? [],
    is_premium: user?.is_premium ?? false, is_active: user?.is_active ?? true, is_staff: user?.is_staff ?? false,
    is_superuser: user?.is_superuser ?? false,
  }))
  const [form, setForm] = useState(initial)
  const [errors, setErrors] = useState<Record<string, string>>({})
  const set = (patch: Partial<typeof form>) => setForm((f) => ({ ...f, ...patch }))
  const save = useMutation({
    mutationFn: () => {
      const data = Object.fromEntries(
        Object.entries(form).filter(([name, value]) =>
          name === 'password' ? value : !user || JSON.stringify(value) !== JSON.stringify(initial[name as keyof typeof initial])),
      ) as Record<string, unknown>
      if (!me.is_superuser && !user) for (const flag of ['is_staff', 'is_superuser']) delete data[flag]
      return write<UserDetail>(user ? 'PATCH' : 'POST', user ? `/users/${user.id}/` : '/users/', data)
    },
    onSuccess: async (saved) => {
      toast(user ? 'Saqlandi' : 'Foydalanuvchi yaratildi')
      await client.invalidateQueries()
      onClose()
      onSaved?.(saved)
    },
    onError: (error) => {
      const fields = error instanceof ApiError ? error.fields : {}
      setErrors(fields)
      toast(Object.values(fields)[0] ?? error.message, 'error')
    },
  })
  const input = (name: 'username' | 'first_name' | 'last_name' | 'email', label: string, type = 'text') => (
    <Row label={label} error={errors[name]}>
      {(id) => <input id={id} type={type} className="input" autoComplete="off" value={form[name]} onChange={(e) => set({ [name]: e.target.value })} />}
    </Row>
  )
  const flag = (name: 'is_premium' | 'is_active' | 'is_staff' | 'is_superuser', label: string, hint: string) => (
    <div className="flex items-center justify-between gap-4 py-3">
      <span>
        <span className="heading block font-medium">{label}</span>
        <span className="muted text-theme-xs">{hint}</span>
      </span>
      <Switch label={label} checked={form[name]} onChange={(value) => set({ [name]: value })} />
    </div>
  )
  return (
    <Modal
      open
      onClose={onClose}
      title={user ? 'Foydalanuvchini tahrirlash' : 'Yangi foydalanuvchi'}
      footer={
        <>
          <Button variant="outline" onClick={onClose}>Bekor qilish</Button>
          <Button type="submit" form="user-form" busy={save.isPending}>{user ? 'Saqlash' : 'Yaratish'}</Button>
        </>
      }
    >
      <form id="user-form" className="space-y-5" onSubmit={(e) => { e.preventDefault(); save.mutate() }}>
        <div className="grid gap-5 sm:grid-cols-2">
          {input('first_name', 'Ism')}
          {input('last_name', 'Familiya')}
          {input('username', 'Username')}
          {input('email', 'Email', 'email')}
          <Row label={user ? 'Yangi parol' : 'Parol'} error={errors.password}>
            {(id) => <input id={id} type="password" className="input" autoComplete="new-password" placeholder={user ? 'O‘zgartirmaslik uchun bo‘sh qoldiring' : 'Kamida 6 belgi'} value={form.password} onChange={(e) => set({ password: e.target.value })} />}
          </Row>
          <Row label="Daraja" error={errors.level}>
            {(id) => <select id={id} className="input" value={form.level} onChange={(e) => set({ level: e.target.value })}>{me.options.levels.map((l) => <option key={l}>{l}</option>)}</select>}
          </Row>
          <Row label="Kunlik maqsad (daqiqa)" error={errors.daily_goal_minutes}>
            {(id) => <input id={id} type="number" min={1} max={600} className="input" value={form.daily_goal_minutes} onChange={(e) => set({ daily_goal_minutes: e.target.value })} />}
          </Row>
        </div>
        <fieldset>
          <legend className="heading mb-2 font-medium">Qiziqishlar</legend>
          <div className="flex flex-wrap gap-2">
            {me.options.interests.map((interest) => {
              const on = form.interests.includes(interest)
              return (
                <Button key={interest} size="sm" variant={on ? 'primary' : 'outline'} aria-pressed={on} onClick={() => set({ interests: on ? form.interests.filter((i) => i !== interest) : [...form.interests, interest] })}>
                  {interest}
                </Button>
              )
            })}
          </div>
        </fieldset>
        <div className="divide-y divide-gray-100 dark:divide-gray-800">
          {flag('is_premium', 'Premium', 'Premium imkoniyatlar ochiladi')}
          {user?.id !== me.id && flag('is_active', 'Akkaunt faol', 'O‘chirilsa ilovaga kira olmaydi')}
          {me.is_superuser && user?.id !== me.id && (
            <>
              {flag('is_staff', 'Xodim', 'Boshqaruv paneliga kira oladi')}
              {flag('is_superuser', 'Superadmin', 'Hamma bo‘limlarga to‘liq huquq')}
            </>
          )}
        </div>
      </form>
    </Modal>
  )
}
