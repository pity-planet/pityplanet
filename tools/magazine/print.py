#!/usr/bin/env python3
"""Print edition builder for .webwobble.

Reads the same manuscripts as build.py (content/issues/NN/*.md, Korean text) and writes
  print/webwobble-NN.pdf         print file: 216x281 mm with 3 mm bleed (trim 210x275 mm, TrimBox set)
  print/webwobble-NN-screen.pdf  same pages cut to the trim size, for reading on screen
Usage: python3 tools/magazine/print.py [issue-number]
Needs: markdown fonttools brotli numpy pillow pypdf playwright (with chromium).
"""
import html, os, re, shutil, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build as B  # noqa: E402
import markdown  # noqa: E402
import printparts as P  # noqa: E402

ROOT = B.ROOT
SRC = os.path.join(HERE, 'fonts-src')
OUT = os.path.join(ROOT, 'print')
MM = 72 / 25.4
BLEED = 3
TXT_W = 174  # mm, text block width (inner 22, outer 20 incl. 3 mm bleed; v4.1)
esc = B.esc


# ------------------------------------------------------------------ text
ROMAN = '\u2160\u2161\u2162\u2163\u2164\u2165\u2166\u2167\u2168\u2169\u216A\u216B'


glue = B.glue


BREAK_H3 = set()  # headings the lint found stranded at a column end; they get a column break before them


def article_chapters(a):
    """Korean markdown -> list of chapters {n, roman, name, label, html}; every chapter starts a new page."""
    h = B.notes(B.rq(glue(markdown.markdown(B.gloss_pre(a['ko']), extensions=['sane_lists', 'tables']))), 'ko')
    # numbers are atomic: justification may not open gaps between their digits
    # (not inside <svg>: an HTML <span> there ends the svg for the parser and every shape after it is lost)
    _nb = lambda t: re.sub(r'>([^<>]+)<', lambda m: '>' + re.sub(r'(?<![\w.])(\d[\d.,~]*\d?%?)', r'<span class="nb">\1</span>', m.group(1)) + '<', t)
    h = ''.join(seg if seg.startswith('<svg') else _nb(seg) for seg in re.split(r'(<svg\b.*?</svg>)', h, flags=re.S))
    h = h.replace('<table>', '<div class="tw"><table>').replace('</table>', '</table></div>')
    h = B.space_cards(h)
    h = B.charts.extra(B.charts.reform(h, a['slug']), a['slug'])
    h = re.sub(r'(<p class="tcap"[^>]*>(?:(?!</p>).)*</p>)\s*(<div class="tw">(?:(?!</div>).)*</div>)', r'<div class="tfig">\1\2</div>', h, flags=re.S)
    # images: use the full-resolution original from content/print-originals/<issue>/ when present,
    # otherwise the web file that sits next to the issue's markdown
    d = CONTENT_DIR[0]
    hi = os.path.join(ROOT, 'content', 'print-originals', os.path.basename(d))
    def _img(m):
        src = m.group(2)
        path = os.path.join(hi, src)
        if not os.path.exists(path): path = os.path.join(d, src)
        return f'{m.group(1)}file://{path}"'
    h = re.sub(r'(<img [^>]*src=")(?!https?:|/|data:|file:)([^"]+)"', _img, h)
    h = re.sub(r'(<h3[^>]*>(?:(?!</h3>).)*</h3>)\s*(<div class="tfig">)', r'\2\1', h, flags=re.S)  # a subheading never sits alone above a full-width table
    if BREAK_H3:
        h = re.sub(r'<h3>(.*?)</h3>', lambda m: (f'<h3 style="break-before:page">{m.group(1)}</h3>' if re.sub(r'<[^>]+>', '', m.group(1)).strip()[:30] in BREAK_H3 else m.group(0)), h)
    parts = re.split(r'<h2>(.*?)</h2>', h, flags=re.S)
    pre = parts[0]
    kw = ''.join(re.findall(r'<p class="kw">.*?</p>', pre, flags=re.S))
    chs = []
    for k in range(1, len(parts), 2):
        t, body = parts[k], parts[k + 1]
        rm = re.match(r'([\u2160-\u216B])\.\s*(.*)', t, re.S)
        if rm:
            n = ord(rm.group(1)) - 0x215F
            chs.append(dict(n=n, roman=rm.group(1), name=rm.group(2).strip(), label=f'CHAPTER {n:02d}', html=body))
        else:
            chs.append(dict(n=0, roman='', name=t.strip(), label='REFERENCES' if '참고' in t else 'NOTES', html='<div class="refs">' + body + '</div>' if '참고' in t else body))
    if chs: chs[0]['html'] = kw + chs[0]['html']
    return chs


CONTENT_DIR = ['']


def ascii_print(cols, rows, seed, motif='', fill=''):
    """An ASCII drawing scaled to the text width (mono font advance is 0.5 em)."""
    fs = TXT_W / (cols * .5)  # mm per em
    blk = B.asciiart.art(motif, cols, rows, fill, seed) if motif and B.asciiart.has(motif) else B.ascii_block(cols, rows, seed)
    return f'<div class="asc" style="font-size:{fs:.3f}mm;height:{rows * .917 * fs:.2f}mm">{blk}</div>'


ART_ROWS = 24


