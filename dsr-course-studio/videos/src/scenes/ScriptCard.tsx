import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import type { Scene } from '../types';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const RULE = '#C9D6E8';
const MARGIN = '#E3A9A0';

// A ruled index card: the method as numbered rows, each written in on its
// line, with a lime highlighter sweeping the row being spoken.
export const ScriptCard: React.FC<{ scene: Extract<Scene, { type: 'scriptcard' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const starts = scene.rows.map((r, i) => at(r.at, 20 + i * 50) + Math.round((r.delay ?? 0) * fps));
  const active = starts.reduce((acc, s, i) => (frame >= s ? i : acc), -1);
  const cardP = spring({ frame, fps, config: SPRING.soft });
  const title = spring({ frame, fps, config: SPRING.snappy });
  const W = R ? 940 : 1500;
  const rowH = R ? 168 : 118;
  const headH = R ? 112 : 96;
  const stepW = R ? 0 : 330;

  return (
    <div style={{ width: W, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: R ? 26 : 22 }}>
      {scene.title ? <div style={{ fontSize: R ? 58 : 60, fontWeight: 740, letterSpacing: '-0.035em', opacity: title }}>{scene.title}</div> : null}
      <div
        style={{
          position: 'relative', width: W, height: headH + rowH * scene.rows.length + 26, background: C.surface, borderRadius: 18,
          boxShadow: '0 40px 80px -46px rgba(21,23,28,0.45), 0 2px 0 rgba(21,23,28,0.06)', border: `2px solid ${C.border}`,
          transform: `translateY(${(1 - cardP) * 50}px) rotate(${interpolate(cardP, [0, 1], [-4, -1])}deg)`, opacity: Math.min(1, cardP * 1.5), overflow: 'hidden',
        }}
      >
        {/* header */}
        <div style={{ height: headH, display: 'flex', alignItems: 'center', gap: 18, padding: R ? '0 34px' : '0 40px', borderBottom: `3px solid ${MARGIN}` }}>
          <span style={{ background: C.ink, color: C.lime, borderRadius: 10, padding: '6px 14px', fontSize: R ? 26 : 24, fontWeight: 760, letterSpacing: '0.08em', textTransform: 'uppercase' }}>Script card</span>
          <span style={{ fontSize: R ? 40 : 40, fontWeight: 760, letterSpacing: '-0.03em' }}>{scene.head}</span>
        </div>
        {/* left margin rule */}
        {!R ? <div style={{ position: 'absolute', left: stepW + 40, top: headH, bottom: 0, width: 3, background: MARGIN, opacity: 0.6 }} /> : null}
        {scene.rows.map((r, i) => {
          const y = headH + i * rowH;
          const shown = frame >= starts[i];
          const p = spring({ frame: frame - starts[i], fps, config: SPRING.snappy });
          const hl = interpolate(frame - starts[i], [4, 22], [0, 1], clamp);
          const on = i === active;
          return (
            <div key={i} style={{ position: 'absolute', left: 0, right: 0, top: y, height: rowH, borderBottom: `2px solid ${RULE}` }}>
              {shown ? (
                <div style={{ position: 'absolute', inset: 0, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: R ? 'flex-start' : 'center', justifyContent: R ? 'center' : 'flex-start', gap: R ? 6 : 0, padding: R ? '0 34px' : '0 40px', opacity: Math.min(1, p * 1.6), transform: `translateX(${(1 - p) * 24}px)` }}>
                  {on ? <div style={{ position: 'absolute', left: R ? 22 : 28, top: R ? 18 : 20, bottom: R ? 18 : 20, width: `calc(${hl} * (100% - ${R ? 44 : 56}px))`, background: C.lime, opacity: 0.55, borderRadius: 10, transform: 'skewX(-6deg)' }} /> : null}
                  <div style={{ position: 'relative', width: R ? undefined : stepW, display: 'flex', alignItems: 'center', gap: 14, flexShrink: 0 }}>
                    <span style={{ width: R ? 46 : 44, height: R ? 46 : 44, borderRadius: 12, background: on ? C.ink : C.paper, color: on ? C.lime : C.ink, border: `2px solid ${C.ink}`, display: 'grid', placeItems: 'center', fontSize: 24, fontWeight: 800 }}>{i + 1}</span>
                    <span style={{ fontSize: R ? 40 : 40, fontWeight: 780, letterSpacing: '-0.03em' }}>{r.step}</span>
                  </div>
                  <div style={{ position: 'relative', paddingLeft: R ? 60 : 30, fontSize: R ? 32 : 34, fontWeight: on ? 640 : 560, color: on ? C.ink : C.inkSoft, lineHeight: 1.25 }}>{r.line}</div>
                </div>
              ) : null}
            </div>
          );
        })}
      </div>
    </div>
  );
};
