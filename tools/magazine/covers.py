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
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build as B  # noqa: E402
import asciikit, asciikit2, xmap, ridge  # noqa: E402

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


def ink_n(p):
    s = re.sub('<[^>]+>', '', '\n'.join(lines_of(p)[:22]))
    return sum(1 for c in s if c not in ' \n')


def art_01(iss):
    # one article's drawing, cropped by the window; the full set stays on the web
    best = ''
    for a in iss['arts']:
        p = kit(a)
        if p and ink_n(p) > (ink_n(best) if best else 0):
            best = p
    return f'<div class="one"><pre>{B._balance(chr(10).join(lines_of(best)))}</pre></div>' if best else ''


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


def pixelsort_bg(path, ink, seed):
    """The site's original cover ground (build.pixelsort), redrawn in two inks: black, the issue colour and its tints."""
    import numpy as np
    from PIL import Image
    rng = np.random.default_rng(seed)
    w, h = 240, 320
    y, x = np.mgrid[0:h, 0:w].astype(float)
    v = (np.sin(x / 23 + np.sin(y / 31) * 2.2) + np.sin((x + y) / 37) + np.sin(y / 19 + x / 83) * .8) / 3.6 + .5
    v = np.clip(v + rng.normal(0, .06, v.shape), 0, 1)
    c = np.array([int(ink[i:i + 2], 16) for i in (1, 3, 5)], float)
    paper = np.array([247, 243, 234], float)
    pal = np.array([[11, 11, 11], c * .45 + 11 * .55, c, c * .45 + paper * .55, paper], float)
    idx = v * (len(pal) - 1); i0 = np.clip(idx.astype(int), 0, len(pal) - 2); f = (idx - i0)[..., None]
    img = pal[i0] * (1 - f) + pal[i0 + 1] * f
    lum = img.sum(2)
    lo, hi = np.percentile(lum, 30), np.percentile(lum, 85)
    for col_i in range(w):
        col = img[:, col_i].copy(); l = lum[:, col_i]
        m = (l > lo) & (l < hi)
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
        img[:, col_i] = col
    for _ in range(14):
        a = int(rng.integers(0, h - 20)); b = a + int(rng.integers(4, 22)); sh = int(rng.integers(-60, 60))
        img[a:b] = np.roll(img[a:b], sh, axis=1)
    Image.fromarray(img.astype('uint8')).resize((w * 4, h * 4), Image.NEAREST).save(path, optimize=True)


PHOTO = {  # adviser 12/13: issue 01 keeps the pixel-sort ground, 02 and 03 use @yhk's own Lightroom photos (photo/issue01/rights.csv)
    '02': ('photo/issue01/original/35-stage.jpg', .5, .4, .62),
    '03': ('photo/issue01/original/22-shutter-text.jpg', .5, 1.0, .5, 1.45)  # zoomed so no building name shows,
}


def photo_bg(path, src, fx, fy, k, zoom=1.0, ink='#FF3D00'):
    """Photo ground with a Lightroom-style grade: lifted blacks, soft S-curve, split tone toward the issue ink."""
    import numpy as np
    from PIL import Image
    im = Image.open(os.path.join(ROOT, src)).convert('RGB')
    W, H = im.size; ar = 216 / 281
    if W / H > ar:
        cw, ch = int(H * ar), H
    else:
        cw, ch = W, int(W / ar)
    cw, ch = int(cw / zoom), int(ch / zoom)
    x0 = int(min(max(fx * W - cw / 2, 0), W - cw)); y0 = int(min(max(fy * H - ch / 2, 0), H - ch))
    im = im.crop((x0, y0, x0 + cw, y0 + ch)).resize((2552, int(2552 / ar)), Image.LANCZOS)
    a = np.asarray(im, float) / 255
    lum = a @ np.array([.2126, .7152, .0722])
    s = lum[..., None]
    curve = lambda v: np.clip(.06 + .9 * (v + .35 * v * (1 - v) * (2 * v - 1) * -1), 0, 1)
    gray = curve(lum)[..., None]
    c = np.array([int(ink[i:i + 2], 16) for i in (1, 3, 5)], float) / 255
    dark = np.array([11, 11, 11]) / 255; paper = np.array([247, 243, 234]) / 255
    sh = np.clip(1 - gray * 2, 0, 1); hl = np.clip(gray * 2 - 1, 0, 1); md = 1 - sh - hl
    toned = sh * (dark * .55 + c * .45 * gray * 2) + md * (c * (1 - abs(gray - .5) * 2) + gray) / 1.4 + hl * (c * .15 + paper * .85) * gray
    toned = toned / np.maximum(toned.max(), 1e-6) * np.clip(gray.max() / toned.max() if toned.max() else 1, .9, 1.1)
    desat = a * .35 + s * .65
    out = np.clip(toned * k + desat * (1 - k), 0, 1)
    out = np.clip((out - .5) * 1.12 + .5, 0, 1) ** 1.08  # a touch more contrast, deeper shadows
    Image.fromarray((out * 255).astype('uint8')).save(path, quality=92)


