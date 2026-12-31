function setTime(now, set){
  const sec = now.getSeconds() + now.getMilliseconds()/1000
  const min = now.getMinutes() + sec/60
  const hr = now.getHours() + min/60
  return {
    hour: -.48 + (hr%12*tau/12 + .48)*set,
    minute: .4 + (min*tau/60 + tau - .4)*set,
    second: pi + (sec*tau/60 + tau)*set,
    day: (hr-12)*tau/24
  }
}
function autoWind(dt){
  const step = Math.min(winding, dt*1.4, dt*6*winding)
  turns += step
  winding -= step
  const speed = Math.abs(
    1.827*cos(run*1.45) + .841*cos(run*2.9)
  )
  const gain = .026*speed*(1-charge)
  const loss = .015*charge
  charge += step*.27 + dt*rate*(gain-loss)
  charge = Math.min(1, Math.max(0, charge))
}
