import os
""".webwobble print: book parts and the bold spreads (art direction).

Everything here is drawn from what the issue already holds: titles, cover lines, summaries, chapter names,
the article's own figures and the research questions in the text. No copy is written here.
Pages are 216 x 281 mm including 3 mm bleed; trim box 210 x 275. Two colours: black and spot orange #FF3D00.
Large orange or black fills are allowed only on structural pages (endpapers, dividers, opener spreads),
never on running text pages.
"""
import html
import re

esc = lambda s: html.escape(s or '', quote=True)
O = '#FF3D00'
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PAPER = '#F7F3EA'

CSS = r'''
/* ================= book parts ================= */
@page full{margin:0}
@page fullL:left{margin:0}
@page fullR:right{margin:0}
.full{page:full;position:relative;width:216mm;height:281mm;overflow:hidden;break-before:page;break-after:page}
.full.L{break-before:left}
.full.R{break-before:right}
.full>*{position:absolute}
.kfill{background:#000;color:'''+PAPER+r'''}
.ofill{background:'''+O+r'''}
.blank{}
/* trim-relative helpers: content sits inside 3 mm bleed + 12 mm safety */
.safe{left:15mm;right:15mm;top:15mm;bottom:15mm}
/* half title */
.ht-logo{left:60mm;right:60mm;top:120mm}
.ht-logo img{width:100%;display:block}
/* frontispiece: duotone of the cover image */
.fr-img{left:0;top:0;width:216mm;height:281mm;object-fit:cover}
.fr-cap{left:15mm;bottom:15mm;font:7.5pt/1.5 Px;background:'''+PAPER+r''';padding:1.2mm 2mm}
/* title page */
.tp-logo{left:30mm;right:22mm;top:40mm}
.tp-logo img{width:100%;display:block}
.tp-no{left:30mm;top:84mm;font:700 120pt/.8 Unb;color:'''+O+r''';letter-spacing:-.05em}
.tp-theme{left:30mm;right:22mm;top:150mm;font:700 30pt/1.2 Px}
.tp-theme span{display:block;font:700 11pt/1.3 Px;margin-top:4mm;letter-spacing:.06em}
.tp-date{left:30mm;bottom:33mm;font:700 11pt Px}
/* imprint (copyright page) */
.imp{left:30mm;right:22mm;bottom:33mm;font:7.6pt/1.7 Px}
.imp h2{font:700 7.6pt Px;margin:0 0 3mm;color:'''+O+r''';letter-spacing:.08em}
.imp dl{display:grid;grid-template-columns:22mm 1fr;gap:1mm 4mm;margin:0;border-top:.6pt solid #000;padding-top:3mm}
.imp dt{font-weight:700}.imp dd{margin:0}
/* plan divider and plan */
.pd-theme{left:15mm;right:15mm;top:92mm;font:700 74pt/1.08 Px;color:#000;word-break:keep-all}
.pd-line{left:15mm;right:15mm;top:200mm;font:700 12pt/1.4 Px;letter-spacing:.06em}
.pd-no{right:15mm;bottom:15mm;font:700 9pt Px}
.pl{left:22mm;right:30mm;top:26mm;bottom:30mm;display:flex;flex-direction:column}
.pl h2,.op h2{font:700 8.25pt Px;color:'''+O+r''';letter-spacing:.08em;margin:0 0 2mm;border-bottom:.6pt solid #000;padding-bottom:2mm}
.pl .pt{font:700 22pt/1.3 Px;margin:4mm 0 8mm}
.mx{border-collapse:collapse;width:100%;font:11pt/1.3 Px}
.mx th{font-weight:700;text-align:center;padding:2.4mm 0;border-bottom:1.2pt solid #000;width:14mm}
.mx th.kw{text-align:left;width:auto}
.mx td{border-bottom:.4pt solid #000;padding:2.6mm 0;text-align:center}
.mx td.kw{text-align:left}
.mx .d{display:inline-block;width:6mm;height:6mm;border-radius:50%;background:'''+O+r'''}
.mx .e{display:inline-block;width:3.2mm;height:3.2mm;border-radius:50%;border:.5pt solid #000}
.pl .pn{font:7.5pt/1.5 Px;margin-top:3mm}
/* opening (article introductions, the articles' own summaries) */
.op{left:30mm;right:22mm;top:26mm;bottom:30mm}
.op.r{left:22mm;right:30mm}
.op .oi{break-inside:avoid;margin:0 0 6mm}
.op .oi b{display:flex;gap:4mm;font:700 11pt/1.4 Px;margin-bottom:1.5mm}
.op .oi b span{color:'''+O+r'''}
.op .oi p{margin:0;font:8.6pt/1.75 Mj;text-align:justify}
/* section divider: black, section name very small, the rest empty */
.sd-name{left:107mm;top:138mm;font:700 7pt/1 Px;color:'''+PAPER+r''';letter-spacing:.12em;white-space:nowrap}
.sd-name i{font-style:normal;color:'''+O+r''';margin-right:3mm}
/* opener spread, left page: bold visual */
.ds-cap{font:7.2pt/1.5 Px;max-width:120mm}
.ds-src{font:6.8pt/1.45 Px}
.big{font-family:Unb;font-weight:700;letter-spacing:-.06em;line-height:.78;white-space:nowrap;color:'''+O+r'''}
.vert{writing-mode:vertical-rl;font:700 30pt/1.15 Px;color:'''+O+r''';white-space:nowrap}
.tl{left:15mm;right:15mm;top:30mm;bottom:30mm}
.tl svg{width:100%;height:100%}
/* opener spread, right page */
.dr{left:22mm;right:30mm;top:26mm;bottom:30mm;display:flex;flex-direction:column}
.dr .otop{margin-bottom:0}
.dr .dr-mid{margin-top:auto}
.dr h1{font:700 33pt/1.2 Px;margin:0 0 6mm;letter-spacing:-.01em;word-break:keep-all;text-wrap:balance}
.dr .q{font:700 21pt/1.45 Mj;margin:0;word-break:keep-all;text-wrap:balance}
.dr .qsrc{font:7.5pt Px;margin:4mm 0 0}
/* article end page and excerpt page */
.xp{left:30mm;right:22mm;top:26mm;bottom:30mm;display:flex;flex-direction:column;justify-content:center}
.xp .xi{margin:0 0 12mm}
.xp .xi blockquote{margin:0;font:700 17pt/1.55 Mj;word-break:keep-all;text-wrap:pretty}
.xp .xi p{margin:3mm 0 0;font:7.5pt Px}
.xp .xi p b{color:'''+O+r''';margin-right:2mm}
.xp h2{font:700 8.25pt Px;color:'''+O+r''';letter-spacing:.08em;margin:0 0 10mm}
.ep{left:30mm;right:22mm;top:26mm;bottom:30mm;display:flex;flex-direction:column;justify-content:flex-end}
.ep.r{left:22mm;right:30mm}
/* back matter */
.bm{left:30mm;right:22mm;top:26mm;bottom:30mm}
.bm.r{left:22mm;right:30mm}
.bm h2{font:700 26pt/1.2 Px;margin:0 0 8mm;padding-bottom:3mm;border-bottom:2pt solid #000}
.bm h2 small{display:block;font:700 8.25pt Px;color:'''+O+r''';letter-spacing:.08em;margin-bottom:2mm}
.bm .who{font:700 15pt Px;margin:0 0 3mm}
.bm ul{list-style:none;margin:0;padding:0;font:8.4pt/1.7 Px}
.bm li{border-top:.4pt solid #000;padding:1.6mm 0;display:grid;grid-template-columns:10mm 1fr 12mm;gap:3mm}
.bm li b{color:'''+O+r'''}
.bm li span:last-child{text-align:right}
.bm .cr li{grid-template-columns:22mm 1fr;font:7pt/1.5 Px}
.bm .ix{columns:2;column-gap:8mm;font:7.6pt/1.6 Px}
.bm .ix div{break-inside:avoid;display:flex;justify-content:space-between;gap:3mm;border-bottom:.3pt solid #000;padding:.6mm 0}
.bm .ix div span{color:#000}
.bm .ix div b{font-weight:700}
.bm dl{display:grid;grid-template-columns:24mm 1fr;gap:2mm 5mm;margin:0;font:7.8pt/1.65 Px}
.bm dt{font-weight:700;color:'''+O+r'''}.bm dd{margin:0}
.bm dd ul li{display:block;border:0;padding:0 0 .8mm}
/* body: one excerpt per article runs across both columns */
.abody blockquote.wide{column-span:all;margin:6mm 0 7mm;padding:5mm 0 0 0;border-left:0;border-top:2.4pt solid '''+O+r''';font:700 17pt/1.5 Mj;break-inside:avoid}
.abody blockquote.wide p{text-align:left}
.mk{font:2pt/1 Px;color:#fff;position:absolute;left:5mm;top:5mm}
.abody .mk{position:static;display:block;height:2pt;text-indent:0}
.kfill .mk{color:#000}
.full.L,.full.R,.toc.R,.bmf.L{break-before:page}
'''


