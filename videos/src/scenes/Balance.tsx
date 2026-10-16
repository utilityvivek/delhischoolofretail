import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

// A balance: the extra price sits on the left pan and tips the beam; each
// benefit added to the right pan swings it back until the benefits outweigh
// the cost. An optional verdict lands under it.
export const Balance: React.FC<{ scene: Extract<Scene, { type: 'balance' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const cue = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const leftF = cue(scene.left, 10);
  const itemF = scene.right.map((it, i) => cue(it, 40 + i * 30));
  const verdictF = scene.verdict ? cue(scene.verdict, 0) : Infinity;
  const vp = spring({ frame: Number.isFinite(verdictF) ? frame - verdictF : -1, fps, config: SPRING.pop });
  // weight: left = 1.5, each benefit = 1
  const lw = spring({ frame: frame - leftF, fps, config: SPRING.soft }) * 1.5;
  const rw = itemF.reduce((s, f) => s + spring({ frame: frame - f, fps, config: SPRING.soft }), 0);
  const angle = Math.max(-14, Math.min(14, (rw - lw) * 7)); // + = right side down
  const W = R ? 940 : 1300;
  const beam = R ? 760 : 980;
  const cx = W / 2, pivotY = R ? 210 : 190;
  const panDrop = R ? 120 : 110;
  const rad = (angle * Math.PI) / 180;
  const end = (side: -1 | 1) => ({ x: cx + side * (beam / 2) * Math.cos(rad), y: pivotY + side * (beam / 2) * Math.sin(rad) });
  const Lp = end(-1), Rp = end(1);
  const panW = R ? 330 : 380;

  const pan = (p: { x: number; y: number }, children: React.ReactNode) => (
    <div style={{ position: 'absolute', left: p.x - panW / 2, top: p.y + panDrop - 20, width: panW, display: 'flex', flexDirection: 'column-reverse', alignItems: 'center', gap: 8 }}>
      <div style={{ width: panW, height: 18, borderRadius: '0 0 60px 60px', background: C.ink }} />
      {children}
    </div>
  );

  return (
    <div style={{ position: 'relative', width: W, height: R ? 900 : 640, fontFamily: FONT }}>
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: 0, textAlign: 'center', fontSize: R ? 56 : 60, fontWeight: 740, letterSpacing: '-0.035em' }}>{scene.title}</div> : null}
      <svg width={W} height={R ? 900 : 640} style={{ position: 'absolute', inset: 0 }}>
        <polygon points={`${cx - 50},${pivotY + 330} ${cx + 50},${pivotY + 330} ${cx},${pivotY}`} fill={C.borderStrong} />
        <line x1={Lp.x} y1={Lp.y} x2={Rp.x} y2={Rp.y} stroke={C.ink} strokeWidth={12} strokeLinecap="round" />
        <circle cx={cx} cy={pivotY} r={16} fill={C.lime} stroke={C.ink} strokeWidth={5} />
        {[Lp, Rp].map((p, k) => (
          <g key={k}>
            <line x1={p.x} y1={p.y} x2={p.x - panW / 2 + 20} y2={p.y + panDrop} stroke={C.inkSoft} strokeWidth={3} />
            <line x1={p.x} y1={p.y} x2={p.x + panW / 2 - 20} y2={p.y + panDrop} stroke={C.inkSoft} strokeWidth={3} />
          </g>
        ))}
      </svg>
      {pan(Lp, frame >= leftF ? (
        <div style={{ background: C.ink, color: C.surface, borderRadius: 18, padding: '14px 26px', textAlign: 'center', transform: `translateY(${(1 - Math.min(1, lw / 1.5)) * -80}px)` }}>
          <div style={{ fontSize: R ? 44 : 48, fontWeight: 800, letterSpacing: '-0.03em' }}>{scene.left.label}</div>
          {scene.left.sub ? <div style={{ fontSize: 24, fontWeight: 600, color: C.mutedSoft }}>{scene.left.sub}</div> : null}
        </div>
      ) : null)}
      {pan(Rp, (
        <>
          {scene.right.map((it, i) => {
            if (frame < itemF[i]) return null;
            const p = spring({ frame: frame - itemF[i], fps, config: SPRING.pop });
            return (
              <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 10, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 16, padding: '8px 18px 8px 10px', fontSize: R ? 30 : 30, fontWeight: 740, whiteSpace: 'nowrap', transform: `translateY(${(1 - p) * -60}px)`, opacity: Math.min(1, p * 2) }}>
                <Icon name="check" size={26} strokeWidth={2.8} progress={p} />
                {it.text}
              </div>
            );
          })}
        </>
      ))}
      {scene.verdict && frame >= verdictF ? (
        <div style={{ position: 'absolute', left: '50%', bottom: R ? 40 : 0, transform: `translateX(-50%) scale(${interpolate(vp, [0, 1], [0.7, 1])})`, whiteSpace: 'nowrap', background: C.ink, color: C.lime, borderRadius: 999, padding: '12px 30px', fontSize: R ? 36 : 40, fontWeight: 780 }}>
          {scene.verdict.text}
        </div>
      ) : null}
    </div>
  );
};
