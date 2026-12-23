#!/bin/bash
# strips.sh <slug> <line+seconds...>: five frames from each moment of the finished video: work/strips.jpg
ROOT=$(cd "$(dirname "$0")/.." && pwd); cd "$ROOT"; L=$1; shift; V=videos/out/$L-landscape.mp4; rm -f work/st_*.png; i=0
for q in "$@"; do t=$(python3 -c "
import json; L={l['id']:l for l in json.load(open('videos/public/lessons/$L/lesson.json'))['lines']}; a,b='$q'.split('+',1); print(round(L[a]['start']+float(b)+2.5,2))"); ffmpeg -v error -y -ss $t -t 2.4 -i $V -vf "fps=2.1,scale=440:-1,tile=5x1" -frames:v 1 work/st_$(printf %02d $i).png & i=$((i+1)); done; wait
ffmpeg -v error -y $(for f in work/st_*.png; do echo -n "-i $f "; done) -filter_complex vstack=$i work/strips.jpg; echo "look at work/strips.jpg"
