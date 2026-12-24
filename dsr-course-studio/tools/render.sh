#!/bin/bash
# render.sh <slug>: checks the pictures, renders (about 7 minutes), joins voice and mix, checks the file and hears it back. Run it in the background. A file over 45 MB: CRF=18 bash tools/render.sh <slug>. While the photo lanes run: CONC=2.
ROOT=$(cd "$(dirname "$0")/.." && pwd); cd "$ROOT"; L=$1; bash tools/gather.sh $L || exit 1; node tools/player.mjs bundle $L "$ROOT/work/ob_$L" | tail -1; cd videos; mkdir -p out
npx remotion render "$ROOT/work/ob_$L" Landscape out/$L-picture.mp4 --props="{\"lesson\":\"$L\"}" --crf=${CRF:-17} --muted --concurrency=${CONC:-4} --log=error 2>&1 | tail -3
D=public/lessons/$L; O=out/$L-landscape.mp4; F="$ROOT/work/fin_$L"; rm -rf "$F" "$ROOT/work/fit_$L"; mkdir -p "$F"   # fit_: the first big version kept by fitsize.sh is old now
ffmpeg -v error -y -i out/$L-picture.mp4 -i $D/voiceover.mp3 -i $D/mix.mp3 -filter_complex "[1:a]aresample=48000,adelay=2500:all=1,aformat=channel_layouts=stereo[v];[2:a]aresample=48000[m];[v][m]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95,loudnorm=I=-16:TP=-3:LRA=11,aresample=48000,alimiter=limit=0.73:level=disabled,apad[a]" -map 0:v -map "[a]" -shortest -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration:format=size -of csv=p=0 $O
(ffmpeg -hide_banner -nostats -i $O -vf "scale=320:-1,blackdetect=d=0.1:pix_th=0.05,freezedetect=n=0.0001:d=1.5" -an -f null - 2>&1 | grep -iE "black_start|freeze_start|error" | cut -c1-120; echo "gap check done (the closing card is still for 2 s: that is right)") &
(ffmpeg -hide_banner -nostats -i $O -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"; echo "wanted: about -16 LUFS, peak under -2") & (python3 "$ROOT/tools/cuts.py" $L $O "$F" | cut -c1-60) & wait
python3 "$ROOT/tools/lips.py" $D/lesson.json "$ROOT/videos/shots/$L" $O || echo "STOP: DO NOT SEND THIS VIDEO, lips do not move"
bash "$ROOT/tools/stt.sh" $O | head -c 7000
