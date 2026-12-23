import React from 'react';
import { Easing, interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';
import { RED } from './Report';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// The customer's path through the store as stations on a track. A marker
// walks the path; at `window` the gap between two stations lights up
// ("the right moment"), and `early` marks the stretch where it's too soon.
export const Journey: React.FC<{ scene: Extract<Scene, { type: 'journey' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const n = scene.stages.length;
  const cue = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const winF = cue(scene.window, 60);
  const earlyF = scene.early ? cue(scene.early, 0) : Infinity;
  const wp = spring({ frame: frame - winF, fps, config: SPRING.pop });
  const ep = spring({ frame: Number.isFinite(earlyF) ? frame - earlyF : -1, fps, config: SPRING.pop });
  const title = spring({ frame, fps, config: SPRING.snappy });
  // marker walks to the window's end station, then waits
  const walk = interpolate(frame, [12, Math.max(13, winF - 4)], [0, scene.window.to], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const len = R ? 760 : 1400;
  const pos = (i: number) => (len * i) / (n - 1);
  const S = 92; // station size

  const station = (s: Extract<Scene, { type: 'journey' }>['stages'][number], i: number) => {
    const reached = walk >= i - 0.02;
    const inWin = i === scene.window.from || i === scene.window.to;
    const p = spring({ frame: frame - 4 - i * 5, fps, config: SPRING.pop });
    return (
      <div key={i} style={{ position: 'absolute', [R ? 'top' : 'left']: pos(i) - S / 2, [R ? 'left' : 'top']: 0, width: S, height: S, borderRadius: '50%', display: 'grid', placeItems: 'center', background: reached ? (inWin && frame >= winF ? C.lime : C.ink) : C.surface, border: `3px solid ${C.ink}`, transform: `scale(${Math.min(1, p)})` }}>
        <Icon name={s.icon ?? 'check'} size={46} color={reached && !(inWin && frame >= winF) ? C.lime : C.ink} progress={1} />
        <div style={{ position: 'absolute', [R ? 'left' : 'top']: S + 14, [R ? 'top' : 'left']: R ? S / 2 - 22 : '50%', transform: R ? 'none' : 'translateX(-50%)', whiteSpace: 'nowrap', fontFamily: FONT, fontSize: R ? 36 : 32, fontWeight: inWin ? 760 : 620, color: C.ink }}>{s.label}</div>
      </div>
    );
  };

  const a = pos(scene.window.from), b = pos(scene.window.to);
  const markerAt = pos(0) + (pos(n - 1) - pos(0)) * (walk / (n - 1));
  return (
    <div style={{ width: R ? 940 : 1560, fontFamily: FONT, display: 'flex', flexDirection: 'column', alignItems: R ? 'flex-start' : 'center', gap: R ? 30 : 70 }}>
      {scene.title ? <div style={{ fontSize: R ? 58 : 66, fontWeight: 740, letterSpacing: '-0.035em', opacity: title, transform: `translateY(${(1 - title) * 20}px)` }}>{scene.title}</div> : null}
      <div style={{ position: 'relative', width: R ? 600 : len, height: R ? len : S + 150, marginLeft: R ? 60 : 0, marginTop: R ? 60 : 40 }}>
        {/* track */}
        <div style={{ position: 'absolute', [R ? 'left' : 'top']: S / 2 - 4, [R ? 'top' : 'left']: 0, [R ? 'width' : 'height']: 8, [R ? 'height' : 'width']: len, background: C.borderStrong, borderRadius: 4 }} />
        {/* too early stretch */}
        {scene.early ? <div style={{ position: 'absolute', [R ? 'left' : 'top']: S / 2 - 7, [R ? 'top' : 'left']: pos(scene.early.from), [R ? 'width' : 'height']: 14, [R ? 'height' : 'width']: (pos(scene.early.to) - pos(scene.early.from)) * Math.min(1, ep), background: `repeating-linear-gradient(45deg, ${RED}CC 0 10px, ${RED}33 10px 20px)`, borderRadius: 7 }} /> : null}
        {/* right-moment window */}
        <div style={{ position: 'absolute', [R ? 'left' : 'top']: S / 2 - 12, [R ? 'top' : 'left']: a, [R ? 'width' : 'height']: 24, [R ? 'height' : 'width']: (b - a) * Math.min(1, wp), background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 12, opacity: frame >= winF ? 1 : 0 }} />
        {scene.stages.map(station)}
        {/* walking customer */}
        <div style={{ position: 'absolute', [R ? 'top' : 'left']: markerAt - 26, [R ? 'left' : 'top']: R ? -70 : -66, width: 52, height: 52, borderRadius: '50%', background: C.lime, border: `3px solid ${C.ink}`, display: 'grid', placeItems: 'center' }}>
          <Icon name="user" size={32} progress={1} />
        </div>
        {/* labels */}
        {frame >= winF ? (
          <div style={{ position: 'absolute', [R ? 'top' : 'left']: (a + b) / 2, [R ? 'left' : 'top']: R ? 330 : S + 70, transform: R ? `translateY(-50%) scale(${Math.min(1, wp)})` : `translateX(-50%) scale(${Math.min(1, wp)})`, whiteSpace: 'nowrap', background: C.ink, color: C.lime, borderRadius: 999, padding: '10px 26px', fontSize: R ? 36 : 38, fontWeight: 780 }}>
            {scene.window.label}
          </div>
        ) : null}
        {scene.early && frame >= earlyF ? (
          <div style={{ position: 'absolute', [R ? 'top' : 'left']: (pos(scene.early.from) + pos(scene.early.to)) / 2, [R ? 'left' : 'top']: R ? 330 : S + 70, transform: R ? `translateY(-50%) scale(${Math.min(1, ep)})` : `translateX(-50%) scale(${Math.min(1, ep)})`, whiteSpace: 'nowrap', border: `4px solid ${RED}`, color: RED, borderRadius: 999, padding: '8px 24px', fontSize: R ? 34 : 36, fontWeight: 780, background: C.surface }}>
            {scene.early.label}
          </div>
        ) : null}
      </div>
    </div>
  );
};
