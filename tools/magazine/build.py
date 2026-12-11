#!/usr/bin/env python3
"""Builds the pityplanet magazine (site root) from planet/ assets.
Run from anywhere:  python3 tools/magazine/build.py
Output: index.html, issues/, about/, 404.html, mag/ (css, js, fonts).
Edit text in content() below. Everything is bilingual (en/ko spans)."""
import json, os, re, html, shutil, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PL = os.path.join(ROOT, 'planet')
SITE = 'https://pity-planet.github.io/pityplanet/'
IG = 'https://www.instagram.com/pityplanet/'
KO_HD = set('매거진')


def esc(s): return html.escape(s, quote=True)


def bi(en, ko, tag='span'):
    return f'<{tag} class="en">{en}</{tag}><{tag} class="ko">{ko}</{tag}>'


def hd(en, ko):
    KO_HD.update(ko)
    return bi(esc(en), esc(ko))


def rd(p):
    with open(os.path.join(PL, p), encoding='utf-8') as f: return f.read()


# ---------------------------------------------------------------- data
DROP = json.load(open(os.path.join(PL, 'drop/data.json'), encoding='utf-8'))


def expressions():
    s = rd('about/index.html')
    out = []
    for m in re.finditer(r'<img[^>]*src="\.\./assets/character/expressions/([^"]+)"[^>]*></span><figcaption><span class="en">([^<]*)</span><span class="ko">([^<]*)</span>', s):
        out.append((m.group(1), html.unescape(m.group(2)), html.unescape(m.group(3))))
    assert len(out) == 72, len(out)
    return out


def sketches():
    names = sorted(os.listdir(os.path.join(PL, 'sketches/svg')))
    groups = {}
    for n in names:
        g = re.sub(r'_\d+\.svg$', '', n)
        groups.setdefault(g, []).append(n)
    pick = []
    for g, l in groups.items():
        pick += l[:1] if g.startswith('cx_') else l[:2]
    return len(names), pick


# ---------------------------------------------------------------- articles
ARTICLES = [
    dict(slug='the-cat', en='The cat', ko='고양이', tag=('Character', '캐릭터'), acc='lilac',
         dek=('A round black cat with a red reel on its tail.', '꼬리 끝에 빨간 릴이 달린 둥근 검은 고양이예요.'),
         hero='assets/character/B_MASTER_v3.png', stk=['black_cat_3', 'stars_2']),
    dict(slug='expressions', en='72 expressions', ko='표정 72개', tag=('Drawings', '그림'), acc='cream',
         dek=('The cat has no mouth, so the eyes, ears and tail change instead.', '입이 없어서 눈과 귀와 꼬리가 달라져요.'),
         hero='assets/character/expressions/x01_heart_eyes.png', stk=['cassette_tape_4', 'crescent_moon_3']),
    dict(slug='instruments', en='Eight instruments', ko='악기 여덟 개', tag=('Drop 01', '드롭 01'), acc='red',
         dek=('Drop 01 is eight instruments, numbered 1 to 8.', '드롭 01은 번호가 붙은 악기 여덟 개예요.'),
         hero='instruments/cards/en/01_sun_theremin_1.jpg', hero_ko='instruments/cards/ko/01_sun_theremin_1.jpg', stk=['guitar_2', 'piano_keys_3']),
    dict(slug='first-light', en='First light', ko='first light', tag=('Drop 02', '드롭 02'), acc='ink',
         dek=('24 objects, each with a name and a short description.', '이름과 짧은 설명이 붙은 물건 24개예요.'),
         hero='drop/img/d02_en_0.webp', hero_ko='drop/img/d02_ko_0.webp', stk=['street_lamp_2', 'crescent_moon_5']),
    dict(slug='impossible', en='Impossible objects', ko='불가능한 물건', tag=('Drop 03', '드롭 03'), acc='lilac',
         dek=('16 objects that cannot be made.', '만들 수 없는 물건 16개예요.'),
         hero='drop/img/i01_en_0.webp', hero_ko='drop/img/i01_ko_0.webp', stk=['key_2', 'umbrella_3']),
    dict(slug='posters', en='24 posters', ko='포스터 24장', tag=('Posters', '포스터'), acc='red',
         dek=('Each poster exists in English and in Korean.', '포스터마다 영어판과 한국어판이 있어요.'),
         hero='posters/img/en/06.webp', hero_ko='posters/img/ko/06.webp', stk=['bus_2', 'cloud_3']),
    dict(slug='sketchbook', en='The sketchbook', ko='스케치북', tag=('Drawings', '그림'), acc='cream',
         dek=('574 quick line drawings, left as they came.', '빠르게 그린 선 그림 574장이에요.'),
         hero='sketches/svg/bench_3.svg', stk=['sneaker_2', 'watermelon_3']),
    dict(slug='play', en='Things to open', ko='열어 볼 것', tag=('Guide', '안내'), acc='ink',
         dek=('Games, a map, films and the rest of the planet site.', '게임, 지도, 영상 같은 행성 사이트의 나머지예요.'),
         hero='sketches/svg/cx_planet_cat_2.svg', stk=['planet_ring_3', 'tape_reel_2']),
]
BY = {a['slug']: a for a in ARTICLES}
ACC = {'lilac': ('#B7AEE0', '#0E0B14'), 'cream': ('#F2EDE4', '#0E0B14'), 'red': ('#FF3B4E', '#0E0B14'), 'ink': ('#0E0B14', '#F2EDE4')}


# ---------------------------------------------------------------- shell
def head(B, title_en, title_ko, desc_en, desc_ko, og=None):
    og = og or 'planet/assets/character/B_MASTER_v3.png'
    t = f'{title_en} | pityplanet magazine'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<script>(function(){{var l=null;try{{l=localStorage.getItem('pp_lang')}}catch(e){{}}if(l!=='ko'&&l!=='en')l=(navigator.language||'').slice(0,2)==='ko'?'ko':'en';document.documentElement.lang=l;var T={json.dumps([t, f'{title_ko} | pityplanet 매거진'], ensure_ascii=False)};document.title=T[l==='ko'?1:0]}})()</script>
<title>{esc(t)}</title><meta name="description" content="{esc(desc_en)}">
<meta property="og:title" content="{esc(t)}"><meta property="og:description" content="{esc(desc_en)}"><meta property="og:image" content="{SITE}{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{B}planet/assets/character/expressions/e01_normal.png">
<link rel="stylesheet" href="{B}mag/mag.css"></head><body>'''


def nav(B):
    return f'''<header class="top"><div class="in">
<a class="brand" href="{B}" aria-label="pityplanet magazine"><img src="{B}planet/assets/logo/wordmark_ink_transparent.png" alt="pityplanet" width="1930" height="452"><b class="hdf">{bi('magazine', '매거진')}</b></a>
<nav><a href="{B}issues/">{bi('Issues', '호 목록')}</a><a href="{B}about/">{bi('About', '소개')}</a><a class="pl" href="{B}planet/">{bi('The planet', '행성')} ↗</a></nav>
<button id="lg" type="button" aria-label="language"></button></div></header>'''


def foot(B):
    return f'''<footer class="ft"><div class="in"><img class="fl" src="{B}planet/assets/logo/wordmark_cream_transparent.png" alt="pityplanet" width="1930" height="452">
