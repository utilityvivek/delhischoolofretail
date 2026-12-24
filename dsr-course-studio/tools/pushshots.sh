#!/bin/bash
# pushshots.sh <own branch>: for a picture helper. Commits and pushes every finished set of work/photo.done, one by one, to the helper's own branch, and stops when every line of work/photo.txt is finished.
# The ending of the commit message (the helper's own attribution lines) stands in work/commit-ending.txt.
ROOT=$(cd "$(dirname "$0")/.." && pwd); cd "$ROOT"; B=$1; touch work/photo.pushed work/photo.done work/commit-ending.txt
case "$B" in ""|main|claude/zealous-tesla-nktr1g|claude/stoic-planck-1pxzpb) echo "not to this branch: '$B'"; exit 1;; esac
while true; do
  N=$(grep -c -v -E '^(END)?$' work/photo.txt 2>/dev/null); N=${N:-999}
  cp work/photo.done work/photo.seen
  while read -r t kit slug shot; do
    grep -qx "$slug/$shot" work/photo.pushed && continue
    D=videos/shots/$slug/$shot; echo "$slug/$shot" >> work/photo.pushed
    [ -f "$D/done" ] || { echo "FAILED $slug/$shot"; continue; }
    git add -f "$D" && git commit -q -m "Pictures: $slug/$shot" -m "$(cat work/commit-ending.txt)" -- "$D"
    for i in 1 2 3 4; do git push -q origin "HEAD:$B" && { echo "pushed $slug/$shot"; break; }; sleep $((i * 5)); done
  done < work/photo.seen
  [ "$(wc -l < work/photo.pushed)" -ge "$N" ] && break; sleep 10
done; echo "ALL PUSHED"
