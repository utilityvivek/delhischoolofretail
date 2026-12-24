#!/usr/bin/env python3
"""facegrid.py <slug> [shot ...]: every face of a lesson on one sheet, each person in every mood that was photographed (nothing to type).
Put together as the video does (background, body, head, eyes, mouth) and cut from the hair to the chest. Looks for: neck, chest, glasses, mouth, a wrong mood, a hand in a sleeve.
Writes work/facegrid-a.jpg (and -b, -c ... when there are more than 24)."""
import glob, json, os, sys
from pathlib import Path
from PIL import Image, ImageDraw
R = Path(__file__).resolve().parent.parent; S = R / 'videos/shots' / sys.argv[1]; W, H = 1920, 1080; T = []
for d in sorted(p.parent for p in S.glob('*/shot.json')):
    if sys.argv[2:] and d.name not in sys.argv[2:]: continue
    J = json.loads((d / 'shot.json').read_text()); rects = J['rects']; who = sorted({k.split('-')[0] for k in rects if k.endswith('-head')})
    if not who: continue
    base = Image.open(d / 'bg.webp').convert('RGBA').resize((W, H)); lay = lambda pic, part: (lambda r: pic.alpha_composite((lambda im: im.resize((r[2] - r[0], r[3] - r[1])))(Image.open(d / f'{part}.webp').convert('RGBA')), (max(0, r[0]), max(0, r[1]))))([round(v * W) for v in rects[part]])
    for p in J.get('people', {}) or who:   # first everybody's body and head, in the order of the set
        if f'{p}-body' in rects and (d / f'{p}-body.webp').exists(): lay(base, f'{p}-body')
        if f'{p}-head' in rects and (d / f'{p}-head.webp').exists(): lay(base, f'{p}-head')
    for p in who:
        for m in sorted({k.split('-')[1] for k in rects if k.startswith(p + '-') and k.endswith('-m0')}):
            pic = base.copy()
            for part in (f'{p}-{m}-e0', f'{p}-{m}-m0'):
                if (d / f'{part}.webp').exists(): lay(pic, part)
                else: print('MISSING', d.name, part)
            h = [v * W for v in rects[f'{p}-head']]; k = max(h[2] - h[0], h[3] - h[1]) * 1.45; cx = (h[0] + h[2]) / 2; y0 = max(0, min(h[1] - k * .06, H - k)) if k < H else 0; k = min(k, H); x0 = max(0, min(cx - k / 2, W - k))
            t = pic.convert('RGB').crop((round(x0), round(y0), round(x0 + k), round(y0 + k))).resize((480, 480)); ImageDraw.Draw(t).text((8, 6), f'{d.name}:{p}:{m}', fill='red'); T.append(t)
for n in range(0, len(T), 24):
    P = T[n:n + 24]; o = Image.new('RGB', (4 * 480, (len(P) + 3) // 4 * 480 if len(P) <= 16 else 0) if len(P) <= 16 else (6 * 480, (len(P) + 5) // 6 * 480), '#111'); c = 4 if len(P) <= 16 else 6
    for i, t in enumerate(P): o.paste(t, (i % c * 480, i // c * 480))
    o.thumbnail((2000, 2000)); f = R / f'work/facegrid-{"abcdefgh"[n // 24]}.jpg'; o.save(f, quality=90); print(len(P), 'faces on', f.relative_to(R))
