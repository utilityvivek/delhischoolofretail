#!/bin/bash
# soften.sh <slug> <shot> <hand...>: a moving hand that throws a shadow gets a soft edge. Once per shot, after the full render.
ROOT=$(cd "$(dirname "$0")/.." && pwd); D="$ROOT/videos/shots/$1/$2"; [ -f "$D/soft" ] && { echo "already soft"; exit; }; shift 2; "$ROOT/.venv/bin/python" "$ROOT/videos/scripts/three-d/kit/softshadow.py" "$D" "$@" && touch "$D/soft"