<div class="cols"><div><h4>{bi('Magazine', '매거진')}</h4><a href="{B}">{bi('Current issue', '최신호')}</a><a href="{B}issues/">{bi('All issues', '호 목록')}</a><a href="{B}about/">{bi('About', '소개')}</a></div>
<div><h4>{bi('Elsewhere', '다른 곳')}</h4><a href="{B}planet/">{bi('The planet site', '행성 사이트')}</a><a href="{IG}">Instagram @pityplanet</a></div>
<div><h4>{bi('Credits', '크레딧')}</h4><p>{bi('Handwriting and drawings @pityplanet', '손글씨와 그림 @pityplanet')}</p>
<p class="sm">Font: Miraero Normal © 2016 Damheo Lee, MIT License. Anton, SIL OFL 1.1. Hakgyoansim Godeunjemok B. <a href="{B}about/#fonts">{bi('Licenses', '라이선스')}</a></p></div></div></div></footer>
<div class="lb" id="lb" hidden><button type="button" aria-label="close">×</button><img alt=""></div>
<script src="{B}mag/mag.js"></script></body></html>'''


def sticker(B, name, cls, style=''):
    return f'<img class="stk {cls}" src="{B}planet/sketches/svg/{name}.svg" alt="" loading="lazy" style="{style}">'


def band(items, cls=''):
    one = ''.join(f'<span>{bi(esc(a), esc(b))}</span><i>●</i>' for a, b in items)
    return f'<div class="band {cls}" aria-hidden="true"><div>{one}{one}</div></div>'


TICK = [('pityplanet magazine', 'pityplanet 매거진'), ('Issue 01', '1호'), ('The cat', '고양이'), ('72 expressions', '표정 72개'),
        ('Eight instruments', '악기 여덟 개'), ('24 objects', '물건 24개'), ('24 posters', '포스터 24장'), ('574 drawings', '그림 574장')]


# ---------------------------------------------------------------- pages
def issue_block(B, art_base, cover=False):
    """Table of contents rows (used on home and issue page)."""
    rows = []
    for i, a in enumerate(ARTICLES, 1):
        bg, fg = ACC[a['acc']]
        hero = f"{B}planet/{a['hero']}"
        hero_ko = f"{B}planet/{a.get('hero_ko', a['hero'])}"
        rows.append(f'''<a class="row" href="{art_base}{a['slug']}/" data-pv="{hero}" data-pv-ko="{hero_ko}" style="--bg:{bg};--fg:{fg}">
<span class="n hdf">{i:02d}</span><span class="t hdf">{hd(a['en'], a['ko'])}</span>
<span class="d">{bi(esc(a['dek'][0]), esc(a['dek'][1]))}</span><span class="g">{bi(a['tag'][0], a['tag'][1])}</span><span class="ar">→</span></a>''')
    return '<div class="ix">' + ''.join(rows) + '</div>'


def page_home(B='', art_base='issues/01/'):
    h = head(B, 'Issue 01', '1호', 'pityplanet magazine, issue 01. The cat, 72 expressions, eight instruments, 24 objects, 24 posters and 574 drawings.',
             'pityplanet 매거진 1호. 고양이, 표정 72개, 악기 여덟 개, 물건 24개, 포스터 24장, 그림 574장.')
    covl = ''.join(f'<li><a href="{B}{art_base}{a["slug"]}/"><b>{i:02d}</b><span>{bi(esc(a["en"]), esc(a["ko"]))}</span></a></li>' for i, a in enumerate(ARTICLES, 1))
    body = f'''{nav(B)}<main>
<section class="cover"><div class="in">
<div class="cv-top"><span class="chip">{bi('Issue 01', '1호')}</span><span class="chip">{bi('December 2026', '2026년 12월')}</span><span class="chip">EN / 한국어</span></div>
<div class="big01 hdf" aria-hidden="true">01</div>
<img class="catimg" src="{B}planet/assets/character/B_MASTER_v3.png" alt="{esc('A black cat with a red reel on its tail')}" width="1336" height="1424">
{sticker(B, 'stars_4', 's1')}{sticker(B, 'cassette_tape_6', 's2')}{sticker(B, 'crescent_moon_2', 's3')}{sticker(B, 'tape_reel_5', 's4')}
<div class="cv-left"><h1 class="hdf mast"><img src="{B}planet/assets/logo/wordmark_ink_transparent.png" alt="pityplanet" width="1930" height="452"><span>{bi('magazine', '매거진')}</span></h1>
<p class="lede">{bi('The cat, the objects and the drawings made so far, in one issue.', '지금까지 만든 고양이, 물건, 그림을 한 호에 모았어요.')}</p>
<ol class="cl">{covl}</ol></div>
</div>{band(TICK, 'ink')}</section>
<section class="sec"><div class="in"><div class="kick">{bi('In this issue', '이번 호')}</div>{issue_block(B, B + art_base)}</div></section>
<section class="planetcta"><div class="in"><div><div class="kick">{bi('The planet site', '행성 사이트')}</div>
<h2 class="hdf">{hd('The first site is now at /planet/', '첫 번째 사이트는 /planet/에 있어요')}</h2>
<p>{bi('It has the games, the map, the sketchbook and the drops. Everything in this issue comes from it.', '게임, 지도, 스케치북, 드롭이 거기 있어요. 이번 호의 내용은 모두 그 사이트에서 가져왔어요.')}</p>
<a class="btn" href="{B}planet/">{bi('Open the planet site', '행성 사이트 열기')} →</a></div>
<img src="{B}planet/assets/character/expressions/p20_proud.png" alt="" loading="lazy"></div></section>
</main>{foot(B)}'''
    return h + body


def page_archive(B='../'):
    h = head(B, 'Issues', '호 목록', 'All issues of pityplanet magazine.', 'pityplanet 매거진의 모든 호예요.')
    body = f'''{nav(B)}<main><section class="pagehd lilac"><div class="in"><div class="kick">{bi('Archive', '아카이브')}</div><h1 class="hdf">{hd('Issues', '호 목록')}</h1>
<p class="lede">{bi('Every issue of the magazine, newest first.', '지금까지 낸 호를 최신순으로 모았어요.')}</p>{sticker(B, 'cx_planet_cat_4', 'hs')}</div></section>
<section class="sec"><div class="in"><a class="iss" href="{B}issues/01/"><div class="cv"><img src="{B}planet/assets/character/B_MASTER_v3.png" alt="" loading="lazy"><b class="hdf">01</b></div>
<div class="tx"><div class="kick">{bi('December 2026', '2026년 12월')}</div><h2 class="hdf">{hd('Issue 01', '1호')}</h2>
<p>{bi('The cat, 72 expressions, eight instruments, 24 objects, 16 impossible objects, 24 posters, the sketchbook and a guide to the planet site.', '고양이, 표정 72개, 악기 여덟 개, 물건 24개, 불가능한 물건 16개, 포스터 24장, 스케치북, 행성 사이트 안내가 들어 있어요.')}</p>
<span class="btn">{bi('Read issue 01', '1호 읽기')} →</span></div></a></div></section></main>{foot(B)}'''
    return h + body


def page_issue(B='../../'):
    h = head(B, 'Issue 01', '1호', 'Issue 01 of pityplanet magazine. Eight articles.', 'pityplanet 매거진 1호예요. 글이 여덟 편 있어요.')
    body = f'''{nav(B)}<main><section class="pagehd lilac"><div class="in"><div class="kick">{bi('December 2026', '2026년 12월')}</div><h1 class="hdf">{hd('Issue 01', '1호')}</h1>
