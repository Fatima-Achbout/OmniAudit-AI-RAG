import { expect, it } from 'vitest'
import { MockApi } from './api'
import { crop, evidence, segment } from './journey'

it('conserve les coordonnées de la quantité facturée après recadrage', async () => {
  const data = await new MockApi().portfolio()
  const { width, height } = data.docs.invoice.pages[0]
  const invoice = evidence(data)[1]
  const b = invoice.box!
  expect(data.report.findings[1].line_reference).toBe('JOINT-T40')
  expect(data.report.findings[1].deltas.invoiced_quantity).toBe('110')
  expect(b.x * width).toBeCloseTo(314.99)
  expect(b.y * height * crop).toBeCloseTo(304.33)
  expect((b.x + b.w) * width).toBeCloseTo(330)
  expect((b.y + b.h) * height * crop).toBeCloseTo(316.69)
  expect(invoice.aspect).toBeCloseTo(width / (height * crop))
})

it('borne la progression même si le défilement saute une étape ou repart en arrière', () => {
  expect([0, 1, .4, .2].map(p => segment(p, .3, .5))).toEqual([0, 1, expect.closeTo(.5), 0])
})
