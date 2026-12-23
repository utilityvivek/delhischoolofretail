#!/usr/bin/env python3
"""Builds a multi-voice lesson: cuts each speaker's take into lines, lays the conversation
out in time, and writes lesson.json with line times, per-word marks, mouth shapes and cues.

  python3 scripts/dialogue.py <slug>

Reads public/lessons/<slug>/dialogue.json (see pehle-10-second-sawaal) and takes/<name>.mp3.
Mouth shapes come from the spoken Devanagari vowels and the loudness of the voice, so no
paid lip-sync is needed. Cue objects with "w" get their "delay" from the word, as in align.mjs.
"""
import json, re, subprocess, sys, wave
from pathlib import Path
import numpy as np

SR, FPS = 48000, 30
root = Path(__file__).resolve().parent.parent
d = root / 'public' / 'lessons' / sys.argv[1]
spec = json.loads((d / 'dialogue.json').read_text())
base = json.loads((root / 'public' / 'lessons' / spec['base'] / 'lesson.json').read_text()) if spec.get('base') else {'lines': [], 'scenes': []}
tempo = spec.get('tempo', {})  # e.g. {"narrator": 0.92}: slower speech, same pitch
strip = lambda s: re.sub(r"[।,:;?'‘’\"“”.!]", '', s)

def load(name):
    slow = ['-af', f'rubberband=tempo={tempo[name]}:pitchq=quality:formant=preserved'] if name in tempo else []
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(d / 'takes' / f'{name}.mp3'), *slow, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768
takes = {}
# lines without their own word times take the next words of their take, counted from `say` (Devanagari)
heard = {}
def from_take(ln):
    if 'words' in ln or 'chorus' in ln or 'same' in ln: return ln
    n = ln['take']
    if n not in heard:
        js = json.loads((d / 'takes' / f'{n}.words.json').read_text()); js = js['words'] if isinstance(js, dict) else js
        heard[n] = [[w['text'], w['start'] / tempo.get(n, 1), w['end'] / tempo.get(n, 1)] for w in js if w.get('type', 'word') == 'word' and not w['text'].startswith('[')]
    want = ln['say'].split(); got, heard[n] = heard[n][:len(want)], heard[n][len(want):]
    if [strip(w) for w in want] != [strip(w[0]) for w in got]: sys.exit(f"{ln['id']}: script and take differ: {want} / {[w[0] for w in got]}")
    return {**ln, 'words': got, 'auto': True}
spec['lines'] = [from_take(ln) for ln in spec['lines']]
def split_at_silence(lines):
    # word times can be off by a few hundredths, so cut neighbouring lines of a take in the real silence
    # between them; otherwise a sliver of the next word is heard twice
    last = {}
    for ln in lines:
        if not ln.get('auto'): continue
        p = last.get(ln['take'])
        if p:
            x = take(ln['take']); lo, hi = p['words'][-1][1] + .1, ln['words'][0][1] + .1
            e = rms(x[int(lo * SR):int(hi * SR)], .01); ref = np.percentile(rms(x, .01), 90); quiet = e < ref * .06
            best, i = (0, int(np.argmin(e)), int(np.argmin(e)) + 1), 0
            while i < len(quiet):
                j = i
                while j < len(quiet) and quiet[j]: j += 1
                if j - i > best[0]: best = (j - i, i, j)
                i = max(j, i + 1)
            s0, s1 = lo + best[1] * .01, lo + best[2] * .01
            p['stop'], ln['go'] = min(s0 + .09, (s0 + s1) / 2), max(s1 - .06, (s0 + s1) / 2)
            if best[0] < 3: print(f"note: only {best[0] * 10} ms of silence between {p['id']} and {ln['id']}")
        last[ln['take']] = ln
def take(n):
    if n not in takes: takes[n] = load(n)   # decode (and slow down) each take once
    return takes[n]
