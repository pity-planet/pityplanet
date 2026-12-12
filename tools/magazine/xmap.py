"""Gwangju Metropolitan City drawn in text: the boundary and the borders of its five districts in x,
the inside filled with the years 1995 to 2026 (the city's years under that name).
Boundaries: KOSTAT census boundaries 2013 (via southkorea/southkorea-maps, free to share)."""
import html, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_KO = '경계: 통계청(현 국가데이터처) 센서스용 행정구역경계(2013)'
NOTE_KO = '숫자 하나는 광주광역시로 존속한 한 해를 뜻한다.'
NOTE_EN = 'Each number is one year the city existed as Gwangju Metropolitan City.'
SRC_EN = 'Boundaries: Statistics Korea (now the National Data Office) census boundaries, 2013'


def _rings():
    d = json.load(open(os.path.join(HERE, 'data', 'gwangju_gu.json'), encoding='utf-8'))
    out = []
    for f in d['features']:
        g = f['geometry']
        polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        out.append((f['properties']['name'], [p[0] for p in polys]))
    return out


def _inside(x, y, ring):
    c = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]; xj, yj = ring[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi: c = not c
        j = i
    return c


def grid(cols, aspect=2.0, y0=1995, y1=2026):
    """cols: cells across. aspect: cell height / cell width. Returns rows of (char, kind) with kind in ' ', 'o' (outline), 'b' (district border), 'y' (year), 'z' (the last year, 2026)."""
    rs = _rings()
    pts = [p for _, polys in rs for r in polys for p in r]
    lon0, lon1 = min(p[0] for p in pts), max(p[0] for p in pts)
    lat0, lat1 = min(p[1] for p in pts), max(p[1] for p in pts)
    k = math.cos(math.radians((lat0 + lat1) / 2))
    pad = 1
    cw = (lon1 - lon0) * k / (cols - 2 * pad)  # cell width in degrees of latitude-equivalent
    ch = cw * aspect
    rows = int((lat1 - lat0) / ch) + 2 * pad + 1
    # bounding boxes speed the test
    boxes = [(n, r, min(p[0] for p in r), max(p[0] for p in r), min(p[1] for p in r), max(p[1] for p in r)) for n, polys in rs for r in polys]
    lab = [[None] * cols for _ in range(rows)]
    for yy in range(rows):
        lat = lat1 - (yy - pad + .5) * ch
        for xx in range(cols):
            lon = lon0 + (xx - pad + .5) * cw / k
            for n, r, a, b, c, d in boxes:
                if a <= lon <= b and c <= lat <= d and _inside(lon, lat, r):
                    lab[yy][xx] = n; break
    kinds = [[None] * cols for _ in range(rows)]
    for yy in range(rows):
        for xx in range(cols):
            n = lab[yy][xx]
            if n is None: continue
            nb = [lab[yy + dy][xx + dx] if 0 <= yy + dy < rows and 0 <= xx + dx < cols else None for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1))]
            if any(v is None for v in nb): kinds[yy][xx] = 'o'
            elif any(v != n for v in nb) and n < min(v for v in nb if v != n): kinds[yy][xx] = 'b'
            else: kinds[yy][xx] = 'y'
    # inside: whole years only, counted on from run to run; one space between years, a run too short for a year stays empty
    out, t, span = [], 0, y1 - y0 + 1
    for yy in range(rows):
        row, xx = [], 0
        while xx < cols:
            kd = kinds[yy][xx]
            if kd != 'y':
                row.append(('x', kd) if kd else (' ', ' ')); xx += 1; continue
            e = xx
            while e < cols and kinds[yy][e] == 'y': e += 1
            L = e - xx
            n = (L + 1) // 5  # years with one space between
            lead = (L - (5 * n - 1)) // 2 if n else L
            row += [(' ', ' ')] * lead
            for k in range(n):
                y = y0 + t % span; t += 1
                row += [(c, 'z' if y == y1 else 'y') for c in str(y)] + ([(' ', ' ')] if k < n - 1 else [])
            row += [(' ', ' ')] * (L - lead - max(0, 5 * n - 1))
            xx = e
        out.append(row)
    while out and all(c == ' ' for c, _ in out[-1]): out.pop()
    while out and all(c == ' ' for c, _ in out[0]): out.pop(0)
    return out


def html_pre(cols, cls='xmap', aspect=2.0):
    g = grid(cols, aspect)
    lines = []
    for row in g:
        s, cur, buf = '', None, ''
        for c, kd in row:
            if kd != cur:
                if buf: s += f'<i class="x{cur}">{html.escape(buf)}</i>' if cur != ' ' else buf
                cur, buf = kd, ''
            buf += c
        if buf and cur != ' ': s += f'<i class="x{cur}">{html.escape(buf)}</i>'
        lines.append(s.rstrip())
    return f'<pre class="{cls}" aria-hidden="true">' + '\n'.join(lines) + '</pre>', len(g)
