/* Debajo de cada texto con siglas pone qué significa cada una (español + inglés).
   Uso: siglasEn(raizDOM, selectorAExcluir). Se aplica sola a todo lo que se pinte después. */
function siglasEn(raiz, fuera){
  const KS = Object.keys(SIGLAS).sort((a, b) => b.length - a.length);
  const RE = new RegExp('(^|[^\\wÀ-ÿ-])(' + KS.join('|') + ')(?![\\wÀ-ÿ-])', 'g');
  const NO = 'code,pre,script,style,textarea,input,select,svg,.sgk,.sgl,.tag,.pill,button:not(.gl):not(.opt),[data-nosg]' + (fuera ? ',' + fuera : '');
  const BLOQ = 'p,li,h1,h2,h3,h4,summary,td,label,.opt,small,.d,.tx,.ojo,.fb,.def,.ej,.qtxt,.q,article,section,div';
  const tn = n => {
    const el = n.parentElement; if (!el || el.closest(NO)) return;
    const txt = n.nodeValue; RE.lastIndex = 0; if (!RE.test(txt)) return;
    const blq = el.closest(BLOQ) || el;
    let ley = [...blq.children].find(c => c.classList.contains('sgl'));
    const ya = new Set(ley ? [...ley.querySelectorAll('b')].map(b => b.textContent) : []);
    const fr = document.createDocumentFragment(); let ult = 0, m; RE.lastIndex = 0;
    while ((m = RE.exec(txt))) {
      const k = m[2], ini = m.index + m[1].length; fr.append(txt.slice(ult, ini));
      const b = document.createElement('b'); b.className = 'sgk'; b.textContent = k; b.title = SIGLAS[k][0] + ' (' + SIGLAS[k][1] + ')'; fr.append(b); ult = ini + k.length;
      if (!ya.has(k)) {
        ya.add(k); if (!ley) {ley = document.createElement('span'); ley.className = 'sgl'; blq.append(ley)}
        const f = document.createElement('span'), bk = document.createElement('b'), en = document.createElement('i');
        bk.textContent = k; en.textContent = SIGLAS[k][1]; f.append(bk, ' ' + SIGLAS[k][0] + ' · ', en); ley.append(f);
      }
    }
    fr.append(txt.slice(ult)); n.replaceWith(fr);
  };
  const recorre = r => {
    if (r.nodeType === 3) return tn(r);
    if (r.nodeType !== 1 || r.closest(NO)) return;
    const w = document.createTreeWalker(r, NodeFilter.SHOW_TEXT), ns = []; while (w.nextNode()) ns.push(w.currentNode); ns.forEach(tn);
  };
  recorre(raiz);
  new MutationObserver(ms => {for (const m of ms) {if (m.type === 'characterData') {tn(m.target); continue} m.addedNodes.forEach(recorre)}})
    .observe(raiz, {childList: true, subtree: true, characterData: true});
}
