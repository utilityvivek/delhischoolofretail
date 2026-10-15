// Generates the voiceover with Sarvam AI Bulbul, one script line at a time,
// then stitches the lines with natural pauses. Because we place every line
// ourselves, caption timings come out exact; no alignment step needed.
//
//   SARVAM_API_KEY=... npm run voice -- <slug>
//
// The key is read from the environment only. Never commit it or paste it
// into chat. Per-line audio is cached by content hash in
// public/lessons/<slug>/.voice-cache/, so editing one line re-generates
// only that line.
//
// Voice settings live in lesson.json:
//   "voice": { "provider": "sarvam", "model": "bulbul:v3", "speaker": "shubh",
//              "language": "hi-IN", "pace": 1.0, "temperature": 0.7,
//              "gap": 0.35 }
// and each line can override:
//   { "id": "l3", "text": "caption text", "say": "what Bulbul should read",
//     "pace": 0.9, "pauseBefore": 0.6 }

import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { lessonDir, readLesson, writeLesson } from './lib/lesson.mjs';
import { readWav, writeWav, trimSilence } from './lib/wav.mjs';

const slug = process.argv[2];
if (!slug) {
  console.error('usage: npm run voice -- <slug>');
  process.exit(1);
}
const key = process.env.SARVAM_API_KEY;
if (!key) {
  console.error('SARVAM_API_KEY is not set. Add it as an environment variable or secret (see README).');
  process.exit(1);
}

const lesson = readLesson(slug);
const v = {
  model: 'bulbul:v3', speaker: 'shubh', language: 'hi-IN', pace: 1.0, temperature: 0.7, gap: 0.35,
  sampleRate: 24000, endpoint: 'https://api.sarvam.ai/text-to-speech',
  ...(lesson.voice ?? {}),
};
const cacheDir = join(lessonDir(slug), '.voice-cache');
mkdirSync(cacheDir, { recursive: true });

async function synth(text, pace) {
  const body = {
    text,
    target_language_code: v.language,
    speaker: v.speaker,
    model: v.model,
    pace,
    speech_sample_rate: v.sampleRate,
  };
  // v3 takes temperature; v2 takes pitch/loudness instead
  if (v.model.startsWith('bulbul:v3')) body.temperature = v.temperature;
  else Object.assign(body, { pitch: v.pitch ?? 0, loudness: v.loudness ?? 1, enable_preprocessing: true });

  for (let attempt = 1; ; attempt++) {
    const res = await fetch(v.endpoint, {
      method: 'POST',
      headers: { 'content-type': 'application/json', 'api-subscription-key': key },
      body: JSON.stringify(body),
    });
    if (res.ok) {
      const json = await res.json();
      const b64 = json.audios?.[0];
      if (!b64) throw new Error(`Sarvam returned no audio: ${JSON.stringify(json).slice(0, 300)}`);
      return Buffer.from(b64, 'base64');
    }
    const msg = await res.text();
    if ((res.status === 429 || res.status >= 500) && attempt < 4) {
      await new Promise((r) => setTimeout(r, 1000 * 2 ** attempt));
      continue;
    }
    throw new Error(`Sarvam ${res.status}: ${msg.slice(0, 400)}`);
  }
}

const clips = [];
for (const line of lesson.lines) {
  const say = line.say ?? line.text;
  const pace = line.pace ?? v.pace;
  const hash = createHash('sha1').update(JSON.stringify([say, pace, v.model, v.speaker, v.language, v.temperature, v.sampleRate])).digest('hex').slice(0, 12);
  const file = join(cacheDir, `${line.id}-${hash}.wav`);
  if (!existsSync(file)) {
    process.stdout.write(`  ${line.id}: generating… `);
    writeFileSync(file, await synth(say, pace));
    console.log('ok');
  } else {
    console.log(`  ${line.id}: cached`);
  }
  clips.push({ line, wav: trimSilence(readWav(readFileSync(file))) });
}

// Stitch: lead-in, then each line after its pause.
const sr = clips[0].wav.sampleRate;
const lead = 0.15;
let t = lead;
const parts = [];
for (const [i, { line, wav }] of clips.entries()) {
  if (wav.sampleRate !== sr) throw new Error('Mixed sample rates in cache; delete .voice-cache and re-run');
  if (i > 0) t += line.pauseBefore ?? v.gap;
  const dur = wav.samples.length / sr;
  line.start = +t.toFixed(3);
  line.end = +(t + dur).toFixed(3);
  parts.push({ at: Math.round(t * sr), samples: wav.samples });
  t += dur;
}
const out = new Float32Array(Math.round((t + 0.3) * sr));
for (const p of parts) out.set(p.samples, p.at);
writeWav(join(lessonDir(slug), 'voiceover.wav'), out, sr);

lesson.voiceover = 'voiceover.wav';
writeLesson(slug, lesson);
console.log(`voiceover.wav written (${t.toFixed(1)}s), line timings updated in lesson.json`);
