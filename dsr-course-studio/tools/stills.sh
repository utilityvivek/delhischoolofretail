#!/bin/bash
# stills.sh <slug> [part of each shot, 0-1]: one still from every shot: work/stills-a.jpg and work/stills-b.jpg. Look at all of them before a render.
ROOT=$(cd "$(dirname "$0")/.." && pwd); cd "$ROOT"; L=$1; P=${2:-.7}; bash tools/gather.sh $L || exit 1; rm -f work/sa[0-9]*.png work/sb[0-9]*.png
T=$(python3 -c "
import json; J=json.load(open('videos/public/lessons/$L/lesson.json')); L={l['id']:l for l in J['lines']}; S=J['scenes'][0]['shots']
t=[max(0,L[s['at']]['start']+s.get('delay',0)) for s in S]+[J['lines'][-1]['end']+J.get('tail',2.4)]; t[0]=0
print(' '.join(f'{(a+(b-a)*$P):.2f}' for a,b in zip(t,t[1:])))"); N=$(echo $T | wc -w); H=$(((N+1)/2))
node tools/player.mjs stills $L .25 work/sa $(echo $T | cut -d' ' -f1-$H) & node tools/player.mjs stills $L .25 work/sb $(echo $T | cut -d' ' -f$((H+1))-$N) & wait
python3 tools/sheet.py work/stills-a.jpg 5 'work/sa*.png'; python3 tools/sheet.py work/stills-b.jpg 5 'work/sb*.png'
