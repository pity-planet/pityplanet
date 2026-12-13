#!/usr/bin/env python3
"""Link graph page of the semantic layer (concepts/graph/), with its own CSS and JS (mag/graph.css, mag/graph.js).

The layout is computed here at build time (numpy, fixed seed), so the page opens on a still picture. Articles are pulled
towards one anchor per issue, entries settle between the articles they appear in. The browser draws the SVG from the
JSON in the page, and does selection, filters, zoom and the random walk. No animation except a slow camera move,
and none at all under prefers-reduced-motion.
"""
import json, math, re

W, H = 1400, 900


def ents_of(M):
    return [e for e in M.ents if any(l['kind'] != 'cited' for _, l in M.ent_arts[e])]


def radius(u): return 3.2 + 2.1 * math.sqrt(u)


def layout(M):
    """Articles sit in one island per issue (a sunflower spiral, grouped by category); entries move freely between them."""
    import numpy as np
    arts = M.arts; ents = ents_of(M)
    na, ne = len(arts), len(ents); N = na + ne
    eix = {e: i for i, e in enumerate(ents)}
    edges = []
    for ai, A in enumerate(arts):
        for eid, l in A['links'].items():
            if l['kind'] == 'cited': continue
            edges.append((ai, na + eix[eid], 1 if l['kind'] == 'about' else 0))
    nums = sorted({A['num'] for A in arts})
    anc = {}
    for k, n in enumerate(nums):
        ang = -5 * math.pi / 6 + 2 * math.pi * k / max(1, len(nums))
        anc[n] = (math.cos(ang) * 0.82, math.sin(ang) * 0.66)
    pos = np.zeros((N, 2))
    golden = math.pi * (3 - math.sqrt(5))
    for n in nums:
        mine = [ai for ai, A in enumerate(arts) if A['num'] == n]
        mine.sort(key=lambda ai: ((B_cat(arts[ai]) or 'zz'), arts[ai]['a'].get('order', '')))
        for j, ai in enumerate(mine):
            r = 0.105 * math.sqrt(j + 0.6); th = j * golden
            pos[ai] = [anc[n][0] + r * math.cos(th) * 1.25, anc[n][1] + r * math.sin(th)]
    rng = np.random.RandomState(7)
    for e, i in eix.items():
        js = [ai for ai, A in enumerate(arts) if e in A['links'] and A['links'][e]['kind'] != 'cited']
        pos[na + i] = pos[js].mean(0) + rng.randn(2) * .04
    rad = np.array([radius(M.use[e]) for e in ents])
    size = np.concatenate([np.full(na, 9.0), rad])
    ei = np.array([(a, b) for a, b, _ in edges]); ew = np.array([1.0 if w else 0.6 for *_, w in edges])
    k = 0.055
    t = 0.05
    free = np.arange(N) >= na
    for it in range(500):
        d = pos[:, None, :] - pos[None, :, :]
        dist = np.sqrt((d ** 2).sum(-1)) + 1e-3
        rep = (k * k / dist ** 2)[:, :, None] * d
        disp = rep.sum(1)
        dv = pos[ei[:, 0]] - pos[ei[:, 1]]
        dl = np.sqrt((dv ** 2).sum(-1)) + 1e-3
        f = (dl / k)[:, None] * dv * ew[:, None]
        np.add.at(disp, ei[:, 1], f)
        disp -= pos * 0.008
        ln = np.sqrt((disp ** 2).sum(-1))[:, None] + 1e-9
        step = disp / ln * np.minimum(ln, t)
        pos[free] += step[free]
        t = max(0.002, t * 0.992)
    mn, mx = pos.min(0), pos.max(0)
    sx, sy = (W - 220) / (mx[0] - mn[0]), (H - 170) / (mx[1] - mn[1])
    sx = min(sx, sy * 1.7)
    pos = (pos - (mn + mx) / 2) * np.array([sx, sy]) + np.array([W / 2, H / 2 + 14])
    for _ in range(200):
        d = pos[:, None, :] - pos[None, :, :]
        dist = np.sqrt((d ** 2).sum(-1)) + 1e-6
        need = size[:, None] + size[None, :] + 6
        ov = np.clip(need - dist, 0, None); np.fill_diagonal(ov, 0)
        if ov.max() < .5: break
        mv = ((ov / dist)[:, :, None] * d).sum(1) * 0.5
        mv[~free] *= 0.15
        pos += mv
    pos[:, 0] = pos[:, 0].clip(40, W - 40); pos[:, 1] = pos[:, 1].clip(64, H - 40)
    return pos, edges, ents, anc


B_cat = lambda A: None


