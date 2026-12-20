import { useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react'
import { Canvas, extend, useFrame, useThree } from '@react-three/fiber'
import { Html } from '@react-three/drei/web/Html.js'
import { shaderMaterial } from '@react-three/drei/core/ShaderMaterial.js'
import {
  AdditiveBlending,
  BufferAttribute,
  BufferGeometry,
  Color,
  CubicBezierCurve3,
  DoubleSide,
  EdgesGeometry,
  ExtrudeGeometry,
  Group,
  MathUtils,
  Mesh,
  Shape,
  Vector3,
} from 'three'
import type { TwinProps as BaseProps } from './twin'
import { segment, type Journey, type Sheet } from './journey'
import Paper, { Filaments } from './Paper'

type TwinProps = BaseProps & { journey: Journey; sheets: Sheet[] }
import { createPlateTexture } from './textures'

type Point = [number, number, number]

// Keep Facture (index 1) centered at top ~29% of canvas for direct click accuracy.
const centers: Point[] = [
  [-4.4, -0.05, 0],
  [0, 1.32, 0.45],
  [4.4, -0.05, 0],
]
const rows = [0.24, -0.35, -0.95]
const orange = '#ff9e44'
const ice = '#5bb8ff'
const colorIce = new Color(ice)
const colorOrange = new Color(orange)
const colorLightBlue = new Color('#1b5e9f')

const BeamPulseMaterial = shaderMaterial(
  {
    uTime: 0,
    uColor: new Color(ice),
    uSpeed: 0.48,
    uPhase: 0,
    uOpacity: 0.92,
  },
  `varying vec2 vUv;
   varying vec3 vNormal;
   varying vec3 vViewDir;
   void main() {
     vUv = uv;
     vec4 mvPos = modelViewMatrix * vec4(position, 1.0);
     vNormal = normalize(normalMatrix * normal);
     vViewDir = normalize(-mvPos.xyz);
     gl_Position = projectionMatrix * mvPos;
   }`,
  `uniform float uTime;
   uniform vec3 uColor;
   uniform float uSpeed;
   uniform float uPhase;
   uniform float uOpacity;
   varying vec2 vUv;
   varying vec3 vNormal;
   varying vec3 vViewDir;
   void main() {
     float edge = pow(1.0 - abs(dot(vNormal, vViewDir)), 1.6);
     float base = 0.28 + 0.22 * edge;
     float p1 = fract(vUv.x - uTime * uSpeed + uPhase);
     float pulse1 = smoothstep(0.18, 0.0, abs(p1 - 0.5)) * 1.15;
     float p2 = fract(vUv.x - uTime * uSpeed + uPhase + 0.5);
     float pulse2 = smoothstep(0.12, 0.0, abs(p2 - 0.5)) * 0.72;
     vec3 col = mix(uColor, vec3(1.0), clamp(pulse1 * 0.72, 0.0, 0.85));
     float alpha = clamp((base + pulse1 + pulse2) * uOpacity, 0.0, 1.0);
     gl_FragColor = vec4(col, alpha);
     #include <tonemapping_fragment>
     #include <colorspace_fragment>
   }`,
)

const RadarFloorMaterial = shaderMaterial(
  {
    uTime: 0,
    uColor: new Color('#5bb8ff'),
    uOpacity: 0.34,
  },
  `varying vec2 vUv;
   void main() {
     vUv = uv;
     gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
   }`,
  `uniform float uTime;
   uniform vec3 uColor;
   uniform float uOpacity;
   varying vec2 vUv;
   void main() {
     vec2 p = (vUv - 0.5) * 2.0;
     float dist = length(p);
     float fade = smoothstep(1.0, 0.16, dist);
     vec2 g = abs(fract(p * 6.5 - 0.5) - 0.5);
     float lineX = smoothstep(0.032, 0.008, g.x);
     float lineY = smoothstep(0.032, 0.008, g.y);
     float grid = max(lineX, lineY);
     float ringWave = smoothstep(0.08, 0.0, abs(dist - fract(uTime * 0.16) * 0.95));
     float ringStatic = smoothstep(0.015, 0.0, abs(dist - 0.34)) * 0.6
       + smoothstep(0.015, 0.0, abs(dist - 0.68)) * 0.45;
     float alpha = (grid * 0.24 + ringWave * 0.58 + ringStatic * 0.45) * fade * uOpacity;
     gl_FragColor = vec4(uColor, alpha);
     #include <tonemapping_fragment>
     #include <colorspace_fragment>
   }`,
)

const SealHaloMaterial = shaderMaterial(
  {
    uTime: 0,
    uColor: new Color('#5bb8ff'),
    uOpacity: 0.55,
  },
  `varying vec2 vUv;
   void main() {
     vUv = uv;
     gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
   }`,
  `uniform float uTime;
   uniform vec3 uColor;
   uniform float uOpacity;
   varying vec2 vUv;
   void main() {
     float d = length(vUv - 0.5) * 2.0;
     float pulse = 0.88 + 0.12 * sin(uTime * 2.2);
     float glow = pow(clamp(1.0 - d, 0.0, 1.0), 2.4) * pulse;
     float ring = smoothstep(0.06, 0.0, abs(d - 0.72)) * 0.55;
     gl_FragColor = vec4(uColor, (glow + ring) * uOpacity);
     #include <tonemapping_fragment>
     #include <colorspace_fragment>
   }`,
)

const BeamPulse = extend(BeamPulseMaterial)
const RadarFloor = extend(RadarFloorMaterial)
const SealHalo = extend(SealHaloMaterial)

function makeRoundedShape(w: number, h: number, r: number) {
  const s = new Shape()
  const x = -w / 2
  const y = -h / 2
  s.moveTo(x + r, y)
  s.lineTo(x + w - r, y)
  s.quadraticCurveTo(x + w, y, x + w, y + r)
  s.lineTo(x + w, y + h - r)
  s.quadraticCurveTo(x + w, y + h, x + w - r, y + h)
  s.lineTo(x + r, y + h)
  s.quadraticCurveTo(x, y + h, x, y + h - r)
  s.lineTo(x, y + r)
  s.quadraticCurveTo(x, y, x + r, y)
  return s
}

function Label({
  position,
  children,
  tone = '',
}: {
  position: Point
  children: string
  tone?: string
}) {
  const parent = useThree((state) => state.gl.domElement.parentElement!)
  return (
    <Html portal={{ current: parent }} center position={position} style={{ pointerEvents: 'none' }}>
      <span className={'plate-label ' + tone}>{children}</span>
    </Html>
  )
}

function Block({ at, size, color }: { at: Point; size: Point; color: string }) {
  return (
    <mesh position={at}>
      <boxGeometry args={size} />
      <meshBasicMaterial color={color} />
    </mesh>
  )
}

function AmbientParticles({ activeRef, timeRef }: { activeRef: React.RefObject<boolean>; timeRef: React.RefObject<number> }) {
  const ref = useRef<Group>(null)
  const geometry = useMemo(() => {
    const count = 190
    const pos = new Float32Array(count * 3)
    for (let i = 0; i < count; i++) {
      // Deterministic golden-angle distribution (zero Math.random churn)
      const t = i / count
      const angle = i * 2.399963
      const radius = 2.6 + (t * 4.9)
      pos[i * 3] = Math.cos(angle) * radius * 1.15
      pos[i * 3 + 1] = ((i % 9) - 4) * 0.72 + Math.sin(angle * 2) * 0.3
      pos[i * 3 + 2] = -2.4 + (i % 5) * 0.65
    }
    const g = new BufferGeometry()
    g.setAttribute('position', new BufferAttribute(pos, 3))
    return g
  }, [])

  useEffect(() => () => geometry.dispose(), [geometry])

  useFrame(() => {
    if (!activeRef.current || !ref.current) return
    ref.current.rotation.z = timeRef.current * 0.045
    ref.current.position.y = Math.sin(timeRef.current * 0.7) * 0.08
  })

  return (
    <group ref={ref}>
      <points geometry={geometry}>
        <pointsMaterial
          color="#7cc8ff"
          size={0.045}
          transparent
          opacity={0.48}
          sizeAttenuation
          depthWrite={false}
        />
      </points>
    </group>
  )
}

function Page({
  journey, sheet, activeRef,
  index,
  model,
  inspect,
  sharedGeo,
  theme,
  onHoverChange,
  timeRef,
}: Pick<TwinProps, 'model' | 'inspect'> & {
  activeRef: React.RefObject<boolean>
  journey: Journey
  sheet: Sheet
  index: number
  sharedGeo: { frame: ExtrudeGeometry; edge: EdgesGeometry; sheet: ExtrudeGeometry }
  theme: 'dark' | 'light'
  onHoverChange: (hovered: boolean) => void
  timeRef: React.RefObject<number>
}) {
  const page = model.pages[index]
  const [hover, setHover] = useState(false)
  const groupRef = useRef<Group>(null)
  const digital = useRef<Group>(null)
  const paper = useRef<Group>(null)
  const alert = useRef<Group>(null)
  const side = index - 1
  const basePos = centers[index]
  const baseRotY = -side * 0.34
  const baseRotZ = -side * 0.075
  const texture = useMemo(
    () =>
      createPlateTexture({
        label: page.label,
        id: page.id ?? '',
        findingIndex: index,
        findingLabel: model.findings[index].label,
        findingValue: model.findings[index].value,
        findingDetail: model.findings[index].detail,
        theme,
      }),
    [page.label, page.id, index, model.findings, theme],
  )

  useEffect(() => () => texture.dispose(), [texture])

  useFrame(({ size }) => {
    const group = groupRef.current!
    const p = journey.progress
    const spread = segment(p, .035, .255)
    const flight = segment(p, .35, .61)
    const end = p >= .665
    const lift = activeRef.current && hover && (p < .29 || end) ? .08 : 0
    const drift = Math.sin(timeRef.current * 1.15 + index * 1.7) * .045
    digital.current!.scale.setScalar(end ? segment(p, .665, .78) : 0)
    alert.current!.scale.setScalar(segment(p, .79 + index * .065, .85 + index * .065))
    paper.current!.scale.setScalar(p < .635 ? 1 : 0)
    if (end) {
      group.position.set(basePos[0], basePos[1] + drift + lift, basePos[2] + lift * 2)
      group.rotation.set(-.13, baseRotY, baseRotZ)
    } else {
      const pile = 1 - spread
      const scale = Math.min(1, size.width / size.height / 1.44)
      group.scale.setScalar(1 - (1 - scale) * pile)
      group.position.set(
        // Garder l’angle supérieur gauche de la facture devant la commande.
        side ? side * (.61 * pile + 4.96 * spread + flight * 2) : -.29 * pile,
        (.34 + side * .12 + drift) * pile + lift * (1 - flight),
        side ? -1.18 * pile + flight * 4 : 0,
      )
      group.rotation.set(-.32 * pile, -.22 * pile - side * flight, (side ? side * .32 : -.16) * pile)
    }
    if (end) group.scale.setScalar(1)
  })

  return (
    <group
      ref={groupRef}
      position={basePos}
      rotation={[-0.2, baseRotY, baseRotZ]}
      onPointerOver={(e) => {
        e.stopPropagation()
        setHover(true)
        onHoverChange(true)
        document.body.style.cursor = 'pointer'
      }}
      onPointerOut={() => {
        setHover(false)
        onHoverChange(false)
        document.body.style.cursor = ''
      }}
      onClick={(e) => {
        e.stopPropagation()
        inspect(page.url)
      }}
    >
      <group ref={paper}>
        <Paper sheet={sheet} journey={journey} center={!side} />
      </group>
      <group ref={digital}>
        {/* Translucent beveled back carrier plate */}
        <mesh geometry={sharedGeo.frame} position={[0, 0, -0.24]}>
          <meshPhysicalMaterial
            color={hover ? '#7fd0ff' : theme === 'dark' ? '#1c4d7e' : '#3a79b8'}
            roughness={0.28}
            metalness={0.18}
            transparent
            opacity={hover ? 0.92 : 0.78}
          />
        </mesh>
        {/* Crisp wireframe optical contour */}
        <lineSegments geometry={sharedGeo.edge} position={[0, 0, -0.24]}>
          <lineBasicMaterial
            color={hover ? '#d6f2ff' : theme === 'dark' ? '#6cc4ff' : '#1b5e9f'}
            transparent
            opacity={hover ? 0.9 : 0.48}
          />
        </lineSegments>

        {/* Main extruded document sheet */}
        <mesh geometry={sharedGeo.sheet} position={[0, 0, -0.05]}>
          <meshStandardMaterial
            color={hover ? '#ffffff' : '#e6effa'}
            roughness={0.62}
            metalness={0.04}
          />
        </mesh>

        {/* High-res local CanvasTexture front graphic (in front of sheet bevel cap at z=0.075) */}
        <mesh position={[0, 0, 0.082]}>
          <planeGeometry args={[3.04, 3.98]} />
          <meshBasicMaterial map={texture} toneMapped={false} />
        </mesh>

        {/* Floating Labels mapped onto the real texture geometry */}
        <Label position={[0, 1.5, 0.16]}>{page.label}</Label>
        <Label position={[0, 0.96, 0.16]} tone="ref-label">
          {page.id ?? ''}
        </Label>

        {/* Protruding anomaly data-chip for this plate's finding */}
        {rows.map((y, i) =>
          index === i ? (
            <group
              ref={alert}
              key={i}
              position={[0, y, 0.14]}
              onClick={(e) => {
                e.stopPropagation()
                inspect(page.url)
              }}
            >
              <mesh position={[0, 0, 0.01]}>
                <boxGeometry args={[2.86, 0.56, 0.05]} />
                <meshStandardMaterial
                  color={hover ? '#ffe5c4' : '#ffecd2'}
                  emissive={orange}
                  emissiveIntensity={hover ? 0.28 : 0.12}
                  roughness={0.4}
                />
              </mesh>
              <mesh position={[0, 0, 0.04]}>
                <planeGeometry args={[2.98, 0.66]} />
                <meshBasicMaterial color={orange} transparent opacity={hover ? 0.28 : 0.16} depthWrite={false} />
              </mesh>
              <Block at={[-1.36, 0, 0.05]} size={[0.09, 0.52, 0.04]} color={orange} />
              <Label position={[0, 0, 0.08]} tone={`delta-label delta-${i}`}>
                {model.findings[i].label + ' ' + model.findings[i].value}
              </Label>
            </group>
          ) : null,
        )}
      </group>
    </group>
  )
}

function Beam({
  from,
  to,
  arc = 0,
  color,
  phase = 0,
  open,
  activeRef,
  timeRef,
}: {
  from: Point
  to: Point
  arc?: number
  color: string
  phase?: number
  open: () => void
  activeRef: React.RefObject<boolean>
  timeRef: React.RefObject<number>
}) {
  const matRef = useRef<InstanceType<typeof BeamPulseMaterial>>(null)
  const dot = useRef<Mesh>(null)
  const curve = useMemo(() => {
    const start = new Vector3(...from)
    const end = new Vector3(...to)
    return new CubicBezierCurve3(
      start,
      start.clone().add(new Vector3((to[0] - from[0]) * 0.46, arc, 0.4)),
      end.clone().add(new Vector3((from[0] - to[0]) * 0.46, arc, 0.4)),
      end,
    )
  }, [from, to, arc])

  useFrame(() => {
    if (!activeRef.current) return
    const t = timeRef.current
    if (matRef.current) matRef.current.uTime = t
    if (dot.current) curve.getPoint((t * 0.42 + phase) % 1, dot.current.position)
  })

  return (
    <group
      onClick={(e) => {
        e.stopPropagation()
        open()
      }}
    >
      <mesh>
        <tubeGeometry args={[curve, 36, 0.068, 8, false]} />
        <BeamPulse
          ref={matRef}
          key={BeamPulseMaterial.key}
          uColor={color === orange ? colorOrange : colorIce}
          uPhase={phase}
          uOpacity={0.86}
          transparent
          depthWrite={false}
          blending={AdditiveBlending}
        />
      </mesh>
      <mesh>
        <tubeGeometry args={[curve, 36, 0.02, 6, false]} />
        <meshBasicMaterial color={color} transparent opacity={0.9} />
      </mesh>
      <mesh ref={dot} position={from}>
        <sphereGeometry args={[0.075, 10, 8]} />
        <meshBasicMaterial color="#ffffff" toneMapped={false} />
      </mesh>
    </group>
  )
}

function ContractSeal({
  contract,
  onInspect,
  activeRef,
  timeRef,
}: {
  contract: string
  onInspect: () => void
  activeRef: React.RefObject<boolean>
  timeRef: React.RefObject<number>
}) {
  const ring1 = useRef<Mesh>(null)
  const ring2 = useRef<Mesh>(null)
  const haloRef = useRef<InstanceType<typeof SealHaloMaterial>>(null)
  const [hover, setHover] = useState(false)

  useFrame(() => {
    const t = timeRef.current
    if (haloRef.current) haloRef.current.uTime = t
    if (!activeRef.current) return
    if (ring1.current) {
      ring1.current.rotation.z = t * 0.42
      ring1.current.rotation.x = Math.sin(t * 0.5) * 0.35 + 0.35
    }
    if (ring2.current) {
      ring2.current.rotation.z = -t * 0.34
      ring2.current.rotation.y = Math.cos(t * 0.45) * 0.42 + 0.42
    }
  })

  return (
    <group
      position={[0, -2.65, 0.92]}
      onPointerOver={(e) => {
        e.stopPropagation()
        setHover(true)
        document.body.style.cursor = 'pointer'
      }}
      onPointerOut={() => {
        setHover(false)
        document.body.style.cursor = ''
      }}
      onClick={(e) => {
        e.stopPropagation()
        onInspect()
      }}
    >
      {/* Additive shader halo behind seal */}
      <mesh raycast={() => null} position={[0, 0, -0.18]}>
        <planeGeometry args={[3.4, 3.4]} />
        <SealHalo
          ref={haloRef}
          key={SealHaloMaterial.key}
          uColor={hover ? colorOrange : colorIce}
          uOpacity={hover ? 0.68 : 0.45}
          transparent
          depthWrite={false}
          blending={AdditiveBlending}
        />
      </mesh>
      {/* Octagonal anodized metallic core */}
      <mesh rotation={[Math.PI / 2, Math.PI / 8, 0]}>
        <cylinderGeometry args={[0.88, 0.94, 0.28, 8]} />
        <meshStandardMaterial
          color={hover ? '#1e639e' : '#10385e'}
          metalness={0.55}
          roughness={0.3}
          flatShading
        />
      </mesh>
      {/* Front bevel ring */}
      <mesh position={[0, 0, 0.15]}>
        <torusGeometry args={[0.69, 0.045, 8, 32]} />
        <meshBasicMaterial color={hover ? orange : ice} />
      </mesh>
      {/* Counter-rotating gyroscopic optical rings */}
      <mesh ref={ring1} position={[0, 0, 0.05]}>
        <torusGeometry args={[1.08, 0.018, 6, 48]} />
        <meshBasicMaterial color={ice} transparent opacity={0.58} />
      </mesh>
      <mesh ref={ring2} position={[0, 0, 0.05]}>
        <torusGeometry args={[1.22, 0.014, 6, 48]} />
        <meshBasicMaterial color={orange} transparent opacity={0.42} />
      </mesh>
      {/* Checkmark emblem */}
      <group rotation={[0, 0, -0.76]}>
        <Block at={[-0.13, -0.16, 0.17]} size={[0.42, 0.12, 0.06]} color="#ffffff" />
        <Block at={[0.14, 0.13, 0.17]} size={[0.12, 0.7, 0.06]} color="#ffffff" />
      </group>
      <Label position={[0, -1.35, 0]} tone="seal-label">
        {'Contrat ' + contract}
      </Label>
    </group>
  )
}

function Assembly({ journey, sheets, model, active, inspect, failed }: TwinProps) {
  const scene = useRef<Group>(null)
  const beams = useRef<Group>(null)
  const seal = useRef<Group>(null)
  const floorRef = useRef<InstanceType<typeof RadarFloorMaterial>>(null)
  const { camera, size, gl, invalidate, pointer } = useThree()
  const hoveredRef = useRef(false)
  const activeRef = useRef(active)
  const timeRef = useRef(0)
  const [theme, setTheme] = useState<'dark' | 'light'>(() =>
    document.documentElement.dataset.theme === 'light' ? 'light' : 'dark',
  )

  activeRef.current = active

  useEffect(() => {
    const syncTheme = () =>
      setTheme(document.documentElement.dataset.theme === 'light' ? 'light' : 'dark')
    const observer = new MutationObserver(syncTheme)
    observer.observe(document.documentElement, {
      attributes: true,
      attributeFilter: ['data-theme'],
    })
    return () => {
      observer.disconnect()
      document.body.style.cursor = ''
    }
  }, [])

  const sharedGeo = useMemo(() => {
    const frameShape = makeRoundedShape(3.22, 4.18, 0.14)
    const frame = new ExtrudeGeometry(frameShape, {
      depth: 0.16,
      bevelEnabled: true,
      bevelThickness: 0.04,
      bevelSize: 0.03,
      bevelSegments: 2,
    })
    const edge = new EdgesGeometry(frame, 24)
    const sheetShape = makeRoundedShape(3.12, 4.08, 0.09)
    const sheet = new ExtrudeGeometry(sheetShape, {
      depth: 0.11,
      bevelEnabled: true,
      bevelThickness: 0.015,
      bevelSize: 0.01,
      bevelSegments: 1,
    })
    return { frame, edge, sheet }
  }, [])

  useEffect(
    () => () => {
      sharedGeo.frame.dispose()
      sharedGeo.edge.dispose()
      sharedGeo.sheet.dispose()
    },
    [sharedGeo],
  )

  useLayoutEffect(() => {
    journey.redraw = invalidate
    invalidate()
    return () => { delete journey.redraw }
  }, [size, journey, invalidate])

  useEffect(() => {
    const canvas = gl.domElement
    canvas.addEventListener('webglcontextlost', failed)
    return () => canvas.removeEventListener('webglcontextlost', failed)
  }, [gl, failed])

  // Drive on-demand loop at ~30fps while active; stops instantly when paused or offscreen.
  useEffect(() => {
    if (!active) return
    const timer = window.setInterval(invalidate, 1000 / 30)
    return () => window.clearInterval(timer)
  }, [active, invalidate])

  useFrame((_, delta) => {
    const p = journey.progress
    const aspect = size.width / size.height
    const spread = segment(p, .035, .255)
    const zoom = segment(p, .29, .46)
    const dive = segment(p, .51, .665)
    const retreat = segment(p, .665, .81)
    const box = sheets[1].box
    const targetY = box ? (.5 - box.y - box.h / 2) * 4.6 / sheets[1].aspect : 0
    // Hauteur visible dans le plan de la facture pour un champ vertical de 40°.
    const initial = 7.25
    const fan = Math.max(7.5, 16.2 / aspect)
    const close = 3.68 / aspect
    const final = journey.compact ? Math.max(9.6, 13.5 / aspect) : Math.max(11.9, 14.4 / aspect)
    const height = MathUtils.lerp(MathUtils.lerp(initial, fan, spread), close, zoom)
    camera.position.set(
      -.187 * initial * aspect * (1 - spread) - .88 * zoom * (1 - dive),
      targetY * zoom * (1 - retreat) - .28 * retreat,
      (height * (1 - dive) - .45 * dive + (final + .45) * retreat) / .72794,
    )
    camera.updateMatrixWorld()
    beams.current!.scale.setScalar(segment(p, .78, .94))
    const startSeal = .42 * Math.min(1, aspect / 1.45) * (1 - segment(p, .025, .15))
    const endSeal = segment(p, .92, 1)
    seal.current!.scale.setScalar(startSeal + endSeal)
    seal.current!.position.set(2.72 * startSeal, -1.07 * startSeal, 2.48 * startSeal)
    if (!scene.current) return
    if (!activeRef.current) {
      if (p > .25 && p < .78) {
        scene.current.rotation.set(0, 0, 0)
        scene.current.position.y = 0
      }
      return
    }
    const dt = Math.min(delta, 0.05)
    timeRef.current += dt
    const t = timeRef.current

    if (floorRef.current) floorRef.current.uTime = t
    scene.current.position.y = Math.sin(t * 1.35) * 0.045 * (1 - spread + retreat)

    // Subtle resting parallax only when not hovering a clickable document.
    const tx = hoveredRef.current ? 0 : pointer.y * 0.025 * (1 - spread + retreat)
    const ty = hoveredRef.current ? 0 : pointer.x * 0.035 * (1 - spread + retreat)
    scene.current.rotation.x = MathUtils.damp(scene.current.rotation.x, tx, 4, dt)
    scene.current.rotation.y = MathUtils.damp(scene.current.rotation.y, ty, 4, dt)
  })

  const open = (i: number) => () => inspect(model.findings[i].url)

  return (
    <>
      <hemisphereLight intensity={theme === 'dark' ? 1.55 : 1.75} color="#eaf4ff" groundColor="#476692" />
      <directionalLight position={[-4, 6, 8]} intensity={1.75} color="#ffffff" />
      <directionalLight position={[6, 1, 4]} intensity={0.85} color="#8ed4ff" />
      <directionalLight position={[0, -5, 3]} intensity={0.4} color="#ffbe80" />

      {/* Optical calibration radar floor */}
      <mesh position={[0, -3.55, -2.1]} rotation={[-1.12, 0, 0]}>
        <planeGeometry args={[15, 11]} />
        <RadarFloor
          ref={floorRef}
          key={RadarFloorMaterial.key + '-' + theme}
          uColor={theme === 'dark' ? colorIce : colorLightBlue}
          uOpacity={theme === 'dark' ? 0.42 : 0.24}
          transparent
          depthWrite={false}
          side={DoubleSide}
          blending={theme === 'dark' ? AdditiveBlending : undefined}
        />
      </mesh>

      <AmbientParticles activeRef={activeRef} timeRef={timeRef} />

      <group ref={scene}>
        <Filaments journey={journey} clock={timeRef} />
        {centers.map((_, index) => (
          <Page
            key={index}
            index={index}
            activeRef={activeRef}
            sheet={sheets[index]}
            journey={journey}
            model={model}
            inspect={inspect}
            sharedGeo={sharedGeo}
            theme={theme}
            onHoverChange={(h) => {
              hoveredRef.current = h
              invalidate()
            }}
            timeRef={timeRef}
          />
        ))}
        <group ref={beams}>
          <Beam from={[-3.05, 0.35, 0.72]} to={[-1.4, 1.62, 0.72]} color={orange} phase={0.0} open={open(0)} activeRef={activeRef} timeRef={timeRef} />
          <Beam from={[-3.05, -0.25, 0.74]} to={[-1.4, 0.98, 0.74]} color={ice} phase={0.33} open={open(1)} activeRef={activeRef} timeRef={timeRef} />
          <Beam from={[1.4, 0.98, 0.76]} to={[3.05, -0.26, 0.76]} color={orange} phase={0.62} open={open(1)} activeRef={activeRef} timeRef={timeRef} />
          <Beam from={[-3.05, -0.9, 0.74]} to={[3.05, -0.9, 0.74]} arc={-1.55} color={orange} phase={0.18} open={open(2)} activeRef={activeRef} timeRef={timeRef} />
          <Beam from={[-4.4, -2.02, -0.05]} to={[-0.84, -2.65, 0.15]} arc={-0.65} color={ice} phase={0.48} open={open(0)} activeRef={activeRef} timeRef={timeRef} />
          <Beam from={[4.4, -2.02, -0.05]} to={[0.84, -2.65, 0.15]} arc={-0.65} color={ice} phase={0.79} open={open(2)} activeRef={activeRef} timeRef={timeRef} />
        </group>
        <group ref={seal}>
          <ContractSeal contract={model.contract ?? ''} onInspect={() => inspect('contract')} activeRef={activeRef} timeRef={timeRef} />
        </group>
      </group>
    </>
  )
}

export default function Scene(props: TwinProps) {
  return (
    <Canvas
      camera={{ fov: 40, position: [0, 0, 15], near: 0.1, far: 40 }}
      dpr={[1, 1.5]}
      gl={{ antialias: true, alpha: true, powerPreference: 'low-power' }}
      frameloop="demand"
    >
      <Assembly {...props} />
    </Canvas>
  )
}
