import { useMemo, useRef, useState } from 'react'
import { Link } from 'react-router-dom'
import { ArrowUpRight, CheckCircle2, FileText, ScanLine, Scale } from 'lucide-react'
import { gsap } from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import { useGSAP } from '@gsap/react'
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
}: {
  data: Portfolio
  inspect: (path: string) => void
}) {
  const trackRef = useRef<HTMLElement>(null)
  const [phaseIndex, setPhaseIndex] = useState(0)
  const model = useMemo(() => twin(data), [data])

  // Real evidence highlights & extracted values from demo.json (zero invented data)
  const cards = useMemo(() => {
    const keys: (keyof Portfolio['docs'])[] = ['purchase_order', 'invoice', 'goods_received_note']
    return keys.map((key, idx) => {
      const doc = data.docs[key]
      const page = doc.pages[0]
      const finding = data.report.findings[idx]
      const ev = finding.document_evidence.find((e) => e.document_id === doc.document_id)
      const bbox = ev?.bbox
      const boxStyle =
        bbox && page
          ? {
              left: (bbox[0] / page.width) * 100 + '%',
              top: (bbox[1] / page.height) * 100 + '%',
              width: ((bbox[2] - bbox[0]) / page.width) * 100 + '%',
              height: ((bbox[3] - bbox[1]) / page.height) * 100 + '%',
            }
          : null
      return {
        key,
        docId: doc.document_id,
        label: model.pages[idx].label,
        refValue: model.pages[idx].id ?? '',
        source: page.text_source,
        finding: model.findings[idx],
        src: `/evidence/${key}-1.png`,
        width: page.width,
        height: page.height,
        boxStyle,
        url: model.pages[idx].url,
      }
    })
  }, [data, model])

  useGSAP(
    () => {
      const media = gsap.matchMedia()
      media.add('(min-width: 881px) and (prefers-reduced-motion: no-preference)', () => {
        trackRef.current?.setAttribute('data-animated', 'true')
        const sheets = gsap.utils.toArray<HTMLElement>('.pf-sheet')
        const scans = gsap.utils.toArray<HTMLElement>('.pf-scan')
        const boxes = gsap.utils.toArray<HTMLElement>('.pf-bbox')
        const chips = gsap.utils.toArray<HTMLElement>('.pf-chip')
        const links = gsap.utils.toArray<HTMLElement>('.pf-result')
        const bar = trackRef.current?.querySelector<HTMLElement>('.pf-bar-fill')

        const tl = gsap.timeline({
          scrollTrigger: {
            trigger: trackRef.current,
            start: 'top top',
            end: 'bottom bottom',
            scrub: 0.65,
            onUpdate: (self) => {
              const p = self.progress
              if (bar) bar.style.transform = `scaleX(${Math.max(0.02, p)})`
              const next = p < 0.34 ? 0 : p < 0.68 ? 1 : 2
              setPhaseIndex((prev) => (prev === next ? prev : next))
            },
          },
        })

        // Initial tight stacked paper pile
        gsap.set(sheets[0], { xPercent: -6, yPercent: 4, rotation: -6, scale: 0.9, z: -20 })
        gsap.set(sheets[1], { xPercent: 0, yPercent: 0, rotation: 2, scale: 0.94, z: 12 })
        gsap.set(sheets[2], { xPercent: 6, yPercent: -2, rotation: 7, scale: 0.88, z: -40 })
        gsap.set(scans, { yPercent: -10, opacity: 0 })
        gsap.set(boxes, { opacity: 0, scale: 0.92 })
        gsap.set(chips, { opacity: 0, y: 20, scale: 0.95 })
        gsap.set(links, { opacity: 0, y: 16 })

        // Phase 1: Fan the paper stack into an exploded optical triptych
        tl.to(sheets[0], { xPercent: -108, yPercent: 1, rotation: -2.5, scale: 0.98, z: 0, ease: 'power2.inOut', duration: 0.32 }, 0)
          .to(sheets[1], { xPercent: 0, yPercent: -3, rotation: 0, scale: 1.02, z: 36, ease: 'power2.inOut', duration: 0.32 }, 0)
          .to(sheets[2], { xPercent: 108, yPercent: 1, rotation: 2.5, scale: 0.98, z: 0, ease: 'power2.inOut', duration: 0.32 }, 0)

        // Phase 2: Laser scanline sweeps across each PDF & reveals real bbox highlights
        tl.to(scans, { opacity: 1, duration: 0.06, stagger: 0.04 }, 0.3)
          .to(scans, { yPercent: 100, stagger: 0.04, duration: 0.28, ease: 'power1.inOut' }, 0.32)
          .to(boxes, { opacity: 1, scale: 1, stagger: 0.05, duration: 0.16, ease: 'power2.out' }, 0.44)
          .to(scans, { opacity: 0, duration: 0.08 }, 0.62)

        // Phase 3: Lift structured extracted field chips & reveal the verified findings links
        tl.to(chips, { opacity: 1, y: 0, scale: 1, stagger: 0.05, duration: 0.2, ease: 'power2.out' }, 0.62)
          .to(links, { opacity: 1, y: 0, stagger: 0.05, duration: 0.18, ease: 'power2.out' }, 0.72)

        return () => trackRef.current?.removeAttribute('data-animated')
      })
      return () => media.revert()
    },
    { scope: trackRef },
  )

  return (
    <section className="paperflow" ref={trackRef} aria-label="Digitalisation · Innovation & Digitalisation">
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

        <div className="pf-stage">
          <div className="pf-deck">
            {cards.map((c) => (
              <button
                type="button"
                key={c.key}
                className="pf-sheet"
                onClick={() => inspect(c.url)}
                aria-label={`${c.label} ${c.refValue}`}
              >
                <div className="pf-sheet-frame" style={{ aspectRatio: c.width / c.height }}>
                  <img src={c.src} width={c.width} height={c.height} alt={`${c.label} · ${c.docId}`} />
                  <div className="pf-scan" aria-hidden="true"><i /></div>
                  {c.boxStyle && <div className="pf-bbox" style={c.boxStyle} aria-hidden="true" />}
                </div>
                <div className="pf-chip">
                  <span className="pf-chip-doc">{c.label}</span>
                  <code>{c.refValue}</code>
                  <span className="pf-chip-src">{c.source}</span>
                </div>
              </button>
            ))}
          </div>
        </div>

        <div className="pf-results">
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
