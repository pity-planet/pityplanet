#!/usr/bin/env python3
"""Semantic layer of .webwobble: entities, links, citations, JSON-LD and Turtle.

Reads
  content/semantic/entities.json   curated registry (id, type, ko/en/ja/fr labels, aliases, Wikidata QID)
  content/semantic/wikidata.json   Wikipedia titles and Wikidata descriptions of the QIDs used (cached, offline)
  content/semantic/doi.json        DOI records (Crossref, DataCite, KISTI via doi.org) of the reference lists (cached, offline)
and the articles themselves (tags, titles, summaries, body, reference lists).

Nothing here changes an article. All sentences shown on concept pages are quoted from the articles.
build.py calls semweb_pages.extend(...) once per build; this module has no network access.
"""
import csv, hashlib, io, json, math, os, re, urllib.parse
from collections import Counter, OrderedDict, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SEM = os.path.join(ROOT, 'content', 'semantic')
def _site():
    """The site address is defined once, as SITE in build.py; read it from there so the two never differ."""
    try:
        m = re.search(r"^SITE\s*=\s*['\"]([^'\"]+)['\"]", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py'), encoding='utf-8').read(), re.M)
        if m: return m.group(1).rstrip('/') + '/'
    except OSError:
        pass
    return 'https://webwobble.kr/'
SITE = _site()
HAN = re.compile(r'[\uac00-\ud7a3]')

TYPE_KO = {'Concept': '개념', 'Person': '인물', 'Organization': '기관·기업', 'Place': '장소', 'Event': '사건', 'Law': '법·제도', 'Work': '작품·저작', 'Band': '음악가·밴드'}
TYPE_EN = {'Concept': 'Concept', 'Person': 'Person', 'Organization': 'Organization', 'Place': 'Place', 'Event': 'Event', 'Law': 'Law and policy', 'Work': 'Work', 'Band': 'Musician'}
TYPE_ORDER = ['Concept', 'Person', 'Work', 'Band', 'Organization', 'Law', 'Place', 'Event']
SCHEMA_TYPE = {'Concept': 'DefinedTerm', 'Person': 'Person', 'Organization': 'Organization', 'Place': 'Place', 'Event': 'Event', 'Law': 'Legislation', 'Work': 'CreativeWork', 'Band': 'MusicGroup'}
MIN_MENTION = 3     # body mentions that make a link ("mentions")
ABOUT_N = 12        # body mentions that make a link "about"
KIND_RANK = {'about': 0, 'mention': 1, 'cited': 2}


# ------------------------------------------------------------------ small helpers
def L(text, lang): return {'@value': text, '@language': lang}
def R(iri): return {'@id': iri}
def slug(s): return re.sub(r'[^a-z0-9]+', '-', (s or '').lower()).strip('-')
def nrm(s): return re.sub(r'[^0-9a-z\uac00-\ud7a3]+', ' ', (s or '').lower()).strip()
def read_json(p, default):
    try:
        with open(p, encoding='utf-8') as f: return json.load(f)
    except Exception: return default
def uniq(seq):
    out = []
    for x in seq:
        if x not in out: out.append(x)
    return out
def plain_fm(s): return re.sub(r'[\u2060\u00a0]', lambda m: '' if m.group(0) == '\u2060' else ' ', s or '')


# ------------------------------------------------------------------ tags
def parse_tags(s):
    """tags: ko / en / ja / fr groups; 3 older articles list groups of 2, or separate groups with a comma."""
    toks = [x.strip() for x in re.split(r' / |, ', s or '') if x.strip()]
    if not toks: return []
    if len(toks) % 4 == 0: return [tuple(toks[i:i + 4]) for i in range(0, len(toks), 4)]
    gs = []
    for t in toks:
        if HAN.search(t) or not gs: gs.append([t])
        else: gs[-1].append(t)
    return [tuple(g) for g in gs]


# ------------------------------------------------------------------ article text
def split_refs(t):
    m = re.search(r'^## (?:참고\s*문헌|참고\s*자료|References|Bibliography)\s*$', t, re.M)
    if not m: return t, ''
    nxt = re.search(r'^## ', t[m.end():], re.M)
    end = m.end() + nxt.start() if nxt else len(t)
    return t[:m.start()] + t[end:], t[m.end():end]


def body_paras(t):
    """plain-text paragraphs of an article body: no headings, tables, figures, notes markers or markup"""
    t = re.sub(r'<figure.*?</figure>|<svg.*?</svg>|<style.*?</style>|<script.*?</script>|<table.*?</table>', ' ', t, flags=re.S)
    t = re.sub(r'<(?:p|div)[^>]*class="(?:src|kw|fig-src)"[^>]*>.*?</(?:p|div)>', ' ', t, flags=re.S)
    out = []
    for blk in re.split(r'\n\s*\n', t):
        lines = [ln for ln in blk.splitlines() if not ln.lstrip().startswith(('#', '|', '```', '![', '---'))]
        s = ' '.join(lines)
        s = re.sub(r'^\s*>\s*(?:\[질문\]|\[Question\])?\s*', '', s)
        s = re.sub(r'\[\^\w+\]:?', '', s)
        s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
        s = re.sub(r'<[^>]+>', ' ', s)
        s = re.sub(r'[*`_]{1,3}', '', s)
        s = re.sub(r'\s+', ' ', s).strip()
        if len(s) >= 12: out.append(s)
    return out


def sentences(p):
    return [x.strip() for x in re.split(r'(?<=[.!?])\s+(?=\S)', p) if x.strip()]


# ------------------------------------------------------------------ references
DOI_RE = re.compile(r'10\.\d{4,9}/[^\s"<>「」『』]+')
URL_RE = re.compile(r'https?://[^\s"<>「」『』]+')

def _trim(u): return u.rstrip('.,;:)]}\'"’”')


def parse_refs(text):
    m = re.search(r'^## (?:참고\s*문헌|참고\s*자료|References|Bibliography)\s*$', text, re.M)
    if not m: return []
    nxt = re.search(r'^## ', text[m.end():], re.M)
    block = text[m.end(): m.end() + nxt.start() if nxt else len(text)]
    out = []
    for ln in block.splitlines():
        mm = re.match(r'^\s*(\d+)\.\s+(.*\S)\s*$', ln)
        if not mm: continue
        raw = mm.group(2)
        raw = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', raw))
        doi = None
        d = DOI_RE.search(raw)
        if d: doi = _trim(d.group(0)).lower()
        urls = [_trim(u) for u in URL_RE.findall(raw)]
        if not doi:
            for u in urls:
                mu = re.match(r'https?://(?:dx\.)?doi\.org/(10\..+)', u, re.I)
                if mu: doi = mu.group(1).lower(); break
        url = next((u for u in urls if not re.match(r'https?://(?:dx\.)?doi\.org/', u, re.I)), None)
        tm = re.search(r'「(.+?)」', raw) or re.search(r'『(.+?)』', raw)
        title = tm.group(1).strip() if tm else None
        ym = re.search(r'(?<!\d)((?:19|20)\d{2})(?!\d)', raw)
        out.append({'n': int(mm.group(1)), 'raw': raw, 'doi': doi, 'url': url, 'title': title, 'year': ym.group(1) if ym else None,
                    'lead': raw.split('「')[0].split('『')[0].strip() if tm else ''})
    return out


def ref_key(r):
    if r['doi']: return 'doi:' + r['doi']
    if r['url']: return 'url:' + r['url'].split('#')[0].rstrip('/')
    return 'raw:' + nrm(r['raw'])[:160]


# ------------------------------------------------------------------ matching
PART = ('에서는|에서도|에서의|에서|으로는|으로도|으로서|으로써|으로|로서|로써|로는|로도|로부터|에게서|에게는|에게|한테|에는|에도|에의|에|의|은|는|이|가|을|를|과|와|도|만|까지|부터|조차|마저|처럼|보다|이란|란|이라는|라는|이라고|라고|이라|이다|이며|이고|이나|나|인|들은|들이|들을|들의|들|께서|밖에|이었다|였다|이었|였')


class Matcher:
    def __init__(self, pairs, ko=True):
        """pairs: (alias, entity id). Longest alias first, so 전남광주통합특별시 is not read as 전남 + 광주."""
        self.map = {}
        for a, e in pairs:
            if a and a not in self.map: self.map[a] = e
        al = sorted(self.map, key=len, reverse=True)
        if not al: self.rx = None; return
        alt = '|'.join(re.escape(a) for a in al)
        if ko:
            self.rx = re.compile(r'(?<![가-힣A-Za-z0-9])(' + alt + r')(?:(?:' + PART + r'))*(?![가-힣A-Za-z0-9])')
        else:
            self.rx = re.compile(r"(?<![A-Za-z0-9'’])(" + alt + r")(?![A-Za-z0-9])")

    def finditer(self, text):
        if not self.rx: return
        for m in self.rx.finditer(text):
            yield self.map[m.group(1)], m.start(1), m.end(1)


# ------------------------------------------------------------------ model
class Model:
    pass


def load_registry():
    ents = read_json(os.path.join(SEM, 'entities.json'), [])
    wd = read_json(os.path.join(SEM, 'wikidata.json'), {})
    return OrderedDict((e['id'], dict(e)) for e in ents), wd


def build(issues, B):
    """B is the build module (titles, categories, series helpers)."""
    M = Model()
    M.B = B
    M.ents, M.wd = load_registry()
    M.cr = read_json(os.path.join(SEM, 'doi.json'), {})
    M.issues = issues
    M.arts = []
    alias_ko = {}
    for e in M.ents.values():
        for a in e.get('a', []): alias_ko.setdefault(a, e['id'])
    # tags that the registry does not know yet become concepts, so a new tag never breaks the build
    for iss in issues:
        for a in iss['arts']:
            for g in parse_tags(a['fm'].get('tags', '')):
                ko = g[0]
                if ko in alias_ko: continue
                en = g[1] if len(g) > 1 else ''
                eid = slug(en) or 'c' + hashlib.md5(ko.encode()).hexdigest()[:6]
                while eid in M.ents: eid += '-x'
                M.ents[eid] = {'id': eid, 'type': 'Concept', 'ko': ko, 'en': en or ko, 'ja': g[2] if len(g) > 2 else '', 'fr': g[3] if len(g) > 3 else '', 'a': [ko], 'ae': [en] if en else [], 'match': True, 'tag': True}
                alias_ko[ko] = eid
    mk = Matcher([(a, e['id']) for e in M.ents.values() if e.get('match', True) for a in e.get('a', [])])
    me = Matcher([(a, e['id']) for e in M.ents.values() if e.get('match', True) for a in e.get('ae', []) if len(a) >= 3], ko=False)
    M.matcher = mk
    cited_types = {'Person', 'Organization', 'Work', 'Band', 'Law', 'Event'}
    M.refs = OrderedDict()
    for iss in issues:
        for a in iss['arts']:
            fm = a['fm']; key = f"{iss['num']}/{a['slug']}"
            ko_body, ko_refs = split_refs(a['ko'])
            en_body, _ = split_refs(a['en'])
            A = {'key': key, 'iss': iss, 'a': a, 'num': iss['num'], 'slug': a['slug'], 'fm': fm,
                 'url': f"{SITE}issues/{iss['num']}/{a['slug']}/", 'links': {}, 'refs': []}
            paras = body_paras(ko_body)
            A['words'] = sum(len(p.split()) for p in paras)
            A['chars'] = sum(len(re.sub(r'\s', '', p)) for p in paras)
            cnt = Counter(); snips = defaultdict(list)
            for pi, p in enumerate(paras):
                for s in sentences(p):
                    for eid, st, en_ in mk.finditer(s):
                        cnt[eid] += 1
                        if len(snips[eid]) < 6 and 25 <= len(s) <= 400: snips[eid].append((pi, s, st, en_))
            esn = defaultdict(list)
            if a['en'] != a['ko']:
                for pi, p in enumerate(body_paras(en_body)):
                    for s in sentences(p):
                        for eid, st, en_ in me.finditer(s):
                            if len(esn[eid]) < 6 and 25 <= len(s) <= 400: esn[eid].append((pi, s, st, en_))
            head = ' '.join([fm.get('title_ko', ''), fm.get('dek_ko', ''), plain_fm(fm.get('summary_ko', '')).replace('\\n', ' ')])
            head_ids = {eid for eid, _, _ in mk.finditer(head)}
            tagged = {}
            for g in parse_tags(fm.get('tags', '')):
                tagged[alias_ko[g[0]]] = True
            citedc = Counter()
            for r in parse_refs(a['ko']):
                for eid, _, _ in mk.finditer(r['lead'] or r['raw']):
                    if M.ents[eid]['type'] in cited_types: citedc[eid] += 1
            M.arts.append(A)
            for eid in set(cnt) | set(tagged) | head_ids | set(citedc):
                e = M.ents[eid]; n = cnt.get(eid, 0)
                if eid in tagged or eid in head_ids or n >= ABOUT_N: kind = 'about'
                elif n >= MIN_MENTION: kind = 'mention'
                elif citedc.get(eid): kind = 'cited'
                else: continue
                if e['type'] == 'Place' and kind == 'cited': continue
                if not e.get('match', True) and eid not in tagged: continue
                sn = pick_snips(snips.get(eid, []), 2)
                en_sn = pick_snips(esn.get(eid, []), 2)
                A['links'][eid] = {'kind': kind, 'n': n, 'tag': eid in tagged, 'head': eid in head_ids, 'cited': citedc.get(eid, 0), 'ko': sn, 'en': en_sn}
            # references
            for r in parse_refs(a['ko']):
                k = ref_key(r)
                rec = M.refs.get(k)
                if not rec:
                    rec = M.refs[k] = dict(r, key=k, arts=[], id=None)
                    rec['id'] = ref_iri(rec, A)
                if A['key'] not in rec['arts']: rec['arts'].append(A['key'])
                A['refs'].append(k)
    M.by_key = {A['key']: A for A in M.arts}
    # entities: drop the ones without any link
    use = Counter()
    for A in M.arts:
        for eid in A['links']: use[eid] += 1
    M.use = use
    M.ents = OrderedDict((i, e) for i, e in M.ents.items() if use.get(i))
    for A in M.arts:
        A['links'] = {i: l for i, l in A['links'].items() if i in M.ents}
    # entity -> articles, sorted
    M.ent_arts = defaultdict(list)
    for A in M.arts:
        for eid, l in A['links'].items(): M.ent_arts[eid].append((A, l))
    for eid, lst in M.ent_arts.items():
        lst.sort(key=lambda t: (KIND_RANK[t[1]['kind']], -t[1]['n'], str(t[0]['fm'].get('date', ''))))
    M.related = related_entities(M)
    return M


def pick_snips(lst, k):
    """the first sentence and one from a later paragraph, so the two quotes do not come from the same place"""
    if not lst: return []
    out = [lst[0]]
    for t in lst[1:]:
        if t[0] != lst[0][0] and t[1] != lst[0][1]: out.append(t); break
    return out[:k]


def ref_iri(rec, A):
    if rec['doi']: return 'https://doi.org/' + rec['doi']
    if rec['url'] and re.match(r'https?://', rec['url']): return rec['url']
    return f"{SITE}data/#ref-" + hashlib.md5(rec['key'].encode()).hexdigest()[:10]


def related_entities(M, top=12):
    co = defaultdict(Counter)
    for A in M.arts:
        ids = [i for i, l in A['links'].items() if l['kind'] != 'cited']
        for x in ids:
            for y in ids:
                if x != y: co[x][y] += 1
    rel = {}
    for x, c in co.items():
        sc = []
        for y, n in c.items():
            jac = n / (M.use[x] + M.use[y] - n)
            sc.append((n, jac, y))
        sc.sort(key=lambda t: (-t[0], -t[1], t[2]))
        rel[x] = [(y, n) for n, _, y in sc[:top]]
    return rel


# ------------------------------------------------------------------ IRIs and nodes
def iri_periodical(): return SITE + '#magazine'
def iri_publisher(): return SITE + '#publisher'
def iri_issue(num): return f'{SITE}issues/{num}/#issue'
def iri_article(A): return f"{SITE}issues/{A['num']}/{A['slug']}/#article"
def iri_ent(eid): return f'{SITE}concepts/{eid}/#thing'
def iri_cat(slug_): return f'{SITE}issues/category/#c-{slug_}'
def iri_series(sl): return f'{SITE}series/{sl}/#series'
def iri_person(name): return f'{SITE}about/#' + (slug(name) or 'person-' + hashlib.md5(name.encode()).hexdigest()[:6])
def page_ent(eid): return f'{SITE}concepts/{eid}/'


def wd_uri(q): return 'http://www.wikidata.org/entity/' + q


def ent_same_as(M, e):
    out = []
    q = e.get('qid')
    if q:
        out.append(wd_uri(q))
        w = M.wd.get(q, {}).get('wp', {})
        for lang in ('en', 'ko'):
            if w.get(lang): out.append(f'https://{lang}.wikipedia.org/wiki/' + urllib.parse.quote(w[lang].replace(' ', '_')))
    return out


def ent_node(M, e, full=True):
    eid = e['id']
    n = {'@id': iri_ent(eid), '@type': SCHEMA_TYPE[e['type']], 'name': [L(e['ko'], 'ko')], 'url': page_ent(eid)}
    if e.get('en') and e['en'] != e['ko']: n['name'].append(L(e['en'], 'en'))
    for lang in ('ja', 'fr'):
        if e.get(lang) and e[lang] not in (e.get('en'), e['ko']): n['name'].append(L(e[lang], lang))
    if e['type'] == 'Concept':
        n['inDefinedTermSet'] = R(SITE + 'concepts/#terms')
        n['termCode'] = eid
    sa = ent_same_as(M, e)
    if sa: n['sameAs'] = [R(u) for u in sa]
    q = e.get('qid')
    if q and full:
        d = M.wd.get(q, {}).get('d', {})
        ds = [L(d[l], l) for l in ('ko', 'en') if d.get(l)]
        if ds: n['description'] = ds
    if e['type'] == 'Person' and not e.get('qid'): pass
    return n


def person_lookup(M):
    d = {}
    for e in M.ents.values():
        if e['type'] != 'Person': continue
        names = [e.get('en', '')] + e.get('ae', [])
        for nm in names:
            toks = nrm(nm).split()
            if len(toks) >= 2: d[(toks[-1], toks[0][0])] = e['id']
    return d


def cite_node(M, rec, plook):
    cr = M.cr.get(rec['doi'] or '', None) if rec['doi'] else None
    if cr and cr.get('missing'): cr = None
    ty = (cr or {}).get('ty', '')
    if cr:
        t = {'journal-article': 'ScholarlyArticle', 'proceedings-article': 'ScholarlyArticle', 'posted-content': 'ScholarlyArticle', 'book': 'Book', 'monograph': 'Book', 'edited-book': 'Book',
             'book-chapter': 'Chapter', 'dataset': 'Dataset', 'report': 'Report', 'dissertation': 'Thesis'}.get(ty, 'CreativeWork')
    else:
        t = 'WebPage' if rec['url'] and not rec['title'] else 'CreativeWork'
    n = {'@id': rec['id'], '@type': t}
    name = (cr or {}).get('t') or rec['title']
    if name: n['name'] = name
    if rec['doi']:
        n['identifier'] = 'https://doi.org/' + rec['doi']
        n['sameAs'] = R('https://doi.org/' + rec['doi'])
    if rec['url']: n['url'] = rec['url']
    y = (cr or {}).get('y') or rec['year']
    if y: n['datePublished'] = str(y)
    if cr:
        au = []
        for g_, f_ in cr.get('a', [])[:12]:
            nm = (g_ + ' ' + f_).strip()
            if not nm: continue
            hit = plook.get((nrm(f_).split()[-1] if nrm(f_) else '', nrm(g_)[:1]))
            if hit: au.append(R(iri_ent(hit)))
            else:
                p = {'@type': 'Person', 'name': nm}
                if g_: p['givenName'] = g_
                if f_: p['familyName'] = f_
                au.append(p)
        if au: n['author'] = au
        if cr.get('c'):
            c = {'@type': 'Periodical' if t == 'ScholarlyArticle' else 'CreativeWork', 'name': cr['c']}
            if cr.get('issn'): c['@id'] = 'urn:issn:' + cr['issn'][0]; c['issn'] = cr['issn'][0]
            n['isPartOf'] = c
        if cr.get('pub'): n['publisher'] = {'@type': 'Organization', 'name': cr['pub']}
    n['description'] = rec['raw']
    return n


def mins(chars): return max(1, round(chars / 500))


def article_node(M, A, with_refs=True):
    B = M.B
    fm = A['fm']; a = A['a']; iss = A['iss']
    ko, en = B.art_title(a, 'ko'), B.art_title(a, 'en')
    sci = len(A['refs']) >= 10 and bool(re.search(r'^## (?:참고\s*문헌|References)', a['ko'], re.M)) and ('<p class="kw">' in a['ko'] or '주제어' in a['ko'][:3000] or 'Keywords' in a['en'][:3000])
    n = {'@id': iri_article(A), '@type': 'ScholarlyArticle' if sci else 'Article', 'url': A['url'], 'mainEntityOfPage': A['url'],
         'headline': [L(ko, 'ko')] + ([L(en, 'en')] if en and en != ko else []), 'name': [L(ko, 'ko')] + ([L(en, 'en')] if en and en != ko else [])}
    dk, de = plain_fm(B.g(fm, 'dek', 'ko')), plain_fm(B.g(fm, 'dek', 'en'))
    if dk: n['alternativeHeadline'] = [L(dk, 'ko')] + ([L(de, 'en')] if de and de != dk else [])
    sk = ' '.join(B.sum_paras(fm.get('summary_ko', ''))); se = ' '.join(B.sum_paras(fm.get('summary_en', '')))
    if sk: n['abstract'] = [L(plain_fm(sk), 'ko')] + ([L(plain_fm(se), 'en')] if se and se != sk else [])
    d = str(fm.get('date', ''))[:10]
    if d: n['datePublished'] = d
    n['inLanguage'] = ['ko'] if a['en'] == a['ko'] else ['ko', 'en']
    au = (fm.get('author') or '@yhk').strip()
    n['author'] = R(iri_person(au))
    n['publisher'] = R(iri_publisher())
    parts = [R(iri_issue(A['num']))]
    if fm.get('series_ko'):
        sl = B.series_slug(fm)
        parts.append(R(iri_series(sl)))
        sn = re.sub(r'\D', '', str(fm.get('series_no', '')))
        if sn: n['position'] = int(sn)
    n['isPartOf'] = parts
    c = B.cat_of(fm)
    if c:
        n['articleSection'] = [L(c['ko'], 'ko'), L(c['en'], 'en')]
        n['genre'] = R(iri_cat(c['slug']))
    tags = parse_tags(fm.get('tags', ''))
    if tags: n['keywords'] = [g[0] for g in tags] + [g[1] for g in tags if len(g) > 1 and g[1] and g[1] != g[0]]
    about = [R(iri_ent(i)) for i, l in sorted(A['links'].items(), key=lambda t: (-t[1]['n'], t[0])) if l['kind'] == 'about']
    ment = [R(iri_ent(i)) for i, l in sorted(A['links'].items(), key=lambda t: (-t[1]['n'], t[0])) if l['kind'] == 'mention']
    if about: n['about'] = about
    if ment: n['mentions'] = ment
    if with_refs and A['refs']: n['citation'] = [R(M.refs[k]['id']) for k in A['refs']]
    n['wordCount'] = A['words']
    n['timeRequired'] = f"PT{mins(A['chars'])}M"
    img = fm.get('image')
    n['image'] = f"{SITE}issues/{A['num']}/files/{img}" if img else f"{SITE}mag/img/og-{A['num']}-{A['slug']}.png"
    return n


def issue_node(M, iss):
    B = M.B; fm = iss['fm']; num = int(iss['num'])
    n = {'@id': iri_issue(iss['num']), '@type': 'PublicationIssue', 'url': f"{SITE}issues/{iss['num']}/", 'issueNumber': num,
         'name': [L(B.issue_name(fm, 'ko'), 'ko'), L(B.issue_name(fm, 'en'), 'en')], 'isPartOf': R(iri_periodical()),
         'hasPart': [R(iri_article(A)) for A in M.arts if A['num'] == iss['num']], 'publisher': R(iri_publisher())}
    dt = re.sub(r'\.', '-', str(fm.get('date', ''))).strip()
    if re.fullmatch(r'\d{4}-\d{2}', dt): n['datePublished'] = dt
    ld, le = fm.get('lede_ko'), fm.get('lede_en')
    if ld: n['description'] = [L(plain_fm(ld), 'ko')] + ([L(plain_fm(le), 'en')] if le else [])
    n['image'] = f"{SITE}mag/img/og-issue-{iss['num']}.png"
    return n


def periodical_nodes(M):
    B = M.B
    return [
        {'@id': iri_periodical(), '@type': 'Periodical', 'name': '.webwobble', 'alternateName': '닷웹워블', 'url': SITE, 'inLanguage': ['ko', 'en'],
         'description': [L(B.DESC_KO, 'ko'), L(B.DESC_EN, 'en')], 'publisher': R(iri_publisher())},
        {'@id': iri_publisher(), '@type': 'Organization', 'name': '.webwobble', 'url': SITE, 'logo': SITE + 'mag/img/favicon_192.png'},
    ]


def person_nodes(M):
    names = sorted({(A['fm'].get('author') or '@yhk').strip() for A in M.arts})
    return [{'@id': iri_person(nm), '@type': 'Person', 'name': nm} for nm in names]


def series_nodes(M):
    B = M.B; out = []
    for sl, d in B.SERIES.items():
        arts = [A for A in M.arts if A['fm'].get('series_ko') and B.series_slug(A['fm']) == sl]
        out.append({'@id': iri_series(sl), '@type': 'CreativeWorkSeries', 'name': [L(d['ko'], 'ko'), L(d['en'], 'en')], 'url': f'{SITE}series/{sl}/',
                    'hasPart': [R(iri_article(A)) for A in arts]})
    return out


def category_nodes(M):
    B = M.B; out = [{'@id': SITE + 'issues/category/#categories', '@type': 'DefinedTermSet', 'name': [L('분류', 'ko'), L('Categories', 'en')], 'url': SITE + 'issues/category/'}]
    for c in B.CATS:
        out.append({'@id': iri_cat(c['slug']), '@type': 'DefinedTerm', 'name': [L(c['ko'], 'ko'), L(c['en'], 'en')], 'termCode': c['slug'], 'inDefinedTermSet': R(SITE + 'issues/category/#categories')})
    return out


def termset_node(M):
    return {'@id': SITE + 'concepts/#terms', '@type': 'DefinedTermSet', 'name': [L('개념 색인', 'ko'), L('Concept index', 'en')], 'url': SITE + 'concepts/', 'publisher': R(iri_publisher())}


def full_graph(M):
    """every node of the dataset, flat"""
    plook = person_lookup(M)
    nodes = periodical_nodes(M) + person_nodes(M) + category_nodes(M) + series_nodes(M) + [termset_node(M)]
    nodes += [issue_node(M, iss) for iss in sorted(M.issues, key=lambda i: int(i['num']))]
    nodes += [article_node(M, A) for A in M.arts]
    nodes += [ent_node(M, e) for e in M.ents.values()]
    nodes += [cite_node(M, r, plook) for r in M.refs.values()]
    return hoist(nodes)


def hoist(nodes):
    """a nested object that has its own @id (a journal) becomes a node of its own, defined once, and the parent keeps a reference"""
    out, seen = [], {}
    def lift(v):
        if isinstance(v, dict) and '@id' in v and len(v) > 1 and '@value' not in v:
            if v['@id'] not in seen:
                seen[v['@id']] = True
                out.append({k: lift(x) for k, x in v.items()})
            return R(v['@id'])
        if isinstance(v, dict) and '@value' not in v and '@id' not in v:
            return {k: lift(x) for k, x in v.items()}
        if isinstance(v, list): return [lift(x) for x in v]
        return v
    for n in nodes:
        if n['@id'] in seen:
            continue
        seen[n['@id']] = True
        out.append({k: (lift(v) if not k.startswith('@') else v) for k, v in n.items()})
    return out


def article_doc(M, A, plook=None):
    """JSON-LD for one article page: the article, its issue, series, author, linked entities and citations"""
    plook = plook or person_lookup(M)
    B = M.B; fm = A['fm']
    nodes = [article_node(M, A)] + periodical_nodes(M)
    nodes.append(issue_node(M, A['iss']))
    nodes.append(next(p for p in person_nodes(M) if p['@id'] == iri_person((fm.get('author') or '@yhk').strip())))
    if fm.get('series_ko'):
        sl = B.series_slug(fm); nodes += [s for s in series_nodes(M) if s['@id'] == iri_series(sl)]
    c = B.cat_of(fm)
    if c: nodes += [x for x in category_nodes(M) if x['@id'] in (iri_cat(c['slug']), SITE + 'issues/category/#categories')]
    nodes += [ent_node(M, M.ents[i]) for i, l in A['links'].items() if l['kind'] != 'cited']
    nodes += [cite_node(M, M.refs[k], plook) for k in A['refs']]
    nodes.append({'@id': SITE + 'concepts/#terms', '@type': 'DefinedTermSet', 'name': [L('개념 색인', 'ko')], 'url': SITE + 'concepts/'}) if any(M.ents[i]['type'] == 'Concept' for i in A['links']) else None
    nodes = [n for n in nodes if n]
    return {'@context': 'https://schema.org', '@graph': nodes}


def jdump(o, indent=None):
    return json.dumps(o, ensure_ascii=False, indent=indent, separators=(',', ':') if indent is None else None).replace('</', '<\\/')


# ------------------------------------------------------------------ Turtle
def _lit(s): return '"' + s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n').replace('\r', '') + '"'

def _val(v, ind):
    if isinstance(v, dict):
        if '@value' in v: return _lit(v['@value']) + ('@' + v['@language'] if v.get('@language') else '')
        if set(v) == {'@id'}: return '<' + v['@id'] + '>'
        return '[ ' + _props(v, ind + 1, inline=True) + ' ]'
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, int): return str(v)
    return _lit(str(v))

