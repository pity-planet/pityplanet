#!/usr/bin/env python3
"""Pages and page patches of the semantic layer. build.py calls extend() once, before it writes the pages.

Adds
  concepts/            index of entities, one page each, and a link graph (concepts/graph/)
  article pages        JSON-LD (Article / ScholarlyArticle with about, mentions, citation, isPartOf), a concept block before the related list
  other pages          JSON-LD for the home page, issues and series; footer links to the index and the graph
"""
import html, json, math, os, re, urllib.parse
from collections import Counter, defaultdict
import semweb as S

B = None   # build module, set by extend()
M = None


# ------------------------------------------------------------------ helpers
def bi(en, ko): return B.bi(en, ko)
def esc(s): return B.esc(s)
def hd(en, ko): return B.hd(en, ko)
def lab(e): return B.bi(esc(e.get('en') or e['ko']), esc(e['ko']))
def lab_hd(e): return hd(e.get('en') or e['ko'], e['ko'])
def tlabel(t): return bi(S.TYPE_EN[t], S.TYPE_KO[t])
def ink(iss): return B.issue_ink(iss)
def ldscript(doc): return '<script type="application/ld+json">' + S.jdump(doc) + '</script>'


def page(P, t_en, t_ko, d_en, d_ko, body, extra_head='', og=None):
    h = B.head(P, t_en, t_ko, d_en, d_ko, og)
    h = h.replace('</head>', f'<link rel="stylesheet" href="{P}mag/sem.css">{extra_head}</head>', 1)
    return B.fix(h + B.nav(P) + '<main>' + body + '</main>' + B.foot(P), P)


