(function () {
  const W = window.WW, $app = document.getElementById('app');
  const LS = 'ww_admin_token';
  let api = null, me = null, state = { issues: [], arts: [], filter: 'all' };
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const today = () => { const d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
  const $ = (s, r) => (r || document).querySelector(s);
  function toast(m) { const t = $('#toast'); t.textContent = m; t.classList.add('on'); clearTimeout(toast.t); toast.t = setTimeout(() => t.classList.remove('on'), 2600); }
  const SITE = window.WW_SITE || new URL('../', location.href).href;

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
      it.articles.forEach((a) => jobs.push(api.blob(a.sha).then((t) => { Object.assign(a, W.parseArticle(t), { issue: it.num, raw: t }); state.arts.push(a); })));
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
    $('#new').onclick = () => edit(null);
    $('#newi').onclick = () => issueView(null);
    $('#lo').onclick = logout;
    document.querySelectorAll('.chip').forEach((b) => b.onclick = () => { state.filter = b.dataset.f; listView(); });
    document.querySelectorAll('.post').forEach((r) => r.onclick = () => edit(state.arts.find((a) => a.path === r.dataset.p)));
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
  // 저장된 사진: "호/파일" 을 토큰으로 받아 이 화면에서만 쓰는 주소를 돌려준다.
  const MIME = { jpg: 'image/jpeg', jpeg: 'image/jpeg', png: 'image/png', webp: 'image/webp', gif: 'image/gif', svg: 'image/svg+xml' }, rawCache = {};
  async function rawImage(key) {
    const sha = (state.tree || {})[W.DIR + '/' + decodeURI(key)];
    if (!sha) return Promise.reject(new Error('없는 사진: ' + key));
    return rawCache[sha] || (rawCache[sha] = api.image(sha, MIME[(key.match(/\.(\w+)$/) || [, ''])[1].toLowerCase()] || 'application/octet-stream').catch((e) => { delete rawCache[sha]; throw e; }));
  }

  // ---------- editor (화면은 studio.js, 본문은 editor.js)
  function editView(a, keep) {
    const nums = state.issues.map((i) => i.num);
    if (!nums.length) { toast('먼저 호를 만든다'); return issueView(null); }
    const nextOrder = (num) => { const it = state.issues.find((i) => i.num === num); return String(Math.max(0, ...it.articles.map((x) => parseInt(x.order, 10))) + 1).padStart(2, '0'); };
    const A = a ? { fm: a.fm, en: a.en, ko: a.ko, draft: a.draft } : { fm: { date: today(), tag_ko: '기고문', tag_en: 'Essay', author: me ? me.penName : '' }, en: '', ko: '', draft: true };
    return window.WWStudio.open({ a, A, raw: a && a.raw, num: a ? a.issue : (state.filter !== 'all' ? state.filter : nums[0]), issues: state.issues, tree: () => state.tree, api, me, keep, esc, toast, prepare, rawImage, issueName, nextOrder, site: SITE, css: window.WW_CSS || SITE,
      back: listView, expired: logout, saved: async (path, k) => { await load(); const n = state.arts.find((x) => x.path === path); if (window.WW_STUDIO) window.WW_STUDIO.close(); window.WW_STUDIO = null; if (n) window.WW_STUDIO = editView(n, k); else listView(); } });
  }
  const edit = (a) => { window.scrollTo(0, 0); window.WW_STUDIO = editView(a); };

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
    if (a) edit(a);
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
