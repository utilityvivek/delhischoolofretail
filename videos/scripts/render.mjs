// Renders a lesson in both formats.
//
//   npm run render -- <slug> [landscape|reel]
//
// Output: out/<slug>-landscape.mp4 (1920×1080) and out/<slug>-reel.mp4 (1080×1920)

import { existsSync, rmSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { join } from 'node:path';
import { ROOT } from './lib/lesson.mjs';

const [slug, only] = process.argv.slice(2);
if (!slug) {
  console.error('usage: npm run render -- <slug> [landscape|reel]');
  process.exit(1);
}
if (!existsSync(join(ROOT, 'public', 'music', 'bed-warm.wav'))) {
  execFileSync('node', [join(ROOT, 'scripts', 'synth-audio.mjs')], { stdio: 'inherit' });
}
const formats = [
  ['Landscape', 'landscape'],
  ['Reel', 'reel'],
].filter(([, f]) => !only || only === f);

for (const [comp, name] of formats) {
  const out = join(ROOT, 'out', `${slug}-${name}.mp4`);
  console.log(`\n▸ ${comp} → out/${slug}-${name}.mp4`);
  const raw = out.replace(/\.mp4$/, '.raw.mp4');
  execFileSync('npx', ['remotion', 'render', comp, raw, `--props=${JSON.stringify({ lesson: slug })}`], { stdio: 'inherit', cwd: ROOT });
  // Loudness-normalise for phones and social apps (-16 LUFS, -1.5 dBTP);
  // the video stream is copied untouched.
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', raw, '-c:v', 'copy',
    '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out]);
  rmSync(raw);
}
