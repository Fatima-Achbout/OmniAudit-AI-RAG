// Vérification locale du build dans un profil Chrome isolé.
import { spawn } from 'node:child_process'
import { writeFile } from 'node:fs/promises'
import { resolve } from 'node:path'
import { setTimeout as wait } from 'node:timers/promises'
import { preview } from 'vite'
import assert from 'node:assert/strict'

const server = await preview({preview:{host:'127.0.0.1',port:4173,strictPort:true}})
const origin = 'http://127.0.0.1:4173'
const browser = spawn(process.env.CHROME_PATH || 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  ['--headless=new','--disable-background-networking','--no-first-run','--no-default-browser-check',
   '--user-data-dir='+resolve('.browser-phase1'),'--remote-debugging-pipe','about:blank'],
  {stdio:['ignore','ignore','ignore','pipe','pipe'],windowsHide:true})
let serial=0, buffer='', sessionId
const pending=new Map(), errors=[], external=[], visits=[], checks=[]
let requests=0
function send(method,params={}) {
  const id=++serial
  return new Promise((accept,reject)=>{
    const timeout=setTimeout(()=>reject(Error('Délai dépassé '+method)),12000)
    pending.set(id,msg=>{
      clearTimeout(timeout)
      if(msg.error) reject(Error(msg.error.message))
      else accept(msg.result)
    })
    browser.stdio[3].write(JSON.stringify({id,method,params,sessionId})+'\0')
  })
}
browser.stdio[4].setEncoding('utf8').on('data',chunk=>{
  buffer+=chunk
  while(buffer.includes('\0')){
    const end=buffer.indexOf('\0')
    const m=JSON.parse(buffer.slice(0,end))
    buffer=buffer.slice(end+1)
    if(m.id){pending.get(m.id)?.(m);pending.delete(m.id);continue}
    const p=m.params
    if(m.method==='Network.requestWillBeSent'||m.method==='Network.webSocketCreated'){
      const url=new URL(p.request?.url??p.url)
      requests++
      if(!['data:','blob:'].includes(url.protocol)&&url.origin!==origin)external.push(url.origin)
    }
    if(m.method==='Runtime.exceptionThrown')errors.push(p.exceptionDetails.exception?.description??p.exceptionDetails.text)
    if(m.method==='Runtime.consoleAPICalled'&&['error','warning'].includes(p.type))errors.push(p.args.map(x=>x.value).join(' '))
    if(m.method==='Log.entryAdded'&&p.entry.level==='error')errors.push(p.entry.text)
    if(m.method==='Network.responseReceived'&&p.response.status>=400)errors.push(p.response.status)
  }
})
async function evaluate(expression){
  const r=await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true})
  if(r.exceptionDetails)throw Error(r.exceptionDetails.exception.description)
  return r.result.value
}
async function size(width,height){
  await send('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false})
}
async function capture(name){
  if(!name.startsWith('p2-')){await wait(650);return}
  await evaluate('document.fonts.ready.then(()=>true)')
  await wait(650)
  const shot=await send('Page.captureScreenshot',{format:'png'})
  await writeFile('docs/captures/'+name+'.png',Buffer.from(shot.data,'base64'))
}
async function visit(path,role='Analyste',shot){
  await send('Page.addScriptToEvaluateOnNewDocument',{source:`sessionStorage.setItem('role',${JSON.stringify(role)})`})
  await send('Page.navigate',{url:origin+path})
  await wait(240)
  for(let i=0;i<50;i++){
    if(await evaluate('!!document.querySelector("main h1") && document.readyState==="complete"'))break
    await wait(100)
  }
  const state=await evaluate(`[location.pathname,document.querySelector("main h1")?.innerText,document.querySelector('.role select')?.value??sessionStorage.getItem('role'),document.documentElement.scrollWidth<=innerWidth,Array.from(document.images).every(i=>i.naturalWidth>0)]`)
  assert.ok(state[1]&&state[2]===role&&state[3]&&state[4],JSON.stringify({path,state}))
  assert.equal(state[0],path==='/atelier'?base:path)
  visits.push([role,path,state[1]])
  if(shot)await capture(shot)
}
const base='/atelier/PO-2026-0081'
try {
  const {targetId}=await send('Target.createTarget',{url:'about:blank'})
  sessionId=(await send('Target.attachToTarget',{targetId,flatten:true})).sessionId
  for(const name of ['Page','Runtime','Network','Log'])await send(name+'.enable')
  await send('Network.clearBrowserCache')
  await send('Storage.clearDataForOrigin',{origin,storageTypes:'all'})
  await size(1440,960)
  await visit('/')
  for(let n=0;n<60 && !await evaluate('document.querySelectorAll(".plate-label").length>=10');n++)await wait(120)
  await capture('p2-accueil')
  assert.ok(await evaluate('!!document.querySelector("canvas")&&document.querySelectorAll(".plate-label").length>=10'),'Scène 3D indisponible')
  await evaluate('if(document.querySelector(".twin .line button").innerText==="Pause")document.querySelector(".twin .line button").click()')
  await wait(250)
  const frames=()=>evaluate('document.querySelector(".plate-label").getBoundingClientRect().y')
  const frozen=await frames()
  await wait(250)
  assert.equal(await frames(),frozen)
  checks.push('Scène WebGL et pause')
  await evaluate('document.querySelector(".twin .line button").click()')
  await wait(350)
  assert.notEqual(await frames(),frozen)
  await evaluate('document.querySelector(".stage").style.transform="translateY(150vh)"')
  await wait(400)
  const outside=await frames()
  await wait(450)
  assert.equal(await frames(),outside)
  await evaluate('document.querySelector(".stage").style.transform=""')
  await wait(350)
  checks.push('Reprise puis arrêt hors écran')
  const point=await evaluate('(()=>{const r=document.querySelector("canvas").getBoundingClientRect();return {x:r.x+r.width/2,y:r.y+r.height*.29}})()')
  for(const type of ['mouseMoved','mousePressed','mouseReleased'])
    await send('Input.dispatchMouseEvent',{type,...point,button:'left',clickCount:1})
  await wait(450)
  assert.equal(await evaluate('location.pathname'),base+'/preuve/1')
  checks.push('Clic sur la facture 3D')
  await visit('/digitalisation','Analyste','p2-avant')
  await evaluate('document.querySelectorAll(".chapter")[2].scrollIntoView()')
  await capture('p2-apres')
  assert.ok(await evaluate('document.querySelector(".progression").style.transform.length>0'))
  checks.push('Progression ScrollTrigger')
  await visit('/ensemble','Analyste','01-vue-ensemble')
  const resources=await evaluate('performance.getEntriesByType("resource").map(e=>new URL(e.name).pathname)')
  assert.ok(resources.some(path=>path.includes('/Charts-')))
  assert.ok(!resources.some(path=>path.includes('/Scene-')||path.includes('/Story-')))
  checks.push('Graphiques sans les modules de la scène et du récit')
  assert.equal(await evaluate('document.querySelectorAll(".charts .panel").length'),3)
  await evaluate('document.querySelector(".months button:last-child").click()')
  await wait(120)
  assert.ok(await evaluate('document.querySelector("main").innerText.includes("Variation des écarts")'))
  checks.push('Sélection du mois et comparaison')
  await evaluate(`let o=document.querySelectorAll('.filters select')[3];o.value='demo';o.dispatchEvent(new Event('change',{bubbles:true}))`)
  await wait(150)
  assert.equal(await evaluate('document.querySelectorAll("tbody tr").length'),1)
  checks.push('Filtre Démo seule')
  await visit('/dossiers')
  await visit('/atelier','Analyste','02-rapprochement')
  await visit('/contrats')
  await visit(base)
  await visit(base+'/preuve')
  for(const i of [0,1,2]){
    await visit(base+'/preuve/'+i,'Analyste','03-preuve-'+i)
    for(let j=0;j<(i===1?3:2);j++){
      await evaluate(`document.querySelectorAll('.proof .choices button')[${j}].click()`)
      await wait(150)
      assert.ok(await evaluate(`(()=>{
        const zone=document.querySelector("mark").getBoundingClientRect()
        const page=document.querySelector(".paper").getBoundingClientRect()
        return document.querySelector('.paper img').naturalWidth>0 && zone.width>0
          && zone.left>=page.left && zone.right<=page.right && zone.top>=page.top && zone.bottom<=page.bottom
      })()`))
      checks.push('Zone visible '+i+' / '+j)
    }
  }
  await visit(base+'/rapport','Analyste','04-rapport')
  await visit(base+'/decision')
  for(let id=80;id>=69;id--)await visit('/atelier/SIM-00'+id)
  for(const path of ['/finance','/approbations','/atelier','/regles'])await visit(path,'Approbateur')
  await visit(base+'/decision','Approbateur')
  assert.ok(await evaluate('!document.querySelector("form").checkValidity()'))
  await evaluate(`document.querySelectorAll('input')[2].click();document.querySelector('textarea').value='Confirmer les quantités facturées auprès du fournisseur.';document.querySelector('form').requestSubmit()`)
  await capture('05-decision')
  await visit('/journal','Approbateur')
  assert.ok(await evaluate('document.body.innerText.includes("Confirmer les quantités")'))
  checks.push('Motif obligatoire et journal après rechargement')
  await visit('/sante','Admin')
  await wait(1700)
  await capture('p2-pipeline')
  assert.equal(await evaluate('document.querySelectorAll(".pipeline li").length'),3)
  for(const path of ['/utilisateurs','/fournisseurs','/securite'])await visit(path,'Admin')
  await size(390,844)
  await send('Emulation.setEmulatedMedia',{features:[{name:'prefers-reduced-motion',value:'reduce'}]})
  await visit('/','Analyste','p2-mobile')
  assert.ok(await evaluate('!!document.querySelector("canvas")&&!document.querySelector(".twin .line button")'))
  await visit('/digitalisation')
  await visit('/sante','Admin')
  await visit('/ensemble','Analyste','06-mobile')
  await evaluate('document.querySelector(".mobile").click()')
  await wait(120)
  assert.ok(await evaluate('document.activeElement.matches("nav a")'))
  await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Escape',code:'Escape'})
  assert.ok(await evaluate('document.activeElement.matches(".mobile")'))
  checks.push('Focus du menu et fermeture au clavier')
  await visit(base+'/preuve/1','Analyste','07-mobile-preuve')
  await send('Page.addScriptToEvaluateOnNewDocument',{source:'HTMLCanvasElement.prototype.getContext=()=>null'})
  await visit('/','Analyste','p2-schema')
  assert.ok(await evaluate('!!document.querySelector(".diagram")&&!document.querySelector("canvas")'))
  await evaluate('document.querySelector(".pieces button").click()')
  await wait(350)
  assert.equal(await evaluate('document.querySelector(".paper img").getAttribute("src")'),'/evidence/purchase_order-1.png')
  checks.push('Mode réduit et accès à la commande sans WebGL')
  assert.deepEqual(errors,[])
  assert.deepEqual(external,[])
  const result={visits,checks,resources,requests,errors,external}
  await writeFile('docs/verification.json',JSON.stringify(result,null,2)+'\n')
  console.log({visites:visits.length,requests,errors,external})
} finally {
  if(errors.length)console.log(errors.slice(0,3))
  browser.kill()
  server.httpServer.close()
}
