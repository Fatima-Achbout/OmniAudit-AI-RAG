import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwind from '@tailwindcss/vite'

const platform = 'http://127.0.0.1:8003'
export default defineConfig({
  plugins: [react(), tailwind()],
  server: { proxy: { '/api': platform, '/auth': platform } },
})
