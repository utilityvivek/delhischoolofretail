#!/bin/bash
# renders the lessons named in work/q2.txt ("slug crf") one after the other; add a line at any time; "END" stops it
cd "$(dirname "$0")/.."; n=1
while pgrep -f "work/queue.sh" > /dev/null; do sleep 5; done
while true; do read -r l c <<< "$(sed -n ${n}p work/q2.txt)"; if [ -z "$l" ]; then sleep 8; continue; fi; [ "$l" = END ] && break
 CRF=${c:-18} bash tools/render.sh $l > work/r-$l.log 2>&1; echo "$(date -u +%H:%M) $l exit $? $(grep -c STOP work/r-$l.log) stops" >> work/q2.done; n=$((n+1)); done
