import { useEffect, useRef, useState, type ReactNode } from 'react'
import { Link, NavLink, useParams, useSearchParams } from 'react-router-dom'
import { ArrowLeft, ArrowRight, ZoomIn, ZoomOut } from 'lucide-react'
import { actions, api, type Decision, type Portfolio, type Role } from './api'
import { date, kinds, money, risks } from './model'
import { displayAmount } from './amount'
import { Status } from './Dashboard'

type Props = {data:Portfolio, role:Role, switchRole?:()=>void, log:Decision[], setLog:(log:Decision[])=>void}
const decimal = (value:string) => value.replace('.',',')
const titles = {invoice:'Facture',purchase_order:'Bon de commande',goods_received_note:'Bon de réception'}

function explanations({report:r,docs}: Portfolio) {
  const [p,q,d] = r.findings.map(f=>f.deltas)
  const penalty = r.contract_penalties[r.findings[2].discrepancy_id]
  const cap = r.contract_penalties[r.findings[0].discrepancy_id].contract_cap_percent
  const tolerance = r.findings[1].contract_analysis?.extracted_parameters.quantity_tolerance_percent
  return [
    {
      delta:'+'+decimal(p.delta_percent)+' %',
      rule:`Prix facturé de ${displayAmount(p.invoiced_unit_price)} contre ${displayAmount(p.ordered_unit_price)} commandés. Plafond annuel de ${decimal(cap)} %.`,
      formula:`(${decimal(p.invoiced_unit_price)} − ${decimal(p.ordered_unit_price)}) ÷ ${decimal(p.ordered_unit_price)} × 100 ≈ ${decimal(p.delta_percent)} %\n${displayAmount(p.delta_unit_price)} × ${docs.invoice.document.lines[0].quantity.value} = ${displayAmount(p.line_amount_impact)} HT`,
      limit:'Vérifier la date anniversaire, le prix en vigueur et la notification écrite de révision.'
    },{
      delta:'+'+decimal(q.delta_percent)+' %',
      rule:`${q.invoiced_quantity} unités facturées, ${q.ordered_quantity} commandées et ${q.received_quantity} reçues. La tolérance de ±${tolerance} % concerne la livraison.`,
      formula:`(${q.invoiced_quantity} − ${q.admissible_quantity}) ÷ ${q.admissible_quantity} × 100 = ${decimal(q.delta_percent)} %\n${q.delta_quantity} × ${displayAmount(docs.invoice.document.lines[1].unit_price.value!)} = ${displayAmount(q.line_amount_impact)} HT`,
      limit:'La quantité reçue est conforme. Demander un justificatif pour les unités facturées en plus.'
    },{
      delta:'+'+d.delay_days+' jours',
      rule:`Livraison prévue le ${date(d.expected_delivery_date)}, reçue le ${date(d.actual_delivery_date)}. Plafond de ${penalty.cap_percent} % de la commande HT.`,
      formula:`${d.delay_days} jours × ${decimal(penalty.rate_percent_per_day)} % = ${decimal(penalty.computed_penalty_percent)} % des marchandises en retard`,
      limit:'Confirmer la valeur HT livrée en retard avant de chiffrer la pénalité en euros.'
    }
  ]
}

export function Clauses({data,index,readOnly=false}: {data:Portfolio,index?:number,readOnly?:boolean}) {
  return data.report.findings.map((f,i)=>index!==undefined && index!==i ? null :
    f.contract_analysis?.citations.map(c=><article key={c.clause_number}>
      <b>{kinds[i]} · Article {c.clause_number} · page {c.page}</b>
      <blockquote>« {c.quote} »</blockquote>
      {!readOnly && index===undefined && <Link to={'/atelier/'+data.report.dossier_id+'/preuve/'+i}>Examiner l’écart</Link>}
    </article>))
}

