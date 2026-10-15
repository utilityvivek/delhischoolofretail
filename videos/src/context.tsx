import React, { createContext, useContext } from 'react';
import { useCurrentFrame, useVideoConfig } from 'remotion';
import type { Lesson } from './types';
import { lineFrame } from './timeline';

type Ctx = { lesson: Lesson; startF: number; endF: number };
const SceneContext = createContext<Ctx | null>(null);
export const SceneProvider = SceneContext.Provider;

export function useScene() {
  const ctx = useContext(SceneContext);
  if (!ctx) throw new Error('useScene() outside a scene');
  const { fps } = useVideoConfig();
  const frame = useCurrentFrame(); // local to the scene's <Sequence>
  // Local frame at which a given script line starts (for "at": "l4" cues).
  const at = (lineId: string | undefined, fallback: number) =>
    lineId ? lineFrame(ctx.lesson, lineId, fps) - ctx.startF : fallback;
  return { ...ctx, frame, fps, duration: ctx.endF - ctx.startF, at };
}

// Layout: one composition, two aspect ratios. Scenes read this and stack
// vertically on reels, side by side on landscape.
export function useLayout() {
  const { width, height } = useVideoConfig();
  const isReel = height > width;
  return isReel
    ? {
        isReel, width, height,
        // Instagram/Shorts cover roughly the top 220px and bottom 380px with UI
        header: { x: 80, y: 150 },
        progressY: 250,
        stage: { x: 70, y: 300, w: 940, h: 960 },
        captionsY: 1300, // top of the caption block
        captionMaxChars: 24,
        captionFont: 58,
      }
    : {
        isReel, width, height,
        header: { x: 96, y: 64 },
        progressY: height - 10,
        stage: { x: 140, y: 150, w: 1640, h: 650 },
        captionsY: 850,
        captionMaxChars: 46,
        captionFont: 50,
      };
}
