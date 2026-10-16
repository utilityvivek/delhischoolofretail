import React from 'react';
import { Easing, interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import type { Scene } from '../types';

export const waterfallDelay = (i: number) => 10 + i * 20;
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// A waterfall chart from zero: the starting figure, each small gain stacked
// on the running total, and the new total. Bars grow on their lines; a badge
// (e.g. "+15%") lands on the total.
export const Waterfall: React.FC<{ scene: Extract<Scene, { type: 'waterfall' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const W = R ? 940 : 1300;
  const H = R ? 560 : 400;
  const n = scene.bars.length;
  const slot = W / n;
  const bw = slot * (R ? 0.62 : 0.5);
  let run = 0;
  const geo = scene.bars.map((b) => {
    const from = b.kind === 'step' ? run : 0;
    const to = b.kind === 'step' ? run + b.value : b.value;
    run = b.kind === 'total' ? b.value : to;
    return { from, to };
  });
  const max = Math.max(...geo.map((g) => g.to)) * 1.04;
  const y = (v: number) => H - (v / max) * H;
  const starts = scene.bars.map((b, i) => at(b.at, waterfallDelay(i)));
  const title = spring({ frame, fps, config: SPRING.snappy });
  const badgeF = scene.badge ? at(scene.badge.at, starts[n - 1] + 20) : Infinity;
  const badge = spring({ frame: Number.isFinite(badgeF) ? frame - badgeF : -1, fps, config: SPRING.pop });

  return (
    <div style={{ width: W, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: R ? 40 : 30 }}>
      {scene.title ? (
        <div style={{ fontSize: R ? 62 : 64, fontWeight: 740, letterSpacing: '-0.035em', lineHeight: 1.05, opacity: title, transform: `translateY(${(1 - title) * 20}px)` }}>{scene.title}</div>
      ) : null}
      <div style={{ position: 'relative', width: W, height: H + (R ? 110 : 90), marginTop: R ? 60 : 50 }}>
        <div style={{ position: 'absolute', left: 0, right: 0, top: H, height: 3, background: C.ink }} />
        {scene.bars.map((b, i) => {
          const g = geo[i];
          const t = interpolate(frame - starts[i], [0, 20], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
          const shown = frame >= starts[i];
          const cx = slot * (i + 0.5);
          const top = y(g.from + (g.to - g.from) * t);
          const bottom = y(g.from);
          const step = b.kind === 'step';
          const lp = spring({ frame: frame - starts[i] - 10, fps, config: SPRING.snappy });
          const prev = i > 0 ? geo[i - 1].to : 0;
          return (
            <React.Fragment key={i}>
              {i > 0 && shown ? (
                <div style={{ position: 'absolute', left: slot * (i - 0.5) + bw / 2, width: slot - bw, top: y(prev), borderTop: `3px dashed ${C.mutedSoft}`, opacity: t }} />
              ) : null}
              <div
                style={{
                  position: 'absolute', left: cx - bw / 2, width: bw, top, height: Math.max(0, bottom - top), borderRadius: 10,
                  background: step ? C.lime : b.kind === 'total' ? C.ink : C.borderStrong, border: step ? `3px solid ${C.ink}` : 'none',
                  opacity: shown ? 1 : 0,
                }}
              />
              <div style={{ position: 'absolute', left: cx - slot / 2, width: slot, top: y(g.to) - (R ? 64 : 62), textAlign: 'center', fontSize: R ? 40 : 44, fontWeight: 780, letterSpacing: '-0.03em', opacity: shown ? lp : 0, fontVariantNumeric: 'tabular-nums' }}>
                {b.display}
              </div>
              <div style={{ position: 'absolute', left: cx - slot / 2, width: slot, top: H + 16, textAlign: 'center', fontSize: R ? 28 : 30, fontWeight: 650, color: C.inkSoft, lineHeight: 1.15, opacity: shown ? lp : 0, padding: '0 6px' }}>
                {b.label}
              </div>
            </React.Fragment>
          );
        })}
        {scene.badge ? (
          <div
            style={{
              position: 'absolute', right: R ? 0 : slot * 0.5 - bw / 2 - 20, top: y(geo[n - 1].to) - (R ? 160 : 156),
              background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '10px 26px', fontSize: R ? 44 : 48, fontWeight: 800,
              opacity: frame >= badgeF ? Math.min(1, badge * 2) : 0, transform: `scale(${interpolate(badge, [0, 1], [0.6, 1])}) rotate(-4deg)`,
            }}
          >
            {scene.badge.text}
          </div>
        ) : null}
      </div>
    </div>
  );
};
