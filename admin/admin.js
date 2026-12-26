(function () {
  const W = window.WW, $app = document.getElementById('app');
  const LS = 'ww_admin_token';
  let api = null, me = null, state = { issues: [], arts: [], filter: 'all' };
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const today = () => { const d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
  const $ = (s, r) => (r || document).querySelector(s);
  function toast(m) { const t = $('#toast'); t.textContent = m; t.classList.add('on'); clearTimeout(toast.t); toast.t = setTimeout(() => t.classList.remove('on'), 2600); }
  const isImg = (n) => /\.(jpe?g|png|gif|webp|svg)$/i.test(n);
  const SITE = new URL('../', location.href).href;

  // ---------- login
  function loginView(err) {
    $('#who').textContent = '';
    $app.innerHTML = `<h1>로그인</h1>
<div class="card"><p>GitHub 접근 토큰을 한 번만 붙여 넣으면 이 기기에 저장된다.</p>
<label for="tk">접근 토큰</label><input id="tk" type="password" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="github_pat_…">
<div class="err" id="er">${esc(err || '')}</div>
<div class="bar"><button class="pri" id="go">로그인</button></div>
<details><summary>토큰은 어디서 받나 (운영진 필진)</summary><ol class="hint">
<li>고문이 보낸 저장소 초대 메일을 열어 수락한다. 본인 GitHub 계정이 필요하다.</li>
<li>github.com → 오른쪽 위 프로필 → Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token (classic).</li>
<li>Note에 webwobble, Expiration은 90일로 둔다. 체크 칸은 repo를 켠다. 원고 저장소가 비공개라 public_repo만으로는 들어가지 못한다.</li>
<li>Generate token을 누르고 나온 ghp_로 시작하는 글자를 복사해 위 칸에 붙여 넣는다. 이 화면을 나가면 다시 볼 수 없다.</li></ol></details>
<details><summary>토큰은 어디서 받나 (고문 계정)</summary><ol class="hint">
<li>github.com 에 pity-planet 계정으로 로그인한다.</li>
<li>Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token.</li>
<li>Repository access는 Only select repositories에서 pityplanet 하나만 고른다.</li>
<li>Permissions → Repository permissions → Contents를 Read and write로, Actions를 Read-only로 둔다. 만료는 1년으로 한다.</li>
<li>만든 토큰을 복사해서 위 칸에 붙여 넣는다.</li></ol></details></div>`;
    $('#go').onclick = async () => {
      const tk = $('#tk').value.trim(); if (!tk) return;
      $('#go').disabled = true; $('#er').textContent = '확인하는 중…';
      try { const a = W.Api(tk); const u = await a.verify(); localStorage.setItem(LS, tk); api = a; me = u; $('#who').textContent = u.penName; listView(); }
      catch (e) { loginView('로그인하지 못했다: ' + e.message); }
    };
  }
  function logout() { localStorage.removeItem(LS); api = null; loginView(); }

  // ---------- data
  async function load() {
    const tree = await api.tree();
    state.tree = tree; state.issues = W.organize(tree);
    const jobs = [];
    state.arts = [];
    state.issues.forEach((it) => {
      it.files.sort((a, b) => a.name.localeCompare(b.name));
      if (it.issuePath) jobs.push(api.blob(tree[it.issuePath]).then((t) => { it.meta = W.parseIssue(t); }));
      it.articles.forEach((a) => jobs.push(api.blob(a.sha).then((t) => { Object.assign(a, W.parseArticle(t), { issue: it.num }); state.arts.push(a); })));
    });
    await Promise.all(jobs);
    state.arts.sort((a, b) => b.issue.localeCompare(a.issue) || a.order.localeCompare(b.order));
  }
  const issueName = (it) => { const m = (it.meta && it.meta.fm) || {}; const n = parseInt(it.num, 10) + '호'; return m.title_ko && !m.title_ko.includes(n) ? `${n} ${m.title_ko}` : (m.title_ko || n); };

  // ---------- list (board)
  async function listView() {
    $app.innerHTML = '<p class="hint">불러오는 중…</p>';
    try { await load(); } catch (e) { if (e.status === 401) return logout(); $app.innerHTML = `<div class="err">불러오지 못했다: ${esc(e.message)}</div><button id="rt">다시 시도</button>`; $('#rt').onclick = listView; return; }
    const f = state.filter, rows = state.arts.filter((a) => f === 'all' || a.issue === f);
    $app.innerHTML = `<h1>글 목록</h1>
<div class="bar"><button class="pri" id="new">＋ 새 글</button><button id="newi">새 호</button><span class="sp"></span><button id="lo">로그아웃</button></div>
<div class="chips"><button class="chip ${f === 'all' ? 'on' : ''}" data-f="all">전체 ${state.arts.length}</button>${state.issues.map((it) => `<button class="chip ${f === it.num ? 'on' : ''}" data-f="${it.num}">${esc(issueName(it))}</button>`).join('')}</div>
${f !== 'all' ? `<div class="bar"><button id="ei">이 호 정보·표지 색</button><span class="hint" style="align-self:center">▲▼로 순서를 바꾼다</span></div>` : ''}
<div id="rows">${rows.map((a) => `<div class="post" data-p="${esc(a.path)}"><span class="n">${esc(a.order)}</span><span class="t">${esc(a.fm.title_ko || a.fm.title_en || a.slug)}</span><span class="badge ${a.draft ? 'draft' : 'live'}">${a.draft ? '비공개' : '공개'}</span>${f !== 'all' ? '<span class="mv"><button data-mv="-1">▲</button><button data-mv="1">▼</button></span>' : ''}<span class="m">${parseInt(a.issue, 10)}호 · ${esc(a.fm.tag_ko || '')} · ${esc(a.fm.date || '')}${a.fm.author ? ' · ' + esc(a.fm.author) : ''}</span></div>`).join('') || '<p class="hint">글이 없다.</p>'}</div>
<p class="hint" id="build"></p>`;
    $('#new').onclick = () => editView(null);
    $('#newi').onclick = () => issueView(null);
    $('#lo').onclick = logout;
    document.querySelectorAll('.chip').forEach((b) => b.onclick = () => { state.filter = b.dataset.f; listView(); });
    document.querySelectorAll('.post').forEach((r) => r.onclick = () => editView(state.arts.find((a) => a.path === r.dataset.p)));
    if (f !== 'all') $('#ei').onclick = () => issueView(state.issues.find((i) => i.num === f));
    document.querySelectorAll('[data-mv]').forEach((b) => b.onclick = async (e) => { e.stopPropagation(); await move(b.closest('.post').dataset.p, +b.dataset.mv); });
    buildStatus($('#build'));
  }
  async function move(path, dir) {
    const it = state.issues.find((i) => i.articles.some((x) => x.path === path)), L = it.articles, i = L.findIndex((x) => x.path === path), j = i + dir;
    if (j < 0 || j >= L.length) return;
    const A = L[i], B = L[j], np = (x, o) => `content/issues/${it.num}/${o}-${x.slug}.md`;
    try { await api.commit(`순서 변경: ${A.slug}`, [{ path: A.path, del: true }, { path: B.path, del: true }, { path: np(A, B.order), sha: A.sha }, { path: np(B, A.order), sha: B.sha }]); toast('순서를 바꿨다'); listView(); }
    catch (e) { toast('순서를 바꾸지 못했다: ' + e.message); }
  }
  async function buildStatus(el) {
    try {
      const r = await api.lastRun(); if (!r || !el.isConnected) return;
      const map = { completed: r.conclusion === 'success' ? '완료' : '실패', in_progress: '게시 중', queued: '대기 중' };
      el.textContent = `사이트 반영: ${map[r.status] || r.status} (${new Date(r.created_at).toLocaleString('ko-KR')})`;
      if (r.status !== 'completed') setTimeout(() => el.isConnected && buildStatus(el), 8000);
    } catch (e) {}
  }

  // ---------- image helpers
  function fileToImage(file) {
    return new Promise((res, rej) => { const u = URL.createObjectURL(file), im = new Image(); im.onload = () => { URL.revokeObjectURL(u); res(im); }; im.onerror = () => rej(new Error('이 사진을 읽지 못했다. 아이폰이면 설정에서 카메라 형식을 "호환성 우선"으로 바꾸거나 JPEG로 저장해 올린다')); im.src = u; });
  }
  async function prepare(file) {
    if (file.size > 30e6) throw new Error('사진이 너무 크다 (30MB 이하)');
    const stamp = new Date().toISOString().replace(/\D/g, '').slice(0, 14) + Math.random().toString(36).slice(2, 5);
    const ext = (file.name.match(/\.(\w+)$/) || [, ''])[1].toLowerCase();
    if (['gif', 'svg'].includes(ext) || (ext === 'png' && file.size < 900000)) {
      const b = new Uint8Array(await file.arrayBuffer()); let s = ''; b.forEach((c) => s += String.fromCharCode(c));
      return { name: `img-${stamp}.${ext}`, b64: btoa(s), url: URL.createObjectURL(file) };
    }
    const im = await fileToImage(file), max = 2000, k = Math.min(1, max / Math.max(im.naturalWidth, im.naturalHeight));
    const c = document.createElement('canvas'); c.width = Math.round(im.naturalWidth * k); c.height = Math.round(im.naturalHeight * k);
    const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.drawImage(im, 0, 0, c.width, c.height);
    const url = c.toDataURL('image/jpeg', 0.86);
    return { name: `img-${stamp}.jpg`, b64: url.split(',')[1], url };
  }
  // 저장된 사진: <img data-raw="호/파일"> 로 넣어 두고 fillRaw가 받아서 채운다.
  const MIME = { jpg: 'image/jpeg', jpeg: 'image/jpeg', png: 'image/png', webp: 'image/webp', gif: 'image/gif', svg: 'image/svg+xml' }, rawCache = {};
  async function rawImage(key) {
    const sha = (state.tree || {})[W.DIR + '/' + decodeURI(key)];
    if (!sha) return Promise.reject(new Error('없는 사진: ' + key));
    return rawCache[sha] || (rawCache[sha] = api.image(sha, MIME[(key.match(/\.(\w+)$/) || [, ''])[1].toLowerCase()] || 'application/octet-stream').catch((e) => { delete rawCache[sha]; throw e; }));
  }
  function fillRaw(doc) { doc.querySelectorAll('img[data-raw]').forEach((im) => { const k = im.dataset.raw; im.removeAttribute('data-raw'); rawImage(k).then((u) => { im.src = u; }, () => { im.alt = im.alt || '사진을 불러오지 못했다'; }); }); }

  // ---------- tiny markdown preview
  function mdPrev(t, num, pend) {
    const inl = (s) => esc(s).replace(/!\[([^\]]*)\]\(([^)]+)\)/g, (m, a, u) => { const p = pend.find((x) => x.name === u); return `<img alt="${a}" ${p ? `src="${p.url}"` : /^https?:/.test(u) ? `src="${u}"` : `data-raw="${num}/${u}"`}>`; })
      .replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2">$1</a>').replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/\*([^*]+)\*/g, '<i>$1</i>');
    return t.split(/\n{2,}/).map((b) => { b = b.trim(); if (!b) return ''; let m;
      if ((m = b.match(/^(#{1,4})\s+(.*)$/s))) return `<h${m[1].length + 1}>${inl(m[2])}</h${m[1].length + 1}>`;
      if (/^>/.test(b)) return `<blockquote>${inl(b.replace(/^>\s?/gm, ''))}</blockquote>`;
      if (/^([-*]|\d+\.)\s/.test(b)) return '<ul>' + b.split('\n').map((l) => `<li>${inl(l.replace(/^([-*]|\d+\.)\s/, ''))}</li>`).join('') + '</ul>';
      return `<p>${inl(b).replace(/\n/g, '<br>')}</p>`; }).join('');
  }

  // ---------- editor
  function editView(a) {
    const isNew = !a;
    const nums = state.issues.map((i) => i.num);
    const cur = a ? a.issue : (state.filter !== 'all' ? state.filter : nums[0]);
    if (!nums.length) { toast('먼저 호를 만든다'); return issueView(null); }
    const A = a ? JSON.parse(JSON.stringify({ fm: a.fm, en: a.en, ko: a.ko, draft: a.draft })) : { fm: { date: today(), tag_ko: '기고문', tag_en: 'Essay', author: me ? me.penName : '' }, en: '', ko: '', draft: true };
    const pend = [], del = new Set(); let lang = 'ko';
    const issue = () => state.issues.find((i) => i.num === $('#is').value);
    const nextOrder = (num) => { const it = state.issues.find((i) => i.num === num); return String(Math.max(0, ...it.articles.map((x) => parseInt(x.order, 10))) + 1).padStart(2, '0'); };

    $app.innerHTML = `<h1>${isNew ? '새 글' : '글 수정'}</h1>
<div class="bar"><button id="bk">← 목록</button><span class="sp"></span>${isNew ? '' : `<a class="btn" id="vw" target="_blank" href="${SITE}issues/${a.issue}/${a.slug}/" style="text-decoration:none;display:inline-flex;align-items:center">공개 페이지 ↗</a>`}</div>
<div class="g2"><div><label>호</label><select id="is" ${isNew ? '' : 'disabled'}>${state.issues.map((i) => `<option value="${i.num}" ${i.num === cur ? 'selected' : ''}>${esc(issueName(i))}</option>`).join('')}</select></div>
<div><label>순서 (호 안에서 몇 번째)</label><input id="od" inputmode="numeric" value="${a ? a.order : nextOrder(cur)}"></div></div>
<label>제목</label><input id="tk" value="${esc(A.fm.title_ko)}" placeholder="한국어 제목">
<label>제목 (영어, 비워도 된다)</label><input id="te" value="${esc(A.fm.title_en)}">
<label>부제</label><input id="dk" value="${esc(A.fm.dek_ko)}">
<label>부제 (영어)</label><input id="de" value="${esc(A.fm.dek_en)}">
<label>요약 (글 맨 위에 첫 블록으로 보인다. 필수)</label><div class="hint">문제, 방법, 결론 순서로 쓴다. 빈 줄을 넣으면 문단이 나뉜다.</div><textarea id="sk" rows="6" placeholder="이 글이 무엇을 묻고, 어떻게 살피고, 무엇을 말하는지 쓴다">${esc((A.fm.summary_ko || '').replace(/\\n/g, '\n'))}</textarea>
<label>요약 (영어, 비워도 된다)</label><textarea id="se" rows="3">${esc((A.fm.summary_en || '').replace(/\\n/g, '\n'))}</textarea>
<div class="g2"><div><label>분류</label><input id="gk" value="${esc(A.fm.tag_ko)}" placeholder="기고문"></div><div><label>분류 (영어)</label><input id="ge" value="${esc(A.fm.tag_en)}" placeholder="Essay"></div>
<div><label>필자</label><input id="au" value="${esc(A.fm.author)}"></div><div><label>날짜</label><input id="dt" type="date" value="${esc(A.fm.date)}"></div></div>
<label>사진</label><div class="hint">사진을 올리면 이 호 폴더에 저장된다. 사진 아래 버튼으로 본문에 넣거나 글 맨 위 큰 사진으로 정한다.</div>
<div class="bar"><button id="up">사진 올리기</button><input id="fi" type="file" accept="image/*" multiple hidden></div><div class="tray" id="tray"></div>
<div class="chips" style="margin-top:18px"><button class="chip on" data-l="ko">한국어 본문</button><button class="chip" data-l="en">영어 본문</button><button class="chip" data-l="pv">미리보기</button></div>
<div class="tools"><button data-m="## ">소제목</button><button data-m="> ">인용</button><button data-m="**">굵게</button><button data-m="[">링크</button></div>
<textarea id="bd"></textarea><div class="prev" id="pv" hidden></div>
<label>공개 상태</label><select id="dr"><option value="1" ${A.draft ? 'selected' : ''}>비공개 (임시 저장)</option><option value="0" ${A.draft ? '' : 'selected'}>공개</option></select>
<div class="err" id="er"></div>
<div class="stick"><button class="pri" id="sv">저장</button>${isNew ? '' : '<button class="dan" id="rm">삭제</button>'}<span class="sp"></span></div>`;

    const bd = $('#bd');
    const sync = () => { if (lang !== 'pv') A[lang] = bd.value; };
    const showLang = (l) => { sync(); lang = l; document.querySelectorAll('.chips [data-l]').forEach((b) => b.classList.toggle('on', b.dataset.l === l));
      $('#pv').hidden = l !== 'pv'; bd.hidden = l === 'pv'; document.querySelector('.tools').hidden = l === 'pv';
      if (l === 'pv') preview(); else bd.value = A[l]; };
    function preview() {
      const pl = A.ko ? 'ko' : 'en', num = $('#is').value;
      const doc = `<!doctype html><html lang="${pl}" class="js"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><base href="${SITE}"><link rel="stylesheet" href="mag/mag.css"></head><body><main><article><header class="art-head"><div class="in"><h1 class="hdf">${esc($('#tk').value || $('#te').value)}</h1><p class="dek">${esc($('#dk').value)}</p><p class="byline">${esc($('#dt').value.replace(/-/g, '.'))} · ${esc($('#gk').value)}${$('#au').value ? ' · ' + esc($('#au').value) : ''}</p></div></header><div class="in art-body"><div class="art-text"><div class="${pl}">${mdPrev(A[pl], num, pend)}</div></div></div></article></main></body></html>`;
      $('#pv').innerHTML = '<iframe style="width:100%;height:70vh;border:0;background:#fff"></iframe>'; const fr = $('#pv').firstChild; fr.onload = () => fillRaw(fr.contentDocument); fr.srcdoc = doc;
    }
    document.querySelectorAll('.chips [data-l]').forEach((b) => b.onclick = () => showLang(b.dataset.l));
    bd.value = A.ko;

    function tray() {
      const num = $('#is').value, it = issue();
      const files = it.files.filter((f) => isImg(f.name) && !del.has(f.name)).map((f) => ({ name: f.name, raw: num + '/' + f.name })).concat(pend.map((p) => ({ name: p.name, url: p.url })));
      $('#tray').innerHTML = files.map((f) => `<div class="th ${A.fm.image === f.name ? 'cov' : ''}" data-n="${esc(f.name)}"><img ${f.raw ? `data-raw="${esc(f.raw)}"` : `src="${esc(f.url)}"`} alt=""><div class="nm">${esc(f.name)}</div><div class="bt"><button data-a="ins">본문에</button><button data-a="cov">${A.fm.image === f.name ? '대표 해제' : '대표로'}</button><button data-a="del">지움</button></div></div>`).join('') || '<span class="hint">올린 사진이 없다.</span>'; fillRaw($('#tray'));
      document.querySelectorAll('.th button').forEach((b) => b.onclick = () => { const n = b.closest('.th').dataset.n, k = b.dataset.a;
        if (k === 'ins') { if (lang === 'pv') showLang('ko'); const s = bd.selectionStart || bd.value.length, v = bd.value; bd.value = v.slice(0, s) + `\n\n![](${n})\n\n` + v.slice(s); toast('본문에 넣었다'); }
        if (k === 'cov') A.fm.image = A.fm.image === n ? '' : n;
        if (k === 'del') { if (!confirm(n + ' 사진을 지운다. 저장할 때 반영된다.')) return; const pi = pend.findIndex((p) => p.name === n); if (pi >= 0) pend.splice(pi, 1); else del.add(n); if (A.fm.image === n) A.fm.image = ''; }
        tray(); });
    }
    tray();
    $('#is').onchange = () => { $('#od').value = nextOrder($('#is').value); pend.length = 0; del.clear(); tray(); };
    $('#up').onclick = () => $('#fi').click();
    $('#fi').onchange = async (e) => { for (const f of e.target.files) { try { pend.push(await prepare(f)); } catch (x) { toast(x.message); } } e.target.value = ''; tray(); };
    document.querySelectorAll('.tools button').forEach((b) => b.onclick = () => { const m = b.dataset.m, s = bd.selectionStart, e2 = bd.selectionEnd, v = bd.value, sel = v.slice(s, e2);
      let ins; if (m === '**') ins = `**${sel || '강조'}**`; else if (m === '[') ins = `[${sel || '글자'}](https://)`; else ins = (s && v[s - 1] !== '\n' ? '\n' : '') + m + sel;
      bd.value = v.slice(0, s) + ins + v.slice(e2); bd.focus(); });
    $('#bk').onclick = () => { if (dirty && !confirm('저장하지 않은 내용이 있다. 나가도 이 기기에는 임시로 남아 있다.')) return; listView(); };
    // 이 기기에 자동 임시 저장 (저장 실패나 새로고침에 대비)
    const DK = 'ww_draft_' + (a ? a.path : 'new'), IDS = ['tk', 'te', 'dk', 'de', 'gk', 'ge', 'au', 'dt', 'od', 'dr']; let dirty = false;
    const snap = () => { sync(); const o = { ko: A.ko, en: A.en }; IDS.forEach((k) => o[k] = $('#' + k).value); try { localStorage.setItem(DK, JSON.stringify(o)); } catch (e) {} };
    $app.oninput = () => { dirty = true; clearTimeout(snap.t); snap.t = setTimeout(snap, 800); };
    try { const o = JSON.parse(localStorage.getItem(DK) || 'null');
      if (o && confirm('저장하지 못한 임시 글이 있다. 불러온다?')) { IDS.forEach((k) => { if (o[k] != null) $('#' + k).value = o[k]; }); A.ko = o.ko; A.en = o.en; bd.value = A[lang]; dirty = true; }
      else if (o) localStorage.removeItem(DK); } catch (e) {}

    $('#sv').onclick = async () => {
      sync(); const er = $('#er'); er.textContent = '';
      const num = $('#is').value, od = String($('#od').value).replace(/\D/g, '').padStart(2, '0');
      const title = $('#tk').value.trim() || $('#te').value.trim();
      if (!title) { er.textContent = '제목을 적는다'; return; }
      if (!od.replace(/0/g, '')) { er.textContent = '순서는 1 이상 숫자로 적는다'; return; }
      const slug = a ? a.slug : (W.slugify($('#te').value) || 'post-' + Date.now().toString(36));
      const path = `content/issues/${num}/${od}-${slug}.md`;
      const it = state.issues.find((i) => i.num === num);
      if (it.articles.some((x) => x.path === path && (!a || x.path !== a.path))) { er.textContent = '같은 이름의 글이 이미 있다. 순서를 바꾼다'; return; }
      if ($('#dr').value !== '1' && !$('#sk').value.trim()) { er.textContent = '요약을 쓴다. 요약은 모든 글 맨 위에 들어간다'; $('#sk').focus(); return; }
      const fm = Object.assign({}, A.fm, { summary_ko: $('#sk').value.trim().replace(/\s*\n\s*/g, '\\n'), summary_en: $('#se').value.trim().replace(/\s*\n\s*/g, '\\n'), title_ko: $('#tk').value, title_en: $('#te').value, dek_ko: $('#dk').value, dek_en: $('#de').value, tag_ko: $('#gk').value, tag_en: $('#ge').value, author: $('#au').value, date: $('#dt').value });
      const text = W.serializeArticle({ fm, en: A.en, ko: A.ko, draft: $('#dr').value === '1' });
      const ch = [{ path, text }];
      if (a && a.path !== path) ch.push({ path: a.path, del: true });
      pend.forEach((p) => { if ((A.ko + A.en).includes(p.name) || fm.image === p.name) ch.push({ path: `content/issues/${num}/${p.name}`, b64: p.b64 }); });
      del.forEach((n) => ch.push({ path: `content/issues/${num}/${n}`, del: true }));
      $('#sv').disabled = true; $('#sv').textContent = '저장하는 중…';
      try { await api.commit(`${isNew ? '글 추가' : '글 수정'}: ${title}`, ch); localStorage.removeItem(DK); dirty = false; toast($('#dr').value === '0' ? '저장했다. 1~2분 뒤 사이트에 나타난다' : '임시 저장했다'); state.filter = num; listView(); }
      catch (e) { er.textContent = '저장하지 못했다: ' + e.message; $('#sv').disabled = false; $('#sv').textContent = '저장'; if (e.status === 401) logout(); }
    };
    if (!isNew) $('#rm').onclick = async () => {
      if (!confirm(`"${A.fm.title_ko || a.slug}" 글을 삭제한다. 되돌리려면 GitHub 기록에서 복구해야 한다.`)) return;
      try { await api.commit(`글 삭제: ${a.slug}`, [{ path: a.path, del: true }]); localStorage.removeItem(DK); toast('삭제했다'); listView(); } catch (e) { $('#er').textContent = '삭제하지 못했다: ' + e.message; }
    };
  }

  // ---------- issue editor
  function issueView(it) {
    const isNew = !it;
    const num = it ? it.num : String(Math.max(0, ...state.issues.map((i) => parseInt(i.num, 10))) + 1).padStart(2, '0');
    const M = it && it.meta ? JSON.parse(JSON.stringify(it.meta)) : { fm: { color: '#EB4A2D', cover_text: 'light', date: today().slice(0, 4) + '.' + today().slice(5, 7) }, draft: false };
    const f = (k, l, ph) => `<label>${l}</label><input data-k="${k}" value="${esc(M.fm[k])}" ${ph ? `placeholder="${ph}"` : ''}>`;
    $app.innerHTML = `<h1>${isNew ? '새 호' : '호 정보'} · ${parseInt(num, 10)}호</h1>
<div class="bar"><button id="bk">← 목록</button></div>
<p class="hint">호에는 글이 하나 이상 공개되어야 사이트에 나타난다.</p>
<div class="g2"><div>${f('title_ko', '호 제목', '2호')}</div><div>${f('title_en', '호 제목 (영어)', 'Issue 02')}</div>
<div>${f('theme_ko', '주제')}</div><div>${f('theme_en', '주제 (영어)')}</div>
<div>${f('date', '날짜 (표시용)', '2027.01')}</div><div><label>표지 색</label><div style="display:flex;gap:8px"><input type="color" id="cp" value="${/^#[0-9a-f]{6}$/i.test(M.fm.color || '') ? M.fm.color : '#EB4A2D'}" style="width:56px;padding:2px"><input data-k="color" value="${esc(M.fm.color)}"></div></div>
<div>${f('date_full_ko', '날짜 긴 표기', '2027년 1월')}</div><div>${f('date_full_en', '날짜 긴 표기 (영어)', 'January 2027')}</div>
<div><label>표지 글자색</label><select data-k="cover_text"><option value="light" ${M.fm.cover_text !== 'dark' ? 'selected' : ''}>밝은 글자</option><option value="dark" ${M.fm.cover_text === 'dark' ? 'selected' : ''}>어두운 글자</option></select></div>
<div>${f('cover_image', '표지 사진 파일 이름 (선택)')}</div></div>
${f('lede_ko', '소개 문장')}${f('lede_en', '소개 문장 (영어)')}${f('desc_ko', '목록용 짧은 설명')}${f('desc_en', '목록용 짧은 설명 (영어)')}
<div class="err" id="er"></div><div class="stick"><button class="pri" id="sv">저장</button></div>`;
    $('#bk').onclick = listView;
    $('#cp').oninput = () => { $('[data-k=color]').value = $('#cp').value; };
    $('[data-k=color]').oninput = (e) => { if (/^#[0-9a-f]{6}$/i.test(e.target.value)) $('#cp').value = e.target.value; };
    $('#sv').onclick = async () => {
      document.querySelectorAll('[data-k]').forEach((e) => M.fm[e.dataset.k] = e.value);
      try { await api.commit(`${isNew ? '호 추가' : '호 수정'}: ${num}`, [{ path: `content/issues/${num}/issue.md`, text: W.serializeIssue({ fm: M.fm, draft: false }) }]); toast('저장했다'); listView(); }
      catch (e) { $('#er').textContent = '저장하지 못했다: ' + e.message; }
    };
  }

  // ---------- start
  function openFromHash() {
    const m = location.hash.match(/^#edit=(\d+)\/(.+)$/);
    if (!m) return;
    const a = state.arts.find((x) => x.issue === m[1] && x.slug === decodeURIComponent(m[2]));
    if (a) editView(a);
  }
  async function start() {
    if (window.WW_API_FACTORY) { api = window.WW_API_FACTORY(); $('#who').textContent = 'demo'; return listView(); }
    const tk = localStorage.getItem(LS);
    if (!tk) return loginView();
    api = W.Api(tk);
    try { const u = await api.verify(); me = u; $('#who').textContent = u.penName; await listView(); openFromHash(); } catch (e) { loginView(e.status === 401 ? '저장된 토큰이 만료되었다. 새로 붙여 넣는다' : '확인하지 못했다: ' + e.message); }
  }
  start();
})();
