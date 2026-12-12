"""Mudeungsan seen from the city (looking east): the skyline in text, nearer ridges in denser characters.
Elevation: NASA SRTM 1 arc-second, sampled on a 100 x 70 grid (data/mudeung_dem.json)."""
import html, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_KO = '고도: NASA SRTM 1초 격자'
RAMP = '@%#*+=-:.'  # nearest ridge first


def grid(cols, rows, layers=9, zmax=1180, zmin=40):
    d = json.load(open(os.path.join(HERE, 'data', 'mudeung_dem.json')))
    nx, ny, z = d['nx'], d['ny'], d['z']
    Z = [[z[j * nx + i] for i in range(nx)] for j in range(ny)]  # j: north->south, i: west->east
    # layer k covers a band of longitudes, k=0 nearest (west)
    out = [[' '] * cols for _ in range(rows)]
    top = [rows] * cols  # highest row already drawn by a nearer layer
    for k in range(layers):
        i0, i1 = nx * k // layers, nx * (k + 1) // layers
        ch = RAMP[min(k, len(RAMP) - 1)]
        for c in range(cols):
            j = round(c * (ny - 1) / (cols - 1))
            h = max(Z[j][i] for i in range(i0, i1))
            r = rows - round((h - zmin) / (zmax - zmin) * rows)
            for rr in range(max(r, 0), top[c]):
                out[rr][c] = ch
            top[c] = min(top[c], max(r, 0))
    return [''.join(r) for r in out]


def html_pre(cols, rows, cls='ridge'):
    g = grid(cols, rows)
    while g and not g[0].strip(): g.pop(0)
    return f'<pre class="{cls}" aria-hidden="true">' + html.escape('\n'.join(l.rstrip() for l in g)) + '</pre>'
