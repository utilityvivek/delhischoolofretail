import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// Versions of one product as rising steps (good → better → best). An arrow
// climbs from the customer's pick to the suggested step, and a pin marks the
// step that fits the customer — not necessarily the top one.
export const Ladder: React.FC<{ scene: Extract<Scene, { type: 'ladder' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const n = scene.steps.length;
  const cue = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const starts = scene.steps.map((s, i) => cue(s, 8 + i * 12));
  const markF = scene.marker ? cue(scene.marker, 60) : Infinity;
  const mp = spring({ frame: Number.isFinite(markF) ? frame - markF : -1, fps, config: SPRING.pop });
  const W = R ? 940 : 1400;
  const colW = (W - (n - 1) * (R ? 16 : 26)) / n;
  const baseH = R ? 270 : 250;
  const rise = R ? 90 : 90;
  const H = baseH + rise * (n - 1) + (R ? 120 : 110);
  const title = spring({ frame, fps, config: SPRING.snappy });
  const from = scene.marker?.from ?? 0;
  const to = scene.marker?.step ?? 1;
  const arrowP = interpolate(frame - markF, [0, 16], [0, 1], clamp);

  return (
    <div style={{ width: W, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: R ? 20 : 26 }}>
      {scene.title ? <div style={{ fontSize: R ? 58 : 64, fontWeight: 740, letterSpacing: '-0.035em', opacity: title }}>{scene.title}</div> : null}
      <div style={{ position: 'relative', width: W, height: H }}>
        {scene.steps.map((s, i) => {
          const p = spring({ frame: frame - starts[i], fps, config: SPRING.soft });
          const h = baseH + rise * i;
          const x = i * (colW + (R ? 16 : 26));
          const fit = i === to && frame >= markF;
          return (
            <div
              key={i}
              style={{
                position: 'absolute', left: x, bottom: 0, width: colW, height: h * Math.min(1, p), borderRadius: '26px 26px 8px 8px',
                background: fit ? C.lime : i === n - 1 ? C.ink : C.surface, color: i === n - 1 && !fit ? C.surface : C.ink,
                border: `${fit ? 4 : 2}px solid ${fit || i === n - 1 ? C.ink : C.borderStrong}`, overflow: 'hidden',
                opacity: frame >= starts[i] ? 1 : 0, padding: R ? '18px 18px' : '22px 26px', display: 'flex', flexDirection: 'column', gap: 6,
              }}
            >
              <div style={{ fontSize: R ? 26 : 26, fontWeight: 760, letterSpacing: '0.08em', textTransform: 'uppercase', opacity: 0.7 }}>{s.tier}</div>
              <div style={{ fontSize: R ? 36 : 42, fontWeight: 780, letterSpacing: '-0.03em', lineHeight: 1.05 }}>{s.label}</div>
              {s.sub ? <div style={{ fontSize: R ? 26 : 28, fontWeight: 600, lineHeight: 1.2, opacity: 0.8 }}>{s.sub}</div> : null}
              {s.price ? <div style={{ marginTop: 'auto', fontSize: R ? 40 : 46, fontWeight: 800, letterSpacing: '-0.03em', fontVariantNumeric: 'tabular-nums' }}>{s.price}</div> : null}
            </div>
          );
        })}
        {scene.marker && frame >= markF ? (() => {
          const x1 = from * (colW + (R ? 16 : 26)) + colW / 2, x2 = to * (colW + (R ? 16 : 26)) + colW / 2;
          const y1 = H - (baseH + rise * from) - 30, y2 = H - (baseH + rise * to) - 30;
          return (
            <>
              <svg width={W} height={H} style={{ position: 'absolute', inset: 0, overflow: 'visible' }}>
                <path d={`M${x1} ${y1} Q ${(x1 + x2) / 2} ${Math.min(y1, y2) - 90} ${x2} ${y2 - 10}`} stroke={C.ink} strokeWidth={6} fill="none" strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - arrowP} />
              </svg>
              <div style={{ position: 'absolute', left: x2, top: y2 - (R ? 96 : 92), transform: `translateX(-50%) scale(${interpolate(mp, [0, 1], [0.5, 1])})`, display: 'flex', alignItems: 'center', gap: 10, whiteSpace: 'nowrap', background: C.ink, color: C.lime, borderRadius: 999, padding: '10px 22px 10px 12px', fontSize: R ? 30 : 32, fontWeight: 760 }}>
                <Icon name="user" size={32} color={C.lime} progress={mp} />
                {scene.marker.text}
              </div>
            </>
          );
        })() : null}
      </div>
    </div>
  );
};
