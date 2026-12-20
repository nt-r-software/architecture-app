/* Música de fondo para concentrarse, generada en el navegador con Web Audio
   (sin archivos ni derechos). Musica.pon('lluvia'|'marron'|'lofi'|'piano'|'no'), Musica.vol(0..1). */
const Musica = (() => {
  let ctx = null, salida = null, duck = null, tipo = 'no', volumen = .5, nodos = [], timers = [];
  const TIPOS = {no: 'Sin música', lluvia: 'Lluvia', marron: 'Ruido marrón', lofi: 'Lo-fi suave', piano: 'Piano tranquilo'};
  const ruido = (color, seg = 4) => {
    const n = ctx.sampleRate * seg, b = ctx.createBuffer(1, n, ctx.sampleRate), d = b.getChannelData(0);
    let last = 0, b0 = 0, b1 = 0, b2 = 0;
    for (let i = 0; i < n; i++) {const w = Math.random() * 2 - 1;
      if (color === 'marron') {last = (last + .02 * w) / 1.02; d[i] = last * 3.5}
      else if (color === 'rosa') {b0 = .99765 * b0 + w * .099046; b1 = .963 * b1 + w * .2965164; b2 = .57 * b2 + w * 1.0526913; d[i] = (b0 + b1 + b2 + w * .1848) * .11}
      else d[i] = w}
    const s = ctx.createBufferSource(); s.buffer = b; s.loop = true; return s;
  };
  const filtro = (tipoF, f, q = .7) => {const x = ctx.createBiquadFilter(); x.type = tipoF; x.frequency.value = f; x.Q.value = q; return x};
  const g = v => {const x = ctx.createGain(); x.gain.value = v; return x};
  const cadena = (...ns) => {for (let i = 0; i < ns.length - 1; i++) ns[i].connect(ns[i + 1]); nodos.push(...ns); return ns[0]};
  const nota = (f, t, dur, vol, forma = 'sine', dest = salida) => {
    const o = ctx.createOscillator(), e = ctx.createGain(); o.type = forma; o.frequency.value = f;
    e.gain.setValueAtTime(0, t); e.gain.linearRampToValueAtTime(vol, t + .04); e.gain.exponentialRampToValueAtTime(.0001, t + dur);
    o.connect(e).connect(dest); o.start(t); o.stop(t + dur + .05);
  };
  const hz = m => 440 * Math.pow(2, (m - 69) / 12);
  const montar = {
    lluvia(){
      const a = ruido('rosa'); cadena(a, filtro('highpass', 500), filtro('lowpass', 7000), g(.55), salida); a.start();
      const b = ruido('marron'); cadena(b, filtro('lowpass', 400), g(.35), salida); b.start();
    },
    marron(){const a = ruido('marron'); cadena(a, filtro('lowpass', 800), g(.7), salida); a.start()},
    lofi(){
      const pad = g(.9), lp = filtro('lowpass', 1400); cadena(pad, lp, salida);
      const cr = ruido('blanco', 2); cadena(cr, filtro('highpass', 3000), g(.012), salida); cr.start();
      const acordes = [[60, 64, 67, 71], [57, 60, 64, 67], [62, 65, 69, 72], [55, 59, 62, 65]]; let k = 0, beat = 0;
      const compas = () => {const t = ctx.currentTime + .05, ac = acordes[k++ % acordes.length];
        ac.forEach((m, j) => nota(hz(m - 12), t + j * .02, 3.2, .05, 'triangle', pad));
        nota(hz(ac[0] - 24), t, 1.6, .09, 'sine', pad)};
      const golpe = () => {const t = ctx.currentTime + .02, b = beat++ % 4;
        if (b === 0 || b === 2) {const o = ctx.createOscillator(), e = ctx.createGain(); o.frequency.setValueAtTime(110, t); o.frequency.exponentialRampToValueAtTime(40, t + .25); e.gain.setValueAtTime(.35, t); e.gain.exponentialRampToValueAtTime(.001, t + .3); o.connect(e).connect(salida); o.start(t); o.stop(t + .35)}
        const h = ruido('blanco', .2), he = ctx.createGain(), hf = filtro('highpass', 7000); h.loop = false; he.gain.setValueAtTime(b % 2 ? .05 : .025, t); he.gain.exponentialRampToValueAtTime(.001, t + .06); h.connect(hf).connect(he).connect(salida); h.start(t); h.stop(t + .1)};
      compas(); golpe(); timers.push(setInterval(compas, 3200), setInterval(golpe, 800));
    },
    piano(){
      const del = ctx.createDelay(); del.delayTime.value = .38; const fb = g(.32), mez = g(.9); del.connect(fb).connect(del); del.connect(mez).connect(salida); nodos.push(del, fb, mez);
      const esc = [60, 62, 64, 67, 69, 72, 74, 76, 79];
      const toca = () => {const t = ctx.currentTime + .05, m = esc[Math.floor(Math.random() * esc.length)];
        [salida, del].forEach(d => {nota(hz(m), t, 2.8, .09, 'sine', d); nota(hz(m + 12), t, 1.2, .015, 'triangle', d)});
        if (Math.random() < .3) nota(hz(m - 12), t, 3.5, .05, 'sine', salida)};
      const sig = () => {toca(); timers.push(setTimeout(sig, 600 + Math.random() * 1100))}; sig();
    }
  };
  function para(){timers.forEach(t => {clearInterval(t); clearTimeout(t)}); timers = []; nodos.forEach(n => {try {n.stop && n.stop()} catch (e) {} try {n.disconnect()} catch (e) {}}); nodos = []}
  function pon(t){
    tipo = t || 'no'; para();
    if (tipo === 'no') return;
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
    if (!ctx) {ctx = new AC(); duck = ctx.createGain(); duck.connect(ctx.destination); salida = ctx.createGain(); salida.connect(duck)}
    if (ctx.state === 'suspended') ctx.resume();
    salida.gain.value = volumen * .6;
    try {montar[tipo]()} catch (e) {console.warn('música', e)}
  }
  return {
    TIPOS, pon, para: () => {para(); tipo = 'no'},
    tipo: () => tipo, sonando: () => tipo !== 'no' && !!ctx && ctx.state === 'running',
    vol(v){volumen = v; if (salida) salida.gain.value = v * .6},
    bajito(si){if (duck) duck.gain.setTargetAtTime(si ? .35 : 1, ctx.currentTime, .3)},
    pausa(){if (ctx) ctx.suspend()}, sigue(){if (ctx) ctx.resume()}, pausada: () => !ctx || ctx.state !== 'running'
  };
})();
