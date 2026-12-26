/* .webwobble admin core: GitHub API + front matter helpers. No DOM. */
(function (root) {
  const REPO = 'pity-planet/pityplanet', OWNER = 'pity-planet', BRANCH = 'main', DIR = 'content/issues';
  const KEYS = ['title_en', 'title_ko', 'dek_en', 'dek_ko', 'summary_en', 'summary_ko', 'excerpt_en', 'excerpt_ko', 'caption_en', 'caption_ko', 'tag_en', 'tag_ko', 'author', 'date', 'image', 'draft'];

  const b64enc = (s) => { const u = new TextEncoder().encode(s); let b = ''; for (let i = 0; i < u.length; i += 0x8000) b += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); return btoa(b); };
  const b64dec = (s) => { const b = atob(s.replace(/\s/g, '')); const u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new TextDecoder().decode(u); };

  function parseFront(text) {
    const m = text.match(/^---\s*\n([\s\S]*?)\n---\s*\n?([\s\S]*)$/);
    if (!m) return { fm: {}, body: text };
    const fm = {};
    m[1].split('\n').forEach((ln) => { const i = ln.indexOf(':'); if (i > 0 && !ln.trim().startsWith('#')) fm[ln.slice(0, i).trim()] = ln.slice(i + 1).trim().replace(/^"|"$/g, ''); });
    return { fm, body: m[2] };
  }
  function splitLang(body) {
    const parts = body.split(/^===\s*(en|ko)\s*$/m);
    const out = { en: '', ko: '' };
    if (parts.length === 1) { out.ko = body.trim(); return out; }
    for (let i = 1; i < parts.length; i += 2) out[parts[i]] = parts[i + 1].trim();
    return out;
  }
  const one = (v) => String(v == null ? '' : v).replace(/\s*\n\s*/g, ' ').trim();
  function front(fm, order) {
    const keys = order.filter((k) => k in fm && one(fm[k]) !== '');
    Object.keys(fm).forEach((k) => { if (!keys.includes(k) && one(fm[k]) !== '') keys.push(k); });
    return '---\n' + keys.map((k) => `${k}: ${one(fm[k])}`).join('\n') + '\n---\n';
  }
  function serializeArticle(a) {
    const fm = Object.assign({}, a.fm);
    if (a.draft) fm.draft = 'true'; else delete fm.draft;
    return front(fm, KEYS) + '=== en\n' + (a.en || '').trim() + '\n\n=== ko\n' + (a.ko || '').trim() + '\n';
  }
  function parseArticle(text) {
    const { fm, body } = parseFront(text);
    const t = splitLang(body);
    const draft = ['true', 'yes', '1'].includes(String(fm.draft || '').toLowerCase());
    delete fm.draft;
    return { fm, en: t.en, ko: t.ko, draft };
  }
  const ISSUE_KEYS = ['title_en', 'title_ko', 'theme_en', 'theme_ko', 'date', 'date_full_en', 'date_full_ko', 'color', 'cover_text', 'cover_image', 'lede_en', 'lede_ko', 'desc_en', 'desc_ko', 'draft'];
  function serializeIssue(i) { const fm = Object.assign({}, i.fm); if (i.draft) fm.draft = 'true'; else delete fm.draft; return front(fm, ISSUE_KEYS); }
  function parseIssue(text) { const { fm } = parseFront(text); const draft = ['true', 'yes', '1'].includes(String(fm.draft || '').toLowerCase()); delete fm.draft; return { fm, draft }; }

  function slugify(s) { return String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40); }

  // Turns a flat tree (path -> sha) into issues with article and file lists.
  function organize(tree) {
    const issues = {};
    Object.keys(tree).forEach((p) => {
      const m = p.match(/^content\/issues\/(\d+)\/(.+)$/);
      if (!m) return;
      const it = issues[m[1]] || (issues[m[1]] = { num: m[1], articles: [], files: [], issuePath: null });
      const f = m[2];
      if (f === 'issue.md') it.issuePath = p;
      else if (/^\d+-.+\.md$/.test(f)) { const mm = f.match(/^(\d+)-(.+)\.md$/); it.articles.push({ path: p, sha: tree[p], order: mm[1], slug: mm[2] }); }
      else if (!f.includes('/')) it.files.push({ name: f, path: p, sha: tree[p] });
    });
    Object.values(issues).forEach((i) => i.articles.sort((a, b) => a.order.localeCompare(b.order)));
    return Object.values(issues).sort((a, b) => b.num.localeCompare(a.num));
  }

  function Api(token, fetchImpl) {
    const f = fetchImpl || ((...a) => root.fetch(...a));
    async function gh(path, opt) {
      opt = opt || {};
      let r; for (let n = 0; ; n++) { try { r = await f('https://api.github.com' + path, {
        method: opt.method || 'GET', cache: 'no-store',
        headers: Object.assign({ Authorization: 'Bearer ' + token, Accept: 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28' }, opt.body ? { 'Content-Type': 'application/json' } : {}),
        body: opt.body ? JSON.stringify(opt.body) : undefined,
      }); break; } catch (e) { if (n >= 2) throw new Error('네트워크 연결이 불안정하다. 다시 시도한다'); await new Promise((z) => setTimeout(z, 800 * (n + 1))); } }
      if (!r.ok) { let m = ''; try { m = (await r.json()).message; } catch (e) {} const e = new Error(`GitHub ${r.status} ${m}`); e.status = r.status; throw e; }
      return r.status === 204 ? null : r.json();
    }
    const api = {
      async verify() {
        const u = await gh('/user');
        const r = await gh('/repos/' + REPO);
        if (!r.permissions || !r.permissions.push) throw new Error('이 토큰에는 글을 저장할 권한이 없다 (Contents 읽기/쓰기 필요)');
        let names = {}; try { const f = await gh(`/repos/${REPO}/contents/content/authors.json?ref=${BRANCH}`); names = JSON.parse(b64dec(f.content)); } catch (e) {}
        u.penName = names[u.login] || (u.login === OWNER ? '@yhk' : '@' + u.login);
        u.isOwner = u.login === OWNER;
        return u;
      },
      async head() { const ref = await gh(`/repos/${REPO}/git/ref/heads/${BRANCH}`); const c = await gh(`/repos/${REPO}/git/commits/${ref.object.sha}`); return { commit: ref.object.sha, tree: c.tree.sha }; },
      async tree() {
        const h = await api.head();
        const t = await gh(`/repos/${REPO}/git/trees/${h.tree}?recursive=1`);
        const m = {}; t.tree.forEach((e) => { if (e.type === 'blob' && e.path.startsWith(DIR + '/')) m[e.path] = e.sha; });
        return m;
      },
      async blob(sha) { const b = await gh(`/repos/${REPO}/git/blobs/${sha}`); return b64dec(b.content); },
      // 저장소가 비공개여도 보이도록 사진은 토큰으로 받아 이 화면에서만 쓰는 주소를 만든다.
      async image(sha, type) { const b = await gh(`/repos/${REPO}/git/blobs/${sha}`); const s = atob(b.content.replace(/\s/g, '')), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return URL.createObjectURL(new Blob([u], { type })); },
      // changes: [{path, text} | {path, b64} | {path, del:true}]
      async commit(message, changes) {
        for (let attempt = 0; attempt < 3; attempt++) {
          const h = await api.head();
          const entries = [];
          for (const c of changes) {
            if (c.del) { entries.push({ path: c.path, mode: '100644', type: 'blob', sha: null }); continue; }
            if (c.sha) { entries.push({ path: c.path, mode: '100644', type: 'blob', sha: c.sha }); continue; }
            const bl = await gh(`/repos/${REPO}/git/blobs`, { method: 'POST', body: { content: c.b64 != null ? c.b64 : b64enc(c.text), encoding: 'base64' } });
            entries.push({ path: c.path, mode: '100644', type: 'blob', sha: bl.sha });
          }
          const t = await gh(`/repos/${REPO}/git/trees`, { method: 'POST', body: { base_tree: h.tree, tree: entries } });
          const cm = await gh(`/repos/${REPO}/git/commits`, { method: 'POST', body: { message, tree: t.sha, parents: [h.commit] } });
          try { await gh(`/repos/${REPO}/git/refs/heads/${BRANCH}`, { method: 'PATCH', body: { sha: cm.sha } }); return cm.sha; }
          catch (e) { if (e.status !== 422 || attempt === 2) throw e; }
        }
      },
      async lastRun() { const r = await gh(`/repos/${REPO}/actions/runs?per_page=1&branch=${BRANCH}`); return r.workflow_runs[0] || null; },
    };
    return api;
  }

  root.WW = { REPO, DIR, Api, parseArticle, serializeArticle, parseIssue, serializeIssue, organize, slugify, b64enc, b64dec };
  if (typeof module !== 'undefined') module.exports = root.WW;
})(typeof window !== 'undefined' ? window : globalThis);
