// Fills rough start/end times from the text alone, for a silent first cut
// before any voice exists. Assumes a warm conversational Hinglish pace.
//
//   npm run estimate -- <slug>
//
// Real timings replace these once you run `npm run voice` or `npm run retime`.

import { readLesson, writeLesson } from './lib/lesson.mjs';

const slug = process.argv[2];
if (!slug) {
  console.error('usage: npm run estimate -- <slug>');
  process.exit(1);
}
const lesson = readLesson(slug);
const WPS = 2.6; // words per second at pace 1.0
const gap = lesson.voice?.gap ?? 0.35;
let t = 0.15;
lesson.lines.forEach((l, i) => {
  if (i > 0) t += l.pauseBefore === "long" ? 0.9 : typeof l.pauseBefore === "number" ? l.pauseBefore : gap;
  const words = l.text.split(/\s+/).filter(Boolean).length;
  const beats = (l.text.match(/[,:;]/g) ?? []).length * 0.18 + (l.text.match(/…|\.\.\./g) ?? []).length * 0.4;
  const dur = words / (WPS * (l.pace ?? lesson.voice?.pace ?? 1)) + beats + 0.15;
  l.start = +t.toFixed(2);
  l.end = +(t + dur).toFixed(2);
  t += dur;
});
lesson.voiceover = null;
writeLesson(slug, lesson);
console.log(`Estimated ${lesson.lines.length} lines, ${t.toFixed(1)}s of speech (+ intro/outro ≈ ${(t + 6.2).toFixed(0)}s video).`);