def ascii_slice(a, n, total, i):
    """Chapter head strip: chapter n of total shows the n-th horizontal slice of the article's opener drawing,
    so the chapter heads, read in order, reassemble that drawing."""
    if not B.asciiart.has(a['slug']) or total < 1: return ''
    html_ = B.asciiart.art(a['slug'], 104, ART_ROWS, B.asciiart.words(a['fm'].get('tags', '')), 40 + i)
    lines = html.unescape(re.search(r'<pre[^>]*>(.*?)</pre>', html_, re.S).group(1)).split('\n')
    lines += [''] * (ART_ROWS - len(lines))
    step = -(-ART_ROWS // total)
    part = lines[(n - 1) * step:n * step] or ['']
    fs = TXT_W / (104 * .5)
    return f'<span class="cha" style="font-size:{fs:.3f}mm"><pre>{esc(chr(10).join(part))}</pre></span>'


def date_dots(s): return s.replace('-', '.')


def tags_p(tags):
    items = [t.strip() for t in (tags or '').split('/') if t.strip()]
    return '<p class="tg">' + ' <i>/</i> '.join(esc(t) for t in items) + '</p>' if items else ''


# ------------------------------------------------------------------ pages
def build_html(iss, pages):
    fm = iss['fm']; num = iss['num']
    theme = fm.get('theme_ko', ''); theme_en = fm.get('theme_en', '')
    date = fm.get('date', '')
    arts = iss['arts']
    FLOW = ' / '.join(B.g(a['fm'], 'cover', 'en') for a in arts if B.g(a['fm'], 'cover', 'en'))
    alltags = ' / '.join(a['fm'].get('tags', '') for a in arts if a['fm'].get('tags'))
    seen, tl = set(), []
    for t in alltags.split('/'):
        t = t.strip()
        if t and t not in seen: seen.add(t); tl.append(t)
    cover_tags = tags_p(' / '.join(tl[:48]))

    css_pages = ''
    toc = []
    ctx = dict(ascii=lambda a, motif, cols, rows, seed: ascii_fixed(a, motif, cols, rows, seed),
               cap=lambda slug: B.asciiart.CAPTIONS.get(slug, ('', ''))[1], chs=article_chapters)
    # sections in order of first appearance (front matter section_ko, else tag_ko)
    SEC_EN = {'특집': 'Feature', '연구': 'Research', '노트': 'Notes', '기고': 'Contribution', '제안': 'Proposal', '색인': 'Index', '기록': 'Record', '헛소리': 'Nonsense', '자료': 'Data'}
    kind_of = lambda a: a['fm'].get('kind') or {'기록': 'record', '노트': 'note', '특집': 'feature', '대화': 'interview', '인터뷰': 'interview', '헛소리': 'column'}.get(B.g(a['fm'], 'tag', 'ko'), '')
    def sec_of(a):
        if a['fm'].get('category_ko'):  # v4 flat plan: dividers and contents follow the subject category
            return (a['fm']['category_ko'], a['fm'].get('category_en') or a['fm']['category_ko'])
        k = a['fm'].get('section') or a['fm'].get('section_ko') or ('연구' if kind_of(a) == 'record' else B.g(a['fm'], 'tag', 'ko'))
        return (k, SEC_EN.get(k, B.g(a['fm'], 'tag', 'en')))
    sections = []
    for i, a in enumerate(arts, 1):
        k = sec_of(a)
        if not sections or sections[-1][0] != k: sections.append((k, []))
        sections[-1][1].append((i, a))
    units = {}
    for i, a in enumerate(arts, 1):
        f = a['fm']
        title = B.g(f, 'title', 'ko'); dek = B.g(f, 'dek', 'ko'); tag = B.g(f, 'tag', 'ko')
        ser = (f'<span class="ser">{esc(f["series_ko"])} · ' + (f'{f.get("series_no", "")}/{f["series_of"]}' if f.get('series_of') else f'{f.get("series_no", "")}회') + '</span>') if f.get('series_ko') else ''
        author = f.get('author', '').strip() or '에디터 @yhk'
        summ = f.get('summary_ko', '')
        chs = article_chapters(a)
        short = esc(title).replace('"', '')
        kind = kind_of(a)
        rec_l = rec_r = ''
        if kind in ('record', 'interview'):  # pages inside 연구 without a divider: tinted paper, an orange band at the outer edge
            lab_ = '기록 · RECORD' if kind == 'record' else '대화 · CONVERSATION'
            rec_l = f'background:#FFF0EA;@left-middle{{content:"{lab_}";writing-mode:vertical-rl;text-align:center;background:#FF3D00;color:#fff;font:700 8pt Px;width:8mm;margin-left:0;margin-right:12mm}}'
            rec_r = f'background:#FFF0EA;@right-middle{{content:"{lab_}";writing-mode:vertical-rl;text-align:center;background:#FF3D00;color:#fff;font:700 8pt Px;width:8mm;margin-left:12mm}}'
        if kind == 'column':  # the closing column: light writing on the spot colour
            rec_l = rec_r = 'background:#FF3D00;'
        css_pages += f"""
@page a{i}:left{{margin:26mm 22mm 30mm 20mm;{rec_l}@bottom-left{{content:counter(page);font:700 10pt Px;color:#FF3D00}}}}
@page a{i}:right{{margin:26mm 20mm 30mm 22mm;{rec_r}@top-right{{content:"{short}";font:8.25pt Px;color:#000;vertical-align:bottom;padding-bottom:3mm}}@bottom-right{{content:counter(page);font:700 10pt Px;color:#FF3D00}}}}
"""
        sect = ''
        nrom = sum(1 for c in chs if c['roman'])
        major = B.major_chapters(markdown.markdown(a['ko'], extensions=['sane_lists', 'tables'])) if not os.environ.get('WW_ALLCARDS') else set(range(1, 13))
        order = sorted(major)
        for k, c in enumerate(chs, 1):
            num_html = f'<span class="num">{c["roman"]}</span>' if c['roman'] else ''
            lab = f'{c["label"]} / {nrom:02d}' if c['roman'] else c['label']
            big = c['roman'] and c['n'] in major
            strip = ''  # ascii appears once per issue (article 02 opener); chapter cards are type only
            brk = ' brk' if (i, k) in BRK else ''
            sect += f"""<h2 class="ch{'' if c['roman'] else ' plain'}{'' if big or not c['roman'] else ' compact'}{brk}"><span class="cl">{lab}</span>{num_html}<span class="cht">{c["name"]}</span>{strip}</h2>{c["html"]}"""
        sect = sect.replace('<blockquote>', '<blockquote class="wide">', 1)  # one excerpt per article runs across both columns
        nhead = ''
        if kind in ('record', 'interview', 'column'):
            lab_ = {'record': '기록 · RECORD', 'interview': '대화 · CONVERSATION', 'column': esc(tag)}[kind]
            nhead = (f'<header class="bhead {kind}"><div class="bh-lab">{lab_}</div><div class="bh-mid">{ser}<h1>{esc(title)}</h1><p class="odek">{esc(dek)}</p>'
                     f'<p class="oby">{num}호 · {esc(author)} · ARTICLE {i:02d}</p></div>'
                     f'<div class="osum"><span class="slab">요약</span>{''.join('<p>' + esc(x) + '</p>' for x in B.sum_paras(summ))}</div></header>')
        if kind == 'note':
            nhead = (f'<header class="nhead"><div class="otop"><span class="olab">ARTICLE {i:02d}</span><span class="otag">{esc(tag)}</span></div>'
                     f'{ser}<h1>{esc(title)}</h1><p class="odek">{esc(dek)}</p><p class="oby">{date_dots(f.get("date", date))} · {num}호 · {esc(tag)} · {esc(author)}</p>'
                     f'<div class="osum"><span class="slab">요약</span>{''.join('<p>' + esc(x) + '</p>' for x in B.sum_paras(summ))}</div></header>')
        sect = f'<section class="abody{" L note" if kind in ("note", "record", "interview", "column") else ""}{" k-" + (kind or "article")}{" g1" if f.get("grid") == "1" else ""}" style="page:a{i}"{f' data-fill="{i - 1}"' if kind in ("note", "record", "interview", "column") else ""}>{nhead}{endmark(sect, i)}</section>'
        ql = re.search(r'<blockquote[^>]*>(.*?)</blockquote>', sect, re.S)
        quote = re.sub(r'<[^>]+>', '', ql.group(1)).strip() if ql else B.g(f, 'cover', 'ko')
        q_r = ''
        if a['slug'] == 'archetypes-zeitgeist-ai':
            mq = re.search(r'^1\.\s*(.+\?)\s*$', a['ko'], re.M)
            if mq: q_r = f'<p class="q">{esc(mq.group(1))}</p><p class="qsrc">연구 질문 1</p>'
        vis_r = P.spread_visual(a['slug'], a, i, 'R', ctx)
        mid = (q_r + f'<div class="dr-mid">{ser}<h1 style="font-size:20pt">{esc(title)}</h1><p class="oby">{date_dots(f.get("date", date))} · {num}호 · {esc(tag)} · {esc(author)}</p></div>') if q_r else f"""
    <div class="dr-mid">{ser}<h1>{esc(title)}</h1><p class="odek">{esc(dek)}</p>
    <p class="oby">{date_dots(f.get("date", date))} · {num}호 · {esc(tag)} · {esc(author)}</p>
    <div class="osum" style="margin-top:8mm"><span class="slab">요약</span>{''.join('<p>' + esc(x) + '</p>' for x in B.sum_paras(summ))}</div></div>"""
        if q_r:
            mid += f'<div class="osum" style="margin-top:6mm"><span class="slab">요약</span>{''.join('<p>' + esc(x) + '</p>' for x in B.sum_paras(summ))}</div>'
        dob = f"""
<section class="full L dob" data-fill="{i - 1}">{P.spread_visual(a['slug'], a, i, 'L', ctx) or P.quote_visual(quote, i, title)}</section>
<section class="full opener-r">{vis_r}<div class="dr"><div class="otop"><span class="olab">ARTICLE {i:02d}</span><span class="otag">{esc(tag)}</span></div>{mid}</div></section>"""
        endp = ''
        if i in FILL:  # article would end on an even page: its drawing, whole, closes it on the odd page
            endp = f"""<section class="full"><div class="ep r"><p class="ds-src" style="margin:0 0 3mm">{i:02d} · {esc(title)}</p></div></section>"""
        if kind in ('note', 'record', 'interview', 'column'): dob = ''
        units[i] = dict(form=B.g(f, 'tag', 'ko') if not f.get('section') else f['section'], html=dob + sect + endp, quote=quote, title=title, dek=dek, author=author, summ=summ, chs=chs)
        rows = ''.join(f'<li><span class="cn">{c["roman"] or "·"}</span><span class="cname">{c["name"]}</span><span class="cpg">{pages.get((i, k), "00")}</span></li>' for k, c in enumerate(chs, 1))
        toc.append((i, f'<li class="ta1"><div class="trow"><span class="tn">{i:02d}</span><div class="tt">{ser}<b>{esc(title)}</b><em>{esc(dek)}</em><span class="ta">{esc(tag)} · {esc(author)}</span></div><span class="tp">{pages.get(("dob", i), "00")}</span></div></li>', rows))

    # ---- front matter (flat plan pages 1-12)
    cover_list = ''.join(f'<li><b>{k:02d}</b>{esc(B.g(a["fm"], "title", "ko"))}</li>' for k, a in enumerate(arts, 1))
    front = f"""
<section class="full cover">
  <div class="c-issue"><b>ISSUE {num}</b><span>{esc(date)}</span></div>
  <div class="c-logo"><img src="logo_reverse.svg" alt=".webwobble"></div>
  <div class="c-theme"><b>{esc(theme)}</b><span>{esc(theme_en).upper()}</span></div>
  <div class="c-tags">{cover_tags}</div>
  <ul class="c-list">{cover_list}</ul>
</section>
<section class="full blank"></section>
<section class="full"><div class="ht-logo"><img src="logo_color.svg" alt=".webwobble"></div></section>
<section class="full"><img class="fr-img" src="frontis.png" alt=""></section>
<section class="full"><div class="tp-logo"><img src="logo_color.svg" alt=".webwobble"></div><div class="tp-no">{num}</div>
  <div class="tp-theme">{esc(theme)}<span>{esc(theme_en).upper()}</span></div><div class="tp-date">{esc(fm.get("date_full_ko", date))}</div></section>
<section class="full"><div class="imp"><h2>판권</h2><dl>
  <dt>제호</dt><dd>.webwobble (닷웹워블)</dd><dt>호수</dt><dd>{num}호 「{esc(theme)}」</dd><dt>발행일</dt><dd>{esc(fm.get("date_full_ko", date))}</dd>
  <dt>발행·편집</dt><dd>에디터 @yhk</dd><dt>판형</dt><dd>210 × 275 mm</dd><dt>누리집</dt><dd>pity-planet.github.io/pityplanet</dd>
  <dt>저작권</dt><dd>각 글의 저작권은 필자에게 있다. 이 인쇄판은 같은 호의 누리집 판과 같은 원고로 만든다.</dd>
  <dt>도판</dt><dd>도판의 출처와 라이선스는 권말 「도판·자료 출처」에 적었다.</dd></dl></div></section>
<section class="toc R"><div class="tochd"><span>CONTENTS</span><b>차례</b></div><p class="tocth">{num}호 · {esc(theme)}</p>
  {"".join(f'<p class="tsec"><b>{esc(sk[0])}</b> {esc(sk[1]).upper()}</p><ol>' + "".join(t for j, t, _ in toc if j in [x for x, _ in sa]) + '</ol>' for sk, sa in sections)}
</section>
<section class="toc toc2"><div class="tochd"><span>CHAPTERS</span><b>글의 구성</b></div>
  <div class="tch2">{"".join(f'<div class="tc2"><p><b>{j:02d}</b> {esc(units[j]["title"])}</p><ol class="tch">{r}</ol></div>' for j, _, r in toc)}</div>
</section>
<section class="full"><div class="pd-theme">{esc(theme)}</div><div class="pd-line">{esc(theme_en).upper()}</div><div class="pd-no">ISSUE {num}</div></section>
<section class="full"><div class="pl"><h2>기획 · 이번 호의 주제어</h2><p class="pt">주제어 교차표</p>{keyword_matrix(arts)}
  <p class="pn">각 글의 주제어(태그)에서 두 글 이상에 나오는 말만 골랐다. 주황 점은 그 글의 주제어라는 뜻이다.</p></div></section>
<section class="full"><div class="op r"><h2>여는 글 · 이번 호의 글</h2>{"".join(f'<div class="oi"><b><span>{j:02d}</span>{esc(units[j]["title"])}</b><p>{esc(first_sentences(units[j]["summ"], 2))}</p></div>' for j in range(1, (len(arts) + 1) // 2 + 1) if j in units)}</div></section>
<section class="full"><div class="op"><h2>여는 글 · 이번 호의 글</h2>{"".join(f'<div class="oi"><b><span>{j:02d}</span>{esc(units[j]["title"])}</b><p>{esc(first_sentences(units[j]["summ"], 2))}</p></div>' for j in range((len(arts) + 1) // 2 + 1, len(arts) + 1) if j in units)}</div></section>
"""
    # ---- sections
    mid_html = tail_html = ''
    ndiv = sum(1 for s_ in sections if s_[0][0] not in NODIV)
    for si, (sk, sa) in enumerate(sections):
        if sk[0] in NODIV:  # the closing column comes after the index, just before the colophon
            tail_html += ''.join(units[j]['html'] for j, _ in sa); continue
        mid_html += divider(si + 1, ndiv, sk, [(j, units[j]['title'], units[j]['form']) for j, _ in sa], fm.get('line_' + sk[0], '') or P.CAT_LINE.get(sk[0], ''))
        for j, a in sa: mid_html += units[j]['html']
        if si < len(sections) - 1 and sections[si + 1][0][0] not in NODIV:
            mid_html += f"""<section class="full L"><div class="xp"><h2>{esc(sk[0])} · 발췌</h2>{"".join(f'<div class="xi"><blockquote>{esc(units[j]["quote"])}</blockquote><p><b>{j:02d}</b>{esc(units[j]["title"])}</p></div>' for j, _ in sa)}</div></section>"""

    # ---- back matter
    figs = figure_list(arts, pages)
    back = f"""
{divider(None, ndiv, ('색인', 'Index'), [(None, '필자·기고자', ''), (None, '도판·자료 출처', ''), (None, '그림·표 목록', ''), (None, '주제어 색인', '')], fm.get('line_색인', '') or P.CAT_LINE['색인'])}
<section class="bmf L"><div class="bm"><h2><small>CONTRIBUTORS</small>필자·기고자</h2>
  {"".join(f'<p class="who">{esc(w)}</p><ul>' + "".join(f'<li><b>{j:02d}</b><span>{esc(units[j]["title"])}</span><span>{pages.get(("dob", j), "")}</span></li>' for j in range(1, len(arts) + 1) if units[j]["author"] == w) + '</ul>' for w in dict.fromkeys(u["author"] for u in units.values()))}</div></section>
<section class="bmf"><div class="bm"><h2><small>CREDITS</small>도판·자료 출처</h2><ul class="cr">{credits()}</ul></div></section>
<section class="bmf"><div class="bm"><h2><small>FIGURES AND TABLES</small>그림·표 목록</h2><ul>{figs}</ul></div></section>
<section class="bmf"><div class="bm"><h2><small>INDEX</small>주제어 색인</h2><div class="ix">{"".join(f'<div><b>{esc(k)}</b><span>{", ".join(str(x) for x in v)}</span></div>' for k, v in INDEX)}</div></div></section>
{tail_html}
{''.join('<section class="full blank"></section>' for _ in range(PAD[0]))}
<section class="bmf colo"><div class="bm"><h2><small>COLOPHON</small>콜로폰</h2><dl>
    <dt>판형</dt><dd>210 × 275 mm, 재단선 밖 3 mm 도련 포함 216 × 281 mm. 무선철.</dd>
    <dt>색</dt><dd>검정과 별색 주황(#FF3D00) 2도.</dd>
    <dt>글꼴</dt><dd>제호와 표제는 갈무리11(SIL OFL 1.1)과 Unbounded(SIL OFL 1.1), 본문은 조선일보명조(© 조선일보, 개인과 기업에 무료 제공)와 Source Serif 4(SIL OFL 1.1)로 짠다.</dd>
    <dt>그림</dt><dd><ul>{"".join(f"<li>{i:02d} {esc(B.asciiart.CAPTIONS[a['slug']][1])}</li>" for i, a in enumerate(arts, 1) if a['slug'] in B.asciiart.CAPTIONS and a['slug'] == 'archetypes-zeitgeist-ai')}</ul></dd>
    <dt>제작</dt><dd>누리집 판과 인쇄판을 같은 원고에서 만든다.</dd>
    <dt>콜로폰</dt><dd>{num}호, {esc(fm.get("date_full_ko", date))}</dd>
  </dl></div></section>
<section class="full blank"></section>
<section class="full back">
  <div class="b-logo"><img src="logo_reverse.svg" alt=".webwobble"></div>
  <div class="b-url">pity-planet.github.io/pityplanet</div>
  {ascii_print(104, 14, 99, 'flow', FLOW)}
</section>
"""
    css = CSS.replace('/*ARTPAGES*/', css_pages) + P.CSS
    doc = front + mid_html + back
    # parity: every section that must open on a left (even) or right (odd) page carries a marker; a pass that finds it
    # on the wrong side adds the article end page in front of it (opener spreads) or a blank leaf (everything else)
    cnt = [0]
    def _mark(m):
        cnt[0] += 1; n = cnt[0]; side = m.group(2)
        mf = re.search(r'data-fill="(\d+)"', m.group(0)); MARKS[n] = int(mf.group(1)) if mf else 0
        pre = '<section class="full blank"></section>' if n in BLANKS else ''
        return f'{pre}{m.group(0)}<span class="mk">PG{n:03d}{side}</span>'
    doc = re.sub(r'<section class="(full|bmf|toc|abody)[^"]*?\b([LR])\b[^"]*"[^>]*>', _mark, doc)
    # full-bleed pages are rendered in a document of their own (Chrome shrinks them when they share a document with
    # pages of other margins); the main document keeps a placeholder page with the same text for page finding
    FULLS[:] = []
    def _ph(m):
        FULLS.append(m.group(0))
        txt = re.sub(r'<[^>]+>', ' ', m.group(0))
        return f'<section class="full ph"><div class="phx">FULL{len(FULLS):03d} {txt}</div></section>'
    doc = re.sub(r'<section class="full[^"]*"[^>]*>.*?</section>', _ph, doc, flags=re.S)
    head_ = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>.webwobble {num}호</title><style>{css}</style></head><body>"""
    FULLS.insert(0, head_)
    return f"""{head_}
{doc}
</body></html>"""


CSS = r'''
@font-face{font-family:Px;src:url(fonts/Galmuri11.woff2);font-weight:400}
@font-face{font-family:Px;src:url(fonts/Galmuri11Bold.woff2);font-weight:700}
@font-face{font-family:PxM;src:url(fonts/GalmuriMono11.woff2)}
@font-face{font-family:Mj;src:url(fonts/ChosunilboMyeongjo.woff2)}
@font-face{font-family:Ser;src:url(fonts/SourceSerif4.woff2);font-weight:300 700}
@font-face{font-family:Ser;src:url(fonts/SourceSerif4Italic.woff2);font-weight:300 700;font-style:italic}
@font-face{font-family:Unb;src:url(fonts/Unbounded.woff2);font-weight:200 900}
@page{size:216mm 281mm;margin:0}
@page cover{margin:0}
@page back{margin:0}
@page toc:left{margin:26mm 22mm 30mm 20mm;@bottom-left{content:counter(page);font:700 10pt Px;color:#FF3D00}}
@page toc:right{margin:26mm 20mm 30mm 22mm;@bottom-right{content:counter(page);font:700 10pt Px;color:#FF3D00}}
@page opener:left{margin:26mm 22mm 30mm 20mm}
@page opener:right{margin:26mm 20mm 30mm 22mm}
@page colo:left{margin:26mm 22mm 30mm 20mm;@bottom-left{content:counter(page);font:700 10pt Px;color:#FF3D00}}
@page colo:right{margin:26mm 20mm 30mm 22mm;@bottom-right{content:counter(page);font:700 10pt Px;color:#FF3D00}}
/*ARTPAGES*/
*{box-sizing:border-box}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;color:#000;font:9.2pt/1.78 Ser,Mj,serif}
section{display:block}
i{font-style:normal}
.o{color:#FF3D00}

/* ---- cover */
.cover{page:cover;position:relative;width:216mm;height:281mm;background:#0b0b0b url(cover.png) center/cover no-repeat;overflow:hidden;break-after:page}
.cover>*{position:absolute}
.c-issue{left:15mm;top:15mm;background:#000;color:#F7F3EA;padding:3.2mm 4mm 3.4mm;font:700 15pt/1.3 Px;display:flex;gap:6mm;align-items:baseline}
.c-issue span{font:400 11pt Px}
.c-logo{left:15mm;right:15mm;top:42mm;background:#000;padding:8mm 7mm 8mm}
.c-logo img{display:block;width:100%;height:auto}
.c-theme{left:15mm;bottom:78mm;background:#F7F3EA;color:#000;padding:5mm 7mm 6mm}
.c-theme b{display:block;font:700 46pt/1.1 Px}
.c-theme span{display:block;font:700 11pt/1.2 Px;margin-top:3mm;letter-spacing:.04em}
.c-tags{left:15mm;width:104mm;bottom:15mm;background:#000;color:#F7F3EA;padding:4mm 4.5mm}
.c-tags .tg{margin:0;font:6.6pt/1.6 Px;color:#F7F3EA;word-break:break-all}
.c-tags .tg i{color:#FF3D00}
.c-list{right:15mm;bottom:15mm;width:70mm;margin:0;padding:3.5mm 4mm;list-style:none;background:#F7F3EA;color:#000;font:8.25pt/1.55 Px}
.c-list li{display:flex;gap:3mm;margin:0 0 1.4mm}
.c-list b{flex:none;color:#000}

/* ---- toc */
.toc{page:toc;break-before:page;break-after:page;height:217mm;display:flex;flex-direction:column}
.tochd{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2pt solid #000;padding-bottom:3mm}
.tochd span{font:8.25pt Px}
.tochd b{font:700 42pt/1 Px}
.tocth{font:700 11pt Px;margin:4mm 0 8mm}
.toc ol{list-style:none;margin:0;padding:0}
.toc li.ta1{padding:4.2mm 0 3.6mm;border-top:.6pt solid #000}
.toc li.ta1:last-child{border-bottom:.6pt solid #000}
.trow{display:grid;grid-template-columns:16mm 1fr 14mm;gap:0 3mm;align-items:start}
.tch{columns:2;column-gap:9mm;margin:3mm 0 0 19mm;font:8.25pt/1.5 Px}
.tch li{display:flex;gap:2mm;padding:0;border:0;margin:0 0 .8mm;break-inside:avoid}
.cn{width:6mm;flex:none;font-weight:700}
.cname{flex:1}
.cpg{font-weight:700}
.tn{font:700 22pt/1 Px}
.tt b{display:block;font:700 14pt/1.35 Px}
.tt em{display:block;font:10pt/1.6 Mj;margin:2mm 0 2mm}
.ta{font:8.25pt Px}
.tp{font:700 22pt/1 Px;text-align:right}
.toc .asc{margin-top:auto}

/* ascii */
.acap{font:7.5pt/1.5 Px;color:#000;margin:1.5mm 0 0}
.asc{position:relative;width:164mm;overflow:hidden}
.asc pre{margin:0;font-family:PxM;line-height:.917;white-space:pre;color:#000}
.asc svg{position:absolute;left:0;top:0;width:100%;height:100%}
.asc polyline{fill:none;stroke:#000;stroke-width:1.2;vector-effect:non-scaling-stroke}

/* ---- opener */
.opener{page:opener;break-before:page;break-after:page;height:217mm;display:flex;flex-direction:column;justify-content:space-between}
.otop{display:flex;justify-content:space-between;border-bottom:2pt solid #000;padding-bottom:2.5mm;font:700 11pt Px}
.otag{background:#000;color:#F7F3EA;padding:.8mm 3mm}
.omid h1{font:700 33pt/1.2 Px;margin:0 0 6mm;letter-spacing:-.01em;word-break:keep-all;text-wrap:balance}
.odek{font:12.5pt/1.65 Mj;margin:0 0 5mm}
.oby{font:8.25pt Px;margin:0}
.osum{border-top:2pt solid #000;border-bottom:.6pt solid #000;padding:4mm 0 4.5mm;display:grid;grid-template-columns:20mm 1fr;gap:0 5mm}
.slab{font:700 11pt Px}
.osum p{margin:0;font:10pt/1.8 Mj;text-align:justify}
.osum p,.odek,.dek{text-wrap:pretty}
.opener .tg,.tg{margin:0;font:6.6pt/1.65 Px;word-break:break-all}
.tg i{color:#000;font-weight:700}

/* ---- body */
.abody{break-before:page;columns:2;column-gap:9mm;orphans:3;widows:3;word-break:normal;line-break:strict;overflow-wrap:break-word}
.abody p{margin:0 0 .55em;text-align:left;hyphens:manual;text-wrap:pretty;orphans:3;widows:3}
.abody strong,.osum strong{font-weight:400;-webkit-text-stroke:.045em currentColor;paint-order:stroke fill}
.abody li{orphans:3;widows:3;text-wrap:pretty}
.abody h3,.abody h4,.tcap,figure.chart figcaption{break-after:avoid;break-inside:avoid;text-wrap:balance}
.abody h3+p,.abody h4+p,.abody h3+ul,.abody h3+ol{break-before:avoid}
.abody p.src,.abody figcaption{orphans:2;widows:2}
.abody p.kw{column-span:all;font:8.25pt/1.7 Px;margin:0 0 5mm;border-bottom:.6pt solid #000;padding-bottom:3mm}
.abody p.kw>span:first-child{font-weight:700;margin-right:3mm}
.abody h2.ch:first-child{margin-top:0}
.abody h2.ch.brk{break-before:page;margin-top:0}
.abody h2.ch{column-span:all;position:relative;display:flex;align-items:center;gap:7mm;margin:10mm 0 6mm;padding:0;background:#000;color:#F7F3EA;min-height:30mm;break-inside:avoid}
.ch .cl{position:absolute;left:5mm;top:3.2mm;font:700 8.25pt/1 Px;letter-spacing:.06em}
.ch .num{flex:none;width:32mm;text-align:center;font:700 48pt/1 Px;padding:7mm 0 2.5mm;border-right:1.4pt solid #F7F3EA}
.ch .cht{font:700 24pt/1.25 Px;padding:6mm 6mm 3mm 0;text-wrap:balance}
.ch.plain .cht{padding-left:6mm}
.abody h2.ch{flex-wrap:wrap;background:none;color:#000;border-top:2.4pt solid #000;min-height:0}
.ch .cl{position:static;order:0;flex:0 0 100%;padding:1.6mm 0 0;font:700 7.5pt/1 Px;letter-spacing:.06em;color:#000}
.ch .num{order:1;width:30mm;height:26mm;display:flex;align-items:center;justify-content:center;padding:0;margin:2mm 0 0;background:#000;color:#fff;border:0;font:700 44pt/1 Px}
.ch .cht{order:2;flex:1;padding:3mm 0 0;font:700 22pt/1.22 Px;color:#000}
.ch.plain .cht{padding-left:0}
.ch .cha{order:3;flex:0 0 100%;display:block;margin:2.4mm 0 0;padding:1.2mm 0 1.6mm;border-top:.5pt solid #000;border-bottom:.5pt solid #000;overflow:hidden}
.ch .cha pre{margin:0;font-family:PxM;font-size:1em;line-height:.917;white-space:pre;color:#000}
.abody h3{font:700 10.4pt/1.45 Px;margin:1.5em 0 .55em;padding-top:1.8mm;border-top:.7pt solid #000;break-after:avoid;break-inside:avoid;page-break-after:avoid}
.abody h3:first-of-type{margin-top:.2em}
.abody h4{font:700 9.2pt/1.5 Px;margin:1.3em 0 .4em;break-after:avoid;break-inside:avoid;page-break-after:avoid}
.opull{margin:0;border:0;padding:3mm 0 3mm 0;font:700 15pt/1.5 Px;text-wrap:balance}
.ocap{margin:0;font:8.25pt Px}
.omid{margin-bottom:2mm}
.abody h4{font:700 9.4pt/1.5 Mj;margin:1em 0 .4em;break-after:avoid}
.abody strong,.abody b{font-weight:700}
.abody em{font-style:italic}
.abody ul,.abody ol{margin:0 0 .6em;padding-left:1.4em}
.abody li{margin:0 0 .25em;text-align:left}
.abody blockquote{margin:1em 0;padding:.2em 0 .2em 3.5mm;border-left:2.4pt solid #000;font:10.2pt/1.75 Mj;break-inside:avoid}
.abody blockquote p{margin:0;text-align:left}
.abody a{color:#000;text-decoration:none}
.abody img{max-width:100%;break-inside:avoid}
.abody hr{border:0;border-top:.5pt solid #000;margin:1em 0}
.refs{font-size:7.6pt;line-height:1.55;overflow-wrap:anywhere}
.refs p,.refs li{text-align:left;padding-left:1.2em;text-indent:-1.2em;margin-bottom:.35em}
.refs ol,.refs ul{list-style:none;padding:0;counter-reset:r}
.refs ol>li{counter-increment:r}
.refs ol>li:before{content:counter(r) '.';display:inline-block;width:7mm;margin-left:-7mm;white-space:nowrap;font:700 7.2pt Px;color:#FF3D00}
.refs ol>li{padding-left:7mm;text-indent:0}
.nb{white-space:nowrap}
.fnb{display:none}
sup.fn{font:700 6.4pt/0 Px;vertical-align:super;color:#FF3D00}
sup.fn a{color:#FF3D00;text-decoration:none}
sup.fn+sup.fn:before{content:','}
figure.video{break-inside:avoid;margin:3mm 0 4mm;padding:2mm 0;border-top:1.4pt solid #000;border-bottom:.5pt solid #000}
figure.video .vbox{display:none}
figure.video figcaption{font:8.4pt/1.6 Mj;overflow-wrap:anywhere}
figure.video figcaption b{font:700 8.25pt Px;margin-right:2mm}
aside.term{break-inside:avoid;margin:3mm 0 4mm;padding:2mm 0 2.4mm;border-top:1.4pt solid #000;border-bottom:.5pt solid #000;font:8.4pt/1.6 Mj}
aside.term b{display:block;font:700 8.25pt Px;margin-bottom:1mm}

/* tables */
.tfig{column-span:all;break-inside:avoid;page-break-inside:avoid;margin:3mm 0 5mm}
.tcap{font:700 8.25pt/1.5 Px;margin:0 0 2mm;text-align:left!important;break-after:avoid}
.tcap b{margin-right:2mm}
.tw{width:100%}
.tw table{width:100%;border-collapse:collapse;font:7.7pt/1.5 Mj}
.tw th{font:700 7.7pt/1.4 Px;text-align:left;vertical-align:bottom;padding:1.4mm 2mm 1.4mm 0;border-top:1.4pt solid #000;border-bottom:.7pt solid #000}
.tw td{padding:1.3mm 2mm 1.3mm 0;vertical-align:top;border-bottom:.3pt solid #000;text-align:left}
.tw thead{display:table-header-group}
.tw tr{break-inside:avoid}
.tw tr:last-child td{border-bottom:1pt solid #000}

/* figures: black-and-white safe (patterns, not colours) */
figure.chart{margin:1.2em 0;padding:2.4mm 0 2.4mm;border-top:1.4pt solid #000;border-bottom:.6pt solid #000;break-inside:avoid;page-break-inside:avoid}
figure.chart figcaption{font:700 8.25pt/1.5 Px;margin:0 0 3mm;text-align:left}
figure.chart figcaption b{margin-right:2mm}
figure.chart .src{font:6.9pt/1.55 Mj;margin:3mm 0 0;text-align:left}
figure.pic img{display:block;margin:0 auto 3mm;max-width:100%;max-height:100mm;width:auto;height:auto}
.hatch,.c2,.c3,.c4,.bt i{-webkit-print-color-adjust:exact}
.stk{display:flex;height:6mm;gap:.5mm;border:.5pt solid #000}
.stk span{display:block;min-width:.6mm;height:100%}
.c1{background:#000}
.c2{background:repeating-linear-gradient(45deg,#000 0 .3mm,#fff .3mm .9mm)}
.c3{background:#888}
.c4{background:#fff;box-shadow:inset 0 0 0 .4pt #000}
.lg{list-style:none;margin:2.6mm 0 0;padding:0;font:7.7pt/1.4 Px;display:grid;gap:1.2mm}
.lg li{display:flex;align-items:center;gap:2mm;margin:0;padding:0;text-align:left}
.lg i{width:3.2mm;height:3.2mm;flex:none;border:.5pt solid #000}
.lg b{margin-left:auto}
.bars{display:grid;gap:1.6mm}
.br{display:grid;grid-template-columns:23mm 1fr 8mm;gap:2mm;align-items:center;font:7.7pt/1.3 Px}
.br .bl{overflow-wrap:anywhere}
.br .bt{height:3.6mm;border-left:.5pt solid #000;background:repeating-linear-gradient(90deg,transparent 0 calc(25% - .3pt),#000 calc(25% - .3pt) 25%) ;background-size:100% 100%;position:relative}
.br .bt{background:none;border-bottom:.3pt solid #000}
.br .bt i{display:block;height:100%;background:repeating-linear-gradient(45deg,#000 0 .3mm,#fff .3mm .85mm);outline:.5pt solid #000;outline-offset:-.25pt}
.br.hi .bt i{background:#000}
.br b{text-align:right;font-weight:700}

/* ---- colophon */
.colo{page:colo;break-before:page;height:217mm;display:flex;flex-direction:column;justify-content:flex-end}
.colo h2{font:700 24pt/1 Px;margin:0 0 6mm;border-bottom:2pt solid #000;padding-bottom:3mm}
.colo dl{display:grid;grid-template-columns:22mm 1fr;gap:3.2mm 5mm;margin:0;font:9pt/1.7 Mj}
.colo dt{font:700 8.25pt/1.9 Px}
.colo dd{margin:0}
.colo ul{margin:0;padding:0;list-style:none}

/* ---- back cover */
.back{page:back;break-before:page;position:relative;width:216mm;height:281mm;background:#000;color:#F7F3EA;overflow:hidden}
.back>*{position:absolute}
.b-logo{left:27mm;top:100mm;width:120mm}
.b-logo img{display:block;width:100%;height:auto}
.b-url{left:27mm;top:128mm;font:9.9pt Px}
.back .asc{left:26mm;bottom:30mm;width:164mm}
.back .asc pre{color:#F7F3EA}
.back .asc polyline{stroke:#FF3D00}

/* ================= 2-colour system (K + spot orange #FF3D00) =================
   Orange is used for: chapter numerals and labels, page numbers, article numbers (opener, contents),
   figure/table numbers, the single highlighted series in a chart, the rule above a table, pull quotes.
   Orange is never used for: body text, references, captions' text, running heads, large flat areas
   (except the cover), links. Tints: orange 100 / 35, black 100 / 45 / 15. */
:root{--o:#FF3D00;--o35:#FFC2AD;--k45:#8C8C8C;--k15:#D9D9D9}
body{font:9.2pt/1.8 Ser,Mj,serif}
.abody p,.abody li{text-justify:inter-word}
.abody{column-gap:10mm}
.abody p{margin:0 0 .6em}
/* chapter head: 16 mm of air before, orange numeral, black name, slice of the opener drawing */
.abody h2.ch{margin:16mm 0 8mm;border-top:0;padding-top:0;gap:0 6mm;align-items:flex-end}
.abody h2.ch:first-child{margin-top:4mm}
/* chapters run on; a head that lands low moves to the next page (low_heads) */
.abody h2.ch:first-child{break-before:auto;margin-top:4mm}
.abody h2.ch + p, .abody h2.ch + .asc{break-before:avoid}
.ch .cl{color:var(--o);font:700 7.5pt/1 Px;letter-spacing:.08em;padding:0 0 3mm;border-bottom:.5pt solid #000}
.ch .num{background:none;color:var(--o);width:auto;min-width:22mm;height:auto;justify-content:flex-start;margin:5mm 0 0;font:700 64pt/.8 Px}
.ch .cht{font:700 21pt/1.25 Px;padding:0 0 1mm}
.ch .cha{margin-top:5mm;border-top:0;border-bottom:.5pt solid #000;padding:0 0 2mm}
.ch .cha pre{color:#000}
.ch.plain .cl{color:#000}
.abody h3{font:700 10pt/1.5 Px;border-top:.5pt solid #000;padding-top:2mm;margin:1.8em 0 .6em}
/* body quotes are the author's questions: orange bar, larger serif */
.abody p.gloss{font:8pt/1.65 Px;margin:-.2em 0 .7em;padding-left:3mm;text-indent:-3mm}
.abody p.gloss b{margin-right:1.2mm}
.abody .gm,.abody sup.gref{color:var(--o);font-weight:700}
.abody sup.gref{font-size:.8em;vertical-align:baseline;position:relative;top:-.1em}
.abody blockquote.rq{border-left:0;padding:3.2mm 0 3.6mm;margin:1.6em 0;border-top:1.6pt solid var(--o);border-bottom:.6pt solid #000;font:700 11pt/1.6 Px;break-inside:avoid;column-span:none}
.abody blockquote.rq:before{content:'\2192';display:block;color:var(--o);font:700 13pt/1 Px;margin-bottom:1.6mm}
.abody blockquote{border-left:2pt solid var(--o);padding:.1em 0 .1em 4mm;margin:1.2em 0;font:10.6pt/1.7 Mj}
/* series sticker (adviser 12/13), same as the web */
.ser{display:inline-block;margin:0 0 2.2mm;padding:1.1mm 2mm .9mm;background:var(--o);color:#F7F3EA;font:700 8.5pt/1.25 Px;transform:rotate(-1.6deg);transform-origin:left center;box-shadow:.6mm .6mm 0 #0B0B0B}
.tt .ser{font-size:6.5pt;margin:0 0 1mm;padding:.7mm 1.4mm .5mm;display:table}
/* opener: wide air on top, drawing, title */
.opener{justify-content:flex-start}
.otop{border-bottom:0;padding-bottom:0;margin-bottom:22mm;font:700 9pt Px}
.olab{color:var(--o)}
.otag{background:none;color:#000;padding:0;border-bottom:.5pt solid #000}
.opener .asc{margin-bottom:2mm}
.acap{font:6.8pt/1.55 Px;color:#000;margin:2mm 0 12mm;max-width:110mm}
.omid h1{font:700 36pt/1.18 Px;margin:0 0 5mm}
.odek{font:12pt/1.7 Mj;margin:0 0 6mm;max-width:120mm}
.oby{font:7.8pt Px;margin:0 0 8mm}
.opull{color:var(--o);font:700 14pt/1.5 Px;padding:0;margin:0 0 4mm;max-width:120mm}
.ocap{font:7pt/1.5 Px;margin:0 0 8mm}
.osum{border-top:.5pt solid #000;border-bottom:0;grid-template-columns:24mm 1fr;padding:4mm 0 0;margin-top:auto}
.slab{font:700 8pt Px;color:var(--o)}
.osum p{font:9.4pt/1.8 Mj}
.opener .tg{display:none}
/* contents */
.tochd{border-bottom:0}
.tochd b{font:700 54pt/1 Px}
.tocth{color:#000;margin:3mm 0 16mm}
.tn,.tp{color:var(--o)}
.toc li.ta1{border-top:.5pt solid #000;padding:5mm 0 5mm}
.toc li.ta1:last-child{border-bottom:0}
.cn{color:var(--o)}
/* tables: orange rule on top, hairlines inside */
.tcap b,figure.chart figcaption b{color:var(--o)}
.tcap{font:700 8pt/1.5 Px}
.tw th{border-top:1.6pt solid var(--o);border-bottom:.5pt solid #000;font:700 7.5pt/1.4 Px}
.tw td{border-bottom:.25pt solid var(--k45)}
.tw tr:last-child td{border-bottom:.8pt solid #000}
/* charts in two colours */
figure.chart{border-top:1.6pt solid var(--o);border-bottom:.5pt solid #000;padding:2.6mm 0 3mm;margin:1.4em 0}
figure.chart figcaption{font:700 8pt/1.5 Px}
.stk{border:0;gap:.6mm;height:7mm}
.c1{background:var(--o)!important}
.c2{background:var(--o35)!important}
.c3{background:#000!important}
.c4{background:var(--k15)!important;box-shadow:none!important}
.lg i{border:0}
.br .bt{border-left:.5pt solid #000;border-bottom:0}
.br .bt i{background:#000!important;outline:0}
.br.hi .bt i{background:var(--o)!important}
.br b{font-weight:700}
.br.hi b{color:var(--o)}
figure.chart .src{font:6.6pt/1.55 Px;color:#000}
/* colophon */
.colo h2{border-bottom:.5pt solid #000;font:700 30pt/1 Px}
.colo dt{color:var(--o)}
'''


# ------------------------------------------------------------------ fonts + render
def make_fonts(work, html_text):
    from fontTools import subset
    from fontTools.ttLib import TTFont
    fd = os.path.join(work, 'fonts'); os.makedirs(fd, exist_ok=True)
    plain = re.sub(r'<style>.*?</style>', '', html_text, flags=re.S)
    plain = html.unescape(re.sub(r'<[^>]+>', '', plain))
    chars = set(plain) | {chr(c) for c in range(0x20, 0x7F)} | set('·→←“”‘’—–…')
    chars = ''.join(sorted(c for c in chars if c not in '\n\r\t'))

    def sub(infile, out, text):
        opt = subset.Options(); opt.flavor = 'woff2'; opt.layout_features = ['*']; opt.drop_tables += ['vhea', 'vmtx', 'VORG']
        f = TTFont(infile); s = subset.Subsetter(opt); s.populate(text=text); s.subset(f); f.flavor = 'woff2'; f.save(out)
    sub(os.path.join(SRC, 'Galmuri11.ttf'), os.path.join(fd, 'Galmuri11.woff2'), chars)
    sub(os.path.join(SRC, 'Galmuri11-Bold.ttf'), os.path.join(fd, 'Galmuri11Bold.woff2'), chars)
    sub(os.path.join(SRC, 'GalmuriMono11.ttf'), os.path.join(fd, 'GalmuriMono11.woff2'), chars)
    sub(os.path.join(SRC, 'CNM.ttf'), os.path.join(fd, 'ChosunilboMyeongjo.woff2'), chars)
    for n in ('SourceSerif4.woff2', 'SourceSerif4Italic.woff2', 'Unbounded.woff2'):
        p = os.path.join(ROOT, 'mag', 'fonts', n)
        if not os.path.exists(p): raise SystemExit(f'{p} missing: run build.py first')
        shutil.copy(p, os.path.join(fd, n))


INK = '#FF3D00'  # spot colour of the issue being printed (issue.md ink:), set in main()


def _ink(t): return re.sub('#FF3D00', INK, t, flags=re.I)


def make_cover(work):
    t = open(os.path.join(ROOT, 'brand', 'logo', 'webwobble_wordmark_color.svg'), encoding='utf-8').read()
    t = re.sub(r'width="7428" height="1042"', 'width="128" height="18"', t, count=1)  # 34 mm wide for the running head
    open(os.path.join(work, 'logo_small.svg'), 'w', encoding='utf-8').write(_ink(t))
    for n, f in (('logo_reverse.svg', 'webwobble_wordmark_reverse.svg'), ('logo_color.svg', 'webwobble_wordmark_color.svg')):
        open(os.path.join(work, n), 'w', encoding='utf-8').write(_ink(open(os.path.join(ROOT, 'brand', 'logo', f), encoding='utf-8').read()))
    import numpy as np
    from PIL import Image
    p = os.path.join(work, '_ps.png')
    B.pixelsort(p)
    im = Image.open(p).convert('RGB')  # 480x640, already 2x nearest
    w, h = im.size
    th = round(w * 281 / 216)  # crop to page aspect
    im = im.crop((0, (h - th) // 2, w, (h - th) // 2 + th))
    im.resize((im.width * 5, im.height * 5), Image.NEAREST).save(os.path.join(work, 'cover.png'), optimize=True)



JUSTIFY_JS = """() => {
  const skip = el => el.closest('.refs,.tw,.tfig,figure,aside,.osum,.opener,.toc');
  const st = {lines: 0, done: 0, short: 0, maxGap: 0, maxLs: 0, bad: 0, fixed: 0, shrunk: 0, pulled: 0, nofit: 0, reflowed: 0};
  const ALL = [];
  const rng = document.createRange();
  const tgtOf = (p, r) => { const cs = getComputedStyle(p), pr = parseFloat(cs.paddingRight) || 0, c = r.top + r.height / 2;
    const fr = [...p.getClientRects()].filter(q => q.width > 20);
    let best = fr.find(q => c >= q.top - 1 && c <= q.bottom + 1 && r.left >= q.left - 3 && r.left < q.right) || fr.find(q => c >= q.top - 1 && c <= q.bottom + 1) || fr[0];
    return best.right - pr; };
  // paragraph reflow (least total looseness, breaks inside Korean words allowed at a penalty); falls back to the browser's lines
  const HG = c => /[가-힣]/.test(c), CLS = /^[,.;:!?)\]}”’」』·%]/, OPN = /[(\[{“‘「『]$/;
  function reflow(A, fs, tgt, l0, lN, st) {
    const n = A.length; if (n < 3) return;
    const sps = A.filter(a => a.sp && a.w > 0).map(a => a.w).sort((x, y) => x - y);
    const spW = sps.length ? sps[Math.floor(sps.length / 2)] : fs * 0.28;
    const W1 = tgt - l0 - 0.9, WN = tgt - lN - 0.9;
    const cw = [0], gc = [0];
    for (let i = 0; i < n; i++) { cw.push(cw[i] + (A[i].sp ? spW : A[i].w)); gc.push(gc[i] + (A[i].sp ? 1 : 0)); }
    const nodes = [{s: 0, e: -1, pen: 0}];
    for (let i = 1; i < n - 1; i++) {
      if (A[i].ch === ' ' && A[i - 1].ch !== ' ' ) {
        let j = i + 1; while (j < n && A[j].ch === ' ') j++;
        if (j >= n) continue;
        if (CLS.test(A[j].ch) || OPN.test(A[i - 1].ch)) continue;
        nodes.push({s: j, e: i, pen: 0});
      } else if (!A[i].sp && !A[i - 1].sp && A[i].n === A[i - 1].n && HG(A[i].ch) && HG(A[i - 1].ch)) {
        const lone = !(i >= 2 && HG(A[i - 2].ch) && A[i - 2].n === A[i].n) || !(i + 1 < n && HG(A[i + 1].ch) && A[i + 1].n === A[i].n);
        nodes.push({s: i, e: i, pen: lone ? 1.6 : 0.7});
      } else if (!A[i].sp && !A[i - 1].sp && A[i].n === A[i - 1].n && !CLS.test(A[i].ch) && !OPN.test(A[i - 1].ch)) {
        const p_ = A[i - 1].ch, c_ = A[i].ch;
        if (/[(\u300c\u300e\u201c\[]/.test(c_) && (HG(p_) || /[)\u300d\u300f\u201d\]]/.test(p_))) nodes.push({s: i, e: i, pen: 0.8});
        else if (/[)\u300d\u300f\u201d\]]/.test(p_) && HG(c_)) nodes.push({s: i, e: i, pen: 0.5});
        else if (/[\/\-_]/.test(p_) && /[A-Za-z0-9]/.test(c_)) nodes.push({s: i, e: i, pen: 1.0});
      }
    }
    const m = nodes.length, dp = new Array(m).fill(Infinity), prv = new Array(m).fill(-1);
    dp[0] = 0;
    const cost = (a, e, W, last) => {
      const s = nodes[a].s, nat = cw[e] - cw[s], slack = W - nat;
      if (slack < -0.8) return null;
      if (last) return 0;
      const G = gc[e] - gc[s], nch = e - s - G, lsB = fs * 0.03 * nch, ex = Math.max(0, slack - lsB);
      if (G === 0) return ex > 0 ? 60 : 0;
      const r = (ex / G) / (0.25 * fs);
      return r * r + (r > 2 ? 4 * (r - 2) * (r - 2) : 0) + 0.15 * Math.max(0, slack - ex) / (fs * 0.03 * Math.max(1, nch));
    };
    let best = Infinity, bestA = -1;
    for (let a = 0; a < m; a++) {
      if (dp[a] === Infinity) continue;
      const W = a === 0 ? W1 : WN;
      const cl = cost(a, n, W, true);
      if (cl !== null && dp[a] < best) { best = dp[a]; bestA = a; }
      for (let b = a + 1; b < m; b++) {
        const e = nodes[b].e; if (e <= nodes[a].s) continue;
        const c = cost(a, e, W, false);
        if (c === null) { if (cw[e] - cw[nodes[a].s] > W + 40) break; continue; }
        const v = dp[a] + c + nodes[b].pen;
        if (v < dp[b]) { dp[b] = v; prv[b] = a; }
      }
    }
    if (bestA < 0) { st.nofit++; return; }
    const starts = []; for (let a = bestA; a >= 0; a = prv[a]) starts.push(a);
    starts.reverse();
    let li = 0, nxt = 1;
    for (let i = 0; i < n; i++) {
      if (nxt < starts.length && i >= nodes[starts[nxt]].s) { li++; nxt++; }
      A[i].it[A[i].k][1] = li;
    }
    st.reflowed++;
  }
  document.querySelectorAll('.abody p, .abody li').forEach(p => {
    if (skip(p)) return;
    const body = p.closest('.abody'), bcs = getComputedStyle(body), bR = body.getBoundingClientRect();
    const ncol = parseInt(bcs.columnCount) || 1, gap = parseFloat(bcs.columnGap) || 0;
    const cw = (bR.width - gap * (ncol - 1)) / ncol;
    const cs = getComputedStyle(p), fs = parseFloat(cs.fontSize), lh = parseFloat(cs.lineHeight) || fs * 1.8;
    const tw = document.createTreeWalker(p, NodeFilter.SHOW_TEXT);
    const nodes = []; while (tw.nextNode()) nodes.push(tw.currentNode);
    // pass 1: which line does every character sit on (documents order, so lines only move forward)
    let line = -1, cy = null, cx = null, left0 = null, leftN = null, top0 = null;
    const atoms = [];
    const plan = nodes.map((t, ni) => {
      const items = []; let idx = 0;
      for (const ch of t.data) {
        const len = ch.length; let ln = line, w = 0;
        const sp = ch === ' ' || ch === '\u00a0';
        rng.setStart(t, idx); rng.setEnd(t, idx + len);
        const r = rng.getBoundingClientRect();
        if (!sp) {
          if (r.width || r.height) {
            const c = r.top + r.height / 2;
            if (cy === null || Math.abs(c - cy) > lh * 0.5 || r.left < cx - 2) { line++; cy = c; }
            cx = r.left; ln = line; w = r.width;
            if (line === 0 && left0 === null) { left0 = r.left; top0 = c; }
            if (line >= 1 && (leftN === null || r.left < leftN)) leftN = r.left;
          }
        } else if (r.width > 0) w = r.width;
        items.push([ch, ln]); atoms.push({it: items, k: items.length - 1, ch, w, sp, n: ni}); idx += len;
      }
      return [t, items];
    });
    if (line < 1) return;
    reflow(atoms, fs, tgtOf(p, {top: top0, height: 0, left: left0}), left0, leftN === null ? left0 : leftN, st);
    // pass 2: wrap per line segment
    const spans = [];
    plan.forEach(([t, items]) => {
      const f = document.createDocumentFragment(); let cur = null, curLine = null;
      const flush = () => { if (cur) { const sp = document.createElement('span'); sp.className = 'w'; sp.textContent = cur; f.appendChild(sp); spans.push([sp, curLine]); cur = null; } };
      items.forEach(([ch, ln]) => {
        if (ch === ' ' || ch === '\u00a0') { flush(); f.appendChild(document.createTextNode(ch)); return; }
        if (cur !== null && ln !== curLine) flush();
        if (cur === null) { cur = ''; curLine = ln; }
        cur += ch;
      });
      flush(); t.replaceWith(f);
    });
    const R = spans.map(([sp]) => sp.getBoundingClientRect());
    // fix the line breaks: one <br> after the last span of every line but the last, and no further wrapping
    {
      const lastOf = {}; spans.forEach(([sp, ln]) => { lastOf[ln] = sp; });
      const mx = Math.max(...Object.keys(lastOf).map(Number));
      Object.keys(lastOf).forEach(k => { if (+k !== mx) lastOf[k].after(document.createElement('br')); });
      p.style.whiteSpace = 'nowrap';
    }
    const hasGap = sp => { let n = sp; while (n && n !== p && !n.nextSibling) n = n.parentNode; const x = n && n !== p ? n.nextSibling : null; return !!(x && x.nodeType === 3 && /^[ \u00a0]/.test(x.data)); };
    const byLine = {};
    spans.forEach(([sp, ln], i) => { (byLine[ln] = byLine[ln] || []).push(i); });
    const last = Math.max(...Object.keys(byLine).map(Number));
    Object.keys(byLine).map(Number).sort((a, b) => a - b).forEach(ln => {
      if (ln === last) return;
      const L = byLine[ln]; st.lines++;
      const target = tgtOf(p, R[L[0]]);
      const right = Math.max(...L.map(i => R[i].right));
      let S = target - right - 0.9;
      const gaps = L.slice(0, -1).filter(i => hasGap(spans[i][0]));
      if (S <= 0) { st.done++; ALL.push({p, L: L.map(i => spans[i][0]), gaps: gaps.map(i => spans[i][0]), g: 0, ls: 0, fs, lh}); return; }
      const nch = L.reduce((a, i) => a + Array.from(spans[i][0].textContent).length, 0);
      const gpref = fs * 0.25, lsMax = fs * 0.03;
      let g = 0, ls = 0;
      if (gaps.length) { g = Math.min(S / gaps.length, gpref); S -= g * gaps.length; }
      if (S > 0 && nch > 1) { ls = Math.min(S / nch, lsMax); S -= ls * nch; }
      if (S > 0 && gaps.length) { g += S / gaps.length; S = 0; }
      else if (S > 0) { ls += S / nch; S = 0; }
      L.forEach(i => { const sp = spans[i][0]; if (ls) sp.style.letterSpacing = ls + 'px'; });
      gaps.forEach(i => { if (g) spans[i][0].style.marginRight = g + 'px'; });
      st.maxGap = Math.max(st.maxGap, g / fs); st.maxLs = Math.max(st.maxLs, ls / fs); st.done++;
      ALL.push({p, L: L.map(i => spans[i][0]), gaps: gaps.map(i => spans[i][0]), g, ls, fs, lh});
    });
    // verify: every non-last line must now end on the column edge
    spans.forEach(([sp], i) => R[i] = sp.getBoundingClientRect());
  });
  // pass 2: a line must still be one row and end on the column edge; repair residuals, undo lines that wrapped
  const rowOf = e => { const r = e.getBoundingClientRect(); return [r.top + r.height / 2, r.right]; };
  const setLine = (o, g, ls) => { o.L.forEach(sp => { sp.style.letterSpacing = ls ? ls + 'px' : ''; }); o.gaps.forEach(sp => { sp.style.marginRight = g ? g + 'px' : ''; }); o.g = g; o.ls = ls; };
  for (let it = 0; it < 4; it++) {
    ALL.forEach(o => {
      const rs = o.L.map(rowOf), y0 = rs[0][0];
      const one = rs.every(r => Math.abs(r[0] - y0) < o.lh * 0.5);
      const R0 = o.p.getClientRects();
      const first = o.L[0].getBoundingClientRect();
      const target = tgtOf(o.p, first);
      const right = Math.max(...rs.map(r => r[1]));
      if (!one) { st.shrunk++; return; }
      const res = target - right - 0.4;
      if (Math.abs(target - right) <= 0.6 || res < -0.6 && o.g === 0) return;
      const n = o.gaps.length;
      if (n && o.g + res / n >= 0) setLine(o, o.g + res / n, o.ls);
      else if (n) { const nc = o.L.reduce((a, sp) => a + sp.textContent.length, 0); const rest = res + o.g * n; setLine(o, 0, o.ls + rest / nc); }
      else { const nc = o.L.reduce((a, sp) => a + sp.textContent.length, 0); setLine(o, 0, Math.max(0, o.ls + res / nc)); }
      st.fixed++;
    });
  }
  return st;
}"""


VERIFY_JS = """() => {
  const tgtOf = (p, r) => { const cs = getComputedStyle(p), pr = parseFloat(cs.paddingRight) || 0, c = r.top + r.height / 2;
    const fr = [...p.getClientRects()].filter(q => q.width > 20);
    let best = fr.find(q => c >= q.top - 1 && c <= q.bottom + 1 && r.left >= q.left - 3 && r.left < q.right) || fr.find(q => c >= q.top - 1 && c <= q.bottom + 1) || fr[0];
    return best.right - pr; };
  const out = {lines: 0, off: 0, worst: 0, paras: 0};
  document.querySelectorAll('.abody p, .abody li').forEach(p => {
    const sp = [...p.querySelectorAll('span.w')];
    if (sp.length < 2) return;
    const body = p.closest('.abody'), bcs = getComputedStyle(body), bR = body.getBoundingClientRect();
    const ncol = parseInt(bcs.columnCount) || 1, gap = parseFloat(bcs.columnGap) || 0, cw = (bR.width - gap * (ncol - 1)) / ncol;
    const lh = parseFloat(getComputedStyle(p).lineHeight) || 20;
    const rows = []; let cy = null, cur = null;
    sp.forEach(e => { const r = e.getBoundingClientRect(), c = r.top + r.height / 2;
      if (cy === null || Math.abs(c - cy) > lh * 0.5) { cur = []; rows.push(cur); cy = c; } cur.push(r); });
    out.paras++;
    rows.slice(0, -1).forEach(R => {
      out.lines++;
      const target = tgtOf(p, R[0]);
      const d = Math.abs(target - Math.max(...R.map(r => r.right)));
      out.worst = Math.max(out.worst, d); if (d > 1.5) out.off++;
    });
  });
  return out;
}"""

def render(work, html_text, pdf):
    from playwright.sync_api import sync_playwright
    hp = os.path.join(work, 'print.html')
    open(hp, 'w', encoding='utf-8').write(_ink(html_text))
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--no-sandbox'], **({'executable_path': os.environ['WW_CHROME']} if os.environ.get('WW_CHROME') else {}))
        pg = b.new_page()
        pg.goto('file://' + hp)
        pg.evaluate('document.fonts.ready')
        pg.wait_for_timeout(400)
        # justify by word gaps only: measure each line in a 150 mm text block (same column width as print), then fill it
        pg.set_viewport_size({'width': round(TXT_W * 96 / 25.4), 'height': 900}); pg.emulate_media(media='print')
        pg.wait_for_timeout(200)
        print('justified:', pg.evaluate(JUSTIFY_JS)); print('verify (non-last lines):', pg.evaluate(VERIFY_JS))
        pg.pdf(path=pdf, prefer_css_page_size=True, print_background=True)
        b.close()


def render_file(work, name, pdf):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--no-sandbox'], **({'executable_path': os.environ['WW_CHROME']} if os.environ.get('WW_CHROME') else {}))
        pg = b.new_page(); pg.goto('file://' + os.path.join(work, name)); pg.wait_for_timeout(200)
        pg.pdf(path=pdf, prefer_css_page_size=True, print_background=True); b.close()



FULLS = []  # [head, full-page sections...] of the last build
MARKS = {}
NODIV = {'헛소리'}  # sections that open without a divider (the closing column)
BLANKS = set()  # parity markers that need a blank leaf in front
FILL = set()   # articles whose body ends on an even page: an end page is added so the next opener spread starts even
PAD = [0]      # reserve blank pages before the colophon so the book is a whole number of 16-page signatures
INDEX = []     # [(keyword, [pages])], from the previous pass
RIGHTS = [os.path.join(ROOT, 'content', 'issues', '01', 'rights.csv'), '/mnt/project-files/wobble/rights/issue01_rights.csv']


def divider(n, total, sk, items, line):
    """Category divider (right page, black): number, name, the editors' one line, the pieces it holds."""
    no = f'{n:02d} / {total:02d}' if n else 'INDEX'
    li = ''.join(f'<li>{f"<b>{j:02d}</b>" if j else "<b>·</b>"}<span>{esc(t)}</span>{f"<em>{esc(fm_)}</em>" if fm_ else ""}</li>' for j, t, fm_ in items)
    return (f'<section class="full R kfill sdiv"><div class="sd-no">{no}</div><div class="sd-cat">{esc(sk[0])}<small>{esc(sk[1]).upper()}</small></div>'
            + (f'<p class="sd-line">{esc(line)}</p>' if line else '') + f'<ol class="sd-list">{li}</ol></section>')