def build(M, B, S, P):
    global B_cat
    B_cat = lambda A: (B.cat_of(A['fm']) or {}).get('slug')
    pos, edges, ents, anc = layout(M)
    na = len(M.arts)
    issues = {}
    for iss in M.issues:
        n = int(iss['num'])
        pts = [pos[i] for i, A in enumerate(M.arts) if A['num'] == iss['num']]
        if not pts: continue
        cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
        ox, oy = cx - W / 2, cy - H / 2; ol = math.hypot(ox, oy) or 1
        rr = max(math.hypot(p[0] - cx, p[1] - cy) for p in pts)
        cx, cy = cx + ox / ol * (rr + 50), cy + oy / ol * (rr + 50)
        cx = min(max(cx, 90), W - 90); cy = min(max(cy, 100), H - 40)
        _, m_ko, sub_ko = B.issue_parts(iss['fm'], 'ko'); _, m_en, sub_en = B.issue_parts(iss['fm'], 'en')
        issues[iss['num']] = {'n': n, 'ko': m_ko, 'en': m_en or m_ko, 'c': B.issue_ink(iss), 'x': round(cx, 1), 'y': round(cy, 1), 'u': f'issues/{iss["num"]}/',
                              'd': str(iss['fm'].get('date', ''))[:7].replace('-', '.')}
    nodes = []
    for ai, A in enumerate(M.arts):
        c = B.cat_of(A['fm']) or {}
        order = (re.match(r'\d+', A['a'].get('order', '')) or [''])[0] if re.match(r'\d+', A['a'].get('order', '') or '') else ''
        nodes.append({'t': 'a', 'x': round(float(pos[ai][0]), 1), 'y': round(float(pos[ai][1]), 1), 'l': B.art_title(A['a'], 'ko'), 'le': B.art_title(A['a'], 'en') or B.art_title(A['a'], 'ko'),
                      'u': f'issues/{A["num"]}/{A["slug"]}/', 'is': A['num'], 'o': order, 'cat': c.get('slug', ''), 'catk': c.get('ko', ''), 'cate': c.get('en', '')})
    for i, eid in enumerate(ents):
        e = M.ents[eid]
        nm = [x for x in (e.get('ko'), e.get('en'), e.get('ja'), e.get('fr')) if x]
        seen = []
        for x in nm:
            if x not in seen: seen.append(x)
        nodes.append({'t': 'e', 'x': round(float(pos[na + i][0]), 1), 'y': round(float(pos[na + i][1]), 1), 'l': e['ko'], 'le': e.get('en') or e['ko'], 'u': f'concepts/{eid}/',
                      'id': eid, 'k': e['type'], 'n': M.use[eid], 'r': round(radius(M.use[eid]), 1), 'nm': seen, 'q': bool(e.get('qid'))})
    types = [t for t in S.TYPE_ORDER if any(M.ents[e]['type'] == t for e in ents)]
    data = {'w': W, 'h': H, 'nodes': nodes, 'edges': [[a, b, w] for a, b, w in edges], 'issues': [issues[k] for k in sorted(issues)],
            'types': [{'k': t, 'en': S.TYPE_EN[t], 'ko': S.TYPE_KO[t]} for t in types]}
    js = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    bi, esc, hd = B.bi, B.esc, B.hd
    n1 = sum(1 for e in ents if M.use[e] == 1)
    iss_btn = ''.join(f'<button type="button" class="gf on" data-is="{esc(k)}" style="--c:{esc(v["c"])}" aria-pressed="true"><b>{v["n"]:02d}</b>{bi(esc(v["en"]), esc(v["ko"]))}</button>' for k, v in sorted(issues.items()))
    glyph = {'Concept': '<circle r="5" class="h"/>', 'Person': '<circle r="5"/>', 'Band': '<circle r="5"/><circle r="2" class="k"/>', 'Work': '<path d="M0 -6 L6 5 L-6 5Z" class="h"/>',
             'Organization': '<rect x="-5" y="-5" width="10" height="10" class="h"/>', 'Law': '<rect x="-5" y="-5" width="10" height="10"/>',
             'Place': '<path d="M0 -6.5 L6.5 0 L0 6.5 L-6.5 0Z" class="h"/>', 'Event': '<path d="M0 -6.5 L6.5 0 L0 6.5 L-6.5 0Z"/>'}
    typ_btn = ''.join(f'<button type="button" class="gt on" data-k="{t}" aria-pressed="true"><svg viewBox="-8 -8 16 16" aria-hidden="true">{glyph[t]}</svg>{bi(S.TYPE_EN[t], S.TYPE_KO[t])}</button>' for t in types)
    edges_n = len(edges)
    tags = ' <i>/</i> '.join(['연결 그래프', 'link graph', 'リンクグラフ', 'graphe des liens', '무작위 걷기', 'random walk', 'ランダムウォーク', 'marche aléatoire'])
    body = f'''<section class="pagehd sxh gph"><div class="in"><div class="kick"><a href="{P}concepts/">{bi('Concept index', '개념 색인')}</a> <i>/</i> <a href="{P}data/">{bi('Data', '데이터')}</a></div>
<h1 class="hdf">{hd('Link graph', '연결 그래프')}</h1>
<p class="tags gtg" lang="und">{tags}</p>
<p class="lede">{bi('Every article of .webwobble and the concepts, people, works and places it shares with the others. Squares are articles in the colour of their issue; a line joins an article to an entry that is its subject (solid) or that it mentions (dotted). Select a mark to read its links, or start a random walk and follow them one step at a time.', '.webwobble의 모든 글과, 글끼리 함께 쓰는 개념·인물·작품·장소를 한 장에 그렸다. 사각형은 글이고 호의 색을 따른다. 선은 글과 항목을 잇는데, 그 항목이 글의 주제이면 실선, 글에서 언급되면 점선이다. 표시를 누르면 이어진 글과 항목이 옆에 나오고, 무작위 걷기를 시작하면 연결을 한 걸음씩 따라간다.')}</p>
<dl class="gnum"><div><dt>{bi('Articles', '글')}</dt><dd>{na:03d}</dd></div><div><dt>{bi('Entries', '항목')}</dt><dd>{len(ents):03d}</dd></div><div><dt>{bi('Links', '연결')}</dt><dd>{edges_n:03d}</dd></div><div><dt>{bi('Issues', '호')}</dt><dd>{len(issues):03d}</dd></div></dl>
</div></section>
<section class="sec gsec"><div class="in">
<div class="gbar"><div class="gbar-r"><span class="gl">{bi('Issue', '호')}</span>{iss_btn}</div>
<div class="gbar-r"><span class="gl">{bi('Kind', '종류')}</span><button type="button" class="ga on" data-k="a" aria-pressed="true"><svg viewBox="-8 -8 16 16" aria-hidden="true"><rect x="-5.5" y="-5.5" width="11" height="11" class="ac"/></svg>{bi('Article', '글')}</button>{typ_btn}</div>
<div class="gbar-r"><label class="gs"><span class="gl">{bi('Find', '찾기')}</span><input id="gq" type="search" autocomplete="off" aria-label="Find / 찾기" list="gql"></label><datalist id="gql"></datalist>
<label class="gck"><input id="g1" type="checkbox"> {bi(f'Also the {n1} entries that appear in one article', f'글 한 편에만 나오는 항목 {n1}개도')}</label>
<button type="button" id="gwalk" class="gw-b">{bi('Random walk', '무작위 걷기')} <span aria-hidden="true">→</span></button></div></div>
<div class="gwrap"><div class="gcv" id="gcv"><svg id="gsvg" viewBox="0 0 {W} {H}" role="group" aria-label="{esc('Link graph of articles and entries / 글과 항목의 연결 그래프')}"><defs><pattern id="gdot" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M14 11.5v5M11.5 14h5" class="gx"/></pattern></defs><rect class="gbg" x="-{W}" y="-{H}" width="{3 * W}" height="{3 * H}" fill="url(#gdot)"/><g id="gi"></g><g id="ge"></g><g id="gwk"></g><g id="gn"></g><g id="gt"></g></svg>
<div class="hud tl" aria-hidden="true">LINK.GRAPH <span id="hn"></span></div><div class="hud tr" aria-hidden="true"><span id="hz">×1.0</span></div><div class="hud bl" aria-hidden="true" id="hc">x 0000 y 0000</div>
<button type="button" id="gnx" class="gnx" hidden>{bi("Next link", "다음 연결")} <span aria-hidden="true">→</span></button><div class="gzm"><button type="button" id="gzi" aria-label="zoom in / 키우기">+</button><button type="button" id="gzo" aria-label="zoom out / 줄이기">−</button><button type="button" id="gz0" aria-label="reset / 처음으로">⌂</button></div>
<noscript><p class="gns">{bi('The graph needs JavaScript. The concept index lists the same links.', '그래프는 자바스크립트가 필요하다. 개념 색인에 같은 연결이 있다.')} <a href="{P}concepts/">{bi('Concept index', '개념 색인')}</a></p></noscript></div>
<aside class="gpn" id="gpn" aria-live="polite"><div id="gwl" hidden></div><div id="gin"><p class="ghint">{bi('Select a mark in the graph, or start a random walk.', '그래프의 표시를 누르거나 무작위 걷기를 시작해 보라.')}</p>
<pre class="gasc" aria-hidden="true">  [■]──(○)──[■]
    \\    |    /
     (●)─┼─(△)
          |
         [■]</pre>
<ul class="gkey"><li><b class="ks"></b>{bi('article, colour of its issue', '글, 호의 색')}</li><li><b class="kl"></b>{bi('subject of the article', '글의 주제')}</li><li><b class="kd"></b>{bi('mentioned in the article', '글에서 언급')}</li><li><b class="kz"></b>{bi('size: number of articles', '크기는 나오는 글의 수')}</li></ul></div>
</aside></div>
</div></section>
<script id="gdata" type="application/json">{js}</script><script src="{P}mag/graph.js" defer></script>'''
    return body


