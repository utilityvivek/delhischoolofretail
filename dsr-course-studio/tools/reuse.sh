#!/bin/bash
# reuse.sh <slug> <old slug/shot...>: uses finished shots of earlier lessons (see docs/SHOT-LIBRARY.md), e.g. reuse.sh my-lesson cash-and-suspect-notes/harsolo
ROOT=$(cd "$(dirname "$0")/.." && pwd); S="$ROOT/videos/shots"; L=$1; shift; mkdir -p "$S/$L"; for q in "$@"; do n=${q##*/}; [ -f "$S/$q/shot.json" ] || { echo "MISSING $q"; continue; }; if [ -f "$S/$L/$n/shot.json" ]; then echo "$n: already there, not copied"; else mkdir -p "$S/$L/$n"; cp -r "$S/$q/." "$S/$L/$n/"; echo "$n"; fi; done   # a draft leaves an empty folder: that one is filled
