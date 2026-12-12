""".webwobble text drawings, one technique per use. Each drawing is made from the article's own material
(its chapter headings, the number on its cover line, its title) and says in its caption what is drawn.
Static output only. GalmuriMono11: half-width cell = 0.5 em, full-width glyphs (Hangul, box drawing, symbols) take two cells.

Techniques in use
  pc_menu     (24 platform migration)  text-mode menu screen of a 1990s Korean online service, menu = the chapters
  kaomoji     (22 short-form memes)     a phone-shaped feed of kaomoji, the share on the cover line counted in rows
  marks       (50 AI music label)       a band of 100 note marks, the cover line's 1 to 3 per cent marked
  mojibake    (60 disappearing web)     the title as it decays into mojibake, line by line, to the cover line's 38 per cent
  homepage    (62 new wave web)         a 1990s personal homepage footer: hit counter, webring, under-construction tape
"""
import html, re

USED = set()  # every character drawn, for the web font subset


def _adv():
    import os
    from fontTools.ttLib import TTFont
    f = TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts-src', 'GalmuriMono11.ttf'))
    cm, hm = f.getBestCmap(), f['hmtx']
    return {u: hm[gn][0] // 600 for u, gn in cm.items()}


ADV = _adv()


def _w(c):
    if ord(c) not in ADV: raise ValueError(f'not in GalmuriMono11: {c!r}')
    return ADV[ord(c)]


def width(s):
    return sum(_w(c) for c in s)


def pad(s, n):
    return s + ' ' * max(0, n - width(s))


def cut(s, n):
    out, w = '', 0
    for c in s:
        if w + _w(c) > n: break
        out += c; w += _w(c)
    return out


def _pre(lines, cls, spans=None):
    """lines: list of str or list of (text, class) runs."""
    out = []
    for ln in lines:
        if isinstance(ln, str): ln = [(ln, '')]
        s = ''
        for t, k in ln:
            USED.update(t)
            s += f'<i class="{k}">{html.escape(t)}</i>' if k else html.escape(t)
        out.append(s.rstrip())
    return f'<pre class="ak {cls}" aria-hidden="true">' + '\n'.join(out) + '</pre>'


def chapters(ko):
    hs = [re.sub(r'^[ⅠⅡⅢⅣⅤⅥⅦⅧⅨⅩ]+\.\s*', '', h).strip() for h in re.findall(r'^## (.+)$', ko, re.M)]
    return [h for h in hs if h not in ('참고문헌', '이 글의 한계')]


# ---------------------------------------------------------------- 24: PC tongsin menu screen
def pc_menu(title, chs, W=64):
    top = '╔' + '═' * (W // 2 - 2) + '╗'
    bot = '╚' + '═' * (W // 2 - 2) + '╝'
    row = lambda s, k='': [('║', ''), (pad(' ' + cut(s, W - 6), W - 4), k), ('║', '')]
    L = [top, row(title, 'hi'), row(''), ]
    for n, c in enumerate(chs, 1):
        L.append(row(f'{n:>2}. {c}'))
    L += [row(''), row(' 0. 처음으로        P. 이전        Q. 끝내기'), bot, [('선택 > ', ''), ('█', 'cur')]]
    return _pre(L, 'pcm')


# ---------------------------------------------------------------- 22: kaomoji feed
FACES = ['(´･ω･`)', '(ﾟ∀ﾟ)', '(・∀・)', '(´∀`)', '(ﾟДﾟ)', '(=ﾟωﾟ)ﾉ', '(*´ω`*)', '(￣▽￣)', '(°ロ°)', '(´；ω；`)']


def kaomoji(share, rows=20, W=28):
    """A feed frame, open on the right; each row is one post in the feed. round(share * rows) rows are the leading platform's (filled marks)."""
    lead = round(share * rows)
    L = ['┌' + '─' * (W // 2), [('│', ''), ('  ▶ SHORTS', 'hi')]]
    for r in range(rows):
        f = FACES[(r * 3) % len(FACES)]
        mark = '■' if r < lead else '□'
        L.append([('│ ', ''), (mark, 'hi' if r < lead else ''), (f' {f}', '')])
    L += ['└' + '─' * (W // 2)]
    return _pre(L, 'kao')


# ---------------------------------------------------------------- 50: note marks
def marks(lo=1, hi=3, n=100, per=25):
    cells = ['♪'] * n
    out = []
    for r in range(0, n, per):
        line = []
        for k in range(r, r + per):
            if k < lo: line.append(('◆', 'hi'))
            elif k < hi: line.append(('◇', 'hi'))
            else: line.append((cells[k], ''))
        out.append(line)
    return _pre(out, 'mrk')


# ---------------------------------------------------------------- 60: mojibake
def _moji(s):
    try:
        return s.encode('utf-8').decode('cp1252', errors='replace')
    except Exception:
        return s


def mojibake(title, share=.38, rows=9):
    """Row k: the first k/(rows-1) * share of the title's characters shown as their UTF-8 bytes read as Windows-1252."""
    L = []
    for k in range(rows):
        n = round(len(title) * share * k / (rows - 1))
        head = ''.join(_moji(c) for c in title[:n])
        head = ''.join(c if c.isprintable() else '?' for c in head)
        L.append([(head, 'hi'), (title[n:], '')])
    return _pre(L, 'moj')


# ---------------------------------------------------------------- 62: homepage footer
def homepage(count):
    tape = '/\\' * 30
    L = [[(tape, 'hi')],
         '',
         '      U N D E R   C O N S T R U C T I O N',
         '',
         [('      you are visitor no. ', ''), (f'{count:09d}', 'hi')],
         '',
         '   [ << prev ]   [ random ]   [ list ]   [ next >> ]',
         '',
         [(tape, 'hi')]]
    return _pre(L, 'hp')


CAPTIONS = {
    'platform-migration': ('Drawing: a text-mode menu of a 1990s Korean online service. The menu items are this article\'s chapters.',
                           '그림: 1990년대 PC통신 메뉴 화면. 메뉴 항목은 이 글의 장 제목이다.'),
    'short-form-meme-circulation': ('Drawing: a short-video feed in kaomoji. Of its 20 rows, the filled ones count the 93.4% of Korean short-form viewers who use YouTube Shorts (2025 Content Usage Survey).',
                                    '그림: 얼굴문자로 그린 숏폼 피드. 스무 줄 가운데 채운 줄은 숏폼 이용자 가운데 유튜브 쇼츠를 쓴다는 응답 93.4%(2025 콘텐츠 이용행태 조사)를 줄 수로 센 것이다.'),
    'deezer-ai-label': ('Drawing: 100 note marks. The orange marks are the 1 to 3% of streams that went to fully AI-generated tracks, as Deezer reported.',
                        '그림: 음표 100개. 주황 표시는 AI가 전부 만든 곡에 돌아간 재생 1~3%로, 디저가 발표한 수치다.'),
    'disappearing-web': ('Drawing: the title, line by line, read in the wrong character set, up to 38% of its letters, the share of 2013 pages that no longer open.',
                         '그림: 제목을 한 줄씩 엉뚱한 문자 집합으로 읽었다. 깨진 글자는 마지막 줄에서 38%로, 2013년 웹 페이지 가운데 열리지 않는 비율이다.'),
    'new-wave-web': ('Drawing: the foot of a 1990s personal homepage. The counter shows Neocities\' site count in January 2026, 1,500,000.',
                     '그림: 1990년대 개인 홈페이지 맨 아래. 방문자 계수기 숫자는 2026년 1월 네오시티즈 사이트 수 150만이다.'),
}


def for_article(slug, a):
    """(pre html, caption en, caption ko) or None."""
    g = lambda fm, k, l: fm.get(f'{k}_{l}') or fm.get(k, '')
    f = a['fm']
    if slug == 'platform-migration':
        pre = pc_menu(g(f, 'title', 'ko'), chapters(a.get('ko', '')))
    elif slug == 'short-form-meme-circulation':
        pre = kaomoji(.934)
    elif slug == 'deezer-ai-label':
        pre = marks()
    elif slug == 'disappearing-web':
        pre = mojibake(g(f, 'title', 'ko'))
    elif slug == 'new-wave-web':
        pre = homepage(1500000)
    else:
        return None
    return (pre,) + CAPTIONS[slug]


# ================================================================ category dividers (print, black page; light ink)
JAMO_L = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'
JAMO_V = 'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'
JAMO_T = ['', 'ㄱ', 'ㄲ', 'ㄳ', 'ㄴ', 'ㄵ', 'ㄶ', 'ㄷ', 'ㄹ', 'ㄺ', 'ㄻ', 'ㄼ', 'ㄽ', 'ㄾ', 'ㄿ', 'ㅀ', 'ㅁ', 'ㅂ', 'ㅄ', 'ㅅ', 'ㅆ', 'ㅇ', 'ㅈ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ']


def _jamo(c):
    o = ord(c) - 0xAC00
    if not 0 <= o < 11172: return [c]
    return [JAMO_L[o // 588], JAMO_V[o % 588 // 28]] + ([JAMO_T[o % 28]] if o % 28 else [])


def jamo(titles, W=60):
    """Philosophy: each title, then the same title taken apart into its letters, a line at a time further."""
    L = []
    for t in titles:
        L.append([(cut(t, W), '')])
        parts = [_jamo(c) for c in t]
        n = len(parts)
        for step in (n // 3, 2 * n // 3, n):
            s = ''.join(''.join(p) for p in parts[:step]) + ''.join(t[step:])
            L.append([(cut(s, W), 'hi' if step == n else '')])
        L.append('')
    return _pre(L[:-1], 'jam')


def tree(arts_chs, W=60):
    """Culture: the pieces and their chapters as a directory tree."""
    L = ['.']
    for k, (no, title, chs) in enumerate(arts_chs):
        last = k == len(arts_chs) - 1
        L.append([('└── ' if last else '├── ', ''), (f'{no:02d} ', 'hi'), (cut(title, W - 8), '')])
        for j, c in enumerate(chs):
            L.append(('    ' if last else '│   ') + ('└── ' if j == len(chs) - 1 else '├── ') + cut(c, W - 8))
    return _pre(L, 'tre')


def bars(rows, unit, W=40):
    """Policy: box-drawing bars, one per value; rows = [(label, value)]. Scale: the largest value fills W cells."""
    rows = [r if len(r) == 3 else (r[0], r[1], f'{r[1]:g}{unit}') for r in rows]
    m = max(r[1] for r in rows)
    L = []
    for lab, v, shown in rows:
        n = round(v / m * W / 2)  # full blocks are two cells wide
        L.append([(pad(lab, 14), ''), ('█' * n, 'hi'), (f' {shown}', '')])
    L.append([(' ' * 14 + '└' + '─' * (W // 2 - 1), '')])
    return _pre(L, 'bar')


def board(rows, W=62):
    """Internet culture: a community board list. rows = [(no, title, author, page)]."""
    head = pad('번호', 6) + pad('제목', W - 26) + '글쓴이'
    L = [[(head, 'hi')], '─' * (W // 2)]
    for no, t, au, pg in rows:
        L.append(pad(f'{no:02d}', 6) + pad(cut(t, W - 28), W - 26) + cut(au, 14) + (f'  {pg}' if pg else ''))
    L.append('─' * (W // 2))
    return _pre(L, 'brd')


def names_band(names, W=62, rows=6):
    """Region: the place names the pieces name, repeated across the band."""
    s = ' · '.join(names) + ' · '
    L, i = [], 0
    for r in range(rows):
        line = ''
        while width(line) < W:
            line += s[i % len(s)]; i += 1
        L.append([(cut(line, W), 'hi' if r % 2 else '')])
    return _pre(L, 'nmb')


def ruler(first, last, per=5):
    """Index: a page ruler of the issue, one mark per five pages (+), a long one per ten (|), a number per fifty."""
    ps = list(range((first + per - 1) // per * per, last + 1, per))
    ticks = ''.join('|' if p % 10 == 0 else '+' for p in ps)
    nums = ''
    for k, p in enumerate(ps):
        if p % 50 == 0: nums += ' ' * (k - len(nums)) + str(p)
    return _pre([nums, [(ticks, 'hi')], [(ticks.replace('+', ' '), 'hi')]], 'rul')


# ================================================================ .play reviews (web heads, print openers)
import math as _m
import random as _r


def phone_chat(rows=(('l', 9), ('r', 5), ('l', 12), ('l', 7), ('r', 3), ('l', 10)), W=34):
    """75 Personal Shopper: a phone screen, the messages blacked out in shade blocks, the last one still being typed."""
    L = ['╭' + '─' * (W // 2) + '╮', [('│', ''), (pad('    ▔▔▔▔', W), ''), ('│', '')], '│' + ' ' * W + '│']
    for side, n in rows:
        bub = '▒' * n
        b_top, b_mid, b_bot = '╭' + '─' * n + '╮', '│' + bub + '│', '╰' + '─' * n + '╯'
        for part in (b_top, b_mid, b_bot):
            s = (' ' + part) if side == 'l' else (' ' * (W - width(part) - 1) + part)
            L.append([('│', ''), (pad(s, W), ''), ('│', '')])
        L.append('│' + ' ' * W + '│')
    for part, k in (('╭' + '─' * 4 + '╮', ''), ('│', ''), ('╰' + '─' * 4 + '╯', '')):
        if part == '│':
            L.append([('│ │', ''), ('●●●', 'hi'), ('│', ''), (' ' * (W - 1 - width('│●●●│')), ''), ('│', '')])
        else:
            L.append([('│', ''), (pad(' ' + part, W), ''), ('│', '')])
    L += ['│' + ' ' * W + '│', '╰' + '─' * (W // 2) + '╯']
    return _pre(L, 'phn')


def field(W=72, H=16, seed=4):
    """76 Lily Chou-Chou: reply markers of a board thread above, a field of grass bent one way by the wind below."""
    rnd = _r.Random(seed)
    L = []
    for k in range(5):  # a thread: each reply quotes the one before
        L.append([(' ' * (2 * k) + '>>' * (k + 1), 'hi'), (' ' + '_' * rnd.randint(8, 22), '')])
    L.append('')
    horizon = 6
    for r in range(H - horizon):
        dens = .18 + .8 * r / (H - horizon - 1)
        lean = '/' if r % 3 else '|'
        row = ''.join((lean if rnd.random() < .7 else '\\' if rnd.random() < .3 else '|') if rnd.random() < dens else ' ' for _ in range(W))
        L.append(row)
    return _pre(L, 'fld')


def crate(names, W=66):
    """77 Shibuya-kei: a record-shop bin seen from the front, index tabs for the names the review follows, sleeves behind."""
    L = []
    x = 2
    tabs, line = [], ''
    for k, n in enumerate(names):
        t = f'┌ {n} ┐'
        tabs.append((x, t, k))
        x += width(t) + 3
    rows_tab = [' ' * W]
    s = ''
    for x0, t, k in tabs:
        s = pad(s, x0) + t
    L.append([(s, 'hi')])
    for r in range(9):  # sleeves, leaning back, one character a sleeve
        L.append(''.join('│' if (c + r) % 2 == 0 else ' ' for c in range(W // 2)))
    L.append('▀' * (W // 2))
    return _pre(L, 'crt')


def waveform(counts, y0, W=None, H=7):
    """78 Korean post-rock: how often each year is named in the review, drawn as a mirrored audio waveform, one column a year."""
    m = max(counts.values()) or 1
    yrs = list(range(y0, max(counts) + 1))
    up, dn = [], []
    for h in range(H, 0, -1):
        up.append(''.join(('█' if counts.get(y, 0) / m * H >= h else ' ') for y in yrs))
    for h in range(1, H + 1):
        dn.append(''.join(('▓' if counts.get(y, 0) / m * H >= h else ' ') for y in yrs))
    axis = ''.join('┼' if y % 10 == 0 else '─' for y in yrs)
    lab = ''
    for k, y in enumerate(yrs):
        if y % 10 == 0 or y == yrs[0] or y == yrs[-1]:
            lab = pad(lab, 2 * k) + str(y)
    return _pre([[(u, '')] for u in up] + [[(axis, 'hi')]] + [[(d, '')] for d in dn] + [lab], 'wav')


def bridges(n=7, W=84):
    """90 Knats: seven bridges over one river, each a different span, for the opening track's title."""
    H = 9
    G = [[' '] * W for _ in range(H)]
    deck = 5
    span = W // n
    for k in range(n):
        x0, x1 = k * span + 1, (k + 1) * span - 1
        mid, half = (x0 + x1) / 2, (x1 - x0) / 2
        kind = k % 4
        for x in range(x0, x1 + 1):
            G[deck][x] = '='
            t = (x - mid) / half
            if kind == 0:  # arch above the deck, hangers down to it
                y = deck - 4 * (1 - t * t)
                yi = min(deck - 1, max(0, round(y)))
                G[yi][x] = '_' if abs(t) < .35 else ('/' if t < 0 else '\\')
                if x % 3 == 0:
                    for yy in range(yi + 1, deck): G[yy][x] = '|'
            elif kind == 1:  # arch below the deck
                y = round(deck + 3 * (1 - t * t))
                if deck < y < H - 1: G[y][x] = '_' if abs(t) < .5 else ('\\' if t < 0 else '/')
            elif kind == 2:  # piers
                if x % 4 == 0:
                    for y in range(deck + 1, H - 1): G[y][x] = '|'
            else:  # truss
                if deck - 2 >= 0: G[deck - 2][x] = '-'
                G[deck - 1][x] = '/' if x % 2 else '\\'
    for x in range(W):
        G[H - 1][x] = '~'
    return _pre([[(''.join(r), 'hi' if i == H - 1 else '')] for i, r in enumerate(G)], 'brg')


DIG = {'3': ['#####', '    #', '    #', ' ####', '    #', '    #', '#####']}


def thirty_three(durs, long_from=480, cell=(3, 2)):
    """91 Hyukoh <33>: the numeral 33 in big type; its cells, in reading order, are handed out to the 14 tracks by length,
    each cell carrying its track number; the two tracks over 8 minutes in orange."""
    cw, ch = cell
    mask = []
    for r in range(7):
        for rr in range(ch):
            line = ''
            for d in '33':
                line += ''.join(c * cw for c in DIG[d][r]) + ' ' * cw
            mask.append(line)
    slots = [(y, x) for y, row in enumerate(mask) for x in range(0, len(row), 2) if row[x] == '#']
    tot = sum(durs)
    owner, acc, k = [], 0, 0
    for s in range(len(slots)):
        while k < len(durs) - 1 and (s + .5) / len(slots) * tot > acc + durs[k]:
            acc += durs[k]; k += 1
        owner.append(k)
    G = [[(' ', '')] * (len(mask[0]) // 2 + 1) for _ in mask]
    for (y, x), o in zip(slots, owner):
        G[y][x // 2] = (f'{o + 1:02d}', 'hi' if durs[o] > long_from else '')
    out = []
    for row in G:
        runs = []
        for t, c in row:
            t = t if len(t) == 2 else '  '
            if runs and runs[-1][1] == c: runs[-1] = (runs[-1][0] + t, c)
            else: runs.append((t, c))
        out.append(runs)
    return _pre(out, 'n33')


CAPTIONS.update({
    'personal-shopper': ('Drawing: a phone conversation with the words blacked out. The last bubble is still being typed.',
                         '그림: 글자를 지운 휴대전화 대화. 마지막 말풍선은 아직 입력 중이다.'),
    'lily-chou-chou': ('Drawing: a board thread, each reply quoting the one before, over a field of grass bent by the wind.',
                       '그림: 앞 글을 인용하며 이어지는 게시판 답글과 바람에 한쪽으로 누운 풀밭.'),
    'shibuya-kei-edge': ('Drawing: a record-shop bin. The index tabs are the names this review follows most: Fishmans, Polaris, Flipper\'s Guitar, Happy End.',
                         '그림: 레코드 가게 진열대. 칸막이 이름은 이 글이 가장 많이 따라가는 이름인 피쉬만즈, 폴라리스, 플리퍼스 기타, 핫피 엔도다.'),
    'korean-post-rock': ('Drawing: a mirrored waveform, one column per year from 1996 to 2026. The height is how often the review names that year.',
                         '그림: 위아래로 대칭인 파형. 1996년부터 2026년까지 한 해가 한 칸이고, 높이는 이 글이 그 해를 적은 횟수다.'),
    'knats-great-day-newcastle': ('Drawing: seven bridges over one river, after the opening track, 7 Bridges to Burn.',
                                  '그림: 강 하나에 걸린 다리 일곱. 첫 곡 〈7 Bridges to Burn〉의 제목에서 가져왔다.'),
    'hyukoh-33': ('Drawing: the numeral 33. Its cells are shared out to the 14 tracks by length, 73 minutes in all, and carry each track\'s number. The two tracks over 8 minutes are orange.',
                  '그림: 숫자 33. 그 칸을 14곡에 곡 길이대로 나눠 주고 곡 번호를 적었다. 모두 73분이고, 8분이 넘는 두 곡은 주황이다.'),
})
HYUKOH_DURS = [287, 382, 275, 507, 278, 280, 140, 379, 253, 243, 503, 293, 338, 245]  # from the review's track list


# ---------------------------------------------------------------- 79 Tagore, For the Flame of Life: rain, one streak a letter
# (date as decimal year, words in the English version, 1 = the two June 1892 letters), the 78 letters of Glimpses of Bengal
TAGORE_LETTERS = [
    (1885.792,146,0),(1887.542,300,0),(1888.458,184,0),(1890.458,630,0),(1891.458,321,0),(1891.458,337,0),
    (1891.042,485,0),(1891.125,722,0),(1891.125,188,0),(1891.125,179,0),(1891.458,266,0),(1891.458,449,0),
    (1891.458,559,0),(1891.458,347,0),(1891.458,179,0),(1891.542,471,0),(1891.625,496,0),(1891.708,332,0),
    (1891.792,552,0),(1891.792,293,0),(1891.792,269,0),(1892.042,432,0),(1892.292,278,0),(1892.375,157,0),
    (1892.375,120,0),(1892.375,780,0),(1892.375,470,0),(1892.375,186,0),(1892.458,208,0),(1892.458,204,0),
    (1892.458,565,1),(1892.458,320,0),(1892.458,213,0),(1892.458,192,0),(1892.458,127,0),(1892.458,344,1),
    (1892.625,315,0),(1892.875,316,0),(1892.958,213,0),(1892.958,330,0),(1893.125,200,0),(1893.125,239,0),
    (1893.125,234,0),(1893.208,255,0),(1893.375,227,0),(1893.375,321,0),(1893.375,155,0),(1893.375,299,0),
    (1893.542,326,0),(1893.542,394,0),(1893.542,232,0),(1893.542,113,0),(1893.625,432,0),(1893.625,278,0),
    (1894.125,181,0),(1894.125,184,0),(1894.208,393,0),(1894.208,447,0),(1894.208,350,0),(1894.458,357,0),
    (1894.625,256,0),(1894.625,352,0),(1894.625,207,0),(1894.625,250,0),(1894.708,252,0),(1894.708,320,0),
    (1894.708,199,0),(1894.792,316,0),(1894.792,180,0),(1894.792,273,0),(1894.958,244,0),(1895.125,416,0),
    (1895.125,201,0),(1895.125,297,0),(1895.542,209,0),(1895.625,200,0),(1895.792,388,0),(1895.958,272,0),
]


def rain(W=160, H=11):
    """Letters of Glimpses of Bengal as rain: one streak per letter in date order, one column each, the length following
    the words in the English letter; the two June 1892 letters (Asarh, postmaster) in orange."""
    L = sorted(TAGORE_LETTERS)
    mw = max(w for _, w, _ in L)
    x0 = (W - 2 * len(L)) // 2 + 1
    G = [[(' ', '')] * W for _ in range(H)]
    first = {}
    for n, (t, w, hi) in enumerate(L):
        c = x0 + 2 * n
        first.setdefault(int(t), c)
        ln = 1 + round((w / mw) ** .5 * (H - 4))
        for y in range(ln):
            G[y][c] = ('|' if y < ln - 1 else '.', 'hi' if hi else '')
    for x in range(W):
        if G[H - 2][x][0] == ' ': G[H - 2][x] = ('~', '')
    lab = [' '] * W
    for yr, c in first.items():
        if yr < 1891 and yr != 1885: continue
        txt = str(yr) if yr != 1885 else '1885~90'
        for k, ch in enumerate(txt):
            if c + k < W: lab[c + k] = ch
    out = []
    for y in range(H - 1):
        runs = []
        for ch, k in G[y]:
            if runs and runs[-1][1] == k: runs[-1] = (runs[-1][0] + ch, k)
            else: runs.append((ch, k))
        out.append(runs)
    out.append([(''.join(lab), '')])
    return _pre(out, 'rai')


CAPTIONS['tagore-flame-of-life'] = (
    'Drawing: rain. One streak for each of the 78 letters in Glimpses of Bengal, set side by side in date order from 1885 to 1895, its length following the words in the letter. The two orange streaks are the June 1892 letters about the first day of Asarh and about the postmaster.',
    '그림: 비. 『Glimpses of Bengal』 편지 78통을 날짜순으로 한 통에 한 줄씩 1885년부터 1895년까지 나란히 세웠고, 줄기의 길이는 편지의 단어 수를 따른다. 주황 둘은 1892년 6월의 편지로, 하나는 아사르 첫날을 쓴 편지고 하나는 우체국장이 찾아온 날의 편지다.')


def _years(text, y0, y1):
    from collections import Counter
    return Counter(int(y) for y in re.findall(r'(?<!\d)((?:19|20)\d\d)(?!\d)', text) if y0 <= int(y) <= y1)


_for_article_base = for_article


def for_article(slug, a):
    if slug == 'personal-shopper': pre = phone_chat()
    elif slug == 'lily-chou-chou': pre = field()
    elif slug == 'shibuya-kei-edge': pre = crate(['FISHMANS', 'POLARIS', "FLIPPER'S GUITAR", 'HAPPY END'])
    elif slug == 'korean-post-rock':
        body = re.sub(r'\n\d+\. .*', '', a.get('ko', ''))  # names in the text, not in the reference list
        pre = waveform(_years(body, 1996, 2026), 1996)
    elif slug == 'knats-great-day-newcastle': pre = bridges()
    elif slug == 'hyukoh-33': pre = thirty_three(HYUKOH_DURS)
    elif slug == 'tagore-flame-of-life': pre = rain()
    else: return _for_article_base(slug, a)
    return (pre,) + CAPTIONS[slug]
