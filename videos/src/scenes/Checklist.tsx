import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Illustration } from '../illustrations/Illustration';
import type { Scene } from '../types';

export const checkDelay = (i: number) => 10 + i * 20;
export const CHECK_TICK = 12; // frames after an item lands before it is ticked
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// A plan on a clipboard. Each item lands on its line and gets ticked a
// moment later. Optional illustration beside it (above it on reels).
export const Checklist: React.FC<{ scene: Extract<Scene, { type: 'checklist' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const v = scene.visual;
  const starts = scene.items.map((it, i) => at(it.at, checkDelay(i)) + Math.round((it.delay ?? 0) * fps));
  const board = spring({ frame, fps, config: SPRING.soft });
  const box = R ? 58 : 56;

  const clipboard = (
    <div
      style={{
        position: 'relative', width: v ? (R ? 940 : 820) : R ? 940 : 1100, paddingTop: 34, flexShrink: 0, fontFamily: FONT,
        opacity: Math.min(1, board * 2), transform: `translateY(${(1 - board) * 40}px) rotate(${interpolate(board, [0, 1], [-2, 0])}deg)`,
      }}
    >
      <div style={{ position: 'absolute', left: '50%', top: 0, transform: 'translateX(-50%)', width: 220, height: 68, borderRadius: 18, background: C.ink, zIndex: 1, display: 'grid', placeItems: 'center' }}>
        <div style={{ width: 90, height: 14, borderRadius: 7, background: C.lime }} />
      </div>
      <div style={{ background: C.surface, border: `2px solid ${C.borderStrong}`, borderRadius: 30, padding: R ? '60px 44px 40px' : '58px 48px 42px', boxShadow: '0 50px 90px -50px rgba(21,23,28,0.45)' }}>
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 20, flexWrap: 'wrap' }}>
          <div style={{ fontSize: R ? 56 : 56, fontWeight: 760, letterSpacing: '-0.035em' }}>{scene.title}</div>
          {scene.badge ? (
            <div style={{ background: C.lime, borderRadius: 999, padding: '8px 22px', fontSize: R ? 30 : 28, fontWeight: 720 }}>{scene.badge}</div>
          ) : null}
        </div>
        <div style={{ marginTop: R ? 30 : 30, display: 'flex', flexDirection: 'column', gap: R ? 26 : 24 }}>
          {scene.items.map((it, i) => {
            const p = spring({ frame: frame - starts[i], fps, config: SPRING.snappy });
            const tick = interpolate(frame - starts[i], [CHECK_TICK, CHECK_TICK + 10], [0, 1], clamp);
            return (
              <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 24, opacity: frame >= starts[i] ? Math.min(1, p * 1.6) : 0, transform: `translateX(${(1 - p) * -30}px)` }}>
                <div style={{ width: box, height: box, borderRadius: 16, border: `3px solid ${C.ink}`, background: tick > 0 ? C.lime : C.surface, flexShrink: 0, display: 'grid', placeItems: 'center' }}>
                  <svg width={box * 0.62} height={box * 0.62} viewBox="0 0 24 24">
                    <path d="M4.5 12.5l5 5L19.5 7" stroke={C.ink} strokeWidth={3.2} fill="none" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - tick} />
                  </svg>
                </div>
                <div style={{ fontSize: R ? 42 : 40, fontWeight: 650, letterSpacing: '-0.02em', lineHeight: 1.15 }}>{it.text}</div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
  if (!v) return clipboard;
  return (
    <div style={{ width: '100%', display: 'flex', flexDirection: R ? 'column-reverse' : 'row', alignItems: 'center', gap: R ? 36 : 60 }}>
      {clipboard}
      <Illustration visual={v} width={R ? 940 : 740} height={R ? 340 : 600} delay={4} />
    </div>
  );
};
