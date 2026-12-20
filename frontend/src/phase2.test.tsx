import { render } from '@testing-library/react'
import { expect, it } from 'vitest'
import { MockApi } from './api'
import { twin } from './twin'
import Pipeline from './Pipeline'

it('associe chaque plaque à une preuve du rapport',async()=>{
  const data=await new MockApi().portfolio()
  const model=twin(data)
  expect(model.contract).toBe(data.report.contract_id)
  expect(model.pages).toHaveLength(3)
  for(const [i,p] of model.pages.entries()){
    const url=new URL(p.url,location.origin)
    const piece=url.searchParams.get('piece') as keyof typeof data.docs
    expect(url.pathname).toBe('/atelier/'+data.report.dossier_id+'/preuve/'+i)
    expect(data.report.findings[i].document_evidence.map(e=>e.document_id)).toContain(data.docs[piece].document_id)
  }
})
it('présente les valeurs exactes des écarts de démonstration',async()=>{
  const {findings}=twin(await new MockApi().portfolio())
  expect(findings.map(f=>f.value)).toEqual(['+5,04 %','+10,00 %','+5 jours'])
})
it('identifie les services et signale que chaque statut est simulé',()=>{
  const screen=render(<Pipeline/>)
  const nodes=screen.getAllByRole('listitem')
  expect(nodes).toHaveLength(3)
  for(const [i,name] of ['doc_service','reconciliation_service','rag_service'].entries()){
    expect(nodes[i].textContent).toContain(name)
    expect(nodes[i].textContent).toContain('Port '+[8001,8002,8000][i])
    expect(nodes[i].textContent).toContain('simulé')
  }
  screen.unmount()
})
