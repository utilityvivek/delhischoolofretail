#!/usr/bin/env python3
"""A state that was photographed over the whole picture hides the people who stand behind it. This keeps only what is really new in it (a card, a sign), cut along its outline.
python3 tools/cutstates.py <slug> <shot> a b c [t=16]"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
D = Path(__file__).resolve().parent.parent / 'videos/shots' / sys.argv[1] / sys.argv[2]; j = json.loads((D / 'shot.json').read_text()); R = j['rects']; A = [a for a in sys.argv[3:] if '=' not in a]; t = int(next((a[2:] for a in sys.argv[3:] if a.startswith('t=')), 16)); bg = np.asarray(Image.open(D / 'bg.webp').convert('RGB').resize((1920, 1080)), int)
for n in A:
    q = [round(v * 1920) for v in R[n]]; im = Image.open(D / f'{n}.webp').convert('RGBA').resize((q[2] - q[0], q[3] - q[1])); a = np.asarray(im, int); m = (np.abs(a[..., :3] - bg[q[1]:q[3], q[0]:q[2]]).max(axis=2) > t) & (a[..., 3] > 128); m = nd.binary_opening(m, iterations=2); m = nd.binary_fill_holes(nd.binary_closing(m, iterations=4)); lab, k = nd.label(m); size = nd.sum(m, lab, range(1, k + 1)); m = np.isin(lab, [i + 1 for i, s in enumerate(size) if s > 900]); m = nd.binary_dilation(m, iterations=1)
    al = Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(.9)); ys, xs = np.where(np.asarray(al) > 3); b = [max(0, xs.min() - 2), max(0, ys.min() - 2), xs.max() + 3, ys.max() + 3]; im.putalpha(al); im.crop(b).save(D / f'{n}.webp', quality=93, method=4); R[n] = [(q[0] + int(b[0])) / 1920, (q[1] + int(b[1])) / 1920, (q[0] + int(b[2])) / 1920, (q[1] + int(b[3])) / 1920]; print(n, [round(v * 1920) for v in R[n]], k, 'parts')
(D / 'shot.json').write_text(json.dumps(j))
