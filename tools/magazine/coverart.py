"""Cover-only ASCII drawings for issues 01 and 02 (adviser 12/13: one large picture per issue, like 03's map and ridge).

Each function returns a <pre> block. Static, ASCII only (GalmuriMono box glyphs are 2 cells wide), spot colour via <i class="hi">.
python3 tools/magazine/coverart.py  -> prints every variant as plain text for checking.
"""
import math
import numpy as np

W, H = 108, 48          # cells; at 1.9mm GalmuriMono ~ 103 x 100 mm in the cover's art box
ASPECT = 2.05           # cell height / cell width


def _pre(grid, hot, cls=''):
    out = []
    for y in range(len(grid)):
        row, cur = '', False
        for x, ch in enumerate(grid[y]):
            h = bool(hot[y][x]) and ch != ' '
            if h != cur:
                row += '<i class="hi">' if h else '</i>'
                cur = h
            row += {'<': '&lt;', '>': '&gt;', '&': '&amp;'}.get(ch, ch)
        if cur: row += '</i>'
        out.append(row.rstrip())
    return f'<pre class="ca{(" " + cls) if cls else ""}">' + '\n'.join(out) + '</pre>'


def _blank():
    return [[' '] * W for _ in range(H)], [[0] * W for _ in range(H)]


def _xy():
    y, x = np.mgrid[0:H, 0:W].astype(float)
    return x, y * ASPECT


# ---------------------------------------------------------------- issue 01: 시대의 변덕; 알고리즘은 취향이 될 수 있을까
def c01_print():
    """A thumbprint (taste as something personal) whose lower right wedge is rewritten as straight, even lines in the spot colour."""
    g, hot = _blank()
    x, y = _xy()
    cx, cy = W * .5, H * ASPECT * .52
    dx, dy = (x - cx) / 46, (y - cy) / 47
    r = np.hypot(dx * 1.0, dy * .86)
    th = np.arctan2(dy, dx)
    # loop pattern: rings pulled up into an arch near the core
    ph = r * 15 + 1.6 * np.exp(-r * 2.2) * np.sin(th - .4) + .35 * np.sin(th * 2) * r
    v = np.sin(ph * 2 * math.pi / 2.2)
    mask = (dx / 1.0) ** 2 + (dy / 1.08) ** 2 < 1
    wedge = (th > -.15) & (th < 1.25) & (r > .18)
    for j in range(H):
        for i in range(W):
            if not mask[j, i]: continue
            if wedge[j, i]:
                t = (x[j, i] * .5 + y[j, i] * .9) % 4.4  # straight parallel lines
                if t < 1.1:
                    g[j][i] = '/'; hot[j][i] = 1
                continue
            a = v[j, i]
            g[j][i] = '#' if a > .75 else '=' if a > .45 else '-' if a > .2 else ' '
    return _pre(g, hot)


def c01_feed():
    """A recommendation grid of identical thumbnails; one tile was chosen by someone, and it alone looks different."""
    g, hot = _blank()
    same = ['+-----------+', '|           |', '|    |\\     |', '|    | >    |', '|    |/     |', '+-----------+', ' =========', ' =====']
    odd = ['+-----------+', '|  ,-~~-.   |', '| ( @  ~ )  |', '|  `-.__,\'  |', '|    ~ ~ ~  |', '+-----------+', ' ==== ==', ' =======  =']
    cols, rows, tw, th = 7, 6, 15, 8
    x0 = (W - cols * tw) // 2 + 1
    pick = (4, 3)
    for r in range(rows):
        for c in range(cols):
            tile = odd if (c, r) == pick else same
            for k, s in enumerate(tile):
                for m, ch in enumerate(s):
                    x, y = x0 + c * tw + m, r * th + k
                    if 0 <= x < W and 0 <= y < H:
                        g[y][x] = ch
                        if (c, r) == pick: hot[y][x] = 1
    return _pre(g, hot)