def spread_visual(slug, a, i, side, ctx):
    """Bold visual for the opener spread. side 'L' or 'R' (the right page carries the continuation, if any)."""
    f = a['fm']
    if slug == 'digital-transition':
        # 38: share of 2013 web pages that no longer opened in Oct 2023 (Pew Research Center 2024), across the gutter
        x = 6 if side == 'L' else 6 - 210
        cap = ('<div class="ds-cap" style="left:15mm;bottom:15mm">38% · 2013년에 있던 웹 페이지 가운데 2023년 10월에 열리지 않은 비율. '
               '퓨 리서치 센터, 2024.</div>') if side == 'L' else ''
        return f'<div class="big" style="left:{x}mm;top:4mm;font-size:190mm">38%</div>{cap}'
    if side == 'R':
        return ''
    if slug == 'indie-distribution':
        # photograph: the article's own plate (Toulouse-Lautrec, CC0), full bleed, black plate only
        src = os.path.join(ROOT, 'content', 'print-originals', '01', f.get('image', ''))
        if not os.path.exists(src): src = os.path.join(ROOT, 'content', 'issues', '01', f.get('image', ''))
        cr = f.get('image_credit_ko') or f.get('image_credit_en', '')
        cr = re.split(r'\. (?:Duotone|Source)', cr)[0]
        return (f'<img src="file://{src}" alt="" style="left:0;top:0;width:216mm;height:281mm;object-fit:cover;filter:grayscale(1) contrast(1.15)">'
                f'<div class="ds-cap" style="left:15mm;bottom:12mm;max-width:150mm;background:{PAPER};color:#000;padding:4mm 5mm">{esc(cr)}</div>')
    if slug == 'gwangju-names':
        # the city drawn in x (outline, district borders), the inside counted out in its years 1995-2026, 2026 in orange;
        # under it Mudeungsan seen from the city, nearer ridges in denser characters, across the foot of the page
        import xmap, ridge
        pre, rows = xmap.html_pre(120, aspect=.917 / .5)
        return ('<div style="left:18mm;top:22mm;font:400 17mm/1 Mj;letter-spacing:-.02em;white-space:nowrap">광주광역시</div>'
                f'<div class="ds-cap" style="left:18mm;top:42mm">1995.1.1 ~ 2026.6.30<br>{xmap.NOTE_KO}<br>{xmap.SRC_KO}</div>'
                f'<div style="left:10mm;top:58mm">{pre}</div>'
                f'<div style="left:0;bottom:0;width:216mm">{ridge.html_pre(160, 24)}</div>'
                f'<div class="ds-cap" style="right:12mm;bottom:64mm;text-align:right">무등산, 도심에서 동쪽으로 본 능선<br>{ridge.SRC_KO}</div>')
    if slug == 'korean-arts-market':
        # colour field: the capital area's share of ticket sales, 82.7%, poured from the top of the page
        h = 281 * .827
        return (f'<div style="left:0;top:0;width:216mm;height:{h:.1f}mm;background:#FF3D00"></div>'
                f'<div class="ds-cap" style="left:15mm;top:{h - 12:.1f}mm;font:700 14pt Px;color:#000">82.7</div>'
                f'<div class="ds-cap" style="left:15mm;top:{h + 4:.1f}mm">수도권이 차지한 공연 티켓 판매액 비중(%), 2025. 예술경영지원센터.</div>')
    if slug == 'lee-government-culture-policy':
        # white page: one figure, small, where the eye lands last
        return ('<div class="ds-cap" style="right:22mm;bottom:22mm;text-align:right;font:700 9pt Px">1.17%</div>'
                '<div class="ds-cap" style="right:22mm;bottom:15mm;text-align:right">2027년, 문화체육관광부 예산이 정부 총지출에서 차지하는 몫.</div>')
    if slug == 'archetypes-zeitgeist-ai':
        # one archetypal figure, the ring, packed with words the way training data is packed
        return (f'<div style="left:0;top:0;width:216mm;height:281mm;background:#000"></div>'
                f'<div class="orng" style="left:8mm;top:18mm;width:200mm">{ctx["ascii"](a, a["slug"], 60, 42, 3)}</div>'
                f'<div class="ds-cap" style="left:15mm;bottom:15mm;color:{PAPER}">{esc(ctx["cap"](a["slug"]))}</div>')
    if slug in ('grammar-ai-creation', 'grammar-ai-creation-2'):
        names = [re.sub('<[^>]+>', '', c['name']) for c in ctx['chs'](a) if c['roman']]
        cols = ''.join(f'<div class="vert" style="right:{18 + k * 17}mm;top:22mm;{"color:" + PAPER if k % 2 else ""}">{esc(n)}</div>' for k, n in enumerate(names[:10]))
        return f'<div style="left:0;top:0;width:216mm;height:281mm;background:#000"></div>{cols}'
    if slug == 'ai-era-institutions':
        return f'<div class="tl">{timeline_svg()}</div><div class="ds-cap" style="left:15mm;bottom:15mm">표 4 단계별 일정과 사업 번호. 사업 이름은 본문 표 3.</div>'
    return ''  # plain paper