function Proof({data,index}: {data:Portfolio,index:number}) {
  const [params,setParams] = useSearchParams()
  const [zoom,setZoom] = useState(false)
  const f = data.report.findings[index]
  const detail = explanations(data)[index]
  const proofs = [...f.document_evidence]
  const po = data.docs.purchase_order.document.lines[1].quantity.evidence
  if(index===1 && po?.bbox) proofs.push({...po,bbox:po.bbox})
  function key(id:string) {
    return (Object.keys(data.docs) as (keyof Portfolio['docs'])[]).find(k=>data.docs[k].document_id===id)!
  }
  const selected = Math.max(0,proofs.findIndex(p=>key(p.document_id)===params.get('piece')))
  const proof = proofs[selected]
  const doc = key(proof.document_id)
  const page = data.docs[doc].pages[proof.page-1]
  const reference = {
    invoice: data.docs.invoice.document.invoice_number.value,
    purchase_order: data.docs.purchase_order.document.po_number.value,
    goods_received_note: data.docs.goods_received_note.document.grn_number.value,
  }[doc]
  const [x,y,right,bottom] = proof.bbox
  const left = x/page.width*100, top = y/page.height*100
  return <div className="proof">
    <section className="panel">
      <div className="line"><h2>Pièce justificative</h2>
        <button onClick={()=>setZoom(!zoom)}>{zoom?<ZoomOut size={16}/>:<ZoomIn size={16}/>}{zoom?'Page entière':'Agrandir'}</button></div>
      <div className="choices">{proofs.map((p,j)=><button key={p.document_id} aria-pressed={selected===j} onClick={()=>setParams({piece:key(p.document_id)},{replace:true})}>{titles[key(p.document_id)]}</button>)}</div>
      <details key={doc} className="coordinates">
        <summary><b>{reference}</b> · Zone surlignée sur la page {page.number}</summary>
        <code>{proof.document_id} · zone en points [{proof.bbox.join(', ')}]</code>
      </details>
      <div className="paper" role="region" aria-label="Page du document" tabIndex={0} key={doc} ref={el=>{
        if(el){el.scrollTop=Math.max(0,el.scrollHeight*top/100-el.clientHeight*.38)
          el.scrollLeft=Math.max(0,el.scrollWidth*left/100-el.clientWidth*.5)}
      }}>
        <div style={{width:zoom?'180%':'100%',aspectRatio:page.width/page.height}}>
          <img width={page.width} height={page.height} src={`/evidence/${doc}-${page.number}.png`} alt={titles[doc]+' · '+detail.rule}/>
          <mark aria-label="Zone de preuve" style={{left:left+'%',top:top+'%',width:(right-x)/page.width*100+'%',height:(bottom-y)/page.height*100+'%'}}/>
        </div>
      </div>
    </section>
    <div><section className="panel"><h2>Explication <small className="finding-ref">{f.discrepancy_id}</small></h2><p>{detail.rule}</p>
      <pre>Calcul exact (sans arrondi){'\n'}{detail.formula}</pre><p><b>À confirmer</b> · {detail.limit}</p></section>
      <section className="panel"><h2>Contrat {data.report.contract_id}</h2><Clauses data={data} index={index}/></section></div>
  </div>
}

export function Journal({log}:{log:Decision[]}) {
  return <section className="panel"><h2>Journal des décisions</h2>
    {!log.length && <p>Aucune décision enregistrée sur cet appareil.</p>}
    {log.map((l,i)=><article key={i}><b>{l.dossier} · {l.action}</b>
      <p>{l.reason}</p><small>{l.role} · {new Date(l.date).toLocaleString('fr-FR')} · Mode démo</small></article>)}</section>
}

