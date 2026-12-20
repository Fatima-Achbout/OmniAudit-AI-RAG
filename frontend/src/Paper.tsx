import { useMemo, useRef } from 'react'
import { useFrame, useLoader } from '@react-three/fiber'
import { AdditiveBlending, ShaderMaterial, SRGBColorSpace, TextureLoader, Vector4 } from 'three'
import { crop, segment, type Journey, type Sheet } from './journey'

// Le même repère UV sert au papier, au balayage et à la preuve.
const vertexShader = `
  varying vec2 page;
  uniform float bend;
  void main() {
    page = vec2(uv.x, 1. - uv.y);
    vec3 pos = position;
    pos.z += bend * (.18 * sin(uv.x * 4.4 + uv.y) + .28 * pow(uv.y, 5.));
    gl_Position = projectionMatrix * modelViewMatrix * vec4(pos, 1.);
  }`

const fragmentShader = `
  varying vec2 page;
  uniform sampler2D paper;
  uniform vec4 box;
  uniform float crop, scan, dissolve, bend, light;
  void main() {
    vec2 cell = floor(page * vec2(274., 590.));
    float noise = fract(sin(dot(cell, vec2(23.1, 47.7))) * 4563.);
    float front = page.y * .52 + noise * .48 - dissolve;
    if (front < 0.) discard;
    vec3 ink = texture2D(paper, vec2(page.x, 1. - page.y * crop)).rgb;
    float fold = sin(page.x * 4.4 + page.y);
    vec3 color = ink * mix(vec3(.94,.97,1.), vec3(.52,.69,.9), bend * (.5 - .5 * fold));
    vec2 d = abs(page - box.xy - box.zw * .5) - box.zw * .5;
    float edge = max(d.x,d.y);
    if (box.z > 0. && edge < .002) {
      color = mix(color, vec3(1., .32, .035), edge > -.001 ? .95 : .33);
    }
    float line = abs(page.y - scan);
    color += vec3(.04,.49,1.) * (exp(-line * 64.) + 1.8 * exp(-line * 560.));
    if (dissolve > 0.) color = mix(vec3(.014,.35,.92), color, smoothstep(.05,.29,front));
    gl_FragColor = vec4(color * light, 1.);
    #include <colorspace_fragment>
  }`

export default function Paper({ sheet, journey, center }: {
  sheet: Sheet; journey: Journey; center: boolean
}) {
  const texture = useLoader(TextureLoader, sheet.src)
  texture.colorSpace = SRGBColorSpace
  const material = useRef<ShaderMaterial>(null)
  const uniforms = useMemo(() => {
    const b = sheet.box
    return {
      paper: { value: texture }, crop: { value: crop },
      box: { value: b ? new Vector4(b.x, b.y, b.w, b.h) : new Vector4(0, 0, 0, 0) },
      bend: { value: 1 }, scan: { value: -.1 }, dissolve: { value: 0 }, light: { value: 1 },
    }
  }, [sheet, texture])
  useFrame(() => {
    const p = journey.progress
    if (!material.current || p >= .64) return
    const u = material.current.uniforms
    u.bend.value = 1 - segment(p, 0, .26)
    u.light.value = center ? 1 : 1 - .56 * u.bend.value
    u.scan.value = .715 + .48 * segment(p, .18, .45)
    u.dissolve.value = segment(p, .5, .618)
  })
  return (
    <mesh>
      <planeGeometry args={[4.6, 4.6 / sheet.aspect, 36, 20]} />
      <shaderMaterial ref={material} uniforms={uniforms} vertexShader={vertexShader} fragmentShader={fragmentShader} />
    </mesh>
  )
}

// Un seul nuage pour les filaments du scanner et la traversée des données.
export function Filaments({ journey, clock }: { journey: Journey; clock: React.RefObject<number> }) {
  const material = useRef<ShaderMaterial>(null)
  const seeds = useMemo(() => {
    const values = new Float32Array(2400 * 3)
    for (let i = 0; i < 2400; i++) {
      values[3 * i] = (i % 200) / 200
      values[3 * i + 1] = Math.floor(i / 200) / 12
      values[3 * i + 2] = Math.sin(i * 234.21)
    }
    return values
  }, [])
  const uniforms = useMemo(() => ({ time: { value: 0 }, travel: { value: 0 } }), [])
  useFrame(() => {
    const u = material.current!.uniforms
    u.time.value = clock.current
    u.travel.value = journey.progress
  })
  return (
    <points frustumCulled={false} raycast={() => null}>
      <bufferGeometry>
        <bufferAttribute attach="attributes-position" args={[seeds, 3]} />
      </bufferGeometry>
      <shaderMaterial
        ref={material}
        uniforms={uniforms}
        transparent depthWrite={false} blending={AdditiveBlending}
        vertexShader={`
          uniform float travel, time;
          varying float alpha, warm;
          void main() {
            float t = fract(position.x + time * .035 + travel * .6);
            float strand = position.y;
            float angle = t * 5.6 + strand * .32;
            float r = 3.18 + strand * .58 + position.z * .04;
            vec3 pos = vec3(r * cos(angle), .82 * sin(angle) + strand * .35, r * sin(angle));
            pos.y += .4 * pos.x - .57;
            pos.z -= 1.25;
            alpha = (1. - smoothstep(.025,.19,travel)) * (.48 + .38 * position.z);
            if (travel > .4) {
              float a = 6.283 * strand + .32 * sin(5. * t + travel * 8.);
              float radius = (.23 + t * 1.98) * (1. + position.z * .14);
              pos = vec3(cos(a) * radius, sin(a) * radius, -1.5 - t * 4.);
              alpha = smoothstep(.49,.6,travel) * (1. - smoothstep(.67,.8,travel)) * (.53 + .43 * position.z);
            }
            warm = step(.86,strand);
            gl_Position = projectionMatrix * modelViewMatrix * vec4(pos,1.);
            gl_PointSize = 1.8 + 2. * max(0.,position.z);
          }`}
        fragmentShader={`
          varying float alpha, warm;
          void main() {
            float a = 1. - smoothstep(.05,.5,length(gl_PointCoord - .5));
            gl_FragColor = vec4(mix(vec3(.18,.65,1.),vec3(1.,.52,.17),warm), a * alpha);
            #include <colorspace_fragment>
          }`}
      />
    </points>
  )
}