def endmark(sect, i):
    """End marker inline in the last paragraph or list item, so it never opens a page of its own."""
    k = max(sect.rfind('</p>'), sect.rfind('</li>'))
    m = f'<span class="mk mki">ENDART{i:02d}</span>'
    return sect[:k] + m + sect[k:] if k >= 0 else sect + m


def ascii_fixed(a, motif, cols, rows, seed):
    fs = 200 / (cols * .5)
    blk = B.asciiart.art(motif if B.asciiart.has(motif) else 'flow', cols, rows, B.asciiart.words(a['fm'].get('tags', '')), seed)
    return f'<div class="asc" style="font-size:{fs:.3f}mm;height:{rows * .917 * fs:.2f}mm;color:inherit">{blk}</div>'


def ko_tags(a):
    t = [x.strip() for x in (a['fm'].get('tags') or '').split('/') if x.strip()]
    return [t[k] for k in range(0, len(t), 4)]


def keyword_matrix(arts):
    from collections import Counter
    per = [set(ko_tags(a)) for a in arts]
    cnt = Counter(k for s_ in per for k in s_)
    shared = [k for k, n in cnt.most_common() if n >= 2]
    if not shared: return ''
    head = '<tr><th class="kw">주제어</th>' + ''.join(f'<th>{i:02d}</th>' for i in range(1, len(arts) + 1)) + '</tr>'
    rows = ''.join('<tr><td class="kw">' + esc(k) + '</td>' + ''.join(f'<td><span class="{"d" if k in s_ else ""}"></span></td>' for s_ in per) + '</tr>' for k in shared)
    return f'<table class="mx">{head}{rows}</table>'


