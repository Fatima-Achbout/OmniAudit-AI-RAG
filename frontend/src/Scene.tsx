import { useEffect, useLayoutEffect, useMemo, useRef, useState } from 'react'
import { Canvas, useFrame, useThree } from '@react-three/fiber'
import { Html } from '@react-three/drei/web/Html.js'
import { CubicBezierCurve3, Group, Mesh, Vector3 } from 'three'
import type { TwinProps } from './twin'

type Point = [number,number,number]
const centers:Point[]=[[-4.35,0,0],[0,1.25,.4],[4.35,0,0]]
const rows=[.34,-.29,-.92]
const orange='#ff9238'
const ice='#70d7ff'

function Label({position,children,tone=''}:{position:Point,children:string,tone?:string}){
  const parent=useThree(state=>state.gl.domElement.parentElement!)
  return <Html portal={{current:parent}} center position={position} style={{pointerEvents:'none'}}>
    <span className={'plate-label '+tone}>{children}</span>
  </Html>
}

function Block({at,size,color}:{at:Point,size:Point,color:string}){
  return <mesh position={at}><boxGeometry args={size}/><meshBasicMaterial color={color}/></mesh>
}

function Page({index,model,inspect}:Pick<TwinProps,'model'|'inspect'>&{index:number}){
  const page=model.pages[index]
  const [hover,set]=useState(false)
  const side=index-1
  return <group position={centers[index]} rotation={[-.23,-side*.38,-side*.09]}
    onPointerOver={e=>{e.stopPropagation();set(true)}} onPointerOut={()=>set(false)}
    onClick={e=>{e.stopPropagation();inspect(page.url)}}>
    <mesh position={[0,0,-.15]}><boxGeometry args={[3.18,4.14,.30]}/>
      <meshStandardMaterial color={hover?'#90ebff':'#3880b6'} roughness={.45}/></mesh>
    <mesh><boxGeometry args={[3.1,4.06,.12]}/><meshStandardMaterial color={hover?'#ffffff':'#dfebfa'} roughness={.85}/></mesh>
    <Block at={[0,1.65,.08]} size={[3.1,.78,.04]} color={hover?'#286396':'#214975'}/>
    <Label position={[0,1.65,.14]}>{page.label}</Label>
    <Label position={[0,.91,.12]} tone="ref-label">{page.id??''}</Label>
    {rows.map((y,i)=><group key={i} position={[0,y,.1]}
      onClick={e=>{if(index===i){e.stopPropagation();inspect(page.url)}}}>
      <Block at={[0,0,0]} size={[2.72,.47,.025]} color={index===i?'#ffe3bf':'#b9d1e5'}/>
      {index===i ? <>
        <mesh position={[0,0,.02]}><planeGeometry args={[2.88,.60]}/>
          <meshBasicMaterial color={orange} transparent opacity={.24} depthWrite={false}/></mesh>
        <Block at={[-1.32,0,.04]} size={[.09,.47,.03]} color={orange}/>
        <Label position={[0,0,.05]} tone="delta-label">{model.findings[i].label+' '+model.findings[i].value}</Label>
      </>:<>
        <Block at={[-.62,0,.02]} size={[1.14,.094,.02]} color="#6c8eb3"/>
        <Block at={[.84,0,.02]} size={[.6,.094,.02]} color="#577da3"/>
      </>}
    </group>)}
    <Block at={[.71,-1.56,.09]} size={[1.24,.12,.02]} color="#6287a8"/>
    <Block at={[-.86,-1.56,.09]} size={[.82,.12,.02]} color="#95aec5"/>
  </group>
}

