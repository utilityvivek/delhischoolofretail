#!/usr/bin/env python3
"""edges.py <slug> [shot ...]: a state picture is a rectangle laid over the background. Where its rim differs from what lies below, a faint square (or half an old object) shows in the film.
It measures the rim of every state against the background and names the ones to look at: up to about 3 nobody sees; 3 to 8: tools/feather.py; more, or a leftover: give the state the whole set (s.all()) in the kit file and photograph it again."""
import glob, json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = 0
for d in sorted(glob.glob(f'{R}/videos/shots/{sys.argv[1]}/*/shot.json')):
    D = os.path.dirname(d); s = os.path.basename(D); J = json.load(open(d)); P = set(J.get('people', {})); Q = J.get('seqs', {})
    if (sys.argv[2:] and s not in sys.argv[2:]) or not os.path.exists(D + '/bg.webp'): continue
    B = Image.open(D + '/bg.webp').convert('RGB'); w, h = B.size; B = np.asarray(B).astype(float)
    for name, r in J['rects'].items():
        f = f'{D}/{name}.webp'
        if name.split('-')[0] in P or not os.path.exists(f) or any(name.startswith(q) and name[len(q):] not in ('', '00') for q in Q): continue
        im = Image.open(f)
        if im.mode != 'RGB': continue
        x0, y0 = round(r[0] * w), round(r[1] * w); a = np.asarray(im.resize((round((r[2] - r[0]) * w), round((r[3] - r[1]) * w)))).astype(float); H, W = min(a.shape[0], h - y0), min(a.shape[1], w - x0); a = a[:H, :W]; b = B[y0:y0 + H, x0:x0 + W]; e = np.abs(nd.uniform_filter(a - b, (5, 5, 1))).max(-1); m = {}
        if r[0] > .002: m['left'] = nd.uniform_filter1d(e[:, 1:4].mean(1), 25).max()
        if r[2] < .998: m['right'] = nd.uniform_filter1d(e[:, -4:-1].mean(1), 25).max()
        if r[1] > .002: m['top'] = nd.uniform_filter1d(e[1:4].mean(0), 25).max()
        if r[3] < .5605: m['bottom'] = nd.uniform_filter1d(e[-4:-1].mean(0), 25).max()
        m = {k: round(float(v), 1) for k, v in m.items() if v > 3}
        if m: T += 1; print(f'{s}/{name}: ' + ', '.join(f'{k} {v}' for k, v in m.items()))
print(f'{T} states to look at')
