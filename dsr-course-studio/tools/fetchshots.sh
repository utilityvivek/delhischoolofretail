#!/bin/bash
# fetchshots.sh <slug> "<shot shot ...>" <helper branch...>   Brings every finished set of the helpers here, each one once. Run it again until nothing is missing.
# It takes single sets, never the whole lesson folder: that would bring back an older version of a set that was corrected here.
ROOT=$(cd "$(dirname "$0")/.." && pwd); cd "$ROOT"; L=$1; W=$2; shift 2; D=videos/shots/$L; mkdir -p work/got
for b in "$@"; do git fetch -q origin "$b" 2>/dev/null || { echo "cannot fetch $b"; continue; }; H=$(git rev-parse FETCH_HEAD); P=$(git rev-parse --show-prefix)
for s in $W; do [ -f work/got/$L-$s ] && continue; git cat-file -e $H:$P$D/$s/shot.json 2>/dev/null && git checkout -q $H -- $D/$s && touch work/got/$L-$s $D/$s/done && echo "got $s ($(ls $D/$s | wc -l) files)"; done; done
M=""; for s in $W; do [ -f work/got/$L-$s ] || M="$M $s"; done; echo "missing:${M:- nothing}"; [ -z "$M" ]
