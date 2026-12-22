import { Easing } from 'remotion';
import { bodyStartFrame } from '../timeline';
import type { Lesson, Line } from '../types';

// Small, repeatable life signs for characters: everything is a pure function of time,
// so any frame can be rendered on its own.

export const hash = (s: string) => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return ((h >>> 0) % 10000) / 10000; };
const rnd = (seed: number, i: number) => { const x = Math.sin(seed * 127.1 + i * 311.7) * 43758.5453; return x - Math.floor(x); };

/** Seconds since the voice track began, from an absolute video frame. */
export const voiceTime = (absFrame: number, fps: number) => (absFrame - bodyStartFrame(fps)) / fps;

/** 0 open … 1 shut; a blink every 2.4 to 4.8 s, now and then a double one. */
export function blinkAt(t: number, seed: number) {
  const slot = 3.6, i = Math.floor((t + seed * 9) / slot), local = t + seed * 9 - i * slot;
  const at = 0.4 + rnd(seed, i) * 2.6;
  const one = (d: number) => (d < 0 || d > 0.2 ? 0 : Math.sin((d / 0.2) * Math.PI));
  return Math.max(one(local - at), rnd(seed, i + 77) > 0.75 ? one(local - at - 0.27) : 0);
}
/** Eyes drift a little every second or so. */
export const gazeAt = (t: number, seed: number) => (rnd(seed, Math.floor(t / 1.15 + seed * 5) + 13) - 0.5) * 3.4;

/** Average of f over the last `win` seconds: turns a sudden change into a smooth one. */
export const smooth = (f: (t: number) => number, t: number, win: number, n = 9) => { let s = 0; for (let k = 0; k < n; k++) s += f(t - (win * k) / (n - 1)); return s / n; };

export const ease = (x: number) => Easing.inOut(Easing.cubic)(Math.max(0, Math.min(1, x)));

/** The line this character is speaking at time t, if any. */
export const speaking = (lesson: Lesson, who: string, t: number): Line | undefined =>
  lesson.lines.find((l) => t >= l.start - 0.02 && t <= l.end + 0.04 && (l.who === who || (l.chorus && who in l.chorus)));

/** Mouth shape from the voice: how open, how wide. */
export function lipsAt(line: Line | undefined, who: string, t: number) {
  const lip = line && (line.chorus?.[who] ?? line.lip);
  if (!line || !lip) return null;
  const f = (t - line.start) * 30, i = Math.max(0, Math.floor(f)), k = f - i;
  const at = (s: string, j: number) => Number(s[Math.min(s.length - 1, j)] ?? 0);
  return { open: (at(lip.o, i) * (1 - k) + at(lip.o, i + 1) * k) / 9, wide: (at(lip.w, i) * (1 - k) + at(lip.w, i + 1) * k) / 4 - 1 };
}