function DecisionForm({data,role,log,setLog,switchRole}:Props) {
  const heading = useRef<HTMLHeadingElement>(null)
  const switched = useRef(false)
  useEffect(() => {
    if (switched.current) heading.current?.focus()
  }, [role])
  const [message,setMessage] = useState('')
  return <>{role==='Approbateur'?<form className="panel" onSubmit={async e=>{
    e.preventDefault()
    const form = e.currentTarget
    const values = new FormData(form)
    try {
      setLog(await api.decide({dossier:data.report.dossier_id,role,action:values.get('action') as Decision['action'],reason:String(values.get('reason'))}))
      setMessage('Décision enregistrée dans le journal local.')
      form.reset()
    } catch(e) {setMessage(e instanceof Error?e.message:'Enregistrement impossible.')}
  }}>
    <h2 ref={heading} tabIndex={-1}>Décision humaine</h2><p>Mode démo · Aucun paiement ni envoi. Le motif reste sur cet appareil.</p>
    <fieldset><legend>Choix obligatoire</legend>{actions.map(a=><label key={a}><input required type="radio" name="action" value={a}/> {a}</label>)}</fieldset>
    <label>Motif obligatoire<textarea name="reason" required rows={3} maxLength={1500}/></label>
    <button className="primary">Enregistrer la décision</button><p role="status">{message}</p>
  </form>:<section className="panel">
    <p>Ce dossier est affecté à l’approbateur. Sélectionnez ce rôle en mode démo pour décider.</p>
    {role === 'Analyste' && switchRole && (
      <button type="button" className="primary switch-role" onClick={() => {
        switched.current = true
        switchRole()
      }}>Passer en Approbateur (mode démo) <ArrowRight size={16}/></button>
    )}
  </section>}
    <Journal log={log}/></>
}

const columns = ['Commande', 'Réception', 'Facture', 'Règle et écart']

function Cell({column, children}: {column: 0 | 1 | 2 | 3; children: ReactNode}) {
  return <td><span className="mobile-column" aria-hidden>{columns[column]}</span>{children}</td>
}

const steps = [
  ['', 'Rapprochement'],
  ['preuve', 'Preuves'],
  ['rapport', 'Rapport'],
  ['decision', 'Décision'],
] as const

function Guide({base, view = ''}: {base: string; view?: string}) {
  const current = steps.findIndex(([path]) => path === view)
  const next = current >= 0 ? steps[current + 1] : undefined
  return <div className="guide">
    <ol>
      {steps.map(([path, label], i) => (
        <li key={label} className={i === current + 1 ? 'upcoming' : undefined}>
          <NavLink end={!path} to={path ? base + '/' + path : base}>
            <span>{i + 1}</span> {label}
          </NavLink>
          {i < steps.length - 1 && <ArrowRight aria-hidden size={15}/>}
        </li>
      ))}
    </ol>
    {next && <Link className="primary" to={base + '/' + next[0]} aria-label={'Étape suivante · ' + next[1]}>
      Étape suivante <ArrowRight size={16}/>
    </Link>}
  </div>
}

