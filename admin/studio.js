/* .webwobble 글 고치기 화면. 사이트와 같은 모습의 종이 위에서 바로 고친다. 본문 처리는 editor.js, 저장 형식은 core.js 가 맡는다.
   open({ a, issues, A, api, raw, siteCss, esc, toast, prepare, rawImage, issueName, nextOrder, me, back, saved, removed, expired }) */
(function (root) {
  'use strict';
  const W = root.WW, E = root.WWE, KO = 'ko', LS = 'ww_studio';
  const CSS = ['mag', 'webgen', 'logo', 'ticker', 'figure', 'shaft', 'grid', 'responsive', 'cards', 'chrome', 'sem'];
  const isImg = (n) => /\.(jpe?g|png|gif|webp|svg)$/i.test(n);
  const load = (k, d) => { try { return Object.assign({}, d, JSON.parse(localStorage.getItem(k) || '{}')); } catch (e) { return Object.assign({}, d); } };
  const store = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } };
  // 사이트와 같은 호 색 두 톤(대표 사진용). build.py 의 duo_defs 와 같은 값
  const duo = (num, ink) => { if (num === '01') return ''; const c = [1, 3, 5].map((i) => parseInt(ink.slice(i, i + 2), 16) / 255), w = [0.965, 0.949, 0.918]; return `<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><filter id="duo-${num}" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".33 .59 .11 0 0 .33 .59 .11 0 0 .33 .59 .11 0 0 0 0 0 1 0"/><feComponentTransfer>${['R', 'G', 'B'].map((n, j) => `<feFunc${n} type="table" tableValues="0.067 ${c[j].toFixed(3)} ${w[j]}"/>`).join('')}</feComponentTransfer></filter></defs></svg>`; };
  const FIELDS = [['title', '제목'], ['dek', '부제'], ['tag', '분류']], KNOWN = ['title_ko', 'title_en', 'dek_ko', 'dek_en', 'tag_ko', 'tag_en', 'summary_ko', 'summary_en', 'author', 'date', 'image'];

  // 종이(iframe) 안에서만 쓰는 모양. 사이트 모양 위에 고치는 데 필요한 표시만 얹는다
  const PAPER = `html{scroll-behavior:auto!important}body{margin:0;min-height:100vh}main{padding-bottom:45vh}
#doc,[data-f]{outline:0;-webkit-user-select:text;user-select:text}#doc{min-height:40vh;caret-color:#EB4A2D}[data-f]{caret-color:#EB4A2D;white-space:pre-wrap;min-width:2em}
[data-f]:hover,[data-f]:focus{box-shadow:0 0 0 6px rgba(235,74,45,.08)}[data-f]:empty::before{content:attr(data-ph);opacity:.35}
#doc .ed-sep{display:inline!important;width:0!important;height:0!important;min-height:0!important;margin:0!important;border:0!important}#doc img:not(.ed-sep){min-height:40px;max-width:100%}#doc img:not([src]):not(.ed-sep){min-height:160px;width:100%;background:rgba(0,0,0,.06)}
#doc>[data-t=html]:not([data-s]),#doc>[data-t=table]{cursor:default}#doc>[data-t=html]:not([data-s]):hover,#doc>[data-t=table]:hover{outline:1px dashed rgba(235,74,45,.55);outline-offset:6px}
#doc>.ed-pick{outline:2px solid #EB4A2D!important;outline-offset:6px}
#doc [contenteditable=true][data-s]{cursor:text;outline:0}#doc [contenteditable=true][data-s]:focus{background:rgba(235,74,45,.07)}
#doc a{cursor:text}.ed-vid{display:flex!important;align-items:center;justify-content:center;background:#1b1b1b center/cover no-repeat;color:#fff;min-height:180px;padding:12px;text-align:center;font:15px/1.4 sans-serif}
ed-pt{position:absolute;inset:0;z-index:3;touch-action:none}ed-pt b{position:absolute;display:block;border:2px dashed #fff;outline:1px solid rgba(0,0,0,.55);border-radius:50%;cursor:move;touch-action:none}
ed-pt u{position:absolute;width:26px;height:26px;margin:-13px 0 0 -13px;background:#fff;border:2px solid #0B0B0B;border-radius:50%;touch-action:none;box-sizing:border-box}ed-pt u[data-h=c]{background:var(--a);cursor:move}ed-pt u[data-h=x]{cursor:ew-resize}ed-pt u[data-h=y]{cursor:ns-resize}
.ed-note{font:13px sans-serif;opacity:.5;border:1px dashed;padding:4px 8px}.ed-gloss .gloss{text-align:justify;text-indent:-1.5em}
#doc{counter-reset:sec}#doc h2{counter-increment:sec;margin:4.2em 0 1.1em;padding-top:26px;border-top:1px solid #0B0B0B;font:700 22px/1.4 'MagPx','MagKR',sans-serif;letter-spacing:0;text-transform:none;color:#0B0B0B}#doc h2:first-child{margin-top:0}
#doc h2::before{content:counter(sec,decimal-leading-zero);display:table;font:700 44px/1.1 'MagPx',sans-serif;background:var(--a,#FF3D00);color:#fff;padding:2px 10px 0;margin-bottom:18px}@media(min-width:760px){#doc h2{font-size:33px}}
#doc>:not(p):not(.ed-gloss)+.ed-gloss::before{content:'문단 바로 아래에 있어야 용어 설명으로 보인다';display:block;font:12px sans-serif;color:#b00}
#doc>p:only-child:has(>br:only-child)::before{content:'여기에 글을 쓴다';opacity:.35;float:left;height:0}
html[lang] #doc blockquote.rq{white-space:normal}`;

  function open(o) {
    const { esc, toast, api } = o, a = o.a, isNew = !a, app = document.getElementById('app'), $ = (s) => app.querySelector(s), $$ = (s) => [...app.querySelectorAll(s)];
    const cfg = load(LS, { side: 320, src: 46, w: 'pc', px: 0, zoom: 100, info: root.innerWidth > 1100, mode: 'view', mono: 14 });
    const save_ = () => store(LS, cfg);
    let raw = o.raw || '', base = JSON.parse(JSON.stringify(o.A)), cur = JSON.parse(JSON.stringify(o.A)), lang = cur.ko || !cur.en ? KO : 'en', ed = null, doc = null, win = null, alive = true, srcTimer = 0, dTimer = 0, from = null, sha = a && a.sha;
    const pend = [], del = new Set(), eds = {}; let num = o.num, order = a ? a.order : o.nextOrder(num);
    const DK = 'ww_draft_' + (a ? a.path : 'new'), small = () => root.innerWidth < 760;
    if (isNew) base = { fm: {}, ko: '', en: '', draft: true };

    document.body.classList.add('studio');
    app.innerHTML = `<div class="st-top"><button id="bk" title="글 목록으로">← 목록</button><b class="st-t" id="tt"></b><span class="st-s" id="ss"></span><span class="sp"></span>
<span class="seg" id="lg"><button data-l="ko">한국어</button><button data-l="en">English</button></span>
<span class="seg" id="md"><button data-m="view">보면서 고치기</button><button data-m="html">HTML</button><button data-m="both">나란히</button></span>
<button id="inf" title="제목, 분류, 날짜, 공개 상태">글 정보</button>${isNew ? '' : `<a class="btn" id="vw" target="_blank" rel="noopener" href="${esc(o.site)}issues/${esc(a.issue)}/${esc(a.slug)}/">공개 페이지 ↗</a>`}<button class="pri" id="sv">저장</button></div>
<div class="st-tools" id="tb"><span><button data-c="undo" title="되돌리기 (Ctrl+Z)">↶</button><button data-c="redo" title="다시 하기 (Ctrl+Shift+Z)">↷</button></span>
<span><button data-y="p">본문</button><button data-y="h2" title="큰 소제목"><b>소제목</b></button><button data-y="h3" title="작은 소제목">작은 소제목</button><button data-y="quote">인용</button><button data-y="rq" title="질문 상자">질문</button></span>
<span><button data-c="bold" title="굵게 (Ctrl+B)"><b>가</b></button><button data-c="italic" title="기울임 (Ctrl+I)"><i>가</i></button><button data-c="link" title="링크 (Ctrl+K)">링크</button></span>
<span><button data-y="ul" title="점 목록">• 목록</button><button data-y="ol" title="번호 목록">1. 목록</button></span>
<span><button data-c="photo">사진</button><button data-c="table">표</button><button data-c="fn" title="각주 번호">각주</button></span>
<span class="sp"></span><span class="st-view"><button data-w="pc">PC</button><button data-w="768">태블릿</button><button data-w="390">휴대폰</button><button data-z="-10" title="글자 작게">가−</button><output id="zm"></output><button data-z="10" title="글자 크게">가＋</button></span></div>
<div class="st-banner" id="bn" hidden></div>
<div class="st-main"><aside class="st-info" id="pi"></aside><div class="split" id="s1" role="separator" aria-label="글 정보 너비" title="끌어서 너비를 바꾼다"></div>
<section class="st-src" id="ps"><div class="st-srch"><span id="sl">원고</span><span class="sp"></span><button data-fz="-1">가−</button><button data-fz="1">가＋</button></div><textarea id="tx" spellcheck="false" autocapitalize="off" autocomplete="off" aria-label="원고 HTML"></textarea></section>
<div class="split" id="s2" role="separator" aria-label="원고와 화면 사이" title="끌어서 너비를 바꾼다"></div>
<section class="st-desk" id="pv"><div class="st-paper" id="pp"><i class="grip l" title="끌어서 화면 폭을 바꾼다"></i><iframe id="fr" title="글 화면"></iframe><i class="grip r" title="끌어서 화면 폭을 바꾼다"></i></div><span class="st-px" id="px"></span><div class="st-block" id="bb" hidden></div></section></div>
<dialog class="st-dlg" id="dg"></dialog><input id="fi" type="file" accept="image/*" multiple hidden>`;

    // ------------------------------------------------ 창 안의 창 (브라우저 확인 창을 쓰지 않는다)
    const dg = $('#dg');
    function dialog(html, on, big) {
      return new Promise((res) => { dg.className = 'st-dlg' + (big ? ' big' : ''); dg.innerHTML = html; let done = false; const end = (v) => { if (done) return; done = true; dg.onclose = dg.oncancel = null; if (dg.open) dg.close(); dg.innerHTML = ''; res(v); };
        dg.querySelectorAll('[data-r]').forEach((b) => b.onclick = () => { const f = dg.querySelector('form'); end(b.dataset.r === 'ok' && f ? Object.fromEntries(new FormData(f)) : b.dataset.r); });
        const f = dg.querySelector('form'); if (f) f.onsubmit = (e) => { e.preventDefault(); end(Object.fromEntries(new FormData(f))); };
        dg.oncancel = (e) => { e.preventDefault(); end(null); }; dg.onclose = () => end(null); if (dg.showModal) dg.showModal(); else dg.setAttribute('open', ''); on && on(dg, end); const i = dg.querySelector('[autofocus]'); if (i) { i.focus(); i.select && i.select(); } });
    }
    const ask = (msg, yes, no) => dialog(`<p>${esc(msg)}</p><div class="bar"><button class="pri" data-r="yes">${esc(yes)}</button><button data-r="no">${esc(no || '취소')}</button></div>`).then((r) => r === 'yes');

    // ------------------------------------------------ 종이
    const sumOut = (s) => (s || '').replace(/\\n/g, '\n'), sumIn = (s) => s.trim().replace(/\s*\n\s*/g, '\\n');
    const field = (f) => cur.fm[f + '_' + lang] || '';
    const ink = () => { const i = o.issues.find((x) => x.num === num), c = ((i && i.meta && i.meta.fm.ink) || '').trim(); return /^#[0-9a-f]{6}$/i.test(c) ? c : '#FF3D00'; };
    function paper() {
      const y = win ? win.scrollY : 0, fr = $('#fr'); if (ed) ed.destroy();
      doc = fr.contentDocument; doc.open();
      const by = [(cur.fm.date || '').replace(/-/g, '.'), field('tag'), cur.fm.author].filter(Boolean).map((x) => '<span>' + esc(x) + '</span>').join(' <i>·</i> ');
      const img = cur.fm.image ? `<figure class="art-cover i${esc(num)}"><img data-img="${esc(cur.fm.image)}" alt=""></figure>` : '';
      doc.write(`<!DOCTYPE html><html lang="${lang}" class="js"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">${CSS.map((c) => `<link rel="stylesheet" href="${esc(new URL('mag/' + c + '.css', o.css).href)}">`).join('')}<style>${PAPER}</style></head><body style="--a:${ink()}">${duo(num, ink())}<main><article><header class="art-head"><div class="in"><h1 class="hdf" data-f="title" data-ph="제목" contenteditable="true" spellcheck="false">${esc(field('title'))}</h1><p class="dek" data-f="dek" data-ph="부제" contenteditable="true" spellcheck="false">${esc(field('dek'))}</p><p class="byline" id="by">${by}</p></div></header><div id="cv">${img}</div><div class="in art-body"><div class="art-text"><aside class="summary"><p class="sh">${lang === KO ? '요약' : 'Summary'}</p><div class="sb"><span class="sp" data-f="summary" data-ph="요약을 쓴다" contenteditable="true" spellcheck="false">${esc(sumOut(field('summary')))}</span></div></aside><div class="${lang}" id="doc" contenteditable="true" spellcheck="false"></div></div></div></article></main></body></html>`);
      doc.close(); win = fr.contentWindow;
      doc.querySelectorAll('#cv img[data-img]').forEach((im) => image(im.getAttribute('data-img')).then((u) => { im.src = u; }, () => {}));
      // 제목, 부제, 요약: 한 덩어리 글. 글 정보 칸과 서로 따라간다
      doc.querySelectorAll('[data-f]').forEach((el) => {
        const f = el.getAttribute('data-f'), put = (s) => { const g = win.getSelection(); if (!g.rangeCount) return; const r = g.getRangeAt(0); r.deleteContents(); const n = doc.createTextNode(s); r.insertNode(n); r.setStartAfter(n); r.collapse(true); g.removeAllRanges(); g.addRange(r); el.dispatchEvent(new win.Event('input', { bubbles: true })); };
        el.addEventListener('beforeinput', (e) => { if (/^format/.test(e.inputType)) e.preventDefault(); if (e.inputType === 'insertParagraph' || e.inputType === 'insertLineBreak') { e.preventDefault(); if (f === 'summary') put(el.textContent.endsWith('\n') || win.getSelection().focusOffset < (win.getSelection().focusNode.data || '').length ? '\n' : '\n\u200b'); else if (ed) ed.focus(); } });
        el.addEventListener('paste', (e) => { e.preventDefault(); const s = e.clipboardData.getData('text/plain').replace(/\r/g, ''); put(f === 'summary' ? s : s.replace(/\s*\n\s*/g, ' ')); });
        el.addEventListener('input', () => { const s = (el.innerText || el.textContent).replace(/\u200b/g, '').replace(/\u00a0/g, ' '); if (!s.trim()) el.textContent = ''; cur.fm[f + '_' + lang] = f === 'summary' ? sumIn(s) : s.replace(/\s*\n\s*/g, ' ').trim(); const i = $(`[data-k="${f}_${lang}"]`); if (i) i.value = f === 'summary' ? sumOut(cur.fm[f + '_' + lang]) : cur.fm[f + '_' + lang]; touched(); });
        el.addEventListener('focus', () => { if (ed) ed.pick(null); bar(); });
        el.addEventListener('keydown', (e) => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 's') { e.preventDefault(); save(); } });
      });
      ed = new E.Editor(doc.getElementById('doc'), { image, ink: ink(), pick: block, input: () => { cur[lang] = undefined; touched(); }, save, askLink: link, files: addFiles, change: () => { if (!alive) return; cur[lang] = undefined; touched(); if (cfg.mode === 'both' && from !== 'src') { clearTimeout(srcTimer); srcTimer = setTimeout(() => { fillSrc(); }, 250); } bar(); } });
      const s = cur[lang] == null ? '' : cur[lang]; ed.set(s); cur[lang] = s; eds.src = s;
      doc.addEventListener('selectionchange', () => { clearTimeout(bar.t); bar.t = setTimeout(() => { bar(); if (cfg.mode === 'both' && doc.hasFocus && doc.hasFocus()) follow(); }, 60); });
      doc.querySelectorAll('.ed-vid[data-yt]').forEach((v) => { v.title = '영상은 여기서 틀지 않는다'; });
      zoom(); win.scrollTo(0, y); bar(); touched(true);
    }
    const body = () => { if (cur[lang] === undefined && ed) cur[lang] = ed.get(); return cur[lang] || ''; };
    function image(k) { const p = pend.find((x) => x.name === k); return p ? Promise.resolve(p.url) : o.rawImage(num + '/' + k); }

    // ------------------------------------------------ 원고(HTML) 칸
    const tx = $('#tx');
    const fillSrc = () => { const s = body(); if (tx.value !== s) { const y = tx.scrollTop, p = tx.selectionStart; tx.value = s; if (document.activeElement === tx) tx.setSelectionRange(p, p); tx.scrollTop = y; } };
    function fromSrc() { clearTimeout(srcTimer); srcTimer = 0; if (tx.value.trim() === body().trim()) return; from = 'src'; ed.set(tx.value.trim(), true); cur[lang] = tx.value.trim(); from = null; touched(); }
    tx.addEventListener('input', () => { clearTimeout(srcTimer); cur.typing = true; touched(); srcTimer = setTimeout(() => { cur.typing = false; fromSrc(); }, cfg.mode === 'both' ? 500 : 900); });
    const flush = () => { if (cfg.mode !== 'view' && cur.typing) { cur.typing = false; fromSrc(); } };
    // 글자 자리까지의 높이를 재서 원고 칸을 그 자리로 굴린다
    function reveal(k, n) { const m = document.createElement('div'), c = getComputedStyle(tx); m.style.cssText = `position:absolute;visibility:hidden;white-space:pre-wrap;overflow-wrap:break-word;width:${tx.clientWidth}px;font:${c.font};line-height:${c.lineHeight};padding:${c.padding};box-sizing:border-box;tab-size:${c.tabSize}`; m.textContent = tx.value.slice(0, k); document.body.appendChild(m); const h = m.offsetHeight; m.remove(); tx.scrollTop = Math.max(0, h - tx.clientHeight / 3); if (n) tx.setSelectionRange(k, k + n); }
    let lastFollow = null;
    function follow(force) { const b = ed.current(); if (!b || (b === lastFollow && !force)) return; lastFollow = b; fillSrc(); const k = ed.offsetOf(b); if (k >= 0) reveal(k, ed.source(b).length); }
    tx.addEventListener('click', () => { if (cfg.mode !== 'both') return; const b = ed.blockAt(tx.selectionStart); if (b) b.scrollIntoView({ block: 'center' }); });
    tx.addEventListener('keydown', (e) => { const k = e.key.toLowerCase(); if (!(e.ctrlKey || e.metaKey) || e.isComposing) return; if (k === 's') { e.preventDefault(); save(); } if (k === 'b' || k === 'i') { e.preventDefault(); srcCmd(k === 'b' ? 'bold' : 'italic'); } });
    const put = (s, sel) => { tx.focus(); const p = tx.selectionStart; if (!(document.execCommand && document.execCommand('insertText', false, s))) { tx.setRangeText(s, tx.selectionStart, tx.selectionEnd, 'end'); tx.dispatchEvent(new Event('input')); } if (sel) tx.setSelectionRange(p + sel[0], p + sel[1]); };
    function srcCmd(c, arg) {
      const s = tx.value.slice(tx.selectionStart, tx.selectionEnd), line = () => { let p = tx.value.lastIndexOf('\n', tx.selectionStart - 1) + 1, e = tx.value.indexOf('\n', tx.selectionEnd); if (e < 0) e = tx.value.length; tx.setSelectionRange(p, e); return tx.value.slice(p, e); };
      if (c === 'undo' || c === 'redo') { tx.focus(); document.execCommand(c); return; }
      if (c === 'bold') return put('**' + (s || '굵은 글') + '**', [2, 2 + (s || '굵은 글').length]); if (c === 'italic') return put('*' + (s || '기울인 글') + '*', [1, 1 + (s || '기울인 글').length]);
      if (c === 'type') { const l = line().replace(/^(#{1,6}\s+|>\s*(\[(질문|Question)\]\s*)?|[-*]\s+|\d+\.\s+)/, ''); return put({ p: '', h2: '## ', h3: '### ', quote: '> ', rq: lang === KO ? '> [질문] ' : '> [Question] ', ul: '- ', ol: '1. ' }[arg] + l); }
      if (c === 'insert') { const p = tx.value.indexOf('\n\n', tx.selectionEnd); const q = p < 0 ? tx.value.length : p; tx.setSelectionRange(q, q); return put('\n\n' + arg); }
      if (c === 'inline') return put(arg);
    }

    // ------------------------------------------------ 도구 막대
    const inSrc = () => cfg.mode === 'html' || (cfg.mode === 'both' && document.activeElement === tx);
    function bar() {
      if (!alive) return; const i = !inSrc() && ed ? ed.info() : null; $$('[data-y]').forEach((b) => b.classList.toggle('on', !!i && i.type === b.dataset.y));
      const on = (c, v) => $(`[data-c="${c}"]`).classList.toggle('on', !!v); on('bold', i && i.bold); on('italic', i && i.italic); on('link', i && ed.linkAt());
      if (ed && !inSrc()) { $('[data-c=undo]').disabled = !ed.canUndo(); $('[data-c=redo]').disabled = !ed.canRedo(); } else { $('[data-c=undo]').disabled = $('[data-c=redo]').disabled = false; }
    }
    $('#tb').addEventListener('mousedown', (e) => { if (e.target.closest('button')) e.preventDefault(); });
    $('#tb').addEventListener('click', (e) => {
      const b = e.target.closest('button'); if (!b) return; const d = b.dataset;
      if (d.w) { cfg.w = d.w; cfg.px = +d.w || 0; size(); save_(); return; } if (d.z) { cfg.zoom = Math.min(200, Math.max(60, cfg.zoom + +d.z)); zoom(); save_(); return; }
      if (inSrc()) { if (d.y) return srcCmd('type', d.y); if (/^(undo|redo|bold|italic)$/.test(d.c)) return srcCmd(d.c); }
      else { if (d.y) { ed.type(d.y); return bar(); } if (/^(undo|redo|bold|italic)$/.test(d.c)) { const r = ed[d.c](); if (r === false && /bold|italic/.test(d.c)) toast('먼저 글자를 고른다'); return bar(); } }
      if (d.c === 'link') link(); if (d.c === 'photo') photos(); if (d.c === 'table') table(); if (d.c === 'fn') footnote();
    });
    async function link() {
      const s = inSrc(), hold = s ? null : ed.hold(), g = s ? null : ed.info(), was = s ? '' : ed.linkAt(); if (!s && !was && (!g || g.flat)) return toast('링크를 걸 글자를 먼저 고른다');
      const t0 = s ? [tx.selectionStart, tx.selectionEnd] : 0;
      const r = await dialog(`<form><label>링크 주소<input name="u" type="url" inputmode="url" autofocus value="${esc(was || 'https://')}"></label><div class="bar"><button class="pri" type="submit">넣기</button>${was ? '<button type="button" data-r="off">링크 풀기</button>' : ''}<button type="button" data-r="no">취소</button></div></form>`);
      if (hold) hold(); if (!r || r === 'no') return; const u = r === 'off' ? '' : r.u.trim().replace(/[()\s<>"]/g, encodeURIComponent); if (r !== 'off' && !/^(https?:\/\/|mailto:|\/|\.\.?\/|#)./.test(u)) return toast('https://로 시작하는 주소를 넣는다');
      if (s) { tx.setSelectionRange(...t0); const x = tx.value.slice(...t0) || '글자'; return put(`[${x}](${u})`); }
      if (was && ed.info().flat) { const e = ed.box.ownerDocument.getSelection().focusNode, l = (e.nodeType === 1 ? e : e.parentElement).closest('a[data-o]'); if (l) { const q = doc.createRange(); q.selectNodeContents(l); const w = win.getSelection(); w.removeAllRanges(); w.addRange(q); } }
      ed.link(u); bar();
    }
    const insert = (s) => { if (inSrc()) srcCmd('insert', s); else { ed.insert(s); bar(); } };
    async function table() { const hold = ed.hold(); const r = await dialog(`<form><div class="g2"><label>칸 (가로)<input name="c" type="number" min="1" max="12" value="3" autofocus></label><label>줄 (세로)<input name="r" type="number" min="1" max="60" value="3"></label></div><div class="bar"><button class="pri" type="submit">표 넣기</button><button type="button" data-r="no">취소</button></div></form>`); hold(); if (!r || r === 'no') return; const c = Math.min(12, Math.max(1, +r.c || 3)), n = Math.min(60, Math.max(1, +r.r || 3)), row = '|' + '   |'.repeat(c); insert([row.replace('   ', ' 제목 '), '|' + '---|'.repeat(c), ...Array(n).fill(row)].join('\n')); }
    async function footnote() {
      const hold = ed.hold(), s = body(), ns = [...s.matchAll(/\[\^(\d+)\]/g)].map((m) => +m[1]), max = Math.max(0, ...ns), s0 = inSrc(); if (!s0 && !ed.info()) return toast('각주를 넣을 자리를 먼저 누른다');
      const r = await dialog(`<form><label>참고문헌 번호<input name="n" type="number" min="1" autofocus value="${max + 1}"></label><p class="hint">글 끝 참고문헌 목록의 번호와 짝이 되는 숫자다. 지금 가장 큰 번호는 ${max}번이다.</p><div class="bar"><button class="pri" type="submit">넣기</button><button type="button" data-r="no">취소</button></div></form>`); hold(); if (!r || r === 'no' || !+r.n) return; const t = `[^${+r.n}]`; s0 ? srcCmd('inline', t) : ed.insertInline(t);
    }

    // ------------------------------------------------ 사진
    const figure = (n, cap, src) => `<figure class="plate">\n<img src="${n}" data-pt="50,50,34,42" alt="${esc(cap || '')}" loading="lazy">\n<figcaption>${esc(cap || '사진 설명')}</figcaption>\n${src ? `<p class="src">${esc(src)}</p>\n` : ''}</figure>`;
    const issueFiles = () => Object.keys(o.tree()).filter((p) => p.startsWith(`${W.DIR}/${num}/`) && isImg(p)).map((p) => p.slice(`${W.DIR}/${num}/`.length)).filter((n) => !del.has(n));
    const used = (n) => (cur.ko || '').includes(n) || (cur.en || '').includes(n) || cur.fm.image === n;
    async function addFiles(fs) { const out = []; for (const f of fs) { try { const p = await o.prepare(f); pend.push(p); out.push(p); } catch (e) { toast(e.message); } } if (dg.open) return out; out.forEach((p) => insert(figure(p.name))); if (out.length) toast('사진을 넣었다. 설명을 눌러 고친다'); return out; }
    async function photos() {
      const hold = ed.hold(), s0 = inSrc(); body(); let pickd = null;
      const r = await dialog(`<h2>사진</h2><div class="bar"><button class="pri" id="u">새 사진 올리기</button><button data-r="no">닫기</button></div><p class="hint">누르면 지금 쓰던 자리 아래에 들어간다. 사진을 글 화면에 끌어다 놓거나 붙여 넣어도 된다.</p><div class="tray" id="tr"></div>`, (d, end) => {
        const L = pend.map((p) => p.name).concat(issueFiles().sort((x, y) => used(y) - used(x) || x.localeCompare(y)));
        const draw = () => { d.querySelector('#tr').innerHTML = L.map((n) => `<div class="th ${cur.fm.image === n ? 'cov' : ''}" data-n="${esc(n)}"><button class="im" data-a="ins"><img alt=""></button><div class="nm">${used(n) ? '● ' : ''}${esc(n.replace(/^img\//, ''))}</div><div class="bt"><button data-a="ins">본문에</button><button data-a="cov">${cur.fm.image === n ? '대표 해제' : '대표로'}</button>${pend.some((p) => p.name === n) || !n.includes('/') ? '<button data-a="del">지움</button>' : ''}</div></div>`).join('') || '<span class="hint">올린 사진이 없다.</span>';
          const see = (x) => image(x.dataset.n).then((u) => { x.querySelector('img').src = u; }, () => {}); if (root.IntersectionObserver) { const io = new IntersectionObserver((q) => q.forEach((z) => { if (z.isIntersecting) { io.unobserve(z.target); see(z.target); } }), { root: d }); d.querySelectorAll('.th').forEach((x) => io.observe(x)); } else d.querySelectorAll('.th').forEach(see); };
        draw();
        d.querySelector('#tr').onclick = (e) => { const b = e.target.closest('[data-a]'); if (!b) return; const n = b.closest('.th').dataset.n, k = b.dataset.a;
          if (k === 'ins') { pickd = [n]; end('pick'); }
          if (k === 'cov') { cur.fm.image = cur.fm.image === n ? '' : n; touched(); cover(); draw(); }
          if (k === 'del') { if (used(n)) return toast('본문이나 대표 사진에 쓰이고 있어 지우지 않았다'); if (b.dataset.sure) { const i = pend.findIndex((p) => p.name === n); if (i >= 0) pend.splice(i, 1); else del.add(n); L.splice(L.indexOf(n), 1); touched(); draw(); } else { b.dataset.sure = 1; b.textContent = '정말 지움'; } } };
        d.querySelector('#u').onclick = () => { const f = $('#fi'); f.value = ''; f.onchange = async () => { const q = await addFiles([...f.files]); if (q.length) { pickd = q.map((p) => p.name); end('pick'); } }; f.click(); };
      }, true);
      hold(); if (r !== 'pick' || !pickd) return; if (s0) tx.focus(); pickd.forEach((n) => insert(figure(n))); toast('사진을 넣었다. 설명을 눌러 고친다');
    }
    const cover = () => { const c = doc.getElementById('cv'); c.innerHTML = cur.fm.image ? `<figure class="art-cover i${esc(num)}"><img alt=""></figure>` : ''; if (cur.fm.image) image(cur.fm.image).then((u) => { c.querySelector('img').src = u; }, () => {}); };

    // ------------------------------------------------ 고른 덩어리 (그림, 표, 영상, 도표)
    function block(b) {
      const B = $('#bb'); if (doc) ed && ed.quiet(() => doc.querySelectorAll('ed-pt').forEach((x) => { if (!b || !b.contains(x)) x.remove(); })); if (!b) { B.hidden = true; return; } const t = b.getAttribute('data-t'), k = t === 'table' ? '표' : b.querySelector('.ed-vid') ? '영상' : b.querySelector('img:not(.ed-sep)') ? '그림' : /summary|term/.test(b.className) ? '상자' : '도표';
      const ph = ed.photo(b); if (ph && !b.querySelector('ed-pt') && ph.on) grips(b, ph);
      B.innerHTML = `<b>${k}</b>${ph ? (ph.on ? '<button data-g="-" title="그라데이션 작게">색 작게</button><button data-g="+" title="그라데이션 크게">색 크게</button><button data-g="off">그라데이션 빼기</button>' : '<button data-g="on" class="pri">그라데이션 넣기</button>') : ''}${t === 'table' ? '<button data-t="row+">줄 추가</button><button data-t="col+">칸 추가</button><button data-t="row-">줄 지우기</button><button data-t="col-">칸 지우기</button>' : ''}<button data-b="html">HTML 고치기</button><button data-b="up" title="위로">↑</button><button data-b="down" title="아래로">↓</button><button data-b="del" class="dan">지우기</button>`; B.hidden = false;
      B.onmousedown = (e) => e.preventDefault();
      B.onclick = (e) => { const q = e.target.closest('button'); if (!q) return; const p = ed.picked(); if (!p) return; if (q.dataset.t) return ed.table(p, q.dataset.t); if (q.dataset.g) { const h = ed.photo(p), g = q.dataset.g, m = g === '+' ? 1.2 : g === '-' ? 1 / 1.2 : 1; const key = p.querySelector('.ptw img').getAttribute('data-img'); if (g === 'off') lastPt[key] = h.p; if (g === 'on' && lastPt[key]) h.p = lastPt[key]; ed.setSpot(p, g === 'off' ? null : [h.p[0], h.p[1], lim(h.p[2] * m, 5, 100), lim(h.p[3] * m, 5, 100)]); return; } if (q.dataset.b === 'up') { ed.move(p, -1); ed.pick(p); } if (q.dataset.b === 'down') { ed.move(p, 1); ed.pick(p); } if (q.dataset.b === 'del') { ed.remove(p); toast('지웠다. ↶로 되돌린다'); } if (q.dataset.b === 'html') blockHtml(p); };
    }
    // 사진 위 손잡이: 가운데를 끌면 자리가, 오른쪽과 아래 점을 끌면 크기가 바뀐다
    const lastPt = {}, lim = (v, a, z) => Math.max(a, Math.min(z, v));
    function grips(b, ph) {
      const g = doc.createElement('ed-pt'), p = ph.p.slice(), w = ph.w; g.setAttribute('contenteditable', 'false'); g.innerHTML = '<b data-h="c"></b><u data-h="c"></u><u data-h="x"></u><u data-h="y"></u>'; const [el, c, x, y] = g.children;
      const draw = () => ed.quiet(() => { w.setAttribute('style', E.spotCss(p)); el.setAttribute('style', `left:${p[0] - p[2]}%;top:${p[1] - p[3]}%;width:${p[2] * 2}%;height:${p[3] * 2}%`); c.setAttribute('style', `left:${p[0]}%;top:${p[1]}%`); x.setAttribute('style', `left:${lim(p[0] + p[2], 3, 97)}%;top:${p[1]}%`); y.setAttribute('style', `left:${p[0]}%;top:${lim(p[1] + p[3], 4, 96)}%`); });
      g.addEventListener('pointerdown', (e) => {
        const h = e.target.getAttribute && e.target.getAttribute('data-h'); if (!h) return; e.preventDefault(); e.stopPropagation(); const r = w.getBoundingClientRect(), s = p.slice(), x0 = e.clientX, y0 = e.clientY; let mv = false; try { g.setPointerCapture(e.pointerId); } catch (z) {}
        const go = (q) => { const dx = (q.clientX - x0) / (r.width || 1) * 100, dy = (q.clientY - y0) / (r.height || 1) * 100; mv = mv || Math.abs(dx) + Math.abs(dy) > 0.5; if (h === 'c') { p[0] = lim(s[0] + dx, 0, 100); p[1] = lim(s[1] + dy, 0, 100); } if (h === 'x') p[2] = lim(s[2] + dx, 5, 100); if (h === 'y') p[3] = lim(s[3] + dy, 5, 100); draw(); };
        const up = () => { g.removeEventListener('pointermove', go); g.removeEventListener('pointerup', up); g.removeEventListener('pointercancel', up); if (mv) ed.setSpot(b, p); };
        g.addEventListener('pointermove', go); g.addEventListener('pointerup', up); g.addEventListener('pointercancel', up);
      });
      ed.quiet(() => w.appendChild(g)); draw();
    }
    // 같은 사진이 한국어와 영어 본문에 함께 있으면 그라데이션도 같이 바꾼다
    const auto = {}, pts = (s) => { const m = {}; (s || '').replace(/<img\b[^>]*\ssrc="([^"]+)"[^>]*>/g, (t, k) => { m[k] = (t.match(/\sdata-pt="([^"]*)"/) || [, ''])[1]; }); return m; };
    function twin() {
      const other = lang === KO ? 'en' : KO; if (!cur[other]) return; const n = pts(body()), was = pts(base[lang]), ob = pts(base[other]), oc = pts(cur[other]);
      Object.keys(n).forEach((k) => { if (!(k in oc) || !(k in was)) return; let v = null; if (n[k] !== was[k] && oc[k] !== n[k]) { v = n[k]; auto[k] = 1; } else if (n[k] === was[k] && auto[k]) { v = ob[k]; delete auto[k]; } if (v == null || v === oc[k]) return;
        cur[other] = cur[other].replace(/<img\b[^>]*>/g, (t) => { if ((t.match(/\ssrc="([^"]+)"/) || [])[1] !== k) return t; const q = v === 'off' ? null : v.split(',').map(Number); return v ? E.setSpot(t, q) : t.replace(/\sdata-pt="[^"]*"/, ''); }); });
    }
    async function blockHtml(b) {
      const s = ed.source(b); let c = b, tm = 0, n = 0; const y = win.scrollY;
      const apply = (v) => { if (!v.trim()) return; const x = ed.replace(c, v.trim()); if (x) { c = x; n++; win.scrollTo(0, y); } };
      const r = await dialog(`<h2>HTML 고치기</h2><p class="hint">고치는 대로 뒤 화면에 보인다.</p><textarea id="bh" spellcheck="false" autocapitalize="off" autofocus></textarea><div class="bar"><button class="pri" data-r="yes">이대로 둔다</button><button data-r="no">되돌리고 닫기</button></div>`, (d) => { const t = d.querySelector('#bh'); t.value = s; t.oninput = () => { clearTimeout(tm); tm = setTimeout(() => { tm = 0; apply(t.value); }, 400); }; d.querySelector('[data-r=yes]').addEventListener('click', () => 0); d.classList.add('side'); b = t; }, true);
      if (tm) { clearTimeout(tm); if (r === 'yes') apply(b.value); } if (r !== 'yes') while (n-- > 0) ed.undo(); else if (n) ed.pick(c); dg.classList.remove('side');
    }

    // ------------------------------------------------ 글 정보
    function info() {
      const f = (k, l, ph, area) => `<label>${l}${area ? `<textarea data-k="${k}" rows="${area}" placeholder="${ph || ''}">${esc(sumOut(cur.fm[k]))}</textarea>` : `<input data-k="${k}" value="${esc(cur.fm[k])}" placeholder="${ph || ''}">`}</label>`;
      const rest = Object.keys(cur.fm).filter((k) => !KNOWN.includes(k));
      $('#pi').innerHTML = `<div class="st-ih"><b>글 정보</b><button id="ix" title="닫기">✕</button></div>
<label>공개 상태<select id="dr"><option value="1">비공개 (임시 저장)</option><option value="0">공개</option></select></label>
<div class="g2"><label>호<select id="is" ${isNew ? '' : 'disabled'}>${o.issues.map((i) => `<option value="${esc(i.num)}">${esc(o.issueName(i))}</option>`).join('')}</select></label><label>호 안 순서<input id="od" inputmode="numeric" value="${esc(order)}"></label></div>
${FIELDS.slice(0, 2).map(([k, l]) => f(k + '_ko', l) + f(k + '_en', l + ' (영어)')).join('')}
${f('summary_ko', '요약', '문제, 방법, 결론 순서로 쓴다', 6)}${f('summary_en', '요약 (영어)', '', 4)}
<div class="g2">${f('tag_ko', '분류', '기고문')}${f('tag_en', '분류 (영어)', 'Essay')}${f('author', '필자')}<label>날짜<input data-k="date" type="date" value="${esc(cur.fm.date)}"></label></div>
${rest.length ? `<details><summary>그 밖의 항목 ${rest.length}개</summary>${rest.map((k) => f(k, k)).join('')}</details>` : ''}
${isNew ? '' : '<div class="bar"><button class="dan" id="rm">이 글 삭제</button></div>'}`;
      $('#dr').value = cur.draft ? '1' : '0'; $('#is').value = num; $('#ix').onclick = () => panel(false);
      $('#dr').onchange = (e) => { cur.draft = e.target.value === '1'; touched(); };
      $('#od').oninput = (e) => { order = e.target.value; touched(); }; $('#is').onchange = (e) => { num = e.target.value; order = o.nextOrder(num); $('#od').value = order; body(); paper(); touched(); };
      $$('#pi [data-k]').forEach((i) => i.oninput = () => { const k = i.dataset.k, v = i.tagName === 'TEXTAREA' ? sumIn(i.value) : i.value; cur.fm[k] = v; const m = k.match(/^(title|dek|summary)_(ko|en)$/); if (m && m[2] === lang) doc.querySelector(`[data-f=${m[1]}]`).textContent = i.value; if (/^(date|author|tag_)/.test(k)) doc.getElementById('by').innerHTML = [(cur.fm.date || '').replace(/-/g, '.'), field('tag'), cur.fm.author].filter(Boolean).map((x) => '<span>' + esc(x) + '</span>').join(' <i>·</i> '); touched(); });
      if (!isNew) $('#rm').onclick = async () => { if (!await ask(`“${base.fm.title_ko || a.slug}” 글을 사이트와 원고에서 지운다. 되살리려면 깃헙 기록에서 꺼내야 한다.`, '삭제', '그만두기')) return; try { await api.commit(`글 삭제: ${a.slug}`, [{ path: a.path, del: true }]); try { localStorage.removeItem(DK); } catch (e) {} close(); toast('삭제했다'); o.back(); } catch (e) { toast('삭제하지 못했다: ' + e.message); } };
    }
    const panel = (on) => { cfg.info = on; layout(); save_(); };

    // ------------------------------------------------ 바뀐 것 세기, 임시 저장
    const fmDiff = () => { const d = {}; new Set([...Object.keys(base.fm), ...Object.keys(cur.fm)]).forEach((k) => { if ((base.fm[k] || '').trim() !== (cur.fm[k] || '').trim()) d[k] = cur.fm[k] || ''; }); return d; };
    const moved = () => !isNew && String(order).replace(/\D/g, '').padStart(2, '0') !== a.order;
    const changed = () => { twin(); const fm = fmDiff(), t = {}; ['ko', 'en'].forEach((g) => { const s = g === lang ? body() : cur[g] || ''; if (s.trim() !== (base[g] || '').trim()) t[g] = s; }); return { fm, t, draft: cur.draft !== base.draft, moved: moved(), any: !!(Object.keys(fm).length || Object.keys(t).length || cur.draft !== base.draft || moved() || pend.some((p) => used(p.name)) || del.size) }; };
    let last = false;
    function touched(q) { clearTimeout(dTimer); $('#tt').textContent = cur.fm.title_ko || cur.fm.title_en || '새 글'; if (q !== true) { $('#ss').textContent = '고치는 중…'; $('#sv').disabled = false; } dTimer = setTimeout(() => { if (!alive) return; const c = changed(); last = c.any; let kept = true; if (c.any) kept = store(DK, { v: 2, sha, ko: cur.ko, en: cur.en, fm: cur.fm, draft: cur.draft, order, num, at: Date.now() }); else if (q !== true) try { localStorage.removeItem(DK); } catch (e) {} $('#ss').textContent = c.any ? (kept ? '아직 저장 안 함 · 이 기기에 임시 보관' : '아직 저장 안 함') : isNew ? '' : '저장된 상태'; $('#sv').disabled = !c.any; }, q === true ? 0 : 700); }
    function oldDraft() {
      let d = null; try { d = JSON.parse(localStorage.getItem(DK) || 'null'); } catch (e) {} if (!d) return; if (d.v !== 2) { const m = { tk: 'title_ko', te: 'title_en', dk: 'dek_ko', de: 'dek_en', gk: 'tag_ko', ge: 'tag_en', au: 'author', dt: 'date' }, fm = Object.assign({}, cur.fm); Object.keys(m).forEach((k) => { if (d[k] != null) fm[m[k]] = d[k]; }); d = { ko: d.ko, en: d.en, fm, draft: d.dr === '1', order: d.od, num }; }
      const B = $('#bn'); B.hidden = false; B.innerHTML = `<span>이 기기에 저장하지 않은 글이 남아 있다${d.at ? ' (' + esc(new Date(d.at).toLocaleString('ko-KR', { month: 'long', day: 'numeric', hour: 'numeric', minute: '2-digit' })) + ')' : ''}.${d.sha && sha && d.sha !== sha ? ' 그 뒤로 원고가 다른 곳에서 바뀌었다.' : ''}</span><button class="pri" id="dy">이어서 고치기</button><button id="dn">버리기</button>`;
      $('#dy').onclick = () => { cur.ko = d.ko || ''; cur.en = d.en || ''; cur.fm = d.fm || cur.fm; cur.draft = d.draft; if (d.order) order = d.order; if (isNew && d.num) num = d.num; B.hidden = true; info(); paper(); if (cfg.mode !== 'view') fillSrc(); touched(); };
      $('#dn').onclick = () => { try { localStorage.removeItem(DK); } catch (e) {} B.hidden = true; };
    }

    // ------------------------------------------------ 저장
    const NAME = { title: '제목', dek: '부제', tag: '분류', summary: '요약', author: '필자', date: '날짜', image: '대표 사진' }, label = (k) => { const m = k.match(/^(\w+)_(ko|en)$/); return m && NAME[m[1]] ? NAME[m[1]] + (m[2] === 'en' ? ' (영어)' : '') : NAME[k] || k; };
    const mark = (x, y) => { let s = 0, p = x.length, q = y.length; while (s < p && s < q && x[s] === y[s]) s++; while (p > s && q > s && x[p - 1] === y[q - 1]) p--, q--; const l = Math.max(0, s - 40), cut = (t, e) => (l ? '…' : '') + esc(t.slice(l, s)) + '<mark>' + esc(t.slice(s, e).slice(0, 400)) + (e - s > 400 ? '…' : '') + '</mark>' + esc(t.slice(e, e + 40)) + (t.length > e + 40 ? '…' : ''); return (x ? `<div class="was">${cut(x, p)}</div>` : '') + (y ? `<div class="now">${cut(y, q)}</div>` : ''); };
    async function save() {
      flush(); if (dg.open || !alive) return; ed.record(); const c = changed(); if (!c.any) return toast('바뀐 것이 없다');
      const od = String(order).replace(/\D/g, '').padStart(2, '0'), title = (cur.fm.title_ko || cur.fm.title_en || '').trim(), slug = a ? a.slug : W.slugify(cur.fm.title_en) || 'post-' + Date.now().toString(36), path = `${W.DIR}/${num}/${od}-${slug}.md`;
      if (!title) { panel(true); return toast('제목을 적는다'); } if (!/[1-9]/.test(od) && !(a && a.order === od)) { panel(true); return toast('순서는 1 이상 숫자로 적는다'); }
      if (!cur.draft && !(cur.fm.summary_ko || '').trim()) { panel(true); return toast('요약을 쓴다. 요약은 모든 글 맨 위에 들어간다'); }
      const files = new Set(issueFiles()), lost = [...new Set([...((cur.ko || '') + (cur.en || '')).matchAll(/<img[^>]*?\ssrc="([^"]+)"|!\[[^\]]*\]\(([^)\s]+)/g)].map((m) => m[1] || m[2]).filter((n) => !/^(https?:|data:|\/)/.test(n) && !files.has(n) && !pend.some((p) => p.name === n)))];
      const D = Object.keys(c.t).flatMap((g) => E.diffDoc(base[g] || '', c.t[g]).map((d) => Object.assign(d, { g }))), cnt = (k) => D.filter((d) => d.kind === k).length, many = D.some((d) => d.kind === 'many');
      const head = isNew ? '새 글을 저장한다' : [many ? '본문이 크게 바뀜' : '', cnt('changed') && `고친 문단 ${cnt('changed')}`, cnt('added') && `더한 문단 ${cnt('added')}`, cnt('removed') && `지운 문단 ${cnt('removed')}`, Object.keys(c.fm).length && `글 정보 ${Object.keys(c.fm).length}`, c.moved && '순서 바뀜', c.draft && (cur.draft ? '비공개로 바뀜' : '공개로 바뀜'), del.size && `지울 사진 ${del.size}`].filter(Boolean).join(' · ') || '사진만 바뀜';
      const rows = isNew ? '' : Object.keys(c.fm).map((k) => `<li><b>${esc(label(k))}</b>${mark(sumOut(base.fm[k]), sumOut(c.fm[k]))}</li>`).join('') + D.slice(0, 200).map((d) => `<li><b>${{ changed: '고침', added: '더함', removed: '지움', many: '바뀜' }[d.kind]}${d.g === 'en' ? ' (영어)' : ''}</b>${mark(d.before.slice(0, 4000), d.after.slice(0, 4000))}</li>`).join('');
      const live = !cur.draft; const r = await dialog(`<h2>${esc(head)}</h2>${lost.length ? `<p class="err">파일이 없는 사진이 있다: ${esc(lost.join(', '))}</p>` : ''}${rows ? `<ol class="st-diff">${rows}</ol><p class="hint">여기 없는 문단은 한 글자도 바뀌지 않는다.</p>` : ''}<div class="bar"><button class="pri" data-r="yes" autofocus>${live ? '사이트에 올리기' : '비공개로 저장'}</button><button data-r="no">더 고치기</button></div>`, null, true); if (r !== 'yes') return;
      const S = $('#sv'); S.disabled = true; S.textContent = '저장하는 중…';
      try {
        const ch = { fm: c.fm, draft: c.draft ? cur.draft : null, ko: c.t.ko, en: c.t.en }; let text;
        if (isNew) text = W.serializeArticle({ fm: cur.fm, ko: cur.ko, en: cur.en, draft: cur.draft });
        else {
          const T = await api.tree(), now = T[a.path]; if (!now) throw new Error('이 글이 다른 곳에서 지워지거나 순서가 바뀌었다. 목록에서 다시 연다');
          if (now !== sha) { const r2 = await api.blob(now), N = W.parseArticle(r2), hit = [...Object.keys(c.fm).filter((k) => (N.fm[k] || '') !== (base.fm[k] || '')), ...Object.keys(c.t).filter((g) => N[g] !== base[g]).map((g) => g === 'ko' ? '한국어 본문' : '영어 본문')]; if (hit.length && !await ask(`여는 동안 다른 곳에서 ${hit.map((k) => /본문/.test(k) ? k : label(k)).join(', ')}이(가) 먼저 바뀌었다. 지금 화면의 글로 덮어쓸까? 그쪽 글은 깃헙 기록에 남는다.`, '덮어쓰기', '저장하지 않기')) throw new Error('다른 곳에서 바뀐 글이 있어 저장하지 않았다'); raw = r2; }
          text = W.patchArticle(raw, ch);
        }
        const C = [{ path, text }]; if (a && a.path !== path) C.push({ path: a.path, del: true }); pend.forEach((p) => { if (used(p.name)) C.push({ path: `${W.DIR}/${num}/${p.name}`, b64: p.b64 }); }); del.forEach((n) => C.push({ path: `${W.DIR}/${num}/${n}`, del: true }));
        await api.commit(`${isNew ? '글 추가' : '글 수정'}: ${title}`, C); try { localStorage.removeItem(DK); } catch (e) {}
        toast(api.note || (live ? '저장했다. 1~2분 뒤 사이트에 나타난다' : '비공개로 저장했다')); const keep = { y: win.scrollY, lang }; await o.saved(path, keep); // 새로 읽은 원고로 같은 자리에서 다시 연다
      } catch (e) { S.disabled = false; S.textContent = '저장'; if (e.status === 401) { close(); return o.expired(); } dialog(`<p class="err">저장하지 못했다: ${esc(e.message)}</p><p class="hint">고친 글은 이 화면과 이 기기에 그대로 있다.</p><div class="bar"><button class="pri" data-r="no">확인</button></div>`); }
    }
    $('#sv').onclick = save;

    // ------------------------------------------------ 배치, 크기 조절
    function layout() {
      const m = $('.st-main'), n = small(); app.dataset.mode = cfg.mode; app.classList.toggle('noinfo', !cfg.info); m.style.setProperty('--side', cfg.side + 'px'); m.style.setProperty('--src', cfg.src + '%'); tx.style.fontSize = cfg.mono + 'px';
      $$('#md button').forEach((b) => b.classList.toggle('on', b.dataset.m === cfg.mode)); $$('#lg button').forEach((b) => b.classList.toggle('on', b.dataset.l === lang)); $('#inf').classList.toggle('on', cfg.info); $('#sl').textContent = (lang === KO ? '한국어' : '영어') + ' 원고 (HTML)'; void n; size();
    }
    function size() { const room = $('#pv').clientWidth - (small() ? 0 : 44), w = cfg.px ? Math.max(300, Math.min(cfg.px, Math.max(room, 300))) : room; $('#pp').style.width = Math.max(300, w) + 'px'; $('#px').textContent = Math.round(w) + 'px'; $$('[data-w]').forEach((b) => b.classList.toggle('on', b.dataset.w === cfg.w)); }
    function zoom() { if (doc && doc.body) doc.body.style.zoom = cfg.zoom / 100; $('#zm').textContent = cfg.zoom + '%'; }
    function drag(el, f) { el.addEventListener('pointerdown', (e) => { e.preventDefault(); try { el.setPointerCapture(e.pointerId); } catch (x) {} app.classList.add('drag'); const s = f(e); const mv = (q) => { s(q); size(); }, up = () => { el.removeEventListener('pointermove', mv); app.classList.remove('drag'); save_(); }; el.addEventListener('pointermove', mv); el.addEventListener('pointerup', up, { once: true }); el.addEventListener('pointercancel', up, { once: true }); }); }
    drag($('#s1'), (e) => { const w = cfg.side, x = e.clientX; return (q) => { cfg.side = Math.max(220, Math.min(root.innerWidth * 0.6, w + q.clientX - x)); $('.st-main').style.setProperty('--side', cfg.side + 'px'); }; });
    drag($('#s2'), () => { const r = $('#ps').getBoundingClientRect(), m = $('.st-main').getBoundingClientRect(), t = small(), all = t ? m.height : m.width, max = Math.max(20, 100 - ((t ? 160 : r.left - m.left + 340) / all) * 100); return (q) => { cfg.src = Math.max(15, Math.min(max, ((t ? q.clientY - r.top : q.clientX - r.left) / all) * 100)); $('.st-main').style.setProperty('--src', cfg.src + '%'); }; });
    $$('.grip').forEach((g) => { const k = g.classList.contains('l') ? -2 : 2; drag(g, (e) => { const w = $('#pp').offsetWidth, x = e.clientX; return (q) => { cfg.px = Math.max(300, w + (q.clientX - x) * k); cfg.w = 'my'; if (cfg.px >= $('#pv').clientWidth - 44) { cfg.px = 0; cfg.w = 'pc'; } }; }); });
    $('#s1').ondblclick = () => { cfg.side = 320; layout(); save_(); }; $('#s2').ondblclick = () => { cfg.src = 46; layout(); save_(); };
    $$('[data-fz]').forEach((b) => b.onclick = () => { cfg.mono = Math.max(11, Math.min(24, cfg.mono + +b.dataset.fz)); tx.style.fontSize = cfg.mono + 'px'; save_(); });
    $$('#md button').forEach((b) => b.onclick = () => { flush(); const v = cfg.mode; cfg.mode = b.dataset.m; if (v === cfg.mode) return; if (cfg.mode === 'both' && root.innerWidth < 1500) cfg.info = false; const c = v !== 'html' && ed.current(); layout(); save_(); if (cfg.mode !== 'view') { fillSrc(); if (c) { lastFollow = null; follow(true); } } if (v === 'html') { const q = ed.blockAt(tx.selectionStart); if (q) q.scrollIntoView({ block: 'center' }); } bar(); });
    $$('#lg button').forEach((b) => b.onclick = () => { flush(); if (b.dataset.l === lang) return; ed.record(); body(); twin(); Object.keys(auto).forEach((k) => delete auto[k]); lang = b.dataset.l; win.scrollTo(0, 0); paper(); layout(); if (cfg.mode !== 'view') { tx.value = body(); tx.scrollTop = 0; } });
    $('#inf').onclick = () => panel(!cfg.info);
    const rs = () => { const v = root.visualViewport; app.style.setProperty('--h', (v ? v.height : root.innerHeight) + 'px'); app.style.setProperty('--y', (v ? v.offsetTop : 0) + 'px'); size(); }; root.addEventListener('resize', rs); if (root.visualViewport) { root.visualViewport.addEventListener('resize', rs); root.visualViewport.addEventListener('scroll', rs); }
    const leave = (e) => { if (last) { e.preventDefault(); e.returnValue = ''; } }; root.addEventListener('beforeunload', leave);
    const keys = (e) => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 's' && document.activeElement !== tx) { e.preventDefault(); save(); } }; document.addEventListener('keydown', keys);
    tx.addEventListener('focus', bar);
    function close() { alive = false; clearTimeout(dTimer); clearTimeout(srcTimer); if (ed) ed.destroy(); root.removeEventListener('resize', rs); if (root.visualViewport) { root.visualViewport.removeEventListener('resize', rs); root.visualViewport.removeEventListener('scroll', rs); } root.removeEventListener('beforeunload', leave); document.removeEventListener('keydown', keys); document.body.classList.remove('studio'); app.removeAttribute('data-mode'); app.className = ''; }
    $('#bk').onclick = async () => { flush(); const c = changed(); if (c.any && !await ask('저장하지 않은 글이 있다. 나가도 이 기기에 임시로 남아 있어 다음에 이어서 고칠 수 있다.', '목록으로', '계속 고치기')) return; if (c.any) store(DK, { v: 2, sha, ko: cur.ko, en: cur.en, fm: cur.fm, draft: cur.draft, order, num, at: Date.now() }); close(); o.back(); };

    if (o.keep) lang = o.keep.lang; info(); layout(); rs(); paper(); if (cfg.mode !== 'view') fillSrc(); if (o.keep) { const t = () => win.scrollTo(0, o.keep.y); t(); setTimeout(t, 60); setTimeout(t, 400); } else oldDraft();
    return { get ed() { return ed; }, get doc() { return doc; }, get win() { return win; }, cur, changed, save, close, cfg };
  }
  root.WWStudio = { open };
})(window);
