import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { lazy, StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { BrowserRouter, Navigate, Route, Routes } from 'react-router';
import './index.css';
import { Shell } from './layout/Shell';
import { ApiError } from './lib/api';
import { AuthProvider, useAuth } from './lib/auth';
import { Login } from './pages/Login';
import { ErrorBox, FeedbackProvider } from './ui/kit';
const Overview = lazy(() => import('./pages/Overview'));
const Users = lazy(() => import('./pages/Users'));
const User = lazy(() => import('./pages/User'));
const SpeakingPage = lazy(() => import('./pages/Speaking'));
const MessagesPage = lazy(() => import('./pages/Messages'));
const ActivityPage = lazy(() => import('./pages/Activity'));
const Conversation = lazy(() => import('./pages/Conversation'));
const CostsPage = lazy(() => import('./pages/Costs'));
const ResourceList = lazy(() => import('./pages/ResourceList'));
const ResourceEdit = lazy(() => import('./pages/ResourceEdit'));
const SettingsPage = lazy(() => import('./pages/Settings'));
// Yangi versiya chiqqach ochiq turgan eski sahifa o'chib ketgan faylni so'rasa — bir marta qayta yuklanadi
window.addEventListener('vite:preloadError', (event) => {
    if (sessionStorage.getItem('reloaded'))
        return;
    event.preventDefault();
    sessionStorage.setItem('reloaded', '1');
    location.reload();
});
const client = new QueryClient({
    defaultOptions: {
        queries: {
            staleTime: 15_000,
            retry: (count, error) => count < 2 && !(error instanceof ApiError && error.status >= 400 && error.status < 500),
        },
    },
});
function App() {
    const { me, loading, error, retry } = useAuth();
    if (loading)
        return null;
    if (error)
        return _jsx(ErrorBox, { error: new Error(error), retry: retry });
    if (!me)
        return _jsx(Login, {});
    return (_jsx(Routes, { children: _jsxs(Route, { element: _jsx(Shell, {}), children: [_jsx(Route, { index: true, element: _jsx(Overview, {}) }), _jsx(Route, { path: "users", element: _jsx(Users, {}) }), _jsx(Route, { path: "users/:id", element: _jsx(User, {}) }), _jsx(Route, { path: "speaking", element: _jsx(SpeakingPage, {}) }), _jsx(Route, { path: "messages", element: _jsx(MessagesPage, {}) }), _jsx(Route, { path: "activity", element: _jsx(ActivityPage, {}) }), _jsx(Route, { path: "conversations/:id", element: _jsx(Conversation, {}) }), _jsx(Route, { path: "costs", element: _jsx(CostsPage, {}) }), _jsx(Route, { path: "r/:resource", element: _jsx(ResourceList, {}) }), _jsx(Route, { path: "r/:resource/:id", element: _jsx(ResourceEdit, {}) }), _jsx(Route, { path: "settings", element: _jsx(SettingsPage, {}) }), _jsx(Route, { path: "*", element: _jsx(Navigate, { to: "/", replace: true }) })] }) }));
}
createRoot(document.getElementById('root')).render(_jsx(StrictMode, { children: _jsx(QueryClientProvider, { client: client, children: _jsx(FeedbackProvider, { children: _jsx(AuthProvider, { children: _jsx(BrowserRouter, { basename: "/dashboard", children: _jsx(App, {}) }) }) }) }) }));