<p class="lede">{bi('Eight articles. Each one can be read on its own.', '글이 여덟 편 있어요. 어느 것부터 읽어도 돼요.')}</p>{sticker(B, 'cx_cat_moon_3', 'hs')}</div></section>
<section class="sec"><div class="in">{issue_block(B, '')}</div></section></main>{foot(B)}'''
    return h + body


def page_about(B='../'):
    h = head(B, 'About', '소개', 'About pityplanet magazine.', 'pityplanet 매거진 소개예요.')
    body = f'''{nav(B)}<main><section class="pagehd red"><div class="in"><div class="kick">{bi('About', '소개')}</div><h1 class="hdf">{hd('About the magazine', '매거진 소개')}</h1>{sticker(B, 'cx_cat_headphones_2', 'hs')}</div></section>
<section class="sec"><div class="in prose">
<p class="first">{bi('pityplanet magazine is where the pityplanet project publishes its work in issues. An issue collects drawings, objects and posters that already exist.', 'pityplanet 매거진은 pityplanet 프로젝트가 작업을 호별로 내는 곳이에요. 한 호에는 이미 만들어 둔 그림, 물건, 포스터를 모아요.')}</p>
<p>{bi('Issue 01 is the first one. Every page has an English and a Korean version. The button at the top right switches between them.', '1호가 첫 번째예요. 모든 페이지에 영어판과 한국어판이 있고, 오른쪽 위 버튼으로 바꿔요.')}</p>
<p>{bi('The earlier pityplanet site is now at /planet/. The games, the map and the sketchbook are still there.', '이전 pityplanet 사이트는 /planet/으로 옮겼어요. 게임, 지도, 스케치북은 그대로 있어요.')}</p>
<p><a class="btn" href="{B}planet/">{bi('Open the planet site', '행성 사이트 열기')} →</a><a class="btn alt" href="{IG}">Instagram @pityplanet</a></p>
<h2 class="hdf" id="credits">{hd('Credits', '크레딧')}</h2>
<p>{bi('Handwriting and drawings @pityplanet', '손글씨와 그림 @pityplanet')}</p>
<h2 class="hdf" id="fonts">{hd('Fonts', '글꼴')}</h2>
<ul class="lic"><li>Miraero Normal © 2016 Damheo Lee, MIT License. <a href="{B}planet/fonts/LICENSE-MiraeroNormal.txt">{bi('License text', '라이선스 전문')}</a></li>
<li>Anton, SIL Open Font License 1.1. <a href="{B}mag/fonts/OFL-Anton.txt">{bi('License text', '라이선스 전문')}</a></li>
<li>Hakgyoansim Godeunjemok B. <a href="{B}mag/fonts/HakgyoansimGodeunjemokB_LICENSE.txt">{bi('License text', '라이선스 전문')}</a></li></ul>
</div></section></main>{foot(B)}'''
    return h + body


# ---- article bodies
def fig(src, alt='', big=None, cls=''):
    b = f' data-big="{big}"' if big else ''
    return f'<figure class="{cls}"{b}><img src="{src}" alt="{esc(alt)}" loading="lazy"></figure>'


def langimg(src_en, src_ko, alt='', big=True, cls=''):
    """one figure that swaps with the language"""
    out = ''
    for l, s in (('en', src_en), ('ko', src_ko)):
        out += f'<figure class="{l} {cls}"' + (f' data-big="{s}"' if big else '') + f'><img src="{s}" alt="{esc(alt)}" loading="lazy"></figure>'
    return out


def body_cat(B):
    P = B + 'planet/'
    pts = [
        ('Two triangle ears, the same size. Both grow straight out of the head.', '귀는 크기가 같은 세모 두 개예요. 둘 다 머리에서 바로 솟아요.'),
        ('Two small cream dots for eyes. They do not have to match.', '작은 크림색 점 두 개가 눈이에요. 완전히 똑같지 않아도 돼요.'),
        ('No mouth.', '입은 없어요.'),
        ('No arms either.', '팔도 없어요.'),
        ('Thin stick legs, short, a bit apart.', '가는 막대 다리예요. 짧고 조금 벌어져 있어요.'),
        ('The tail ends in a red reel. It is the only red on the cat.', '꼬리 끝에는 빨간 릴이 있어요. 고양이에게 빨강은 이것뿐이에요.'),
    ]
    rules = [
        ('Round black body. Solid black, no shading.', '몸은 둥글고 검어요. 속은 그냥 까맣게 칠해요.'),
        ('Colors are black, cream, red and lilac.', '색은 검정, 크림, 빨강, 연보라예요.'),
        ('If the cat has to say something, the words go on a handwritten sign.', '말해야 할 때는 손글씨 팻말에 적어요.'),
        ('It is drawn by hand, a little wobbly. The shape can fall apart.', '손으로 조금 삐뚤게 그려요. 모양이 무너져도 그대로 둬요.'),
    ]
    exp = ['e05_happy', 'e04_sleepy', 'e06_wink', 'p18_curious', 'p20_proud', 'x13_shy']
    pl = ''.join(f'<li><b class="hdf">{i}</b><p>{bi(esc(a), esc(b))}</p></li>' for i, (a, b) in enumerate(pts, 1))
    rl = ''.join(f'<li>{bi(esc(a), esc(b))}</li>' for a, b in rules)
    ex = ''.join(f'<img src="{P}assets/character/expressions/{n}.png" alt="" loading="lazy">' for n in exp)
    cats = ''.join(fig(f'{P}sketches/svg/black_cat_{n}.svg', 'a hand drawing of a black cat', f'{P}sketches/svg/black_cat_{n}.svg', 'sk') for n in (1, 2, 4, 6))
    return f'''<section class="sec"><div class="in prose"><p class="first">{bi('The cat is the character of pityplanet. It is a round black cat with a red reel at the end of its tail.', '고양이는 pityplanet의 캐릭터예요. 둥근 검은 고양이이고, 꼬리 끝에 빨간 릴이 달려 있어요.')}</p></div></section>
