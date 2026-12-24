#!/usr/bin/env python3
"""Handwriting row by row: splits a written state of a photograph into its rows, so that every row can appear under the pen.
python3 tools/rows.py <slug> <shot> a:a1,a2 b:b1,b2      (every state is compared with the one before it; the first with the empty picture)
Writes <row>.webp, its place in shot.json and "ink" = where its letters begin, end and stand. In the lesson: pen_rows() of lessonkit.py."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
D = Path(__file__).resolve().parent.parent / 'videos/shots' / sys.argv[1] / sys.argv[2]; j = json.loads((D / 'shot.json').read_text()); R = j['rects']; ink = j.setdefault('ink', {})
bg = Image.open(D / 'bg.webp').convert('RGB').resize((1920, 1080))
def on(base, n): q = [round(v * 1920) for v in R[n]]; im = base.copy(); a = Image.open(D / f'{n}.webp').convert('RGBA').resize((q[2] - q[0], q[3] - q[1])); im.paste(a, (q[0], q[1]), a); return im
last = bg
for arg in sys.argv[3:]:
    n, names = arg.split(':'); names = names.split(','); now = on(bg, n); m = np.abs(np.asarray(now, int) - np.asarray(last, int)).max(axis=2) > 60; prof = m.sum(axis=1); ys = np.where(prof > 3)[0]; top, bot = ys[0], ys[-1]; q = [round(v * 1920) for v in R[n]]; h = (bot - top) / len(names); cuts = [q[1] if last is bg else int(max(q[1], top - 8))]
    for i in range(1, len(names)): c = top + h * i; lo, hi = int(c - h * .3), int(c + h * .3); w = prof[lo:hi]; cuts.append(int(np.mean(np.where(w == w.min())[0])) + lo)
    cuts.append(q[3]); im = Image.open(D / f'{n}.webp').convert('RGBA'); k = im.size[0] / (q[2] - q[0])
    for i, name in enumerate(names):
        a, b = cuts[i], cuts[i + 1]; im.crop((0, round((a - q[1]) * k), im.size[0], round((b - q[1]) * k))).save(D / f'{name}.webp', quality=92, method=4); R[name] = [q[0] / 1920, a / 1920, q[2] / 1920, b / 1920]; xs = np.where(m[a:b].any(axis=0))[0]; yy = np.where(m[a:b].any(axis=1))[0] + a; w = m[a:b].sum(axis=1); base = int(a) + int(np.searchsorted(np.cumsum(w), .82 * w.sum())); ink[name] = [int(xs[0]), int(xs[-1]), int(base)]; print(name, 'rows', a, b, 'letters', ink[name], 'ink', int(yy[0]), int(yy[-1]))
    last = now
(D / 'shot.json').write_text(json.dumps(j))