def first_sentences(t, n):
    t = B.sum_flat(t)
    parts = re.split(r'(?<=[다\.])\s+', (t or '').strip())
    return ' '.join(parts[:n])


def figure_list(arts, pages):
    out = []
    for i, a in enumerate(arts, 1):
        h = markdown.markdown(a['ko'], extensions=['sane_lists', 'tables'])
        for m in re.finditer(r'<b>((?:그림|표|도판)\s*\d+)</b>\s*([^<]*)', h):
            key = (i, re.sub(r'\s+', '', m.group(1)))
            out.append(f'<li><b>{i:02d}</b><span>{esc(m.group(1))} {esc(m.group(2).strip())}</span><span>{pages.get(("fig",) + key, "")}</span></li>')
    return ''.join(out)


def credits():
    import csv
    for path in RIGHTS:
        if os.path.exists(path):
            with open(path, encoding='utf-8-sig') as fh:
                rows = list(csv.DictReader(fh))
            return ''.join(f'<li><span>{esc(r.get("글", "")[:2])} {esc(r.get("위치", ""))}</span><span>{esc(r.get("저작자", ""))}, {esc(r.get("제목", ""))}, {esc(r.get("연도", ""))}. {esc(r.get("소장·크레딧", ""))}. {esc(r.get("라이선스", ""))}. {esc(r.get("출처 URL", ""))}</span></li>' for r in rows)
    return '<li><span></span><span>권리 대장 파일이 없다.</span></li>'