def timeline_svg():
    """Ten projects on 2027-2030, from the article's table 4 (phases) and table 3 (numbers). Orange is the only colour."""
    ph = [('1단계 기반', 0, .5, '1 · 3 · 10'), ('2단계 시범', .5, 2, '2 · 4 · 5 · 6 · 7'), ('3단계 평가', 2, 3, '8 · 9'), ('4단계 환류', 3, 4, '전체')]
    W, H = 186, 215
    s = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" font-family="Px">']
    x0, x1 = 6, W - 4
    yr = lambda t: x0 + (x1 - x0) * t / 4
    for k, y in enumerate(('2027', '2028', '2029', '2030')):
        s.append(f'<text x="{yr(k) + 1}" y="10" font-size="9" font-weight="700">{y}</text><line x1="{yr(k)}" y1="0" x2="{yr(k)}" y2="{H}" stroke="#000" stroke-width=".3"/>')
    for k, (name, a, b, nums) in enumerate(ph):
        y = 30 + k * 46
        s.append(f'<rect x="{yr(a)}" y="{y}" width="{yr(b) - yr(a) - 1}" height="22" fill="#FF3D00"/>'
                 f'<text x="{yr(a) + 2}" y="{y + 31}" font-size="6.4" font-weight="700">{name}</text>'
                 f'<text x="{yr(a) + 2}" y="{y + 39}" font-size="6.4">사업 {nums}</text>')
    s.append('</svg>')
    return ''.join(s)

