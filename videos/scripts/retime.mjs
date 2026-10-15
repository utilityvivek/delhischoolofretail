// Re-times a lesson's script lines to any voiceover file (ElevenLabs, a
// human recording, another TTS). It finds the pauses with ffmpeg's
// silencedetect and maps the speech segments onto the script lines.
//
//   npm run retime -- <slug> [voiceover file inside the lesson folder]
//
// Works best when there is a clear pause (≥0.25 s) between script lines,
// which the ElevenLabs script gets from its [pause] tags. If the voice runs
// two lines together or pauses mid-line, segments are merged/split by text
// length so every line still gets a sensible window. Check the result in
// `npm run studio` and nudge start/end by hand if needed.

import { execFileSync, spawnSync } from 'node:child_process';
import { join } from 'node:path';
import { lessonDir, readLesson, writeLesson } from './lib/lesson.mjs';

const [slug, fileArg] = process.argv.slice(2);
if (!slug) {
  console.error('usage: npm run retime -- <slug> [voiceover.mp3]');
  process.exit(1);
}
const lesson = readLesson(slug);
const file = fileArg ?? lesson.voiceover;
if (!file) {
  console.error('No voiceover set in lesson.json; pass the file name as the second argument.');
  process.exit(1);
}
const path = join(lessonDir(slug), file);

const minPause = Number(process.env.MIN_PAUSE ?? 0.25);
const run = spawnSync('ffmpeg', ['-hide_banner', '-nostats', '-i', path, '-af', `silencedetect=noise=-35dB:d=${minPause}`, '-f', 'null', '-'], { encoding: 'utf8' });
if (run.status !== 0) throw new Error(run.stderr);
const stderr = run.stderr; // filter logs go to stderr
const dur = Number(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], { encoding: 'utf8' }).trim());

// silence windows → speech segments
const sil = [];
let open = null;
for (const m of stderr.matchAll(/silence_(start|end): ([\d.]+)/g)) {
  if (m[1] === 'start') open = +m[2];
  else { sil.push([open ?? 0, +m[2]]); open = null; }
}
if (open !== null) sil.push([open, dur]);
let segs = [];
let cur = 0;
for (const [a, b] of sil) {
  if (a > cur + 0.05) segs.push([cur, a]);
  cur = b;
}
if (cur < dur - 0.05) segs.push([cur, dur]);

const lines = lesson.lines;
const weight = (l) => l.text.length;

// Too few segments (lines run together): split the longest by text length.
while (segs.length < lines.length) {
  let best = 0;
  for (let i = 1; i < segs.length; i++) if (segs[i][1] - segs[i][0] > segs[best][1] - segs[best][0]) best = i;
  const [a, b] = segs[best];
  const mid = (a + b) / 2;
  segs.splice(best, 1, [a, mid], [mid, b]);
}

// More segments than lines (the voice also pauses inside lines): group
// consecutive segments into lines with dynamic programming. Each line should
// last roughly in proportion to its text length, and line breaks should fall
// on the longer pauses. This beats "merge the shortest gaps" for expressive
// reads, where a dramatic mid-line pause can be longer than a line break.
if (segs.length > lines.length) {
  const S = segs.length, N = lines.length;
  const w = lines.map(weight);
  const speech = segs.reduce((acc, [a, b]) => acc + (b - a), 0);
  const rate = speech / w.reduce((x, y) => x + y, 0); // seconds per unit of text
  const gapAfter = (j) => (j < S - 1 ? segs[j + 1][0] - segs[j][1] : 0);
  // cost of line i covering segments a..b (inclusive): relative duration error
  const cost = (i, a, b) => {
    let dur = 0;
    for (let k = a; k <= b; k++) dur += segs[k][1] - segs[k][0];
    const exp = w[i] * rate;
    const err = (dur - exp) / exp;
    return err * err - 0.6 * Math.min(gapAfter(b), 1.5); // reward ending on a long pause
  };
  const INF = 1e18;
  const dp = Array.from({ length: N + 1 }, () => new Array(S + 1).fill(INF));
  const from = Array.from({ length: N + 1 }, () => new Array(S + 1).fill(-1));
  dp[0][0] = 0;
  for (let i = 1; i <= N; i++) {
    for (let j = i; j <= S - (N - i); j++) {
      for (let k = i - 1; k < j; k++) {
        if (dp[i - 1][k] === INF) continue;
        const c = dp[i - 1][k] + cost(i - 1, k, j - 1);
        if (c < dp[i][j]) { dp[i][j] = c; from[i][j] = k; }
      }
    }
  }
  const grouped = [];
  for (let i = N, j = S; i > 0; i--) {
    const k = from[i][j];
    grouped.unshift([segs[k][0], segs[j - 1][1]]);
    j = k;
  }
  segs = grouped;
}

lines.forEach((l, i) => {
  l.start = +segs[i][0].toFixed(3);
  l.end = +segs[i][1].toFixed(3);
});
lesson.voiceover = file;
writeLesson(slug, lesson);
console.log(`Re-timed ${lines.length} lines to ${file} (${dur.toFixed(1)}s, ${sil.length} pauses found).`);
for (const l of lines) console.log(`  ${l.id.padEnd(4)} ${l.start.toFixed(2).padStart(6)} → ${l.end.toFixed(2).padStart(6)}  ${l.text.slice(0, 60)}`);
