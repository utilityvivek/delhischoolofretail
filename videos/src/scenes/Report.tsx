import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { countUp } from '../components/num';
import type { Scene } from '../types';

export const reportDelay = (i: number) => 10 + i * 10;
export const RED = '#B4492F';

// Up / down / flat marker drawn in SVG (the brand font has no arrows).
export const Trend: React.FC<{ status?: 'up' | 'down' | 'flat'; size: number }> = ({ status, size }) => {
  const w = size * 1.5;
  if (!status) return <span style={{ width: w, flexShrink: 0 }} />;
  const down = status === 'down';
  const up = status === 'up';
  return (
    <span
      style={{
        width: w, height: size * 1.15, borderRadius: size * 0.32, flexShrink: 0, display: 'grid', placeItems: 'center',
        background: down ? '#FBE6E0' : up ? C.lime : C.sunken,
      }}
    >
      <svg width={size * 0.6} height={size * 0.6} viewBox="0 0 10 10">
        {status === 'flat' ? <rect x="1" y="4" width="8" height="2" rx="1" fill={C.inkSoft} />
          : <path d={down ? 'M1 2.5h8L5 8.5Z' : 'M1 7.5h8L5 1.5Z'} fill={down ? RED : C.ink} />}
      </svg>
    </span>
  );
};

// A daily store report that fills in row by row as the voice reads it.
// Values count up as their row lands. The row being discussed carries a
// lime marker; `focus` cues move the marker back to an earlier row.
export const Report: React.FC<{ scene: Extract<Scene, { type: 'report' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const card = spring({ frame, fps, config: SPRING.soft });
  const starts = scene.rows.map((r, i) => at(r.at, reportDelay(i)));
  const cues = [
    ...starts.map((f, row) => ({ f, row })),
    ...(scene.focus ?? []).map((x) => ({ f: at(x.at, 0), row: x.row })),
  ].sort((a, b) => a.f - b.f);
  const active = cues.reduce((acc, c) => (frame >= c.f ? c.row : acc), -1);
  const fs = R ? 38 : 33;

  return (
    <div
      style={{
        width: R ? 940 : 1240, background: C.surface, borderRadius: 32, overflow: 'hidden', border: `2px solid ${C.border}`,
        boxShadow: '0 50px 90px -50px rgba(21,23,28,0.45)', fontFamily: FONT,
        opacity: Math.min(1, card * 2), transform: `translateY(${(1 - card) * 40}px)`,
      }}
    >
      <div style={{ background: C.ink, color: C.surface, padding: R ? '30px 36px' : '22px 36px', display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 20 }}>
        <div>
          <div style={{ fontSize: R ? 44 : 38, fontWeight: 740, letterSpacing: '-0.03em' }}>{scene.title}</div>
          {scene.sub ? <div style={{ fontSize: R ? 28 : 24, color: C.mutedSoft, marginTop: 4, fontWeight: 560 }}>{scene.sub}</div> : null}
        </div>
        <div style={{ background: C.lime, color: C.ink, borderRadius: 12, padding: '8px 18px', fontWeight: 760, fontSize: R ? 30 : 26 }}>{scene.badge ?? 'DSR'}</div>
      </div>
      <div style={{ padding: '6px 0' }}>
        {scene.rows.map((r, i) => {
          const p = spring({ frame: frame - starts[i], fps, config: SPRING.snappy });
          const t = interpolate(frame - starts[i], [0, 20], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
          const on = i === active;
          return (
            <div
              key={i}
              style={{
                position: 'relative', display: 'flex', alignItems: 'center', gap: 20,
                padding: R ? '15px 36px' : '10px 36px', borderTop: i ? `1.5px solid ${C.border}` : 'none',
                background: on ? 'rgba(197,248,42,0.32)' : 'transparent',
                opacity: frame >= starts[i] ? Math.min(1, p * 1.6) : 0, transform: `translateX(${(1 - p) * -30}px)`,
              }}
            >
              {on ? <div style={{ position: 'absolute', left: 0, top: 0, bottom: 0, width: 10, background: C.lime }} /> : null}
              <div style={{ flex: 1, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: R ? 'flex-start' : 'baseline', gap: R ? 2 : 22 }}>
                <span style={{ fontSize: fs, fontWeight: 700, letterSpacing: '-0.02em', minWidth: R ? 0 : 250 }}>{r.label}</span>
                {r.note ? <span style={{ fontSize: fs * 0.74, color: C.muted, fontWeight: 560 }}>{r.note}</span> : null}
              </div>
              <span style={{ fontSize: fs * 1.18, fontWeight: 760, fontVariantNumeric: 'tabular-nums', letterSpacing: '-0.02em' }}>{countUp(r.value, t)}</span>
              <Trend status={r.status} size={fs} />
            </div>
          );
        })}
      </div>
    </div>
  );
};
