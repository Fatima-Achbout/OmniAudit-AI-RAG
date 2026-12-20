import { cleanup, fireEvent, render, screen } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import { afterEach, beforeEach, expect, it, vi } from 'vitest'
import App from './App'
import { displayAmount } from './amount'

const base = '/atelier/PO-2026-0081'
const switchLabel = 'Passer en Approbateur (mode démo)'

beforeEach(() => {
  vi.stubEnv('VITE_API_MODE', 'mock')
  vi.stubGlobal('scrollTo', vi.fn())
  sessionStorage.clear()
  localStorage.clear()
})

afterEach(() => {
  cleanup()
  sessionStorage.clear()
  vi.unstubAllEnvs()
  vi.unstubAllGlobals()
})

function open(path: string) {
  render(<MemoryRouter initialEntries={[path]}><App/></MemoryRouter>)
}

it('passe en Approbateur sur la décision sans enregistrer de choix', async () => {
  open(base + '/decision')
  const button = await screen.findByRole('button', {name: switchLabel})
  expect(screen.queryByRole('textbox')).toBeNull()
  fireEvent.click(button)
  expect(sessionStorage.getItem('role')).toBe('Approbateur')
  expect(screen.getByRole('heading', {name: 'Décision humaine'})).toBe(document.activeElement)
  expect(screen.getByLabelText('Motif obligatoire')).toBeTruthy()
  expect(screen.queryByRole('button', {name: switchLabel})).toBeNull()
  expect(screen.getByText(/Aucune décision enregistrée/)).toBeTruthy()
})

it('ne transmet pas le raccourci démo en HTTP même sur la route de démonstration', async () => {
  vi.stubEnv('VITE_API_MODE', 'http')
  open(base + '/decision')
  await screen.findByText(/Ce dossier est affecté/)
  expect(screen.queryByRole('button', {name: switchLabel})).toBeNull()
})

it('explique la simulation et ouvre le dossier démo sans lui attribuer de fausses preuves', async () => {
  open('/atelier/SIM-0080')
  await screen.findByRole('heading', {name: 'Données simulées · sans pièces'})
  expect(screen.queryByRole('link', {name: /Preuves/})).toBeNull()
  expect(screen.queryByRole('img')).toBeNull()
  fireEvent.click(screen.getByRole('link', {name: 'Ouvrir le dossier démo PO-2026-0081'}))
  expect(screen.getByText('Rapprochement à trois voies')).toBeTruthy()
  expect(screen.getByText('Facture TTC · 3 562,20 €')).toBeTruthy()
})

it('autorise les sauts directs et indique l’étape active et la suivante', async () => {
  open(base)
  const step = (name: string) => screen.getByRole('link', {name})
  await screen.findByText('Rapprochement à trois voies')
  expect(step('1 Rapprochement').getAttribute('aria-current')).toBe('page')
  fireEvent.click(step('4 Décision'))
  expect(step('4 Décision').getAttribute('aria-current')).toBe('page')
  expect(screen.queryByText('Étape suivante')).toBeNull()
  fireEvent.click(step('2 Preuves'))
  expect(step('2 Preuves').getAttribute('aria-current')).toBe('page')
  fireEvent.click(step('Étape suivante · Rapport'))
  expect(step('3 Rapport').getAttribute('aria-current')).toBe('page')
  fireEvent.click(step('1 Rapprochement'))
  expect(step('Étape suivante · Preuves').getAttribute('href')).toBe(base + '/preuve')
})

it('garde la référence métier visible et les coordonnées dans un détail fermé', async () => {
  open(base + '/preuve/1')
  const reference = await screen.findByText('FA-2026-0342')
  const details = reference.closest('details')!
  expect(details.open).toBe(false)
  expect(details.querySelector('summary')?.textContent).toContain('Zone surlignée sur la page 1')
  expect(details.querySelector('code')?.textContent).toContain('DEMO-INV-0342')
  expect(screen.getByText('D-002').tagName).toBe('SMALL')
  expect(screen.getByText(/Calcul exact/)).toBeTruthy()
})

it('formate les montants sans modifier la précision ni inventer la devise', () => {
  expect(displayAmount('3562.20')).toBe('3\u202f562,20\u00a0€')
  expect(displayAmount('-2.5', 'MAD')).toBe('-2,50\u00a0MAD')
  expect(displayAmount('12.345', null)).toBe('12,345')
})

it('affiche la même référence de facture dans le courrier et garde son identifiant en détail', async () => {
  open(base + '/rapport')
  const subject = await screen.findByText(/Réserve sur facture FA-2026-0342/)
  const details = subject.closest('details')!
  expect(details.open).toBe(false)
  expect(details.querySelector('code')?.textContent).toBe('DEMO-INV-0342')
})
