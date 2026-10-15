// Renders a course hero image from the course's `hero` visual in
// curriculum/curriculum.json, into the site's course-images/ folder, plus a
// preview of how it looks as the (darkened) course page header and the 16:9
// course card.
//
//   npm run hero -- <course-id>
//   → ../course-images/<course-id>.jpg  (1600×600, use as heroImageUrl)
//   → out/<course-id>-hero-preview.png

import { execFileSync } from 'node:child_process';
import { mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { ROOT } from './lib/lesson.mjs';

const id = process.argv[2];
const plan = JSON.parse(readFileSync(join(ROOT, 'curriculum/curriculum.json'), 'utf8'));
const course = plan.courses.find((c) => c.id === id);
if (!course || (!course.hero && !course.heroLines && !course.heroChips)) {
  console.error(`usage: npm run hero -- <course-id>  (the course needs a "hero" visual in curriculum.json)`);
  process.exit(1);
}
const outDir = join(ROOT, '..', 'course-images');
mkdirSync(outDir, { recursive: true });
const png = join(ROOT, 'out', `${id}-hero.png`);
execFileSync('npx', ['remotion', 'still', 'CourseHero', png, '--frame=260', `--props=${JSON.stringify({ visual: course.heroStyle === 'type' ? null : course.hero, lines: course.heroLines, category: course.category, chips: course.heroChips ?? [] })}`, '--log=error'], { stdio: 'inherit', cwd: ROOT });
const jpg = join(outDir, `${id}.jpg`);
execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', png, '-q:v', '3', jpg]);

// Preview: the course page applies a 135° dark gradient (0.85 → 0.55) and puts
// the title over it; the card crops the centre to 16:9.
const font = join(ROOT, 'public/fonts/BricolageGrotesque.ttf');
const esc = (t) => t.replace(/[:\\']/g, (m) => `\\${m}`);
execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', png, '-filter_complex', [
  `[0]split[a][b]`,
  `[a]drawbox=x=0:y=0:w=iw:h=ih:color=0x0A0A0A@0.68:t=fill,drawtext=fontfile=${font}:text='${esc(course.title)}':x=60:y=h-190:fontsize=72:fontcolor=white,drawtext=fontfile=${font}:text='${esc(course.category)}':x=60:y=h-260:fontsize=28:fontcolor=0x15171C:box=1:boxcolor=0xC5F82A:boxborderw=10[page]`,
  `[b]crop=1067:600:266:0,scale=533:300,pad=533:600:0:150:0xF6F6F2[card]`,
  `[page][card]hstack`,
].join(';'), join(ROOT, 'out', `${id}-hero-preview.png`)]);
console.log(`✓ course-images/${id}.jpg  (heroImageUrl: https://delhischoolofretail.com/course-images/${id}.jpg)\n✓ out/${id}-hero-preview.png`);
