import { useEffect, useState, type ReactNode } from 'react'
import { Link } from 'react-router-dom'
import { ArrowRight, CalendarDays, ChevronRight, RotateCcw } from 'lucide-react'
import { animate } from 'motion'
import type { Decision, Portfolio, Row } from './api'
import { date, filterRows, initial, metrics, money, month, risks } from './model'

function Count({value, format=String}: {value:number,format?:(n:number)=>string}) {
  const [n,set] = useState(value)
  useEffect(()=>{
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) {set(value); return}
    const controls = animate(0,value,{duration:.48,ease:'easeOut',onUpdate:v=>set(Math.round(v))})
    return ()=>controls.stop()
  },[value])
  return <><span aria-hidden>{format(n)}</span><span className="sr-only">{format(value)}</span></>
}
export function Status({row}: {row: Row}) {
  const tone = row.status.startsWith('Conforme') ? 'green' : row.status.includes('non justifié') ? 'red' : row.status==='À vérifier' ? 'amber' : 'blue'
  return <span className={'badge '+tone}>{row.status}</span>
}
export type ChartProps = {rows: Row[], period:string, choose:(period:string)=>void}
type Props = {data:Portfolio, title:string, path:string, log:Decision[], charts:(p:ChartProps)=>ReactNode}

export default function Dashboard({data,title,path,log,charts}:Props) {
  const [filters,set] = useState(initial)
  const overview = path==='/ensemble' || path==='/finance'
  const base = path==='/approbations' ? data.rows.filter(r=>!r.simulated && data.report.assigned_role==='finance_manager') : data.rows
  const rows = filterRows(base,filters)
  const k = metrics(rows)
  const periods = [...new Set(base.map(r=>r.date.slice(0,7)))].sort()
  const previous = periods[periods.indexOf(filters.period)-1]
  const comparison = previous ? filterRows(base,{...filters,period:previous}) : []
  function filter(key:keyof typeof initial, title:string, all:string, options:Record<string,string>) {
    return <label>{title}<select value={filters[key]} onChange={e=>set({...filters,[key]:e.target.value})}>
      <option value="">{all}</option>{Object.entries(options).map(([key,v])=><option key={key} value={key}>{v}</option>)}
    </select></label>
  }
  return <>
    <div className="heading"><div><h1>{title}</h1>
      <p>{path==='/approbations' ? 'Dossiers affectés au responsable financier.' : 'Suivi des contrôles sur les factures fournisseurs'}</p></div>
      <Link className="primary" to="/atelier">Ouvrir le dossier démo <ArrowRight size={17}/></Link>
    </div>
    <div className="filters">
      <CalendarDays size={18}/>
      {filter('period','Période','Toutes les périodes',Object.fromEntries(periods.map(p=>[p,month(p)])))}
      {filter('status','Statut','Tous les statuts',Object.fromEntries(data.statuses.map(s=>[s,s])))}
      {filter('risk','Risque','Tous les risques',risks)}
      {filter('origin','Origine','Toutes les données',{demo:'Démo seule',sim:'Simulées'})}
      <button aria-label="Réinitialiser les filtres" title="Réinitialiser les filtres" onClick={()=>set(initial)}><RotateCcw size={16}/></button>
    </div>
    {overview && filters.period && rows.length>0 && <p role="status">
      {comparison?.length ? <>Variation des écarts HT par rapport à {month(previous)} · {money(k.amount-metrics(comparison).amount)}</>
        : 'Aucune période antérieure comparable.'} Seules les dates disponibles sont représentées.
    </p>}
    {overview && rows.length>0 && <>
      <section className="panel stats indicators" aria-label="Indicateurs">
        <div><span>Dossiers</span><strong><Count value={rows.length}/></strong><small>{rows.filter(r=>r.simulated).length} simulés</small></div>
        <div><span>Écarts HT</span><strong><Count value={k.amount} format={money}/></strong><small>Prix et quantités</small></div>
        <div><span>Montant à risque</span><strong className="danger"><Count value={k.risk} format={money}/></strong><small>Risque élevé ou critique</small></div>
        <div><span>Pénalité maximale</span><strong><Count value={k.penalty} format={n=>(n/100).toLocaleString('fr-FR')+' %'}/></strong><small>Taux par dossier</small></div>
        <div><span>Champs incertains</span><strong><Count value={k.uncertain}/></strong><small>Sur {k.fields} champs</small></div>
      </section>
      <div className="statuses">{data.statuses.map(s=><button key={s} aria-pressed={filters.status===s}
        onClick={()=>set({...filters,status:filters.status===s?'':s})}><b>{k.count(s)}</b> {s}</button>)}</div>
      {charts({rows,period:filters.period,choose:period=>set({...filters,period})})}
    </>}
    <section className="panel list"><div className="line"><h2>Dossiers d’audit <small>({rows.length})</small></h2>
      {rows.some(r=>r.simulated)&&<span className="sim">Données simulées incluses</span>}</div>
      {!rows.length ? <p role="status">Aucun dossier pour ces filtres. <button onClick={()=>set(initial)}>Tout afficher</button></p> :
      <div className="scroll"><table><caption className="sr-only">Dossiers filtrés et montants hors taxes</caption>
        <thead><tr>{['Dossier','Fournisseur','Date','Statut','Risque','Écart HT','Accès'].map(x=><th key={x}>{x}</th>)}</tr></thead>
        <tbody>{rows.map(r=><tr key={r.id}><th scope="row"><Link to={'/atelier/'+r.id}>{r.id}</Link>
          <small>{r.simulated?'Données simulées · sans pièces':'Démo'}</small></th>
          <td>{r.supplier}</td><td>{date(r.date)}</td><td><Status row={r}/><small>{log.find(l=>l.dossier===r.id)?.action}</small></td>
          <td><span className={r.risk}>{risks[r.risk]}</span></td><td>{money(r.amount)}</td>
          <td><Link aria-label={'Voir '+r.id} to={'/atelier/'+r.id}><ChevronRight size={18}/></Link></td></tr>)}</tbody>
      </table></div>}
    </section>
  </>
}