def rms(x, w=0.02):
    n = int(SR * w); k = len(x) // n
    return np.sqrt(np.mean(x[:k * n].reshape(k, n) ** 2, axis=1)) if k else np.zeros(1)

# ---- mouth shapes: (open 0..1, wide -1..1, share of time)
VOWEL = {'ा': (.95, .1, 1.2), 'आ': (.95, .1, 1.2), 'ि': (.35, .8, .7), 'इ': (.35, .8, .7), 'ी': (.4, 1, 1.2), 'ई': (.4, 1, 1.2),
         'ु': (.35, -.8, .7), 'उ': (.35, -.8, .7), 'ू': (.35, -1, 1.2), 'ऊ': (.35, -1, 1.2), 'े': (.55, .7, 1.1), 'ए': (.55, .7, 1.1),
         'ै': (.7, .6, 1.1), 'ऐ': (.7, .6, 1.1), 'ो': (.55, -.8, 1.1), 'ओ': (.55, -.8, 1.1), 'ौ': (.7, -.5, 1.1), 'औ': (.7, -.5, 1.1),
         'ॉ': (.8, -.3, 1.1), 'ऑ': (.8, -.3, 1.1), 'अ': (.5, 0, .8), 'ृ': (.35, .5, .7)}
LATIN = {'a': (.9, .1, 1.1), 'e': (.55, .7, .9), 'i': (.4, .9, .8), 'o': (.65, -.8, 1.1), 'u': (.4, -.9, .9), 'y': (.35, .6, .6)}
def shapes(word):
    out, w = [], strip(word).replace('़', '').replace('ं', '').replace('ँ', '').replace('ः', '')
    if w[:1].isascii() and w[:1].isalpha():   # an English word written in Latin letters: its own vowels, not the inherent "a" of Devanagari
        for i, c in enumerate(w.lower()):
            if c in LATIN: out.append(LATIN[c])
            elif c in 'pbm': out.append((0, 0, .6))
            elif i and c == w.lower()[i - 1]: continue
            else: out.append((.12, .1, .45))
        return out
    for i, c in enumerate(w):
        if c in VOWEL: out.append(VOWEL[c]); continue
        if c == '्': continue
        out.append((0, 0, .55) if c in 'पफबभम' else (.18, .15, .45))
        nxt = w[i + 1] if i + 1 < len(w) else None
        if nxt is not None and nxt not in VOWEL and nxt != '्': out.append((.5, 0, .7))   # inherent "a", silent at the word's end
    return out or [(.4, 0, 1)]
def lips(words, x, t0):
    n = int(len(x) / SR * FPS) + 1; o, w = np.zeros(n), np.zeros(n); e = rms(x, 1 / FPS); e = e / (np.percentile(e, 90) or 1)
    for txt, a, b in words:
        sh = shapes(txt); tot = sum(s[2] for s in sh); t = a - t0; dur = min(b - a, .16 * len(sh) + .1)
        for op, wd, share in sh:
            z = t + dur * share / tot; i, j = int(t * FPS), max(int(t * FPS) + 1, int(z * FPS)); o[i:j], w[i:j] = op, wd; t = z
    k = np.array([.22, .56, .22]); o = np.convolve(o, k, 'same'); w = np.convolve(w, np.ones(5) / 5, 'same')
    m = min(n, len(e)); o[:m] *= np.clip(e[:m], 0, 1.25) ** .55; o[m:] = 0
    return {'o': ''.join(str(min(9, int(round(v * 9)))) for v in o), 'w': ''.join(str(int(round((v + 1) * 4))) for v in w)}

# ---- lay the lines out
out, voice, words_of = [], [], {}
shift = 0.0
split_at_silence(spec['lines'])
by_id = {ln['id']: ln for ln in spec['lines']}
def reuse(ln):   # `same`: the same recording again; `first`: only its first n words, broken off
    if 'same' not in ln: return ln
    o = by_id[ln['same']]; ln = {**o, **ln}
    if ln.get('first'): ln['words'] = o['words'][:ln['first']]; ln['stop'] = ln['words'][-1][2]
    return ln
