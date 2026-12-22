#!/usr/bin/env python3
"""Original score for "Know Your Store", timed to the story's own lines (reads lesson.json).

  python3 scripts/scores/know-your-store.py      -> public/lessons/know-your-store/score.mp3

Everything is synthesized here: felt piano, soft pads, a low pulse, a light plucked walk and a few
story sounds (clock, paper, camera). It falls silent for the confession on purpose.
"""
import json, subprocess, wave
from pathlib import Path
import numpy as np
SR = 44100; d = Path(__file__).resolve().parents[2] / 'public/lessons/know-your-store'
L = {l['id']: l for l in json.loads((d / 'lesson.json').read_text())['lines']}
I = 2.5; S = lambda i: L[i]['start'] + I; E = lambda i: L[i]['end'] + I
total = E('n28') + 1.5 + 2.8 + .3; N = int(total * SR); dry, wet = np.zeros(N), np.zeros(N); rng = np.random.default_rng(7)
F = lambda m: 440 * 2 ** ((m - 69) / 12)
NAMES = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def midi(n): s = 1 if '#' in n else -1 if 'b' in n else 0; return 12 * (int(n[-1]) + 1) + NAMES[n[0]] + s
def put(x, t, g=1., send=.35):
    i = int(t * SR)
    if i < 0 or i >= N: return
    x = x[:N - i]; dry[i:i + len(x)] += x * g; wet[i:i + len(x)] += x * g * send
def piano(n, t, v=.5, dur=3.2, send=.5):
    f = F(midi(n)); tt = np.arange(int(dur * SR)) / SR; x = np.zeros_like(tt)
    for k in range(1, 8):
        fk = f * k * (1 + .00035 * k * k)
        if fk < 9000: x += np.sin(2 * np.pi * fk * tt + rng.random() * 6) * np.exp(-tt * (1.1 + .55 * k) * (f / 260) ** .35) / k ** 1.75
    felt = np.convolve(rng.normal(0, 1, 700), np.ones(24) / 24, 'same') * np.exp(-np.arange(700) / 160); x[:700] += felt * .12
    x *= np.minimum(1, tt / .006) * np.minimum(1, (dur - tt) / .3); put(x, t, v * .16, send)
def pad(ns, t, dur, v=.5, att=1.6, rel=2.):
    tt = np.arange(int((dur + rel) * SR)) / SR; env = np.minimum(1, tt / att) * np.clip((dur + rel - tt) / rel, 0, 1)
    for n in ns:
        f = F(midi(n)); x = sum(np.sin(2 * np.pi * f * (1 + dt) * k * tt + p) / k ** 2.1 for k in (1, 2, 3) for dt, p in ((-.0022, .3), (0, 1.7), (.0025, 4.))); put(x * env * (1 + .12 * np.sin(2 * np.pi * .23 * tt)), t, v * .022, .8)
