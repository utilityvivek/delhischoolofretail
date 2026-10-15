// Synthesises every sound effect and the music bed from scratch, so the
// pipeline has no third-party audio and no licensing questions.
// Output: public/sfx/*.wav and public/music/*.wav (44.1 kHz, 16-bit).
//
//   npm run sfx
//
// Everything is deterministic (seeded noise), so re-running gives
// byte-identical files.

import { mkdirSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const SR = 44100;
const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..', 'public');

// ---------- helpers

let seed = 1234567;
const rnd = () => {
  // mulberry32
  seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
  let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};
const noise = () => rnd() * 2 - 1;

const buf = (seconds) => new Float32Array(Math.round(seconds * SR));

// One-pole low-pass / high-pass with per-sample cutoff
function lowpass(x, cutoffAt) {
  const y = new Float32Array(x.length);
  let z = 0;
  for (let i = 0; i < x.length; i++) {
    const fc = typeof cutoffAt === 'function' ? cutoffAt(i / SR) : cutoffAt;
    const a = 1 - Math.exp((-2 * Math.PI * fc) / SR);
    z += a * (x[i] - z);
    y[i] = z;
  }
  return y;
}
function highpass(x, fc) {
  const lp = lowpass(x, fc);
  return x.map((v, i) => v - lp[i]);
}
// State-variable band-pass (resonant), cutoff can move over time
function bandpass(x, cutoffAt, q = 4) {
  const y = new Float32Array(x.length);
  let low = 0, band = 0;
  for (let i = 0; i < x.length; i++) {
    const fc = typeof cutoffAt === 'function' ? cutoffAt(i / SR) : cutoffAt;
    const f = 2 * Math.sin((Math.PI * Math.min(fc, SR / 6)) / SR);
    low += f * band;
    const high = x[i] - low - band / q;
    band += f * high;
    y[i] = band;
  }
  return y;
}

function normalize(x, peak) {
  let m = 0;
  for (const v of x) m = Math.max(m, Math.abs(v));
  if (m === 0) return x;
  return x.map((v) => (v / m) * peak);
}

function fadeEdges(x, inS = 0.002, outS = 0.01) {
  const a = Math.round(inS * SR), b = Math.round(outS * SR);
  for (let i = 0; i < a && i < x.length; i++) x[i] *= i / a;
  for (let i = 0; i < b && i < x.length; i++) x[x.length - 1 - i] *= i / b;
  return x;
}

function writeWav(path, left, right = left) {
  const n = left.length, ch = 2;
  const data = Buffer.alloc(n * ch * 2);
  for (let i = 0; i < n; i++) {
    const l = Math.max(-1, Math.min(1, left[i]));
    const r = Math.max(-1, Math.min(1, right[i]));
    data.writeInt16LE(Math.round(l * 32767), i * 4);
    data.writeInt16LE(Math.round(r * 32767), i * 4 + 2);
  }
  const h = Buffer.alloc(44);
  h.write('RIFF', 0); h.writeUInt32LE(36 + data.length, 4); h.write('WAVE', 8);
  h.write('fmt ', 12); h.writeUInt32LE(16, 16); h.writeUInt16LE(1, 20); h.writeUInt16LE(ch, 22);
  h.writeUInt32LE(SR, 24); h.writeUInt32LE(SR * ch * 2, 28); h.writeUInt16LE(ch * 2, 32); h.writeUInt16LE(16, 34);
  h.write('data', 36); h.writeUInt32LE(data.length, 40);
  mkdirSync(dirname(path), { recursive: true });
  writeFileSync(path, Buffer.concat([h, data]));
  console.log('wrote', path.replace(ROOT, 'public'), `${(n / SR).toFixed(2)}s`);
}

// ---------- sound effects

// Air whoosh: band-passed noise whose centre frequency sweeps up then down,
// with a soft bell-shaped envelope. Slight stereo pan across for movement.
function whoosh(dur, fLo, fHi, peak) {
  const n = buf(dur);
  for (let i = 0; i < n.length; i++) n[i] = noise();
  const sweep = (t) => {
    const p = t / dur;
    return fLo + (fHi - fLo) * Math.sin(Math.PI * Math.min(1, p * 1.15));
  };
  let y = bandpass(n, sweep, 1.6);
  y = y.map((v, i) => {
    const p = i / y.length;
    const env = Math.pow(Math.sin(Math.PI * Math.pow(p, 0.8)), 2.2);
    return v * env;
  });
  y = normalize(highpass(y, 120), peak);
  const L = y.map((v, i) => v * (0.75 + 0.25 * (1 - i / y.length)));
  const R = y.map((v, i) => v * (0.75 + 0.25 * (i / y.length)));
  return [fadeEdges(L), fadeEdges(R)];
}

// Pop: a sine with a fast downward pitch drop and a tiny noise transient.
function pop(f0, f1, dur, peak) {
  const y = buf(dur);
  let ph = 0;
  for (let i = 0; i < y.length; i++) {
    const t = i / SR;
    const f = f1 + (f0 - f1) * Math.exp(-t * 60);
    ph += (2 * Math.PI * f) / SR;
    const env = Math.min(1, t / 0.002) * Math.exp(-t * 38);
    y[i] = Math.sin(ph) * env + noise() * Math.exp(-t * 900) * 0.25;
  }
  return fadeEdges(normalize(lowpass(y, 6000), peak));
}

// Click: very short filtered transient, like a soft UI tick.
function click(fc, dur, peak) {
  const y = buf(dur);
  for (let i = 0; i < y.length; i++) {
    const t = i / SR;
    y[i] = (noise() * 0.6 + Math.sin(2 * Math.PI * fc * t)) * Math.exp(-t * 320);
  }
  return fadeEdges(normalize(bandpass(y, fc, 3), peak), 0.0005, 0.004);
}

// Soft chime: two inharmonic partials, used on the recap and outro.
function chime(f, dur, peak) {
  const y = buf(dur);
  const partials = [[1, 1], [2.01, 0.35], [3.98, 0.12], [5.4, 0.05]];
  for (let i = 0; i < y.length; i++) {
    const t = i / SR;
    let s = 0;
    for (const [m, a] of partials) s += a * Math.sin(2 * Math.PI * f * m * t) * Math.exp(-t * (2.2 + m * 0.9));
    y[i] = s * Math.min(1, t / 0.004);
  }
  return fadeEdges(normalize(y, peak), 0.001, 0.05);
}

const sfx = join(ROOT, 'sfx');
writeWav(join(sfx, 'whoosh.wav'), ...whoosh(0.55, 500, 3200, 0.5));
writeWav(join(sfx, 'whoosh-soft.wav'), ...whoosh(0.42, 350, 1800, 0.32));
writeWav(join(sfx, 'pop.wav'), pop(900, 420, 0.16, 0.55));
writeWav(join(sfx, 'pop-high.wav'), pop(1300, 700, 0.13, 0.45));
writeWav(join(sfx, 'click.wav'), click(2600, 0.05, 0.4));
writeWav(join(sfx, 'tick.wav'), click(4200, 0.03, 0.28));
writeWav(join(sfx, 'chime.wav'), chime(880, 1.6, 0.32));

// ---------- music bed
// A warm, unobtrusive loop: soft electric-piano-ish chords, a round bass and
// a quiet plucked arpeggio. 92 BPM, 8 bars, loops seamlessly.

const BPM = 92;
const beat = 60 / BPM;
const bars = 8;
const loopLen = bars * 4 * beat;
const tail = 3; // seconds of reverb-ish tail folded back into the start

const midi = (m) => 440 * Math.pow(2, (m - 69) / 12);
// I – vi – IV – V in D major, two bars each: simple and hopeful.
const progression = [
  [50, [62, 66, 69, 73]], // Dmaj7
  [47, [59, 62, 66, 69]], // Bm7
  [43, [59, 62, 67, 71]], // Gmaj7
  [45, [61, 64, 69, 73]], // A6/9-ish
];

const L = buf(loopLen + tail), R = buf(loopLen + tail);

function addNote(start, dur, freq, amp, kind, pan = 0) {
  const i0 = Math.round(start * SR);
  const len = Math.round((dur + 1.2) * SR);
  const gl = Math.sqrt((1 - pan) / 2), gr = Math.sqrt((1 + pan) / 2);
  for (let k = 0; k < len; k++) {
    const i = i0 + k;
    if (i >= L.length) break;
    const t = k / SR;
    let s, env;
    if (kind === 'pad') {
      // detuned sines with a slow swell, like a soft keys pad
      env = Math.min(1, t / 0.35) * (t < dur ? 1 : Math.exp(-(t - dur) * 3));
      s = Math.sin(2 * Math.PI * freq * t) + 0.5 * Math.sin(2 * Math.PI * freq * 1.003 * t + 1)
        + 0.18 * Math.sin(2 * Math.PI * freq * 2 * t) * Math.exp(-t * 1.5);
    } else if (kind === 'bass') {
      env = Math.min(1, t / 0.02) * Math.exp(-t * 1.1) * (t < dur ? 1 : Math.exp(-(t - dur) * 8));
      s = Math.sin(2 * Math.PI * freq * t) + 0.25 * Math.sin(4 * Math.PI * freq * t);
    } else {
      // pluck: bright attack, quick decay
      env = Math.min(1, t / 0.003) * Math.exp(-t * 5.5);
      s = Math.sin(2 * Math.PI * freq * t) + 0.3 * Math.sin(2 * Math.PI * freq * 3 * t) * Math.exp(-t * 14);
    }
    const v = s * env * amp;
    L[i] += v * gl; R[i] += v * gr;
  }
}

for (let bar = 0; bar < bars; bar++) {
  const [bass, chord] = progression[Math.floor(bar / 2) % progression.length];
  const t0 = bar * 4 * beat;
  if (bar % 2 === 0) {
    chord.forEach((m, j) => addNote(t0, 8 * beat - 0.1, midi(m), 0.07, 'pad', (j - 1.5) * 0.35));
  }
  addNote(t0, 2 * beat, midi(bass), 0.22, 'bass');
  addNote(t0 + 2.5 * beat, 1.5 * beat, midi(bass), 0.14, 'bass');
  // arpeggio on off-beats, gently moving up and down the chord
  const pattern = [2, 3, 1, 2, 3, 2, 1, 0];
  for (let k = 0; k < 8; k++) {
    if ((bar + k) % 3 === 2) continue; // leave space
    addNote(t0 + k * 0.5 * beat, 0.4, midi(chord[pattern[k]] + 12), 0.045, 'pluck', k % 2 ? 0.45 : -0.45);
  }
}

// Fold the tail into the start so the loop point is seamless.
for (let i = 0; i < tail * SR; i++) {
  const j = Math.round(loopLen * SR) + i;
  L[i] += L[j]; R[i] += R[j];
}
let mL = L.slice(0, Math.round(loopLen * SR)), mR = R.slice(0, Math.round(loopLen * SR));
// gentle tone shaping: roll off highs so it sits under a voice
mL = lowpass(mL, 4200); mR = lowpass(mR, 4200);
let peak = 0;
for (let i = 0; i < mL.length; i++) peak = Math.max(peak, Math.abs(mL[i]), Math.abs(mR[i]));
const g = 0.7 / peak;
writeWav(join(ROOT, 'music', 'bed-warm.wav'), mL.map((v) => v * g), mR.map((v) => v * g));
