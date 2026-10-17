import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

// Technique cards: the fronts (name + what it is) deal in face up, then each
// card turns over on its cue to show an example line on its dark back.
export const FlipCards: React.FC<{ scene: Extract<Scene, { type: 'flipcards' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const n = scene.cards.length;
  const flipF = scene.cards.map((c, i) => at(c.at, 40 + i * 50) + Math.round((c.delay ?? 0) * fps));
  const title = spring({ frame, fps, config: SPRING.snappy });
  const W = R ? 940 : 1580;
  const gap = R ? 22 : 30;
  const cw = R ? W : (W - (n - 1) * gap) / n;
  const ch = R ? 236 : 430;

  return (
    <div style={{ width: W, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: R ? 26 : 34 }}>
      {scene.title ? <div style={{ fontSize: R ? 56 : 62, fontWeight: 740, letterSpacing: '-0.035em', textAlign: R ? 'left' : 'center', opacity: title }}>{scene.title}</div> : null}
      <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', gap }}>
        {scene.cards.map((c, i) => {
          const deal = spring({ frame: frame - 6 - i * 6, fps, config: SPRING.soft });
          const fp = spring({ frame: frame - flipF[i], fps, config: { damping: 16, stiffness: 120, mass: 0.9 } });
          const rot = interpolate(fp, [0, 1], [0, 180]);
          const lift = Math.sin(Math.PI * Math.min(1, fp)) * 30;
          const face: React.CSSProperties = { position: 'absolute', inset: 0, borderRadius: 30, backfaceVisibility: 'hidden', WebkitBackfaceVisibility: 'hidden', display: 'flex', padding: R ? '24px 30px' : '34px 34px' };
          return (
            <div key={i} style={{ width: cw, height: ch, perspective: 1800, opacity: Math.min(1, deal * 1.5), transform: `translateY(${(1 - deal) * 50}px)` }}>
              <div style={{ position: 'relative', width: '100%', height: '100%', transformStyle: 'preserve-3d', transform: `translateZ(${lift}px) ${R ? 'rotateX' : 'rotateY'}(${R ? -rot : rot}deg)` }}>
                {/* front */}
                <div style={{ ...face, background: C.surface, border: `2px solid ${C.borderStrong}`, flexDirection: R ? 'row' : 'column', alignItems: R ? 'center' : 'flex-start', gap: R ? 24 : 18 }}>
                  <div style={{ width: R ? 90 : 96, height: R ? 90 : 96, borderRadius: 26, background: C.lime, border: `3px solid ${C.ink}`, display: 'grid', placeItems: 'center', flexShrink: 0 }}>
                    <Icon name={c.icon ?? 'chat'} size={R ? 50 : 54} strokeWidth={2.2} />
                  </div>
                  <div>
                    <div style={{ fontSize: R ? 26 : 26, fontWeight: 760, letterSpacing: '0.1em', textTransform: 'uppercase', color: C.muted }}>{`Tareeka ${i + 1}`}</div>
                    <div style={{ fontSize: R ? 50 : 56, fontWeight: 790, letterSpacing: '-0.035em', lineHeight: 1.05, marginTop: 4 }}>{c.front}</div>
                    {c.sub ? <div style={{ fontSize: R ? 30 : 32, fontWeight: 580, color: C.inkSoft, lineHeight: 1.25, marginTop: 10 }}>{c.sub}</div> : null}
                  </div>
                </div>
                {/* back */}
                <div style={{ ...face, background: C.ink, color: C.surface, transform: R ? 'rotateX(180deg)' : 'rotateY(180deg)', flexDirection: 'column', justifyContent: 'center', gap: 12 }}>
                  <div style={{ fontSize: R ? 26 : 26, fontWeight: 760, letterSpacing: '0.1em', textTransform: 'uppercase', color: C.lime }}>{c.front}</div>
                  <div style={{ display: 'flex', gap: 10 }}>
                    <span style={{ color: C.lime, fontSize: R ? 70 : 80, lineHeight: 0.8, fontWeight: 800 }}>“</span>
                    <span style={{ fontSize: R ? 40 : 42, fontWeight: 700, letterSpacing: '-0.02em', lineHeight: 1.25 }}>{c.back}</span>
                  </div>
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};
