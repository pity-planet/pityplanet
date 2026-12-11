#!/usr/bin/env python3
"""Builds the "wobble" magazine (site root). Drawings come from planet/.
Run:  python3 tools/magazine/build.py   (needs fonttools + brotli)
Output: index.html, issues/, about/, 404.html, mag/ (css, js, fonts).
Text lives in this file. Every string is bilingual (en/ko spans)."""
import json, os, re, html, shutil

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PL = os.path.join(ROOT, 'planet')
SITE = 'https://pity-planet.github.io/pityplanet/'
IG = 'https://www.instagram.com/pityplanet/'
KO_HD = set('wobble물건')


def esc(s): return html.escape(s, quote=True)
def bi(en, ko): return f'<span class="en">{en}</span><span class="ko">{ko}</span>'
def hd(en, ko):
    KO_HD.update(ko)
    return bi(esc(en), esc(ko))


# ---------------------------------------------------------------- data
KO_THINGS = {'azalea': '철쭉', 'bench': '벤치', 'bicycle': '자전거', 'bird_on_wire': '전깃줄의 새', 'black_cat': '검은 고양이', 'boombox': '붐박스',
             'bus': '버스', 'camera': '카메라', 'cassette_tape': '카세트테이프', 'city_skyline': '도시 스카이라인', 'cloud': '구름', 'coffee_cup': '커피잔',
             'crescent_moon': '초승달', 'duck': '오리', 'fireworks': '불꽃놀이', 'fish': '물고기', 'ginkgo_leaf': '은행잎', 'guitar': '기타',
             'headphones': '헤드폰', 'key': '열쇠', 'microphone': '마이크', 'mountain': '산', 'piano_keys': '피아노 건반', 'pigeon': '비둘기',
             'planet_ring': '고리 행성', 'potted_plant': '화분', 'sneaker': '운동화', 'speaker': '스피커', 'stars': '별', 'street_lamp': '가로등',
             'tape_reel': '테이프 릴', 'tiger': '호랑이', 'umbrella': '우산', 'vending_machine': '자판기', 'vinyl_record': 'LP판', 'watermelon': '수박'}
KO_SCENES = {'band': '밴드', 'bike_lamp': '자전거와 램프', 'bird_wire_city': '전깃줄의 새와 도시', 'cafe': '카페', 'cat_bench_lamp': '벤치의 고양이와 램프',
             'cat_headphones': '헤드폰 쓴 고양이', 'cat_moon': '고양이와 달', 'cat_tape': '고양이와 테이프', 'city_night': '도시의 밤', 'ducks_pond': '연못의 오리',
             'fireworks_city': '도시의 불꽃놀이', 'fish_bowl': '어항', 'garden': '정원', 'mountain_village': '산마을', 'picnic': '소풍',
             'pigeons_roof': '지붕 위 비둘기', 'planet_cat': '행성과 고양이', 'tiger_forest': '숲의 호랑이'}
KO_GJ = {'azalea': '철쭉', 'baekban_table': '백반상', 'bus_stop': '버스 정류장', 'chungjang_sign': '충장로 간판', 'city_bus': '시내버스',
         'culture_center_roof': '문화전당 지붕', 'drum': '북', 'duck_pot': '오리 냄비', 'fan': '부채', 'fried_lettuce': '상추튀김', 'ginkgo_leaf': '은행잎',
         'ginkgo_tree': '은행나무', 'hanok_roof': '한옥 지붕', 'kimchi_jar': '김치 항아리', 'market_stall': '시장 가판', 'missionary_house': '선교사 사택',
         'mudeung_watermelon': '무등산 수박', 'mudeungsan': '무등산', 'otter': '수달', 'penguin': '펭귄', 'pigeon': '비둘기', 'roast_duck': '오리구이',
         'songjeong_station': '송정역', 'stepping_stones': '징검다리', 'stream_bridge': '개천 다리', 'street_lamp': '가로등', 'tiger': '호랑이',
         'tiger_cap': '호랑이 모자', 'train': '기차', 'tteokgalbi': '떡갈비', 'azalea_branch': '철쭉 가지', 'baseball': '야구', 'crane': '두루미',
         'deer': '사슴', 'hanok': '한옥', 'lantern': '등', 'magpie': '까치', 'otter_family': '수달 가족', 'otter_fish': '물고기를 문 수달',
         'otter_stream': '개울의 수달', 'pagoda': '탑', 'penguin_village': '펭귄 마을', 'pigeon_ginkgo': '은행나무의 비둘기', 'rice_ball': '주먹밥',
         'rooster': '수탉', 'street_alley': '골목', 'tiger_baseball': '야구하는 호랑이', 'turtle': '거북'}


def groups(folder):
    g = {}
    for n in sorted(os.listdir(os.path.join(PL, folder))):
        if not n.endswith('.svg'): continue
        g.setdefault(re.sub(r'_\d+\.svg$', '', n), []).append(n)
    return g


SK = groups('sketches/svg')
THINGS = {k: v for k, v in SK.items() if not k.startswith('cx_')}
SCENES = {k[3:]: v for k, v in SK.items() if k.startswith('cx_')}
GJ = {}
for k, v in sorted(groups('gwangju/svg').items()):
    if k.startswith('map_'): continue
    GJ.setdefault(re.sub(r'^gj2?_', '', k), []).extend(v)
assert set(GJ) <= set(KO_GJ), set(GJ) - set(KO_GJ)
assert set(THINGS) <= set(KO_THINGS), set(THINGS) - set(KO_THINGS)
assert set(SCENES) <= set(KO_SCENES), set(SCENES) - set(KO_SCENES)
N_THINGS = sum(len(v) for v in THINGS.values()); N_SCENES = sum(len(v) for v in SCENES.values())
N_GJ = sum(len(v) for v in GJ.values())
assert N_THINGS + N_SCENES == len(os.listdir(os.path.join(PL, 'sketches/svg')))
nice = lambda k: k.replace('_', ' ')
PER_SCENE = max(len(v) for v in SCENES.values())