function Beam({from,to,arc=0,color,open}:{from:Point,to:Point,arc?:number,color:string,open:()=>void}){
  const dot=useRef<Mesh>(null)
  const curve=useMemo(()=>{
    const start=new Vector3(...from),end=new Vector3(...to)
    return new CubicBezierCurve3(start,start.clone().add(new Vector3((to[0]-from[0])*.48,arc,0)),
      end.clone().add(new Vector3((from[0]-to[0])*.48,arc,0)),end)
  },[from,to,arc])
  useFrame(({clock})=>{
    if(dot.current!.parent?.parent?.userData.active)
      curve.getPoint((clock.elapsedTime*.38+from[1]+3)%1,dot.current!.position)
  })
  return <group onClick={e=>{e.stopPropagation();open()}}>
    <mesh><tubeGeometry args={[curve,32,.085,6,false]}/><meshBasicMaterial color={color} transparent opacity={.18} depthWrite={false}/></mesh>
    <mesh><tubeGeometry args={[curve,32,.024,6,false]}/><meshBasicMaterial color={color}/></mesh>
    <mesh ref={dot} position={from}><sphereGeometry args={[.075,8,6]}/><meshBasicMaterial color="white"/></mesh>
  </group>
}

function Assembly({model,active,inspect,failed}:TwinProps) {
  const scene=useRef<Group>(null)
  const {camera,size,gl,invalidate}=useThree()
  useLayoutEffect(()=>{
    if('zoom' in camera) camera.zoom=Math.min(size.width/13,size.height/9)
    camera.updateProjectionMatrix()
    invalidate()
  },[size,camera,invalidate])
  useEffect(()=>{
    const canvas=gl.domElement
    canvas.addEventListener('webglcontextlost',failed)
    return ()=>canvas.removeEventListener('webglcontextlost',failed)
  },[gl,failed])
  useEffect(()=>{
    if(!active)return
    const timer=setInterval(invalidate,1000/30)
    return ()=>clearInterval(timer)
  },[active,invalidate])
  useFrame(({clock})=>{
    if(active)scene.current!.position.y=Math.sin(clock.elapsedTime*1.4)*.09
  })
  const open=(i:number)=>()=>inspect(model.findings[i].url)
  return <>
    <hemisphereLight intensity={1.45} color="#deefff" groundColor="#7c91be"/>
    <directionalLight position={[-3,6,7]} intensity={1.65}/>
    <directionalLight position={[6,1,3]} intensity={.75} color="#9ddbff"/>
    <group ref={scene} userData={{active}}>
      {centers.map((_,index)=><Page key={index} index={index} model={model} inspect={inspect}/>)}
      <Beam from={[-3,.42,.75]} to={[-1.38,1.58,.75]} color={orange} open={open(0)}/>
      <Beam from={[-3,-.21,.76]} to={[-1.38,.96,.76]} color={ice} open={open(1)}/>
      <Beam from={[1.37,.96,.78]} to={[3,-.22,.78]} color={orange} open={open(1)}/>
      <Beam from={[-3,-.87,.76]} to={[3,-.87,.76]} arc={-1.5} color={orange} open={open(2)}/>
      <Beam from={[-4.35,-2,0]} to={[-.8,-2.7,0]} arc={-.63} color={ice} open={open(0)}/>
      <Beam from={[4.35,-2,0]} to={[.8,-2.7,0]} arc={-.63} color={ice} open={open(2)}/>
      <group position={[0,-2.7,.86]} onClick={e=>{e.stopPropagation();inspect('contract')}}>
        <mesh rotation={[Math.PI/2,0,0]}><cylinderGeometry args={[.91,.96,.25,16]}/><meshStandardMaterial color="#1a5586" flatShading/></mesh>
        <mesh position={[0,0,.14]}><torusGeometry args={[.73,.045,6,24]}/><meshBasicMaterial color={ice}/></mesh>
        <group rotation={[0,0,-.76]}><Block at={[-.13,-.16,.16]} size={[.42,.12,.06]} color="#fff"/>
          <Block at={[.14,.13,.16]} size={[.12,.7,.06]} color="#fff"/></group>
        <Label position={[0,-1.29,0]} tone="seal-label">{'Contrat '+model.contract}</Label>
      </group>
    </group>
  </>
}

export default function Scene(props:TwinProps){
  return <Canvas orthographic camera={{position:[0,0,15],near:.1,far:40}} dpr={[1,1.5]}
    gl={{antialias:true,alpha:true,powerPreference:'low-power'}} frameloop="demand">
    <Assembly {...props}/>
  </Canvas>
}
