#!/bin/bash
# early.sh <slug> [line+seconds... | E:line+seconds...]   Looks at the edit while some sets are still being photographed: a set that is not here yet shows an empty wall.
# Without moments: one still from every shot (work/early-a.jpg, work/early-b.jpg). With moments (E: = counted from the end of the line): work/early.jpg. The real check stays stills.sh and moments.sh.
ROOT=$(cd "$(dirname "$0")/.." && pwd); cd "$ROOT"; L=$1; shift; bash tools/gather.sh $L 2>&1 | tail -1 | cut -c1-300; T=$(python3 - $L "$@" <<'P'
import json, os, shutil, sys
slug, Q = sys.argv[1], sys.argv[2:]; P = f'work/pub/lessons/{slug}'; N = P + '-early'; D = f'videos/shots/{slug}/'; os.makedirs(N, exist_ok=True)
J = json.load(open(P + '/lesson.json')); S = J['scenes'][0]['shots']; here = [s['shot'] for s in S if os.path.exists(D + s['shot'] + '/shot.json')]; t = {l['id']: l for l in J['lines']}
for s in S:
    if s['shot'] not in here: s['shot'] = here[0]; s['items'] = []
json.dump(J, open(N + '/lesson.json', 'w'), ensure_ascii=False)
for f in os.listdir(P):
    if f.endswith('.mp3') or (f.endswith('.json') and f != 'lesson.json'): shutil.copy(P + '/' + f, N + '/' + f)
if not os.path.islink(N + '/3d'): os.symlink(os.path.abspath(D), N + '/3d')
if not Q: a = [max(0, t[s['at']]['start'] + s.get('delay', 0)) for s in S] + [J['lines'][-1]['end'] + J.get('tail', 2.4)]; a[0] = 0; print(' '.join(f'{x + (y - x) * .7:.2f}' for x, y in zip(a, a[1:])))
else:
    o = []
    for q in Q: e = q.startswith('E:'); q = q[2:] if e else q; i = min(k for k in (q.find('+'), q.find('-')) if k > 0); o.append(str(round(t[q[:i]]['end' if e else 'start'] + float(q[i:]), 2)))
    print(' '.join(o))
P
); rm -f work/ea[0-9]*.png work/eb[0-9]*.png
if [ $# -gt 0 ]; then node tools/player.mjs stills $L-early .33 work/ea $T > work/early.log 2>&1; python3 tools/sheet.py work/early.jpg 4 'work/ea[0-9]*.png'; else
N=$(echo $T | wc -w); H=$(((N+1)/2)); node tools/player.mjs stills $L-early .25 work/ea $(echo $T | cut -d' ' -f1-$H) > work/early.log 2>&1 & node tools/player.mjs stills $L-early .25 work/eb $(echo $T | cut -d' ' -f$((H+1))-$N) >> work/early2.log 2>&1 & wait
python3 tools/sheet.py work/early-a.jpg 5 'work/ea[0-9]*.png'; python3 tools/sheet.py work/early-b.jpg 5 'work/eb[0-9]*.png'; fi
