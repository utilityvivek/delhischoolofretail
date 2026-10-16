// Mutes non-speech sounds between script lines (throat clears, "hmm",
// breaths) that the TTS sometimes adds where audio tags such as [clear] or
// [curious] sit. Needs word timings from a forced-alignment transcript of the
// take (ElevenLabs creative_transcribe_audio on the speech node; free): tag
// tokens like "[pause]" mark the line breaks, real words mark speech.
//
// For each line break it mutes from the silence after the previous line's
// last word to the voiced run that starts the next line, so speech itself is
// never touched. Run it before `npm run retime`.
//
//   npm run clean-voice -- <slug> <words.json> [voiceover.mp3]

import { execFileSync } from 'node:child_process';
import { readFileSync, renameSync } from 'node:fs';
import { join } from 'node:path';
import { lessonDir } from './lib/lesson.mjs';

const [slug, wordsFile, audioName = 'voiceover.mp3'] = process.argv.slice(2);
if (!slug || !wordsFile) {
  console.error('usage: npm run clean-voice -- <slug> <words.json> [voiceover.mp3]');
  process.exit(1);
}
const audio = join(lessonDir(slug), audioName);
const raw = JSON.parse(readFileSync(wordsFile, 'utf8'));
const words = (Array.isArray(raw) ? raw : raw.words ?? []).filter((w) => w.type !== 'spacing');
const isTag = (t) => /^\[/.test(t) || /\]$/.test(t);

// 20 ms frame levels in dBFS
const RATE = 16000, FR = 320, FRS = FR / RATE;
const pcm = execFileSync('ffmpeg', ['-v', 'error', '-i', audio, '-ac', '1', '-ar', String(RATE), '-f', 's16le', '-'], { maxBuffer: 1 << 28 });
const n = Math.floor(pcm.length / 2 / FR);
const db = new Float64Array(n);
for (let i = 0; i < n; i++) {
  let s = 0;
  for (let j = 0; j < FR; j++) { const v = pcm.readInt16LE((i * FR + j) * 2); s += v * v; }
  db[i] = 20 * Math.log10(Math.sqrt(s / FR) / 32768 + 1e-9);
}
const dur = n * FRS;
const fi = (t) => Math.max(0, Math.min(n - 1, Math.round(t / FRS)));
const SIL = -50; // below this a frame counts as silence

// first silence run of at least `len` seconds starting at or after t
function silenceAfter(t, limit, len) {
  let run = 0;
  for (let i = fi(t); i < fi(limit); i++) {
    run = db[i] < SIL ? run + 1 : 0;
    if (run * FRS >= len) return (i - run + 1) * FRS;
  }
  return null;
}
// start of the voiced run that the word at t belongs to (walks back until a
// silence of at least `len` seconds)
function onsetBefore(t, len) {
  let i = fi(t), run = 0;
  while (i > 0) {
    i--;
    run = db[i] < SIL ? run + 1 : 0;
    if (run * FRS >= len) return (i + run) * FRS;
  }
  return 0;
}

const cuts = [];
for (let k = 0; k < words.length; k++) {
  if (!isTag(words[k].text)) continue;
  // a run of tag tokens = one line break
  let j = k;
  while (j + 1 < words.length && isTag(words[j + 1].text)) j++;
  const prev = words.slice(0, k).reverse().find((w) => !isTag(w.text));
  const next = words.slice(j + 1).find((w) => !isTag(w.text));
  k = j;
  if (!next || next.start >= dur) continue;
  const end = Math.min(onsetBefore(next.start, 0.1), next.start) - 0.02;
  let start = 0;
  if (prev) {
    const s = silenceAfter(prev.start + 0.1, end, 0.25);
    if (s === null) continue; // no clear silence after the previous line: leave it
    start = s + 0.02;
  }
  if (end - start < 0.06) continue;
  let peak = -120;
  for (let i = fi(start); i < fi(end); i++) peak = Math.max(peak, db[i]);
  cuts.push({ start, end, peak });
}

const loud = cuts.filter((c) => c.peak > -45);
for (const c of loud) console.log(`  muted ${c.start.toFixed(2)}–${c.end.toFixed(2)} s (peak ${c.peak.toFixed(0)} dB)`);
if (!cuts.length) { console.log('Nothing to clean.'); process.exit(0); }
const expr = cuts.map((c) => `between(t,${c.start.toFixed(3)},${c.end.toFixed(3)})`).join('+');
const tmp = audio.replace(/\.mp3$/, '.clean.mp3');
execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', audio, '-af', `volume=0:enable='${expr}'`, '-c:a', 'libmp3lame', '-q:a', '2', tmp]);
renameSync(tmp, audio);
console.log(`Cleaned ${slug}/${audioName}: ${cuts.length} line breaks gated, ${loud.length} with audible sound (> -45 dB) removed.`);
