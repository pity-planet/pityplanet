#!/usr/bin/env python3
"""Fill the offline caches of the semantic layer (run by hand, never in CI).

    python3 tools/magazine/semweb_fetch.py doi [--recheck]
        DOIs in the reference lists -> content/semantic/doi.json. Order: Crossref, DataCite, doi.org content
        negotiation (covers KISTI, the agency of most KCI journals), then the doi.org handle record, so a DOI that
        exists without metadata is kept as {'src': 'handle'}. --recheck retries entries cached as missing.
    python3 tools/magazine/semweb_fetch.py wikidata   QIDs in entities.json -> content/semantic/wikidata.json (Wikipedia titles, descriptions)

Both go slowly and resume where they stopped; a rate limit (HTTP 429) is waited out.
"""
import glob, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import semweb
UA = {'User-Agent': 'webwobble-semweb/1.0 (independent magazine; metadata cache script)'}
def get(url):
    for i in range(8):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40))
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            w = int(e.headers.get('retry-after', '20') or 20) + 2; print('HTTP', e.code, 'wait', w, flush=True); time.sleep(w)
        except Exception as e:
            print('err', e, flush=True); time.sleep(5)
    return 'fail'
def save(p, d):
    with open(p + '.tmp', 'w', encoding='utf-8') as f: json.dump(d, f, ensure_ascii=False, indent=0, sort_keys=True)
    os.replace(p + '.tmp', p)
def all_dois():
    ds = set()
    for f in glob.glob(os.path.join(semweb.ROOT, 'content', 'issues', '*', '[0-9]*.md')):
        t = open(f, encoding='utf-8').read()
        parts = re.split(r'^=== (en|ko)\s*$', t, flags=re.M)
        for i in range(1, len(parts), 2):
            if parts[i] == 'ko':
                for r in semweb.parse_refs(parts[i + 1]):
                    if r['doi']: ds.add(r['doi'])
    return sorted(ds)
def get_csl(d):
    """doi.org content negotiation: answers for every agency that supports it (Crossref, DataCite, KISTI/KCI, mEDRA...)."""
    for i in range(5):
        try:
            rq = urllib.request.Request('https://doi.org/' + urllib.parse.quote(d, safe='/'), headers=dict(UA, Accept='application/vnd.citationstyles.csl+json'))
            return json.load(urllib.request.urlopen(rq, timeout=40))
        except urllib.error.HTTPError as e:
            if e.code in (404, 406, 204): return None
            if e.code == 429: time.sleep(int(e.headers.get('retry-after', '20') or 20) + 2); continue
            return None
        except ValueError:
            return None
        except Exception as e:
            print('err', e, flush=True); time.sleep(5)
    return 'fail'
def ra_of(d):
    r = get('https://doi.org/ra/' + urllib.parse.quote(d, safe='/'))
    if isinstance(r, list) and r: return r[0].get('RA', '')
    return ''
def handle_of(d):
    """doi.org handle record: (exists, landing URL)."""
    r = get('https://doi.org/api/handles/' + urllib.parse.quote(d, safe='/'))
    if not isinstance(r, dict): return (None, '')
    if r.get('responseCode') != 1: return (False, '')
    for v in r.get('values', []):
        if v.get('type') == 'URL': return (True, v['data']['value'])
    return (True, '')
CSL_TYPE = {'article-journal': 'journal-article', 'paper-conference': 'proceedings-article', 'chapter': 'book-chapter', 'thesis': 'dissertation'}
def from_csl(j):
    dp = ((j.get('issued') or {}).get('date-parts') or [[None]])
    ct = j.get('container-title') or ''
    if isinstance(ct, list): ct = ct[0] if ct else ''
    t = j.get('title') or ''
    if isinstance(t, list): t = t[0] if t else ''
    return {'t': re.sub(r'<[^>]+>', '', t).strip(), 'a': [[a.get('given', ''), a.get('family', '') or a.get('literal', '')] for a in j.get('author', [])],
            'y': dp[0][0] if dp and dp[0] else None, 'c': ct, 'issn': (j.get('ISSN') or [])[:2] if isinstance(j.get('ISSN'), list) else ([j['ISSN']] if j.get('ISSN') else []),
            'ty': CSL_TYPE.get(j.get('type', ''), j.get('type', '')), 'pub': j.get('publisher', '')}
