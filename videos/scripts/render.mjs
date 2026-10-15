// Renders a lesson in both formats.
//
//   npm run render -- <slug> [landscape|reel]
//
// Output: out/<slug>-landscape.mp4 (1920×1080) and out/<slug>-reel.mp4 (1080×1920)

import { existsSync } from 'node:fs';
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
  execFileSync('npx', ['remotion', 'render', comp, out, `--props=${JSON.stringify({ lesson: slug })}`], { stdio: 'inherit', cwd: ROOT });
}
