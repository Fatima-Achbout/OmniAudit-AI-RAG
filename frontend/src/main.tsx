import { createRoot } from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import '@fontsource/inter/latin-400.css'
import '@fontsource/inter/latin-500.css'
import '@fontsource/inter/latin-600.css'
import '@fontsource/space-grotesk/latin-700.css'
import './style.css'
import Demo from './App'
import { lazy, Suspense } from 'react'

const Connected = lazy(() => import('./Connected'))

createRoot(document.getElementById('root')!).render(
  <BrowserRouter>
    {import.meta.env.VITE_API_MODE === 'http'
      ? <Suspense fallback="Chargement…"><Connected /></Suspense>
      : <Demo />}
  </BrowserRouter>,
)