def lookup(d):
    """Crossref, then DataCite, then doi.org (content negotiation, then the bare handle record)."""
    r = get('https://api.crossref.org/works/' + urllib.parse.quote(d))
    if r == 'fail': return None
    if r is not None:
        m = r['message']
        y = None
        for k in ('issued', 'published-print', 'published-online', 'created'):
            dp = (m.get(k) or {}).get('date-parts') or [[None]]
            if dp[0] and dp[0][0]: y = dp[0][0]; break
        return {'t': re.sub(r'<[^>]+>', '', (m.get('title') or [''])[0]).strip(), 'a': [[a.get('given', ''), a.get('family', '') or a.get('name', '')] for a in m.get('author', [])],
                'y': y, 'c': (m.get('container-title') or [''])[0], 'issn': m.get('ISSN', [])[:2], 'ty': m.get('type', ''), 'pub': m.get('publisher', ''), 'src': 'crossref'}
    r2 = get('https://api.datacite.org/dois/' + urllib.parse.quote(d))
    if r2 and r2 != 'fail':
        a = r2['data']['attributes']
        return {'t': (a.get('titles') or [{}])[0].get('title', ''), 'a': [[c.get('givenName', ''), c.get('familyName', '') or c.get('name', '')] for c in a.get('creators', [])],
                'y': a.get('publicationYear'), 'c': '', 'issn': [], 'ty': 'dataset' if 'dataset' in (a.get('types', {}).get('resourceTypeGeneral', '').lower()) else 'report',
                'pub': a.get('publisher', '') if isinstance(a.get('publisher'), str) else '', 'src': 'datacite'}
    ra = ra_of(d)
    j = get_csl(d)
    if j == 'fail': return None
    if isinstance(j, dict) and j.get('title'):
        rec = from_csl(j); rec['src'] = (ra or 'doi.org').lower()
        ok, url = handle_of(d)
        if url: rec['url'] = url
        return rec
    ok, url = handle_of(d)
    if ok is None: return None
    if ok: return {'t': '', 'a': [], 'y': None, 'c': '', 'issn': [], 'ty': '', 'pub': '', 'src': 'handle', 'ra': ra, 'url': url}
    return {'missing': True}
def doi_cmd(recheck=False):
    p = os.path.join(semweb.SEM, 'doi.json'); cache = semweb.read_json(p, {})
    for d in all_dois():
        if d in cache and not (recheck and cache[d].get('missing')): continue
        rec = lookup(d)
        if rec is None: continue
        cache[d] = rec
        save(p, cache); print(d, 'missing' if rec.get('missing') else (rec.get('src', '') + ' ' + rec['t'][:60]), flush=True); time.sleep(0.6)
    cur = set(all_dois())
    for d in [k for k in cache if cache[k].get('missing') and k not in cur]:
        del cache[d]
    save(p, cache)
def wikidata_cmd():
    ents = semweb.read_json(os.path.join(semweb.SEM, 'entities.json'), [])
    p = os.path.join(semweb.SEM, 'wikidata.json'); cache = semweb.read_json(p, {})
    need = {}
    for e in ents:
        if e.get('qid') and e['qid'] not in cache: need[e['qid']] = e
    qs = sorted(need)
    for i in range(0, len(qs), 40):
        b = qs[i:i + 40]
        r = get('https://www.wikidata.org/w/api.php?' + urllib.parse.urlencode({'action': 'wbgetentities', 'ids': '|'.join(b), 'props': 'descriptions|sitelinks', 'languages': 'ko|en', 'format': 'json'}))
        if not r or r == 'fail': continue
        for q, v in r.get('entities', {}).items():
            cache[q] = {'d': {k: x['value'] for k, x in v.get('descriptions', {}).items()}, 'wp': {k[:2]: x['title'] for k, x in v.get('sitelinks', {}).items() if k in ('kowiki', 'enwiki')}}
        save(p, cache); print('wikidata', i, flush=True); time.sleep(2)
if __name__ == '__main__':
    if sys.argv[1] == 'doi': doi_cmd(recheck='--recheck' in sys.argv)
    else: {'wikidata': wikidata_cmd}[sys.argv[1]]()
