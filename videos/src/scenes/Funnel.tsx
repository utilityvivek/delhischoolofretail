import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';
import { RED } from './Report';

export const FIX_DELAY = 2.2; // seconds after a leak lands before its fix, by default
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// Conversion as a funnel: visitors in at the top, buyers out at the bottom,
// and the points where customers drop out leaking from the side. Each leak
// lands on its line, then its fix (a floor action) covers it.
export const Funnel: React.FC<{ scene: Extract<Scene, { type: 'funnel' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const FW = 500;
  const FH = R ? 360 : 560;
  const shape = spring({ frame, fps, config: SPRING.soft });
  const n = scene.leaks.length;
  const leakY = (i: number) => FH * (0.3 + (0.5 * i) / Math.max(1, n - 1));
  const edgeX = (y: number) => FW - FW * 0.33 * (y / FH);
  const times = scene.leaks.map((l, i) => {
    const s = at(l.at, 20 + i * 40);
    return { s, f: s + Math.round((l.fixDelay ?? FIX_DELAY) * fps) };
  });
  const bottom = spring({ frame: frame - 12, fps, config: SPRING.pop });

  const funnel = (
    <div style={{ position: 'relative', width: FW, height: FH + 90, flexShrink: 0, opacity: shape, transform: `translateY(${(1 - shape) * 30}px)` }}>
      <svg width={FW} height={FH} style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }}>
        <path d={`M0 0 H${FW} L${FW * 0.67} ${FH} H${FW * 0.33} Z`} fill={C.surface} stroke={C.ink} strokeWidth={4} strokeLinejoin="round" />
        {scene.leaks.map((_, i) => {
          const y = leakY(i);
          const x = edgeX(y);
          const t = times[i];
          if (frame < t.s) return null;
          const fixed = frame >= t.f;
          const drip = ((frame - t.s) % 24) / 24;
          return (
            <g key={i}>
              {!fixed ? <circle cx={x + 18 + drip * 26} cy={y + drip * 34} r={9 * (1 - drip * 0.5)} fill={RED} opacity={1 - drip} /> : null}
              <circle cx={x} cy={y} r={14} fill={fixed ? C.lime : RED} stroke={C.ink} strokeWidth={fixed ? 3 : 0} />
            </g>
          );
        })}
      </svg>
      <div style={{ position: 'absolute', left: 0, right: 0, top: FH * 0.08, textAlign: 'center', fontFamily: FONT }}>
        <div style={{ fontSize: R ? 78 : 88, fontWeight: 780, letterSpacing: '-0.04em', lineHeight: 1 }}>{scene.top.value}</div>
        <div style={{ fontSize: 30, fontWeight: 650, color: C.inkSoft }}>{scene.top.label}</div>
      </div>
      <div style={{ position: 'absolute', left: '50%', top: FH + 18, transform: `translateX(-50%) scale(${interpolate(bottom, [0, 1], [0.8, 1])})`, opacity: bottom, whiteSpace: 'nowrap', background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '10px 28px', fontFamily: FONT, fontSize: 34, fontWeight: 760 }}>
        {scene.bottom.value} <span style={{ fontWeight: 600 }}>{scene.bottom.label}</span>
      </div>
    </div>
  );

  const row = (l: Extract<Scene, { type: 'funnel' }>['leaks'][number], i: number) => {
    const t = times[i];
    const p = spring({ frame: frame - t.s, fps, config: SPRING.snappy });
    const fp = spring({ frame: frame - t.f, fps, config: SPRING.pop });
    const strike = interpolate(frame - t.f, [0, 10], [0, 1], clamp);
    return (
      <div key={i} style={{ display: 'flex', flexDirection: 'column', gap: 10, opacity: frame >= t.s ? Math.min(1, p * 1.6) : 0, transform: `translateX(${(1 - p) * 30}px)` }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
          <span style={{ width: 22, height: 22, borderRadius: '50%', background: frame >= t.f ? C.mutedSoft : RED, flexShrink: 0 }} />
          <span style={{ position: 'relative', fontSize: R ? 34 : 38, fontWeight: 620, color: frame >= t.f ? C.muted : C.inkSoft }}>
            {l.text}
            <span style={{ position: 'absolute', left: 0, top: '52%', height: 3, width: `${strike * 100}%`, background: C.muted, borderRadius: 2 }} />
          </span>
        </div>
        <div
          style={{
            alignSelf: 'flex-start', display: 'flex', alignItems: 'center', gap: 14, background: C.lime, borderRadius: 18,
            padding: '10px 24px 10px 12px', fontSize: R ? 38 : 46, fontWeight: 740, letterSpacing: '-0.02em',
            opacity: frame >= t.f ? Math.min(1, fp * 2) : 0, transform: `scale(${interpolate(fp, [0, 1], [0.85, 1])})`, transformOrigin: 'left center',
          }}
        >
          <span style={{ width: 46, height: 46, borderRadius: 14, background: C.ink, display: 'grid', placeItems: 'center' }}>
            <Icon name="check" size={30} color={C.lime} progress={fp} strokeWidth={2.6} />
          </span>
          {l.fix}
        </div>
      </div>
    );
  };

  if (R) {
    return (
      <div style={{ width: 940, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 26, fontFamily: FONT }}>
        {funnel}
        <div style={{ width: '100%', display: 'flex', flexDirection: 'column', gap: 22 }}>{scene.leaks.map(row)}</div>
      </div>
    );
  }
  return (
    <div style={{ position: 'relative', width: 1600, height: FH + 90, fontFamily: FONT }}>
      <div style={{ position: 'absolute', left: 40, top: 0 }}>{funnel}</div>
      {scene.leaks.map((l, i) => (
        <div key={i} style={{ position: 'absolute', left: 620, top: leakY(i) - 58, width: 960 }}>{row(l, i)}</div>
      ))}
    </div>
  );
};
