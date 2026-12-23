import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import type { Scene } from '../types';
import { Trend } from './Report';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// A formula as a chain of number cards (Footfall × Conversion = Bills × ABV
// = Sales). Nodes first show `prev` (e.g. last week); at `switchAt` the
// changed ones flip to `value`, keeping the old figure struck through
// underneath. `flag` then picks out the node that explains the change.
export const Chain: React.FC<{ scene: Extract<Scene, { type: 'chain' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const sw = scene.switchAt ? at(scene.switchAt, 0) : Infinity;
  const flagF = scene.flag ? at(scene.flag.at, 0) : Infinity;
  const flagP = spring({ frame: Number.isFinite(flagF) ? frame - flagF : -1, fps, config: SPRING.pop });
  const swap = interpolate(frame - sw, [0, 10], [0, 1], clamp);
  const pill = spring({ frame, fps, config: SPRING.snappy });
  const [before, after] = scene.labels ?? ['', ''];

  const node = (n: (typeof scene.nodes)[number], i: number) => {
    const p = spring({ frame: frame - 6 - i * 7, fps, config: SPRING.pop });
    const changed = n.prev !== undefined && n.prev !== n.value;
    const local = frame - sw - i * 3;
    const rot = changed ? interpolate(local, [0, 7, 14], [0, 90, 0], clamp) : 0;
    const shown = n.prev !== undefined && local < 7 ? n.prev : n.value;
    const flagged = scene.flag?.node === i && frame >= flagF;
    const dim = scene.flag && frame >= flagF && !flagged ? 0.5 : 1;
    const valueSize = R ? 58 : 62;
    return (
      <div
        key={`n${i}`}
        style={{
          position: 'relative', flex: R ? '0 0 auto' : '1 1 0', minWidth: 0, borderRadius: 26,
          background: flagged ? C.lime : C.surface, border: `${flagged ? 4 : 2}px solid ${flagged ? C.ink : C.borderStrong}`,
          padding: R ? '14px 30px' : '24px 18px 20px', display: 'flex', flexDirection: R ? 'row' : 'column',
          alignItems: 'center', justifyContent: R ? 'space-between' : 'center', gap: R ? 20 : 8,
          opacity: Math.min(1, p * 2) * dim,
          transform: `translateY(${(1 - p) * 30}px) scale(${1 + 0.06 * flagP * (flagged ? 1 : 0)})`,
          boxShadow: flagged ? '0 40px 70px -40px rgba(21,23,28,0.5)' : 'none',
        }}
      >
        <div style={{ fontSize: R ? 36 : 28, fontWeight: 650, color: C.inkSoft, whiteSpace: 'nowrap' }}>{n.label}</div>
        <div style={{ display: 'flex', flexDirection: R ? 'row-reverse' : 'column', alignItems: R ? 'center' : 'center', gap: R ? 18 : 0 }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
            <div style={{ fontSize: valueSize, fontWeight: 770, letterSpacing: '-0.035em', fontVariantNumeric: 'tabular-nums', transform: `rotateX(${rot}deg)`, whiteSpace: 'nowrap' }}>
              {shown}
            </div>
            {changed && n.dir && local >= 7 ? <Trend status={n.dir} size={R ? 34 : 30} /> : null}
          </div>
          <div style={{ height: R ? 'auto' : 32, fontSize: R ? 30 : 26, fontWeight: 600, color: C.muted, textDecoration: 'line-through', opacity: changed ? swap : 0, whiteSpace: 'nowrap' }}>
            {changed ? n.prev : ''}
          </div>
        </div>
      </div>
    );
  };

  const op = (o: string, i: number) => {
    const p = spring({ frame: frame - 9 - i * 7, fps, config: SPRING.snappy });
    return (
      <div key={`o${i}`} style={{ flexShrink: 0, alignSelf: 'center', width: R ? 'auto' : 54, height: R ? 40 : 'auto', display: 'grid', placeItems: 'center', fontSize: R ? 50 : 56, fontWeight: 700, color: C.muted, opacity: p, lineHeight: 1 }}>
        {o}
      </div>
    );
  };

  return (
    <div style={{ width: '100%', fontFamily: FONT, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: R ? 30 : 40, perspective: 900 }}>
      {before || after ? (
        <div style={{ position: 'relative', height: R ? 72 : 66, minWidth: 380, opacity: pill }}>
          {[before, after].map((t, k) => (
            <div
              key={k}
              style={{
                position: 'absolute', left: '50%', top: 0, transform: `translateX(-50%) translateY(${(k ? 1 - swap : -swap) * 16}px)`,
                opacity: k ? swap : 1 - swap, whiteSpace: 'nowrap', borderRadius: 999, padding: R ? '12px 30px' : '10px 28px',
                fontSize: R ? 40 : 38, fontWeight: 720, background: k ? C.ink : C.sunken, color: k ? C.lime : C.inkSoft,
              }}
            >
              {t}
            </div>
          ))}
        </div>
      ) : null}
      <div style={{ width: R ? 940 : '100%', display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: 'stretch', gap: R ? 0 : 6 }}>
        {scene.nodes.flatMap((n, i) => (n.op && i < scene.nodes.length - 1 ? [node(n, i), op(n.op, i)] : [node(n, i)]))}
      </div>
      {scene.flag ? (
        <div
          style={{
            display: 'flex', alignItems: 'center', gap: 16, background: C.ink, color: C.surface, borderRadius: 22,
            padding: R ? '18px 30px' : '16px 30px', fontSize: R ? 40 : 40, fontWeight: 700, letterSpacing: '-0.02em',
            opacity: Math.min(1, flagP * 2), transform: `scale(${interpolate(flagP, [0, 1], [0.85, 1])})`,
          }}
        >
          <span style={{ width: 18, height: 18, borderRadius: '50%', background: C.lime, flexShrink: 0 }} />
          {scene.flag.note}
        </div>
      ) : null}
    </div>
  );
};
