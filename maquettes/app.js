const $ = s => document.querySelector(s);
const {report:R, docs, rows, statuses} = DATA;
const keys = Object.keys(docs);
const [inv,po,br] = keys.map(k=>docs[k].document);
const titles = ['Facture','Bon de commande','Bon de réception'];
const numbers = [inv.invoice_number,po.po_number,br.grn_number].map(f=>f.value);
const pages = ['Tableau de bord','Dossier démo','Rapprochement 3 voies','Détail des écarts','Rapport d’audit','Décision humaine','Import de documents','Espace de revue','Demander au contrat','Confidentialité','Apprentissage','Capture mobile','Factures et ERP','Simulateur de ROI'];
const paths = [
'M3 3h7v8H3zM14 3h7v5h-7zM3 15h7v6H3zM14 12h7v9h-7z',
'M3 6V4h7l2 3h9v13H3zM3 10h18',
'M4 6h16l-4-4M20 12H4l4-4M4 18h16l-4 4',
'M20 20l-5-5M17 10a7 7 0 1 0-14 0 7 7 0 1 0 14 0M10 7v3m0 3h.01',
'M5 2h10l4 4v16H5zM9 10h6M9 14h6M9 18h4',
'M21 12a9 9 0 1 1-9-9M8 11l4 4 9-11',
'M3 15v5h18v-5M12 16V3M6 9l6-6 6 6',
'M3 4h18v16H3zM12 4v16m3-11h3m-3 4h3',
'M3 4h18v13H9l-6 4zM7 9h10M7 13h6',
'M12 2l8 3v6q0 6-8 11-8-5-8-11V5zM8 11l3 3 5-5',
'M3 10a9 9 0 0 1 16-4l2 3M21 4v5h-5M21 14a9 9 0 0 1-16 4l-2-3M3 20v-5h5',
'M6 2h12v20H6zM11 18h2',
'M9 3v5m6-5v5M6 8h12v3a6 6 0 0 1-12 0zM12 17v5',
'M5 2h14v20H5zM8 6h8M9 11h.1m3 0h.1m3 0h.1M9 16h.1m3 0h.1m3 0h.1',
'M5 12h14m-6-6 6 6-6 6',
'M3 5h18v16H3zM3 10h18M7 3v4m10-4v4',
'M20 12a8 8 0 1 1-16 0 8 8 0 1 1 16 0M12 11v5m0-9v.1',
'M4 20V10m5 10V4m5 16v-6m5 6V8',
'M6 6l12 12M6 18 18 6',
'M4 7h16M4 17h16M9 4v6m6 4v6',
'M3 13h4l3-9 4 16 3-7h4'
];
const icon = i=>`<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="${paths[i]}"/></svg>`;
const esc = x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const num = (x,d=2)=>Number(x).toLocaleString('fr-FR',{minimumFractionDigits:d,maximumFractionDigits:d});
const euro = cents=>num(cents/100)+' €';
const date = s=>s.split('-').reverse().join('/');
const risks = {high:'Élevé',medium:'Modéré',low:'Faible'};
const badge = (label,c='blue')=>`<span class="badge ${c}">${label}</span>`;
const statusBadge = s=>badge(s,['red','amber','green','blue'][statuses.indexOf(s)]);
const riskBadge = r=>`<span class="risk ${r}"><i></i>${risks[r]}</span>`;
const link = (i,label=pages[i],style='primary')=>`<a class="btn ${style}" href="#${i}">${label} ${icon(14)}</a>`;
const button = (label,action,style='')=>`<button type="button" class="${style}" data-do="${action}">${label}</button>`;
const card = (title,content,right='',cls='')=>`<section class="card ${cls}"><div class="between"><h2>${title}</h2>${right}</div>${content}</section>`;
const head = (title,desc,action='')=>`<div class="between heading"><div><h1>${title}</h1><div class="muted">${desc}</div></div>${action}</div>`;
const select = (id,label,options,value)=>`<select aria-label="${label}" id="${id}" name="${id}">${Object.entries(options).map(([k,v])=>`<option value="${esc(k)}" ${String(value)===k?'selected':''}>${esc(v)}</option>`).join('')}</select>`;
const info = text=>`<div class="note">${icon(16)}<span>${text}</span></div>`;
const state = {month:'all',risk:'all',status:'all',supplier:'all',type:'all',source:'all'};
const kinds=['Prix','Quantité','Retard'];
const palette=['#2F6FB0','#C8741E','#278278'];
const total=(list,fn)=>list.reduce((s,x)=>s+fn(x),0);
const journal=[], chat=[], edits={}, proposals=[], imports=[];
let page=0, finding=0, evidence=0, reviewDoc=0, selectedField=0, timer;
const modal = (title,content)=>{
  $('dialog').innerHTML=`<div class="between"><h2 id="modal-title">${title}</h2>${button(icon(18)+' Fermer','close')}</div>${content}`;
  $('dialog').showModal();
};
function notify(text){
  $('#toast').textContent=text;
  clearTimeout(timer);
  timer=setTimeout(()=>$('#toast').textContent='',3500);
}
function dashboard(){
  const s=state;
  const list=rows.filter(r=>(s.month==='all'||r.date.slice(5,7)===s.month)
    && (s.risk==='all'||s.risk===r.risk) && (s.status==='all'||s.status===r.status)
    && (s.source==='all'||(s.source==='sim')===r.simulated)
    && (s.supplier==='all'||s.supplier===r.supplier) && (s.type==='all'||r.types[s.type]));
  const counts=kinds.map((_,i)=>total(list,r=>r.types[i]));
  const n=total(counts,x=>x), fields=total(list,r=>r.fields), uncertain=total(list,r=>r.uncertain);
  const rates=list.filter(r=>r.penalty);
  const metric=(i,label,value,sub)=>`<div class="metric"><div>${icon(i)}${label}</div><strong>${list.length?value:'—'}</strong><small>${sub}</small></div>`;
  const suppliers=[...new Set(list.map(r=>r.supplier))].map(name=>[name,total(list.filter(r=>r.supplier===name),r=>total(r.types,x=>x))]).sort((a,b)=>b[1]-a[1]);
  let offset=0;
  const segments=counts.map((v,i)=>{
    const fraction=n?100*v/n:0;
    const svg=`<circle cx="60" cy="60" r="49" pathLength="100" stroke="${palette[i]}" stroke-dasharray="${Math.max(0,fraction-0.65)} 100" stroke-dashoffset="-${offset}"/>`;
    offset+=fraction;
    return svg;
  }).join('');
  const filters=`<div class="filters" role="group" aria-label="Filtres du tableau de bord">
    ${icon(15)}${select('month','Période',{'all':'Sept. – nov. 2026','09':'Septembre 2026','10':'Octobre 2026','11':'Novembre 2026'},s.month)}
    ${select('status','Statut',{all:'Tous les statuts',...Object.fromEntries(statuses.map(t=>[t,t]))},s.status)}
    ${select('risk','Risque',{all:'Tous les risques',...risks},s.risk)}
    ${select('source','Origine',{all:'Toutes les données',demo:'Démo seule',sim:'Simulations seules'},s.source)}
    ${button('Réinitialiser','reset','text')}</div>`;
  return head('Tableau de bord','Suivi des achats et des écarts contractuels',link(1,'Ouvrir le dossier démo'))+filters+
    `<div class="between caption"><span>${list.some(r=>r.simulated)?'Données simulées pour la maquette · '+list.filter(r=>r.simulated).length+' dossiers simulés':'Aucune simulation dans cette sélection'}${list.includes(rows[0])?' · 1 dossier démo issu des services':''}</span>${button(icon(16)+' Méthode de calcul','methods','text')}</div>
    <section class="metrics" aria-live="polite">
    ${metric(1,'Dossiers',list.length,list.filter(r=>r.risk==='high').length+' à risque élevé')}
    ${metric(17,'Montant des écarts',euro(total(list,r=>r.amount)),'Hors taxes')}
    ${metric(3,'Montant à risque',euro(total(list,r=>r.risk==='high'?r.amount:0)),'Risque élevé · HT')}
    ${metric(13,'Pénalités calculées',rates.length?num(Math.max(...rates.map(r=>r.penalty))/100)+' %':'—','Taux max. · '+rates.length+(rates.length>1?' dossiers':' dossier'))}
    ${metric(20,'Champs incertains',fields?num(100*uncertain/fields,1)+' %':'—',uncertain+' sur '+fields+' champs')}
    </section>
    <div class="charts">
    ${card('Écarts par type',`<div class="donutrow"><div class="donut"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="49" stroke="#edf0f3"/>${segments}</svg><div><strong>${n}</strong>écarts</div></div>
    <div class="legend">${kinds.map((t,i)=>button(`<i style="background:${palette[i]}"></i>${t}<b>${counts[i]}</b><span>${n?num(counts[i]*100/n,0)+' %':'—'}</span>`,'type:'+i,s.type==i?'chosen':'')).join('')}</div></div>`,s.type==='all'?'':button('Tous types','type:all','text'))}
    ${card('Écarts par fournisseur',`<div class="bars">${suppliers.map(([name,count])=>button(`<span>${name}</span><span class="track"><i style="width:${100*count/(suppliers[0][1]||1)}%"></i></span><b>${count}</b>`,'supplier:'+name,s.supplier===name?'chosen':'')).join('')||'Aucun fournisseur'}</div>`,s.supplier==='all'?'<small>Nombre d’écarts</small>':button('Tous les fournisseurs','supplier:all','text'))}
    </div>
    ${card('Dossiers <small>('+list.length+')</small>',`<table><thead><tr><th>Dossier</th><th>Facture du</th><th>Fournisseur</th><th>Statut</th><th>Risque</th><th class="right">Écarts HT</th><th></th></tr></thead>
    <tbody>${list.map(r=>`<tr data-do="row:${r.id}"><td>${button(r.id,'row:'+r.id,'text')} ${r.simulated?'':badge('Démo')}</td><td>${date(r.date)}</td><td>${r.supplier}</td><td>${statusBadge(r.status)}</td><td>${riskBadge(r.risk)}</td><td class="right">${euro(r.amount)}</td><td>${icon(14)}</td></tr>`).join('')||'<tr><td colspan="7">Aucun dossier. Modifiez les filtres ou réinitialisez la sélection.</td></tr>'}</tbody></table>`,
    `<div class="inline">${statuses.map(st=>button(total(list,r=>Number(r.status===st))+' '+['non justifiés','à vérifier','conformes','justifiés'][statuses.indexOf(st)],'status:'+st,s.status===st?'chosen mini':'mini')).join('')}</div>`,'list')}`;
}

