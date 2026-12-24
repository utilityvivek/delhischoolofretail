#!/usr/bin/env python3
"""look.py <slug> [shot | shot:state,state ...]: the finished photographs of a lesson on one sheet (work/look.jpg), with the people in them and the states you name. No shot named: the newest nine."""
import glob, json, os, sys
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = f'{R}/videos/shots/{sys.argv[1]}/'
S = sys.argv[2:] or [os.path.basename(os.path.dirname(p)) for p in sorted(glob.glob(D + '*/done'), key=os.path.getmtime)[-9:]]
W, H, c = 640, 360, 3; out = Image.new('RGB', (W * c, H * ((len(S) + c - 1) // c)))
for i, q in enumerate(S):
    s, _, t = q.partition(':'); im = Image.open(D + s + '/bg.webp').convert('RGB'); w = im.size[0]; r = json.load(open(D + s + '/shot.json')); N = []
    for p in r.get('people', {}): N += [f'{p}-body', f'{p}-head']
    for n in N + [x for x in t.split(',') if x]:
        x = r['rects'].get(n); f = D + f'{s}/{n}.webp'
        if x and os.path.exists(f): a = Image.open(f).convert('RGBA').resize((max(1, round((x[2] - x[0]) * w)), max(1, round((x[3] - x[1]) * w)))); im.paste(a, (round(x[0] * w), round(x[1] * w)), a)
        elif n not in N: print('no', q, n, '; there is:', [k for k in r['rects'] if '-' not in k])
    im = im.resize((W, H)); ImageDraw.Draw(im).text((6, 4), q, fill=(255, 0, 0)); out.paste(im, ((i % c) * W, (i // c) * H))
out.save(f'{R}/work/look.jpg', quality=90); print(len(S), 'on work/look.jpg:', ' '.join(S))
