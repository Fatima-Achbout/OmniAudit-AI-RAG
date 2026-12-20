import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import { afterEach, expect, it, vi } from 'vitest'
import Connected from './Connected'
import { amount } from './remote'

afterEach(() => {
  cleanup()
  vi.unstubAllGlobals()
  vi.unstubAllEnvs()
})

async function open(role: string) {
  const permissions = role === 'approbateur' ? ['dossiers:decision'] : ['dossiers:creation', 'dossiers:traitement']
  const item = { id: 'abc', supplier: 'Test', date: '2026-12-20', status: 'À traiter', version: 1,
    risk: null, amount: null, penalty: null, affectation_id: 'user', documents: [{ id: 'x', type: 'invoice', nom: 'test.pdf' }] }
  const responses: Record<string, unknown> = {
    '/auth/login': { access_token: 'test', expires_in: 900 },
    '/api/v1/utilisateurs/me': { id: 'user', email: 'test@local', role, permissions },
    '/api/v1/dossiers': { items: [item], total: 1 },
    '/api/v1/dossiers/abc': item,
    '/api/v1/dossiers/abc/statut': { avertissements: [], avancement: { pieces: 4, attendues: 4 } },
    '/api/v1/dossiers/abc/historique': { decisions: [] },
    '/api/v1/dossiers/abc/rapport': { findings: [], limitations: [] },
    '/api/v1/documents/x/extraction': { document: { lines: [{ quantity: { value: '9', status: 'ok' } }] } },
    '/api/v1/dossiers/abc/decisions': { id: 'd' },
  }
  const request = vi.fn(async (path: string, _init: RequestInit) => {
    const data = responses[path.split('?')[0]]
    return data ? Response.json(data) : new Response(null, { status: 401 })
  })
  vi.stubGlobal('fetch', request)
  render(<MemoryRouter><Connected/></MemoryRouter>)
  fireEvent.change(screen.getByLabelText('E-mail'), { target: { value: 'test@local' } })
  fireEvent.change(screen.getByLabelText('Mot de passe'), { target: { value: 'fictif' } })
  fireEvent.click(screen.getByText('Se connecter'))
  fireEvent.click(await screen.findByText('Test'))
  await screen.findByText('Historique des décisions')
  return request
}

it.each(['analyste','admin'])('autorise le traitement sans décision pour %s puis traite un 401 PDF', async role => {
  await open(role)
  expect(screen.getByText('Lancer l’audit')).toBeTruthy()
  expect(screen.queryByText('Motif obligatoire')).toBeNull()
  fireEvent.click(screen.getByText('Ouvrir le PDF'))
  expect(await screen.findByText(/Session expirée/)).toBeTruthy()
  expect(screen.getByText('Se connecter')).toBeTruthy()
})
it('réserve la revue à l’approbateur et transmet le champ extrait avec sa valeur initiale', async () => {
  const request = await open('approbateur')
  expect(screen.queryByText('Lancer l’audit')).toBeNull()
  fireEvent.click(screen.getByText('Ajouter des corrections'))
  fireEvent.change(await screen.findByPlaceholderText('Nouvelle valeur'), { target: { value: '10' } })
  fireEvent.change(screen.getByLabelText('Décision'), { target: { value: 'demander_verification' } })
  fireEvent.change(screen.getByLabelText('Motif obligatoire'), { target: { value: 'À confirmer' } })
  fireEvent.click(screen.getByText(/Enregistrer la décision/))
  await waitFor(() => {
    const post = request.mock.calls.find(([url]) => url.endsWith('/decisions'))
    expect(JSON.parse(String(post?.[1].body))).toMatchObject({
      version: 1, motif: 'À confirmer', decision: 'demander_verification',
      corrections: [{ document_id: 'x', field_path: 'lines.0.quantity', ancienne: '9', nouvelle: '10' }],
    })
  })
  fireEvent.click(screen.getByText('Déconnexion'))
})

it.each(['analyste', 'approbateur', 'admin'])('ne propose aucun changement de rôle en HTTP pour %s', async role => {
  vi.stubEnv('VITE_API_MODE', 'http')
  await open(role)
  expect(screen.getByText('Espace ' + role)).toBeTruthy()
  expect(screen.queryByRole('button', {name: 'Passer en Approbateur (mode démo)'})).toBeNull()
  expect(screen.queryByText('Mode démo')).toBeNull()
  fireEvent.click(screen.getByText('Déconnexion'))
})

it('affiche les euros sans remplacer les montants absents ou les autres devises', () => {
  const row = { amount: 356220, devise: 'EUR' }
  expect(amount(row, 'symbol')).toBe('3\u202f562,20\u00a0€')
  expect(amount({ ...row, amount: 0 }, 'symbol')).toBe('0,00\u00a0€')
  expect(amount({ ...row, amount: null }, 'symbol')).toBe('Non disponible')
  expect(amount({ ...row, devise: 'MAD' }, 'symbol')).toBe('3\u202f562,20 MAD')
})