const findings=R.findings;
const [price,quantity,delay]=findings.map(f=>f.deltas);
const penalty=R.contract_penalties[findings[2].discrepancy_id];
const cap=R.contract_penalties[findings[0].discrepancy_id].contract_cap_percent;
const tolerance=findings[1].contract_analysis.extracted_parameters.quantity_tolerance_percent;
const deltas=['+'+num(price.delta_percent)+' %','+'+num(quantity.delta_percent,0)+' %','+'+delay.delay_days+' jours'];
const explanations=[
  `Prix unitaire facturé de ${num(price.invoiced_unit_price)} € contre ${num(price.ordered_unit_price)} € commandés. Plafond annuel de ${num(cap,0)} %.`,
  `${quantity.invoiced_quantity} unités facturées contre ${quantity.ordered_quantity} commandées et ${quantity.received_quantity} reçues. Tolérance de livraison de ±${tolerance} %.`,
  `Livraison prévue le ${date(delay.expected_delivery_date)}, reçue le ${date(delay.actual_delivery_date)}. Pénalité de ${num(penalty.rate_percent_per_day,1)} % par jour, plafonnée à ${penalty.cap_percent} % de la commande HT.`
];
const formulas=[
  `(${num(price.invoiced_unit_price)} − ${num(price.ordered_unit_price)}) ÷ ${num(price.ordered_unit_price)} × 100 ≈ ${num(price.delta_percent)} %<br>${num(price.delta_unit_price)} € × ${inv.lines[0].quantity.value} = ${num(price.line_amount_impact)} € HT`,
  `(${quantity.invoiced_quantity} − ${quantity.admissible_quantity}) ÷ ${quantity.admissible_quantity} × 100 = ${num(quantity.delta_percent,0)} %<br>${quantity.delta_quantity} × ${num(inv.lines[1].unit_price.value)} € = ${num(quantity.line_amount_impact)} € HT`,
  `${delay.delay_days} jours × ${num(penalty.rate_percent_per_day,1)} % = ${num(penalty.computed_penalty_percent)} % des marchandises livrées en retard`
];
const limits=['Vérifier la date anniversaire, le prix en vigueur et la notification écrite de révision.',
  'L’article vise la livraison. La quantité reçue est conforme. Vérifier les unités facturées en plus.',
  'Confirmer la valeur HT livrée en retard avant de chiffrer la pénalité en euros.'];
