// Sets line timings and every visual cue from the voice's forced-alignment
// words, so no per-lesson align script is needed.
//
//   npm run align -- <slug> <words.json>
//
// words.json is the `words_download_url` file from creative_transcribe_audio
// (forced alignment of the take against its prompt). Lines get start = first
// word − 0.04 s and end = last word + 0.05 s (kept 0.09 s clear of the next
// line). Any cue object in `scenes` that has a `w` key gets its `delay` set
// from the voice:
//
//   { "at": "l5", "w": "तीसरी" }            → when that word starts in l5
//   { "at": "l5", "w": "कूपन", "n": 2 }      → its 2nd occurrence in the line
//   { "at": "l5", "w": "कम", "end": true }   → when the word ends
//   { "at": "l5", "w": "$end", "pad": 0.3 }  → 0.3 s after the line's last word
//   "pad" shifts any cue; a cue without `at` uses its scene's `from` line.
//
// `w` matches a word exactly or as its start, ignoring । , : ; ? and quotes.
// The keys stay in lesson.json, so re-running after a new take re-times all cues.

import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { lessonDir, readLesson, writeLesson } from './lib/lesson.mjs';

const [slug, wordsFile] = process.argv.slice(2);
if (!slug || !wordsFile) {
  console.error('usage: npm run align -- <slug> <words.json>');
  process.exit(1);
}
const lesson = readLesson(slug);
const words = JSON.parse(readFileSync(wordsFile, 'utf8')).words.filter(
  (w) => (w.type ?? 'word') === 'word' && !/^\[|\]$/.test(w.text),
);

const strip = (s) => s.replace(/[।,:;?'‘’"“”.!]/g, '');
const LW = {};
let i = 0;
for (const ln of lesson.lines) {
  const toks = ln.say.split(/\s+/).filter(Boolean);
  const got = words.slice(i, i + toks.length);
  const bad = toks.findIndex((t, k) => !got[k] || strip(got[k].text) !== strip(t));
  if (bad >= 0) {
    console.error(`${ln.id}: word ${bad + 1} is "${got[bad]?.text}", script says "${toks[bad]}". The take or the words file does not match the script.`);
    process.exit(1);
  }
  LW[ln.id] = got;
  i += toks.length;
}
if (i !== words.length) console.warn(`warning: ${words.length - i} extra words after the last line`);

lesson.lines.forEach((ln) => { ln.start = +Math.max(0, LW[ln.id][0].start - 0.04).toFixed(3); });
lesson.lines.forEach((ln, k) => {
  let e = LW[ln.id].at(-1).end + 0.05;
  const next = lesson.lines[k + 1];
  if (next) e = Math.min(e, next.start - 0.09);
  ln.end = +e.toFixed(3);
});
// per-word timing [start, end, letters] for the karaoke caption (the caption's Roman words are
// mapped onto the spoken words by letter share, since the two scripts differ word by word)
lesson.lines.forEach((ln) => { ln.marks = LW[ln.id].map((w) => [+w.start.toFixed(3), +w.end.toFixed(3), strip(w.text).length]); });
const start = Object.fromEntries(lesson.lines.map((ln) => [ln.id, ln.start]));

let set = 0;
const cue = (c, from, path) => {
  const lid = c.at ?? from;
  const lw = LW[lid];
  if (!lw) throw new Error(`${path}: unknown line "${lid}"`);
  let t;
  if (c.w === '$end') t = lw.at(-1).end;
  else {
    const hits = lw.filter((w) => { const a = strip(w.text), b = strip(c.w); return a === b || a.startsWith(b); });
    const hit = hits[(c.n ?? 1) - 1];
    if (!hit) throw new Error(`${path}: "${c.w}" (occurrence ${c.n ?? 1}) not found in ${lid}: ${lw.map((w) => w.text).join(' ')}`);
    t = c.end ? hit.end : hit.start;
  }
  c.delay = +Math.max(0, t - start[lid] + (c.pad ?? 0)).toFixed(2);
  set++;
};
const walk = (o, from, path) => {
  if (Array.isArray(o)) return o.forEach((x, k) => walk(x, from, `${path}[${k}]`));
  if (!o || typeof o !== 'object') return;
  if (typeof o.w === 'string') cue(o, from, path);
  for (const [k, v] of Object.entries(o)) if (v && typeof v === 'object') walk(v, from, `${path}.${k}`);
};
lesson.scenes.forEach((s, k) => walk(s, s.from, `scenes[${k}] ${s.type}`));

// `npm run estimate` clears the voiceover; point it back at the take so the render has the voice
if (existsSync(join(lessonDir(slug), 'voiceover.mp3'))) lesson.voiceover = 'voiceover.mp3';
else console.warn('warning: no voiceover.mp3 in the lesson folder; the render will have no voice');
writeLesson(slug, lesson);
for (const ln of lesson.lines) console.log(`${ln.id.padEnd(4)} ${ln.start.toFixed(2).padStart(7)} → ${ln.end.toFixed(2).padStart(7)}`);
console.log(`${set} cues set from the voice.`);
