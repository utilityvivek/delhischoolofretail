#!/bin/bash
# draftst.sh <kit file> <shot[:state]...>: quick pictures like draft.sh, each in one of its states: draftst.sh fas2 k3:c tape:hip snp
ROOT=$(cd "$(dirname "$0")/.." && pwd); K="$ROOT/videos/scripts/three-d/kit"; F=$1; shift; export SHOTS="$ROOT/videos/shots"; mkdir -p "$ROOT/work"
printf '%s\n' "$@" | xargs -P 4 -I{} sh -c "a='{}'; n=\${a%%:*}; case \"\$a\" in *:*) export ST=\${a#*:};; esac; timeout 100 '$ROOT/.venv/bin/python' '$K/$F.py' draft 1 \$n 2>&1 | grep -E 'Error|line [0-9]+, in' | grep -v CUEW | sed \"s/^/\$a: /\""
python3 "$ROOT/tools/sheet.py" "$ROOT/work/draft.jpg" 3 "$SHOTS/draft" $(echo "$@" | tr ':' '-'); echo "look at work/draft.jpg"