def low(t, v=.5, f=52, dur=.55): tt = np.arange(int(dur * SR)) / SR; put(np.sin(2 * np.pi * (f + 26 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 7) * np.minimum(1, tt / .008), t, v * .3, .15)
def pluck(n, t, v=.5):
    f = F(midi(n)); tt = np.arange(int(.5 * SR)) / SR; put(sum(np.sin(2 * np.pi * f * k * tt) * np.exp(-tt * (9 + 4 * k)) / k ** 1.4 for k in range(1, 6)) * np.minimum(1, tt / .003), t, v * .12, .35)
def click(t, v=.3, f=2300): tt = np.arange(int(.05 * SR)) / SR; put((np.sin(2 * np.pi * f * tt) + .5 * rng.normal(0, 1, len(tt))) * np.exp(-tt * 130), t, v * .14, .25)
def paper(t, v=.5, dur=.5): x = rng.normal(0, 1, int(dur * SR)); x = np.diff(x, prepend=0); e = np.abs(np.convolve(rng.normal(0, 1, len(x)), np.ones(900) / 900, 'same')); put(x * e / e.max() * np.hanning(len(x)), t, v * .1, .2)
def beep(t, f=1250, v=.4): tt = np.arange(int(.09 * SR)) / SR; put(np.sin(2 * np.pi * f * tt) * np.hanning(len(tt)), t, v * .13, .1)
def swell(t, dur=1.2, v=.5): x = np.convolve(rng.normal(0, 1, int(dur * SR)), np.ones(60) / 60, 'same'); put(x * np.linspace(0, 1, len(x)) ** 3, t, v * .5, .4)
def every(a, b, step, fn):
    t = a
    while t < b: fn(t); t += step

# 1 · the shirt: a clock, one low chord, three notes that don't finish
pad(['A2', 'E3', 'C4'], .2, E('n3') - .5, .8, 2.2); every(2.5, E('n3'), 1.0, lambda t: click(t, .5))
for n, t in (('E5', S('n1') - .3), ('C5', S('n1') + 1.4), ('B4', E('n1') + .1), ('A4', E('n2') - .5), ('E5', S('n3') + .9), ('F5', E('n3') + .05)): piano(n, t, .75)
# 2 · an ordinary afternoon, a little careless
t0 = E('n3') + .55; seq = ['C4', 'G4', 'E4', 'G4', 'A3', 'E4', 'C4', 'E4']
[pluck(seq[i % 8], t0 + i * .36, .62) for i in range(int((S('r1') - t0) / .36))]; pad(['C3', 'G3', 'E4'], t0, S('r1') - t0, .5, .8, .8)
every(S('n5'), S('w1') - .6, .5, lambda t: click(t, .62, 2600)); pad(['A2', 'E3'], S('n5'), S('w1') - S('n5'), .7, 1.); piano('A3', S('n7') - .1, .6); piano('D4', S('n7') + .9, .55)
# 3 · "Maaf kijiye"
piano('F3', S('s2') + .1, .8, 5); piano('C5', S('s2') + .5, .75, 4); piano('A4', E('s2') + .25, .7, 4)
for c, t in ((['F2', 'C3', 'A3'], S('n8')), (['G2', 'D3', 'B3'], S('n9') - .1), (['A2', 'E3', 'C4'], E('n9') - 1.3)): pad(c, t, 2.6, .85, 1.1, 1.6)
for n, t in (('E5', S('n9') + .5), ('D5', S('n9') + 1.6), ('C5', E('n9') - .7), ('A4', E('n9') + .5)): piano(n, t, .6, 4)
# 4 · the lie: a heartbeat
every(S('h1') + .2, E('n10') + .4, 1.05, lambda t: (low(t, .75), low(t + .26, .45))); pad(['D2', 'A2', 'F3'], E('r2') - .2, E('n10') - E('r2') + .6, .9, 1.2, 1.4); piano('D4', E('r2') + .1, .6, 4)
# 5 · the slip
paper(S('n11') + 1.7, .9); paper(S('r3') - .85, 1., .6)
for n, t, v in (('A4', S('r3') + .1, .7), ('E5', S('r3') + 1.0, .75), ('F3', E('r3') + .15, .85), ('C5', E('r3') + .2, .8), ('A5', E('r3') + .75, .6), ('G5', S('n12') + 1.2, .6), ('E5', E('n12') - .2, .6), ('C5', E('n12') + .55, .55)): piano(n, t, v, 4.5)
pad(['F2', 'C3', 'A3', 'E4'], E('r3'), E('n12') - E('r3') + .6, .9, .9, 2.)
# 6 · five days earlier: someone walked with him
a = S('n13') - .9; ch = [(['C3', 'G3', 'E4'], ['C5', 'E5', 'G5', 'E5']), (['A2', 'E3', 'C4'], ['A4', 'C5', 'E5', 'C5']), (['F2', 'C3', 'A3'], ['A4', 'C5', 'F5', 'C5']), (['G2', 'D3', 'B3'], ['B4', 'D5', 'G5', 'D5'])]; step = (E('n14') + .8 - a) / 6
for i in range(6):
    c, arp = ch[i % 4]; pad(c, a + i * step, step, .8, .7, 1.4); piano(c[0], a + i * step, .55, 4)
    for k, n in enumerate(arp): piano(n, a + (i + k / 4) * step, .42 + .08 * (k == 0), 3)
# 7 · the evening walk
a = S('n15') - .3; pad(['A2', 'E3', 'C4'], a, S('n15b') - a, .7, 1.2)
[piano(n, a + .6 + i * 1.1, .5) for i, n in enumerate(('E4', 'A4', 'C5'))]
a = S('n15b') + .2; b = E('n20'); bars = [('C3', 'G3', 'E4', 'G3'), ('C3', 'G3', 'E4', 'G4'), ('A2', 'E3', 'C4', 'E3'), ('F2', 'C4', 'A3', 'C4'), ('G2', 'D4', 'B3', 'D4')]; k = 0; t = a
while t < b: pluck(bars[(k // 4) % 5][k % 4], t, .8); (click(t, .28, 1500) if k % 2 else low(t, .28, 60, .3)); (piano(['G5', 'E5', 'C5', 'A5', 'B5'][(k // 4) % 5], t, .4, 3) if k % 8 == 0 else None); t += .33; k += 1
pad(['C3', 'E3', 'G3'], a, b - a, .5, 1.)
# 8 · the blocked exit, and who has to be told
low(E('n20') + .3, 1., 44, 1.2); piano('A2', E('n20') + .3, .9, 5); pad(['A2', 'E3', 'Bb3'], S('n21') - .4, E('n21') - S('n21') + .8, .95, 1., 1.4); every(S('n21'), E('n21') + .3, .95, lambda t: low(t, .6))
pad(['D3', 'A3'], S('n22'), S('n23') - S('n22'), .6, 1.); every(S('n22') + .3, S('n23') - .5, 1.32, lambda t: pluck('D4', t, .5))
swell(S('n23') + .7, 1.5, .5); every(S('n23') + 1.6, E('n23') + .3, .82, lambda t: (low(t, .85), low(t + .24, .5))); pad(['D2', 'A2', 'F3'], S('n23') + 1.6, E('n23') - S('n23') - 1.2, .95, .8, 1.)
# 9 · the confession: almost nothing, then nothing at all, then the camera
pad(['A2', 'E3'], S('r4') - .5, E('h2') - S('r4') + .4, .45, .8, 1.); every(S('n24'), S('r5') - .3, 1.1, lambda t: low(t, .55)); piano('A3', S('n24') + .3, .5, 3)
beep(S('h3') + .92); beep(S('h3') + 1.07, 1250); piano('F2', S('h3') + .95, 1., 5); piano('C3', S('h3') + .97, .7, 5)
for c, t, u in ((['F2', 'C3', 'A3'], S('h4') - .2, 2.6), (['G2', 'D3', 'B3'], S('h5') - .4, 2.2), (['C3', 'G3', 'E4', 'G4'], S('r6'), 4.2)): pad(c, t, u, .95, .8, 2.)
for n, t in (('A4', S('h4') + .3), ('C5', S('h4') + 1.4), ('B4', S('h5') + .1), ('D5', S('h5') + 1.1), ('E5', S('r6') + .1), ('G5', S('r6') + 1.0), ('C6', E('r6') + .1), ('G5', E('r6') + .8), ('E5', E('r6') + 1.5)): piano(n, t, .62, 4)
# 10 · he never came back; the note stays open
for c, t, u in ((['A2', 'E3', 'C4'], S('n25') - .6, 2.6), (['F2', 'C3', 'A3', 'E4'], S('n25') + 2.2, 3.), (['G2', 'D3', 'C4'], S('n26') - .3, 2.8)): pad(c, t, u, .8, 1., 2.2)
for n, t in (('E5', S('n25') - .2), ('C5', S('n25') + 1.0), ('B4', S('n25') + 2.3), ('A4', E('n25') - .3), ('E5', S('n26') + .1), ('C5', S('n26') + 1.1), ('D5', E('n26') + .05)): piano(n, t, .6, 4.5)
# 11 · your turn, and home
a = S('n27') - .2; k = 0; t = a
while t < S('n28') - .4: pluck(['A3', 'E4', 'A3', 'C4'][k % 4], t, .55 + .02 * k); (low(t, .35, 58, .3) if k % 2 == 0 else None); t += .5; k += 1
a = S('n28') - .3; k = 0; t = a; fin = [('C3', 'G3', 'E4', 'G3'), ('F2', 'C4', 'A3', 'C4'), ('G2', 'D4', 'B3', 'D4'), ('C3', 'G3', 'E4', 'G4')]
while t < E('n28') + .2: pluck(fin[(k // 4) % 4][k % 4], t, .7); (piano(['E5', 'F5', 'D5', 'G5'][(k // 4) % 4], t, .42, 3) if k % 4 == 0 else None); t += .36; k += 1
pad(['C3', 'G3', 'E4'], E('n28') - .4, total - E('n28') - 1.2, 1., .8, 2.); [piano(n, E('n28') + .7 + i * .16, .6, 4) for i, n in enumerate(('C4', 'G4', 'C5', 'E5', 'G5'))]

n = int(2.4 * SR); ir = rng.normal(0, 1, (2, n)) * np.exp(-np.arange(n) / SR * 2.9); ir[:, :int(.012 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum(1, keepdims=True))
M = 1 << int(np.ceil(np.log2(N + n))); W = np.fft.rfft(wet, M); st = np.stack([dry + .62 * np.fft.irfft(W * np.fft.rfft(ir[c], M), M)[:N] for c in (0, 1)])
f0 = np.fft.rfftfreq(N, 1 / SR); st = np.fft.irfft(np.fft.rfft(st) / np.sqrt(1 + (f0 / 7000) ** 4) * (1 - np.exp(-(f0 / 32) ** 2)), N)
st = np.tanh(st * 1.15 / np.percentile(np.abs(st), 99.95) * .8); w = d / 'score.wav'
with wave.open(str(w), 'w') as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((st.T * 32000).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(w), '-b:a', '192k', str(d / 'score.mp3')], check=True); w.unlink()
db = lambda a, b: round(20 * np.log10(np.sqrt((st[:, int(a * SR):int(b * SR)] ** 2).mean()) + 1e-9), 1)
for nme, a, b in (('hook', 2.5, E('n3')), ('afternoon', S('n4'), S('r1')), ('apology', S('s2'), E('n8')), ('lie', S('h1'), E('n10')), ('slip', S('r3'), E('n12')), ('flashback', S('n13'), E('n14')), ('walk', S('n16'), E('n20')), ('exit', S('n21'), E('n23')), ('confession', S('r5'), E('r5') + 1.4), ('camera', S('h3') + .9, E('h3')), ('answer', S('h4'), E('r6') + 1), ('open end', S('n25'), E('n26')), ('your turn', S('n27'), S('n28'))): print(f'{nme:11}{db(a, b)} dB')
