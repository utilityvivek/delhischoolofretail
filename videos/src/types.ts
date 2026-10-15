import type { IconName } from './components/Icon';
import type { Visual } from './illustrations/Illustration';

// A spoken line of the script. Times are seconds from the start of the
// voiceover file (the lesson body starts right after the branded intro).
export type Line = {
  id: string;
  text: string; // exactly what is said; used for captions
  start: number;
  end: number;
};

type SceneBase = {
  // the line id this scene starts on; it runs until the next scene starts
  from: string;
};

export type Scene = SceneBase &
  (
    | { type: 'hook'; text: string; highlight?: string; kicker?: string; visual?: Visual }
    | { type: 'story'; visual: Visual }
    | { type: 'tag'; head: string; title: string; price: string; unit?: string; meta?: string }
    | { type: 'bigNumber'; value: string; unit: string; caption?: string; icon?: IconName; countdown?: boolean }
    | { type: 'points'; title?: string; items: { icon: IconName; text: string; at?: string }[]; visual?: Visual }
    | {
        type: 'chat';
        setting: string;
        messages: { who: 'customer' | 'staff'; text: string; at?: string; name?: string }[];
      }
    | {
        type: 'compare';
        bad: { label: string; text: string };
        good: { label: string; text: string; at?: string };
      }
    | { type: 'recap'; head: string; text: string; highlight?: string }
  );

export type Lesson = {
  slug: string;
  title: string; // shown in the intro tag
  course: string; // tag header, e.g. "Customer handling"
  lessonLabel?: string; // e.g. "Micro-lesson 1"
  voiceover: string | null; // file inside public/lessons/<slug>/, or null for silent timing
  music?: string; // file inside public/, default music/bed-warm.wav
  musicVolume?: number; // bed level when nobody is speaking (0..1)
  tail?: number; // seconds to hold after the last line before the outro
  brand?: 'tag' | 'reveal' | 'minimal'; // intro/outro style, default 'reveal'
  header?: 'brand' | 'chip' | 'rail' | 'minimal' | 'none'; // default 'brand'
  lines: Line[];
  scenes: Scene[];
};
