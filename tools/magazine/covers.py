""".webwobble issue covers, image proofs (art direction, 12/12).

    python3 tools/magazine/covers.py [OUTDIR]

One HTML page per issue at the print size (216 x 281 mm with 3 mm bleed, trim 210 x 275), rendered to PNG with
Playwright. Two inks only: black and the issue's spot colour (issue.md ink:). The same grammar on every issue,
taken from the web chapter cards: logo A, pixel title, a tilted pixel issue number, a multilingual slash block,
cover lines from the articles' own cover_ko, and one ASCII drawing that belongs to that issue.
  01  specimens: a tile of every article's own ASCII drawing (the contents, laid out as a type case)
  02  moving boxes: one box per article, labelled with its number and section, stacked as if for a move
  03  Gwangju in x with its years, 1995-2026, and the Mudeungsan skyline (the feature's own drawing)
Static images, nothing invented: every word on the cover comes from issue.md or an article's front matter.
"""
import html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build as B  # noqa: E402
import asciikit, asciikit2, xmap, ridge, coverart  # noqa: E402

FS = 'file://' + os.path.join(HERE, 'fonts-src')
PAPER, BLACK = '#F7F6F3', '#0B0B0B'


def esc(s): return html.escape(s or '', quote=True)


def logo(ink, word=BLACK):
    t = open(os.path.join(B.ROOT, 'brand', 'logo', 'webwobble_wordmark_color.svg'), encoding='utf-8').read()
    t = re.sub('#FF3D00', ink, t, flags=re.I).replace('#101010', word)
    return re.sub(r'<svg ', '<svg class="lg" ', re.sub(r'\swidth="\d+" height="\d+"', '', t, count=1), count=1)


def kit(a):
    r = None
    for m in (asciikit2, asciikit):
        try:
            r = m.for_article(a['slug'], a)
        except KeyError:
            r = None
        if r:
            break
    return r[0] if r else ''


def lines_of(pre):
    m = re.match(r'<pre[^>]*>(.*)</pre>', pre, re.S)
    ls = m.group(1).split('\n') if m else []
    while ls and not re.sub('<[^>]+>', '', ls[-1]).strip(): ls.pop()
    while ls and not re.sub('<[^>]+>', '', ls[0]).strip(): ls.pop(0)
    return ls


def art_01(iss):
    tiles = []
    for a in iss['arts']:
        p = kit(a)
        if not p: continue
        ls = lines_of(p)[:9]
        body = B._balance('\n'.join(ls))
        no = re.match(r'(\d+)', os.path.basename(a.get('file', '') or a['slug'])) if a.get('file') else None
        tiles.append(f'<div class="tile"><pre>{body}</pre><span>{esc(a["fm"].get("category_ko", ""))}</span></div>')
    return f'<div class="spec">{"".join(tiles[:12])}</div>'


def art_02(iss):
    boxes = []
    for a in iss['arts']:
        num = a.get('num') or ''
        lab = '.' + (a['fm'].get('category', '') or 'misc')[:8]  # section slug: ASCII only, so the boxes stay square
        boxes.append((num, lab))
    rows, out = [boxes[i:i + 3] for i in range(0, len(boxes), 3)], []
    for r in rows[::-1]:
        top = '  '.join('+------------+' for _ in r)
        tape = '  '.join('|============|' for _ in r)
        mid = '  '.join('| <i class="hi">' + f'{n:>2}' + '</i> ' + f'{l[:8]:<8}' + '|' for n, l in r)  # 12 cells inside, like the lid
        bot = '  '.join('+------------+' for _ in r)
        out += [top, tape, mid, bot]
    return '<pre class="box">' + '\n'.join(out) + '</pre>'


def art_03(iss):
    pre, _ = xmap.html_pre(100, aspect=.917 / .5)
    return f'<div class="xm">{pre}</div><div class="rd">{ridge.html_pre(106, 16)}</div>'


ARTS = {'01': art_01, '02': art_02, '03': art_03}
# 12/13 adviser confirmed: 01 = funnel of the issue's terms, 02 = old homepage of closed-service records, 03 map+ridge at 1.6x
ARTS['01'] = coverart.c01_funnel_words
ARTS['02'] = lambda iss: coverart.c02_window_words()
# cover-only drawings (adviser 12/13). WW_COVER_ART="01:a,02:b" picks coverart.py variants; WW_ART03=1.6 scales 03's map+ridge.
for _k, _v in (x.split(':') for x in os.environ.get('WW_COVER_ART', '').split(',') if ':' in x):
    if _v == 'c2':
        ARTS[_k] = coverart.c01_funnel_words
    else:
        ARTS[_k] = (lambda f: (lambda iss: f()))(dict(coverart.VARIANTS[_k])[_v])
