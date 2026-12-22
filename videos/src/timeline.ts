import { INTRO_S, OUTRO_S } from './brand';
import type { Lesson } from './types';

export type Timed = { startF: number; endF: number };

export const bodyStartFrame = (fps: number) => Math.round(INTRO_S * fps);

export function bodySeconds(lesson: Lesson) {
  const last = lesson.lines[lesson.lines.length - 1];
  return (last ? last.end : 5) + (lesson.tail ?? 0.9);
}

export function totalFrames(lesson: Lesson, fps: number) {
  return bodyStartFrame(fps) + Math.round(bodySeconds(lesson) * fps) + Math.round(OUTRO_S * fps);
}

export function lineById(lesson: Lesson, id: string) {
  const l = lesson.lines.find((x) => x.id === id);
  if (!l) throw new Error(`Lesson "${lesson.slug}": no line with id "${id}"`);
  return l;
}

// Absolute frame (from video start) at which a line begins.
export function lineFrame(lesson: Lesson, id: string, fps: number) {
  return bodyStartFrame(fps) + Math.round(lineById(lesson, id).start * fps);
}

// Scene windows in absolute frames. First scene starts at body start.
export function sceneWindows(lesson: Lesson, fps: number): Timed[] {
  const body0 = bodyStartFrame(fps);
  const bodyEnd = body0 + Math.round(bodySeconds(lesson) * fps);
  return lesson.scenes.map((s, i) => {
    const start = (x: typeof s) => lineFrame(lesson, x.from, fps) - Math.round((x.lead ?? 0) * fps);
    const startF = i === 0 ? body0 : start(s);
    const next = lesson.scenes[i + 1];
    const endF = next ? start(next) : bodyEnd;
    return { startF, endF };
  });
}
