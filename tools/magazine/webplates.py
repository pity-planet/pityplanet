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
.isub{font-family:'MagPx','MagKR',sans-serif;display:block;font-size:.5em;line-height:1.35;font-weight:400;letter-spacing:0;margin-top:.45em;opacity:.85}
"""

CSS += """
.vtabs{display:flex;flex-wrap:wrap;gap:.4rem .6rem;margin-top:1.1rem}
.vtabs a{border:1px solid currentColor;padding:.35em .9em;font:inherit;font-size:.9rem;text-decoration:none;min-height:44px;display:inline-flex;align-items:center}
.vtabs a[aria-current]{background:#101010;color:#F7F3EA;border-color:#101010}
"""

CSS += """
"""

CSS += """
.summary .sb .sp{display:block;margin:0 0 .8em}
.summary .sb .sp:last-child{margin-bottom:0}
"""

CSS += """
#rnd{font-family:'MagPx','MagKR',sans-serif}
"""

CSS += """
.summary .sb .sp{text-indent:1em}
"""

CSS += """
.banner{position:relative}
.bn-track{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;-webkit-overflow-scrolling:touch;overscroll-behavior-x:contain}
.bn-track::-webkit-scrollbar{display:none}
.bn-slide{flex:0 0 100%;scroll-snap-align:start}
.bn-track:focus-visible,.bn-ctl button:focus-visible,.fb:focus-visible,.fc a:focus-visible{outline:3px solid #101010;outline-offset:3px}
.bn-ctl{display:flex;align-items:center;justify-content:center;gap:1rem;padding-top:.5rem;padding-bottom:1rem}
.bn-ctl button{min-width:44px;min-height:44px;border:1px solid #101010;background:transparent;color:#101010;font:inherit;font-size:1.2rem;cursor:pointer}
.bn-dots{display:flex;gap:.5rem}
.bn-dot{min-width:44px!important;min-height:44px!important;border:0!important;position:relative}
.bn-dot::after{content:"";position:absolute;left:50%;top:50%;width:12px;height:12px;margin:-6px 0 0 -6px;border:2px solid #101010;border-radius:50%}
.bn-dot[aria-current=true]::after{background:#101010}
.fts{display:flex;flex-wrap:wrap;gap:.5rem;margin:0 0 .8rem}
.fb{min-height:44px;padding:.3em 1em;border:1px solid #101010;background:transparent;color:#101010;font:inherit;font-size:1rem;cursor:pointer}
.fb.on{background:#101010;color:#F7F3EA}
.fd-n{font-size:.95rem;margin:.5rem 0 1rem}
.fcs{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:1rem}
.fc[hidden]{display:none}
.fc a{display:flex;flex-direction:column;gap:.5rem;height:100%;padding:1rem;border:1px solid #101010;color:inherit;text-decoration:none}
.fc a:hover{background:rgba(16,16,16,.05)}
.fc-top{display:flex;justify-content:space-between;gap:.5rem;font-size:.95rem}
.fc-t{font-size:1.25rem;line-height:1.3}
.fc-d{font-size:1rem;line-height:1.65}
.fc-a{font-size:.95rem;margin-top:auto}
"""

CSS += """
.fts{align-items:flex-start}
.fb{display:inline-flex;align-items:center;gap:.4em;height:auto;line-height:1.3;padding-top:.5em;padding-bottom:.5em}
.fb .cl{display:inline-flex;align-items:baseline;gap:.35em}
"""

CSS += """
.fd-bar{display:flex;justify-content:space-between;align-items:center;gap:1rem;flex-wrap:wrap}
.vw{display:flex;gap:.5rem}
.fl[hidden]{display:none}
.row.fr[hidden]{display:none}
"""

CSS += """
.fcs[hidden]{display:none}
.fcs{grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));gap:1.25rem}
.fc a{padding:0;border:1px solid #101010;overflow:hidden;background:#F7F3EA}
.fc a:hover{background:#fff}
.fc-m{position:relative;display:block;aspect-ratio:4/3;overflow:hidden;background:#EDE8DC;border-bottom:1px solid #101010}
.fc-i{width:100%;height:100%;object-fit:cover;display:block}
.fc-ar{margin:0;padding:8px;font:4.5px/1 'MagPxM',monospace;color:#101010;background:#F7F3EA;height:100%;overflow:hidden;white-space:pre}
.fc-blk{position:absolute;inset:0;background:var(--ic,#FF3D00)}
.fc-no{position:absolute;left:0;top:0;padding:.3em .7em;background:var(--ic,#FF3D00);color:#fff;font-size:.9rem;line-height:1.3}
.fc-b{display:flex;flex-direction:column;gap:.5rem;padding:1rem;flex:1}
.fc-cat{font-size:.95rem}
.fc-t{font-size:1.25rem;line-height:1.3}
.fc-a{margin-top:auto;padding-top:.3rem;font-size:.95rem}
@media(min-width:1100px){.fcs{grid-template-columns:repeat(4,1fr)}}
@media(min-width:640px) and (max-width:1099px){.fcs{grid-template-columns:repeat(2,1fr)}}
@media(max-width:639px){.fcs{grid-template-columns:1fr}}
"""

CSS += """
.fc-m{container-type:inline-size}
.fc-ar{line-height:1.05!important;padding:6px 8px;display:flex;flex-direction:column;justify-content:center;white-space:pre}
.fc-blk{display:flex;align-items:center;justify-content:center}
.fc-blk b{font-family:'MagPx','MagKR',sans-serif;font-size:14cqw;color:#fff;letter-spacing:-.02em}
"""

CSS += """
.in.prose p,.summary .sb .sp{text-align:justify}
"""

CSS += """
html[lang=ko] .art-text li:not(.refl li){text-align:justify;word-break:normal}
html[lang=ko] .art-text ol.refl li{text-align:left}
"""

CSS += """
.fb,.vtabs a,.fc-a,.fc-no,.fd-n,.row .g,.bn-ctl button{font-family:'MagPx','MagKR',sans-serif}
.dek,.lede,.cat-l,.fc-d,.row .d{text-align:justify;word-break:normal}
"""

CSS += """
.art-text aside.term,.art-text aside.term p,.art-text p.gloss,.art-text blockquote.rq,.art-text blockquote.rq p{text-align:justify;word-break:normal}
html[lang] .art-text .ko>p.gloss,html[lang] .art-text .en>p.gloss{text-align:justify}
main button[data-pal],main button[data-save],main button[data-share],.btn{font-family:'MagPx','MagKR',sans-serif}
.vtabs a{font-family:'MagPx','MagKR',sans-serif}
"""

CSS += """
.ix .row .g,.ix .row .n{font-family:'MagPx','MagKR',sans-serif}
"""

CSS += """
html[lang=ko] .art-text :is(p,li,aside,figcaption,blockquote,td,th,.tcap,.src,.gloss),
html[lang=ko] .summary .sb,html[lang=ko] .summary .sp,html[lang=ko] .prose p,
html[lang=ko] :is(.fc-d,.row .d,.dek,.lede,.cat-l){word-break:normal;line-break:strict;overflow-wrap:break-word;text-justify:inter-character}
html[lang=en] :is(.art-text aside,.art-text figcaption,.art-text blockquote,.art-text .gloss,.summary .sp,.prose p,.fc-d,.row .d,.dek,.lede){word-break:normal;hyphens:auto;-webkit-hyphens:auto}
"""

CSS += """
.pn{display:grid;grid-template-columns:1fr 1fr;gap:24px;padding-top:0}
.pn-a{display:block;text-decoration:none;color:inherit;border-top:1px solid #101010;padding-top:14px}
.pn-n{text-align:right}
.pn-a .nt{font-size:clamp(20px,2.6vw,36px)!important;line-height:1.25;margin-top:.3em}
.pn-e{display:block}
@media(max-width:640px){.pn{grid-template-columns:1fr}.pn-n{text-align:left}}
a.ser{text-decoration:none}
a.ser:hover{filter:brightness(1.1)}
.serblk{margin:3rem auto 2rem;max-width:var(--w,1200px)}
.serblk .kick a{text-decoration:none;color:inherit}
.pn-s{margin-top:1.2rem}
.srs{list-style:none;margin:1rem 0 0;padding:0;border-top:2px solid #101010}
.sx{border-bottom:1px solid #101010}
.sx a,.sx.off{display:grid;grid-template-columns:3.2rem 4.6rem 1fr;gap:.2rem 1rem;padding:.9rem .4rem;color:inherit;text-decoration:none;align-items:baseline}
.sx a:hover{background:rgba(16,16,16,.05)}
.sx.now a{background:rgba(16,16,16,.07)}
.sx.now .sr-n,.sx:not(.off) .sr-n{color:var(--ic,#FF3D00)}
.sr-n,.sr-i{font-family:'MagPx','MagKR',sans-serif}
.sr-t{font-size:1.2rem;line-height:1.35}
.sr-d{grid-column:3;font-size:1rem;line-height:1.65;text-align:justify;word-break:normal}
.sx.off{opacity:.45}
@media(max-width:640px){.sx a,.sx.off{grid-template-columns:2.6rem 1fr}.sr-i{display:none}.sr-t,.sr-d{grid-column:2}}
"""

CSS += """
/* emphasis: the Chosun Myeongjo has one weight only; a uniform stroke replaces faux bold (no smear) */
html[lang=ko] .art-text strong,html[lang=ko] .summary strong,html[lang=ko] .prose strong{font-weight:400;-webkit-text-stroke:.045em currentColor;paint-order:stroke fill}
html[lang=en] .art-text strong,html[lang=en] .summary strong{font-weight:700}
"""

CSS += """
/* widows/orphans: balanced dek, pretty body-ish text; last two words are bound by NBSP at build time */
.dek,.lede,.row .d,.fc-d,.cat-l{text-wrap:pretty}
.dek{text-wrap:pretty;text-align:justify;text-justify:inter-character}
.summary .sb .sp,.sr-d{text-wrap:pretty}
"""

CSS += """
.isub,.cat-l,.lede,.fc-d,.row .d,.summary .sb .sp{text-wrap:pretty}
"""

CSS += """
.sf{display:flex;gap:.5rem;margin:0 0 1rem;max-width:34rem}
.sq{flex:1;min-width:0;font:inherit;font-size:1rem;padding:.55rem .8rem;border:1px solid #101010;border-radius:0;background:transparent;color:inherit}
.sb2{font-family:'MagPx','MagKR',sans-serif;font-size:.85rem;padding:.5rem .9rem;border:1px solid #101010;background:#101010;color:#f7f3ea;cursor:pointer}
.sfl{margin-top:1.4rem;max-width:44rem}.sfl .sq{font-size:1.15rem;padding:.7rem .9rem}
.sn{font-family:'MagPx','MagKR',sans-serif;font-size:.85rem;margin:.4rem 0 1rem;min-height:1.2em}
.shs{list-style:none;margin:0;padding:0;border-top:2px solid #101010}
.sh{border-bottom:1px solid #101010}
.sh a{display:grid;grid-template-columns:4.2rem 7rem 1fr;gap:.25rem 1rem;padding:1rem .4rem;color:inherit;text-decoration:none;align-items:baseline}
.sh a:hover{background:rgba(16,16,16,.05)}
.sh-n{font-family:'MagPx','MagKR',sans-serif;color:var(--ic)}
.sh-c{font-family:'MagPx','MagKR',sans-serif;font-size:.8rem}
.sh-t{font-size:1.25rem;line-height:1.35}
.sh-x{grid-column:3;font-size:1rem;line-height:1.7;opacity:.85;word-break:normal}
.sh mark{background:transparent;color:var(--ic);box-shadow:inset 0 -.45em 0 color-mix(in srgb,var(--ic) 22%,transparent);font-weight:inherit}
.sh-0{padding:1rem .4rem}
@media(max-width:640px){.sh a{grid-template-columns:3.4rem 1fr}.sh-c{display:none}.sh-t,.sh-x{grid-column:2}}
"""

CSS += """
.catchip a,.byline a.au{color:inherit;text-decoration:none}.catchip a:hover,.byline a.au:hover{text-decoration:underline}
.art-text h2 .hl,.art-text h3 .hl{font-family:'MagPx','MagKR',sans-serif;font-size:.5em;margin-left:.5em;border:0;background:none;color:var(--ic,#FF3D00);cursor:pointer;opacity:.4;vertical-align:middle;padding:0 .3em}
.art-text h2:hover .hl,.art-text h3:hover .hl,.hl:focus{opacity:1}
@media(hover:none){.art-text h2 .hl,.art-text h3 .hl{opacity:.6}}
.shr{display:flex;gap:.5rem;margin:.6rem 0 0}
.shb{font-family:'MagPx','MagKR',sans-serif;font-size:.78rem;border:1px solid currentColor;background:none;color:inherit;padding:.25rem .6rem;cursor:pointer}
.shb:hover{background:#101010;color:#f7f3ea}
.rel{padding:2.5rem 0 1rem}.rel .kick{margin-bottom:.8rem}
@media print{.shr,.hl,.rel,.serblk,.next{display:none!important}}
"""

CSS += """
/* category colours (distinct from the issue inks orange/blue/red), readable on cream */
.fc[data-c=think],.fb[data-v=think]{--cc:#4B3BA8}
.fc[data-c=culture],.fb[data-v=culture]{--cc:#0A8F6A}
.fc[data-c=play],.fb[data-v=play]{--cc:#B5238D}
.fc[data-c=net],.fb[data-v=net]{--cc:#00838F}
.fc[data-c=report],.fb[data-v=report]{--cc:#A07400}
.fc[data-c=policy],.fb[data-v=policy]{--cc:#5A6270}
.fc[data-c=local],.fb[data-v=local]{--cc:#8A4B2A}
.fc[data-c=nonsense],.fb[data-v=nonsense]{--cc:#6F8F00}
.fc .fc-cat .cl,.fc .fc-cat .cl i,.fc .fc-cat small,.fb[data-k=c] .cl,.fb[data-k=c] .cl i{color:var(--cc,inherit)}
.fc .fc-cat small{font-weight:700}
.fb[data-k=c].on .cl,.fb[data-k=c].on .cl i,.fb[data-k=c].on small{color:inherit}
"""

CSS += """
/* issue-colour duotone on card and opener photos (issue 01 photos are already treated at source) */
.fc[data-i="02"] .fc-i,.art-cover.i02 img{filter:url(#duo-02)}
.fc[data-i="03"] .fc-i,.art-cover.i03 img{filter:url(#duo-03)}
"""

CSS += """
.fc .ser,.row .ser{background:var(--ic,var(--a,#FF3D00))}
"""

CSS += """
/* body photos: grey base, the issue colour only as a spot on part of the picture (data-pt="x,y,rx,ry" in %) */
.art-text .ptw{position:relative;display:block;border-top:2px solid var(--k)}
.art-text .plate .ptw img{border-top:0;filter:grayscale(1) contrast(1.04)}
.art-text .ptw .pt{position:absolute;inset:0;pointer-events:none;mix-blend-mode:multiply;background:radial-gradient(ellipse var(--rx,34%) var(--ry,42%) at var(--px,50%) var(--py,50%),var(--a) 0,var(--a) 62%,transparent 100%)}
@media print{.art-text .ptw .pt{display:none}}
"""

CSS += """
.fb[hidden]{display:none}
"""

CSS += """
.ab-tag{margin:0 0 2.2rem}
.ab-te{font-size:clamp(1.9rem,4.6vw,3.4rem);line-height:1.1;margin:0;letter-spacing:-.04em}
.ab-tk{font-family:'MagPx','MagKR',sans-serif;font-size:1.15rem;margin:.7rem 0 0;color:var(--a)}
.ab-intro{margin:0 0 3rem;max-width:44rem}
.ab-lead{font-size:1.4rem;line-height:1.7;margin:0 0 1.2rem;text-indent:0}
.ab-p{font-size:1.05rem;line-height:1.95;margin:0 0 1rem;text-align:justify;word-break:normal;line-break:strict;text-indent:1em}
.ab-sec{border-top:2px solid #101010;padding:1.4rem 0 .6rem;margin:0 0 2.2rem;max-width:44rem}
.ab-h{margin:0 0 1rem;font-size:1.5rem;display:flex;align-items:baseline;gap:.5rem}
.ab-hn{font-family:'MagPx','MagKR',sans-serif;color:var(--a)}
.ab-he{font-family:'MagPx','MagKR',sans-serif;font-size:.9rem}
.ab-st{font-size:clamp(1.35rem,2.6vw,1.9rem);line-height:1.4;margin:0 0 1.1rem;letter-spacing:-.03em}
.ab-ms{list-style:none;margin:0;padding:0}
.ab-ms li{display:grid;grid-template-columns:3rem 1fr;gap:.2rem 1rem;padding:1rem 0;border-top:1px solid #101010}
.ab-ms li:first-child{border-top:0}
.ab-n{font-family:'MagPx','MagKR',sans-serif;color:var(--a)}
.ab-t{display:block;font-size:1.1rem;margin:0 0 .3rem}
.ab-ms p{margin:0;font-size:1rem;line-height:1.85;text-align:justify;word-break:normal;line-break:strict;text-indent:0}
@media(max-width:640px){.ab-ms li{grid-template-columns:2.4rem 1fr}}
"""

CSS += """
/* chapter card already shows number and title: hide the repeated heading line visually, keep it for anchors, TOC and screen readers */
.art-text h2.has-shaft>.num,.art-text h2.has-shaft>.cht{position:absolute!important;width:1px!important;height:1px!important;overflow:hidden!important;clip:rect(0 0 0 0)!important;white-space:nowrap!important;margin:0!important;padding:0!important;border:0!important}
.art-text h2.has-shaft{display:block;border-top:0;padding-top:0}
.art-text h2.has-shaft{position:relative}
.art-text h2.has-shaft .hl{position:absolute;right:.4rem;top:.4rem;z-index:3;font-size:.8rem;padding:.1rem .4rem;background:#f7f3ea;opacity:.7}
.shaft,.shaft *{text-align:left!important;text-align-last:left!important;text-justify:auto!important;word-spacing:normal!important}
"""

CSS += """
.shaft .sh-t .w:nth-child(2n),.shaft .sh-t .w:nth-child(3n),.shaft.flip .sh-t .w:nth-child(2n){margin-left:0!important}
.art-text h2.has-shaft .hl{right:.6rem;top:auto;bottom:.5rem;color:#fff;background:rgba(0,0,0,.55);opacity:.85}
"""

CSS += """
.shaft .sh-t .w,.shaft.flip .sh-t .w:nth-child(2n){margin-right:.28em!important}
"""

CSS += """
#sbtn{display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;color:inherit}
#sbtn svg{display:block}
"""

CSS += """
.ab-hero .abt-wm{width:min(100%,980px);margin:1.2rem 0 1.6rem}
.ab-hero .ab-tag{margin:0}
.ab-hero{padding-bottom:2rem}
"""

CSS += """
/* menu button + panel (고문 12/13) */
#mbtn{flex:none;display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;margin:0 -14px 0 -6px;padding:0;background:none;border:0;color:inherit;cursor:pointer}
header.top{z-index:90!important}@media(max-height:500px) and (orientation:landscape){header.top{position:relative!important}}
#mpanel[hidden]{display:none}
#mpanel{position:absolute;left:0;right:0;top:100%;background:#F7F6F3;border-bottom:1px solid var(--l,#d8d6d0);border-top:1px solid var(--l,#d8d6d0);z-index:60}
#mpanel .in{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 24px;height:auto!important;min-height:0!important;padding-top:10px;padding-bottom:14px}
#mpanel a{display:block;padding:12px 0;border-bottom:1px solid var(--l,#d8d6d0);text-decoration:none;color:inherit;font:700 14px/1.2 MagPx,sans-serif}
#mpanel a:hover{color:var(--a)}
@media(max-width:600px){#mpanel .in{grid-template-columns:repeat(2,minmax(0,1fr))}}
"""
