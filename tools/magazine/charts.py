"""Chart forms for .webwobble figures.

Writers enter every chart as the same bar markup (figure.chart > .bars > .br rows).
This module redraws each one in a form chosen for its data (time series, composition,
comparison, change between two points ...) as inline SVG, for web and print alike.
The data, caption and source line stay exactly as written; only the drawing changes.
The form of each figure is set in FORMS (art direction); figures not listed keep their bars.
"""
import re, math, html

K = '#111'
O = '#FF3D00'
FONT = "MagPx,Px,'Galmuri11',MagKR,Mj,sans-serif"
W = 600

# slug -> forms of its bar figures, in order of appearance (same order in ko and en)
FORMS = {
    # 12/12 new pieces (keep = leave the writer's bars as they are)
    'taste-part1': ['dot', 'line', 'keep'],
    'taste-part3': ['columns', 'dot'],
    'ip-state-obsession': ['treemap', 'stack', 'dot', 'columns', 'keep'],
    'digital-transition': ['slope', 'line', 'slope', 'waffle', 'dot'],
    'archetypes-zeitgeist-ai': ['dumbbell', 'line', 'matrix', 'dot', 'timeline'],
    'indie-distribution': ['squares', 'ring', 'dot', 'slope', 'columns', 'slope', 'columns'],
    'lee-government-culture-policy': ['line', 'columns', 'stack', 'line', 'treemap', 'ring'],
    'korean-arts-market': ['columns', 'dumbbell', 'dot', 'line', 'columns', 'treemap', 'line', 'dot', 'dot'],
    'venue-year': ['stack', 'ring'],
    'ai-era-institutions': ['dumbbell', 'dot'],
    'politics-without-politics': ['dot', 'columns', 'squares'],
    'short-form-meme-circulation': ['dot', 'columns', 'slope', 'dumbbell', 'squares', 'ring'],
    'platform-migration': ['slope', 'columns'],
    'mz-generation-jeonnam-gwangju': ['stack', 'dot', 'columns', 'columns', 'dot'],
    'internet-culture-jeonnam-gwangju': ['treemap', 'waffle', 'dot', 'stack'],
}
REF = re.compile(r'평균|average|mean|overall|인구|population', re.I)  # rows drawn as a reference line, not a mark


