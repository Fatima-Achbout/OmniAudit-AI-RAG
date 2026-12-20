import { Component, useCallback, useState, type ReactNode } from 'react'
import { Link, Navigate, NavLink, Route, Routes, useNavigate, useSearchParams } from 'react-router-dom'
import { FolderPlus, LayoutDashboard, Logs, ShieldCheck } from 'lucide-react'
import { HttpApi, type Account } from './api/http'
import { date, risks } from './model'
import { amount, missing, Remote, timestamp, useAction } from './remote'
import { ThemeButton } from './Tools'
import Case from './Case'
import './connected.css'

const statuses = ['À traiter', 'À vérifier', 'Conforme — à approuver', 'Écart contractuellement justifié',
  'Écart non justifié détecté', 'Erreur de traitement']

class Boundary extends Component<{ children: ReactNode }> {
  state = { failed: false }
  static getDerivedStateFromError() { return { failed: true } }
  render() {
    return this.state.failed ? <main><h1>Affichage impossible</h1><a href="/">Revenir à la connexion</a></main> : this.props.children
  }
}

export default function Connected() {
  const [account, setAccount] = useState<Account>()
  const [message, setMessage] = useState('')
  const navigate = useNavigate()
  function exit(reason: string) {
    setAccount(undefined)
    setMessage(reason)
    navigate('/', { replace: true })
  }
  const [api] = useState(() => new HttpApi(exit))
  const create = account?.permissions.includes('dossiers:creation')
  return <Boundary><div className="connected">
    {!account ? <Login api={api} message={message} enter={setAccount} /> : <>
      <aside>
        <div className="brand"><ShieldCheck/>OmniAudit <span>AI</span></div>
        <div className="cockpit-signature">Innovation &amp; Digitalisation</div>
        <small>Espace {account.role}</small>
        <nav>
          <NavLink to="/" end><LayoutDashboard size={18}/>Vue d’ensemble</NavLink>
          {create && <NavLink to="/nouveau"><FolderPlus size={18}/>Nouveau dossier</NavLink>}
          <NavLink to="/journal"><Logs size={18}/>Journal</NavLink>
        </nav>
        <div className="local"><ShieldCheck/>Connecté à la plateforme locale</div>
      </aside>
      <div className="workspace">
        <header><b>{account.email}</b><ThemeButton/><button onClick={() => { api.logout(); exit('') }}>Déconnexion</button></header>
        <main><Routes>
          <Route path="/" element={<Dashboard api={api} create={!!create}/>}/>
          {create && <Route path="/nouveau" element={<NewCase api={api}/>}/>}
          <Route path="/dossiers/:id" element={<Case api={api} account={account}/>}/>
          <Route path="/journal" element={<Journal api={api}/>}/>
          <Route path="*" element={<Navigate to="/" replace/>}/>
        </Routes></main>
      </div>
    </>}
  </div></Boundary>
}

function Login({ api, message, enter }: { api: HttpApi; message: string; enter: (a: Account) => void }) {
  const { run, busy, notice } = useAction()
  return <main className="signin"><form className="sheet stack" onSubmit={e => {
    e.preventDefault()
    const fields = new FormData(e.currentTarget)
    const password = e.currentTarget.elements.namedItem('password') as HTMLInputElement
    password.value = ''
    run('Connexion', async () => enter(await api.login(String(fields.get('email')), String(fields.get('password')))))
  }}>
    <div className="brand"><ShieldCheck/>OmniAudit <span>AI</span></div>
    <h1>Connexion</h1>
    {notice ?? (message && <p role="alert">{message}</p>)}
    <label>E-mail<input name="email" type="email" autoComplete="username" required/></label>
    <label>Mot de passe<input name="password" type="password" autoComplete="off" required/></label>
    <button className="primary" disabled={busy}>Se connecter</button>
  </form></main>
}

function Filters({ journal = false }: { journal?: boolean }) {
  const [params, change] = useSearchParams()
  return <form key={params.toString()} className="sheet flow" onSubmit={e => {
    e.preventDefault()
    const query = new URLSearchParams()
    new FormData(e.currentTarget).forEach((v, k) => { if (String(v).trim()) query.set(k, String(v).trim()) })
    change(query)
  }}>
    {Object.entries(journal ? { dossier_id: 'Dossier', categorie: 'Action', acteur: 'Identifiant acteur' } :
      { fournisseur: 'Fournisseur' }).map(([key, label]) =>
      <label key={key}>{label}<input name={key} defaultValue={params.get(key) ?? ''}/></label>)}
    {!journal && <>
      <label>Statut<select name="statut" defaultValue={params.get('statut') ?? ''}>
        <option value="">Tous</option>{statuses.map(s => <option key={s}>{s}</option>)}</select></label>
      <label>Risque<select name="risque" defaultValue={params.get('risque') ?? ''}>
        <option value="">Tous</option>{Object.entries(risks).map(([k,v]) => <option key={k} value={k}>{v}</option>)}</select></label>
    </>}
    {['debut','fin'].map(key => <label key={key}>{key === 'debut' ? 'Du' : 'Au'}
      <input type="date" name={key} defaultValue={params.get(key) ?? ''}/></label>)}
    <button className="primary">Filtrer</button><button type="button" onClick={() => change({})}>Effacer</button>
  </form>
}