A3 = float(os.environ.get('WW_ART03', '1.6'))
MODE = {'01': 'paper', '02': 'flood', '03': 'paper'}
H1 = {'03': 12.6}  # headline size in mm; long names get a smaller size


# Titles that wrap leave a hanging indent (second line starts under the title, not the number). A last line of one short
# word is closed by tightening the letter spacing a little, or opened by loosening it when tightening does not help.
FIT = '''<script>
document.fonts.ready.then(function(){
 function info(li){var tn=[],w=document.createTreeWalker(li,NodeFilter.SHOW_TEXT),n;while(n=w.nextNode())tn.push(n);
  var tops=[],r=document.createRange();
  tn.forEach(function(t){for(var i=0;i<t.length;i++){if(/\\s/.test(t.data[i]))continue;r.setStart(t,i);r.setEnd(t,i+1);var q=r.getClientRects()[0];if(q)tops.push(Math.round(q.top))}});
  var m=Math.max.apply(null,tops),first=Math.min.apply(null,tops),lines=new Set(tops).size;
  return {lines:lines,last:tops.filter(function(x){return x===m}).length}}
 document.querySelectorAll('ul li').forEach(function(li){
  var a=info(li);if(a.lines<2||a.last>3)return;
  for(var k=1;k<=8;k++){li.style.letterSpacing=(-0.012*k)+'em';var b=info(li);if(b.lines<a.lines||b.last>3&&b.lines===a.lines){if(b.lines<a.lines||true)return}}
  li.style.letterSpacing='';
  for(var k=1;k<=6;k++){li.style.letterSpacing=(0.012*k)+'em';var c=info(li);if(c.last>3&&c.lines===a.lines)return;if(c.lines>a.lines)break}
  li.style.letterSpacing='';
 });
 document.body.setAttribute('data-fit','1');
});
</script>'''


def cover(iss):
    fm, num = iss['fm'], iss['num']
    ink = (fm.get('ink') or '#FF3D00').strip()
    name = fm.get('name_ko', '')
    t, _, sub = name.partition(';')
    lines = []
    for a in iss['arts']:
        c = B.art_title(a, 'ko').strip()  # cover lines are the real article titles
        if c and not B.is_draft(a['fm']): lines.append((a.get('num', ''), c, a['fm'].get('category_ko', '')))
    pick = lines  # every published article, full current title
    tags = []
    for a in iss['arts']:
        for x in (a['fm'].get('tags', '') or '').split('/'):
            x = x.strip()
            if x and x not in tags: tags.append(x)
    tg = ' <i>/</i> '.join(esc(x) for x in tags[:60])
    flood = MODE[num] == 'flood'
    bg, fg, acc = (ink, BLACK, PAPER) if flood else (PAPER, BLACK, ink)
    n = len(pick)
    ncol, fs = (2, 3.0) if n <= 8 else (3, 2.5) if n <= 14 else (3, 2.2)
    cl = ''.join(f'<li><b>{i:02d}</b>{esc(c)}</li>' for i, (_n, c, _) in enumerate(pick, 1))  # running numbers in list order, not the internal article codes
    return f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:Px;src:url({FS}/Galmuri11.ttf)}}@font-face{{font-family:Px;font-weight:700;src:url({FS}/Galmuri11-Bold.ttf)}}