def make_frontis(work):
    """The cover image again, as a 2-colour duotone (black to orange to paper)."""
    import numpy as np
    from PIL import Image
    im = np.asarray(Image.open(os.path.join(work, 'cover.png')).convert('L'), float) / 255
    k, o, w = np.array([0, 0, 0.]), np.array([255, 61, 0.]), np.array([247, 243, 234.])
    v = im[..., None]
    out = np.where(v < .5, k * (1 - v * 2) + o * (v * 2), o * (2 - v * 2) + w * (v * 2 - 1))
    Image.fromarray(out.astype('uint8')).transpose(Image.FLIP_LEFT_RIGHT).save(os.path.join(work, 'frontis.png'), optimize=True)


BRK = set()  # chapters (article, k) whose head would sit low on a page: start them on a new page instead
LOW_HEAD_MM = 88  # a chapter label lower than this (from the page bottom, incl. bleed) leaves too little room under the head


def low_heads(pdf, iss, found):
    """Chapter heads that landed in the lower part of a page. Typesetting rule: a chapter head needs room for its first lines."""
    from pypdf import PdfReader
    r = PdfReader(pdf)
    low = set()
    labels = {}
    for i, a in enumerate(iss['arts'], 1):
        for k, c in enumerate(article_chapters(a), 1):
            labels[(i, c['label'].replace(' ', ''))] = (i, k)
    starts = sorted((pn, key[0]) for key, pn in found.items() if isinstance(key, tuple) and len(key) == 2 and key[1] == 0 and isinstance(key[0], int))
    mm = 72 / 25.4
    for pn, pg in enumerate(r.pages, 1):
        art = max((i for st, i in starts if st <= pn), default=0)
        bits = []
        pg.extract_text(visitor_text=lambda t, cm, tm, fd, fs: bits.append((t, tm[5] * cm[3] + cm[5] if cm else tm[5])))
        for j, (t, y) in enumerate(bits):
            if 'CHAPTER' not in t: continue
            run = re.sub(r'\s+', '', ''.join(b[0] for b in bits[j:j + 4]))
            m = re.search(r'CHAPTER\d\d', run)
            if m and (art, m.group(0)) in labels and y < LOW_HEAD_MM * mm:
                key = labels[(art, m.group(0))]
                low.add(key)
    return low