# ---------------------------------------------------------------- articles
ARTICLES = [
    dict(slug='things-a-to-z', en='Things A to Z', ko='물건 A부터 Z까지', tag=('Index', '색인'), acc='yellow',
         dek=(f'{len(THINGS)} kinds of things, {N_THINGS} drawings.', f'물건 {len(THINGS)}종, 그림 {N_THINGS}장이에요.'),
         hero='sketches/svg/guitar_2.svg', stk=['sneaker_3', 'cloud_4']),
    dict(slug='gwangju', en='Gwangju', ko='광주', tag=('Drawings', '그림'), acc='blue',
         dek=(f'{N_GJ} drawings of things from the city.', f'광주의 물건을 그린 그림 {N_GJ}장이에요.'),
         hero='gwangju/svg/gj_tiger_baseball_1.svg', stk=['gj_otter_family_2', 'gj_ginkgo_tree_3'], stkp='gwangju/svg/'),
    dict(slug='scenes', en='Scenes', ko='장면', tag=('Drawings', '그림'), acc='pink',
         dek=(f'{len(SCENES)} scenes, up to {PER_SCENE} versions each.', f'장면 {len(SCENES)}개이고, 장면마다 최대 {PER_SCENE}가지 버전이 있어요.'),
         hero='sketches/svg/cx_city_night_2.svg', stk=['street_lamp_3', 'stars_5']),
    dict(slug='pityplanet', en='Project: pityplanet', ko='프로젝트: pityplanet', tag=('Project', '프로젝트'), acc='ink',
         dek=('A project with its own site. This is the way in.', '따로 사이트가 있는 프로젝트예요. 여기가 입구예요.'),
         hero='posters/img/en/06.webp', hero_ko='posters/img/ko/06.webp', stk=['bus_3', 'umbrella_2']),
]
ACC = {'yellow': ('#E4FF3C', '#101010'), 'blue': ('#2A35FF', '#F5F4EE'), 'pink': ('#FFB0E0', '#101010'), 'ink': ('#101010', '#E4FF3C')}


# ---------------------------------------------------------------- shell
def head(B, t_en, t_ko, d_en, d_ko, og=None):
    og = og or 'planet/sketches/svg/guitar_2.svg'
    t = f'{t_en} | wobble' if t_en != 'wobble' else 'wobble'
    tk = f'{t_ko} | wobble' if t_en != 'wobble' else 'wobble'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<script>document.documentElement.className='js';(function(){{var l=null;try{{l=localStorage.getItem('pp_lang')}}catch(e){{}}if(l!=='ko'&&l!=='en')l=(navigator.language||'').slice(0,2)==='ko'?'ko':'en';document.documentElement.lang=l;window.__T={json.dumps([t, tk], ensure_ascii=False)};document.title=__T[l==='ko'?1:0]}})()</script>
<title>{esc(t)}</title><meta name="description" content="{esc(d_en)}">
<meta property="og:title" content="{esc(t)}"><meta property="og:description" content="{esc(d_en)}"><meta property="og:image" content="{SITE}{og}">
<link rel="icon" href="{B}planet/sketches/svg/stars_1.svg" type="image/svg+xml">
<link rel="stylesheet" href="{B}mag/mag.css"></head><body>'''


def nav(B):
    return f'''<header class="top"><div class="in">
<a class="brand hdf" href="{B}" aria-label="wobble">wobble</a>
<nav><a href="{B}issues/">{bi('Issues', '호 목록')}</a><a href="{B}issues/01/pityplanet/">{bi('Projects', '프로젝트')}</a><a href="{B}about/">{bi('About', '소개')}</a></nav>
<button id="lg" type="button" aria-label="language"></button></div></header>'''


def foot(B):
    return f'''<footer class="ft"><div class="in"><div class="fw hdf" aria-hidden="true">wobble</div>
<div class="cols"><div><h4>{bi('Magazine', '매거진')}</h4><a href="{B}">{bi('Current issue', '최신호')}</a><a href="{B}issues/">{bi('All issues', '호 목록')}</a><a href="{B}about/">{bi('About', '소개')}</a></div>
<div><h4>{bi('Projects', '프로젝트')}</h4><a href="{B}issues/01/pityplanet/">pityplanet</a><a href="{IG}">Instagram @pityplanet</a></div>
<div><h4>{bi('Credits', '크레딧')}</h4><p>{bi('Handwriting and drawings @pityplanet', '손글씨와 그림 @pityplanet')}</p>
<p class="sm">Font: Miraero Normal © 2016 Damheo Lee, MIT License. Unbounded, Instrument Serif and Noto Serif KR, SIL OFL 1.1. <a href="{B}about/#fonts">{bi('Licenses', '라이선스')}</a></p></div></div></div></footer>
<div class="lb" id="lb" hidden><button type="button" aria-label="close">×</button><img alt=""></div>
<script src="{B}mag/mag.js"></script></body></html>'''


def stk(B, name, cls, base='sketches/svg/'):
    return f'<img class="stk {cls}" src="{B}planet/{base}{name}.svg" alt="" loading="lazy">'


def band(items):
    one = ''.join(f'<span>{bi(esc(a), esc(b))}</span><i>✺</i>' for a, b in items)
    return f'<div class="band" aria-hidden="true"><div>{one}{one}</div></div>'


TICK = [('wobble', 'wobble'), ('Issue 01', '1호'), ('Things', '물건'), ('Things A to Z', '물건 A부터 Z까지'), ('Gwangju', '광주'), ('Scenes', '장면'), ('Projects', '프로젝트')]


def rows(B, base):
    out = []
    for i, a in enumerate(ARTICLES, 1):
        bg, fg = ACC[a['acc']]
        hero = f"{B}planet/{a['hero']}"
        hko = f"{B}planet/{a.get('hero_ko', a['hero'])}"
        out.append(f'''<a class="row" href="{base}{a['slug']}/" data-pv="{hero}" data-pv-ko="{hko}" style="--bg:{bg};--fg:{fg}">
<span class="n hdf">{i:02d}</span><span class="t hdf">{hd(a['en'], a['ko'])}</span><span class="d">{bi(esc(a['dek'][0]), esc(a['dek'][1]))}</span><span class="g">{bi(a['tag'][0], a['tag'][1])}</span><span class="ar">→</span></a>''')
    return '<div class="ix">' + ''.join(out) + '</div>'


# ---------------------------------------------------------------- pages
COLLAGE = [('sketches/svg/sneaker_3.svg', 'c1'), ('sketches/svg/cx_cafe_2.svg', 'c2'), ('gwangju/svg/gj_otter_family_1.svg', 'c3'), ('sketches/svg/bicycle_4.svg', 'c4'),
           ('sketches/svg/cx_cat_moon_3.svg', 'c5'), ('sketches/svg/vending_machine_2.svg', 'c6'), ('gwangju/svg/gj_tiger_baseball_2.svg', 'c7'), ('sketches/svg/umbrella_5.svg', 'c8')]


def page_home(B='', base='issues/01/'):
    h = head(B, 'wobble', 'wobble', 'wobble is a magazine of drawings. Issue 01 is called things.', 'wobble은 그림으로 만드는 매거진이에요. 1호의 주제는 물건이에요.')
    col = ''.join(f'<figure class="card {c}"><img src="{B}planet/{p}" alt="" loading="lazy"></figure>' for p, c in COLLAGE)
    cl = ''.join(f'<li><a href="{B}{base}{a["slug"]}/"><b>{i:02d}</b><span>{bi(esc(a["en"]), esc(a["ko"]))}</span></a></li>' for i, a in enumerate(ARTICLES, 1))
    covlines = ''.join(f'<li><b>{i:02d}</b>{bi(esc(a["en"]), esc(a["ko"]))}</li>' for i, a in enumerate(ARTICLES, 1))
    body = f'''{nav(B)}<main>
