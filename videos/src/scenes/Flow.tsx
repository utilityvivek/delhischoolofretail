import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import type { Scene } from '../types';

export const flowDelay = (i: number) => 10 + i * 18;
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

const Arrow: React.FC<{ vertical: boolean; progress: number }> = ({ vertical, progress }) => {
  const len = vertical ? 46 : 74;
  return (
    <div style={{ display: 'grid', placeItems: 'center', flexShrink: 0, width: vertical ? '100%' : len, height: vertical ? len : 'auto' }}>
      <svg width={vertical ? 40 : len} height={vertical ? len : 40} viewBox={vertical ? `0 0 40 ${len}` : `0 0 ${len} 40`}>
        <path
          d={vertical ? `M20 4V${len - 8} M10 ${len - 18}L20 ${len - 6}L30 ${len - 18}` : `M4 20H${len - 8} M${len - 18} 10L${len - 6} 20L${len - 18} 30`}
          stroke={C.ink} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" fill="none"
          pathLength={1} strokeDasharray={1} strokeDashoffset={1 - progress}
        />
      </svg>
    </div>
  );
};

// A short method as numbered cards joined by arrows (Result → Reason →
// Action). Each card lands on its line; the current one turns lime.
export const Flow: React.FC<{ scene: Extract<Scene, { type: 'flow' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const starts = scene.steps.map((s, i) => at(s.at, flowDelay(i)) + Math.round((s.delay ?? 0) * fps));
  const active = starts.reduce((acc, s, i) => (frame >= s ? i : acc), -1);
  const title = spring({ frame, fps, config: SPRING.snappy });

  return (
    <div style={{ width: '100%', fontFamily: FONT, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: R ? 40 : 46 }}>
      {scene.title ? (
        <div style={{ fontSize: R ? 64 : 70, fontWeight: 740, letterSpacing: '-0.035em', lineHeight: 1.05, textAlign: 'center', opacity: title, transform: `translateY(${(1 - title) * 20}px)` }}>
          {scene.title}
        </div>
      ) : null}
      <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: 'stretch', justifyContent: 'center', width: '100%' }}>
        {scene.steps.map((s, i) => {
          const p = spring({ frame: frame - starts[i], fps, config: SPRING.pop });
          const on = i === active;
          return (
            <React.Fragment key={i}>
              {i > 0 ? <Arrow vertical={R} progress={interpolate(frame - starts[i], [0, 12], [0, 1], clamp)} /> : null}
              <div
                style={{
                  flex: R ? '0 0 auto' : '1 1 0', maxWidth: R ? 'none' : 480, borderRadius: 32,
                  background: on ? C.lime : C.surface, border: `2px solid ${on ? C.lime : C.borderStrong}`,
                  padding: R ? '26px 32px' : '34px 34px 38px', display: 'flex', flexDirection: R ? 'row' : 'column',
                  gap: R ? 28 : 20, alignItems: R ? 'center' : 'flex-start',
                  opacity: frame >= starts[i] ? Math.min(1, p * 2) : 0,
                  transform: `translateY(${(1 - p) * 40}px) scale(${0.9 + 0.1 * Math.min(1, p)})`,
                  boxShadow: on ? '0 40px 70px -40px rgba(21,23,28,0.45)' : 'none',
                }}
              >
                <div style={{ width: R ? 90 : 84, height: R ? 90 : 84, borderRadius: '50%', background: C.ink, color: C.lime, display: 'grid', placeItems: 'center', fontSize: R ? 46 : 42, fontWeight: 780, flexShrink: 0 }}>
                  {i + 1}
                </div>
                <div>
                  <div style={{ fontSize: R ? 52 : 54, fontWeight: 760, letterSpacing: '-0.03em', lineHeight: 1.05 }}>{s.title}</div>
                  <div style={{ fontSize: 34, fontWeight: 560, color: on ? C.ink : C.inkSoft, lineHeight: 1.22, marginTop: 10 }}>{s.text}</div>
                </div>
              </div>
            </React.Fragment>
          );
        })}
      </div>
    </div>
  );
};
