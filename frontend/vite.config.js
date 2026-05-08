import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    // Proxy API requests to FastAPI so we avoid CORS issues during development
    proxy: {
      '/auth': 'http://localhost:8000',
      '/documents': 'http://localhost:8000',
    },
  },
})