const ruleNames=['Prix unitaire','Quantité admissible','Date de réception'];
const refs = [inv.invoice_number,po.po_number,br.grn_number];
const roleName=R.assigned_role==='finance_manager'?'Responsable financier':R.assigned_role;
const context=R.dossier_id+' · '+R.supplier_name+' · '+R.contract_id;
const cite = i=>findings[i].contract_analysis.citations.map(c=>`<p class="eyebrow">${R.contract_id} · Article ${c.clause_number} · page ${c.page}</p><blockquote>« ${esc(c.quote)} »</blockquote>`).join('');
const tabs=()=>`<div class="tabs">${findings.map((f,i)=>button(f.discrepancy_id+' · '+kinds[i]+' '+deltas[i],'find:'+i,i===finding?'chosen':'')).join('')}</div>`;
function findingList(){
  return findings.map((f,i)=>`<button class="finding" data-do="find:${i}"><span>${f.discrepancy_id}</span><b>${kinds[i]} · ${f.line_reference||'Livraison'}</b><span>${explanations[i]}</span>${badge(deltas[i],'amber')}${icon(14)}</button>`).join('');
}
function dossier(){
  return head(R.dossier_id, R.supplier_name+' → '+inv.buyer.name.value,link(2))+
    card('Synthèse du dossier',`<div class="facts">${[['Contrat',R.contract_id],['Risque',riskBadge(R.risk_level)],['Rôle assigné',roleName],['Facture TTC',num(inv.totals.total_incl_tax.value)+' €'],['Écarts HT',euro(rows[0].amount)]].map(([k,v])=>`<div><small>${k}</small><h3>${v}</h3></div>`).join('')}</div>`,statusBadge(R.functional_status))+
    `<div class="three">${keys.map((k,i)=>button(`<img alt="" src="assets/${k}.png"><span><small>${titles[i]}</small><strong style="display:block;margin:8px 0">${numbers[i]}</strong>${date([inv.invoice_date,po.po_date,br.receipt_date][i].value)} · 1 page</span>${icon(3)}`,'paper:'+i,'paper')).join('')}</div>`+
    card('Écarts à examiner',findingList(),badge(findings.length+' écarts','amber'))+
    info('Le rapport est généré par le service de rapprochement en profil local. Les réponses contractuelles sont prédéfinies. Les citations ont été vérifiées dans le contrat de démonstration.');
}
function matching(){
  const table=inv.lines.map((line,i)=>{
    const ref=line.reference.value;
    const ordered=po.lines.find(l=>l.reference.value===ref);
    const received=br.lines.find(l=>l.reference.value===ref);
    const f=findings.findIndex(f=>f.line_reference===ref);
    return `<tr><td><b>${ref}</b><br><small>${line.description.value}</small></td><td>${line.quantity.value} × ${num(line.unit_price.value)} €</td><td>${ordered.quantity.value} × ${num(ordered.unit_price.value)} €</td><td>${received.quantity_received.value} unités</td><td>${f<0?'Prix et quantité':ruleNames[f]}</td><td>${f<0?badge('Conforme','green'):button(deltas[f]+' '+icon(14),'find:'+f,'delta')}</td></tr>`;
  }).join('');
  return head('Rapprochement 3 voies',context,link(3,'Examiner les écarts'))+
    card('Articles facturés',`<table><thead><tr><th>Référence</th><th>Facture · Qté × PU</th><th>Commande / PO</th><th>Réception / GRN</th><th>Règle</th><th>Écart</th></tr></thead><tbody>${table}
    <tr><td>Livraison</td><td>—</td><td>${date(delay.expected_delivery_date)}</td><td>${date(delay.actual_delivery_date)}</td><td>${ruleNames[2]}</td><td>${button(deltas[2]+' '+icon(14),'find:2','delta')}</td></tr></tbody></table>`,badge('Prix HT · EUR'),'list')+
    card('Règles appliquées',findings.map((f,i)=>`<p><b>${ruleNames[i]}</b> · ${explanations[i]}<br><small>${f.rule_applied}</small></p>`).join(''))+
    info('Les prix sont comparés à la commande. Le bon de réception atteste les quantités et la date de livraison.');
}
let zoom=false;
const zoomControl=()=>button(icon(3)+(zoom?'Page entière':'Agrandir'),'zoom','mini');
function preview(i,box){
  const k=keys[i],p=docs[k].pages[0];
  const [x,y,x2,y2]=box;
  return `<div class="viewport" tabindex="0" role="region" aria-label="Aperçu PDF, page 1 sur 1"><div class="sheet"><img width="${Math.round(p.width*2.5)}" height="${Math.round(p.height*2.5)}" src="assets/${k}.png" alt="${titles[i]} ${numbers[i]}, page 1"><mark style="left:${x/p.width*100}%;top:${y/p.height*100}%;width:${(x2-x)/p.width*100}%;height:${(y2-y)/p.height*100}%"></mark></div></div>`;
}
function centerProof(){
  const mark=$('mark');
  if(!mark)return;
  const view=mark.closest('.viewport');
  mark.parentElement.style.width=zoom&&!mark.closest('dialog')?'200%':'100%';
  view.scrollTop=mark.offsetTop+(mark.offsetHeight-view.clientHeight)/2;
  view.scrollLeft=mark.offsetLeft+(mark.offsetWidth-view.clientWidth)/2;
}
function detail(){
  const f=findings[finding], proofs=[...f.document_evidence];
  if(finding===1)proofs.push(po.lines[1].quantity.evidence);
  const index=p=>keys.findIndex(k=>docs[k].document_id===p.document_id);
  const proof=proofs[evidence];
  return head('Détail de l’écart',context,link(4)) + tabs()+
  `<div class="split"><div>${card('Explication',`<p><b>${f.line_reference||'Livraison'}</b> · ${explanations[finding]}</p><small>Règle · ${f.rule_applied}</small>
  <div class="formula"><small>Calcul en Decimal</small><br>${formulas[finding]}</div>
  <p><b>Limite</b> · ${limits[finding]}</p><small>Preuve · ${numbers[index(proof)]} · page ${proof.page}<br>Zone en points [${proof.bbox.join(', ')}]</small>`,badge(deltas[finding],'red'))}
  ${card('Clause contractuelle',cite(finding))}</div>
  ${card('Aucune alerte sans preuve',`<div class="inline">${proofs.map((p,j)=>button(titles[index(p)],'proof:'+j,evidence===j?'chosen':'')).join('')}</div>${preview(index(proof),proof.bbox)}`,zoomControl(),'viewer')}</div>`;
}
function report(){
  let body=R.draft_dispute.body;
  findings.forEach((f,i)=>{body=body.replace(f.explanation,(f.line_reference||'Livraison')+' · '+explanations[i]+' ('+deltas[i]+')');});
  return head('Rapport d’audit',context,link(5,'Prendre une décision'))+
    `<div class="split"><div>${card('Synthèse',`<p>${statusBadge(R.functional_status)} · ${roleName}</p>
    ${findings.map((f,i)=>`<article><h3>${f.discrepancy_id} · ${kinds[i]} ${deltas[i]}</h3>${formulas[i]}<br>${button('Voir la preuve '+icon(14),'find:'+i,'text')}</article>`).join('')}
    <p><b>Total des écarts HT · ${euro(rows[0].amount)}</b></p><small>Hors pénalité. ${limits[2]}<br>Règles v${R.metadata.rules_version} · Profil local · ${R.metadata.generated_at}</small>`,button('Imprimer','print'))}</div>
    ${card('Projet de courrier de litige',`<p>${badge('Brouillon · jamais envoyé automatiquement','amber')}</p><b>${esc(R.draft_dispute.subject)}</b><p class="letter">${esc(body)}</p><small>Formulations du service adaptées en français pour relecture.</small>`)}
    </div>`;
}
function decision(){
  return head('Décision humaine',context,link(4,'Relire le rapport',''))+
  `<div class="split">${card('Avis sur le rapport',`<form id="decision"><p>${roleName} · ${statusBadge(R.functional_status)}</p>
    ${['Approuver','Rejeter','Demander vérification'].map(v=>`<label class="option"><input type="radio" name="choice" required value="${v}">${v}</label>`).join('')}
    <label>Motif obligatoire<textarea name="reason" required maxlength="1000" rows="4" placeholder="Justifiez votre avis à partir des preuves…"></textarea></label>
    <button class="primary">Enregistrer l’avis</button></form>`)}
    ${card('Journal d’audit',`<div class="timeline">${journal.map(entry=>`<article><small>${entry.time} · Session locale</small><h3>${entry.choice}</h3>${esc(entry.reason)}</article>`).join('')}
    ${R.trace.map((t,i)=>`<article><small>${t.timestamp}</small><h3>${['Analyse documentaire','Rapprochement','Audit contractuel','Synthèse'][i]}</h3>${t.agent_name} · ${t.status}</article>`).join('')}</div>`)}</div>`+
    info('Les avis restent en mémoire jusqu’au rechargement. Aucun paiement, envoi ou changement du rapport source.');
}

