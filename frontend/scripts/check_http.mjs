import { spawn } from 'node:child_process'
import { mkdtemp, readFile, writeFile, readdir } from 'node:fs/promises'
import { resolve } from 'node:path'
import { setTimeout as wait } from 'node:timers/promises'
import assert from 'node:assert/strict'
import { createServer } from 'vite'

const password = process.env.PLATFORM_SEED_PASSWORD
if (!password) throw Error('PLATFORM_SEED_PASSWORD absente')
for (const name of Object.keys(process.env)) if (name.startsWith('PLATFORM_')) delete process.env[name]
process.env.VITE_API_MODE = 'http'
const profile = await mkdtemp(resolve('.browser-http-'))
const server = await createServer({ server: { host: '127.0.0.1', port: 5174, strictPort: true } })
await server.listen()
const chrome = spawn(process.env.CHROME_PATH || 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  ['--headless=new','--disable-background-networking','--no-first-run','--no-default-browser-check',
    '--incognito','--user-data-dir=' + profile,'--remote-debugging-pipe','about:blank'],
  { stdio: ['ignore','ignore','ignore','pipe','pipe'], windowsHide: true })
let serial = 0, sessionId, buffer = ''
const pending = new Map()
function send(method, params = {}) {
  const id = ++serial
  return new Promise((accept, reject) => {
    const timeout = setTimeout(() => reject(Error('Délai dépassé pour ' + method)), 15000)
    pending.set(id, m => {
      clearTimeout(timeout)
      if (m.error) reject(Error('Échec de ' + method))
      else accept(m.result)
    })
    chrome.stdio[3].write(JSON.stringify({ id, method, params, sessionId }) + '\0')
  })
}
chrome.stdio[4].setEncoding('utf8').on('data', chunk => {
  buffer += chunk
  while (buffer.includes('\0')) {
    const end = buffer.indexOf('\0')
    const msg = JSON.parse(buffer.slice(0, end))
    buffer = buffer.slice(end + 1)
    pending.get(msg.id)?.(msg)
    pending.delete(msg.id)
  }
})
async function js(expression) {
  const r = await send('Runtime.evaluate', { expression, returnByValue: true })
  if (r.exceptionDetails) throw Error('Interaction impossible')
  return r.result.value
}
const q = selector => 'document.querySelector(' + JSON.stringify(selector) + ')'
async function until(expression) {
  for (let i = 0; i < 900; i++) {
    if (await js('Boolean(' + expression + ')')) return
    if (await js('!!document.querySelector("[role=alert]")')) throw Error('Alerte pendant le contrôle de ' + expression)
    await wait(200)
  }
  throw Error('Délai dépassé pour ' + expression)
}
async function click(selector) {
  await until(q(selector))
  await js(q(selector) + '.click()')
}
async function fill(name, value) {
  const input = q('[name="' + name + '"]')
  await until(input)
  await js(input + '.focus()')
  await send('Input.insertText', { text: value })
}
async function login(role) {
  await fill('email', role + '@omniaudit.local')
  await fill('password', password)
  await click('form button.primary')
  await until(q('.tiles'))
  console.log('Connexion', role)
}
async function shot(name, selector) {
  await until(q(selector))
  assert.equal(await js('!!document.querySelector("input[type=password]")'), false)
  await js(q(selector) + '.scrollIntoView()')
  await wait(400)
  const r = await send('Page.captureScreenshot', { format: 'png' })
  await writeFile('docs/captures/http-' + name + '.png', Buffer.from(r.data, 'base64'))
}
try {
  await send('Browser.setDownloadBehavior', { behavior: 'allow', downloadPath: profile })
  const { targetId } = await send('Target.createTarget', { url: 'about:blank' })
  sessionId = (await send('Target.attachToTarget', { targetId, flatten: true })).sessionId
  await send('Emulation.setDeviceMetricsOverride', { width: 1500, height: 1050, deviceScaleFactor: 1, mobile: false })
  await send('Page.navigate', { url: 'http://127.0.0.1:5174/' })
  await login('analyste')
  await click('a[href="/nouveau"]')
  await fill('fournisseur', 'SUP-001')
  await fill('contrat', 'CTR-FR-001')
  await click('form button.primary')
  await until(q('input[type=file]'))
  const id = await js("location.pathname.split('/').pop()")
  assert.match(id, /^[a-f0-9-]{36}$/)
  console.log('Dossier', id)
  let count = 0
  for (const kind of ['invoice','purchase_order','goods_received_note','contract']) {
    const path = kind === 'contract' ? '../rag_service/data/samples/pdf/contract_fr_001.pdf' :
      '../doc_service/data/demo/demo_' + kind + '.pdf'
    const { root } = await send('DOM.getDocument')
    const { nodeId } = await send('DOM.querySelector', { nodeId: root.nodeId, selector: 'input[name=' + kind + ']' })
    await send('DOM.setFileInputFiles', { nodeId, files: [resolve(path)] })
    await until('document.querySelector("progress")?.value === ' + ++count)
    console.log('Import', kind)
  }
  await shot('pieces', 'main')
  await click('.piece button')
  await until(q('dialog iframe'))
  await click('dialog button')
  await click('main button.primary')
  await until(q('#rapport'))
  const types = await js('Array.from(document.querySelectorAll("[data-finding]"), el => el.dataset.finding).sort()')
  assert.deepEqual(types, ['late_delivery','price_variance','quantity_over_po'])
  console.log('Écarts', types)
  await shot('rapport', '#rapport')
  await click('header button')
  await login('approbateur')
  const link = 'a[href="/dossiers/' + id + '"]'
  await shot('ensemble', 'main')
  await click(link)
  await until(q('select[name=decision]'))
  await js('document.querySelector("select[name=decision]").value="demander_verification"')
  await fill('motif', 'Vérifier les trois écarts avec le fournisseur avant validation.')
  await click('form.stack button.primary')
  await shot('decision', '#historique article')
  await click('main a[href^="/journal"]')
  await until('document.querySelector("tbody")?.innerText.includes("decision")')
  await shot('journal', 'main')
  await click(link)
  for (const [index, format] of ['json','csv'].entries()) {
    await click('#rapport button:nth-child(' + (index + 1) + ')')
    const filename = 'rapport-' + id + '-v1.' + format
    for (let i = 0; i < 100 && !(await readdir(profile)).includes(filename); i++) await wait(150)
    const data = await readFile(resolve(profile, filename), 'utf8')
    if (format === 'json') assert.equal(JSON.parse(data).dossier_id, id)
    else assert.ok(types.every(type => data.includes(type)))
    console.log('Export vérifié', format)
  }
} finally {
  chrome.kill()
  await server.close()
}
