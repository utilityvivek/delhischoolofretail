import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';
import { RED } from './Report';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// Add-ons around a main product: candidates sit on a ring joined to the
// centre. Tests (chips on the side) land one by one and cross out the
// candidates that fail them; `win` crowns the best add-on with a caption.
// `examples` show other pairs as small chips.
export const Orbit: React.FC<{ scene: Extract<Scene, { type: 'orbit' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const cue = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const tF = (scene.tests ?? []).map((t, i) => cue(t, 40 + i * 40));
  const winF = scene.win ? cue(scene.win, 0) : Infinity;
  const wp = spring({ frame: Number.isFinite(winF) ? frame - winF : -1, fps, config: SPRING.pop });
  const W = R ? 940 : 820;
  const H = R ? 600 : 640;
  const cx = W / 2, cy = H / 2;
  const rad = R ? 230 : 245;
  const n = scene.items.length;
  const center = spring({ frame, fps, config: SPRING.pop });
  const itemsF = scene.itemsAt ? at(scene.itemsAt, 10) : 10;

  const ring = (
    <div style={{ position: 'relative', width: W, height: H, flexShrink: 0 }}>
      <svg width={W} height={H} style={{ position: 'absolute', inset: 0 }}>
        {scene.items.map((it, i) => {
          const a = -Math.PI / 2 + (i * 2 * Math.PI) / n;
          const x = cx + Math.cos(a) * rad, y = cy + Math.sin(a) * rad;
          const p = interpolate(frame - itemsF - i * 5, [0, 12], [0, 1], clamp);
          const out = it.out !== undefined && frame >= (tF[it.out] ?? Infinity);
          const win = it.win && frame >= winF;
          return <line key={i} x1={cx} y1={cy} x2={cx + (x - cx) * p} y2={cy + (y - cy) * p} stroke={win ? C.ink : out ? C.border : C.borderStrong} strokeWidth={win ? 6 : 3} strokeDasharray={out ? '8 8' : undefined} />;
        })}
      </svg>
      <div style={{ position: 'absolute', left: cx - 110, top: cy - 110, width: 220, height: 220, borderRadius: '50%', background: C.ink, color: C.lime, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 8, transform: `scale(${center})`, fontFamily: FONT }}>
        <Icon name={scene.center.icon ?? 'tag'} size={56} color={C.lime} progress={center} />
        <div style={{ fontSize: 40, fontWeight: 780, letterSpacing: '-0.02em' }}>{scene.center.label}</div>
      </div>
      {scene.items.map((it, i) => {
        const a = -Math.PI / 2 + (i * 2 * Math.PI) / n;
        const x = cx + Math.cos(a) * rad, y = cy + Math.sin(a) * rad;
        const p = spring({ frame: frame - itemsF - i * 5, fps, config: SPRING.pop });
        const outF = it.out !== undefined ? tF[it.out] ?? Infinity : Infinity;
        const o = Number.isFinite(outF) ? interpolate(frame - outF, [0, 10], [0, 1], clamp) : 0;
        const win = it.win && frame >= winF;
        return (
          <div
            key={i}
            style={{
              position: 'absolute', left: x - 120, top: y - 44, width: 240, height: 88, borderRadius: 999,
              background: win ? C.lime : C.surface, border: `${win ? 4 : 2}px solid ${win ? C.ink : C.borderStrong}`,
              display: 'grid', placeItems: 'center', fontFamily: FONT, fontSize: R ? 32 : 32, fontWeight: win ? 780 : 650, letterSpacing: '-0.02em',
              color: o > 0.5 ? C.mutedSoft : C.ink, opacity: frame >= itemsF + i * 5 ? Math.min(1, p * 2) * interpolate(o, [0, 1], [1, 0.55]) : 0,
              transform: `scale(${(0.7 + 0.3 * Math.min(1, p)) * (win ? 1 + 0.1 * wp : 1)})`,
              boxShadow: win ? '0 30px 60px -30px rgba(21,23,28,0.5)' : 'none',
            }}
          >
            {it.label}
            {o > 0 ? <div style={{ position: 'absolute', left: 26, right: 26, top: '50%', height: 5, background: RED, borderRadius: 3, transform: `scaleX(${o}) rotate(-10deg)`, transformOrigin: 'left center', opacity: 0.85 }} /> : null}
          </div>
        );
      })}
    </div>
  );

  const side = (
    <div style={{ width: R ? 940 : 700, display: 'flex', flexDirection: 'column', gap: R ? 14 : 18, fontFamily: FONT }}>
      {scene.title ? <div style={{ fontSize: R ? 50 : 56, fontWeight: 760, letterSpacing: '-0.03em', lineHeight: 1.05, marginBottom: 6 }}>{scene.title}</div> : null}
      {(scene.tests ?? []).map((t, i) => {
        const p = spring({ frame: frame - tF[i], fps, config: SPRING.snappy });
        if (frame < tF[i]) return null;
        return (
          <div key={`t${i}`} style={{ display: 'flex', alignItems: 'center', gap: 16, background: C.surface, border: `2px solid ${C.borderStrong}`, borderRadius: 22, padding: R ? '12px 20px' : '16px 22px', fontSize: R ? 32 : 34, fontWeight: 650, letterSpacing: '-0.02em', lineHeight: 1.15, opacity: Math.min(1, p * 1.6), transform: `translateX(${(1 - p) * 30}px)` }}>
            <span style={{ width: 48, height: 48, borderRadius: 14, background: C.lime, display: 'grid', placeItems: 'center', fontWeight: 800, fontSize: 26, flexShrink: 0 }}>{i + 1}</span>
            {t.text}
          </div>
        );
      })}
      {scene.win && frame >= winF ? (
        <div style={{ display: 'flex', alignItems: 'center', gap: 14, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 22, padding: R ? '12px 20px' : '16px 22px', fontSize: R ? 34 : 36, fontWeight: 780, letterSpacing: '-0.02em', opacity: Math.min(1, wp * 2), transform: `scale(${interpolate(wp, [0, 1], [0.8, 1])})`, transformOrigin: 'left center' }}>
          <span style={{ width: 48, height: 48, borderRadius: 14, background: C.ink, display: 'grid', placeItems: 'center', flexShrink: 0 }}><Icon name="check" size={30} color={C.lime} strokeWidth={2.8} progress={wp} /></span>
          {scene.items.find((it) => it.win)?.label}: {scene.win.caption}
        </div>
      ) : null}
      {(scene.examples ?? []).length ? (
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: 10, marginTop: 6 }}>
          {(scene.examples ?? []).map((ex, i) => {
            const f = cue(ex, 20 + i * 12);
            const p = spring({ frame: frame - f, fps, config: SPRING.pop });
            const gone = (scene.tests ?? []).length && frame >= tF[0];
            if (frame < f || gone) return null;
            return <div key={`e${i}`} style={{ background: C.ink, color: C.surface, borderRadius: 999, padding: '10px 22px', fontSize: R ? 30 : 32, fontWeight: 680, opacity: Math.min(1, p * 2), transform: `scale(${interpolate(p, [0, 1], [0.7, 1])})` }}>{ex.text}</div>;
          })}
        </div>
      ) : null}
    </div>
  );

  return (
    <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: 'center', justifyContent: 'center', gap: R ? 10 : 60, width: '100%' }}>
      {ring}
      {side}
    </div>
  );
};
