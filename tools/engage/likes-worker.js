// .webwobble like counter: Cloudflare Worker + one KV namespace (free plan is enough).
// Deploy steps: docs/ENGAGE.md. Binding name: LIKES (KV namespace).
// API (JSON):
//   GET  /likes?ids=01/slug,02/slug   -> {"01/slug": 3, "02/slug": 0}
//   POST /like  {"id":"01/slug","on":true|false} -> {"n": 4}
// No names, no accounts and no IP addresses are stored: one number per article.
// The reader's own "liked" state lives in that browser (localStorage), so a click can only move the count by +1 or -1.
const ORIGINS = ['https://webwobble.kr', 'https://www.webwobble.kr'];
const ID = /^[0-9]{2}\/[a-z0-9][a-z0-9-]{0,100}$/;

function cors(req) {
  const o = req.headers.get('Origin') || '';
  return {
    'Access-Control-Allow-Origin': ORIGINS.includes(o) ? o : ORIGINS[0],
    'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type',
    'Access-Control-Max-Age': '86400',
    'Vary': 'Origin',
  };
}
const json = (req, body, status = 200, extra = {}) =>
  new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json', ...cors(req), ...extra } });

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors(req) });
    const o = req.headers.get('Origin');
    if (o && !ORIGINS.includes(o)) return json(req, { error: 'origin' }, 403);

    if (req.method === 'GET' && url.pathname === '/likes') {
      const ids = (url.searchParams.get('ids') || '').split(',').filter((x) => ID.test(x)).slice(0, 100);
      const out = {};
      await Promise.all(ids.map(async (id) => { out[id] = Math.max(0, parseInt((await env.LIKES.get('l:' + id)) || '0', 10) || 0); }));
      return json(req, out, 200, { 'Cache-Control': 'public, max-age=30' });
    }

    if (req.method === 'POST' && url.pathname === '/like') {
      let b;
      try { b = await req.json(); } catch { return json(req, { error: 'json' }, 400); }
      if (!b || !ID.test(b.id || '') || typeof b.on !== 'boolean') return json(req, { error: 'bad request' }, 400);
      const key = 'l:' + b.id;
      const n = Math.max(0, (parseInt((await env.LIKES.get(key)) || '0', 10) || 0) + (b.on ? 1 : -1));
      await env.LIKES.put(key, String(n));
      return json(req, { n });
    }
    return json(req, { error: 'not found' }, 404);
  },
};