CSS = r'''
.gph .kick i,.gph .tags i{font-style:normal;color:var(--a)}
.gph .tags{max-width:980px;margin:6px 0 18px}
.gph .lede{max-width:46em}
.gnum{display:flex;flex-wrap:wrap;gap:0;margin:26px 0 0;border-top:1px solid var(--k)}
.gnum div{padding:10px 34px 0 0;min-width:120px}.gnum dt{font-family:'MagPx','MagKR',sans-serif;font-size:11px;color:var(--m);letter-spacing:.04em}
.gnum dd{margin:2px 0 0;font-family:'MagPx','MagKR',monospace;font-size:34px;line-height:1;letter-spacing:.02em;-webkit-font-smoothing:none}
.gsec .in{max-width:1600px}
.gbar{display:flex;flex-direction:column;gap:10px;margin:0 0 14px;border-top:1px solid var(--k);padding-top:12px}
.gbar-r{display:flex;flex-wrap:wrap;gap:6px 6px;align-items:center}
.gl{font-family:'MagPx','MagKR',sans-serif;font-size:11px;color:var(--m);min-width:46px;letter-spacing:.04em}
.gbar button{font-family:'MagPx','MagKR',sans-serif;font-size:12px;line-height:1;display:inline-flex;align-items:center;gap:7px;background:transparent;color:var(--m);border:1px solid var(--l);border-radius:0;padding:6px 10px 6px 8px;cursor:pointer;-webkit-font-smoothing:none}
.gbar button svg{width:13px;height:13px;fill:var(--m);stroke:var(--m);stroke-width:1.4}.gbar button svg .h{fill:none}.gbar button svg .k{fill:var(--p);stroke:none}
.gbar button.on{color:var(--k);border-color:var(--k)}.gbar button.on svg{fill:var(--k);stroke:var(--k)}
.gf b{font-weight:400;display:inline-block;background:var(--c);color:#fff;padding:2px 4px;margin:-2px 0}.gf:not(.on) b{background:transparent;color:var(--c);box-shadow:inset 0 0 0 1px var(--c)}
.ga svg .ac{fill:var(--a);stroke:none}.ga:not(.on) svg .ac{fill:none;stroke:var(--m)}
.gs{display:flex;gap:10px;align-items:center;margin-right:14px}.gs input{font:inherit;font-size:15px;border:0;border-bottom:1px solid var(--k);background:transparent;padding:5px 2px;width:min(56vw,240px);border-radius:0;outline:none}.gs input:focus{border-bottom-color:var(--a)}
.gck{font-size:13px;display:flex;gap:7px;align-items:center;cursor:pointer;margin-right:auto}
.gbar .gw-b{background:var(--k);color:var(--p);border-color:var(--k);padding:9px 16px;font-size:13px}.gbar .gw-b:hover,.gbar .gw-b.on{background:var(--a);border-color:var(--a);color:#fff}
.gwrap{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:0;align-items:stretch;border:1px solid var(--k)}
.gcv{position:relative;background:#0b0b0b;min-height:420px;overflow:hidden}
#gsvg{display:block;width:100%;height:auto;aspect-ratio:1400/900;touch-action:none;cursor:grab;user-select:none;-webkit-user-select:none}#gsvg.drag{cursor:grabbing}
#gsvg .gx{stroke:#2b2b28;stroke-width:1}
#gsvg #ge line{stroke:#f7f6f3;stroke-opacity:.17;stroke-width:.8}#gsvg #ge line.m{stroke-dasharray:1.5 3;stroke-opacity:.2}
#gsvg .gnd{cursor:pointer;outline:none;transition:opacity .35s}
#gsvg .gnd .s{fill:#f7f6f3;stroke:#f7f6f3;stroke-width:1.2}#gsvg .gnd .s.h{fill:#0b0b0b}#gsvg .gnd .k{fill:#0b0b0b}
#gsvg .gnd.a .s{stroke:#0b0b0b;stroke-width:1.5}
#gsvg #gt text{font-family:'MagPx','MagKR',sans-serif;font-size:var(--fs,11px);fill:#f7f6f3;paint-order:stroke;stroke:#0b0b0b;stroke-width:3px;stroke-linejoin:round;pointer-events:none;-webkit-font-smoothing:none;transition:opacity .35s}
#gsvg #gt text.a{fill:#d9d7d0}#gsvg #gt text.off{display:none}
#gsvg #gi text{font-family:'MagPx','MagKR',sans-serif;pointer-events:none;-webkit-font-smoothing:none}#gsvg #gi .big{font-size:96px;font-weight:700;opacity:.16}#gsvg #gi .nm{font-size:13px;opacity:.85}
#gsvg.sel .gnd{opacity:.13}#gsvg.sel #ge line{stroke-opacity:.05}#gsvg.sel #gt text{opacity:.12}
#gsvg.sel .gnd.on,#gsvg.sel .gnd.nb{opacity:1}#gsvg.sel #gt text.on,#gsvg.sel #gt text.nb{opacity:1;display:block}
#gsvg.sel #ge line.on{stroke:var(--hl,#f7f6f3);stroke-opacity:.95;stroke-width:1.5}
#gsvg .gnd.on .s{stroke:var(--a);stroke-width:3}#gsvg .gnd.hit .s{stroke:var(--a);stroke-width:3}
#gsvg .gnd:focus-visible .s{stroke:var(--a);stroke-width:3}
#gsvg #gwk path{fill:none;stroke:var(--a);stroke-width:2.4;stroke-linejoin:round}#gsvg #gwk rect{fill:var(--a)}#gsvg #gwk text{font-family:'MagPx',sans-serif;font-size:var(--fs,11px);fill:#fff;text-anchor:middle;dominant-baseline:central;pointer-events:none}
#gsvg #gwk .now{fill:none;stroke:var(--a);stroke-width:1.5}
#gsvg .x{display:none}
.hud{position:absolute;font-family:'MagPx','MagKR',monospace;font-size:11px;color:#8d8b84;letter-spacing:.06em;pointer-events:none;-webkit-font-smoothing:none}
.hud.tl{left:12px;top:10px}.hud.tr{right:12px;top:10px}.hud.bl{left:12px;bottom:10px}
.gzm{position:absolute;right:10px;bottom:10px;display:flex;flex-direction:column;gap:4px}
.gzm button{width:34px;height:34px;font-family:'MagPx',sans-serif;font-size:16px;background:#0b0b0b;color:#f7f6f3;border:1px solid #5f5e59;cursor:pointer;padding:0}.gzm button:hover{border-color:var(--a);color:var(--a)}
.gnx{position:absolute;left:12px;bottom:34px;font-family:'MagPx','MagKR',sans-serif;font-size:13px;background:var(--a);color:#fff;border:0;padding:10px 14px;cursor:pointer;-webkit-font-smoothing:none}.gnx:hover{background:#fff;color:var(--a)}
.gns{color:#f7f6f3;padding:24px;font-size:15px}.gns a{color:var(--a)}
.gpn{border-left:1px solid var(--k);padding:16px 18px 18px;font-size:14px;line-height:1.6;background:var(--p);display:flex;flex-direction:column;gap:16px;max-height:calc(min(100vw - 48px,1600px) * 0.643 - 340px * .643);min-height:0;overflow:auto}
.ghint{color:var(--m);margin:0}
.gasc{font-family:'MagPxM','MagPx',monospace;font-size:13px;line-height:1.25;color:var(--k);margin:14px 0;-webkit-font-smoothing:none}
.gkey{list-style:none;margin:0;padding:0;font-size:13px;color:var(--m)}.gkey li{display:flex;gap:10px;align-items:center;padding:3px 0}.gkey b{display:inline-block;width:22px;flex:none}
.gkey .ks{height:11px;width:11px;background:var(--a);margin:0 11px 0 0}.gkey .kl{height:0;border-top:1.5px solid var(--k)}.gkey .kd{height:0;border-top:1.5px dotted var(--k)}.gkey .kz{height:12px;background:radial-gradient(circle at 4px 6px,var(--k) 3px,transparent 3.5px),radial-gradient(circle at 15px 6px,var(--k) 6px,transparent 6.5px)}
.gp-k{font-family:'MagPx','MagKR',sans-serif;font-size:11px;color:var(--m);display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;letter-spacing:.03em}
.gp-k .ib{color:#fff;background:var(--c);padding:1px 5px}.gp-k .cl{color:var(--k)}.gp-k .cl i{font-style:normal;color:var(--a)}
.gp-h{font-size:24px;line-height:1.2;letter-spacing:-.03em;margin:6px 0 4px;word-break:keep-all;overflow-wrap:anywhere}
.gp-nm{font-size:13px;color:var(--m);margin:0}.gp-nm i{font-style:normal;color:var(--a);margin:0 5px}
.gp-go{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 0}
.gp-go a,.gp-go button{font-family:'MagPx','MagKR',sans-serif;font-size:12px;line-height:1;text-decoration:none;border:1px solid var(--k);padding:7px 10px;background:transparent;color:var(--k);cursor:pointer}.gp-go a:hover,.gp-go button:hover{background:var(--k);color:var(--p)}
.gp-s{font-family:'MagPx','MagKR',sans-serif;font-size:11px;letter-spacing:.04em;margin:0 0 6px;padding-top:10px;border-top:1px solid var(--k);display:flex;justify-content:space-between}
.gp-l{list-style:none;margin:0;padding:0}.gp-l li{border-bottom:1px solid var(--l);padding:6px 0;display:flex;gap:10px;align-items:baseline}
.gp-l button{all:unset;cursor:pointer;flex:1;font-size:14px;line-height:1.45}.gp-l button:hover,.gp-l button:focus-visible{color:var(--a)}
.gp-l .n{font-family:'MagPx',sans-serif;font-size:10px;color:#fff;background:var(--c,#0b0b0b);padding:1px 4px;flex:none}.gp-l .kd{font-family:'MagPx','MagKR',sans-serif;font-size:10px;color:var(--m);flex:none;white-space:nowrap}
.gp-c{display:flex;flex-wrap:wrap;gap:5px}.gp-c button{font-size:13px;border:1px solid var(--l);background:transparent;padding:3px 9px;cursor:pointer;color:var(--k);border-radius:999px}.gp-c button:hover{border-color:var(--k)}
#gwl{border-bottom:2px solid var(--a);padding-bottom:12px}
.gw-h{font-family:'MagPx','MagKR',sans-serif;font-size:12px;display:flex;justify-content:space-between;align-items:baseline;margin:0 0 6px}.gw-h b{color:var(--a);font-weight:400}
.gw-c{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 8px}
.gw-c button{font-family:'MagPx','MagKR',sans-serif;font-size:12px;line-height:1;border:1px solid var(--k);background:transparent;padding:7px 10px;cursor:pointer;color:var(--k)}.gw-c button.p{background:var(--a);border-color:var(--a);color:#fff}.gw-c button:hover{background:var(--k);color:var(--p);border-color:var(--k)}
.gw-o{margin:0;padding:0;list-style:none;counter-reset:w}.gw-o li{display:flex;gap:9px;align-items:baseline;padding:4px 0;border-bottom:1px solid var(--l);font-size:13px;line-height:1.4}
.gw-o li b{font-family:'MagPx',sans-serif;font-weight:400;font-size:10px;color:#fff;background:var(--a);min-width:18px;text-align:center;padding:1px 3px;flex:none}.gw-o li.a span{font-style:italic}.gw-o li:last-child{font-weight:700}
.gw-o button{all:unset;cursor:pointer}.gw-o button:hover{color:var(--a)}
@media(max-width:1080px){.gwrap{grid-template-columns:1fr}.gpn{border-left:0;border-top:1px solid var(--k);max-height:none}.gasc{display:none}}
@media(max-width:700px){#gsvg{aspect-ratio:auto;height:68vh}.gnum dd{font-size:26px}.gnum div{min-width:0;padding-right:22px}.gbar button{padding:6px 8px}.gl{min-width:100%}.gck{margin-right:0}.gs{width:100%;margin-right:0}.gs .gl{min-width:0}.gs input{flex:1;width:auto;min-width:0}.gnx{bottom:12px}.hud.bl{display:none}.gp-h{font-size:21px}}
@media(prefers-reduced-motion:reduce){#gsvg .gnd,#gsvg #gt text{transition:none}}
@media print{.gsec{display:none}}
'''

