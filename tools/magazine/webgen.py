"""Webgen-style image treatments for the .webwobble cover (static, deterministic, no animation)."""
import numpy as np
from PIL import Image


def _field(w, h, seed):
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:h, 0:w].astype(float)
    p = rng.uniform(0, 6.28, 4)
    v = (np.sin(x / 41 + np.sin(y / 53 + p[0]) * 2.6 + p[1]) + np.sin((x * .6 + y) / 67 + p[2]) + np.sin(y / 29 + x / 131 + p[3]) * .8) / 3.6 + .5
    v = np.clip(v + rng.normal(0, .05, v.shape), 0, 1)
    pal = np.array([[11, 11, 11], [120, 20, 8], [255, 61, 0], [250, 170, 120], [247, 243, 234]], float)
    idx = v * (len(pal) - 1); i0 = np.clip(idx.astype(int), 0, len(pal) - 2); f = (idx - i0)[..., None]
    return pal[i0] * (1 - f) + pal[i0 + 1] * f, rng


def slitscan(w, h, seed):
    img, rng = _field(w, h, seed)
    out = img.copy()
    x = 0
    while x < w:
        run = int(rng.integers(30, 150))
        mode = rng.integers(0, 3)
        if mode == 0:      # stretch one column
            c = int(rng.integers(0, w)); out[:, x:x + run] = img[:, c:c + 1]
        elif mode == 1:    # stretch with vertical drift
            c = int(rng.integers(0, w))
            for k in range(min(run, w - x)): out[:, x + k] = np.roll(img[:, c], int(k * .6), axis=0)
        x += run
    return out


def mosaic(w, h, seed, tile=24):
    img = pixsort(w, h, seed + 7)
    rng = np.random.default_rng(seed)
    out = np.zeros_like(img) + 11
    gy, gx = h // tile, w // tile
    for ty in range(gy):
        for tx in range(gx):
            r = rng.random()
            if r < .22: continue                       # black void
            sy, sx = ty, tx
            if r > .45:
                sy = int(np.clip(ty + rng.integers(-3, 4), 0, gy - 1)); sx = int(np.clip(tx + rng.integers(-6, 7), 0, gx - 1))
            t = img[sy * tile:(sy + 1) * tile, sx * tile:(sx + 1) * tile]
            if r > .85: t = t[::4].repeat(4, 0)        # horizontal smear
            out[ty * tile:(ty + 1) * tile, tx * tile:(tx + 1) * tile] = t
    return out


def pixsort(w, h, seed):
    img, rng = _field(w, h, seed)
    lum = img.sum(2)
    for r in range(h):
        m = (lum[r] > 300) & (lum[r] < 720)
        c = 0
        while c < w:
            if m[c]:
                e = c
                while e < w and m[e]: e += 1
                if e - c > 4:
                    o = np.argsort(lum[r, c:e]); img[r, c:e] = img[r, c:e][o]
                c = e
            else: c += 1
    for _ in range(10):
        a = int(rng.integers(0, h - 20)); b = a + int(rng.integers(6, 26))
        img[a:b] = np.roll(img[a:b], int(rng.integers(-90, 90)), axis=1)
    return img


def strip(path, seed=21):
    """Wide strip: slit-scan | tile mosaic | pixel-sort, nearest-neighbour upscaled."""
    W, H = 640, 120
    parts = [slitscan(W // 3, H, seed), mosaic(W // 3 + 1, H, seed + 1, 8), pixsort(W - 2 * (W // 3), H, seed + 2)]
    parts[1] = parts[1][:, :W // 3]
    row = np.concatenate(parts, axis=1)
    Image.fromarray(row.astype('uint8')).resize((W * 3, H * 3), Image.NEAREST).save(path, optimize=True)
