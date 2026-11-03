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

def best_spans(s0, end, phrases, inner):
    """Map each phrase boundary to one of the pauses inside the line (or to none), picking the
    mapping whose phrase lengths best match each phrase's share of the characters and that uses
    the longer pauses; boundaries with no pause are split by character share."""
    k = len(phrases) - 1
    lens = [max(1, len(p)) for p in phrases]
    best = None
    def spans_for(assign):
        pts = [(s0, s0)] + [None if a is None else inner[a] for a in assign] + [(end, end)]
        out = [None] * len(phrases)
        i = 0
        while i < len(phrases):
            j = i + 1
            while pts[j] is None: j += 1
            seg0, seg1 = pts[i][1], pts[j][0]
            tot = sum(lens[i:j]); t = seg0
            for q in range(i, j):
                dt = (seg1 - seg0) * lens[q] / tot; out[q] = (t, t + dt); t += dt
            i = j
        return out
    def rec(pos, last, assign):
        nonlocal best
        if pos == k:
            sp = spans_for(assign)
            if any(b - a <= 0.05 for a, b in sp): return
            used = sum(inner[a][1] - inner[a][0] for a in assign if a is not None)
            speech = (end - s0) - used
            exp = [speech * n / sum(lens) for n in lens]
            score = sum((b - a - e) ** 2 for (a, b), e in zip(sp, exp)) - 1.0 * used + sum((0.5 if phrases[i].rstrip()[-1:] in '।:?' else 0.15) for i, x in enumerate(assign) if x is None)
            if best is None or score < best[0]: best = (score, sp)
            return
        rec(pos + 1, last, assign + [None])
        for a in range(last + 1, len(inner)): rec(pos + 1, a, assign + [a])
    rec(0, -1, [])
    return best[1] if best else spans_for([None] * k)

words = []
for ln in l['lines']:
    s0, s1 = ln['start'], ln['end']
    # speech really ends where the trailing silence starts
    tail = [a for a, b in sil if s0 < a < s1 + 0.6 and b >= s1 - 0.05]
    end = min(tail) if tail else s1
    phrases = [p.strip() for p in re.split(r'(?<=[,।:;?])\s+', ln['say']) if p.strip()]
    inner = [(a, b) for a, b in sil if a > s0 + 0.15 and b < end - 0.1]
    spans = best_spans(s0, end, phrases, inner)
    for p, (a, b) in zip(phrases, spans):
        toks = p.split()
        tot = sum(len(t) for t in toks); t = a
        for tok in toks:
            dt = (b - a) * len(tok) / tot
            words.append({'text': tok, 'type': 'word', 'start': round(t, 3), 'end': round(t + dt * 0.92, 3)})
            t += dt
json.dump({'words': words, 'note': 'estimated from pauses, not forced alignment'}, open(outp, 'w'), ensure_ascii=False)
print(len(words), 'words estimated')