ARTS = {'01': art_01, '02': art_02, '03': art_03}
MODE = {'01': 'sort', '02': 'sort', '03': 'sort'}  # adviser 12/13: back to the original pixel-sort ground


def cover(iss):
    fm, num = iss['fm'], iss['num']
    ink = (fm.get('ink') or '#FF3D00').strip()
    name = fm.get('name_ko', '')
    t, _, sub = name.partition(';')
    lines = []
    for a in iss['arts']:
        c = a['fm'].get('cover_ko', '').strip()
        if c and not B.is_draft(a['fm']): lines.append((a.get('num', ''), c, a['fm'].get('category_ko', '')))
    pick = lines[:6]
    tags = []
    for a in iss['arts']:
        for x in (a['fm'].get('tags', '') or '').split('/'):
            x = x.strip()
            if x and x not in tags: tags.append(x)
    tg = ' <i>/</i> '.join(esc(x) for x in tags[:60])
    flood = False
    bg, fg, acc = PAPER, BLACK, ink
    cl = ''.join(f'<li><b>{esc(str(n))}</b> {esc(c)}</li>' for n, c, _ in pick)
    return f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:Px;src:url({FS}/Galmuri11.ttf)}}@font-face{{font-family:Px;font-weight:700;src:url({FS}/Galmuri11-Bold.ttf)}}
