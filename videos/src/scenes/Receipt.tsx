import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import type { Scene } from '../types';

export const receiptDelay = (i: number) => 10 + i * 18;
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const num = (s: string) => parseFloat(s.replace(/[^\d.]/g, '')) || 0;
const rupees = (n: number) => `₹${Math.round(n).toLocaleString('en-IN')}`;

// A printed bill that grows line by line; the total and item count tick up
// with each line. Stats chips (UPT, bill value) and a note sit beside it.
export const Receipt: React.FC<{ scene: Extract<Scene, { type: 'receipt' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const paper = spring({ frame, fps, config: SPRING.soft });
  const starts = scene.items.map((it, i) => at(it.at, receiptDelay(i)) + Math.round((it.delay ?? 0) * fps));
  const grow = (i: number) => interpolate(frame - starts[i], [0, 12], [0, 1], clamp);
  const total = scene.items.reduce((s, it, i) => s + num(it.price) * grow(i), 0);
  const count = starts.filter((s) => frame >= s).length;
  const W = R ? 800 : 640;
  const zig = Array.from({ length: Math.round(W / 24) + 1 }, (_, i) => `L${i * 24 + 12} 18 L${(i + 1) * 24} 0`).join(' ');
  const fs = R ? 38 : 36;

  const bill = (
    <div style={{ width: W, flexShrink: 0, filter: 'drop-shadow(0 30px 40px rgba(21,23,28,0.22))', opacity: Math.min(1, paper * 2), transform: `translateY(${(1 - paper) * 50}px)` }}>
      <div style={{ background: C.surface, padding: R ? '36px 44px 26px' : '34px 40px 24px', fontFamily: FONT }}>
        <div style={{ textAlign: 'center', fontSize: fs * 0.95, fontWeight: 780, letterSpacing: '0.18em' }}>{scene.title ?? 'TAX INVOICE'}</div>
        {scene.sub ? <div style={{ textAlign: 'center', fontSize: fs * 0.62, color: C.muted, fontWeight: 600, marginTop: 4 }}>{scene.sub}</div> : null}
        <div style={{ borderTop: `3px dashed ${C.borderStrong}`, margin: '18px 0 10px' }} />
        {scene.items.map((it, i) => {
          const p = spring({ frame: frame - starts[i], fps, config: SPRING.snappy });
          return (
            <div key={i} style={{ display: 'flex', justifyContent: 'space-between', gap: 20, padding: '9px 0', fontSize: fs, fontWeight: 620, opacity: frame >= starts[i] ? Math.min(1, p * 1.6) : 0, transform: `translateY(${(1 - p) * -14}px)`, background: frame >= starts[i] && frame < starts[i] + 20 ? 'rgba(197,248,42,0.35)' : 'transparent', borderRadius: 8 }}>
              <span>{it.name}</span>
              <span style={{ fontVariantNumeric: 'tabular-nums' }}>{it.price}</span>
            </div>
          );
        })}
        <div style={{ borderTop: `3px dashed ${C.borderStrong}`, margin: '12px 0 12px' }} />
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline' }}>
          <span style={{ fontSize: fs * 0.8, fontWeight: 650, color: C.inkSoft }}>Items: {count}</span>
          <span style={{ fontSize: fs * 1.45, fontWeight: 790, letterSpacing: '-0.03em', fontVariantNumeric: 'tabular-nums' }}>{rupees(total)}</span>
        </div>
      </div>
      <svg width={W} height={18} style={{ display: 'block' }}>
        <path d={`M0 0 ${zig} V0 Z`} fill={C.surface} />
      </svg>
    </div>
  );

  const side = (
    <div style={{ display: 'flex', flexDirection: R ? 'row' : 'column', flexWrap: 'wrap', gap: R ? 16 : 22, maxWidth: R ? 940 : 760, justifyContent: R ? 'center' : 'flex-start' }}>
      {(scene.stats ?? []).map((s, i) => {
        const f = at(s.at, 40 + i * 12) + Math.round((s.delay ?? 0) * fps);
        const p = spring({ frame: frame - f, fps, config: SPRING.pop });
        return (
          <div key={i} style={{ background: C.ink, color: C.surface, borderRadius: 24, padding: R ? '16px 26px' : '20px 30px', fontFamily: FONT, fontSize: R ? 40 : 46, fontWeight: 740, letterSpacing: '-0.025em', opacity: frame >= f ? Math.min(1, p * 2) : 0, transform: `scale(${interpolate(p, [0, 1], [0.85, 1])})`, transformOrigin: 'left center' }}>
            <span style={{ color: C.lime }}>{s.label}</span> {s.text}
          </div>
        );
      })}
      {scene.note ? (() => {
        const f = at(scene.note.at, 80);
        const p = spring({ frame: frame - f, fps, config: SPRING.snappy });
        return (
          <div style={{ display: 'flex', alignItems: 'center', gap: 14, background: C.lime, borderRadius: 20, padding: '14px 24px', fontFamily: FONT, fontSize: R ? 34 : 36, fontWeight: 680, lineHeight: 1.2, opacity: frame >= f ? Math.min(1, p * 2) : 0, transform: `translateY(${(1 - p) * 20}px)` }}>
            {scene.note.text}
          </div>
        );
      })() : null}
    </div>
  );

  return (
    <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: 'center', justifyContent: 'center', gap: R ? 40 : 80, width: '100%' }}>
      {bill}
      {side}
    </div>
  );
};
