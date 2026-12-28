import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { lazy, StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter, Navigate, Route, Routes } from 'react-router'
import './index.css'
import { Shell } from './layout/Shell'
import { ApiError } from './lib/api'
import { AuthProvider, useAuth } from './lib/auth'
import { Login } from './pages/Login'
import { ErrorBox, FeedbackProvider } from './ui/kit'

const Overview = lazy(() => import('./pages/Overview'))
const Users = lazy(() => import('./pages/Users'))
const User = lazy(() => import('./pages/User'))
const SpeakingPage = lazy(() => import('./pages/Speaking'))
const MessagesPage = lazy(() => import('./pages/Messages'))
const NotificationsPage = lazy(() => import('./pages/Notifications'))
const ActivityPage = lazy(() => import('./pages/Activity'))
const Conversation = lazy(() => import('./pages/Conversation'))
const CostsPage = lazy(() => import('./pages/Costs'))
const ResourceList = lazy(() => import('./pages/ResourceList'))
const ResourceEdit = lazy(() => import('./pages/ResourceEdit'))
const SettingsPage = lazy(() => import('./pages/Settings'))

// Yangi versiya chiqqach ochiq turgan eski sahifa o'chib ketgan faylni so'rasa — bir marta qayta yuklanadi
window.addEventListener('vite:preloadError', (event) => {
  if (sessionStorage.getItem('reloaded')) return
  event.preventDefault()
  sessionStorage.setItem('reloaded', '1')
  location.reload()
})

const client = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 15_000,
      retry: (count, error) => count < 2 && !(error instanceof ApiError && error.status >= 400 && error.status < 500),
    },
  },
})

function App() {
  const { me, loading, error, retry } = useAuth()
  if (loading) return null
  if (error) return <ErrorBox error={new Error(error)} retry={retry} />
  if (!me) return <Login />
  return (
    <Routes>
      <Route element={<Shell />}>
        <Route index element={<Overview />} />
        <Route path="users" element={<Users />} />
        <Route path="users/:id" element={<User />} />
        <Route path="speaking" element={<SpeakingPage />} />
        <Route path="messages" element={<MessagesPage />} />
        <Route path="notifications" element={<NotificationsPage />} />
        <Route path="activity" element={<ActivityPage />} />
        <Route path="conversations/:id" element={<Conversation />} />
        <Route path="costs" element={<CostsPage />} />
        <Route path="r/:resource" element={<ResourceList />} />
        <Route path="r/:resource/:id" element={<ResourceEdit />} />
        <Route path="settings" element={<SettingsPage />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Route>
    </Routes>
  )
}

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <QueryClientProvider client={client}>
      <FeedbackProvider>
        <AuthProvider>
          <BrowserRouter basename="/dashboard">
            <App />
          </BrowserRouter>
        </AuthProvider>
      </FeedbackProvider>
    </QueryClientProvider>
  </StrictMode>,
)
