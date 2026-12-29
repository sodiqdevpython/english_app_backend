import { useParams, useSearchParams } from 'react-router'
import { useTitle } from '../lib/hooks'
import { ListChart } from '../resource/ListChart'
import { ResourceTable, useMeta, type TableState } from '../resource/ResourceTable'
import { DictionaryProgress } from '../ui/DictionaryProgress'
import { Card, PageHead } from '../ui/kit'

const RESERVED = new Set(['q', 'page', 'ordering'])

/** Qidiruv, filtr va sahifa manzil satrida turadi: "orqaga" bosilganda ro'yxat o'z holatiga qaytadi. */
export default function ResourceList() {
  const { resource = '' } = useParams()
  const [url, setUrl] = useSearchParams()
  const { data: meta } = useMeta(resource)
  useTitle(meta?.label ?? 'Bo‘lim')
  const state: TableState = {
    q: url.get('q') ?? '',
    page: Number(url.get('page') ?? 1),
    ordering: url.get('ordering') ?? '',
    filters: Object.fromEntries([...url].filter(([name]) => !RESERVED.has(name))),
  }
  const onState = (next: TableState) => {
    const params = new URLSearchParams(next.filters)
    if (next.q) params.set('q', next.q)
    if (next.page > 1) params.set('page', String(next.page))
    if (next.ordering) params.set('ordering', next.ordering)
    setUrl(params, { replace: true })
  }
  return (
    <>
      <PageHead title={meta?.label ?? '…'} />
      {resource === 'entries' && (
        <div className="mb-6">
          <DictionaryProgress onBand={(band) => onState({ ...state, page: 1, filters: { ...state.filters, frequency_band: String(band) } })} />
        </div>
      )}
      {meta?.chart && <div className="mb-6"><ListChart key={resource} resource={resource} params={{ ...state.filters, q: state.q }} /></div>}
      <Card flush className="pt-5">
        <ResourceTable key={resource} resource={resource} state={state} onState={onState} />
      </Card>
    </>
  )
}
