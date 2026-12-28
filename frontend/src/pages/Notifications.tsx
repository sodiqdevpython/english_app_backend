import { useMutation, useQuery } from '@tanstack/react-query'
import { RefreshCw, Send } from 'lucide-react'
import { useEffect, useId, useState, type ReactNode } from 'react'
import { Link } from 'react-router'
import { get, write } from '../lib/api'
import { useTitle } from '../lib/hooks'
import type { NotifyKind, NotifyPreview, NotifyResult, Ref } from '../lib/types'
import { RelationSelect } from '../resource/RelationSelect'
import { Badge, Button, buttonClass, Card, Empty, ErrorBox, PageHead, Segmented, Skeleton, useFeedback } from '../ui/kit'

type Lang = 'uz' | 'en'

const KINDS: { value: NotifyKind; label: string }[] = [
  { value: 'vocab_due', label: 'Lug‘at: takrorlash vaqti keldi' },
  { value: 'word_ready', label: 'Lug‘at: so‘z tayyor bo‘ldi' },
  { value: 'report_first', label: 'Hisobot: birinchi natija' },
  { value: 'report_up', label: 'Hisobot: ball oshdi' },
  { value: 'report_same', label: 'Hisobot: ball o‘sha darajada' },
  { value: 'report_down', label: 'Hisobot: ball pasaydi' },
]
const LANGS: { value: Lang; label: string }[] = [
  { value: 'uz', label: 'O‘zbekcha' },
  { value: 'en', label: 'Inglizcha' },
]
const REASONS: Record<NotifyResult['reason'], string> = {
  '': '',
  no_devices: 'Bu foydalanuvchining qurilmasi yo‘q: u ilovaga kirib, bildirishnomaga ruxsat bergan bo‘lishi kerak.',
  fcm_not_configured: 'Serverda Firebase sozlanmagan (FCM_CREDENTIALS_FILE), shuning uchun hech narsa yuborilmadi.',
  fcm_error: 'Firebase bilan bog‘lanib bo‘lmadi. Server jurnalini tekshiring.',
  send_failed: 'Firebase xabarni qabul qilmadi: qurilma tokeni eskirgan bo‘lishi mumkin.',
}
const MAX_TITLE = 120
const MAX_BODY = 300

function Field({ label, hint, children }: { label: string; hint?: ReactNode; children: (id: string) => ReactNode }) {
  const id = useId()
  return (
    <div>
      <label htmlFor={id} className="heading mb-1.5 block font-medium">{label}</label>
      {children(id)}
      {hint && <p className="muted mt-1 text-theme-xs">{hint}</p>}
    </div>
  )
}

