#!/bin/bash
# gather.sh <slug>: puts the lesson and its shots where the player reads them, and checks that no picture is missing
ROOT=$(cd "$(dirname "$0")/.." && pwd); L=$1; P="$ROOT/work/pub"; mkdir -p "$P/lessons/$L"; ln -sfn "$ROOT/videos/public/brand" "$P/brand"; ln -sfn "$ROOT/videos/public/fonts" "$P/fonts"
cp "$ROOT/videos/public/lessons/$L"/*.json "$P/lessons/$L/"; cp "$ROOT/videos/public/lessons/$L"/*.mp3 "$P/lessons/$L/" 2>/dev/null; ln -sfn "$ROOT/videos/shots/$L" "$P/lessons/$L/3d"
python3 "$ROOT/videos/scripts/three-d/checkparts.py" "$P/lessons/$L/lesson.json" "$ROOT/videos/shots/$L" && python3 "$ROOT/tools/lips.py" "$P/lessons/$L/lesson.json" "$ROOT/videos/shots/$L" && "$ROOT/.venv/bin/python" "$ROOT/tools/holes.py" $L mend; R=$?
python3 "$ROOT/tools/cuecheck.py" "$L" | grep STOP   # a picture that listens to the wrong "two" (said twice in a line) comes too early
exit $R
