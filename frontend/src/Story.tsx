import { useRef } from 'react'
import { Link } from 'react-router-dom'
import { ArrowRight, FileStack, Scale, ShieldCheck, ScanLine } from 'lucide-react'
import { gsap } from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import { useGSAP } from '@gsap/react'
import type { Portfolio } from './api'
import { displayAmount } from './amount'
import { useSmoothScroll } from './smooth'

gsap.registerPlugin(ScrollTrigger, useGSAP)

export default function Story({ data }: { data: Portfolio }) {
  useSmoothScroll(true)
  const root = useRef<HTMLDivElement>(null)
  const q = data.report.findings[1].deltas
  const chapters = [
    {
      step: 'Avant · Contrôle manuel',
      title: 'Retrouver la ligne dans trois pièces',
      body: 'L’analyste ouvre la commande, le bon de réception et la facture. Il recopie les références et vérifie les unités avant de chercher la clause de tolérance. Une facture dont le total est juste peut tout de même inclure des articles jamais reçus.',
      detail: 'Parcours reconstitué · Temps par dossier non mesuré',
      icon: FileStack,
      tone: 'neutral',
    },
    {
      step: 'Après · Extraction locale',
      title: 'Revenir au champ d’origine',
      body: 'Le service documentaire associe les valeurs extraites à leur page et à leur emplacement. Dans cette démo, les extractions sont déjà préparées. L’analyste peut rouvrir la pièce pour contrôler une lecture incertaine.',
      detail: 'Estimé · OCR de 2 à 4 secondes par page scannée. Durée par page non mesurée.',
      icon: ScanLine,
      tone: 'blue',
    },
    {
      step: 'Après · Rapprochement',
      title: 'Comparer les quantités en Decimal',
      body: `Le moteur compare les ${q.invoiced_quantity} joints facturés aux ${q.received_quantity} reçus et aux ${q.ordered_quantity} commandés. La différence de ${q.delta_quantity} unités représente ${displayAmount(q.line_amount_impact)} HT. Le dossier présente aussi un écart de prix et un retard.`,
      detail: 'Mesuré · 3 écarts attendus sur 3 retrouvés le 20/12/2026 sur les JSON de démonstration.',
      icon: Scale,
      tone: 'amber',
    },
    {
      step: 'Contrôle humain · Article 9',
      title: 'Décider si la clause s’applique',
      body: 'La tolérance concerne la livraison. Le bon confirme la quantité commandée. L’approbateur examine les unités facturées en plus, demande un justificatif et motive sa décision. Aucun paiement ni courrier ne part automatiquement.',
      detail: 'Profil local · Recherche contractuelle et modèle de langage simulés. Les citations ont été vérifiées dans le PDF.',
      icon: ShieldCheck,
      tone: 'green',
    },
  ]

  useGSAP(
    () => {
      const media = gsap.matchMedia()
      media.add('(prefers-reduced-motion: no-preference)', () => {
        gsap.fromTo(
          '.progression',
          { scaleY: 0 },
          {
            scaleY: 1,
            ease: 'none',
            scrollTrigger: {
              trigger: '.chapters',
              start: 'top 45%',
              end: 'bottom 75%',
              scrub: true,
            },
          },
        )
        gsap.utils.toArray<HTMLElement>('.chapter').forEach((el) => {
          gsap.from(el, {
            y: 30,
            opacity: 0.55,
            ease: 'power2.out',
            scrollTrigger: {
              trigger: el,
              start: 'top 90%',
              end: 'top 56%',
              scrub: true,
            },
          })
        })
      })
      return () => media.revert()
    },
    { scope: root },
  )

  return (
    <div ref={root} className="story">
      <div className="story-head">
        <h1>Digitalisation · avant / après</h1>
        <span className="story-sig">Innovation &amp; Digitalisation</span>
      </div>
      <div className="narrative">
        <section className="story-summary">
          <h2>Des joints facturés en trop ?</h2>
          <p>
            {data.report.supplier_name} · <code>{data.report.dossier_id}</code>
          </p>
          <div className="story-bars">
            {[
              ['Commande', Number(q.ordered_quantity), false],
              ['Réception', Number(q.received_quantity), false],
              ['Facture', Number(q.invoiced_quantity), true],
            ].map(([name, val, flagged]) => (
              <div key={String(name)} className={flagged ? 'is-flagged' : ''}>
                <div className="story-bar-row">
                  <span>{name}</span>
                  <strong>{val}</strong>
                </div>
                <div className="story-meter" aria-hidden="true">
                  <i style={{ width: (Number(val) / Number(q.invoiced_quantity)) * 100 + '%' }} />
                </div>
              </div>
            ))}
          </div>
          <Link to="/">
            Explorer le jumeau numérique <ArrowRight size={15} />
          </Link>
        </section>

        <div className="chapters">
          <div className="progression" />
          {chapters.map(({ step, title, body, detail, icon: Icon, tone }) => (
            <section className={'chapter tone-' + tone} key={title}>
              <div className="chapter-meta">
                <Icon size={16} aria-hidden="true" />
                <span>{step}</span>
              </div>
              <h2>{title}</h2>
              <p>{body}</p>
              <p className="chapter-proof">{detail}</p>
            </section>
          ))}
        </div>
      </div>

      <section className="panel story-foot">
        <h2>{displayAmount('0')} de licence · estimé</h2>
        <p>
          Le modèle proposé prévoit une utilisation locale sans redevance logicielle, sous réserve de vérifier les licences de distribution. Le matériel, l’installation et le support restent à financer. Coût total et gain de temps non mesurés.
        </p>
        <small>Source interne · Innovation &amp; Digitalisation, sections 1, 5 et 6.</small>
      </section>
    </div>
  )
}