<section class="cover2"><div class="in">
<a class="icover" href="{B}{base}" aria-label="Issue 01"><div class="ic-top"><span class="ic-mast">wobble</span><span class="ic-no">No.01<br>2026.12</span></div>
<div class="ic-theme hdf">{bi('Things', '물건')}</div><img class="ic-art" src="{B}planet/sketches/svg/guitar_2.svg" alt="">
<ul class="ic-lines">{covlines}</ul><div class="ic-foot"><span>{bi('A magazine of drawings', '그림으로 만드는 매거진')}</span><span>wobble</span></div></a>
<div class="cvr-text"><div class="meta"><span class="chip">{bi('Issue 01', '1호')}</span><span class="chip">{bi('December 2026', '2026년 12월')}</span><span class="chip blue">{bi('Things', '물건')}</span></div>
<h1 class="hdf">{hd('Issue 01: Things', '1호: 물건')}</h1>
<p class="lede">{bi('A magazine of drawings. Issue 01 is about things: the ones in the sketchbook, the ones from Gwangju, and the scenes they end up in.', '그림으로 만드는 매거진이에요. 1호는 물건을 다뤄요. 스케치북에 있는 물건, 광주의 물건, 그 물건들이 놓인 장면이에요.')}</p>
<ol class="cl">{cl}</ol></div></div>{band(TICK)}</section>
<section class="sec"><div class="in"><div class="kick">{bi('From the drawings', '그림에서')}</div><div class="strip">{col}</div></div></section>
<section class="sec"><div class="in"><div class="kick">{bi('In this issue', '이번 호')}</div>{rows(B, B + base)}</div></section>
<section class="proj"><div class="in"><div class="pt"><div class="kick">{bi('Projects', '프로젝트')}</div><h2 class="hdf">{hd('pityplanet', 'pityplanet')}</h2>
<p>{bi('A project with its own site: a map, games, drops, posters and a sketchbook. The magazine uses its drawings.', '자기 사이트가 따로 있는 프로젝트예요. 지도, 게임, 드롭, 포스터, 스케치북이 있어요. 매거진은 이 프로젝트의 그림을 써요.')}</p>
<a class="btn" href="{B}planet/">{bi('Go to the pityplanet site', 'pityplanet 사이트로 가기')} →</a><a class="btn alt" href="{B}{base}pityplanet/">{bi('Read the project page', '프로젝트 소개 읽기')}</a></div>
<div class="pp"><img class="en" src="{B}planet/posters/img/en/t06.webp" alt=""><img class="ko" src="{B}planet/posters/img/ko/t06.webp" alt=""><img class="en" src="{B}planet/posters/img/en/t12.webp" alt=""><img class="ko" src="{B}planet/posters/img/ko/t12.webp" alt=""></div></div></section>
</main>{foot(B)}'''
    return h + body


def page_archive(B='../'):
    h = head(B, 'Issues', '호 목록', 'All issues of wobble.', 'wobble의 모든 호예요.')
    body = f'''{nav(B)}<main><section class="pagehd yellow"><div class="in"><div class="kick">{bi('Archive', '아카이브')}</div><h1 class="hdf">{hd('Issues', '호 목록')}</h1>
<p class="lede">{bi('Every issue, newest first.', '지금까지 낸 호를 최신순으로 모았어요.')}</p>{stk(B, 'cx_planet_cat_4', 'hs')}</div></section>
<section class="sec"><div class="in"><a class="iss" href="{B}issues/01/"><div class="cvr"><b class="hdf">01</b><img src="{B}planet/sketches/svg/guitar_2.svg" alt=""></div>
<div class="tx"><div class="kick">{bi('December 2026', '2026년 12월')}</div><h2 class="hdf">{hd('Issue 01: Things', '1호: 물건')}</h2>
<p>{bi('Things A to Z, Gwangju, Scenes and the project page for pityplanet.', '물건 A부터 Z까지, 광주, 장면, pityplanet 프로젝트 소개가 들어 있어요.')}</p><span class="btn">{bi('Read issue 01', '1호 읽기')} →</span></div></a></div></section></main>{foot(B)}'''
    return h + body


def page_issue(B='../../'):
    h = head(B, 'Issue 01: Things', '1호: 물건', 'Issue 01 of wobble. Four articles about things.', 'wobble 1호예요. 물건에 대한 글이 네 편 있어요.')
    body = f'''{nav(B)}<main><section class="pagehd yellow"><div class="in"><div class="kick">{bi('December 2026', '2026년 12월')}</div><h1 class="hdf">{hd('Issue 01: Things', '1호: 물건')}</h1>
<p class="lede">{bi('Four articles. Each one can be read on its own.', '글이 네 편 있어요. 어느 것부터 읽어도 돼요.')}</p>{stk(B, 'cx_cat_moon_3', 'hs')}</div></section>
<section class="sec"><div class="in">{rows(B, '')}</div></section></main>{foot(B)}'''
    return h + body


def page_about(B='../'):
    h = head(B, 'About', '소개', 'About wobble.', 'wobble 소개예요.')
    body = f'''{nav(B)}<main><section class="pagehd blue"><div class="in"><div class="kick">{bi('About', '소개')}</div><h1 class="hdf">{hd('About wobble', 'wobble 소개')}</h1>{stk(B, 'cx_cat_headphones_2', 'hs')}</div></section>
