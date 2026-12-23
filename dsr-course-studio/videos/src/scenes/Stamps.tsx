import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import type { Scene } from '../types';
import { RED } from './Report';

export const STAMP_DELAY = 0.9; // seconds after a card lands before it is stamped
export const stampDelay = (i: number) => 10 + i * 30;

// Mistakes to avoid: each card lands on its line and a red rubber stamp
// ("NAHI") slams onto it a moment later.
export const Stamps: React.FC<{ scene: Extract<Scene, { type: 'stamps' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const starts = scene.items.map((it, i) => at(it.at, stampDelay(i)) + Math.round((it.delay ?? 0) * fps));
  const title = spring({ frame, fps, config: SPRING.snappy });

  return (
    <div style={{ width: R ? 940 : 1560, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: R ? 26 : 34 }}>
      {scene.title ? <div style={{ fontSize: R ? 60 : 68, fontWeight: 740, letterSpacing: '-0.035em', textAlign: R ? 'left' : 'center', opacity: title, transform: `translateY(${(1 - title) * 20}px)` }}>{scene.title}</div> : null}
      <div style={{ display: 'grid', gridTemplateColumns: R ? '1fr' : '1fr 1fr', gap: R ? 18 : 26 }}>
        {scene.items.map((it, i) => {
          const p = spring({ frame: frame - starts[i], fps, config: SPRING.snappy });
          const sF = starts[i] + Math.round(STAMP_DELAY * fps);
          const sp = spring({ frame: frame - sF, fps, config: { damping: 12, stiffness: 260, mass: 0.6 } });
          const stamped = frame >= sF;
          return (
            <div
              key={i}
              style={{
                position: 'relative', background: C.surface, border: `2px solid ${C.borderStrong}`, borderRadius: 26,
                padding: R ? '24px 180px 24px 28px' : '30px 210px 30px 34px', minHeight: R ? 0 : 150, display: 'flex', alignItems: 'center',
                fontSize: R ? 36 : 40, fontWeight: 650, letterSpacing: '-0.02em', lineHeight: 1.18, color: stamped ? C.inkSoft : C.ink,
                opacity: frame >= starts[i] ? Math.min(1, p * 1.6) : 0, transform: `translateY(${(1 - p) * 26}px) ${stamped ? `translateX(${Math.sin(Math.min(1, (frame - sF) / 6) * Math.PI) * 4}px)` : ''}`,
              }}
            >
              {it.text}
              {stamped ? (
                <div
                  style={{
                    position: 'absolute', right: R ? 18 : 24, top: '50%', border: `5px solid ${RED}`, color: RED, borderRadius: 14,
                    padding: '4px 16px', fontSize: R ? 40 : 46, fontWeight: 850, letterSpacing: '0.08em',
                    transform: `translateY(-50%) rotate(-12deg) scale(${interpolate(sp, [0, 1], [2.2, 1])})`, opacity: Math.min(1, sp * 1.5) * 0.92,
                  }}
                >
                  {scene.stamp ?? 'NAHI'}
                </div>
              ) : null}
            </div>
          );
        })}
      </div>
    </div>
  );
};
