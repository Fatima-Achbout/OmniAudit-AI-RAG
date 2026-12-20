import { beforeEach, expect, it } from 'vitest'
import { render } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import { HttpApi, MockApi, type Role } from './api'
import { Navigation } from './App'
import { filterRows, initial, metrics } from './model'

const api = new MockApi()
const choice = {dossier:'PO-2026-0081',role:'Approbateur',action:'Rejeter',reason:'  Vérifier les pièces  '} as const
beforeEach(()=>localStorage.clear())

it('distingue le rapport des simulations et vérifie les zones',async()=>{
  const {docs,report,rows} = await api.portfolio()
  expect(rows.filter(r=>r.simulated)).toHaveLength(12)
  expect(rows.filter(r=>!r.simulated).map(r=>r.id)).toEqual([report.dossier_id])
  expect(report.findings.map(f=>f.type)).toEqual(['price_variance','quantity_over_po','late_delivery'])
  for(const f of report.findings) {
    expect(f.contract_analysis?.citations.length).toBeGreaterThan(0)
    for (const e of f.document_evidence) {
      const page = Object.values(docs).find(d=>d.document_id===e.document_id)!.pages[e.page-1]
      const [x,y,right,bottom] = e.bbox
      expect(x>=0 && y>=0 && x<right && right<=page.width && y<bottom && bottom<=page.height).toBe(true)
    }
  }
})
it('refuse un motif vide, un autre rôle ou un dossier simulé',async()=>{
  await expect(api.decide({...choice,reason:'  '})).rejects.toThrow(/motif/)
  await expect(api.decide({...choice,role:'Analyste'})).rejects.toThrow()
  await expect(api.decide({...choice,dossier:'SIM-0080'})).rejects.toThrow()
  expect(await api.journal()).toEqual([])
})
it('conserve les décisions sans modifier le rapport',async()=>{
  const before = JSON.stringify(await api.portfolio())
  await api.decide(choice)
  await api.decide({...choice,action:'Demander vérification'})
  const log = await new MockApi().journal()
  expect(log.map(l=>l.action)).toEqual(['Demander vérification','Rejeter'])
  expect(log[1].reason).toBe(choice.reason.trim())
  expect(JSON.stringify(await api.portfolio())).toBe(before)
})
it('ne substitue pas la démo au service HTTP',async()=>{
  await expect(new HttpApi().portfolio()).rejects.toThrow(/indisponible/)
})
const paths = {
  Analyste:['/ensemble','/dossiers','/atelier','/contrats'],
  Approbateur:['/finance','/approbations','/atelier','/regles','/journal'],
  Admin:['/sante','/utilisateurs','/fournisseurs','/securite']
}
for(const role of Object.keys(paths) as Role[]) it('menu '+role,()=>{
  const view = render(<MemoryRouter><Navigation role={role} close={()=>{}}/></MemoryRouter>)
  expect(view.getAllByRole('link').map(a=>a.getAttribute('href'))).toEqual(paths[role])
  view.unmount()
})
it('reprend les centimes et points de base du rapport',async()=>{
  const {rows} = await api.portfolio()
  const stats = metrics(filterRows(rows,{...initial,origin:'demo'}))
  expect(stats).toMatchObject({amount:14350,risk:14350,penalty:250,fields:87,uncertain:0,types:[1,1,1]})
  expect(stats.count('Écart non justifié détecté')).toBe(1)
})
it('croise les quatre filtres, sans additionner les taux',async()=>{
  const {rows} = await api.portfolio()
  const filtered = filterRows(rows,{period:'2026-11',risk:'high',origin:'sim',status:'Écart non justifié détecté'})
  expect(metrics(filtered)).toMatchObject({amount:87550,risk:87550,penalty:150,types:[2,0,1]})
  expect(metrics(rows).penalty).toBe(250)
  expect(metrics([])).toMatchObject({amount:0,risk:0,penalty:0,types:[0,0,0]})
})