CSS += r'''
.toc.R{break-before:right}
.toc .tsec{font:700 8.25pt Px;color:#FF3D00;letter-spacing:.08em;margin:7mm 0 0;padding-bottom:1.5mm;border-bottom:2pt solid #000}
.toc .tsec b{color:#000;margin-right:2mm}
.toc .tt em{display:block;font:9pt/1.55 Mj;font-style:normal;margin:1mm 0 1.5mm}
.toc2 .tch2{columns:1}
.toc2 .tc2{break-inside:avoid;margin:0 0 5mm;border-top:.6pt solid #000;padding-top:2mm}
.toc2 .tc2>p{margin:0 0 1.5mm;font:700 9.5pt Px}
.toc2 .tc2>p b{color:#FF3D00;margin-right:2mm}
.toc2 .tch{margin-left:0}
.bmf{page:colo;break-before:page;display:block}
.bmf.L{break-before:left}
.bmf .bm{position:static}
'''
CSS += r'''
/* paragraphs: first-line indent 1em, no space between; the first paragraph of a chapter or section is not indented */
.abody p{margin:0;text-indent:1em}
.abody h2+p,.abody h3+p,.abody h4+p,.abody p.kw+p,.abody blockquote+p,.abody .tfig+p,.abody figure+p,.abody ul+p,.abody ol+p,.abody .tw+p{text-indent:0}
.abody p.kw,.abody p.tcap,.abody p.src,.abody .refs p,.abody blockquote p,.abody figure p,.abody li p{text-indent:0}
.abody h3{margin-top:1.2em}
'''
CSS += '.orng .asc pre{color:#FF3D00}\n.toc{position:relative}\n'
CSS += '@page ph{margin:26mm 30mm 30mm 30mm}\n.full.ph{page:ph;width:auto;height:auto;overflow:hidden}\n.full.ph>.phx{position:static;display:block;width:auto;height:20mm;overflow:hidden;font:2pt/1.1 Px;color:#fff}\n'
CSS += '.dr.top .dr-mid{margin-top:6mm}\n.dr.top .osum p{font-size:8.6pt;line-height:1.7}\n.dr.top{bottom:110mm}\n'
CSS += '.bmf .mk,.toc .mk{position:static;display:block;height:3pt;line-height:1}\n'
CSS += r'''
/* justification (spec 12/12): wider measure per column and tighter set so a line holds about 9 Korean words;
   justification stays word-spaced (production rule); the wider measure keeps the gaps small */
.abody{column-gap:7mm;word-break:keep-all;line-break:strict}
.abody p,.abody li{font-size:8.9pt;letter-spacing:-.015em}
'''
CSS += r'''
/* card rhythm: small chapter turns get a compact head, no strip, less air */
.abody h2.ch.compact{display:block;min-height:0;margin:7mm 0 3mm;padding:2mm 0 0;border-top:.6pt solid #000;background:none;color:#000;column-span:none;break-after:avoid}
.abody h2.ch.compact .cl{display:none}
.abody h2.ch.compact .num{display:inline;width:auto;height:auto;margin:0 3mm 0 0;padding:0;background:none;color:#FF3D00;font:700 18pt/1 Px}
.abody h2.ch.compact .cht{display:inline;font:700 15pt/1.3 Px}
/* term box: low, inside the column, a thin orange rule instead of a box */
aside.term{margin:2.4mm 0 3mm;padding:0 0 0 5mm;border:0;border-left:1.2pt solid #FF3D00;font:8.2pt/1.6 Mj}
aside.term b{display:inline;font:700 8pt Px;margin:0 2mm 0 0}
'''
CSS += r'''
/* notes: short pieces, no opener spread; the head opens the first even page */
.nhead{column-span:all;margin:0 0 8mm;padding-bottom:5mm;border-bottom:2pt solid #000}
.nhead .otop{margin-bottom:10mm}
.nhead h1{font:700 26pt/1.2 Px;margin:0 0 4mm;word-break:keep-all}
.nhead .odek{font:11pt/1.6 Mj;margin:0 0 3mm}
.nhead .osum{margin-top:5mm;border-bottom:0;padding-bottom:0}
'''
CSS += r'''
/* record and interview: no divider, no opener spread; an orange band head takes the top half of the first page */
.bhead{column-span:all;width:100%;box-sizing:border-box;margin:0 0 8mm;background:#FF3D00;color:#000;min-height:118mm;padding:9mm 10mm 10mm;display:flex;flex-direction:column;box-decoration-break:clone}
.bhead .bh-lab{font:700 8.25pt Px;letter-spacing:.1em;color:#fff}
.bhead .bh-mid{margin-top:auto}
.bhead h1{font:700 30pt/1.15 Px;margin:0 0 4mm;word-break:keep-all;text-wrap:balance}
.bhead .odek{font:11pt/1.6 Mj;margin:0 0 3mm}
.bhead .oby{font:8pt Px;margin:0}
.bhead .osum{margin-top:5mm;border-top:1.2pt solid #000;border-bottom:0;padding-bottom:0}
.k-record table,.k-interview table{font-size:8pt}
/* interview: questions in bold sans, answers in the body serif */
.k-interview p strong:first-child{font:700 9pt/1.6 Px}
/* the closing column on the spot colour: one wide column, larger type */
.k-column{columns:1}
.k-column p{font-size:11pt;line-height:1.85;max-width:140mm}
.bhead.column{background:none;min-height:80mm;padding:0;border-bottom:2pt solid #000}
.bhead.column .bh-lab{color:#000}
'''
CSS += '.abody .mk.mki{display:inline;position:static;height:auto;font-size:1pt;color:#fff}\n'
CSS += r'''
/* ================= v4: 12-column base grid and section grids =================
   Text block 164 mm = 12 columns of 10 mm with 4 mm gutters.
   Research / conversation: 9 columns of text (122 mm, about 34 Korean characters at 10 pt) + 3-column side-note margin (38 mm).
   Feature: wide single column, larger type. Notes: 2 x 6 columns, or 1 column when front matter says grid: 1.
   Records: 3 x 4 columns, tables across all 12. Closing column: one column, large type. */
.abody p,.abody li{font-size:10pt;line-height:1.75;letter-spacing:0}
.abody.k-article,.abody.k-interview,.abody.k-note.g1{columns:1;padding-right:38mm}
.k-article h2.ch,.k-interview h2.ch,.k-note.g1 h2.ch,
.k-article .tfig,.k-article figure,.k-article .tw,.k-article blockquote.wide,.k-article .nhead,.k-article .bhead,
.k-interview .tfig,.k-interview figure,.k-interview .tw,.k-interview .bhead,.k-note.g1 .nhead,.k-note.g1 figure,.k-note.g1 .tw{margin-right:-38mm}
.k-article h2.ch.compact,.k-interview h2.ch.compact{margin-right:0}
/* side notes: term boxes and the source lines under figures sit in the margin column */
.k-article aside.term,.k-interview aside.term,.k-note.g1 aside.term{float:right;clear:right;width:33mm;margin:1mm -38mm 3mm 0;padding:0 0 0 4mm;font:7.8pt/1.6 Mj}
.k-article aside.term b,.k-interview aside.term b{display:block;margin:0 0 1mm}
.k-article blockquote.wide{font-size:19pt}
/* feature: wide single column, larger type, pictures across the block */
.abody.k-feature{columns:1;padding:0 15mm}
.k-feature p,.k-feature li{font-size:10.5pt;line-height:1.8}
.k-feature figure,.k-feature .tw,.k-feature h2.ch{margin-left:-15mm;margin-right:-15mm}
.k-feature figure img{width:100%;height:auto}
/* notes: two columns of 6 */
.abody.k-note{columns:2;column-gap:9mm}
/* records: three columns of 4, tables across */
.abody.k-record{columns:2;column-gap:10mm}
.k-record p,.k-record li{font-size:9.4pt;line-height:1.7}
.k-record .tw,.k-record .tfig,.k-record figure,.k-record h2.ch{column-span:all}
/* closing column: one column, large type */
.abody.k-column{columns:1;padding-right:20mm}
.k-column p{font-size:12pt;line-height:1.85;max-width:none}
'''
CSS += '.br{grid-template-columns:23mm minmax(0,1fr) 12mm}\n.bm .cr li{grid-template-columns:22mm minmax(0,1fr)}\n.bm .cr li>*{overflow-wrap:anywhere;min-width:0}\n'
# toc2 grew past the fixed toc height (217mm); an overflowing flex box made Chrome shrink every page of the book
CSS += '.toc.toc2{height:auto;display:block}\n.toc2 .tch2{columns:2;column-gap:8mm}\n.toc2 .tch{columns:1}\n'
CSS += '.chart .wwc svg{display:block;width:100%;height:auto}\n.chart.cvf{break-inside:avoid}\n'
# multi-column bodies: term boxes sit in the column flow (a float inside a column threw off the word-gap justification)
CSS += '.k-note:not(.g1) aside.term,.k-record aside.term{float:none;width:auto;margin:3mm 0 4mm}\n'

