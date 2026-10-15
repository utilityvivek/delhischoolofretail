import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Price, PriceTag, TagFoot } from '../components/PriceTag';
import type { Scene } from '../types';

// The lesson's key idea, presented as a shelf price tag that pops in.
export const TagScene: React.FC<{ scene: Extract<Scene, { type: 'tag' }> }> = ({ scene }) => {
  const { frame, fps } = useScene();
  const L = useLayout();
  const p = spring({ frame: frame - 3, fps, config: SPRING.pop });
  const head = spring({ frame: frame - 10, fps, config: SPRING.snappy });
  const s = L.isReel ? 1.2 : 1.15;
  return (
    <div style={{ transform: `scale(${interpolate(p, [0, 1], [0.82, 1])}) rotate(${interpolate(p, [0, 1], [-5, 0])}deg)`, opacity: Math.min(1, p * 2) }}>
      <PriceTag head={scene.head} width={L.isReel ? 820 : 1040} scale={s} headProgress={head}>
        <div style={{ padding: `${30 * s}px ${36 * s}px`, fontFamily: FONT }}>
          <div style={{ fontSize: 60 * s, fontWeight: 720, letterSpacing: '-0.035em', lineHeight: 1.08 }}>{scene.title}</div>
          <TagFoot scale={s}>
            <span style={{ display: 'inline-flex', alignItems: 'baseline', gap: 10 * s }}>
              <Price value={scene.price} size={96 * s} currency="" />
              {scene.unit ? <span style={{ fontSize: 40 * s, fontWeight: 650 }}>{scene.unit}</span> : null}
            </span>
            {scene.meta ? (
              <span style={{ fontSize: 26 * s, color: C.muted, textAlign: 'right', lineHeight: 1.3, maxWidth: 360 * s }}>{scene.meta}</span>
            ) : null}
          </TagFoot>
        </div>
      </PriceTag>
    </div>
  );
};
