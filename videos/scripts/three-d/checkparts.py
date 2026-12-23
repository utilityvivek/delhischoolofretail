#!/usr/bin/env python3
"""checkparts.py <lesson.json> <folder with the shots>: does every picture the edit asks for exist? Run it before a render."""
import json, sys
from pathlib import Path
J = json.load(open(sys.argv[1])); D = Path(sys.argv[2]); bad = set(); note = set(); n = 0
for sc in J['scenes']:
    for s in sc.get('shots', []):
        d = D / s['shot']
        if not (d / 'shot.json').exists(): bad.add(f"{s['shot']}: no such shot"); continue
        info = json.load(open(d / 'shot.json')); want = ['bg']
        for it in s.get('items', []):
            k, m = it['k'], it.get('n')
            if k == 'state': want.append(m)
            if k == 'paper':
                want.append(m)
                if it.get('pt', 'sheet') not in info.get('pts', {}): bad.add(f"{s['shot']}: no sheet for {m}")
            if k == 'thing': want += [f"{m}-{q['n']}" if q['n'] else m for q in it.get('states', [])] or [m]
            if k == 'num' and it['pt'] not in info.get('pts', {}): bad.add(f"{s['shot']}: no point {it['pt']}")
            if k == 'seq': want += [f'{m}{i:02d}' for i in range(info.get('seqs', {}).get(m, -1) + 1)] or [f'{m}00']
            if k == 'who':
                p = info['people'].get(m)
                if not p: bad.add(f"{s['shot']}: no person {m}"); continue
                want += [f'{m}-body', f'{m}-head']; [want.extend([f'{m}-{q["m"]}-m0', f'{m}-{q["m"]}-e0', f'{m}-{q["m"]}-e2']) for q in it.get('moods', [])]
                want += [f"{m}-{q['n']}01" for q in it.get('seqs', [])]
        w = [i['n'] for i in s.get('items', []) if i['k'] == 'who' and i['n'] in info['people']]; o = [q for q in info['people'] if q in w]
        if w != o: note.add(f"{s['shot']}: people are drawn as {w}; from back to front they stand {o}")
        n += len(want); [bad.add(f"{s['shot']}/{w}") for w in want if not (d / f'{w}.webp').exists()]
print(f'{n} pictures asked for;', 'MISSING: ' + ', '.join(sorted(bad)) if bad else 'all there'); [print('NOTE', q) for q in sorted(note)]; sys.exit(bool(bad))