def quote(s, st, en, width=230):
    a, z = 0, len(s)
    if z > width:
        a = max(0, min(st, (st + en) // 2 - width // 2)); z = min(len(s), max(en, a + width))
    return ('…' if a > 0 else '') + esc(s[a:st]) + '<mark>' + esc(s[st:en]) + '</mark>' + esc(s[en:z]) + ('…' if z < len(s) else '')


def kind_label(l):
    if l['kind'] == 'about': return bi('Subject', '주제')
    if l['kind'] == 'mention': return bi(f"Mentioned {l['n']}×", f"언급 {l['n']}회")
    return bi('In references', '참고문헌')


def art_title_hd(A): return hd(B.art_title(A['a'], 'en'), B.art_title(A['a'], 'ko'))


def issue_chip(A):
    n = int(A['num'])
    return f'<span class="sx-n" style="color:{esc(ink(A["iss"]))}">{bi(f"No.{n}", f"{n}호")}</span>'


# ------------------------------------------------------------------ concept page
def concept_page(e):
    eid = e['id']; P = '../../'
    lst = M.ent_arts[eid]
    names = []
    for lang, nm in (('ja', '日本語'), ('fr', 'Français')):
        if e.get(lang) and e[lang] not in (e.get('en'), e['ko']): names.append(f'<span lang="{lang}">{nm} · {esc(e[lang])}</span>')
    facts = [(bi('Type', '종류'), tlabel(e['type']))]
    q = e.get('qid')
    if q:
        w = M.wd.get(q, {})
        d = w.get('d', {})
        dd = bi(esc(d.get('en') or d.get('ko') or ''), esc(d.get('ko') or d.get('en') or '')) if d else ''
        facts.append((bi('Wikidata', '위키데이터'), f'<a href="https://www.wikidata.org/wiki/{q}" rel="noopener">{q}</a>' + (f' <span class="sx-d">{dd}</span>' if dd else '')))
        wp = w.get('wp', {})
        links = []
        for lg, nm in (('ko', '한국어판'), ('en', 'English')):
            if wp.get(lg): links.append(f'<a href="https://{lg}.wikipedia.org/wiki/' + esc(__import__('urllib.parse').parse.quote(wp[lg].replace(' ', '_'))) + f'" rel="noopener" lang="{lg}">{nm}</a>')
        if links: facts.append((bi('Wikipedia', '위키백과'), ' · '.join(links)))
    al = [a for a in e.get('a', []) if a != e['ko']]
    if al: facts.append((bi('Also matched as', '같은 항목으로 묶은 표기'), esc(', '.join(al))))
    fh = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in facts)
    rows = ''
    for A, l in lst:
        sn = l['ko']; se = l['en'] or l['ko']
        def qs(items, lang):
            return ''.join(f'<blockquote class="sx-q" lang="{lang}">{quote(s, st, en)}</blockquote>' for _, s, st, en in items)
        qh = ''
        if sn: qh = f'<div class="ko">{qs(sn, "ko")}</div><div class="en">{qs(se, "en" if l["en"] else "ko")}</div>'
        rows += f'<li class="sx-a"><div class="sx-r"><a class="sx-t" href="{P}issues/{A["num"]}/{A["slug"]}/">{issue_chip(A)}<span class="hdf">{art_title_hd(A)}</span></a><span class="sx-k sx-{l["kind"]}">{kind_label(l)}</span></div>{qh}</li>'
    rel = M.related.get(eid, [])
    rh = ''
    if rel:
        rh = f'<h2 class="sx-h">{bi("Often with", "함께 나오는 항목")}</h2><ul class="sxc">' + ''.join(
            f'<li><a href="{P}concepts/{y}/" class="t-{M.ents[y]["type"]}">{lab(M.ents[y])}<i>{n}</i></a></li>' for y, n in rel) + '</ul>'
    note = bi('"Subject" means the term is among the article\'s keywords, appears in its title or summary, or occurs 12 times or more in the body. "Mentioned" means 3 or more times in the body. "In references" means it appears in the reference list only. Quotations are taken from the articles as written.',
              '‘주제’는 글의 주제어이거나 제목·요약에 나오거나 본문에 12번 이상 나오는 경우다. ‘언급’은 본문에 3번 이상 나오는 경우다. ‘참고문헌’은 참고문헌 목록에만 나오는 경우다. 인용문은 글에 적힌 그대로다.')
    n = len(lst)
    body = f'''<section class="pagehd sxh"><div class="in"><div class="kick"><a href="{P}concepts/">{bi('Concept index', '개념 색인')}</a> · {tlabel(e['type'])}</div>
<h1 class="hdf">{lab_hd(e)}</h1>{('<p class="sx-names">' + ' <i>/</i> '.join(names) + '</p>') if names else ''}
<dl class="sx-f">{fh}</dl></div></section>
<section class="sec"><div class="in"><h2 class="sx-h">{bi("Appears in", "나오는 글")} <span class="sx-c">{n}</span></h2><ol class="sx-l">{rows}</ol>{rh}<p class="sx-note">{note}</p>
<p class="sx-nav"><a href="{P}concepts/">{bi('All entries', '전체 색인')}</a> <i>/</i> <a href="{P}concepts/graph/#{eid}">{bi('Link graph', '연결 그래프')}</a> <i>/</i> <a href="{P}concepts/graph/#walk">{bi('Random walk', '무작위 걷기')}</a></p></div></section>'''
    g = [S.ent_node(M, e)]
    g[0]['subjectOf'] = [S.R(S.iri_article(A)) for A, l in lst if l['kind'] != 'cited']
    if e['type'] == 'Concept': g.append(S.termset_node(M))
    for A, l in lst:
        if l['kind'] == 'cited': continue
        g.append({'@id': S.iri_article(A), '@type': 'Article', 'url': A['url'], 'headline': [S.L(B.art_title(A['a'], 'ko'), 'ko')]})
    doc = {'@context': 'https://schema.org', '@graph': g}
    t_en = (e.get('en') or e['ko']); t_ko = e['ko']
    first = lst[0][0] if lst else None
    d_en = f"{S.TYPE_EN[e['type']]} in .webwobble: {n} article{'s' if n != 1 else ''}."
    d_ko = f"{S.TYPE_KO[e['type']]} · 글 {n}편에 나온다."
    return page(P, t_en, t_ko, d_en, d_ko, body, ldscript(doc))


# ------------------------------------------------------------------ concept index
def index_page():
    P = '../'
    secs = ''
    chips = ''
    total = len(M.ents)
    for t in S.TYPE_ORDER:
        es = [e for e in M.ents.values() if e['type'] == t]
        if not es: continue
        es.sort(key=lambda e: (-M.use[e['id']], e['ko']))
        chips += f'<button type="button" class="sx-chip on" data-t="{t}">{tlabel(t)} <i>{len(es)}</i></button>'
        li = ''.join(
            f'<li data-q="{esc(" ".join(x for x in [e["ko"], e.get("en", ""), e.get("ja", ""), e.get("fr", "")] + e.get("a", []) + e.get("ae", [])).lower())}" data-n="{M.use[e["id"]]}"><a href="{P}concepts/{e["id"]}/"><span class="sx-lb hdf">{lab_hd(e)}</span><span class="sx-m">{bi(str(M.use[e["id"]]), str(M.use[e["id"]]))}</span></a></li>'
            for e in es)
        secs += f'<section class="sx-g" data-t="{t}"><h2 class="sx-h">{tlabel(t)} <span class="sx-c">{len(es)}</span></h2><ul class="sx-ix">{li}</ul></section>'
    nart = len(M.arts)
    body = f'''<section class="pagehd sxh"><div class="in"><div class="kick">{bi('Archive', '아카이브')}</div><h1 class="hdf">{hd('Concept index', '개념 색인')}</h1>
<p class="lede">{bi(f'{total} entries, each linked to the articles where it appears. The number at the right of a row is the count of articles.', f'항목 {total}개를 글과 이어 놓았다. 줄 오른쪽 숫자는 그 항목이 나오는 글의 수다.')}</p>
<p class="sx-nav"><a href="{P}concepts/graph/">{bi('Link graph', '연결 그래프')}</a> <i>/</i> <a href="{P}concepts/graph/#walk">{bi('Random walk', '무작위 걷기')}</a> <i>/</i> <a href="#how">{bi('How the links were made', '연결한 방법')}</a></p></div></section>
<section class="sec"><div class="in"><div class="sx-bar"><label class="sx-s"><span class="sx-sl">{bi('Filter', '찾기')}</span><input id="sxq" type="search" autocomplete="off" placeholder="" aria-label="Filter / 찾기"></label><div class="sx-chips" id="sxt">{chips}</div></div>
<p class="sx-none" id="sxn" hidden>{bi('No entry matches.', '맞는 항목이 없다.')}</p>{secs}{method_html()}</div></section>
<script src="{P}mag/sem.js" defer></script>'''
    return page(P, 'Concept index', '개념 색인', f'{total} concepts, people, organizations, works and places linked to the articles of .webwobble.', f'.webwobble의 글에 나오는 개념, 인물, 기관, 작품, 장소 {total}개와 그 글의 연결.', body)


# ------------------------------------------------------------------ graph
def graph_ents():
    """entries with at least one subject or mention link (entries found only in reference lists stay off the graph)"""
    return [e for e in M.ents if any(l['kind'] != 'cited' for _, l in M.ent_arts[e])]


def layout(W=1200, H=760):
    import numpy as np
    arts = M.arts; ents = graph_ents()
    na, ne = len(arts), len(ents)
    N = na + ne
    eix = {e: i for i, e in enumerate(ents)}
    edges = []
    for ai, A in enumerate(arts):
        for eid, l in A['links'].items():
            if l['kind'] == 'cited': continue
            edges.append((ai, na + eix[eid], 1.0 if l['kind'] == 'about' else 0.5))
    rng = np.random.RandomState(11)
    pos = rng.rand(N, 2) * 2 - 1
    nums = sorted({A['num'] for A in arts})
    for ai, A in enumerate(arts):
        k = nums.index(A['num']); ang = 2 * math.pi * k / max(1, len(nums))
        pos[ai] = [math.cos(ang) * .6 + rng.randn() * .08, math.sin(ang) * .6 + rng.randn() * .08]
    ei = np.array([(a, b) for a, b, _ in edges]); ew = np.array([w for _, _, w in edges])
    k = math.sqrt(4.0 / N) * 1.7
    t = 0.12
    for it in range(420):
        d = pos[:, None, :] - pos[None, :, :]
        dist = np.sqrt((d ** 2).sum(-1)) + 1e-3
        rep = (k * k / dist ** 2)[:, :, None] * d
        disp = rep.sum(1)
        dv = pos[ei[:, 0]] - pos[ei[:, 1]]
        dl = np.sqrt((dv ** 2).sum(-1)) + 1e-3
        f = (dl / k)[:, None] * dv * ew[:, None]
        np.add.at(disp, ei[:, 0], -f); np.add.at(disp, ei[:, 1], f)
        disp -= pos * 0.35 * k   # weak pull to the centre keeps unconnected parts in view
        ln = np.sqrt((disp ** 2).sum(-1))[:, None] + 1e-9
        pos += disp / ln * np.minimum(ln, t)
        t = max(0.004, t * 0.985)
    mn, mx = np.percentile(pos, 1.5, axis=0), np.percentile(pos, 98.5, axis=0)
    sc = np.array([(W - 90) / (mx[0] - mn[0]), (H - 90) / (mx[1] - mn[1])])  # fill the frame on both axes
    off = np.array([W, H]) / 2 - (mn + mx) / 2 * sc
    pos = pos * sc + off
    pos[:, 0] = np.clip(pos[:, 0], 30, W - 30); pos[:, 1] = np.clip(pos[:, 1], 30, H - 30)
    return pos, edges, na


def graph_page():
    import semgraph
    P = '../../'
    body = semgraph.build(M, B, S, P)
    return page(P, 'Link graph', '연결 그래프', 'Every article of .webwobble and the entries it shares with the others, drawn as one graph you can walk through.',
                '.webwobble의 모든 글과 글끼리 함께 쓰는 항목을 한 장의 그래프로 그렸다. 연결을 따라 무작위로 걸어 볼 수 있다.', body, f'<link rel="stylesheet" href="{P}mag/graph.css">')


# ------------------------------------------------------------------ how the links were made
METHOD_KO = ['항목은 글마다 붙은 주제어에서 시작했고, 편집부가 따로 정리한 사람, 기관, 작품, 장소 이름을 더했다. 주제어로 달린 항목이나 제목, 부제, 요약에 나오는 항목은 그 글의 주제로 묶었다. 본문에만 나오는 항목은 열두 번 이상 나오면 주제로, 세 번에서 열한 번 사이면 언급으로 보았다. 두 번 이하로 지나가는 이름은 잇지 않았고, 참고문헌에만 이름이 있는 항목은 그래프에서 빼고 항목 페이지에만 적었다.',
             '위키데이터 번호는 위키백과 문서를 읽어 보고 같은 대상이 맞을 때만 붙였다. 동명이인이 있거나 뜻이 여럿으로 갈리는 말에는 번호를 붙이지 않았다. 참고문헌의 DOI는 등록 기관의 기록과 맞춰 보았고, 제목과 저자는 그 기록을 따랐다.']
METHOD_EN = ['Entries start from the keywords each article carries, plus names of people, organizations, works and places the editors listed. An entry that is a keyword of an article, or appears in its title, deck or summary, counts as a subject of that article. An entry found only in the body counts as a subject when it appears twelve times or more, and as a mention when it appears three to eleven times. Names that pass once or twice are not linked, and entries that appear only in a reference list are kept off the graph and listed on their own pages.',
             'A Wikidata number was added only after reading the Wikipedia article and finding that it is the same thing. Names shared by several people or words with several senses have none. DOIs in the references were checked against the record of the agency that registered them, and titles and authors follow that record.']


def method_html():
    return f'<section class="sx-how" id="how"><h2 class="sx-h">{bi("How the links were made", "연결한 방법")}</h2>' + ''.join(f'<p class="sx-p">{bi(esc(a), esc(b))}</p>' for a, b in zip(METHOD_EN, METHOD_KO)) + '</section>'


SITE_ = S.SITE


# ------------------------------------------------------------------ patches of existing pages
FOOT_RX = re.compile(r'(<a href="((?:\.\./)*|\./)opening/"><span class="en">Opening</span><span class="ko">오프닝</span></a>)')


def patch_footer(h):
    def f(m):
        P = m.group(2)
        return m.group(1) + f'<a href="{P}concepts/">{bi("Concept index", "개념 색인")}</a><a href="{P}concepts/graph/">{bi("Link graph", "연결 그래프")}</a>'
    return FOOT_RX.sub(f, h, count=1)


def concept_block(A, P):
    items = [(i, l) for i, l in sorted(A['links'].items(), key=lambda t: (S.KIND_RANK[t[1]['kind']], -t[1]['n'], t[0])) if l['kind'] != 'cited']
    if not items: return ''
    chips = ''.join(f'<li><a href="{P}concepts/{i}/" class="t-{M.ents[i]["type"]}">{lab(M.ents[i])}' + (f'<i>{M.use[i]}</i>' if M.use[i] > 1 else '') + '</a></li>' for i, l in items[:30])
    sh = ''
    co = S.shared_sources(M).get(A['key'])
    if co:
        top = co.most_common(3)
        li = ''.join(f'<li><a href="{P}issues/{k.split("/")[0]}/{k.split("/")[1]}/">{art_title_hd(M.by_key[k])}</a> <span class="sx-m">{bi(f"{n} shared", f"겹치는 참고문헌 {n}건")}</span></li>' for k, n in top)
        sh = f'<div class="sxb-s"><div class="kick">{bi("Articles that cite the same sources", "같은 자료를 인용한 글")}</div><ul class="sx-sl2">{li}</ul></div>'
    return f'''<section class="sxb"><div class="in"><div class="kick">{bi('In this article', '이 글에 나오는 항목')}</div><ul class="sxc">{chips}</ul>{sh}
<p class="sx-nav"><a href="{P}concepts/">{bi('Concept index', '개념 색인')}</a> <i>/</i> <a href="{P}concepts/graph/#a={A['slug']}">{bi('Link graph', '연결 그래프')}</a> <i>/</i> <a href="{P}concepts/graph/#walk">{bi('Random walk', '무작위 걷기')}</a></p></div></section>'''


LD_RX = re.compile(r'<script type="application/ld\+json">.*?</script>', re.S)


def patch_article(h, A):
    P = '../../../'
    doc = S.article_doc(M, A, PLOOK)
    h = LD_RX.sub('', h, count=1)
    h = h.replace('</head>', f'<link rel="stylesheet" href="{P}mag/sem.css">{ldscript(doc)}</head>', 1)
    blk = concept_block(A, P)
    for mk in ('<section class="serblk', '<section class="rel"', '<section class="next"'):
        i = h.find(mk)
        if i >= 0:
            h = h[:i] + blk + h[i:]
            break
    return h


MENU_DATA_RX = re.compile(r'<a href="((?:\.\./)*)data/"><span class="en">Data</span><span class="ko">데이터</span></a>')


def home_walk(h):
    """one line under the word block of the home page: into the graph at a random entry"""
    i = h.find('<p class="tags tl"')
    if i < 0: return h
    j = h.find('</p>', i) + 4
    return h[:j] + f'<p class="hwalk"><a href="concepts/graph/#walk">{bi("Random walk through the links", "연결을 따라 무작위로 걷기")} <span aria-hidden="true">→</span></a></p>' + h[j:]


TAGS_RX = re.compile(r'<p class="tags" lang="und">(.*?)</p>', re.S)
TAG_IX = None


def tag_index():
    """every name and alias of an entry that has a page -> its id (exact, case-folded)"""
    ix = {}
    for eid, e in M.ents.items():
        for k in [e.get('ko'), e.get('en'), e.get('ja'), e.get('fr')] + list(e.get('a', [])) + list(e.get('ae', [])):
            k = (k or '').strip().casefold()
            if k and k not in ix: ix[k] = eid
    return ix


def link_tags(h, P):
    """the multilingual word block: each word goes to its concept page, or to search when it has none"""
    global TAG_IX
    if 'class="tags"' not in h: return h
    if TAG_IX is None: TAG_IX = tag_index()

    def look(t):
        return TAG_IX.get(html.unescape(t).strip().casefold())

    def f(m):
        # items; an item written as "a, b" (two groups joined by a comma) is split, the comma kept as text
        toks = []
        for it in m.group(1).split(' <i>/</i> '):
            parts = it.split(', ') if (', ' in it and not look(it)) else [it]
            for j, x in enumerate(parts): toks.append([x, j < len(parts) - 1])
        ids = [look(x) for x, _ in toks]
        # a word of a group (ko / en / ja / fr) with no entry of its own follows the group's first words
        for i, (x, _) in enumerate(toks):
            if ids[i] or S.HAN.search(html.unescape(x)): continue
            for k in range(i - 1, max(-1, i - 4), -1):
                if ids[k]: ids[i] = ids[k]; break
                if S.HAN.search(html.unescape(toks[k][0])): break
        out = []
        for (x, comma), eid in zip(toks, ids):
            t = html.unescape(x).strip()
            a = f'<a href="{P}concepts/{eid}/">{x}</a>' if eid else f'<a class="sq" href="{P}search/?q={urllib.parse.quote(t)}">{x}</a>'
            out.append(a + (', ' if comma else ' <i>/</i> '))
        return '<p class="tags tl" lang="und">' + ''.join(out)[:-len(' <i>/</i> ')] + '</p>' if out else m.group(0)
    h = TAGS_RX.sub(f, h)
    if 'mag/sem.css' not in h:
        h = h.replace('</head>', f'<link rel="stylesheet" href="{P}mag/sem.css"></head>', 1)
    return h


def patch_simple(h, nodes, P):
    doc = {'@context': 'https://schema.org', '@graph': nodes}
    return h.replace('</head>', f'{ldscript(doc)}</head>', 1)


def mini_article(A):
    return {'@id': S.iri_article(A), '@type': 'Article', 'url': A['url'], 'headline': [S.L(B.art_title(A['a'], 'ko'), 'ko')], 'datePublished': str(A['fm'].get('date', ''))[:10]}


PLOOK = None


def extend(pages, issues, build_mod):
    """add the semantic pages to `pages` (path -> html), patch the existing ones, return the data files to write"""
    global B, M, PLOOK, SITE_, TAG_IX
    B = build_mod
    TAG_IX = None
    if getattr(build_mod, 'SITE', None):
        S.SITE = SITE_ = build_mod.SITE.rstrip('/') + '/'
    M = S.build(issues, B)
    PLOOK = S.person_lookup(M)
    # new pages
    for eid, e in M.ents.items(): pages[f'concepts/{eid}/index.html'] = concept_page(e)
    pages['concepts/index.html'] = index_page()
    pages['concepts/graph/index.html'] = graph_page()
    # patches
    by = {f"issues/{A['num']}/{A['slug']}/index.html": A for A in M.arts}
    nodes_home = S.periodical_nodes(M) + [{'@id': SITE_ + '#website', '@type': 'WebSite', 'url': SITE_, 'name': '.webwobble', 'inLanguage': ['ko', 'en'], 'publisher': S.R(S.iri_publisher()),
                                           'potentialAction': {'@type': 'SearchAction', 'target': {'@type': 'EntryPoint', 'urlTemplate': SITE_ + 'search/?q={search_term_string}'}, 'query-input': 'required name=search_term_string'}}]
    nodes_home += [S.issue_node(M, i) for i in sorted(M.issues, key=lambda i: int(i['num']))]
    for p in list(pages):
        h = pages[p]
        if p in by: h = patch_article(h, by[p])
        elif p == 'index.html': h = patch_simple(h, nodes_home, '')
        else:
            m = re.fullmatch(r'issues/(\d+)/index\.html', p)
            if m:
                iss = next(i for i in M.issues if i['num'] == m.group(1))
                h = patch_simple(h, S.periodical_nodes(M) + [S.issue_node(M, iss)] + [mini_article(A) for A in M.arts if A['num'] == iss['num']], '../../')
            else:
                m = re.fullmatch(r'series/([^/]+)/index\.html', p)
                if m:
                    sl = m.group(1)
                    sn = [s for s in S.series_nodes(M) if s['@id'] == S.iri_series(sl)]
                    h = patch_simple(h, sn + [mini_article(A) for A in M.arts if A['fm'].get('series_ko') and B.series_slug(A['fm']) == sl], '../../')
        h = link_tags(h, '../' * p.count('/'))
        h = MENU_DATA_RX.sub(lambda m: f'<a href="{m.group(1)}concepts/graph/">{bi("Link graph", "연결 그래프")}</a>', h)
        if p == 'index.html': h = home_walk(h)
        pages[p] = patch_footer(h)
    out = {}
    out['mag/sem.css'] = CSS
    out['mag/sem.js'] = JS
    import semgraph
    out['mag/graph.css'] = semgraph.CSS
    out['mag/graph.js'] = semgraph.JS
    return out


# ------------------------------------------------------------------ CSS and JS
CSS = r'''
.hwalk{font-family:'MagPx','MagKR',sans-serif;font-size:12px;margin:-8px 0 18px;-webkit-font-smoothing:none}.hwalk a{text-decoration:none;color:var(--k);border-bottom:1px solid var(--a);padding-bottom:1px}.hwalk a:hover{color:var(--a)}
.sx-how{margin:56px 0 0;padding-top:4px;max-width:48em}
.tags.tl{background:linear-gradient(100deg,#1f9d55 0%,#7fae2e 38%,var(--a) 100%);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent}
.tags.tl i{-webkit-text-fill-color:transparent}
.tags.tl a{color:inherit;text-decoration:none;-webkit-text-fill-color:inherit}
.tags.tl a:hover,.tags.tl a:focus-visible{-webkit-text-fill-color:#1b1b19;color:#1b1b19;text-decoration:underline;text-decoration-color:var(--a);text-underline-offset:2px;outline:none}
.sxh h1{font-size:clamp(34px,6.4vw,96px);line-height:1.02;overflow-wrap:anywhere}
.sx-names{margin:0 0 18px;font-size:14px;color:var(--m)}.sx-names i{font-style:normal;margin:0 8px;color:var(--a)}
.sx-f{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px 36px;margin:26px 0 0;max-width:980px}.sx-f>div{border-top:1px solid var(--k);padding-top:8px}
.sx-f dt{font-family:'MagPx','MagKR',sans-serif;font-size:11px;letter-spacing:.06em;color:var(--m);margin:0 0 4px}.sx-f dd{margin:0;font-size:15px;line-height:1.55}.sx-d{display:block;font-size:13px;color:var(--m)}
.sx-st dd{font-family:'MagSerif',sans-serif;font-size:28px;font-weight:300;letter-spacing:-.03em}
.sx-h{font-family:'MagPx','MagKR',sans-serif;font-size:13px;font-weight:700;letter-spacing:.04em;margin:44px 0 14px;display:flex;gap:10px;align-items:baseline}.sx-h:first-child{margin-top:0}.sx-c{color:var(--a);font-weight:400}
.sx-l{list-style:none;margin:0;padding:0;border-top:1px solid var(--k)}.sx-a{border-bottom:1px solid var(--l);padding:22px 0}
.sx-r{display:flex;gap:18px;align-items:baseline;justify-content:space-between}.sx-t{display:flex;gap:16px;align-items:baseline;text-decoration:none;min-width:0}.sx-t .hdf{font-size:clamp(22px,2.6vw,34px);line-height:1.15}.sx-t:hover{color:var(--a)}
.sx-n{font-family:'MagPx','MagKR',sans-serif;font-size:12px;white-space:nowrap}
.sx-k{font-family:'MagPx','MagKR',sans-serif;font-size:11px;white-space:nowrap;color:var(--m);border:1px solid var(--l);padding:2px 9px;border-radius:999px}.sx-k.sx-about{color:var(--k);border-color:var(--k)}
.sx-q{margin:12px 0 0 0;padding:0 0 0 14px;border-left:2px solid var(--l);font-size:15px;line-height:1.75;color:#3a3935;max-width:46em}.sx-q mark{background:none;color:var(--k);box-shadow:inset 0 -.42em 0 color-mix(in srgb,var(--a) 32%,transparent)}
.sx-note{font-size:13px;color:var(--m);max-width:48em;margin:40px 0 0;line-height:1.7}
.sx-nav{font-family:'MagPx','MagKR',sans-serif;font-size:12px;margin:22px 0 0}.sx-nav i{font-style:normal;color:var(--a);margin:0 6px}.sx-nav a{text-decoration:none;border-bottom:1px solid var(--l)}.sx-nav a:hover{color:var(--a)}
.sxc{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}.sxc a{display:inline-flex;gap:8px;align-items:baseline;font-size:14px;text-decoration:none;border:1px solid var(--k);border-radius:999px;padding:5px 14px;line-height:1.5;transition:background .15s,color .15s}
.sxc a i{font-style:normal;font-family:'MagPx','MagKR',sans-serif;font-size:10px;color:var(--m)}.sxc a:hover{background:var(--k);color:var(--p)}.sxc a:hover i{color:var(--p)}
.sxc a.t-Concept{border-color:var(--l)}.sxc a.t-Person,.sxc a.t-Band{border-color:var(--k)}.sxc a.t-Organization,.sxc a.t-Law{border-radius:3px}.sxc a.t-Place,.sxc a.t-Event{border-style:dashed;border-color:var(--k)}
.sxb{padding:46px 0 10px;border-top:1px solid var(--l);margin-top:40px}.sxb .kick{margin-bottom:14px}.sxb-s{margin-top:30px}.sx-sl2{list-style:none;margin:0;padding:0}.sx-sl2 li{padding:7px 0;border-bottom:1px solid var(--l);display:flex;gap:14px;align-items:baseline;justify-content:space-between}.sx-sl2 a{text-decoration:none;font-size:17px}.sx-sl2 a:hover{color:var(--a)}
.sx-m{font-family:'MagPx','MagKR',sans-serif;font-size:11px;color:var(--m);white-space:nowrap}
.sx-bar{display:flex;flex-wrap:wrap;gap:14px 26px;align-items:center;margin:0 0 30px}.sx-s{display:flex;gap:12px;align-items:center}.sx-sl{font-family:'MagPx','MagKR',sans-serif;font-size:12px}
.sx-s input{font:inherit;font-size:16px;border:0;border-bottom:1px solid var(--k);background:transparent;padding:6px 2px;min-width:min(60vw,320px);border-radius:0;outline:none}.sx-s input:focus{border-bottom-color:var(--a)}
.sx-chips{display:flex;flex-wrap:wrap;gap:6px}.sx-chip{font-family:'MagPx','MagKR',sans-serif;font-size:12px;background:transparent;color:var(--m);border:1px solid var(--l);border-radius:999px;padding:4px 12px;cursor:pointer}.sx-chip i{font-style:normal;margin-left:4px;opacity:.7}.sx-chip.on{color:var(--k);border-color:var(--k)}
.sx-g{margin:0 0 34px}.sx-ix{list-style:none;margin:0;padding:0;columns:3 300px;column-gap:44px}.sx-ix li{break-inside:avoid;border-bottom:1px solid var(--l)}.sx-ix a{display:flex;justify-content:space-between;gap:12px;align-items:baseline;text-decoration:none;padding:9px 0}.sx-ix a:hover{color:var(--a)}.sx-lb{font-size:18px;line-height:1.3;letter-spacing:-.03em}
.sx-none{font-size:15px;color:var(--m)}
.sx-t2{border-collapse:collapse;width:100%;max-width:900px}.sx-t2 td{border-top:1px solid var(--l);padding:10px 14px 10px 0;font-size:15px;vertical-align:baseline}.sx-t2 a{font-family:'MagPxM','MagPx',monospace;font-size:14px}.sx-sz{text-align:right;color:var(--m);font-family:'MagPx',sans-serif;font-size:12px;white-space:nowrap}
.sx-me{max-width:48em;padding-left:22px;font-size:16px;line-height:1.75}.sx-me li{margin:0 0 8px}.sx-p{max-width:48em;font-size:16px;line-height:1.75}
@media(max-width:980px){.sx-r{flex-direction:column;gap:8px}.sx-ix{columns:1}.sx-zm{margin-left:0}}
@media print{.sxb,.sx-bar{display:none}}
'''

JS = r'''(function(){
var $=function(s,r){return(r||document).querySelector(s)},$$=function(s,r){return[].slice.call((r||document).querySelectorAll(s))};
/* concept index: text filter and type chips */
var q=$('#sxq');
if(q){var secs=$$('.sx-g'),chips=$$('.sx-chip'),none=$('#sxn');
 function run(){var t=q.value.trim().toLowerCase(),on={};chips.forEach(function(c){if(c.classList.contains('on'))on[c.dataset.t]=1});var any=0;
  secs.forEach(function(s){var show=!!on[s.dataset.t],n=0;$$('li',s).forEach(function(li){var ok=!t||li.dataset.q.indexOf(t)>=0;li.hidden=!ok;if(ok)n++});s.hidden=!show||!n;if(!s.hidden)any++});none.hidden=any>0}
 q.addEventListener('input',run);chips.forEach(function(c){c.addEventListener('click',function(){c.classList.toggle('on');run()})});
 if(location.hash.length>1){q.value=decodeURIComponent(location.hash.slice(1));run()}}
})();
'''
