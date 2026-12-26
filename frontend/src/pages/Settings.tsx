import { useQuery } from '@tanstack/react-query'
import { useSearchParams } from 'react-router'
import { get } from '../lib/api'
import { useTitle } from '../lib/hooks'
import type { FormField, Meta, Row } from '../lib/types'
import { useResources } from '../layout/Shell'
import { ResourceForm } from '../resource/ResourceForm'
import { useMeta } from '../resource/ResourceTable'
import { Card, ErrorBox, PageHead, Segmented, Skeleton } from '../ui/kit'

/** Sozlamalar uzun: mavzusi bo'yicha guruhlanadi. Hech qaysi guruhga tushmagan (yangi) maydon oxirida chiqadi. */
const GROUPS: Record<string, [string, RegExp][]> = {
  'ai-settings': [
    ['Limitlar', /^(max_utterance|daily_|audio_retention)/],
    ['Suhbat', /^(chat_(?!system)|max_reply|history)/],
    ['Hisobot', /^report_(?!system)/],
    ['Promptlar', /prompt/],
    ['Nutqni tanish (STT)', /^(laptop|groq)/],
    ['Eski jonli qo‘ng‘iroq (LiveKit)', /^live_/],
  ],
  'vocab-settings': [
    ['AI bilan yaratish', /ai/],
    ['Takrorlash', /./],
  ],
}

export default function SettingsPage() {
  useTitle('Sozlamalar')
  const { data: resources } = useResources()
  const [url, setUrl] = useSearchParams()
  const tabs = resources?.filter((r) => r.singleton) ?? []
  const tab = tabs.find((t) => t.key === url.get('tab'))?.key ?? tabs[0]?.key
  return (
    <>
      <PageHead title="Sozlamalar" subtitle="O‘zgarishlar ilovada darhol kuchga kiradi." actions={tabs.length > 1 && tab && <Segmented label="Bo‘lim" value={tab} options={tabs.map((t) => ({ value: t.key, label: t.label }))} onChange={(value) => setUrl({ tab: value }, { replace: true })} />} />
      {tab ? <SettingsForms key={tab} resource={tab} /> : <Skeleton className="h-96" />}
    </>
  )
}

function SettingsForms({ resource }: { resource: string }) {
  const { data: meta, error: metaError } = useMeta(resource)
  const { data: row, error } = useQuery({ queryKey: ['row', resource, '1'], queryFn: () => get<Row>(`/resources/${resource}/1/`) })
  if (metaError || error) return <Card><ErrorBox error={metaError ?? error} /></Card>
  if (!meta || !row) return <Skeleton className="h-96" />
  const rest = [...meta.form]
  const groups = [...(GROUPS[resource] ?? []), ['Boshqa', /./] as [string, RegExp]].flatMap(([title, pattern]) => {
    const form: FormField[] = []
    for (const f of [...rest]) if (pattern.test(f.name)) form.push(...rest.splice(rest.indexOf(f), 1))
    return form.length ? [{ title, meta: { ...meta, form } as Meta }] : []
  })
  return (
    <div className="space-y-6">
      {groups.map((g) => (
        <Card key={g.title} title={g.title}><ResourceForm compact meta={g.meta} row={row} onSaved={() => {}} /></Card>
      ))}
    </div>
  )
}
