// Renders storyboard frames: the intro, each scene once it has settled, and
// the outro, for both formats, then tiles them into one contact sheet each.
//
//   npm run storyboard -- <slug>
//
// Output: out/<slug>-storyboard-landscape.png, out/<slug>-storyboard-reel.png

import { execFileSync } from 'node:child_process';
import { mkdirSync, rmSync } from 'node:fs';
import { join } from 'node:path';
import { ROOT, readLesson } from './lib/lesson.mjs';

const slug = process.argv[2];
if (!slug) {
  console.error('usage: npm run storyboard -- <slug>');
  process.exit(1);
}
const lesson = readLesson(slug);
const FPS = 30, INTRO = 2.5, OUTRO = 2.8;
const body0 = Math.round(INTRO * FPS);
const lineStart = (id) => body0 + Math.round(lesson.lines.find((l) => l.id === id).start * FPS);
const last = lesson.lines[lesson.lines.length - 1];
const bodyEnd = body0 + Math.round((last.end + (lesson.tail ?? 0.9)) * FPS);
const total = bodyEnd + Math.round(OUTRO * FPS);

const frames = [Math.round(INTRO * FPS * 0.62)];
lesson.scenes.forEach((s, i) => {
  const a = i === 0 ? body0 : lineStart(s.from);
  const b = lesson.scenes[i + 1] ? lineStart(lesson.scenes[i + 1].from) : bodyEnd;
  frames.push(Math.max(a + 20, b - 14)); // late in the scene, when everything has landed
});
frames.push(total - 30);

const dir = join(ROOT, 'out', `${slug}-frames`);
rmSync(dir, { recursive: true, force: true });
mkdirSync(dir, { recursive: true });

for (const [comp, name, tw, th, cols] of [['Landscape', 'landscape', 640, 360, 3], ['Reel', 'reel', 360, 640, 5]]) {
  const files = [];
  frames.forEach((f, i) => {
    const file = join(dir, `${name}-${String(i + 1).padStart(2, '0')}.png`);
    execFileSync('npx', ['remotion', 'still', comp, file, `--frame=${f}`, `--props=${JSON.stringify({ lesson: slug })}`, '--log=error'], { stdio: 'inherit', cwd: ROOT });
    files.push(file);
  });
  const rows = Math.ceil(files.length / cols);
  const inputs = files.flatMap((f) => ['-i', f]);
  const pad = 16;
  const scaled = files.map((_, i) => `[${i}]scale=${tw}:${th},pad=${tw + pad}:${th + pad}:${pad / 2}:${pad / 2}:color=0xD6D6CF[s${i}]`).join(';');
  const layout = files.map((_, i) => `${(i % cols) * (tw + pad)}_${Math.floor(i / cols) * (th + pad)}`).join('|');
  const out = join(ROOT, 'out', `${slug}-storyboard-${name}.png`);
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', ...inputs, '-filter_complex',
    `${scaled};${files.map((_, i) => `[s${i}]`).join('')}xstack=inputs=${files.length}:layout=${layout}:fill=0xF6F6F2`, out]);
  console.log(`✓ out/${slug}-storyboard-${name}.png  (${files.length} frames, ${cols}×${rows})`);
}