spec['lines'] = [reuse(ln) for ln in spec['lines']]
spec['lines'] = [ln for ln in spec['lines'] if not ln.get('drop')]   # recorded, but cut from the edit
narr = take('narrator') if base['lines'] else np.zeros(1)
swap = {s['line']: s for s in spec.get('swap', [])}   # narrator lines now spoken by a character
def cut(ln):
    x = take(ln['take']); ws = ln['words']; a = ln.get('go', max(0, ws[0][1] - .05)); hard = ln.get('stop', ws[-1][2] + .1 + ln.get('more', 0))   # `more`: keep a soft last sound (a final p or t) that the cut would lose
    if ln.get('auto') and 'go' not in ln:   # a take's first line: speech can start a little before its marked time
        thr = np.percentile(rms(x, .01), 90) * .06; b = a
        while b > 0 and np.sqrt(np.mean(x[int(b * SR):int((b + .01) * SR)] ** 2)) > thr: b -= .01
        if b < a: a = max(0, b - .02)
    seg = x[int(a * SR):int(hard * SR)]; e = rms(seg); loud = np.nonzero(e > np.percentile(e, 90) * .05)[0]
    seg = seg[:int((loud[-1] + 6) * .02 * SR + ln.get('more', 0) * SR)].copy(); v = seg[np.abs(seg) > .02]; seg *= .105 / np.sqrt(np.mean(v ** 2))
    if ln.get('radio'):   # a voice from a small speaker: only the middle of the sound, a little rough
        q = np.fft.rfft(seg); hz = np.fft.rfftfreq(len(seg), 1 / SR); q *= np.clip((hz - 350) / 250, 0, 1) * np.clip((4200 - hz) / 900, 0, 1); seg = np.tanh(np.fft.irfft(q, len(seg)) * 14) * .16; seg *= .105 / np.sqrt(np.mean(seg[np.abs(seg) > .02] ** 2))
    f = int(.012 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f * 3:] *= np.linspace(1, 0, f * 3)
    return a, seg
