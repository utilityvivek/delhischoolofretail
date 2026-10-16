import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import type { Scene } from '../types';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// Two columns (e.g. customer need ↔ benefit). The right column is shown in a
// shuffled order; on each pair's cue a line draws from the left card to its
// match, which turns lime.
export const Match: React.FC<{ scene: Extract<Scene, { type: 'match' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const n = scene.pairs.length;
  const order = scene.order ?? scene.pairs.map((_, i) => i); // right-column slot for each pair
  const W = R ? 940 : 1500;
  const colW = R ? 380 : 560;
  const rowH = R ? 150 : 140;
  const H = n * rowH;
  const enter = spring({ frame, fps, config: SPRING.soft });
  const cue = (p: (typeof scene.pairs)[number], i: number) => at(p.at, 30 + i * 40) + Math.round((p.delay ?? 0) * fps);
  const y = (slot: number) => slot * rowH + rowH / 2;
  const fs = R ? 32 : 36;

  const card = (text: string, x: number, slot: number, on: boolean, left: boolean) => (
    <div
      style={{
        position: 'absolute', left: x, top: slot * rowH + 10, width: colW, height: rowH - 20, borderRadius: 24,
        background: on ? (left ? C.surface : C.lime) : left ? C.surface : C.sunken, border: `2px solid ${on ? C.ink : C.borderStrong}`,
        display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', padding: '0 22px',
        fontSize: fs, fontWeight: on ? 720 : 620, letterSpacing: '-0.02em', lineHeight: 1.15, color: on || left ? C.ink : C.inkSoft,
      }}
    >
      {text}
    </div>
  );

  return (
    <div style={{ width: W, fontFamily: FONT, opacity: enter, transform: `translateY(${(1 - enter) * 30}px)` }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 16 }}>
        {[scene.leftHead, scene.rightHead].map((h, k) => (
          <div key={k} style={{ width: colW, textAlign: 'center', fontSize: R ? 32 : 34, fontWeight: 780, letterSpacing: '0.04em', textTransform: 'uppercase', color: k ? C.ink : C.inkSoft }}>{h}</div>
        ))}
      </div>
      <div style={{ position: 'relative', height: H }}>
        <svg width={W} height={H} style={{ position: 'absolute', inset: 0 }}>
          {scene.pairs.map((p, i) => {
            const t = interpolate(frame - cue(p, i), [0, 14], [0, 1], clamp);
            const x1 = colW, y1 = y(i), x2 = W - colW, y2 = y(order[i]);
            return (
              <path key={i} d={`M${x1} ${y1} C${(x1 + x2) / 2} ${y1} ${(x1 + x2) / 2} ${y2} ${x2} ${y2}`} stroke={C.ink} strokeWidth={5} fill="none" strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - t} />
            );
          })}
        </svg>
        {scene.pairs.map((p, i) => {
          const on = frame >= cue(p, i);
          const pop = spring({ frame: frame - cue(p, i) - 10, fps, config: SPRING.pop });
          return (
            <React.Fragment key={i}>
              {card(p.left, 0, i, on, true)}
              <div style={{ transform: on ? `scale(${1 + 0.04 * Math.sin(Math.min(1, pop) * Math.PI)})` : undefined }}>{card(p.right, W - colW, order[i], on && pop > 0.2, false)}</div>
            </React.Fragment>
          );
        })}
      </div>
    </div>
  );
};
