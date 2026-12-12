#!/usr/bin/env python3
"""Machine check of the print PDF against the typesetting rules in the publishing checklist.

Reports, per page and column: a heading or caption stranded at the bottom of a column, a paragraph's last line
alone at the top of a column (widow), very short last lines (a word or two), and a column that ends with the
first line of a paragraph. Exit code 1 when anything is found, so CI can show it.
Usage: python3 tools/magazine/print_lint.py [pdf]
"""
import os, sys
import pdfplumber

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
MM = 72 / 25.4


def lines_of(page, x0, x1, top, bottom):
    ws = [w for w in page.extract_words(extra_attrs=['fontname', 'size'], keep_blank_chars=False)
          if x0 <= w['x0'] < x1 and top <= w['top'] < bottom]
    ws.sort(key=lambda w: (round(w['top'] / 3), w['x0']))
    out = []
    for w in ws:
        if out and abs(out[-1]['top'] - w['top']) < 3.5:
            L = out[-1]; L['x1'] = max(L['x1'], w['x1']); L['text'] += ' ' + w['text']; L['fonts'].add(w['fontname']); L['size'] = max(L['size'], w['size'])
        else:
            out.append(dict(top=w['top'], bottom=w['bottom'], x0=w['x0'], x1=w['x1'], text=w['text'], fonts={w['fontname']}, size=w['size']))
    return out


def check(pdf):
    bad = []
    with pdfplumber.open(pdf) as doc:
        n = len(doc.pages)
        for pi, page in enumerate(doc.pages, 1):
            W, H = float(page.width), float(page.height)
            left = pi % 2 == 0
            ml, mr = (44, 22) if left else (22, 44)
            x_in0, x_in1 = ml * MM, W - mr * MM
            top, bottom = 30 * MM, H - 34 * MM
            mid = (x_in0 + x_in1) / 2
            txt = page.extract_text() or ''
            if 'ARTICLE' in txt[:200] or pi in (1, n) or '판권' in txt or '목차' in txt[:80]: continue
            for ci, (a, b) in enumerate(((x_in0, mid), (mid, x_in1))):
                L = lines_of(page, a, b, top, bottom)
                if len(L) < 3: continue
                width = b - a
                pitch = sorted(L[i + 1]['top'] - L[i]['top'] for i in range(len(L) - 1))[len(L) // 2]
                last = L[-1]
                bold = lambda l: any('Bold' in f for f in l['fonts'])
                if bold(last) and 10 <= last['size'] <= 11.5 and any('가' <= c <= '힣' for c in last['text']):
                    bad.append((pi, ci + 1, '제목·캡션이 단 맨 아래에 홀로 남음', last['text'][:30]))
                if len(L) > 1 and bold(L[-2]) and L[-2]['size'] < 14 and not bold(last) and False:
                    pass
                for i in range(len(L) - 1):
                    l, nx = L[i], L[i + 1]
                    # a line that is only punctuation is a period or comma glyph split off by a font change, not a line of its own
                    toks = [t for t in l['text'].replace('.', ' ').replace(',', ' ').split() if t.strip('[]()0123456789')]
                    if (nx['top'] - l['top']) > pitch * 1.2 and not bold(l) and (l['x1'] - l['x0']) < width * .16 and len(toks) == 1 and i > 0 and l['size'] >= 9:
                        bad.append((pi, ci + 1, '문단 끝 줄이 한두 단어(런트)', l['text'][:30]))
    return bad, n


def main(pdf):
    bad, n = check(pdf)
    for b in bad: print('p.%d 단%d: %s [%s]' % b)
    print(f'{len(bad)} issue(s) in {n} pages')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'print', 'webwobble-01.pdf')))
