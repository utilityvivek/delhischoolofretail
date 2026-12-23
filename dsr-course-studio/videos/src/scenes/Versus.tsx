import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { AirFryer } from '../components/AirFryer';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

// Two models side by side: what they share lands first as one band ("dono
// mein"), then each difference as a row with both values; the value that fits
// the customer is highlighted. The verdict rings the chosen column.
export const Versus: React.FC<{ scene: Extract<Scene, { type: 'versus' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const cue = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const sameF = scene.same.map((s, i) => cue(s, 30 + i * 12));
  const diffF = scene.diffs.map((d, i) => cue(d, 80 + i * 30));
  const verdictF = scene.verdict ? cue(scene.verdict, 200) : Infinity;
  const vp = spring({ frame: Number.isFinite(verdictF) ? frame - verdictF : -1, fps, config: SPRING.pop });
  const head = spring({ frame, fps, config: SPRING.snappy });

  const W = R ? 940 : 1560;
  const colW = R ? 320 : 470;
  const midW = W - 2 * colW;
  const headH = R ? 300 : 200;
  const bandH = R ? 150 : 92;
  const rowH = R ? 96 : 84;
  const bandY = headH + 20;
  const rowsY = bandY + bandH + 22;
  const H = rowsY + scene.diffs.length * rowH + 10;
  const sides = ['left', 'right'] as const;
  const colX = (s: 'left' | 'right') => (s === 'left' ? 0 : W - colW);
  const chosen = scene.verdict?.side;

  const header = (s: 'left' | 'right') => {
    const p = scene[s];
    const dimmed = chosen && chosen !== s ? 1 - 0.45 * vp : 1;
    return (
      <div key={s} style={{ position: 'absolute', left: colX(s), top: 0, width: colW, height: headH, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: 'center', justifyContent: 'center', gap: R ? 10 : 22, opacity: head * dimmed, transform: `translateY(${(1 - head) * 20}px)` }}>
        <AirFryer size={R ? 110 : 130} color={p.color ?? C.ink} big={p.big} />
        <div style={{ textAlign: R ? 'center' : 'left' }}>
          <div style={{ fontSize: R ? 38 : 42, fontWeight: 780, letterSpacing: '-0.03em', lineHeight: 1.05 }}>{p.name}</div>
          {p.sub ? <div style={{ fontSize: R ? 26 : 26, fontWeight: 600, color: C.inkSoft, marginTop: 2 }}>{p.sub}</div> : null}
          {p.price ? <div style={{ display: 'inline-block', marginTop: 8, background: C.ink, color: C.surface, borderRadius: 12, padding: '4px 14px', fontSize: R ? 32 : 34, fontWeight: 780, fontVariantNumeric: 'tabular-nums' }}>{p.price}</div> : null}
        </div>
      </div>
    );
  };

  return (
    <div style={{ position: 'relative', width: W, height: H, fontFamily: FONT }}>
      {/* verdict ring behind the chosen column */}
      {chosen && frame >= verdictF ? (
        <div style={{ position: 'absolute', left: colX(chosen) - 12, top: -14, width: colW + 24, height: H + 18, border: `4px solid ${C.ink}`, background: 'rgba(197,248,42,0.22)', borderRadius: 34, opacity: Math.min(1, vp * 1.5), transform: `scale(${interpolate(vp, [0, 1], [0.96, 1])})` }}>
          <div style={{ position: 'absolute', left: '50%', top: -30, transform: `translateX(-50%) scale(${vp})`, whiteSpace: 'nowrap', background: C.ink, color: C.lime, borderRadius: 999, padding: '8px 22px', fontSize: R ? 30 : 32, fontWeight: 780 }}>{scene.verdict!.text}</div>
        </div>
      ) : null}
      {sides.map(header)}
      <div style={{ position: 'absolute', left: W / 2 - (R ? 44 : 52), top: headH / 2 - (R ? 44 : 52), width: R ? 88 : 104, height: R ? 88 : 104, borderRadius: '50%', background: C.lime, border: `4px solid ${C.ink}`, display: 'grid', placeItems: 'center', fontSize: R ? 34 : 40, fontWeight: 800, transform: `scale(${head})` }}>VS</div>
      {/* shared features band */}
      <div style={{ position: 'absolute', left: 0, top: bandY, width: W, height: bandH, borderRadius: 26, background: C.sunken, border: `2px solid ${C.border}`, display: 'flex', flexWrap: 'wrap', alignItems: 'center', alignContent: 'center', justifyContent: 'center', gap: R ? 10 : 14, padding: '0 20px', opacity: frame >= sameF[0] - 4 ? 1 : 0 }}>
        <span style={{ fontSize: R ? 26 : 26, fontWeight: 760, letterSpacing: '0.08em', textTransform: 'uppercase', color: C.muted, marginRight: 6 }}>{scene.sameLabel ?? 'Dono mein'}</span>
        {scene.same.map((s, i) => {
          if (frame < sameF[i]) return null;
          const p = spring({ frame: frame - sameF[i], fps, config: SPRING.pop });
          return (
            <span key={i} style={{ display: 'inline-flex', alignItems: 'center', gap: 8, background: C.surface, border: `2px solid ${C.ink}`, borderRadius: 999, padding: R ? '6px 16px 6px 10px' : '8px 20px 8px 12px', fontSize: R ? 28 : 30, fontWeight: 700, transform: `scale(${interpolate(p, [0, 1], [0.6, 1])})`, opacity: Math.min(1, p * 2) }}>
              <Icon name="check" size={R ? 26 : 28} strokeWidth={3} progress={p} />
              {s.text}
            </span>
          );
        })}
      </div>
      {/* difference rows */}
      {scene.diffs.map((d, i) => {
        if (frame < diffF[i]) return null;
        const p = spring({ frame: frame - diffF[i], fps, config: SPRING.snappy });
        const y = rowsY + i * rowH;
        const cell = (s: 'left' | 'right') => {
          const hit = d.pick === s;
          const hp = hit ? interpolate(frame - diffF[i], [8, 18], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }) : 0;
          const dimmed = chosen && chosen !== s ? 1 - 0.45 * vp : 1;
          return (
            <div style={{ position: 'absolute', left: colX(s) + 24, top: y + 8, width: colW - 48, height: rowH - 16, borderRadius: 18, display: 'grid', placeItems: 'center', background: hp > 0 ? `rgba(197,248,42,${hp})` : C.surface, border: `${hit ? 3 : 2}px solid ${hit && hp > 0.5 ? C.ink : C.borderStrong}`, fontSize: R ? 32 : 36, fontWeight: hit ? 800 : 680, letterSpacing: '-0.02em', fontVariantNumeric: 'tabular-nums', opacity: dimmed, whiteSpace: 'nowrap' }}>{s === 'left' ? d.left : d.right}</div>
          );
        };
        return (
          <div key={i} style={{ opacity: Math.min(1, p * 1.6), transform: `translateY(${(1 - p) * 16}px)` }}>
            {cell('left')}
            <div style={{ position: 'absolute', left: colW, top: y, width: midW, height: rowH, display: 'grid', placeItems: 'center', fontSize: R ? 26 : 30, fontWeight: 720, color: C.inkSoft, textAlign: 'center', lineHeight: 1.15 }}>{d.label}</div>
            {cell('right')}
          </div>
        );
      })}
    </div>
  );
};
