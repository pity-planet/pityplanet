#!/usr/bin/env python3
""".webwobble magazine builder (site root).

Content lives in content/issues/NN/ (see content/README.md). Run:
    python3 tools/magazine/build.py        (needs: pip install markdown fonttools brotli)
Output: index.html, issues/, projects/, about/, 404.html, mag/. The pityplanet site stays in planet/.
"""
import urllib.parse
import html, json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import markdown

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(ROOT, 'content', 'issues')
PL = os.path.join(ROOT, 'planet')
SITE = 'https://webwobble.kr/'
IG = 'https://www.instagram.com/pityplanet/'
KO_HD = set('.webwobble메뉴분류연재개념색인호목록소개랜덤검색닫기전체글데이터')


WM = '<svg class="wmk" viewBox="70 51 7428 1042" role="img" aria-label=".webwobble"><use href="#wm"/></svg>'
WM_SYMBOL = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wm_symbol.svg'), encoding='utf-8').read()


def esc(s): return html.escape(s, quote=True)
def bi(en, ko): return f'<span class="en">{en}</span><span class="ko">{ko}</span>'
def issue_parts(fm, lang):
    n = re.sub(r'\D', '', str(fm.get('title_en', '') or '')) or '0'
    t = g(fm, 'name', lang) or g(fm, 'theme', lang) or ''
    main, _, sub = t.partition(';')
    return int(n), main.strip(), sub.strip()

def issue_name(fm, lang):
    """짧은 표기(바이라인·티커·head): 앞부분만"""
    n, m, _ = issue_parts(fm, lang)
    if lang == 'ko':
        return f'{n}호 〈{m}〉' if m else f'{n}호'
    return f'Issue {n:02d} “{m}”' if m else f'Issue {n:02d}'

def issue_html(fm, lang):
    n, m, sub = issue_parts(fm, lang)
    h = esc(issue_name(fm, lang))
    if sub: h += f'<small class="isub">{esc(nbl(sub))}</small>'
    return h

def ihd(fm):
    KO_HD.update(' '.join(issue_parts(fm, 'ko')[1:]) + issue_name(fm, 'ko'))
    return bi(issue_html(fm, 'en'), issue_html(fm, 'ko'))

def sum_paras(t):
    """요약문 문단 나누기: front matter 한 줄의 글자 \\n, 실제 줄바꿈, 빈 줄 모두 문단 구분"""
    t = (t or '').replace('\\n', '\n')
    return [nbl(x.strip()) for x in re.split(r'\n+', t) if x.strip()]


def nbl(t):
    """과부·고아 줄 방지: 마지막 두 어절 사이를 NBSP로, 마지막 어절의 끝 글자들은 WORD JOINER로 묶음"""
    t = t or ''
    m = re.search(r'(\S+) (\S+)$', t)
    if not m or len(t) < 8: return t
    w1, w2 = m.group(1), m.group(2)
    if re.search(r'[\uac00-\ud7a3]', w2):
        k = len(w2) if len(w2) <= 6 else 4
        w2 = w2[:len(w2) - k] + '\u2060'.join(w2[len(w2) - k:])
    return t[:m.start()] + w1 + '\u00a0' + w2


def sum_flat(t): return ' '.join(sum_paras(t))


def hd(en, ko):
    KO_HD.update(ko)
    return bi(esc(en), esc(ko))


# ---------------------------------------------------------------- content
def front(text):
    m = re.match(r'---\s*\n(.*?)\n---\s*\n?(.*)', text, re.S)
    if not m: return {}, text
    fm = {}
    for ln in m.group(1).splitlines():
        if ':' in ln and not ln.strip().startswith('#'):
            k, v = ln.split(':', 1)
            fm[k.strip()] = v.strip().strip('"')
            if k.strip().startswith('summary'): fm[k.strip()] = fm[k.strip()].replace('\\n', '\n')  # \n in summary = paragraph break
    return fm, m.group(2)


def split_lang(body):
    parts = re.split(r'^===\s*(en|ko)\s*$', body, flags=re.M)
    out = {'en': '', 'ko': ''}
    if len(parts) == 1:
        out['en'] = out['ko'] = body
        return out
    for i in range(1, len(parts), 2): out[parts[i]] = parts[i + 1].strip()
    out['en'] = out['en'] or out['ko']
    out['ko'] = out['ko'] or out['en']
    return out


# SHAFT-style title cards. The phrase must be a substring of the chapter heading.
SHAFT = {('01', 1): '경험 구조의 변화다', ('01', 2): '감정과 대상', ('01', 3): '복제에서 생성으로',
         ('01', 4): '무엇이 지속되는가', ('01', 5): '존재 조건'}
SHAFT_COL = ['red', 'black', 'white']
CUR_TAGS = ''
CUR_SLUG = ''
ASCII_ONCE = {'archetypes-zeitgeist-ai'}  # ascii drawing: one article per issue; the masthead keeps its own
FLOW_FILL = ''


DEP_NOUNS = ('것', '수', '바', '데', '뿐', '줄', '때문', '듯', '만큼', '지도', '적이', '적인', '와중')


def shaft_phrase(heading):
    """Pick a phrase that already exists in the heading: text after a colon, else the tail words.
    A phrase never starts on a dependent noun ("것과 사람이 느끼는 것"): the word before it comes along."""
    t = re.split(r'[:：]', heading)[-1].strip()
    w = t.split()
    while len(w) > 1 and len(' '.join(w)) > 14: w = w[1:]
    full = t.split()
    k = len(full) - len(w)
    while w and k > 0 and w[0].startswith(DEP_NOUNS):
        k -= 1; w = [full[k]] + w
    return ' '.join(w) if w else heading.strip()


SHAFT_VAR = True  # adviser 12/12: keep this card grammar, vary it per article (cards.css, .vx variants)
VAR_OF = {'stack': 'std', 'band': 'band', 'tab': 'tab', 'margin': 'ascii', 'field': 'wide', 'split': 'split', 'paper': 'tall'}


def shaft_card(num, n, total, heading, var=''):
    ph = SHAFT.get((num, n))
    if ph is None:
        ph = shaft_phrase(heading)
    elif ph not in heading:
        ph = shaft_phrase(heading)
    words = ' '.join(f'<span class="w" style="--i:{i}">{esc(w)}</span>' for i, w in enumerate(ph.split()))
    items = [t.strip() for t in CUR_TAGS.split('/') if t.strip()]
    grp = [items[i:i + 4] for i in range(0, len(items), 4)]
    pick = []
    if grp:
        for k in (n * 2, n * 2 + 1, n * 2 + 2): pick += grp[k % len(grp)]
    tg = ' <i>/</i> '.join(esc(t) for t in pick)
    tags = f'<span class="sh-g" lang="und">{tg}</span>' if tg else ''
    return (f'<span class="shaft {SHAFT_COL[(n - 1) % 3]}{" flip" if n % 2 == 0 else ""}{" v-" + var if var else ""}" aria-hidden="true">'
            f'<span class="sh-n">{n:02d}</span>{tags}<span class="sh-t">{words}</span>'
            + (f'<span class="sh-a">{asc_html(40 + n * 7 + len(num), CUR_SLUG, asciiart.words(CUR_TAGS))}</span>' if CUR_SLUG in ASCII_ONCE and not var else '')
            + (f'<span class="sh-k">{kit_rows(n, 0 if var in ("wide", "split") else 6 if var == "tall" else 3)}</span>' if var in ('wide', 'split', 'tall', 'ascii') and CUR_KIT else '')
            + f'<span class="sh-f">{n:02d} / {total:02d}</span></span>')


# ---------------------------------------------------------------- chapter cards, v3 (art direction 12/12)
# Each article gets its own rhythm, decided here and not by CSS position, so no two articles repeat the same
# sequence. Every card carries a piece of the article's own ASCII drawing (asciikit), so the card and the
# header drawing read as one set. Static: no motion, no reveal.
CUR_KIT = None  # (pre html, en, ko) of the current article's ASCII drawing


def _kit_lines():
    if not CUR_KIT: return []
    m = re.match(r'(<pre[^>]*>)(.*)</pre>', CUR_KIT[0], re.S)
    return m.group(2).split('\n') if m else []


def _kit_cls():
    m = re.match(r'<pre class="([^"]*)"', CUR_KIT[0]) if CUR_KIT else None
    return m.group(1) if m else 'ak'


def _balance(t):
    """Rows cut out of a drawing can split an <i class="hi"> run; close or drop the loose halves."""
    t = re.sub(r'^((?:(?!<i)[^<]|<(?!/i>))*?)</i>', r'\1', t, flags=re.S) if t.find('</i>') != -1 and (t.find('<i') == -1 or t.find('</i>') < t.find('<i')) else t
    return t + '</i>' * max(0, len(re.findall(r'<i[ >]', t)) - t.count('</i>'))


def kit_rows(n, k):
    """k rows of the drawing, a different window for each chapter n; k=0 means the whole drawing."""
    ls = [l for l in _kit_lines()]
    while ls and not re.sub(r'<[^>]+>', '', ls[-1]).strip(): ls.pop()
    if not ls: return ''
    if k and len(ls) > k:  # the fullest windows, a different one per chapter
        ink = lambda l: len(re.sub(r'<[^>]+>|[\s\u2500-\u257F|]', '', l))
        wins = sorted(range(len(ls) - k + 1), key=lambda s: -sum(ink(l) for l in ls[s:s + k]))[:3]
        st = wins[n % len(wins)]
        ls = ls[st:st + k]
    return f'<pre class="{_kit_cls()} cc-k" aria-hidden="true">{_balance(chr(10).join(ls))}</pre>'


def kit_line(n):
    """The densest row of the drawing, for a one-line band."""
    ls = _kit_lines()
    if not ls: return ''
    dense = sorted(range(len(ls)), key=lambda i: -len(re.sub(r'<[^>]+>|[\s\u2500-\u257F|]', '', ls[i])))[:4]
    i = dense[n % len(dense)]
    return f'<pre class="{_kit_cls()} cc-k cc-k1" aria-hidden="true">{_balance(ls[i])}</pre>'


CARD_KINDS = ('band', 'tab', 'margin', 'stack')  # small turns
CARD_BIG = ('field', 'split', 'paper')  # chapters where the reading changes gear


def card_plan(total, major, seed):
    """Card kind for every chapter 1..total. Chapter 1 always small (the summary was just read); the big kinds go
    to at most two of the long chapters and never sit next to each other; no small kind repeats back to back."""
    rng = random.Random(seed)
    big = sorted(n for n in major if n != 1)
    keep = []
    for n in sorted(big, key=lambda x: rng.random()):
        if len(keep) < (3 if total >= 8 else 2) and all(abs(n - m) > 1 for m in keep): keep.append(n)
    bigs = list(CARD_BIG); rng.shuffle(bigs)
    plan, recent = {}, []
    for n in range(1, total + 1):
        if n in keep:
            plan[n] = bigs.pop(0); continue
        opts = [k for k in CARD_KINDS if k not in recent[-1:]]
        plan[n] = rng.choice(opts); recent.append(plan[n])
    return plan


def chapter_card(kind, n, total, t, flip):
    num = f'<span class="cc-n">{n:02d}</span>'
    cnt = f'<span class="cc-c">{n:02d} / {total:02d}</span>'
    tt = f'<span class="cht">{t}</span>'
    if kind == 'field':
        art = kit_rows(n, 0)
        return f'<span class="cc cc-field{" fl" if flip else ""}">{num}{cnt}{tt}<span class="cc-a">{art}</span></span>'
    if kind == 'paper':
        art = kit_rows(n, 0)
        return f'<span class="cc cc-paper"><span class="cc-a">{art}</span>{num}{tt}{cnt}</span>'
    if kind == 'split':
        art = kit_rows(n, 0)
        return f'<span class="cc cc-split{" fl" if flip else ""}"><span class="cc-s">{num}{tt}{cnt}</span><span class="cc-a">{art}</span></span>'
    if kind == 'band':
        return f'<span class="cc cc-band">{num}{tt}<span class="cc-a">{kit_line(n)}</span></span>'
    if kind == 'tab':
        return f'<span class="cc cc-tab{" fl" if flip else ""}">{num}{tt}</span>'
    if kind == 'stack':
        return f'<span class="cc cc-stack"><span class="cc-a">{kit_rows(n + 3, 2)}</span>{num}{tt}</span>'
    art = kit_rows(n, 5)
    return f'<span class="cc cc-margin">{num}<span class="cc-m">{tt}<span class="cc-a">{art}</span></span></span>'


NOCARD = re.compile(r'^(참고\s*문헌|참고|주석|각주|notes?|references?|bibliography|sources?|출처)$', re.I)


UNITS = r'%|퍼센트|원|명|개|년|월|일|배|곳|건|회|위|억|만|천|조|달러|엔|유로|분|초|시간|세|쪽|편|곡|팀|석|km|kg|mm|cm|m|GB|MB|pt|px'


def glue(h):
    """No-break spaces so a number never parts from its unit, and a caption label from its number. Text nodes only."""
    def fix(t):
        t = re.sub(r'(\d)[ ]+(' + UNITS + r')(?![A-Za-z가-힣])', '\\1\u00a0\\2', t)
        t = re.sub(r'(그림|표|제|약|총|전체|상위|하위)[ ]+(\d)', '\\1\u00a0\\2', t)
        t = re.sub(r'(\d)[ ]+(~|–|-)[ ]+(\d)', '\\1\u00a0\\2\u00a0\\3', t)
        return t
    h = re.sub(r'>([^<>]+)<', lambda m: '>' + fix(m.group(1)) + '<', h)
    # keep the last two words of a paragraph together so the last line is never a lone word
    def runt(m):
        body = m.group(2)
        t = re.sub(r'(\S+)[ ]+(\S{1,8}[.?!」”’)\]]*(?:\[\^\d+\])*)(\s*)$', '\\1\u00a0\\2\\3', body) if not re.search(r'<[^>]+>\s*$', body) else body
        return m.group(1) + t + m.group(3)
    return re.sub(r'(<(?:p|li)(?: [^>]*)?>)(.*?)(</(?:p|li)>)', runt, h, flags=re.S)


def space_cards(h):
    """A term box that sits right after a figure, table, quote or another box moves below the next paragraph."""
    card = r'(?:</figure>|</table></div>|</blockquote>|</aside>|<p class="src">(?:(?!</p>).)*</p>)'
    for _ in range(4):
        h2 = re.sub(r'(' + card + r')\s*(<aside class="term">.*?</aside>)\s*(<p>.*?</p>)', r'\1\n\3\n\2', h, flags=re.S)
        if h2 == h: break
        h = h2
    return h


CARDS_V3 = False  # art direction 12/12: per-article card rhythm with the article's ASCII (cards.css)
WEB_ALL_CARDS = True  # web: every chapter gets a small card (print keeps its own rhythm, WW_ALLCARDS=1 there for the same)


