import { ArrowLeft } from 'lucide-react'
import { Link } from 'react-router'

export function BackLink({ to, children }: { to: string; children: string }) {
  return (
    <Link to={to} className="muted mb-2 inline-flex items-center gap-1.5 hover:text-brand-500">
      <ArrowLeft className="size-4" aria-hidden /> {children}
    </Link>
  )
}
