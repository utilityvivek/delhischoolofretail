#!/usr/bin/env python3
"""checkparts.py <lesson.json> <folder with the shots>: does every picture the edit asks for exist? Run it before a render."""
import json, sys
from pathlib import Path
J = json.load(open(sys.argv[1])); D = Path(sys.argv[2]); bad = set(); n = 0
for sc in J['scenes']:
    for s in sc.get('shots', []):
        d = D / s['shot']
        if not (d / 'shot.json').exists(): bad.add(f"{s['shot']}: no such shot"); continue
        info = json.load(open(d / 'shot.json')); want = ['bg']
        for it in s.get('items', []):
            k, m = it['k'], it.get('n')
            if k == 'state': want.append(m)
            if k == 'thing': want += [f"{m}-{q['n']}" if q['n'] else m for q in it.get('states', [])] or [m]
            if k == 'num' and it['pt'] not in info.get('pts', {}): bad.add(f"{s['shot']}: no point {it['pt']}")
            if k == 'seq': want += [f'{m}{i:02d}' for i in range(info.get('seqs', {}).get(m, -1) + 1)] or [f'{m}00']
            if k == 'who':
                p = info['people'].get(m)
                if not p: bad.add(f"{s['shot']}: no person {m}"); continue
                want += [f'{m}-body', f'{m}-head']; [want.extend([f'{m}-{q["m"]}-m0', f'{m}-{q["m"]}-e0', f'{m}-{q["m"]}-e2']) for q in it.get('moods', [])]
                want += [f"{m}-{q['n']}01" for q in it.get('seqs', [])]
        seen = {it.get('n') for it in s.get('items', []) if it['k'] == 'who'} | set(s.get('without', []))   # somebody who was photographed but is not in the edit: the picture shows an empty place
        for p in info.get('people', {}): p in seen or bad.add(f"{s['shot']} at {s['at']}: {p} is not in the edit (on purpose? then without=['{p}'])")
        n += len(want); [bad.add(f"{s['shot']}/{w}") for w in want if not (d / f'{w}.webp').exists()]
print(f'{n} pictures asked for;', 'MISSING: ' + ', '.join(sorted(bad)) if bad else 'all there'); sys.exit(bool(bad))
