// Renders the square marketing posts in social/posts.json to out/posts/.
//
//   npm run posts -- all [n]                    each post in its own `variant`
//   npm run posts -- <ink|paper|tag> [n]        every post in one style; n = a single post (1-based)
//   npm run posts -- all --set kpi              another post set: social/kpi-posts.json → out/posts-kpi/
import { execFileSync } from 'node:child_process';
import { mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { ROOT } from './lib/lesson.mjs';

const args = process.argv.slice(2);
const si = args.indexOf('--set');
const set = si >= 0 ? args.splice(si, 2)[1] : '';
const [style, only] = args;
if (!['all', 'ink', 'paper', 'tag', 'split', 'board', 'cover'].includes(style)) {
  console.error('usage: npm run posts -- <all|ink|paper|tag|split|board|cover> [n] [--set name]');
  process.exit(1);
}
const { posts } = JSON.parse(readFileSync(join(ROOT, 'social', set ? `${set}-posts.json` : 'posts.json'), 'utf8'));
const dir = join(ROOT, 'out', set ? `posts-${set}` : 'posts');
mkdirSync(dir, { recursive: true });
posts.forEach((p, i) => {
  if (only && Number(only) !== i + 1) return;
  const variant = style === 'all' ? p.variant ?? 'ink' : style;
  const png = join(dir, `dsr-${set || 'post'}-${String(i + 1).padStart(2, '0')}-${variant}.png`);
  // frame 75: the illustration's entrances have settled
  execFileSync('npx', ['remotion', 'still', 'SocialPost', png, `--props=${JSON.stringify({ ...p, variant, n: i + 1 })}`, '--frame=75', '--log=error'], { stdio: 'inherit', cwd: ROOT });
  console.log(`✓ ${png.split('/').slice(-2).join('/')}`);
});