<section class="sec"><div class="in prose">
<p class="first">{bi('wobble is a magazine of drawings. Each issue has one subject and picks drawings and projects that already exist.', 'wobble은 그림으로 만드는 매거진이에요. 한 호에 주제가 하나 있고, 이미 만들어 둔 그림과 프로젝트에서 골라 담아요.')}</p>
<p>{bi('The name comes from the lines. Lines that came out crooked are kept crooked.', '이름은 선에서 따왔어요. 삐뚤게 나온 선은 삐뚤게 둬요.')}</p>
<p>{bi('Issue 01 is about things. Every page has an English and a Korean version. The button at the top right switches between them.', '1호의 주제는 물건이에요. 모든 페이지에 영어판과 한국어판이 있고, 오른쪽 위 버튼으로 바꿔요.')}</p>
<p><a class="btn" href="{B}issues/01/">{bi('Read issue 01', '1호 읽기')} →</a><a class="btn alt" href="{IG}">Instagram @pityplanet</a></p>
<h2 class="hdf" id="credits">{hd('Credits', '크레딧')}</h2><p>{bi('Handwriting and drawings @pityplanet', '손글씨와 그림 @pityplanet')}</p>
<h2 class="hdf" id="fonts">{hd('Fonts', '글꼴')}</h2>
<ul class="lic"><li>Miraero Normal © 2016 Damheo Lee, MIT License. <a href="{B}planet/fonts/LICENSE-MiraeroNormal.txt">{bi('License text', '라이선스 전문')}</a></li>
<li>Unbounded, SIL Open Font License 1.1. <a href="{B}mag/fonts/OFL-Unbounded.txt">{bi('License text', '라이선스 전문')}</a></li>
<li>Instrument Serif, SIL Open Font License 1.1. <a href="{B}mag/fonts/OFL-InstrumentSerif.txt">{bi('License text', '라이선스 전문')}</a></li>
<li>Noto Serif KR, SIL Open Font License 1.1. <a href="{B}mag/fonts/OFL-NotoSerifKR.txt">{bi('License text', '라이선스 전문')}</a></li></ul>
</div></section></main>{foot(B)}'''
    return h + body


def cardimg(src, big=True, cls=''):
    b = f' data-big="{src}"' if big else ''
    return f'<figure class="card {cls}"{b}><img src="{src}" alt="" loading="lazy"></figure>'


def body_az(B):
    P = B + 'planet/sketches/svg/'
    by = {}
    for k in sorted(THINGS, key=lambda k: nice(k)):
        by.setdefault(nice(k)[0].upper(), []).append(k)
    out = f'<section class="sec"><div class="in prose"><p class="first">{bi(f"This is an index of everything in the sketchbook that is a single thing. There are {len(THINGS)} kinds. The number next to a name is how many drawings of it there are. Click a drawing to enlarge it.", f"스케치북에 있는 물건을 하나씩 모은 색인이에요. 모두 {len(THINGS)}종이에요. 이름 옆 숫자는 그 물건을 그린 그림 수예요. 그림을 누르면 크게 볼 수 있어요.")}</p></div></section>'
    for L, ks in by.items():
        items = ''
        for k in ks:
            v = THINGS[k]
            items += f'<div class="thing"><div class="ths">{cardimg(P + v[0])}{cardimg(P + v[1])}</div><h3>{bi(esc(nice(k)), esc(KO_THINGS[k]))}<span class="ct">{len(v)}</span></h3></div>'
        out += f'<section class="sec az"><div class="in"><div class="letter hdf">{L}</div><div class="things">{items}</div></div></section>'
    return out


def body_gj(B):
    P = B + 'planet/gwangju/svg/'
    cells = ''
    for k in sorted(GJ, key=lambda k: nice(k)):
        v = GJ[k]
        cells += f'<figure class="gj card" data-big="{P}{v[0]}"><img src="{P}{v[0]}" alt="" loading="lazy"><figcaption>{bi(esc(nice(k)), esc(KO_GJ[k]))}<span class="ct">{len(v)}</span></figcaption></figure>'
    return f'''<section class="sec"><div class="in prose"><p class="first">{bi(f'There are {N_GJ} drawings of things from Gwangju, in {len(GJ)} kinds. This page shows one of each. The number is how many drawings the kind has.', f'광주의 물건을 그린 그림이 {N_GJ}장 있고, {len(GJ)}종이에요. 이 페이지에는 종류마다 한 장씩 실었어요. 숫자는 그 종류의 그림 수예요.')}</p>
<p><a class="btn" href="{B}planet/gwangju/">{bi('See all drawings', '그림 전부 보기')} →</a></p></div></section>
<section class="sec tint"><div class="in"><div class="grid g4">{cells}</div></div></section>'''


def body_scenes(B):
    P = B + 'planet/sketches/svg/'
    cells = ''
    for i, k in enumerate(sorted(SCENES, key=lambda k: nice(k))):
        v = SCENES[k]
        cells += f'<article class="scene s{i % 3}"><div class="big">{cardimg(P + v[0])}</div><div class="sm">{cardimg(P + v[1])}{cardimg(P + v[2])}</div><h3>{bi(esc(nice(k)), esc(KO_SCENES[k]))}<span class="ct">{len(v)}</span></h3></article>'
    return f'''<section class="sec"><div class="in prose"><p class="first">{bi(f'A scene is a drawing with several things in it. There are {len(SCENES)} scenes, and each has up to {PER_SCENE} versions. Cats appear in some of them. The number is how many versions there are.', f'장면은 물건 여러 개가 함께 들어간 그림이에요. 장면은 {len(SCENES)}개이고, 장면마다 버전이 최대 {PER_SCENE}가지 있어요. 고양이가 나오는 장면도 있어요. 숫자는 버전 수예요.')}</p></div></section>
<section class="sec tint2"><div class="in"><div class="scenes">{cells}</div></div></section>'''


def body_proj(B):
    P = B + 'planet/'
    ps = ''.join(f'<figure class="card pos" data-big="{P}posters/img/en/{q}.webp" data-big-ko="{P}posters/img/ko/{q}.webp"><img class="en" src="{P}posters/img/en/t{q}.webp" alt="" loading="lazy"><img class="ko" src="{P}posters/img/ko/t{q}.webp" alt="" loading="lazy"></figure>' for q in ('06', '12', '18', '01'))
    items = [('Map', '지도', 'map/'), ('Escape game', '방탈출 게임', 'escape/'), ('Stories', '이야기', 'twine/'), ('Instruments', '악기', 'instruments/'),
             ('Pixel walk', '픽셀 산책', 'pixelgame/'), ('Drops', '드롭', 'drop/'), ('Posters', '포스터', 'posters/'), ('Sketchbook', '스케치북', 'sketches/')]
    lk = ''.join(f'<a class="chipl" href="{P}{h}">{bi(a, b)} ↗</a>' for a, b, h in items)
    return f'''<section class="sec"><div class="in prose"><p class="first">{bi('pityplanet is a project by @pityplanet. It has its own site, and the drawings in this issue come from it.', 'pityplanet은 @pityplanet의 프로젝트예요. 사이트가 따로 있고, 이번 호의 그림도 거기서 가져왔어요.')}</p>
