/* Lumi, la mini profe: una bolita con ojitos que explica en voz alta (Web Speech API, español),
   con subtítulos; pregunta si ha quedado claro, hace minipreguntas, escucha por el micro,
   propone descansos y cambia de cara según cómo vayas. Personaje original del lab. */
const Profe = (() => {
  const LSK = 'arqui-pc:profe';
  const P = Object.assign({voz: true, min: false, vel: 1, vozNom: '', quiz: true, estilo: 'animada'}, JSON.parse(localStorage.getItem(LSK) || '{}'));
  const guarda = () => localStorage.setItem(LSK, JSON.stringify(P));
  const al = a => a[Math.floor(Math.random() * a.length)];
  const mezcla = a => a.map(x => [Math.random(), x]).sort((a, b) => a[0] - b[0]).map(x => x[1]);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  const TTS = 'speechSynthesis' in window;
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  let on = false, saludando = false, touring = false, tourPend = null, ultimoTour = null, pendiente = null, el = null, frases = [], idx = 0, fin = null, gen = 0, actual = null, intentos = 0, saludada = false, safety = null;
  let animo = 1, xp = () => {}, ultimaAct = Date.now(), avisoParada = false, inicioSesion = Date.now(), enDescanso = false, tDesc = null, conceptos = 0;
  const FR = {
    intro: ['¡Vamos con esta, cariño!', 'Mira qué cosa más chula te traigo.', 'Respira, que vamos poquito a poco.', '¡Allá vamos, bonita!', 'Esta te va a gustar, ya verás.', 'Ponte cómoda, que te lo cuento.', 'A ver, a ver… ¡esta es importante!'],
    introCansada: ['Despacito y con calma, ¿vale?', 'Sin prisa. Te lo cuento suave.', 'Tranqui, una cosita cada vez.'],
    si: ['¡Genial! Lo estás haciendo de maravilla.', '¡Bien! Qué rápido aprendes.', '¡Eso es! Seguimos.', 'Me encanta cómo vas, de verdad.', '¡Toma ya! Siguiente.'],
    no: ['Tranquila, nos pasa a todas. Te lo cuento de otra forma, más despacito.', 'No pasa nada, cariño. Vamos por partes.', 'Claro que sí, lo vemos más despacio.'],
    no2: 'No te agobies, de verdad. Seguimos y luego lo repasamos: a la segunda se entiende mucho mejor. ¡Confío en ti!',
    bien: ['¡Bien hecho!', '¡Toma ya, correcta!', '¡Eso es, crack!', '¡Perfecta!', '¡Olé tú!'],
    mal: ['Casi, cariño. Mira:', 'No pasa nada, de los fallos se aprende. Fíjate:', 'Uy, por poquito. Te cuento:'],
    gancho: ['¡Atención, que esto mola mucho!', 'Vale, vale, vale… ¡mira esto!', '¿Preparada? ¡Tres, dos, uno… vamos!', '¡Ojo, que viene una de las buenas!', 'Esto te lo van a preguntar seguro. ¡Apunta!'],
    puente: ['¿Y sabes qué?', 'Y ahora viene lo bueno…', 'Pero espera, que hay más.', 'Y aquí está el truco:', 'Agárrate, que sigue.'],
    reac: [['¡Sigue!', '¡Ah, vale!', '¿Y luego?', '🤯 ¡Hala!'], ['¡Dale!', '¡Mola!', '¿Y qué más?', '👀 Cuenta'], ['¡Siguiente!', '¡Entendido!', '¿Y eso?', '🔥 ¡Vamos!']],
    cosquillas: ['¡Jiji, me haces cosquillas!', '¡Hola, hola! Aquí sigo contigo.', '¿Me das un abrazo? Venga, seguimos.', '¡Ay! Qué susto. ¡Jiji!']
  };
  const SG = typeof SIGLAS !== 'undefined' ? SIGLAS : {};
  const SGRE = new RegExp('(^|[^\\wÀ-ÿ-])(' + Object.keys(SG).sort((a, b) => b.length - a.length).join('|') + ')(?![\\wÀ-ÿ-])', 'g');
  const limpia = s => String(s || '').replace(/`/g, '').replace(/\s+/g, ' ').trim();
  const expande = (s, vistas) => limpia(s).replace(SGRE, (m, a, k) => {if (vistas.has(k)) return m; vistas.add(k); return `${a}${k} (${SG[k][0]})`});
  const trocea = s => limpia(s).split(/(?<=[.!?…:;])\s+(?=[A-ZÁÉÍÓÚÑ¿¡"«(0-9])/).filter(Boolean);
  const siglasDe = s => {const r = []; String(s).replace(SGRE, (m, a, k) => {if (!r.includes(k)) r.push(k)}); return r};
  const palabrasDe = s => {const t = ' ' + String(s).toLowerCase() + ' '; return (typeof GLOSARIO !== 'undefined' ? GLOSARIO : []).filter(g => g.t.length > 2 && !SG[g.t] && new RegExp('[^\\wÀ-ÿ]' + g.t.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?:e?s)?[^\\wÀ-ÿ]').test(t)).slice(0, 3)};

  /* ---- Voz: preferimos las voces "naturales" (neuronales) que traen Edge y Chrome ---- */
  let voces = [], vozES = null;
  const nota = v => (/natural|neural|online/i.test(v.name) ? 100 : 0) + (/google/i.test(v.name) ? 40 : 0) + (/es[-_]ES/i.test(v.lang) ? 20 : /es[-_](MX|US|419)/i.test(v.lang) ? 10 : 0) + (/(elvira|ximena|dalia|helena|lucia|lucía|laura|monica|mónica|paulina|abril|irene|triana|vera|estrella|sabela|elena|salome)/i.test(v.name) ? 8 : 0);
  const eligeVoz = () => {if (!TTS) return; voces = speechSynthesis.getVoices().filter(v => /^es/i.test(v.lang)).sort((a, b) => nota(b) - nota(a));
    vozES = voces.find(v => v.name === P.vozNom) || voces[0] || null; if (el) pintaVoces()};
  if (TTS) {eligeVoz(); speechSynthesis.onvoiceschanged = eligeVoz}
  const natural = () => !!vozES && /natural|neural|online/i.test(vozES.name);
  const ESTILOS = {animada: {n: '🎉 Animada', r: 1.13, p: 1.22, v: .16}, normal: {n: '🙂 Normal', r: 1, p: 1.05, v: .05}, suave: {n: '🌙 Suave', r: .92, p: 1, v: 0}};
  const est = () => ESTILOS[P.estilo] || ESTILOS.animada;
  /* ---- Efectos de sonido (Web Audio, sin archivos) ---- */
  let actx = null;
  function sfx(tipo){
    if (P.estilo === 'suave') return;
    try {const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return; actx = actx || new AC(); if (actx.state === 'suspended') actx.resume();
      const t = actx.currentTime, tono = (f1, f2, d, v, forma = 'sine', t0 = 0) => {const o = actx.createOscillator(), g = actx.createGain(); o.type = forma; o.frequency.setValueAtTime(f1, t + t0); o.frequency.exponentialRampToValueAtTime(f2, t + t0 + d); g.gain.setValueAtTime(v, t + t0); g.gain.exponentialRampToValueAtTime(.001, t + t0 + d); o.connect(g).connect(actx.destination); o.start(t + t0); o.stop(t + t0 + d + .02)};
      if (tipo === 'pop') tono(420, 900, .09, .12);
      else if (tipo === 'ding') {tono(880, 880, .25, .1, 'triangle'); tono(1320, 1320, .35, .09, 'triangle', .1)}
      else if (tipo === 'boing') tono(180, 620, .28, .14, 'sine');
      else if (tipo === 'ups') {tono(500, 260, .22, .1, 'triangle'); tono(330, 180, .3, .08, 'triangle', .14)}
      else if (tipo === 'whoosh') {const n = actx.createBufferSource(), b = actx.createBuffer(1, actx.sampleRate * .35, actx.sampleRate), d = b.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / d.length); n.buffer = b; const f = actx.createBiquadFilter(); f.type = 'bandpass'; f.frequency.setValueAtTime(400, t); f.frequency.exponentialRampToValueAtTime(3000, t + .3); const g = actx.createGain(); g.gain.value = .08; n.connect(f).connect(g).connect(actx.destination); n.start(t)}
    } catch (e) {}
  }

  function monta(){
    if (el) return;
    el = document.createElement('div'); el.id = 'profe'; el.setAttribute('aria-live', 'polite');
    el.innerHTML = `<div class="pf-bur"><div class="pf-txt"></div><div class="pf-bts"></div>
      <div class="pf-ctl"><button data-pf="pausa" title="Pausar o seguir">⏸</button><button data-pf="rep" title="Explícame otra vez lo que tengo delante">▶ Explícame</button>${SR ? '<button data-pf="mic" title="Háblame: di sí, no, repite, siguiente o pregúntame">🎤 Háblame</button>' : ''}<button data-pf="quiz" title="Que te haga una pregunta">❓ Pregúntame</button>
        <button data-pf="tour" title="Que Lumi te enseñe esta página">🗺️ Esta página</button><button data-pf="ajustes" title="Voz, estilo y velocidad">⚙ Voz</button><button data-pf="min" title="Esconder el bocadillo">–</button>
        <span class="pf-mas"><button data-pf="estilo" title="Estilo de voz"></button><button data-pf="voz" title="Voz sí o no"></button><button data-pf="vel" title="Velocidad"></button><select data-pf="voces" title="Elegir voz" aria-label="Elegir voz"></select></span></div></div>
      <button class="pf-bola" data-pf="bola" aria-label="Lumi, tu mini profe. Tócala">
        <svg viewBox="0 0 120 120" aria-hidden="true"><defs><radialGradient id="pfg" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#ffd1ec"/><stop offset=".55" stop-color="#ff7ac3"/><stop offset="1" stop-color="#a55cff"/></radialGradient></defs>
        <ellipse class="pf-sombra" cx="60" cy="114" rx="30" ry="5" fill="#0002"/>
        <g class="pf-cuerpo"><circle cx="60" cy="60" r="48" fill="url(#pfg)"/><path d="M52 14 q8 -12 14 0" stroke="#a55cff" stroke-width="5" fill="none" stroke-linecap="round"/>
        <ellipse cx="34" cy="72" rx="9" ry="5" fill="#ff4f9a" opacity=".45" class="pf-mof"/><ellipse cx="86" cy="72" rx="9" ry="5" fill="#ff4f9a" opacity=".45" class="pf-mof"/>
        <g class="pf-ojos"><g class="pf-ojo"><ellipse cx="44" cy="54" rx="11" ry="13" fill="#fff"/><circle class="pf-pup" cx="46" cy="56" r="6.5" fill="#22163b"/><circle cx="48" cy="52" r="2.3" fill="#fff"/></g>
        <g class="pf-ojo"><ellipse cx="76" cy="54" rx="11" ry="13" fill="#fff"/><circle class="pf-pup" cx="78" cy="56" r="6.5" fill="#22163b"/><circle cx="80" cy="52" r="2.3" fill="#fff"/></g></g>
        <g class="pf-feliz" fill="none" stroke="#22163b" stroke-width="4.5" stroke-linecap="round"><path d="M34 58 q10 -12 20 0"/><path d="M66 58 q10 -12 20 0"/></g>
        <g class="pf-pena" fill="none" stroke="#22163b" stroke-width="4" stroke-linecap="round"><path d="M33 46 l16 -6"/><path d="M87 46 l-16 -6"/></g>
        <ellipse class="pf-boca" cx="60" cy="80" rx="8" ry="4" fill="#7a1747"/><path class="pf-sonrisa" d="M48 78 q12 12 24 0" fill="#7a1747"/>
        <g class="pf-zz" fill="#a55cff" font-family="system-ui" font-weight="900"><text x="96" y="22" font-size="14">z</text><text x="106" y="10" font-size="10">z</text></g></g></svg></button>`;
    document.body.appendChild(el);
    el.addEventListener('click', e => {const b = e.target.closest('[data-pf]'); if (!b || b.tagName === 'SELECT') return; const k = b.dataset.pf; toque();
      if (k === 'bola') {if (P.min) {P.min = false; guarda(); pintaCtl(); if (!saludada) saluda(); else if (actual) explica(actual, true)} else cosquillas()}
      else if (k === 'min') {P.min = true; guarda(); pintaCtl(); if (TTS) speechSynthesis.cancel(); gen++; boca(false)}
      else if (k === 'pausa') {if (!TTS) return; if (speechSynthesis.paused) {speechSynthesis.resume(); b.textContent = '⏸'} else if (speechSynthesis.speaking) {speechSynthesis.pause(); b.textContent = '▶'}}
      else if (k === 'rep') {if (actual) explica(actual, true); else habla([{t: 'Abre una lección, un paso de «Cómo funciona», una pantalla o una palabra del glosario, y te la explico.'}], null)}
      else if (k === 'mic') escucha()
      else if (k === 'quiz') miniQuiz(actual && actual.tema, actual && actual.qid, () => actual ? pregunta(actual) : null)
      else if (k === 'voz') {P.voz = !P.voz; guarda(); if (!P.voz && TTS) speechSynthesis.cancel(); pintaCtl()}
      else if (k === 'tour') {if (ultimoTour && ultimoTour.pasos.length) hazTour(ultimoTour); else habla([{t: 'Aquí no hay mucho que enseñar. ¡Abre un tema y te lo cuento!'}], null)}
      else if (k === 'ajustes') el.classList.toggle('ajustes')
      else if (k === 'estilo') {const ks = Object.keys(ESTILOS); P.estilo = ks[(ks.indexOf(P.estilo) + 1) % ks.length]; guarda(); pintaCtl(); habla([{t: P.estilo === 'animada' ? '¡Modo animado activado! ¡Vamos con todo!' : P.estilo === 'suave' ? 'Vale, ahora hablo más suave y tranquila.' : 'Perfecto, voz normal.'}], () => actual ? explica(actual, true) : null)}
      else if (k === 'vel') {P.vel = P.vel === 1 ? .9 : P.vel === .9 ? 1.1 : 1; guarda(); pintaCtl()}});
    el.querySelector('[data-pf=voces]').onchange = e => {P.vozNom = e.target.value; guarda(); eligeVoz(); habla([{t: '¡Hola! ¿Te gusta más esta voz? Venga, te lo explico con ella.'}], () => actual ? explica(actual, true) : null)};
    addEventListener('pointermove', e => {if (!on || !el) return; const r = el.querySelector('.pf-bola').getBoundingClientRect(), dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2), d = Math.hypot(dx, dy) || 1;
      el.querySelectorAll('.pf-pup').forEach(p => p.style.transform = `translate(${(dx / d * 3).toFixed(1)}px,${(dy / d * 3).toFixed(1)}px)`)}, {passive: true});
    ['pointerdown', 'keydown'].forEach(ev => addEventListener(ev, toque, {passive: true}));
    setInterval(vigila, 20000);
    pintaCtl(); pintaVoces();
  }
  function pintaVoces(){const s = el && el.querySelector('[data-pf=voces]'); if (!s) return; s.hidden = !TTS || !voces.length;
    s.innerHTML = voces.map(v => `<option value="${esc(v.name)}" ${vozES && v.name === vozES.name ? 'selected' : ''}>${/natural|neural|online/i.test(v.name) ? '★ ' : ''}${esc(v.name.replace(/^Microsoft |^Google /, '').replace(/ Online \(Natural\)| - .*$/, ''))} (${esc(v.lang)})</option>`).join('')}
  function pintaCtl(){if (!el) return; el.classList.toggle('min', P.min); el.querySelector('[data-pf=estilo]').textContent = est().n; el.querySelector('[data-pf=voz]').textContent = P.voz ? '🔊 Voz' : '🔇 Sin voz'; el.querySelector('[data-pf=vel]').textContent = P.vel === 1 ? '🐢 Normal' : P.vel < 1 ? '🐢 Despacio' : '🐇 Rápido'}
  const cara = c => {if (!el) return; el.classList.remove('feliz', 'pena', 'sueno', 'salta'); if (c) {void el.offsetWidth; el.classList.add(...c.split(' ')); if (/salta/.test(c)) sfx('boing'); else if (/pena/.test(c)) sfx('ups')}};
  const boca = si => {if (el) el.classList.toggle('habla', si); if (window.Musica) Musica.bajito(si)};
  function toque(){ultimaAct = Date.now(); if (avisoParada) {avisoParada = false; cara('')}}
  function cosquillas(){cara('feliz salta'); habla([{t: al(FR.cosquillas)}], () => {cara(''); if (actual) pregunta(actual)})}

  // frases: [{t, antes?}] ; alAcabar: función
  function habla(lista, alAcabar){
    gen++; const mi = gen; if (TTS) speechSynthesis.cancel(); clearTimeout(safety);
    frases = lista.filter(f => f && f.t); idx = 0; fin = alAcabar;
    const txt = el.querySelector('.pf-txt'); txt.innerHTML = frases.map((f, i) => `<span data-i="${i}">${esc(f.t)} </span>`).join('');
    el.querySelector('.pf-bts').innerHTML = ''; const pb = el.querySelector('[data-pf=pausa]'); if (pb) pb.textContent = '⏸';
    const sig = () => {
      if (mi !== gen) return;
      if (idx >= frases.length) {boca(false); const f = fin; fin = null; if (f) f(); else if (actual && !enDescanso) botones([{t: '▶ Explícame esto', cl: 'si', f: () => explica(actual, true)}]); return}
      const f = frases[idx]; txt.querySelectorAll('span').forEach((s, i) => s.classList.toggle('on', i === idx));
      const sp = txt.querySelector(`[data-i="${idx}"]`); if (sp) txt.scrollTop = Math.max(0, sp.offsetTop - txt.offsetTop - 20);
      if (f.antes) try {f.antes()} catch (e) {}
      idx++;
      if (P.voz && TTS && !P.min) {
        const u = new SpeechSynthesisUtterance(f.t); u.lang = vozES ? vozES.lang : 'es-ES'; if (vozES) u.voice = vozES;
        // un poco de variación en cada frase para que suene menos a robot (las voces naturales no lo necesitan)
        const pregunta = /\?\s*$/.test(f.t), exclama = /!\s*$/.test(f.t);
        // estilo "animada": más rápida y con subidas y bajadas de tono, como en los vídeos de YouTube
        const E = est(), corta = f.t.length < 45;
        u.rate = Math.min(1.6, P.vel * animo * (E.r + (Math.random() - .5) * E.v * .6 + (corta && E.v ? .06 : 0)));
        u.pitch = Math.min(2, Math.max(.6, E.p + (Math.random() - .5) * E.v * 2 + (exclama ? E.v * 1.4 : 0) + (pregunta ? E.v : 0)));
        u.onstart = () => boca(true); u.onend = () => {clearTimeout(safety); boca(false); setTimeout(sig, /[.!?…]$/.test(f.t) ? 330 : 160)}; u.onerror = u.onend;
        clearTimeout(safety); safety = setTimeout(() => {if (mi === gen && !speechSynthesis.paused) u.onend()}, 2500 + f.t.length * 95 / P.vel);
        speechSynthesis.speak(u);
      } else {boca(true); setTimeout(() => {boca(false); sig()}, P.voz && !P.min ? 400 : Math.min(2600, 500 + f.t.length * 25))}
    };
    sig();
  }
  function botones(bs, col){const c = el.querySelector('.pf-bts'); c.classList.toggle('col', !!col); c.innerHTML = bs.map((b, i) => `<button class="${b.cl || ''}" data-b="${i}">${esc(b.t)}</button>`).join(''); c.querySelectorAll('[data-b]').forEach(x => x.onclick = () => {toque(); sfx('pop'); bs[+x.dataset.b].f()})}
  // explicación a trocitos: después de cada trozo, tú tocas para que siga
  function aTrozos(lista, alAcabar){
    if (P.estilo !== 'animada' || lista.length <= 3) return habla(lista, alAcabar);
    const trozos = []; for (let i = 0; i < lista.length; i += 2) trozos.push(lista.slice(i, i + 2));
    const va = k => habla(k ? [{t: al(FR.puente)}, ...trozos[k]] : trozos[k], () => {
      if (k === trozos.length - 1) return alAcabar && alAcabar();
      const r = al(FR.reac); botones(r.map((t, j) => ({t, cl: j ? '' : 'si', f: () => {sfx('whoosh'); if (/🤯|🔥|👀/.test(t)) cara('feliz salta'); va(k + 1)}})));
    });
    va(0);
  }

  /* ---- Señalar con flecha y foco lo que está explicando ---- */
  let foco = null, flecha = null, objetivo = null, raf = 0;
  function senala(sel){
    const t = typeof sel === 'string' ? document.querySelector(sel) : sel;
    if (!t || !t.getClientRects().length) return quita();
    if (!foco) {foco = document.createElement('div'); foco.className = 'pf-foco'; flecha = document.createElement('div'); flecha.className = 'pf-flecha';
      flecha.innerHTML = '<svg viewBox="0 0 60 80" aria-hidden="true"><path d="M30 76 L6 46 H20 V4 H40 V46 H54 Z" fill="#ff3d7f" stroke="#fff" stroke-width="4" stroke-linejoin="round"/></svg>';
      document.body.append(foco, flecha)}
    objetivo = t; const movil = innerWidth <= 820;
    t.style.scrollMarginTop = movil ? '120px' : '90px';
    const r = t.getBoundingClientRect(); if (r.top < 70 || r.bottom > innerHeight * (movil ? .55 : .8)) t.scrollIntoView({block: movil ? 'start' : 'center', behavior: 'smooth'});
    foco.hidden = flecha.hidden = false; foco.classList.remove('go'); void foco.offsetWidth; foco.classList.add('go'); sfx('pop');
    cancelAnimationFrame(raf); const pos = () => {
      if (!objetivo || !document.contains(objetivo)) return quita();
      const b = objetivo.getBoundingClientRect(), pad = 8;
      Object.assign(foco.style, {left: b.left - pad + 'px', top: b.top - pad + 'px', width: b.width + pad * 2 + 'px', height: Math.min(b.height, innerHeight * .7) + pad * 2 + 'px'});
      const arriba = b.top > 110, x = Math.max(8, Math.min(innerWidth - 60, b.left + Math.min(b.width / 2, 90) - 24));
      Object.assign(flecha.style, {left: x + 'px', top: (arriba ? b.top - pad - 70 : b.bottom + pad + 4) + 'px'}); flecha.classList.toggle('arriba', !arriba);
      raf = requestAnimationFrame(pos)};
    pos();
  }
  function quita(){cancelAnimationFrame(raf); objetivo = null; if (foco) foco.hidden = flecha.hidden = true; document.querySelectorAll('.cl.ve').forEach(c => c.classList.remove('ve'))}

  /* ---- Comandos: lee la explicación de cada línea y la señala ---- */
  // para la voz: «-n tienda = en el namespace…» -> «opción n tienda: en el namespace…»
  const paraVoz = t => limpia(t).replace(/(^|[\s(])--?([a-zA-Z])/g, '$1opción $2').replace(/ = /g, ': ').replace(/ · /g, '. ').replace(/[«»]/g, '');
  function lineasDe(caja){
    const c = typeof caja === 'string' ? document.querySelector(caja) : caja;
    return c ? [...c.querySelectorAll('.cl[data-e]')].slice(0, 6) : [];
  }
  function frasesLineas(cls){
    const n = cls.length;
    return cls.map((c, i) => ({t: (i === 0 ? (n > 1 ? 'Primera línea. ' : 'Esta línea. ') : i === n - 1 ? 'Y la última. ' : al(['Ahora esta. ', 'Siguiente. ', 'Y esta otra. '])) + paraVoz(c.dataset.e),
      antes: () => {senala(c); c.classList.add('ve')}}));
  }
  function codigo(caja){
    if (!on || enDescanso || !caja) return; const cls = lineasDe(caja);
    if (!cls.length) return habla([{t: 'Este bloque es cortito: cópialo con el botón Copiar y pruébalo en tu editor o en mermaid.live.', antes: () => senala(caja)}], null);
    const o = {titulo: 'Este código', texto: cls.map(c => c.dataset.e).join('. '), frases: [
      {t: al(['¡Vamos con este código, línea a línea!', 'Te lo cuento línea por línea, ¿vale?', '¡Venga! Te explico qué hace cada línea.']), antes: () => senala(caja)},
      ...frasesLineas(cls), {t: 'Debajo de cada línea tienes la explicación escrita, en amarillo. Y con Copiar te lo llevas a tu editor.', antes: () => senala(caja.querySelector('[data-copy]') || caja)}]};
    explica(o);
  }

  /* ---- Presentar la página en la que estás ---- */
  const TV = JSON.parse(localStorage.getItem(LSK + '-tours') || '{}');
  // la primera vez: tour completo con flechas; después, solo te dice dónde estás
  function pagina(clave, pasos, aviso){
    quita(); actual = null; pendiente = null; pasos = pasos || []; ultimoTour = {clave, pasos: aviso ? [aviso, ...pasos] : pasos};
    const lista = TV[clave] ? (aviso ? [aviso] : []) : ultimoTour.pasos;
    if (!on || P.min || !lista.length) return;
    if (saludando || touring) {tourPend = {clave, pasos: lista}; return}
    touring = true; setTimeout(() => hazTour({clave, pasos: lista}), 60);
  }
  function hazTour(tr){
    touring = true; TV[tr.clave] = 1; localStorage.setItem(LSK + '-tours', JSON.stringify(TV)); cara('feliz');
    habla(tr.pasos.map((p, i) => ({t: (i ? '' : al(['¡Mira! ', '¡A ver, te enseño dónde estamos! ', 'Te hago un tour rapidito. '])) + p.t, antes: () => senala(p.sel)})),
      () => {touring = false; cara(''); siguienteTarea()});
  }
  function siguienteTarea(){
    if (tourPend) {const t = tourPend; tourPend = null; return hazTour(t)}
    const pe = pendiente || actual; pendiente = null;
    if (pe) explica(pe); else {quita(); botones([{t: '¡Vamos allá!', cl: 'si', f: () => {el.querySelector('.pf-bts').innerHTML = ''}}])}
  }

  /* ---- Saludo con "¿cómo estás hoy?" ---- */
  function saluda(){
    saludada = true; saludando = true; cara('feliz salta');
    habla([{t: '¡Hola, Rosi! Soy Lumi, tu mini profe.'}, {t: 'Antes de empezar… ¿cómo te sientes hoy?'}], () => {cara('');
      const sigue = (v, txt, c) => {animo = v; cara(c); habla([{t: txt}, {t: 'Te iré explicando cada cosa y después te preguntaré si ha quedado claro. Puedes tocarme, pedirme que te pregunte, o hablarme con el micro.'}],
        () => {cara(''); saludando = false; siguienteTarea()})};
      botones([{t: '⚡ Con energía', cl: 'si', f: () => sigue(1.05, '¡Qué bien! Pues vamos a darle caña.', 'feliz salta')},
        {t: '🙂 Normal', f: () => sigue(1, 'Perfecto. Vamos a nuestro ritmo.', 'feliz')},
        {t: '😴 Cansada', cl: 'no', f: () => sigue(.92, 'Oh, cariño. Iremos despacito, en ratitos cortos, y te avisaré para descansar. Si quieres menos estímulos, arriba tienes el modo minimalista.', 'sueno')}]);
    });
  }
  // o = {titulo, texto, extra:[], simple:[], si, otraVez, frases?, tema?, qid?}
  function explica(o, repetir){
    if (!on || enDescanso) return; if ((saludando || touring) && !repetir) {pendiente = o; actual = o; return} actual = o; if (!repetir) intentos = 0;
    const vistas = new Set(), S = o.sel || {}; cara(''); quita();
    const intro = animo < 1 || P.estilo === 'suave' ? FR.introCansada : P.estilo === 'animada' && Math.random() < .6 ? FR.gancho : FR.intro;
    const cls = S.code ? lineasDe(S.code) : [];
    const lista = o.frases ? o.frases : [
      {t: al(intro), antes: () => S.antes && senala(S.antes)},
      o.titulo ? {t: expande(o.titulo, vistas) + '.', antes: () => S.titulo && senala(S.titulo)} : null,
      ...trocea(o.texto).map((t, i) => ({t: expande(t, vistas), antes: i ? null : () => S.texto && senala(S.texto)})),
      ...(cls.length ? [{t: al(['Ahora mira este código. Te explico cada línea.', 'Y aquí abajo, el código. ¡Vamos línea a línea!', 'Mira el código. Debajo de cada línea, en amarillo, tienes lo que hace.']), antes: () => S.code && senala(S.code)},
        ...frasesLineas(cls)] : []),
      o.ojo ? {t: expande('Y ojo con esto: ' + o.ojo, vistas), antes: () => S.ojo && senala(S.ojo)} : null,
      ...(o.extra || []).map(t => ({t: expande(t, vistas)}))];
    aTrozos(lista, () => pregunta(o));
  }
  function pregunta(o){
    const q = {t: al(['¿Todo claro, cariño?', '¿Se ha entendido bien?', '¿Lo pillas? Dime la verdad.', '¿Qué tal? ¿Lo tienes?']), antes: () => o.sel && o.sel.boton ? senala(o.sel.boton) : quita()};
    habla([q], () => {botones([
      {t: '¡Sí, todo claro!', cl: 'si', f: () => entendido(o)},
      {t: 'No mucho, otra forma', cl: 'no', f: () => otraForma(o)},
      {t: '💡 Dame un ejemplo', f: () => ejemplo(o)},
      {t: '↺ Repetir', f: () => explica(o, true)}]); if (SR && P.escuchaAuto) escucha()});
  }
  function entendido(o){
    conceptos++; cara('feliz salta');
    const tras = () => {cara(''); o.si && o.si()};
    // cada pocos conceptos, Lumi comprueba con una minipregunta
    if (P.quiz && (o.tema || o.qid) && conceptos % 2 === 0) habla([{t: al(FR.si)}, {t: 'A ver si te la sé pillar… ¡minipregunta!'}], () => miniQuiz(o.tema, o.qid, tras));
    else habla([{t: al(FR.si)}], tras);
  }
  function ejemplo(o){
    const vistas = new Set(), base = limpia([o.titulo, o.texto].join('. ')), ws = palabrasDe(base), lista = [];
    if (o.ejemplo) lista.push({t: 'Por ejemplo: ' + expande(o.ejemplo, vistas)});
    ws.forEach(g => lista.push({t: expande(`Piensa en «${g.t}». Por ejemplo: ${g.ej}`, vistas)}));
    siglasDe(base).slice(0, 2).forEach(k => lista.push({t: `Y cuando veas ${k}, acuérdate: ${SG[k][0]}.`}));
    if (!lista.length) lista.push({t: 'Imagínatelo en el trabajo: te llega un aviso, abres esto y sabes exactamente qué mirar. Para eso sirve.'});
    habla([{t: '¡Claro! Un ejemplo.'}, ...lista], () => pregunta(o));
  }
  function otraForma(o){
    intentos++; cara('pena');
    if (intentos > 1) {habla([{t: FR.no2}], () => botones([{t: 'Vale, seguimos', cl: 'si', f: () => {cara(''); o.otraVez ? o.otraVez() : o.si && o.si()}}, {t: '↺ Una vez más', f: () => explica(o, true)}])); return}
    const vistas = new Set(), base = limpia([o.titulo, o.texto, ...(o.extra || [])].join('. '));
    const partes = trocea(o.texto), cone = ['Primero:', 'Después:', 'Y además:', 'Y por último:'];
    const lista = [{t: al(FR.no)}];
    partes.forEach((p, i) => lista.push({t: (partes.length > 1 ? (i === partes.length - 1 && i > 0 ? cone[3] : cone[Math.min(i, 2)]) + ' ' : '') + expande(p, vistas)}));
    siglasDe(base).slice(0, 4).forEach(k => lista.push({t: `${k} quiere decir ${SG[k][0]}. En inglés, ${SG[k][1]}.`}));
    palabrasDe(base).forEach(g => lista.push({t: expande(`«${g.t}» significa: ${g.d} Por ejemplo: ${g.ej}`, vistas)}));
    (o.simple || []).forEach(t => lista.push({t: expande(t, vistas)}));
    lista.push({t: '¿Ahora mejor?'});
    habla(lista, () => {cara(''); botones([{t: '¡Sí, ahora sí!', cl: 'si', f: () => entendido(o)}, {t: 'Sigo sin pillarlo', cl: 'no', f: () => otraForma(o)}])});
  }

  /* ---- Minipreguntas dentro del bocadillo ---- */
  function miniQuiz(tema, qid, despues){
    const PS = typeof PREGUNTAS !== 'undefined' ? PREGUNTAS : [];
    let q = qid && PS.find(x => x.id === qid);
    if (!q) {const pool = PS.filter(x => tema ? x.t === tema : true); q = pool[Math.floor(Math.random() * pool.length)]}
    if (!q) {despues && despues(); return}
    const ord = mezcla([0, 1, 2, 3].filter(i => q.o[i] != null)), v = new Set();
    habla([{t: expande(q.q, v)}], () => botones(ord.map((o, k) => ({t: `${k + 1}. ${q.o[o]}`, f: () => {
      const ok = o === 0; cara(ok ? 'feliz salta' : 'pena'); if (ok) {xp(4); sfx('ding')}
      habla([{t: al(ok ? FR.bien : FR.mal)}, ...(ok ? [] : [{t: 'Era: ' + expande(q.o[0], v) + '.'}]), ...(q.e ? trocea(q.e).slice(0, 2).map(t => ({t: expande(t, v)})) : [])],
        () => {cara(''); botones([{t: 'Seguimos →', cl: 'si', f: () => despues && despues()}, {t: '❓ Otra pregunta', f: () => miniQuiz(tema, null, despues)}])});
    }})), true));
  }

  /* ---- Hablarle a Lumi con el micro ---- */
  let rec = null;
  function escucha(){
    if (!SR) return; if (rec) {try {rec.abort()} catch (e) {} rec = null}
    if (TTS) speechSynthesis.cancel();
    rec = new SR(); rec.lang = 'es-ES'; rec.interimResults = false; rec.maxAlternatives = 3;
    const mic = el.querySelector('[data-pf=mic]'); if (mic) mic.classList.add('on');
    rec.onresult = e => {const dichos = [...e.results[0]].map(r => r.transcript.toLowerCase().trim()); entiende(dichos)};
    rec.onerror = e => {if (e.error === 'not-allowed') habla([{t: 'Para escucharte necesito permiso del micrófono. Si no quieres, no pasa nada: usa los botones.'}], null)};
    rec.onend = () => {if (mic) mic.classList.remove('on'); rec = null};
    try {rec.start()} catch (e) {}
  }
  function entiende(dichos){
    const d = dichos.join(' | '), bts = [...el.querySelectorAll('.pf-bts button')];
    const num = {uno: 1, una: 1, primera: 1, dos: 2, segunda: 2, tres: 3, tercera: 3, cuatro: 4, cuarta: 4};
    const n = (d.match(/\b([1-4])\b/) || [])[1] || Object.entries(num).find(([k]) => new RegExp('\\b' + k + '\\b').test(d))?.[1];
    if (el.querySelector('.pf-bts.col') && n && bts[n - 1]) return bts[n - 1].click();
    const por = cl => bts.find(b => b.classList.contains(cl));
    if (/\b(no|otra forma|no lo entiendo|no entiendo)\b/.test(d) && por('no')) return por('no').click();
    if (/\b(s[ií]|claro|vale|ok|entendido|perfecto|siguiente|sigue|vamos)\b/.test(d) && por('si')) return por('si').click();
    if (/repit/.test(d)) return el.querySelector('[data-pf=rep]').click();
    if (/ejemplo/.test(d)) return ejemplo(actual || {texto: ''});
    if (/pregunta/.test(d)) return el.querySelector('[data-pf=quiz]').click();
    if (/(para|calla|silencio)/.test(d)) {if (TTS) speechSynthesis.cancel(); gen++; boca(false); return}
    if (/(descanso|cansada)/.test(d)) return descanso();
    habla([{t: `Te he oído «${dichos[0]}», pero no lo he pillado. Puedes decir: sí, no, repite, un ejemplo o pregúntame.`}], null);
  }

  /* ---- Descansos (pomodoro de 25 minutos) y avisos si llevas rato parada ---- */
  function vigila(){
    if (!on || enDescanso || P.min) return;
    const parada = Date.now() - ultimaAct, sesion = Date.now() - inicioSesion;
    if (sesion > (animo < 1 ? 20 : 25) * 60000) {inicioSesion = Date.now(); cara('feliz');
      habla([{t: '¡Llevas un buen rato estudiando, qué orgullo!'}, {t: '¿Te tomas cinco minutitos de descanso? El cerebro aprende mejor así.'}],
        () => botones([{t: '☕ Descanso de 5 min', cl: 'si', f: descanso}, {t: 'Sigo un poco más', f: () => {inicioSesion = Date.now() - 15 * 60000; cara(''); el.querySelector('.pf-bts').innerHTML = ''}}]))}
    else if (parada > 4 * 60000 && !avisoParada && !(TTS && speechSynthesis.speaking)) {avisoParada = true; cara('sueno');
      habla([{t: '¿Sigues por ahí, cariño? Si estás cansada, podemos descansar un ratito.'}], () => botones([{t: '¡Aquí estoy!', cl: 'si', f: () => {toque(); actual ? explica(actual, true) : (el.querySelector('.pf-bts').innerHTML = '')}}, {t: '☕ Descanso', f: descanso}]))}
  }
  function descanso(){
    enDescanso = true; cara('sueno'); let s = 300; clearInterval(tDesc);
    const pinta = () => {el.querySelector('.pf-txt').innerHTML = `<b>Descanso ☕</b><br>Levántate, bebe agua y mira lejos de la pantalla.<div class="pf-reloj">${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}</div>`};
    habla([{t: '¡Descanso! Levántate, bebe agua y mira por la ventana. Te aviso en cinco minutos.'}], () => {pinta(); botones([{t: '¡Ya vuelvo!', cl: 'si', f: vuelve}])});
    tDesc = setInterval(() => {s--; if (!frases.length || idx >= frases.length) pinta(); if (s <= 0) vuelve()}, 1000);
  }
  function vuelve(){clearInterval(tDesc); enDescanso = false; inicioSesion = Date.now(); cara('feliz salta');
    habla([{t: '¡Bienvenida de vuelta! Seguimos donde lo dejamos.'}], () => {cara(''); if (actual) explica(actual, true)})}

  return {
    pagina, senala, quita, codigo,
    activa(si){on = si; if (!si) quita(); if (si) {monta(); el.hidden = false; inicioSesion = Date.now(); if (!saludada) {P.min = false; guarda(); pintaCtl(); saluda()}} else {saludando = false; pendiente = null; clearInterval(tDesc); enDescanso = false; if (el) el.hidden = true; if (TTS) speechSynthesis.cancel(); gen++; boca(false)}},
    on: () => on,
    conecta(f){if (f.xp) xp = f.xp},
    explica: o => {if (on && !P.min) explica(o); else actual = o},
    lee(t){actual = null; if (on && !P.min && t && !enDescanso) habla([{t: expande(t, new Set())}], null)},
    respuesta(ok, txt){if (!on || P.min || enDescanso) return; cara(ok ? 'feliz salta' : 'pena'); if (ok) sfx('ding'); const v = new Set(); habla([{t: al(ok ? FR.bien : FR.mal)}, ...(ok ? [] : trocea(txt).slice(0, 4).map(t => ({t: expande(t, v)})))], () => cara(''))},
    calla(){if (TTS) speechSynthesis.cancel(); gen++; boca(false); if (el) {el.querySelector('.pf-bts').innerHTML = ''}}
  };
})();
(function(){const st = document.createElement('style'); st.textContent = `
#profe{position:fixed;right:18px;bottom:16px;z-index:80;display:flex;align-items:flex-end;gap:10px;pointer-events:none;max-width:min(480px,calc(100vw - 24px))}
#profe>*{pointer-events:auto}
#profe .pf-bur{background:#fff;color:#22163b;border-radius:22px 22px 6px 22px;padding:14px 16px 10px;box-shadow:0 10px 30px #22163b33;border:3px solid #ff7ac3;max-width:370px;font:600 17px/1.45 Nunito,system-ui,sans-serif}
#profe.min .pf-bur{display:none}
#profe .pf-txt{max-height:30vh;overflow:auto}
#profe .pf-txt span{opacity:.45;transition:opacity .2s}#profe .pf-txt span.on{opacity:1;background:#ffe3f3;border-radius:6px}
#profe .pf-reloj{font:900 40px/1.1 Nunito,system-ui,sans-serif;color:#a55cff;margin-top:6px}
#profe .pf-bts{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}#profe .pf-bts:empty{display:none}
#profe .pf-bts.col{flex-direction:column;align-items:stretch}#profe .pf-bts.col button{text-align:left;border-radius:14px}
#profe .pf-bts button{padding:9px 14px;border-radius:99px;font:800 15px Nunito,system-ui,sans-serif;background:#f1ecfb;border:2px solid #d9cff0;color:#22163b;transition:transform .1s}
#profe .pf-bts button:active{transform:scale(.95)}
#profe .pf-bts .si{background:#00b37e;border-color:#00b37e;color:#fff}#profe .pf-bts .no{background:#ff7ac3;border-color:#ff7ac3;color:#fff}
#profe .pf-ctl{display:flex;flex-wrap:wrap;gap:4px;margin-top:10px;border-top:1px solid #eee;padding-top:8px}
#profe .pf-ctl button,#profe .pf-ctl select{font:700 12px system-ui,sans-serif;padding:4px 8px;border-radius:8px;background:#f6f3fb;border:1px solid #e6def5;color:#4a4060;max-width:170px}
.pf-foco{position:fixed;z-index:79;border:4px dashed #ff3d7f;border-radius:16px;pointer-events:none;box-shadow:0 0 0 4px #ff3d7f33,0 0 24px #ff3d7f88;transition:left .25s,top .25s,width .25s,height .25s}
.pf-foco.go{animation:pfFoco .6s ease-out}
.pf-flecha{position:fixed;z-index:81;width:48px;height:64px;pointer-events:none;animation:pfFlecha .8s ease-in-out infinite;transition:left .25s,top .25s;filter:drop-shadow(0 3px 4px #0004)}
.pf-flecha.arriba svg{transform:rotate(180deg)}
.pf-flecha svg{width:100%;height:100%}
@keyframes pfFlecha{50%{translate:0 10px}}
@keyframes pfFoco{from{transform:scale(1.15);opacity:0}to{transform:scale(1);opacity:1}}
@media (prefers-reduced-motion:reduce){.pf-flecha,.pf-foco.go{animation:none}}
#profe .pf-mas{display:none;width:100%;flex-wrap:wrap;gap:4px}#profe.ajustes .pf-mas{display:flex}
#profe .pf-ctl [data-pf=mic].on{background:#ff3d7f;color:#fff;border-color:#ff3d7f;animation:pfLatido 1s infinite}
#profe .pf-bola{width:96px;height:96px;flex:none;border:0;background:none;padding:0;cursor:pointer;animation:pfFlota 3.2s ease-in-out infinite}
#profe .pf-bola svg{width:100%;height:100%;overflow:visible}
#profe .pf-cuerpo{transform-origin:60px 100px;animation:pfBaile 6s ease-in-out infinite}
#profe .pf-ojos{transform-origin:60px 54px;animation:pfParpadeo 4.5s infinite}
#profe .pf-pup{transition:transform .15s}
#profe .pf-boca{transform-origin:60px 80px;transition:transform .1s}
#profe .pf-feliz,#profe .pf-pena,#profe .pf-sonrisa,#profe .pf-zz{display:none}
#profe.feliz .pf-ojos{display:none}#profe.feliz .pf-feliz{display:inline}#profe.feliz:not(.habla) .pf-boca{display:none}#profe.feliz:not(.habla) .pf-sonrisa{display:inline}
#profe.feliz .pf-mof{opacity:.8}
#profe.pena .pf-pena{display:inline}#profe.pena .pf-pup{transform:translateY(3px)!important}
#profe.sueno .pf-zz{display:inline;animation:pfZz 2s ease-in-out infinite}#profe.sueno .pf-ojos{transform:scaleY(.35);animation:none}
#profe.salta .pf-bola{animation:pfSalta .7s ease-out 1}
#profe.habla .pf-boca{animation:pfHabla .28s ease-in-out infinite alternate}
#profe.habla .pf-cuerpo{animation:pfHablaC .6s ease-in-out infinite alternate}
@keyframes pfFlota{50%{transform:translateY(-8px)}}
@keyframes pfSalta{0%{transform:translateY(0)}30%{transform:translateY(-34px) rotate(-8deg)}55%{transform:translateY(0) scale(1.12,.88)}75%{transform:translateY(-10px)}100%{transform:translateY(0)}}
@keyframes pfBaile{0%,100%{transform:rotate(0)}20%{transform:rotate(-5deg)}40%{transform:rotate(4deg) scale(1.02,.98)}60%{transform:rotate(0)}}
@keyframes pfParpadeo{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}
@keyframes pfHabla{from{transform:scale(1,.6)}to{transform:scale(1.15,2)}}
@keyframes pfHablaC{from{transform:rotate(-3deg)}to{transform:rotate(3deg) scale(1.03,.97)}}
@keyframes pfZz{50%{transform:translate(4px,-6px);opacity:.5}}
@keyframes pfLatido{50%{transform:scale(1.08)}}
@media (max-width:820px){#profe{right:8px;left:8px;bottom:8px;max-width:none;justify-content:flex-end}#profe .pf-bur{flex:1;max-width:none;font-size:16px;padding:12px 12px 8px}#profe .pf-txt{max-height:22vh}#profe .pf-bola{width:68px;height:68px}#profe .pf-bts button{padding:8px 12px;font-size:14px}}
@media (prefers-reduced-motion:reduce){#profe .pf-bola,#profe .pf-cuerpo,#profe.salta .pf-bola{animation:none}}
`; document.head.appendChild(st)})();