def major_chapters(h):
    """Chapter-card rhythm: a full card only where the reading changes gear. The longest half of the chapters get one,
    never chapter 1 (the opener has just been read) and never the closing chapter of 2 short paragraphs or less."""
    parts = re.split(r'<h2>(.*?)</h2>', h)
    lens = {}
    for k in range(1, len(parts), 2):
        rm = re.match(r'([\u2160-\u216B])\.', re.sub('<[^>]+>', '', parts[k]).strip())
        if rm: lens[ord(rm.group(1)) - 0x215F] = len(re.sub(r'<[^>]+>|\s', '', parts[k + 1]))
    cand = sorted((n for n in lens if n != 1), key=lambda n: -lens[n])
    return set(cand[:max(1, len(lens) // 2)])


def rq(h):
    """`> [질문] ...` / `> [Question] ...` becomes the question block (orange rule, arrow); a plain `>` stays a quotation."""
    return re.sub(r'<blockquote>(\s*)<p>\[(?:질문|Question)\]\s*', r'<blockquote class="rq">\1<p>', h)


def _put_gref(para, n, st):
    """Turn the first unpaired run of n asterisks that follows a letter into a term marker. Runs that pair up as
    markdown emphasis (an opening run after a space, a closing run after a word) are left alone, so `확산 모델*은` works."""
    stack, hit = [], None
    for m in re.finditer(r'\*+', para):
        a, b, k = m.start(), m.end(), len(m.group(0))
        before = para[a - 1] if a else ' '
        after = para[b] if b < len(para) else ' '
        if (before.isspace() or before in '([\u201c\u2018\u300c') and not after.isspace():
            stack.append(k); continue
        if before.isspace():
            continue
        if k in stack:
            stack.remove(k); continue
        if k == n and hit is None:
            hit = (a, b)
    if not hit:
        return para
    return para[:hit[0]] + '<sup class="gref">' + st + '</sup>' + para[hit[1]:]


def gloss_pre(text):
    """Term notes: write `용어*` in a paragraph and put `[*] 용어: 설명` lines right below it (`**` for a second one).
    The marker becomes a small orange sup, the note a small grey line under the paragraph."""
    text = text.replace('\\*', '*')  # authors write the star escaped (`용어\*`, `[\*] ...`)
    out, body = [], None
    for blk in re.split(r'\n[ \t]*\n', text):
        lines = [l for l in blk.split('\n') if l.strip()]
        if body is not None and lines and all(re.match(r'\[\*{1,3}\]\s*\S', l) for l in lines):
            notes = []
            for l in lines:
                m = re.match(r'\[(\*{1,3})\]\s*(.+)$', l); n = len(m.group(1)); rest = m.group(2)
                tm = re.match(r'(.+?)\s*[:\uff1a]\s*(.+)$', rest)
                term, desc = (tm.group(1), tm.group(2)) if tm else ('', rest)
                st = '&#42;' * n
                out[body] = _put_gref(out[body], n, st)
                notes.append('<p class="gloss"><span class="gm">' + st + '</span>' + ('<b>' + term + '</b> ' if term else '') + desc + '</p>')
            out.append('\n'.join(notes))
        else:
            out.append(blk)
            body = len(out) - 1 if (lines and not lines[0].startswith(('#', '<', '|', '>', '-', '1.'))) else None
    return '\n\n'.join(out)


def md(text, num):
    h = rq(glue(markdown.markdown(gloss_pre(text), extensions=['sane_lists','tables'])))
    # Chapters: Roman-numeral h2s if present, otherwise every h2 except reference lists.
    RN = r'(?:[\u2160-\u216B]|XII|XI|IX|X|VIII|VII|VI|IV|V|III|II|I)'  # Korean text uses the Roman-numeral characters, English plain letters
    roman = bool(re.search(r'<h2>' + RN + r'\.\s', h))
    cnt = [0]
    major = major_chapters(h)
    heads = re.findall(r'<h2>(.*?)</h2>', h)
    total = len(re.findall(r'<h2>' + RN + r'\.\s', h)) if roman else sum(1 for x in heads if not NOCARD.match(re.sub('<[^>]+>', '', x).strip()))
    plan = card_plan(total, major, sum(map(ord, CUR_SLUG or num)))
    def _ch(m):
        t = m.group(1)
        plain = re.sub('<[^>]+>', '', t).strip()
        rm = re.match(r'(' + RN + r')\.\s+(.*)', t, re.S)
        if rm:
            g1 = rm.group(1)
            n = ord(g1) - 0x215F if len(g1) == 1 and ord(g1) > 0x2000 else ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII'].index(g1) + 1
            t = rm.group(2)
            plain = re.sub('<[^>]+>', '', t).strip()
        elif roman or NOCARD.match(plain):
            return m.group(0)
        else:
            cnt[0] += 1; n = cnt[0]
        if CARDS_V3:
            kind = plan.get(n, 'band')
            return f'<h2 class="ch cc-h cv-{kind}">{chapter_card(kind, n, total, t, n % 2 == 0)}</h2>'
        if roman and not WEB_ALL_CARDS and n not in major:  # small turn: numeral and title only, no card
            return f'<h2 class="ch compact"><span class="num">{n:02d}</span><span class="cht">{t}</span></h2>'
        if SHAFT_VAR:
            var = VAR_OF.get(plan.get(n, 'stack'), 'std')
            return f'<h2 class="ch has-shaft vx sv-{var}">{shaft_card(num, n, total, plain, var)}<span class="num">{n:02d}</span><span class="cht">{t}</span></h2>'
        return f'<h2 class="ch has-shaft">{shaft_card(num, n, total, plain)}<span class="num">{n:02d}</span><span class="cht">{t}</span></h2>'
    h = re.sub(r'<h2>(.*?)</h2>', _ch, h)
    h = h.replace('<table>', '<div class="tw"><table>').replace('</table>', '</table></div>')
    h = space_cards(h)
    h = charts.extra(charts.reform(h, CUR_SLUG), CUR_SLUG)
    return re.sub(r'(<img [^>]*src=")(?!https?:|/|data:)([^"]+)"', lambda m: f'{m.group(1)}@@B@@issues/{num}/files/{m.group(2)}"', h)


def is_draft(fm): return fm.get('draft', '').lower() in ('true', 'yes', '1')


def load():
    issues = []
    if not os.path.isdir(CONTENT): return issues
    for num in sorted(os.listdir(CONTENT), reverse=True):
        d = os.path.join(CONTENT, num)
        if not (os.path.isdir(d) and re.fullmatch(r'\d+', num)): continue
        ip = os.path.join(d, 'issue.md')
        if not os.path.exists(ip): continue
        fm, body = front(open(ip, encoding='utf-8').read())
        if is_draft(fm): continue
        iss = dict(num=num, fm=fm, arts=[], dir=d)
        for fn in sorted(os.listdir(d)):
            m = re.fullmatch(r'(\d+)-(.+)\.md', fn)
            if not m: continue
            afm, abody = front(open(os.path.join(d, fn), encoding='utf-8').read())
            if is_draft(afm): continue  # draft: true keeps a post (or issue) off the site
            t = split_lang(abody)
            iss['arts'].append(dict(slug=m.group(2), fm=afm, en=t['en'], ko=t['ko'], order=m.group(1)))
            for ln in t['ko'].splitlines():
                if ln.lstrip().startswith(('#', '>')): KO_HD.update(ln)
            for v in afm.values(): KO_HD.update(v)
        for v in fm.values(): KO_HD.update(v)
        def _ord(a):
            try: return (0, int(a['fm'].get('order', '')), a['order'])
            except ValueError: return (1, 0, a['order'])
        iss['arts'].sort(key=_ord)  # front matter `order` (issue plan); files without one follow by file number
        if iss['arts']: issues.append(iss)  # an issue with no public article stays hidden
    return issues


def g(fm, key, lang):
    v = fm.get(f'{key}_{lang}') or fm.get(f'{key}_en') or fm.get(f'{key}_ko') or fm.get(key, '')
    return nbl(v) if key in ('dek', 'lede') and isinstance(v, str) else v


# ---------------------------------------------------------------- bitmap / ascii / pixel-sort (static, generated)
import math, random


def ascii_block(cols, rows, seed):
    """Static ASCII fill inside a wavy band, plus the two ink lines that bound it (cell 6x11 px)."""
    rng = random.Random(seed)
    cw, ch = 6, 11
    ph = rng.uniform(0, 6.28)
    def centre(x): return rows / 2 + rows * .16 * math.sin(x / cols * 6.28 * 1.15 + ph) + rows * .06 * math.sin(x / cols * 6.28 * 3.1)
    def half(x): return rows * (.24 + .12 * math.sin(x / cols * 6.28 * 1.7 + ph * 1.3))
    glyphs = '.,:;-=+*#%@&/\\|!?()[]{}<>~^01'
    out = []
    for y in range(rows):
        row = ''
        for x in range(cols):
            d = abs(y + .5 - centre(x)); w = half(x)
            if d < w and rng.random() < .93 - .45 * (d / w):
                row += rng.choice(glyphs)
            else:
                row += ' '
        out.append(row.rstrip())
    top = ' '.join(f'{x * cw},{(centre(x) - half(x)) * ch:.1f}' for x in range(cols + 1))
    bot = ' '.join(f'{x * cw},{(centre(x) + half(x)) * ch:.1f}' for x in range(cols + 1))
    W, H = cols * cw, rows * ch
    svg = f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" aria-hidden="true"><polyline points="{top}"/><polyline points="{bot}"/></svg>'
    return f'<pre aria-hidden="true">{esc(chr(10).join(out))}</pre>{svg}'


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import asciiart
import charts
import xmap
import ridge
import asciikit
import asciikit2
import engage


def kit_html(a):
    r = asciikit2.for_article(a['slug'], a) or asciikit.for_article(a['slug'], a)
    if not r: return ''
    return f'<figure class="akw">{r[0]}<figcaption>{bi(esc(r[1]), esc(r[2]))}</figcaption></figure>'


def xmap_html():
    """Feature header: Gwangju in x, its years 1995-2026 inside (same drawing as the print opener)."""
    pre, _ = xmap.html_pre(100, aspect=.917 / .5)
    return f'<figure class="xmapw">{pre}<figcaption>{bi("Gwangju Metropolitan City, 1 Jan 1995 to 30 Jun 2026. " + xmap.NOTE_EN + " " + xmap.SRC_EN + ".", "광주광역시, 1995.1.1 ~ 2026.6.30. " + xmap.NOTE_KO + " " + xmap.SRC_KO + ".")}</figcaption></figure>' + f'<figure class="xmapw rdg">{ridge.html_pre(120, 20)}<figcaption>{bi("Mudeungsan seen from the city, looking east. Elevation: NASA SRTM 1 arc-second.", "무등산, 도심에서 동쪽으로 본 능선. " + ridge.SRC_KO + ".")}</figcaption></figure>'


def asc_html(seed, motif='', fill='', cap=False):
    if not (motif and asciiart.has(motif)):
        return f'<div class="ascw s">{ascii_block(56, 13, seed)}</div><div class="ascw l">{ascii_block(206, 17, seed + 1)}</div>'
    rs, rl = (13, 17) if motif == 'flow' else (18, 24)
    out = f'<div class="ascw s">{asciiart.art(motif, 56, rs, fill, seed)}</div><div class="ascw l">{asciiart.art(motif, 206, rl, fill, seed + 1)}</div>'
    if cap:
        ce, ck = asciiart.CAPTIONS[motif]
        out += f'<p class="asc-cap">{bi(esc(ce), esc(ck))}</p>'
    return out


def tags_html(tags):
    if not tags: return ''
    items = [t.strip() for t in tags.split('/') if t.strip()]
    return '<p class="tags" lang="und">' + ' <i>/</i> '.join(esc(t) for t in items) + '</p>'


def pixelsort(path, seed=11):
    import numpy as np
    from PIL import Image
    rng = np.random.default_rng(seed)
    w, h = 240, 320
    y, x = np.mgrid[0:h, 0:w].astype(float)
    v = (np.sin(x / 23 + np.sin(y / 31) * 2.2) + np.sin((x + y) / 37) + np.sin(y / 19 + x / 83) * .8) / 3.6 + .5
    v = np.clip(v + rng.normal(0, .06, v.shape), 0, 1)
    pal = np.array([[11, 11, 11], [120, 20, 8], [255, 61, 0], [250, 170, 120], [247, 243, 234]], float)
    idx = v * (len(pal) - 1); i0 = np.clip(idx.astype(int), 0, len(pal) - 2); f = (idx - i0)[..., None]
    img = pal[i0] * (1 - f) + pal[i0 + 1] * f
    lum = img.sum(2)
    for c in range(w):
        col = img[:, c].copy(); l = lum[:, c]
        m = (l > 330) & (l < 700)
        r = 0
        while r < h:
            if m[r]:
                e = r
                while e < h and m[e]: e += 1
                if e - r > 3:
                    o = np.argsort(l[r:e]); col[r:e] = col[r:e][o]
                r = e
            else:
                r += 1
        img[:, c] = col
    for _ in range(14):
        a = int(rng.integers(0, h - 20)); b = a + int(rng.integers(4, 22)); sh = int(rng.integers(-60, 60))
        img[a:b] = np.roll(img[a:b], sh, axis=1)
    Image.fromarray(img.astype('uint8')).resize((w * 2, h * 2), Image.NEAREST).save(path, optimize=True)


def og_image(path, title, line):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1200, 630
    bg = Image.open(os.path.join(ROOT, 'mag', 'img', 'ps.png')).convert('RGB')
    bg = bg.resize((W, int(bg.height * W / bg.width)), Image.NEAREST)
    top = max(0, (bg.height - H) // 2)
    im = bg.crop((0, top, W, top + H))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(os.path.join(HERE, 'fonts-src', 'Galmuri11-Bold.ttf'), 55)
    fs = ImageFont.truetype(os.path.join(HERE, 'fonts-src', 'Galmuri11-Bold.ttf'), 22)
    lg = Image.open(os.path.join(HERE, 'logo', 'webwobble_wordmark_color.png')).convert('RGBA')
    lg = lg.resize((560, int(lg.height * 560 / lg.width)), Image.LANCZOS)
    d.rectangle((60, 56, 60 + 560 + 48, 56 + lg.height + 40), fill=(247, 246, 243))
    im.paste(lg, (84, 76), lg)
    words, lines, cur = title.split(' '), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) > 1000 and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    lines = lines[:3]
    bh = 40 + len(lines) * 72 + 56
    y0 = H - 56 - bh
    d.rectangle((60, y0, 1140, H - 56), fill=(11, 11, 11))
    for i, ln in enumerate(lines): d.text((90, y0 + 28 + i * 72), ln, font=f, fill=(247, 243, 234))
    d.text((90, H - 56 - 44), line, font=fs, fill=(255, 61, 0))
    im.save(path, optimize=True)


COVER_SRC = os.path.join(HERE, 'cover_art')  # confirmed issue covers (tools/magazine/covers.py output, adviser 12/13)


def cover_src(issue):
    p = os.path.join(COVER_SRC, f"cover-{issue['num']}.png")
    return p if os.path.exists(p) else None


def bi_attr(issue):
    return esc(f"{int(issue['num'])}호 표지, " + issue['fm'].get('name_ko', '').replace(';', ':'))


def cover_url(B, issue):
    return f"{B}mag/img/cover-{issue['num']}.png" if cover_src(issue) else ''


def cover_files(issue):
    """Web cover (bleed trimmed to 210x275) and a 1200x630 share image, from the confirmed cover."""
    from PIL import Image, ImageDraw, ImageFont
    src = cover_src(issue)
    if not src: return
    im = Image.open(src).convert('RGB')
    bx, by = round(im.width * 3 / 216), round(im.height * 3 / 281)
    im = im.crop((bx, by, im.width - bx, im.height - by))
    im.save(os.path.join(ROOT, 'mag', 'img', f"cover-{issue['num']}.png"), optimize=True)
    W, H = 1200, 630
    ink = issue_ink(issue)
    og = Image.new('RGB', (W, H), tuple(int(ink[i:i + 2], 16) for i in (1, 3, 5)))
    ch = H - 80; cw = round(im.width * ch / im.height)
    og.paste(im.resize((cw, ch), Image.LANCZOS), (W - 60 - cw, 40))
    d = ImageDraw.Draw(og)
    f = ImageFont.truetype(os.path.join(HERE, 'fonts-src', 'Galmuri11-Bold.ttf'), 46)
    fs = ImageFont.truetype(os.path.join(HERE, 'fonts-src', 'Galmuri11-Bold.ttf'), 24)
    lg = Image.open(os.path.join(HERE, 'logo', 'webwobble_wordmark_color.png')).convert('RGBA')
    lg = lg.resize((480, int(lg.height * 480 / lg.width)), Image.LANCZOS)
    import numpy as np
    la = np.asarray(lg).copy(); rgb = la[..., :3].astype(int)
    orange = (rgb[..., 0] > 150) & (rgb[..., 0] - rgb[..., 2] > 90)  # the .web part of the wordmark takes the issue ink
    la[orange, :3] = [int(ink[i:i + 2], 16) for i in (1, 3, 5)]
    lg = Image.fromarray(la)
    d.rectangle((60, 40, 60 + 480 + 40, 40 + lg.height + 36), fill=(247, 246, 243))
    og.paste(lg, (80, 58), lg)
    name, _, sub = issue['fm'].get('name_ko', '').partition(';')
    y = H - 40 - 150
    d.rectangle((60, y, W - 60 - cw - 30, H - 40), fill=(11, 11, 11))
    d.text((84, y + 24), f"{int(issue['num'])}호", font=fs, fill=(247, 243, 234))
    from fontTools.ttLib import TTFont
    has = TTFont(os.path.join(HERE, 'fonts-src', 'Galmuri11-Bold.ttf')).getBestCmap()
    reg = os.path.join(HERE, 'fonts-src', 'Galmuri11.ttf')

    def say(xy, s, fnt):  # Galmuri Bold lacks some hanja (神): those letters fall back to the regular cut, drawn twice for weight
        x, y0 = xy; fr = ImageFont.truetype(reg, fnt.size)
        for c in s:
            if ord(c) in has: d.text((x, y0), c, font=fnt, fill=(247, 243, 234))
            else:
                for dx in (0, 1): d.text((x + dx, y0), c, font=fr, fill=(247, 243, 234))
            x += (fnt if ord(c) in has else fr).getlength(c)
    say((84, y + 58), name.strip(), f)
    if sub.strip(): say((84, y + 112), sub.strip(), fs)
    og.save(os.path.join(ROOT, 'mag', 'img', f"og-issue-{issue['num']}.png"), optimize=True)


def masthead(B, deck_en, deck_ko, tags, seed, foot_l, foot_r):
    return f"""<section class="wmast"><div class="in"><h1 class="mx wm" aria-label=".webwobble">{WM}</h1><div class="mrule"></div>
<p class="mdeck">{bi(esc(deck_en), esc(deck_ko))}</p>{tags_html(tags)}{asc_html(seed, 'flow', FLOW_FILL, True)}
<p class="mfoot"><span>{foot_l}</span><span>{foot_r}</span></p></div></section>"""


# ---------------------------------------------------------------- shell
def head(B, t_en, t_ko, d_en, d_ko, og=None):
    t = f'{t_en} | .webwobble' if t_en != '.webwobble' else '.webwobble'
    tk = f'{t_ko} | .webwobble' if t_en != '.webwobble' else '.webwobble'
    og = og or 'mag/img/og.png'
    ogm = f'<meta property="og:image" content="{SITE}{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}{og}"><meta name="twitter:title" content="{esc(t)}"><meta name="twitter:description" content="{esc(d_en)}">'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<script>document.documentElement.className='js';try{{var _f=localStorage.getItem('ww_fs');if(_f==='s')_f='1';if(_f==='l')_f='3';if(_f==='1'||_f==='3'||_f==='4')document.documentElement.setAttribute('data-fs',_f)}}catch(e){{}};(function(){{var l=null;try{{l=localStorage.getItem('pp_lang')}}catch(e){{}}if(l!=='ko'&&l!=='en')l=(navigator.language||'').slice(0,2)==='ko'?'ko':'en';document.documentElement.lang=l;window.__T={json.dumps([t, tk], ensure_ascii=False)};document.title=__T[l==='ko'?1:0]}})()</script>
<title>{esc(t)}</title><meta name="description" content="{esc(d_en)}">
<meta property="og:title" content="{esc(t)}"><meta property="og:description" content="{esc(d_en)}"><meta property="og:type" content="website"><meta property="og:site_name" content=".webwobble"><meta property="og:url" content="@@CANON@@"><link rel="canonical" href="@@CANON@@"><meta name="theme-color" content="#F7F6F3">{ogm}
<link rel="alternate" type="application/rss+xml" title=".webwobble" href="{B}feed.xml"><link rel="icon" type="image/svg+xml" href="{B}mag/img/favicon.svg"><link rel="icon" type="image/png" sizes="32x32" href="{B}mag/img/favicon_32.png"><link rel="apple-touch-icon" href="{B}mag/img/favicon_192.png">
<link rel="stylesheet" href="{B}mag/mag.css"><link rel="stylesheet" href="{B}mag/webgen.css"><link rel="stylesheet" href="{B}mag/logo.css"><link rel="stylesheet" href="{B}mag/ticker.css"><link rel="stylesheet" href="{B}mag/figure.css"><link rel="stylesheet" href="{B}mag/shaft.css"><link rel="stylesheet" href="{B}mag/grid.css"><link rel="stylesheet" href="{B}mag/responsive.css"><link rel="stylesheet" href="{B}mag/cards.css"><link rel="stylesheet" href="{B}mag/chrome.css"></head><body id="top"><a class="skip" href="#main">Skip to content / 본문으로</a>'''+WM_SYMBOL


MENU_ICON = ['XXXXXXXXXX....', 'XXXXXXXXXX....', '............', '............', '....XXXXXXXXXX', '....XXXXXXXXXX', '............', '............', 'XXXXXXXXXX....', 'XXXXXXXXXX....']
CLOSE_ICON = ['XX........XX', 'XXX......XXX', '.XXX....XXX.', '..XXX..XXX..', '...XXXXXX...', '....XXXX....', '...XXXXXX...', '..XXX..XXX..', '.XXX....XXX.', 'XXX......XXX', 'XX........XX']
FIND_ICON = ['...XXXXXX......', '..XXXXXXXX.....', '.XXX....XXX....', 'XXX......XXX...', 'XX........XX...', 'XX........XX...', 'XX........XX...', 'XXX......XXX...', '.XXX....XXX....', '..XXXXXXXXX....', '...XXXXXXXXX...', '..........XXX..', '...........XXX.', '............XX.']


def nav_icon(rows, cls, scale=2):
    f, _o = engage._px(rows)
    w, h = len(rows[0]), len(rows)
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" width="{w * scale}" height="{h * scale}" fill="currentColor" shape-rendering="crispEdges" aria-hidden="true" focusable="false"><path d="{f}"/></svg>'


# menu panel: (group label en/ko, group tag, [(href, label en, label ko, tags en-mode, tags ko-mode)])
MENU_GROUPS = [
    ('read', 'Read', '읽기', [
        ('issues/', 'Issues', '호 목록', '호 목록 / 号一覧 / numéros', 'issues / 号一覧 / numéros'),
        ('issues/all/', 'All articles', '전체 글', '전체 글 / 全記事 / tous les articles', 'all articles / 全記事 / tous les articles'),
        ('issues/category/', 'Categories', '분류', '분류 / 分類 / catégories', 'categories / 分類 / catégories'),
        ('series/', 'Series', '연재', '연재 / 連載 / séries', 'series / 連載 / séries')]),
    ('find', 'Find', '찾기', [
        ('concepts/', 'Concept index', '개념 색인', '개념 색인 / 概念索引 / index des concepts', 'concept index / 概念索引 / index des concepts'),
        ('search/', 'Search', '검색', '검색 / 検索 / recherche', 'search / 検索 / recherche')]),
    ('about', 'About', '매거진', [
        ('about/', 'About', '소개', '소개 / 紹介 / à propos', 'about / 紹介 / à propos'),
        ('concepts/graph/', 'Link graph', '연결 그래프', '연결 그래프 / リンクグラフ / graphe des liens', 'link graph / リンクグラフ / graphe des liens')]),
]


def menu_panel(B):
    n = 0; groups = []
    for cls, g_en, g_ko, items in MENU_GROUPS:
        rows = ''
        for href, l_en, l_ko, t_en, t_ko in items:
            n += 1
            rows += f'<a href="{B}{href}"><i class="mn">{n:02d}</i><span class="ml">{bi(l_en, l_ko)}</span><span class="mt">{bi(t_en, t_ko)}</span><i class="ma" aria-hidden="true">&rarr;</i></a>'
        groups.append(f'<div class="mg mg-{cls}"><p class="mh"><span class="cl"><i>.</i>{cls}</span><small>{bi(g_en, g_ko)}</small></p>{rows}</div>')
    foot = f'<p class="mf" aria-hidden="true"><span class="mf-s">{"/ " * 40}</span><span class="mf-t">{bi(esc(TAG_EN), esc(TAG_KO))}</span></p>'
    return f'<nav id="mpanel" aria-label="Menu / 메뉴" hidden><div class="in">{"".join(groups)}{foot}</div></nav>'


def nav(B):
    return f'''<header class="top"><div class="in">
<div class="lock"><button id="mbtn" type="button" aria-label="Menu / 메뉴" aria-expanded="false" aria-controls="mpanel">{nav_icon(MENU_ICON, 'mi-open')}{nav_icon(CLOSE_ICON, 'mi-close')}</button><a class="brand wm" href="{B}" aria-label=".webwobble">{WM}</a></div>
<nav aria-label="Main"><a href="{B}issues/">{bi('Issues', '호 목록')}</a><a href="{B}about/">{bi('About', '소개')}</a><a id="rnd" href="{B}issues/all/">{bi('Random', '랜덤')}</a></nav><script src="{B}mag/random.js" defer></script>
<div class="tools"><a id="sbtn" href="{B}search/" aria-label="Search / 검색" title="Search / 검색">{nav_icon(FIND_ICON, 'si', 1)}</a><button id="lg" type="button" aria-label="language"></button></div></div>
{menu_panel(B)}</header>
<script>(function(){{var b=document.getElementById('mbtn'),p=document.getElementById('mpanel');if(!b||!p)return;
function here(){{var m=location.pathname.replace('index.html','');[].forEach.call(p.querySelectorAll('a'),function(a){{var u=a.pathname.replace('index.html','');if(u===m)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')}})}}
function shut(f){{if(p.hidden)return;p.hidden=true;b.setAttribute('aria-expanded','false');document.documentElement.classList.remove('mopen');if(f)b.focus()}}
b.addEventListener('click',function(e){{e.stopPropagation();if(p.hidden){{here();p.hidden=false;b.setAttribute('aria-expanded','true');document.documentElement.classList.add('mopen');if(e.detail===0){{var f=p.querySelector('a');if(f)f.focus()}}}}else shut(false)}});
document.addEventListener('click',function(e){{if(!p.hidden&&!p.contains(e.target))shut(false)}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape')shut(true)}});
p.addEventListener('focusout',function(e){{if(!p.hidden&&e.relatedTarget&&!p.contains(e.relatedTarget)&&e.relatedTarget!==b)shut(false)}})}})()</script>'''


TICK = ''
COLO = '.webwobble'


def ticker_html(issues):
    if not issues: return ''
    iss = issues[0]; fm = iss['fm']
    items = [('<b>.web</b>wobble', '<b>.web</b>wobble'), (f"No.{int(iss['num']):02d} {fm.get('date', '')}", f"{int(iss['num']):02d}호 {fm.get('date', '')}")]
    items += [(esc(issue_name(fm, 'en')), esc(issue_name(fm, 'ko')))]
    for a in iss['arts']:
        items.append((esc(art_cover(a, 'en')), esc(art_cover(a, 'ko'))))
    one = ''.join(f'<span>{bi(a, b)}</span><i>/</i>' for a, b in items)
    tg = ''.join(a['fm'].get('tags', '') + ' / ' for a in iss['arts'])
    tg = ' / '.join(t.strip() for t in tg.split('/') if t.strip())
    if tg: one += f'<span lang="und">{esc(tg)}</span><i>/</i>'
    return f'<div class="tkr" role="marquee" aria-label=".webwobble"><div class="tk">{one}{one}</div></div>'


def duo_defs():
    """issue-colour duotone (ink-black -> issue ink -> paper) as SVG filters for card and opener photos of issues 02 and 03"""
    out = ''
    for iss in ISSUES_ALL:
        if iss['num'] == '01': continue
        h = issue_ink(iss).lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        k = (0.067, 0.067, 0.067); w = (0.965, 0.949, 0.918)
        ch = ''.join(f'<feFunc{n} type="table" tableValues="{k[j]:.3f} {c[j]:.3f} {w[j]:.3f}"/>' for j, n in enumerate('RGB'))
        out += f'<filter id="duo-{iss["num"]}" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".33 .59 .11 0 0 .33 .59 .11 0 0 .33 .59 .11 0 0 0 0 0 1 0"/><feComponentTransfer>{ch}</feComponentTransfer></filter>'
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>{out}</defs></svg>' if out else ''


def foot(B):
    return duo_defs() + f'''<footer class="ft"><div class="in"><div class="fw wm" aria-hidden="true">{WM}</div>
<p class="ftl">{bi(TAG_EN, TAG_KO)}</p><div class="cols"><div><h4>{bi('Magazine', '매거진')}</h4><a href="{B}">{bi('Home', '처음')}</a><a href="{B}issues/">{bi('All issues', '호 목록')}</a><a href="{B}about/">{bi('About', '소개')}</a><a href="{B}saved/">{bi('Saved articles', '저장한 글')}</a><a href="{B}opening/">{bi('Opening', '오프닝')}</a></div>
<div><h4>{bi('Editor', '에디터')}</h4><p class="sm">@yhk</p></div>

<div><h4>{bi('Fonts', '글꼴')}</h4><p class="sm">Unbounded, Inter Tight, Noto Sans KR, Source Serif 4, Noto Serif KR, Galmuri (SIL OFL 1.1). 조선일보명조. <a href="{B}about/#fonts">{bi('Licenses', '라이선스')}</a></p></div></div><div class="colo"><span>{COLO}</span><a href="#top" class="up">{bi('Back to top', '맨 위로')} ↑</a></div></div></footer>
{TICK}<div class="lb" id="lb" hidden><button type="button" aria-label="close">×</button><img alt=""></div>
<script src="{B}mag/mag.js"></script><script src="{B}mag/shaft.js"></script><script src="{B}mag/tocrail.js"></script></body></html>'''


def band(items):
    one = ''.join(f'<span>{bi(esc(a), esc(b))}</span><i>✺</i>' for a, b in items)
    return f'<div class="band" aria-hidden="true"><div>{one}{one}</div></div>'


def art_title(a, l): return g(a['fm'], 'title', l)


def series_chip(a, big=False, B=None):
    """Series sticker above a title (adviser 12/13: no '[연재_...]' in titles). Front matter series_ko/en, series_no, series_of."""
    fm = a['fm']
    if not fm.get('series_ko'): return ''
    n, of = fm.get('series_no', ''), fm.get('series_of', '')
    ko = f"{fm['series_ko']} · " + (f"{n}/{of}" if of else f"{n}회")
    en = f"{fm.get('series_en') or fm['series_ko']} · " + (f"{n}/{of}" if of else f"Part {n}")
    if B is not None:
        return f'<a class="ser{" ser-l" if big else ""}" href="{B}series/{series_slug(fm)}/">{bi(esc(en), esc(ko))}</a>'
    return f'<span class="ser{" ser-l" if big else ""}">{bi(esc(en), esc(ko))}</span>'
def art_cover(a, l): return g(a['fm'], 'cover', l) or art_title(a, l)
TAG_EN = 'Things that wobble on the web.'
TAG_KO = '웹에서 흔들리는 것들.'
DESC_EN = '.webwobble is an independent culture magazine that reads at length what wobbles on the web: taste, platforms, archives and institutions.'
DESC_KO = '웹에서 흔들리는 취향과 플랫폼, 기록, 제도를 길게 읽는 독립 문화 매거진.'


CATS = json.load(open(os.path.join(HERE, 'categories.json'), encoding='utf-8'))


def cat_of(fm):
    k = fm.get('category') or ({'소개': 'play', '헛소리': 'nonsense'}.get(fm.get('section', '')) if not fm.get('category_ko') and not fm.get('topic') else '') or ''
    for c in CATS:
        if k == c['slug'] or k == c['ko'] or (not k and (fm.get('category_ko') == c['ko'] or fm.get('topic') == c['ko'])): return c
    return None


def cat_label(c):
    """.think + gloss: the dot is the only orange, the word is ink; the gloss follows the language."""
    return f'<span class="cl"><i>.</i>{esc(c["slug"])}</span><small>{bi(esc(c["en"]), esc(c["ko"]))}</small>'


def rows(issue, base):
    """Issue index grouped by subject category (category_ko in front matter), each row with its form label."""
    groups = []  # [category dict or None, [(n, article)]]
    for i, a in enumerate(issue['arts'], 1):
        c_ = cat_of(a['fm']); ck = c_['slug'] if c_ else (a['fm'].get('category_ko') or a['fm'].get('topic') or '')
        if groups and groups[-1][2] == ck: groups[-1][1].append((i, a))
        else: groups.append([c_, [(i, a)], ck])
    out = []
    for cat, items, ck in groups:
        if cat:
            out.append(f'<div class="cat"><h2 class="cat-h">{cat_label(cat)}</h2><p class="cat-l">{bi(esc(nbl(cat["line_en"])), esc(nbl(cat["line_ko"])))}</p></div>')
        elif ck:
            out.append(f'<div class="cat"><h2 class="cat-h">{esc(ck)}</h2></div>')
        for i, a in items:
            fm = a['fm']
            en, ko = art_title(a, 'en'), art_title(a, 'ko')
            pv = ''
            if fm.get('image'):
                src = f"@@B@@issues/{issue['num']}/files/{fm['image']}"
                pv = f' data-pv="{src}" data-pv-ko="{src}"'
            out.append(f'''<a class="row" href="{base}{a['slug']}/"{pv}{ordattr(a)}>
<span class="n">{i:02d}</span><span class="t hdf">{series_chip(a)}{hd(en, ko)}</span><span class="d">{bi(esc(g(fm, 'dek', 'en')), esc(g(fm, 'dek', 'ko')))}</span><span class="g">{bi(esc(g(fm, 'tag', 'en')), esc(g(fm, 'tag', 'ko')))}</span><span class="ar">→</span></a>''')
    return '<div class="ix">' + ''.join(out) + '</div>'


def cover_card(B, issue, href):
    fm = issue['fm']
    if cover_src(issue):
        return f'<a class="icover icover-img" href="{href}" aria-label="Issue {int(issue["num"]):02d}"><img src="{cover_url(B, issue)}" alt="{bi_attr(issue)}" width="1586" height="2078" loading="lazy"></a>'
    color = fm.get('color', '#EB4A2D')
    ink = '#101010' if fm.get('cover_text') == 'dark' else '#F7F3EA'
    lines = ''.join(f'<li><b>{i:02d}</b>{bi(esc(art_cover(a, "en")), esc(art_cover(a, "ko")))}</li>' for i, a in enumerate(issue['arts'][:6], 1))
    img = f'<img class="ic-art" src="{B}issues/{issue["num"]}/files/{fm["cover_image"]}" alt="">' if fm.get('cover_image') else ''
    return f'''<a class="icover" href="{href}" aria-label="Issue {int(issue['num']):02d}" style="background:{color};color:{ink}"><div class="ic-top"><span class="ic-mast wm">{WM}</span><span class="ic-no">No.{int(issue['num']):02d}<br>{esc(fm.get('date', ''))}</span></div>
<div class="ic-theme hdf">{bi(esc(issue_parts(fm, "en")[1]), esc(issue_parts(fm, "ko")[1]))}</div>{img}<ul class="ic-lines">{lines}</ul><div class="ic-foot"><span>.webwobble</span><span>{bi('Issue', '호')} {int(issue['num']):02d}</span></div></a>'''


def fix(s, B):
    return s.replace('@@B@@', B).replace('<main>', '<main id="main">')


BRAND_INK = '#FF3D00'


def issue_ink(issue):
    """Spot colour of the issue (front matter ink:). Charts, logo .web, accents and the ticker follow it on that issue's pages."""
    return (issue['fm'].get('ink') or BRAND_INK).strip()


def ink_fg(ink):
    """text colour that reads on the issue colour (black on orange, cream on blue and red)"""
    h = ink.lstrip('#'); r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    lin = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    L = .2126 * lin(r) + .7152 * lin(g) + .0722 * lin(b)
    return '#0B0B0B' if (L + .05) / .0525 >= 5.5 else '#F7F6F3'


def inked(page, issue):
    ink = issue_ink(issue)
    if ink.upper() == BRAND_INK: return page
    i = page.find('<body id="top"')
    head_, rest = page[:i], page[i:]
    rest = re.sub(BRAND_INK, ink, rest, flags=re.I)  # inline svg charts and drawings
    return head_ + rest.replace('<body id="top"', f'<body id="top" style="--a:{ink};--af:{ink_fg(ink)}" data-ink="{ink}"', 1)


# ---------------------------------------------------------------- pages
def wg_strip(B, iss):
    return f'''<div class="wgs" aria-hidden="true"><img src="{B}mag/img/wg-strip.png" alt="" width="1920" height="360">
<p class="wgs-c"><span>PIXEL SORT / SLIT-SCAN / TILE / ピクセルソート / 픽셀 정렬 / mosaïque</span></p></div>'''


def past_issues(old, B):
    """Back issues on the home page: one line per earlier issue, newest first."""
    if not old: return ''
    lines = ''.join(
        f'<a class="row" href="{B}issues/{i["num"]}/"><span class="n">{int(i["num"]):02d}</span>'
        f'<span class="t hdf">{ihd(i["fm"])}</span>'
        f'<span class="d">{bi(esc(g(i["fm"], "lede", "en")), esc(g(i["fm"], "lede", "ko")))}</span>'
        f'<span class="g">{esc(i["fm"].get("date", ""))}</span><span class="ar">→</span></a>' for i in old)
    return f'<section class="sec"><div class="in"><div class="kick">{bi("Back issues", "지난 호")}</div><div class="ix">{lines}</div></div></section>'


def card_media(it, a):
    """대표 이미지: front matter image, 본문 첫 사진, 글의 아스키 그림, 없으면 호 색 면"""
    fm = a['fm']; num = it['num']
    img = fm.get('image', '')
    if not img:
        m = re.search(r'img/[A-Za-z0-9_./-]+\.(?:jpg|jpeg|png|webp)', (a.get('ko') or '') + (a.get('en') or ''))
        img = m.group(0) if m and os.path.exists(os.path.join(it['dir'], m.group(0))) else ''
    if img and os.path.exists(os.path.join(it['dir'], img)):
        tag = f'<img class="fc-i" loading="lazy" src="@@B@@issues/{num}/files/{img}" alt="">'
        # 본문 사진과 같은 문법: 흑백 바탕에 호 색을 손으로 정한 한 부분(data-pt)에만 얹는다
        pt = re.search(r'<img [^>]*src="' + re.escape(img) + r'"[^>]*data-pt="([^"]+)"', (a.get('ko') or '') + (a.get('en') or ''))
        if pt and pt.group(1) == 'off': return f'<span class="ptw fc-pw">{tag}</span>'
        if pt:
            try:
                x, y, rx, ry = [float(v) for v in pt.group(1).split(',')]
                return f'<span class="ptw fc-pw" style="--px:{x}%;--py:{y}%;--rx:{rx}%;--ry:{ry}%">{tag}<i class="pt" aria-hidden="true"></i></span>'
            except Exception:
                pass
        return tag
    try:
        k = asciikit2.for_article(a['slug'], a) or asciikit.for_article(a['slug'], a)
    except Exception:
        k = None
    if k:
        m2 = re.match(r'\s*<pre[^>]*>(.*)</pre>\s*$', k[0], re.S)
        inner = m2.group(1) if m2 else esc(k[0])
        cols = max([len(re.sub(r'<[^>]+>', '', ln)) for ln in inner.split('\n')] or [60]) or 60
        fs = max(1.2, min(3.2, 92 / (cols * 0.6)))
        return f'<pre class="fc-ar" aria-hidden="true" style="font-size:{fs:.2f}cqw">{inner}</pre>'
    c_ = cat_of(fm)
    return f'<span class="fc-blk" aria-hidden="true"><b>.{c_["slug"] if c_ else "web"}</b></span>'


def home_issues(issues, B):
    its = sorted(issues, key=lambda i: int(i['num']))
    slides = []
    for it in its:
        fm = it['fm']; base = f'{B}issues/{it["num"]}/'
        de, dk = g(fm, 'date_full', 'en') or fm.get('date', ''), g(fm, 'date_full', 'ko') or fm.get('date', '')
        slides.append(f'''<div class="bn-slide" role="group" aria-roledescription="slide" aria-label="{int(it['num'])} / {len(its)}"><section class="cover2"><div class="in">{cover_card(B, it, base)}
<div class="cvr-text"><div class="meta"><span class="chip">{bi('Issue', '호')} {int(it['num']):02d}</span><span class="chip">{bi(esc(de), esc(dk))}</span></div>
<h2 class="hdf">{ihd(fm)}</h2>
<p class="lede">{bi(esc(g(fm, 'lede', 'en')), esc(g(fm, 'lede', 'ko')))}</p>
<a class="btn" href="{base}">{bi('Read the issue', '이 호 읽기')} \u2192</a></div></div></section></div>''')
    dots = ''.join(f'<button type="button" class="bn-dot" aria-label="{int(i["num"])}호 / Issue {int(i["num"])}"></button>' for i in its)
    banner = f'''<section class="banner" aria-roledescription="carousel" aria-label="Issues / 호"><div class="bn-track" tabindex="0">{''.join(slides)}</div>
<div class="bn-ctl in"><button type="button" class="bn-prev" aria-label="Previous / 이전">\u2190</button><div class="bn-dots">{dots}</div><button type="button" class="bn-next" aria-label="Next / 다음">\u2192</button></div></section>'''
    # finder: filter by issue and category, cards with title, category, author, one-line summary
    cats = [c for c in CATS if any((cat_of(a['fm']) or {}).get('slug') == c['slug'] for it in its for a in it['arts'])]
    itabs = f'<button type="button" class="fb on" data-k="i" data-v="" aria-pressed="true">{bi("All issues", "전체 호")}</button>' + ''.join(f'<button type="button" class="fb" data-k="i" data-v="{it["num"]}" aria-pressed="false">{bi("No." + str(int(it["num"])), str(int(it["num"])) + "호")}</button>' for it in its)
    ctabs = f'<button type="button" class="fb on" data-k="c" data-v="" aria-pressed="true">{bi("All categories", "전체 분류")}</button>' + ''.join(f'<button type="button" class="fb" data-k="c" data-v="{c["slug"]}" aria-pressed="false">{cat_label(c)}</button>' for c in cats)
    cards = []; lrows = []
    for it in its:
        for a in it['arts']:
            fm = a['fm']; c = cat_of(fm)
            one_ko = g(fm, 'dek', 'ko') or (sum_paras(fm.get('summary_ko', '')) or [''])[0]
            one_en = g(fm, 'dek', 'en') or (sum_paras(fm.get('summary_en', '')) or [''])[0]
            au = fm.get('author', '').strip() or '@yhk'
            lrows.append(flat_row(B, it, a, f' data-i="{it["num"]}" data-c="{c["slug"] if c else ""}"'))
            col = esc(str(fm.get('ink') or it['fm'].get('ink') or it['fm'].get('color') or '#FF3D00'))
            media = card_media(it, a)
            cards.append(f'''<li class="fc" data-i="{it['num']}" data-c="{c['slug'] if c else ''}"{ordattr(a)} style="--ic:{col}"><a href="{B}issues/{it['num']}/{a['slug']}/"><span class="fc-m">{media}<span class="fc-no">{bi('No.' + str(int(it['num'])), str(int(it['num'])) + '호')}</span></span>
<span class="fc-b"><span class="fc-cat">{cat_label(c) if c else ''}</span>{series_chip(a)}<strong class="hdf fc-t">{hd(art_title(a, 'en'), art_title(a, 'ko'))}</strong><span class="fc-d">{bi(esc(one_en), esc(one_ko))}</span><span class="fc-a">{esc(au)}</span></span></a></li>''')
    finder = f'''<section class="sec finder" aria-labelledby="fd-h"><div class="in"><div class="kick" id="fd-h">{bi('Find a piece', '글 찾기')}</div>
<div class="fts" role="group" aria-label="Issue / 호">{itabs}</div><div class="fts" role="group" aria-label="Category / 분류">{ctabs}</div>
<form class="sf" role="search" action="{B}search/" method="get"><input class="sq" type="search" name="q" autocomplete="off" aria-label="Search / 검색" placeholder="Search / 검색"><button class="sb2" type="submit">{bi("Search", "검색")}</button></form>
<div class="fd-bar"><p class="fd-n" aria-live="polite"></p>{sortbar('issue')}<div class="vw" role="group" aria-label="View / 보기"><button type="button" class="fb vb" data-view="list" aria-pressed="false">{bi("List", "목록 보기")}</button><button type="button" class="fb vb on" data-view="cards" aria-pressed="true">{bi("Cards", "카드 보기")}</button></div></div>
<div class="ix fl" hidden>{''.join(lrows)}</div><ul class="fcs">{''.join(cards)}</ul></div></section>'''
    return banner + finder

HOMEJS = """(function(){
var tr=document.querySelector('.bn-track');if(tr){var sl=tr.children,n=sl.length,dots=document.querySelectorAll('.bn-dot'),cur=0,timer=null,paused=false;
var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function go(i,smooth){cur=(i+n)%n;tr.scrollTo({left:sl[cur].offsetLeft-tr.offsetLeft,behavior:(smooth&&!rm)?'smooth':'auto'});mark()}
function mark(){dots.forEach(function(d,k){d.setAttribute('aria-current',k===cur?'true':'false')})}
function idx(){var w=tr.clientWidth||1;return Math.round(tr.scrollLeft/w)}
tr.addEventListener('scroll',function(){var k=idx();if(k!==cur&&k>=0&&k<n){cur=k;mark()}},{passive:true});
document.querySelector('.bn-prev').addEventListener('click',function(){go(cur-1,true)});
document.querySelector('.bn-next').addEventListener('click',function(){go(cur+1,true)});
dots.forEach(function(d,k){d.addEventListener('click',function(){go(k,true)})});
function play(){if(rm||timer)return;timer=setInterval(function(){if(!paused&&!document.hidden)go(cur+1,true)},6000)}
function hold(){paused=true}function rel(){paused=false}
var bn=document.querySelector('.banner');['mouseenter','focusin','touchstart','pointerdown'].forEach(function(e){bn.addEventListener(e,hold,{passive:true})});
['mouseleave','focusout'].forEach(function(e){bn.addEventListener(e,rel)});
tr.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){go(cur+1,true)}if(e.key==='ArrowLeft'){go(cur-1,true)}});
mark();play()}
var st={i:'',c:''},cards=[].slice.call(document.querySelectorAll('.fc,.fr')),note=document.querySelector('.fd-n');
function prune(){document.querySelectorAll('.fb[data-k="c"][data-v]').forEach(function(b){var v2=b.dataset.v;if(!v2)return;var has=cards.some(function(c){return c.classList.contains('fr')&&c.dataset.c===v2&&(!st.i||c.dataset.i===st.i)});b.hidden=!has;if(!has&&st.c===v2){st.c='';document.querySelectorAll('.fb[data-k="c"]').forEach(function(x){var on=x.dataset.v==='';x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')})}})}
function apply(){prune();var v=0;cards.forEach(function(c){var ok=(!st.i||c.dataset.i===st.i)&&(!st.c||c.dataset.c===st.c);c.hidden=!ok;if(ok&&c.classList.contains('fr'))v++});
if(note)note.textContent=v+' / '+(cards.length/2)}
document.querySelectorAll('.fb[data-k]').forEach(function(b){b.addEventListener('click',function(){var k=b.dataset.k;st[k]=b.dataset.v;document.querySelectorAll('.fb[data-k="'+k+'"]').forEach(function(x){var on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')});apply()})});
function view(v){var fl=document.querySelector('.fl'),fc=document.querySelector('.fcs');if(!fl||!fc)return;fl.hidden=v==='cards';fc.hidden=v!=='cards';document.querySelectorAll('.vb').forEach(function(x){var on=x.dataset.view===v;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')});try{localStorage.setItem('ww_view2',v)}catch(e){}}
document.querySelectorAll('.vb').forEach(function(b){b.addEventListener('click',function(){view(b.dataset.view)})});
var hm=location.hash.match(/^#([ic])=([\w-]+)/);if(hm){var hb=document.querySelector('.fb[data-k="'+hm[1]+'"][data-v="'+hm[2]+'"]');if(hb){hb.click();var fd=document.getElementById('finder')||hb.closest('section');if(fd)fd.scrollIntoView()}}
var sv='cards';try{sv=localStorage.getItem('ww_view2')||'cards'}catch(e){}view(sv);
apply()})();"""


def page_home(issues, B=''):
    h = head(B, '.webwobble', '.webwobble', DESC_EN, DESC_KO)
    if not issues:
        body = f'''{nav(B)}<main>{masthead(B, TAG_EN, TAG_KO, '', 3, 'No.01', bi('In preparation', '준비 중'))}<section class="cover2"><div class="in">
<div class="icover empty-c" style="background:#EB4A2D;color:#F7F3EA"><div class="ic-top"><span class="ic-mast wm">{WM}</span><span class="ic-no">No.01</span></div>
<div class="ic-foot"><span>{bi('No.01 is not out yet.', '1호는 아직 나오지 않았다.')}</span><span>.webwobble</span></div></div>
<div class="cvr-text"><div class="kick">{bi('Magazine', '매거진')}</div><h1 class="hdf">.webwobble</h1>
<p class="lede">{bi(DESC_EN + ' The first issue is not out yet.', DESC_KO + ' 첫 호는 아직 나오지 않았다.')}</p>
<a class="btn" href="{B}issues/">{bi('All issues', '호 목록')} →</a></div></div></section>
</main>{foot(B)}'''
        return fix(h + body, B)
    iss = issues[0]
    fm = iss['fm']
    base = f'{B}issues/{iss["num"]}/'
    tick = [('.webwobble', '.webwobble'), (issue_name(fm, 'en'), issue_name(fm, 'ko'))] + [(art_title(a, 'en'), art_title(a, 'ko')) for a in iss['arts']]
    de, dk = g(fm, 'date_full', 'en') or fm.get('date', ''), g(fm, 'date_full', 'ko') or fm.get('date', '')
    alltags = fm.get('tags') or ' / '.join(a['fm'].get('tags', '') for a in iss['arts'] if a['fm'].get('tags'))
    body = f'''{nav(B)}<main>{masthead(B, TAG_EN, TAG_KO, alltags, 5, f"No.{int(iss['num']):02d}", esc(fm.get('date', '')))}{wg_strip(B, iss)}{home_issues(issues, B)}<script src="{B}mag/home.js" defer></script><script src="{B}mag/sort.js" defer></script></main>{foot(B)}'''
    return fix(h + body, B)


def series_slug(fm):
    t = re.sub(r'[^a-z0-9]+', '-', (fm.get('series_en') or '').lower()).strip('-')[:60].strip('-')
    import zlib
    return t or 'series-%d' % (zlib.crc32(fm.get('series_ko', '').encode()) % 1000)


def build_series(issues):
    S = {}
    for it in sorted(issues, key=lambda i: int(i['num'])):
        for a in it['arts']:
            fm = a['fm']
            if not fm.get('series_ko'): continue
            sl = series_slug(fm)
            d = S.setdefault(sl, {'ko': fm['series_ko'], 'en': fm.get('series_en') or fm['series_ko'], 'of': 0, 'items': []})
            try: d['of'] = max(d['of'], int(fm.get('series_of') or 0))
            except ValueError: pass
            d['items'].append((int(re.sub(r'\D', '', str(fm.get('series_no', '0'))) or 0), it, a))
    for d in S.values(): d['items'].sort(key=lambda t: t[0])
    return S


SERIES = {}


def series_rows(B, sl, cur=None):
    d = SERIES[sl]; out = []
    have = {n for n, _, _ in d['items']}
    total = max(d['of'], max(have) if have else 0)
    byno = {n: (it, a) for n, it, a in d['items']}
    for n in range(1, total + 1):
        if n in byno:
            it, a = byno[n]; fm = a['fm']
            col = esc(str(it['fm'].get('ink') or it['fm'].get('color') or '#FF3D00'))
            one_ko = g(fm, 'dek', 'ko') or (sum_paras(fm.get('summary_ko', '')) or [''])[0]
            one_en = g(fm, 'dek', 'en') or (sum_paras(fm.get('summary_en', '')) or [''])[0]
            out.append(f'''<li class="sx{' now' if cur is a else ''}" style="--ic:{col}"><a href="{B}issues/{it['num']}/{a['slug']}/"{' aria-current="page"' if cur is a else ''}><span class="sr-n">{n:02d}</span><span class="sr-i">{bi('No.' + str(int(it['num'])), str(int(it['num'])) + '호')}</span><span class="sr-t hdf">{hd(art_title(a, 'en'), art_title(a, 'ko'))}</span><span class="sr-d">{bi(esc(one_en), esc(one_ko))}</span></a></li>''')
        else:
            out.append(f'<li class="sx off"><span class="sr-n">{n:02d}</span><span class="sr-i">&nbsp;</span><span class="sr-t">{bi("Coming later", "아직 나오지 않았다")}</span><span class="sr-d"></span></li>')
    return f'<ol class="srs">{"".join(out)}</ol>'


def page_series(sl, B='../../'):
    d = SERIES[sl]
    h = head(B, d['en'], d['ko'], 'A series across issues.', '여러 호에 걸쳐 실리는 연재.')
    KO_HD.update(d['ko'])
    body = f'''{nav(B)}<main><section class="pagehd"><div class="in"><div class="kick">{bi('Series', '연재')}</div><h1 class="hdf">{hd(d['en'], d['ko'])}</h1><p class="lede">{bi(str(len(d['items'])) + ' of ' + str(max(d['of'], len(d['items']))) + ' parts out.', '전 ' + str(max(d['of'], len(d['items']))) + '회 가운데 ' + str(len(d['items'])) + '회가 나왔다.')}</p></div></section>
<section class="sec"><div class="in">{series_rows(B, sl)}</div></section></main>{foot(B)}'''
    return fix(h + body, B)


def page_series_index(B='../'):
    h = head(B, 'Series', '연재', 'Every series in .webwobble.', '.webwobble의 모든 연재.')
    cards = ''.join(f'<li class="sx"><a href="{B}series/{sl}/"><span class="sr-n">{len(d["items"])}/{max(d["of"], len(d["items"]))}</span><span class="sr-t hdf">{hd(d["en"], d["ko"])}</span></a></li>' for sl, d in SERIES.items())
    body = f'''{nav(B)}<main><section class="pagehd"><div class="in"><div class="kick">{bi('Archive', '아카이브')}</div><h1 class="hdf">{hd('Series', '연재')}</h1></div></section>
<section class="sec"><div class="in"><ol class="srs">{cards}</ol></div></section></main>{foot(B)}'''
    return fix(h + body, B)


def vtabs(B, cur):
    t = [('issue', 'By issue', '호별 보기', 'issues/'), ('category', 'By category', '분류별 보기', 'issues/category/'), ('all', 'All, newest first', '전체 보기 (최신순)', 'issues/all/')]
    return '<div class="vtabs">' + ''.join(f'<a href="{B}{u}"{" aria-current=page" if k == cur else ""}>{bi(e, k_)}</a>' for k, e, k_, u in t) + '</div>'



_ORD = [0]


def ordattr(a, num=None):
    _ORD[0] += 1
    return f' data-d="{esc(str(a["fm"].get("date", "")))}" data-o="{_ORD[0]}"'


def sortbar(mode='news', B='../'):
    """정렬 버튼. mode news = 최신순·오래된순, issue = 호 순서·최신순·오래된순, rel = 관련도순·최신순·오래된순(검색)"""
    if mode == 'news':
        opts = [('new', 'Newest', '최신순', 1), ('old', 'Oldest', '오래된순', 0)]
    elif mode == 'issue':
        opts = [('ord', 'By issue', '호 순서', 1), ('new', 'Newest', '최신순', 0), ('old', 'Oldest', '오래된순', 0)]
    else:
        opts = [('rel', 'Relevance', '관련도순', 1), ('new', 'Newest', '최신순', 0), ('old', 'Oldest', '오래된순', 0)]
    b = ''.join(f'<button type="button" class="fb sb{" on" if on else ""}" data-s="{k}" aria-pressed="{"true" if on else "false"}">{bi(e, ko)}</button>' for k, e, ko, on in opts)
    own = ' data-own="1"' if mode == 'rel' else ''
    return f'<div class="sortbar" role="group" aria-label="Sort / 정렬"{own}><span class="sb-l">{bi("Sort", "정렬")}</span>{b}</div>'


def flat_row(B, iss, a, extra=''):
    fm = a['fm']; num = int(iss['num'])
    en, ko = art_title(a, 'en'), art_title(a, 'ko')
    col = iss['fm'].get('color', '#EB4A2D')
    return f'''<a class="row{' fr' if extra else ''}" href="{B}issues/{iss['num']}/{a['slug']}/"{extra}{ordattr(a)}>
<span class="n" style="color:{col}">{bi(f'No.{num}', f'{num}호')}</span><span class="t hdf">{series_chip(a)}{hd(en, ko)}</span><span class="d">{bi(esc(g(fm, 'dek', 'en')), esc(g(fm, 'dek', 'ko')))}</span><span class="g">{esc(str(fm.get('date', '')))}</span><span class="ar">→</span></a>'''


def all_arts(issues):
    out = []
    for iss in issues:
        for a in iss['arts']: out.append((iss, a))
    return out


def page_category(issues, B='../../'):
    h = head(B, 'By category', '분류별 보기', 'Every article by category.', '모든 글을 분류별로 모았다.')
    arts = all_arts(issues)
    sec = ''
    for c in CATS:
        its = [(i, a) for i, a in arts if (cat_of(a['fm']) or {}).get('slug') == c['slug']]
        if not its: continue
        its.sort(key=lambda t: str(t[1]['fm'].get('date', '')), reverse=True)
        sec += f'<div class="cat"><h2 class="cat-h">{cat_label(c)}</h2><p class="cat-l">{bi(esc(nbl(c["line_en"])), esc(nbl(c["line_ko"])))}</p></div>' + ''.join(flat_row(B, i, a) for i, a in its)
    body = f'''{nav(B)}<main><section class="pagehd"><div class="in"><div class="kick">{bi('Archive', '아카이브')}</div><h1 class="hdf">{hd('By category', '분류별 보기')}</h1>{vtabs(B, 'category')}</div></section>
<section class="sec"><div class="in">{sortbar('news')}<div class="ix">{sec}</div></div></section></main><script src="{B}mag/sort.js" defer></script>{foot(B)}'''
    return fix(h + body, B)



def md_plain(t):
    """검색용 본문: 마크다운·표·그림·각주 표지를 걷어 낸 평문"""
    t = re.sub(r'<svg.*?</svg>|<style.*?</style>|<script.*?</script>', ' ', t or '', flags=re.S)
    t = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', t)
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t)
    t = re.sub(r'\[\^[^\]]+\]:?', ' ', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = re.sub(r'^\s*(?:[-:| ]{3,}|\|)\s*$', ' ', t, flags=re.M)
    t = re.sub(r'[#>*_`|\\]+', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()


def build_search(issues):
    meta, body = [], []
    for iss in issues:
        col = str(iss['fm'].get('ink') or iss['fm'].get('color') or '#FF3D00')
        for a in iss['arts']:
            fm = a['fm']; c = cat_of(fm) or {}
            ser = ' '.join(str(fm.get(k, '')) for k in ('series_ko', 'series_en'))
            summ_ko = ' '.join(sum_paras(fm.get('summary_ko', ''))).replace('\u2060', '').replace('\u00a0', ' ')
            summ_en = ' '.join(sum_paras(fm.get('summary_en', ''))).replace('\u2060', '').replace('\u00a0', ' ')
            clean = lambda x: str(x or '').replace('\u2060', '').replace('\u00a0', ' ')
            meta.append({'u': f"issues/{iss['num']}/{a['slug']}/", 'n': int(iss['num']), 'k': col,
                         'tk': art_title(a, 'ko'), 'te': art_title(a, 'en'),
                         'dk': clean(g(fm, 'dek', 'ko')), 'de': clean(g(fm, 'dek', 'en')),
                         'sk': summ_ko, 'se': summ_en,
                         'g': clean(fm.get('tags', '')) + ' ' + clean(fm.get('tag_ko', '')) + ' ' + clean(fm.get('tag_en', '')),
                         'a': clean(fm.get('author', '')) or '@yhk',
                         'd': str(fm.get('date', '')), 'c': c.get('slug', ''), 'ck': c.get('ko', ''), 'ce': c.get('en', ''), 'sr': ser.strip()})
            body.append(md_plain(a['ko']))
    write('mag/search.json', json.dumps(meta, ensure_ascii=False, separators=(',', ':')))
    write('mag/search-body.json', json.dumps(body, ensure_ascii=False, separators=(',', ':')))


SEARCHJS = r"""(function(){
var L=function(){return document.documentElement.lang==='ko'?'ko':'en'};
var q=document.getElementById('sq'),out=document.getElementById('sres'),note=document.getElementById('sn');
if(!q)return;var base=document.getElementById('sres').dataset.b;
var M=null,Bd=null,loading=0,sm='rel';
var sbs=document.querySelectorAll('.sortbar .sb');sbs.forEach(function(b){b.addEventListener('click',function(){sm=b.dataset.s;sbs.forEach(function(x){var on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')});run()})});
function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function rx(t){return new RegExp(t.split('').map(function(c){return c.replace(/[.*+?^${}()|[\]\\/]/g,'\$&')}).join('\s*'),'i')}
function hl(s,rs){var spans=[];rs.forEach(function(r){var g=new RegExp(r.source,'gi'),m;while((m=g.exec(s))&&m[0].length){spans.push([m.index,m.index+m[0].length])}});spans.sort(function(a,b){return a[0]-b[0]});var o='',p=0;spans.forEach(function(x){if(x[0]<p)return;o+=esc(s.slice(p,x[0]))+'<mark>'+esc(s.slice(x[0],x[1]))+'</mark>';p=x[1]});return o+esc(s.slice(p))}
function snip(txt,rs){var best=-1;for(var i=0;i<rs.length;i++){var m=rs[i].exec(txt);if(m&&(best<0||m.index<best))best=m.index}if(best<0)return null;var a=Math.max(0,best-40),z=Math.min(txt.length,best+110);return(a>0?'…':'')+txt.slice(a,z)+(z<txt.length?'…':'')}
function run(){
 var v=q.value.trim();
 try{history.replaceState(null,'',v?'?q='+encodeURIComponent(v):location.pathname)}catch(e){}
 if(!v){out.innerHTML='';note.textContent='';return}
 if(!M){if(!loading){loading=1;Promise.all([fetch(base+'mag/search.json').then(function(r){return r.json()}),fetch(base+'mag/search-body.json').then(function(r){return r.json()})]).then(function(r){M=r[0];Bd=r[1];run()}).catch(function(){note.textContent=L()==='ko'?'색인을 불러오지 못했다.':'Could not load the index.'})}note.textContent=L()==='ko'?'색인을 불러오는 중':'Loading';return}
 var terms=v.toLowerCase().split(/\s+/).filter(Boolean),rs=terms.map(rx),lang=L(),res=[];
 M.forEach(function(m,i){
  var ti=lang==='ko'?m.tk:m.te,de=lang==='ko'?m.dk:m.de,su=lang==='ko'?m.sk:m.se;
  var fields=[[m.tk+' '+m.te,10],[m.dk+' '+m.de,4],[m.sk+' '+m.se,4],[m.g+' '+m.a+' '+m.ck+' '+m.ce+' '+m.c+' '+m.sr,6],[Bd[i],1]],sc=0;
  for(var t=0;t<rs.length;t++){var hit=0;for(var f=0;f<fields.length;f++){if(rs[t].test(fields[f][0])){hit=Math.max(hit,fields[f][1])}}if(!hit)return;sc+=hit}
  var ex=snip(su,rs)||snip(de,rs)||snip(Bd[i],rs)||(su||de).slice(0,120);
  res.push({m:m,sc:sc,ti:ti,ex:ex})});
 res.sort(function(a,b){if(sm==='new')return b.m.d<a.m.d?-1:b.m.d>a.m.d?1:b.m.n-a.m.n;if(sm==='old')return a.m.d<b.m.d?-1:a.m.d>b.m.d?1:a.m.n-b.m.n;return b.sc-a.sc||b.m.n-a.m.n});
 note.textContent=lang==='ko'?res.length+'편':res.length+(res.length===1?' article':' articles');
 out.innerHTML=res.slice(0,60).map(function(r){var m=r.m;return '<li class="sh" style="--ic:'+m.k+'"><a href="'+base+m.u+'"><span class="sh-n">'+(lang==='ko'?m.n+'호':'No.'+m.n)+'</span><span class="sh-c">'+esc(lang==='ko'?m.ck:m.ce)+'</span><span class="sh-t hdf">'+hl(r.ti,rs)+'</span><span class="sh-x">'+hl(r.ex,rs)+'</span></a></li>'}).join('')||'<li class="sh-0">'+(lang==='ko'?'일치하는 글이 없다.':'No matching article.')+'</li>'}
q.addEventListener('input',run);
document.getElementById('sform').addEventListener('submit',function(e){e.preventDefault();run()});
new MutationObserver(run).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
var m=location.search.match(/[?&]q=([^&]*)/);if(m){q.value=decodeURIComponent(m[1].replace(/\+/g,' '))}run();
})();"""



SORTJS = r"""(function(){
var bar=document.querySelector('.sortbar:not([data-own])');if(!bar)return;
var runs=[];
var all=[].slice.call(document.querySelectorAll('[data-d][data-o]'));
all.forEach(function(el){var prev=el.previousElementSibling;if(prev&&prev.hasAttribute('data-o')&&prev.parentNode===el.parentNode){runs[runs.length-1].items.push(el)}else{runs.push({items:[el]})}});
runs.forEach(function(r){var last=r.items[r.items.length-1];r.parent=last.parentNode;r.after=last.nextSibling});
function key(el){return el.getAttribute('data-d')||''}
function sort(m){runs.forEach(function(r){var a=r.items.slice();a.sort(function(x,y){var o=(+x.getAttribute('data-o'))-(+y.getAttribute('data-o'));if(m==='ord')return o;var c=key(x)<key(y)?-1:key(x)>key(y)?1:0;return (m==='new'?-c:c)||o});var f=document.createDocumentFragment();a.forEach(function(e){f.appendChild(e)});r.parent.insertBefore(f,r.after)})}
var bs=bar.querySelectorAll('.sb');bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){var on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')});sort(b.dataset.s)})})
})();"""


ISSUES_ALL = []


def _tagset(fm):
    return {x.strip().lower() for x in re.split(r'[,/·]', str(fm.get('tags', '')) + ',' + str(fm.get('tag_ko', ''))) if x.strip()}


def related_html(issue, a, B):
    fm = a['fm']; c0 = (cat_of(fm) or {}).get('slug'); t0 = _tagset(fm); sl0 = series_slug(fm) if fm.get('series_ko') else None
    cand = []
    for iss in ISSUES_ALL:
        for b in iss['arts']:
            if b is a: continue
            f = b['fm']; sc = 0
            if c0 and (cat_of(f) or {}).get('slug') == c0: sc += 3
            sc += min(4, len(t0 & _tagset(f)))
            if sl0 and f.get('series_ko') and series_slug(f) == sl0: sc -= 2  # same series is already listed above
            if sc > 0: cand.append((sc, str(f.get('date', '')), iss, b))
    cand.sort(key=lambda t: (-t[0], t[1]), reverse=False)
    top = cand[:3]
    if not top: return ''
    rows = ''.join(flat_row(B, i, b) for _, _, i, b in top)
    return f'<section class="rel"><div class="in"><div class="kick">{bi("Related", "관련 글")}</div><div class="ix">{rows}</div></div></section>'


def build_feeds(issues):
    from email.utils import format_datetime
    import datetime as dt
    def ts(a):
        try: d = dt.datetime.strptime(str(a['fm'].get('date', ''))[:10], '%Y-%m-%d')
        except Exception: d = dt.datetime(2026, 12, 1)
        return d.replace(tzinfo=dt.timezone.utc)
    def item(iss, a):
        u = f"{SITE}issues/{iss['num']}/{a['slug']}/"
        return (f"<item><title>{esc(art_title(a, 'ko'))}</title><link>{u}</link><guid>{u}</guid><pubDate>{format_datetime(ts(a))}</pubDate>"
                f"<category>{esc((cat_of(a['fm']) or {}).get('ko', ''))}</category><description>{esc(' '.join(sum_paras(a['fm'].get('summary_ko', ''))).replace(chr(0x2060), '').replace(chr(0xa0), ' ') or g(a['fm'], 'dek', 'ko'))}</description></item>")
    def feed(title, path, its):
        its = sorted(its, key=lambda t: ts(t[1]), reverse=True)
        write(path, f'<?xml version="1.0" encoding="utf-8"?><rss version="2.0"><channel><title>{esc(title)}</title><link>{SITE}</link><description>{esc(DESC_KO)}</description><language>ko</language>' + ''.join(item(i, a) for i, a in its) + '</channel></rss>')
    feed('.webwobble', 'feed.xml', all_arts(issues))
    for iss in issues: feed(f".webwobble {int(iss['num'])}호", f"issues/{iss['num']}/feed.xml", [(iss, a) for a in iss['arts']])
    urls = [SITE, SITE + 'issues/', SITE + 'issues/category/', SITE + 'issues/all/', SITE + 'about/', SITE + 'series/', SITE + 'search/']
    urls += [f"{SITE}issues/{i['num']}/" for i in issues] + [f'{SITE}series/{sl}/' for sl in SERIES]
    lm = {}
    body = ''.join(f'<url><loc>{u}</loc></url>' for u in urls)
    for iss in issues:
        for a in iss['arts']:
            body += f"<url><loc>{SITE}issues/{iss['num']}/{a['slug']}/</loc><lastmod>{str(a['fm'].get('date', ''))[:10]}</lastmod></url>"
    write('sitemap.xml', f'<?xml version="1.0" encoding="utf-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{body}</urlset>')
    write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
    try:
        from PIL import Image
        im = Image.open(os.path.join(HERE, 'logo', 'favicon_192.png')).convert('RGBA')
        im.save(os.path.join(ROOT, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
    except Exception as e: print('favicon.ico skipped', e)


EXTRASJS = r"""(function(){
var ko=function(){return document.documentElement.lang==='ko'};
function copy(t,b){var done=function(){var o=b.textContent;b.textContent=ko()?'복사했다':'Copied';setTimeout(function(){b.textContent=o},1400)};
 if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(done,done)}else{var x=document.createElement('textarea');x.value=t;document.body.appendChild(x);x.select();try{document.execCommand('copy')}catch(e){}x.remove();done()}}
document.querySelectorAll('.art-text h2[id],.art-text h3[id]').forEach(function(h){var a=document.createElement('button');a.type='button';a.className='hl';a.setAttribute('aria-label','link');a.textContent='#';
 a.addEventListener('click',function(){var u=location.href.split('#')[0]+'#'+h.id;history.replaceState(null,'',u);copy(u,a)});h.appendChild(a)});
})();"""


def page_search(B='../'):
    h = head(B, 'Search', '검색', 'Search every article.', '모든 글에서 찾는다.')
    body = f'''{nav(B)}<main><section class="pagehd"><div class="in"><div class="kick">{bi('Search', '검색')}</div><h1 class="hdf">{hd('Search', '글 검색')}</h1></div></section>
<section class="sec"><div class="in"><form id="sform" class="sf sfl" role="search" action="" method="get"><input id="sq" class="sq" type="search" name="q" autocomplete="off" autofocus aria-label="Search / 검색" placeholder="Search / 검색"></form>{sortbar('rel')}<p id="sn" class="sn" aria-live="polite"></p><ol id="sres" class="shs" data-b="{B}"></ol></div></section></main>{foot(B)}<script src="{B}mag/search.js" defer></script>'''
    return fix(h + body, B)


def page_saved(B='../'):
    h = head(B, 'Saved articles', '저장한 글', 'Articles saved in this browser.', '이 브라우저에 저장한 글.').replace('<meta property="og:type"', '<meta name="robots" content="noindex"><meta property="og:type"', 1)
    return fix(h + nav(B) + engage.saved_main(B, ) + foot(B) + f'<script src="{B}mag/engage.js" defer></script>', B)


def page_all(issues, B='../../'):
    h = head(B, 'All articles', '전체 보기', 'Every article, newest first.', '모든 글을 최신순으로 모았다.')
    arts = all_arts(issues)
    arts.sort(key=lambda t: str(t[1]['fm'].get('date', '')), reverse=True)
    rows_ = ''.join(flat_row(B, i, a) for i, a in arts)
    body = f'''{nav(B)}<main><section class="pagehd"><div class="in"><div class="kick">{bi('Archive', '아카이브')}</div><h1 class="hdf">{hd('All, newest first', '전체 보기 (최신순)')}</h1>{vtabs(B, 'all')}</div></section>
<section class="sec"><div class="in">{sortbar('news')}<div class="ix">{rows_}</div></div></section></main><script src="{B}mag/sort.js" defer></script>{foot(B)}'''
    return fix(h + body, B)


def page_archive(issues, B='../'):
    h = head(B, 'Issues', '호 목록', 'Every issue of .webwobble, newest first.', '.webwobble에서 낸 호를 최신 호부터 모았다.')
    if issues:
        items = ''
        for i in issues:
            fm = i['fm']
            de, dk = g(fm, 'date_full', 'en') or fm.get('date', ''), g(fm, 'date_full', 'ko') or fm.get('date', '')
            if cover_src(i):
                cv = f'<div class="cvr cvr-img"><img src="{cover_url(B, i)}" alt="{bi_attr(i)}" width="1586" height="2078" loading="lazy"></div>'
            else:
                cv = ''
            items += f'''<a class="iss" href="{B}issues/{i['num']}/" data-d="{esc(str(fm.get('date', '')))}" data-o="{int(i['num'])}">{cv}<div class="cvr" {'hidden ' if cv else ''}style="background:{fm.get('color', '#EB4A2D')};color:{'#101010' if fm.get('cover_text') == 'dark' else '#F7F3EA'}"><b>{int(i['num']):02d}</b><em>{bi(esc(issue_parts(fm, 'en')[1]), esc(issue_parts(fm, 'ko')[1]))}</em></div>
<div class="tx"><div class="kick">{bi(esc(de), esc(dk))}</div><h2 class="hdf">{ihd(fm)}</h2>
<p>{bi(esc(g(fm, 'lede', 'en') or g(fm, 'desc', 'en')), esc(g(fm, 'lede', 'ko') or g(fm, 'desc', 'ko')))}</p><span class="btn">{bi('Read', '읽기')} →</span></div></a>'''
    else:
        items = f'<div class="empty"><p class="first">{bi("No issue has been published yet.", "아직 나온 호가 없다.")}</p></div>'
    body = f'''{nav(B)}<main><section class="pagehd"><div class="in"><div class="kick">{bi('Archive', '아카이브')}</div><h1 class="hdf">{hd('By issue', '호별 보기')}</h1>{vtabs(B, 'issue')}</div></section>
<section class="sec"><div class="in">{sortbar('news') if issues else ''}{items}</div></section></main>{foot(B)}<script src="{B}mag/sort.js" defer></script>'''
    return fix(h + body, B)


def printlink(issue, B):
    # print edition PDF (built by print.py); linked only when the file exists in the repo
    n = issue['num']
    return ''  # 고문 12/14: 인쇄본 비공개, 다시 요청할 때까지 링크를 내보내지 않는다
    if not os.path.exists(os.path.join(ROOT, 'print', f'webwobble-{n}.pdf')): return ''
    return (f'<p class="printlink"><a href="{B}print/webwobble-{n}.pdf">{bi("Print edition (PDF)", "인쇄판 PDF")}</a>'
            f'<span>{bi("The issue as it goes to paper: 210 × 275 mm, trim size.", "종이에 찍히는 판형 그대로 본다. 210 × 275mm, 재단 크기.")}</span></p>')


def page_issue(issue, B='../../'):
    fm = issue['fm']
    h = head(B, issue_name(fm, 'en'), issue_name(fm, 'ko'), g(fm, 'lede', 'en') or g(fm, 'desc', 'en'), g(fm, 'lede', 'ko') or g(fm, 'desc', 'ko'), f"mag/img/og-issue-{issue['num']}.png" if cover_src(issue) else None)
    de, dk = g(fm, 'date_full', 'en') or fm.get('date', ''), g(fm, 'date_full', 'ko') or fm.get('date', '')
    cimg = f'<figure class="ihd-cv"><img src="{cover_url(B, issue)}" alt="{bi_attr(issue)}" width="1586" height="2078"></figure>' if cover_src(issue) else ''
    body = f'''{nav(B)}<main><section class="pagehd shaft-open {'dk' if fm.get('cover_text','light')=='dark' else 'lt'}{' has-cv' if cimg else ''}" style="--ic:{esc(fm.get('ink') or fm.get('color') or '#FF3D00')}"><div class="in">{cimg}<div class="kick">{bi('Issue', '호')} {int(issue['num']):02d} · {bi(esc(de), esc(dk))}</div><h1 class="hdf">{ihd(fm)}</h1>
<p class="lede">{bi(esc(g(fm, 'lede', 'en')), esc(g(fm, 'lede', 'ko')))}</p>{printlink(issue, B)}</div></section>
<section class="sec"><div class="in">{sortbar('issue')}{rows(issue, '')}</div></section></main><script src="{B}mag/sort.js" defer></script>{foot(B)}'''
    return inked(fix(h + body, B), issue)


def notes(h, lang):
    """`[^n]` -> superscript number linking to item n of the numbered reference list (and back)."""
    seen = {}
    def mk(m):
        n = m.group(1); seen[n] = seen.get(n, 0) + 1
        return f'<sup class="fn"><a href="#ref-{lang}-{n}" id="fnr-{lang}-{n}-{seen[n]}" aria-label="참고문헌 {n}">{n}</a></sup>'
    h = re.sub(r'\[\^(\d+)\]', mk, h)
    m = re.search(r'(<h2[^>]*>(?:(?!</h2>).)*?(?:참고문헌|References)(?:(?!</h2>).)*?</h2>.*?)(<ol[^>]*>)(.*?)(</ol>)', h, re.S)
    if m:
        k = [0]
        def li(x):
            k[0] += 1; i = k[0]
            return f'<li id="ref-{lang}-{i}">'
        items = re.sub(r'<li>', li, m.group(3))
        items = re.sub(r'</li>', lambda x: '</li>', items)
        parts = items.split('</li>')
        parts = [p + (f' <a class="fnb" href="#fnr-{lang}-{j}-1" aria-label="본문으로">↑</a>' if (p.strip() and str(j) in seen) else '') for j, p in enumerate(parts, 1)]
        h = h[:m.start(3)] + '</li>'.join(parts) + h[m.end(3):]
        h = h[:m.start(2)] + '<ol class="refl">' + h[m.end(2):]
    return h


def comments_html():
    """giscus (GitHub Discussions) comments. Rendered only when tools/magazine/giscus.json has a category_id,
    i.e. after Discussions is enabled and the giscus app is installed. Loaded on demand (button), never in print."""
    try: cfg = json.load(open(os.path.join(HERE, 'giscus.json'), encoding='utf-8'))
    except Exception: return ''
    if not (cfg.get('repo') and cfg.get('repo_id') and cfg.get('category_id')): return ''
    attrs = ' '.join(f'data-{k.replace("_", "-")}="{esc(str(v))}"' for k, v in cfg.items())
    return (f'<section class="comments" id="comments" aria-labelledby="cmt-h" {attrs}><h2 id="cmt-h">{bi("Comments", "댓글")}</h2>'
            f'<p class="cmt-note">{bi("Comments live in GitHub Discussions; signing in with a GitHub account is required to post.", "댓글은 GitHub Discussions에 쌓이고, 쓰려면 GitHub 계정으로 로그인해야 한다.")}</p>'
            f'<button type="button" class="cmt-open">{bi("Open comments", "댓글 열기")}</button><div class="cmt-slot"></div></section>')


def svg_ids(h, lang):
    """SVG pattern/gradient/marker ids per language block. With one manuscript the en and ko blocks repeat the same ids,
    url(#id) then points at the hidden block and the fill (e.g. hatching) is not painted."""
    ids = set(re.findall(r'<(?:pattern|linearGradient|radialGradient|marker|clipPath|mask|filter)\b[^>]*\sid="([^"]+)"', h))
    for i in ids:
        h = h.replace(f'id="{i}"', f'id="{i}-{lang}"').replace(f'url(#{i})', f'url(#{i}-{lang})').replace(f'href="#{i}"', f'href="#{i}-{lang}"')
    return h


def ptwrap(h):
    """본문 사진: 흑백 바탕에 호 색을 사진의 한 부분(포인트)에만 얹는다. 위치는 img의 data-pt="x,y,rx,ry"(%)로 지정, 기본은 가운데, data-pt="off"는 색 없이 흑백만"""
    def f(m):
        im = m.group(2)
        pt = re.search(r'data-pt="([^"]+)"', im)
        st = ''
        if pt and pt.group(1) == 'off': return f'{m.group(1)}<span class="ptw">{im}</span>'
        if pt:
            try:
                x, y, rx, ry = [float(v) for v in pt.group(1).split(',')]
                st = f' style="--px:{x}%;--py:{y}%;--rx:{rx}%;--ry:{ry}%"'
            except Exception: pass
        return f'{m.group(1)}<span class="ptw"{st}>{im}<i class="pt" aria-hidden="true"></i></span>'
    return re.sub(r'(<figure class="plate"[^>]*>\s*)(<img [^>]*>)', f, h)


def anchor(h, lang):
    h = svg_ids(h, lang)
    h = ptwrap(h)
    k = [0]
    def f(m):
        k[0] += 1
        return f'<h2 id="s{k[0]}-{lang}"{m.group(1)}>'
    h = re.sub(r'<h2([^>]*)>', f, h)
    j = [0]
    def f3(m):
        j[0] += 1
        return f'<h3 id="h{j[0]}-{lang}"{m.group(1)}>' if 'id=' not in m.group(1) else m.group(0)
    return re.sub(r'<h3([^>]*)>', f3, h)


def idx(a):
    def one(t, lang):
        hs = re.findall(r'^## (.+)$', t, flags=re.M)
        out = []
        for j, x in enumerate(hs, 1):
            m = re.match(r'([\u2160-\u216B])\.\s*(.*)', x)
            lab = f'<b>{ord(m.group(1)) - 0x215F:02d}</b> {esc(m.group(2))}' if m else esc(x)
            out.append(f'<a href="#s{j}-{lang}">{lab}</a>')
        return ' <i>/</i> '.join(out)
    k, e = one(a['ko'], 'ko'), one(a['en'], 'en')
    if not k: return ''
    return f'<p class="idx">{bi(e, k)}</p>'


def page_article(issue, i, B='../../../'):
    global CUR_TAGS, CUR_SLUG, CUR_KIT
    a = issue['arts'][i]
    fm = a['fm']
    CUR_TAGS = fm.get('tags', '')
    CUR_SLUG = a['slug']
    CUR_KIT = asciikit2.for_article(a['slug'], a) or asciikit.for_article(a['slug'], a)
    en, ko = art_title(a, 'en'), art_title(a, 'ko')
    h = head(B, en, ko, g(fm, 'dek', 'en'), g(fm, 'dek', 'ko'), og=(f"issues/{issue['num']}/files/{fm['image']}" if fm.get('image') else f"mag/img/og-{issue['num']}-{a['slug']}.png"))
    ccap = bi(esc(fm.get('image_credit_en', '')), esc(fm.get('image_credit_ko', ''))) if fm.get('image_credit_en') or fm.get('image_credit_ko') else ''
    cover = f'<figure class="art-cover i{issue["num"]}"><img src="@@B@@issues/{issue["num"]}/files/{esc(fm["image"])}" alt="{esc(fm.get("image_alt", ""))}">' + (f'<figcaption>{ccap}</figcaption>' if ccap else '') + '</figure>' if fm.get('image') else ''
    if not cover:
        try:
            import webplates
            _pl, _pc = webplates.plate(a)
            if _pl: cover = f'<figure class="art-plate">{_pl}' + (f'<figcaption>{_pc}</figcaption>' if _pc else '') + '</figure>'
        except Exception as e: print('plate skipped', a['slug'], e)
    _d = str(fm.get('date', ''))
    dt = f'<time datetime="{esc(_d[:10])}">{esc(_d.replace("-", "."))}</time>' if _d else ''
    bl = [dt] if dt else []
    bl.append(bi(esc(issue_name(issue['fm'], 'en')), esc(issue_name(issue['fm'], 'ko'))))
    bl.append(bi(esc(g(fm, 'tag', 'en')), esc(g(fm, 'tag', 'ko'))))
    _au = (fm.get('author') or '@yhk').strip()
    _al = f'<a class="au" href="{B}search/?q={urllib.parse.quote(_au)}">'
    if fm.get('author'): bl.append(bi(_al + 'By ' + esc(_au) + '</a>', _al + esc(_au) + '</a> 글'))
    else: bl.append(bi(_al + '@yhk</a>', _al + '@yhk</a>'))
    def _mins(t, lang):
        plain = re.sub(r'<[^>]+>', ' ', markdown.markdown(t))
        return max(1, round((len(re.findall(r'\S', plain)) / 500) if lang == 'ko' else (len(plain.split()) / 220)))
    me, mk = _mins(a['en'], 'ko' if a['en'] == a['ko'] else 'en'), _mins(a['ko'], 'ko')
    bl.append(bi(f'{me} min read', f'읽는 시간 약 {mk}분'))
    _c = cat_of(fm)
    catchip = f'<p class="catchip"><a href="{B}#c={_c["slug"]}" title="분류별로 보기">{cat_label(_c)}</a></p>' if _c else ''
    byline = catchip + '<p class="byline">' + ' <i>·</i> '.join(f'<span>{x}</span>' for x in bl if x) + '</p>'
    sk, se = fm.get('summary_ko', ''), fm.get('summary_en', '') or fm.get('summary_ko', '')
    if not sk: print('WARNING: no summary in', issue['num'], a['slug'])
    summ = f'<aside class="summary" aria-label="Summary / 요약"><p class="sh">{bi("Summary", "요약")}</p><div class="sb">{bi(''.join(f'<span class="sp">{esc(x)}</span>' for x in sum_paras(se)), ''.join(f'<span class="sp">{esc(x)}</span>' for x in sum_paras(sk)))}</div></aside>' if sk else ''
    # editor's pull quote (excerpt_*) with optional caption/source line (caption_*); empty fields print nothing
    xk, xe = fm.get('excerpt_ko', ''), fm.get('excerpt_en', '') or fm.get('excerpt_ko', '')
    ck, ce = fm.get('caption_ko', ''), fm.get('caption_en', '') or fm.get('caption_ko', '')
    if xk:
        summ += f'<figure class="pull"><blockquote>{bi(esc(xe), esc(xk))}</blockquote>' + (f'<figcaption>{bi(esc(ce), esc(ck))}</figcaption>' if ck else '') + '</figure>'
    KO_HD.update(sk)
    note = '<p class="langnote">This article is available in Korean only.</p>' if a['en'] == a['ko'] else ''
    arts_ = issue['arts']
    pv_ = arts_[i - 1] if i > 0 else None
    nx_ = arts_[i + 1] if i + 1 < len(arts_) else None
    back = f'<div class="in"><a class="back" href="{B}issues/{issue["num"]}/">← {bi("All of issue", "이번 호 전체")} {int(issue["num"]):02d}</a></div>'
    def _pn(x, lab_en, lab_ko, arrow_left):
        if not x: return '<span class="pn-e"></span>'
        t = hd(art_title(x, 'en'), art_title(x, 'ko'))
        return f'<a class="pn-a {"pn-p" if arrow_left else "pn-n"}" href="{B}issues/{issue["num"]}/{x["slug"]}/"><div class="kick">{bi(lab_en, lab_ko)}</div><div class="nt hdf">{("← " + t) if arrow_left else (t + " →")}</div></a>'
    ser_ = ''
    if fm.get('series_ko'):
        sl_ = series_slug(fm)
        if sl_ in SERIES:
            d_ = SERIES[sl_]
            lst = [t for t in d_['items']]
            k_ = next((k for k, t in enumerate(lst) if t[2] is a), -1)
            def _sa(t, lab_en, lab_ko):
                if not t: return '<span class="pn-e"></span>'
                return f'<a class="pn-a" href="{B}issues/{t[1]["num"]}/{t[2]["slug"]}/"><div class="kick">{bi(lab_en, lab_ko)}</div><div class="nt hdf">{hd(art_title(t[2], "en"), art_title(t[2], "ko"))}</div></a>'
            ser_ = f'<section class="serblk in"><div class="kick"><a href="{B}series/{sl_}/">{bi("Series", "연재")} · {hd(d_["en"], d_["ko"])}</a></div>{series_rows(B, sl_, a)}<div class="pn pn-s">{_sa(lst[k_ - 1] if k_ > 0 else None, "Previous part", "이전 회")}{_sa(lst[k_ + 1] if 0 <= k_ + 1 < len(lst) else None, "Next part", "다음 회")}</div></section>'
    nxt = f'{ser_}{related_html(issue, a, B)}<section class="next"><div class="pn in">{_pn(pv_, "Previous", "이전 글", True)}{_pn(nx_, "Next", "다음 글", False)}</div>{back}</section>'
    ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': en, 'name': ko, 'datePublished': fm.get('date', ''), 'inLanguage': 'ko', 'publisher': {'@type': 'Organization', 'name': '.webwobble'}, 'mainEntityOfPage': '@@CANON@@'}
    if fm.get('author'): ld['author'] = {'@type': 'Person', 'name': fm['author']}
    ldj = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('<', '\\u003c') + '</script>'
    cmts = comments_html()
    act_top = engage.bar(B, issue['num'], a, en, ko, 'top', bool(cmts), esc)
    act_end = engage.bar(B, issue['num'], a, en, ko, 'end', bool(cmts), esc)
    body = f'''{nav(B)}{ldj}<main><article data-edit="{issue['num']}/{a['slug']}" data-admin="{B}admin/">
<header class="art-head"><div class="in"><div class="folio"><span>.webwobble</span><span>No.{int(issue['num']):02d}</span><span>{esc(fm.get('date', ''))}</span></div>{series_chip(issue['arts'][i], True, B)}<h1 class="hdf">{hd(en, ko)}</h1>
<p class="dek">{bi(esc(g(fm, 'dek', 'en')), esc(g(fm, 'dek', 'ko')))}</p>{byline}{act_top}{idx(a)}{tags_html(fm.get('tags', ''))}{asc_html(7 + int(issue['num']) + i, a['slug'], asciiart.words(fm.get('tags', '')), True) if a['slug'] in ASCII_ONCE else ''}{xmap_html() if a['slug'] == 'gwangju-names' else ''}{kit_html(a)}</div></header>{cover}
<div class="in art-body"><div class="art-text">{summ}<div class="fsz" role="group" aria-label="{'Text size / 글자 크기'}"><span class="fl">{bi('Text size', '글자 크기')}</span><button type="button" data-fs="1" aria-label="{'Size 1 of 4 / 글자 크기 1단계'}">{bi('A', '가')}</button><button type="button" data-fs="2" aria-label="{'Size 2 of 4 / 글자 크기 2단계'}">{bi('A', '가')}</button><button type="button" data-fs="3" aria-label="{'Size 3 of 4 / 글자 크기 3단계'}">{bi('A', '가')}</button><button type="button" data-fs="4" aria-label="{'Size 4 of 4 / 글자 크기 4단계'}">{bi('A', '가')}</button></div><div class="en">{note}{anchor(notes(md(a['en'], issue['num']), 'en'), 'en')}</div><div class="ko">{anchor(notes(md(a['ko'], issue['num']), 'ko'), 'ko')}</div>{act_end}{cmts}</div></div>
{nxt}</article></main>{foot(B)}<script src="{B}mag/extras.js" defer></script><script src="{B}mag/engage.js" defer></script>'''
    return inked(fix(h + body, B), issue)


ABOUT_INTRO = [
    '.webwobble은 웹을 둘러싼 변화와 그 이면의 의미를 탐구하는 독립 문화 매거진입니다.',
    '알고리즘이 취향을 대신 고르고, 플랫폼의 변화가 창작과 유통의 방식을 바꾸며, 디지털 환경에서 축적된 기록이 사라지기도 하는 시대입니다. 기술과 미디어의 변화는 우리의 일상과 문화적 경험에 영향을 미치고 있으며, 사회와 제도의 변화 역시 우리가 세계를 이해하는 방식에 새로운 질문을 던지고 있습니다.',
    '.webwobble은 이러한 현상을 단순한 뉴스나 유행으로 소비하는 데 그치지 않고, 그 배경과 맥락을 살펴보는 매체입니다. 철학과 문화, 예술과 미디어, 기술과 사회, 지역과 정책 등 다양한 분야를 넘나들며 동시대의 현상을 비판적으로 분석합니다. 논문과 통계, 공공 문서와 1차 자료 등을 바탕으로 사실관계를 검토하고, 서로 다른 분야의 관점을 연결해 하나의 현상을 다층적으로 이해하고자 합니다.',
    '빠르게 생산되고 소비되는 정보의 흐름 속에서 쉽게 지나치는 변화와 충분히 논의되지 않은 문제를 기록하고 질문하는 것, .webwobble이 지향하는 읽기와 쓰기의 출발점입니다.',
]
ABOUT_VISION = ('웹의 변화를 읽고, 시대를 이해하는 독립적인 문화 아카이브',
                '기술과 미디어, 문화와 사회의 변화를 기록하고 해석하는 독립적인 지식 아카이브를 지향합니다. 개별 현상을 시대적 맥락 속에서 바라보고, 빠르게 소비되는 정보 너머에 있는 의미와 쟁점을 탐구함으로써 동시대를 이해하는 새로운 관점과 지식을 축적하고자 합니다.')
ABOUT_MISSION = [
    ('변화의 맥락을 읽습니다.', '기술과 플랫폼, 취향과 창작, 사회와 제도에서 일어나는 변화를 개별 사건에 한정하지 않고 역사적·사회적·문화적 맥락에서 탐구합니다.'),
    ('근거를 바탕으로 비판적으로 분석합니다.', '논문과 통계, 공공 문서와 1차 자료 등을 활용해 현상을 검증하고, 익숙한 통념과 단편적인 해석을 비판적으로 살펴봅니다.'),
    ('분야와 관점을 연결합니다.', '철학과 예술, 문화와 정책, 기술과 사회 등 서로 다른 분야의 지식과 관점을 연결해 새로운 해석의 가능성을 모색합니다.'),
    ('사라지는 것을 기록합니다.', '디지털 환경과 플랫폼의 변화 속에서 소실되거나 잊히는 기록, 장소와 이름, 취향과 문화적 흔적을 수집하고 보존합니다.'),
    ('질문과 생각을 공유합니다.', '복잡한 현상과 전문적인 지식을 명료한 언어로 전달하고, 독자가 스스로 질문하고 판단할 수 있는 지적 기반을 마련합니다.'),
]


def about_html():
    """소개 원고는 고문이 쓴 그대로. 영어 원고가 없으므로 영어 화면에도 같은 한국어 문장을 쓴다(영어 태그라인만 영어)."""
    ko = lambda t: bi(esc(t), esc(t))
    intro = ''.join(f'<p class="ab-p">{ko(t)}</p>' for t in ABOUT_INTRO)
    mis = ''.join(f'<li><span class="ab-n">{i:02d}</span><div><b class="ab-t">{ko(t)}</b><p>{ko(d)}</p></div></li>' for i, (t, d) in enumerate(ABOUT_MISSION, 1))
    return f'''<div class="ab-intro"><p class="ab-lead">{ko(ABOUT_INTRO[0])}</p>{''.join(f'<p class="ab-p">{ko(t)}</p>' for t in ABOUT_INTRO[1:])}</div>
<section class="ab-sec"><h2 class="ab-h"><span class="ab-hn">1.</span> <span class="hdf">비전</span> <span class="ab-he">Vision</span></h2>
<p class="ab-st hdf">{ko(ABOUT_VISION[0])}</p><p class="ab-p">{ko(ABOUT_VISION[1])}</p></section>
<section class="ab-sec"><h2 class="ab-h"><span class="ab-hn">2.</span> <span class="hdf">미션</span> <span class="ab-he">Mission</span></h2>
<ol class="ab-ms">{mis}</ol></section>'''



def page_about(B='../'):
    h = head(B, 'About', '소개', DESC_EN, DESC_KO)
    body = f'''{nav(B)}<main><section class="pagehd ab-hero"><div class="in"><div class="kick">{bi('About', '소개')}</div><h1 class="sr">{bi('About .webwobble', '.webwobble 소개')}</h1><div class="abt-wm wm">{WM}</div>
<div class="ab-tag"><p class="ab-te hdf">Things that wobble on the web.</p><p class="ab-tk">웹에서 흔들리는 것들.</p></div></div></section>
<section class="sec"><div class="in prose">
{about_html()}
<p><a class="btn" href="{B}issues/">{bi('All issues', '호 목록')} →</a></p>
<section class="wb" id="wobble"><h2 class="hdf">{hd('Make your own', '흔들어 보기')}</h2>
<p>{bi('Type a short line and it is set the .webwobble way: wavy letters, the spot colour and a pixel face. Save it as an image or share it.', '짧은 문구를 넣으면 .webwobble 방식으로 흔들린다. 물결 글자, 별색, 픽셀 글꼴이 적용되고 이미지로 저장하거나 공유할 수 있다.')}</p>
<div id="wobble-maker" class="wbm"><canvas aria-label="preview"></canvas><div class="wbc"><label class="sr" for="wbt">text</label><input id="wbt" type="text" maxlength="24" value=".webwobble" autocomplete="off">
<div class="wbp"><button type="button" data-pal="paper" aria-pressed="true">{bi('Paper', '종이')}</button><button type="button" data-pal="ink" aria-pressed="false">{bi('Ink', '먹')}</button><button type="button" data-pal="orange" aria-pressed="false">{bi('Orange', '주황')}</button></div>
<div class="wbp"><button type="button" data-save>{bi('Save image', '이미지 저장')}</button><button type="button" data-share hidden>{bi('Share', '공유')}</button></div>
<a class="wbl" href="{B}opening/tool.html">{bi('Image effects tool', '이미지 효과 도구')} →</a></div></div>
<script src="{B}mag/wobble.js" defer></script></section>
<p class="abt-colo" id="fonts">© 2026 .webwobble / @yhk. All rights reserved.<br>{bi('Typefaces: Unbounded, Inter Tight, Noto Sans KR, Galmuri, Source Serif 4, Noto Serif KR (SIL OFL 1.1), Chosunilbo Myeongjo (© The Chosun Ilbo).', '글꼴: Unbounded, Inter Tight, Noto Sans KR, 갈무리, Source Serif 4, Noto Serif KR(SIL OFL 1.1), 조선일보명조(© 조선일보).')} <a href="{B}mag/fonts/OFL-Unbounded.txt">OFL</a> · <a href="{B}mag/fonts/ChosunilboMyeongjo-LICENSE.txt">{bi('Terms', '이용 조건')}</a></p>
</div></section></main>{foot(B)}'''
    return fix(h + body, B)


NOT_FOUND = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>.webwobble</title>
<script>
(function(){var base='/pityplanet/',p=location.pathname;if(p.indexOf(base)!==0)return;var rest=p.slice(base.length);var top=rest.split('/')[0];
var old=__OLD__;
if(old.indexOf(top)>-1&&top!==''){location.replace(base+'planet/'+rest+location.search+location.hash);return}
document.addEventListener('DOMContentLoaded',function(){document.body.hidden=false})})();
</script><style>body{font:18px/1.6 monospace;background:#F7F6F3;color:#101010;margin:0;padding:60px 24px;text-align:center}a{color:#101010}</style></head>
<body hidden><p>This page does not exist. 이 페이지는 없다.</p><p><a href="/">.webwobble</a></p></body></html>'''


def write(path, s):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f: f.write(s)


def fonts(body_text=''):
    from fontTools import subset
    from fontTools.ttLib import TTFont
    d = os.path.join(ROOT, 'mag/fonts')
    os.makedirs(d, exist_ok=True)
    src = os.path.join(HERE, 'fonts-src')

    def sub(infile, out, text=None, unicodes=None):
        opt = subset.Options(); opt.flavor = 'woff2'; opt.layout_features = ['*']; opt.drop_tables += ['vhea', 'vmtx', 'VORG']
        f = TTFont(infile)
        s = subset.Subsetter(opt)
        if text is not None: s.populate(text=text)
        else: s.populate(unicodes=unicodes)
        s.subset(f); f.flavor = 'woff2'; f.save(out)
    latin = list(range(0x20, 0x250)) + [0x2014, 0x2019, 0x201c, 0x201d, 0x2192, 0x2190, 0x273A]
    sub(os.path.join(src, 'Unb.ttf'), os.path.join(d, 'Unbounded.woff2'), unicodes=latin)
    sub(os.path.join(src, 'IT.ttf'), os.path.join(d, 'InterTight.woff2'), unicodes=latin)
    sub(os.path.join(src, 'NKR.ttf'), os.path.join(d, 'NotoSansKR.woff2'), text=''.join(sorted(set(body_text) | KO_HD)) + ' 0123456789.,:;-/()+?!\'"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
    from fontTools.varLib import instancer as _ins
    for _src, _out in (('SS.ttf', 'SourceSerif4.woff2'), ('SSI.ttf', 'SourceSerif4Italic.woff2')):
        _f = _ins.instantiateVariableFont(TTFont(os.path.join(src, _src)), {'opsz': 14, 'wght': (300, 700)})
        _t = os.path.join(d, '_ss.ttf'); _f.save(_t)
        sub(_t, os.path.join(d, _out), unicodes=latin)
        os.remove(_t)
    from fontTools.varLib import instancer
    for w, nm in ((400, 'NotoSerifKR.woff2'), (700, 'NotoSerifKRBold.woff2')):
        f = instancer.instantiateVariableFont(TTFont(os.path.join(src, 'NSK.ttf')), {'wght': w})
        tmp = os.path.join(d, f'_nsk{w}.ttf'); f.save(tmp)
        sub(tmp, os.path.join(d, nm), text=''.join(sorted(set(body_text) | KO_HD)) + ' 0123456789.,:;-/()+?!\'"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
        os.remove(tmp)
    sub(os.path.join(src, 'CNM.ttf'), os.path.join(d, 'ChosunilboMyeongjo.woff2'), text=''.join(sorted(set(body_text) | KO_HD)) + ' 0123456789.,:;-/()+?!\'"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
    shutil.copy(os.path.join(src, 'CNM-LICENSE.txt'), os.path.join(d, 'ChosunilboMyeongjo-LICENSE.txt'))
    gtxt = ''.join(sorted(set(body_text) | KO_HD)) + ''.join(chr(c) for c in range(0x20, 0x7F)) + '·→←↗'
    sub(os.path.join(src, 'Galmuri11.ttf'), os.path.join(d, 'Galmuri11.woff2'), text=gtxt)
    sub(os.path.join(src, 'Galmuri11-Bold.ttf'), os.path.join(d, 'Galmuri11Bold.woff2'), text=gtxt)
    sub(os.path.join(src, 'GalmuriMono11.ttf'), os.path.join(d, 'GalmuriMono11.woff2'), text=''.join(chr(c) for c in range(0x20, 0x7F)) + ''.join(sorted(asciikit.USED)) + ''.join(sorted(c for c in set(body_text) | KO_HD if '\uac00' <= c <= '\ud7a3' or c in '·→←↗')))
    shutil.copy(os.path.join(src, 'Galmuri-OFL.txt'), os.path.join(d, 'OFL-Galmuri.txt'))
    for a, b in (('Unb-OFL.txt', 'OFL-Unbounded.txt'), ('IT-OFL.txt', 'OFL-InterTight.txt'), ('NKR-OFL.txt', 'OFL-NotoSansKR.txt'), ('SS-OFL.txt', 'OFL-SourceSerif4.txt'), ('NSK-OFL.txt', 'OFL-NotoSerifKR.txt')):
        shutil.copy(os.path.join(src, a), os.path.join(d, b))


def main():
    global TICK, COLO, FLOW_FILL
    issues = load()
    ISSUES_ALL[:] = issues
    if issues: FLOW_FILL = ' / '.join(g(a['fm'], 'cover', 'en') for a in issues[0]['arts'] if g(a['fm'], 'cover', 'en'))
    TICK = ticker_html(issues)
    if issues: COLO = f".webwobble / No.{int(issues[0]['num']):02d} / {issues[0]['fm'].get('date', '')}"
    for old in ('issues', 'about', 'projects', 'series', 'search', 'saved', 'concepts'):
        shutil.rmtree(os.path.join(ROOT, old), ignore_errors=True)
    SERIES.clear(); SERIES.update(build_series(issues))
    pages = {'index.html': page_home(issues), 'issues/index.html': page_archive(issues), 'issues/category/index.html': page_category(issues), 'issues/all/index.html': page_all(issues),
             'about/index.html': page_about()}
    pages['series/index.html'] = page_series_index()
    pages['search/index.html'] = page_search()
    pages['saved/index.html'] = page_saved()
    ISSUES_ALL[:] = issues
    build_search(issues); write('mag/search.js', SEARCHJS); write('mag/sort.js', SORTJS); write('mag/extras.js', EXTRASJS); write('mag/engage.js', engage.JS); build_feeds(issues)
    for sl in SERIES: pages[f'series/{sl}/index.html'] = page_series(sl)
    for iss in issues:
        pages[f"issues/{iss['num']}/index.html"] = page_issue(iss)
        for i, a in enumerate(iss['arts']):
            pages[f"issues/{iss['num']}/{a['slug']}/index.html"] = page_article(iss, i)
        for root, _, fs in os.walk(iss['dir']):
            for f in fs:
                if f.endswith('.md'): continue
                rel = os.path.relpath(os.path.join(root, f), iss['dir'])
                dst = os.path.join(ROOT, 'issues', iss['num'], 'files', rel)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copy(os.path.join(root, f), dst)
    # articles moved between issues keep their photos in the old issue folder: share img/ across issues (never overwrite)
    for iss in issues:
        for oth in issues:
            sd = os.path.join(oth['dir'], 'img')
            if oth is iss or not os.path.isdir(sd): continue
            for f in os.listdir(sd):
                dst = os.path.join(ROOT, 'issues', iss['num'], 'files', 'img', f)
                if not os.path.exists(dst):
                    os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy(os.path.join(sd, f), dst)
    # old article URLs after articles move between issues (content/redirects.json: {"01/slug": "02/slug"})
    try: RED = json.load(open(os.path.join(ROOT, 'content', 'redirects.json'), encoding='utf-8'))
    except Exception: RED = {}
    live = set(pages)
    for old, new in RED.items():
        if f'issues/{new}/index.html' in live and f'issues/{old}/index.html' not in live:
            u = f'{SITE}issues/{new}/'
            pages[f'issues/{old}/index.html'] = (f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>.webwobble</title>'
                f'<link rel="canonical" href="{u}"><meta http-equiv="refresh" content="0;url={u}"><meta name="robots" content="noindex">'
                f'<script>location.replace({json.dumps(u)}+location.hash)</script></head><body><p><a href="{u}">{u}</a></p></body></html>')
    # semantic layer: concept pages, linked data files, JSON-LD (tools/magazine/semweb*.py)
    sem_files = {}
    try:
        import semweb_pages
        sem_files = semweb_pages.extend(pages, issues, sys.modules[__name__])
    except Exception as e:
        import traceback; traceback.print_exc(); print('semantic layer skipped:', e)
    for p, s in pages.items(): write(p, s.replace('@@CANON@@', SITE + (p[:-10] if p.endswith('index.html') else p)))
    for p, s in sem_files.items(): write(p, s)
    if sem_files:
        sm = os.path.join(ROOT, 'sitemap.xml')
        try:
            x = open(sm, encoding='utf-8').read()
            extra = ''.join(f'<url><loc>{SITE}{p[:-10]}</loc></url>' for p in pages if p.startswith('concepts/') and p.endswith('index.html'))
            open(sm, 'w', encoding='utf-8').write(x.replace('</urlset>', extra + '</urlset>'))
        except Exception as e: print('sitemap not extended', e)
    os.makedirs(os.path.join(ROOT, 'mag', 'img'), exist_ok=True)
    for f in ('favicon.svg', 'favicon_32.png', 'favicon_192.png'): shutil.copy(os.path.join(HERE, 'logo', f), os.path.join(ROOT, 'mag', 'img', f))
    import webplates
    write('mag/mag.css', open(os.path.join(HERE, 'style.css'), encoding='utf-8').read() + webplates.CSS + engage.CSS)
    write('mag/shaft.css', open(os.path.join(HERE, 'shaft.css'), encoding='utf-8').read())
    write('mag/cards.css', open(os.path.join(HERE, 'cards.css'), encoding='utf-8').read())
    write('mag/chrome.css', open(os.path.join(HERE, 'chrome.css'), encoding='utf-8').read())
    write('mag/shaft.js', open(os.path.join(HERE, 'shaft.js'), encoding='utf-8').read())
    write('mag/tocrail.js', open(os.path.join(HERE, 'tocrail.js'), encoding='utf-8').read())
    write('mag/responsive.css', open(os.path.join(HERE, 'responsive.css'), encoding='utf-8').read())
    write('mag/wobble.js', open(os.path.join(HERE, 'wobble.js'), encoding='utf-8').read())
    write('mag/mag.js', open(os.path.join(HERE, 'script.js'), encoding='utf-8').read())
    old = sorted(n for n in os.listdir(PL) if os.path.isdir(os.path.join(PL, n)))
    write('404.html', NOT_FOUND.replace('__OLD__', json.dumps(old + ['explore.html'])))
    write('.nojekyll', '')
    os.makedirs(os.path.join(ROOT, 'mag', 'img'), exist_ok=True)
    pixelsort(os.path.join(ROOT, 'mag', 'img', 'ps.png'))
    og_image(os.path.join(ROOT, 'mag', 'img', 'og.png'), 'Things that wobble on the web', '웹에서 흔들리는 것들 / .webwobble')
    for iss in issues: cover_files(iss)
    for iss in issues:
        for a in iss['arts']:
            og_image(os.path.join(ROOT, 'mag', 'img', f"og-{iss['num']}-{a['slug']}.png"), art_title(a, 'en'), f"No.{int(iss['num']):02d}  {a['fm'].get('date', '')}")
    import webgen; webgen.strip(os.path.join(ROOT, 'mag', 'img', 'wg-strip.png'))
    write('mag/figure.css', open(os.path.join(HERE, 'figure.css'), encoding='utf-8').read())
    write('mag/grid.css', open(os.path.join(HERE, 'grid.css'), encoding='utf-8').read())
    write('mag/responsive.css', open(os.path.join(HERE, 'responsive.css'), encoding='utf-8').read())
    write('mag/random.js', 'var A=' + json.dumps([f"issues/{i['num']}/{a['slug']}/" for i in issues for a in i['arts']]) + ';document.addEventListener("DOMContentLoaded",function(){var r=document.getElementById("rnd");if(!r)return;var b=r.getAttribute("href").replace(/issues\\/all\\/$/,"");r.addEventListener("click",function(e){e.preventDefault();var c=location.pathname,p,t=0;do{p=A[Math.floor(Math.random()*A.length)];t++}while(t<5&&c.indexOf(p)>=0);location.href=b+p})});')
    write('mag/home.js', HOMEJS)
    write('mag/ticker.css', open(os.path.join(HERE, 'ticker.css'), encoding='utf-8').read())
    write('mag/logo.css', open(os.path.join(HERE, 'logo.css'), encoding='utf-8').read())
    write('mag/webgen.css', open(os.path.join(HERE, 'webgen.css'), encoding='utf-8').read())
    txt = ''.join(re.sub(r'<[^>]+>', ' ', v) for v in pages.values())
    for v in pages.values():
        for m in re.finditer(r'<p class="(?:first|lede|dek|mdeck)">(.*?)</p>', v, re.S):
            KO_HD.update(html.unescape(re.sub(r'<[^>]+>', '', m.group(1))))
    fonts(html.unescape(txt))
    print('issues', len(issues), 'articles', sum(len(i['arts']) for i in issues), 'pages', len(pages))


if __name__ == '__main__':
    main()