<p>{bi('The site has a map, games, stories, instruments, drops, posters and a sketchbook. Each link below opens one of them.', '사이트에는 지도, 게임, 이야기, 악기, 드롭, 포스터, 스케치북이 있어요. 아래 링크를 누르면 각각 열려요.')}</p>
<p><a class="btn" href="{P}">{bi('Go to the pityplanet site', 'pityplanet 사이트로 가기')} →</a><a class="btn alt" href="{IG}">Instagram @pityplanet</a></p></div></section>
<section class="sec tint"><div class="in"><div class="chips">{lk}</div></div></section>
<section class="sec"><div class="in"><div class="grid g4">{ps}</div></div></section>'''


BODY = {'things-a-to-z': body_az, 'gwangju': body_gj, 'scenes': body_scenes, 'pityplanet': body_proj}


def page_article(i, B='../../../'):
    a = ARTICLES[i]
    bg, fg = ACC[a['acc']]
    h = head(B, a['en'], a['ko'], a['dek'][0], a['dek'][1], og='planet/' + a['hero'])
    hero = f"{B}planet/{a['hero']}"
    hko = f"{B}planet/{a.get('hero_ko', a['hero'])}"
    himg = f'<img class="en" src="{hero}" alt=""><img class="ko" src="{hko}" alt="">' if hero != hko else f'<img src="{hero}" alt="">'
    cls = 'hr-svg' if a['hero'].endswith('.svg') else 'hr-photo'
    nx = ARTICLES[(i + 1) % len(ARTICLES)]
    nbg, nfg = ACC[nx['acc']]
    pb = a.get('stkp', 'sketches/svg/')
    s = stk(B, a['stk'][0], 'a1', pb) + stk(B, a['stk'][1], 'a2', pb)
    body = f'''{nav(B)}<main><article>
<header class="ahead" style="--bg:{bg};--fg:{fg}"><div class="in"><div class="at"><div class="kick">{bi('Issue 01', '1호')} · {i + 1:02d} / {len(ARTICLES):02d} · {bi(a['tag'][0], a['tag'][1])}</div>
<h1 class="hdf">{hd(a['en'], a['ko'])}</h1><p class="lede">{bi(esc(a['dek'][0]), esc(a['dek'][1]))}</p></div><div class="ah {cls}">{himg}</div>{s}</div></header>
{BODY[a['slug']](B)}
<section class="next" style="--bg:{nbg};--fg:{nfg}"><a href="{B}issues/01/{nx['slug']}/"><div class="kick">{bi('Next', '다음 글')} · {(i + 1) % len(ARTICLES) + 1:02d}</div><div class="nt hdf">{hd(nx['en'], nx['ko'])} →</div></a>
<div class="in"><a class="back" href="{B}issues/01/">← {bi('All of issue 01', '1호 전체')}</a></div></section>
</article></main>{foot(B)}'''
    return h + body


# ---------------------------------------------------------------- assets
CSS = r'''@font-face{font-family:'Miraero';src:url(../planet/fonts/MiraeroNormal.woff2) format('woff2');font-display:swap}
@font-face{font-family:'MagUnb';src:url(fonts/Unbounded.woff2) format('woff2');font-weight:200 900;font-display:swap}
@font-face{font-family:'MagSerif';src:url(fonts/InstrumentSerif.woff2) format('woff2');font-style:normal;font-display:swap}
@font-face{font-family:'MagSerif';src:url(fonts/InstrumentSerifItalic.woff2) format('woff2');font-style:italic;font-display:swap}
@font-face{font-family:'MagKR';src:url(fonts/NotoSerifKR.woff2) format('woff2');font-weight:200 900;font-display:swap}
:root{--k:#0B0B0B;--p:#F7F6F3;--g:#EDECE7;--m:#86857F;--l:rgba(11,11,11,.16);--a:#FF3D00;--w:1320px}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--p);color:var(--k);font:16px/1.75 'Miraero',monospace;overflow-x:hidden;-webkit-font-smoothing:antialiased}
a{color:inherit}img{max-width:100%;height:auto}
html[lang=ko] .en,html[lang=en] .ko{display:none!important}
.in{max-width:var(--w);margin:0 auto;padding:0 40px;position:relative}
.hdf{font-family:'MagSerif','Miraero',serif;font-weight:400;letter-spacing:-.02em}
html[lang=ko] .hdf{font-family:'MagKR','MagSerif','Miraero',serif;font-weight:500;letter-spacing:-.04em}
.kick{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--m);margin:0 0 18px}
.btn{display:inline-flex;align-items:center;gap:10px;font:inherit;font-size:15px;text-decoration:none;background:var(--k);color:var(--p);border:1px solid var(--k);padding:12px 22px;border-radius:999px;margin:0 12px 12px 0;transition:background .2s,color .2s}
.btn:hover{background:var(--a);border-color:var(--a);color:var(--k)}.btn.alt{background:transparent;color:var(--k)}.btn.alt:hover{background:var(--k);color:var(--p);border-color:var(--k)}
.stk{display:none}
/* top bar */
.top{position:sticky;top:0;z-index:30;background:rgba(247,246,243,.88);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid var(--l)}
.top .in{display:flex;align-items:center;gap:28px;height:64px}
.brand{font-family:'MagUnb',sans-serif!important;font-size:21px;font-weight:700!important;text-decoration:none;line-height:1;letter-spacing:-.04em}.brand:after{content:'';display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--a);margin-left:4px}