/** Bildirishnoma sinovi: o'quvchi va tur tanlanadi, matn ko'riladi (tahrirlash mumkin) va telefoniga yuboriladi. */
export default function NotificationsPage() {
  useTitle('Bildirishnoma sinovi')
  const { fail } = useFeedback()
  const [users, setUsers] = useState<Ref[]>([])
  const [kind, setKind] = useState<NotifyKind>('vocab_due')
  const [lang, setLang] = useState<Lang>('uz')
  const [text, setText] = useState({ title: '', body: '' })
  const [result, setResult] = useState<NotifyResult | null>(null)
  const user = users[0]
  // Har so'rovda tasodifiy variant keladi: yozilayotgan matn o'zgarib ketmasligi uchun o'zi qayta yuklanmaydi
  const { data, error, isFetching, refetch } = useQuery({
    queryKey: ['notifications', 'preview', user?.id, kind],
    queryFn: ({ signal }) => get<NotifyPreview>('/notifications/preview/', { user_id: user?.id, kind }, signal),
    enabled: !!user,
    staleTime: Infinity,
    gcTime: 0,
    refetchOnWindowFocus: false,
    refetchOnReconnect: false,
  })
  useEffect(() => {
    // Hamma qurilmasi bir tilda bo'lsa, o'sha tildagi matn ko'rsatiladi
    if (data?.devices.langs.length === 1) setLang(data.devices.langs[0])
  }, [data])
  useEffect(() => {
    if (data) setText({ title: data[lang].title, body: data[lang].body })
    setResult(null)
  }, [data, lang])
  const send = useMutation({
    mutationFn: () =>
      write<NotifyResult>('POST', '/notifications/test/', { user_id: user?.id, kind, title: text.title, body: text.body }),
    onSuccess: setResult,
    onError: fail,
  })
  // Tanlov o'zgargach eski javob ko'rsatilmaydi
  const preview = user && data && data.user.id === user.id && data.kind === kind ? data : null
  return (
    <>
      <PageHead title="Bildirishnoma sinovi" subtitle="O‘quvchining telefoniga sinov bildirishnomasini yuborib ko‘ring" actions={<Link to="/r/notification-templates" className={buttonClass('outline')}>Matn variantlari</Link>} />
      <div className="grid items-start gap-6 lg:grid-cols-[minmax(0,2fr)_minmax(0,3fr)]">
        <Card title="Kimga va qanday">
          <div className="space-y-5">
            <Field label="Foydalanuvchi">
              {(id) => <RelationSelect id={id} relation="users" value={users} onChange={setUsers} placeholder="Ism yoki username…" />}
            </Field>
            <Field label="Bildirishnoma turi">
              {(id) => (
                <select id={id} className="input" value={kind} onChange={(e) => setKind(e.target.value as NotifyKind)}>
                  {KINDS.map((k) => <option key={k.value} value={k.value}>{k.label}</option>)}
                </select>
              )}
            </Field>
            {preview && (
              <div className="flex flex-wrap items-center gap-2">
                <Badge tone={preview.devices.count ? 'success' : 'warning'}>
                  {preview.devices.count ? `${preview.devices.count} ta qurilma (${preview.devices.langs.join(', ')})` : 'Qurilmasi yo‘q'}
                </Badge>
                {!preview.fcm_configured && <Badge tone="error">Firebase sozlanmagan</Badge>}
                {preview.sample && <Badge>Namuna qiymatlar</Badge>}
              </div>
            )}
            {preview?.sample && <p className="muted text-theme-xs">Bu foydalanuvchida hozir bunga mos haqiqiy ma’lumot yo‘q, shuning uchun matnga namuna qiymatlar qo‘yildi.</p>}
          </div>
        </Card>
        <Card title="Ko‘rinishi" subtitle={preview ? 'Yuborishdan oldin matnni o‘zgartirishingiz mumkin' : undefined} actions={preview && <Segmented label="Til" value={lang} options={LANGS} onChange={setLang} />}>
          {!user ? (
            <Empty title="Foydalanuvchini tanlang" hint="Matn uning haqiqiy so‘zlari va natijalari bilan to‘ldiriladi." />
          ) : error ? (
            <ErrorBox error={error} retry={() => void refetch()} />
          ) : !preview ? (
            <Skeleton className="h-64" />
          ) : (
            <form className="space-y-5" onSubmit={(e) => { e.preventDefault(); send.mutate() }}>
              <Field label="Sarlavha">
                {(id) => <input id={id} className="input" maxLength={MAX_TITLE} value={text.title} onChange={(e) => setText({ ...text, title: e.target.value })} />}
              </Field>
              <Field label="Matn" hint={`${text.body.length} / ${MAX_BODY}`}>
                {(id) => <textarea id={id} rows={4} className="input leading-relaxed" maxLength={MAX_BODY} value={text.body} onChange={(e) => setText({ ...text, body: e.target.value })} />}
              </Field>
              <div className="flex flex-wrap items-center justify-end gap-3">
                <Button variant="outline" busy={isFetching} onClick={() => void refetch()}><RefreshCw className="size-4" /> Boshqa variant</Button>
                <Button type="submit" busy={send.isPending} disabled={!text.title.trim() || !text.body.trim()}><Send className="size-4" /> Yuborish</Button>
              </div>
              {result && (
                <div role="status" className="space-y-2 border-t border-gray-100 pt-4 dark:border-gray-800">
                  <div className="flex flex-wrap items-center gap-2">
                    {result.sent > 0 && <Badge tone="success">{result.sent} ta qurilmaga yuborildi</Badge>}
                    {result.failed > 0 && <Badge tone="error">{result.failed} tasiga yetib bormadi</Badge>}
                    {result.sent === 0 && result.failed === 0 && <Badge tone="warning">Yuborilmadi</Badge>}
                  </div>
                  {result.reason && <p className="muted">{REASONS[result.reason] ?? result.reason}</p>}
                </div>
              )}
            </form>
          )}
        </Card>
      </div>
    </>
  )
}