export default function Audit(props:Props) {
  const {data,role} = props
  const {report,docs} = data
  const {id,view,finding} = useParams()
  const row = data.rows.find(r=>r.id===id)
  const back = <Link className="back" to={role==='Analyste'?'/dossiers':'/finance'}><ArrowLeft size={16}/> Retour aux dossiers</Link>
  if(!row) return <>{back}<h1>Dossier introuvable</h1></>
  const base = '/atelier/'+id
  const index = Number(finding??0)
  const info = explanations(data)
  const head = <>{back}<div className="heading"><div><h1>{row.supplier}</h1>
    <p>{row.id} · {date(row.date)} · Risque {risks[row.risk].toLowerCase()} · {money(row.amount)} d’écarts HT</p></div><Status row={row}/></div></>
  if(row.simulated) return <>{head}<section className="panel"><h2>Données simulées · sans pièces</h2>
    <p>Ce scénario ne contient ni pièces justificatives ni rapport réel.</p>
    {kinds.map((k,i)=><article key={k}>{k} · {row.types[i]}</article>)}
    <p>Taux de pénalité de {row.penalty/100} % · {row.uncertain} champs incertains sur {row.fields}</p>
    <Link className="primary demo-link" to={'/atelier/'+report.dossier_id}>
      Ouvrir le dossier démo {report.dossier_id} <ArrowRight size={16}/>
    </Link></section></>
  const inv = docs.invoice.document
  const order = docs.purchase_order.document
  const receipt = docs.goods_received_note.document
  return <>{head}
    <Guide base={base} view={view}/>
    <div className="audit-step" key={view ?? 'rapprochement'}>
    {!view && <section className="panel list"><div className="line"><h2>Rapprochement à trois voies</h2><span>{report.contract_id}</span></div>
      <div className="scroll"><table className="comparison"><caption>Quantités et prix unitaires hors taxes</caption>
        <thead><tr><th>Référence</th><th>{columns[0]}<small>{order.po_number.value}</small></th>
          <th>{columns[1]}<small>{receipt.grn_number.value}</small></th><th>{columns[2]}<small>{inv.invoice_number.value}</small></th><th>{columns[3]}</th></tr></thead>
        <tbody>{inv.lines.map(l=>{
          const ref = l.reference.value
          const po = order.lines.find(x=>x.reference.value===ref)!
          const gr = receipt.lines.find(x=>x.reference.value===ref)!
          const i = report.findings.findIndex(f=>f.line_reference===ref)
          return <tr key={ref}><th scope="row">{ref}<small>{l.description.value}</small></th>
            <Cell column={0}>{po.quantity.value} × {displayAmount(po.unit_price.value!)}</Cell>
            <Cell column={1}>{gr.quantity_received.value}</Cell>
            <Cell column={2}>{l.quantity.value} × {displayAmount(l.unit_price.value!)}</Cell>
            <Cell column={3}>{i<0?<span className="green badge">Conforme</span>:<Link className="danger" to={base+'/preuve/'+i}>{kinds[i]} {info[i].delta} →</Link>}</Cell></tr>
        })}
        <tr><th scope="row">Date de livraison</th>
          <Cell column={0}>{date(order.expected_delivery_date.value!)}</Cell>
          <Cell column={1}>{date(receipt.receipt_date.value!)}</Cell>
          <Cell column={2}>—</Cell>
          <Cell column={3}><Link className="danger" to={base+'/preuve/2'}>Retard {info[2].delta} →</Link></Cell></tr></tbody></table></div>
      <div className="line"><b>Facture TTC · {displayAmount(inv.totals.total_incl_tax.value!)}</b><Link className="primary" to={base+'/preuve'}>Vérifier les preuves <ArrowRight size={16}/></Link></div>
    </section>}
    {view==='preuve' && <><div className="choices">{info.map((x,i)=><Link key={i} aria-current={index===i?'page':undefined} to={base+'/preuve/'+i}>{kinds[i]} {x.delta}</Link>)}</div>
      {info[index]?<Proof key={index} data={data} index={index}/>:<p>Écart introuvable</p>}</>}
    {view==='rapport' && <div className="proof"><section className="panel"><h2>Rapport d’audit · {report.contract_id}</h2>
      <p>Validation humaine requise · Approbateur</p>
      {info.map((x,i)=><article key={i}><Link to={base+'/preuve/'+i}>{kinds[i]} {x.delta} · Voir la preuve</Link>
        <p>{x.rule}</p><pre>{x.formula}</pre><p>{x.limit}</p></article>)}
      <Link className="primary" to={base+'/decision'}>Examiner la décision <ArrowRight size={16}/></Link></section>
      <section className="panel"><h2>Projet de courrier de litige</h2><p className="sim">Brouillon · jamais envoyé automatiquement</p>
        <article>
          {report.draft_dispute?.subject && <details className="coordinates">
            <summary><b>{report.draft_dispute.subject.replace(docs.invoice.document_id, inv.invoice_number.value ?? docs.invoice.document_id)}</b></summary>
            <code>{docs.invoice.document_id}</code>
          </details>}
          <p>Bonjour {row.supplier},</p>
          <p>Le contrôle du dossier {id} fait ressortir les écarts suivants.</p>
          {info.map((x,i)=><p key={i}>{report.findings[i].line_reference} {x.rule} {x.formula} (articles {report.findings[i].contract_analysis?.citations.map(c=>c.clause_number).join(', ')})</p>)}
          <p>Merci de nous transmettre un avoir rectificatif ou vos éléments justificatifs.</p></article></section></div>}
    {view==='decision' && <DecisionForm {...props}/>}
    {view && !['preuve','rapport','decision'].includes(view) && <p>Vue introuvable.</p>}
    </div>
  </>
}