def find_pages(pdf, iss):
    """First page of every article {(i,0)} and chapter {(i,k)}; found from the markers printed on those pages."""
    from pypdf import PdfReader
    r = PdfReader(pdf)
    txt = [re.sub(r'\s+', '', pg.extract_text() or '') for pg in r.pages]
    found = {}
    starts = {}
    for i in range(1, len(iss['arts']) + 1):
        for pi, t in enumerate(txt, 1):
            if f'ARTICLE{i:02d}' in t and '요약' in t: starts[i] = pi; found[(i, 0)] = pi; break
    for i, a in enumerate(iss['arts'], 1):
        if i not in starts: continue
        end = starts.get(i + 1, len(txt) + 1)
        chs = article_chapters(a)
        prev = starts[i]
        for k, c in enumerate(chs, 1):
            mark = c['label'].replace(' ', '')
            # 'CHAPTER 03' is printed only where a chapter opens a page; a chapter that starts mid-page, and every
            # chapter of a note (label 'NOTES' on all of them), is found by its heading text, never before the previous chapter
            name = re.sub(r'\s+', '', re.sub(r'<[^>]+>', '', c['name']))
            probes = [mark] if mark.startswith('CHAPTER') else []
            probes += [(c['roman'] or '') + name, name] if c['label'] != 'REFERENCES' else [mark]
            hit = None
            for pr_ in probes:
                if not pr_: continue
                for pi in range(prev, end):
                    if pr_ in txt[pi - 1]: hit = pi; break
                if hit: break
            if hit: found[(i, k)] = hit; prev = hit
    for i in starts:
        found[('dob', i)] = starts[i] - 1
        for pi, t in enumerate(txt, 1):
            if f'ENDART{i:02d}' in t: found[('end', i)] = pi; break
    for pi, t in enumerate(txt, 1):
        if '콜로폰' in t and 'COLOPHON' in t: found['colo'] = pi
        for m in re.finditer(r'PG(\d{3})([LR])', t): found[('pg', int(m.group(1)))] = (pi, m.group(2))
    # figure and table pages
    for i, a in enumerate(iss['arts'], 1):
        if i not in starts: continue
        h = markdown.markdown(a['ko'], extensions=['sane_lists', 'tables'])
        for m in re.finditer(r'<b>((?:그림|표|도판)\s*\d+)</b>\s*([^<]*)', h):
            key = re.sub(r'\s+', '', m.group(1)); probe = key + re.sub(r'\s+', '', m.group(2))[:4]
            for pi in range(starts[i], found.get(('end', i), len(txt)) + 1):
                if probe in txt[pi - 1]: found[('fig', i, key)] = pi; break
    # index: each article's Korean keywords, pages where they occur in running text
    body = set()
    for i in starts:
        body.update(range(starts[i] + 1, found.get(('end', i), starts[i]) + 1))
    kws = sorted({k for a in iss['arts'] for k in ko_tags(a)})
    INDEX[:] = []
    for k in kws:
        kk = re.sub(r'\s+', '', k)
        pg = [pi for pi in sorted(body) if kk in txt[pi - 1]]
        if pg: INDEX.append((k, pg[:10]))
    return found, len(txt)


