/* .webwobble 본문 편집기.
   원고(마크다운 + HTML)를 문단 단위로 나눠 사이트 모습으로 그리고, 고친 자리만 원고에 되돌려 쓴다.
   손대지 않은 문단은 원고 글자를 그대로 내보낸다. 앞쪽 절반은 화면 없이 도는 함수라 따로 시험할 수 있다. */
(function (root) {
  'use strict';

  // ================================================================ 원고 → 덩어리
  const BLOCK_TAG = 'figure|div|aside|p|table|section|blockquote|ul|ol|dl|details|svg|iframe|pre|h[1-6]|hr|header|footer|video|audio';
  const RE_HTML = new RegExp('^<(' + BLOCK_TAG + ')\\b', 'i');
  const RE_HEAD = /^#{1,6}[ \t]*\S/, RE_LIST = /^(\d+\.|[-*+])[ \t]+\S/, RE_GLOSS = /^\[(?:\\?\*){1,3}\]\s*\S/;
  const RE_DELIM = /^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$/;
  const INLINE_ONLY = new RegExp('<(' + BLOCK_TAG + '|tr|td|th|thead|tbody|li|figcaption)\\b', 'i');
  const VOID = /^(br|img|wbr|hr|input|source|path|rect|circle|line|use)$/i;
  let uid = 0;

  // <tag ...> 로 시작하는 줄부터 짝이 맞는 </tag> 가 끝나는 자리
  function htmlEnd(s, at, tag) {
    if (VOID.test(tag)) { const e = s.indexOf('>', at); return e < 0 ? s.length : e + 1; }
    const re = new RegExp('<(/?)' + tag + '\\b[^>]*?(/?)>', 'gi'); re.lastIndex = at; let d = 0, m;
    while ((m = re.exec(s))) { if (m[1]) d--; else if (!m[2]) d++; if (d <= 0) return re.lastIndex; }
    return -1;
  }
  const lineEnd = (s, i) => { const e = s.indexOf('\n', i); return e < 0 ? s.length : e; };

  function parseDoc(src) {
    const blocks = []; let i = 0, sep = 0;
    const push = (type, a, b) => { blocks.push(slots({ id: 'b' + (++uid), type, sep: src.slice(sep, a), src: src.slice(a, b) })); sep = i = b; };
    while (i < src.length) {
      const e = lineEnd(src, i), ln = src.slice(i, e);
      if (!ln.trim()) { i = e + 1; continue; }
      let m;
      if ((m = ln.match(RE_HTML))) {
        let b = htmlEnd(src, i, m[1]);
        if (b < 0) { b = src.indexOf('\n\n', i); if (b < 0) b = src.length; }
push('html', i, b); while (src[i] === ' ' || src[i] === '\t') i++; continue;
      }
      if (/^<!--/.test(ln)) { let b = src.indexOf('-->', i); push('html', i, b < 0 ? src.length : b + 3); continue; }
      if (RE_HEAD.test(ln)) { push('h' + ln.match(/^#+/)[0].length, i, i + ln.trimEnd().length); continue; }
      // 빈 줄까지 모은다. 문단 안에서 소제목이나 HTML 덩어리가 시작하면 거기서 끊는다
      const quote = /^>/.test(ln), list = RE_LIST.test(ln);
      let b = e;
      while (b < src.length) {
        const e2 = lineEnd(src, b + 1), l2 = src.slice(b + 1, e2);
        if (b + 1 >= src.length || !l2.trim() || RE_HEAD.test(l2) || RE_HTML.test(l2)) break;
        b = e2;
      }
      const txt = src.slice(i, b), lines = txt.split('\n');
      let type = 'p';
      if (quote) type = 'quote';
      else if (list) type = /^\d/.test(ln) ? 'ol' : 'ul';
      else if (lines.length > 1 && lines[0].includes('|') && RE_DELIM.test(lines[1]) && lines[1].includes('-')) type = 'table';
      else if (lines.every((l) => RE_GLOSS.test(l)) && blocks.length && /^(p|gloss)$/.test(blocks[blocks.length - 1].type) && /\n[ \t]*\n/.test(src.slice(sep, i))) type = 'gloss';
      push(type, i, i + txt.replace(/[ \t]+$/, '').length);
    }
    return { blocks, tail: src.slice(sep) };
  }

  // 덩어리를 [고정, 글, 고정, 글, …, 고정] 으로 나눈다. 글 자리만 화면에서 고친다
  function slots(b) {
    const s = b.src, P = []; let at = 0; b.mode = 'md';
    const slot = (a, z) => { P.push(s.slice(at, a), s.slice(a, z)); at = z; };
    if (b.type === 'p') slot(s.length - s.trimStart().length, s.length);
    else if (/^h\d$/.test(b.type)) { const c = s.match(/[ \t]+#+[ \t]*$/); slot(s.match(/^#+[ \t]*/)[0].length, s.length - (c ? c[0].length : 0)); }
    else if (b.type === 'quote') {
      let p = 0; b.rq = /^>\s*\[(질문|Question)\]/.test(s);
      s.split('\n').forEach((l) => { const k = l.match(/^>?[ \t]*(\[(질문|Question)\][ \t]*)?/)[0].length; if (l.length > k) slot(p + k, p + l.length); p += l.length + 1; });
    } else if (b.type === 'ol' || b.type === 'ul') {
      const re = /^(\d+\.|[-*+])[ \t]+/, L = s.split('\n'); let p = 0, st = -1, en = 0;
      L.forEach((l) => { const m = l.match(re); if (m) { if (st >= 0) slot(st, en); st = p + m[0].length; } en = p + l.length; p += l.length + 1; });
      if (st >= 0) slot(st, en);
      b.start = parseInt(s, 10) || 1;
    } else if (b.type === 'gloss') {
      let p = 0; b.stars = [];
      s.split('\n').forEach((l) => { const m = l.match(/^\[((?:\\?\*){1,3})\]\s*/); b.stars.push(m[1].replace(/\\/g, '').length); slot(p + m[0].length, p + l.length); p += l.length + 1; });
    } else if (b.type === 'table') {
      b.rows = []; let p = 0;
      s.split('\n').forEach((l, n) => {
        if (n === 1) { b.align = l.trim().replace(/^\||\|$/g, '').split('|').map((c) => { c = c.trim(); return c[0] === ':' ? (c.slice(-1) === ':' ? 'center' : 'left') : c.slice(-1) === ':' ? 'right' : ''; }); p += l.length + 1; return; }
        const cuts = []; let code = false;
        for (let k = 0; k < l.length; k++) { if (l[k] === '\\') { k++; continue; } if (l[k] === '`') code = !code; if (l[k] === '|' && !code) cuts.push(k); }
        const t = l.trim(), last = l.trimEnd().length - 1;
        const E = [t[0] === '|' ? null : -1, ...cuts, t.slice(-1) === '|' && cuts.includes(last) ? null : l.length].filter((x) => x !== null);
        const row = [];
        for (let k = 0; k + 1 < E.length; k++) { let a = E[k] + 1, z = E[k + 1]; const c = l.slice(a, z), h = c.length - c.trimStart().length; if (c.trim()) { a += h; z = a + c.trim().length; } else a = z = a + Math.min(1, c.length); row.push(P.length / 2); slot(p + a, p + z); }
        b.rows.push(row); p += l.length + 1;
      });
    } else { // html
      b.mode = 'html'; let m;
      const one = s.match(/^<(p|aside)\b[^>]*>/i);
      if (one && !INLINE_ONLY.test(s.slice(one[0].length)) && new RegExp('</' + one[1] + '>\\s*$', 'i').test(s)) { const z = s.lastIndexOf('</'); b.text = true; slot(one[0].length, z); }
      else { const re = /<(figcaption|p)\b[^>]*>([\s\S]*?)<\/\1>/gi; while ((m = re.exec(s))) { if (INLINE_ONLY.test(m[2]) || !m[2].trim()) continue; const z = m.index + m[0].length - (m[1].length + 3); slot(z - m[2].length, z); } }
    }
    P.push(s.slice(at)); b.parts = P; return b;
  }

  // ================================================================ 줄 안의 서식
  const decodeEl = root.document && root.document.createElement('textarea');
  const decode = (e) => { if (!decodeEl) return e; decodeEl.innerHTML = e; return decodeEl.value; };

  // 문단 바로 아래 용어 설명이 있을 때 본문에서 별표 자리를 찾는다 (build.py 의 _put_gref 와 같은 규칙)
  function grefs(text, stars) {
    const ch = [], hits = [];
    for (let i = 0; i < text.length; i++) { if (text[i] === '\\' && text[i + 1] === '*') continue; ch.push([text[i], i > 0 && text[i - 1] === '\\' && text[i] === '*' ? i - 1 : i, i + 1]); }
    let s = ch.map((c) => c[0]).join('');
    for (const n of stars) {
      const st = []; let hit = null, m; const re = /\*+/g;
      while ((m = re.exec(s))) {
        const a = m.index, k = m[0].length, z = a + k, bf = a ? s[a - 1] : ' ', af = z < s.length ? s[z] : ' ';
        if ((/\s/.test(bf) || '([\u201c\u2018\u300c'.includes(bf)) && !/\s/.test(af)) { st.push(k); continue; }
        if (/\s/.test(bf)) continue;
        if (st.includes(k)) { st.splice(st.indexOf(k), 1); continue; }
        if (k === n && !hit) hit = [a, z];
      }
      if (hit) { hits.push([ch[hit[0]][1], ch[hit[1] - 1][2], n]); s = s.slice(0, hit[0]) + '\u0001'.repeat(hit[1] - hit[0]) + s.slice(hit[1]); }
    }
    return hits;
  }

  // 결과: {k:'t',s} 글자 | {k:'a',src,...} 통째로 다루는 것 | {k:'w',tag,attrs,o,c,kids} 감싸는 것
  function parseInline(text, mode, stars) {
    const md = mode === 'md', G = md && stars && stars.length ? grefs(text, stars) : [];
    return scan(text, 0, text.length);
    function scan(s, a, z) {
      const out = []; let i = a, t = a, m;
      const flush = () => { if (i > t) out.push({ k: 't', s: s.slice(t, i) }); };
      const add = (n, len) => { flush(); out.push(n); i += len; t = i; };
      const at = (re) => { re.lastIndex = i; const r = re.exec(s); return r && i + r[0].length <= z ? r : null; };
      while (i < z) {
        const c = s[i];
        if (md && (c === '*' || (c === '\\' && s[i + 1] === '*'))) {
          const g = G.find((x) => x[0] === i);
          if (g) { add({ k: 'a', kind: 'gref', src: s.slice(g[0], g[1]), text: '*'.repeat(g[2]) }, g[1] - g[0]); continue; }
          m = at(/(?:\\?\*)+/y); let L = m[0]; const nx = G.find((x) => x[0] > i && x[0] < i + L.length); if (nx) L = s.slice(i, nx[0]);
          const bf = i > 0 ? s[i - 1] : '', af = s[i + L.length] || '';
          add({ k: 'd', src: L, n: L.replace(/\\/g, '').length, open: !!af && !/\s/.test(af), close: !!bf && !/\s/.test(bf) }, L.length); continue;
        }
        if (md && c === '\\' && /[\\`_{}[\]()>#+\-.!]/.test(s[i + 1] || '')) { add({ k: 'a', kind: 'esc', src: s.slice(i, i + 2), text: s[i + 1] }, 2); continue; }
        if (!md && c === '\\' && s[i + 1] === '*') { add({ k: 'a', kind: 'esc', src: '\\*', text: '*' }, 2); continue; }
        if (md && c === '`' && (m = at(/(`+)(?!`)([\s\S]*?[^`])\1(?!`)/y))) { add({ k: 'a', kind: 'code', src: m[0], text: m[2].trim() }, m[0].length); continue; }
        if (c === '[' && (m = at(/\[\^(\d+)\]/y))) { add({ k: 'a', kind: 'fn', src: m[0], text: m[1] }, m[0].length); continue; }
        if (md && c === '!' && (m = at(/!\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)/y))) { add({ k: 'a', kind: 'img', src: m[0], text: m[1], url: m[2] }, m[0].length); continue; }
        if (md && c === '[' && s[i - 1] !== '!' && (m = at(/\[((?:[^[\]]|\[[^[\]]*\])*)\]\(\s*<?((?:[^()\s<>]|\([^()\s]*\))*)>?((?:\s+"[^"]*")?)\s*\)/y))) {
          const o = i + 1; add({ k: 'w', tag: 'a', attrs: { href: m[2] }, o: '[', c: s.slice(o + m[1].length, i + m[0].length), kids: scan(s, o, o + m[1].length) }, m[0].length); continue;
        }
        if (md && c === '<' && (m = at(/<([A-Za-z][A-Za-z0-9+.-]*:\/\/[^<>]*)>/y))) { add({ k: 'a', kind: 'url', src: m[0], text: m[1] }, m[0].length); continue; }
        if (c === '<' && (m = at(/<!--[\s\S]*?-->/y))) { add({ k: 'a', kind: 'none', src: m[0], text: '' }, m[0].length); continue; }
        if (c === '<' && (m = at(/<(\/?)([a-zA-Z][\w-]*)((?:\s+[^\s"'=<>]+(?:\s*=\s*(?:"[^"]*"|'[^']*'|[^\s"'=<>]+))?)*)\s*(\/?)>/y))) {
          const tag = m[2].toLowerCase(), o = i + m[0].length;
          if (!m[1] && !m[4] && !VOID.test(tag)) {
            const e = htmlEnd(s, i, tag), cl = e > 0 && e <= z ? s.slice(0, e).lastIndexOf('</') : -1;
            if (cl >= o) { add({ k: 'w', tag, attrs: attrs(m[3]), o: m[0], c: s.slice(cl, e), kids: scan(s, o, cl) }, e - i); continue; }
          }
          add({ k: 'a', kind: tag === 'br' ? 'br' : tag === 'img' ? 'himg' : 'none', src: m[0], text: '', html: m[0] }, m[0].length); continue;
        }
        if (c === '&' && (m = at(/&(?:#\d+|#x[0-9a-f]+|[a-z][a-z0-9]*);/iy))) { const d = decode(m[0]); add({ k: 'a', kind: 'ent', src: m[0], text: d }, m[0].length); continue; }
        if (md && c === ' ' && (m = at(/ {2,}\n/y))) { add({ k: 'a', kind: 'br', src: m[0], text: '' }, m[0].length); continue; }
        i++;
      }
      flush(); return md ? emphasis(out) : out;
    }
  }
  function attrs(s) { const o = {}; s.replace(/([^\s"'=<>]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>]+)))?/g, (m, k, a, b, c) => { o[k] = a ?? b ?? c ?? ''; }); return o; }

  // 별표 짝 맞추기. 사이트를 만드는 파이썬 마크다운(CommonMark 방식)과 같은 순서로 짝을 짓는다
  function emphasis(list) {
    const D = []; list.forEach((n, i) => { if (n.k === 'd') D.push({ i, n: n.n, orig: n.n, open: n.open, close: n.close, L: [], R: [] }); });
    if (!D.length) return list;
    const st = [];
    for (const d of D) {
      if (d.close) while (d.n) {
        let k = st.length - 1; const amb = d.open && d.close;
        while (k >= 0) { const o = st[k], blocked = (o.close || amb) && (o.orig + d.orig) % 3 === 0 && (o.orig % 3 || d.orig % 3); if (!blocked) break; k--; }
        if (k < 0) break;
        const o = st[k]; st.length = k + 1; let sz = Math.min(o.n, d.n, 2); if (Math.min(o.n, d.n) === 3) sz = 1;
        const P = { sz }; o.R.unshift(P); d.L.push(P); o.n -= sz; d.n -= sz; if (!o.n) st.pop(); d.used = true;
      }
      if (d.n && d.open) st.push(d);
    }
    // 여는 쪽: 남은 별표(글자) 다음에 바깥 → 안쪽 순서로 연다. 닫는 쪽: 안쪽부터 닫고 남은 별표
    const root_ = [], stack = [root_], top = () => stack[stack.length - 1], by = new Map(D.map((d) => [d.i, d]));
    list.forEach((n, i) => {
      const d = by.get(i); if (!d) { top().push(n); return; }
      let cut = 0; const chars = n.src.match(/\\?\*/g), take = (k) => { const r = chars.slice(cut, cut + k).join(''); cut += k; return r; };
      d.L.forEach((P) => { const w = P.w; stack.pop(); w.c = take(P.sz); });
      for (let q = d.n; q > 0; q--) { const c = take(1); top().push(c === '*' ? { k: 't', s: c } : { k: 'a', kind: 'esc', src: c, text: '*' }); }
      d.R.forEach((P) => { P.w = { k: 'w', tag: P.sz === 2 ? 'strong' : 'em', attrs: {}, o: take(P.sz), c: '', kids: [] }; top().push(P.w); stack.push(P.w.kids); });
    });
    return root_;
  }
  const plain = (nodes) => nodes.map((n) => n.k === 't' ? n.s : n.k === 'w' ? plain(n.kids) : n.kind === 'fn' || n.kind === 'gref' || n.kind === 'br' || n.kind === 'img' || n.kind === 'himg' ? '\uFFFC' : n.text || '').join('');

  // ================================================================ 화면에 그리기
  function build(doc, nodes, el, ctx) {
    nodes.forEach((n) => {
      if (n.k === 't') { el.appendChild(doc.createTextNode(n.s)); return; }
      if (n.k === 'w') {
        const w = doc.createElement(/^(script|style|iframe|object|embed)$/.test(n.tag) ? 'span' : n.tag);
        for (const k in n.attrs) if (!/^on/i.test(k)) try { w.setAttribute(k, n.attrs[k]); } catch (e) {}
        w.setAttribute('data-o', n.o); w.setAttribute('data-c', n.c); build(doc, n.kids, w, ctx); el.appendChild(w); return;
      }
      let a;
      if (n.kind === 'br') a = doc.createElement('br');
      else if (n.kind === 'img') { a = doc.createElement('img'); a.alt = n.text; a.setAttribute('data-img', n.url); }
      else if (n.kind === 'himg') { const t = doc.createElement('template'); t.innerHTML = n.html; a = t.content.firstChild; imgs(a.parentNode); }
      else {
        a = doc.createElement(n.kind === 'fn' || n.kind === 'gref' ? 'sup' : n.kind === 'code' ? 'code' : 'span'); a.textContent = n.text; a.setAttribute('contenteditable', 'false');
        if (n.kind === 'fn') { a.className = 'fn'; const tt = ctx && ctx.refs && ctx.refs[n.text]; if (tt) a.title = n.text + '. ' + tt; }
        if (n.kind === 'gref') a.className = 'gref';
      }
      a.setAttribute('data-src', n.src); el.appendChild(a);
    });
    return el;
  }
  // 내려받아야 하는 사진과 무거운 영상은 표시만 해 두고 나중에 채운다
  function imgs(frag) {
    frag.querySelectorAll('img').forEach((im) => { const s = im.getAttribute('src') || ''; if (!/^(https?:|data:|blob:|\/)/.test(s)) { im.setAttribute('data-img', s); im.removeAttribute('src'); } im.removeAttribute('loading'); });
    frag.querySelectorAll('iframe').forEach((f) => { const d = frag.ownerDocument.createElement('span'), id = (f.getAttribute('src') || '').match(/embed\/([\w-]+)/); d.className = 'ed-vid'; d.setAttribute('style', f.getAttribute('style') || ''); d.textContent = '▶ ' + (f.title || '영상'); if (id) d.setAttribute('data-yt', id[1]); f.replaceWith(d); });
    frag.querySelectorAll('script,object,embed').forEach((x) => x.remove());
    frag.querySelectorAll('*').forEach((x) => { for (const a of [...x.attributes]) if (/^on/i.test(a.name)) x.removeAttribute(a.name); });
  }

  // 각주처럼 통째로 다루는 것으로 문단이 끝나면 브라우저가 그 뒤에 커서를 못 놓는다. 보이지 않는 받침을 둔다(원고에는 안 나간다)
  function seal(u) {
    let l = u.lastChild; while (l && l.nodeType === 1 && !l.hasAttribute('data-src') && l.tagName !== 'BR' && l.tagName !== 'IMG' && l.lastChild) l = l.lastChild;
    if (l && l.nodeType === 1 && l.getAttribute('contenteditable') === 'false') { const d = u.ownerDocument, i = d.createElement('img'); i.className = 'ed-sep'; i.alt = ''; u.append(i, d.createElement('br')); }
    return u;
  }

  // 본문 사진의 그라데이션: 흑백 사진 위 한 부분에 호 색이 번진다. img 의 data-pt="가로,세로,너비,높이"(%), 뺀 사진은 "off", 없으면 가운데 (build.py 의 ptwrap 과 같다)
  const PT = [50, 50, 34, 42];
  const spot = (v) => { if (v === 'off') return null; const n = (v || '').split(',').map(Number); return n.length === 4 && n.every((x) => isFinite(x)) ? n : PT.slice(); };
  const spotCss = (p) => '--px:' + p[0] + '%;--py:' + p[1] + '%;--rx:' + p[2] + '%;--ry:' + p[3] + '%';
  function setSpot(src, p) { return src.replace(/<img\b[^>]*>/, (m) => { const v = p ? p.map((x) => Math.round(x)).join(',') : 'off'; return /\sdata-pt="[^"]*"/.test(m) ? m.replace(/\sdata-pt="[^"]*"/, ' data-pt="' + v + '"') : m.replace(/(\ssrc="[^"]*")|(\s*\/?>)$/, (x, s) => s ? s + ' data-pt="' + v + '"' : ' data-pt="' + v + '"' + x); }); }
  function photoWrap(doc, el) {
    if (!el.matches || !el.matches('figure.plate')) return; const im = el.firstElementChild; if (!im || im.tagName !== 'IMG') return;
    const w = doc.createElement('span'), p = spot(im.getAttribute('data-pt')); w.className = 'ptw'; im.replaceWith(w); w.appendChild(im); if (p) { w.setAttribute('style', spotCss(p)); const i = doc.createElement('i'); i.className = 'pt'; w.appendChild(i); }
  }

  function renderBlock(doc, b, next, ctx) {
    const mk = (tag, n) => { const e = doc.createElement(tag); if (n != null) { e.setAttribute('data-s', n); fill(e, n); } return e; };
    const fill = (e, n) => { const st = b.type === 'p' ? next : null; build(doc, parseInline(b.parts[n * 2 + 1], b.mode, st), e, ctx); if (!e.firstChild) e.appendChild(doc.createElement('br')); else seal(e); };
    const N = (b.parts.length - 1) / 2; let el;
    if (b.type === 'p') el = mk('p', 0);
    else if (/^h\d$/.test(b.type)) el = mk(b.type, 0);
    else if (b.type === 'quote') { el = mk('blockquote'); if (b.rq) el.className = 'rq'; for (let i = 0; i < N; i++) el.appendChild(mk('p', i)); }
    else if (b.type === 'ol' || b.type === 'ul') { el = mk(b.type); if (b.start > 1) el.setAttribute('start', b.start); if (ctx && ctx.inRefs) el.className = 'refl'; for (let i = 0; i < N; i++) el.appendChild(mk('li', i)); }
    else if (b.type === 'gloss') { el = mk('div'); el.className = 'ed-gloss'; for (let i = 0; i < N; i++) { const p = doc.createElement('p'), g = doc.createElement('span'); p.className = 'gloss'; g.className = 'gm'; g.setAttribute('contenteditable', 'false'); g.textContent = '*'.repeat(b.stars[i]); p.appendChild(g); p.appendChild(mk('span', i)); el.appendChild(p); } }
    else if (b.type === 'table') {
      el = mk('div'); el.className = 'tw'; const t = doc.createElement('table'), hd = doc.createElement('thead'), bd = doc.createElement('tbody'); t.append(hd, bd); el.appendChild(t); el.setAttribute('contenteditable', 'false');
      b.rows.forEach((r, k) => { const tr = doc.createElement('tr'); r.forEach((n, c) => { const x = mk(k ? 'td' : 'th', n); x.setAttribute('contenteditable', 'true'); if (b.align && b.align[c]) x.style.textAlign = b.align[c]; tr.appendChild(x); }); (k ? bd : hd).appendChild(tr); });
    } else {
      const t = doc.createElement('template'); let h = b.parts[0];
      for (let i = 0; i < N; i++) h += '<ed-slot data-n="' + i + '"></ed-slot>' + b.parts[i * 2 + 2];
      h = h.replace(/\\\*/g, '*'); if (ctx && ctx.ink) h = h.replace(/#FF3D00/gi, ctx.ink); t.innerHTML = h; imgs(t.content);
      const kids = [...t.content.children];
      if (kids.length === 1 && ![...t.content.childNodes].some((n) => n.nodeType === 3 && n.data.trim())) el = kids[0]; else { el = doc.createElement('div'); el.append(...t.content.childNodes); if (!kids.length) { el.className = 'ed-note'; el.textContent = '숨은 메모'; } }
      photoWrap(doc, el);
      if (!b.text) el.setAttribute('contenteditable', 'false');
      el.querySelectorAll('ed-slot').forEach((s) => { const p = s.parentNode, n = +s.getAttribute('data-n'); s.remove(); p.setAttribute('data-s', n); if (!b.text) p.setAttribute('contenteditable', 'true'); fill(p, n); });
    }
    el.setAttribute('data-b', b.id); el.setAttribute('data-t', b.type); return el;
  }

  // ================================================================ 화면 → 원고
  const isB = (e) => /^(strong|b)$/i.test(e.tagName), isI = (e) => /^(em|i)$/i.test(e.tagName);
  function inlineSrc(el, mode, esc, tags) {
    let out = '';
    el.childNodes.forEach((n) => {
      if (n.nodeType === 3) { let s = n.data.replace(/[\u200B\uFEFF]/g, ''); if (esc) s = s.replace(/&(?=#?\w+;)/g, '&amp;').replace(/<(?=[a-zA-Z/!])/g, '&lt;').replace(mode === 'md' ? /[*`]/g : /(?!)/g, (c) => '&#' + c.charCodeAt(0) + ';').replace(/\[(?=[^\]]*\]\()|\[(?=\^\d)/g, '&#91;'); out += s; return; }
      if (n.nodeType !== 1) return;
      if (n.hasAttribute('data-src')) { out += n.getAttribute('data-src'); return; }
      if (n.tagName === 'BR') { if (n !== el.lastChild) out += '<br>'; return; }
      const inner = inlineSrc(n, mode, esc, tags);
      let o = n.getAttribute('data-o'), c = n.getAttribute('data-c');
      if (o == null) { if (isB(n)) o = c = mode === 'md' ? '**' : null, o == null && (o = '<b>', c = '</b>'); else if (isI(n)) { o = mode === 'md' ? '*' : '<i>'; c = mode === 'md' ? '*' : '</i>'; } else { out += inner; return; } }
      if (!inner) return;
      if (tags && /^\\?\*/.test(o)) { const g = isB(n) ? 'strong' : 'em'; out += '<' + g + '>' + inner + '</' + g + '>'; return; }
      if (/^\\?\*/.test(o)) { const m = inner.match(/^(\s*)([\s\S]*?)(\s*)$/); out += m[2] ? m[1] + o + m[2] + c + m[3] : inner; } else out += o + inner + c;
    });
    return out;
  }
  const seen = (el) => { let s = ''; el.childNodes.forEach((n) => { if (n.nodeType === 3) s += n.data.replace(/[\u200B\uFEFF]/g, ''); else if (n.nodeType === 1) { if (n.hasAttribute('data-src')) s += n.tagName === 'SUP' || n.tagName === 'BR' || n.tagName === 'IMG' ? '\uFFFC' : n.textContent; else if (n.tagName === 'BR') s += n !== el.lastChild ? '\uFFFC' : ''; else s += seen(n); } }); return s; };
  const squash = (s) => s.replace(/[\s\u00a0]+/g, ' ').trim();

  // 고친 글을 원고 글자로. 다시 읽었을 때 화면과 같은 글이 되는지 확인하고, 다르면 특수 기호를 풀어 쓴다
  function slotSrc(el, mode, o) {
    o = o || {};
    const tidy = (s) => { s = s.replace(/\u00a0/g, o.nbsp ? '\u00a0' : ' '); if (o.cell) s = s.replace(/\n/g, ' ').replace(/(^|[^\\])\|/g, '$1&#124;'); return o.keep ? s : s.trim(); };
    const norm = (e) => isB(e) ? 'b' : isI(e) ? 'i' : e.tagName.toLowerCase(), tag = (g) => g === 'strong' ? 'b' : g === 'em' ? 'i' : g;
    const sigD = (p) => [...p.querySelectorAll('[data-o],strong,em,b,i')].map((e) => norm(e) + squash(seen(e))).filter((x) => x.length > 1).join('|');
    const sigN = (L) => L.map((n) => n.k === 'w' ? [tag(n.tag) + squash(plain(n.kids)), sigN(n.kids)].filter((x) => x.length > 1).join('|') : '').filter(Boolean).join('|');
    const want = squash(seen(el)), form = sigD(el); let s = null;
    for (const [esc, tags] of [[false, false], [true, false], [false, true], [true, true]]) { const c = tidy(inlineSrc(el, mode, esc, tags)), n = parseInline(c, mode, o.stars); if (s == null) s = c; if (squash(plain(n)) === want && sigN(n) === form) { s = c; break; } }
    if (o.lead) s = s.replace(/^(\d+)\.(?=\s)/, '$1&#46;').replace(/^(#(?=#{0,5}\s*\S)|>|[-+](?=\s)|\*(?=\s)|\|)/, (c) => '&#' + c.charCodeAt(0) + ';').replace(/^\[(?=(\\?\*){1,3}\])/, '&#91;').replace(RE_HTML, (m) => '&#8203;' + m);
    return s;
  }

  function blockSrc(el, b, snap, next) {
    const t = el.getAttribute('data-t'), S = el.hasAttribute('data-s') ? [el] : [...el.querySelectorAll('[data-s]')];
    const stars = []; for (let g = next; g && g.getAttribute('data-t') === 'gloss'; g = g.nextElementSibling) g.querySelectorAll('.gm').forEach((x) => stars.push(x.textContent.length));
    if (b && b.type === t && S.length === (b.parts.length - 1) / 2 && S.every((s, i) => +s.getAttribute('data-s') === i)) {
      let out = b.parts[0], alive = false, same = true;
      S.forEach((s, i) => { let v = b.parts[i * 2 + 1]; if (!snap || snap[i] !== s.innerHTML) { v = slotSrc(s, b.mode, { cell: t === 'table', lead: t === 'p', stars: t === 'p' ? stars : null, nbsp: v.includes('\u00a0') }); same = false; } if (v.trim()) alive = true; out += v + b.parts[i * 2 + 2]; });
      if (same) return b.src;
      return alive || t === 'table' || t === 'html' && !b.text ? out : null;
    }
    const L = S.map((s) => slotSrc(s, t === 'html' ? 'html' : 'md', { cell: t === 'table', lead: t === 'p', stars: t === 'p' ? stars : null }));
    if (t === 'p') return L[0] || null;
    if (/^h\d$/.test(t)) return L[0] ? '#'.repeat(+t[1]) + ' ' + L[0] : null;
    if (t === 'quote') { const Q = L.filter(Boolean), rq = el.classList.contains('rq'); return Q.length ? '> ' + (rq ? (el.ownerDocument.documentElement.lang === 'en' ? '[Question] ' : '[질문] ') : '') + Q.join('\n>\n> ') : null; }
    if (t === 'ul' || t === 'ol') { const Q = L.filter(Boolean), st = parseInt(el.getAttribute('start'), 10) || 1; return Q.length ? Q.map((x, i) => (t === 'ul' ? '- ' : (st + i) + '. ') + x).join('\n') : null; }
    if (t === 'gloss') { const G = [...el.querySelectorAll('.gm')]; const Q = L.map((x, i) => x && '[' + (G[i] ? G[i].textContent : '*') + '] ' + x).filter(Boolean); return Q.length ? Q.join('\n') : null; }
    if (t === 'table') {
      const R = [...el.querySelectorAll('tr')]; if (!R.length) return null; let k = 0;
      const rows = R.map((r) => '| ' + [...r.children].map(() => L[k++] || ' ').join(' | ') + ' |');
      const al = [...R[0].children].map((c) => ({ center: ':---:', right: '---:', left: ':---' }[c.style.textAlign] || '---'));
      return [rows[0], '|' + al.join('|') + '|', ...rows.slice(1)].join('\n');
    }
    return b ? b.src : null;
  }

  // ================================================================ 두 원고 비교 (저장 전에 보여 줄 것)
  function diffDoc(a, b) {
    const A = parseDoc(a).blocks.map((x) => x.src), B = parseDoc(b).blocks.map((x) => x.src);
    let s = 0, ea = A.length, eb = B.length; while (s < ea && s < eb && A[s] === B[s]) s++; while (ea > s && eb > s && A[ea - 1] === B[eb - 1]) ea--, eb--;
    const X = A.slice(s, ea), Y = B.slice(s, eb), out = [], n = X.length, m = Y.length;
    if (n * m > 4e6) return [{ kind: 'many', before: X.join('\n\n'), after: Y.join('\n\n'), n, m }];
    const T = Array.from({ length: n + 1 }, () => new Uint16Array(m + 1));
    for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) T[i][j] = X[i] === Y[j] ? T[i + 1][j + 1] + 1 : Math.max(T[i + 1][j], T[i][j + 1]);
    let i = 0, j = 0, del = [], add = [];
    const flush = () => { const k = Math.min(del.length, add.length); for (let q = 0; q < k; q++) out.push({ kind: 'changed', before: del[q], after: add[q] }); del.slice(k).forEach((x) => out.push({ kind: 'removed', before: x, after: '' })); add.slice(k).forEach((x) => out.push({ kind: 'added', before: '', after: x })); del = []; add = []; };
    while (i < n || j < m) { if (i < n && j < m && X[i] === Y[j]) { flush(); i++; j++; } else if (j >= m || (i < n && T[i + 1][j] >= T[i][j + 1])) del.push(X[i++]); else add.push(Y[j++]); }
    flush(); return out;
  }

  // ================================================================ 편집기
  function Editor(box, o) { // box: 편집할 요소(#doc), o: {image, change, pick, refs}
    const doc = box.ownerDocument, win = doc.defaultView, ed = this;
    const map = new Map(), snap = new Map(); let tail = '', lead = [], order = [], composing = false, cacheH = new WeakMap(), cacheS = new WeakMap(), H = [], hi = -1, timer = 0, muted = false, picked = null;
    const top = (n) => { while (n && n.parentNode !== box) n = n.parentNode; return n; };
    const el = (n) => n && n.nodeType === 1 ? n : n && n.parentElement;
    const unit = (n) => { n = el(n); const u = n && n.closest('[data-s]'); return u && box.contains(u) ? u : null; };
    const units = () => [...box.querySelectorAll('[data-s]')];
    const T = (e) => e && e.getAttribute('data-t');
    const flow = (b) => /^(p|h\d|quote|ol|ul)$/.test(T(b) || '');
    const sel = () => { const s = win.getSelection(); return s.rangeCount && box.contains(s.anchorNode) ? s.getRangeAt(0) : null; };

    // ---- 자리 계산: 글자는 1, 각주 같은 덩어리도 1
    const isSep = (n) => n.nodeType === 1 && n.className === 'ed-sep', leaf = (n) => n.nodeType === 3 || (n.nodeType === 1 && (n.hasAttribute('data-src') || n.tagName === 'BR' || n.tagName === 'IMG'));
    const size = (n) => n.nodeType === 3 ? n.data.length : 1;
    function walk(u, f) { (function go(p) { for (const c of [...p.childNodes]) { if (isSep(c)) continue; if (leaf(c)) { if (f(c) === false) return false; } else if (c.nodeType === 1 && go(c) === false) return false; } })(u); }
    const len = (u) => { let k = 0; walk(u, (n) => { if (n.nodeType === 1 && n.tagName === 'BR' && !n.hasAttribute('data-src') && n === u.lastChild) return; k += size(n); }); return k; };
    function off(u, node, at) {
      if (node.nodeType === 3) { let k = 0, r = 0; walk(u, (n) => { if (n === node) { r = k + at; return false; } k += size(n); r = k; }); return Math.min(r, len(u)); }
      let k = 0, r = null; const mark = node.childNodes[at] || null;
      if (!mark) { // 요소의 끝
        const last = node; walk(u, (n) => { if (last.contains(n) || (last.compareDocumentPosition(n) & 2)) k += size(n); }); return Math.min(k, len(u));
      }
      walk(u, (n) => { if (n === mark || mark.contains(n) || (mark.compareDocumentPosition(n) & 4)) { r = k; return false; } k += size(n); }); return Math.min(r == null ? k : r, len(u));
    }
    function pos(u, k) {
      let hit = null, lastT = null; walk(u, (n) => { const s = size(n); if (n.nodeType === 3) { if (k <= s) { hit = [n, k]; return false; } lastT = n; } else if (k === 0) { hit = [n.parentNode, [...n.parentNode.childNodes].indexOf(n)]; return false; } else if (k === 1) { const nx = n.nextSibling; hit = nx && nx.nodeType === 3 ? [nx, 0] : [n.parentNode, [...n.parentNode.childNodes].indexOf(n) + 1]; return false; } k -= s; });
      return hit || (lastT ? [lastT, lastT.data.length] : [u, 0]);
    }
    function caret(u, a, u2, b) {
      const r = doc.createRange(), p = pos(u, a); r.setStart(p[0], p[1]); if (u2) { const q = pos(u2, b); r.setEnd(q[0], q[1]); } else r.collapse(true);
      const s = win.getSelection(); s.removeAllRanges(); s.addRange(r);
      const h = u.closest('[contenteditable=true]'); if (h && h !== box && h.focus && doc.activeElement !== h) h.focus({ preventScroll: true }), s.removeAllRanges(), s.addRange(r);
    }
    // 고른 범위를 (글 자리, 위치) 짝으로. 다음 문단 맨 앞까지 걸친 선택은 앞 문단 끝으로 당긴다
    function range() {
      const r = sel(); if (!r) return null; const U = units(); if (!U.length) return null;
      let a = unit(r.startContainer), b = unit(r.endContainer), x, y;
      const cmp = (u, n, k) => { const q = doc.createRange(); q.selectNodeContents(u); return q.comparePoint(n, k); };
      if (a) x = off(a, r.startContainer, r.startOffset); else { a = U.find((u) => cmp(u, r.startContainer, r.startOffset) <= 0); if (!a) return null; x = 0; }
      if (b) y = off(b, r.endContainer, r.endOffset); else { b = [...U].reverse().find((u) => cmp(u, r.endContainer, r.endOffset) >= 0); if (!b) return null; y = len(b); }
      if (a !== b && y === 0) { const i = U.indexOf(b); if (i > 0 && U.indexOf(a) <= i - 1) { b = U[i - 1]; y = len(b); } }
      if (a !== b && U.indexOf(a) > U.indexOf(b)) { b = a; y = x; }
      return { a, x, b, y, flat: r.collapsed || (a === b && x === y), between: U.slice(U.indexOf(a), U.indexOf(b) + 1) };
    }

    // ---- 글자 단위로 풀었다가 다시 묶기 (굵게, 링크)
    function runs(u) { const R = []; (function go(p, st) { p.childNodes.forEach((c) => { if (c.nodeType === 3) for (const ch of c.data) R.push({ ch, st }); else if (isSep(c)) return; else if (leaf(c)) { if (!(c.tagName === 'BR' && !c.hasAttribute('data-src') && c === u.lastChild)) R.push({ node: c, st }); } else if (c.nodeType === 1) go(c, st.concat(c)); }); })(u, []); return R; }
    function rebuild(u, R) {
      const frag = doc.createDocumentFragment();
      (function put(p, L, d) {
        let i = 0; while (i < L.length) {
          const w = L[i].st[d];
          if (!w) { if (L[i].node) { p.appendChild(L[i].node.cloneNode(true)); i++; } else { let s = ''; while (i < L.length && !L[i].st[d] && !L[i].node) s += L[i++].ch; p.appendChild(doc.createTextNode(s)); } continue; }
          let j = i; while (j < L.length && L[j].st[d] === w) j++;
          const e = w.cloneNode(false); put(e, L.slice(i, j), d + 1); p.appendChild(e); i = j;
        }
      })(frag, R, 0);
      u.replaceChildren(frag); join(u); if (!u.firstChild) u.appendChild(doc.createElement('br')); else seal(u);
    }
    function join(p) { [...p.childNodes].forEach((n) => { if (n.nodeType !== 1 || !n.hasAttribute('data-o')) return; const v = n.previousSibling; if (v && v.nodeType === 1 && v.hasAttribute('data-o') && ((isB(v) && isB(n)) || (isI(v) && isI(n)))) { while (n.firstChild) v.appendChild(n.firstChild); n.remove(); n = v; } join(n); }); }
    const ulen = (R, k) => { let n = 0, i = 0; while (i < R.length && n < k) { n += R[i].node ? 1 : R[i].ch.length; i++; } return i; };
    const mode = (u) => T(top(u)) === 'html' ? 'html' : 'md';
    const slice = (u, a, b) => { const R = runs(u); return [R, ulen(R, a), ulen(R, b)]; };
    function wrapEl(tag, m, href) { const w = doc.createElement(tag); const s = { strong: ['**', '**', '<b>', '</b>'], em: ['*', '*', '<i>', '</i>'] }[tag] || ['[', '](' + href + ')', '<a href="' + href + '">', '</a>']; w.setAttribute('data-o', m === 'md' ? s[0] : s[2]); w.setAttribute('data-c', m === 'md' ? s[1] : s[3]); if (href) w.setAttribute('href', href); return w; }
    const parts = (g) => g.between.map((u) => [u, u === g.a ? g.x : 0, u === g.b ? g.y : len(u)]).filter((p) => p[2] > p[1]);
    function mark(test, tag, href, force) {
      const g = range(); if (!g || g.flat) return false; const P = parts(g), L = P.map(([u, a, b]) => slice(u, a, b));
      const on = force != null ? !force : L.every(([R, a, b]) => R.slice(a, b).every((r) => r.node || /\s/.test(r.ch) || r.st.some(test)));
      P.forEach(([u], k) => { const [R, a, b] = L[k], w = wrapEl(tag, mode(u), href); for (let i = a; i < b; i++) { R[i].st = R[i].st.filter((e) => !test(e)); if (!on) R[i].st = tag === 'a' ? [w, ...R[i].st] : [...R[i].st, w]; } rebuild(u, R); });
      caret(g.a, g.x, g.b, g.y); return true;
    }

    // ---- 문단 다루기
    const newP = (tag) => { const p = doc.createElement(tag || 'p'); p.setAttribute('data-t', tag || 'p'); p.setAttribute('data-s', '0'); p.appendChild(doc.createElement('br')); return p; };
    const setKids = (e, frag) => { e.replaceChildren(); if (frag) e.appendChild(frag); clean(e); if (!e.textContent && !e.querySelector('[data-src],img')) { e.replaceChildren(doc.createElement('br')); } };
    function clean(e) { e.querySelectorAll('.ed-sep').forEach((x) => { const n = x.nextSibling; if (n && n.nodeName === 'BR' && !n.hasAttribute('data-src')) n.remove(); x.remove(); }); e.querySelectorAll('[data-o]').forEach((w) => { if (!w.textContent && !w.querySelector('[data-src],img')) w.remove(); }); const l = e.lastChild; if (l && l.nodeName === 'BR' && !l.hasAttribute('data-src') && len(e)) l.remove(); if (e.lastChild && e.hasAttribute('data-s')) seal(e); }
    const cutFrom = (u, a, b) => { const r = doc.createRange(), p = pos(u, a), q = pos(u, b); r.setStart(p[0], p[1]); r.setEnd(q[0], q[1]); if (a === 0) r.setStart(u, 0); if (b >= len(u)) r.setEnd(u, u.childNodes.length); const f = r.extractContents(); clean(u); if (!u.firstChild || (!len(u) && !u.querySelector('br'))) u.appendChild(doc.createElement('br')); return f; };
    const afterGloss = (b) => { const n = b.nextElementSibling; return n && T(n) === 'gloss' ? n : b; };

    function split() {
      let g = range(); if (!g) return; if (!g.flat) { removeSel(); g = range(); if (!g) return; }
      const u = g.a, b = top(u), t = T(b), n = len(u), x = g.x;
      if (t === 'table' || (t === 'html' && !b.hasAttribute('data-s'))) { if (t === 'html') { const p = newP(); b.after(p); caret(p, 0); } else insertBr(); return; }
      if (t === 'gloss' || t === 'html') { const p = newP(); b.after(p); caret(p, 0); return; }
      if (t === 'quote') {
        if (x < n) { const f = cutFrom(u, x, n), p = doc.createElement('p'); p.setAttribute('data-s', '0'); setKids(p, f); u.after(p); caret(p, 0); return; }
        const p = newP(); b.after(p); if (!n && u !== b.firstElementChild) u.remove(); caret(p, 0); return;
      }
      if (t === 'ol' || t === 'ul') {
        if (!n) { const rest = []; let s = u.nextElementSibling; while (s) { rest.push(s); s = s.nextElementSibling; } const p = newP(); b.after(p); if (rest.length) { const l2 = doc.createElement(t); l2.setAttribute('data-t', t); l2.append(...rest); p.after(l2); } u.remove(); if (!b.children.length) b.remove(); caret(p, 0); return; }
        const li = doc.createElement('li'); li.setAttribute('data-s', '0'); setKids(li, x < n ? cutFrom(u, x, n) : null); u.after(li); caret(li, 0); return;
      }
      if (x === 0 && n) { const p = newP(); b.before(p); caret(u, 0); return; }
      const f = x < n ? cutFrom(u, x, n) : null, p = newP(); if (f) setKids(p, f);
      if (T(b.nextElementSibling) === 'gloss' && !(f && p.querySelector('.gref'))) afterGloss(b).after(p); else b.after(p);
      caret(p, 0);
    }
    function insertBr() { let g = range(); if (!g) return; if (!g.flat) { removeSel(); g = range(); } const u = g.a, [R, a] = slice(u, g.x, g.x), br = doc.createElement('br'); br.setAttribute('data-src', '<br>'); R.splice(a, 0, { node: br, st: a ? R[a - 1].st : [] }); rebuild(u, R); if (g.x + 1 >= len(u)) u.appendChild(doc.createElement('br')); caret(u, g.x + 1); }
    const drop = (u) => { const b = top(u); if (u === b) { b.remove(); return; } const p = u.closest('.gloss'); (p && b.contains(p) ? p : u).remove(); if (!b.querySelector('[data-s]')) b.remove(); };
    function merge(a, b) { const k = len(a); clean(a); if (a.lastChild && a.lastChild.nodeName === 'BR' && !a.lastChild.hasAttribute('data-src')) a.lastChild.remove(); const f = doc.createDocumentFragment(); while (b.firstChild) f.appendChild(b.firstChild); a.querySelectorAll('.ed-sep').forEach((x) => { if (x.nextSibling && x.nextSibling.nodeName === 'BR') x.nextSibling.remove(); x.remove(); }); a.appendChild(f); drop(b); clean(a); join(a); if (!a.firstChild) a.appendChild(doc.createElement('br')); caret(a, k); }
    function removeSel() {
      const g = range(); if (!g || g.flat) return false;
      if (g.a === g.b) { const [R, a, b] = slice(g.a, g.x, g.y); R.splice(a, b - a); rebuild(g.a, R); caret(g.a, g.x); return true; }
      const A = top(g.a), B = top(g.b), mid = []; let n = A.nextElementSibling; if (A !== B) while (n && n !== B) { mid.push(n); n = n.nextElementSibling; } mid.forEach((e) => e.remove());
      g.between.slice(1, -1).forEach((u) => { if (box.contains(u)) { const t = T(top(u)); if (t === 'table' || t === 'html') { u.replaceChildren(doc.createElement('br')); } else drop(u); } });
      cutFrom(g.a, g.x, len(g.a)); cutFrom(g.b, 0, g.y);
      if (flow(A) && flow(B)) merge(g.a, g.b); else { if (flow(B) && !len(g.b)) drop(g.b); caret(g.a, Math.min(g.x, len(g.a))); }
      if (!box.firstElementChild) { const p = newP(); box.appendChild(p); caret(p, 0); }
      return true;
    }
    function toP(u) { // 인용이나 목록 한 줄을 보통 문단으로
      const b = top(u), t = T(b), p = newP(), rest = []; let s = u.nextElementSibling; while (s) { rest.push(s); s = s.nextElementSibling; }
      const f = doc.createDocumentFragment(); while (u.firstChild) f.appendChild(u.firstChild); setKids(p, f); b.after(p);
      if (rest.length) { const r = doc.createElement(b.tagName); r.className = b.className; r.setAttribute('data-t', t); r.append(...rest); p.after(r); }
      u.remove(); if (!b.querySelector('[data-s]')) b.remove(); caret(p, 0);
    }
    function back() {
      const g = range(); if (!g || !g.flat || g.x) return false; const u = g.a, b = top(u), t = T(b);
      if (t === 'table' || t === 'gloss' || (t === 'html')) return true;
      if (t === 'quote' || t === 'ol' || t === 'ul') { const pv = u.previousElementSibling; if (pv && t !== 'quote') merge(pv, u); else toP(u); return true; }
      const pv = b.previousElementSibling; if (!pv) { if (/^h/.test(t)) setType('p'); return true; }
      if (flow(pv)) { const L = pv.hasAttribute('data-s') ? pv : pv.lastElementChild; if (!len(L) && pv.hasAttribute('data-s')) { pv.remove(); caret(u, 0); } else merge(L, u); } else { if (!len(u)) b.remove(); pick(pv); }
      return true;
    }
    function fwd() {
      const g = range(); if (!g || !g.flat || g.x < len(g.a)) return false; const u = g.a, b = top(u), t = T(b); if (!flow(b)) return true;
      const sb = u !== b && u.nextElementSibling; if (sb) { merge(u, sb); return true; }
      const nx = b.nextElementSibling; if (!nx) return true;
      if (flow(nx)) { const F = nx.hasAttribute('data-s') ? nx : nx.firstElementChild; if (!len(u) && u === b) { b.remove(); caret(F, 0); } else merge(u, F); } else { if (!len(u) && u === b) b.remove(); pick(nx); }
      return true;
    }
    function setType(t) {
      const g = range(); if (!g) return; const B = [...new Set(g.between.map(top))].filter(flow); if (!B.length) return;
      const U = g.between.filter((u) => flow(top(u)));
      // 고른 줄이 든 덩어리를 줄로 풀고 새 모양으로 다시 묶는다
      const out = [], anchor = doc.createComment(''); B[0].before(anchor);
      B.forEach((b) => { const list = b.hasAttribute('data-s') ? [b] : [...b.children]; list.forEach((u) => { const f = doc.createDocumentFragment(), was = T(b), cls = b.className; while (u.firstChild) f.appendChild(u.firstChild); out.push({ u, f, on: U.includes(u), was, cls }); }); });
      let cur = null, curKey = null; const M = new Map();
      const put = (e) => anchor.before(e);
      out.forEach((q) => {
        const k = q.on ? t : q.was === 'quote' && /rq/.test(q.cls) ? 'rq' : q.was;
        if (/^(p|h\d)$/.test(k)) { const e = newP(k); setKids(e, q.f); put(e); cur = null; M.set(q.u, e); return; }
        if (!cur || curKey !== k) { cur = doc.createElement(k === 'ul' || k === 'ol' ? k : 'blockquote'); cur.setAttribute('data-t', k === 'rq' ? 'quote' : k); if (k === 'rq') cur.className = 'rq'; put(cur); curKey = k; }
        const e = doc.createElement(k === 'ul' || k === 'ol' ? 'li' : 'p'); e.setAttribute('data-s', '0'); setKids(e, q.f); cur.appendChild(e); M.set(q.u, e);
      });
      B.forEach((b) => b.remove()); anchor.remove();
      const a = M.get(g.a) || M.get(U[0]), b = M.get(g.b) || M.get(U[U.length - 1]); caret(a, Math.min(g.x, len(a)), b, Math.min(g.y, len(b)));
    }

    // ---- 고른 덩어리(표, 그림)
    function pick(b) { box.querySelectorAll('.ed-pick').forEach((x) => { x.classList.remove('ed-pick'); if (!x.className) x.removeAttribute('class'); }); picked = b || null; if (b) { b.classList.add('ed-pick'); const s = win.getSelection(); if (s.rangeCount && !b.contains(s.anchorNode)) s.removeAllRanges(); box.focus && doc.activeElement !== box && !b.contains(doc.activeElement) && box.focus({ preventScroll: true }); } o.pick && o.pick(b || null); }
    ed.pick = pick; ed.picked = () => picked && box.contains(picked) ? picked : null;

    // ---- 원고 넣고 빼기
    function refsOf(blocks) { const r = {}; let on = false; blocks.forEach((b) => { if (/^h\d$/.test(b.type)) on = /참고\s*문헌|References/i.test(b.src); else if (on && b.type === 'ol') b.parts.forEach((p, i) => { if (i % 2) r[b.start + (i - 1) / 2] = plain(parseInline(p, 'md')).slice(0, 300); }); }); return r; }
    function render(src) {
      const d = parseDoc(src), ctx = { refs: refsOf(d.blocks), inRefs: false, ink: o.ink }, f = doc.createDocumentFragment(), E = [];
      d.blocks.forEach((b, i) => { if (/^h\d$/.test(b.type)) ctx.inRefs = /참고\s*문헌|References/i.test(b.src); map.set(b.id, b); b.prev = i ? d.blocks[i - 1].id : null; const st = []; for (let k = i + 1; d.blocks[k] && d.blocks[k].type === 'gloss'; k++) st.push(...d.blocks[k].stars); const e = renderBlock(doc, b, st, ctx); E.push(e); f.appendChild(e); });
      return { d, f, E };
    }
    const shots = (E) => E.forEach((e) => { const S = e.hasAttribute('data-s') ? [e] : [...e.querySelectorAll('[data-s]')]; const a = []; S.forEach((s) => { a[+s.getAttribute('data-s')] = s.innerHTML; }); snap.set(e.getAttribute('data-b'), a); });
    ed.set = (src, keep) => {
      muted = true; const y = win.scrollY, { d, f, E } = render(src); box.replaceChildren(f); if (!E.length) box.appendChild(newP()); shots(E);
      tail = d.tail; lead = d.blocks.length ? [d.blocks[0].id, d.blocks[d.blocks.length - 1].id] : []; picked = null; o.pick && o.pick(null);
      fillImgs(box); obs.takeRecords(); cacheH = new WeakMap(); cacheS = new WeakMap(); if (!keep) { H = []; hi = -1; } muted = false; record(); if (keep) win.scrollTo(0, y);
    };
    ed.get = () => {
      sync(); const L = [...box.children]; let out = '', prev = null, any = false;
      L.forEach((e, i) => {
        const id = e.getAttribute('data-b'), b = map.get(id); let s = cacheS.get(e); const nx = L[i + 1];
        if (s === undefined || (nx && T(nx) === 'gloss') || T(e) === 'gloss') { s = blockSrc(e, b, snap.get(id), nx); cacheS.set(e, s); }
        if (s == null) return;
        const keepSep = b && (b.prev === prev && (any || b.prev === null)); out += keepSep ? b.sep : any ? (T(e) === 'gloss' || !b || !/\n\s*\n/.test(b.sep) ? '\n\n' : b.sep) : '';
        out += s; prev = (b && b.alias) || id || '?'; any = true;
      });
      return any ? out + (prev === lead[1] ? tail : tail.trim() ? '\n\n' + tail.trim() : '') : '';
    };
    // 화면에 있는 덩어리마다 원고 몇 번째 글자에서 시작하는지
    ed.offsetOf = (e) => { const s = ed.get(), v = cacheS.get(e); return v ? s.indexOf(v) : -1; };
    ed.blockAt = (k) => { const L = [...box.children]; let p = 0; const s = ed.get(); for (const e of L) { const v = cacheS.get(e); if (v == null) continue; const i = s.indexOf(v, p); if (i < 0) continue; if (i + v.length >= k) return e; p = i + v.length; } return L[L.length - 1]; };

    async function fillImgs(p) { for (const im of p.querySelectorAll('img[data-img]:not([src])')) { const k = im.getAttribute('data-img'); if (!o.image) continue; o.image(k).then((u) => { muted = true; im.src = u; obs.takeRecords(); muted = false; }, () => { im.alt = im.alt || '사진을 불러오지 못했다'; }); } }

    // ---- 되돌리기: 덩어리 목록을 통째로 기억하되 안 바뀐 것은 같은 글자를 나눠 쓴다
    const obs = new win.MutationObserver((L) => { if (!muted) dirty(L); });
    function dirty(L) { L.forEach((m) => { if (m.type === 'attributes' && /^(class|src|title|alt)$/.test(m.attributeName)) { const t = top(m.target); if (t) cacheH.delete(t); return; } const t = m.target === box ? null : top(m.target); if (t) { cacheH.delete(t); cacheS.delete(t); } }); }
    obs.observe(box, { childList: true, subtree: true, characterData: true, attributes: true });
    // 브라우저가 제멋대로 만든 조각을 편집기가 아는 모양으로 되돌린다. 글자를 잃지 않기 위한 안전장치
    function repair() {
      if (composing) return;
      [...box.childNodes].forEach((n) => {
        if (n.nodeType === 3) { if (!n.data.trim()) { n.remove(); return; } const p = doc.createElement('p'); p.setAttribute('data-t', 'p'); p.setAttribute('data-s', '0'); n.replaceWith(p); p.appendChild(n); return; }
        if (n.nodeType !== 1) return; if (!T(n)) { if (n.tagName === 'BR') { n.remove(); return; } const p = newP(); p.replaceChildren(...(n.childNodes.length ? [...n.childNodes] : [n.cloneNode(true)])); n.replaceWith(p); return; }
        if (/^(quote|ol|ul)$/.test(T(n))) [...n.childNodes].forEach((c) => { if (c.nodeType === 1 && /^(P|LI|DIV)$/.test(c.tagName)) { if (!c.hasAttribute('data-s')) c.setAttribute('data-s', '0'); } else if (c.textContent.trim()) { const e = doc.createElement(T(n) === 'quote' ? 'p' : 'li'); e.setAttribute('data-s', '0'); c.replaceWith(e); e.appendChild(c); } else c.remove(); });
      });
      if (!box.firstElementChild) box.appendChild(newP());
    }
    const sync = () => { repair(); dirty(obs.takeRecords()); };
    const strip = (s) => s.replace(/<ed-pt\b[\s\S]*?<\/ed-pt>/g, '').replace(/ ed-pick\b|\bed-pick ?/g, '').replace(/ class=""/g, '');
    function state() { sync(); return [...box.children].map((e) => { let h = cacheH.get(e); if (h === undefined) { h = strip(e.outerHTML); cacheH.set(e, h); } return h; }); }
    const where = () => { const g = range(), U = units(); return g ? [U.indexOf(g.a), g.x, U.indexOf(g.b), g.y] : null; };
    function record() { clearTimeout(timer); const s = state(), c = H[hi]; if (c && c.s.length === s.length && c.s.every((x, i) => x === s[i])) { c.p = where() || c.p; return; } H = H.slice(0, hi + 1); H.push({ s, p: where() }); if (H.length > 200) H.shift(); hi = H.length - 1; o.change && o.change(); }
    function go(k) {
      record(); const t = H[hi + k]; if (!t) return; hi += k; const cur = state(), L = [...box.children]; let a = 0, x = cur.length, y = t.s.length; while (a < x && a < y && cur[a] === t.s[a]) a++; while (x > a && y > a && cur[x - 1] === t.s[y - 1]) x--, y--;
      const ref = L[x] || null; L.slice(a, x).forEach((e) => e.remove()); const tp = doc.createElement('template'); tp.innerHTML = t.s.slice(a, y).join(''); [...tp.content.children].forEach((e) => box.insertBefore(e, ref)); fillImgs(box); pick(null);
      const U = units(), p = t.p; if (p && U[p[0]]) { caret(U[p[0]], Math.min(p[1], len(U[p[0]])), U[p[2]] || U[p[0]], Math.min(p[3], len(U[p[2]] || U[p[0]]))); const q = U[p[0]]; const r = q.getBoundingClientRect ? q.getBoundingClientRect() : null; if (r && (r.bottom < 60 || r.top > win.innerHeight - 40) && q.scrollIntoView) q.scrollIntoView({ block: 'center' }); }
      o.change && o.change();
    }
    ed.undo = () => go(-1); ed.redo = () => go(1); ed.canUndo = () => hi > 0; ed.canRedo = () => hi < H.length - 1;
    const act = (f) => { record(); const r = f(); record(); return r; };
    ed.record = record;

    // ---- 명령
    ed.bold = () => act(() => mark(isB, 'strong')); ed.italic = () => act(() => mark(isI, 'em'));
    ed.link = (href) => act(() => mark((e) => e.tagName === 'A', 'a', href, !!href));
    ed.linkAt = () => { const g = range(); if (!g) return ''; const r = sel(), a = el(r.startContainer).closest('a[data-o]') || (r.startContainer.nodeType === 1 && r.startContainer.childNodes[r.startOffset] && el(r.startContainer.childNodes[r.startOffset]).closest('a[data-o]')); return a && box.contains(a) ? a.getAttribute('href') || '' : ''; };
    ed.type = (t) => act(() => setType(t));
    ed.info = () => { const g = range(); if (!g) return null; const b = top(g.a), t = T(b), r = sel(), e = el(r.startContainer); return { type: t === 'quote' && b.classList.contains('rq') ? 'rq' : t, flat: g.flat, bold: !!e.closest('strong,b'), italic: !!e.closest('em,i') }; };
    ed.insert = (src) => act(() => { // 원고 글자를 지금 자리 아래에 넣는다
      const g = range(), at = picked && box.contains(picked) ? picked : g ? top(g.a) : box.lastElementChild; const { f, E } = render(src); E.forEach((e) => { const b = map.get(e.getAttribute('data-b')); b.prev = '-'; });
      const a = at && afterGloss(at); if (a) a.after(f); else box.appendChild(f); shots(E); fillImgs(box);
      if (at && flow(at) && at.hasAttribute('data-s') && !len(at)) at.remove(); const L = E[E.length - 1]; if (!L.nextElementSibling) L.after(newP()); const s = L.matches('[data-s]') ? L : L.querySelector('[data-s]'); if (s) caret(s, 0); L.scrollIntoView && L.scrollIntoView({ block: 'nearest' }); return L;
    });
    ed.insertInline = (src) => act(() => { let g = range(); if (!g) return; if (!g.flat) { g.x = g.y; g.a = g.b; } const [R, a] = slice(g.a, g.x, g.x), t = doc.createElement('span'); build(doc, parseInline(src, mode(g.a)), t, {}); R.splice(a, 0, ...[...t.childNodes].map((n) => ({ node: n, st: a ? R[a - 1].st : [] }))); rebuild(g.a, R); caret(g.a, g.x + 1); });
    ed.source = (e) => { ed.get(); return cacheS.get(e) || ''; };
    ed.replace = (e, src) => act(() => {
      const { f, E } = render(src), was = map.get(e.getAttribute('data-b')); E.forEach((x) => { map.get(x.getAttribute('data-b')).prev = '-'; });
      if (E.length === 1 && was) { const n = map.get(E[0].getAttribute('data-b')); n.alias = was.alias || was.id; n.prev = was.prev; n.sep = was.sep; } // 앞뒤 빈 줄까지 그대로
      f.querySelectorAll('img[data-img]').forEach((im) => { const k = [...e.querySelectorAll('img[data-img]')].find((x) => x.getAttribute('data-img') === im.getAttribute('data-img')); if (k && k.getAttribute('src')) im.setAttribute('src', k.getAttribute('src')); }); e.before(f); e.remove(); shots(E); fillImgs(box); if (!box.firstElementChild) box.appendChild(newP()); pick(null); return E[0]; });
    // 사진 그라데이션: 끄는 동안은 화면만 바꾸고, 놓으면 원고에 적는다
    ed.photo = (e) => { const w = e && e.querySelector(':scope>.ptw'), im = w && w.querySelector('img'); return im ? { w, on: !!w.querySelector('.pt'), p: spot(im.getAttribute('data-pt')) || PT.slice() } : null; };
    ed.quiet = (f) => { muted = true; try { return f(); } finally { obs.takeRecords(); muted = false; } };
    ed.setSpot = (e, p) => { const n = ed.replace(e, setSpot(ed.source(e), p)); ed.pick(n); return n; };
    ed.remove = (e) => act(() => { const n = e.nextElementSibling || e.previousElementSibling; e.remove(); if (!box.firstElementChild) box.appendChild(newP()); pick(null); const u = n && (n.matches('[data-s]') ? n : n.querySelector('[data-s]')); if (u) caret(u, 0); });
    ed.move = (e, d) => act(() => { const s = d < 0 ? e.previousElementSibling : e.nextElementSibling; if (!s) return; d < 0 ? s.before(e) : s.after(e); e.scrollIntoView && e.scrollIntoView({ block: 'nearest' }); });
    ed.table = (e, what) => act(() => {
      const rows = [...e.querySelectorAll('tr')], g = range(), c = g && e.contains(g.a) ? g.a : rows[rows.length - 1].lastElementChild, tr = c.parentNode, k = [...tr.children].indexOf(c); let to = null;
      const cell = (tag, st) => { const x = doc.createElement(tag); x.setAttribute('data-s', '0'); x.setAttribute('contenteditable', 'true'); if (st) x.style.textAlign = st; x.appendChild(doc.createElement('br')); return x; };
      if (what === 'row+') { const r = doc.createElement('tr'); [...rows[0].children].forEach((h) => r.appendChild(cell('td', h.style.textAlign))); if (tr.parentNode.tagName === 'THEAD') e.querySelector('tbody').prepend(r); else tr.after(r); to = r.children[k]; }
      if (what === 'col+') rows.forEach((r, i) => { const x = cell(i ? 'td' : 'th'); (r.children[k] || r.lastElementChild).after(x); if (r === tr) to = x; });
      if (what === 'row-' && tr.parentNode.tagName !== 'THEAD') { const n = tr.nextElementSibling || tr.previousElementSibling || rows[0]; tr.remove(); to = n.children[k]; }
      if (what === 'col-' && tr.children.length > 1) { rows.forEach((r) => r.children[k] && r.children[k].remove()); to = tr.children[Math.max(0, k - 1)]; }
      if (to) caret(to, 0);
    });
    ed.hold = () => { const g = range(); return g ? () => { if (box.contains(g.a) && box.contains(g.b)) { win.focus(); box.focus({ preventScroll: true }); caret(g.a, Math.min(g.x, len(g.a)), g.b, Math.min(g.y, len(g.b))); } } : () => {}; };
    ed.depth = () => hi;
    ed.focus = () => { const u = units()[0]; box.focus(); if (u && !sel()) caret(u, 0); };

    // ---- 붙여넣기: 글과 굵게, 기울임, 링크, 소제목만 남긴다
    function paste(html, text) {
      let g = range(); if (!g) return; if (!g.flat) { removeSel(); g = range(); if (!g) return; }
      const m = mode(g.a), P = []; let cur = null; const open = (t) => { cur = { t: t || 'p', R: [] }; P.push(cur); };
      if (html) {
        const t = doc.createElement('template'); t.innerHTML = html.replace(/<!--[\s\S]*?-->/g, '');
        (function eat(n, st) {
          n.childNodes.forEach((c) => {
            if (c.nodeType === 3) { const s = c.data.replace(/\s+/g, ' '); if (!s.trim() && (!cur || !cur.R.length)) return; if (!cur) open(); for (const ch of s) cur.R.push({ ch, st }); return; }
            if (c.nodeType !== 1 || /^(STYLE|SCRIPT|META|LINK|TITLE|HEAD)$/.test(c.tagName)) return;
            if (c.hasAttribute('data-src')) { if (!cur) open(); const x = c.cloneNode(true); cur.R.push({ node: x, st }); return; }
            if (c.tagName === 'BR') { cur = null; return; }
            const h = c.tagName.match(/^H([1-6])$/), blk = h || /^(P|DIV|LI|TR|BLOCKQUOTE|SECTION|ARTICLE|UL|OL|TABLE|FIGURE|FIGCAPTION)$/.test(c.tagName);
            if (blk) { cur = null; if (h) open('h' + Math.min(4, Math.max(2, +h[1]))); eat(c, st); cur = null; return; }
            let s2 = st; const w = parseInt(c.style && c.style.fontWeight, 10) || (c.style && c.style.fontWeight === 'bold' ? 700 : 0);
            if ((isB(c) && !(c.style && /^(normal|400)$/.test(c.style.fontWeight))) || w >= 600) s2 = [...s2, wrapEl('strong', m)]; if (isI(c) || (c.style && c.style.fontStyle === 'italic')) s2 = [...s2, wrapEl('em', m)];
            const u = c.tagName === 'A' && c.getAttribute('href'); if (u && /^https?:/.test(u)) s2 = [wrapEl('a', m, u.replace(/[()\s"<>]/g, encodeURIComponent)), ...s2]; eat(c, s2);
          });
        })(t.content, []);
      } else text.replace(/\r\n?/g, '\n').split(/\n+/).forEach((l) => { if (!l.trim() && P.length) return; open(); for (const ch of l) cur.R.push({ ch, st: [] }); });
      const L = P.filter((p) => p.R.length); if (!L.length) return;
      const b = top(g.a), one = L.length === 1 || !flow(b), [R, k] = slice(g.a, g.x, g.x), end = (Q) => Q.reduce((n, r) => n + (r.node ? 1 : r.ch.length), 0);
      if (one) { const Q = []; L.forEach((p, i) => { if (i) Q.push({ ch: ' ', st: [] }); Q.push(...p.R); }); const st = k ? R[k - 1].st : []; Q.forEach((r) => { if (!r.st.length) r.st = st; }); R.splice(k, 0, ...Q); rebuild(g.a, R); caret(g.a, g.x + end(Q)); return; }
      const rest = R.splice(k); R.push(...L[0].R); rebuild(g.a, R); let at = g.a, last = null, n = 0; const li = b !== g.a;
      L.slice(1).forEach((p, i) => { const e = li ? doc.createElement(g.a.tagName) : newP(p.t); e.setAttribute('data-s', '0'); n = end(p.R); rebuild(e, i === L.length - 2 ? [...p.R, ...rest] : p.R); (at === b ? afterGloss(at) : at).after(e); at = last = e; });
      caret(last, n);
    }
    ed.paste = (h, t) => act(() => paste(h, t));

    // ---- 자판
    const on = (n, f, x) => box.addEventListener(n, f, x);
    on('compositionstart', () => { composing = true; const g = range(); if (g && !g.flat && g.a !== g.b) act(removeSel); });
    on('compositionend', () => { composing = false; clearTimeout(timer); timer = setTimeout(record, 350); });
    on('beforeinput', (e) => {
      if (muted) return; const t = e.inputType; if (e.isComposing && t === 'insertCompositionText') return;
      const stop = (f) => { e.preventDefault(); act(f); };
      if (t === 'historyUndo') { e.preventDefault(); ed.undo(); return; } if (t === 'historyRedo') { e.preventDefault(); ed.redo(); return; }
      if (t === 'insertParagraph') return stop(split); if (t === 'insertLineBreak') return stop(insertBr);
      if (t === 'formatBold') return stop(() => mark(isB, 'strong')); if (t === 'formatItalic') return stop(() => mark(isI, 'em'));
      if (/^format|^insert(From|Ordered|Unordered|Horizontal|Link)|^deleteByDrag/.test(t)) { if (t === 'insertFromPaste' || t === 'insertFromDrop' || !/^insertFrom/.test(t)) e.preventDefault(); if (t !== 'insertFromComposition') return; }
      if (picked && box.contains(picked) && !picked.contains((sel() || {}).startContainer || null)) { if (/^delete/.test(t)) { e.preventDefault(); ed.remove(picked); return; } }
      const g = range(); if (!g) { if (!/^delete/.test(t)) e.preventDefault(); return; }
      if (/^delete/.test(t)) {
        if (!g.flat) { if (g.a !== g.b || g.y - g.x >= len(g.a)) stop(removeSel); return; }
        const [R, k] = slice(g.a, g.x, g.x), bw = /Backward/.test(t), hit = R[bw ? k - 1 : k]; if (hit && hit.node) return stop(() => { R.splice(bw ? k - 1 : k, 1); rebuild(g.a, R); caret(g.a, bw ? g.x - 1 : g.x); });
        if (/Backward/.test(t) && g.x === 0) { e.preventDefault(); act(back); } else if (/Forward/.test(t) && g.x >= len(g.a)) { e.preventDefault(); act(fwd); } return;
      }
      if (t === 'insertText' && !g.flat && g.a !== g.b) { e.preventDefault(); act(() => { removeSel(); const q = range(); if (!q || !e.data) return; const [R, k] = slice(q.a, q.x, q.x); R.splice(k, 0, ...[...e.data].map((ch) => ({ ch, st: k ? R[k - 1].st : [] }))); rebuild(q.a, R); caret(q.a, q.x + e.data.length); }); }
    });
    on('input', () => { clearTimeout(timer); if (!composing) timer = setTimeout(record, 500); o.input && o.input(); });
    on('paste', (e) => { e.preventDefault(); const c = e.clipboardData, f = [...(c.files || [])].filter((x) => /^image\//.test(x.type)); if (f.length && !c.getData('text/html')) { o.files && o.files(f); return; } ed.paste(c.getData('text/html'), c.getData('text/plain')); });
    on('drop', (e) => { const f = [...(e.dataTransfer.files || [])].filter((x) => /^image\//.test(x.type)); e.preventDefault(); if (f.length && o.files) o.files(f); });
    on('dragstart', (e) => e.preventDefault());
    on('keydown', (e) => {
      const k = e.key.toLowerCase(), c = e.ctrlKey || e.metaKey; if (e.isComposing || e.keyCode === 229) return;
      if (c && !e.altKey) { const f = { z: () => e.shiftKey ? ed.redo() : ed.undo(), y: ed.redo, b: ed.bold, i: ed.italic, k: () => o.askLink && o.askLink(), s: () => o.save && o.save() }[k]; if (f) { e.preventDefault(); f(); } return; }
      if (picked && box.contains(picked)) { const r = sel(); if (!r || !picked.contains(r.startContainer)) { if (k === 'delete' || k === 'backspace') { e.preventDefault(); ed.remove(picked); } else if (k === 'enter') { e.preventDefault(); act(() => { const p = newP(); picked.after(p); pick(null); caret(p, 0); }); } else if (k === 'escape') pick(null); } }
      if (k === 'tab') { const g = range(); if (g && T(top(g.a)) === 'table') { e.preventDefault(); const C = [...top(g.a).querySelectorAll('[data-s]')], i = C.indexOf(g.a) + (e.shiftKey ? -1 : 1); if (C[i]) caret(C[i], 0, C[i], len(C[i])); else if (!e.shiftKey) ed.table(top(g.a), 'row+'); } }
    });
    on('mousedown', (e) => { const b = top(e.target); if (!b) return; if (!flow(b) && !(T(b) === 'html' && b.hasAttribute('data-s')) && T(b) !== 'gloss') { if (b !== picked) pick(b); } else if (picked) pick(null); });
    on('click', (e) => { const a = e.target.closest && e.target.closest('a'); if (a) e.preventDefault(); });
    ed.box = box; ed.top = top; ed.current = () => { const g = range(); return g ? top(g.a) : picked; }; ed.destroy = () => { obs.disconnect(); clearTimeout(timer); };
    ed._ = { range, caret, units, len, split, back, fwd, removeSel, off, pos };
  }

  root.WWE = { spotCss, setSpot, parseDoc, parseInline, plain, diffDoc, renderBlock, Editor };
  if (typeof module !== 'undefined') module.exports = root.WWE;
})(typeof window !== 'undefined' ? window : globalThis);
