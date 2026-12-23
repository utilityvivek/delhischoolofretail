#!/bin/bash
# moments.sh <slug> <line+seconds...>: stills at exact moments, before the render, e.g. moments.sh my-lesson b2+0.4 b2+0.8: work/moments.jpg. Use it for every moving hand.
ROOT=$(cd "$(dirname "$0")/.." && pwd); cd "$ROOT"; L=$1; shift; bash tools/gather.sh $L >/dev/null; rm -f work/mo[0-9]*.png
T=$(python3 -c "
import json,sys; L={l['id']:l for l in json.load(open('videos/public/lessons/$L/lesson.json'))['lines']}
print(' '.join(str(round(L[q.split('+',1)[0]]['start']+float(q.split('+',1)[1]),2)) for q in '$*'.split()))"); [ -z "$T" ] && { echo "STOP: a line id is wrong"; exit 1; }; node tools/player.mjs stills $L .33 work/mo $T 2>&1 | tail -1 && python3 tools/sheet.py work/moments.jpg 4 'work/mo[0-9]*.png'
