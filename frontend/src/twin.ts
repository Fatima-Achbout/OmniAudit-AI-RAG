import type { Portfolio } from './api'
import { kinds } from './model'

export function twin(data: Portfolio) {
  const {report,docs} = data
  const base = '/atelier/'+report.dossier_id+'/preuve/'
  const findings = report.findings.map(({deltas,line_reference},i)=>({
    label:kinds[i], detail:line_reference ?? 'Livraison',
    value:'+'+(i===2 ? deltas.delay_days+' jours' : deltas.delta_percent.replace('.',',')+' %'),
    url:base+i
  }))
  const pages = [
    {label:'Bon de commande',id:docs.purchase_order.document.po_number.value,url:base+'0?piece=purchase_order'},
    {label:'Facture',id:docs.invoice.document.invoice_number.value,url:base+'1?piece=invoice'},
    {label:'Bon de réception',id:docs.goods_received_note.document.grn_number.value,url:base+'2?piece=goods_received_note'}
  ]
  return {findings,pages,contract:report.contract_id}
}
export type TwinProps = {model:ReturnType<typeof twin>,inspect:(path:string)=>void,active:boolean,failed:()=>void}
