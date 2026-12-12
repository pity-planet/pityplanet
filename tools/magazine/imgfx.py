""".webwobble picture treatments, two colours only (black + #FF3D00 on paper), static, same file for web and print.

    python3 tools/magazine/imgfx.py SRC.jpg TECHNIQUE OUT.png [--dpi 300] [--width-mm 210]

Techniques
  xerox      photocopy: hard tone curve, toner speckle, lid shadow at the edges, black only
  riso       risograph: black plate (shadows) + orange plate (mid tones), grain-dithered, orange plate off register
  selective  selective colour: the picture in black halftone, one hue family kept and printed in orange
  halftone   amplitude-modulated round dots at 45 degrees, black only (or orange with --ink orange)

--point treats only the point of the picture (the subject, the key object) and leaves the rest in the
photograph's own tone. This is the house default; whole-picture treatment is the exception.

Originals are never written to. Output is RGB on the paper tone for screen; --plates also writes one
greyscale file per ink (black, orange) for the printer. Every random step uses a fixed seed: same input, same output.
"""
import argparse, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

PAPER = np.array([246, 242, 234], float)
BLACK = np.array([17, 17, 17], float)
ORANGE = np.array([255, 61, 0], float)


def _load(src, width_px):
    im = Image.open(src).convert('RGB')
    if width_px and im.width != width_px:
        im = im.resize((width_px, round(im.height * width_px / im.width)), Image.LANCZOS)
    return im


def _lum(im):
    a = np.asarray(im, float) / 255
    return 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]


def _compose(plates):
    """plates: list of (coverage 0..1 array, ink rgb). Inks multiply on paper, like overprinting."""
    out = np.ones(plates[0][0].shape + (3,)) * PAPER / 255
    for cov, ink in plates:
        out *= 1 - cov[..., None] * (1 - ink / 255)
    return Image.fromarray(np.clip(out * 255, 0, 255).astype(np.uint8))


def _screen(tone, cell, angle):
    """Round-dot halftone of tone (0 paper .. 1 solid ink), returns coverage 0/1 at the same size."""
    h, w = tone.shape
    big = int(math.hypot(w, h)) + 2 * cell
    img = Image.fromarray((tone * 255).astype(np.uint8)).rotate(angle, expand=True, fillcolor=0, resample=Image.BILINEAR)
    W2, H2 = img.size
    t = np.asarray(img, float) / 255
    out = Image.new('L', (W2, H2), 0)
    d = ImageDraw.Draw(out)
    for y in range(0, H2, cell):
        for x in range(0, W2, cell):
            v = t[y:y + cell, x:x + cell].mean() if t[y:y + cell, x:x + cell].size else 0
            if v <= 0.02: continue
            r = cell * math.sqrt(v / math.pi) * 1.02
            cx, cy = x + cell / 2, y + cell / 2
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    out = out.rotate(-angle, resample=Image.BILINEAR)
    l, tp = (W2 - w) // 2, (H2 - h) // 2
    return (np.asarray(out.crop((l, tp, l + w, tp + h)), float) / 255 > .5).astype(float)


def _grain(tone, seed, size=1):
    """Riso-like stochastic dither: compare with blue-ish noise (blurred white noise, re-stretched)."""
    rng = np.random.default_rng(seed)
    n = rng.random(tone.shape)
    if size > 1:
        n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(size)), float) / 255
        n = (n - n.min()) / (n.max() - n.min() + 1e-9)
    return (tone > n).astype(float)