# v4 category dividers: black right page; number, category name, one line from the editors, the pieces in it
CSS += """
.sd-no{left:22mm;top:24mm;font:700 9pt/1 Px;color:#FF3D00;letter-spacing:.08em}
.sd-cat{left:22mm;top:40mm;font:700 40pt/1.1 Px;color:#F7F3EA}
.sd-cat small{display:block;margin-top:3mm;font:700 9pt/1 Px;letter-spacing:.14em;color:#F7F3EA}
.sd-line{left:22mm;top:84mm;width:120mm;margin:0;font:12pt/1.7 Mj;color:#F7F3EA}
.sd-list{left:22mm;right:20mm;bottom:30mm;margin:0;padding:0;list-style:none;border-top:.6pt solid #F7F3EA}
.sd-list li{display:grid;grid-template-columns:12mm 1fr auto;gap:3mm;align-items:baseline;padding:2.2mm 0;border-bottom:.4pt solid #555;color:#F7F3EA;font:9.5pt/1.4 Px}
.sd-list b{color:#FF3D00}
.sd-list em{font-style:normal;font-size:7.5pt;color:#bbb}
"""

# divider lines, from the brand director's section system (brand/sections.md, 12/12); issue.md `line_<분류>` overrides
CAT_LINE = {
    '철학': '감정, 원형 같은 오래된 개념을 오늘의 자료로 읽은 글.',
    '문화': '공연, 음악, 창작이 만들어지고 유통되는 방식을 다룬 글.',
    '인터넷문화': '웹에서 퍼지고 사라지는 것들을 다룬 글.',
    '기획기사': '이 호를 위해 따로 기획한 글.',
    '문화정책': '정부와 기관의 문화 정책을 수치로 따진 글.',
    '지역': '전남광주를 중심으로 지역의 문화를 다룬 글.',
    '색인': '숫자로 본 호, 용어 사전, 읽을거리, 출처.',
}

