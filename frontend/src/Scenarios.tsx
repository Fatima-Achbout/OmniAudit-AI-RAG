import { useState } from 'react'
import { Link } from 'react-router-dom'
import { ArrowRight, Camera, LockKeyhole, RotateCcw } from 'lucide-react'
import type { Portfolio } from './api'
import { date, money } from './model'
import { normalize } from './commands'
import { displayAmount } from './amount'
import { estimate } from './estimate'

type Props={data:Portfolio}
const questions=['Quel plafond de révision des prix ?','Quelle tolérance de quantité ?','Quelle pénalité de retard ?']
export function Ask({data}:Props){
  const [query,set]=useState('')
  const [chat,append]=useState<string[]>([])
  function ask(q:string){
    if(!q.trim())return
    append([q.trim(),...chat]);set('')
  }
  return <section className="panel ask"><h2>Contrat {data.report.contract_id} · {data.report.supplier_name}</h2>
    <p>Recherche simulée par mots-clés dans les extraits du rapport local. Aucune réponse générée.</p>
    <div className="choices">{questions.map(q=><button key={q} onClick={()=>ask(q)}>{q}</button>)}</div>
    <form onSubmit={e=>{e.preventDefault();ask(query)}}>
      <input aria-label="Question sur le contrat" value={query} onChange={e=>set(e.target.value)} maxLength={300} placeholder="Posez votre question…" required/>
      <button className="primary">Interroger <ArrowRight size={16}/></button>
    </form>
    <div aria-live="polite" aria-relevant="additions">{chat.map((q,id)=>{
      const hits=data.report.findings.filter((_,i)=>[/prix|plafond annuel|revision/,/quantite|tolerance|unites/,/retard|penalit|delai/][i].test(normalize(q)))
      return <article key={chat.length-id}><h3>{q}</h3>{!hits.length?<p>Aucun extrait correspondant. Essayez « prix », « quantité » ou « retard ».</p>:
        hits.flatMap(f=>f.contract_analysis?.citations.map(c=><div key={c.clause_number}><b>Article {c.clause_number} · page {c.page}</b>
          <blockquote>« {c.quote} »</blockquote></div>))}</article>
    })}</div>
  </section>
}

export function Privacy(){
  const samples=[['Nom','Camille Exemple'],['Téléphone','00 00 00 00 00'],['Courriel','demo@example.invalid'],['Identifiant','EXEMPLE-001']]
  const [mask,set]=useState(samples.map(()=>true))
  return <div className="scenario">
    <section className="panel"><h2>Masquage des données</h2><p>Cochez les catégories à masquer dans cet exemple fictif.</p>
      {samples.map(([name,value],i)=><label className="mask" key={name}>
        <input type="checkbox" checked={mask[i]} onChange={()=>set(mask.map((v,j)=>i===j?!v:v))}/>{name}
        <code>{mask[i]?'['+name.toUpperCase()+']':value}</code></label>)}
      <p>Seul l’aperçu change. Les pièces restent intactes.</p>
    </section>
    <section className="panel"><h2><LockKeyhole size={20}/> Traitement sur site</h2>
      <p>Architecture envisagée pour garder les documents et les calculs sur le réseau interne.</p>
      <dl>{[['Lecture','RapidOCR'],['Masquage','Presidio et spaCy'],['Assistance facultative','Ollama']].map(([k,v])=><div key={k}><dt>{k}</dt><dd>{v}</dd></div>)}</dl>
      <h3>Contrôles à valider</h3>
      {['Finalité et minimisation','Durée de conservation','Accès et rectification'].map(t=><label className="tick" key={t}><input type="checkbox"/>{t}</label>)}
      <p>Cette liste de revue ne certifie aucune conformité.</p>
    </section>
  </div>
}

export function Capture({data}:Props){
  const [captured,set]=useState(false)
  const receipt=data.docs.goods_received_note.document
  return <div className="scenario">
    <div className="phone"><b>Réception au quai</b>
      <div className={captured?'taken':''}><img src="/evidence/goods_received_note-1.png" alt="Bon de réception de démonstration"/></div>
      <button className="primary" onClick={()=>set(!captured)}>{captured?<><RotateCcw size={17}/> Reprendre</>:<><Camera size={17}/> Simuler la photo</>}</button>
    </div>
    <section className="panel" aria-live="polite"><h2>{captured?receipt.grn_number.value:'Scanner le bon de réception'}</h2>
      <p>L’image et les champs proviennent de la démo. La caméra reste désactivée.</p>
      {captured?<><h3>{data.report.supplier_name} · {date(receipt.receipt_date.value!)}</h3>
        <dl>{receipt.lines.map(l=><div key={l.line_number}><dt>{l.reference.value}</dt><dd>{l.quantity_received.value} unités reçues</dd></div>)}</dl>
        <Link to="/vision/revue?piece=goods_received_note">Vérifier les champs →</Link></>:
        <p>Simulez la prise de vue pour afficher les quantités reçues.</p>}
    </section>
  </div>
}

