import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';
import { RED } from './Report';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// Say it better: a pushy line appears, gets struck out and shrinks away;
// the helpful version types in underneath, with its key phrases marked.
export const Rewrite: React.FC<{ scene: Extract<Scene, { type: 'rewrite' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const badF = at(scene.bad.at, 8);
  const goodF = at(scene.good.at, 60);
  const noteF = scene.note ? at(scene.note.at, goodF + 60) : Infinity;
  const bp = spring({ frame: frame - badF, fps, config: SPRING.snappy });
  const strike = interpolate(frame - goodF, [0, 10], [0, 1], clamp);
  const shrink = interpolate(frame - goodF, [6, 20], [0, 1], clamp);
  const gp = spring({ frame: frame - goodF - 8, fps, config: SPRING.soft });
  const np = spring({ frame: Number.isFinite(noteF) ? frame - noteF : -1, fps, config: SPRING.pop });
  const chars = Math.floor(interpolate(frame - goodF - 10, [0, Math.max(30, scene.good.text.length * 0.9)], [0, scene.good.text.length], clamp));
  const typed = scene.good.text.slice(0, chars);
  const typing = chars < scene.good.text.length;
  const fs = R ? 46 : 50;

  // mark highlight phrases inside the typed text
  const marked = (() => {
    const parts: { t: string; hl: boolean }[] = [];
    let rest = typed;
    const hls = scene.good.highlights ?? [];
    while (rest.length) {
      let best = -1, hl = '';
      for (const h of hls) {
        const k = rest.indexOf(h);
        if (k >= 0 && (best < 0 || k < best)) { best = k; hl = h; }
      }
      if (best < 0) { parts.push({ t: rest, hl: false }); break; }
      if (best > 0) parts.push({ t: rest.slice(0, best), hl: false });
      parts.push({ t: hl, hl: true });
      rest = rest.slice(best + hl.length);
    }
    return parts;
  })();

  return (
    <div style={{ width: R ? 940 : 1400, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: R ? 22 : 26 }}>
      {scene.title ? <div style={{ fontSize: R ? 56 : 62, fontWeight: 740, letterSpacing: '-0.035em' }}>{scene.title}</div> : null}
      <div
        style={{
          position: 'relative', alignSelf: 'flex-start', maxWidth: '100%', background: C.surface, border: `2px solid ${C.borderStrong}`, borderRadius: 28,
          padding: R ? '22px 28px' : '24px 32px', opacity: (frame >= badF ? Math.min(1, bp * 2) : 0) * interpolate(shrink, [0, 1], [1, 0.55]),
          transform: `scale(${interpolate(shrink, [0, 1], [1, 0.82])})`, transformOrigin: 'left top',
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', gap: 10, fontSize: R ? 26 : 26, fontWeight: 760, color: RED, letterSpacing: '0.08em', textTransform: 'uppercase', marginBottom: 8 }}>
          <Icon name="cross" size={26} color={RED} strokeWidth={2.6} progress={1} /> {scene.bad.label ?? 'Yeh nahi'}
        </div>
        <div style={{ position: 'relative', fontSize: fs * 0.9, fontWeight: 620, color: C.inkSoft, lineHeight: 1.2 }}>
          {scene.bad.text}
          <div style={{ position: 'absolute', left: 0, top: '50%', height: 5, width: `${strike * 100}%`, background: RED, borderRadius: 3 }} />
        </div>
      </div>
      <div
        style={{
          background: C.ink, color: C.surface, borderRadius: 32, padding: R ? '28px 32px' : '32px 40px', minHeight: R ? 360 : 250,
          opacity: frame >= goodF + 8 ? Math.min(1, gp * 2) : 0, transform: `translateY(${(1 - gp) * 30}px)`,
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', gap: 10, fontSize: 26, fontWeight: 760, color: C.lime, letterSpacing: '0.08em', textTransform: 'uppercase', marginBottom: 12 }}>
          <Icon name="check" size={26} color={C.lime} strokeWidth={2.6} progress={1} /> {scene.good.label ?? 'Balki'}
        </div>
        <div style={{ fontSize: fs, fontWeight: 680, lineHeight: 1.28, letterSpacing: '-0.015em' }}>
          {marked.map((p, i) => (p.hl ? <span key={i} style={{ background: C.lime, color: C.ink, borderRadius: 8, padding: '0 6px', boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone' }}>{p.t}</span> : <span key={i}>{p.t}</span>))}
          {typing ? <span style={{ display: 'inline-block', width: 4, height: fs, background: C.lime, marginLeft: 4, verticalAlign: 'text-bottom', opacity: Math.floor(frame / 8) % 2 ? 1 : 0.2 }} /> : null}
        </div>
      </div>
      {scene.note ? (
        <div style={{ alignSelf: R ? 'flex-start' : 'center', display: 'flex', alignItems: 'center', gap: 14, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '10px 28px', fontSize: R ? 36 : 40, fontWeight: 760, opacity: frame >= noteF ? Math.min(1, np * 2) : 0, transform: `scale(${interpolate(np, [0, 1], [0.7, 1])})` }}>
          {scene.note.text}
        </div>
      ) : null}
    </div>
  );
};
