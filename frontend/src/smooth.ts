import type Lenis from 'lenis'
import { useEffect, useRef } from 'react'

export function useSmoothScroll(enabled: boolean) {
  const scroller = useRef<Lenis | null>(null)
  useEffect(() => {
    if (!enabled) return
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return

    let active = true
    let cleanup: (() => void) | undefined

    ;(async () => {
      const [{ default: Lenis }, { gsap }, { ScrollTrigger }] = await Promise.all([
        import('lenis'),
        import('gsap'),
        import('gsap/ScrollTrigger'),
      ])
      if (!active) return
      gsap.registerPlugin(ScrollTrigger)

      const lenis = new Lenis({
        duration: 1.05,
        easing: (t: number) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
        smoothWheel: true,
        touchMultiplier: 1.2,
      })

      scroller.current = lenis
      const tick = (time: number) => lenis.raf(time * 1000)
      lenis.on('scroll', ScrollTrigger.update)
      gsap.ticker.add(tick)
      gsap.ticker.lagSmoothing(0)

      cleanup = () => {
        gsap.ticker.remove(tick)
        lenis.off('scroll', ScrollTrigger.update)
        scroller.current = null
        lenis.destroy()
      }
    })()

    return () => {
      active = false
      cleanup?.()
    }
  }, [enabled])

  return (top: number) => {
    if (scroller.current) scroller.current.scrollTo(top, { immediate: true })
    else window.scrollTo({ top, behavior: 'instant' })
  }
}
