#!/bin/bash
# draft.sh <kit file, e.g. sup1> <shot...>: quick pictures (15 s each, four at a time) and one sheet of them: work/draft.jpg
ROOT=$(cd "$(dirname "$0")/.." && pwd); K="$ROOT/videos/scripts/three-d/kit"; F=$1; shift; export SHOTS="$ROOT/videos/shots"; mkdir -p "$ROOT/work"
printf '%s\n' "$@" | xargs -P 4 -I{} sh -c "timeout 100 '$ROOT/.venv/bin/python' '$K/$F.py' draft 1 {} 2>&1 | grep -E 'DRAFT|Error|line [0-9]+, in' | grep -v CUEW | sed 's/^/{}: /'"
python3 "$ROOT/tools/sheet.py" "$ROOT/work/draft.jpg" 3 "$SHOTS/draft" "$@"; echo "look at work/draft.jpg"
