#!/bin/bash
# resound.sh <slug>: puts a new mix under the picture that is already rendered (one minute instead of a render), then measures the loudness and the lips again.
# First run the lesson's score. Only for changes in the sound: a changed picture or voice needs tools/render.sh.
ROOT=$(cd "$(dirname "$0")/.." && pwd); L=$1; cd "$ROOT/videos"; D=public/lessons/$L; O=out/$L-landscape.mp4; [ -f out/$L-picture.mp4 ] || { echo "no finished picture for $L"; exit 1; }
F=$(sed -n 's/.*-filter_complex "\(.*\)" -map 0:v.*/\1/p' "$ROOT/tools/render.sh" | head -1)   # the same joining of voice and mix as in render.sh
ffmpeg -v error -y -i out/$L-picture.mp4 -i $D/voiceover.mp3 -i $D/mix.mp3 -filter_complex "$F" -map 0:v -map "[a]" -shortest -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart $O || exit 1
ls -l $O | awk '{printf "%.1f MB\n", $5 / 1e6}'
(ffmpeg -hide_banner -nostats -i $O -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):" | tr '\n' ' '; echo "wanted: about -16 LUFS, peak under -2") & (python3 "$ROOT/tools/lips.py" $D/lesson.json "$ROOT/videos/shots/$L" $O | tail -1 || echo "STOP: lips do not move") & wait
