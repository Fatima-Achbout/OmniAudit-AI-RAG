import { CanvasTexture, LinearFilter, SRGBColorSpace } from 'three'

export interface PlateTextureData {
  label: string
  id: string
  findingIndex: number
  findingLabel: string
  findingValue: string
  findingDetail: string
  theme: 'dark' | 'light'
}

export function createPlateTexture(data: PlateTextureData): CanvasTexture {
  const w = 512
  const h = 672
  const canvas = document.createElement('canvas')
  canvas.width = w
  canvas.height = h
  const ctx = canvas.getContext('2d')!

  const dark = data.theme === 'dark'

  // Base optical sheet surface
  const bgGrad = ctx.createLinearGradient(0, 0, 0, h)
  if (dark) {
    bgGrad.addColorStop(0, '#f4f8ff')
    bgGrad.addColorStop(1, '#dde9f8')
  } else {
    bgGrad.addColorStop(0, '#ffffff')
    bgGrad.addColorStop(1, '#ebf1f8')
  }
  ctx.fillStyle = bgGrad
  ctx.fillRect(0, 0, w, h)

  // Subtle technical grid watermark
  ctx.strokeStyle = 'rgba(29, 71, 118, 0.055)'
  ctx.lineWidth = 1
  for (let x = 32; x < w; x += 32) {
    ctx.beginPath()
    ctx.moveTo(x, 0)
    ctx.lineTo(x, h)
    ctx.stroke()
  }
  for (let y = 32; y < h; y += 32) {
    ctx.beginPath()
    ctx.moveTo(0, y)
    ctx.lineTo(w, y)
    ctx.stroke()
  }

  // Registration corner marks
  ctx.strokeStyle = 'rgba(27, 94, 159, 0.35)'
  ctx.lineWidth = 2
  const mark = 16
  const pad = 16
  const corners: [number, number, number, number][] = [
    [pad, pad, 1, 1],
    [w - pad, pad, -1, 1],
    [pad, h - pad, 1, -1],
    [w - pad, h - pad, -1, -1],
  ]
  for (const [cx, cy, dx, dy] of corners) {
    ctx.beginPath()
    ctx.moveTo(cx + dx * mark, cy)
    ctx.lineTo(cx, cy)
    ctx.lineTo(cx, cy + dy * mark)
    ctx.stroke()
  }

  // Top document header strip
  const headGrad = ctx.createLinearGradient(0, 0, w, 128)
  headGrad.addColorStop(0, '#0d2645')
  headGrad.addColorStop(1, '#1a4f87')
  ctx.fillStyle = headGrad
  ctx.fillRect(0, 0, w, 128)

  // Thin luminous accent under header
  ctx.fillStyle = '#5bb8ff'
  ctx.fillRect(0, 125, w, 3)

  // Small index mark (geometric bar, no extra text)
  ctx.fillStyle = 'rgba(91, 184, 255, 0.22)'
  ctx.strokeStyle = 'rgba(139, 204, 255, 0.58)'
  ctx.lineWidth = 1.5
  roundRect(ctx, 34, 24, 56, 16, 5)
  ctx.fill()
  ctx.stroke()
  ctx.fillStyle = 'rgba(188, 226, 255, 0.85)'
  roundRect(ctx, 44, 30, 36, 4, 2)
  ctx.fill()

  // Subtle decorative alignment dots top-right (keep center y=82 clear for HTML label)
  ctx.fillStyle = 'rgba(226, 240, 255, 0.35)'
  roundRect(ctx, w - 98, 29, 44, 6, 3)
  ctx.fill()
  ctx.fillStyle = 'rgba(91, 184, 255, 0.65)'
  roundRect(ctx, w - 46, 29, 12, 6, 3)
  ctx.fill()

  // Subtle ID line strip below header
  ctx.fillStyle = 'rgba(18, 45, 79, 0.08)'
  roundRect(ctx, 32, 152, w - 64, 46, 8)
  ctx.fill()

  ctx.strokeStyle = 'rgba(27, 94, 159, 0.16)'
  ctx.lineWidth = 1.5
  ctx.stroke()

  // Simulated structural column guides
  const rowYs = [258, 360, 462]
  ctx.fillStyle = 'rgba(108, 135, 166, 0.55)'
  roundRect(ctx, 44, 218, 76, 6, 3)
  ctx.fill()
  roundRect(ctx, 360, 218, 92, 6, 3)
  ctx.fill()
  ctx.strokeStyle = 'rgba(19, 35, 58, 0.14)'
  ctx.beginPath()
  ctx.moveTo(32, 236)
  ctx.lineTo(w - 32, 236)
  ctx.stroke()

  rowYs.forEach((ry, idx) => {
    const active = idx === data.findingIndex
    if (active) {
      // Soft amber highlight band for the anomaly
      ctx.fillStyle = 'rgba(255, 158, 68, 0.22)'
      roundRect(ctx, 28, ry - 6, w - 56, 78, 10)
      ctx.fill()
      ctx.strokeStyle = '#d97214'
      ctx.lineWidth = 2.6
      ctx.stroke()

      // Active left tick bar inside texture
      ctx.fillStyle = '#d97214'
      roundRect(ctx, 38, ry + 8, 8, 50, 4)
      ctx.fill()

      // Target corner brackets on the extracted zone
      ctx.strokeStyle = '#9a4300'
      ctx.lineWidth = 2
      ctx.beginPath()
      ctx.moveTo(w - 48, ry + 6)
      ctx.lineTo(w - 38, ry + 6)
      ctx.lineTo(w - 38, ry + 16)
      ctx.moveTo(w - 48, ry + 60)
      ctx.lineTo(w - 38, ry + 60)
      ctx.lineTo(w - 38, ry + 50)
      ctx.stroke()
    } else {
      ctx.fillStyle = 'rgba(162, 189, 219, 0.26)'
      roundRect(ctx, 32, ry, w - 64, 62, 8)
      ctx.fill()

      // Structured placeholder bars representing normal verified lines
      ctx.fillStyle = '#6d8cac'
      roundRect(ctx, 50, ry + 16, 156, 11, 4)
      ctx.fill()
      ctx.fillStyle = '#9ab4cf'
      roundRect(ctx, 50, ry + 36, 98, 8, 4)
      ctx.fill()
      ctx.fillStyle = '#4e7298'
      roundRect(ctx, w - 134, ry + 22, 82, 12, 4)
      ctx.fill()
    }
  })

  // Footer totals rule & stamp line
  ctx.strokeStyle = 'rgba(19, 35, 58, 0.14)'
  ctx.lineWidth = 1.5
  ctx.beginPath()
  ctx.moveTo(32, 574)
  ctx.lineTo(w - 32, 574)
  ctx.stroke()

  ctx.fillStyle = '#8aa4bf'
  roundRect(ctx, 36, 594, 148, 12, 4)
  ctx.fill()
  ctx.fillStyle = '#b4c6d9'
  roundRect(ctx, 36, 616, 94, 9, 4)
  ctx.fill()

  ctx.fillStyle = '#1d4776'
  roundRect(ctx, w - 176, 592, 140, 22, 5)
  ctx.fill()
  ctx.fillStyle = '#5bb8ff'
  roundRect(ctx, w - 176, 620, 140, 5, 2)
  ctx.fill()

  const tex = new CanvasTexture(canvas)
  tex.colorSpace = SRGBColorSpace
  tex.minFilter = LinearFilter
  tex.magFilter = LinearFilter
  tex.anisotropy = 4
  tex.needsUpdate = true
  return tex
}

function roundRect(
  ctx: CanvasRenderingContext2D,
  x: number,
  y: number,
  w: number,
  h: number,
  r: number,
) {
  ctx.beginPath()
  ctx.moveTo(x + r, y)
  ctx.arcTo(x + w, y, x + w, y + h, r)
  ctx.arcTo(x + w, y + h, x, y + h, r)
  ctx.arcTo(x, y + h, x, y, r)
  ctx.arcTo(x, y, x + w, y, r)
  ctx.closePath()
}
