"""Web versions of the print opener plates (typographic and colour-field spreads from printparts.spread_visual).
The print page is 216 x 281 mm; here the same layout scales with the column width (container query units)."""
import re
import html

MM = 100 / 216  # cqw per mm


def _mm(m):
    return f'{float(m.group(1)) * MM:.3f}cqw'


def _pt(m):
    return f'{float(m.group(1)) * 0.3528 * MM:.3f}cqw'


def plate(a):
    """Return (html, caption) for an article's opener plate, or ('', '') when print uses plain paper or a photograph."""
    fm = a['fm']
    if fm.get('image'): return '', ''
    import printparts as PP
    import print as PR  # lazy: print.py imports build
    ctx = dict(ascii=lambda *x: '', cap=lambda slug: '', chs=PR.article_chapters)
    try:
        v = PP.spread_visual(a['slug'], a, 0, 'L', ctx)
    except Exception:
        return '', ''
    if not v.strip(): return '', ''
    caps = re.findall(r'<div class="ds-cap"[^>]*>(.*?)</div>', v, flags=re.S)
    v = re.sub(r'<div class="ds-cap"[^>]*>.*?</div>', '', v, flags=re.S)
    v = re.sub(r'(-?\d*\.?\d+)mm', _mm, v)
    v = re.sub(r'(\d*\.?\d+)pt', _pt, v)
    v = v.replace('font-family="Px"', 'font-family="Galmuri11, monospace"')
    cap = ' '.join(html.unescape(re.sub('<[^>]+>', '', c)).strip() for c in caps)
    return f'<div class="plate-in" aria-hidden="true">{v}</div>', html.escape(cap)


CSS = '''
.art-text ol.refl{font-size:.8em;line-height:1.7}
.art-text ol.refl li{margin-bottom:.5em;overflow-wrap:anywhere}
.art-text ol.refl .fnb{font-size:.9em}
.cl{font-family:'MagPx',Galmuri11,monospace;font-weight:700;letter-spacing:0}
.cl i{color:var(--a);font-style:normal}
.cat-h small,.catchip small{font:400 .72em/1 'MagKR',sans-serif;margin-left:.7em;color:#555}
.catchip{margin:0 0 .6rem;font-size:1.05rem}
.art-text blockquote:not(.rq){border-top:1px solid #999;border-bottom:0;font-weight:500}
.art-text blockquote:not(.rq)::before{content:"\201C";color:#999}
.art-text blockquote.rq{border-top:2px solid var(--a);border-bottom:1px solid var(--k)}
.cat{padding:44px 0 10px;border-bottom:2px solid #000}
.cat-h{font:700 1.5rem/1.2 Galmuri11,monospace;margin:0}
.cat-l{margin:.4rem 0 0;font-size:.92rem;color:#444}
@media(max-width:980px){.row .g{display:block;grid-column:2;font-size:12px;color:var(--a)}}

.art-plate{margin:0 0 2rem;max-width:var(--plate-w,34rem)}
.plate-in{position:relative;aspect-ratio:216/281;container-type:inline-size;overflow:hidden;background:#F7F3EA;border:1px solid #000}
.plate-in>*{position:absolute}
.plate-in .big{font-family:Unbounded,sans-serif;font-weight:700;letter-spacing:-.06em;line-height:.78;white-space:nowrap;color:var(--a)}
.plate-in .vert{writing-mode:vertical-rl;font:700 4.9cqw/1.15 Galmuri11,monospace;color:var(--a);white-space:nowrap}
.plate-in .tl{left:6.94cqw;right:6.94cqw;top:13.9cqw;bottom:13.9cqw}
.plate-in .tl svg{width:100%;height:100%}
.plate-in svg{overflow:visible}
.art-plate figcaption{font:.78rem/1.6 Galmuri11,monospace;margin-top:.6rem}
'''

CSS += """
.isub{display:block;font-size:.5em;line-height:1.35;font-weight:400;letter-spacing:0;margin-top:.45em;opacity:.85}
"""

CSS += """
.vtabs{display:flex;flex-wrap:wrap;gap:.4rem .6rem;margin-top:1.1rem}
.vtabs a{border:1px solid currentColor;padding:.35em .9em;font:inherit;font-size:.9rem;text-decoration:none;min-height:44px;display:inline-flex;align-items:center}
.vtabs a[aria-current]{background:#101010;color:#F7F3EA;border-color:#101010}
.top nav{flex-wrap:wrap}
"""

CSS += """
@media(max-width:700px){.top .in{height:auto!important;flex-wrap:wrap;padding-top:6px;padding-bottom:2px}.top nav{order:3;flex:0 0 100%;margin-left:0;overflow-x:auto;gap:4px 16px}.top nav a:first-child{display:inline-flex!important}#lg{margin-left:auto}}
"""

CSS += """
.summary .sb .sp{display:block;margin:0 0 .8em}
.summary .sb .sp:last-child{margin-bottom:0}
"""
