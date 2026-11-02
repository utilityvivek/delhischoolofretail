// Renders the store plates (backgrounds): a catalogue sheet and one 1920×1080 PNG per plate.
//
//   npm run plates               → out/backgrounds/sheet.png + out/backgrounds/NN-<id>.png
//   npm run plates -- people     → the same with the associate and customer on their spots
import { execFileSync } from 'node:child_process';
import { mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { ROOT } from './lib/lesson.mjs';

const people = process.argv[2] === 'people';
const ids = [...readFileSync(join(ROOT, 'src/illustrations/Plates.tsx'), 'utf8').matchAll(/^  '([a-z-]+)': \{ name:/gm)].map((m) => m[1]);
const dir = join(ROOT, 'out', people ? 'backgrounds-people' : 'backgrounds');
mkdirSync(dir, { recursive: true });
execFileSync('npx', ['remotion', 'still', 'PlateSheet', join(dir, 'sheet.png'), `--props=${JSON.stringify({ people })}`, '--log=error'], { stdio: 'inherit', cwd: ROOT });
console.log(`✓ sheet (${ids.length} plates)`);
ids.forEach((id, i) => {
  execFileSync('npx', ['remotion', 'still', 'Plate', join(dir, `${String(i + 1).padStart(2, '0')}-${id}.png`), `--props=${JSON.stringify({ id, people })}`, '--log=error'], { stdio: 'inherit', cwd: ROOT });
});
console.log(`✓ ${ids.length} backgrounds in ${dir}`);
