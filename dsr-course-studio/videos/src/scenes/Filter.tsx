import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';
import { RED } from './Report';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// Shortlisting: a wall of product cards; each filter (a customer answer)
// lands as a chip and greys out the cards it rules out, while a counter
// ticks down. `wobble` shakes the full wall (too many choices); `pick`
// crowns the final suggestion.
export const Filter: React.FC<{ scene: Extract<Scene, { type: 'filter' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const cue = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const fF = (scene.filters ?? []).map((f, i) => cue(f, 40 + i * 40));
  const pickF = scene.pick ? cue(scene.pick, 0) : Infinity;
  const wobF = scene.wobble ? at(scene.wobble, 0) : Infinity;
  const outAt = (c: { out?: number }) => (c.out !== undefined && fF[c.out] !== undefined ? fF[c.out] : Infinity);
  const left = scene.cards.filter((c) => frame < outAt(c)).length;
  const cols = R ? 3 : 6;
  const cw = R ? 290 : 250;
  const ch = R ? 150 : 150;
  const head = spring({ frame, fps, config: SPRING.snappy });

  return (
    <div style={{ width: R ? 940 : 1600, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: R ? 22 : 24 }}>
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 20, flexWrap: 'wrap', opacity: head }}>
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: 12, flex: 1 }}>
          {scene.title && !(scene.filters ?? []).some((_, i) => frame >= fF[i]) ? (
            <div style={{ fontSize: R ? 50 : 54, fontWeight: 760, letterSpacing: '-0.03em' }}>{scene.title}</div>
          ) : null}
          {(scene.filters ?? []).map((f, i) => {
            const p = spring({ frame: frame - fF[i], fps, config: SPRING.pop });
            if (frame < fF[i]) return null;
            return (
              <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 10, background: C.ink, color: C.surface, borderRadius: 999, padding: R ? '10px 22px 10px 12px' : '10px 24px 10px 12px', fontSize: R ? 30 : 32, fontWeight: 700, opacity: Math.min(1, p * 2), transform: `scale(${interpolate(p, [0, 1], [0.7, 1])})` }}>
                <span style={{ width: 36, height: 36, borderRadius: '50%', background: C.lime, color: C.ink, display: 'grid', placeItems: 'center', fontSize: 20, fontWeight: 800 }}>{i + 1}</span>
                {f.text}
              </div>
            );
          })}
        </div>
        <div style={{ display: 'flex', alignItems: 'baseline', gap: 10, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 20, padding: '6px 20px' }}>
          <span style={{ fontSize: R ? 56 : 60, fontWeight: 800, fontVariantNumeric: 'tabular-nums' }}>{left}</span>
          <span style={{ fontSize: R ? 26 : 28, fontWeight: 650 }}>{scene.countLabel ?? 'options'}</span>
        </div>
      </div>
      <div style={{ display: 'grid', gridTemplateColumns: `repeat(${cols}, ${cw}px)`, gap: R ? 14 : 16, justifyContent: 'center' }}>
        {scene.cards.map((c, i) => {
          const p = spring({ frame: frame - 4 - i * 2, fps, config: SPRING.pop });
          const outF = outAt(c);
          const o = Number.isFinite(outF) ? interpolate(frame - outF, [0, 10], [0, 1], clamp) : 0;
          const picked = scene.pick?.index === i && frame >= pickF;
          const pp = spring({ frame: Number.isFinite(pickF) ? frame - pickF : -1, fps, config: SPRING.pop });
          const wob = frame >= wobF && frame < wobF + 40 && o === 0 ? Math.sin((frame - wobF) * 0.9 + i) * 4 * (1 - (frame - wobF) / 40) : 0;
          const survivor = c.out === undefined && (scene.filters ?? []).length > 0 && frame >= fF[fF.length - 1];
          return (
            <div
              key={i}
              style={{
                position: 'relative', height: ch, borderRadius: 22, padding: '16px 18px', display: 'flex', flexDirection: 'column', justifyContent: 'space-between',
                background: picked ? C.lime : C.surface, border: `${picked || survivor ? 4 : 2}px solid ${picked || survivor ? C.ink : C.borderStrong}`,
                opacity: Math.min(1, p * 2) * interpolate(o, [0, 1], [1, 0.28]),
                transform: `scale(${interpolate(o, [0, 1], [1, 0.92]) * (picked ? 1 + 0.06 * pp : 1)}) rotate(${wob}deg)`,
                boxShadow: picked ? '0 30px 60px -30px rgba(21,23,28,0.5)' : 'none',
              }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                <div style={{ fontSize: R ? 40 : 40, fontWeight: 780, letterSpacing: '-0.03em' }}>{c.label}</div>
                {c.price ? <div style={{ fontSize: 26, fontWeight: 760, color: C.inkSoft }}>{c.price}</div> : null}
              </div>
              <div style={{ fontSize: R ? 26 : 26, fontWeight: 600, color: C.inkSoft, lineHeight: 1.2 }}>{c.sub}</div>
              {o > 0 ? <div style={{ position: 'absolute', left: 14, right: 14, top: '50%', height: 5, background: RED, borderRadius: 3, transform: `scaleX(${o}) rotate(-8deg)`, transformOrigin: 'left center', opacity: 0.85 }} /> : null}
              {picked ? (
                <div style={{ position: 'absolute', left: '50%', top: -26, transform: `translateX(-50%) scale(${interpolate(pp, [0, 1], [0.5, 1])})`, display: 'flex', alignItems: 'center', gap: 8, whiteSpace: 'nowrap', background: C.ink, color: C.lime, borderRadius: 999, padding: '6px 16px 6px 8px', fontSize: 24, fontWeight: 760 }}>
                  <Icon name="check" size={26} color={C.lime} strokeWidth={2.8} progress={pp} />
                  {scene.pick?.label ?? 'Aapke liye'}
                </div>
              ) : null}
            </div>
          );
        })}
      </div>
    </div>
  );
};
