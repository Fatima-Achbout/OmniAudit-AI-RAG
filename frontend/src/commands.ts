export const visions = [
  ['import','Importer quatre PDF','Import'],
  ['revue','Espace de revue','Revue'],
  ['contrat','Demander au contrat','Contrat'],
  ['confidentialite','Confidentialité et souveraineté','Confidentialité'],
  ['apprentissage','Boucle d’apprentissage','Apprentissage'],
  ['mobile','Capture mobile du bon de réception','Mobile'],
  ['erp','Factur-X, UBL et ERP','ERP'],
  ['roi','Simulateur de ROI','ROI']
] as const
export type Command = readonly [string,string]
export function normalize(text:string){
  return text.normalize('NFD').replace(/\p{M}/gu,'').toLowerCase().trim()
}
export function matches(list:Command[],query:string) {
  const words=normalize(query).split(/\s+/)
  return list.filter(([url,name])=>words.every(word=>normalize(name+' '+url).includes(word)))
}
