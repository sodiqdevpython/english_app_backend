import tailwindcss from '@tailwindcss/vite'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

const backend = process.env.BACKEND_URL ?? 'http://127.0.0.1:8000'

// Yig'ilgan fayllarni Django beradi: assetlar /static/dashboard/ dan, index.html esa /dashboard/ dan.
export default defineConfig(({ command }) => ({
  base: command === 'build' ? '/static/dashboard/' : '/dashboard/',
  plugins: [react(), tailwindcss()],
  server: { proxy: { '/api': backend, '/media': backend } },
}))
