#!/usr/bin/env python3
"""cuecheck.py <slug> ...: a picture that waits for a word listens to the FIRST time the word is said. When the word comes twice in a line ("Rule two ... one, two, three") it can appear far too early.
STOP = the word was taken outside its shot although the same word is also said inside it (give the cue n=2). 'look' = the word comes more than once inside the shot: is it the right one?"""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent / 'videos/public/lessons'; strip = lambda s: re.sub(r"[।,:;?'‘’\"“”.!]", '', s); bad = 0
for slug in sys.argv[1:]:
    L = json.load(open(R / slug / 'lesson.json')); D = json.load(open(R / slug / 'dialogue.json')); txt = {l.get('id'): re.sub(r'\[[^\]]*\]', ' ', l.get('say') or l.get('text') or '').split() for l in D['lines']}; start = {l['id']: l['start'] for l in L['lines']}; end = L['lines'][-1]['end'] + L.get('tail', 2.4)
    W = {l['id']: [(w, m[0]) for w, m in zip(txt.get(l['id'], []), l.get('marks', []))] for l in L['lines']}
    for l in L['lines']:
        if len(txt.get(l['id'], [])) != len(l.get('marks', [])): print('unsure', slug, l['id'], len(txt.get(l['id'], [])), 'words,', len(l.get('marks', [])), 'marks')
    for sc in L['scenes']:
        S = sc.get('shots') or []; T = [start[s['at']] + s.get('delay', 0) for s in S] + [end]; T[0] = 0
        for i, s in enumerate(S):
            def walk(o, name, frm):
                global bad
                if isinstance(o, list): [walk(v, name, frm) for v in o]; return
                if not isinstance(o, dict): return
                name = o.get('n') if isinstance(o.get('n'), str) else o.get('m') or name; at = o.get('at', frm)
                if isinstance(o.get('w'), str) and o['w'] != '$end' and o is not s:
                    t = start[at] + o.get('delay', 0); H = [round(x + o.get('pad', 0), 2) for w, x in W.get(at, []) if strip(w).startswith(strip(o['w']))]; a, b = T[i] - .06, T[i + 1]
                    if len(H) > 1:
                        inside = [h for h in H if a <= h < b]; out = not a <= t < b; which = f"{slug} {s['shot']}/{name}: '{o['w']}' in {at} at {t:.2f}, said at {H}, shot {T[i]:.2f} to {b:.2f}"
                        if out and inside: print('STOP', which); bad += 1
                        elif len(inside) > 1: print('look', which)
                for v in o.values(): walk(v, name, at)
            walk(s, s['shot'], s['at'])
print(f'{len(sys.argv) - 1} lessons, {bad} words taken at the wrong place'); sys.exit(1 if bad else 0)
