import { lazy, Suspense, useEffect, useState } from 'react'
import { Link, NavLink, Navigate, Route, Routes, useLocation, useNavigate } from 'react-router-dom'
import { Activity, BookOpen, Building2, ChevronDown, CircleCheckBig, FileSearch, FolderOpen, History, LayoutDashboard, LockKeyhole, Menu, Monitor, Scale, ShieldCheck, Users, X } from 'lucide-react'
import { api, type Decision, type Portfolio, type Role } from './api'
import Dashboard from './Dashboard'
import Audit, { Clauses, Journal } from './Audit'

const Charts = lazy(() => import('./Charts'))
export const menus = {
  Analyste: [
    ['/', 'Vue d’ensemble', LayoutDashboard], ['/dossiers','Dossiers d’audit',FolderOpen],
    ['/atelier','Atelier d’audit',FileSearch], ['/contrats','Bibliothèque de contrats',BookOpen]
  ],
  Approbateur: [
    ['/finance','Vue finance',LayoutDashboard], ['/approbations','Approbations escaladées',CircleCheckBig],
    ['/atelier','Atelier d’audit',FileSearch], ['/regles','Règles et tolérances',Scale], ['/journal','Journal financier',History]
  ],
  Admin: [
    ['/sante','Santé du pipeline',Activity], ['/utilisateurs','Utilisateurs et rôles',Users],
    ['/fournisseurs','Fournisseurs et contrats',Building2], ['/securite','Journal de sécurité',LockKeyhole]
  ]
} as const

export function Navigation({role, close}: {role: Role, close: () => void}) {
  return <nav aria-label="Menu principal">{menus[role].map(([path,label,Icon]) =>
    <NavLink key={path} to={path} onClick={close}><Icon size={18}/>{label}</NavLink>)}</nav>
}

function Admin({data, path}: {data: Portfolio, path: string}) {
  if (path === '/fournisseurs') return <section className="panel"><h2>{data.report.supplier_name}</h2>
    <p>Contrat {data.report.contract_id} · Dossier {data.report.dossier_id}</p><Clauses data={data} readOnly/></section>
  if (path === '/utilisateurs') return <section className="panel"><h2>Accès en mode démo</h2>
    <p>Aucun compte connecté. Chaque rôle donne accès aux vues suivantes.</p>
    {Object.entries(menus).map(([role,items]) => <article key={role}><b>{role}</b><p>{items.map(x=>x[1]).join(' · ')}</p></article>)}</section>
  return <section className="panel"><h2>{path === '/securite' ? 'Aucun événement de sécurité disponible' : 'Services locaux'}</h2>
    <p>{path === '/securite' ? 'Le mode démo ne collecte aucun événement de connexion.' : 'État non mesuré · Les données de démonstration sont lues localement.'}</p></section>
}

export default function App() {
  const {pathname} = useLocation()
  const navigate = useNavigate()
  const [role,setRole] = useState<Role>(() => {
    const saved = sessionStorage.getItem('role')
    return saved === 'Admin' || saved === 'Approbateur' ? saved : 'Analyste'
  })
  const [open,setOpen] = useState(false)
  const [data,setData] = useState<Portfolio>()
  const [log,setLog] = useState<Decision[]>([])
  const [error,setError] = useState('')
  useEffect(()=>{
    if(open) document.querySelector<HTMLElement>('nav a')?.focus()
  },[open])
  useEffect(() => {
    Promise.all([api.portfolio(),api.journal()]).then(([p,l])=>{setData(p);setLog(l)})
      .catch(e => setError(e instanceof Error ? e.message : 'Données indisponibles'))
  },[])
  const title = menus[role].find(([path])=>path===pathname)?.[1] ?? 'Atelier d’audit'
  useEffect(()=>{
    document.title = title + ' · OmniAudit AI'
    window.scrollTo(0,0)
    document.querySelector('main')?.focus({preventScroll:true})
  },[pathname,title])
  const home = menus[role][0][0]
  return <div className={open?'shell open':'shell'} onKeyDown={e=>{
    if(open && e.key==='Escape'){
      setOpen(false)
      document.querySelector<HTMLElement>('.mobile')?.focus()
    }
  }}>
    <a className="skip" href="#contenu">Aller au contenu</a>
    <aside id="navigation">
      <Link className="brand" to={home} onClick={()=>setOpen(false)}>
        <svg width="36" height="40" viewBox="0 0 36 40" aria-hidden="true">
          <path fill="#79bafa" d="M18 0 35 10v19L18 39 1 29V10zm0 6L6 13v13l12 7 12-7V13z" fillRule="evenodd"/>
          <path fill="#ffa64e" d="m9 19 3-3 5 5L30 8l3 3-16 16z"/>
        </svg>OmniAudit <span>AI</span></Link>
      <small>Espace {role.toLowerCase()}</small>
      <Navigation role={role} close={()=>setOpen(false)}/>
      <div className="local"><ShieldCheck/><div>Traitement local<p>Données sur cet appareil</p></div></div>
    </aside>
    <div className="workspace">
      <header><button className="mobile" aria-label="Menu" aria-expanded={open} aria-controls="navigation" onClick={()=>setOpen(!open)}>{open?<X/>:<Menu/>}</button>
        <span className="crumb">Audit fournisseur <span>/</span> <b>{title}</b></span>
        <label className="role"><Monitor size={16}/> Mode démo
          <select value={role} onChange={e=>{
            const next = e.target.value as Role
            sessionStorage.setItem('role',next)
            setRole(next);setOpen(false);navigate(menus[next][0][0])
          }}>{Object.keys(menus).map(r=><option key={r}>{r}</option>)}</select><ChevronDown size={15}/>
        </label>
      </header>
      <main tabIndex={-1} id="contenu" onFocus={()=>setOpen(false)} onClick={()=>setOpen(false)}>
        {error ? <p role="alert">{error}</p> : !data ? <p role="status">Chargement du dossier…</p> :
        <Routes>
          {menus[role].map(([path,name])=><Route key={path} path={path} element={
            path==='/atelier' ? <Navigate to={'/atelier/'+data.report.dossier_id} replace/> :
            role==='Admin' ? <><h1>{name}</h1><Admin data={data} path={path}/></> :
            path==='/journal' ? <><h1>{name}</h1><Journal log={log}/></> :
            path==='/contrats'||path==='/regles' ? <><h1>{name}</h1><section className="panel"><h2>{data.report.contract_id} · {data.report.supplier_name}</h2><Clauses data={data}/></section></> :
            <Dashboard key={path} data={data} title={name} path={path} log={log}
              charts={props=><Suspense fallback={<p>Chargement des graphiques…</p>}><Charts {...props}/></Suspense>}/>
          }/>)}
          {role!=='Admin' && <Route path="/atelier/:id/:view?/:finding?" element={<Audit data={data} role={role} log={log} setLog={setLog}/>}/>}
          <Route path="*" element={<Navigate to={home} replace/>}/>
        </Routes>}
      </main>
    </div>
  </div>
}