const samples=()=>[...titles,'Contrat'].map((t,i)=>({name:[...numbers,R.contract_id][i]+'.pdf',type:t}));
function upload(){
  return head('Importer un dossier','Reconnaissance simulée par nom de fichier · Aucun transfert')+
    `<div class="split">${card('Quatre pièces PDF',`<label id="drop">${icon(6)}<strong>Déposez vos fichiers ici</strong>Facture, commande, réception et contrat<input type="file" id="pdfs" accept=".pdf" multiple></label>
    ${button('Charger les quatre exemples','sample','primary')} ${button('Effacer','clear')}`)}
    ${card('Reconnaissance automatique',`<p>${imports.length} / 4 pièces</p>`+imports.map(file=>`<article><b>${esc(file.name)}</b><p>${badge(file.type)} · ${file.demo?R.supplier_name:'Fournisseur à confirmer'}</p></article>`).join('')+
    (imports.length?'':'<p>Les types de documents et le fournisseur apparaîtront ici.</p>')+link(7,'Revoir les exemples'))}</div>`;
}
function getFields(){
  const fields=[];
  function walk(v,name=''){
    if(!v||typeof v!=='object')return;
    if(v.evidence?.bbox){fields.push({name,...v});return;}
    const labels={invoice_number:'N° de facture',invoice_date:'Date de facture',due_date:'Échéance',po_reference:'Commande',supplier:'Fournisseur',buyer:'Acheteur',name:'Nom',address:'Adresse',tax_id:'Identifiant fiscal',currency:'Devise',lines:'Article',reference:'Référence',description:'Description',quantity:'Quantité',unit:'Unité',unit_price:'Prix unitaire',tax_rate_percent:'TVA (%)',line_total_excl_tax:'Total HT',grn_number:'N° de réception',quantity_received:'Quantité reçue',receipt_date:'Date de réception',po_number:'N° de commande',po_date:'Date de commande',expected_delivery_date:'Livraison prévue',totals:'Totaux',total_excl_tax:'HT',total_incl_tax:'TTC',total_tax:'TVA'};
    Object.entries(v).forEach(([k,x])=>walk(x,name+(Array.isArray(v)?' '+(+k+1):(name?' · ':'')+(labels[k]||k))));
  }
  walk(docs[keys[reviewDoc]].document);
  return fields;
}
function review(){
  const fields=getFields();
  return head('Espace de revue','Sélectionnez un champ pour retrouver sa zone sur la page.',select('document','Document',Object.fromEntries(titles.map((t,i)=>[i,t])),reviewDoc))+
  `<div class="split wide">${card(numbers[reviewDoc],preview(reviewDoc,fields[selectedField].evidence.bbox),zoomControl(),'viewer')}
  ${card('Champs extraits',`<div class="fields">${fields.map((f,i)=>`<label>${f.name}<input autocomplete="off" name="champ-${i}" data-field="${i}" value="${esc(edits[reviewDoc+'-'+i]??f.value)}"></label>`).join('')}</div>${button('Valider dans la session','save','primary')}`,badge(fields.length+' champs'))}</div>`;
}
function ask(){
  return head('Demander au contrat',R.contract_id+' · Questions sur les quatre extraits disponibles')+
    card('Conversation locale',`<div class="dialogue" role="log">${chat.map(([q,i])=>`<p class="question">${esc(q)}</p><article>${i<0?'Aucun extrait correspondant. Essayez une question sur le prix, la quantité ou le retard.':cite(i)}</article>`).join('')||'<h3>Que souhaitez-vous vérifier ?</h3>'}</div>
    <div class="inline">${['Quel plafond de révision des prix ?','Quelle tolérance de quantité ?','Quelle pénalité de retard ?'].map((q,i)=>button(q,'ask:'+i)).join('')}</div>
    <form autocomplete="off" id="question" class="inline"><input name="query" required aria-label="Votre question" placeholder="Poser une question au contrat…" maxlength="300"><button class="primary">Interroger</button></form>`,'','narrow');
}
function privacy(){
  return head('Confidentialité et souveraineté','Scénario de traitement local · Contrôles à valider avant déploiement')+
    `<div class="split">${card('Masquage par type',`<p>Exemples fictifs de données personnelles</p><div id="mask">${['Nom','Téléphone','Adresse électronique','Identifiant'].map((v,i)=>`<article><label class="between"><span><input type="checkbox" data-mask="${i}" checked>${v}</span><b>[${v.toUpperCase()}]</b></label></article>`).join('')}</div>`)}
    <div>${card('Modèles locaux','<h3>RapidOCR</h3>Lecture des pages numérisées<h3>Presidio et spaCy</h3>Repérage et masquage du texte<h3>Ollama</h3>Assistance facultative sur site',badge('0 appel réseau externe','green'))}
    ${card('RGPD et loi 09-08','<p>Points de revue prévus avec le responsable du traitement</p>'+['Finalités et minimisation','Durées de conservation','Droits d’accès et de rectification'].map(v=>`<label class="option"><input type="checkbox">${v}</label>`).join('')+'<small>Cette maquette ne valide aucune conformité juridique.</small>')}</div></div>`;
}
function learn(){
  return head('Boucle d’apprentissage','Les corrections suggèrent des libellés. Seul un administrateur peut les valider.')+
  `<div class="split">${card('Correction humaine',`<form id="learn"><label>Libellé lu sur la facture<input name="label" value="Réf. pièce fournisseur" required maxlength="70"></label><label>Champ corrigé${select('target','Champ corrigé',{a:'N° de facture',b:'Date de facture',c:'Commande'},'a')}</label><button class="primary">Proposer ce libellé</button></form>`)}
  ${card('Validation administrateur',proposals.map((p,i)=>`<article><h3>${esc(p.label)} → ${esc(p.target)}</h3>${p.fromReview?'<small>Suggestion issue de la revue · exemple à préciser</small><br>':''}${p.status?badge(p.status):button('Valider','approve:'+i,'primary')+' '+button('Refuser','reject:'+i)}</article>`).join('')||'<p>Aucune proposition en attente.</p>')}</div>`+info('Aucune règle d’extraction ne sera modifiée dans cette simulation.');
}
let captured=false;
function mobile(){
  return head('Capture mobile','Réception au quai · Simulation sur le bon de réception de démonstration')+
    `<div class="mobile"><div class="phone"><div class="notch"></div><h3>Scanner le bon</h3><div class="camera"><img alt="Aperçu du bon de réception" src="assets/goods_received_note.png"></div>${button(captured?'Reprendre la photo':'Prendre la photo','capture','primary')}</div>
    ${card('OCR local',captured?`<h3>${numbers[2]}</h3>${R.supplier_name} · ${date(br.receipt_date.value)}${br.lines.map(l=>`<article>${l.reference.value} · <b>${l.quantity_received.value} unités reçues</b></article>`).join('')}${button('Revoir les champs','br','primary')}`:'<p>Cadrez le bon sur le téléphone puis prenez la photo pour afficher les champs de démonstration.</p>')}</div>`;
}
function erp(){
  return head('Factures électroniques et ERP','Prévisualisation du transfert · Aucun système externe connecté')+
  `<div class="split">${card('Format de facture',`<form id="erp"><label>Format source${select('format','Format',{fx:'Factur-X · PDF et XML',ubl:'UBL · XML'},'fx')}</label><label>Connecteur cible${select('connector','Connecteur',{Odoo:'Odoo',Sage:'Sage'},'Odoo')}</label><button class="primary">Simuler le transfert</button></form>`)}
  ${card('Aperçu des champs','<div id="mapping">Choisissez un format et un ERP.</div>')}</div>`;
}
function roi(){
  return head('Simulateur d’impact et de ROI','Hypothèses modifiables · Projection annuelle sans engagement')+
    `<div class="split">${card('Hypothèses',`<form id="roi">${['Factures par mois','Minutes économisées par facture','Coût horaire (€)','Coût annuel du service (€)','Déploiement initial (€)'].map((l,i)=>`<label class="between">${l}<input aria-label="${l}" type="number" min="0" max="10000000" step="any" required value="${[500,8,25,6000,3000][i]}"></label>`).join('')}</form>`)}
    ${card('Impact sur la première année','<div id="result" aria-live="polite"></div>',badge('Estimation','amber'))}</div>`;
}
function calculate(){
  const [vol,min,hour,annual,setup]=Array.from($('#roi').elements,e=>e.valueAsNumber);
  const hours=vol*min*12/60, gain=hours*hour, cost=annual+setup;
  $('#result').innerHTML=$('#roi').checkValidity()?`<small>ROI estimé</small><h1>${cost?num((gain-cost)*100/cost,1)+' %':'Non défini'}</h1>
  <article>Temps libéré · ${num(hours,1)} h</article><article>Temps valorisé · ${num(gain)} €</article><article>Coûts cumulés · ${num(cost)} €</article><article><b>Gain net estimé · ${num(gain-cost)} €</b></article><p>ROI = gain net ÷ coûts cumulés × 100</p><small>Le temps libéré ne garantit pas une économie de trésorerie.</small>`:'Saisissez des hypothèses positives ou nulles dans chaque champ.';
}

