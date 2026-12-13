""".webwobble text drawings, second set: one technique per article, drawn from the article's own material.
Static output only, fixed width (64 cells at most, so a 390px phone shows it whole).
GalmuriMono11 cells: ASCII 1 cell, Hangul / box drawing / blocks / symbols 2 cells. A Cv places text by cell column.

Techniques in use (see also asciikit.py; the running list is in /mnt/project-files/wobble/design/ascii_kit/assignments.md)
  lot        (10 digital transition)   a dithered portrait in a gilt frame, with the 2018 auction price on the plate
  idcard     (12 taste 1)              an ID card, the name blacked out, what is liked left in chips
  vitrine    (12 taste 2)              a glass case, three shelves, the goods growing alike from top to bottom
  funnel     (12 taste 3)              a funnel: everything on offer in, one item out
  mbtigrid   (13 MBTI)                 the 4 x 4 table of the sixteen types
  gaslamps   (14 gaslighting)          six gas lamps, the flame lower in each, labelled by year of the word's history
  ring       (15 politics)             the chapters' subjects on a ring, the middle left empty
  flatday    (17 living without story) a plot arc, then a day drawn as a flat line with ticks
  monthgrid  (25 timeline)             months by field, one mark for each entry of the table
  slabs      (27 Apple)                five product outlines, corners and fill changing with the years
  rig        (30 indie distribution)   thirteen spotlights, the beam as long as that year's list
  steps      (42 culture budget)       block-height bars of the ministry budget 2009-2027, by government
  chain      (44 IP)                   a chain from a hook, one link per policy date, "IP" hanging at the end
  ticket     (45 arts market)          a ticket as a 10 x 10 waffle, the capital region's share filled
  flap       (47 MZ Gwangju-Jeonnam)   a split-flap departure board of where Gwangju's net outflow goes
  splitbar   (55 streaming payouts)    the same 13,000 won shared two ways, as two bars
  seats      (65 a theater's 2025)     a seating plan, one seat for each programme of the year
  tiles      (70 grammar of AI)        the ten arts as element tiles
  temple     (80 AI-era institutions)  a temple front of ten columns, the three functions in the pediment
  gantt      (85 statutory plans)      four plans' periods on one time axis, the gap years shaded
  cassette   (91 Kim Min-gi)           a cassette of Lights of the Factory, side A the song-gut, the reverse only the accompaniment
  nametag    (99 nonsense 1)           a name tag filled in
  hammock    (99 nonsense 2)           a hammock between two trees
  level      (99 nonsense 3)           a spirit level, the bubble off centre but inside the mark
"""
import math
import random
import re

from asciikit import _pre, _w, width, pad, cut, CAPTIONS, for_article as _base_for_article

HI = 'hi'


