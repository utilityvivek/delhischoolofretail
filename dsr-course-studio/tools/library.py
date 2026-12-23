#!/usr/bin/env python3
"""library.py: writes docs/8-SHOT-LIBRARY.md (every finished shot, its people, moods and parts, with pictures) and docs/SOUND-LIBRARY.md"""
import json, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parent.parent; S = R / 'videos/shots'; out = R / 'docs/shots'; out.mkdir(exist_ok=True); W, H = 384, 216
F = ImageFont.truetype(str(R / 'videos/public/fonts/BricolageGrotesque.ttf'), 20)
md = ['# Shots ready to use again', '', 'Use one with `bash tools/reuse.sh <your slug> <slug>/<shot>`. **People** can speak when marked "speaks"; moods are switched in the edit. **States** are changes of the set, **things** are hands and objects that move.', 'Written by `python3 tools/library.py`: run it again after every lesson.', '']
for d in sorted(p for p in S.iterdir() if p.is_dir() and p.name != 'draft'):
    T = []; rows = []
    for q in sorted(d.iterdir()):
        if not (q / 'shot.json').exists() or not (q / 'bg.webp').exists(): continue
        j = json.loads((q / 'shot.json').read_text()); im = Image.open(q / 'bg.webp').convert('RGBA').resize((1920, 1080))
        def put(n):
            f, r = q / f'{n}.webp', j['rects'].get(n)
            if f.exists() and r: x = Image.open(f).convert('RGBA').resize((max(1, round((r[2] - r[0]) * 1920)), max(1, round((r[3] - r[1]) * 1920)))); im.alpha_composite(x, (round(r[0] * 1920), round(r[1] * 1920)))
        seqs = j.get('seqs', {}); names = {f.stem for f in q.glob('*.webp')}
        for w, p in j['people'].items(): [put(f'{w}-{x}') for x in ('body', 'head')]
        ppl = set(j['people']); rest = sorted(n for n in names if n != 'bg' and not any(n.startswith(w + '-') for w in ppl) and not re.fullmatch('|'.join(re.escape(s) + r'\d\d' for s in seqs) or '$^', n))
        things = [n for n in rest if n in j['rects'] and Image.open(q / f'{n}.webp').mode == 'RGBA']; [put(n) for n in things if '-' not in n][:1] if things and not ppl else None
        T.append((q.name, im.convert('RGB').resize((W, H))))
        who = '; '.join(f"**{w}** ({'speaks, ' if p.get('talks') else ''}{', '.join(p['moods'])})" for w, p in j['people'].items()); states = [n for n in rest if n not in things]
        rows.append(f"| `{q.name}` | {who or '-'} | {', '.join(states) or '-'} | {', '.join(things) or '-'} | {', '.join(f'{k} ({v})' for k, v in seqs.items()) or '-'} |")
    if not T: continue
    c = 5; sh = Image.new('RGB', (c * W, ((len(T) - 1) // c + 1) * (H + 28)), '#17191E'); D = ImageDraw.Draw(sh)
    for i, (n, t) in enumerate(T): x, y = i % c * W, i // c * (H + 28); sh.paste(t, (x, y + 28)); D.text((x + 8, y + 1), n, font=F, fill='#B9EA2B')
    sh.save(out / f'{d.name}.jpg', quality=80); md += [f'## {d.name}', '', f'![{d.name}](shots/{d.name}.jpg)', '', '| Shot | People | States | Things | Movements |', '|---|---|---|---|---|', *rows, '']; print(d.name, len(T))
(R / 'docs/8-SHOT-LIBRARY.md').write_text('\n'.join(md))
md = ['# Music and effects we own', '', 'In a score: `Mix(slug, tail, shared=("lesson", ...))`, then `tune("name", ...)` and `hit("name", ...)`. Written by `tools/library.py`.', '']
for f in sorted((R / 'videos/public/lessons').glob('*/order.json')):
    o = json.loads(f.read_text()); md += [f'## {f.parent.name}', ''] + [f'- music **{k}** ({v.get("seconds", "?")} s): {v["text"]}' for k, v in o.get('music', {}).items() if (f.parent / f'music/{k}.mp3').exists()] + [f'- effect **{k}**: {v["text"]}' for k, v in o.get('sfx', {}).items() if (f.parent / f'sfx/{k}.mp3').exists()] + ['']
for d in sorted((R / 'videos/public/lessons').iterdir()):
    if not (d / 'order.json').exists(): md += [f'## {d.name}', '', '- music: ' + ', '.join(sorted(p.stem for p in d.glob('music/*.mp3'))), '- effects: ' + ', '.join(sorted(p.stem for p in d.glob('sfx/*.mp3'))), '']
(R / 'docs/SOUND-LIBRARY.md').write_text('\n'.join(md)); print('done')
