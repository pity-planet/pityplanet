""".webwobble ASCII drawings. Each drawing is a figure tied to one article or to the issue,
filled with words taken from that article, and where a number is drawn it is the article's own data.
Static output only. Cell = 6 x 11 px (GalmuriMono11 at 11px), so circles are corrected for that aspect.

art(motif, cols, rows, fill, seed) -> '<pre>..</pre>[<svg>..</svg>]' (same shape as build.ascii_block)
CAPTIONS[motif] -> (en, ko) one-line description of what is drawn.
"""
import html
import math
import random

CW, CH = 6, 11

CAPTIONS = {
    'flow': ('Drawing: a current that turns halfway. The band is filled with this issue\'s cover lines.',
             '그림: 가운데서 방향을 트는 흐름. 띠 안은 이번 호 커버라인으로 채웠다.'),
    'digital-transition': ('Drawing: three browser windows. Letters are removed in the share of web pages from 2013, 2021 and 2023 that no longer opened in October 2023 (38%, about 20%, 8%; Pew Research Center, 2024). The letters are this article\'s keywords.',
                           '그림: 브라우저 창 세 개. 2013년, 2021년, 2023년 웹 페이지 가운데 2023년 10월에 열리지 않은 비율(38%, 약 20%, 8%, 퓨 리서치 센터 2024)만큼 글자를 지웠다. 글자는 이 글의 주제어다.'),
    'archetypes-zeitgeist-ai': ('Drawing: the feedback loop of tool, output and training data. Each ring is packed with the most common English words along its middle and thins out to rare letters at its edges.',
                                '그림: 도구, 결과물, 학습 자료로 이어지는 되먹임 고리. 고리 한가운데는 영어에서 가장 흔한 단어로 빽빽하게, 가장자리로 갈수록 드문 글자로 성기게 채웠다.'),
    'indie-distribution': ('Drawing: a small venue. The left half of the floor is filled to the 2022 indie show attendance rate (27.5%), the right half to the 2024 rate (15.4%).',
                           '그림: 작은 공연장. 객석 왼쪽 절반은 2022년 인디 공연 관람 비율(27.5%), 오른쪽 절반은 2024년 비율(15.4%)만큼 채웠다.'),
}

COMMON = 'the of and to a in is that it for on with as was be by this are '
RARE = 'qzxjkv'


def _ascii(s):
    return ''.join(c for c in s if 32 <= ord(c) < 127)


def _feed(text):
    t = _ascii(text).strip() or 'webwobble'
    t = ' '.join(t.split()) + ' '
    i = 0
    while True:
        c = t[i % len(t)]
        i += 1
        yield '.' if c == ' ' else c


def _svg(W, H, paths):
    if not paths: return ''
    body = ''.join(f'<polyline points="{p}"/>' for p in paths)
    return f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" aria-hidden="true">{body}</svg>'


def _out(grid, W, H, paths=()):
    txt = '\n'.join(''.join(r).rstrip() for r in grid)
    return f'<pre aria-hidden="true">{html.escape(txt)}</pre>{_svg(W, H, paths)}'


def _put(grid, y, x, s):
    for i, c in enumerate(s):
        if 0 <= y < len(grid) and 0 <= x + i < len(grid[0]): grid[y][x + i] = c


# ------------------------------------------------------------------ issue: flow that turns
def flow(cols, rows, fill, seed):
    rng = random.Random(seed)
    W, H = cols * CW, rows * CH
    ph = rng.uniform(0, 6.28)

    def centre(x):
        u = x / cols
        turn = math.tanh((u - .5) * 9)  # the shift in the middle
        return rows / 2 + rows * .2 * turn + rows * .07 * math.sin(u * 6.28 * 2.2 + ph)

    def half(x):
        return rows * (.2 + .06 * math.sin(x / cols * 6.28 * 1.4 + ph))

    g = [[' '] * cols for _ in range(rows)]
    f = _feed(fill.upper())
    for y in range(rows):
        for x in range(cols):
            if abs(y + .5 - centre(x)) < half(x): g[y][x] = next(f)
    top = ' '.join(f'{x * CW},{(centre(x) - half(x)) * CH:.1f}' for x in range(cols + 1))
    bot = ' '.join(f'{x * CW},{(centre(x) + half(x)) * CH:.1f}' for x in range(cols + 1))
    return _out(g, W, H, [top, bot])


# ------------------------------------------------------------------ 01: browser windows losing letters
PEW = [('2013', .38), ('2021', .20), ('2023', .08)]


