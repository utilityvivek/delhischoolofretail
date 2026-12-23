#!/bin/bash
# reuse.sh <slug> <old slug/shot...>: uses finished shots of earlier lessons (see docs/SHOT-LIBRARY.md), e.g. reuse.sh my-lesson cash-and-suspect-notes/harsolo
ROOT=$(cd "$(dirname "$0")/.." && pwd); S="$ROOT/videos/shots"; L=$1; shift; mkdir -p "$S/$L"; for q in "$@"; do n=${q##*/}; [ -d "$S/$L/$n" ] || cp -r "$S/$q" "$S/$L/$n"; echo "$n"; done
