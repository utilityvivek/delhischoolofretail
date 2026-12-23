#!/usr/bin/env python3
"""lips.py <lesson.json> <folder with the shots> [finished video]: do the lips move whenever somebody speaks?
Without a video it checks the plan (gather.sh, stills.sh and render.sh run it and stop on a fault). With a video it measures the mouths in the finished picture.
A line whose speaker is meant to be unseen needs off=True in the lesson script."""
import json, subprocess, sys
from pathlib import Path
J = json.load(open(sys.argv[1])); D = Path(sys.argv[2]); VIDEO = sys.argv[3] if len(sys.argv) > 3 else None; ALIAS = json.load(open(Path(__file__).parent / 'voice-of.json'))
off = {l['id'] for l in json.load(open(D.parent.parent / 'public/lessons' / D.name / 'dialogue.json'))['lines'] if l.get('off') or l.get('radio')}; L = {l['id']: l for l in J['lines']}
def sec(c): # the time of a cue, as in the player
    l = L[c['at']]; return l['start'] + c.get('delay', 0)
bad, seen = [], []
for sc in J['scenes']:
    S = sc.get('shots', []); T = [max(0, sec(s)) for s in S]; T[:1] = [0]; T.append(J['lines'][-1]['end'] + 2.4)
    for l in J['lines']:
        w = l['who']
        if w in ('narrator', 'soundbox') or l['id'] in off or not S: continue
        ok = 0
        for s, a, b in zip(S, T, T[1:]):
            x, y = max(a, l['start']), min(b, l['end'])
            if y - x < .10: continue
            info = json.load(open(D / s['shot'] / 'shot.json'))
            for it in s.get('items', []):
                n = it.get('n')
                if it['k'] != 'who' or w not in (it.get('as'), n, ALIAS.get(n)): continue
                if it.get('as', n) != w: bad.append(f"{l['id']} ({w}) in shot {s['shot']}: picture '{n}' does not listen to this voice")
                elif not info['people'][n]['talks']: bad.append(f"{l['id']} ({w}) in shot {s['shot']}: photographed without a speaking mouth") if y - x > .35 else None
                else: ok += y - x; seen.append((l, s, info, n, a, b, x, y))
        if ok < min(.35, .4 * (l['end'] - l['start'])): bad.append(f"{l['id']} ({w}): nobody is seen speaking this line")
print(f'lips: {len({q[0]["id"] for q in seen})} spoken lines on camera;', 'FAULT: ' + '; '.join(dict.fromkeys(bad)) if bad else 'every speaker is connected to a moving mouth')
if VIDEO:
    import numpy as np; from concurrent.futures import ThreadPoolExecutor
    def measure(q): # how much the mouth changes from frame to frame, against the forehead of the same face
        l, s, info, n, a, b, x, y = q; k = min(1, max(0, ((x + y) / 2 - a) / (b - a))); k = 4 * k ** 3 if k < .5 else 1 - (-2 * k + 2) ** 3 / 2; z0, z1 = s.get('z', [1, 1.05]); z = z0 + (z1 - z0) * k; ox, oy = [float(v.strip('%')) / 100 for v in s.get('o', '50% 45%').split()]; r = info['rects'][f'{n}-m3e']; W, H = 1920, 1080
        px = lambda u: W * ox + (u * W - W * ox) * z; py = lambda u: H * oy + (u * W - H * oy) * z; x0, x1, y0, y1 = px(r[0]), px(r[2]), py(r[1]), py(r[3])
        if x0 < 0 or x1 > W or y0 < 0 or y1 > H or y - x < .7: return None
        w, h = int(x1 - x0) // 2 * 2, int(y1 - y0) // 2 * 2; raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{x + 2.6:.3f}', '-t', f'{y - x - .25:.3f}', '-i', VIDEO, '-vf', f'fps=15,crop={w}:{h}:{int(x0)}:{int(y0)},scale=48:32,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
        F = np.frombuffer(raw, np.uint8).reshape(-1, 32, 48).astype(float); return l['id'], l['who'], s['shot'], float(np.abs(np.diff(F, axis=0)).mean()) if len(F) > 2 else 0.
    with ThreadPoolExecutor(4) as ex: R = [r for r in ex.map(measure, seen) if r]
    best = {}; [best.__setitem__(r[0], max(best.get(r[0], (0,))[0:1] + (r[3],), key=float) and (max(best.get(r[0], (0,))[0], r[3]), r[1])) for r in R]
    still = [f'{k} ({v[1]})' for k, v in best.items() if v[0] < 2.0]; print('mouth movement per line in the finished video:', ', '.join(f'{k} {v[1]} {v[0]:.1f}' for k, v in best.items())); print('STILL MOUTHS: ' + ', '.join(still) if still else 'all measured mouths move'); bad += still
sys.exit(bool(bad))