def c01_funnel():
    """Many different characters poured into a funnel; fewer kinds survive each row, and one comes out."""
    g, hot = _blank()
    rng = np.random.default_rng(1)
    pool = list('abcdefghijklmnopqrstuvwxyz0123456789?!@$%&*+=~^;:')
    top, neck, out = 2, 30, 36
    for j in range(H):
        if j < neck:
            half = 50 - (50 - 3) * (j / neck) ** 1.4
        else:
            half = 2
        l, r = int(W / 2 - half), int(W / 2 + half)
        if j <= out:
            if 0 <= l - 1: g[j][l - 1] = '\\' if j < neck else '|'
            if r + 1 < W: g[j][r + 1] = '/' if j < neck else '|'
        if j < top or j > out + 10: continue
        kinds = max(1, int(len(pool) * (1 - j / neck) ** 1.6)) if j < neck else 1
        dens = min(.92, .35 + j / neck * .6) if j < neck else .9
        lo, hi = (l, r + 1) if j <= out else (W // 2 - 1, W // 2 + 2)
        for i in range(max(lo, 0), min(hi, W)):
            if j <= out and (i == l - 1 or i == r + 1): continue
            if rng.random() < dens:
                if kinds == 1:
                    g[j][i] = 'o'; hot[j][i] = 1
                else:
                    g[j][i] = pool[int(rng.integers(0, kinds))]
    return _pre(g, hot)


# ---------------------------------------------------------------- issue 02: 디지털 아카이브 이삿짐; 사라지는 웹
def c02_window():
    """An old browser window whose right side breaks up into dust and drifts down."""
    g, hot = _blank()
    rng = np.random.default_rng(7)
    L, R, T, Bt = 2, 92, 2, 40
    def put(x, y, s):
        for k, c in enumerate(s):
            if 0 <= x + k < W and 0 <= y < H: g[y][x + k] = c
    put(L, T, '+' + '-' * (R - L - 1) + '+')
    put(L, T + 1, '| [x] [-] [ ]' + ' ' * (R - L - 14) + '|')
    put(L, T + 2, '+' + '-' * (R - L - 1) + '+')
    put(L, T + 3, '| <- ->  ( http://' + '.' * (R - L - 24) + ' )  |')
    put(L, T + 4, '+' + '=' * (R - L - 1) + '+')
    for y in range(T + 5, Bt): put(L, y, '|'); put(R, y, '|')
    put(L, Bt, '+' + '-' * (R - L - 1) + '+')
    put(L + 4, T + 7, 'WELCOME TO MY HOME PAGE')
    put(L + 4, T + 8, '~' * 23)
    put(L + 4, T + 10, '+--------------+')
    for y in range(T + 11, T + 20): put(L + 4, y, '|' + ('\\' if True else ' ') * 0 + ' ' * 14 + '|')
    for k in range(9): put(L + 5 + int(k * 14 / 9), T + 11 + k, '\\'); put(L + 18 - int(k * 14 / 9), T + 11 + k, '/')
    put(L + 4, T + 20, '+--------------+')
    lens = [44, 52, 49, 38, 51, 47, 30, 50, 45, 52, 41, 26]
    for k, n in enumerate(lens):
        yy = T + 10 + k * 2 if k < 6 else T + 22 + (k - 6) * 2
        xx = L + 24 if k < 6 else L + 4
        put(xx, yy, '=' * (n if k >= 6 else n - 20))
    put(L + 4, T + 34, '[ guestbook ]  [ links ]  [ e-mail me ]   visitors: 000000')
    put(L + 4, T + 36, '* under construction *')
    # erosion: survive probability falls from x=40 to the right edge; fallen cells drift down as dots
    for y in range(H):
        for x in range(W):
            if g[y][x] == ' ': continue
            p = 1 - max(0, (x - 38) / (R - 38)) ** 1.3 - .08 * math.sin(y * .9 + x * .3)
            if rng.random() > p:
                g[y][x] = ' '
                fy = min(H - 1, y + int(rng.integers(2, 9)))
                fx = min(W - 1, x + int(rng.integers(0, 12)))
                if g[fy][fx] == ' ':
                    g[fy][fx] = '.' if rng.random() < .7 else ':'
                    hot[fy][fx] = 1
            elif x > 60 and rng.random() < .25:
                hot[y][x] = 1
    return _pre(g, hot)


def c02_hourglass():
    """An hourglass: markup at the top, a thin stream in the neck, a heap of dots below."""
    g, hot = _blank()
    rng = np.random.default_rng(3)
    tags = '<html><head><title></title></head><body><table><tr><td><img src><a href><marquee><blink><frameset><embed><font><center><br>'
    cx, top, mid, bot = W // 2, 1, H // 2, H - 2
    for j in range(top, bot + 1):
        t = abs(j - mid) / (mid - top)
        half = int(2 + 44 * t ** 1.15)
        l, r = cx - half, cx + half
        if j in (top, bot):
            for i in range(l - 2, r + 3): g[j][i] = '='
            continue
        g[j][l - 1] = '\\' if j < mid else '/'
        g[j][r + 1] = '/' if j < mid else '\\'
        if j < mid:
            if j > top + 4:  # sand level: markup fills the lower part of the top bulb, read left to right
                off = (j * 23) % len(tags)
                s = (tags * 3)[off:off + r - l + 1]
                for k, c in enumerate(s):
                    g[j][l + k] = c
        else:
            heap = bot - j
            hw = int(46 * (1 - heap / 15)) if heap < 15 else 0
            for i in range(max(l, cx - hw), min(r, cx + hw) + 1):
                if rng.random() < .8:
                    g[j][i] = '.' if rng.random() < .6 else ':'
                    hot[j][i] = 1
    for j in range(mid - 3, bot - 13):
        g[j][cx] = ':' ; hot[j][cx] = 1
    return _pre(g, hot)


def c02_boxes():
    """Moving boxes stacked up, one file type per box; formats the web has dropped are inked."""
    g, hot = _blank()
    def box(x, y, label, w=16, ink=False):
        rows = ['+' + '-' * (w - 2) + '+', '|' + '=' * (w - 2) + '|', '|' + ' ' * (w - 2) + '|', '|' + label.center(w - 2) + '|', '|' + ' ' * (w - 2) + '|', '+' + '-' * (w - 2) + '+']
        for k, s in enumerate(rows):
            for m, c in enumerate(s):
                if 0 <= x + m < W and 0 <= y + k < H:
                    g[y + k][x + m] = c; hot[y + k][x + m] = 1 if ink else 0
    stack = [
        [('.html', 0), ('.gif', 0), ('.jpg', 0), ('.css', 0), ('.txt', 0), ('.zip', 0)],
        [('.php', 0), ('.swf', 1), ('.mid', 1), ('.mp3', 0), ('.js', 0)],
        [('.bmp', 0), ('.wav', 0), ('.rm', 1), ('.cgi', 0)],
        [('.htm', 0), ('.ico', 0), ('.xml', 0)],
        [('.class', 1), ('.vrml', 1)],
        [('.tmp', 0)],
    ]
    y = H - 7
    for n, row in enumerate(stack):
        w = 17
        x0 = (W - len(row) * w) // 2 + (2 if n % 2 else 0) + (5 if n == 5 else 0)
        for k, (lab, ink) in enumerate(row):
            box(x0 + k * w, y, lab, w, ink)
        y -= 6
    for i in range(2, W - 2): g[H - 1][i] = '='
    return _pre(g, hot)


VARIANTS = {'01': [('a', c01_print), ('b', c01_feed), ('c', c01_funnel)],
            '02': [('a', c02_window), ('b', c02_hourglass), ('c', c02_boxes)]}

if __name__ == '__main__':
    import re
    for n, vs in VARIANTS.items():
        for k, f in vs:
            print(f'--- {n}{k} {f.__name__}')
            print(re.sub('<[^>]+>', '', f()).replace('&lt;', '<').replace('&gt;', '>').replace('&amp;', '&'))
