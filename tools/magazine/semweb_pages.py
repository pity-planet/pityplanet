#!/usr/bin/env python3
"""Pages, data files and page patches of the semantic layer. build.py calls extend() once, before it writes the pages.

Adds
  concepts/            index of entities, one page each, and a link graph (concepts/graph/)
  data/                graph.jsonld, graph.ttl, articles.json, concepts.json, links.csv, citations.csv and a page that explains them
  article pages        JSON-LD (Article / ScholarlyArticle with about, mentions, citation, isPartOf), a concept block before the related list
  other pages          JSON-LD for the home page, issues and series; footer links to the index and the data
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
<p class="sx-nav"><a href="{P}concepts/">{bi('All entries', '전체 색인')}</a> <i>/</i> <a href="{P}concepts/graph/#{eid}">{bi('Link graph', '연결 그래프')}</a> <i>/</i> <a href="{P}data/">{bi('Data', '데이터')}</a></p></div></section>'''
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
<p class="sx-nav"><a href="{P}concepts/graph/">{bi('Link graph', '연결 그래프')}</a> <i>/</i> <a href="{P}data/">{bi('Data files', '데이터 파일')}</a></p></div></section>
<section class="sec"><div class="in"><div class="sx-bar"><label class="sx-s"><span class="sx-sl">{bi('Filter', '찾기')}</span><input id="sxq" type="search" autocomplete="off" placeholder="" aria-label="Filter / 찾기"></label><div class="sx-chips" id="sxt">{chips}</div></div>
<p class="sx-none" id="sxn" hidden>{bi('No entry matches.', '맞는 항목이 없다.')}</p>{secs}</div></section>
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
    P = '../../'
    pos, edges, na = layout()
    ents = graph_ents(); W, H = 1200, 760
    nodes = []; svg_e = ''; svg_n = ''
    for ai, A in enumerate(M.arts):
        x, y = pos[ai]
        t_ko, t_en = B.art_title(A['a'], 'ko'), B.art_title(A['a'], 'en')
        col = ink(A['iss'])
        nodes.append({'t': 'a', 'l': t_ko, 'le': t_en, 'u': f'issues/{A["num"]}/{A["slug"]}/', 'c': col, 'n': int(A['num'])})
        order = re.match(r'\d+', A['a']['order']).group(0) if re.match(r'\d+', A['a']['order']) else ''
        svg_n += f'<a class="n a" href="{P}issues/{A["num"]}/{A["slug"]}/" data-i="{ai}" transform="translate({x:.1f} {y:.1f})" tabindex="0"><title>{esc(t_ko)}</title><rect x="-6" y="-6" width="12" height="12" fill="{esc(col)}"/><text y="-10">{A["num"]}·{order}</text></a>'
    for ei_, eid in enumerate(ents):
        x, y = pos[na + ei_]
        e = M.ents[eid]; u = M.use[eid]
        r = 3 + 1.7 * math.sqrt(u)
        nodes.append({'t': 'e', 'k': e['type'], 'l': e['ko'], 'le': e.get('en') or e['ko'], 'u': f'concepts/{eid}/', 'id': eid, 'n': u})
        cls = f'n e t-{e["type"]}' + (' s1' if u == 1 else '') + (' lb' if u >= 4 else '')
        if e['type'] in ('Organization', 'Law'): shape = f'<rect x="{-r:.1f}" y="{-r:.1f}" width="{2 * r:.1f}" height="{2 * r:.1f}"/>'
        elif e['type'] in ('Place', 'Event'): shape = f'<path d="M0 {-r * 1.3:.1f} L{r * 1.3:.1f} 0 L0 {r * 1.3:.1f} L{-r * 1.3:.1f} 0Z"/>'
        else: shape = f'<circle r="{r:.1f}"/>'
        svg_n += f'<a class="{cls}" href="{P}concepts/{eid}/" data-i="{na + ei_}" data-id="{eid}" transform="translate({x:.1f} {y:.1f})" tabindex="0"><title>{esc(e["ko"])}</title>{shape}<text y="{-r - 4:.1f}">{esc(e["ko"])}</text></a>'
    for a, b, w in edges:
        x1, y1 = pos[a]; x2, y2 = pos[b]
        u = M.use[ents[b - na]]
        svg_e += f'<line class="l{" w" if w < 1 else ""}{" s1" if u == 1 else ""}" data-a="{a}" data-b="{b}" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>'
    legend = ''.join(f'<span class="lg t-{t}"><svg width="16" height="16" viewBox="-8 -8 16 16" aria-hidden="true">' + (
        '<rect x="-5" y="-5" width="10" height="10"/>' if t in ('Organization', 'Law') else '<path d="M0 -7 L7 0 L0 7 L-7 0Z"/>' if t in ('Place', 'Event') else '<circle r="5"/>') + f'</svg>{tlabel(t)}</span>' for t in S.TYPE_ORDER)
    data = json.dumps({'nodes': nodes, 'edges': [[a, b] for a, b, _ in edges], 'w': W, 'h': H}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    n1 = sum(1 for e in ents if M.use[e] == 1)
    body = f'''<section class="pagehd sxh"><div class="in"><div class="kick"><a href="{P}concepts/">{bi('Concept index', '개념 색인')}</a></div><h1 class="hdf">{hd('Link graph', '연결 그래프')}</h1>
<p class="lede">{bi('Squares are articles, colored by issue. The other marks are entries that appear in them. A line means the entry is a subject of the article or is mentioned in it. Select a mark to see what it is linked to.', '사각형은 글이고 호마다 색이 다르다. 나머지 표시는 글에 나오는 항목이다. 선은 그 항목이 글의 주제이거나 글에서 언급된다는 뜻이다. 표시를 누르면 이어진 곳이 나온다.')}</p></div></section>
<section class="sec sx-gs"><div class="in"><div class="sx-tools"><label class="sx-s"><span class="sx-sl">{bi('Find', '찾기')}</span><input id="gq" type="search" autocomplete="off" aria-label="Find / 찾기"></label>
<label class="sx-ck"><input id="g1" type="checkbox"> {bi(f'Show the {n1} entries that appear in one article only', f'글 한 편에만 나오는 항목 {n1}개도 보기')}</label>
<span class="sx-zm"><button type="button" id="gzo" aria-label="zoom out / 줄이기">−</button><button type="button" id="gzi" aria-label="zoom in / 키우기">+</button><button type="button" id="gz0" aria-label="reset / 처음으로">{bi('Reset', '처음으로')}</button></span></div>
<div class="sx-leg">{legend}</div>
<div class="sx-gw"><svg id="gsvg" class="hide1" viewBox="0 0 {W} {H}" role="group" aria-label="{esc('Link graph of articles and entries / 글과 항목의 연결 그래프')}"><g class="ge">{svg_e}</g><g class="gn">{svg_n}</g></svg>
<aside id="ginfo" class="sx-info" aria-live="polite"><p class="sx-hint">{bi('Select a mark.', '표시를 눌러 보라.')}</p></aside></div></div></section>
<script id="gdata" type="application/json">{data}</script><script src="{P}mag/sem.js" defer></script>'''
    return page(P, 'Link graph', '연결 그래프', 'Articles of .webwobble and the entries they share, drawn as a graph.', '.webwobble의 글과 글이 공유하는 항목을 그래프로 그렸다.', body)


# ------------------------------------------------------------------ data page
def data_page(files):
    P = '../'
    arts_n, ents_n, refs_n = len(M.arts), len(M.ents), len(M.refs)
    doi_n = sum(1 for r in M.refs.values() if r['doi'])
    doi_ok = sum(1 for r in M.refs.values() if r['doi'] and M.cr.get(r['doi']) and not M.cr[r['doi']].get('missing'))
    qid_n = sum(1 for e in M.ents.values() if e.get('qid'))
    links_n = sum(len(A['links']) for A in M.arts)
    shared = sum(1 for r in M.refs.values() if len(r['arts']) > 1)
    rows = ''.join(f'<tr><td><a href="{P}data/{fn}">{fn}</a></td><td>{bi(en, ko)}</td><td class="sx-sz">{size // 1024} KB</td></tr>' for fn, en, ko, size in files)
    stats = [(bi('Articles', '글'), arts_n), (bi('Entries', '항목'), ents_n), (bi('Entries linked to Wikidata', '위키데이터와 이은 항목'), qid_n), (bi('Article–entry links', '글과 항목의 연결'), links_n),
             (bi('Distinct references', '서로 다른 참고문헌'), refs_n), (bi('References with a DOI', 'DOI가 있는 참고문헌'), doi_n), (bi('DOIs confirmed at doi.org', 'doi.org에서 확인한 DOI'), doi_ok), (bi('References cited by two or more articles', '둘 이상의 글이 인용한 참고문헌'), shared)]
    sh = ''.join(f'<div><dt>{k}</dt><dd>{v:,}</dd></div>' for k, v in stats)
    ex = S.jdump({'@id': S.iri_article(M.arts[0]), '@type': 'ScholarlyArticle', 'about': ['…'], 'mentions': ['…'], 'citation': ['https://doi.org/…']}, 0)
    method_en = ['Entries come from three sources: the keyword lists of the articles, a list of people, organizations, works and places the editors keep, and Wikidata for identifiers.',
                 'A Wikidata identifier is attached only after the Wikipedia page or Wikidata item was read and judged to be the same thing. Entries without one have none.',
                 'An entry is linked to an article as "subject" when it is among the article\'s keywords, appears in the title, deck or summary, or occurs 12 times or more in the body; as "mentioned" when it occurs 3 to 11 times; as "in references" when it occurs only in the reference list.',
                 'References that carry a DOI are described with the record of the agency that registered it (Crossref, DataCite, or KISTI for most journals indexed in KCI), so titles, authors and journals come from the publisher. The other references keep the text as written in the article.']
    method_ko = ['항목은 세 곳에서 모았다. 글의 주제어 목록, 편집진이 정리한 인물·기관·작품·장소 목록, 식별자를 달기 위한 위키데이터다.',
                 '위키데이터 식별자는 위키백과 문서나 위키데이터 항목을 읽고 같은 대상이라고 판단한 뒤에만 붙였다. 확인하지 못한 항목에는 식별자가 없다.',
                 '글의 주제어이거나 제목·부제·요약에 나오거나 본문에 12번 이상 나오면 그 글의 ‘주제’로, 3번에서 11번 나오면 ‘언급’으로, 참고문헌 목록에만 나오면 ‘참고문헌’으로 이었다.',
                 'DOI가 있는 참고문헌은 그 DOI를 등록한 기관(Crossref, DataCite, KCI 등재 학술지는 대부분 KISTI)의 기록으로 서술했다. 제목, 저자, 학술지는 출판처가 등록한 값이다. DOI가 없는 참고문헌은 글에 적힌 문장을 그대로 두었다.']
    mh = '<ol class="sx-me">' + ''.join(f'<li>{bi(esc(a), esc(b))}</li>' for a, b in zip(method_en, method_ko)) + '</ol>'
    voc = bi('Terms are from schema.org: Periodical, PublicationIssue, Article, ScholarlyArticle, CreativeWorkSeries, DefinedTerm, Person, Organization, Place, Event, MusicGroup. Links use about, mentions, citation, isPartOf, hasPart and sameAs. Every node has a stable address under this site, and an entry that has a Wikidata item lists it in sameAs.',
             '용어는 schema.org를 따른다. Periodical, PublicationIssue, Article, ScholarlyArticle, CreativeWorkSeries, DefinedTerm, Person, Organization, Place, Event, MusicGroup을 쓰고, 연결에는 about, mentions, citation, isPartOf, hasPart, sameAs를 쓴다. 모든 노드에 이 사이트 안의 고정 주소가 있고, 위키데이터 항목이 있는 항목은 sameAs에 적었다.')
    body = f'''<section class="pagehd sxh"><div class="in"><div class="kick">{bi('Archive', '아카이브')}</div><h1 class="hdf">{hd('Data', '데이터')}</h1>
<p class="lede">{bi('The articles, the entries they share and their references, published as linked data. The files are rebuilt with the site.', '글, 글이 공유하는 항목, 참고문헌을 연결된 데이터로 내놓는다. 파일은 사이트를 만들 때마다 다시 만든다.')}</p></div></section>
<section class="sec"><div class="in"><h2 class="sx-h">{bi('Files', '파일')}</h2><table class="sx-t2"><tbody>{rows}</tbody></table>
<h2 class="sx-h">{bi('Counts', '규모')}</h2><dl class="sx-f sx-st">{sh}</dl>
<h2 class="sx-h">{bi('How the links were made', '연결한 방법')}</h2>{mh}
<h2 class="sx-h">{bi('Vocabulary', '용어')}</h2><p class="sx-p">{voc}</p>
<p class="sx-nav"><a href="{P}concepts/">{bi('Concept index', '개념 색인')}</a> <i>/</i> <a href="{P}concepts/graph/">{bi('Link graph', '연결 그래프')}</a></p></div></section>'''
    ds = {'@context': 'https://schema.org', '@type': 'Dataset', '@id': SITE_ + 'data/#dataset', 'name': [S.L('.webwobble 글·개념·참고문헌 그래프', 'ko'), S.L('.webwobble articles, entries and references graph', 'en')],
          'description': [S.L('글, 글이 공유하는 개념·인물·기관·작품·장소, 참고문헌을 연결한 데이터.', 'ko'), S.L('Articles, the concepts, people, organizations, works and places they share, and their references, as linked data.', 'en')],
          'url': SITE_ + 'data/', 'creator': S.R(S.iri_publisher()), 'isBasedOn': S.R(S.iri_periodical()), 'inLanguage': ['ko', 'en'],
          'distribution': [{'@type': 'DataDownload', 'encodingFormat': mt, 'contentUrl': SITE_ + 'data/' + fn} for fn, _, _, _, mt in [(a, b, c, d, MIME[a.rsplit('.', 1)[1]]) for a, b, c, d in files]]}
    return page(P, 'Data', '데이터', 'Linked data of .webwobble: articles, entries and references as JSON-LD, Turtle, JSON and CSV.', '.webwobble의 연결된 데이터. 글, 항목, 참고문헌을 JSON-LD, Turtle, JSON, CSV로 내놓는다.', body, ldscript(ds))


SITE_ = S.SITE
MIME = {'jsonld': 'application/ld+json', 'ttl': 'text/turtle', 'json': 'application/json', 'csv': 'text/csv'}


# ------------------------------------------------------------------ patches of existing pages
FOOT_RX = re.compile(r'(<a href="((?:\.\./)*|\./)opening/"><span class="en">Opening</span><span class="ko">오프닝</span></a>)')


def patch_footer(h):
    def f(m):
        P = m.group(2)
        return m.group(1) + f'<a href="{P}concepts/">{bi("Concept index", "개념 색인")}</a><a href="{P}data/">{bi("Data", "데이터")}</a>'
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
<p class="sx-nav"><a href="{P}concepts/">{bi('Concept index', '개념 색인')}</a> <i>/</i> <a href="{P}concepts/graph/">{bi('Link graph', '연결 그래프')}</a> <i>/</i> <a href="{P}data/">{bi('Data', '데이터')}</a></p></div></section>'''


LD_RX = re.compile(r'<script type="application/ld\+json">.*?</script>', re.S)


def patch_article(h, A):
    P = '../../../'
    doc = S.article_doc(M, A, PLOOK)
    h = LD_RX.sub('', h, count=1)
    h = h.replace('</head>', f'<link rel="stylesheet" href="{P}mag/sem.css"><link rel="alternate" type="application/ld+json" title="graph" href="{P}data/graph.jsonld">{ldscript(doc)}</head>', 1)
    blk = concept_block(A, P)
    for mk in ('<section class="serblk', '<section class="rel"', '<section class="next"'):
        i = h.find(mk)
        if i >= 0:
            h = h[:i] + blk + h[i:]
            break
    return h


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
    return h.replace('</head>', f'<link rel="alternate" type="application/ld+json" title="graph" href="{P}data/graph.jsonld">{ldscript(doc)}</head>', 1)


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
    # data files
    graph = S.full_graph(M)
    arts, ents = S.flat_exports(M)
    data = {
        'graph.jsonld': (S.jdump({'@context': 'https://schema.org', '@graph': graph}), 'JSON-LD graph (schema.org)', '전체 그래프 (JSON-LD, schema.org)'),
        'graph.ttl': (S.turtle(graph), 'The same graph in Turtle', '같은 그래프를 Turtle로'),
        'articles.json': (json.dumps(arts, ensure_ascii=False, indent=1), 'Articles with their links, flat', '글과 연결, 평면 JSON'),
        'concepts.json': (json.dumps(ents, ensure_ascii=False, indent=1), 'Entries with Wikidata identifiers, flat', '항목과 위키데이터 식별자, 평면 JSON'),
        'links.csv': (S.links_csv(M), 'Article–entry links (kind and counts)', '글과 항목의 연결(종류·횟수), CSV'),
        'citations.csv': (S.citations_csv(M), 'References, DOIs and the articles that cite them', '참고문헌, DOI, 인용한 글, CSV'),
    }
    files = [(fn, en, ko, len(v.encode('utf-8'))) for fn, (v, en, ko) in data.items()]
    # new pages
    for eid, e in M.ents.items(): pages[f'concepts/{eid}/index.html'] = concept_page(e)
    pages['concepts/index.html'] = index_page()
    pages['concepts/graph/index.html'] = graph_page()
    pages['data/index.html'] = data_page(files)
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
        pages[p] = patch_footer(h)
    out = {f'data/{fn}': v for fn, (v, _, _) in data.items()}
    out['mag/sem.css'] = CSS
    out['mag/sem.js'] = JS
    return out


# ------------------------------------------------------------------ CSS and JS
CSS = r'''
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
/* graph */
.sx-gs .in{max-width:1500px}.sx-tools{display:flex;flex-wrap:wrap;gap:12px 28px;align-items:center;margin:0 0 14px}.sx-ck{font-size:14px;display:flex;gap:8px;align-items:center;cursor:pointer}.sx-zm{display:flex;gap:6px;margin-left:auto}.sx-zm button{font-family:'MagPx','MagKR',sans-serif;font-size:13px;background:transparent;border:1px solid var(--k);border-radius:999px;padding:3px 13px;cursor:pointer;color:var(--k)}.sx-zm button:hover{background:var(--k);color:var(--p)}
.sx-leg{display:flex;flex-wrap:wrap;gap:6px 20px;font-family:'MagPx','MagKR',sans-serif;font-size:11px;margin:0 0 12px;color:var(--m)}.lg{display:inline-flex;gap:6px;align-items:center}.lg svg{fill:var(--k);stroke:var(--k)}.lg.t-Concept svg{fill:var(--p)}
.sx-gw{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:24px;align-items:start}
#gsvg{width:100%;height:auto;background:var(--g);border:1px solid var(--l);touch-action:none;cursor:grab;display:block}#gsvg.drag{cursor:grabbing}
#gsvg .l{stroke:var(--k);stroke-opacity:.2;stroke-width:.8}#gsvg .l.w{stroke-opacity:.12;stroke-dasharray:3 3}
#gsvg .n{cursor:pointer;outline:none}#gsvg .n text{display:none;font-family:'MagPx','MagKR',sans-serif;font-size:10px;text-anchor:middle;fill:var(--k);paint-order:stroke;stroke:var(--g);stroke-width:3px;pointer-events:none}
#gsvg .n.lb text,#gsvg .n.a text,#gsvg .n.on text,#gsvg .n.hit text{display:block}
#gsvg .e circle,#gsvg .e rect,#gsvg .e path{fill:var(--k);stroke:var(--k);stroke-width:1}#gsvg .e.t-Concept circle{fill:var(--p)}#gsvg .a rect{stroke:none}
#gsvg.hide1 .s1{display:none}
#gsvg.dim .n{opacity:.16}#gsvg.dim .l{stroke-opacity:.04}#gsvg.dim .n.on,#gsvg.dim .n.nb{opacity:1}#gsvg.dim .l.on{stroke:var(--a);stroke-opacity:.9;stroke-width:1.4}
#gsvg .n:focus-visible rect,#gsvg .n:focus-visible circle,#gsvg .n:focus-visible path{stroke:var(--a);stroke-width:3}#gsvg .n.hit circle,#gsvg .n.hit path,#gsvg .n.hit rect{stroke:var(--a);stroke-width:3}
.sx-info{border-top:1px solid var(--k);padding-top:12px;font-size:14px;line-height:1.6;position:sticky;top:84px}.sx-info h3{font-size:22px;line-height:1.2;margin:4px 0 8px;letter-spacing:-.03em}.sx-info ul{list-style:none;margin:10px 0 0;padding:0;max-height:46vh;overflow:auto}.sx-info li{border-top:1px solid var(--l);padding:5px 0}.sx-info a{text-decoration:none}.sx-info a:hover{color:var(--a)}.sx-hint{color:var(--m)}.sx-info .go{display:inline-block;margin-top:6px;font-family:'MagPx','MagKR',sans-serif;font-size:12px;border-bottom:1px solid var(--k)}
@media(max-width:980px){.sx-gw{grid-template-columns:1fr}.sx-info{position:static}.sx-r{flex-direction:column;gap:8px}.sx-ix{columns:1}.sx-zm{margin-left:0}}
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
/* link graph */
var svg=$('#gsvg'),gd=$('#gdata');
if(svg&&gd){var D=JSON.parse(gd.textContent),N=D.nodes,E=D.edges,W=D.w,H=D.h,nodes=$$('.n',svg),lines=$$('.l',svg),adj=N.map(function(){return[]});
 E.forEach(function(e,i){adj[e[0]].push([e[1],i]);adj[e[1]].push([e[0],i])});
 var info=$('#ginfo'),lang=function(){return document.documentElement.lang==='ko'?'ko':'en'};
 var base=$('link[rel=canonical]');var root=location.href.replace(/concepts\/graph\/.*$/,'');
 function clear(){svg.classList.remove('dim');nodes.forEach(function(n){n.classList.remove('on','nb')});lines.forEach(function(l){l.classList.remove('on')})}
 function name(i){var n=N[i];return lang()==='ko'?n.l:n.le}
 function show(i,pin){clear();svg.classList.add('dim');nodes[i].classList.add('on');
  adj[i].forEach(function(p){nodes[p[0]].classList.add('nb');lines[p[1]].classList.add('on')});
  if(pin||!info.dataset.pin){var n=N[i],h='<div class="kick">'+(n.t==='a'?(lang()==='ko'?n.n+'호 글':'Issue '+n.n+' article'):(lang()==='ko'?'항목':'Entry'))+'</div><h3 class="hdf">'+esc(name(i))+'</h3><a class="go" href="'+root+n.u+'">'+(lang()==='ko'?'페이지 열기 →':'Open page →')+'</a><ul>';
   adj[i].slice().sort(function(a,b){return N[a[0]].t<N[b[0]].t?-1:N[a[0]].t>N[b[0]].t?1:(N[b[0]].n-N[a[0]].n)}).forEach(function(p){var m=N[p[0]];h+='<li><a href="'+root+m.u+'">'+esc(name(p[0]))+'</a></li>'});
   info.innerHTML=h+'</ul>'}}
 function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
 nodes.forEach(function(n){var i=+n.dataset.i;
  n.addEventListener('mouseenter',function(){if(!info.dataset.pin)show(i)});n.addEventListener('focus',function(){show(i)});
  n.addEventListener('mouseleave',function(){if(!info.dataset.pin)clear()});
  n.addEventListener('click',function(ev){if(moved)return ev.preventDefault();if(info.dataset.pin==String(i))return;ev.preventDefault();info.dataset.pin=i;show(i,true)})});
 svg.addEventListener('click',function(ev){if(ev.target===svg||ev.target.tagName==='g'){delete info.dataset.pin;clear();info.innerHTML='<p class="sx-hint">'+(lang()==='ko'?'표시를 눌러 보라.':'Select a mark.')+'</p>'}});
 $('#g1').addEventListener('change',function(){svg.classList.toggle('hide1',!this.checked)});
 var gq=$('#gq');gq.addEventListener('input',function(){var t=gq.value.trim().toLowerCase(),f=null;nodes.forEach(function(n,i){var m=t&&(N[i].l.toLowerCase().indexOf(t)>=0||N[i].le.toLowerCase().indexOf(t)>=0);n.classList.toggle('hit',!!m);if(m&&!f)f=i});if(f!=null&&N[f].t==='e'&&N[f].n===1)$('#g1').checked||($('#g1').checked=true,svg.classList.remove('hide1'))});
 /* zoom and pan by viewBox */
 var vb={x:0,y:0,w:W,h:H},moved=false;function setvb(){svg.setAttribute('viewBox',vb.x+' '+vb.y+' '+vb.w+' '+vb.h)}
 function zoom(f,cx,cy){var nw=Math.max(W/8,Math.min(W,vb.w*f)),nh=nw*H/W;cx=cx==null?vb.x+vb.w/2:cx;cy=cy==null?vb.y+vb.h/2:cy;vb.x+=(cx-vb.x)*(1-nw/vb.w);vb.y+=(cy-vb.y)*(1-nh/vb.h);vb.w=nw;vb.h=nh;clamp();setvb()}
 function clamp(){vb.x=Math.max(-W*.2,Math.min(W*1.2-vb.w,vb.x));vb.y=Math.max(-H*.2,Math.min(H*1.2-vb.h,vb.y))}
 $('#gzi').onclick=function(){zoom(.7)};$('#gzo').onclick=function(){zoom(1/.7)};$('#gz0').onclick=function(){vb={x:0,y:0,w:W,h:H};setvb()};
 svg.addEventListener('wheel',function(ev){if(!ev.ctrlKey&&!ev.metaKey)return;ev.preventDefault();var r=svg.getBoundingClientRect();zoom(ev.deltaY>0?1.15:.87,vb.x+(ev.clientX-r.left)/r.width*vb.w,vb.y+(ev.clientY-r.top)/r.height*vb.h)},{passive:false});
 var drag=null;svg.addEventListener('pointerdown',function(ev){drag={x:ev.clientX,y:ev.clientY,vx:vb.x,vy:vb.y};moved=false});
 window.addEventListener('pointermove',function(ev){if(!drag)return;var r=svg.getBoundingClientRect(),dx=ev.clientX-drag.x,dy=ev.clientY-drag.y;if(Math.abs(dx)+Math.abs(dy)>4){moved=true;svg.classList.add('drag')}if(moved){vb.x=drag.vx-dx/r.width*vb.w;vb.y=drag.vy-dy/r.height*vb.h;clamp();setvb()}});
 window.addEventListener('pointerup',function(){drag=null;svg.classList.remove('drag');setTimeout(function(){moved=false},0)});
 if(svg.getBoundingClientRect().width<700)zoom(.5);
 var h=decodeURIComponent(location.hash.slice(1));if(h){var k=N.findIndex(function(n){return n.id===h});if(k>=0){var nn=N[k];if(nn.n===1){$('#g1').checked=true;svg.classList.remove('hide1')}info.dataset.pin=k;show(k,true);nodes[k].classList.add('hit')}}
}
})();
'''
