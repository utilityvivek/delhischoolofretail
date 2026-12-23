#!/usr/bin/env python3
"""cleanshadow.py <slug> <shot> <thing>   A moving hand is photographed with its shadow. The shadow also holds a faint copy of whatever lies below it (letters,
the edge of a sheet of paper), and that copy travels with the hand. This makes the shadow smooth and leaves the hand itself untouched. The shadow also ends softly at the left and the upper edge of the picture, so the hand can move to the right and down.
Run it once after every `s.thing(..., catch=...)` over a printed or written surface. Shows before | after (shadow made 3 times stronger) in work/shadow.jpg."""
import sys, json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd
R = Path(__file__).resolve().parent.parent; slug, shot, name = sys.argv[1:4]; F = R / f'videos/shots/{slug}/{shot}/{name}.webp'
im = np.asarray(Image.open(F).convert('RGBA')).astype(np.float32); a = im[..., 3] / 255; W = im.shape[1] / 1920
solid = a > .93; lab, n = nd.label(solid)
if n: big = np.bincount(lab.ravel())[1:]; solid = np.isin(lab, 1 + np.where(big > 40 * W * W)[0])
obj = nd.binary_fill_holes(nd.binary_dilation(solid, iterations=max(1, round(3 * W)))) # the hand with its soft outline
free = (~obj).astype(np.float32); dist = nd.distance_transform_edt(~obj) / W
def smooth(sig): return nd.gaussian_filter(a * free, sig * W) / np.maximum(nd.gaussian_filter(free, sig * W), 1e-3)
near, mid, wide = smooth(5), smooth(16), smooth(34) # close to the hand the shadow is sharp, farther away it is soft
k1 = np.clip((dist - 6) / 22, 0, 1); k2 = np.clip((dist - 40) / 60, 0, 1); s = near * (1 - k1) + (mid * (1 - k2) + wide * k2) * k1
H_, W_ = a.shape; yy, xx = np.mgrid[:H_, :W_] / W; s = s * np.clip(xx / 150, 0, 1) * np.clip(yy / 110, 0, 1); s = np.where(s < .008, 0, s); edge = np.clip(dist / 5, 0, 1); new = np.where(obj, a, a * (1 - edge) + s * edge)
rgb = im[..., :3].copy(); rgb[(~obj) & (dist > 3)] = 0
out = np.dstack([rgb, np.clip(new * 255, 0, 255)]).round().astype(np.uint8)
keep = F.with_name(name + '.webp'); old = Image.fromarray(im.astype(np.uint8), 'RGBA'); Image.fromarray(out, 'RGBA').save(keep, quality=92, method=4, exact=True)
def view(x): b = np.full(x.shape[:2] + (3,), 236., np.float32); al = x[..., 3:4].astype(np.float32) / 255; al = np.where(al < .9, np.minimum(1, al * 3), al); return Image.fromarray((b * (1 - al) + x[..., :3] * al).clip(0, 255).astype(np.uint8)).resize((960, round(960 * x.shape[0] / x.shape[1])))
p, q = view(im), view(out); o = Image.new('RGB', (1920, p.height)); o.paste(p, (0, 0)); o.paste(q, (960, 0)); o.save(R / 'work/shadow.jpg', quality=90); print(name, 'tip-side edge at x', int(np.where(obj.any(0))[0][0] / W), '; shadow smoothed; largest change', round(float(np.abs(new - a).max()), 3))
