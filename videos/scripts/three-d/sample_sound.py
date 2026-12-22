# sound for the sample: the lesson's own voice, soft music and close, real sounds
import os, sys, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../scores')
from mixkit import Mix, SR, db
A, D = 92.25, 21.2; m = Mix('shelf-ready', 1.9); m.N = int(D * SR); m.total = D; m.fx = np.zeros((2, m.N)); m.music = np.zeros((2, m.N)); hit = m.hit
m.bed('store', 0, D, -47, .3, .8); m.tune('work', 0, D, -27, 2.0, .25, 1.4)
hit('slide', 3.18, -29, .6, pan=.15); hit('bottle', 3.42, -25, pan=.1); hit('fold', 4.72, -31, .5, pan=.3)
hit('marker', 5.05, -27, pan=-.25); hit('marker', 5.42, -27, pan=.3); hit('marker', 9.62, -25, pan=-.1); hit('whoosh', 10.62, -33); hit('marker', 11.92, -25, pan=.1); hit('tag', 14.42, -29, .5, pan=-.3)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(A), '-t', str(D), '-i', str(m.d / 'voiceover.mp3'), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.float32).reshape(-1, 2).T.astype(float); v = np.pad(v, ((0, 0), (0, max(0, m.N - v.shape[1]))))[:, :m.N]
t = np.arange(m.N) / SR; k = np.zeros(m.N)
for l in m.lines.values(): a, b = l['start'] - A, l['end'] - A; k = np.maximum(k, np.clip(np.minimum((t - a + .18) / .18, (b + .55 - t) / .55), 0, 1))
x = v * db(1.5) + m.fade(m.music * db(-10 * k) + m.fx, .05, .6); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'loudnorm=I=-16:TP=-2.5:LRA=11', '-ar', str(SR), HERE + '/work/sound.wav'], input=x.T.astype('<f4').tobytes(), check=True); print('ok', len(m.log))
