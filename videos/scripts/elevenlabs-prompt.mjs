// Builds the ElevenLabs v3/v4 prompt from lesson.json: each line's `say`
// text with its `tag` as an audio tag, and a [pause] (or [long pause]) between
// lines so `npm run retime` can find the line breaks.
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
const out = lesson.lines.map((l, i) => {
  const pause = i === 0 ? '' : l.pauseBefore === 'long' ? '[long pause]\n' : '[pause]\n';
  const tags = (l.tag ?? '').split(',').map((t) => t.trim()).filter(Boolean).map((t) => `[${t}]`).join(' ');
  return `${pause}${tags ? tags + ' ' : ''}${l.say ?? l.text}`;
}).join('\n') + '\n';
const file = join(lessonDir(slug), 'voiceover.elevenlabs-prompt.txt');
writeFileSync(file, out);
console.log(out);
console.log(`→ ${file.replace(process.cwd() + '/', '')} (${out.length} chars)`);
