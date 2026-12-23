import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { AirFryer } from '../components/AirFryer';
import type { Scene } from '../types';

// Choice overload, then the cure: a wall of options pops in, and on the
// "narrow" cue every option but the kept ones fades away while the kept two
// glide to the centre, grow, and face off over a VS badge. A counter chip
// flips from the full count to the short list.
export const Narrow: React.FC<{ scene: Extract<Scene, { type: 'narrow' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const n = scene.items.length;
  const cols = R ? 3 : 6;
  const tw = R ? 290 : 232, th = R ? 196 : 250, gap = R ? 20 : 22;
  const rows = Math.ceil(n / cols);
  const gridW = cols * tw + (cols - 1) * gap;
  const W = R ? 940 : 1560;
  const top0 = R ? 96 : 84;
  const H = top0 + rows * th + (rows - 1) * gap;
  const narrowF = at(scene.narrow.at, 90) + Math.round((scene.narrow.delay ?? 0) * fps);
  const np = spring({ frame: frame - narrowF, fps, config: SPRING.soft });
  const vs = spring({ frame: frame - narrowF - 14, fps, config: SPRING.pop });
  const flip = interpolate(frame - narrowF, [0, 8], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const finalScale = R ? 1.45 : 1.55;
  const finalDx = R ? 232 : 320;
  const cy = top0 + (rows * th + (rows - 1) * gap) / 2;

  return (
    <div style={{ position: 'relative', width: W, height: H, fontFamily: FONT }}>
      {scene.counter ? (
        <div style={{ position: 'absolute', left: R ? 0 : (W - gridW) / 2, top: 0, display: 'flex', alignItems: 'center', gap: 14, background: frame >= narrowF ? C.lime : C.ink, color: frame >= narrowF ? C.ink : C.surface, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '10px 28px', fontSize: R ? 36 : 36, fontWeight: 780, transform: `scaleY(${frame >= narrowF ? Math.max(0.2, flip) : 1})` }}>
          {frame >= narrowF ? scene.counter.to : scene.counter.from}
        </div>
      ) : null}
      {scene.items.map((it, i) => {
        const r = Math.floor(i / cols), c = i % cols;
        const gx = (W - gridW) / 2 + c * (tw + gap) + tw / 2;
        const gy = top0 + r * (th + gap) + th / 2;
        const kept = scene.keep.indexOf(i);
        const appear = spring({ frame: frame - 4 - i * 2, fps, config: SPRING.pop });
        let x = gx, y = gy, s = Math.min(1, appear), o = Math.min(1, appear * 1.5);
        if (kept >= 0) {
          const fx = W / 2 + (kept === 0 ? -finalDx : finalDx);
          x = interpolate(np, [0, 1], [gx, fx]);
          y = interpolate(np, [0, 1], [gy, cy]);
          s = s * interpolate(np, [0, 1], [1, finalScale]);
        } else {
          o = o * (1 - np);
          s = s * (1 - 0.15 * np);
        }
        if (o <= 0.01) return null;
        const on = kept >= 0 && frame >= narrowF;
        return (
          <div key={i} style={{ position: 'absolute', left: x - tw / 2, top: y - th / 2, width: tw, height: th, transform: `scale(${s})`, opacity: o, zIndex: kept >= 0 ? 2 : 1 }}>
            <div style={{ width: '100%', height: '100%', background: C.surface, border: `${on ? 3 : 2}px solid ${on ? C.ink : C.borderStrong}`, borderRadius: 24, display: 'flex', flexDirection: R ? 'row' : 'column', alignItems: 'center', justifyContent: 'center', gap: R ? 18 : 10, padding: 14, boxShadow: on ? '0 30px 50px -30px rgba(21,23,28,0.45)' : 'none' }}>
              <AirFryer size={R ? 92 : 104} color={it.color ?? C.ink} big={it.big} />
              <div style={{ textAlign: R ? 'left' : 'center' }}>
                <div style={{ fontSize: R ? 34 : 32, fontWeight: 780, letterSpacing: '-0.03em', lineHeight: 1.1 }}>{it.label}</div>
                {it.sub ? <div style={{ fontSize: R ? 26 : 25, fontWeight: 620, color: C.inkSoft, marginTop: 2 }}>{it.sub}</div> : null}
              </div>
            </div>
          </div>
        );
      })}
      {frame >= narrowF + 14 ? (
        <div style={{ position: 'absolute', left: W / 2 - 60, top: cy - 60, width: 120, height: 120, borderRadius: '50%', background: C.lime, border: `4px solid ${C.ink}`, display: 'grid', placeItems: 'center', fontSize: 46, fontWeight: 800, letterSpacing: '-0.04em', zIndex: 3, transform: `scale(${vs}) rotate(${(1 - vs) * -40}deg)` }}>VS</div>
      ) : null}
    </div>
  );
};