.top nav{display:flex;gap:6px 28px;margin-left:auto;font-size:14px}.top nav a{text-decoration:none;color:var(--m);transition:color .2s}.top nav a:hover{color:var(--k)}
#lg{font:inherit;font-size:13px;background:none;color:var(--k);border:1px solid var(--l);padding:5px 14px;border-radius:999px;cursor:pointer;transition:all .2s}#lg:hover{background:var(--k);color:var(--p)}
/* ticker */
.band{overflow:hidden;white-space:nowrap;font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--m);border-block:1px solid var(--l)}
.band div{display:inline-block;padding:12px 0;animation:mq 90s linear infinite}.band span{margin:0 26px}.band i{color:var(--a);font-style:normal}
@keyframes mq{to{transform:translateX(-50%)}}
/* cover */
.cover>.in{padding-top:28px;padding-bottom:56px}
.meta{display:flex;gap:28px;flex-wrap:wrap;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--m);padding-bottom:6px}.chip{}.chip.blue{color:var(--a)}
.mast{margin:0;font-size:min(22.5vw,330px);line-height:.92;display:flex;justify-content:space-between;white-space:nowrap;user-select:none;font-family:'MagUnb',sans-serif!important;font-weight:200!important;letter-spacing:-.06em;margin-left:-.04em}
.mast span{display:inline-block;transition:transform .5s cubic-bezier(.2,.7,.2,1),color .3s}.mast span:hover{transform:translateY(-.06em);color:var(--a)}
.cv{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:56px;align-items:start;margin-top:36px;padding-top:32px;border-top:1px solid var(--k)}
.lede{font-size:clamp(16px,1.5vw,19px);max-width:30em;margin:0 0 30px;line-height:1.7}
.cl{list-style:none;margin:0;padding:0}.cl li{border-top:1px solid var(--l)}.cl li:last-child{border-bottom:1px solid var(--l)}
.cl a{display:flex;gap:18px;align-items:baseline;text-decoration:none;padding:12px 0;transition:padding .25s,color .2s}.cl a:hover{padding-left:10px;color:var(--a)}
.cl b{font-weight:400;font-size:12px;color:var(--m);min-width:24px;font-family:'Miraero',monospace}.cl span{font-size:16px}
.collage{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;grid-auto-flow:dense}
.card{background:#fff;border:1px solid var(--l);margin:0;padding:10px;transition:transform .35s cubic-bezier(.2,.7,.2,1),border-color .25s}.card:hover{transform:translateY(-4px);border-color:var(--k)}.card img{display:block;width:100%;mix-blend-mode:multiply}
.collage .card{aspect-ratio:1;display:grid;place-items:center;padding:14px}
.collage .c2{grid-column:span 2;grid-row:span 2;aspect-ratio:auto}.collage .c5{grid-column:span 2;aspect-ratio:2/1}
.sec{padding:96px 0}.sec.tint{background:var(--g)}.sec.tint2{background:var(--g)}
.pagehd{padding:110px 0 70px;border-bottom:1px solid var(--l);position:relative}
.pagehd h1{font-size:clamp(48px,9vw,150px);line-height:1;margin:0 0 20px}
/* contents */
.ix{border-top:1px solid var(--k)}
.row{display:grid;grid-template-columns:70px minmax(0,1.6fr) minmax(0,1.2fr) auto 36px;gap:20px;align-items:center;padding:30px 0;border-bottom:1px solid var(--l);text-decoration:none;transition:padding .3s cubic-bezier(.2,.7,.2,1),color .2s}
.row:hover,.row:focus-visible{padding-left:18px;padding-right:0;color:var(--a)}
.row .n{font-size:13px;color:var(--m);font-family:'Miraero',monospace;font-weight:400}.row .t{font-size:clamp(30px,4.6vw,68px);line-height:1.05}
.row .d{font-size:14px;color:var(--m)}.row .g{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--m)}.row .ar{font-size:22px;text-align:right;transition:transform .3s}.row:hover .ar{transform:translateX(6px)}
.pv{position:fixed;left:0;top:0;width:280px;pointer-events:none;z-index:40;background:#fff;border:1px solid var(--l);opacity:0;transform:translate(-999px,0);transition:opacity .2s;padding:10px}.pv.on{opacity:1}.pv img{display:block;width:100%;height:auto;max-height:340px;object-fit:contain;mix-blend-mode:multiply}
.proj{background:var(--k);color:var(--p);padding:110px 0}.proj .in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:70px;align-items:center}
.proj .kick{color:#8c8b85}.proj h2{font-size:clamp(44px,6.4vw,100px);line-height:1;margin:0 0 22px;overflow-wrap:anywhere}.proj p{color:#c9c8c2;max-width:30em}
.proj .btn{background:var(--p);color:var(--k);border-color:var(--p)}.proj .btn:hover{background:var(--a);border-color:var(--a)}.proj .btn.alt{background:transparent;color:var(--p);border-color:#5a5a56}.proj .btn.alt:hover{background:var(--p);color:var(--k)}
.pp{display:grid;grid-template-columns:1fr 1fr;gap:18px}.pp img{width:100%;display:block;border:1px solid #333}.pp img:nth-of-type(2n){margin-top:40px}
.iss{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:60px;align-items:center;text-decoration:none;border-top:1px solid var(--k);padding:40px 0;max-width:1100px}
.iss .cvr{position:relative;aspect-ratio:1;background:#fff;border:1px solid var(--l);display:grid;place-items:center}.iss .cvr img{width:70%;mix-blend-mode:multiply}.iss .cvr b{position:absolute;left:18px;top:10px;font-size:64px;font-weight:200}
.iss h2{font-size:clamp(34px,5vw,64px);margin:0 0 14px;line-height:1.05}.iss:hover h2{color:var(--a)}
/* article */
.ahead{border-bottom:1px solid var(--l)}
.ahead .in{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:64px;align-items:end;padding-top:100px;padding-bottom:80px}
.ahead h1{font-size:clamp(46px,8vw,128px);line-height:1;margin:0 0 28px;overflow-wrap:anywhere}
.ahead .lede{font-size:clamp(17px,1.7vw,21px);color:#44443f}
.ah{display:grid;place-items:center}.ah img{max-height:520px;width:auto;max-width:100%;display:block}
.ah.hr-svg{background:#fff;border:1px solid var(--l);padding:30px;aspect-ratio:1}.ah.hr-svg img{mix-blend-mode:multiply;width:100%;height:100%;max-height:none;object-fit:contain}
.ah.hr-photo img{border:1px solid var(--l)}
.in.prose{padding-right:max(40px,calc(100% - 940px))}.prose p{margin:0 0 20px}.prose .first{font-size:clamp(20px,2.3vw,28px);line-height:1.55;font-weight:400;letter-spacing:-.01em}.prose h2{font-size:clamp(28px,4vw,48px);margin:56px 0 14px;line-height:1.05}
.lic{padding-left:20px}.lic li{margin-bottom:8px}
.grid{display:grid;gap:20px}.g4{grid-template-columns:repeat(4,minmax(0,1fr))}
figure{margin:0}[data-big]{cursor:zoom-in}
.az{padding:44px 0;border-top:1px solid var(--l)}.az .in{display:grid;grid-template-columns:200px minmax(0,1fr);gap:30px}
.letter{font-size:150px;line-height:.8;position:sticky;top:100px;align-self:start;font-family:'MagUnb',sans-serif!important;font-weight:200!important;color:var(--k)}
.things{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:48px 32px}
.thing .ths{display:grid;grid-template-columns:1fr 1fr;gap:14px}.thing h3{font-size:16px;margin:14px 0 0;font-weight:400;display:flex;gap:12px;align-items:baseline}
.ct{font-size:12px;color:var(--m);font-family:'Miraero',monospace}
.gj figcaption{display:flex;gap:10px;align-items:baseline;font-size:14px;padding:12px 0 0}.gj{background:none;border:0;padding:0}.gj img{background:#fff;border:1px solid var(--l);padding:14px;transition:border-color .25s,transform .35s cubic-bezier(.2,.7,.2,1)}.gj:hover img{border-color:var(--k);transform:translateY(-4px)}
.scenes{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:72px 44px}
.scene{display:grid;grid-template-columns:1.7fr 1fr;gap:14px}.scene .big{grid-row:1/3}.scene .sm{display:grid;gap:14px;align-content:start}.scene h3{grid-column:1/3;font-size:16px;margin:4px 0 0;font-weight:400;display:flex;gap:12px;align-items:baseline}
.chips{display:flex;flex-wrap:wrap;gap:12px}.chipl{font-size:16px;text-decoration:none;border:1px solid var(--k);border-radius:999px;padding:10px 22px;transition:all .2s}.chipl:hover{background:var(--k);color:var(--p)}
.pos{padding:0;border:1px solid var(--l)}.pos img{mix-blend-mode:normal}
.next{border-top:1px solid var(--k);padding:70px 0 34px}.next>a{display:block;max-width:var(--w);margin:0 auto;padding:0 40px;text-decoration:none}.next .nt{font-size:clamp(34px,7vw,110px);line-height:1;transition:color .2s}.next:hover .nt{color:var(--a)}.next .back{display:inline-block;margin-top:34px;font-size:14px;color:var(--m);text-decoration:none}.next .back:hover{color:var(--k)}
.ft{background:var(--k);color:var(--p);padding:90px 0 44px;font-size:14px}.ft .fw{font-size:min(19vw,260px);line-height:.9;font-weight:200;color:var(--p);margin:0 0 60px;white-space:nowrap;overflow:hidden;font-family:'MagUnb',sans-serif!important;letter-spacing:-.06em}.ft .cols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px;border-top:1px solid #333;padding-top:34px}.ft h4{font-weight:400;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:#8c8b85;margin:0 0 14px}.ft a{display:block;color:var(--p);margin-bottom:8px;text-decoration:none}.ft a:hover{color:var(--a)}.ft p{margin:0 0 8px;color:#bdbcb6}.ft .sm a{display:inline;text-decoration:underline}.ft .sm{font-size:12px}
.lb{position:fixed;inset:0;z-index:100;background:rgba(247,246,243,.96);display:flex;align-items:center;justify-content:center;padding:28px;cursor:zoom-out}.lb[hidden]{display:none}.lb img{max-width:100%;max-height:100%;object-fit:contain;background:#fff;border:1px solid var(--l)}.lb button{position:absolute;right:20px;top:12px;font:inherit;font-size:34px;color:var(--k);background:none;border:0;cursor:pointer}
.js .rv{opacity:0;transform:translateY(22px);transition:opacity .8s cubic-bezier(.2,.7,.2,1),transform .8s cubic-bezier(.2,.7,.2,1)}.js .rv.vis{opacity:1;transform:none}
@media(max-width:980px){.in{padding:0 22px}.in.prose{padding-right:22px}.row{grid-template-columns:40px 1fr 28px;gap:6px 12px}.row .d,.row .g{display:none}.row .t{grid-column:2}.row .ar{grid-column:3;grid-row:1}.cv,.ahead .in,.proj .in,.iss{grid-template-columns:1fr;gap:36px}.g4{grid-template-columns:repeat(2,minmax(0,1fr))}.az .in{grid-template-columns:1fr}.letter{position:static;font-size:90px}.scenes{grid-template-columns:1fr}.ft .cols{grid-template-columns:1fr}.sec{padding:64px 0}.next>a{padding:0 22px}}
@media(max-width:600px){body{font-size:15px}.top .in{gap:12px;height:56px}.top nav{gap:4px 14px;font-size:13px}.top nav a:first-child{display:none}.things{grid-template-columns:1fr}.collage{grid-template-columns:repeat(2,minmax(0,1fr))}.collage .c2{grid-row:auto}}

.row .t{font-size:clamp(38px,5.6vw,88px);line-height:1}
.ahead h1{font-size:clamp(60px,10.5vw,176px);line-height:.92;letter-spacing:-.03em}
html[lang=ko] .ahead h1{font-size:clamp(48px,8.6vw,140px);line-height:1.02}
.pagehd h1{font-size:clamp(60px,10.5vw,176px);line-height:.92}
.proj h2{font-size:clamp(54px,7.6vw,124px)}
.next .nt{font-size:clamp(42px,8.4vw,136px)}
.iss h2{font-size:clamp(40px,6vw,84px)}
.letter{font-family:'MagSerif',serif!important;font-weight:400!important;font-size:200px;color:var(--a)}
.prose .first{font-family:'MagSerif','Miraero',serif;font-size:clamp(26px,3vw,40px);line-height:1.25;letter-spacing:-.01em}
html[lang=ko] .prose .first{font-family:'MagKR','Miraero',serif;font-weight:400;font-size:clamp(21px,2.4vw,30px);line-height:1.6}
.kick{font-family:'Miraero',monospace}
/* cover */
.cover2>.in{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:72px;align-items:center;padding-top:56px;padding-bottom:72px}
.icover{display:block;text-decoration:none;color:#F7F3EA;background:#EB4A2D;aspect-ratio:3/4.15;position:relative;overflow:hidden;container-type:inline-size;box-shadow:0 30px 60px -30px rgba(11,11,11,.45);transition:transform .5s cubic-bezier(.2,.7,.2,1)}
.icover:hover{transform:translateY(-6px)}
.ic-top{position:absolute;left:6cqw;right:6cqw;top:5cqw;display:flex;justify-content:space-between;align-items:flex-start}
.ic-mast{font-family:'MagUnb',sans-serif;font-weight:700;font-size:16cqw;letter-spacing:-.06em;line-height:.9;margin-left:-.5cqw}
.ic-no{font-size:2.8cqw;letter-spacing:.12em;text-align:right;line-height:1.5;padding-top:1.2cqw;font-family:'Miraero',monospace}
.ic-theme{position:absolute;left:5cqw;top:24cqw;font-size:37cqw;line-height:.8;font-style:italic;letter-spacing:-.04em;z-index:2;mix-blend-mode:normal;white-space:nowrap}
html[lang=ko] .ic-theme{font-style:normal;font-size:40cqw;font-weight:700;top:27cqw}
.ic-art{position:absolute;left:32%;top:38cqw;width:60%;mix-blend-mode:multiply;z-index:1}
.ic-lines{position:absolute;left:6cqw;right:6cqw;bottom:11cqw;margin:0;padding:0;list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:1.6cqw 5cqw;font-size:2.7cqw;line-height:1.4;z-index:3}
.ic-lines li{border-top:1px solid rgba(247,243,234,.7);padding-top:1.2cqw}.ic-lines b{font-weight:400;opacity:.8;margin-right:1.4cqw;font-family:'Miraero',monospace}
.ic-foot{position:absolute;left:6cqw;right:6cqw;bottom:4cqw;display:flex;justify-content:space-between;font-size:2.4cqw;letter-spacing:.14em;text-transform:uppercase;font-family:'Miraero',monospace}
.cvr-text h1{font-size:clamp(54px,7vw,112px);line-height:.95;margin:18px 0 26px}
html[lang=ko] .cvr-text h1{font-size:clamp(44px,5.8vw,92px);line-height:1.1}
.strip{display:flex;gap:16px;overflow-x:auto;padding-bottom:18px;scrollbar-width:thin}.strip .card{flex:0 0 260px;aspect-ratio:1;display:grid;place-items:center;padding:16px}
@media(max-width:980px){.cover2>.in{grid-template-columns:1fr;gap:40px;padding-top:30px}.icover{max-width:520px;margin:0 auto;width:100%}}
@media(prefers-reduced-motion:reduce){.band div{animation:none}html{scroll-behavior:auto}*{transition:none!important}.js .rv{opacity:1;transform:none}}
'''

JS = r'''(function(){
var d=document,h=d.documentElement;
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('vis');io.unobserve(e.target)}})},{rootMargin:'0px 0px -6% 0px'});
d.querySelectorAll('.card,.row,.thing,.scene,.sec .prose,.proj .in>*,.chipl,.iss').forEach(function(el){el.classList.add('rv');io.observe(el)})}
function lang(){return h.lang==='ko'?'ko':'en'}
var b=d.getElementById('lg');
function paint(){if(b)b.textContent=lang()==='ko'?'EN':'한국어';if(window.__T)d.title=__T[lang()==='ko'?1:0]}
if(b){b.onclick=function(){var n=lang()==='ko'?'en':'ko';try{localStorage.setItem('pp_lang',n);localStorage.setItem('pl',n)}catch(e){}h.lang=n;paint()};paint();}
var lb=d.getElementById('lb'),li=lb&&lb.querySelector('img');
d.addEventListener('click',function(e){var t=e.target.closest('[data-big]');if(!t||!lb)return;var s=(lang()==='ko'&&t.getAttribute('data-big-ko'))||t.getAttribute('data-big');if(!s)return;e.preventDefault();li.src=s;lb.hidden=false});
if(lb){lb.addEventListener('click',function(){lb.hidden=true;li.src=''});d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!lb.hidden){lb.hidden=true}})}
if(matchMedia('(hover:hover)').matches){
var rows=d.querySelectorAll('.row[data-pv]');
if(rows.length){var pv=d.createElement('div');pv.className='pv';pv.innerHTML='<img alt="">';d.body.appendChild(pv);var im=pv.firstChild;
rows.forEach(function(r){r.addEventListener('mouseenter',function(){im.src=(lang()==='ko'&&r.getAttribute('data-pv-ko'))||r.getAttribute('data-pv');pv.classList.add('on')});
r.addEventListener('mouseleave',function(){pv.classList.remove('on')});
r.addEventListener('mousemove',function(e){var x=Math.min(e.clientX+28,innerWidth-290),y=Math.max(10,Math.min(e.clientY-120,innerHeight-360));pv.style.transform='translate('+x+'px,'+y+'px)'})})}
}
})();
'''

NOT_FOUND = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>wobble</title>
<script>
(function(){var base='/pityplanet/',p=location.pathname;if(p.indexOf(base)!==0)return;var rest=p.slice(base.length);var top=rest.split('/')[0];
var old=__OLD__;
if(old.indexOf(top)>-1&&top!==''){location.replace(base+'planet/'+rest+location.search+location.hash);return}
document.addEventListener('DOMContentLoaded',function(){document.body.hidden=false})})();
</script><style>body{font:18px/1.6 monospace;background:#F5F4EE;color:#101010;margin:0;padding:60px 24px;text-align:center}a{color:#101010}</style></head>
<body hidden><p>This page does not exist. 이 페이지는 없어요.</p><p><a href="/pityplanet/">wobble</a> · <a href="/pityplanet/planet/">pityplanet</a></p></body></html>'''


