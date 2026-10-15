import React from 'react';
import { interpolate, spring } from 'remotion';
import { FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { PriceTag } from '../components/PriceTag';
import { KineticText } from '../components/KineticText';
import type { Scene } from '../types';

// One-line recap on a price tag, so the takeaway looks like the site.
export const Recap: React.FC<{ scene: Extract<Scene, { type: 'recap' }> }> = ({ scene }) => {
  const { frame, fps } = useScene();
  const L = useLayout();
  const p = spring({ frame: frame - 2, fps, config: SPRING.pop });
  const head = spring({ frame: frame - 8, fps, config: SPRING.snappy });
  const s = L.isReel ? 1.2 : 1.15;
  return (
    <div style={{ transform: `scale(${interpolate(p, [0, 1], [0.85, 1])}) rotate(${interpolate(p, [0, 1], [4, 0])}deg)`, opacity: Math.min(1, p * 2) }}>
      <PriceTag head={scene.head} width={L.isReel ? 860 : 1180} scale={s} headProgress={head}>
        <div style={{ padding: `${34 * s}px ${40 * s}px ${40 * s}px`, fontFamily: FONT }}>
          <KineticText text={scene.text} highlight={scene.highlight} size={(L.isReel ? 64 : 68) * s} delay={10} stagger={2} lineHeight={1.12} />
        </div>
      </PriceTag>
    </div>
  );
};
