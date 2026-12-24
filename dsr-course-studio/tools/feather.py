#!/usr/bin/env python3
"""feather.py <slug> [shot ...]: softens the edge of every state picture (a changed part of a set). Such a picture is a rectangle laid over the background; when the light in it is a little different, its edge shows as a faint square.
The outer 16 pixels become transparent step by step, except where the rectangle ends at the edge of the frame. Done once per picture (a softened one has transparency already). gather.sh does it for every lesson."""
import glob, json, os, sys
import numpy as np
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); n = 0; N = 16
for d in sorted(glob.glob(f'{R}/videos/shots/{sys.argv[1]}/*/shot.json')):
    D = os.path.dirname(d); s = os.path.basename(D); J = json.load(open(d)); P = set(J.get('people', {}))
    if sys.argv[2:] and s not in sys.argv[2:]: continue
    for name, r in J['rects'].items():
        f = f'{D}/{name}.webp'
        if name.split('-')[0] in P or not os.path.exists(f): continue
        im = Image.open(f)
        if im.mode != 'RGB': continue
        w, h = im.size
        if r[2] - r[0] > .985 and r[3] - r[1] > .55: continue   # the whole frame
        x = np.minimum(np.where(r[0] < .002, 1, (np.arange(w) + .5) / N), np.where(r[2] > .998, 1, (w - np.arange(w) - .5) / N)); y = np.minimum(np.where(r[1] < .002, 1, (np.arange(h) + .5) / N), np.where(r[3] > .5605, 1, (h - np.arange(h) - .5) / N))
        a = np.clip(x, 0, 1)[None, :] * np.clip(y, 0, 1)[:, None]; a = a * a * (3 - 2 * a); o = im.convert('RGBA'); o.putalpha(Image.fromarray((a * 255).round().astype('uint8'))); o.save(f, quality=93, method=5, exact=True); n += 1
print(f'{n} edges softened')
