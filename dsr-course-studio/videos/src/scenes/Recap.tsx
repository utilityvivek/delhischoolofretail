import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { PriceTag } from '../components/PriceTag';
import { KineticText } from '../components/KineticText';
import type { Scene } from '../types';

// One-line recap on a price tag, so the takeaway looks like the site.
export const Recap: React.FC<{ scene: Extract<Scene, { type: 'recap' }> }> = ({ scene }) => {
  const { frame, fps } = useScene();
  const L = useLayout();
  const p = spring({ frame: frame - 2, fps, config: SPRING.pop });
  const head = spring({ frame: frame - 8, fps, config: SPRING.snappy });
  const s = L.isReel ? 1.2 : 1.15;
  if (scene.variant === 'ink') {
    // poster style: ink card, white words, lime marker, optional chips
    const R = L.isReel;
    return (
      <div
        style={{
          position: 'relative', overflow: 'hidden', width: R ? 940 : 1400, background: C.ink, borderRadius: 44,
          padding: R ? '70px 56px 64px' : '64px 84px 70px', fontFamily: FONT,
          opacity: Math.min(1, p * 2), transform: `scale(${interpolate(p, [0, 1], [0.88, 1])})`,
        }}
      >
        <div style={{ position: 'absolute', right: -150, top: -150, width: 340, height: 340, borderRadius: '50%', border: `24px solid ${C.lime}`, opacity: head }} />
        <div style={{ position: 'relative', fontSize: R ? 32 : 30, fontWeight: 720, letterSpacing: '0.1em', textTransform: 'uppercase', color: C.lime, marginBottom: 26, opacity: head }}>{scene.head}</div>
        <KineticText text={scene.text} highlight={scene.highlight} size={R ? 76 : 86} delay={10} stagger={2} lineHeight={1.1} color={C.surface} hlColor={C.ink} maxWidth={R ? 760 : 1060} />
        {scene.chips ? (
          <div style={{ position: 'relative', display: 'flex', flexWrap: 'wrap', gap: 16, marginTop: R ? 44 : 46 }}>
            {scene.chips.map((c, i) => {
              const cp = spring({ frame: frame - 34 - i * 8, fps, config: SPRING.pop });
              return (
                <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 14, borderRadius: 999, padding: '12px 28px 12px 14px', background: 'rgba(255,255,255,0.08)', border: '2px solid rgba(255,255,255,0.18)', color: C.surface, fontSize: R ? 36 : 38, fontWeight: 680, opacity: Math.min(1, cp * 2), transform: `scale(${interpolate(cp, [0, 1], [0.8, 1])})` }}>
                  <span style={{ width: 46, height: 46, borderRadius: '50%', background: C.lime, color: C.ink, display: 'grid', placeItems: 'center', fontSize: 26, fontWeight: 780 }}>{i + 1}</span>
                  {c}
                </div>
              );
            })}
          </div>
        ) : null}
      </div>
    );
  }
  return (
    <div style={{ transform: `scale(${interpolate(p, [0, 1], [0.85, 1])}) rotate(${interpolate(p, [0, 1], [4, 0])}deg)`, opacity: Math.min(1, p * 2) }}>
      <PriceTag head={scene.head} width={L.isReel ? 860 : 1180} scale={s} headProgress={head}>
        <div style={{ padding: `${34 * s}px ${40 * s}px ${40 * s}px`, fontFamily: FONT }}>
          <KineticText text={scene.text} highlight={scene.highlight} size={(L.isReel ? 64 : 68) * s} delay={10} stagger={2} lineHeight={1.12} />
        </div>
      </PriceTag>
    </div>
  );
};
