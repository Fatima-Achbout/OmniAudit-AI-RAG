import { useCallback, useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { pieces, type Account, type Detail, type HttpApi, type Kind } from './api/http'
import type { AuditReport } from './api/schemas'
import { amount, missing, Remote, useAction } from './remote'
import { displayAmount } from './amount'
import ReviewPanel from './ReviewPanel'

type Props = { api: HttpApi; account: Account }
type Data = Awaited<ReturnType<HttpApi['detail']>>

export default function Case(props: Props) {
  const id = useParams().id!
  return <Dossier key={id} id={id} {...props}/>
}

function Dossier({ id, api, account }: Props & { id: string }) {
  const [revision, refresh] = useState(0)
  const load = useCallback(() => api.detail(id), [api, id, revision])
  const { run, busy, notice } = useAction()
  const writer = account.permissions.includes('dossiers:traitement')
  function change(label: string, action: () => Promise<unknown>) {
    run(label, async () => {
      try { await action() }
      finally { refresh(n => n + 1) }
    })
  }
  return <>
    <div className="heading"><Link to="/">← Dossiers</Link>
      <Link to={'/journal?dossier_id=' + id}>Journal du dossier</Link></div>
    {notice}
    <Remote load={load}>{({ item, progress, history, report }: Data) => <>
      <div className="heading"><div><h1>{item.supplier}</h1><p>{id} · Contrat {item.contrat ?? missing}</p></div>
        <strong>{item.status}</strong></div>
      <div className="sheet">
        <div className="flow"><h2>Pièces justificatives</h2>
          <progress value={progress.avancement.pieces} max={progress.avancement.attendues}/>
          <span>{progress.avancement.pieces} / {progress.avancement.attendues} PDF</span>
          <button disabled={busy} onClick={() => refresh(n => n + 1)}>Actualiser</button>
        </div>
        {item.obsolete && <p role="alert">Pièce remplacée. Un nouvel audit est nécessaire avant la décision.</p>}
        {item.status === 'Erreur de traitement' && <p role="alert">{progress.erreur} {writer ?
          'Vérifiez les services puis réessayez l’import ou l’audit.' : 'Contactez l’analyste puis actualisez.'}</p>}
        {item.status === 'À vérifier' && <p role="alert">{writer ? 'Contrôlez les originaux et remplacez toute pièce incorrecte.' :
          'Consultez les pièces et les avertissements avant la revue.'}</p>}
        {progress.avertissements.map(w => <p key={w}>{w}</p>)}
        <div className="tiles">
          {(Object.keys(pieces) as Kind[]).map(kind => {
            const doc = item.documents.find(d => d.type === kind)
            return <div key={kind} className="piece">
              <b>{pieces[kind]}</b><p>{doc?.nom ?? 'En attente'}</p>
              {doc && <Pdf api={api} id={doc.id} title={doc.nom}/>}
              {writer && <label>{doc ? 'Remplacer' : 'Importer'} le PDF
                <input type="file" name={kind} accept="application/pdf,.pdf" disabled={busy} onChange={e => {
                  const file = e.target.files?.[0]
                  e.target.value = ''
                  if (file) change('Import en cours · ' + pieces[kind], () => api.upload(id, kind, file))
                }}/>
              </label>}
            </div>
          })}
        </div>
        {writer && <button className="primary" disabled={busy || progress.avancement.pieces !== progress.avancement.attendues}
          onClick={() => change('Audit en cours', () => api.audit(id))}>Lancer l’audit</button>}
      </div>
      {report && <Report api={api} item={item} report={report}/>}
      <ReviewPanel api={api} item={item} history={history} refresh={() => refresh(n => n + 1)}
        allowed={!!report && !busy && item.status !== 'Erreur de traitement' &&
          account.permissions.includes('dossiers:decision') && item.affectation_id === account.id}/>
    </>}</Remote>
  </>
}

function Pdf({ api, id, title, page }: { api: HttpApi; id: string; title: string; page?: number }) {
  const [blob, setBlob] = useState<Blob>()
  const { run, notice, busy } = useAction()
  return <>
    <button disabled={busy} onClick={() => run('Ouverture', async () => setBlob(await api.pdf(id)))}>
      {page == null ? 'Ouvrir le PDF' : title + ' · p. ' + page}
    </button>
    {notice}
    {blob && <Viewer blob={blob} title={title} page={page} close={() => setBlob(undefined)}/>}
  </>
}

function Viewer({ blob, title, page, close }: { blob: Blob; title: string; page?: number; close: () => void }) {
  const [url, setUrl] = useState('')
  useEffect(() => {
    const source = URL.createObjectURL(blob)
    setUrl(source + (page == null ? '' : '#page=' + page))
    return () => URL.revokeObjectURL(source)
  }, [blob, page])
  return <dialog ref={el => { if (el && !el.open) el.showModal() }} onCancel={close}>
    <div className="heading"><b>{title} · Page {page ?? missing} · Sans surlignage</b>
      <button onClick={close}>Fermer</button></div>
    {url && <iframe title={title} src={url}/>}
  </dialog>
}

const amounts = new Set(['invoiced_unit_price', 'ordered_unit_price', 'delta_unit_price', 'line_amount_impact'])
const labels: Record<string, string> = {
  price_variance: 'Écart de prix', quantity_over_po: 'Écart de quantité', late_delivery: 'Retard de livraison',
  invoiced_unit_price: 'Prix facturé', ordered_unit_price: 'Prix commandé', delta_unit_price: 'Écart unitaire',
  delta_percent: 'Variation (%)', line_amount_impact: 'Impact sur la ligne', invoiced_quantity: 'Quantité facturée',
  ordered_quantity: 'Commandée', received_quantity: 'Reçue', admissible_quantity: 'Admissible',
  delta_quantity: 'Écart de quantité', expected_delivery_date: 'Date prévue', actual_delivery_date: 'Livraison',
  delay_days: 'Retard (jours)',
}

function Report({ api, item, report }: { api: HttpApi; item: Detail; report: AuditReport }) {
  const { run, notice, busy } = useAction()
  const contract = item.documents.find(d => d.type === 'contract')
  function download(format: 'json' | 'csv') {
    run('Téléchargement', async () => {
      const blob = await api.export(item.id, item.version, format)
      const link = document.createElement('a')
      link.download = 'rapport-' + item.id + '-v' + item.version + '.' + format
      link.href = URL.createObjectURL(blob)
      link.click()
      window.setTimeout(() => URL.revokeObjectURL(link.href), 1000)
    })
  }
  return <section className="sheet" id="rapport">
    <div className="heading"><h2>Rapport v{item.version} · {report.findings.length} écarts · HT {amount(item, 'symbol')}</h2>
      <div className="flow">{(['json','csv'] as const).map(f =>
        <button disabled={busy} key={f} onClick={() => download(f)}>Exporter {f.toUpperCase()}</button>)}</div></div>
    {notice}
    {report.findings.map(f => <article key={f.discrepancy_id} data-finding={f.type}>
      <h2>{labels[f.type] ?? f.type} · {f.line_reference ?? missing}</h2>
      <p>{f.explanation ?? missing}</p>
      <dl className="flow">{Object.entries(f.deltas).map(([k,v]) =>
        <div key={k}><dt>{labels[k] ?? k}</dt><dd>{v != null && amounts.has(k) ? displayAmount(v, item.devise ?? null) : v ?? missing}</dd></div>)}</dl>
      <div className="flow">{f.document_evidence.map((ref,i) => {
        const doc = item.documents.find(d => d.id === ref.document_id)
        return doc ? <Pdf key={i} api={api} id={doc.id} title={pieces[doc.type]} page={ref.page}/> :
          <p key={i}>Pièce {missing} · p. {ref.page ?? missing}</p>
      })}</div>
      {f.contract_analysis?.citations.length ? f.contract_analysis.citations.map((c,i) =>
        <blockquote key={i}><b>Clause {c.clause_number ?? missing} · page {c.page ?? missing}</b>
          <p>{c.quote ?? missing}</p>
          {contract && report.contract_id === item.contrat && <Pdf api={api} id={contract.id} title="Contrat" page={c.page}/>}
        </blockquote>) : <p>Clause · {missing}</p>}
    </article>)}
    {report.limitations.map((l,i) => <p key={i}>{l}</p>)}
  </section>
}
