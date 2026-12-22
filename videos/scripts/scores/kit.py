"""Small synthesizer for lesson scores: felt piano, pads, plucks, low pulse and story sounds.
A score is a script that places notes at the lesson's own line times (see ten-words.py)."""
import json, subprocess, wave
from pathlib import Path
import numpy as np
SR = 44100
NAMES = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def midi(n): return 12 * (int(n[-1]) + 1) + NAMES[n[0]] + (1 if '#' in n else -1 if 'b' in n else 0)
def hz(n): return 440 * 2 ** ((midi(n) - 69) / 12)

class Score:
    def __init__(self, slug, tail, seed=7):
        self.d = Path(__file__).resolve().parents[2] / 'public/lessons' / slug
        self.lines = {l['id']: l for l in json.loads((self.d / 'lesson.json').read_text())['lines']}
        self.total = max(l['end'] for l in self.lines.values()) + 2.5 + tail + 2.8 + .3
        self.N = int(self.total * SR); self.dry, self.wet = np.zeros(self.N), np.zeros(self.N); self.rng = np.random.default_rng(seed)
    def S(self, i): return self.lines[i]['start'] + 2.5      # the voice starts after the 2.5 s logo intro
    def E(self, i): return self.lines[i]['end'] + 2.5
    def W(self, i, k): return self.lines[i]['marks'][k][0] + 2.5   # start of the k-th spoken word
    def put(self, x, t, g=1., send=.35):
        i = int(t * SR)
        if i < 0 or i >= self.N: return
        x = x[:self.N - i]; self.dry[i:i + len(x)] += x * g; self.wet[i:i + len(x)] += x * g * send
    def piano(self, n, t, v=.5, dur=3.2, send=.5):
        f = hz(n); tt = np.arange(int(dur * SR)) / SR; x = np.zeros_like(tt)
        for k in range(1, 8):
            fk = f * k * (1 + .00035 * k * k)
            if fk < 9000: x += np.sin(2 * np.pi * fk * tt + self.rng.random() * 6) * np.exp(-tt * (1.1 + .55 * k) * (f / 260) ** .35) / k ** 1.75
        x[:700] += np.convolve(self.rng.normal(0, 1, 700), np.ones(24) / 24, 'same') * np.exp(-np.arange(700) / 160) * .12
        self.put(x * np.minimum(1, tt / .006) * np.minimum(1, (dur - tt) / .3), t, v * .16, send)
    def pad(self, ns, t, dur, v=.5, att=1.6, rel=2.):
        tt = np.arange(int((dur + rel) * SR)) / SR; env = np.minimum(1, tt / att) * np.clip((dur + rel - tt) / rel, 0, 1)
        for n in ns:
            f = hz(n); x = sum(np.sin(2 * np.pi * f * (1 + d) * k * tt + p) / k ** 2.1 for k in (1, 2, 3) for d, p in ((-.0022, .3), (0, 1.7), (.0025, 4.))); self.put(x * env * (1 + .12 * np.sin(2 * np.pi * .23 * tt)), t, v * .022, .8)
    def low(self, t, v=.5, f=52, dur=.55): tt = np.arange(int(dur * SR)) / SR; self.put(np.sin(2 * np.pi * (f + 26 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 7) * np.minimum(1, tt / .008), t, v * .3, .15)
    def pluck(self, n, t, v=.5, dur=.5):
        f = hz(n); tt = np.arange(int(dur * SR)) / SR; self.put(sum(np.sin(2 * np.pi * f * k * tt) * np.exp(-tt * (9 + 4 * k)) / k ** 1.4 for k in range(1, 6)) * np.minimum(1, tt / .003), t, v * .12, .35)
    def click(self, t, v=.3, f=2300): tt = np.arange(int(.05 * SR)) / SR; self.put((np.sin(2 * np.pi * f * tt) + .5 * self.rng.normal(0, 1, len(tt))) * np.exp(-tt * 130), t, v * .14, .25)
    def paper(self, t, v=.5, dur=.5): x = np.diff(self.rng.normal(0, 1, int(dur * SR)), prepend=0); e = np.abs(np.convolve(self.rng.normal(0, 1, len(x)), np.ones(900) / 900, 'same')); self.put(x * e / e.max() * np.hanning(len(x)), t, v * .1, .2)
    def beep(self, t, f=1250, v=.4, dur=.09): tt = np.arange(int(dur * SR)) / SR; self.put(np.sin(2 * np.pi * f * tt) * np.hanning(len(tt)), t, v * .13, .1)
    def bell(self, t, v=.5): [self.put(np.sin(2 * np.pi * f * (tt := np.arange(int(2.2 * SR)) / SR)) * np.exp(-tt * d), t, v * g * .1, .5) for f, d, g in ((1046, 2.6, 1), (2093, 4, .5), (3140, 6, .3), (4400, 9, .15))]
    def slide(self, a, b, t, dur=.4, v=.5): tt = np.arange(int(dur * SR)) / SR; f = hz(a) + (hz(b) - hz(a)) * (tt / dur); self.put(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.hanning(len(tt)), t, v * .09, .3)
    def every(self, a, b, step, fn):
        t, k = a, 0
        while t < b: fn(t, k); t += step; k += 1
    def write(self):
        n = int(2.4 * SR); ir = self.rng.normal(0, 1, (2, n)) * np.exp(-np.arange(n) / SR * 2.9); ir[:, :int(.012 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum(1, keepdims=True))
        M = 1 << int(np.ceil(np.log2(self.N + n))); W = np.fft.rfft(self.wet, M); st = np.stack([self.dry + .62 * np.fft.irfft(W * np.fft.rfft(ir[c], M), M)[:self.N] for c in (0, 1)])
        f0 = np.fft.rfftfreq(self.N, 1 / SR); st = np.fft.irfft(np.fft.rfft(st) / np.sqrt(1 + (f0 / 7000) ** 4) * (1 - np.exp(-(f0 / 32) ** 2)), self.N)
        self.mix = st = np.tanh(st * 1.15 / np.percentile(np.abs(st), 99.95) * .8); w = self.d / 'score.wav'
        with wave.open(str(w), 'w') as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((st.T * 32000).astype(np.int16).tobytes())
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(w), '-b:a', '192k', str(self.d / 'score.mp3')], check=True); w.unlink()
    def db(self, a, b): return round(20 * np.log10(np.sqrt((self.mix[:, int(a * SR):int(b * SR)] ** 2).mean()) + 1e-9), 1)