def _props(n, ind, inline=False):
    parts = []
    t = n.get('@type')
    if t:
        ts = t if isinstance(t, list) else [t]
        parts.append('a ' + ', '.join('schema:' + x for x in ts))
    for k, v in n.items():
        if k in ('@id', '@type', '@context'): continue
        vs = v if isinstance(v, list) else [v]
        parts.append('schema:' + k + ' ' + ', '.join(_val(x, ind) for x in vs))
    sep = ' ;\n' + '    ' * (ind + 1) if not inline else ' ; '
    return sep.join(parts)


def turtle(nodes):
    out = ['@prefix schema: <http://schema.org/> .', '']
    for n in nodes:
        out.append('<' + n['@id'] + '>\n    ' + _props(n, 1) + ' .\n')
    return '\n'.join(out)


# ------------------------------------------------------------------ flat exports
def flat_exports(M):
    arts = []
    for A in M.arts:
        fm = A['fm']; c = M.B.cat_of(fm) or {}
        arts.append({'id': iri_article(A), 'url': A['url'], 'issue': int(A['num']), 'slug': A['slug'], 'title_ko': M.B.art_title(A['a'], 'ko'), 'title_en': M.B.art_title(A['a'], 'en'),
                     'date': str(fm.get('date', ''))[:10], 'category': c.get('slug'), 'author': (fm.get('author') or '@yhk').strip(),
                     'series': M.B.series_slug(fm) if fm.get('series_ko') else None, 'series_no': fm.get('series_no') or None,
                     'summary_ko': plain_fm(' '.join(M.B.sum_paras(fm.get('summary_ko', '')))), 'words': A['words'],
                     'concepts': [{'id': i, 'kind': l['kind'], 'mentions': l['n']} for i, l in sorted(A['links'].items(), key=lambda t: (KIND_RANK[t[1]['kind']], -t[1]['n']))],
                     'references': len(A['refs'])})
    ents = []
    for e in M.ents.values():
        ents.append({'id': e['id'], 'iri': iri_ent(e['id']), 'type': e['type'], 'ko': e['ko'], 'en': e.get('en', ''), 'ja': e.get('ja', ''), 'fr': e.get('fr', ''), 'wikidata': e.get('qid'),
                     'articles': len(M.ent_arts[e['id']]), 'page': page_ent(e['id'])})
    return arts, ents


