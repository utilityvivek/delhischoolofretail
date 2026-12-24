#!/usr/bin/env python3
"""calmsun.py <folder with pictures> <new folder> [y]: strong sun outdoors makes a white patch on dark hair and hard shadows on a plain yellow or orange shirt. This makes the hair dark again and the shirt calm.
y: down to this line (pixels from the top) also the shine at the very top of the head. For the pictures of a moving person; paste the first of them over the background afterwards. Look at the result in large."""
import sys, glob, os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, distance_transform_edt as dt, binary_opening, label
src, dst = sys.argv[1], sys.argv[2]
ss = lambda t: (lambda u: u*u*(3-2*u))(np.clip(t, 0, 1))
for f in sorted(glob.glob(src + '/*.webp')):
    im = Image.open(f); mode = im.mode; A = np.asarray(im.convert('RGBA')).astype(float); c = A[..., :3]; R, G, B = c[..., 0], c[..., 1], c[..., 2]; L = c @ (.3, .59, .11)
    # the shirt
    m = (R > 120) & (B < .50 * R) & (G > .52 * R) & (G < .82 * R); m = binary_opening(m, iterations=3); lab, n = label(m); big = np.bincount(lab.ravel())[1:].argmax() + 1; m = lab == big
    d = dt(m); w = ss((d - 6) / 46); ys = np.where(m.any(1))[0]; y0, y1 = ys[0], ys[-1]; yy = np.arange(m.shape[0])[:, None]
    M = m.astype(float); s = 78; base = gf(L * M, s) / np.maximum(gf(M, s), 1e-3); q = 1 + (np.clip(base / np.maximum(L, 1), .7, 1.5) - 1) * w * .90
    c = c * q[..., None]
    # the shine on the hair: bright, nearly grey, next to dark brown hair and above the eyes
    dark = gf(((L < 75) & (R >= B - 6)).astype(float), 26); grey = (np.abs(R - B) < 64) & (G > .90 * R) & (R >= B - 4) & (L > 78); h = gf((grey & (yy < y0 - 60)).astype(float), 1.6) * np.maximum(ss((dark - .30) / .18), ss((dark - .05) / .10) * (yy < int(sys.argv[3]) + (120 if m.shape[0] > 1060 else 0) if len(sys.argv) > 3 else 0))
    L2 = c @ (.3, .59, .11); t = 62 + (np.clip(L2, 62, 255) - 62) * .16; k = np.where(L2 > 62, t / np.maximum(L2, 1), 1); hair = np.array([1.12, .96, .92]); tint = 1 + (hair - 1) * ss((L2 - 90) / 80)[..., None]
    c = c * (1 - h[..., None]) + c * k[..., None] * tint * h[..., None]
    A[..., :3] = np.clip(c, 0, 255); Image.fromarray(A.astype(np.uint8)).convert(mode).save(dst + '/' + os.path.basename(f), quality=93, method=5)
print('ok', len(glob.glob(src + '/*.webp')))
