import React from 'react';
import { Easing, interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// A cycle drawn as a ring of stations. Each station lights on its cue and the
// arc to it draws in; a customer token walks the ring station by station.
// On the spin cue the token keeps circling on its own and the centre counter
// counts the visits up.
export const Loop: React.FC<{ scene: Extract<Scene, { type: 'loop' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const n = scene.nodes.length;
  const nodeF = scene.nodes.map((nd, i) => at(nd.at, 20 + i * 30) + Math.round((nd.delay ?? 0) * fps));
  const spinF = scene.spin ? at(scene.spin.at, 200) + Math.round((scene.spin.delay ?? 0) * fps) : Infinity;
  const W = R ? 940 : 1600, H = R ? 900 : 620;
  const r = R ? 290 : 220;
  const cx = W / 2, cy = R ? 440 : H / 2 + 6;
  const ang = (i: number) => -Math.PI / 2 + (2 * Math.PI * i) / n; // start at the top, clockwise
  const pos = (t: number) => ({ x: cx + r * Math.cos(-Math.PI / 2 + 2 * Math.PI * t), y: cy + r * Math.sin(-Math.PI / 2 + 2 * Math.PI * t) });
  const title = spring({ frame, fps, config: SPRING.snappy });

  // token: steps to each lit station, then loops after spin
  let t = 0;
  scene.nodes.forEach((_, i) => {
    if (i === 0) return;
    t += interpolate(frame, [nodeF[i] - 12, nodeF[i]], [0, 1 / n], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  });
  const lapF = Math.round(fps * 1.6);
  let visits = 1;
  if (Number.isFinite(spinF) && frame > spinF) {
    const into = frame - spinF;
    // first finish the lap back to the start, then keep circling
    t += Math.min(1, into / (lapF / n)) / n;
    const rest = Math.max(0, into - lapF / n);
    t += rest / lapF;
    visits = into < lapF / n ? 1 : 2 + Math.floor(rest / lapF);
  }
  const tok = pos(t % 1);
  const lit = (i: number) => frame >= nodeF[i];
  const vp = spring({ frame: Number.isFinite(spinF) ? frame - spinF : -1, fps, config: SPRING.pop });

  return (
    <div style={{ position: 'relative', width: W, height: H + (scene.title ? (R ? 90 : 0) : 0), fontFamily: FONT }}>
      {scene.title ? <div style={{ position: R ? 'relative' : 'absolute', left: 0, top: 0, fontSize: R ? 56 : 60, fontWeight: 740, letterSpacing: '-0.035em', opacity: title, height: R ? 90 : undefined }}>{scene.title}</div> : null}
      <div style={{ position: 'absolute', left: 0, top: scene.title && R ? 90 : 0, width: W, height: H }}>
        <svg width={W} height={H} style={{ position: 'absolute', inset: 0 }}>
          <circle cx={cx} cy={cy} r={r} stroke={C.sunken} strokeWidth={R ? 22 : 20} fill="none" />
          {scene.nodes.map((_, i) => {
            if (i === 0) return null;
            const p = interpolate(frame, [nodeF[i] - 14, nodeF[i]], [0, 1], clamp);
            if (p <= 0) return null;
            const a0 = ang(i - 1), a1 = a0 + ((2 * Math.PI) / n) * p;
            const p0 = { x: cx + r * Math.cos(a0), y: cy + r * Math.sin(a0) }, p1 = { x: cx + r * Math.cos(a1), y: cy + r * Math.sin(a1) };
            return <path key={i} d={`M${p0.x} ${p0.y} A ${r} ${r} 0 0 1 ${p1.x} ${p1.y}`} stroke={C.ink} strokeWidth={R ? 10 : 9} fill="none" strokeLinecap="round" />;
          })}
          {frame >= spinF ? (() => {
            const p = interpolate(frame - spinF, [0, lapF / n], [0, 1], clamp);
            const a0 = ang(n - 1), a1 = a0 + ((2 * Math.PI) / n) * p;
            const p0 = { x: cx + r * Math.cos(a0), y: cy + r * Math.sin(a0) }, p1 = { x: cx + r * Math.cos(a1), y: cy + r * Math.sin(a1) };
            return <path d={`M${p0.x} ${p0.y} A ${r} ${r} 0 0 1 ${p1.x} ${p1.y}`} stroke={C.ink} strokeWidth={R ? 10 : 9} fill="none" strokeLinecap="round" />;
          })() : null}
        </svg>
        {/* centre */}
        <div style={{ position: 'absolute', left: cx - (R ? 150 : 130), top: cy - (R ? 150 : 130), width: R ? 300 : 260, height: R ? 300 : 260, borderRadius: '50%', background: frame >= spinF ? C.lime : C.surface, border: `3px solid ${C.ink}`, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', transform: `scale(${frame >= spinF ? interpolate(vp, [0, 1], [0.9, 1]) : title})` }}>
          <div style={{ fontSize: R ? 30 : 28, fontWeight: 760, letterSpacing: '0.08em', textTransform: 'uppercase', color: C.inkSoft }}>{scene.centerLabel ?? 'Visit'}</div>
          <div style={{ fontSize: R ? 120 : 110, fontWeight: 800, letterSpacing: '-0.05em', lineHeight: 1, fontVariantNumeric: 'tabular-nums' }}>{visits}</div>
        </div>
        {/* stations */}
        {scene.nodes.map((nd, i) => {
          const a = ang(i);
          const x = cx + r * Math.cos(a), y = cy + r * Math.sin(a);
          const p = spring({ frame: frame - nodeF[i], fps, config: SPRING.pop });
          const on = lit(i);
          const sz = R ? 104 : 96;
          const side = Math.abs(Math.cos(a)) > 0.5 ? (Math.cos(a) > 0 ? 'right' : 'left') : Math.sin(a) < 0 ? 'top' : 'bottom';
          const labelStyle: React.CSSProperties = R
            ? { left: '50%', top: sz + 10, transform: 'translateX(-50%)', textAlign: 'center' }
            : side === 'top' ? { left: '50%', bottom: sz + 12, transform: 'translateX(-50%)', textAlign: 'center' }
              : side === 'bottom' ? { left: '50%', top: sz + 12, transform: 'translateX(-50%)', textAlign: 'center' }
                : side === 'right' ? { left: sz + 18, top: '50%', transform: 'translateY(-50%)' }
                  : { right: sz + 18, top: '50%', transform: 'translateY(-50%)', textAlign: 'right' };
          return (
            <div key={i} style={{ position: 'absolute', left: x - sz / 2, top: y - sz / 2, width: sz, height: sz }}>
              <div style={{ width: sz, height: sz, borderRadius: '50%', background: on ? C.ink : C.surface, border: `3px solid ${on ? C.ink : C.borderStrong}`, display: 'grid', placeItems: 'center', transform: `scale(${on ? interpolate(p, [0, 1], [0.7, 1]) : 0.85})` }}>
                <Icon name={nd.icon ?? 'check'} size={R ? 54 : 50} strokeWidth={2.2} color={on ? C.lime : C.mutedSoft} progress={on ? p : 1} />
              </div>
              <div style={{ position: 'absolute', ...labelStyle, whiteSpace: 'nowrap', fontSize: R ? 34 : 36, fontWeight: on ? 780 : 600, color: on ? C.ink : C.mutedSoft, letterSpacing: '-0.02em', opacity: on ? 1 : 0.6, ...(R ? { background: C.paper, borderRadius: 999, padding: '4px 16px', border: `2px solid ${on ? C.ink : C.border}` } : {}) }}>{nd.label}</div>
            </div>
          );
        })}
        {/* token */}
        {frame >= nodeF[0] ? (
          <div style={{ position: 'absolute', left: tok.x - 30, top: tok.y - 30, width: 60, height: 60, borderRadius: '50%', background: C.lime, border: `4px solid ${C.ink}`, display: 'grid', placeItems: 'center', boxShadow: '0 10px 20px -10px rgba(21,23,28,0.5)' }}>
            <Icon name="user" size={34} strokeWidth={2.4} />
          </div>
        ) : null}
      </div>
    </div>
  );
};