@font-face{{font-family:PxM;src:url({FS}/GalmuriMono11.ttf)}}
@page{{size:216mm 281mm;margin:0}}
html,body{{margin:0}}
.cv{{position:relative;width:216mm;height:281mm;overflow:hidden;background:{bg};color:{fg};font-family:Px,sans-serif;-webkit-font-smoothing:none}}
.trim{{position:absolute;inset:3mm;}}
.lgw{{position:absolute;left:11mm;right:11mm;top:12mm}} .lg{{width:100%;height:auto;display:block}}
.mh{{position:absolute;left:11mm;right:11mm;top:43mm;display:flex;justify-content:space-between;font:700 3.1mm/1 Px;letter-spacing:.12em;border-top:.5mm solid {fg};padding-top:2.2mm}}
.tg{{position:absolute;left:11mm;width:112mm;top:52mm;font:400 2.15mm/3.2mm Px;text-align:justify;overflow:hidden;max-height:22.4mm}} .tg i{{font-style:normal;color:{acc}}}
.no{{position:absolute;right:5mm;top:60mm;font:700 72mm/.8 Px;letter-spacing:-.04em;color:{acc};transform:rotate(-7deg);transform-origin:80% 90%}}
.bt{{position:absolute;left:11mm;right:11mm;bottom:13mm}}
.ti{{margin:0 0 6mm}}
.ti h1{{margin:0;font:700 {H1.get(num, 21)}mm/1.02 Px;letter-spacing:-.03em;word-break:keep-all}}
.ti h2{{margin:3mm 0 0;font:700 6.2mm/1.2 Px;color:{acc}}}
.art{{position:absolute;left:11mm;right:88mm;top:80mm;}}
ul{{margin:0;padding:3mm 0 0;list-style:none;border-top:.5mm solid {fg};columns:{ncol};column-gap:6mm;font:400 {fs}mm/1.4 Px}}
ul li{{break-inside:avoid;margin-bottom:{fs * .45:.2f}mm;padding-left:1.75em;text-indent:-1.75em;word-break:keep-all;text-wrap:pretty}} ul b{{color:{acc};display:inline-block;width:1.3em;margin-right:.45em;text-indent:0}}
.ft{{position:absolute;left:11mm;right:11mm;bottom:7mm;display:flex;justify-content:space-between;font:700 2.4mm/1 Px;letter-spacing:.12em}}
pre{{margin:0;font-family:PxM,monospace;white-space:pre;letter-spacing:0}} pre i{{font-style:normal}} pre .hi,pre .cur{{color:{acc}}}
.spec{{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm 4mm}}
.tile{{border-top:.35mm solid {fg};padding-top:1.4mm;overflow:hidden;height:22mm}} .tile pre{{font-size:1.15mm;line-height:1.18}} .tile span{{display:block;font:700 1.9mm/1 Px;margin-top:1mm;color:{acc}}}
.box{{font-size:3.3mm;line-height:1.16;color:{fg}}} .box .hi{{color:{PAPER}}}
.ca{{font-size:{1.6 if flood else 1.9}mm;line-height:1.1;color:{PAPER if flood else fg}}} .ca .hi{{color:{BLACK if flood else acc}}}
.xm pre{{font-size:{1.18 * A3:.3f}mm;line-height:1.1}} .xm .xo{{color:{fg}}} .xm .xb{{color:#8c8c8c}} .xm .xy{{color:{fg}}} .xm .xz{{color:{acc}}}
.rd{{margin-top:{-6 * A3:.2f}mm}} .rd pre{{font-size:{1.12 * A3:.3f}mm;line-height:1.05}}
</style><div class="cv">
<div class="lgw">{logo(PAPER if flood else ink, BLACK)}</div>
<div class="mh"><span>ISSUE {num} · {esc(fm.get('date', ''))}</span><span>{esc(' '.join(dict.fromkeys('.' + a['fm'].get('category', '') for a in iss['arts'] if a['fm'].get('category'))))}</span></div>
<div class="tg" lang="und">{tg}</div>
<div class="no">{num}</div>
<div class="art"{' style="right:11mm"' if num == '03' and A3 != 1 else ''}>{ARTS[num](iss)}</div>
<div class="bt"><div class="ti"><h1>{esc(t.strip())}</h1><h2>{esc(sub.strip())}</h2></div>
<ul>{cl}</ul></div>{FIT}
<div class="ft"><span>{num}호 {esc(fm.get('date_full_ko', ''))}</span><span>웹에서 흔들리는 것들</span></div>
</div>'''


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/covers'
    os.makedirs(out, exist_ok=True)
    issues = B.load()
    for iss in issues:
        iss['arts'] = [a for a in iss['arts'] if not B.is_draft(a['fm'])]
        for a in iss['arts']:
            a['num'] = a.get('order', '')
        open(os.path.join(out, f'cover-{iss["num"]}.html'), 'w', encoding='utf-8').write(cover(iss))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(**({'executable_path': os.environ['WW_CHROME']} if os.environ.get('WW_CHROME') else {}))
        pg = b.new_page(viewport={'width': 817, 'height': 1062}, device_scale_factor=2)
        for iss in issues:
            pg.goto('file://' + os.path.join(out, f'cover-{iss["num"]}.html')); pg.wait_for_timeout(900)
            pg.screenshot(path=os.path.join(out, f'cover-{iss["num"]}.png'), clip={'x': 0, 'y': 0, 'width': 816.4, 'height': 1062})
        b.close()
    print('wrote', out)


if __name__ == '__main__':
    main()
