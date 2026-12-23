#!/usr/bin/env python3
"""facecheck.py <slug> <shot>:<who>:<mood> ...   Puts a photographed person together as the video does (background, body, head, eyes, mouth)
and shows it above a large view of the neck and chest. Use it for every face taken over with reuse.sh: an older face can carry an older mistake.
Writes work/faces.jpg."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw
R = Path(__file__).resolve().parent.parent; S = R / 'videos/shots' / sys.argv[1]; W, H = 1920, 1080; Q = sys.argv[2:]
out = Image.new('RGB', (640 * len(Q), 720), '#111'); pen = ImageDraw.Draw(out)
for i, q in enumerate(Q):
    n, who, mood = q.split(':'); d = S / n; rects = json.loads((d / 'shot.json').read_text())['rects']; pic = Image.open(d / 'bg.webp').convert('RGBA').resize((W, H))
    for part in (f'{who}-body', f'{who}-head', f'{who}-{mood}-e0', f'{who}-{mood}-m0'):
        f = d / f'{part}.webp'
        if not f.exists(): print('MISSING', n, part); continue
        x0, y0, x1, y1 = [round(v * W) for v in rects[part]]; pic.alpha_composite(Image.open(f).convert('RGBA').resize((x1 - x0, y1 - y0)), (x0, y0))   # rects count in picture widths, also downwards
    pic = pic.convert('RGB'); b = [round(v * W) for v in rects[f'{who}-body']]; cx, top = (b[0] + b[2]) // 2, b[1]
    out.paste(pic.resize((640, 360)), (640 * i, 0)); y = min(max(0, top - 120), H - 405); x = min(max(0, cx - 360), W - 720); out.paste(pic.crop((x, y, x + 720, y + 405)).resize((640, 360)), (640 * i, 360)); pen.text((640 * i + 8, 8), q, fill='white')
out.save(R / 'work/faces.jpg', quality=90); print(len(Q), 'faces on work/faces.jpg')