# the contents list (17 rows, 2+ pages) sat in a fixed 217 mm flex box; the rows past the box were painted over the pages that follow
CSS += '.toc.R{height:auto;display:block}\n.toc.R li.ta1{break-inside:avoid}\n.toc.R .tsec{break-after:avoid}\n.toc.R .tocth{break-after:avoid}\n'
# opening essay: 18 entries on two pages (it was 3 + 15 and the second page cut off everything after entry 10)
CSS += '.op .oi{margin:0 0 4mm}\n.toc.R li.ta1{padding:3mm 0 2.6mm}\n.toc.R .tocth{margin:3mm 0 5mm}\n'
# colour grounds keep text well inside (adviser: columns and text too tight on tinted pages)
CSS += '.bhead .osum{grid-template-columns:18mm 1fr;gap:0 6mm}\n.bhead .odek,.bhead .osum p{max-width:none}\n'
CSS += '.c-list{width:64mm;font:7.4pt/1.45 Px;padding:4mm 5mm}\n.c-list li{margin:0 0 .9mm}\n'

# feature opener: Gwangju in x, years inside (adviser 12/12)
CSS += '.xmap{margin:0;font:3.267mm/.917 PxM;white-space:pre;color:#000}\n.xmap i{font-style:normal}\n.xmap .xb{color:#8c8c8c}\n.xmap .xz{color:#FF3D00}\n'
CSS += '.ridge{margin:0;font:2.7mm/.917 PxM;white-space:pre;color:#000}\n'

def quote_visual(quote, i, title):
    """Left page of an opener spread that has no drawing: the article's own cover line (or its research question), set large.
    No fixed height; it sits at the optical centre of the page so the spread keeps a visual on both sides."""
    q = re.sub(r'\s+', ' ', quote or '').strip()
    if not q: return ''
    size = 24 if len(q) < 60 else 17
    return (f'<div style="left:22mm;right:34mm;top:96mm;border-top:2.4pt solid {O}"></div>'
            f'<div style="left:22mm;right:34mm;top:104mm;font:400 {size}pt/1.65 Mj;word-break:keep-all">{esc(q)}</div>'
            f'<div class="ds-cap" style="left:22mm;bottom:15mm"><b style="color:{O}">{i:02d}</b> {esc(title)}</div>')
CSS += '.osum p+p{margin-top:2.2mm}\n'
