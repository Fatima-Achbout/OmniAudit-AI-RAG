import { useState } from 'react'
import { BookOpenCheck, FileSearch, Scale, RotateCcw } from 'lucide-react'

const services=[
  {name:'doc_service',port:8001,icon:FileSearch,title:'Extraire les champs',input:'Facture, commande et bon de réception',output:'Champs, niveaux de confiance et coordonnées des preuves'},
  {name:'reconciliation_service',port:8002,icon:Scale,title:'Comparer les pièces',input:'Trois extractions structurées',output:'Écarts calculés en Decimal et demande de justification'},
  {name:'rag_service',port:8000,icon:BookOpenCheck,title:'Retrouver les clauses',input:'Contrat et écarts à expliquer',output:'Citations, pages et limites à examiner'}
]
export default function Pipeline(){
  const [run,replay]=useState(0)
  return <div className="pipeline">
    <div className="line"><b className="sim">Statuts simulés · Aucun test réseau</b>
      <button onClick={()=>replay(run+1)}><RotateCcw size={16}/>Rejouer le parcours</button></div>
    <ol key={run}>{services.map(({name,port,icon:Icon,title,input,output})=>
      <li key={name}><Icon size={31}/><h2>{title}</h2>
        <code>{name}</code><p>Port {port}</p>
        <span className="badge green">Disponible · simulé</span>
        <dl><dt>Entrée</dt><dd>{input}</dd><dt>Sortie</dt><dd>{output}</dd></dl>
      </li>)}</ol>
    <section className="panel"><h2>Le rapport revient à l’approbateur</h2>
      <p>Le service de rapprochement rassemble les calculs et les citations. Une personne vérifie les preuves et décide de la suite.</p>
      <p>Le schéma présente les échanges prévus. La démo lit des extractions préparées et un rapport local avec recherche contractuelle et modèle simulés. La disponibilité et la latence des services ne sont pas mesurées.</p>
    </section>
  </div>
}