def swap_fulls(pdf, fulls_pdf, out):
    from pypdf import PdfReader, PdfWriter
    r, f = PdfReader(pdf), PdfReader(fulls_pdf)
    w = PdfWriter()
    for pg in r.pages:
        m = re.search(r'FULL(\d{3})', pg.extract_text() or '')
        w.add_page(f.pages[int(m.group(1)) - 1] if m else pg)
    with open(out, 'wb') as fh: w.write(fh)
    return out


def finish(pdf_in, pdf_out, screen_out, title, body_pages=(), logo_pdf=None):
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import RectangleObject
    r = PdfReader(pdf_in); w = PdfWriter()
    for pg in r.pages: w.add_page(pg)
    if len(w.pages) % 2:  # back cover must fall on an even page: blank leaf before it
        w.insert_blank_page(width=w.pages[0].mediabox.width, height=w.pages[0].mediabox.height, index=len(w.pages) - 1)
    if logo_pdf and body_pages:  # running-head logo: one shared vector form, placed on every body page
        from pypdf.generic import ArrayObject, DecodedStreamObject, DictionaryObject, FloatObject, NameObject
        lp = PdfReader(logo_pdf).pages[0]
        form = DecodedStreamObject(); form.set_data(lp.get_contents().get_data())
        form[NameObject('/Type')] = NameObject('/XObject'); form[NameObject('/Subtype')] = NameObject('/Form')
        form[NameObject('/BBox')] = ArrayObject([FloatObject(0), FloatObject(0), FloatObject(float(lp.mediabox.width)), FloatObject(float(lp.mediabox.height))])
        form[NameObject('/Resources')] = lp['/Resources'].clone(w)
        fref = w._add_object(form)
        for pn in body_pages:
            pg = w.pages[pn - 1]
            res = pg['/Resources'].get_object()
            if '/XObject' not in res: res[NameObject('/XObject')] = DictionaryObject()
            res['/XObject'].get_object()[NameObject('/WWLogo')] = fref
            x = (20 if pn % 2 == 0 else 22) * MM; y = float(pg.mediabox.top) - 22 * MM  # spec: logo 34 mm wide, left edge of the text block, 20 mm from the top
            st = DecodedStreamObject(); st.set_data(f'q 1 0 0 1 {x:.2f} {y:.2f} cm /WWLogo Do Q'.encode())
            old = pg.raw_get('/Contents')
            q0 = DecodedStreamObject(); q0.set_data(b'q'); q1 = DecodedStreamObject(); q1.set_data(b'Q')  # Chrome leaves its flip transform open
            arr = ArrayObject([w._add_object(q0)] + (list(old.get_object()) if isinstance(old.get_object(), ArrayObject) else [old]) + [w._add_object(q1), w._add_object(st)])
            pg[NameObject('/Contents')] = arr
    d = BLEED * MM
    for pg in w.pages:
        mb = pg.mediabox
        x0, y0, x1, y1 = float(mb.left), float(mb.bottom), float(mb.right), float(mb.top)
        pg.bleedbox = RectangleObject([x0, y0, x1, y1])
        pg.trimbox = RectangleObject([x0 + d, y0 + d, x1 - d, y1 - d])
    w.add_metadata({'/Title': title, '/Author': '.webwobble', '/Creator': 'tools/magazine/print.py', '/Producer': '.webwobble',
                    '/CreationDate': 'D:20261212000000Z', '/ModDate': 'D:20261212000000Z'})
    for pg in w.pages: pg.compress_content_streams()
    from pypdf.generic import NameObject as _N
    w._root_object[_N('/PageLayout')] = _N('/TwoPageRight')  # viewers open as spreads: page 1 (cover) alone, 2-3, 4-5 ...
    with open(pdf_out, 'wb') as f: w.write(f)
    marks_out = pdf_out.replace('.pdf', '-marks.pdf')
    from pypdf import PageObject, Transformation
    from pypdf.generic import DecodedStreamObject, NameObject
    m = 14 * MM; g0 = 4 * MM; ln = 6 * MM
    wm = PdfWriter(); rm = PdfReader(pdf_out)
    for pg in rm.pages:
        W, H = float(pg.mediabox.width), float(pg.mediabox.height)
        np_ = PageObject.create_blank_page(width=W + 2 * m, height=H + 2 * m)
        np_.merge_transformed_page(pg, Transformation().translate(m, m))
        t0, t1 = m + d, m + W - d; u0, u1 = m + d, m + H - d
        cmds = ['0.3 w 0 0 0 1 K']  # registration-black cut marks (CMYK K=1)
        for tx in (t0, t1):
            for ty in (u0, u1):
                sx = -1 if tx == t0 else 1; sy = -1 if ty == u0 else 1
                cmds.append(f'{tx + sx * g0:.2f} {ty:.2f} m {tx + sx * (g0 + ln):.2f} {ty:.2f} l S')
                cmds.append(f'{tx:.2f} {ty + sy * g0:.2f} m {tx:.2f} {ty + sy * (g0 + ln):.2f} l S')
        mk = PageObject.create_blank_page(width=W + 2 * m, height=H + 2 * m)
        st = DecodedStreamObject(); st.set_data(' '.join(cmds).encode())
        mk[NameObject('/Contents')] = wm._add_object(st)
        np_.merge_page(mk)
        wm.add_page(np_)
    wm.add_metadata({'/Title': title + ' (crop marks)', '/Author': '.webwobble', '/CreationDate': 'D:20261212000000Z', '/ModDate': 'D:20261212000000Z'})
    wm.compress_identical_objects(remove_duplicates=True)
    with open(marks_out, 'wb') as f: wm.write(f)
    s = PdfWriter()
    r2 = PdfReader(pdf_out)
    for pg in r2.pages:
        pg.mediabox = pg.trimbox; pg.cropbox = pg.trimbox
        s.add_page(pg)
    s.add_metadata({'/Title': title + ' (screen)', '/Author': '.webwobble', '/CreationDate': 'D:20261212000000Z', '/ModDate': 'D:20261212000000Z'})
    s._root_object[_N('/PageLayout')] = _N('/TwoPageRight')
    with open(screen_out, 'wb') as f: s.write(f)


