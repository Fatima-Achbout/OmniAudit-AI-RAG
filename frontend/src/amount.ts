// Présentation uniquement. Conserver toutes les décimales significatives des prix unitaires.
export function displayAmount(value: string, currency: string | null = 'EUR') {
  const parts = /^(-?)(\d+)(?:\.(\d+))?$/.exec(value)
  if (!parts) return value
  const [, sign, integer, fraction = ''] = parts
  const grouped = integer.replace(/\B(?=(\d{3})+(?!\d))/g, '\u202f')
  const unit = currency === 'EUR' ? '€' : currency
  return sign + grouped + ',' + fraction.padEnd(2, '0') + (unit ? '\u00a0' + unit : '')
}
