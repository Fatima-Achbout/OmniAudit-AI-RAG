// Hypothèses en centièmes. Un seul arrondi au centime pour la valorisation annuelle.
export function estimate(values:string[]){
  if(values.length!==5||values.some((v,i)=>!(i===0?/^\d{1,7}$/:/^\d{1,7}([.,]\d{1,2})?$/).test(v.trim())))return null
  const [volume,minutes,hourly,annual,setup]=values.map(value=>{
    const [whole,fraction='']=value.trim().replace(',','.').split('.')
    return BigInt(whole+fraction.padEnd(2,'0'))
  })
  const time=volume*minutes*12n
  const gross=(time*hourly+300000n)/600000n
  const cost=annual+setup
  const net=gross-cost
  if(gross>BigInt(Number.MAX_SAFE_INTEGER))return null
  return {hours:Number(time)/600000,gross:Number(gross),cost:Number(cost),net:Number(net),
    roi:cost===0n?null:Number(net)*100/Number(cost)}
}