const screens=[dashboard,dossier,matching,detail,report,decision,upload,review,ask,privacy,learn,mobile,erp,roi];
function render(){
  $('main').innerHTML=(page>=6?'<div class="vision">VISION — non implémenté</div>':'')+screens[page]();
  if(page===13)calculate();
  if(page===8)$('.dialogue').scrollTop=$('.dialogue').scrollHeight;
  centerProof();
}
function route(){
  page=Number(location.hash.slice(1));
  if(!Number.isInteger(page)||page<0||page>=pages.length)page=0;
  document.title=pages[page]+' · OmniAudit AI';
  $('nav').innerHTML=pages.map((t,i)=>(i===0?'<h4>Existant — fonctionne</h4>':i===6?'<h4>Vision — à venir</h4>':'')+
    `<a href="#${i}" ${page===i?'aria-current="page"':''}>${icon(i)}${t}</a>`).join('');
  $('header').innerHTML=`<div class="inline">${icon(1)} Audit des achats <span>/</span> <b>${pages[page]}</b></div><div class="inline">${icon(9)} Environnement de démonstration</div>`;
  render();
  $('main').focus({preventScroll:true});
  window.scrollTo(0,0);
}
function go(i){
  if(page!==i)location.hash=i;
  else render();
}
function loadFiles(files){
  const pdfs=Array.from(files).filter(f=>/\.pdf$/i.test(f.name));
  if(!pdfs.length)return notify('Sélectionnez des fichiers PDF.');
  if(pdfs.length+imports.length>4)return notify('Quatre fichiers maximum. Effacez la sélection pour recommencer.');
  pdfs.forEach(f=>{
    const name=f.name.toLowerCase();
    const type=[/factur|invoice|fa-/,/commande|order|po-/,/r.ception|received|br-|grn/,/contrat|contract|ctr-/].findIndex(r=>r.test(name));
    imports.push({name:f.name,type:[...titles,'Contrat'][type]||'Type à confirmer',demo:samples().some(x=>x.name===f.name)});
  });
  render();
}
function question(text){
  const q=text.toLowerCase();
  const i=[/prix|révis|tarif|4\.2/,/quantit|tolér|article 9/,/retard|pénal|8\.[12]/].findIndex(r=>r.test(q));
  chat.push([text,i]);
  render();
  $('#question input').focus();
}
document.addEventListener('click',event=>{
  const el=event.target.closest('[data-do]');
  if(!el)return;
  const [action,v]=el.dataset.do.split(':'),i=Number(v);
  switch(action){
    case 'close':$('dialog').close();return;
    case 'methods':return modal('Méthode de calcul',`<p>La période correspond à la date de facture. Les graphiques sélectionnent des dossiers entiers et conservent tous leurs écarts.</p><p>Montant des écarts = somme des impacts HT de prix et quantité. Le montant à risque retient les dossiers à risque élevé. Ces montants excluent les pénalités.</p><p>Les pénalités indiquent le taux maximal calculé parmi les dossiers sélectionnés. L’assiette HT livrée en retard reste à confirmer.</p><p>Champs incertains = champs au statut « uncertain » divisés par tous les champs avec statut des trois pièces. Dans les simulations, ces effectifs sont fictifs.</p><p>Les lignes SIM sont des données simulées pour la maquette. Le dossier ${R.dossier_id} provient du profil local des services sur PDF synthétiques.</p>`);
    case 'row':{
      const r=rows.find(x=>x.id===v);
      if(!r.simulated)return go(1);
      return modal(r.id+' · '+r.supplier,info('Données simulées pour la maquette')+`<p>${date(r.date)} · ${statusBadge(r.status)} · ${riskBadge(r.risk)}</p><h3>${euro(r.amount)} d’écarts HT</h3>${kinds.map((t,j)=>`<article>${t} · ${r.types[j]}</article>`).join('')}<p>Taux de pénalité · ${r.penalty?num(r.penalty/100)+' %':'—'}</p><p>${r.uncertain} champs incertains sur ${r.fields}</p>`);
    }
    case 'reset':Object.keys(state).forEach(k=>state[k]='all');break;
    case 'supplier':case 'type':case 'status':state[action]=state[action]===v?'all':v;break;
    case 'paper':modal(titles[i]+' · '+numbers[i],preview(i,refs[i].evidence.bbox));return centerProof();
    case 'find':finding=i;evidence=0;return go(3);
    case 'zoom':zoom=!zoom;el.innerHTML=icon(3)+(zoom?'Page entière':'Agrandir');centerProof();return;
    case 'proof':evidence=i;break;
    case 'print':return window.print();
    case 'sample':imports.splice(0,imports.length,...samples().map(x=>({...x,demo:true})));break;
    case 'clear':imports.length=0;break;
    case 'save':{
      const fields=getFields();
      const changed=fields.filter((f,j)=>Object.hasOwn(edits,reviewDoc+'-'+j)&&edits[reviewDoc+'-'+j]!==String(f.value));
      changed.forEach(f=>{
        const target=f.name,label=f.name.split(' · ').at(-1);
        if(!proposals.some(p=>p.target===target))proposals.unshift({label,target,fromReview:true});
      });
      return notify(changed.length?'Revue conservée. Libellés à examiner dans Apprentissage.':'Aucune modification sur ce document.');
    }
    case 'ask':return question(el.textContent);
    case 'approve':case 'reject':proposals[i].status=action==='approve'?'Validé':'Refusé';break;
    case 'capture':captured=!captured;break;
    case 'br':reviewDoc=2;selectedField=0;return go(7);
    default:return;
  }
  render();
  if(el.isConnected===false)Array.from(document.querySelectorAll('button')).find(b=>b.dataset.do===el.dataset.do)?.focus({preventScroll:true});
});
document.addEventListener('change',({target:t})=>{
  if(Object.hasOwn(state,t.id)){state[t.id]=t.value;render();$('#'+t.id).focus();}
  if(t.id==='document'){reviewDoc=Number(t.value);selectedField=0;render();$('#document').focus();}
  if(t.id==='pdfs')loadFiles(t.files);
  if(t.hasAttribute('data-mask'))t.parentElement.nextElementSibling.textContent=t.checked?'['+t.parentElement.textContent.toUpperCase()+']':['N. Exemple','06 00 00 00 00','exemple@demo.invalid','ID-EXEMPLE'][t.dataset.mask];
});
document.addEventListener('focusin',({target:t})=>{
  if(!t.hasAttribute('data-field'))return;
  selectedField=Number(t.dataset.field);
  $('.viewport').outerHTML=preview(reviewDoc,getFields()[selectedField].evidence.bbox);
  centerProof();
});
document.addEventListener('input',({target:t})=>{
  if(t.hasAttribute('data-field'))edits[reviewDoc+'-'+t.dataset.field]=t.value;
  if(page===13)calculate();
});
document.addEventListener('submit',e=>{
  e.preventDefault();
  const form=e.target,d=Object.fromEntries(new FormData(form));
  if(form.id==='decision'){
    if(!d.reason.trim()){
      form.elements.reason.focus();
      return notify('Le motif est obligatoire.');
    }
    journal.unshift({...d,time:new Date().toLocaleString('fr-FR')});
    render();notify('Avis enregistré dans le journal de cette session.');
  }
  if(form.id==='question'&&d.query.trim())question(d.query.trim());
  if(form.id==='learn'&&d.label.trim()){
    proposals.unshift({...d,target:$('#target').selectedOptions[0].text});
    render();
  }
  if(form.id==='erp'){
    $('#mapping').innerHTML=`<p>${badge('Simulation · '+$('#connector').value)}</p><h3>${$('#format').value==='fx'?'Factur-X':'UBL'} → ${$('#connector').value}</h3><article>Facture · ${numbers[0]}</article><article>Fournisseur · ${R.supplier_name}</article><article>Total TTC · ${num(inv.totals.total_incl_tax.value)} €</article>Validation humaine requise avant transfert.`;
  }
});
for(const type of ['drop','dragover','dragleave'])document.addEventListener(type,e=>{
  e.preventDefault();
  const zone=e.target.closest('#drop');
  if(!zone)return;
  zone.classList.toggle('over',type==='dragover');
  if(type==='drop')loadFiles(e.dataTransfer.files);
});
window.addEventListener('hashchange',route);
route();
