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
