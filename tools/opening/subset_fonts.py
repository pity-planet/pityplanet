"""opening/ 에서 쓰는 글꼴 부분집합을 만든다. python3 tools/opening/subset_fonts.py"""
import os, shutil
from fontTools import subset
from fontTools.ttLib import TTFont
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = os.path.join(ROOT, 'tools/magazine/fonts-src')
OUT = os.path.join(ROOT, 'opening/fonts')
os.makedirs(OUT, exist_ok=True)

def ksx1001_hangul():
    s = set()
    for hi in range(0xB0, 0xC9):
        for lo in range(0xA1, 0xFF):
            try: s.add(bytes([hi, lo]).decode('euc-kr'))
            except Exception: pass
    return s

chars = set(chr(c) for c in range(0x20, 0x250)) | ksx1001_hangul()
chars |= set(chr(c) for c in range(0x3041, 0x30FF))      # kana
chars |= set('·→←↑↓↗✺×—–…“”‘’■□▲△●○◆◇▒░▓█┼│─')
chars |= set('가-힣')
def sub(infile, out):
    opt = subset.Options(); opt.flavor = 'woff2'; opt.layout_features = ['*']
    opt.drop_tables += ['vhea', 'vmtx', 'VORG']
    f = TTFont(os.path.join(SRC, infile))
    s = subset.Subsetter(opt); s.populate(text=''.join(chars)); s.subset(f)
    f.flavor = 'woff2'; f.save(os.path.join(OUT, out))
sub('Galmuri11.ttf', 'Galmuri11.woff2')
sub('Galmuri11-Bold.ttf', 'Galmuri11Bold.woff2')
sub('GalmuriMono11.ttf', 'GalmuriMono11.woff2')
shutil.copy(os.path.join(SRC, 'Galmuri-OFL.txt'), os.path.join(OUT, 'OFL-Galmuri.txt'))