<section class="sec tint"><div class="in"><div class="kick">{bi('Six points', '여섯 가지')}</div><ol class="six">{pl}</ol></div></section>
<section class="sec"><div class="in two"><div><div class="kick">{bi('A few more rules', '규칙 몇 가지 더')}</div><ul class="rules">{rl}</ul></div>
<div class="exstrip">{ex}</div></div></section>
<section class="sec tint2"><div class="in"><div class="kick">{bi('From the sketchbook', '스케치북에서')}</div><div class="grid g4">{cats}</div></div></section>'''


def body_exp(B):
    P = B + 'planet/'
    ex = expressions()
    sets = [('Eyes', '눈', ex[:24], 'The first 24 change the eyes.', '앞의 24개는 눈이 달라져요.'),
            ('Ears and tail', '귀와 꼬리', ex[24:48], 'The next 24 change the ears and the tail.', '다음 24개는 귀와 꼬리가 달라져요.'),
            ('Marks', '표시', ex[48:], 'The last 24 add hearts, stars, tears and similar marks.', '마지막 24개는 하트, 별, 눈물 같은 표시가 붙어요.')]
    out = f'<section class="sec"><div class="in prose"><p class="first">{bi("The cat has no mouth, so the eyes, ears and tail do the work. There are 72 expressions in three sets of 24.", "입이 없어서 눈과 귀와 꼬리로 표현해요. 표정은 24개씩 세 묶음, 모두 72개예요.")}</p></div></section>'
    for i, (te, tk, items, de, dk) in enumerate(sets):
        cells = ''.join(f'<figure data-big="{P}assets/character/expressions/{f}"><img src="{P}assets/character/expressions/{f}" alt="{esc(en)}" loading="lazy"><figcaption>{bi(esc(en), esc(ko))}</figcaption></figure>' for f, en, ko in items)
        out += f'<section class="sec {"tint" if i % 2 == 0 else ""}"><div class="in"><div class="kick">{bi(te, tk)}</div><p class="sub">{bi(de, dk)}</p><div class="grid g6 pose">{cells}</div></div></section>'
    return out


def body_ins(B):
    P = B + 'planet/'
    cells = ''
    for it in DROP['ins']:
        e = [P + x.replace('../', '') for x in it['img']['en']]
        k = [P + x.replace('../', '') for x in it['img']['ko']]
        cells += f'''<article class="card"><div class="im">{langimg(e[0], k[0], it['en'], True)}</div><div class="cap"><b class="hdf">No.{it['n']}</b><h3>{bi(esc(it['en']), esc(it['ko']))}</h3></div></article>'''
    return f'''<section class="sec"><div class="in prose"><p class="first">{bi('Drop 01 is eight instruments, numbered 1 to 8. Each one has a card with two pictures.', '드롭 01은 악기 여덟 개예요. 1번부터 8번까지 번호가 있고, 카드마다 그림이 두 장씩 있어요.')}</p>
<p>{bi('The instruments can be played on the planet site.', '악기는 행성 사이트에서 연주할 수 있어요.')}</p><p><a class="btn" href="{P}instruments/">{bi('Play the instruments', '악기 연주하기')} →</a></p></div></section>
<section class="sec tint"><div class="in"><div class="grid g4 cards">{cells}</div></div></section>'''


def catalog(B, key, prefix_en, prefix_ko, intro_en, intro_ko):
    P = B + 'planet/drop/'
    cells = ''
    for it in DROP[key]:
        te, tk = P + it['thumb']['en'], P + it['thumb']['ko']
        be, bk = P + it['img']['en'][0], P + it['img']['ko'][0]
        cells += f'''<article class="item"><div class="im">{langimg(te, tk, it['en'], False)}<span class="zm" data-big="{be}" data-big-ko="{bk}"></span></div>
<div class="cap"><b class="hdf">{it['n']:02d}</b><h3>{bi(esc(it['en']), esc(it['ko']))}</h3><p>{bi(esc(it['cen']), esc(it['cko']))}</p></div></article>'''
    return f'''<section class="sec"><div class="in prose"><p class="first">{bi(intro_en, intro_ko)}</p><p><a class="btn" href="{B}planet/drop/">{bi('See it on the planet site', '행성 사이트에서 보기')} →</a></p></div></section>
<section class="sec tint"><div class="in"><div class="grid g3 items">{cells}</div></div></section>'''


def body_posters(B):
    P = B + 'planet/posters/img/'
    cells = ''
    for n in range(1, 25):
        q = f'{n:02d}'
        cells += f'<figure class="pos" data-big="{P}en/{q}.webp" data-big-ko="{P}ko/{q}.webp"><img class="en" src="{P}en/t{q}.webp" alt="poster {q}" loading="lazy"><img class="ko" src="{P}ko/t{q}.webp" alt="포스터 {q}" loading="lazy"><figcaption>{q}</figcaption></figure>'
    return f'''<section class="sec"><div class="in prose"><p class="first">{bi('There are 24 posters. Each one exists in English and in Korean. Click a poster to enlarge it.', '포스터는 24장이에요. 영어판과 한국어판이 따로 있어요. 누르면 크게 볼 수 있어요.')}</p>
<p><a class="btn" href="{B}planet/posters/">{bi('See them on the planet site', '행성 사이트에서 보기')} →</a></p></div></section>
<section class="sec tint"><div class="in"><div class="grid g4 posters">{cells}</div></div></section>'''


def body_sketch(B):
    P = B + 'planet/sketches/svg/'
    total, pick = sketches()
    cells = ''.join(f'<figure data-big="{P}{n}"><img src="{P}{n}" alt="" loading="lazy"></figure>' for n in pick)
    return f'''<section class="sec"><div class="in prose"><p class="first">{bi(f'The sketchbook has {total} quick line drawings. Most of them are things such as azalea, banjo, key, sneaker, bench and bell. There is no cat in most of them.', f'스케치북에는 빠르게 그린 선 그림이 {total}장 있어요. 철쭉, 밴조, 열쇠, 신발, 벤치, 종 같은 물건이 대부분이고 고양이는 거의 없어요.')}</p>