export function ExportPreview({data}:Props){
  const [format,setFormat]=useState('Factur-X')
  const [erp,setErp]=useState('Odoo')
  const [ready,set]=useState(false)
  const inv=data.docs.invoice.document
  const ubl=format==='UBL'
  const mappings=[
    ['Facture',ubl?'ID':'ExchangedDocument / ID',inv.invoice_number.value],
    ['Date',ubl?'IssueDate':'IssueDateTime',inv.invoice_date.value],
    ['Commande',ubl?'OrderReference / ID':'BuyerOrderReferencedDocument / ID',inv.po_reference.value],
    ['TTC',ubl?'TaxInclusiveAmount':'GrandTotalAmount',displayAmount(inv.totals.total_incl_tax.value!, inv.currency.value)]
  ]
  return <div className="scenario">
    <section className="panel"><h2>Préparer le transfert</h2><p>Correspondances indicatives des champs de la facture de démo. Aucun XML produit, aucun ERP connecté.</p>
      <label>Format source<select value={format} onChange={e=>{setFormat(e.target.value);set(false)}}><option value="Factur-X">Factur-X · PDF et XML</option><option value="UBL">UBL · XML</option></select></label>
      <label>ERP cible<select value={erp} onChange={e=>{setErp(e.target.value);set(false)}}><option>Odoo</option><option>Sage</option></select></label>
      <button className="primary" onClick={()=>set(true)}>Simuler le transfert</button>
    </section>
    <section className="panel"><h2>{format} → {erp}</h2>
      <dl>{mappings.map(([name,field,value])=><div key={name}><dt>{name}<small>{field}</small></dt><dd>{value}</dd></div>)}</dl>
      <p role="status">{ready?'Simulation terminée. Validation humaine requise avant tout transfert à '+erp+'.':'Contrôlez les valeurs avant de lancer la simulation.'}</p>
    </section>
  </div>
}

const inputs=['Factures par mois','Minutes gagnées par facture','Coût horaire (€)','Coût annuel du service (€)','Déploiement initial (€)']
export function Roi(){
  const [values,set]=useState(inputs.map(()=>''))
  const result=estimate(values)
  const number=(n:number)=>n.toLocaleString('fr-FR',{maximumFractionDigits:2})
  return <div className="scenario">
    <section className="panel"><h2>Vos hypothèses</h2>
      <p>Indiquez des valeurs positives ou nulles. Le volume est entier, les autres valeurs acceptent deux décimales.</p>
      {inputs.map((label,i)=><label key={label} className="hypothesis">{label}
        <input inputMode={i?'decimal':'numeric'} autoComplete="off" maxLength={10} value={values[i]}
          onChange={e=>set(values.map((v,j)=>j===i?e.target.value:v))}/></label>)}
      <button onClick={()=>set(inputs.map(()=>''))}><RotateCcw size={16}/> Effacer</button>
    </section>
    <section className="panel projection"><h2>Première année · estimation</h2>
      <div aria-live="polite">{!result?<p>{values.some(x=>!x.trim())?'Complétez les cinq hypothèses pour estimer le retour sur investissement.':'Vérifiez les montants, le volume et les décimales. Limite de sept chiffres avant la virgule.'}</p>:<>
        <strong>{result.roi===null?'ROI non défini':number(result.roi)+' %'}</strong>
        {result.roi===null&&<p>Le coût cumulé est nul.</p>}
        <dl>{[['Temps libéré',number(result.hours)+' h'],['Temps valorisé',money(result.gross)],['Coûts cumulés',money(result.cost)],['Gain net estimé',money(result.net)]].map(([k,v])=>
          <div key={k}><dt>{k}</dt><dd>{v}</dd></div>)}</dl>
      </>}</div>
      <p>Temps libéré = volume mensuel × 12 × minutes gagnées ÷ 60.</p>
      <p>Gain net = heures libérées × coût horaire − service annuel − déploiement.</p>
      <p>ROI = gain net ÷ coûts cumulés × 100. La valorisation du temps ne garantit aucune économie de trésorerie.</p>
    </section>
  </div>
}
