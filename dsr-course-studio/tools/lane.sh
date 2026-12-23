#!/bin/bash
# lane.sh <kit file> <slug> <lane name> <shot...>: full quality, one after another; finished shots are skipped. Run two lanes at once, in the background.
ROOT=$(cd "$(dirname "$0")/.." && pwd); K="$ROOT/videos/scripts/three-d/kit"; F=$1; D="$ROOT/videos/shots/$2"; LOG="$ROOT/work/$2-$3.log"; shift 3; export SHOTS="$ROOT/videos/shots"; mkdir -p "$ROOT/work"
for s in "$@"; do [ -f "$D/$s/done" ] && continue; "$ROOT/.venv/bin/python" "$K/$F.py" full 2 "$s" 2>&1 | grep -E --line-buffered "DONE|SHOT|Error|Traceback|line [0-9]+, in" | grep --line-buffered -v CUEW >> "$LOG"; grep -q "^SHOT $s " "$LOG" && touch "$D/$s/done"; done; echo LANE-END >> "$LOG"; tail -n 3 "$LOG"
