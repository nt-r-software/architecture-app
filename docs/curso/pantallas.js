/* Pantallas señaladas: pinta una recreación simplificada (archivo, terminal o web)
   con números de colores; al tocar un número se resalta esa parte. Necesita PANTALLAS. */
const PTC = ['#ff3d7f', '#2f6bff', '#ff7a00', '#00b36b', '#7a3cff', '#00a6c7', '#d6008a'];
const ptE = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const ptCol = n => PTC[(n - 1) % PTC.length];
const ptB = (n, cls = '') => `<span class="ptb ${cls}" data-ptm="${n}" style="--mc:${ptCol(n)}">${n}</span>`;
function ptGraf(b){
  let s = 0; for (const c of b.txt) s = (s * 31 + c.charCodeAt(0)) % 9973;
  const pts = []; for (let i = 0; i <= 24; i++) {s = (s * 7 + 13) % 101; const y = 62 - 26 * Math.sin(i / 3.2) * .6 - s * .28 - (i > 17 ? 18 : 0); pts.push(`${i * 12.5},${Math.max(6, Math.min(74, y)).toFixed(1)}`)}
  return `<svg viewBox="0 0 300 80" preserveAspectRatio="none" class="ptg" aria-hidden="true"><polyline points="${pts.join(' ')}" fill="none" stroke="currentColor" stroke-width="2.2"/>${b.umbral ? '<line x1="0" x2="300" y1="26" y2="26" stroke="#ff3d7f" stroke-width="1.6" stroke-dasharray="6 4"/>' : ''}</svg><small>${ptE(b.txt)}</small>`;
}
function ptBloque(b){
  const m = b.m ? ptB(b.m, 'abs') : '', at = b.m ? ` data-ptz="${b.m}" style="--mc:${ptCol(b.m)}"` : '';
  let h = '';
  switch (b.k) {
    case 'barra': h = b.items.map((x, i) => `<span class="${i ? '' : 'lg'}">${ptE(x)}</span>`).join(''); break;
    case 'menu': h = b.items.map((x, i) => `<span class="${i === 1 ? 'on' : ''}">${ptE(x)}</span>`).join(''); break;
    case 'titulo': h = `<b>${ptE(b.txt)}</b>`; break;
    case 'botones': h = b.items.map((x, i) => `<span class="${i === b.items.length - 1 && b.items.length > 2 ? 'pri' : ''}">${ptE(x)}</span>`).join(''); break;
    case 'busca': h = `<span>⌕</span><code>${ptE(b.txt)}</code>`; break;
    case 'tabla': h = `<div class="ptsc"><table><tr>${b.cols.map(c => `<th>${ptE(c)}</th>`).join('')}</tr>${b.filas.map(f => `<tr>${f.map(c => `<td class="${/^●/.test(c) ? (/Running/.test(c) ? 'ok' : 'ko') : ''}">${ptE(c)}</td>`).join('')}</tr>`).join('')}</table></div>`; break;
    case 'tarjetas': h = b.items.map(([k, v, c]) => `<span style="--tc:${c}"><small>${ptE(k)}</small><b>${ptE(v)}</b></span>`).join(''); break;
    case 'grafica': h = ptGraf(b); break;
    case 'pasos': h = b.items.map(([n, e], i) => `${i ? '<i></i>' : ''}<span class="${e}">${e === 'ok' ? '✓' : e === 'ko' ? '✗' : '–'} ${ptE(n)}</span>`).join(''); break;
    case 'arbol': h = b.items.map(([n, e, lv]) => `<span class="${e}" style="margin-left:${lv * 18}px">${e === 'ok' ? '♥' : '↻'} ${ptE(n)}</span>`).join(''); break;
    case 'texto': h = ptE(b.txt); break;
    case 'logs': h = b.items.map(x => `<code>${ptE(x)}</code>`).join(''); break;
  }
  return `<div class="ptk-${b.k} ptblk"${at}>${m}${h}</div>`;
}
function pantallaHTML(p){
  let cuerpo;
  if (p.tipo === 'web') {
    const menu = p.bloques.find(b => b.k === 'menu'), barra = p.bloques.find(b => b.k === 'barra'), resto = p.bloques.filter(b => b !== menu && b !== barra);
    cuerpo = `${barra ? ptBloque(barra) : ''}<div class="ptweb ${menu ? 'conmenu' : ''}">${menu ? ptBloque(menu) : ''}<div class="ptmain">${resto.map(ptBloque).join('')}</div></div>`;
  } else {
    const prim = {}, de = {}; p.marcas.forEach(m => (m.l || []).forEach((l, k) => {(de[l] = de[l] || []).push(m.n); if (!k) (prim[l] = prim[l] || []).push(m.n)}));
    cuerpo = `<div class="ptcode">${p.lineas.map((x, i) => {const ms = de[i] || []; return `<div class="ptl ${ms.length ? 'mk' : ''}" ${ms.length ? `data-ptz="${ms.join(' ')}" style="--mc:${ptCol(ms[0])}"` : ''}><span class="ptn">${(prim[i] || []).map(n => ptB(n)).join('')}</span><code>${ptE(x) || ' '}</code></div>`}).join('')}</div>`;
  }
  return `<div class="pt" data-pt="${p.id}">
    <div class="ptw ptw-${p.tipo}" data-nosg><div class="ptbar"><i></i><i></i><i></i><span>${ptE(p.nombre)}</span></div>${cuerpo}</div>
    <p class="pthint">Toca un número para ver qué es cada parte.</p>
    <ol class="ptley">${p.marcas.map(m => `<li data-ptm="${m.n}">${ptB(m.n)}<div><b>${ptE(m.es)}</b> <i>${ptE(m.en)}</i><span>${ptE(m.d)}</span></div></li>`).join('')}</ol>
    <p class="ptsrc">Esquema simplificado hecho para el lab (no es una captura). Así es de verdad: <a href="${ptE(p.fuente)}" target="_blank" rel="noopener">documentación oficial ↗</a></p></div>`;
}
document.addEventListener('click', e => {
  const b = e.target.closest('.pt [data-ptm]'); if (!b) return;
  const pt = b.closest('.pt'), n = b.dataset.ptm, ya = pt.dataset.sel === n;
  pt.dataset.sel = ya ? '' : n; pt.classList.toggle('sel', !ya);
  pt.querySelectorAll('[data-ptz]').forEach(z => z.classList.toggle('on', !ya && z.dataset.ptz.split(' ').includes(n)));
  pt.querySelectorAll('.ptley li').forEach(li => li.classList.toggle('on', !ya && li.dataset.ptm === n));
  if (!ya) {const z = pt.querySelector('[data-ptz].on'); const li = pt.querySelector('.ptley li.on');
    const dest = b.closest('.ptley') ? z : li; if (dest && dest.scrollIntoView) dest.scrollIntoView({block: 'nearest', behavior: 'smooth'})}
});
(function(){const st = document.createElement('style'); st.textContent = `
.pt{margin:6px 0 4px;text-align:left}
.ptw{border-radius:14px;overflow:hidden;border:2px solid #22163b22;background:#fff;color:#22163b;box-shadow:0 6px 0 #22163b14;font:500 14px/1.45 system-ui,sans-serif}
.ptw-terminal{background:#15121f;color:#e9e6f5}
.ptbar{display:flex;align-items:center;gap:6px;padding:8px 12px;background:#efeaf8;color:#4a4060;font:700 12px system-ui,sans-serif;border-bottom:1px solid #22163b18}
.ptw-terminal .ptbar{background:#2a2540;color:#c9c2e0;border-color:#0004}
.ptbar i{width:10px;height:10px;border-radius:50%;background:#ff5f57}.ptbar i:nth-child(2){background:#febc2e}.ptbar i:nth-child(3){background:#28c840}
.ptbar span{margin-left:6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ptcode{overflow-x:auto;padding:8px 0;font:500 13px/1.55 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
.ptl{display:flex;align-items:flex-start;min-width:max-content;padding-right:14px;border-left:4px solid transparent}
.ptl.mk{border-left-color:var(--mc)}
.ptl code{white-space:pre;font:inherit;color:inherit;background:none;padding:0}
.ptn{flex:none;width:34px;display:flex;justify-content:center;gap:2px;padding-top:1px}
.ptb{display:inline-grid;place-items:center;min-width:22px;height:22px;padding:0 4px;border-radius:99px;background:var(--mc);color:#fff;font:800 12px/1 system-ui,sans-serif;cursor:pointer;border:2px solid #fff;box-shadow:0 1px 3px #0004;flex:none}
.ptn .ptb{min-width:20px;height:20px;font-size:11px}
.pt.sel .ptl.mk:not(.on),.pt.sel .ptblk[data-ptz]:not(.on){opacity:.35}
.pt .on[data-ptz]{background:color-mix(in srgb,var(--mc) 18%,transparent);opacity:1}
.ptl.on{border-left-width:6px}
.ptblk{position:relative;margin:8px;padding:8px 10px;border-radius:10px;border:2px solid transparent}
.ptblk[data-ptz]{border-color:color-mix(in srgb,var(--mc) 55%,transparent)}
.ptb.abs{position:absolute;left:-9px;top:-9px;z-index:1}
.ptk-barra{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:0;border-radius:0;background:#232f3e;color:#fff;font-size:12px}
.ptk-barra span{background:#ffffff1c;padding:3px 9px;border-radius:6px}.ptk-barra .lg{background:none;font-weight:900;color:#ff9900}
.ptk-barra{padding-left:36px}.ptk-barra .ptb.abs{left:6px;top:50%;margin-top:-11px}
.ptweb.conmenu{display:grid;grid-template-columns:minmax(120px,30%) 1fr}
.ptk-menu{display:flex;flex-direction:column;gap:2px;font-size:12.5px;background:#f6f3fb}
.ptk-menu span{padding:3px 6px;border-radius:6px;white-space:pre}.ptk-menu .on{background:#2f6bff22;font-weight:800;color:#1f4fd0}
.ptk-titulo b{font-size:16px}
.ptk-botones{display:flex;flex-wrap:wrap;gap:6px}.ptk-botones span{border:1.5px solid #22163b40;border-radius:8px;padding:3px 9px;font-size:12.5px;font-weight:700}.ptk-botones .pri{background:#ff9900;border-color:#ff9900;color:#22163b}
.ptk-busca{display:flex;gap:8px;align-items:center;border-color:#22163b30;background:#faf8ff}.ptk-busca code{font:500 12px/1.4 ui-monospace,Menlo,Consolas,monospace;word-break:break-all;background:none;color:inherit;padding:0}
.ptsc{overflow-x:auto}.ptk-tabla table{border-collapse:collapse;width:100%;font-size:12.5px}.ptk-tabla th{text-align:left;background:#f1edf8;padding:4px 6px;white-space:nowrap}.ptk-tabla td{padding:4px 6px;border-top:1px solid #22163b14;white-space:nowrap}
.ptk-tabla .ok{color:#00894f;font-weight:800}.ptk-tabla .ko{color:#d0245a;font-weight:800}
.ptk-tarjetas{display:flex;gap:8px;flex-wrap:wrap}.ptk-tarjetas>span:not(.ptb){flex:1 1 90px;border-radius:10px;padding:6px 8px;background:color-mix(in srgb,var(--tc) 12%,#fff);border-left:4px solid var(--tc)}
.ptk-tarjetas small{display:block;font-size:11px;font-weight:700;opacity:.75}.ptk-tarjetas b{font-size:15px;color:var(--tc)}
.ptk-grafica{color:#2f6bff}.ptg{width:100%;height:80px;display:block;background:repeating-linear-gradient(#0000 0 19px,#22163b10 19px 20px)}.ptk-grafica small{color:#4a4060;font-size:11.5px;font-weight:700}
.ptk-pasos{display:flex;align-items:center;flex-wrap:wrap;gap:4px}.ptk-pasos span{border-radius:99px;padding:3px 10px;font-size:12.5px;font-weight:800;background:#eee}.ptk-pasos i{width:14px;height:2px;background:#22163b40}
.ptk-pasos .ok{background:#d9f7e8;color:#00894f}.ptk-pasos .ko{background:#ffe0ea;color:#d0245a}.ptk-pasos .skip{color:#8a8199}
.ptk-arbol{display:flex;flex-direction:column;gap:3px;font-size:12.5px}.ptk-arbol span{border-radius:8px;padding:3px 8px;background:#d9f7e8;width:max-content;font-weight:700}.ptk-arbol .sync{background:#fff0d6;color:#a35a00}
.ptk-texto{background:#faf8ff;font-weight:600}
.ptk-logs{background:#15121f;color:#e9e6f5;display:flex;flex-direction:column}.ptk-logs code{font:500 12px/1.5 ui-monospace,Menlo,Consolas,monospace;background:none;color:inherit;padding:0;white-space:pre-wrap}
.pt .pthint{margin:8px 0 4px;font-size:13px;font-weight:700;opacity:.75}
.ptley{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px}
.pt .ptley li{display:flex;gap:10px;align-items:flex-start;padding:8px 10px;border-radius:12px;background:#ffffff26;border:2px solid transparent;cursor:pointer}
.ptley li.on{border-color:currentColor;background:#ffffff40}
.ptley b{font-size:15px}.ptley i{opacity:.8;font-size:13px}.ptley span:not(.ptb){display:block;font-size:14px;line-height:1.35;margin-top:2px}
.pt .ptsrc{font-size:12px;line-height:1.4;opacity:.75;margin:10px 0 0}.ptsrc a{color:inherit;font-weight:800}
@media(max-width:560px){.ptweb.conmenu{grid-template-columns:1fr}.ptk-menu{flex-direction:row;flex-wrap:wrap}.ptcode{font-size:12px}}
[data-modo=calma] .ptb{--mc:#5d5a6e!important}[data-modo=calma] .ptl.mk,[data-modo=calma] .ptblk[data-ptz]{--mc:#8b879c!important}
@media(prefers-reduced-motion:reduce){.pt *{scroll-behavior:auto}}
`; document.head.appendChild(st)})();
