// Builds the ElevenLabs v3/v4 prompt from lesson.json: each line's `say`
// text with its `tag` as an audio tag, and a [pause] (or [long pause]) between
// lines so `npm run retime` can find the line breaks.
//
// Owner rule: no "hmm" or throat sounds. Tags such as [clear] (read as
// "clear throat"), [curious] and [sighs] make the voice add non-speech sounds
// between lines, so only a short list of delivery tags passes through; the
// rest are dropped with a warning. Ellipses become commas for the same reason.
//
//   npm run el-prompt -- <slug>     → public/lessons/<slug>/voiceover.elevenlabs-prompt.txt

import { writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { lessonDir, readLesson } from './lib/lesson.mjs';

const slug = process.argv[2];
if (!slug) {
  console.error('usage: npm run el-prompt -- <slug>');
  process.exit(1);
}
const lesson = readLesson(slug);
const SAFE = new Set(['confident', 'warmly', 'serious', 'calm']);
const dropped = new Set();
const out = lesson.lines.map((l, i) => {
  const pause = i === 0 ? '' : l.pauseBefore === 'long' ? '[long pause]\n' : '[pause]\n';
  const tags = (l.tag ?? '').split(',').map((t) => t.trim()).filter(Boolean)
    .filter((t) => (SAFE.has(t) ? true : (dropped.add(t), false))).map((t) => `[${t}]`).join(' ');
  const say = (l.say ?? l.text).replace(/\s*…\s*/g, ', ');
  return `${pause}${tags ? tags + ' ' : ''}${say}`;
}).join('\n') + '\n';
if (dropped.size) console.warn(`Dropped tags that cause non-speech sounds: ${[...dropped].join(', ')}`);
const file = join(lessonDir(slug), 'voiceover.elevenlabs-prompt.txt');
writeFileSync(file, out);
console.log(out);
console.log(`→ ${file.replace(process.cwd() + '/', '')} (${out.length} chars)`);
