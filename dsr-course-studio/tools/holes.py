#!/usr/bin/env python3
"""holes.py <slug> [mend] [shot ...]: finds black holes in photographs of several people, and closes them.
Everybody is photographed alone. Where two bodies push into each other (an elbow in a neighbour's sleeve), the part inside the other gets no light and is pure black, and it lies on top.
What stands in front of it is the neighbour's sleeve, which is already on the layer below: "mend" makes the black part transparent. Run it for every lesson with groups, before the first look."""
import glob, json, os, shutil, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = [a for a in sys.argv[2:] if a != 'mend']; MEND = 'mend' in sys.argv; bad = n = 0

def look(D, J, P):
    im = Image.open(D + '/bg.webp').convert('RGB'); w, h = im.size; own = {p: np.zeros((h, w), bool) for p in P}; body = {}
    for p in P:
        for k in ('body', 'head'):
            x = J['rects'].get(f'{p}-{k}'); f = f'{D}/{p}-{k}.webp'
            if not x or not os.path.exists(f): continue
            a = Image.open(f).convert('RGBA'); a = a.resize((max(1, round((x[2] - x[0]) * w)), max(1, round((x[3] - x[1]) * w)))); at = (round(x[0] * w), round(x[1] * w)); im.paste(a, at, a)
            m = Image.new('L', (w, h)); m.paste(a.getchannel('A'), at); m = np.asarray(m) > 120; own[p] |= m
            if k == 'body': body[p] = m
    k = nd.binary_opening(np.asarray(im).max(-1) < 5, iterations=2); l, m = nd.label(k); out = []
    for i, z in enumerate(nd.sum(k, l, range(1, m + 1)) if m else []):
        if z < 60: continue
        q = l == i + 1; ring = nd.binary_dilation(q, iterations=7) & ~k; who = [p for p in P if (own[p] & ring).sum() > 12]
        on = [p for p in P if p in body and (body[p] & q).sum() > .85 * z]   # the last of these lies on top; the one below it is what we should see
        if len(who) > 1 and len(on) > 1: y, x = nd.center_of_mass(q); out.append((q, on[-1], on[-2], int(z), x / w, y / h))
    v = np.asarray(im).max(-1); out = [(q | (nd.binary_dilation(q, iterations=14) & (v < 62)), *t) for q, *t in out]   # and the dark rim around it
    return out, w, h

for d in sorted(glob.glob(f'{R}/videos/shots/{sys.argv[1]}/*/shot.json')):
    D = os.path.dirname(d); s = os.path.basename(D); J = json.load(open(d)); P = list(J.get('people', {}))
    if (A and s not in A) or len(P) < 2 or not os.path.exists(D + '/bg.webp'): continue
    n += 1; H, w, h = look(D, J, P)
    for q, top, below, z, x, y in H:
        print(f'BLACK HOLE {sys.argv[1]}/{s}: {z} points at {x:.2f} {y:.2f}, {top} inside {below}')
        if not MEND: bad = 1; continue
        f = f'{D}/{top}-body.webp'; r = J['rects'][f'{top}-body']; keep = f'{R}/work/before-mend/{sys.argv[1]}-{s}-{top}-body.webp'; os.makedirs(os.path.dirname(keep), exist_ok=True); os.path.exists(keep) or shutil.copy(f, keep)
        a = Image.open(f).convert('RGBA'); x0, y0 = round(r[0] * w), round(r[1] * w); m = nd.gaussian_filter(nd.binary_dilation(q, iterations=3).astype(float), 1.0); m = np.pad(m, ((0, a.size[1]), (0, a.size[0])))[y0:y0 + a.size[1], x0:x0 + a.size[0]]
        b = np.asarray(a).copy(); b[..., 3] = np.round(b[..., 3] * (1 - np.clip(m * 1.15, 0, 1))); Image.fromarray(b).save(f, quality=95, method=5, exact=True)
    if MEND and H: L = look(D, J, P)[0]; print('  mended' if not L else f'  STILL {len(L)}: photograph {s} again with more room between the people'); bad |= bool(L)
print(f'{n} sets with several people looked at;', 'something is left to do' if bad else 'no black holes'); sys.exit(bad)