<p>{bi('Lines that came out crooked were left crooked. This page shows ' + str(len(pick)) + ' of them.', '삐뚤게 나온 선은 그대로 뒀어요. 이 페이지에는 그중 ' + str(len(pick)) + '장을 실었어요.')}</p>
<p><a class="btn" href="{B}planet/sketches/">{bi(f'See all {total}', f'{total}장 모두 보기')} →</a></p></div></section>
<section class="sec"><div class="in"><div class="grid g6 sk">{cells}</div></div></section>'''


def body_play(B):
    P = B + 'planet/'
    items = [
        ('Escape', '방탈출', 'escape/', 'Walk around a room with the arrow keys and find a way out.', '방향키로 방을 돌아다니며 나갈 길을 찾아요.', 'cx_cafe_2'),
        ('Stories', '이야기', 'twine/', 'Short stories where you choose what happens.', '읽으면서 고르는 짧은 이야기예요.', 'cx_picnic_3'),
        ('Instruments', '악기', 'instruments/', 'Play the eight instruments from drop 01.', '드롭 01의 악기 여덟 개를 연주해요.', 'boombox_3'),
        ('Pixel walk', '픽셀 산책', 'pixelgame/', 'A side-scrolling walk for the cat.', '고양이와 옆으로 걷는 횡스크롤이에요.', 'cx_city_night_2'),
        ('Map', '지도', 'map/', 'Hover or tap things. Drag to move the map, scroll to zoom.', '물건에 마우스를 올리거나 눌러 보세요. 끌면 지도가 움직이고, 휠로 확대해요.', 'cx_mountain_village_3'),
        ('Doodles and paint', '낙서와 칠하기', 'doodles/', 'Hand drawings. Pick one to color it in the paint tab.', '손그림 모음이에요. 하나 고르면 바로 칠할 수 있어요.', 'cx_garden_2'),
        ('Films', '영상', 'films/', 'Everything that moves, in one place. Press play.', '움직이는 건 전부 여기 모았어요. 재생을 눌러 보세요.', 'vinyl_record_4'),
        ('World bible', '세계관 바이블', 'about/#bible', 'World bible, five pages.', '세계관 바이블 다섯 쪽이에요.', 'cx_tiger_forest_2'),
        ('Lookbook zine', '룩북 진', 'about/#zine', 'A lookbook zine in English and Korean.', '영어판과 한국어판이 있는 룩북 진이에요.', 'cx_fish_bowl_3'),
        ('Instagram', '인스타그램', None, '@pityplanet', '@pityplanet', 'cx_band_3'),
    ]
    cells = ''
    for i, (te, tk, href, de, dk, sk) in enumerate(items, 1):
        link = IG if href is None else P + href
        cells += f'''<a class="pick" href="{link}"><span class="im"><img src="{P}sketches/svg/{sk}.svg" alt="" loading="lazy"></span><span class="n hdf">{i:02d}</span><h3 class="hdf">{hd(te, tk)}</h3><p>{bi(esc(de), esc(dk))}</p><span class="ar">↗</span></a>'''
    return f'''<section class="sec"><div class="in prose"><p class="first">{bi('Everything below is on the planet site. Each card opens the page.', '아래는 모두 행성 사이트에 있어요. 카드를 누르면 해당 페이지가 열려요.')}</p></div></section>
<section class="sec tint"><div class="in"><div class="grid g2 picks">{cells}</div></div></section>'''


BODY = {'the-cat': body_cat, 'expressions': body_exp, 'instruments': body_ins,
        'first-light': lambda B: catalog(B, 'drop', '', '', 'Drop 02 is called first light. It has 24 objects. Each one has a name and a short description.', '드롭 02의 이름은 first light예요. 물건이 24개 있고, 이름과 짧은 설명이 하나씩 붙어 있어요.'),
        'impossible': lambda B: catalog(B, 'imp', '', '', 'Drop 03 has 16 impossible objects. Each one has a name and a short description.', '드롭 03에는 불가능한 물건이 16개 있어요. 이름과 짧은 설명이 하나씩 붙어 있어요.'),
        'posters': body_posters, 'sketchbook': body_sketch, 'play': body_play}


def page_article(i, B='../../../'):
    a = ARTICLES[i]
    bg, fg = ACC[a['acc']]
    h = head(B, a['en'], a['ko'], a['dek'][0], a['dek'][1], og='planet/' + a['hero'])
    hero = f"{B}planet/{a['hero']}"
    hero_ko = f"{B}planet/{a.get('hero_ko', a['hero'])}"
    himg = (f'<img class="en" src="{hero}" alt=""><img class="ko" src="{hero_ko}" alt="">' if hero != hero_ko else f'<img src="{hero}" alt="">')
    cls = 'hr-svg' if a['hero'].endswith('.svg') else ('hr-cut' if a['hero'].endswith('.png') else 'hr-photo')
    nx = ARTICLES[(i + 1) % len(ARTICLES)]
    nbg, nfg = ACC[nx['acc']]
    stk = sticker(B, a['stk'][0], 'a1') + sticker(B, a['stk'][1], 'a2')
    body = f'''{nav(B)}<main><article>
