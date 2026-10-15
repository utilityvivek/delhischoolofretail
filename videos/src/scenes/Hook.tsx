import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { KineticText } from '../components/KineticText';
import { Illustration } from '../illustrations/Illustration';
import type { Scene } from '../types';

export const Hook: React.FC<{ scene: Extract<Scene, { type: 'hook' }> }> = ({ scene }) => {
  const { frame, fps } = useScene();
  const L = useLayout();
  const k = spring({ frame: frame - 2, fps, config: SPRING.snappy });
  const v = scene.visual;
  const text = (
    <div style={{ width: v ? (L.isReel ? '100%' : 860) : '100%', display: 'flex', flexDirection: 'column', gap: 30, flexShrink: 0 }}>
      {scene.kicker ? (
        <div
          style={{
            alignSelf: 'flex-start', fontFamily: FONT, fontSize: L.isReel ? 38 : 34, fontWeight: 600,
            color: C.ink, background: C.sunken, borderRadius: 999, padding: '10px 26px',
            opacity: k, transform: `translateX(${interpolate(k, [0, 1], [-30, 0])}px)`,
          }}
        >
          {scene.kicker}
        </div>
      ) : null}
      <KineticText text={scene.text} highlight={scene.highlight} size={v ? (L.isReel ? 96 : 104) : L.isReel ? 118 : 128} delay={5} stagger={3} />
    </div>
  );
  if (!v) return text;
  return (
    <div style={{ width: '100%', display: 'flex', flexDirection: L.isReel ? 'column' : 'row', alignItems: L.isReel ? 'flex-start' : 'center', gap: L.isReel ? 44 : 60 }}>
      {text}
      <Illustration visual={v} width={L.isReel ? 940 : 720} height={L.isReel ? 560 : 620} delay={8} />
    </div>
  );
};
