# Estimated word timings for an owner-uploaded take (no forced alignment available):
# line windows from retime, phrase starts/ends from the silences inside each line,
# words spread across their phrase by character length. Writes a words.json that
# `npm run align` accepts, so lesson `w` cues resolve.
#   python3 scripts/estimate-words.py <slug> <out.json>   (run from videos/)
import json, re, subprocess, sys
slug, outp = sys.argv[1], sys.argv[2]
import os
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public', 'lessons', slug)
l = json.load(open(f'{d}/lesson.json'))
err = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{d}/voiceover.mp3', '-af', 'silencedetect=noise=-35dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True).stderr
sil = list(zip([float(x) for x in re.findall(r'silence_start: ([\d.]+)', err)], [float(x) for x in re.findall(r'silence_end: ([\d.]+)', err)]))
words = []
for ln in l['lines']:
    s0, s1 = ln['start'], ln['end']
    # speech really ends where the trailing silence starts
    tail = [a for a, b in sil if s0 < a < s1 + 0.6 and b >= s1 - 0.05]
    end = min(tail) if tail else s1
    phrases = [p.strip() for p in re.split(r'(?<=[,।:;?])\s+', ln['say']) if p.strip()]
    inner = [(a, b) for a, b in sil if a > s0 + 0.15 and b < end - 0.1]
    if len(inner) > len(phrases) - 1:
        inner = sorted(sorted(inner, key=lambda x: x[1] - x[0])[-(len(phrases) - 1):]) if len(phrases) > 1 else []
    if len(inner) == len(phrases) - 1:
        spans = [(s0 if i == 0 else inner[i - 1][1], inner[i][0] if i < len(inner) else end) for i in range(len(phrases))]
    else:  # not enough pauses: split the line by character share
        tot = sum(len(p) for p in phrases); t = s0; spans = []
        for p in phrases:
            dt = (end - s0) * len(p) / tot; spans.append((t, t + dt)); t += dt
    for p, (a, b) in zip(phrases, spans):
        toks = p.split()
        tot = sum(len(t) for t in toks); t = a
        for tok in toks:
            dt = (b - a) * len(tok) / tot
            words.append({'text': tok, 'type': 'word', 'start': round(t, 3), 'end': round(t + dt * 0.92, 3)})
            t += dt
json.dump({'words': words, 'note': 'estimated from pauses, not forced alignment'}, open(outp, 'w'), ensure_ascii=False)
print(len(words), 'words estimated')