<header class="ahead" style="--bg:{bg};--fg:{fg}"><div class="in"><div class="at"><div class="kick">{bi('Issue 01', '1호')} · {i + 1:02d} / {len(ARTICLES):02d} · {bi(a['tag'][0], a['tag'][1])}</div>
<h1 class="hdf">{hd(a['en'], a['ko'])}</h1><p class="lede">{bi(esc(a['dek'][0]), esc(a['dek'][1]))}</p></div>
<div class="ah {cls}">{himg}</div>{stk}</div></header>
{BODY[a['slug']](B)}
<section class="next" style="--bg:{nbg};--fg:{nfg}"><a href="{B}issues/01/{nx['slug']}/"><div class="kick">{bi('Next', '다음 글')} · {(i + 1) % len(ARTICLES) + 1:02d}</div><div class="nt hdf">{hd(nx['en'], nx['ko'])} →</div></a>
<div class="in"><a class="back" href="{B}issues/01/">← {bi('All of issue 01', '1호 전체')}</a></div></section>
</article></main>{foot(B)}'''
    return h + body


# ---------------------------------------------------------------- assets
CSS = r'''@font-face{font-family:'Miraero';src:url(../planet/fonts/MiraeroNormal.woff2) format('woff2');font-display:swap}
@font-face{font-family:'MagAnton';src:url(fonts/Anton.woff2) format('woff2');font-display:swap}
@font-face{font-family:'MagGodeun';src:url(fonts/HakgyoansimGodeunjemokB.woff2) format('woff2');font-display:swap}
:root{--k:#0E0B14;--c:#F2EDE4;--r:#FF3B4E;--l:#B7AEE0;--w:1280px}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--c);color:var(--k);font:17px/1.7 'Miraero',monospace;overflow-x:hidden}
a{color:inherit}img{max-width:100%;height:auto}
html[lang=ko] .en,html[lang=en] .ko{display:none!important}
.in{max-width:var(--w);margin:0 auto;padding:0 24px;position:relative}
.hdf{font-family:'MagAnton','Miraero',sans-serif;font-weight:400;letter-spacing:.005em}
html[lang=ko] .hdf{font-family:'MagGodeun','MagAnton','Miraero',sans-serif;letter-spacing:-.01em}
.kick{font-size:13px;letter-spacing:.16em;text-transform:uppercase;margin:0 0 14px}
.btn{display:inline-block;font:inherit;font-size:17px;text-decoration:none;background:var(--r);color:var(--k);border:3px solid var(--k);padding:9px 18px;box-shadow:5px 5px 0 var(--k);margin:0 14px 14px 0;transition:transform .1s,box-shadow .1s}
.btn:hover{transform:translate(3px,3px);box-shadow:2px 2px 0 var(--k)}.btn.alt{background:var(--c)}
.stk{position:absolute;mix-blend-mode:multiply;pointer-events:none;user-select:none}
/* top bar */
.top{position:sticky;top:0;z-index:30;background:var(--c);border-bottom:3px solid var(--k)}
.top .in{display:flex;align-items:center;gap:22px;height:68px}
.brand{display:flex;align-items:flex-end;gap:8px;text-decoration:none}.brand img{height:44px;width:auto;display:block}.brand b{font-size:22px;line-height:1;padding-bottom:5px;text-transform:uppercase;color:var(--r)}
.top nav{display:flex;gap:6px 22px;margin-left:auto;font-size:15px}.top nav a{text-decoration:none;border-bottom:3px solid transparent;padding:2px 0}.top nav a:hover{border-bottom-color:var(--r)}.top nav .pl{background:var(--k);color:var(--c);padding:2px 10px;border:0}.top nav .pl:hover{background:var(--r);color:var(--k)}
#lg{font:inherit;font-size:14px;background:var(--r);color:var(--k);border:3px solid var(--k);padding:4px 11px;cursor:pointer}#lg:hover{background:var(--l)}
/* ticker */
.band{background:var(--k);color:var(--c);overflow:hidden;white-space:nowrap;font-size:15px;letter-spacing:.1em;text-transform:uppercase;border-top:3px solid var(--k);position:relative;z-index:6}
.band div{display:inline-block;padding:11px 0;animation:mq 60s linear infinite}.band span{margin:0 22px}.band i{color:var(--r);font-style:normal}
@keyframes mq{to{transform:translateX(-50%)}}
/* cover */
.cover{background:var(--l);position:relative;overflow:hidden;border-bottom:3px solid var(--k)}
.cover>.in{min-height:calc(100vh - 68px - 46px);min-height:calc(100svh - 114px);display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);align-items:center;padding-top:24px;padding-bottom:30px}
.cv-top{position:absolute;top:18px;right:24px;display:flex;gap:8px;z-index:4;flex-wrap:wrap;justify-content:flex-end}
.chip{border:3px solid var(--k);background:var(--c);padding:3px 11px;font-size:13px;letter-spacing:.08em;text-transform:uppercase}
.big01{position:absolute;right:-1vw;bottom:-5vw;font-size:min(46vw,640px);line-height:.8;color:var(--r);-webkit-text-stroke:4px var(--k);z-index:1;pointer-events:none;user-select:none}
.catimg{position:absolute;right:max(24px,6vw);bottom:20px;height:min(80%,720px);width:auto;z-index:2;transform:rotate(-3deg);filter:drop-shadow(8px 8px 0 rgba(14,11,20,.9));max-width:52vw;object-fit:contain}
.cv-left{grid-column:1;position:relative;z-index:3;padding-top:34px}
.mast{margin:0 0 8px;display:flex;align-items:flex-end;gap:12px;flex-wrap:wrap}.mast img{width:min(420px,60vw);height:auto;display:block}.mast span{font-size:clamp(24px,3.4vw,44px);text-transform:uppercase;line-height:1;color:var(--r);-webkit-text-stroke:1.5px var(--k);padding-bottom:6px}
.lede{font-size:clamp(17px,1.7vw,21px);max-width:34em;margin:6px 0 20px}
.cl{list-style:none;margin:0;padding:0;max-width:430px}.cl li{border-top:3px solid var(--k)}.cl li:last-child{border-bottom:3px solid var(--k)}
.cl a{display:flex;gap:14px;align-items:baseline;text-decoration:none;padding:6px 6px;background:rgba(242,237,228,.0);transition:background .12s,padding .12s}
.cl a:hover{background:var(--c);padding-left:16px}.cl b{font-family:'MagAnton',sans-serif;font-weight:400;color:var(--r);-webkit-text-stroke:.6px var(--k);font-size:18px;min-width:26px}.cl span{font-size:16px}
.s1{width:170px;right:46%;top:10%;transform:rotate(-12deg);z-index:2}.s2{width:220px;right:3%;top:14%;transform:rotate(9deg);z-index:3}.s3{width:170px;right:44%;bottom:8%;transform:rotate(14deg);z-index:2}.s4{width:190px;right:1%;bottom:10%;transform:rotate(-8deg);z-index:3}
/* sections */
.sec{padding:64px 0}.sec.tint{background:#E9E2D6;border-block:3px solid var(--k)}.sec.tint2{background:var(--l);border-block:3px solid var(--k)}
.pagehd{border-bottom:3px solid var(--k);padding:70px 0 54px;position:relative;overflow:hidden}.pagehd.lilac{background:var(--l)}.pagehd.red{background:var(--r)}
.pagehd h1{font-size:clamp(60px,12vw,190px);line-height:.95;margin:0 0 14px;text-transform:uppercase}html[lang=ko] .pagehd h1{text-transform:none}
.pagehd .hs{position:absolute;right:30px;top:20px;width:min(300px,34vw);transform:rotate(6deg)}
/* contents rows */
.ix{border-top:3px solid var(--k)}
.row{display:grid;grid-template-columns:72px minmax(0,1.3fr) minmax(0,1.5fr) auto 40px;gap:18px;align-items:center;padding:20px 12px;border-bottom:3px solid var(--k);text-decoration:none;background:transparent;transition:background .15s,color .15s,padding .15s}
.row:hover,.row:focus-visible{background:var(--bg);color:var(--fg);padding-left:24px}
.row .n{font-size:28px;color:var(--r);-webkit-text-stroke:1px var(--k)}.row .t{font-size:clamp(30px,4.6vw,66px);line-height:1;text-transform:uppercase}html[lang=ko] .row .t{text-transform:none}
.row .d{font-size:15px}.row .g{font-size:12px;letter-spacing:.14em;text-transform:uppercase;border:2px solid currentColor;padding:2px 8px}.row .ar{font-size:28px}
.pv{position:fixed;left:0;top:0;width:260px;pointer-events:none;z-index:40;border:3px solid var(--k);background:var(--c);box-shadow:6px 6px 0 var(--k);opacity:0;transform:translate(-999px,0) rotate(-4deg);transition:opacity .12s}.pv.on{opacity:1}.pv img{display:block;width:100%;height:auto;max-height:340px;object-fit:contain}
.planetcta{background:var(--r);border-block:3px solid var(--k);padding:70px 0}.planetcta .in{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:30px;align-items:center}
.planetcta h2{font-size:clamp(38px,6vw,88px);line-height:1;margin:0 0 14px;text-transform:uppercase}html[lang=ko] .planetcta h2{text-transform:none}.planetcta img{width:min(300px,100%);justify-self:center;transform:rotate(4deg);filter:drop-shadow(6px 6px 0 #0E0B14)}
.btn.plain{background:var(--c)}
/* archive */
.iss{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:40px;align-items:center;text-decoration:none;border:3px solid var(--k);background:var(--l);box-shadow:10px 10px 0 var(--k);padding:30px;max-width:980px}
.iss .cv{position:relative;aspect-ratio:1;background:var(--c);border:3px solid var(--k);display:grid;place-items:center;overflow:hidden}.iss .cv img{height:86%;width:auto}.iss .cv b{position:absolute;left:10px;top:2px;font-size:70px;color:var(--r);-webkit-text-stroke:2px var(--k);font-weight:400}
.iss h2{font-size:clamp(40px,6vw,80px);margin:0 0 10px;line-height:1;text-transform:uppercase}html[lang=ko] .iss h2{text-transform:none}
/* article */
.ahead{background:var(--bg);color:var(--fg);border-bottom:3px solid var(--k);overflow:hidden;position:relative}
.ahead .in{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:36px;align-items:center;padding-top:64px;padding-bottom:64px}
.ahead h1{font-size:clamp(56px,10.5vw,170px);line-height:.92;margin:0 0 20px;text-transform:uppercase;overflow-wrap:anywhere}html[lang=ko] .ahead h1{text-transform:none;font-size:clamp(50px,9vw,150px)}
.ahead .kick{color:inherit}.ahead .lede{font-size:clamp(18px,2vw,24px)}
.ah{display:grid;place-items:center;position:relative;z-index:2}.ah img{max-height:560px;width:auto;max-width:100%;display:block}
.ah.hr-cut img{transform:rotate(-3deg);filter:drop-shadow(8px 8px 0 rgba(14,11,20,.9))}.ah.hr-photo img{border:3px solid var(--k);box-shadow:10px 10px 0 var(--k);transform:rotate(2deg)}
.ah.hr-svg{background:var(--c);border:3px solid var(--k);box-shadow:10px 10px 0 var(--k);padding:12px;transform:rotate(2deg)}.ah.hr-svg img{mix-blend-mode:multiply}
.a1{width:130px;left:-10px;bottom:20px;transform:rotate(-10deg);z-index:1}.a2{width:140px;right:5%;top:12px;transform:rotate(12deg);z-index:3}
.ahead[style*="#0E0B14"] .stk{mix-blend-mode:screen;filter:invert(1)}
.prose{max-width:860px}.prose p{margin:0 0 18px}.prose .first{font-size:clamp(21px,2.6vw,32px);line-height:1.45}.prose h2{font-size:clamp(34px,5vw,60px);margin:44px 0 12px;line-height:1;text-transform:uppercase}html[lang=ko] .prose h2{text-transform:none}
.sub{margin:0 0 22px;font-size:18px}.lic{padding-left:20px}.lic li{margin-bottom:8px}
.grid{display:grid;gap:22px}.g2{grid-template-columns:repeat(2,minmax(0,1fr))}.g3{grid-template-columns:repeat(3,minmax(0,1fr))}.g4{grid-template-columns:repeat(4,minmax(0,1fr))}.g6{grid-template-columns:repeat(6,minmax(0,1fr))}
figure{margin:0}[data-big]{cursor:zoom-in}
.sk figure,.grid.g4 .sk{background:var(--c);border:3px solid var(--k);padding:6px;box-shadow:5px 5px 0 var(--k)}.sk img{mix-blend-mode:multiply;display:block;width:100%}
.sk{}
.pose figure{background:var(--c);border:3px solid var(--k);padding:8px;text-align:center;box-shadow:5px 5px 0 var(--k);transition:transform .12s}.pose figure:hover{transform:translate(-2px,-3px) rotate(-1.5deg)}.pose img{width:100%;display:block}.pose figcaption{font-size:13px;line-height:1.3;margin-top:4px}
.six{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}.six li{background:var(--c);border:3px solid var(--k);box-shadow:6px 6px 0 var(--k);padding:18px 20px}.six b{font-size:64px;line-height:1;color:var(--r);-webkit-text-stroke:2px var(--k);font-weight:400;display:block}.six p{margin:6px 0 0;font-size:17px}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px;align-items:center}.rules{padding-left:20px;font-size:18px}.rules li{margin-bottom:10px}
.exstrip{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.exstrip img{width:100%;background:var(--c);border:3px solid var(--k);padding:6px;box-shadow:4px 4px 0 var(--k)}
.sk-wrap{}
.card{background:var(--c);border:3px solid var(--k);box-shadow:6px 6px 0 var(--k)}.card .im img{display:block;width:100%}.card .cap{display:flex;gap:10px;align-items:baseline;padding:10px 14px;border-top:3px solid var(--k)}.card h3{font-size:17px;margin:0;font-weight:400}.card .cap b{color:var(--r);-webkit-text-stroke:.6px var(--k);font-size:22px}
.item{background:var(--c);border:3px solid var(--k);box-shadow:6px 6px 0 var(--k);display:flex;flex-direction:column}.item .im{position:relative}.item .im img{display:block;width:100%}.item .zm{position:absolute;inset:0}.item .cap{padding:12px 16px 16px;border-top:3px solid var(--k);flex:1}.item .cap b{color:var(--r);-webkit-text-stroke:.6px var(--k);font-size:26px;display:block;line-height:1}.item h3{font-size:19px;margin:4px 0 6px;font-weight:400;text-transform:uppercase}html[lang=ko] .item h3{text-transform:none}.item p{margin:0;font-size:15px;line-height:1.55}
.posters .pos{background:var(--c);border:3px solid var(--k);box-shadow:5px 5px 0 var(--k);padding:6px;transition:transform .12s}.posters .pos:hover{transform:translate(-2px,-3px) rotate(-1deg)}.pos img{display:block;width:100%}.pos figcaption{font-size:12px;padding-top:4px}
.pick{position:relative;display:grid;grid-template-columns:150px 1fr;gap:4px 18px;align-items:center;text-decoration:none;background:var(--c);border:3px solid var(--k);box-shadow:6px 6px 0 var(--k);padding:16px 44px 16px 16px;transition:transform .1s,box-shadow .1s}
.pick:hover{transform:translate(3px,3px);box-shadow:3px 3px 0 var(--k);background:#fff8ee}.pick .im{grid-row:1/4;background:var(--c);border:2px solid var(--k);padding:4px}.pick .im img{display:block;width:100%;mix-blend-mode:multiply}.pick .n{font-size:15px;color:var(--r);-webkit-text-stroke:.5px var(--k)}.pick h3{font-size:30px;margin:0;line-height:1;text-transform:uppercase}html[lang=ko] .pick h3{text-transform:none}.pick p{margin:0;font-size:15px}.pick .ar{position:absolute;right:14px;top:10px;font-size:26px}
.next{background:var(--bg);color:var(--fg);border-top:3px solid var(--k);padding:54px 0 28px}.next>a{display:block;max-width:var(--w);margin:0 auto;padding:0 24px;text-decoration:none}.next .nt{font-size:clamp(40px,8vw,120px);line-height:1;text-transform:uppercase}html[lang=ko] .next .nt{text-transform:none}.next:hover .nt{text-decoration:underline;text-decoration-thickness:4px}
.next .back{display:inline-block;margin-top:26px;font-size:15px}
/* footer */
.ft{background:var(--k);color:var(--c);padding:54px 0 40px;font-size:14px;border-top:3px solid var(--k)}.ft .fl{width:min(380px,70%);display:block;margin-bottom:26px}.ft .cols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:30px}.ft h4{font-weight:400;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--l);margin:0 0 10px}.ft a{display:block;color:var(--c);margin-bottom:6px}.ft p{margin:0 0 8px;color:#cfc8d9}.ft .sm a{display:inline;color:var(--l)}.ft .sm{font-size:12px}
/* lightbox */
.lb{position:fixed;inset:0;z-index:100;background:rgba(14,11,20,.92);display:flex;align-items:center;justify-content:center;padding:24px;cursor:zoom-out}.lb[hidden]{display:none}.lb img{max-width:100%;max-height:100%;object-fit:contain;background:var(--c);border:3px solid var(--k)}.lb button{position:absolute;right:16px;top:10px;font:inherit;font-size:34px;color:var(--c);background:none;border:0;cursor:pointer}
@media(max-width:980px){.row{grid-template-columns:48px 1fr 32px;gap:6px 12px}.row .d,.row .g{display:none}.row .t{grid-column:2}.row .ar{grid-column:3;grid-row:1}.cover>.in{grid-template-columns:1fr;padding-bottom:0}.catimg{position:relative;right:auto;bottom:auto;margin:10px auto -4px;display:block;max-width:76vw;height:auto;max-height:50vh;order:2}.cv-left{padding-top:56px}.big01{font-size:62vw;bottom:-8vw}.cover .stk{display:none}.ahead .in,.two,.planetcta .in,.iss{grid-template-columns:1fr}.g4,.g6{grid-template-columns:repeat(3,minmax(0,1fr))}.g3{grid-template-columns:repeat(2,minmax(0,1fr))}.six{grid-template-columns:repeat(2,minmax(0,1fr))}.pagehd .hs{opacity:.5}.ft .cols{grid-template-columns:1fr}}
@media(max-width:600px){body{font-size:16px}.top .in{gap:10px;height:60px}.brand img{height:34px}.brand b{font-size:16px}.top nav{gap:4px 10px;font-size:13px}.top nav a:not(.pl):first-child{display:none}.g2,.g3,.g4,.six{grid-template-columns:repeat(2,minmax(0,1fr))}.g2,.picks{grid-template-columns:1fr}.g6{grid-template-columns:repeat(3,minmax(0,1fr))}.six{grid-template-columns:1fr}.items{grid-template-columns:1fr}.pick{grid-template-columns:96px 1fr}.cv-top{position:static;padding:12px 24px 0;justify-content:flex-start}.in{padding:0 16px}}
@media(prefers-reduced-motion:reduce){.band div{animation:none}html{scroll-behavior:auto}*{transition:none!important}}
'''

JS = r'''(function(){
var d=document,h=d.documentElement;
function lang(){return h.lang==='ko'?'ko':'en'}
var b=d.getElementById('lg');
function paint(){if(b)b.textContent=lang()==='ko'?'EN':'한국어';var l=lang();d.title=(d.title||'');}
if(b){b.onclick=function(){var n=lang()==='ko'?'en':'ko';try{localStorage.setItem('pp_lang',n);localStorage.setItem('pl',n)}catch(e){}h.lang=n;paint();retitle()};paint();}
function retitle(){}
/* lightbox */
var lb=d.getElementById('lb'),li=lb&&lb.querySelector('img');
function openBig(e){var t=e.target.closest('[data-big]');if(!t||!lb)return;var s=(lang()==='ko'&&t.getAttribute('data-big-ko'))||t.getAttribute('data-big');if(!s)return;e.preventDefault();li.src=s;lb.hidden=false}
d.addEventListener('click',openBig);
if(lb){lb.addEventListener('click',function(){lb.hidden=true;li.src=''});d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!lb.hidden){lb.hidden=true}})}
/* hover preview on contents rows */
if(matchMedia('(hover:hover)').matches){
var rows=d.querySelectorAll('.row[data-pv]');
if(rows.length){var pv=d.createElement('div');pv.className='pv';pv.innerHTML='<img alt="">';d.body.appendChild(pv);var im=pv.firstChild;
rows.forEach(function(r){r.addEventListener('mouseenter',function(){im.src=(lang()==='ko'&&r.getAttribute('data-pv-ko'))||r.getAttribute('data-pv');pv.classList.add('on')});
r.addEventListener('mouseleave',function(){pv.classList.remove('on')});
r.addEventListener('mousemove',function(e){var x=Math.min(e.clientX+28,innerWidth-290),y=Math.max(10,Math.min(e.clientY-120,innerHeight-360));pv.style.transform='translate('+x+'px,'+y+'px) rotate(-4deg)'})})}
}
})();
'''

NOT_FOUND = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>pityplanet</title>
<script>
(function(){var base='/pityplanet/',p=location.pathname;if(p.indexOf(base)!==0)return;var rest=p.slice(base.length);var top=rest.split('/')[0];
var old=__OLD__;
if(old.indexOf(top)>-1&&top!==''){location.replace(base+'planet/'+rest+location.search+location.hash);return}
document.addEventListener('DOMContentLoaded',function(){document.body.hidden=false})})();
</script><style>body{font:18px/1.6 monospace;background:#F2EDE4;color:#0E0B14;margin:0;padding:60px 24px;text-align:center}a{color:#0E0B14}</style></head>
<body hidden><p>This page does not exist. 이 페이지는 없어요.</p><p><a href="/pityplanet/">pityplanet magazine</a> · <a href="/pityplanet/planet/">planet</a></p></body></html>'''


