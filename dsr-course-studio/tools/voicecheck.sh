#!/bin/bash
# voicecheck.sh <slug> <music...>: lays out the voices, hears them back as text, and shows the loudness of each piece of music in 3 s steps (a piece can start with silence)
ROOT=$(cd "$(dirname "$0")/.." && pwd); cd "$ROOT/videos"; L=$1; shift; python3 scripts/dialogue.py $L 2>&1 | tail -1
(timeout 100 bash ../tools/stt.sh public/lessons/$L/voiceover.mp3 > ../work/vc_$L.txt) & for n in "$@"; do python3 -c "
import subprocess,numpy as np
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','public/lessons/$L/music/$n.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); k=48000
print('$n',round(len(x)/16000,1),[round(20*np.log10(np.sqrt((x[i:i+k]**2).mean())+1e-9)) for i in range(0,len(x)-k+1,k)])"; done; wait; cat ../work/vc_$L.txt
python3 -c "
import json; J=json.load(open('public/lessons/$L/lesson.json')); print(' | '.join(f\"{l['id']} {l['start']:.1f} {l['end']-l['start']:.1f}\" for l in J['lines']))"