def _t(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', html.unescape(s))).strip()


def num(s):
    """'약 1,000' -> (1000, 1000); '1~3' -> (1, 3); '>50' -> (50, 50)"""
    s = _t(s).replace(',', '')
    xs = [float(x) for x in re.findall(r'\d+(?:\.\d+)?', s)]
    if not xs: return (0.0, 0.0)
    return (xs[0], xs[-1]) if '~' in s and len(xs) > 1 else (xs[0], xs[0])


def year(s):
    s = _t(s)
    m = re.search(r'(\d{4})\s*~\s*(\d{4})', s)
    if m: return (int(m.group(1)) + int(m.group(2))) / 2
    mn = re.search(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\.?\s+(\d{4})', s)
    if mn: return int(mn.group(2)) + 'JanFebMarAprMayJunJulAugSepOctNovDec'.index(mn.group(1)) / 36
    m = re.search(r'(\d{4})(?:\.(\d{1,2}))?', s)
    if not m: return None
    return int(m.group(1)) + ((int(m.group(2)) - 1) / 12 if m.group(2) else 0)


def fmt(v):
    return f'{v:,.0f}' if v >= 100 and v == int(v) else (f'{v:,.1f}'.rstrip('0').rstrip('.') if v != int(v) else f'{int(v):,}')


def tx(x, y, s, size=11, anchor='start', weight=400, fill=K, extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{fill}" style="font-family:{FONT}"{extra}>{s}</text>'


HATCH = f'<defs><pattern id="hx{{id}}" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="5" height="5" fill="#fff"/><line x1="0" y1="0" x2="0" y2="5" stroke="{K}" stroke-width="1.6"/></pattern></defs>'


def svg(body, h, uid, label):
    return (f'<svg class="cvs" viewBox="0 0 {W} {h:.0f}" role="img" aria-label="{label}" preserveAspectRatio="xMinYMin meet">'
            + HATCH.replace('{id}', uid) + body + '</svg>')


def ink(r, i=0): return O if r['hi'] else K


# ------------------------------------------------------------------ forms
def f_columns(rows, uid):
    n = len(rows); top, base = 22, 170
    mx = max(r['v'][1] for r in rows) or 1
    slot = (W - 20) / n; bw = min(44, slot * .56)
    out = [f'<line x1="0" y1="{base}" x2="{W}" y2="{base}" stroke="{K}" stroke-width="1"/>']
    for i, r in enumerate(rows):
        x = 10 + slot * i + (slot - bw) / 2
        h = (base - top) * r['v'][1] / mx
        plan = bool(re.search(r'안|plan|propos|draft|budget bill', r['l'], re.I))
        anyhi = any(x['hi'] for x in rows)
        fill = f'url(#hx{uid})' if plan else (O if r['hi'] or (not anyhi and i == n - 1) else K)
        out.append(f'<rect x="{x:.1f}" y="{base - h:.1f}" width="{bw:.1f}" height="{h:.1f}" fill="{fill}" stroke="{K}" stroke-width="{1 if plan else 0}"/>')
        out.append(tx(x + bw / 2, base - h - 6, r['b'], 10.5, 'middle', 700))
        out.append(tx(x + bw / 2, base + 16, r['l'], 10, 'middle'))
    return svg(''.join(out), base + 26, uid, ''), ''


def f_line(rows, uid):
    xs = [year(r['l']) for r in rows]
    if None in xs: xs = list(range(len(rows)))
    vs = [r['v'][0] for r in rows]
    lo, hi = min(vs), max(vs); pad = (hi - lo) * .18 or 1
    lo, hi = lo - pad, hi + pad
    x0, x1, y0, y1 = 30, W - 40, 170, 24
    X = lambda x: x0 + (x - xs[0]) / ((xs[-1] - xs[0]) or 1) * (x1 - x0)
    Y = lambda v: y0 - (v - lo) / (hi - lo) * (y0 - y1)
    pts = ' '.join(f'{X(x):.1f},{Y(v):.1f}' for x, v in zip(xs, vs))
    out = [f'<line x1="{x0}" y1="{y0 + 8}" x2="{x1}" y2="{y0 + 8}" stroke="{K}" stroke-width="1"/>',
           f'<polyline points="{pts}" fill="none" stroke="{K}" stroke-width="2" stroke-linejoin="round"/>']
    imax, imin = vs.index(max(vs)), vs.index(min(vs)); lastx = [-99]
    for i, (x, v, r) in enumerate(zip(xs, vs, rows)):
        last = i == len(rows) - 1
        c = O if last or r['hi'] else K
        out.append(f'<circle cx="{X(x):.1f}" cy="{Y(v):.1f}" r="{4.5 if last else 3.2}" fill="{c}" stroke="#fff" stroke-width="1.5"/>')
        if i in (0, imax, imin) or last or len(rows) <= 5:
            out.append(tx(X(x), Y(v) - 9, r['b'], 10.5, 'middle', 700, c))
        out.append(f'<line x1="{X(x):.1f}" y1="{y0 + 8}" x2="{X(x):.1f}" y2="{y0 + 12}" stroke="{K}"/>')
        if i in (0, len(rows) - 1) or (X(x) - lastx[0] > 46 and X(xs[-1]) - X(x) > 46):
            out.append(tx(X(x), y0 + 25, r['l'], 9.5, 'middle')); lastx[0] = X(x)
    return svg(''.join(out), y0 + 32, uid, ''), ''


def split_last(label):
    m = re.match(r'(.*\S)\s+(\S+)$', label)
    return (m.group(1).rstrip(','), m.group(2)) if m else ('', label)


def f_slope(rows, uid):
    groups = {}
    for r in rows:
        s, per = split_last(r['l']); groups.setdefault(s, []).append((per, r))
    pers = []
    for g in groups.values():
        for per, _ in g:
            if per not in pers: pers.append(per)
    if len(pers) != 2: return f_columns(rows, uid)
    vmax = max(r['v'][1] for r in rows); vmin = min(r['v'][0] for r in rows)
    lo = 0
    x0, x1, y0, y1 = 190, 430, 182, 28
    Y = lambda v: y0 - (v - lo) / ((vmax - lo) or 1) * (y0 - y1)
    out = [tx(x0, 14, pers[0], 10, 'middle', 700), tx(x1, 14, pers[1], 10, 'middle', 700),
           f'<line x1="{x0}" y1="{y1 - 6}" x2="{x0}" y2="{y0}" stroke="{K}" stroke-width=".8"/>',
           f'<line x1="{x1}" y1="{y1 - 6}" x2="{x1}" y2="{y0}" stroke="{K}" stroke-width=".8"/>']
    for gi, (s, g) in enumerate(groups.items()):
        d = dict(g)
        a, b = d.get(pers[0]), d.get(pers[1])
        if not (a and b): continue
        c = O if gi == len(groups) - 1 else K
        ya, yb = Y(sum(a['v']) / 2), Y(sum(b['v']) / 2)
        out.append(f'<line x1="{x0}" y1="{ya:.1f}" x2="{x1}" y2="{yb:.1f}" stroke="{c}" stroke-width="2.4"/>')
        for x, r, yy, side in ((x0, a, ya, 'end'), (x1, b, yb, 'start')):
            if r['v'][0] != r['v'][1]:
                out.append(f'<line x1="{x}" y1="{Y(r["v"][0]):.1f}" x2="{x}" y2="{Y(r["v"][1]):.1f}" stroke="{c}" stroke-width="7" stroke-linecap="round" opacity=".9"/>')
            else:
                out.append(f'<circle cx="{x}" cy="{yy:.1f}" r="4.5" fill="{c}" stroke="#fff" stroke-width="1.5"/>')
            dx = -12 if side == 'end' else 12
            out.append(tx(x + dx, yy + 4, r['b'], 11, side, 700, c))
        if s:
            out.append(tx(x0 - 58, ya + 4, s, 10.5, 'end', 400, c))
    return svg(''.join(out), y0 + 10, uid, ''), ''


def f_dot(rows, uid):
    marks = [r for r in rows if not REF.search(r['l'])]
    refs = [r for r in rows if REF.search(r['l'])]
    pct = all(r['v'][1] <= 100 for r in rows) and '%' in rows[0].get('cap', '')
    mx = 100 if pct else max(r['v'][1] for r in rows) * 1.08
    mn = 0
    if not pct and min(r['v'][0] for r in rows) > mx * .6:
        mn = math.floor(min(r['v'][0] for r in rows) * .9 / 10) * 10
    x0, x1, rh, top = 170, W - 50, 22, 10
    X = lambda v: x0 + (v - mn) / (mx - mn) * (x1 - x0)
    h = top + rh * len(marks) + 26
    out = []
    for i, r in enumerate(marks):
        y = top + rh * i + rh / 2
        c = ink(r)
        out.append(tx(x0 - 10, y + 4, r['l'], 10.5, 'end'))
        out.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="{K}" stroke-width=".4" stroke-dasharray="1 3"/>')
        if mn == 0: out.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{X(r["v"][0]):.1f}" y2="{y:.1f}" stroke="{c}" stroke-width="1.4"/>')
        out.append(f'<circle cx="{X(r["v"][0]):.1f}" cy="{y:.1f}" r="5.5" fill="{c}"/>')
        out.append(tx(X(r['v'][0]) + 10, y + 4, r['b'], 10.5, 'start', 700, c))
    for r in refs:
        x = X(r['v'][0])
        out.append(f'<line x1="{x:.1f}" y1="{top - 4}" x2="{x:.1f}" y2="{h - 22}" stroke="{O}" stroke-width="1.2" stroke-dasharray="4 3"/>')
        out.append(tx(x, h - 8, f"{r['l']} {r['b']}", 10, 'middle', 700, O))
    out.append(f'<line x1="{x0}" y1="{h - 24}" x2="{x1}" y2="{h - 24}" stroke="{K}" stroke-width=".8"/>')
    out.append(tx(x0, h - 8 if not refs else h - 24 + 12, fmt(mn), 9, 'start'))
    if not refs: out.append(tx(x1, h - 8, fmt(mx if pct else max(r['v'][1] for r in rows)), 9, 'end'))
    return svg(''.join(out), h, uid, ''), ''


def f_dumbbell(rows, uid):
    pairs = []
    if all(re.search(r'\(\D*\d{4}\D*?([\d.,]+)\)', r['l']) for r in rows):  # "도서관 (2006년 12)" = 30
        for r in rows:
            m = re.search(r'^(.*?)\s*\((\D*?(\d{4})\D*?)([\d.,]+)\)', r['l'])
            pairs.append((m.group(1), (m.group(3), float(m.group(4).replace(',', '')), m.group(4)), (None, r['v'][0], r['b'])))
        meas = (pairs[0][1][0], '')
    else:
        for i in range(0, len(rows) - 1, 2):
            a, b = rows[i], rows[i + 1]
            ca, ma = split_last(a['l']); cb, mb = split_last(b['l'])
            pairs.append((ca if ca == cb else f'{ca}', (ma, a['v'][0], a['b']), (mb, b['v'][0], b['b'])))
        meas = None
    mx = max(max(p[1][1], p[2][1]) for p in pairs) * 1.06
    x0, x1, rh, top = 170, W - 110, 30, 26
    X = lambda v: x0 + v / mx * (x1 - x0)
    out = []
    if meas:
        out.append(f'<circle cx="{x0 + 6}" cy="10" r="4.5" fill="#fff" stroke="{K}" stroke-width="1.6"/>' + tx(x0 + 16, 14, meas[0], 10))
        out.append(f'<circle cx="{x0 + 76}" cy="10" r="4.5" fill="{O}"/>' + tx(x0 + 86, 14, '2024' if pairs[0][1][0] == '2006' else '', 10))
    for i, (cat, a, b) in enumerate(pairs):
        y = top + rh * i + rh / 2
        out.append(tx(x0 - 10, y + 4, cat, 10.5, 'end'))
        out.append(f'<line x1="{X(a[1]):.1f}" y1="{y}" x2="{X(b[1]):.1f}" y2="{y}" stroke="{K}" stroke-width="2"/>')
        out.append(f'<circle cx="{X(a[1]):.1f}" cy="{y}" r="5" fill="#fff" stroke="{K}" stroke-width="1.8"/>')
        out.append(f'<circle cx="{X(b[1]):.1f}" cy="{y}" r="5.5" fill="{O}"/>')
        left, right = (a, b) if a[1] <= b[1] else (b, a)
        la = f'{left[0]} {left[2]}' if left[0] and not meas else left[2]
        ra = f'{right[0]} {right[2]}' if right[0] and not meas else right[2]
        out.append(tx(X(left[1]) - 10, y - 8, la, 9.5, 'end' if X(left[1]) - x0 > 60 else 'start', 700))
        out.append(tx(X(right[1]) + 10, y + 4, ra, 10, 'start', 700, O if right is b else K))
    h = top + rh * len(pairs) + 8
    return svg(''.join(out), h, uid, ''), ''


def f_stack(rows, uid):
    tot = sum(r['v'][0] for r in rows) or 1
    x, y, bh = 0, 8, 44
    fills = [K, O, f'url(#hx{uid})', '#fff']
    out, leg = [], []
    for i, r in enumerate(rows):
        w = W * r['v'][0] / tot
        f = fills[i % 4]
        out.append(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{bh}" fill="{f}" stroke="{K}" stroke-width="1"/>')
        if w > 70:
            out.append(tx(x + 6, y + bh - 8, r['b'], 12, 'start', 700, '#fff' if f in (K, O) else K))
        out.append(f'<line x1="{x + 1:.1f}" y1="{y + bh}" x2="{x + 1:.1f}" y2="{y + bh + 14 + 15 * i}" stroke="{K}" stroke-width=".8"/>')
        rt = x > W * .72
        out.append(tx(x + (w - 4 if rt else 6), y + bh + 18 + 15 * i, f"{r['l']}  {r['b']}" if w <= 70 else r['l'], 10.5, 'end' if rt else 'start', 400))
        if rt: out[-2] = out[-2].replace(f'x1="{x + 1:.1f}"', f'x1="{x + w - 1:.1f}"').replace(f'x2="{x + 1:.1f}"', f'x2="{x + w - 1:.1f}"')
        x += w
    return svg(''.join(out), y + bh + 26 + 15 * len(rows), uid, ''), ''


def f_treemap(rows, uid):
    items = sorted(rows, key=lambda r: -r['v'][0])
    H = 230
    rects = []

    def split(its, x, y, w, h):
        if not its: return
        if len(its) == 1: rects.append((its[0], x, y, w, h)); return
        tot = sum(r['v'][0] for r in its); acc, k = 0, 0
        while k < len(its) - 1 and acc + its[k]['v'][0] < tot / 2: acc += its[k]['v'][0]; k += 1
        k = max(k, 1); a = its[:k]; b = its[k:]; fa = sum(r['v'][0] for r in a) / tot
        if w >= h: split(a, x, y, w * fa, h); split(b, x + w * fa, y, w * (1 - fa), h)
        else: split(a, x, y, w, h * fa); split(b, x, y + h * fa, w, h * (1 - fa))
    split(items, 0, 0, W, H)
    fills = [O, K, '#fff', f'url(#hx{uid})']
    out = []; small = []
    anyhi = any(r['hi'] for r, *_ in rects); j = 0
    for i, (r, x, y, w, h) in enumerate(rects):
        if anyhi:  # the article's highlighted value takes the spot colour, the rest go black, white, hatched
            if r['hi']: f = O
            else: f = fills[1 + min(j, 2)]; j += 1
        else:
            f = fills[min(i, 3)]
        out.append(f'<rect x="{x + 1:.1f}" y="{y + 1:.1f}" width="{max(w - 2, 0):.1f}" height="{max(h - 2, 0):.1f}" fill="{f}" stroke="{K}" stroke-width="1"/>')
        c = '#fff' if f in (K, O) else K
        if w > 92 and h > 36:
            out.append(tx(x + 8, y + 19, r['l'], 11, 'start', 400, c))
            out.append(tx(x + 8, y + 36, r['b'], 13 if w > 200 else 11, 'start', 700, c))
        else:
            small.append(r)
            out.append(f'<circle cx="{x + w / 2:.1f}" cy="{y + h / 2:.1f}" r="8" fill="#fff" stroke="{K}" stroke-width=".6"/>')
            out.append(tx(x + w / 2, y + h / 2 + 3.5, str(len(small)), 9, 'middle', 700, K))
    if small:
        out.append(tx(0, H + 18, '   '.join(f'({k + 1}) {r["l"]} {r["b"]}' for k, r in enumerate(small)), 10))
    return svg(''.join(out), H + (26 if small else 4), uid, ''), ''


def f_waffle(rows, uid):
    n = len(rows); cell, gap = 9, 2.4; side = 10 * (cell + gap)
    slot = W / n; out = []
    for i, r in enumerate(rows):
        x0 = slot * i + (slot - side) / 2; y0 = 6
        k = round(r['v'][0])
        for j in range(100):
            cx, cy = x0 + (j % 10) * (cell + gap), y0 + (9 - j // 10) * (cell + gap)
            on = j < k
            out.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cell}" height="{cell}" fill="{(O if r["hi"] else K) if on else "#fff"}" stroke="{K}" stroke-width="{0 if on else .6}"/>')
        out.append(tx(x0 + side / 2, y0 + side + 18, r['b'], 13, 'middle', 700, O if r['hi'] else K))
        out.append(tx(x0 + side / 2, y0 + side + 34, r['l'], 10, 'middle'))
    return svg(''.join(out), side + 50, uid, ''), ''


def f_ring(rows, uid):
    n = len(rows); slot = W / n; R, sw = 44, 14; out = []
    for i, r in enumerate(rows):
        cx, cy = slot * i + slot / 2, 62
        v = min(r['v'][0], 100) / 100
        out.append(f'<circle cx="{cx:.1f}" cy="{cy}" r="{R}" fill="none" stroke="{K}" stroke-width=".8"/>')
        a = 2 * math.pi * v
        x2, y2 = cx + R * math.sin(a), cy - R * math.cos(a)
        large = 1 if v > .5 else 0
        out.append(f'<path d="M{cx:.1f},{cy - R:.1f} A{R},{R} 0 {large} 1 {x2:.1f},{y2:.1f}" fill="none" stroke="{O if r["hi"] or i == n - 1 else K}" stroke-width="{sw}"/>')
        out.append(tx(cx, cy + 5, r['b'], 15, 'middle', 700))
        out.append(tx(cx, cy + R + 28, r['l'], 10.5, 'middle'))
    return svg(''.join(out), 62 + R + 36, uid, ''), ''


def f_squares(rows, uid):
    mx = max(r['v'][0] for r in rows); S = 130; out = []; x = 20
    for i, r in enumerate(rows):
        s = S * math.sqrt(r['v'][0] / mx)
        f = O if i == 0 else K
        out.append(f'<rect x="{x:.1f}" y="{10 + S - s:.1f}" width="{s:.1f}" height="{s:.1f}" fill="{f}"/>')
        out.append(tx(x, S + 30, r['l'], 10.5))
        out.append(tx(x, S + 46, r['b'], 13, 'start', 700, f))
        x += s + 40
    return svg(''.join(out), S + 54, uid, ''), ''


def f_timeline(rows, uid):
    mx = max(r['v'][0] for r in rows) or 1
    x0, x1, y = 30, W - 60, 80
    X = lambda v: x0 + v / mx * (x1 - x0)
    out = [f'<line x1="{x0}" y1="{y}" x2="{x1 + 20}" y2="{y}" stroke="{K}" stroke-width="1.6"/>']
    for d in range(0, int(mx) + 1, 30):
        out.append(f'<line x1="{X(d):.1f}" y1="{y - 3}" x2="{X(d):.1f}" y2="{y + 3}" stroke="{K}" stroke-width=".6"/>')
    for i, r in enumerate(rows):
        x = X(r['v'][0]); up = i % 2 == 0
        c = O if i == 0 or r['hi'] else K
        out.append(f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y - 34 if up else y + 34}" stroke="{c}" stroke-width="1.2"/>')
        out.append(f'<circle cx="{x:.1f}" cy="{y}" r="5" fill="{c}"/>')
        ty = y - 40 if up else y + 64
        out.append(tx(x, ty - 13, r['l'], 10.5, 'middle', 700, c))
        out.append(tx(x, ty, r['b'], 10, 'middle'))
    return svg(''.join(out), y + 72, uid, ''), ''


def f_matrix(rows, uid):
    rl, cl = [], []
    cells = {}
    for r in rows:
        p = [x.strip() for x in re.split(r'·|,', r['l'])]
        a, b = (p[0], p[-1]) if len(p) > 1 else (r['l'], '')
        if a not in rl: rl.append(a)
        if b not in cl: cl.append(b)
        cells[(a, b)] = r
    mx = max(r['v'][0] for r in rows); S = 90; x0, y0 = 130, 26
    out = []
    for j, c in enumerate(cl): out.append(tx(x0 + S * j + S / 2, 14, c, 10.5, 'middle', 700))
    for i, rr in enumerate(rl):
        out.append(tx(x0 - 12, y0 + S * i + S / 2 + 4, rr, 10.5, 'end', 700))
        for j, c in enumerate(cl):
            r = cells.get((rr, c))
            out.append(f'<rect x="{x0 + S * j:.1f}" y="{y0 + S * i:.1f}" width="{S}" height="{S}" fill="none" stroke="{K}" stroke-width=".6"/>')
            if not r: continue
            s = (S - 40) * math.sqrt(r['v'][0] / mx)
            bx, by = x0 + S * j + 8, y0 + S * i + S - 8
            out.append(f'<rect x="{bx:.1f}" y="{by - s:.1f}" width="{s:.1f}" height="{s:.1f}" fill="{O if r["hi"] else K}"/>')
            out.append(tx(bx + s + 5, by, r['b'], 11, 'start', 700, O if r['hi'] else K))
    return svg(''.join(out), y0 + S * len(rl) + 6, uid, ''), ''


DRAW = dict(columns=f_columns, line=f_line, slope=f_slope, dot=f_dot, dumbbell=f_dumbbell, stack=f_stack,
            treemap=f_treemap, waffle=f_waffle, ring=f_ring, squares=f_squares, timeline=f_timeline, matrix=f_matrix)


def rows_of(bars, cap):
    out = []
    for m in re.finditer(r'<div class="br( hi)?">\s*<span class="bl">(.*?)</span>.*?<b>(.*?)</b>\s*</div>', bars, re.S):
        out.append(dict(hi=bool(m.group(1)), l=_t(m.group(2)), b=_t(m.group(3)), v=num(m.group(3)), cap=cap))
    return out


def reform(h, slug):
    forms = FORMS.get(slug)
    if not forms: return h
    k = [0]

    def _fig(m):
        whole = m.group(0)
        if 'class="bars"' not in whole: return whole
        i = k[0]; k[0] += 1
        if i >= len(forms): return whole
        bm = re.search(r'<div class="bars"([^>]*)>(.*?)</div>\s*(?=<p class="src"|</figure>)', whole, re.S)
        if not bm: return whole
        cap = _t(re.search(r'<figcaption>(.*?)</figcaption>', whole, re.S).group(1)) if '<figcaption>' in whole else ''
        rows = rows_of(bm.group(2), cap)
        if len(rows) < 2: return whole
        al = re.search(r'aria-label="([^"]*)"', bm.group(1))
        try:
            s, _ = DRAW[forms[i]](rows, f'{slug[:6]}{i}')
        except Exception:
            return whole
        s = s.replace('aria-label=""', f'aria-label="{al.group(1) if al else html.escape(cap)}"')
        tail = whole[bm.end():]
        tail = re.sub(r'\s*막대 길이는(?:[^.]|\.(?=\d))*?(?:한다|그렸다)\.', '', tail)
        tail = re.sub(r'\s*Bars? (?:length )?(?:is |are )?(?:scaled to|ends? at|end at)(?:[^.]|\.(?=\d))*\.', '', tail)
        if forms[i] != 'columns': tail = tail.replace('강조한 막대', '강조한 값').replace('highlighted bar', 'highlighted value')
        new = whole[:bm.start()] + f'<div class="wwc wwc-{forms[i]}">{s}</div>' + tail
        return new.replace('<figure class="chart"', f'<figure class="chart cvf"', 1)
    return re.sub(r'<figure class="chart"[^>]*>.*?</figure>', _fig, h, flags=re.S)


# ------------------------------------------------------------------ figures drawn from an article's own tables
# (art direction, quality audit 12/12: every piece gets at least one chart; values are the table's, unchanged)
def _cells(tbl):
    rows = []
    for tr in re.findall(r'<tr>(.*?)</tr>', tbl, re.S):
        rows.append([_t(c) for c in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', tr, re.S)])
    return rows


def _fig(no, cap, body, h, uid, label, src, ko):
    lab = f'그림 {no}' if ko else f'Figure {no}'
    return (f'<figure class="chart cvf" id="figx{no}"><figcaption><b>{lab}</b> {cap}</figcaption>'
            f'<div class="wwc">{svg(body, h, uid, label)}</div><p class="src">{src}</p></figure>')


def x_timeline(h, ko):
    """25: every entry of the two tables as a dot on one time axis, a row per field."""
    rows = []
    for tbl in re.findall(r'<table>.*?</table>', h, re.S):
        for r in _cells(tbl)[1:]:
            m = re.match(r'(\d{4})\.(\d{1,2})\.(\d{1,2})', r[0]) if r else None
            if m and len(r) > 1: rows.append((int(m.group(1)) + (int(m.group(2)) - 1) / 12 + (int(m.group(3)) - 1) / 365, r[1]))
    if len(rows) < 5: return h
    fields = []
    for _, f in rows:
        if f not in fields: fields.append(f)
    L, R, top, rh = 110, W - 12, 26, 22
    x = lambda t: L + (R - L) * (t - 2025) / 2
    b = [tx(L, 14, '2025', 10, weight=700), tx((L + R) / 2, 14, '2026', 10, weight=700),
         f'<line x1="{(L + R) / 2:.1f}" y1="18" x2="{(L + R) / 2:.1f}" y2="{top + rh * len(fields):.0f}" stroke="{K}" stroke-width=".6"/>']
    for q in range(1, 8):
        if q != 4: b.append(f'<line x1="{L + (R - L) * q / 8:.1f}" y1="20" x2="{L + (R - L) * q / 8:.1f}" y2="{top + rh * len(fields):.0f}" stroke="{K}" stroke-width=".3" stroke-dasharray="1 3"/>')
    for k, f in enumerate(fields):
        y = top + rh * k + rh / 2
        b.append(tx(L - 8, y + 4, html.escape(f), 10.5, 'end'))
        b.append(f'<line x1="{L}" y1="{y:.1f}" x2="{R}" y2="{y:.1f}" stroke="{K}" stroke-width=".4"/>')
        for t, ff in rows:
            if ff == f:
                hi = f in ('예산', 'Budget')
                b.append(f'<circle cx="{x(t):.1f}" cy="{y:.1f}" r="4.2" fill="{O if hi else K}" stroke="#fff" stroke-width="1"/>')
    H = top + rh * len(fields) + 8
    cap = '분야별로 본 항목 35개, 2025~2026' if ko else 'The 35 entries by field, 2025–2026'
    src = ('자료: 이 연표의 표. 점 하나가 항목 하나이고, 주황은 예산 항목이다. 세로 점선은 분기.' if ko else
           'Source: the tables of this timeline. One dot is one entry; budget entries are orange. Dotted lines mark quarters.')
    fig = _fig(1, cap.replace('35', str(len(rows))), ''.join(b), H, 'x25t', cap, src, ko)
    k = h.find('<h2')
    k2 = h.find('<h2', k + 1)  # after the reading guide, before the first year
    return h[:k2] + fig + h[k2:] if k2 > 0 else h


def x_payout(h, ko):
    """55: table 1 as two stacked bars, 13,000 won each, the small act in orange."""
    m = re.search(r'<p class="tcap" id="tab1">.*?</p>\s*(?:<div class="tw">)?<table>.*?</table>(?:</div>)?', h, re.S)
    if not m: return h
    rows = _cells(re.search(r'<table>.*?</table>', m.group(0), re.S).group(0))
    head, data = rows[0], rows[1:]
    L, R, bh = 120, W - 12, 34
    b = []
    for k, r in enumerate(data):
        y = 18 + k * (bh + 34)
        s, i, tot = num(r[1])[0], num(r[2])[0], num(r[3])[0]
        ws = (R - L) * s / tot
        b.append(tx(L - 8, y + bh / 2 + 4, html.escape(r[0]), 11, 'end', 700))
        b.append(f'<rect x="{L}" y="{y}" width="{ws:.1f}" height="{bh}" fill="{K}"/>')
        b.append(f'<rect x="{L + ws + 1:.1f}" y="{y}" width="{max(R - L - ws - 1, 1.5):.1f}" height="{bh}" fill="{O}"/>')
        b.append(tx(L + 6, y + bh / 2 + 4, f'{html.escape(head[1])} {r[1]}', 10.5, fill='#fff'))
        lx = L + ws + 6 if R - L - ws > 120 else R
        b.append(tx(lx, y + bh + 14, f'{html.escape(head[2])} {r[2]}', 10.5, 'start' if lx < R else 'end', 700, O))
    H = 18 + len(data) * (bh + 34)
    cap = '같은 두 구독자의 13,000원이 나뉘는 모양 (원)' if ko else 'How the same two subscribers\' 13,000 won is split (won)'
    src = '자료: 표 1(가상의 예).' if ko else 'Source: Table 1 (a hypothetical example).'
    fig = _fig(1, cap, ''.join(b), H, 'x55p', cap, src, ko)
    return h[:m.end()] + fig + h[m.end():]


def x_names(h, ko):
    """00: the three names on one time axis, from tables 2 and 3 and the text (1986.11.1, 1995.1.1, 2026.7.1)."""
    m = re.search(r'<p class="tcap" id="tab2">.*?</p>\s*(?:<div class="tw">)?<table>.*?</table>(?:</div>)?', h, re.S)
    if not m: return h
    spans = ([('광주직할시', 1986 + 10 / 12, 1995, K), ('광주광역시', 1995, 2026.5, O), ('전남광주통합특별시', 2026.5, 2027, K)] if ko else
             [('Gwangju Directly Governed City', 1986 + 10 / 12, 1995, K), ('Gwangju Metropolitan City', 1995, 2026.5, O), ('Jeonnam-Gwangju Special City', 2026.5, 2027, K)])
    L, R = 16, W - 16
    x = lambda t: L + (R - L) * (t - 1986) / (2027 - 1986)
    b = []
    for k, (n, a, e, c) in enumerate(spans):
        y = 14 + k * 40
        b.append(f'<rect x="{x(a):.1f}" y="{y}" width="{max(x(e) - x(a) - 1, 3):.1f}" height="16" fill="{c}"/>')
        ax = x(a) if k < 2 else x(e)
        b.append(tx(ax, y + 30, html.escape(n), 10.5, 'start' if k < 2 else 'end', 700, c))
    for yv, lab in ((1986 + 10 / 12, '1986.11.1'), (1995, '1995.1.1'), (2026.5, '2026.7.1')):
        b.append(f'<line x1="{x(yv):.1f}" y1="8" x2="{x(yv):.1f}" y2="128" stroke="{K}" stroke-width=".4" stroke-dasharray="2 2"/>')
        b.append(tx(x(yv), 142, lab, 10, 'middle' if yv < 2020 else 'end'))
    H = 150
    cap = '광주의 이름이 바뀐 날' if ko else 'The days Gwangju\'s name changed'
    src = ('자료: 표 2, 표 3과 본문. 광주광역시는 1995년 1월 1일부터 2026년 6월 30일까지 쓰였다.' if ko else
           'Source: Tables 2 and 3 and the text. Gwangju Metropolitan City was in use from 1 January 1995 to 30 June 2026.')
    fig = _fig(1, cap, ''.join(b), H, 'x00n', cap, src, ko)
    return h[:m.end()] + fig + h[m.end():]


EXTRA = {'record-timeline-2025-2026': x_timeline, 'streaming-payouts': x_payout, 'gwangju-names': x_names}


def extra(h, slug):
    f = EXTRA.get(slug)
    if not f: return h
    ko = bool(re.search(r'[가-힣]', re.sub(r'<[^>]+>', '', h)[:400]))
    try:
        return f(h, ko)
    except Exception:
        return h


def x_diverge(h, ko):
    """45: table 6 as a diverging bar chart, rows given in per cent only (rows in %p are a different unit and left out)."""
    m = re.search(r'<p class="tcap" id="tab6">.*?</p>\s*(?:<div class="tw">)?<table>.*?</table>(?:</div>)?', h, re.S)
    if not m: return h
    rows = []
    for r in _cells(re.search(r'<table>.*?</table>', m.group(0), re.S).group(0))[1:]:
        mm = re.match(r'([+\-−]?\d+(?:\.\d+)?)%$', r[3].replace(' ', ''))
        if mm: rows.append((f'{r[0]} · {r[1]}', float(mm.group(1).replace('−', '-'))))
    if len(rows) < 3: return h
    mn, mx = min(0, min(v for _, v in rows)), max(0, max(v for _, v in rows))
    L, R, rh = 230, W - 50, 22
    sc = (R - L) / (mx - mn)
    z = L - mn * sc
    b = [f'<line x1="{z:.1f}" y1="4" x2="{z:.1f}" y2="{8 + rh * len(rows):.0f}" stroke="{K}" stroke-width=".8"/>']
    for k, (lab, v) in enumerate(rows):
        y = 8 + k * rh
        x0, w = (z, v * sc) if v >= 0 else (z + v * sc, -v * sc)
        b.append(tx(L - 10, y + 12, html.escape(lab), 10.5, 'end'))
        b.append(f'<rect x="{x0:.1f}" y="{y + 3}" width="{max(w, 1.5):.1f}" height="{rh - 8}" fill="{K if v >= 0 else O}"/>')
        b.append(tx(z + v * sc + 5 if v >= 0 else z + 5, y + 12, f'{v:+.1f}'.replace('-', '−'), 10.5, 'start', 700, K if v >= 0 else O))
    H = 14 + rh * len(rows)
    cap = '2025년 부문별 전년 대비 증감률 (%)' if ko else 'Change on the previous year by sector, 2025 (%)'
    src = ('자료: 표 6. 단위가 %p인 행(관람률, 독서율)은 뺐다. 정의가 다른 숫자라 방향만 견준다.' if ko else
           'Source: Table 6. Rows in percentage points (attendance, reading) are left out. The figures are defined differently; compare direction only.')
    fig = _fig(9, cap, ''.join(b), H, 'x45d', cap, src, ko)
    return h[:m.end()] + fig + h[m.end():]


EXTRA['korean-arts-market'] = x_diverge


def x_gantt(h, ko):
    """77: table 1's first record and activity rows as one bar per band (active years); breaks left open."""
    m = re.search(r'<p class="tcap" id="tab1">.*?</p>\s*(?:<div class="tw">)?<table>.*?</table>(?:</div>)?', h, re.S)
    if not m: return h
    # spans read from table 1 (first record, activity); open end = still active in 2026
    spans = [((1989 + 7 / 12, 1992),), ((1991 + 4 / 12, 1999 + 2 / 12), (2005, 2026.95)), ((2001, 2007), (2012, 2026.95))]
    names = ['플리퍼스 기타', '피쉬만즈', '폴라리스'] if ko else ["Flipper's Guitar", 'Fishmans', 'Polaris']
    L, R, rh = 110, W - 14, 34
    x = lambda t: L + (R - L) * (t - 1988) / (2027 - 1988)
    b = []
    for yv in (1990, 2000, 2010, 2020):
        b.append(f'<line x1="{x(yv):.1f}" y1="6" x2="{x(yv):.1f}" y2="{12 + rh * 3:.0f}" stroke="{K}" stroke-width=".3" stroke-dasharray="1 3"/>')
        b.append(tx(x(yv), 26 + rh * 3, str(yv), 10, 'middle'))
    for k, (nm, sp) in enumerate(zip(names, spans)):
        y = 8 + k * rh
        b.append(tx(L - 8, y + 15, html.escape(nm), 11, 'end', 700, O if k == 1 else K))
        for a, e in sp:
            b.append(f'<rect x="{x(a):.1f}" y="{y + 4}" width="{x(e) - x(a):.1f}" height="16" fill="{O if k == 1 else K}"/>')
    H = 34 + rh * 3
    cap = '세 팀의 활동 기간' if ko else 'When the three bands were active'
    src = ('자료: 표 1. 첫 음반에서 활동 중단까지를 칠했고, 끊긴 구간은 비웠다. 플리퍼스 기타는 1991년 말까지로 그렸다.' if ko else
           'Source: Table 1. Bars run from the first record to the end of activity; gaps are left open. Flipper\'s Guitar is drawn to the end of 1991.')
    fig = _fig(1, cap, ''.join(b), H, 'x77g', cap, src, ko)
    return h[:m.end()] + fig + h[m.end():]


HYUKOH = [('Godspeed!', 287), ('losing day', 382), ('ICICIC', 275), ('KoK', 507), ('Weight of Denial', 278), ('wet book', 280), ('Loading...', 140),
          ('so long', 379), ('Janga', 253), ('Urn', 243), ('big nothing', 503), ('monoamine', 293), ('Fragment of Flashbacks', 338), ('Fighting!Durian', 245)]


def x_tracks(h, ko):
    """91: the fourteen track lengths given in the text, as columns; over 8 minutes in orange."""
    k = h.find('<h2', h.find('<h2') + 1)
    k = h.find('<h2', k + 1) if k > 0 else -1
    k = h.find('<h2', k + 1) if k > 0 else -1  # the fourth chapter (the running order)
    if k < 0: return h
    L, R, top, ch = 24, W - 8, 16, 150
    cw = (R - L) / len(HYUKOH)
    b = [f'<line x1="{L}" y1="{top + ch}" x2="{R}" y2="{top + ch}" stroke="{K}" stroke-width=".8"/>']
    for mm in (2, 4, 6, 8):
        y = top + ch - ch * mm * 60 / 540
        b.append(f'<line x1="{L}" y1="{y:.1f}" x2="{R}" y2="{y:.1f}" stroke="{K}" stroke-width=".3" stroke-dasharray="1 3"/>')
        b.append(tx(L - 4, y + 3, f'{mm}', 9, 'end'))
    for i, (n, s) in enumerate(HYUKOH):
        hgt = ch * s / 540
        c = O if s > 480 else K
        x0 = L + i * cw + 4
        b.append(f'<rect x="{x0:.1f}" y="{top + ch - hgt:.1f}" width="{cw - 8:.1f}" height="{hgt:.1f}" fill="{c}"/>')
        b.append(tx(x0 + (cw - 8) / 2, top + ch + 14, f'{i + 1}', 10, 'middle', 700 if s > 480 else 400, c))
        if s > 480: b.append(tx(x0 + (cw - 8) / 2, top + ch - hgt - 5, f'{s // 60}:{s % 60:02d}', 10, 'middle', 700, O))
    H = top + ch + 22
    cap = '〈33〉 열네 곡의 길이 (분)' if ko else 'The fourteen tracks of 33, by length (minutes)'
    src = ('자료: 본문 「열네 곡의 배치」의 곡 길이. 모두 73분이고, 8분이 넘는 4번과 11번은 주황이다.' if ko else
           'Source: track lengths in the running-order section of the text. 73 minutes in all; tracks 4 and 11, over 8 minutes, in orange.')
    fig = _fig(1, cap, ''.join(b), H, 'x91t', cap, src, ko)
    e = h.find('</p>', h.find('</h2>', k)) + 4  # after the section's first paragraph, where the lengths are listed
    return h[:e] + fig + h[e:]


EXTRA['shibuya-kei-edge'] = x_gantt
EXTRA['hyukoh-33'] = x_tracks


def _after_para(h, *needles):
    for nd in needles:
        k = h.find(nd)
        if k >= 0:
            e = h.find('</p>', k)
            if e >= 0: return e + 4
    return -1


def x_tweets(h, ko):
    """60: share of tweets no longer visible after an hour, a day, a week, a month (Pew, text), as a rising step."""
    e = _after_para(h, '한 시간 안에 1%', 'within an hour')
    if e < 0: return h
    pts = [('1시간' if ko else '1 hour', 1), ('하루' if ko else '1 day', 3), ('1주' if ko else '1 week', 10), ('1달' if ko else '1 month', 15)]
    L, R, top, ch = 30, W - 20, 18, 140
    cw = (R - L) / len(pts)
    b = [f'<line x1="{L}" y1="{top + ch}" x2="{R}" y2="{top + ch}" stroke="{K}" stroke-width=".8"/>']
    py = None
    for i, (lab, v) in enumerate(pts):
        y = top + ch - ch * v / 18
        x0, x1 = L + i * cw, L + (i + 1) * cw
        if py is not None: b.append(f'<line x1="{x0:.1f}" y1="{py:.1f}" x2="{x0:.1f}" y2="{y:.1f}" stroke="{K}" stroke-width="2"/>')
        b.append(f'<line x1="{x0:.1f}" y1="{y:.1f}" x2="{x1:.1f}" y2="{y:.1f}" stroke="{O if i == 3 else K}" stroke-width="2.4"/>')
        b.append(f'<rect x="{x0:.1f}" y="{y:.1f}" width="{cw:.1f}" height="{top + ch - y:.1f}" fill="url(#hxx60s)" opacity=".5"/>')
        b.append(tx((x0 + x1) / 2, y - 6, f'{v}%', 12, 'middle', 700, O if i == 3 else K))
        b.append(tx((x0 + x1) / 2, top + ch + 15, lab, 10.5, 'middle'))
        py = y
    H = top + ch + 22
    cap = '올린 뒤 사라진 트윗의 누적 비율 (%)' if ko else 'Share of tweets gone, by time since posting (%)'
    src = ('자료: 퓨 리서치 센터, 2023년 3월 8일~4월 27일에 올라온 트윗 약 500만 건을 6월 15일까지 추적(본문).' if ko else
           'Source: Pew Research Center, about 5 million tweets posted 8 March to 27 April 2023, followed to 15 June (see text).')
    return h[:e] + _fig(1, cap, ''.join(b), H, 'x60s', cap, src, ko) + h[e:]


def x_neocities(h, ko):
    """62: Neocities site counts at three dates in the text, on a log scale so the first two stay visible."""
    e = _after_para(h, '1,600곳', '1,600 sites')
    if e < 0: return h
    pts = [('2013.5', 1600, '1,600+'), ('2015.4', 43500, '약 43,500' if ko else 'about 43,500'), ('2026.1', 1500000, '1,500,000+')]
    L, R, top, ch = 70, W - 30, 18, 150
    lo, hi = 3, 6.3
    y = lambda v: top + ch - ch * (math.log10(v) - lo) / (hi - lo)
    t = lambda yr: L + (R - L) * (yr - 2013) / (2026.2 - 2013)
    yrs = [2013 + 4 / 12, 2015 + 3 / 12, 2026]
    b = []
    for p in (3, 4, 5, 6):
        b.append(f'<line x1="{L}" y1="{y(10 ** p):.1f}" x2="{R}" y2="{y(10 ** p):.1f}" stroke="{K}" stroke-width=".3" stroke-dasharray="1 3"/>')
        b.append(tx(L - 6, y(10 ** p) + 3, f'{10 ** p:,}', 9, 'end'))
    b.append(f'<polyline points="{" ".join(f"{t(a):.1f},{y(v):.1f}" for a, (_, v, _) in zip(yrs, pts))}" fill="none" stroke="{K}" stroke-width="2"/>')
    for i, (a, (lab, v, s)) in enumerate(zip(yrs, pts)):
        c = O if i == 2 else K
        b.append(f'<circle cx="{t(a):.1f}" cy="{y(v):.1f}" r="5" fill="{c}" stroke="#fff" stroke-width="1.2"/>')
        b.append(tx(t(a) + (8 if i < 2 else -8), y(v) - 8, s, 11, 'start' if i < 2 else 'end', 700, c))
        b.append(tx(t(a), top + ch + 15, lab, 10, 'middle' if i < 2 else 'end'))
    H = top + ch + 22
    cap = '네오시티즈 사이트 수 (곳, 로그 눈금)' if ko else 'Neocities sites (log scale)'
    src = ('자료: 본문. 2013년은 운영자 글, 2015년은 보도, 2026년은 네오시티즈 발표. 눈금 한 칸이 열 배다.' if ko else
           'Source: the text; 2013 from the operator, 2015 from press, 2026 from Neocities. Each grid step is ten times the last.')
    return h[:e] + _fig(1, cap, ''.join(b), H, 'x62n', cap, src, ko) + h[e:]


def x_deezer(h, ko):
    """50: fully AI tracks as a share of the day's uploads (over half on many days) against their share of streams (1 to 3%)."""
    e = _after_para(h, '1~3%', '1 to 3%')
    if e < 0: return h
    L, R, bh = 150, W - 60, 26
    sc = (R - L) / 100
    rows = [('하루 유입 가운데' if ko else 'Of a day\'s uploads', 50, 50, '50% 넘음' if ko else 'over 50%', True),
            ('전체 재생 가운데' if ko else 'Of all streams', 1, 3, '1~3%', False)]
    b = []
    for k, (lab, a, z, s, more) in enumerate(rows):
        y = 12 + k * (bh + 26)
        b.append(tx(L - 8, y + bh / 2 + 4, lab, 11, 'end', 700))
        b.append(f'<rect x="{L}" y="{y}" width="{R - L:.1f}" height="{bh}" fill="none" stroke="{K}" stroke-width=".6"/>')
        if more:
            b.append(f'<rect x="{L}" y="{y}" width="{a * sc:.1f}" height="{bh}" fill="{K}"/>')
            b.append(f'<line x1="{L + a * sc:.1f}" y1="{y - 4}" x2="{L + a * sc:.1f}" y2="{y + bh + 4}" stroke="{K}" stroke-width="1.2" stroke-dasharray="3 2"/>')
            b.append(tx(L + a * sc + 6, y + bh / 2 + 4, s, 11, 'start', 700))
        else:
            b.append(f'<rect x="{L}" y="{y}" width="{a * sc:.1f}" height="{bh}" fill="{O}"/>')
            b.append(f'<rect x="{L + a * sc:.1f}" y="{y}" width="{(z - a) * sc:.1f}" height="{bh}" fill="url(#hxx50d)"/>')
            b.append(tx(L + z * sc + 6, y + bh / 2 + 4, s, 11, 'start', 700, O))
    b.append(tx(L, 12 + 2 * (bh + 26) - 6, '0', 9) + tx(R, 12 + 2 * (bh + 26) - 6, '100%', 9, 'end'))
    H = 12 + 2 * (bh + 26)
    cap = '완전 AI 곡이 차지하는 몫, 유입과 재생 (%)' if ko else 'Fully AI tracks: share of uploads and of streams (%)'
    src = ('자료: 디저 발표(본문). 유입은 많은 날 절반을 넘는다고만 밝혀 50%에 선을 그었다. 재생은 1~3%로, 빗금이 범위다.' if ko else
           'Source: Deezer\'s release (see text). It says only that uploads pass half on many days, so the line is at 50%. Streams are 1 to 3%; the hatching is the range.')
    return h[:e] + _fig(1, cap, ''.join(b), H, 'x50d', cap, src, ko) + h[e:]


EXTRA.update({'disappearing-web': x_tweets, 'new-wave-web': x_neocities, 'deezer-ai-label': x_deezer})


def _renum(h, ko):
    """Number figure captions in reading order after extra figures were put between the writer's own."""
    lab = '그림' if ko else 'Figure'
    n = [0]
    def r(m):
        n[0] += 1
        return f'<figcaption><b>{lab}{m.group(1)}{n[0]}</b>'
    return re.sub(r'<figcaption><b>(?:그림|Figure)(\s|\xa0|&nbsp;)\d+</b>', r, h)


def x_ncj(h, ko):
    """48: the year-on-year jump in the text (all posts 1,728 to 5,182, YouTube 34 to 217) on one index scale,
    and the 2026 events of table 1 on one month axis. Values are the article's; multiples are 2025 over 2024."""
    e = _after_para(h, '538%', '538')
    if e > 0:
        rows = [('전체 게시물' if ko else 'All posts', 1728, 5182), ('유튜브' if ko else 'YouTube', 34, 217)]
        L, R, rh, top = 120, W - 96, 46, 22
        mx = 7
        x = lambda v: L + (R - L) * v / mx
        b = []
        for q in range(0, mx + 1):
            b.append(f'<line x1="{x(q):.1f}" y1="{top - 6}" x2="{x(q):.1f}" y2="{top + rh * len(rows) - 8}" stroke="{K}" stroke-width="{.8 if q in (0, 1) else .3}"' + ('' if q in (0, 1) else ' stroke-dasharray="1 3"') + '/>')
            b.append(tx(x(q), top - 10, f'×{q}' if q else '0', 9.5, 'middle'))
        for k, (lab, a, c) in enumerate(rows):
            y = top + rh * k
            m = c / a
            b.append(tx(L - 10, y + 17, lab, 11, 'end', 700))
            b.append(f'<rect x="{x(0):.1f}" y="{y + 4}" width="{x(1) - x(0):.1f}" height="9" fill="url(#hxx48j)" stroke="{K}" stroke-width=".8"/>')
            b.append(f'<rect x="{x(0):.1f}" y="{y + 16}" width="{x(m) - x(0):.1f}" height="12" fill="{O if k else K}"/>')
            b.append(tx(x(m) + 6, y + 27, f'×{m:.1f}', 13, 'start', 700, O if k else K))
            b.append(tx(x(m) + 50, y + 27, f'{a:,} → {c:,}', 10, 'start'))
        lg = top + rh * len(rows)
        b.append(f'<rect x="{L}" y="{lg}" width="14" height="8" fill="url(#hxx48j)" stroke="{K}" stroke-width=".8"/>')
        b.append(tx(L + 20, lg + 8, '2024년 2~11월 = 1' if ko else 'Feb–Nov 2024 = 1', 10))
        b.append(f'<rect x="{L + 150}" y="{lg}" width="14" height="8" fill="{K}"/>')
        b.append(tx(L + 170, lg + 8, '2025년 2~11월' if ko else 'Feb–Nov 2025', 10))
        H = lg + 16
        cap = ('5·18 왜곡·폄훼 게시물의 전년 같은 기간 대비 배수, 2025년 2~11월' if ko else
               'Posts distorting May 18, multiple of the same months a year before, Feb–Nov 2025')
        src = ('자료: 5·18기념재단 온라인 모니터링 결과(본문 Ⅲ장 2절의 보도). 배수는 2024년 같은 기간 값을 1로 둔 필자 계산이다.' if ko else
               'Source: May 18 Memorial Foundation online monitoring, as reported (chapter III.2). Multiples are calculated with the same months of 2024 as 1.')
        h = h[:e] + _fig(0, cap, ''.join(b), H, 'x48j', cap, src, ko).replace('id="figx0"', 'id="figx48j"') + h[e:]
    m = re.search(r'<p class="tcap" id="tab1">.*?</p>\s*(?:<div class="tw">)?<table>.*?</table>(?:</div>)?', h, re.S)
    if m:
        ev = []
        for r in _cells(re.search(r'<table>.*?</table>', m.group(0), re.S).group(0))[1:]:
            d = re.match(r'(\d{1,2})월 (\d{1,2})일', r[0]) if ko else None
            if not d:
                d = re.match(r'(\d{1,2})월 (\d{1,2})', r[0])
            if d and len(r) > 2: ev.append((int(d.group(1)), int(d.group(2)), r[0], r[2]))
        if len(ev) >= 5:
            L, R, ax = 14, W - 14, 96
            mon = lambda mo, dd: L + (R - L) * ((mo - 2) + (dd - 1) / 31) / 10.2
            b = [f'<line x1="{L}" y1="{ax}" x2="{R}" y2="{ax}" stroke="{K}" stroke-width="1.2"/>']
            for mo in range(2, 13):
                xx = mon(mo, 1)
                b.append(f'<line x1="{xx:.1f}" y1="{ax - 4}" x2="{xx:.1f}" y2="{ax + 4}" stroke="{K}" stroke-width=".8"/>')
                if mo < 12: b.append(tx(mon(mo, 16), ax + 4 + 13 * 1, f'{mo}월' if ko else f'{mo}', 9.5, 'middle'))
            lv_up = [ax - 24, ax - 48, ax - 72]
            lv_dn = [ax + 40, ax + 62, ax + 84]
            used = {}
            maxy = ax + 40
            for i, (mo, dd, dl, form) in enumerate(ev):
                xx = mon(mo, dd)
                wd = len(form) * 11 + 10
                f = O if (mo == 5 and 17 <= dd <= 31) or (mo == 6 and dd <= 29) else K
                order = [(u, y) for pair in zip([(1, y) for y in lv_up], [(0, y) for y in lv_dn]) for (u, y) in pair]
                if i % 2: order = [order[1], order[0]] + order[2:]
                for up, yy in order:
                    if all(abs(xx - ox) > (wd + ow) / 2 for ox, ow in used.get(yy, [])): break
                used.setdefault(yy, []).append((xx, wd))
                if up:
                    b.append(f'<line x1="{xx:.1f}" y1="{yy + 3}" x2="{xx:.1f}" y2="{ax}" stroke="{K}" stroke-width=".6"/>')
                else:
                    b.append(f'<line x1="{xx:.1f}" y1="{ax}" x2="{xx:.1f}" y2="{yy - 11}" stroke="{K}" stroke-width=".6"/>')
                    maxy = max(maxy, yy)
                b.append(f'<rect x="{xx - wd / 2 + 3:.1f}" y="{yy - 11}" width="{wd - 6}" height="14" fill="#fff"/>')
                b.append(tx(xx, yy, html.escape(form), 10.5, 'middle', 700, f))
            for i, (mo, dd, dl, form) in enumerate(ev):
                xx = mon(mo, dd)
                f = O if (mo == 5 and 17 <= dd <= 31) or (mo == 6 and dd <= 29) else K
                b.append(f'<circle cx="{xx:.1f}" cy="{ax}" r="4.4" fill="{f}" stroke="#fff" stroke-width="1.2"/>')
            H = maxy + 8
            cap = '2026년 주요 사건의 날짜와 형식' if ko else 'Dates and forms of the main events of 2026'
            src = ('자료: 표 1. 점 하나가 사건 하나이고, 5월 17일에서 6월 29일까지의 사건은 별색으로 표시했다.' if ko else
                   'Source: Table 1. One dot is one event; events from 17 May to 29 June are in the spot colour.')
            fig = _fig(0, cap, ''.join(b), H, 'x48t', cap, src, ko).replace('id="figx0"', 'id="figx48t"')
            e2 = m.end()
            sm = re.match(r'\s*<p>(?:자료|Source)[:：].*?</p>', h[e2:], re.S)
            if sm: e2 += sm.end()
            h = h[:e2] + fig + h[e2:]
    return _renum(h, ko)


EXTRA['internet-culture-jeonnam-gwangju'] = x_ncj