def browser(cols, rows, fill, seed):
    rng = random.Random(seed)
    g = [[' '] * cols for _ in range(rows)]
    gap = 2
    w = (cols - gap * 2) // 3
    f = _feed(fill.lower())
    for k, (yr, lost) in enumerate(PEW):
        x0 = k * (w + gap); x1 = x0 + w - 1
        y0, y1 = 0, rows - 2
        for x in range(x0, x1 + 1):
            g[y0][x] = '-'; g[2][x] = '-'; g[y1][x] = '-'
        for y in range(y0, y1 + 1):
            g[y][x0] = '|'; g[y][x1] = '|'
        for y in (y0, 2, y1):
            g[y][x0] = '+'; g[y][x1] = '+'
        _put(g, 1, x0 + 2, 'o o o'[:max(0, w - 4)])
        cells = [(y, x) for y in range(3, y1) for x in range(x0 + 2, x1 - 1)]
        for y, x in cells: g[y][x] = next(f)
        for y, x in rng.sample(cells, round(len(cells) * lost)): g[y][x] = ' '
        lab = f'{yr} -{round(lost * 100)}%'
        _put(g, rows - 1, x0 + max(0, (w - len(lab)) // 2), lab)
    return _out(g, cols * CW, rows * CH)


# ------------------------------------------------------------------ 02: feedback loop of three rings
def loop(cols, rows, fill, seed):
    rng = random.Random(seed)
    W, H = cols * CW, rows * CH
    g = [[' '] * cols for _ in range(rows)]
    labels = ['tool', 'output', 'data']
    R = H * .42
    n = 3 if W > R * 5.2 else 1
    span = R * 2 * n + (n - 1) * R * .35
    cx0 = (W - span) / 2 + R
    common = _feed(COMMON)
    paths = []
    for k in range(n):
        cx, cy = cx0 + k * (R * 2.35), H / 2
        for y in range(rows):
            for x in range(cols):
                px, py = (x + .5) * CW, (y + .5) * CH
                d = math.hypot(px - cx, py - cy) / R
                t = abs(d - .72) / .28  # 0 on the ring's middle, 1 at its edges
                if t < 1:
                    if rng.random() < 1 - t * .85:
                        g[y][x] = next(common) if t < .55 else rng.choice(RARE)
        lab = labels[k] if n == 3 else 'tool > output > data'
        cyc, cxc = int(cy / CH), int(cx / CW)
        if n == 1: lab = 'loop'
        _put(g, cyc, cxc - len(lab) // 2, lab)
        # direction mark on top of each ring
        _put(g, max(0, int((cy - R * .72) / CH)), cxc - 1, '>>>')
        pts = ' '.join(f'{cx + R * 1.0 * math.cos(a / 60 * 6.283):.1f},{cy + R * 1.0 * math.sin(a / 60 * 6.283):.1f}' for a in range(61))
        paths.append(pts)
    return _out(g, W, H, paths)


# ------------------------------------------------------------------ 03: venue, floor filled to the attendance rate
def stage(cols, rows, fill, seed):
    rng = random.Random(seed)
    g = [[' '] * cols for _ in range(rows)]
    f = _feed(fill.lower())
    # truss and lights
    for x in range(cols): g[0][x] = '='
    for x in range(3, cols - 3, max(6, cols // 12)): _put(g, 1, x, 'V')
    floor = max(5, int(rows * .45))
    spw = max(5, cols // 9)
    for y in range(2, floor):
        for x in list(range(1, 1 + spw)) + list(range(cols - 1 - spw, cols - 1)):
            edge = x in (1, spw, cols - 1 - spw, cols - 2) or y in (2, floor - 1)
            g[y][x] = '#' if edge else ('O' if (y + x) % 3 == 0 else ':')
    mic = cols // 2
    for y in range(3, floor): g[y][mic] = '|'
    _put(g, 2, mic - 1, '(o)')
    for x in range(cols): g[floor][x] = '_'
    # back wall of the stage, filled with the article's words
    for y in range(2, floor):
        for x in range(spw + 3, cols - spw - 3):
            if x != mic and abs(x - mic) > 2 and (y + x) % 2 == 0: g[y][x] = next(f)
    # floor: seats as a grid, heads 'o' at the filled share
    seat_rows = list(range(floor + 2, rows - 1, 2))
    half = cols // 2
    for side, (yr, share) in enumerate((('2022', .275), ('2024', .154))):
        xs = range(2 + side * half, half - 2 + side * half, 3)
        seats = [(y, x) for y in seat_rows for x in xs]
        for y, x in seats: g[y][x] = '.'
        for y, x in rng.sample(seats, round(len(seats) * share)): g[y][x] = 'o'
        lab = f'{yr} {share * 100:.1f}%'
        _put(g, rows - 1, side * half + (half - len(lab)) // 2, lab)
    for y in range(floor + 1, rows - 1): g[y][half] = ':'
    return _out(g, cols * CW, rows * CH)


DRAW = {'flow': flow, 'digital-transition': browser, 'archetypes-zeitgeist-ai': loop, 'indie-distribution': stage}


def has(motif): return motif in DRAW


def art(motif, cols, rows, fill='', seed=1):
    return DRAW[motif](cols, rows, fill or motif, seed)


def words(tags):
    """ASCII-only words from an article's slash-separated tags, in order, without repeats."""
    out = []
    for t in (tags or '').split('/'):
        t = _ascii(t).strip().lower()
        if t and t.replace(' ', '').isalpha() and t not in out: out.append(t)
    return ' '.join(out)
