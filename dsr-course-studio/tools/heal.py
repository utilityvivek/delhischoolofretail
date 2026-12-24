#!/usr/bin/env python3
"""heal.py <picture.webp> box x0 y0 x1 y1 | line width x0 y0 x1 y1 ...: retouches a small fault in a photograph (a seam at a wrist, a patch on a plain shirt) by filling it smoothly from its edges.
Only for plain surfaces without a pattern. Coordinates in the picture's own pixels. The first version is kept in work/before-heal/."""
import os, shutil, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.sparse import lil_matrix, csr_matrix
from scipy.sparse.linalg import spsolve
f, kind, *v = sys.argv[1:]; v = [float(q) for q in v]; im = Image.open(f); A = im.mode; R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
keep = f"{R}/work/before-heal/{'-'.join(os.path.abspath(f).split('/')[-3:])}"; os.makedirs(os.path.dirname(keep), exist_ok=True); os.path.exists(keep) or shutil.copy(f, keep)
m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m)
if kind == 'box': d.rounded_rectangle(v, radius=min(v[2] - v[0], v[3] - v[1]) / 3, fill=255)
else: P = list(zip(v[1::2], v[2::2])); d.line(P, fill=255, width=int(v[0]), joint='curve')
k = np.asarray(m) > 0; ys, xs = np.nonzero(k); idx = -np.ones(k.shape, int); idx[ys, xs] = np.arange(len(ys)); a = np.asarray(im.convert('RGBA')).astype(float); n = len(ys)
I, J, D = [], [], []; B = np.zeros((n, 3)); I += list(range(n)); J += list(range(n)); D += [4.] * n
for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
    y, x = np.clip(ys + dy, 0, k.shape[0] - 1), np.clip(xs + dx, 0, k.shape[1] - 1); q = idx[y, x]; i = np.nonzero(q >= 0)[0]; I += list(i); J += list(q[i]); D += [-1.] * len(i); o = np.nonzero(q < 0)[0]; B[o] += a[y[o], x[o], :3]
M = csr_matrix((D, (I, J)), shape=(n, n)); a[ys, xs, :3] = np.stack([spsolve(M, B[:, c]) for c in range(3)], 1); r = np.random.RandomState(1).normal(0, .8, (n, 1)); a[ys, xs, :3] = np.clip(a[ys, xs, :3] + r, 0, 255)
Image.fromarray(a.round().astype('uint8')).convert(A).save(f, quality=95, method=5); print('healed', n, 'points in', f)
