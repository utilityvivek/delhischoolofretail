#!/usr/bin/env python3
"""One photographed picture put together as the video does it, in full size: python3 tools/compose.py <slug> <shot> <out.png> [state ...] [who:mood ...] [crop=x0,y0,x1,y1]"""
import json, sys
from pathlib import Path
from PIL import Image
D = Path(__file__).resolve().parent.parent / 'videos/shots' / sys.argv[1] / sys.argv[2]; r = json.loads((D / 'shot.json').read_text()); A = sys.argv[4:]; M = dict(a.split(':') for a in A if ':' in a and '=' not in a); S = [a for a in A if ':' not in a and '=' not in a]; C = next((a[5:] for a in A if a.startswith('crop=')), None); im = Image.open(D / 'bg.webp').convert('RGB').resize((1920, 1080))
def put(n):
    if n not in r['rects'] or not (D / f'{n}.webp').exists(): return
    q = [round(v * 1920) for v in r['rects'][n]]; a = Image.open(D / f'{n}.webp').convert('RGBA').resize((q[2] - q[0], q[3] - q[1])); im.paste(a, (q[0], q[1]), a)
for p, v in r.get('people', {}).items(): m = M.get(p, v['moods'][0]); [put(x) for x in (f'{p}-body', f'{p}-head', f'{p}-{m}-e0', f'{p}-{m}-m0')]
[put(s) for s in S]
if C: b = [int(v) for v in C.split(',')]; im = im.crop(b); k = 960 / im.size[0]; im = im.resize((960, round(im.size[1] * k)))
im.save(sys.argv[3])
