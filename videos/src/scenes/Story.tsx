import React from 'react';
import { useLayout } from '../context';
import { Illustration } from '../illustrations/Illustration';
import type { Scene } from '../types';

// A full-stage illustrated moment from the store floor.
export const Story: React.FC<{ scene: Extract<Scene, { type: 'story' }> }> = ({ scene }) => {
  const L = useLayout();
  return <Illustration visual={scene.visual} width={L.isReel ? 940 : 1560} height={L.isReel ? 940 : 650} />;
};
