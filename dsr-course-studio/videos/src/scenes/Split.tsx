import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import { Illustration } from '../illustrations/Illustration';
import type { Scene } from '../types';
import { RED } from './Report';

// The same store moment played two ways, side by side (stacked on reels).
// The right panel slides in on its line; at `verdict` the better one gets a
// tick and the other dims.
export const Split: React.FC<{ scene: Extract<Scene, { type: 'split' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const rightF = at(scene.right.at, 30) + Math.round((scene.right.delay ?? 0) * fps);
  const verdictF = scene.verdict ? at(scene.verdict.at, 0) + Math.round((scene.verdict.delay ?? 0) * fps) : Infinity;
  const vp = spring({ frame: Number.isFinite(verdictF) ? frame - verdictF : -1, fps, config: SPRING.pop });
  const W = R ? 940 : 790;
  const H = R ? 400 : 540;

  const panel = (side: 'left' | 'right') => {
    const d = scene[side];
    const start = side === 'left' ? 0 : rightF;
    const p = spring({ frame: frame - start, fps, config: SPRING.soft });
    const win = scene.verdict?.side === side;
    const lose = scene.verdict && !win;
    const dim = lose ? interpolate(vp, [0, 1], [1, 0.45]) : 1;
    return (
      <div style={{ position: 'relative', width: W, flexShrink: 0, opacity: (frame >= start ? Math.min(1, p * 2) : 0) * dim, transform: `translateX(${(1 - p) * (side === 'left' ? -60 : 60)}px) scale(${win ? 1 + 0.03 * vp : 1})` }}>
        <Illustration visual={d.visual} width={W} height={H} delay={0} />
        <div style={{ position: 'absolute', left: 18, top: 18, display: 'flex', alignItems: 'center', gap: 10, background: C.ink, color: C.surface, borderRadius: 999, padding: '8px 20px', fontFamily: FONT, fontSize: R ? 30 : 28, fontWeight: 720 }}>
          <span style={{ width: 14, height: 14, borderRadius: '50%', background: d.tone === 'bad' ? RED : C.lime }} />
          {d.label}
        </div>
        {win ? (
          <div style={{ position: 'absolute', right: 18, top: 18, display: 'flex', alignItems: 'center', gap: 10, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '6px 20px 6px 8px', fontFamily: FONT, fontSize: R ? 32 : 30, fontWeight: 780, opacity: Math.min(1, vp * 2), transform: `scale(${interpolate(vp, [0, 1], [0.6, 1])})` }}>
            <span style={{ width: 40, height: 40, borderRadius: '50%', background: C.ink, display: 'grid', placeItems: 'center' }}>
              <Icon name="check" size={28} color={C.lime} strokeWidth={2.8} progress={vp} />
            </span>
            {scene.verdict?.text}
          </div>
        ) : null}
      </div>
    );
  };

  return (
    <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 30 : 50, alignItems: 'center', justifyContent: 'center', width: '100%' }}>
      {panel('left')}
      {panel('right')}
    </div>
  );
};
