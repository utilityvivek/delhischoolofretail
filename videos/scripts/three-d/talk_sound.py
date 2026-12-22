# sound for the sample: the lesson's own voice, soft music and close, real sounds
import os, sys, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../scores')
from mixkit import Mix, SR, db
A, D = 102.97, 10.2; m = Mix('shelf-ready', 1.9); m.N = int(D * SR); m.total = D; m.fx = np.zeros((2, m.N)); m.music = np.zeros((2, m.N)); hit = m.hit
m.bed('store', 0, D, -46, .2, .6); m.tune('work', 0, D, -27, 12.6, .3, 1.2)
hit('marker', 1.20, -25, pan=.1); hit('fold', 8.02, -33, .4, pan=-.2)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(A), '-t', str(D), '-i', str(m.d / 'voiceover.mp3'), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.float32).reshape(-1, 2).T.astype(float); v = np.pad(v, ((0, 0), (0, max(0, m.N - v.shape[1]))))[:, :m.N]
t = np.arange(m.N) / SR; k = np.zeros(m.N)
for l in m.lines.values(): a, b = l['start'] - A, l['end'] - A; k = np.maximum(k, np.clip(np.minimum((t - a + .18) / .18, (b + .55 - t) / .55), 0, 1))
x = v * db(1.5) + m.fade(m.music * db(-10 * k) + m.fx, .05, .6); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-16:TP=-2.5:LRA=11', '-ar', str(SR), HERE + '/work/sound3d.wav'], input=x.T.astype('<f4').tobytes(), check=True); print('ok', len(m.log))