def links_csv(M):
    buf = io.StringIO(); w = csv.writer(buf, lineterminator='\n')
    w.writerow(['issue', 'article', 'entity', 'entity_type', 'kind', 'body_mentions', 'tagged', 'in_title_or_summary', 'cited_in_references'])
    for A in M.arts:
        for i, l in sorted(A['links'].items(), key=lambda t: (KIND_RANK[t[1]['kind']], -t[1]['n'], t[0])):
            w.writerow([A['num'], A['slug'], i, M.ents[i]['type'], l['kind'], l['n'], int(l['tag']), int(l['head']), l['cited']])
    return buf.getvalue()


def doi_status(M, doi):
    """Where the DOI record was found: crossref, datacite, kisti ... ; handle = exists at doi.org without metadata."""
    if not doi: return ''
    c = M.cr.get(doi)
    if c is None: return 'unchecked'
    if c.get('missing'): return 'missing'
    return c.get('src', 'crossref')


def citations_csv(M):
    plook = person_lookup(M)
    buf = io.StringIO(); w = csv.writer(buf, lineterminator='\n')
    w.writerow(['id', 'doi', 'url', 'title', 'year', 'cited_by_articles', 'cited_in', 'doi_record'])
    for r in M.refs.values():
        n = cite_node(M, r, plook)
        w.writerow([r['id'], r['doi'] or '', r['url'] or '', n.get('name', ''), n.get('datePublished', ''), len(r['arts']), ' '.join(r['arts']),
                    doi_status(M, r['doi'])])
    return buf.getvalue()


def shared_sources(M):
    """references used by more than one article: article key -> {other key: count}"""
    co = defaultdict(Counter)
    for r in M.refs.values():
        if len(r['arts']) > 1:
            for x in r['arts']:
                for y in r['arts']:
                    if x != y: co[x][y] += 1
    return co