def write(path, s):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f: f.write(s)


def fonts():
    d = os.path.join(ROOT, 'mag/fonts')
    os.makedirs(d, exist_ok=True)
    src = os.environ.get('FONT_SRC', '/mnt/project-files/pityplanet/fonts')
    anton = os.environ.get('ANTON', '/tmp/f/Anton.ttf')
    from fontTools import subset
    from fontTools.ttLib import TTFont

    def sub(infile, out, text=None, unicodes=None):
        opt = subset.Options(); opt.flavor = 'woff2'; opt.layout_features = ['*']
        f = TTFont(infile)
        s = subset.Subsetter(opt)
        if text is not None: s.populate(text=text)
        else: s.populate(unicodes=unicodes)
        s.subset(f)
        f.flavor = 'woff2'; f.save(out)
    if not os.path.exists(os.path.join(d, 'Anton.woff2')):
        sub(anton, os.path.join(d, 'Anton.woff2'), unicodes=list(range(0x20, 0x250)))
    sub(os.path.join(src, 'HakgyoansimGodeunjemokB.otf'), os.path.join(d, 'HakgyoansimGodeunjemokB.woff2'),
        text=''.join(sorted(KO_HD)) + ' 0123456789.,/-:()+&abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
    for a, b in (('HakgyoansimGodeunjemokB_LICENSE.txt', 'HakgyoansimGodeunjemokB_LICENSE.txt'),):
        shutil.copy(os.path.join(src, a), os.path.join(d, b))
    if os.path.exists('/tmp/f/OFL.txt'): shutil.copy('/tmp/f/OFL.txt', os.path.join(d, 'OFL-Anton.txt'))


def main():
    pages = {
        'index.html': page_home('', 'issues/01/'),
        'issues/index.html': page_archive('../'),
        'issues/01/index.html': page_issue('../../'),
        'about/index.html': page_about('../'),
    }
    for i, a in enumerate(ARTICLES):
        pages[f"issues/01/{a['slug']}/index.html"] = page_article(i)
    for p, s in pages.items(): write(p, s)
    write('mag/mag.css', CSS); write('mag/mag.js', JS)
    old = sorted(n for n in os.listdir(PL) if os.path.isdir(os.path.join(PL, n)))
    write('404.html', NOT_FOUND.replace('__OLD__', json.dumps(old + ['explore.html'])))
    write('.nojekyll', '')
    fonts()
    print('pages', len(pages), 'ko glyphs', len(KO_HD))


if __name__ == '__main__':
    main()