@font-face{{font-family:PxM;src:url({FS}/GalmuriMono11.ttf)}}
@page{{size:216mm 281mm;margin:0}}
html,body{{margin:0}}
.cv{{position:relative;width:216mm;height:281mm;overflow:hidden;background:{BLACK} url(bg-{num}.png) center/cover no-repeat;{'image-rendering:pixelated;' if num not in PHOTO else ''}color:{fg};font-family:Px,sans-serif;-webkit-font-smoothing:none}}
.trim{{position:absolute;inset:3mm;}}
.lgw{{position:absolute;left:8mm;right:8mm;top:9mm;background:{BLACK};padding:4mm 4mm 3mm}} .lg{{width:100%;height:auto;display:block}}
.mh{{position:absolute;left:8mm;right:8mm;top:42mm;display:flex;justify-content:space-between;font:700 3.1mm/1 Px;letter-spacing:.12em;background:{BLACK};color:{PAPER};padding:2.4mm 4mm}}
.tg{{position:absolute;left:8mm;width:104mm;top:52mm;font:400 2.15mm/3.2mm Px;text-align:justify;overflow:hidden;max-height:19.2mm;background:{PAPER};padding:2mm 4mm}} .tg i{{font-style:normal;color:{acc}}}
.no{{position:absolute;right:5mm;top:62mm;font:700 72mm/.8 Px;letter-spacing:-.04em;color:{BLACK};transform:rotate(-7deg);transform-origin:80% 90%}}
.ti{{position:absolute;left:8mm;bottom:52mm;background:{PAPER};padding:4mm 5mm 4mm;max-width:172mm}}
.ti h1{{margin:0;font:700 21mm/1.02 Px;letter-spacing:-.03em;word-break:keep-all}}
.ti h2{{margin:3mm 0 0;font:700 6.2mm/1.2 Px;color:{acc}}}
.art{{position:absolute;left:8mm;width:96mm;top:80mm;height:58mm;overflow:hidden;background:{PAPER};padding:4mm 4mm;box-sizing:border-box}}
ul{{position:absolute;left:8mm;right:8mm;bottom:13mm;margin:0;padding:3mm 4mm 2mm;list-style:none;background:{PAPER};columns:2;column-gap:8mm;font:400 3mm/1.45 Px}}
ul li{{break-inside:avoid;margin-bottom:1.2mm}} ul b{{color:{acc};margin-right:1.4mm}}
.ft{{position:absolute;left:8mm;right:8mm;bottom:6mm;display:flex;justify-content:space-between;font:700 2.4mm/1 Px;letter-spacing:.12em;background:{BLACK};color:{PAPER};padding:1.6mm 4mm}}
pre{{margin:0;font-family:PxM,monospace;white-space:pre;letter-spacing:0}} pre i{{font-style:normal}} pre .hi,pre .cur{{color:{acc}}}
.artin{{transform:translate(-14mm,-6mm);width:150mm}}
.spec{{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm 4mm}}
.tile{{border-top:.35mm solid {fg};padding-top:1.4mm;overflow:hidden;height:22mm}} .tile pre{{font-size:1.15mm;line-height:1.18}} .tile span{{display:block;font:700 1.9mm/1 Px;margin-top:1mm;color:{acc}}}
.one pre{{font-size:4.6mm;line-height:1.12;margin:0}}
.box{{font-size:3.3mm;line-height:1.16;color:{fg}}} .box .hi{{color:{acc}}}
.xm pre{{font-size:1.18mm;line-height:1.1}} .xm .xo{{color:{fg}}} .xm .xb{{color:#8c8c8c}} .xm .xy{{color:{fg}}} .xm .xz{{color:{acc}}}
.rd{{margin-top:-6mm}} .rd pre{{font-size:1.12mm;line-height:1.05}}
</style><div class="cv">
<div class="lgw">{logo(ink, PAPER)}</div>
<div class="mh"><span>ISSUE {num} · {esc(fm.get('date', ''))}</span><span>{esc(' '.join(dict.fromkeys('.' + a['fm'].get('category', '') for a in iss['arts'] if a['fm'].get('category'))))}</span></div>
<div class="tg" lang="und">{tg}</div>
<div class="no">{num}</div>
<div class="art"><div class="artin">{ARTS[num](iss)}</div></div>
<div class="ti"><h1>{esc(t.strip())}</h1><h2>{esc(sub.strip())}</h2></div>
<ul>{cl}</ul>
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
        ink = (iss['fm'].get('ink') or '#FF3D00').strip()
        if iss['num'] in PHOTO:
            photo_bg(os.path.join(out, f'bg-{iss["num"]}.png'), *PHOTO[iss['num']], ink=ink)
        else:
            pixelsort_bg(os.path.join(out, f'bg-{iss["num"]}.png'), ink, 11 + int(iss['num']))
        open(os.path.join(out, f'cover-{iss["num"]}.html'), 'w', encoding='utf-8').write(cover(iss))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(**({'executable_path': os.environ['WW_CHROME']} if os.environ.get('WW_CHROME') else {}))
        pg = b.new_page(viewport={'width': 817, 'height': 1062}, device_scale_factor=2)
        for iss in issues:
            pg.goto('file://' + os.path.join(out, f'cover-{iss["num"]}.html')); pg.wait_for_timeout(500)
            pg.screenshot(path=os.path.join(out, f'cover-{iss["num"]}.png'), clip={'x': 0, 'y': 0, 'width': 816.4, 'height': 1062})
        b.close()
    print('wrote', out)


if __name__ == '__main__':
    main()
