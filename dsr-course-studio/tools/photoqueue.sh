#!/bin/bash
# photoqueue.sh <worker 1|2>: photographs the lines "kit slug shot" of work/photo.txt, one after the other; two workers share the same list.
# Lines can be added at any time (before the two END lines, which stop the workers). Taken: work/photo.taken, finished: work/photo.done.
ROOT=$(cd "$(dirname "$0")/.." && pwd); cd "$ROOT"; W=$1; touch work/photo.taken
while true; do
  L=$( ( flock 9; n=$(wc -l < work/photo.taken); l=$(sed -n "$((n+1))p" work/photo.txt); [ -n "$l" ] && echo "$l" >> work/photo.taken; echo "$l" ) 9> work/photo.lock )
  [ "$L" = END ] && break; [ -z "$L" ] && { sleep 5; continue; }
  set -- $L; bash tools/lane.sh $1 $2 w$W $3 > /dev/null 2>&1; echo "$(date +%H:%M) $L" >> work/photo.done
done