def main():
    want = sys.argv[1] if len(sys.argv) > 1 else None
    issues = B.load()
    if want: issues = [i for i in issues if i['num'] == want.zfill(2)]
    else: issues = issues[:1]
    if not issues: raise SystemExit('no issue')
    iss = issues[0]
    global INK
    INK = B.issue_ink(iss)
    CONTENT_DIR[0] = iss['dir']
    os.makedirs(OUT, exist_ok=True)
    work = tempfile.mkdtemp(prefix='wwprint_')
    try:
        make_cover(work)
        pages = {}
        make_frontis(work)
        import print_lint
        for npass in range(1, 13):
            h = build_html(iss, pages)
            make_fonts(work, h)
            tmp = os.path.join(work, f'p{npass}.pdf')
            render(work, h, tmp)
            found, total = find_pages(tmp, iss)
            low = low_heads(tmp, iss, found) - BRK
            fill, blanks = set(), set()
            flip = 0  # each page added or removed in front flips the parity of every later marker
            for key, (pi, side) in sorted(((k, v) for k, v in found.items() if isinstance(k, tuple) and k[0] == 'pg'), key=lambda kv: kv[1][0]):
                if ((pi + flip) % 2 == 0) == (side == 'L'): continue
                j = MARKS.get(key[1], 0)
                if j > 0: fill.add(j)
                else: blanks.add(key[1])
                flip ^= 1
            pad = (16 - (total - PAD[0]) % 16) % 16
            print(f'pass {npass}: {total} pages, low heads {sorted(low)}, end pages added {sorted(fill)}, blanks {sorted(blanks)}, reserve {pad}')
            if found == pages and not low and not fill and not blanks and pad == PAD[0]:
                # stranded headings found by the lint get a column break, then the layout settles again
                bad, _ = print_lint.check(tmp)
                heads = {t[3].strip()[:30] for t in bad if '제목' in t[2]} - BREAK_H3
                if not heads: break
                BREAK_H3.update(heads); print('column break before:', heads)
            pages = found
            BRK.update(low); FILL.symmetric_difference_update(fill); BLANKS.symmetric_difference_update(blanks); PAD[0] = pad
        num = iss['num']
        body = []
        for i in range(1, len(iss['arts']) + 1):
            if (i, 0) in pages:
                note = re.search(r'class="abody L note[^"]*" style="page:a%d"' % i, h) is not None
                body += list(range(pages[(i, 0)] + (0 if note else 1), pages.get(('end', i), pages[(i, 0)]) + 1))
        lp = os.path.join(work, 'logo_head.pdf')
        open(os.path.join(work, 'logo_head.html'), 'w').write('<style>@page{size:34mm 5mm;margin:0}body{margin:0}img{display:block;width:34mm}</style><img src="logo_color.svg">')
        render_file(work, 'logo_head.html', lp)
        fp = os.path.join(work, 'fulls.pdf')
        render(work, FULLS[0] + ''.join(FULLS[1:]) + '</body></html>', fp)
        tmp = swap_fulls(tmp, fp, os.path.join(work, 'swapped.pdf'))
        finish(tmp, os.path.join(OUT, f'webwobble-{num}.pdf'), os.path.join(OUT, f'webwobble-{num}-screen.pdf'), f'.webwobble {num}호', body, lp)
        mk = os.path.join(OUT, f'webwobble-{num}-marks.pdf')
        if not os.environ.get('WW_MARKS') and os.path.exists(mk): os.remove(mk)  # crop-mark file only on request (large)
        print('wrote', os.path.join(OUT, f'webwobble-{num}.pdf'))
    finally:
        if not os.environ.get('WW_KEEP'): shutil.rmtree(work, ignore_errors=True)
        else: print('work dir', work)


if __name__ == '__main__':
    main()
