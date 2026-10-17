import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';
import { RED } from './Report';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// Trust as a stack of bricks: each good habit drops in as a block and a
// height meter rises. On the crack cue a red block lands on top and the top
// blocks tumble off, taking the meter down with them.
export const Tower: React.FC<{ scene: Extract<Scene, { type: 'tower' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const n = scene.blocks.length;
  const blockF = scene.blocks.map((b, i) => at(b.at, 20 + i * 30) + Math.round((b.delay ?? 0) * fps));
  const crackF = scene.crack ? at(scene.crack.at, 220) + Math.round((scene.crack.delay ?? 0) * fps) : Infinity;
  const fall = scene.crack?.fall ?? 0;
  const bh = R ? 92 : 86, gap = 6;
  const tw = R ? 640 : 640;
  const H = R ? 720 : 600;
  const groundY = H - 20;
  const title = spring({ frame, fps, config: SPRING.snappy });
  const placed = blockF.filter((f) => frame >= f + 8).length;
  const fallP = Number.isFinite(crackF) ? interpolate(frame - crackF - 10, [0, 26], [0, 1], { ...clamp, easing: (t) => t * t }) : 0;
  const standing = frame >= crackF + 10 ? n - fall : placed;
  const meterTarget = Math.max(0, frame >= crackF + 10 ? n - fall * Math.min(1, fallP * 1.4) : placed) / n;
  const cp = spring({ frame: Number.isFinite(crackF) ? frame - crackF : -1, fps, config: SPRING.pop });

  const tower = (
    <div style={{ position: 'relative', width: tw + 120, height: H, flexShrink: 0 }}>
      <div style={{ position: 'absolute', left: 0, right: 0, top: groundY, height: 10, borderRadius: 5, background: C.ink }} />
      {scene.blocks.map((b, i) => {
        if (frame < blockF[i]) return null;
        const p = spring({ frame: frame - blockF[i], fps, config: { damping: 12, stiffness: 160, mass: 0.8 } });
        const w = tw - (i % 2 ? 40 : 0);
        const x = 60 + (tw - w) / 2;
        const y = groundY - (i + 1) * (bh + gap);
        const dropY = interpolate(p, [0, 1], [-260, 0]);
        const falling = i >= n - fall && frame >= crackF + 10;
        const dir = (i % 2 ? 1 : -1);
        const fx = falling ? dir * 520 * fallP : 0, fy = falling ? 520 * fallP : 0, rot = falling ? dir * 70 * fallP : 0;
        return (
          <div key={i} style={{ position: 'absolute', left: x, top: y, width: w, height: bh, transform: `translate(${fx}px, ${dropY + fy}px) rotate(${rot}deg)`, opacity: falling ? 1 - fallP : Math.min(1, p * 2), borderRadius: 18, background: i % 2 ? C.surface : C.lime, border: `3px solid ${C.ink}`, display: 'flex', alignItems: 'center', gap: 14, padding: '0 22px', boxShadow: '0 12px 0 -6px rgba(21,23,28,0.15)' }}>
            <span style={{ width: 40, height: 40, borderRadius: 12, background: C.ink, color: C.lime, display: 'grid', placeItems: 'center', fontSize: 22, fontWeight: 800, flexShrink: 0 }}>{i + 1}</span>
            <span style={{ fontSize: R ? 32 : 32, fontWeight: 740, letterSpacing: '-0.02em', whiteSpace: 'nowrap' }}>{b.text}</span>
          </div>
        );
      })}
      {scene.crack && frame >= crackF ? (
        <div style={{ position: 'absolute', left: 60 + tw / 2 - 170, top: groundY - (n + 1) * (bh + gap) - 10 + interpolate(cp, [0, 1], [-200, 0]), width: 340, height: bh, borderRadius: 18, background: RED, color: C.surface, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 12, fontSize: R ? 32 : 32, fontWeight: 800, border: `3px solid ${C.ink}`, transform: `rotate(${frame >= crackF + 10 ? 8 * fallP : 0}deg) translateY(${frame >= crackF + 10 ? 300 * fallP : 0}px)`, opacity: frame >= crackF + 10 ? 1 - fallP * 0.8 : 1 }}>
          <Icon name="bolt" size={34} strokeWidth={2.6} color={C.surface} progress={cp} />
          {scene.crack.text}
        </div>
      ) : null}
    </div>
  );

  const meter = (
    <div style={{ display: 'flex', flexDirection: R ? 'row' : 'column', alignItems: R ? 'center' : 'flex-start', gap: R ? 22 : 18 }}>
      <div style={{ fontSize: R ? 52 : 64, fontWeight: 780, letterSpacing: '-0.04em', opacity: title }}>{scene.label}</div>
      <div style={{ position: 'relative', width: R ? 360 : 60, height: R ? 40 : 360, borderRadius: 30, background: C.sunken, border: `2px solid ${C.borderStrong}`, overflow: 'hidden' }}>
        <div style={{ position: 'absolute', [R ? 'left' : 'bottom']: 0, [R ? 'top' : 'left']: 0, [R ? 'height' : 'width']: '100%', [R ? 'width' : 'height']: `${meterTarget * 100}%`, background: frame >= crackF + 10 ? RED : C.lime, borderRadius: 30 } as React.CSSProperties} />
      </div>
      <div style={{ fontSize: R ? 30 : 30, fontWeight: 700, color: C.inkSoft, fontVariantNumeric: 'tabular-nums' }}>{Math.round(Math.min(standing, n))}/{n}</div>
    </div>
  );

  return R ? (
    <div style={{ width: 940, fontFamily: FONT, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10 }}>
      {scene.title ? <div style={{ alignSelf: 'flex-start', fontSize: 56, fontWeight: 740, letterSpacing: '-0.035em', opacity: title }}>{scene.title}</div> : null}
      {meter}
      {tower}
    </div>
  ) : (
    <div style={{ width: 1600, fontFamily: FONT, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 90 }}>
      {tower}
      <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
        {scene.title ? <div style={{ fontSize: 40, fontWeight: 700, color: C.inkSoft, opacity: title }}>{scene.title}</div> : null}
        {meter}
      </div>
    </div>
  );
};