def norm(x): v = x[np.abs(x) > .02]; return x * (.105 / np.sqrt(np.mean(v ** 2)))
narr = norm(narr) if base['lines'] else narr; last_src = 0.0
def speak(ln, start):
    a, seg = cut(ln); ws = [[w, s, min(e, a + len(seg) / SR)] for w, s, e in ln['words']]
    if ln.get('rate'):   # this line only: faster or slower, same pitch
        r = ln['rate']; raw = subprocess.run(['ffmpeg', '-v', 'error', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-i', '-', '-af', f'rubberband=tempo={r}:pitchq=quality', '-f', 's16le', '-'], input=(np.clip(seg, -1, 1) * 32767).astype(np.int16).tobytes(), capture_output=True, check=True).stdout
        seg = np.frombuffer(raw, np.int16).astype(np.float64) / 32768; ws = [[w, a + (s - a) / r, a + (e - a) / r] for w, s, e in ws]
    end = start + len(seg) / SR - .08; words_of[ln['id']] = [[w, s - a + start, e - a + start] for w, s, e in ws]
    return dict(id=ln['id'], text=ln['text'], who=ln['who'], **({'name': ln['name']} if ln.get('name') else {}), **({'to': ln['to']} if ln.get('to') else {}), **({'gest': ln['gest']} if ln.get('gest') else {}),
                start=round(start, 3), end=round(end, 3), marks=[[round(s, 3), round(e, 3), len(strip(w))] for w, s, e in words_of[ln['id']]], lip=lips(ws, seg, a)), seg
for i, l in enumerate(base['lines']):
    l = {k: l[k] for k in ('id', 'text', 'start', 'end') if k in l}
    if l['id'] in swap:
        s = swap[l['id']]; st = l['start'] + shift; new, seg = speak({**s, 'id': l['id'], 'text': l['text']}, st); out.append(new)
        voice.append((last_src + shift, narr[int(last_src * SR):int((l['start'] - .1) * SR)])); voice.append((st, seg))
        nxt = base['lines'][i + 1]['start']; new_next = new['end'] + s.get('gap', .5); shift = new_next - nxt; last_src = nxt - .08
        continue
    out.append({**l, 'start': round(l['start'] + shift, 3), 'end': round(l['end'] + shift, 3)})
if base['lines']: voice.append((last_src + shift, narr[int(last_src * SR):int((base['lines'][-1]['end'] + .12) * SR)]))
t = out[-1]['end'] if out else 0.0
for ln in spec['lines']:
    if ln.get('unused'): continue   # recorded, then left out of the lesson
    st = t + ln.get('gap', .35)
    if ln.get('chorus'):
        parts = [speak({**c, 'id': ln['id'], 'text': ln['text'], 'who': c['who']}, st + c.get('lag', 0)) for c in ln['chorus']]
        for p, seg in parts: voice.append((p['start'], seg * .72))
        first = parts[0][0]; out.append({**first, 'who': 'all', 'name': ln.get('name', 'Team'), 'end': max(p['end'] for p, _ in parts), 'chorus': {p['who']: p['lip'] for p, _ in parts}}); t = out[-1]['end']; continue
    new, seg = speak(ln, st); voice.append((st, seg)); out.append(new); t = new['end']
total = np.zeros(int((t + 1) * SR))
for st, x in voice: i = int(st * SR); total[i:i + len(x)] += x[:len(total) - i]
total = np.clip(total, -1, 1)
w = wave.open(str(d / 'voiceover.wav'), 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((total * 32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(d / 'voiceover.wav'), '-b:a', '160k', str(d / 'voiceover.mp3')], check=True); (d / 'voiceover.wav').unlink()

start = {l['id']: l['start'] for l in out}; cues = 0
def walk(o, frm):
    global cues
    if isinstance(o, list): [walk(v, frm) for v in o]; return
    if not isinstance(o, dict): return
    if isinstance(o.get('w'), str):
        lid = o.get('at', frm); ws = words_of[lid]
        if o['w'] == '$end': tt = ws[-1][2]
        else:
            hit = [x for x in ws if strip(x[0]).startswith(strip(o['w']))]
            nth = o['n'] if isinstance(o.get('n'), int) else 1   # in 3D shots `n` can also be a part's name
            if len(hit) < nth: sys.exit(f"cue word {o['w']} not in {lid}: {[x[0] for x in ws]}")
            tt = hit[nth - 1][2 if o.get('end') else 1]
        o['delay'] = round(max(0, tt - start[lid] + o.get('pad', 0)), 2); cues += 1
    for v in o.values(): walk(v, frm)
scenes = [json.loads(json.dumps(s)) for s in base['scenes']] + spec['scenes']
for path, value in spec.get('fix', {}).items():      # small corrections to the base lesson's scenes, e.g. "7.visual.beats.0.customer.snap": true
    *head, last = [int(k) if k.isdigit() else k for k in path.split('.')]; o = scenes
    for k in head: o = o[k]
    o[last] = value
for s in spec['scenes']: walk(s, s['from'])
lesson = {**{k: v for k, v in base.items() if k not in ('lines', 'scenes', 'voiceover', 'voiceUsed')}, **spec.get('lesson', {}), 'alive': True, 'voiceover': 'voiceover.mp3', 'voices': spec['voices'], 'lines': out, 'scenes': scenes}
(d / 'lesson.json').write_text(json.dumps(lesson, ensure_ascii=False, indent=1) + '\n')
for l in out[len(base['lines']) - 5 if base['lines'] else 0:]: print(f"{l['id']:5}{l.get('who', ''):9}{l['start']:7.2f} → {l['end']:7.2f}  {l['text']}")
print(cues, 'cues set; voice track', round(len(total) / SR, 1), 's')
