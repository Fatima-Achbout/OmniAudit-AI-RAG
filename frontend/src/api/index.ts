import type { AuditReport, ExtractionResult, GoodsReceivedNote, Invoice, PurchaseOrder } from './schemas'

export type Role = 'Analyste' | 'Approbateur' | 'Admin'
export interface Row {
  id: string
  supplier: string
  date: string
  status: AuditReport['functional_status']
  risk: AuditReport['risk_level']
  amount: number // centimes HT
  penalty: number // points de base
  uncertain: number
  fields: number
  types: number[]
  simulated: boolean
}
export interface Portfolio {
  rows: Row[]
  statuses: Row['status'][]
  report: AuditReport
  docs: {
    invoice: ExtractionResult & { document: Invoice }
    purchase_order: ExtractionResult & { document: PurchaseOrder }
    goods_received_note: ExtractionResult & { document: GoodsReceivedNote }
  }
}
export const actions = ['Approuver', 'Rejeter', 'Demander vérification'] as const
export interface Decision {
  dossier: string
  role: Role
  action: typeof actions[number]
  reason: string
  date: string
}
export interface OmniAuditApi {
  portfolio(): Promise<Portfolio>
  journal(): Promise<Decision[]>
  decide(input: Omit<Decision, 'date'>): Promise<Decision[]>
}
const key = 'omniaudit.demo.decisions.v1'

export class MockApi implements OmniAuditApi {
  async portfolio() {
    const data = (await import('../data/demo.json')).default
    const types = data.report.findings.map(f => f.type).join(',')
    if (types !== 'price_variance,quantity_over_po,late_delivery'
      || data.report.dossier_id !== data.rows[0]?.id
      || Object.values(data.docs).some(d => !d.document || !d.pages.length)
      || data.report.findings.some(f => !f.contract_analysis?.citations.length || !f.document_evidence.length))
      throw Error('Dossier de démonstration incomplet. Régénérez les données.')
    // Le JSON importé élargit les unions littérales et les tuples de coordonnées.
    return data as unknown as Portfolio
  }

  async journal(): Promise<Decision[]> {
    return JSON.parse(localStorage.getItem(key) ?? '[]')
  }

  async decide(input: Omit<Decision, 'date'>) {
    const reason = input.reason.trim()
    if (!reason || !actions.includes(input.action)) throw Error('Choisissez une décision et indiquez son motif.')
    const { report } = await this.portfolio()
    if (input.dossier !== report.dossier_id || input.role !== 'Approbateur')
      throw Error('Ce dossier est réservé à l’approbateur.')
    const entries = [{ ...input, reason, date: new Date().toISOString() }, ...await this.journal()]
    localStorage.setItem(key, JSON.stringify(entries))
    return entries
  }
}

export class HttpApi implements OmniAuditApi {
  async portfolio(): Promise<Portfolio> { throw Error('La connexion à la plateforme est indisponible. Utilisez le mode mock.') }
  async journal(): Promise<Decision[]> { throw Error('Journal distant indisponible.') }
  async decide(): Promise<Decision[]> { throw Error('Enregistrement distant indisponible.') }
}
export const api: OmniAuditApi = import.meta.env.VITE_API_MODE === 'http' ? new HttpApi() : new MockApi()
