import { jsx as _jsx, jsxs as _jsxs } from "react/jsx-runtime";
import { ArrowLeft } from 'lucide-react';
import { Link } from 'react-router';
export function BackLink({ to, children }) {
    return (_jsxs(Link, { to: to, className: "muted mb-2 inline-flex items-center gap-1.5 hover:text-brand-500", children: [_jsx(ArrowLeft, { className: "size-4", "aria-hidden": true }), " ", children] }));
}