class Cv:
    def __init__(s, W, H):
        s.W = W
        s.g = [[(' ', '')] * W for _ in range(H)]

    def put(s, x, y, t, k=''):
        for c in t:
            w = _w(c)
            if 0 <= y < len(s.g) and 0 <= x and x + w <= s.W:
                s.g[y][x] = (c, k)
                if w == 2: s.g[y][x + 1] = ('', k)
            x += w
        return x

    def center(s, y, t, k='', x0=0, x1=None):
        x1 = s.W if x1 is None else x1
        s.put(x0 + (x1 - x0 - width(t)) // 2, y, t, k)

    def box(s, x, y, w, h, k='', style='round'):
        tl, tr, bl, br = ('╭', '╮', '╰', '╯') if style == 'round' else (('╔', '╗', '╚', '╝') if style == 'dbl' else ('┌', '┐', '└', '┘'))
        hz, vt = ('═', '║') if style == 'dbl' else ('─', '│')
        s.put(x, y, tl + hz * ((w - 4) // 2) + tr, k)
        s.put(x, y + h - 1, bl + hz * ((w - 4) // 2) + br, k)
        for r in range(y + 1, y + h - 1):
            s.put(x, r, vt, k); s.put(x + w - 2, r, vt, k)

    def pre(s, cls):
        out = []
        for row in s.g:
            runs = []
            for ch, k in row:
                if ch == '': continue
                if runs and runs[-1][1] == k: runs[-1][0] += ch
                else: runs.append([ch, k])
            while runs and runs[-1][0].strip() == '': runs.pop()
            if runs: runs[-1][0] = runs[-1][0].rstrip()
            out.append([(t, k) for t, k in runs] or '')
        while out and out[0] == '': out.pop(0)
        while out and out[-1] == '': out.pop()
        return _pre(out, cls)


# ------------------------------------------------------------------ 10 digital transition
def lot():
    """The 2018 portrait sold for 432,500 dollars: a blurred, dithered portrait in a frame, the price on the plate."""
    PW, PH = 36, 15
    rnd = random.Random(432500)
    v = [[0.0] * PW for _ in range(PH)]
    for y in range(PH):
        for x in range(PW):
            val = .22 + .08 * math.sin(x * .7 + y)
            hair = ((x - 18) / 9.6) ** 2 + ((y - 5.0) / 6.2) ** 2
            if hair < 1: val = .7
            face = ((x - 18) / 6.4) ** 2 + ((y - 5.6) / 4.6) ** 2
            if face < 1: val = .06 + .2 * face
            coat = ((x - 18) / 17.5) ** 2 + ((y - 17.5) / 8.6) ** 2
            if coat < 1: val = .92
            if abs(x - 18) < 3.2 and 9.2 < y < 13: val = .12
            if abs(x - 18) < 2.2 and 12 < y: val = .05
            for ex in (15.2, 20.8):
                if (x - ex) ** 2 / 1.2 + (y - 5.0) ** 2 / .5 < 1: val = .85
            v[y][x] = val + (rnd.random() - .5) * .22
    for _ in range(2):
        v = [[(r[max(0, x - 1)] + 2 * r[x] + r[min(PW - 1, x + 1)]) / 4 for x in range(PW)] for r in v]
    ramp = ' .:-=+*#%@'
    cv = Cv(40, PH + 7)
    cv.box(0, 0, 40, PH + 2, HI, 'dbl')
    for y in range(PH):
        cv.put(2, y + 1, ''.join(ramp[max(0, min(9, int(c * 10)))] for c in v[y]))
    cv.center(PH + 3, '$432,500', HI)
    cv.center(PH + 4, "Christie's, 2018", '')
    cv.center(PH + 5, '추정가 $7,000~10,000', '')
    return cv.pre('lot')


# ------------------------------------------------------------------ 12 taste part 1
def idcard():
    cv = Cv(48, 15)
    cv.box(0, 0, 48, 15)
    cv.put(4, 2, '이름')
    cv.put(12, 2, '█' * 7)
    for r in range(4, 8): cv.put(4, r, '░' * 5)
    cv.put(16, 4, '좋아하는 것')
    chips = ['취향이 만들어지는 곳', '정체성의 증거', '취향 공동체', '타인의 취향']
    y = 5
    for c in chips:
        cv.put(16, y, '[ ' + c + ' ]', HI if y == 5 else '')
        y += 1
    cv.put(4, 9, '─' * 20 + '┄' * 0)
    cv.put(4, 10, '한 줄 소개')
    cv.put(4, 11, '좋아하는 것으로 설명되는 사람')
    cv.put(4, 13, '서명')
    cv.put(10, 13, '_' * 14)
    return cv.pre('idc')


# ------------------------------------------------------------------ 12 taste part 2
def vitrine():
    cv = Cv(60, 16)
    cv.box(0, 0, 48, 16, '', 'dbl')
    shelves = [('◆ ○ △ ▽ □ ◇ ● ▲'.split(), '모양'),
               ('○ ○ □ ○ ○ △ ○ ○'.split(), '값'),
               ('○ ○ ○ ○ ○ ○ ○ ○'.split(), '같아짐')]
    y = 2
    for items, lab in shelves:
        for i, it in enumerate(items):
            cv.put(5 + i * 5, y, it, HI if it == '◆' else '')
            cv.put(5 + i * 5, y + 1, '▔▔')
        cv.put(2, y + 2, '═' * 22)
        cv.put(50, y, '← ' + lab, HI if lab == '같아짐' else '')
        y += 5
    return cv.pre('vit')


# ------------------------------------------------------------------ 12 taste part 3
def funnel():
    cv = Cv(48, 12)
    counts = [13, 9, 6, 3, 1]
    for r, n in enumerate(counts[:-1]):
        w = n * 3 - 1
        x0 = (48 - w) // 2
        for i in range(n): cv.put(x0 + i * 3, r * 2, '○')
        cv.put(x0 - 3, r * 2 + 1, '╲'); cv.put(x0 + w + 1, r * 2 + 1, '╱')
    cv.put(23, 8, '│'); cv.put(23, 9, '│')
    cv.put(23, 10, '●', HI)
    cv.put(27, 10, '다음 곡 자동재생', HI)
    cv.put(0, 0, '')
    return cv.pre('fun')


# ------------------------------------------------------------------ 13 MBTI
def mbtigrid():
    cv = Cv(50, 12)
    cols, rows = ['ST', 'SF', 'NF', 'NT'], ['IJ', 'IP', 'EP', 'EJ']
    px, x0 = 10, 6
    for j, c in enumerate(cols): cv.put(x0 + j * px + 4, 0, c, HI)
    for j in range(5):
        for r in range(1, 10): cv.put(x0 + j * px, r, '│')
    for i in range(5):
        cv.put(x0, 1 + i * 2, '┌' if i == 0 else '├' if i < 4 else '└')
        for j in range(1, 4): cv.put(x0 + j * px, 1 + i * 2, '┬' if i == 0 else '┼' if i < 4 else '┴')
        cv.put(x0 + 4 * px, 1 + i * 2, '┐' if i == 0 else '┤' if i < 4 else '┘')
        for j in range(4): cv.put(x0 + j * px + 2, 1 + i * 2, '─' * 4)
    for i, r in enumerate(rows):
        cv.put(0, 2 + i * 2, r, HI)
        for j, c in enumerate(cols):
            cv.put(x0 + j * px + 4, 2 + i * 2, r[0] + c + r[1])
    return cv.pre('mbt')


# ------------------------------------------------------------------ 14 gaslighting
def gaslamps():
    cv = Cv(60, 15)
    marks = [(1938, '희곡'), (1944, '영화'), (1969, '임상'), (1981, '분석'), (2014, '철학'), (2019, '사회학')]
    for k, (yr, lab) in enumerate(marks):
        x = k * 10 + 3
        n = 5 - k
        for r in range(n): cv.put(x + 1, 4 - r, '▲' if r == n - 1 else '█', HI)
        if n == 0: cv.put(x + 1, 4, '·')
        cv.put(x + 1, 5, '┃')
        cv.put(x, 6, '╭╧╮')
        for r in (7, 8, 9): cv.put(x, r, '│' + ('░' if n > 0 else ' ') + '│')
        cv.put(x, 10, '╰─╯')
        cv.put(x, 11, '▀▀')
        cv.put(x - 1, 12, str(yr), HI if k == 5 else '')
        cv.put(x - 1, 13, lab)
    return cv.pre('gas')


# ------------------------------------------------------------------ 15 politics without politics
def ring():
    W, H = 62, 15
    cv = Cv(W, H)
    cx, cy, rx, ry = 31, 7, 29, 6.5
    for t in range(0, 360, 4):
        a = math.radians(t)
        cv.put(int(round(cx + rx * math.cos(a))), int(round(cy + ry * math.sin(a))), '·')
    words = ['현황', '이념 거부', '디지털 문화', '동원 구조', '정치적 실패', '쟁점', '전망']
    for i, w in enumerate(words):
        a = math.radians(-90 + i * 360 / len(words))
        x = int(round(cx + rx * math.cos(a))); y = int(round(cy + ry * math.sin(a)))
        t = ' ' + w + ' '
        cv.put(max(0, min(W - width(t), x - width(t) // 2)), y, t, HI if i == 1 else '')
    return cv.pre('rng')


# ------------------------------------------------------------------ 17 living without story
def flatday():
    cv = Cv(62, 17)
    cv.put(0, 0, '이야기')
    base = 9
    x = 8
    cv.put(x, base, '_' * 8); x += 8
    for p in range(1, 8):
        cv.put(x, base - p, '/'); x += 2
    top = x
    cv.put(x, base - 8, '^', HI)
    x += 2
    for p in range(7, 0, -1):
        cv.put(x, base - p, '\\'); x += 2
    cv.put(x, base, '_' * 8)
    cv.put(top - 2, base - 10, '절정', HI)
    cv.put(8, base + 1, '발단'); cv.put(24, base + 1, '전개'); cv.put(x + 2, base + 1, '결말')
    cv.put(0, 12, '하루')
    cv.put(8, 12, '_' * 52)
    ticks = [('연말 결산', 0), ('기록', 1), ('갓생', 0), ('행복 순위', 1), ('운동', 0), ('몰입', 1), ('무위', 0)]
    x = 8
    for i, (t, r) in enumerate(ticks):
        cv.put(x, 12, '|', HI if i >= 4 else '')
        cv.put(x, 13 + r, t, HI if i >= 4 else '')
        x += 8
    return cv.pre('fld2')


# ------------------------------------------------------------------ 25 timeline
def monthgrid(ko):
    rows = re.findall(r'^\| (20\d\d)\.(\d+)\.\d+ \| ([^|]+?) \|', ko, re.M)
    from collections import Counter, OrderedDict
    cnt = Counter((f.strip(), (int(y) - 2025) * 12 + int(m) - 1) for y, m, f in rows)
    fields = Counter(f.strip() for _, _, f in rows)
    order = [f for f, _ in fields.most_common()]
    cv = Cv(10 + 48 + 2, len(order) + 4)
    cv.put(10, 0, '2025')
    cv.put(34, 0, '2026', HI)
    for m in range(24):
        if m % 3 == 0: cv.put(10 + m * 2, 1, str(m % 12 + 1), HI if m >= 12 else '')
    for r, f in enumerate(order):
        cv.put(0, 3 + r, f)
        for m in range(24):
            n = cnt.get((f, m), 0)
            if n: cv.put(10 + m * 2, 3 + r, '●' if n == 1 else '■', HI if m >= 12 else '')
    return cv.pre('mog'), len(rows)


# ------------------------------------------------------------------ 27 Apple
def slabs():
    cv = Cv(60, 12)
    S = [
        (1977, ['┌───┐', '│▒▒▒│', '│▒▒▒│', '│▒▒▒│', '└───┘']),
        (1998, ['╭───╮', '│░░░│', '│░○░│', '│░░░│', '╰───╯']),
        (2001, ['╭─╮', '│ │', '│ │', '│○│', '╰─╯']),
        (2010, ['╭╮', '││', '││', '││', '╰╯']),
        (2025, ['╭──╮', '│░▒│', '│▒░│', '╰──╯']),
    ]
    for k, (yr, spr) in enumerate(S):
        x = k * 12 + 2
        top = 6 - len(spr)
        for r, ln in enumerate(spr): cv.put(x + (10 - width(ln)) // 2, top + r, ln, HI if k == 4 else '')
        cv.put(x + 3, 8, str(yr), HI if k == 4 else '')
    for k, nm in enumerate(['베이지', '반투명', '흰색', '알루미늄', '유리']):
        cv.put(k * 12 + 2 + (10 - width(nm)) // 2, 10, nm, HI if k == 4 else '')
    return cv.pre('slb')


# ------------------------------------------------------------------ 30 indie distribution
def rig():
    totals = [57, 51, 60, 58, 56, 58, 82, 80, 66, 56, 52, 65, 42]
    cv = Cv(54, 15)
    mx = max(totals)
    for i, t in enumerate(totals):
        x = 2 + i * 4
        h = max(1, round(t / mx * 10))
        k = HI if i == 12 else ''
        cv.put(x, 0, '▼', k)
        for r in range(h): cv.put(x, 1 + r, '▒', k)
        cv.put(x, 12, f'{11 + i:02d}', k)
    cv.put(0, 11, '▔' * 27)
    return cv.pre('rig')


# ------------------------------------------------------------------ 42 culture budget
def steps():
    data = [(2009, 27672), (2012, 37194), (2013, 41048), (2014, 44224), (2015, 49959), (2016, 54948), (2017, 56971),
            (2018, 52578), (2019, 59233), (2020, 64803), (2021, 68637), (2022, 73968), (2023, 67408), (2024, 69545),
            (2025, 70672), (2026, 78555), (2027, 96307)]
    gov = [('이명박', 3), ('박근혜', 4), ('문재인', 5), ('윤석열', 3), ('이재명', 2)]
    H, oy = 8, 1
    cv = Cv(54, H + 5)
    mx = 100000
    blocks = ' ▁▂▃▄▅▆▇█'
    for i, (y, v) in enumerate(data):
        x = 1 + i * 3
        lv = v / mx * H * 8
        k = HI if i == len(data) - 1 else ''
        for r in range(H):
            n = int(max(0, min(8, lv - r * 8)))
            if n > 0: cv.put(x, oy + H - 1 - r, blocks[n], k)
        cv.put(x, oy + H, f'{y % 100:02d}', k)
    cv.put(36, 0, '2027  96,307억 원', HI)
    i = 0
    for name, n in gov:
        gw = n * 3 - 1
        cv.put(1 + i * 3, oy + H + 1, '└' + '─' * ((gw - 4) // 2) + '┘' if gw >= 4 else '')
        cv.put(1 + i * 3, oy + H + 2, name)
        i += n
    return cv.pre('stp')


# ------------------------------------------------------------------ 44 IP
def chain():
    ev = [(1998, '영국 창조산업 정의'), (2002, '일본 지적재산기본법'), (2011, '한국 지식재산기본법'),
          (2017, '콘텐츠 IP 산업 활성화'), (2023, '콘텐츠 IP 펀드 1,500억 원'), (2025, '국정과제 103번'), (2026, '개정 저작권법')]
    cv = Cv(56, len(ev) * 2 + 9)
    cv.put(8, 0, '━━┳━━')
    y = 1
    for yr, t in ev:
        cv.put(10, y, '│')
        cv.put(9, y + 1, '(○)')
        cv.put(15, y + 1, str(yr), HI)
        cv.put(21, y + 1, t)
        y += 2
    cv.put(10, y, '│')
    I = ['███', ' █ ', ' █ ', ' █ ', '███']
    P = ['██ ', '█ █', '██ ', '█  ', '█  ']
    for r in range(5):
        for j, c in enumerate(I[r]):
            if c == '█': cv.put(5 + j * 2, y + 1 + r, '█', HI)
        for j, c in enumerate(P[r]):
            if c == '█': cv.put(14 + j * 2, y + 1 + r, '█', HI)
    return cv.pre('chn')


# ------------------------------------------------------------------ 45 arts market
def ticket():
    cv = Cv(62, 14)
    cv.box(0, 0, 40, 12)
    for r in range(10):
        for c in range(10):
            on = r * 10 + c < 83
            cv.put(4 + c * 3, 1 + r, '■' if on else '□', HI if on else '')
    for r in range(0, 12): cv.put(41, r, ':')
    cv.put(44, 3, '수도권', HI)
    cv.put(44, 4, '82.7%', HI)
    cv.put(44, 7, '나머지')
    cv.put(44, 8, '17.3%')
    cv.put(2, 13, '2025 공연 티켓 판매액 1조 7,326억 원')
    return cv.pre('tkt')


# ------------------------------------------------------------------ 47 MZ
def flap():
    cv = Cv(46, 19)
    cv.put(0, 0, '2025 상반기 광주 순유출 행선지', HI)
    for i, nm in enumerate(['전남', '서울', '경기', '충남', '인천']):
        y = 2 + i * 3
        cv.put(0, y + 1, str(i + 1))
        cv.put(4, y, '┌─┬─┐'); cv.put(4, y + 2, '└─┴─┘')
        a, b = nm
        cv.put(4, y + 1, '│'); cv.put(6, y + 1, a, HI if i == 0 else '')
        cv.put(8, y + 1, '│'); cv.put(10, y + 1, b, HI if i == 0 else '')
        cv.put(12, y + 1, '│')
    cv.put(0, 18, '20대 순이동률')
    cv.put(16, 18, '광주 -3.0%', HI)
    cv.put(30, 18, '전남 -3.1%')
    return cv.pre('flp')


# ------------------------------------------------------------------ 55 streaming payouts
def splitbar():
    W = 52
    cv = Cv(W + 2, 12)
    cv.put(0, 0, '같은 돈 13,000원을 나누면')
    def bar(y, a, b, label):
        na = max(1, round(a / (a + b) * (W // 2)))
        nb = W // 2 - na
        cv.put(0, y, label)
        cv.put(0, y + 1, '█' * na)
        cv.put(2 * na, y + 1, '░' * nb, HI)
        cv.put(0, y + 2, f'대형 가수 {a:,}')
        s = f'작은 팀 {b:,}'
        cv.put(W - width(s), y + 2, s, HI)
    bar(2, 12743, 257, '비례배분')
    bar(7, 6435, 6565, '이용자 중심')
    return cv.pre('spb')


# ------------------------------------------------------------------ 65 theater year
def seats():
    mon = [(0, 1, 0), (0, 2, 0), (1, 4, 0), (2, 9, 17), (4, 9, 15), (3, 12, 18), (2, 6, 15), (1, 5, 17), (10, 9, 12), (3, 5, 18), (4, 7, 17), (3, 9, 9)]
    cv = Cv(50, 16)
    cv.center(0, '▔' * 12 + ' 무대 ' + '▔' * 12, '', 4, 50)
    for i, (pl, en, rt) in enumerate(mon):
        y = 2 + i
        cv.put(0, y, f'{i + 1}월')
        s = [('o', '')] * en + [('@', HI)] * pl + [('#', '')] * rt
        x0 = 4 + (46 - len(s)) // 2
        for j, (c, k) in enumerate(s): cv.put(x0 + j, y, c, k)
    cv.put(4, 15, '@ 기획   o 시립예술단   # 대관')
    return cv.pre('sea')


# ------------------------------------------------------------------ 70 ten arts
def tiles():
    cv = Cv(62, 13)
    T = [('Ar', '건축'), ('Sc', '조각'), ('Vi', '시각'), ('Mu', '음악'), ('Li', '문학'),
         ('Pe', '공연'), ('Ci', '영화'), ('Me', '미디어'), ('Co', '만화'), ('Ga', '게임')]
    for n, (sym, nm) in enumerate(T):
        r, c = divmod(n, 5)
        x, y = c * 12, r * 7
        k = HI if n == 6 else ''
        cv.box(x, y, 10, 6, k, 'sharp')
        cv.put(x + 2, y + 1, str(n + 1), k)
        cv.put(x + 4, y + 2, sym, k)
        cv.center(y + 4, nm, k, x, x + 10)
    return cv.pre('til')


# ------------------------------------------------------------------ 80 AI-era institutions
def temple():
    cv = Cv(60, 16)
    for r in range(6):
        half = 4 + r * 4
        cv.put(30 - half, r, '░' * (half))
    cv.put(4, 6, '▀' * 26)
    cv.center(3, ' 기억 · 판단 · 만남 ', HI, 0, 60)
    for i in range(10):
        x = 7 + i * 5
        for r in range(7, 12): cv.put(x, r, '║')
    cv.put(4, 12, '▄' * 26)
    cv.put(2, 13, '▄' * 28)
    cv.center(15, '열 개 사업 · 2027~2030', '', 0, 60)
    return cv.pre('tpl')


# ------------------------------------------------------------------ 85 statutory plans
def gantt():
    y0 = 2011
    cv = Cv(62, 11)
    P = [('문화진흥', [(2015, 2019, 'p'), (2020, 2022, 'g'), (2023, 2027, 'p')]),
         ('지역문화', [(2015, 2019, 'p'), (2020, 2024, 'p'), (2025, 2025, 'g'), (2026, 2030, 'p')]),
         ('콘텐츠산업', [(2011, 2013, 'p'), (2014, 2016, 'p'), (2017, 2023, 'g'), (2024, 2024, 'a')]),
         ('공예문화', [(2018, 2022, 'p'), (2023, 2025, 'g'), (2026, 2030, 'p')])]
    for yr in (2011, 2015, 2020, 2025, 2030): cv.put(14 + (yr - y0) * 2, 0, str(yr)[2:], '')
    for i, (nm, segs) in enumerate(P):
        y = 2 + i * 2
        cv.put(0, y, nm)
        for a, b, kind in segs:
            for yr in range(a, b + 1):
                x = 14 + (yr - y0) * 2
                if kind == 'p': cv.put(x, y, '█')
                elif kind == 'g': cv.put(x, y, '░', HI)
                else: cv.put(x, y, '◆')
    cv.put(0, 10, '█ 계획 기간   ░ 비어 있는 해   ◆ 발표')
    return cv.pre('gnt')


# ------------------------------------------------------------------ 99 nonsense
def nametag():
    cv = Cv(42, 9)
    cv.box(0, 0, 42, 9, HI, 'round')
    cv.center(2, '안녕하세요', '', 0, 42)
    cv.center(3, '저는 이런 걸 좋아합니다', '', 0, 42)
    cv.center(5, '별  걸  다', HI, 0, 42)
    cv.put(4, 6, '_' * 34)
    return cv.pre('nmt')


def hammock():
    cv = Cv(58, 10)
    trunk = ['  ,@@@@,  ', ' @@@@@@@@ ', "  `@@@@'  ", '    ||    ', '    ||    ', '    ||    ', '    ||    ', '    ||    ']
    for r, ln in enumerate(trunk):
        cv.put(0, r + 1, ln); cv.put(47, r + 1, ln)
    cv.put(6, 5, '-----_.-' + '~' * 26 + '-._-----')
    cv.put(13, 6, "`-._" + '_' * 22 + "_.-'")
    cv.put(22, 3, 'z  Z  z', HI)
    return cv.pre('ham')


def level():
    cv = Cv(60, 7)
    cv.put(0, 0, '┌' + '─' * 28 + '┐')
    cv.put(0, 1, '│'); cv.put(58, 1, '│')
    cv.put(0, 2, '└' + '─' * 28 + '┘')
    cv.put(21, 1, '¦' if False else ':'); cv.put(37, 1, ':')
    cv.put(27, 1, '|'); cv.put(31, 1, '|')
    cv.put(33, 1, 'O', HI)
    cv.put(29, 3, '▲')
    cv.put(23, 4, '정중앙')
    cv.put(33, 3, '↑', HI)
    cv.put(33, 4, '여기', HI)
    cv.put(23, 6, '이만하면 됨', HI)
    return cv.pre('lvl')




# ------------------------------------------------------------------ 71 grammar of AI creation 2
def drift():
    """The rule-breaking grammar that becomes the rule: a field of identical strokes, one stroke breaks it, the next rows follow it."""
    rnd = random.Random(71)
    W, H = 40, 12
    cells = [(r, c) for r in range(H) for c in range(W)]
    rnd.shuffle(cells)
    rank = {rc: i for i, rc in enumerate(cells)}
    cv = Cv(W + 2, H)
    for r in range(H):
        share = (r / (H - 1)) ** 1.6
        for c in range(W):
            broke = (rank[(r, c)] / len(cells)) < share * .98 + (.004 if r == 1 else 0) or (r == 1 and c == 17)
            cv.put(c, r, '/' if broke else '|', HI if broke else '')
    return cv.pre('dft')


# ------------------------------------------------------------------ 20 archetypes: four diffusion models in 245 days
def ruler245():
    cv = Cv(60, 9)
    pts = [(0, 'LDM', '0'), (114, 'DALL-E 2', '114'), (154, 'Imagen', '154'), (245, 'Stable Diffusion', '245')]
    x0, x1 = 2, 56
    cv.put(x0, 4, '+' + '-' * (x1 - x0 - 1) + '+')
    for d in range(0, 246, 10):
        cv.put(x0 + round(d / 245 * (x1 - x0)), 5, '|' if d % 50 == 0 else "'")
    for i, (d, nm, lab) in enumerate(pts):
        x = x0 + round(d / 245 * (x1 - x0))
        k = HI if i == 3 else ''
        for r in range(1 + (i % 2) * 2, 4): cv.put(x, r, '|', k)
        top = 1 + (i % 2) * 2
        t = nm
        cv.put(min(x, 60 - width(t)) if i == 3 else x, top - 1 if top > 0 else 0, t, k)
        cv.put(x - len(lab) // 2 if x > 2 else x, 6, lab, k)
    cv.put(0, 8, '일 (잠재 확산 논문 제출일부터)')
    return cv.pre('r245')


# ------------------------------------------------------------------ 00 gwangju names: the signboard that came down
def signboard():
    cv = Cv(48, 9)
    name = '광주광역시'
    cv.box(0, 0, 48, 9, '', 'sharp')
    for r in range(5):
        t = ''.join(c if (i * 7 + r * 3) % 5 >= min(4, r) else '░' for i, c in enumerate(name))
        if r == 4: t = '░' * len(name)
        cv.center(1 + r, ' '.join(t), HI if r == 0 else '', 2, 46)
    cv.center(7, '1995.1.1 ~ 2026.6.30', '', 2, 46)
    return cv.pre('sgn')


# ------------------------------------------------------------------ 16 meritocracy: a balance
def balance():
    cv = Cv(60, 15)
    xl, xr = 6, 52
    row = lambda x: 2 + (x - xl) * 3 // (xr - xl)
    for x in range(xl, xr + 1): cv.put(x, row(x), '_')
    cv.put(29, 2, '▲')
    for r in range(row(29) + 1, 13): cv.put(29, r, '|')
    cv.put(24, 13, '▔' * 6)
    for x, k in ((xl, ''), (xr, HI)):
        r0 = row(x)
        for r in range(r0 + 1, r0 + 4): cv.put(x, r, '|', k)
        cv.put(x - 5, r0 + 4, '\\________/', k)
    cv.put(xl - 5, row(xl) + 5, '노력하면 성공한다')
    cv.put(xl - 5, row(xl) + 6, '21.3%')
    cv.put(xr - 16, row(xr) + 5, '능력대로 보상 77.5%', HI)
    return cv.pre('bal')


# ------------------------------------------------------------------ 18 individualization: a block at night
def nightblock():
    rnd = random.Random(361)
    lit = set(rnd.sample(range(100), 36))
    cv = Cv(46, 14)
    cv.box(0, 0, 46, 13, '', 'sharp')
    for i in range(100):
        r, c = divmod(i, 10)
        cv.put(3 + c * 4, 1 + r, '■' if i in lit else '□', HI if i in lit else '')
    cv.put(2, 12, '1인 가구 36.1%', HI)
    return cv.pre('nbk')


# ------------------------------------------------------------------ 19 trauma: a field of dots
def dotfield():
    rnd = random.Random(988)
    cv = Cv(60, 13)
    cells = [(r, c) for r in range(9) for c in range(12)]
    rnd.shuffle(cells)
    big = set(cells[:9]); skip = set(cells[9:10])
    for r, c in sorted(cells):
        if (r, c) in skip: continue
        x = 2 + c * 5 + rnd.randint(0, 2); y = 1 + r + (1 if rnd.random() < .0 else 0)
        if (r, c) in big: cv.put(x, y, '●', HI)
        else: cv.put(x, y, '·')
    cv.put(2, 11, '겪은 사람 98.8%')
    cv.put(24, 11, '그중 장애 가능 약 9%', HI)
    return cv.pre('dtf')


# ------------------------------------------------------------------ 71: film strip of the third to eighth arts
def filmstrip():
    cv = Cv(62, 9)
    arts = [(3, '시각'), (4, '음악'), (5, '문학'), (6, '공연'), (7, '영화'), (8, '미디어')]
    for x in range(0, 60, 4):
        cv.put(x, 0, '□'); cv.put(x, 8, '□')
    for i, (n, nm) in enumerate(arts):
        x = i * 10
        k = HI if n == 7 else ''
        cv.box(x, 2, 10, 5, k, 'sharp')
        cv.put(x + 2, 3, str(n), k)
        cv.center(5, nm, k, x, x + 10)
    cv.put(0, 1, '')
    return cv.pre('flm')


# ------------------------------------------------------------------ 73-77 nanobanana series
def wall_label():
    cv = Cv(48, 12)
    cv.box(0, 0, 48, 12, '', 'sharp')
    cv.put(4, 2, '작가'); cv.put(12, 2, '_' * 20)
    cv.put(4, 3, '제목'); cv.put(12, 3, '_' * 20)
    cv.put(4, 4, '재료'); cv.put(12, 4, '_' * 20)
    cv.put(4, 6, '[ ]', HI); cv.put(10, 6, '예술이 되는 조건')
    cv.put(4, 8, '[ ]', HI); cv.put(10, 8, '예술로 받아들여지는 조건')
    return cv.pre('wlb')


def promptflow():
    cv = Cv(60, 9)
    cv.put(2, 3, '프롬프트'); cv.put(16, 3, '───▶' if False else '─' * 3 + '▶')
    cv.box(26, 2, 14, 3, '', 'round'); cv.put(29, 3, '모델')
    cv.put(41, 3, '─' * 3 + '▶'); cv.put(51, 3, '결과물')
    for x in (3, 29, 52): cv.put(x, 1, '?', HI)
    cv.put(2, 6, '작품은 어디에 있는가', HI)
    cv.put(26, 7, '무엇을 본뜨는가')
    return cv.pre('pfl')


def tugrope():
    cv = Cv(60, 7)
    cv.put(0, 2, 'o'); cv.put(58, 2, 'o')
    cv.put(2, 2, '=' * 20 + '+' + '=' * 14, '')
    cv.put(2, 2, '=' * 55)
    cv.put(28, 1, '▼', HI); cv.put(28, 2, '+', HI)
    cv.put(0, 4, '갖는 쪽'); cv.put(46, 4, '답하는 쪽')
    cv.put(23, 5, '한 사람인가?', HI)
    return cv.pre('tug')


def stairs11():
    cv = Cv(60, 13)
    for i in range(10):
        x = 2 + i * 5
        h = i + 1
        for r in range(h): cv.put(x, 11 - r, '▓▓')
        cv.put(x, 12, f'{i + 1:>2}')
    x = 2 + 10 * 5
    for r in range(11): cv.put(x, 11 - r, '░░' if r in (0, 10) else '┆', HI)
    cv.put(x, 12, '11', HI)
    cv.put(x - 2, 0, '?', HI)
    return cv.pre('st11')


def venn():
    cv = Cv(60, 13)
    for t in range(0, 360, 2):
        a = math.radians(t)
        cv.put(int(round(23 + 20 * math.cos(a))), int(round(6 + 5.6 * math.sin(a))), '·')
        cv.put(int(round(37 + 20 * math.cos(a))), int(round(6 + 5.6 * math.sin(a))), '·')
    cv.put(6, 6, '하위문화'); cv.put(46, 6, '문화행정')
    cv.put(30, 6, '답?', HI)
    return cv.pre('vnn')


# ------------------------------------------------------------------ openings
def slider():
    cv = Cv(60, 5)
    cv.put(0, 1, '만드는 쪽'); cv.put(51, 1, '고르는 쪽')
    cv.put(10, 1, '━' * 20)
    cv.put(11, 2, '|'.join([''] * 1)); 
    for i in range(0, 40, 4): cv.put(10 + i, 3, '|')
    cv.put(38, 1, '●', HI)
    return cv.pre('sld')


def movingbox():
    cv = Cv(46, 9)
    cv.put(8, 0, '○'); cv.put(16, 1, '△'); cv.put(26, 0, '◇'); cv.put(34, 2, '□')
    cv.put(6, 3, '╱' if False else '/'); cv.put(24, 3, '\\')
    cv.box(4, 4, 26, 5, '', 'sharp')
    cv.put(8, 6, '이삿짐', '')
    cv.put(40, 5, '▲', HI)
    return cv.pre('mvb')


def lantern():
    cv = Cv(30, 11)
    cv.put(10, 0, '.-"""-.'); cv.put(8, 1, '/       \\'); cv.put(8, 2, '|       |'); cv.put(9, 3, '\\     /'); cv.put(11, 4, "'-...-'")
    for r in range(5, 7): cv.put(14, r, '|')
    cv.box(8, 7, 12, 3, HI, 'sharp'); cv.put(11, 8, '이름', HI)
    return cv.pre('ltn')


# ------------------------------------------------------------------ 20 self-esteem: James's fraction
def fraction():
    cv = Cv(60, 9)
    cv.put(0, 0, '성공', '')
    cv.put(6, 0, '█' * 8)
    cv.put(0, 2, '─' * 14 + '━' * 0, '')
    cv.put(0, 2, '─' * 14)
    cv.put(0, 4, '포부')
    cv.put(6, 4, '█' * 20, HI)
    cv.put(31, 2, '= 자존감', HI)
    cv.put(0, 6, '1890, 제임스의 공식')
    cv.put(0, 7, '밑이 길수록 값은 작다')
    return cv.pre('frc')


# ------------------------------------------------------------------ 48 internet culture
def addressbar():
    cv = Cv(58, 15)
    cv.box(0, 0, 56, 13)
    cv.put(3, 1, '<  >  jeonnam-gwangju.go.kr', HI)
    for c in range(1, 55): cv.put(c, 2, '-')
    cands = ['jeonnamgwangju.go.kr', 'jeonnam-gwangju.go.kr', 'jngj.go.kr', 'jn-gj.go.kr',
             'jg.go.kr', 'jgunion.go.kr', 'jgcity.go.kr']
    for i, a in enumerate(cands):
        y = 3 + i
        hi = (i == 1)
        cv.put(3, y, '>' if hi else ' ', HI if hi else '')
        cv.put(5, y, a, HI if hi else '')
    cv.put(34, 4, '2026.7.1 임시 누리집', HI)
    cv.put(3, 11, '후보 일곱 개, 설문 4.9~4.30')
    cv.put(2, 14, '약칭은 광주특별시, 주소에는 두 이름이 모두 있다')
    return cv.pre('adr')

# ------------------------------------------------------------------ 93 Talk Talk, Spirit of Eden: the cassette handed to EMI
def cassette():
    cv = Cv(60, 17)
    cv.box(0, 0, 60, 17, '', 'sharp')
    cv.put(3, 1, '1988.2.24~3.1  EMI에 건넨 카세트')
    cv.box(3, 3, 54, 6, '', 'sharp')
    cv.put(5, 4, 'A면  The Rainbow 9:05  Eden 6:37  Desire 6:57')
    cv.put(5, 5, 'B면  Inheritance 5:16  I Believe in You 6:11')
    cv.put(10, 6, 'Wealth 6:35')
    cv.put(5, 7, '40:41', HI)
    # the reels: the left one still wound full, the right one nearly bare
    cv.box(14, 10, 32, 5, '', 'sharp')
    cv.put(18, 11, '◉◉◉'); cv.put(16, 12, '◉◉◉◉◉'); cv.put(18, 13, '◉◉◉')
    cv.put(26, 12, '════')
    cv.put(37, 11, '○'); cv.put(35, 12, '○○'); cv.put(37, 13, '○')
    cv.put(3, 11, '석 달 기한')
    cv.put(47, 10, '법원 계산', HI); cv.put(47, 11, '2.28→5.28', HI)
    cv.put(47, 13, 'EMI 주장'); cv.put(47, 14, '3.25→6.25')
    cv.put(3, 15, '통지는 6월 14일')
    return cv.pre('cst')


# ------------------------------------------------------------------ 92 Woo Huijun
def bassneck():
    """Four strings for the four releases, one 'O' per track; the winning song of the Korean Music Awards marked."""
    rows = [('정규 1집', 9, '38:47'), ('EP 1', 6, '22:59'), ('EP 2', 5, '23:11'), ('정규 2집', 15, '48:28')]
    cv = Cv(62, 13)
    for i, (name, n, t) in enumerate(rows):
        y = 2 + i * 2
        cv.put(0, y, name)
        cv.put(9, y, '|')
        x = 10
        for j in range(n):
            if i == 3 and j == 7:
                cv.put(x, y, ' '); x += 2
            mark = 'O'
            k = ''
            if i == 0 and j == 6:
                mark, k = '@', HI
            cv.put(x, y, '-' + mark, k)
            x += 2
        cv.put(x, y, '-' * max(0, 41 - x))
        cv.put(44, y, '%d곡 %s' % (n, t))
    cv.put(10, 10, '4장 35곡 133:25')
    cv.put(10, 12, '@', HI)
    cv.put(12, 12, '넓은 집, 최우수 얼터너티브 록 노래', HI)
    return cv.pre('bsn')


# ------------------------------------------------------------------ 92 Talk Talk, Laughing Stock: the drum microphone 30 feet away
def wessex():
    cv = Cv(58, 17)
    cv.put(0, 0, '+' + '-' * 39 + '+'); cv.put(0, 14, '+' + '-' * 39 + '+')
    for y in range(1, 14): cv.put(0, y, '|'); cv.put(40, y, '|')
    cv.put(40, 3, '+' + '-' * 15 + '+'); cv.put(40, 11, '+' + '-' * 15 + '+')
    for y in range(4, 11): cv.put(56, y, '|')
    for y in range(5, 10): cv.put(40, y, '#', HI)
    cv.put(2, 1, '웨섹스 스튜디오 1번 방, 15m x 10m')
    cv.put(43, 6, '조정실'); cv.put(43, 7, '6m x 5m'); cv.put(37, 4, '창', HI)
    cv.put(6, 6, '  o  '); cv.put(6, 7, '(o@o)'); cv.put(6, 8, ' `-\' ')
    cv.put(7, 10, '드럼')
    cv.put(12, 7, '.' * 19, HI); cv.put(32, 7, '●', HI)
    cv.put(12, 4, '30피트 = 약 9.1m', HI); cv.put(30, 5, '마이크', HI)
    cv.put(12, 9, '소리가 건너는 데 26.7ms', HI)
    cv.put(0, 16, '|' + '-' * 12 + '|'); cv.put(15, 16, '5m')
    return cv.pre('wsx')


def cassette():
    """The cassette of Lights of the Factory (1978): side A the song-gut, side B the accompaniment only. 2,000 copies in the first run."""
    cv = Cv(58, 17)
    cv.box(0, 0, 58, 17)
    cv.put(4, 1, 'A면', HI)
    cv.put(9, 1, '노래굿 〈공장의 불빛〉')
    cv.put(4, 2, '1978년 겨울 녹음, 21장면에 노래 21곡')
    cv.box(6, 4, 46, 7, style='sq')
    for cx in (15, 41):
        cv.put(cx - 3, 6, ' .---. ')
        cv.put(cx - 3, 7, '(  o  )')
        cv.put(cx - 3, 8, " '---' ")
    cv.put(19, 7, '=' * 19)
    cv.put(10, 11, '\\___[ ]______________________[ ]___/')
    cv.put(4, 13, '초판 2,000개', HI)
    cv.put(4, 14, '뒷면은 반주만 담아 따라 부르게 했다')
    cv.put(4, 15, '반주는 동방의 빛이 하룻밤에 21곡을 녹음했다')
    return cv.pre('cas')


# ------------------------------------------------------------------ 94 Bark Psychosis, Hex
def nave():
    """The nave of St John's, Stratford: keyboards played through a PA at one end, microphones at the other."""
    cv = Cv(60, 10)
    cv.box(0, 0, 60, 10, '', 'dbl')
    cv.put(4, 1, '교회 한쪽 끝')
    cv.put(40, 1, '반대쪽 끝')
    cv.put(4, 3, '건반')
    cv.put(9, 3, '──▶')
    cv.put(16, 3, '▐█▌', HI)
    cv.put(23, 3, ')))   )))   )))   )))', HI)
    cv.put(47, 3, '●  ●  ●')
    cv.put(18, 4, 'PA', HI)
    cv.put(46, 4, '마이크 여럿')
    cv.put(4, 6, '교회 안을 건너온 소리를 다시 녹음했다')
    cv.put(4, 7, '믹스에서는 스테레오 좌우 두 페이더면 됐다')
    return cv.pre('nav')


FUNCS = {
    'digital-transition': lot, 'taste-part1': idcard, 'taste-part2': vitrine, 'taste-part3': funnel,
    'keywords-mbti': mbtigrid, 'keywords-gaslighting': gaslamps, 'politics-without-politics': ring,
    'living-without-story': flatday, 'apple-industrial-design': slabs, 'indie-distribution': rig,
    'lee-government-culture-policy': steps, 'ip-state-obsession': chain, 'korean-arts-market': ticket,
    'mz-generation-jeonnam-gwangju': flap, 'streaming-payouts': splitbar, 'venue-year': seats,
    'nanobanana-1': wall_label, 'nanobanana-2': promptflow, 'nanobanana-3': tugrope, 'nanobanana-4': stairs11,
    'nanobanana-5': venn,
    'keywords-self-esteem': fraction,
    'archetypes-zeitgeist-ai': ruler245, 'gwangju-names': signboard,
    'grammar-ai-creation': tiles, 'grammar-ai-creation-2': filmstrip, 'grammar-ai-creation-3': drift, 'keywords-meritocracy': balance,
    'keywords-individualization': nightblock, 'keywords-trauma': dotfield, 'ai-era-institutions': temple, 'statutory-culture-plans': gantt,
    'internet-culture-jeonnam-gwangju': addressbar,
    'woo-huijun-rookie': bassneck,
    'talk-talk-spirit-of-eden': cassette,
    'talk-talk-laughing-stock': wessex,
    'nonsense-1': nametag, 'nonsense-2': hammock, 'nonsense-3': level,
    'bark-psychosis-hex': nave,
    'kim-min-gi': cassette,
}


CAP = {
    'kim-min-gi': ('Drawing: the cassette of Lights of the Factory (1978). Side A holds the song-gut of 21 scenes and 21 songs; the reverse carries only the accompaniment so that workers could sing along. The first run was 2,000 copies.',
                   '그림: 〈공장의 불빛〉(1978) 카세트테이프. 앞면에는 21장면 21곡의 노래굿이, 뒷면에는 따라 부를 수 있도록 반주만 담겼고, 초판은 2,000개였다.'),
    'internet-culture-jeonnam-gwangju': ('Drawing: a browser address bar and the seven candidate addresses for the integrated city website, polled from 9 to 30 April 2026. The second, the one with both names, is the temporary address that opened on 1 July.',
                                         '그림: 브라우저 주소창과 통합특별시 누리집 주소 후보 일곱 개. 2026년 4월 9~30일에 설문으로 물었고, 두 이름이 모두 들어간 둘째 주소가 7월 1일 문을 연 임시 누리집이다.'),
    'digital-transition': ('Drawing: the portrait that sold at Christie\'s in 2018 for 432,500 dollars, against an estimate of 7,000 to 10,000, redrawn as a blur of ten tones in a frame.',
                           '그림: 2018년 크리스티에서 추정가 7,000~10,000달러를 넘겨 432,500달러에 팔린 초상화를 열 단계의 농도로 흐리게 다시 그렸다.'),
    'taste-part1': ('Drawing: an ID card with the name blacked out. What is left to read is what the person likes: the four chips are the subjects of chapters II to V.',
                    '그림: 이름을 지운 신분증. 적힌 것은 좋아하는 것뿐이다. 칩 넷은 이 글 Ⅱ~Ⅴ장의 주제다.'),
    'taste-part2': ('Drawing: a glass case with three shelves. The goods on the top shelf differ, those on the next differ a little, and those on the bottom are all the same. It follows chapters II to IV.',
                    '그림: 선반이 셋인 유리 진열장. 맨 위 칸의 물건은 서로 다르고, 가운데 칸은 조금 다르고, 맨 아래 칸은 모두 같다. 글의 Ⅱ~Ⅳ장 순서를 따랐다.'),
    'taste-part3': ('Drawing: a funnel. The wide mouth is everything on offer; what comes out at the bottom is the one item that plays next. The counts are only for the shape.',
                    '그림: 깔때기. 넓은 입구는 놓여 있는 선택지 전부이고, 아래로 나오는 것은 다음에 재생되는 하나다. 개수는 모양을 위한 것이다.'),
    'keywords-mbti': ('Drawing: the sixteen types as a 4 x 4 table. The row letters (I or E, J or P) and the column letters (S or N, T or F) are orange.',
                      '그림: 열여섯 유형을 4×4 표로 놓았다. 행의 글자(I·E, J·P)와 열의 글자(S·N, T·F)는 주황이다.'),
    'keywords-gaslighting': ('Drawing: six gas lamps, each flame lower than the last, under the years the word moved: play 1938, film 1944, clinical paper 1969, psychoanalytic paper 1981, Abramson 2014, Sweet 2019.',
                             '그림: 가스등 여섯 개. 불꽃이 하나씩 낮아진다. 아래 연도는 이 말이 옮겨 간 순서대로, 1938년 희곡, 1944년 영화, 1969년 임상 논문, 1981년 정신분석 논문, 2014년 에이브럼슨, 2019년 스위트다.'),
    'politics-without-politics': ('Drawing: the subjects of the chapters set on a ring, the middle left empty.',
                                  '그림: 장의 주제를 고리 모양으로 놓고 가운데를 비웠다.'),
    'living-without-story': ('Drawing: above, a story arc from setup to ending; below, a day as a flat line. The first four ticks are the devices of chapter II, the orange three are acts that are complete in themselves (chapter V).',
                             '그림: 위는 발단에서 결말까지 이어지는 이야기의 곡선이고, 아래는 평평한 선으로 그린 하루다. 처음 네 눈금은 Ⅱ장의 장치이고, 주황 셋은 Ⅴ장의 행위가 이미 완결인 일이다.'),
    'apple-industrial-design': ('Drawing: five outlines, one for each era of the article, the corners rounder and the fill thinner with the years.',
                                '그림: 글의 시대마다 하나씩 그린 윤곽 다섯. 해가 갈수록 모서리가 둥글어지고 면이 얇아진다.'),
    'indie-distribution': ('Drawing: thirteen spotlights, 2011 to 2023. The beam is as long as the number of listed Onstage appearances that year (57, 51, 60 ... 82 in 2017, 42 in 2023). The last one is orange.',
                           '그림: 2011년부터 2023년까지 해마다 하나씩 켠 조명 열셋. 빛줄기의 길이는 그해 온스테이지 출연 목록 건수(57, 51, 60 ... 2017년 82, 2023년 42)와 같다. 마지막 해는 주황이다.'),
    'lee-government-culture-policy': ('Drawing: the Ministry of Culture budget as bars, 2009 and 2012 to 2027 (2010 and 2011 are not in the table), grouped by government. The 2027 proposal, 96,307 hundred million won, is orange.',
                                      '그림: 문화체육관광부 예산을 막대로 그렸다. 2009년과 2012~2027년이고(2010·2011년은 표에 없다), 정부별로 묶었다. 2027년 편성안 96,307억 원은 주황이다.'),
    'ip-state-obsession': ('Drawing: a chain hung from a hook, one link for each date in the policy table (1998 to 2026), with IP at the end.',
                           '그림: 고리에 건 사슬. 정책 연표의 날짜(1998~2026년)마다 고리 하나를 달았고, 끝에 IP가 매달려 있다.'),
    'korean-arts-market': ('Drawing: a ticket made of 100 squares. The capital region took 82.7 per cent of 2025 performance ticket sales, shown as 83 orange squares.',
                           '그림: 네모 100칸으로 만든 티켓. 2025년 공연 티켓 판매액에서 수도권 몫 82.7%를 주황 83칸으로 나타냈다.'),
    'mz-generation-jeonnam-gwangju': ('Drawing: a departure board. The first half of 2025: where the largest net outflow from Gwangju went, in order. Below it, the net migration rate of those in their twenties.',
                                      '그림: 출발 안내 전광판. 2025년 상반기에 광주에서 가장 많은 순유출이 향한 곳을 차례대로 적었다. 아래는 20대 순이동률이다.'),
    'streaming-payouts': ('Drawing: the same 13,000 won shared two ways. Pro-rata gives the big act 12,743 and the small act 257; user-centric gives 6,435 and 6,565.',
                          '그림: 같은 13,000원을 두 방식으로 나눈 결과. 비례배분은 대형 가수 12,743원, 작은 팀 257원이고, 이용자 중심은 6,435원과 6,565원이다.'),
    'venue-year': ('Drawing: a seating plan of the year. One mark for each programme in 2025, a row for each month: @ planned (33), o city ensembles (78), # rentals (138).',
                   '그림: 한 해의 좌석 배치도. 2025년 공연 하나에 표시 하나, 한 달이 한 줄이다. @ 기획 33, o 시립예술단 78, # 대관 138.'),
    'grammar-ai-creation': ('Drawing: the ten arts of table 1 as element tiles. The symbols are drawn for the picture. The seventh art, film, is orange.',
                            '그림: 표 1의 열 가지 예술을 원소 칸처럼 늘어놓았다. 기호는 그림을 위해 붙였다. 제7예술인 영화가 주황이다.'),
    'grammar-ai-creation-2': ('Drawing: a film strip of the third to eighth arts, visual art to media art; the seventh, film, is orange.',
                              '그림: 제3예술부터 제8예술까지, 시각예술에서 미디어예술까지를 필름 한 줄에 담았다. 제7예술인 영화가 주황이다.'),
    'grammar-ai-creation-3': ('Drawing: a field of identical strokes. One breaks the pattern, then more follow, until the broken stroke is the pattern (section 8.5, a grammar that breaks the rules becomes the rule).',
                              '그림: 같은 획이 늘어선 판. 하나가 어긋나고, 아래로 갈수록 따르는 획이 늘어 마침내 어긋난 획이 판 전체의 모양이 된다. Ⅷ장 5절 「규칙을 어긴 문법이 규칙이 된다」를 그렸다.'),
    'keywords-meritocracy': ('Drawing: a balance. 21.3% agreed that effort leads to success (2022 survey); 77.5% agreed that pay should follow ability regardless of origin (2025 survey). The heavier pan is orange.',
                             '그림: 저울. 노력하면 성공한다는 데 동의한 사람은 21.3%(2022년 조사), 출신과 무관하게 능력대로 보상받아야 한다는 데 동의한 사람은 77.5%(2025년 조사)다. 무거운 쪽이 주황이다.'),
    'keywords-individualization': ('Drawing: a block of 100 windows at night, 36 lit: the 36.1% of households in 2024 where one person lives alone.',
                                   '그림: 밤의 아파트 창 100개 가운데 36개에 불이 켜졌다. 2024년 1인 가구 36.1%다.'),
    'keywords-trauma': ('Drawing: a hundred dots. In a 2023 Seoul survey 98.8% had been through a potentially traumatic event; after assessment about 9% were judged likely to have a disorder, the nine large dots.',
                        '그림: 점 백 개. 2023년 서울 시민 조사에서 외상 사건을 겪은 사람은 98.8%였고, 평가를 거쳐 장애 가능성이 있다고 본 사람은 약 9%였다. 큰 점 아홉 개다.'),
    'nanobanana-1': ('Drawing: a wall label with its fields left empty and two boxes unticked: the condition for being art, and the condition for being accepted as art.',
                     '그림: 칸을 비워 둔 작품 설명판. 예술이 되는 조건과 예술로 받아들여지는 조건에 표시할 칸이 둘 있다.'),
    'nanobanana-2': ('Drawing: prompt, model, result, with a question mark over each: where the work is, and what it copies.',
                     '그림: 프롬프트, 모델, 결과물을 이은 흐름. 각각 위에 물음표를 달았다. 작품은 어디에 있는가, 무엇을 본뜨는가.'),
    'nanobanana-3': ('Drawing: a tug of rope between the one who holds and the one who answers. The marker sits in the middle.',
                     '그림: 갖는 쪽과 답하는 쪽이 당기는 줄. 표지가 가운데에 있다.'),
    'nanobanana-4': ('Drawing: ten steps for the ten arts and an eleventh, dotted, still open.',
                     '그림: 열 가지 예술의 계단 열 칸과 점선으로 남은 열한 번째 칸.'),
    'nanobanana-5': ('Drawing: two circles, subculture and cultural administration, and the question of whether anything stands where they overlap.',
                     '그림: 하위문화와 문화행정의 두 원. 겹치는 곳에 서 있는 것이 있는가를 묻는다.'),
    'keywords-self-esteem': ('Drawing: James\'s formula of 1890, self-esteem as success over aspiration. The longer the aspiration below, the smaller the value.',
                             '그림: 1890년 제임스의 공식, 자존감은 성공을 포부로 나눈 값이다. 아래의 포부가 길수록 값은 작아진다.'),
    'ai-era-institutions': ('Drawing: a temple front with ten columns, one for each project of the proposal (2027 to 2030). The pediment carries the three words of chapter V: memory, judgment, meeting.',
                            '그림: 기둥이 열 개인 신전. 제안서의 열 개 사업(2027~2030년)이 기둥 하나씩이다. 지붕에는 Ⅴ장의 세 낱말, 기억, 판단, 만남이 적혀 있다.'),
    'statutory-culture-plans': ('Drawing: the periods of four plans on one axis, 2011 to 2030. Orange hatching is a year with no plan in force: culture promotion 2020 to 2022, regional culture 2025, content industry 2017 to 2023, crafts 2023 to 2025.',
                                '그림: 계획 넷의 기간을 2011~2030년 한 축에 놓았다. 주황 빗금은 계획이 없던 해로, 문화진흥 2020~2022년, 지역문화 2025년, 콘텐츠산업 2017~2023년, 공예문화 2023~2025년이다.'),
    'woo-huijun-rookie': ('Drawing: four strings for four releases, one O for each track: 9, 6, 5 and 15 tracks, 133 minutes 25 seconds in all. The second album is split in two discs of 7 and 8. The @ is Spacious House, the song that won Best Alternative Rock Song.',
                          '그림: 앨범 네 장을 현 네 줄로 놓고 곡마다 O 하나를 찍었다. 9곡, 6곡, 5곡, 15곡이고 모두 133분 25초다. 〈선모〉는 7곡과 8곡의 두 장으로 나뉜다. @는 최우수 얼터너티브 록 노래를 받은 〈넓은 집〉이다.'),
    'talk-talk-spirit-of-eden': ('Drawing: the cassette Talk Talk handed to EMI between 24 February and 1 March 1988, with the six tracks and their lengths (40:41 in all). Beside the reels, the two ways of counting three months: the court counted from 28 February, EMI from 25 March, and the notice came on 14 June.',
                                 '그림: 토크 토크가 1988년 2월 24일부터 3월 1일 사이에 EMI에 건넨 카세트와 여섯 곡의 길이(모두 40분 41초). 릴 옆에는 석 달을 세는 두 방법을 적었다. 법원은 2월 28일부터, EMI는 3월 25일부터 셌고, 통지는 6월 14일에 왔다.'),
    'talk-talk-laughing-stock': ('Drawing: the live room of Wessex Studio One seen from above, to scale (15 m by 10 m). The drum microphone stood about 30 feet (9.1 m) from the kit, near the control-room window, so the sound reached it some 26.7 milliseconds late.',
                                 '그림: 웨섹스 스튜디오 1번 방을 위에서 본 도면(15m×10m, 축척대로). 드럼 마이크는 드럼에서 30피트(약 9.1m) 떨어진 조정실 창 가까이에 있었고, 소리는 26.7밀리초 늦게 닿았다.'),
    'bark-psychosis-hex': ('Drawing: the nave of St John\'s Church in Stratford. The keyboards were played through a PA at one end and re-recorded by microphones at the other, as Graham Sutton described it in 1994.',
                           '그림: 스트랫퍼드 세인트 존 교회의 본당. 건반 소리를 한쪽 끝의 PA로 틀고 반대쪽 끝에 세운 마이크로 다시 녹음했다. 1994년 그레이엄 서튼의 설명을 그렸다.'),
    'nonsense-1': ('Drawing: a name tag, filled in.', '그림: 이름표. 칸을 채웠다.'),
    'nonsense-2': ('Drawing: a hammock between two trees.', '그림: 나무 두 그루 사이에 건 해먹.'),
    'nonsense-3': ('Drawing: a spirit level. The bubble is off the centre marks and inside the outer ones.', '그림: 수평계. 기포는 가운데 눈금에서 벗어났지만 바깥 눈금 안에 있다.'),
}


def _mog_caption(n):
    return ('Drawing: the %d entries of the timeline as a grid of months (2025 and 2026) and fields. A dot is one entry, a square two or more in that month.' % n,
            '그림: 연표 %d건을 달(2025·2026년)과 분야로 나눈 격자. 동그라미는 그달 한 건, 네모는 두 건 이상이다.' % n)


def for_article(slug, a):
    if slug == 'opening': return None  # opening letters carry no drawing (editor's instruction)
    if slug == 'record-timeline-2025-2026':
        pre, n = monthgrid(a.get('ko', ''))
        return (pre,) + _mog_caption(n)
    f = FUNCS.get(slug)
    if not f or slug not in CAP: return None
    return (f(),) + CAP[slug]
