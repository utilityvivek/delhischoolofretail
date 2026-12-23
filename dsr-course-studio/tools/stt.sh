#!/bin/bash
# stt.sh <audio or video>: what a listener hears, as text (ElevenLabs; the key is added by the network, never written here)
f=$(mktemp --suffix=.mp3); ffmpeg -v error -y -i "$1" -vn -ac 1 -ar 16000 -b:a 64k $f; curl -sS -m 100 https://api.elevenlabs.io/v1/speech-to-text -F "file=@$f;type=audio/mpeg" -F model_id=scribe_v2 -F language_code=hi | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('text') or str(d)[:400])"; rm -f $f
