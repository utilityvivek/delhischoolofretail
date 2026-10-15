import { INTRO_S, OUTRO_S } from './brand';
import { bodyStartFrame, lineFrame, sceneWindows } from './timeline';
import type { Lesson } from './types';
import { pointDelay } from './scenes/Points';
import { chatDelay } from './scenes/Chat';
import { COMPARE_GOOD_DELAY } from './scenes/Compare';

export type Cue = { src: string; frame: number; volume: number };

// Places sound effects on the moments the animation already marks:
// whooshes on transitions, pops when a card lands, clicks on list items,
// a soft chime on the recap. Kept low so they never fight the voice.
export function sfxCues(lesson: Lesson, fps: number, totalFrames: number): Cue[] {
  const cues: Cue[] = [];
  const add = (src: string, frame: number, volume: number) => cues.push({ src: `sfx-cc0/${src}.ogg`, frame: Math.max(0, Math.round(frame)), volume });
  const at = (id: string | undefined, startF: number, fallback: number) => (id ? lineFrame(lesson, id, fps) : startF + fallback);

  // intro: rail + drop, tag lands
  add('whoosh-soft', 1, 0.35);
  add('pop', 15, 0.5);
  add('whoosh', bodyStartFrame(fps) - 8, 0.4);

  const wins = sceneWindows(lesson, fps);
  lesson.scenes.forEach((s, i) => {
    const { startF, endF } = wins[i];
    if (i > 0) add('whoosh-soft', startF - 5, 0.32);
    switch (s.type) {
      case 'hook':
        if (s.highlight) add('pop-high', startF + 5 + s.text.split(/\s+/).length * 3 + 6, 0.38);
        break;
      case 'tag':
        add('pop', startF + 8, 0.5);
        break;
      case 'bigNumber': {
        add('pop', startF + 6, 0.45);
        const n = parseInt(s.value, 10);
        if (s.countdown && Number.isFinite(n) && n <= 20) {
          const countFrames = Math.max(fps * 1.5, endF - startF - 20);
          for (let k = 1; k <= n; k++) add('tick', startF + 8 + (countFrames * k) / n - countFrames / n, 0.22);
        }
        break;
      }
      case 'points':
        s.items.forEach((it, j) => add('click', at(it.at, startF, pointDelay(j)) + 2, 0.45));
        break;
      case 'chat':
        s.messages.forEach((m, j) => add('pop-high', at(m.at, startF, chatDelay(j)) + 3, 0.34));
        break;
      case 'compare':
        add('pop', at(s.good.at, startF, COMPARE_GOOD_DELAY) + 4, 0.48);
        break;
      case 'recap':
        add('chime', startF + 4, 0.32);
        break;
    }
    // speech bubbles inside illustrations get a soft pop
    const visual = 'visual' in s ? s.visual : undefined;
    visual?.beats.forEach((b) => {
      if (b.bubble) add('pop-high', at(b.at, startF, 0) + Math.round((b.delay ?? 0) * fps) + 2, 0.3);
    });
  });

  const outro0 = totalFrames - Math.round(OUTRO_S * fps);
  add('whoosh', outro0 - 4, 0.38);
  add('pop', outro0 + 15, 0.45);
  return cues;
}

// Music bed level for a frame: fades in under the intro, ducks under the
// voice (fast attack, slow release), and fades out at the end.
export function musicVolume(lesson: Lesson, fps: number, totalFrames: number) {
  const base = lesson.musicVolume ?? 0.16;
  const body0 = bodyStartFrame(fps);
  const spans = lesson.voiceover
    ? lesson.lines.map((l) => [body0 + l.start * fps, body0 + l.end * fps] as const)
    : [];
  const attack = 0.15 * fps, release = 0.5 * fps;
  return (f: number) => {
    let duck = 0;
    for (const [a, b] of spans) {
      let d = 0;
      if (f >= a && f <= b) d = 1;
      else if (f < a && f > a - attack) d = 1 - (a - f) / attack;
      else if (f > b && f < b + release) d = 1 - (f - b) / release;
      duck = Math.max(duck, d);
    }
    const fadeIn = Math.min(1, f / (INTRO_S * fps * 0.3));
    const fadeOut = Math.min(1, (totalFrames - f) / (fps * 1.2));
    // intro/outro sit a bit louder, like a sting
    const sting = f < body0 || f > totalFrames - OUTRO_S * fps ? 1.6 : 1;
    return base * sting * (1 - 0.68 * duck) * fadeIn * Math.max(0, fadeOut);
  };
}
