import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

export const COMPARE_GOOD_DELAY = 30;

// "Aisa nahi / Aisa karo". The wrong way dims and strikes through when
// the right way arrives.
export const Compare: React.FC<{ scene: Extract<Scene, { type: 'compare' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const goodAt = at(scene.good.at, COMPARE_GOOD_DELAY);
  const pb = spring({ frame: frame - 2, fps, config: SPRING.snappy });
  const pg = spring({ frame: frame - goodAt, fps, config: SPRING.pop });
  const strike = interpolate(frame - goodAt, [4, 16], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const size = L.isReel ? 52 : 50;

  const card = (kind: 'bad' | 'good', p: number) => {
    const good = kind === 'good';
    const d = good ? scene.good : scene.bad;
    return (
      <div
        style={{
          flex: 1, background: C.surface, borderRadius: 30, border: `2px solid ${good ? C.ink : C.borderStrong}`,
          padding: L.isReel ? '34px 38px' : '40px 44px', display: 'flex', flexDirection: 'column', gap: 22,
          opacity: good ? Math.min(1, p * 2) : interpolate(strike, [0, 1], [1, 0.55]) * Math.min(1, p * 2),
          transform: `translateY(${interpolate(p, [0, 1], [40, 0])}px) scale(${good ? interpolate(p, [0, 1], [0.92, 1]) : 1})`,
          boxShadow: good ? '0 40px 80px -40px rgba(21,23,28,0.35)' : 'none',
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
          <div style={{ width: 64, height: 64, borderRadius: 20, display: 'grid', placeItems: 'center', background: good ? C.lime : C.sunken }}>
            <Icon name={good ? 'check' : 'cross'} size={40} strokeWidth={2.4} progress={good ? interpolate(frame - goodAt, [2, 14], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }) : 1} />
          </div>
          <div style={{ fontSize: size * 0.68, fontWeight: 700, color: good ? C.ink : C.muted }}>{d.label}</div>
        </div>
        <div style={{ position: 'relative', fontSize: size, fontWeight: 650, letterSpacing: '-0.025em', lineHeight: 1.16, color: good ? C.ink : C.inkSoft }}>
          {d.text}
          {!good ? (
            <div style={{ position: 'absolute', left: 0, top: '50%', height: 4, width: `${strike * 100}%`, background: C.inkSoft, borderRadius: 2 }} />
          ) : null}
        </div>
      </div>
    );
  };

  return (
    <div style={{ width: '100%', display: 'flex', flexDirection: L.isReel ? 'column' : 'row', gap: L.isReel ? 30 : 44, alignItems: 'stretch', fontFamily: FONT }}>
      {card('bad', pb)}
      {card('good', pg)}
    </div>
  );
};
