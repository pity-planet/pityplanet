#!/usr/bin/env python3
"""Fill the offline caches of the semantic layer (run by hand, never in CI).

    python3 tools/magazine/semweb_fetch.py doi        DOIs in the reference lists -> content/semantic/doi.json (Crossref, DataCite as fallback)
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
def doi_cmd():
    p = os.path.join(semweb.SEM, 'doi.json'); cache = semweb.read_json(p, {})
    for d in all_dois():
        if d in cache: continue
        r = get('https://api.crossref.org/works/' + urllib.parse.quote(d))
        if r == 'fail': continue
        if r is None:
            r2 = get('https://api.datacite.org/dois/' + urllib.parse.quote(d))
            if r2 and r2 != 'fail':
                a = r2['data']['attributes']
                cache[d] = {'t': (a.get('titles') or [{}])[0].get('title', ''), 'a': [[c.get('givenName', ''), c.get('familyName', '') or c.get('name', '')] for c in a.get('creators', [])],
                            'y': a.get('publicationYear'), 'c': '', 'issn': [], 'ty': 'dataset' if 'dataset' in (a.get('types', {}).get('resourceTypeGeneral', '').lower()) else 'report', 'pub': a.get('publisher', '') if isinstance(a.get('publisher'), str) else ''}
            else: cache[d] = {'missing': True}
        else:
            m = r['message']
            y = None
            for k in ('issued', 'published-print', 'published-online', 'created'):
                dp = (m.get(k) or {}).get('date-parts') or [[None]]
                if dp[0] and dp[0][0]: y = dp[0][0]; break
            cache[d] = {'t': re.sub(r'<[^>]+>', '', (m.get('title') or [''])[0]).strip(), 'a': [[a.get('given', ''), a.get('family', '') or a.get('name', '')] for a in m.get('author', [])],
                        'y': y, 'c': (m.get('container-title') or [''])[0], 'issn': m.get('ISSN', [])[:2], 'ty': m.get('type', ''), 'pub': m.get('publisher', '')}
        save(p, cache); print(d, 'missing' if cache[d].get('missing') else cache[d]['t'][:60], flush=True); time.sleep(0.6)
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
    {'doi': doi_cmd, 'wikidata': wikidata_cmd}[sys.argv[1]]()
