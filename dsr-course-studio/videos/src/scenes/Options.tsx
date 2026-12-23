import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

export const optionDelay = (i: number) => 8 + i * 10;

// A short, honest comparison: two or three option cards, then one gets the
// "for you" ribbon and the reasons that tie it to the customer's needs.
export const Options: React.FC<{ scene: Extract<Scene, { type: 'options' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const starts = scene.items.map((it, i) => at(it.at, optionDelay(i)));
  const pickF = at(scene.pick.at, 60);
  const pp = spring({ frame: Number.isFinite(pickF) ? frame - pickF : -1, fps, config: SPRING.pop });
  const title = spring({ frame, fps, config: SPRING.snappy });
  const picked = frame >= pickF;

  return (
    <div style={{ width: R ? 940 : 1560, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: R ? 26 : 34 }}>
      {scene.title ? <div style={{ fontSize: R ? 58 : 64, fontWeight: 740, letterSpacing: '-0.035em', textAlign: R ? 'left' : 'center', opacity: title }}>{scene.title}</div> : null}
      <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 16 : 30, alignItems: 'stretch' }}>
        {scene.items.map((it, i) => {
          const p = spring({ frame: frame - starts[i], fps, config: SPRING.pop });
          const win = i === scene.pick.index;
          const dim = picked && !win ? interpolate(pp, [0, 1], [1, 0.5]) : 1;
          return (
            <div
              key={i}
              style={{
                position: 'relative', flex: 1, borderRadius: 30, padding: R ? '22px 28px' : '34px 32px',
                background: picked && win ? C.lime : C.surface, border: `${picked && win ? 4 : 2}px solid ${picked && win ? C.ink : C.borderStrong}`,
                opacity: (frame >= starts[i] ? Math.min(1, p * 2) : 0) * dim,
                transform: `translateY(${(1 - p) * 40}px) scale(${picked && win ? 1 + 0.04 * pp : 1})`,
                boxShadow: picked && win ? '0 40px 70px -40px rgba(21,23,28,0.5)' : 'none',
                display: 'flex', flexDirection: R ? 'row' : 'column', gap: R ? 22 : 16, alignItems: R ? 'center' : 'stretch',
              }}
            >
              <div style={{ fontSize: R ? 40 : 46, fontWeight: 780, letterSpacing: '-0.03em', minWidth: R ? 190 : 0 }}>{it.name}</div>
              <div style={{ display: 'flex', flexDirection: 'column', gap: R ? 4 : 10 }}>
                {it.points.map((pt, k) => (
                  <div key={k} style={{ fontSize: R ? 28 : 32, fontWeight: 600, color: C.inkSoft, display: 'flex', gap: 10, alignItems: 'baseline' }}>
                    <span style={{ width: 8, height: 8, borderRadius: '50%', background: C.ink, flexShrink: 0, transform: 'translateY(-4px)' }} />
                    {pt}
                  </div>
                ))}
              </div>
              {picked && win ? (
                <div style={{ position: 'absolute', right: R ? 18 : 24, top: R ? -22 : -26, display: 'flex', alignItems: 'center', gap: 8, background: C.ink, color: C.lime, borderRadius: 999, padding: '8px 20px 8px 10px', fontSize: R ? 28 : 30, fontWeight: 780, transform: `scale(${interpolate(pp, [0, 1], [0.5, 1])}) rotate(3deg)` }}>
                  <Icon name="star" size={30} color={C.lime} progress={pp} />
                  {scene.pick.label}
                </div>
              ) : null}
            </div>
          );
        })}
      </div>
      {scene.pick.reasons ? (
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: 14, justifyContent: R ? 'flex-start' : 'center' }}>
          {scene.pick.reasons.map((r, k) => {
            const f = pickF + 14 + k * 12;
            const rp = spring({ frame: frame - f, fps, config: SPRING.pop });
            return (
              <div key={k} style={{ display: 'flex', alignItems: 'center', gap: 10, background: C.ink, color: C.surface, borderRadius: 999, padding: '10px 24px 10px 12px', fontSize: R ? 30 : 32, fontWeight: 680, opacity: frame >= f ? Math.min(1, rp * 2) : 0, transform: `translateY(${(1 - rp) * 16}px)` }}>
                <span style={{ width: 34, height: 34, borderRadius: '50%', background: C.lime, display: 'grid', placeItems: 'center' }}>
                  <Icon name="check" size={22} strokeWidth={2.8} progress={rp} />
                </span>
                {r}
              </div>
            );
          })}
        </div>
      ) : null}
    </div>
  );
};
