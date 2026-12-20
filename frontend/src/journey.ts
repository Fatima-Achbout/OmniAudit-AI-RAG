import type { Portfolio } from './api'

export type Journey = { progress: number; compact?: boolean; redraw?: () => void }

export function segment(p: number, start: number, end: number) {
  const t = Math.max(0, Math.min(1, (p - start) / (end - start)))
  return t * t * (3 - 2 * t)
}

// Le cadrage porte sur la partie renseignée. Les coordonnées restent celles du PDF.
export const crop = 0.51
export function evidence(data: Portfolio) {
  return (['purchase_order', 'invoice', 'goods_received_note'] as const).map((key, index) => {
    const doc = data.docs[key]
    const { width, height, text_source } = doc.pages[0]
    const box = data.report.findings[index].document_evidence.find(
      e => e.document_id === doc.document_id && e.page === 1,
    )?.bbox
    return {
      src: '/evidence/' + key + '-1.png',
      source: text_source,
      aspect: width / (height * crop),
      box: box && {
        x: box[0] / width, y: box[1] / (height * crop),
        w: (box[2] - box[0]) / width, h: (box[3] - box[1]) / (height * crop),
      },
    }
  })
}
export type Sheet = ReturnType<typeof evidence>[number]
