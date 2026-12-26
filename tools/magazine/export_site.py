#!/usr/bin/env python3
"""공개 저장소로 내보낼 사이트 파일만 골라 폴더에 담는다.

    python3 tools/magazine/export_site.py <내보낼 폴더>

원고(content/), 도구(tools/), 내부 문서(docs/, editorial/), 사진 원본과 대장(photo/)은 나가지 않는다.
photo/ 는 내보내는 페이지가 실제로 부르는 사진만 담는다. 목록에 없는 최상위 폴더가 새로 생기면
나가지 않으므로, 사이트에 필요하면 SITE_DIRS 에 더한다.
"""
import os, re, shutil, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SITE_DIRS = {'about', 'admin', 'concepts', 'data', 'issues', 'mag', 'opening', 'planet', 'saved', 'search', 'series'}
DOMAIN = 'webwobble.kr'   # CNAME 은 여기서 만든다. 원고 저장소의 Pages 설정을 지우면 그쪽 CNAME 도 사라지기 때문이다
SITE_FILES = {'index.html', '404.html', '.nojekyll', 'favicon.ico', 'feed.xml', 'robots.txt', 'sitemap.xml'}
NEVER_EXT = {'.md', '.py', '.patch', '.twee'}   # 폴더 안에 섞여 있는 작업 메모와 소스
PHOTO = re.compile(r'photo/[^\s"\'()<>?#\\]+\.(?:jpe?g|png|webp|gif|svg)', re.I)
TEXT = ('.html', '.css', '.js', '.json', '.xml')


def tracked():
    out = subprocess.run(['git', '-C', ROOT, 'ls-files', '-z'], check=True, capture_output=True).stdout
    return [p for p in out.decode('utf-8').split('\0') if p]


def pick(files):
    keep, used = [], set()
    for p in files:
        top = p.split('/')[0]
        if p in SITE_FILES or ('/' in p and top in SITE_DIRS and os.path.splitext(p)[1].lower() not in NEVER_EXT):
            keep.append(p)
    for p in keep:
        if p.endswith(TEXT) and not p.startswith('planet/'):
            used.update(PHOTO.findall(open(os.path.join(ROOT, p), encoding='utf-8', errors='ignore').read()))
    have = set(files)
    missing = sorted(u for u in used if u not in have)
    if missing:
        sys.exit('페이지가 부르는 사진이 저장소에 없다: ' + ', '.join(missing))
    return keep + sorted(used)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    dest = os.path.abspath(sys.argv[1])
    if os.path.exists(dest) and os.listdir(dest):
        sys.exit(f'비어 있지 않은 폴더라 멈춘다: {dest}')
    files = pick(tracked())
    for need in ('index.html', '.nojekyll'):
        if need not in files:
            sys.exit(f'{need} 이 없어서 멈춘다')
    size = 0
    for p in files:
        to = os.path.join(dest, p)
        os.makedirs(os.path.dirname(to), exist_ok=True)
        shutil.copyfile(os.path.join(ROOT, p), to)
        size += os.path.getsize(to)
    open(os.path.join(dest, 'CNAME'), 'w').write(DOMAIN + '\n')
    print(f'{len(files) + 1}개 파일, {size / 1e6:.0f}MB')


if __name__ == '__main__':
    main()
