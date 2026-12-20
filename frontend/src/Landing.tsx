import { Component, lazy, Suspense, useEffect, useMemo, useRef, useState, type ReactNode } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { ArrowRight, ArrowUpRight, Pause, Play, ShieldCheck } from 'lucide-react'
import { useReducedMotion } from 'motion/react'
import type { Portfolio, Role } from './api'
import { twin, type TwinProps } from './twin'

const Scene = lazy(()=>import('./Scene'))
class SceneBoundary extends Component<{children:ReactNode,fallback:ReactNode}> {
  state={failed:false}
  static getDerivedStateFromError(){return {failed:true}}
  render(){return this.state.failed?this.props.fallback:this.props.children}
}
function Diagram({model,inspect}: Pick<TwinProps,'model'|'inspect'>) {
  return <svg className="diagram" viewBox="0 0 720 480" aria-label="Schéma statique des pièces et des écarts">
    <path d="M114 225L360 120 606 225 360 387Z" fill="none" stroke="#86cbff" strokeWidth="3" strokeDasharray="8 6"/>
    {model.pages.map((p,i)=><g key={p.id} transform={`translate(${18+i*246},${i===1?22:105})`} onClick={()=>inspect(p.url)}>
      <rect width="192" height="218" rx="9" fill="#eef5ff"/>
      <text x="96" y="36" textAnchor="middle" fill="#13233a" fontSize="18">{p.label}</text>
      {[0,1,2].map(j=><rect key={j} x="20" y={77+j*39} width="152" height="13" rx="3" fill={i===j?'#ff973e':'#a9c2dc'}/>)}
    </g>)}
    <g onClick={()=>inspect('contract')}>
    <circle cx="360" cy="383" r="48" fill="#204b79" stroke="#83d4fd" strokeWidth="4"/>
    <path d="M338 380l17 17 28-32" stroke="#fff" strokeWidth="8" fill="none"/>
    <text x="360" y="460" textAnchor="middle" fill="white" fontSize="19">Contrat {model.contract}</text>
    </g>
  </svg>
}

export function Brand({close}:{close?:()=>void}){
  return <Link className="brand" to="/" onClick={close}>
    <svg width="36" height="40" viewBox="0 0 36 40" aria-hidden="true">
      <path fill="#79bafa" d="M18 0 35 10v19L18 39 1 29V10zm0 6L6 13v13l12 7 12-7V13z" fillRule="evenodd"/>
      <path fill="#ffa64e" d="m9 19 3-3 5 5L30 8l3 3-16 16z"/>
    </svg>OmniAudit <span>AI</span></Link>
}

export default function Landing({data,home,role,analyst,tools}:{data:Portfolio,home:string,role:Role,analyst:()=>void,tools:ReactNode}) {
  const model=useMemo(()=>twin(data),[data])
  const navigate=useNavigate()
  const reduced=useReducedMotion()
  const [webgl,setWebgl]=useState(false)
  const [visible,setVisible]=useState(false)
  const [playing,play]=useState(true)
  const stage=useRef<HTMLDivElement>(null)
  useEffect(()=>{
    const gl=document.createElement('canvas').getContext('webgl2')
    setWebgl(Boolean(gl))
    gl?.getExtension('WEBGL_lose_context')?.loseContext()
    let inside=false
    const refresh=()=>setVisible(inside && !document.hidden)
    const observer=new IntersectionObserver(([entry])=>{inside=entry.isIntersecting;refresh()})
    observer.observe(stage.current!)
    document.addEventListener('visibilitychange',refresh)
    return ()=>{observer.disconnect();document.removeEventListener('visibilitychange',refresh)}
  },[])
  useEffect(()=>{
    if(!visible||!playing||reduced) return
    const timer=setTimeout(()=>play(false),8000)
    return ()=>clearTimeout(timer)
  },[visible,playing,reduced])
  const inspect=(path:string)=>{
    if(path==='contract')return navigate(role==='Admin'?'/fournisseurs':role==='Approbateur'?'/regles':'/contrats')
    if(role==='Admin')analyst()
    navigate(path)
  }
  const fallback=<Diagram model={model} inspect={inspect}/>
  return <main className="landing" tabIndex={-1}>
    <div className="mast"><Brand/>
      {tools}
      <Link to="/vision/import">Vision</Link>
      <Link to="/digitalisation">Avant / après <ArrowUpRight size={17}/></Link></div>
    <div className="hero">
      <div className="pitch"><h1>Aucune alerte<br/>sans <em>preuve.</em></h1>
        <p>De la facture à la clause du contrat, retrouvez l’origine de chaque écart et gardez la main sur la décision.</p>
        <Link className="primary" to={home}>Entrer dans le cockpit <ArrowRight size={19}/></Link>
        <div className="assurance"><ShieldCheck size={18}/> Mode démo · Traitement local</div>
      </div>
      <section className="twin">
        <div className="line"><h2>Jumeau numérique du dossier</h2>
          {webgl&&!reduced&&<button onClick={()=>play(!playing)}>
            {playing?<Pause size={14}/>:<Play size={14}/>}{playing?'Pause':'Animer'}</button>}</div>
        <div className="stage" ref={stage}>
          {webgl?<SceneBoundary fallback={fallback}><Suspense fallback={fallback}>
            <Scene model={model} inspect={inspect} active={playing&&visible&&!reduced} failed={()=>setWebgl(false)}/>
          </Suspense></SceneBoundary>:fallback}
        </div>
        <div className="pieces">{model.pages.map(p=><button key={p.id} onClick={()=>inspect(p.url)}>{p.label}</button>)}
          <button onClick={()=>inspect('contract')}>Contrat {model.contract}</button></div>
      </section>
    </div>
    <section className="findings">
      <div><h2>{data.report.supplier_name}</h2><p>{data.report.dossier_id} · {role==='Admin'?'Preuves en mode Analyste':'Dossier de démo'}</p></div>
      {model.findings.map(f=><button key={f.url} onClick={()=>inspect(f.url)}>
        <span>{f.label}<small>{f.detail}</small></span><strong>{f.value}</strong><ArrowUpRight size={17}/></button>)}
    </section>
  </main>
}
