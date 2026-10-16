import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import type { Scene } from '../types';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// A grid that turns features into benefits: column heads (Feature →
// Advantage → Benefit) and rows whose cells land left to right on their cues.
// The last column fills lime. An optional `ask` pill ("So what?") sits on top.
export const Fab: React.FC<{ scene: Extract<Scene, { type: 'fab' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const cols = scene.heads.length;
  const cue = (c: { at?: string; delay?: number }, fallback: number) => at(c.at, fallback) + Math.round((c.delay ?? 0) * fps);
  const askF = scene.ask ? cue(scene.ask, 0) : Infinity;
  const ask = spring({ frame: Number.isFinite(askF) ? frame - askF : -1, fps, config: SPRING.pop });
  const fs = R ? 30 : 36;
  const arrowW = R ? 26 : 50;

  const head = (h: (typeof scene.heads)[number], i: number) => {
    const f = cue(h, 6 + i * 8);
    const p = spring({ frame: frame - f, fps, config: SPRING.snappy });
    const last = i === cols - 1;
    return (
      <div key={`h${i}`} style={{ textAlign: 'center', fontSize: R ? 30 : 34, fontWeight: 780, letterSpacing: '0.04em', textTransform: 'uppercase', color: last ? C.ink : C.inkSoft, opacity: frame >= f ? p : 0, transform: `translateY(${(1 - p) * 14}px)` }}>
        <span style={{ background: last ? C.lime : C.sunken, borderRadius: 999, padding: R ? '6px 16px' : '8px 22px' }}>{h.text}</span>
      </div>
    );
  };

  const cell = (c: (typeof scene.rows)[number]['cells'][number], r: number, i: number) => {
    const f = cue(c, 20 + r * 40 + i * 12);
    const p = spring({ frame: frame - f, fps, config: SPRING.pop });
    const last = i === cols - 1;
    return (
      <div
        key={`c${r}-${i}`}
        style={{
          background: last ? C.lime : C.surface, border: `2px solid ${last ? C.ink : C.borderStrong}`, borderRadius: R ? 18 : 22,
          padding: R ? '14px 14px' : '18px 22px', fontSize: fs, fontWeight: last ? 720 : 620, letterSpacing: '-0.02em', lineHeight: 1.15,
          display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center',
          opacity: frame >= f ? Math.min(1, p * 2) : 0, transform: `scale(${interpolate(p, [0, 1], [0.85, 1])})`,
        }}
      >
        {c.text}
      </div>
    );
  };
  const arrow = (r: number, i: number, cells: (typeof scene.rows)[number]['cells']) => {
    const f = cue(cells[i + 1], 20 + r * 40 + (i + 1) * 12);
    const p = interpolate(frame - f, [0, 10], [0, 1], clamp);
    return (
      <div key={`a${r}-${i}`} style={{ display: 'grid', placeItems: 'center' }}>
        <svg width={arrowW} height={30} viewBox={`0 0 ${arrowW} 30`}>
          <path d={`M3 15H${arrowW - 6} M${arrowW - 15} 6L${arrowW - 5} 15L${arrowW - 15} 24`} stroke={C.ink} strokeWidth={4} fill="none" strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} />
        </svg>
      </div>
    );
  };
  const tpl = Array.from({ length: cols }, () => '1fr').join(` ${arrowW}px `);

  return (
    <div style={{ width: R ? 940 : 1600, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: R ? 18 : 20 }}>
      {scene.ask ? (
        <div style={{ alignSelf: 'center', background: C.ink, color: C.surface, borderRadius: 999, padding: R ? '10px 28px' : '12px 32px', fontSize: R ? 38 : 42, fontWeight: 760, opacity: frame >= askF ? Math.min(1, ask * 2) : 0, transform: `scale(${interpolate(ask, [0, 1], [0.7, 1])}) rotate(-2deg)` }}>
          <span style={{ color: C.lime }}>?</span> {scene.ask.text}
        </div>
      ) : null}
      <div style={{ display: 'grid', gridTemplateColumns: tpl, rowGap: R ? 16 : 18, alignItems: 'stretch' }}>
        {scene.heads.flatMap((h, i) => (i < cols - 1 ? [head(h, i), <div key={`hs${i}`} />] : [head(h, i)]))}
        {scene.rows.flatMap((row, r) => row.cells.flatMap((c, i) => (i < cols - 1 ? [cell(c, r, i), arrow(r, i, row.cells)] : [cell(c, r, i)])))}
      </div>
    </div>
  );
};
