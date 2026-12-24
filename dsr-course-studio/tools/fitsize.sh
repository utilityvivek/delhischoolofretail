#!/bin/bash
# fitsize.sh <slug> [MB, default 42]: brings a finished film that is too big (over 45 MB) to the wanted size without rendering it again (2 minutes instead of 8). The sound is copied untouched.
# It prints how close the new picture is to the first one: SSIM 0.990 and more cannot be seen.
ROOT=$(cd "$(dirname "$0")/.." && pwd); cd "$ROOT/videos/out" || exit 1; L=$1; MB=${2:-42}; I=$L-landscape.mp4; T="$ROOT/work/fit_$L"; mkdir -p "$T"
[ -f "$T/first.mp4" ] || cp "$I" "$T/first.mp4"; S="$T/first.mp4"; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$S"); A=$(ffprobe -v error -select_streams a -show_entries stream=bit_rate -of csv=p=0 "$S")
B=$(python3 -c "print(int(($MB*1e6*8/$D-$A)*.992))"); X="-c:v libx264 -preset medium -profile:v high -pix_fmt yuv420p -b:v $B -passlogfile $T/p"
ffmpeg -v error -y -i "$S" -an $X -pass 1 -f null - && ffmpeg -v error -y -i "$S" -map 0:v -map 0:a $X -pass 2 -c:a copy -movflags +faststart "$T/new.mp4" || exit 1
Q=$(ffmpeg -hide_banner -nostats -i "$T/new.mp4" -i "$S" -filter_complex "[0:v]scale=960:-1[a];[1:v]scale=960:-1[b];[a][b]ssim" -an -f null - 2>&1 | grep -o "All:[0-9.]*"); N=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 "$T/new.mp4"); O=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 "$S")
echo "SSIM $Q, frames $N of $O, $(stat -c %s "$S") -> $(stat -c %s "$T/new.mp4") bytes"; [ "$N" = "$O" ] && mv "$T/new.mp4" "$I" && rm -f "$T"/p*
