import React from 'react';
import { AbsoluteFill } from 'remotion';
import { SceneProvider } from './context';
import { Illustration, type Visual } from './illustrations/Illustration';
import type { Lesson } from './types';

// Course hero image (a still): a full-bleed store scene for the course page
// header (1600×600, the site darkens it and puts the title on the left) and
// the course card (centre-cropped to 16:9). No text in the image: keep the
// people in the centre-right so both crops work.
export type CourseHeroProps = { visual: Visual };

const EMPTY: Lesson = { slug: 'hero', title: '', course: '', voiceover: null, lines: [], scenes: [] };

export const CourseHero: React.FC<CourseHeroProps> = ({ visual }) => (
  <AbsoluteFill>
    <SceneProvider value={{ lesson: EMPTY, startF: 0, endF: 1 }}>
      <Illustration visual={visual} width={1600} height={600} bare />
    </SceneProvider>
  </AbsoluteFill>
);