function Dashboard({ api, create }: { api: HttpApi; create: boolean }) {
  const [params] = useSearchParams()
  const load = useCallback(() => api.portfolio(Object.fromEntries(params)), [api, params])
  return <>
    <div className="heading"><h1>Vue d’ensemble</h1>{create && <Link className="primary" to="/nouveau">Nouveau dossier</Link>}</div>
    <Filters/>
    <Remote load={load}>{rows => <>
      <div className="tiles indicators">
        {['Dossiers', ...statuses].map((label,i) => <div className="sheet" key={label}>
          <strong>{i ? rows.filter(r => r.status === label).length : rows.length}</strong>{label}
        </div>)}
      </div>
      <div className="sheet scroll"><h2>Dossiers</h2>
        {!rows.length ? <p>Aucun dossier pour ces critères.</p> :
          <table><thead><tr>{['Fournisseur et dossier','Création','Statut','Risque','Montant HT','Pénalité max.'].map(t =>
            <th key={t}>{t}</th>)}</tr></thead><tbody>
            {rows.map(row => <tr key={row.id}><td><Link to={'/dossiers/' + row.id}>{row.supplier}<br/><small>{row.id}</small></Link></td>
              <td>{date(row.date)}</td><td>{row.status}</td><td>{row.risk ? risks[row.risk] : missing}</td>
              <td>{amount(row, 'symbol')}</td><td>{row.penalty == null ? missing : (row.penalty / 100).toLocaleString('fr-FR') + ' %'}</td></tr>)}
          </tbody></table>}
      </div>
    </>}</Remote>
  </>
}

function NewCase({ api }: { api: HttpApi }) {
  const navigate = useNavigate()
  const { run, busy, notice } = useAction()
  return <><h1>Nouveau dossier</h1>
    <form className="sheet stack" onSubmit={e => {
      e.preventDefault()
      const fields = new FormData(e.currentTarget)
      run('Création', async () => {
        const item = await api.create({
          fournisseur: String(fields.get('fournisseur')).trim(), contrat: String(fields.get('contrat')).trim(),
          affectation_id: String(fields.get('affectation_id')).trim() || undefined,
        })
        navigate('/dossiers/' + item.id, { replace: true })
      })
    }}>
      <label>Fournisseur<input name="fournisseur" maxLength={200} required/></label>
      <label>Référence du contrat<input name="contrat" pattern="[A-Za-z0-9_\-]{1,64}" required/></label>
      <label>Identifiant de l’approbateur<input name="affectation_id" placeholder="Facultatif si un seul approbateur actif"/></label>
      {notice}<button className="primary" disabled={busy}>Créer et ajouter les PDF</button>
    </form></>
}

function Journal({ api }: { api: HttpApi }) {
  const [params, change] = useSearchParams()
  const page = Number(params.get('page')) || 1
  const load = useCallback(() => api.journal(Object.fromEntries(params), page), [api, params, page])
  const go = (n: number) => change({ ...Object.fromEntries(params), page: String(n) })
  return <><h1>Journal</h1><Filters journal/>
    <Remote load={load}>{data => <div className="sheet scroll">
      <div className="flow"><h2>{data.total} événements</h2>
        <button disabled={page <= 1} onClick={() => go(page - 1)}>Précédent</button>
        <button disabled={page * data.page_size >= data.total} onClick={() => go(page + 1)}>Suivant</button>
      </div>
      <table><thead><tr><th>Date</th><th>Action</th><th>Dossier</th><th>Acteur</th></tr></thead>
        <tbody>{data.items.map(event => <tr key={event.id}><td>{timestamp(event.created_at)}</td><td>{event.action}</td>
          <td>{event.dossier_id ? <Link to={'/dossiers/' + event.dossier_id}>{event.dossier_id}</Link> : missing}</td>
          <td>{event.user_id ?? missing}</td></tr>)}</tbody></table>
    </div>}</Remote></>
}