JS = r'''(function(){
var $=function(s,r){return(r||document).querySelector(s)},$$=function(s,r){return[].slice.call((r||document).querySelectorAll(s))};
var gd=$('#gdata'),svg=$('#gsvg');if(!gd||!svg)return;
var D=JSON.parse(gd.textContent),N=D.nodes,E=D.edges,W=D.w,H=D.h,NS='http://www.w3.org/2000/svg';
var root=location.href.replace(/concepts\/graph\/.*$/,''),RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var L=function(){return document.documentElement.lang==='ko'?'ko':'en'},T=function(en,ko){return L()==='ko'?ko:en};
var ISS={};D.issues.forEach(function(s){ISS[('0'+s.n).slice(-2)]=s});
function nm(i){var n=N[i];return L()==='ko'?n.l:n.le}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function el(t,a,p){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e}
/* adjacency */
var adj=N.map(function(){return[]});E.forEach(function(e,i){adj[e[0]].push([e[1],i]);adj[e[1]].push([e[0],i])});
N.forEach(function(n,i){if(n.t==='e'){var s={};adj[i].forEach(function(p){s[N[p[0]].is]=1});n.iss=Object.keys(s)}});
/* draw */
var gi=$('#gi'),ge=$('#ge'),gn=$('#gn'),gt=$('#gt'),gwk=$('#gwk'),lines=[],marks=[],labels=[];
D.issues.forEach(function(s){var k=('0'+s.n).slice(-2),g=el('a',{href:root+s.u},gi);el('text',{x:s.x,y:s.y,'text-anchor':'middle',class:'big',fill:s.c},g).textContent=k;var t=el('text',{x:s.x,y:s.y+18,'text-anchor':'middle',class:'nm',fill:s.c},g);t.dataset.ko=s.ko;t.dataset.en=s.en});
E.forEach(function(e){var a=N[e[0]],b=N[e[1]];lines.push(el('line',{x1:a.x,y1:a.y,x2:b.x,y2:b.y,class:e[2]?'':'m'},ge))});
var shape={Concept:'c h',Person:'c',Band:'c b',Work:'tri h',Organization:'sq h',Law:'sq',Place:'dia h',Event:'dia'};
N.forEach(function(n,i){var g=el('g',{class:'gnd '+(n.t==='a'?'a':'e t-'+n.k),transform:'translate('+n.x+' '+n.y+')',tabindex:'0',role:'button'},gn);g.dataset.i=i;
 if(n.t==='a'){var c=(ISS[n.is]||{}).c||'#FF3D00';el('rect',{x:-7,y:-7,width:14,height:14,class:'s',fill:c,style:'fill:'+c},g)}
 else{var r=n.r,s=shape[n.k]||'c h',cl='s'+(s.indexOf(' h')>0?' h':'');
  if(s[0]==='c'){el('circle',{r:r,class:cl},g);if(n.k==='Band')el('circle',{r:Math.max(1.5,r*.38),class:'k'},g)}
  else if(s.indexOf('sq')===0)el('rect',{x:-r*.9,y:-r*.9,width:r*1.8,height:r*1.8,class:cl},g);
  else if(s.indexOf('tri')===0)el('path',{d:'M0 '+(-r*1.15)+' L'+(r*1.1)+' '+(r*.8)+' L'+(-r*1.1)+' '+(r*.8)+'Z',class:cl},g);
  else el('path',{d:'M0 '+(-r*1.25)+' L'+(r*1.25)+' 0 L0 '+(r*1.25)+' L'+(-r*1.25)+' 0Z',class:cl},g)}
 marks.push(g);
 var t=el('text',{x:n.x,y:n.t==='a'?n.y-11:n.y-(n.r||6)-5,'text-anchor':'middle',class:n.t==='a'?'a':''},gt);labels.push(t)});
function setText(){N.forEach(function(n,i){labels[i].textContent=n.t==='a'?(n.is+'·'+(n.o||'')+' '+trim(nm(i),14)):nm(i)});$$('#gi .nm',svg).forEach(function(t){t.textContent=t.dataset[L()]});placeLabels()}
function trim(s,k){return s.length>k?s.slice(0,k-1)+'…':s}
/* filters */
var F={is:{},ty:{a:1},one:false};D.issues.forEach(function(s){F.is[('0'+s.n).slice(-2)]=1});D.types.forEach(function(t){F.ty[t.k]=1});
var vis=N.map(function(){return true});
function applyF(){N.forEach(function(n,i){if(n.t==='a')vis[i]=!!F.is[n.is]&&!!F.ty.a;else vis[i]=!!F.ty[n.k]&&(F.one||n.n>1)&&n.iss.some(function(k){return F.is[k]})});
 // an entry stays only if a visible article links it (or articles are hidden by kind but its issue is on)
 N.forEach(function(n,i){if(n.t==='e'&&vis[i]&&F.ty.a)vis[i]=adj[i].some(function(p){return vis[p[0]]})});
 marks.forEach(function(m,i){m.style.display=vis[i]?'':'none'});E.forEach(function(e,j){lines[j].style.display=vis[e[0]]&&vis[e[1]]?'':'none'});
 $('#hn').textContent=('00'+vis.filter(Boolean).length).slice(-3)+'/'+('00'+N.length).slice(-3);placeLabels();if(cur!=null&&!vis[cur])clearSel()}
$$('.gf').forEach(function(b){b.addEventListener('click',function(){var k=b.dataset.is,on=!F.is[k];if(!on&&Object.keys(F.is).filter(function(x){return F.is[x]}).length===1){D.issues.forEach(function(s){F.is[('0'+s.n).slice(-2)]=1})}else F.is[k]=on?1:0;
 $$('.gf').forEach(function(x){var o=!!F.is[x.dataset.is];x.classList.toggle('on',o);x.setAttribute('aria-pressed',o)});applyF()})});
$$('.gt,.ga').forEach(function(b){b.addEventListener('click',function(){var k=b.dataset.k;F.ty[k]=F.ty[k]?0:1;b.classList.toggle('on',!!F.ty[k]);b.setAttribute('aria-pressed',!!F.ty[k]);applyF()})});
$('#g1').addEventListener('change',function(){F.one=this.checked;applyF()});
/* camera */
var cv=$('#gcv'),vb={x:0,y:0,w:W,h:H},home={x:0,y:0,w:W,h:H};
function aspect(){var r=svg.getBoundingClientRect();return r.height/r.width||H/W}
function fit(){var a=aspect();if(a>H/W){var w=Math.max(W*.42,H/a);home={w:w,h:w*a,x:(W-w)/2,y:(H-w*a)/2}}else home={x:0,y:0,w:W,h:W*a};vb=Object.assign({},home);setvb()}
function setvb(){svg.setAttribute('viewBox',vb.x.toFixed(1)+' '+vb.y.toFixed(1)+' '+vb.w.toFixed(1)+' '+vb.h.toFixed(1));var r=svg.getBoundingClientRect(),u=vb.w/(r.width||W);svg.style.setProperty('--fs',(11*u).toFixed(2)+'px');$('#hz').textContent='×'+(W/vb.w).toFixed(1);sched()}
var pt=null;function sched(){if(pt)return;pt=setTimeout(function(){pt=null;placeLabels()},90)}
function clamp(){var a=aspect();vb.h=vb.w*a;vb.x=Math.max(-W*.25,Math.min(W*1.25-vb.w,vb.x));vb.y=Math.max(-H*.3,Math.min(H*1.3-vb.h,vb.y))}
function zoom(f,cx,cy){var nw=Math.max(W/10,Math.min(W*1.1,vb.w*f));cx=cx==null?vb.x+vb.w/2:cx;cy=cy==null?vb.y+vb.h/2:cy;var k=nw/vb.w;vb.x=cx-(cx-vb.x)*k;vb.y=cy-(cy-vb.y)*k;vb.w=nw;clamp();setvb()}
var anim=null;function fly(x,y,w){if(anim)cancelAnimationFrame(anim);var a=aspect(),s=Object.assign({},vb),t={w:w||Math.min(vb.w,W*.55)};t.h=t.w*a;t.x=x-t.w/2;t.y=y-t.h/2;
 if(RM){vb=t;clamp();setvb();return}var t0=performance.now(),d=900;(function step(now){var p=Math.min(1,(now-t0)/d),e=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;vb={x:s.x+(t.x-s.x)*e,y:s.y+(t.y-s.y)*e,w:s.w+(t.w-s.w)*e,h:s.h+(t.h-s.h)*e};setvb();if(p<1)anim=requestAnimationFrame(step);else{anim=null;clamp();setvb()}})(t0)}
$('#gzi').onclick=function(){zoom(.7)};$('#gzo').onclick=function(){zoom(1/.7)};$('#gz0').onclick=function(){vb=Object.assign({},home);setvb()};
svg.addEventListener('wheel',function(ev){ev.preventDefault();var r=svg.getBoundingClientRect();zoom(ev.deltaY>0?1.12:.89,vb.x+(ev.clientX-r.left)/r.width*vb.w,vb.y+(ev.clientY-r.top)/r.height*vb.h)},{passive:false});
var ptrs={},drag=null,moved=false,pinch=null;
svg.addEventListener('pointerdown',function(ev){ptrs[ev.pointerId]={x:ev.clientX,y:ev.clientY};var ks=Object.keys(ptrs);
 if(ks.length===1){drag={x:ev.clientX,y:ev.clientY,vx:vb.x,vy:vb.y};moved=false}
 else if(ks.length===2){var a=ptrs[ks[0]],b=ptrs[ks[1]];pinch={d:Math.hypot(a.x-b.x,a.y-b.y),w:vb.w};drag=null}});
window.addEventListener('pointermove',function(ev){if(!ptrs[ev.pointerId])return;ptrs[ev.pointerId]={x:ev.clientX,y:ev.clientY};var r=svg.getBoundingClientRect(),ks=Object.keys(ptrs);
 if(pinch&&ks.length===2){var a=ptrs[ks[0]],b=ptrs[ks[1]],d=Math.hypot(a.x-b.x,a.y-b.y);var cx=vb.x+((a.x+b.x)/2-r.left)/r.width*vb.w,cy=vb.y+((a.y+b.y)/2-r.top)/r.height*vb.h;zoom(pinch.w*pinch.d/d/vb.w,cx,cy);moved=true;return}
 if(drag){var dx=ev.clientX-drag.x,dy=ev.clientY-drag.y;if(Math.abs(dx)+Math.abs(dy)>5){moved=true;svg.classList.add('drag')}if(moved){vb.x=drag.vx-dx/r.width*vb.w;vb.y=drag.vy-dy/r.height*vb.h;clamp();setvb()}}});
function up(ev){delete ptrs[ev.pointerId];if(Object.keys(ptrs).length<2)pinch=null;if(!Object.keys(ptrs).length){drag=null;svg.classList.remove('drag');setTimeout(function(){moved=false},0)}}
window.addEventListener('pointerup',up);window.addEventListener('pointercancel',up);
svg.addEventListener('pointermove',function(ev){var r=svg.getBoundingClientRect(),x=vb.x+(ev.clientX-r.left)/r.width*vb.w,y=vb.y+(ev.clientY-r.top)/r.height*vb.h;$('#hc').textContent='x '+('000'+Math.max(0,Math.round(x))).slice(-4)+' y '+('000'+Math.max(0,Math.round(y))).slice(-4)+(hov!=null?'  '+nm(hov):'')});
/* labels: greedy, most-used first, at the current zoom */
var prio=N.map(function(n,i){return i}).sort(function(a,b){var A=N[a],B=N[b];return (B.t==='a'?0:B.n)-(A.t==='a'?0:A.n)||(A.t==='a')-(B.t==='a')});
function placeLabels(){var r=svg.getBoundingClientRect(),u=vb.w/(r.width||W),fs=11*u,boxes=[],z=W/vb.w;
 prio.forEach(function(i){var t=labels[i],n=N[i];if(!vis[i]||n.x<vb.x-40||n.x>vb.x+vb.w+40||n.y<vb.y-20||n.y>vb.y+vb.h+20){t.classList.add('off');return}
  var need=n.t==='a'?(z>=1.7):(n.n>=3||z>=1.9&&n.n>=2||z>=3.2);if(!need){t.classList.add('off');return}
  var s=t.textContent,w=0;for(var k=0;k<s.length;k++)w+=s.charCodeAt(k)>0x2e80?fs*1.0:fs*.6;var y=+t.getAttribute('y'),b=[n.x-w/2-2*u,y-fs,n.x+w/2+2*u,y+2*u];
  for(var j=0;j<boxes.length;j++){var o=boxes[j];if(b[0]<o[2]&&b[2]>o[0]&&b[1]<o[3]&&b[3]>o[1]){t.classList.add('off');return}}boxes.push(b);t.classList.remove('off')})}
/* selection and panel */
var cur=null,hov=null,pn=$('#gin'),gq=$('#gq');
function clearSel(){cur=null;svg.classList.remove('sel');marks.forEach(function(m){m.classList.remove('on','nb')});labels.forEach(function(t){t.classList.remove('on','nb')});lines.forEach(function(l){l.classList.remove('on')})}
function mark(i){clearSel();svg.classList.add('sel');marks[i].classList.add('on');labels[i].classList.add('on');var n=N[i];svg.style.setProperty('--hl',n.t==='a'?((ISS[n.is]||{}).c||'#FF3D00'):'#f7f6f3');
 adj[i].forEach(function(p){if(!vis[p[0]])return;marks[p[0]].classList.add('nb');labels[p[0]].classList.add('nb');lines[p[1]].classList.add('on')})}
function kindOf(i,j){var e=E.filter(function(e){return(e[0]===i&&e[1]===j)||(e[0]===j&&e[1]===i)})[0];return e&&e[2]?T('subject','주제'):T('mentioned','언급')}
function co(i){var c={};adj[i].forEach(function(p){adj[p[0]].forEach(function(q){if(q[0]!==i&&N[q[0]].t==='e')c[q[0]]=(c[q[0]]||0)+1})});return Object.keys(c).map(Number).sort(function(a,b){return c[b]-c[a]||N[b].n-N[a].n}).slice(0,10)}
function panel(i){var n=N[i],h='';
 if(n.t==='a'){var s=ISS[n.is]||{};h+='<div class="gp-k"><span class="ib" style="--c:'+s.c+'">'+T('No.'+(+n.is),(+n.is)+'호')+'</span>'+(n.cat?'<span class="cl"><i>.</i>'+esc(n.cat)+'</span><span>'+esc(T(n.cate,n.catk))+'</span>':'')+'</div>';
  h+='<h3 class="gp-h hdf">'+esc(nm(i))+'</h3><div class="gp-go"><a href="'+root+n.u+'">'+T('Read the article →','글 읽기 →')+'</a><button type="button" data-walk="'+i+'">'+T('Walk from here','여기서 걷기')+'</button></div>';
  var es=adj[i].filter(function(p){return vis[p[0]]}).sort(function(a,b){return E[b[1]][2]-E[a[1]][2]||N[b[0]].n-N[a[0]].n});
  h+='<div><p class="gp-s"><span>'+T('Entries in this article','이 글의 항목')+'</span><span>'+es.length+'</span></p><div class="gp-c">'+es.map(function(p){return '<button type="button" data-go="'+p[0]+'"'+(E[p[1]][2]?' style="border-color:var(--k)"':'')+'>'+esc(nm(p[0]))+'</button>'}).join('')+'</div></div>'}
 else{h+='<div class="gp-k"><span>'+esc(T((D.types.filter(function(t){return t.k===n.k})[0]||{}).en,(D.types.filter(function(t){return t.k===n.k})[0]||{}).ko))+'</span><span>'+T(n.n+(n.n>1?' articles':' article'),'글 '+n.n+'편')+'</span></div>';
  h+='<h3 class="gp-h hdf">'+esc(nm(i))+'</h3>'+(n.nm.length>1?'<p class="gp-nm" lang="und">'+n.nm.map(esc).join('<i>/</i>')+'</p>':'');
  h+='<div class="gp-go"><a href="'+root+n.u+'">'+T('Entry page →','항목 페이지 →')+'</a><button type="button" data-walk="'+i+'">'+T('Walk from here','여기서 걷기')+'</button></div>';
  var as=adj[i].slice().sort(function(a,b){return N[a[0]].is<N[b[0]].is?-1:N[a[0]].is>N[b[0]].is?1:E[b[1]][2]-E[a[1]][2]});
  h+='<div><p class="gp-s"><span>'+T('Articles','나오는 글')+'</span><span>'+as.length+'</span></p><ul class="gp-l">'+as.map(function(p){var m=N[p[0]],s=ISS[m.is]||{};return '<li><span class="n" style="--c:'+s.c+'">'+m.is+'</span><button type="button" data-go="'+p[0]+'">'+esc(nm(p[0]))+'</button><span class="kd">'+(E[p[1]][2]?T('subject','주제'):T('mention','언급'))+'</span></li>'}).join('')+'</ul></div>';
  var cs=co(i);if(cs.length)h+='<div><p class="gp-s"><span>'+T('Appears with','함께 나오는 항목')+'</span></p><div class="gp-c">'+cs.map(function(j){return '<button type="button" data-go="'+j+'">'+esc(nm(j))+'</button>'}).join('')+'</div></div>'}
 pn.innerHTML=h}
function select(i,opt){opt=opt||{};if(!vis[i]){forceVis(i)}cur=i;mark(i);panel(i);if(opt.fly)fly(N[i].x,N[i].y,opt.w);if(!opt.keepHash)try{history.replaceState(null,'','#'+(N[i].id||('a='+N[i].u.replace(/\/$/,'').split('/').slice(-1)[0])))}catch(e){}}
function forceVis(i){var n=N[i];if(n.t==='a'){F.is[n.is]=1;F.ty.a=1}else{F.ty[n.k]=1;if(n.n===1){F.one=true;$('#g1').checked=true}n.iss.forEach(function(k){F.is[k]=1})}
 $$('.gf').forEach(function(x){x.classList.toggle('on',!!F.is[x.dataset.is])});$$('.gt,.ga').forEach(function(x){x.classList.toggle('on',!!F.ty[x.dataset.k])});applyF()}
marks.forEach(function(m,i){m.addEventListener('click',function(){if(moved)return;if(walk.on&&walk.path.indexOf(i)<0)stopWalk();select(i)});
 m.addEventListener('keydown',function(ev){if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();select(i)}});
 m.addEventListener('mouseenter',function(){hov=i;if(cur==null)mark(i)});m.addEventListener('mouseleave',function(){hov=null;if(cur==null)clearSel();else mark(cur)})});
svg.addEventListener('click',function(ev){if(moved)return;if(ev.target===svg||ev.target.classList.contains('gbg')){clearSel();try{history.replaceState(null,'',location.pathname)}catch(e){}}});
$('#gpn').addEventListener('click',function(ev){var b=ev.target.closest('[data-go]');if(b){select(+b.dataset.go,{fly:true});return}var w=ev.target.closest('[data-walk]');if(w){startWalk(+w.dataset.walk)}});
/* find */
var dl=$('#gql');N.forEach(function(n){var o=document.createElement('option');o.value=n.l;dl.appendChild(o);if(n.le!==n.l){o=document.createElement('option');o.value=n.le;dl.appendChild(o)}});
gq.addEventListener('input',function(){var t=gq.value.trim().toLowerCase(),f=null,ex=null;marks.forEach(function(m,i){var n=N[i],ok=t&&(n.l.toLowerCase().indexOf(t)>=0||n.le.toLowerCase().indexOf(t)>=0||(n.nm||[]).some(function(x){return x.toLowerCase().indexOf(t)>=0}));m.classList.toggle('hit',!!ok);if(ok&&f==null)f=i;if(t&&(n.l.toLowerCase()===t||n.le.toLowerCase()===t))ex=i});if(ex!=null)select(ex,{fly:true})});
gq.addEventListener('keydown',function(ev){if(ev.key==='Enter'){var h=marks.findIndex(function(m){return m.classList.contains('hit')});if(h>=0)select(h,{fly:true})}});
/* random walk: entry -> article -> entry ..., never the same mark twice if it can be helped */
var walk={on:false,path:[],auto:null},wl=$('#gwl'),wb=$('#gwalk'),gnx=$('#gnx');gnx.addEventListener('click',function(){stopAuto();next();walkPanel()});
function pick(a){return a[Math.floor(Math.random()*a.length)]}
function startWalk(i){stopAuto();walk.on=true;walk.path=[];wb.classList.add('on');if(i==null){var c=N.map(function(n,k){return k}).filter(function(k){return vis[k]&&N[k].t==='e'&&N[k].n>=2});i=pick(c.length?c:N.map(function(n,k){return k}))}stepTo(i)}
function next(){var c=walk.path[walk.path.length-1],nb=adj[c].map(function(p){return p[0]}).filter(function(k){return vis[k]&&walk.path.indexOf(k)<0});
 if(N[c].t==='a'){var rich=nb.filter(function(k){return N[k].n>=2});if(rich.length)nb=rich}
 if(!nb.length)nb=adj[c].map(function(p){return p[0]}).filter(function(k){return vis[k]&&k!==walk.path[walk.path.length-2]});if(!nb.length)return startWalk();stepTo(pick(nb))}
function stepTo(i){walk.path.push(i);gnx.hidden=false;select(i,{fly:true,w:Math.min(W*.5,Math.max(W*.28,vb.w))});drawWalk();walkPanel()}
function drawWalk(){gwk.innerHTML='';if(!walk.on)return;var p=walk.path,d='';p.forEach(function(i,k){d+=(k?'L':'M')+N[i].x+' '+N[i].y});el('path',{d:d},gwk);var r=svg.getBoundingClientRect(),u=vb.w/(r.width||W);
 p.forEach(function(i,k){var n=N[i],s=8*u;el('rect',{x:n.x+9*u,y:n.y+5*u,width:s*1.6,height:s*1.5},gwk);el('text',{x:n.x+9*u+s*.8,y:n.y+5*u+s*.75},gwk).textContent=k+1});
 var l=N[p[p.length-1]];el('circle',{cx:l.x,cy:l.y,r:(l.r||8)+7*u,class:'now'},gwk)}
function walkPanel(){wl.hidden=false;var p=walk.path;wl.innerHTML='<p class="gw-h"><span>'+T('Random walk','무작위 걷기')+'</span><b>'+T(p.length+(p.length>1?' steps':' step'),p.length+'걸음')+'</b></p><div class="gw-c"><button type="button" class="p" id="gwn">'+T('Next link →','다음 연결 →')+'</button><button type="button" id="gwa">'+(walk.auto?T('Pause','멈춤'):T('Walk on its own','저절로 걷기'))+'</button><button type="button" id="gwr">'+T('New start','새로 시작')+'</button><button type="button" id="gwx">'+T('End','끝내기')+'</button></div><ol class="gw-o">'+p.map(function(i,k){return '<li class="'+N[i].t+'"><b>'+(k+1)+'</b><button type="button" data-go="'+i+'"><span>'+esc(nm(i))+'</span></button></li>'}).join('')+'</ol>';
 $('#gwn').onclick=function(){stopAuto();next()};$('#gwr').onclick=function(){startWalk()};$('#gwx').onclick=stopWalk;$('#gwa').onclick=function(){if(walk.auto)stopAuto();else{walk.auto=setInterval(next,4200);}walkPanel()}}
function stopAuto(){if(walk.auto){clearInterval(walk.auto);walk.auto=null}}
function stopWalk(){stopAuto();walk.on=false;walk.path=[];wb.classList.remove('on');gwk.innerHTML='';wl.hidden=true;gnx.hidden=true}
wb.addEventListener('click',function(){startWalk()});
var _sv=setvb;setvb=function(){_sv();if(walk.on&&!anim)drawWalk()};
/* language switch redraws text */
new MutationObserver(function(){setText();if(cur!=null)panel(cur);if(walk.on)walkPanel()}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
window.addEventListener('resize',function(){var c={x:vb.x+vb.w/2,y:vb.y+vb.h/2};vb.h=vb.w*aspect();vb.x=c.x-vb.w/2;vb.y=c.y-vb.h/2;fit.home=1;var a=aspect();home=a>H/W?{w:Math.max(W*.42,H/a),h:Math.max(W*.42,H/a)*a,x:(W-Math.max(W*.42,H/a))/2,y:(H-Math.max(W*.42,H/a)*a)/2}:{x:0,y:0,w:W,h:W*a};clamp();setvb()});
/* start */
setText();applyF();fit();
var hs=decodeURIComponent(location.hash.slice(1));
if(hs==='walk'||hs==='random')setTimeout(function(){startWalk()},350);
else if(hs){var k=-1;if(hs.indexOf('a=')===0){k=N.findIndex(function(n){return n.t==='a'&&n.u.replace(/\/$/,'').split('/').slice(-1)[0]===hs.slice(2)})}else k=N.findIndex(function(n){return n.id===hs});if(k>=0)select(k,{fly:true,keepHash:true})}
})();
'''
