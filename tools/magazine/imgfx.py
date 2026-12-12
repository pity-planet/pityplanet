""".webwobble picture treatments, two colours only (black + #FF3D00 on paper), static, same file for web and print.

    python3 tools/magazine/imgfx.py SRC.jpg TECHNIQUE OUT.png [--dpi 300] [--width-mm 210]

Techniques
  xerox      photocopy: hard tone curve, toner speckle, lid shadow at the edges, black only
  riso       risograph: black plate (shadows) + orange plate (mid tones), grain-dithered, orange plate off register
  selective  selective colour: the picture in black halftone, one hue family kept and printed in orange
  halftone   amplitude-modulated round dots at 45 degrees, black only (or orange with --ink orange)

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


TECH = {'xerox': xerox, 'riso': riso, 'selective': selective, 'halftone': halftone}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('tech', choices=sorted(TECH)); ap.add_argument('out')
    ap.add_argument('--width-mm', type=float, default=0); ap.add_argument('--dpi', type=int, default=300)
    ap.add_argument('--hue', default='0,45'); ap.add_argument('--mask'); ap.add_argument('--cell', type=int, default=0)
    a = ap.parse_args()
    if os.path.abspath(a.src) == os.path.abspath(a.out): raise SystemExit('refusing to overwrite the original')
    wpx = round(a.width_mm / 25.4 * a.dpi) if a.width_mm else 0
    im = _load(a.src, wpx)
    if a.tech == 'selective': res = selective(im, tuple(int(x) for x in a.hue.split(',')), cell=a.cell or None, mask=a.mask)
    elif a.tech == 'halftone': res = halftone(im, cell=a.cell or None)
    else: res = TECH[a.tech](im)
    res.save(a.out, dpi=(a.dpi, a.dpi))


if __name__ == '__main__':
    main()