def write(path, s):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f: f.write(s)


def fonts():
    from fontTools import subset
    from fontTools.ttLib import TTFont
    d = os.path.join(ROOT, 'mag/fonts')
    os.makedirs(d, exist_ok=True)
    src = os.environ.get('FONT_SRC', '/tmp/f')

    def sub(infile, out, text=None, unicodes=None):
        opt = subset.Options(); opt.flavor = 'woff2'; opt.layout_features = ['*']
        f = TTFont(infile)
        s = subset.Subsetter(opt)
        if text is not None: s.populate(text=text)
        else: s.populate(unicodes=unicodes)
        s.subset(f); f.flavor = 'woff2'; f.save(out)
    latin = list(range(0x20, 0x250))
    if os.path.exists(os.path.join(src, 'Unb.ttf')):
        sub(os.path.join(src, 'Unb.ttf'), os.path.join(d, 'Unbounded.woff2'), unicodes=latin + [0x2192, 0x2190, 0x2197, 0x273A])
        shutil.copy(os.path.join(src, 'Unb-OFL.txt'), os.path.join(d, 'OFL-Unbounded.txt'))
    for fn, out, lic, licout in (('IS.ttf', 'InstrumentSerif.woff2', 'IS-OFL.txt', 'OFL-InstrumentSerif.txt'), ('ISI.ttf', 'InstrumentSerifItalic.woff2', None, None)):
        if os.path.exists(os.path.join(src, fn)):
            sub(os.path.join(src, fn), os.path.join(d, out), unicodes=latin + [0x2014, 0x2019])
            if lic: shutil.copy(os.path.join(src, lic), os.path.join(d, licout))
    if os.path.exists(os.path.join(src, 'NSK.ttf')):
        sub(os.path.join(src, 'NSK.ttf'), os.path.join(d, 'NotoSerifKR.woff2'), text=''.join(sorted(KO_HD)) + ' 0123456789.,:-/()+abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
        shutil.copy(os.path.join(src, 'NSK-OFL.txt'), os.path.join(d, 'OFL-NotoSerifKR.txt'))


def main():
    for old in ('issues', 'about'):
        shutil.rmtree(os.path.join(ROOT, old), ignore_errors=True)
    pages = {'index.html': page_home('', 'issues/01/'), 'issues/index.html': page_archive('../'),
             'issues/01/index.html': page_issue('../../'), 'about/index.html': page_about('../')}
    for i, a in enumerate(ARTICLES):
        pages[f"issues/01/{a['slug']}/index.html"] = page_article(i)
    for p, s in pages.items(): write(p, s)
    write('mag/mag.css', CSS); write('mag/mag.js', JS)
    old = sorted(n for n in os.listdir(PL) if os.path.isdir(os.path.join(PL, n)))
    write('404.html', NOT_FOUND.replace('__OLD__', json.dumps(old + ['explore.html'])))
    write('.nojekyll', '')
    fonts()
    for n in ('NotoSansKR.woff2', 'OFL-NotoSansKR.txt', 'BlackHanSans.woff2', 'OFL-BlackHanSans.txt', 'Anton.woff2', 'HakgyoansimGodeunjemokB.woff2', 'HakgyoansimGodeunjemokB_LICENSE.txt', 'OFL-Anton.txt'):
        p = os.path.join(ROOT, 'mag/fonts', n)
        if os.path.exists(p): os.remove(p)
    print('pages', len(pages), 'ko glyphs', len(KO_HD), 'things', N_THINGS, 'scenes', N_SCENES, 'gj', N_GJ)


if __name__ == '__main__':
    main()