def halftone(im, cell=None, ink='black', angle=45):
    tone = 1 - _lum(im)
    tone = np.clip((tone - .04) / .92, 0, 1)
    cell = cell or max(6, im.width // 110)
    return _compose([(_screen(tone, cell, angle), BLACK if ink == 'black' else ORANGE)])


def xerox(im, seed=7):
    L = _lum(im)
    L = np.asarray(Image.fromarray((L * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(max(1, im.width // 900))), float) / 255
    tone = 1 / (1 + np.exp((L - .5) * 14))  # hard S curve
    h, w = tone.shape
    yy, xx = np.mgrid[0:h, 0:w]
    edge = np.minimum.reduce([xx, w - 1 - xx, yy, h - 1 - yy]) / (0.06 * min(w, h))
    tone = np.maximum(tone, np.clip(1 - edge, 0, 1) ** 2 * .85)  # lid shadow
    rng = np.random.default_rng(seed)
    speck = rng.random((h, w)) < .004
    speck = np.asarray(Image.fromarray((speck * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)), float) / 255
    streak = (rng.random(w) < .01)[None, :] * (rng.random((h, 1)) < .6) * .35
    cov = np.clip(tone + speck * .9 + streak, 0, 1)
    cov = _grain(cov, seed + 1)  # toner is either on the paper or not
    return _compose([(cov, BLACK)])


def riso(im, seed=11, offset=None):
    a = np.asarray(im, float) / 255
    L = _lum(im)
    k = np.clip((.55 - L) / .55, 0, 1) ** 1.2  # black plate: shadows
    warm = np.clip(a[..., 0] - a[..., 2], 0, 1)  # orange plate: warm areas and mid tones
    o = np.clip(.65 * (1 - np.abs(L - .5) * 2) + .9 * warm, 0, 1) * .85
    kp = _grain(k, seed, 1)
    op = _grain(o, seed + 5, 1)
    off = offset if offset is not None else max(2, im.width // 300)
    op = np.roll(np.roll(op, off, axis=1), off // 2, axis=0)  # off register
    return _compose([(op, ORANGE), (kp, BLACK)])


def selective(im, hue=(0, 45), sat_min=.25, cell=None, mask=None):
    """Keep one hue family (colour originals), or the white area of a mask drawn by the photo editor (greyscale originals)."""
    a = np.asarray(im.convert('HSV'), float) / 255
    hdeg = a[..., 0] * 360
    lo, hi = hue
    inside = ((hdeg >= lo) & (hdeg <= hi)) if lo <= hi else ((hdeg >= lo) | (hdeg <= hi))
    keep = (inside & (a[..., 1] >= sat_min)).astype(float)
    if mask is not None:
        keep = np.asarray(Image.open(mask).convert('L').resize(im.size), float) / 255
        a[..., 1] = np.maximum(a[..., 1], .6)
    keep = np.asarray(Image.fromarray((keep * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)), float) / 255
    tone = np.clip((1 - _lum(im) - .04) / .92, 0, 1)
    cell = cell or max(5, im.width // 140)
    kcov = _screen(tone * (1 - keep * .85), cell, 45)
    ocov = keep * np.clip(.35 + a[..., 1] * .65, 0, 1)
    return _compose([(ocov, ORANGE), (kcov, BLACK)])


def region(spec, size):
    """Mask (0..1) for the point of the picture. spec is a mask PNG path (white = point) or shapes in 0..1 coordinates:
    'poly:x,y x,y x,y;ell:cx,cy,rx,ry;rect:x0,y0,x1,y1' (several shapes joined with ';')."""
    w, h = size
    if spec.lower().endswith(('.png', '.jpg')):
        return np.asarray(Image.open(spec).convert('L').resize(size), float) / 255
    m = Image.new('L', size, 0); d = ImageDraw.Draw(m)
    for part in spec.split(';'):
        kind, _, nums = part.strip().partition(':')
        if kind == 'poly':
            pts = [tuple(float(v) for v in xy.split(',')) for xy in nums.split()]
            d.polygon([(x * w, y * h) for x, y in pts], fill=255)
        else:
            v = [float(x) for x in nums.split(',')]
            if kind == 'ell':
                cx, cy, rx, ry = v; d.ellipse(((cx - rx) * w, (cy - ry) * h, (cx + rx) * w, (cy + ry) * h), fill=255)
            elif kind == 'rect':
                d.rectangle((v[0] * w, v[1] * h, v[2] * w, v[3] * h), fill=255)
    return np.asarray(m, float) / 255


def refine(im, m, iters=6, holes=True):
    """Pull a rough region in to the outline of the thing inside it (GrabCut, needs opencv-python-headless).
    Outside the rough region is background; inside it is probably the point."""
    import cv2
    rough = (m > .5).astype(np.uint8)
    g = np.full(rough.shape, cv2.GC_BGD, np.uint8)
    g[rough == 1] = cv2.GC_PR_FGD
    bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    img = cv2.cvtColor(np.asarray(im.convert('RGB')), cv2.COLOR_RGB2BGR)
    cv2.grabCut(img, g, None, bgd, fgd, iters, cv2.GC_INIT_WITH_MASK)
    out = np.isin(g, (cv2.GC_FGD, cv2.GC_PR_FGD)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(out)  # keep the biggest piece, fill its holes
    if n > 1:
        out = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
    if not holes:  # thin things like a bridge arch keep their openings
        return out.astype(float)
    cnt, _ = cv2.findContours(out, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    filled = np.zeros_like(out); cv2.drawContours(filled, cnt, -1, 1, -1)
    return filled.astype(float)


def point(im, tech, spec, cell=None, fit='fill'):
    """fit: 'fill' pulls the region in to the outline and fills it, 'open' keeps openings, 'dark' keeps only thin dark
    structures inside the region, 'none' uses the shapes as drawn."""
    """Treat only the point of the picture. The rest stays the original photograph's tone, printed in black only."""
    m = region(spec, im.size)
    L = _lum(im)
    if fit == 'dark':  # thin dark structures (steel, wires, lettering): only the pixels darker than their surroundings
        bg = np.asarray(Image.fromarray((L * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(im.width / 120)), float) / 255
        thin = (L < bg - .06).astype(np.uint8) * 255
        thin = np.asarray(Image.fromarray(thin).filter(ImageFilter.MaxFilter(3)), float) / 255
        m = m * thin
    elif fit != 'none' and not spec.lower().endswith(('.png', '.jpg')):
        m = refine(im, m, holes=fit == 'fill')
    m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(max(1, im.width / 800))), float) / 255
    base = _compose([(np.clip((1 - L) * .96, 0, 1), BLACK)])  # untouched tones, one ink
    if tech == 'riso':
        fx = riso(im)
    elif tech == 'xerox':
        fx = xerox(im)
    elif tech == 'halftone':  # orange dots for the point, shadows in black dots at another angle
        c = cell or max(6, im.width // 110)
        o = _screen(np.clip((1 - L - .12) / .85, 0, 1) ** 1.2, c, 45)  # whites stay paper, so the edge melts into highlights
        k = _screen(np.clip((.35 - L) / .35, 0, 1), c, 75)
        fx = _compose([(o, ORANGE), (k, BLACK)])
    elif tech == 'selective':  # point printed as an orange continuous tone, deepest shadows in black
        fx = _compose([(np.clip((1 - L) * 1.1, 0, 1), ORANGE), (np.clip((.3 - L) / .3, 0, 1) * .8, BLACK)])
    else:
        raise ValueError(tech)
    a, b = np.asarray(base, float), np.asarray(fx, float)
    return Image.fromarray(np.clip(a * (1 - m[..., None]) + b * m[..., None], 0, 255).astype(np.uint8))


TECH = {'xerox': xerox, 'riso': riso, 'selective': selective, 'halftone': halftone}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('tech', choices=sorted(TECH)); ap.add_argument('out')
    ap.add_argument('--width-mm', type=float, default=0); ap.add_argument('--dpi', type=int, default=300)
    ap.add_argument('--hue', default='0,45'); ap.add_argument('--mask'); ap.add_argument('--cell', type=int, default=0)
    ap.add_argument('--ink', default='', help='spot colour of the issue, e.g. #485CC7 (default brand #FF3D00)')
    ap.add_argument('--fit', default='fill', choices=['fill', 'open', 'dark', 'none'])
    ap.add_argument('--point', help='treat only this region (mask PNG or shapes, see region()); the rest keeps the photo tone')
    a = ap.parse_args()
    global ORANGE
    if a.ink: ORANGE = np.array([int(a.ink.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)], float)
    if os.path.abspath(a.src) == os.path.abspath(a.out): raise SystemExit('refusing to overwrite the original')
    wpx = round(a.width_mm / 25.4 * a.dpi) if a.width_mm else 0
    im = _load(a.src, wpx)
    if a.point: res = point(im, a.tech, a.point, cell=a.cell or None, fit=a.fit)
    elif a.tech == 'selective': res = selective(im, tuple(int(x) for x in a.hue.split(',')), cell=a.cell or None, mask=a.mask)
    elif a.tech == 'halftone': res = halftone(im, cell=a.cell or None)
    else: res = TECH[a.tech](im)
    res.save(a.out, dpi=(a.dpi, a.dpi))


if __name__ == '__main__':
    main()
