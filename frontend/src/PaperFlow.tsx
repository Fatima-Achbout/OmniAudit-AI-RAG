import { gsap } from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import { useGSAP } from '@gsap/react'
import { useMemo, type RefObject } from 'react'
import { Link } from 'react-router-dom'
import { ArrowUpRight, CheckCircle2, FileText, ScanLine, Scale } from 'lucide-react'
import { evidence, type Journey } from './journey'
import type { Portfolio } from './api'
import { twin } from './twin'

gsap.registerPlugin(ScrollTrigger, useGSAP)

type PhaseInfo = {
  title: string
  meta: string
}

const PHASES: PhaseInfo[] = [
  { title: 'Bon de commande · Facture · Bon de réception', meta: '01' },
  { title: 'Extraction locale · coordonnée par coordonnée', meta: '02' },
  { title: 'Rapprochement Decimal & contrat', meta: '03' },
]

export default function PaperFlow({
  data,
  inspect,
  phase,
  travel,
  journey,
  track,
  setPhase,
}: {
  track: RefObject<HTMLElement | null>
  journey: Journey
  setPhase: (phase: number) => void
  phase: number
  travel: boolean
  data: Portfolio
  inspect: (path: string) => void
}) {
  useGSAP(() => {
    journey.compact = !travel
    journey.progress = travel ? 0 : 1
    journey.redraw?.()
    setPhase(0)
    if (!travel) return
    const root = track.current!
    let step = 0
    gsap.to(journey, {
      progress: 1, ease: 'none',
      scrollTrigger: { trigger: root, start: 'top top', end: 'bottom bottom', scrub: true },
      onUpdate() {
        const p = journey.progress
        journey.redraw?.()
        root.style.setProperty('--progress', String(p))
        const next = p < .13 ? 0 : p < .33 ? 1 : p < .53 ? 2 : p < .69 ? 3 : 4
        if (step !== next) {
          step = next
          setPhase(next)
        }
      },
    })
    return () => { root.style.removeProperty('--progress') }
  }, { scope: track, dependencies: [travel], revertOnUpdate: true })

  const phaseIndex = phase === 4 ? 2 : phase >= 2 ? 1 : 0
  const model = useMemo(() => twin(data), [data])
  const cards = useMemo(() => evidence(data), [data])
  const quantity = data.report.findings[1]
  if (travel && !phase) return null

  return (
    <section className="paperflow" aria-label="Digitalisation · Innovation & Digitalisation">
      <div className="pf-sticky">
        <div className="pf-head">
          <div>
            <h2>{data.report.supplier_name} · {data.report.contract_id}</h2>
            <p className="pf-phase-label">
              {phaseIndex === 0 && <FileText size={15} />}
              {phaseIndex === 1 && <ScanLine size={15} />}
              {phaseIndex === 2 && <Scale size={15} />}
              <span>{PHASES[phaseIndex].title}</span>
            </p>
          </div>
          <div className="pf-rail" aria-hidden="true">
            <span className="pf-mono">Innovation &amp; Digitalisation</span>
            <div className="pf-bar">
              <div className="pf-bar-fill" />
            </div>
          </div>
        </div>

        {!travel && (
          <div className="pf-deck">
            {cards.map(({ src, aspect, box, source }, i) => {
              const page = model.pages[i]
              return (
                <button key={src} type="button" className="pf-sheet" onClick={() => inspect(page.url)}>
                  <div className="pf-sheet-frame" style={{ aspectRatio: aspect }}>
                    <img src={src} alt={page.label} />
                    {box && <div className="pf-bbox" style={{
                      left: box.x * 100 + '%', top: box.y * 100 + '%',
                      width: box.w * 100 + '%', height: box.h * 100 + '%',
                    }} />}
                  </div>
                  <div className="pf-chip">
                    <span className="pf-chip-doc">{page.label}</span>
                    <code>{page.id}</code>
                    <span className="pf-chip-src">{source}</span>
                  </div>
                </button>
              )
            })}
          </div>
        )}
        {travel && phase === 3 && (
          <div className="field-sources">
            {model.pages.map((page, i) => (
              <button type="button" key={page.id} onClick={() => inspect(page.url)}>
                <span>{page.label}</span>
                <code>{page.id}</code>
                <small>{cards[i].source}</small>
              </button>
            ))}
          </div>
        )}
        {(!travel || phase === 3) && (
          <button className="extracted" type="button" onClick={() => inspect(model.pages[1].url)}>
            <code>{quantity.line_reference}</code>
            <span>{model.findings[1].label}</span>
            <strong>{quantity.deltas.invoiced_quantity}</strong>
          </button>
        )}
        <div className="pf-results" hidden={travel && phase !== 4}>
          {model.findings.map((f) => (
            <button type="button" key={f.url} className="pf-result" onClick={() => inspect(f.url)}>
              <CheckCircle2 size={16} aria-hidden="true" />
              <span>
                {f.label}
                <small>{f.detail}</small>
              </span>
              <strong>{f.value}</strong>
              <ArrowUpRight size={15} aria-hidden="true" />
            </button>
          ))}
          <Link className="pf-result pf-more" to="/digitalisation">
            <span>Avant / après</span>
            <ArrowUpRight size={15} aria-hidden="true" />
          </Link>
        </div>
      </div>
    </section>
  )
}
