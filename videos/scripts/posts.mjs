// Renders the square marketing posts in social/posts.json to out/posts/.
//
//   npm run posts -- <ink|paper|tag> [n]     one style; n = a single post (1-based)
import { execFileSync } from 'node:child_process';
import { mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { ROOT } from './lib/lesson.mjs';

const [variant, only] = process.argv.slice(2);
if (!['ink', 'paper', 'tag'].includes(variant)) {
  console.error('usage: npm run posts -- <ink|paper|tag> [n]');
  process.exit(1);
}
const { posts } = JSON.parse(readFileSync(join(ROOT, 'social', 'posts.json'), 'utf8'));
const dir = join(ROOT, 'out', 'posts');
mkdirSync(dir, { recursive: true });
posts.forEach((p, i) => {
  if (only && Number(only) !== i + 1) return;
  const png = join(dir, `dsr-post-${String(i + 1).padStart(2, '0')}-${variant}.png`);
  execFileSync('npx', ['remotion', 'still', 'SocialPost', png, `--props=${JSON.stringify({ ...p, variant, n: i + 1 })}`, '--frame=75', '--log=error'], { stdio: 'inherit', cwd: ROOT });
  console.log(`✓ out/posts/${png.split('/').pop()}`);
});
