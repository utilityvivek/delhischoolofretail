// One small contact sheet per format from the rendered MP4s, for checking
// visuals against the voice without opening every frame.
//
//   npm run spotcheck -- <slug> [audio seconds ...]
//
// With no times it takes one frame per scene, 60% of the way through it.
// Writes out/<slug>-spot-landscape.png (3 across) and out/<slug>-spot-reel.png
// (8 across), each frame captioned with its audio time.

import { execFileSync } from 'node:child_process';
import { mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { ROOT, readLesson } from './lib/lesson.mjs';

const INTRO_S = 2.5;
const [slug, ...args] = process.argv.slice(2);
if (!slug) {
  console.error('usage: npm run spotcheck -- <slug> [audio seconds ...]');
  process.exit(1);
}
const lesson = readLesson(slug);
const lineStart = Object.fromEntries(lesson.lines.map((l) => [l.id, l.start]));
const last = lesson.lines.at(-1).end;
const times = args.length
  ? args.map(Number)
  : lesson.scenes.map((s, k) => {
      const a = lineStart[s.from] ?? 0;
      const b = k + 1 < lesson.scenes.length ? lineStart[lesson.scenes[k + 1].from] : last;
      return +(a + (b - a) * 0.6).toFixed(2);
    });

const tmp = mkdtempSync(join(tmpdir(), 'spot-'));
for (const [fmt, w, h, cols] of [['landscape', 640, 360, 3], ['reel', 270, 480, 8]]) {
  const src = join(ROOT, 'out', `${slug}-${fmt}.mp4`);
  const files = times.map((t, k) => {
    const f = join(tmp, `${fmt}-${k}.png`);
    execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-ss', String(t + INTRO_S), '-i', src, '-frames:v', '1', '-vf',
      `scale=${w}:${h},drawtext=text='${t.toFixed(1)}s':x=8:y=8:fontsize=${Math.round(h / 18)}:fontcolor=white:box=1:boxcolor=black@0.6`, f]);
    return f;
  });
  const layout = files.map((_, k) => `${(k % cols) * w}_${Math.floor(k / cols) * h}`).join('|');
  const out = join(ROOT, 'out', `${slug}-spot-${fmt}.png`);
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', ...files.flatMap((f) => ['-i', f]), '-filter_complex',
    files.length > 1 ? `xstack=inputs=${files.length}:layout=${layout}:fill=white` : 'null', out]);
  console.log(`✓ ${out}`);
}
rmSync(tmp, { recursive: true, force: true });
console.log(`times (audio s): ${times.join(', ')}`);
