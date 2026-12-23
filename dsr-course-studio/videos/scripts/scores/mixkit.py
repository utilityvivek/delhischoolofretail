"""Mixes recorded music, effects and room sound into one track that sits under a lesson's voice.
A mix is a script that places files at the lesson's own line and word times (see first-customer.py).
The lesson then uses "mixed": true, so the player adds no stock clicks and no second ducking."""
import json, re, subprocess
from pathlib import Path
import numpy as np
SR = 48000
clean = lambda s: re.sub(r"[।,:;?'‘’\"“”.!]", '', s)
db = lambda v: 10 ** (v / 20)

class Mix:
    def __init__(self, slug, tail, intro=2.5, outro=2.8, shared=('first-customer', 'shelf-ready')):
        self.d = Path(__file__).resolve().parents[2] / 'public/lessons' / slug; self.libs = [self.d] + [self.d.parent / x for x in shared] + sorted(x for x in self.d.parent.iterdir() if x.is_dir())   # sounds not in the lesson's own folder come from earlier lessons
        self.lines = {l['id']: l for l in json.loads((self.d / 'lesson.json').read_text())['lines']}
        say = {l['id']: l for l in json.loads((self.d / 'dialogue.json').read_text())['lines']}
        self.say = {i: (l.get('say') or say[l['same']]['say']).split() for i, l in say.items()}
        self.intro, self.total = intro, intro + max(l['end'] for l in self.lines.values()) + tail + outro
        self.N = int(self.total * SR); self.fx, self.music, self.cache, self.log = np.zeros((2, self.N)), np.zeros((2, self.N)), {}, []
    # ---- times in the finished video, in seconds
    def S(self, i, d=0): return self.lines[i]['start'] + self.intro + d
    def E(self, i, d=0): return self.lines[i]['end'] + self.intro + d
    def W(self, i, w, d=0, n=1):
        k = [j for j, t in enumerate(self.say[i]) if clean(t).startswith(w)][n - 1]; return self.lines[i]['marks'][k][0] + self.intro + d
    # ---- sound files
    def find(self, f): return next((d / f for d in self.libs if (d / f).exists()), None)
    def load(self, f):
        if f not in self.cache:
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(self.find(f)), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
            x = np.frombuffer(raw, np.float32).reshape(-1, 2).T.astype(float); n = SR // 100; e = np.sqrt((x.mean(0)[:x.shape[1] // n * n].reshape(-1, n) ** 2).mean(1))
            self.cache[f] = x, e.max() + 1e-9, float(np.nonzero(e > e.max() * .06)[0][0]) / 100, np.sqrt((x ** 2).mean()) + 1e-9
        return self.cache[f]
    @staticmethod
    def fade(x, a, b):
        n = x.shape[1]; g = np.ones(n); i, j = min(n, int(a * SR)), min(n, int(b * SR))
        if i: g[:i] *= np.sin(np.linspace(0, np.pi / 2, i))
        if j: g[n - j:] *= np.cos(np.linspace(0, np.pi / 2, j))
        return x * g
    def add(self, bus, x, t):
        i = int(round(t * SR)); j = max(0, -i); x = x[:, j:]; i = max(0, i); x = x[:, :self.N - i]; bus[:, i:i + x.shape[1]] += x
    def hit(self, name, t, peak=-26, dur=None, skip=0., pan=0., fin=.004, fout=.08, exact=True):
        """an effect whose first sound lands on t; `peak` is its loudest 10 ms in dB"""
        x, pk, on, _ = self.load(f'sfx/{name}.mp3'); s = max(0., (on if exact else 0) + skip - .015); x = x[:, int(s * SR):]
        if dur: x = x[:, :int(dur * SR)]
        x = self.fade(x, fin, fout) * db(peak) / pk; g = np.array([[np.cos((pan + 1) * np.pi / 4)], [np.sin((pan + 1) * np.pi / 4)]]) * 2 ** .5
        self.add(self.fx, x * g, t - .015); self.log.append((round(t, 2), name, peak))
    def bed(self, name, a, b, rms=-46, fin=1.2, fout=1.5):
        """room sound, looped with crossfades"""
        x, _, _, r = self.load(f'sfx/{name}.mp3'); n, c = int((b - a) * SR), int(.5 * SR); out = np.zeros((2, n)); i = 0
        while i < n: y = self.fade(x, .5 if i else 0, .5); m = min(y.shape[1], n - i); out[:, i:i + m] += y[:, :m]; i += x.shape[1] - c
        self.add(self.fx, self.fade(out, fin, fout) * db(rms) / r, a); self.log.append((round(a, 2), name + ' bed', rms))
    @staticmethod
    def small(x, lo=280., hi=5200.):
        """as it sounds from a small speaker in the room: no deep bass, no highest treble, a little echo of the room"""
        n = x.shape[1]; f = np.fft.rfftfreq(n, 1 / SR); g = 1 / np.sqrt(1 + (lo / np.maximum(f, 1)) ** 6) / np.sqrt(1 + (f / hi) ** 6); y = np.fft.irfft(np.fft.rfft(x.mean(0)) * g, n); y = np.stack([y, y])
        for d, k in ((.017, .22), (.029, .16), (.043, .11)): i = int(d * SR); y[int(d * 1000) % 2, i:] += k * y[0, :-i].copy()
        return y
    def tune(self, name, a, b, rms=-27, start=0., fin=.8, fout=1.2, small=False):
        """a piece of music from `start` seconds into the file; small=True: it comes out of a small speaker that we see"""
        x, _, _, r = self.load(f'music/{name}.mp3'); x = x[:, int(start * SR):int((start + b - a) * SR)]
        k = SR; q = sum(np.sqrt((x[:, i:i + k] ** 2).mean()) < r * .06 for i in range(0, x.shape[1] - k, k)); short = (b - a) - x.shape[1] / SR
        if q > 2 or short > 1: print(f'CHECK {name}: {q} silent seconds, {max(0, short):.1f} s missing at the end')   # a generated piece can start with a long silence
        if small: x = self.small(x); r = np.sqrt((x ** 2).mean()) + 1e-9
        self.add(self.music, self.fade(x, fin, fout) * db(rms) / r, a); self.log.append((round(a, 2), name + ' music', rms))
    def repeat(self, name, at, about):
        """play roughly `about` seconds twice, jumping back near `at` where the music matches itself best"""
        x, pk, on, r = self.load(f'music/{name}.mp3'); h = SR // 8000; y = x.mean(0)[::h]; q = SR // h; best = (-9, 0, 0)
        for t in np.arange(at - 1.2, at + 1.2, .1):
            i = int(t * q); a = y[i - q // 2:i + q // 2]; lo, hi = int((about - .6) * q), int((about + .6) * q); seg = y[i - hi - q // 2:i - lo + q // 2]
            c = np.correlate(seg, a, 'valid'); e = np.sqrt(np.convolve(seg ** 2, np.ones(len(a)), 'valid') * (a ** 2).sum()) + 1e-9; k = int(np.argmax(c / e)); best = max(best, ((c / e)[k], i * h, (hi - k) * h))
        s, i, lag = best; f = int(.03 * SR); w = np.sin(np.linspace(0, np.pi / 2, f)); head, tail = x[:, :i + f].copy(), x[:, i - lag:].copy(); head[:, -f:] *= w[::-1]; tail[:, :f] *= w
        out = np.zeros((2, i + tail.shape[1])); out[:, :i + f] += head; out[:, i:] += tail; self.cache[f'music/{name}.mp3'] = out, pk, on, r; print(f'{name}: {lag / SR:.2f} s repeated at {i / SR:.2f} s, match {s:.2f}')
    def dip(self, a, b, to=-14, ramp=.35):
        t = np.arange(self.N) / SR; k = np.clip(np.minimum((t - a) / ramp, (b - t) / ramp), 0, 1); self.music *= db(to * k)
    def write(self, duck=-10, attack=.18, release=.55):
        t = np.arange(self.N) / SR; k = np.zeros(self.N)
        for l in self.lines.values(): a, b = l['start'] + self.intro, l['end'] + self.intro; k = np.maximum(k, np.clip(np.minimum((t - a + attack) / attack, (b + release - t) / release), 0, 1))
        m = self.fade(self.music * db(duck * k) + self.fx, .05, .6); pk = np.abs(m).max()
        if pk > .7: m = np.tanh(m / .7) * .7
        raw = (m.T * 32767).astype('<i2').tobytes(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-b:a', '192k', str(self.d / 'mix.mp3')], input=raw, check=True)
        self.out = m; return round(20 * np.log10(pk), 1)
    def level(self, a, b): return round(20 * np.log10(np.sqrt((self.out[:, int(a * SR):int(b * SR)] ** 2).mean()) + 1e-9), 1)
