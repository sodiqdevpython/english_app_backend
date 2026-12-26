import { useSearchParams } from 'react-router'
import { useTitle } from '../lib/hooks'
import { FeedList, useFeed } from '../ui/Feed'
import { Card, PageHead, Segmented } from '../ui/kit'

export default function ActivityPage() {
  useTitle('Faollik')
  const [params, setParams] = useSearchParams()
  const kind = params.get('kind') ?? ''
  const feed = useFeed({ kinds: kind }, true)
  const kinds = feed.data?.pages[0].kinds ?? []
  return (
    <>
      <PageHead title="Faollik" subtitle="Hamma foydalanuvchilar nima qilyapti. Har 30 soniyada yangilanadi." />
      <Card flush>
        <div className="border-b border-gray-100 p-4 sm:px-6 dark:border-gray-800">
          <Segmented label="Tur" value={kind} options={[{ value: '', label: 'Hammasi' }, ...kinds.map((k) => ({ value: String(k.value), label: k.label }))]} onChange={(value) => setParams(value ? { kind: value } : {})} />
        </div>
        <FeedList feed={feed} />
      </Card>
    </>
  )
}
