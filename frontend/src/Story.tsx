import { useRef } from 'react'
import { Link } from 'react-router-dom'
import { gsap } from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import { useGSAP } from '@gsap/react'
import type { Portfolio } from './api'

gsap.registerPlugin(ScrollTrigger,useGSAP)

export default function Story({data}:{data:Portfolio}) {
  const root=useRef<HTMLDivElement>(null)
  const q=data.report.findings[1].deltas
  const chapters=[
    ['Avant · Contrôle manuel','Retrouver la ligne dans trois pièces',
      'L’analyste ouvre la commande, le bon de réception et la facture. Il recopie les références et vérifie les unités avant de chercher la clause de tolérance. Une facture dont le total est juste peut tout de même inclure des articles jamais reçus.',
      'Parcours reconstitué · Temps par dossier non mesuré'],
    ['Après · Extraction locale','Revenir au champ d’origine',
      'Le service documentaire associe les valeurs extraites à leur page et à leur emplacement. Dans cette démo, les extractions sont déjà préparées. L’analyste peut rouvrir la pièce pour contrôler une lecture incertaine.',
      'Estimé · OCR de 2 à 4 secondes par page scannée. Durée par page non mesurée.'],
    ['Après · Rapprochement','Comparer les quantités en Decimal',
      `Le moteur compare les ${q.invoiced_quantity} joints facturés aux ${q.received_quantity} reçus et aux ${q.ordered_quantity} commandés. La différence de ${q.delta_quantity} unités représente ${q.line_amount_impact.replace('.',',')} € HT. Le dossier présente aussi un écart de prix et un retard.`,
      'Mesuré · 3 écarts attendus sur 3 retrouvés le 20/12/2026 sur les JSON de démonstration.'],
    ['Contrôle humain · Article 9','Décider si la clause s’applique',
      'La tolérance concerne la livraison. Le bon confirme la quantité commandée. L’approbateur examine les unités facturées en plus, demande un justificatif et motive sa décision. Aucun paiement ni courrier ne part automatiquement.',
      'Profil local · Recherche contractuelle et modèle de langage simulés. Les citations ont été vérifiées dans le PDF.'],
  ]
  useGSAP(()=>{
    const media=gsap.matchMedia()
    media.add('(prefers-reduced-motion: no-preference)',()=>{
      gsap.fromTo('.progression',{scaleY:0},{scaleY:1,ease:'none',scrollTrigger:{
        trigger:'.chapters',start:'top 45%',end:'bottom 75%',scrub:true
      }})
      gsap.utils.toArray<HTMLElement>('.chapter').forEach(el=>{
        gsap.from(el,{y:28,opacity:.65,ease:'power2.out',scrollTrigger:{trigger:el,start:'top 92%',end:'top 60%',scrub:true}})
      })
    })
    return ()=>media.revert()
  },{scope:root})
  return <div ref={root} className="story">
    <h1>Digitalisation · avant / après</h1>
    <div className="narrative">
      <section className="story-summary">
        <h2>Des joints facturés en trop ?</h2>
        <p>{data.report.supplier_name} · {data.report.dossier_id}</p>
        {['Commande','Réception','Facture'].map((name,i)=><div key={name}>
          <span>{name}</span><strong>{[q.ordered_quantity,q.received_quantity,q.invoiced_quantity][i]}</strong>
        </div>)}
        <Link to="/">Explorer le jumeau numérique →</Link>
      </section>
      <div className="chapters"><div className="progression"/>
        {chapters.map(([step,title,body,detail])=><section className="chapter" key={title}>
          <span>{step}</span><h2>{title}</h2><p>{body}</p><p>{detail}</p></section>)}
      </div>
    </div>
    <section className="panel"><h2>0 € de licence · estimé</h2>
      <p>Le modèle proposé prévoit une utilisation locale sans redevance logicielle, sous réserve de vérifier les licences de distribution. Le matériel, l’installation et le support restent à financer. Coût total et gain de temps non mesurés.</p>
      <small>Source interne · Innovation & Digitalisation, sections 1, 5 et 6.</small></section>
  </div>
}
