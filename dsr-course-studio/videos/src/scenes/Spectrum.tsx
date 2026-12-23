import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';
import { RED } from './Report';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// A scale from pressure (red) to help (lime). Each line the associate might
// say drops onto its place on the scale with a pin; the pressure ones carry a
// red cross tag, the helpful ones a lime tick tag. Horizontal on landscape,
// vertical (pressure at the top) on reels.
export const Spectrum: React.FC<{ scene: Extract<Scene, { type: 'spectrum' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const starts = scene.items.map((it, i) => at(it.at, 30 + i * 40) + Math.round((it.delay ?? 0) * fps));
  const barP = interpolate(frame, [4, 26], [0, 1], clamp);
  const title = spring({ frame, fps, config: SPRING.snappy });
  const W = R ? 940 : 1580;
  const titleH = scene.title ? (R ? 160 : 100) : 0;
  const H = R ? 760 : 560;
  const grad = `linear-gradient(${R ? '180deg' : '90deg'}, ${RED}, #E6B422 50%, ${C.lime})`;

  const card = (it: Extract<Scene, { type: 'spectrum' }>['items'][number], i: number) => {
    if (frame < starts[i]) return null;
    const p = spring({ frame: frame - starts[i], fps, config: SPRING.snappy });
    const bad = it.pos < 0.5;
    const accent = bad ? RED : C.ink;
    const tagEl = (
      <span style={{ display: 'inline-flex', alignItems: 'center', gap: 8, marginTop: 10, background: bad ? C.surface : C.lime, border: `3px solid ${accent}`, color: accent, borderRadius: 999, padding: '4px 16px 4px 10px', fontSize: R ? 26 : 26, fontWeight: 780 }}>
        <Icon name={bad ? 'cross' : 'check'} size={24} strokeWidth={3} color={accent} progress={p} />
        {it.tag}
      </span>
    );
    const body = (
      <div style={{ background: C.surface, border: `${bad ? 3 : 3}px solid ${accent}`, borderRadius: 24, padding: R ? '16px 22px' : '18px 24px', boxShadow: '0 24px 40px -30px rgba(21,23,28,0.45)' }}>
        <div style={{ fontSize: R ? 34 : 34, fontWeight: 720, letterSpacing: '-0.02em', lineHeight: 1.22 }}>“{it.quote}”</div>
        {tagEl}
      </div>
    );
    if (R) {
      const cardH = 170;
      const y = Math.max(cardH / 2, Math.min(H - cardH / 2, it.pos * H));
      return (
        <React.Fragment key={i}>
          <div style={{ position: 'absolute', left: 30, top: titleH + it.pos * H - 14, width: 28, height: 28, borderRadius: '50%', background: C.surface, border: `5px solid ${C.ink}`, transform: `scale(${p})` }} />
          <div style={{ position: 'absolute', left: 58, top: titleH + it.pos * H - 2, width: 56 * p, height: 4, background: C.ink }} />
          <div style={{ position: 'absolute', left: 110, top: titleH + y - cardH / 2, width: W - 110, opacity: Math.min(1, p * 1.6), transform: `translateX(${(1 - p) * 40}px)` }}>{body}</div>
        </React.Fragment>
      );
    }
    const cardW = 470;
    const bx = it.pos * W;
    const x = Math.max(0, Math.min(W - cardW, bx - cardW / 2));
    const above = i % 2 === 0;
    const barY = titleH + H / 2;
    return (
      <React.Fragment key={i}>
        <div style={{ position: 'absolute', left: bx - 16, top: barY - 16, width: 32, height: 32, borderRadius: '50%', background: C.surface, border: `6px solid ${C.ink}`, transform: `scale(${p})`, zIndex: 2 }} />
        <div style={{ position: 'absolute', left: bx - 2, top: above ? barY - 70 * p : barY + 16, width: 4, height: 70 * p - (above ? 0 : 16), background: C.ink }} />
        <div style={{ position: 'absolute', left: x, [above ? 'bottom' : 'top']: above ? H + titleH - barY + 66 : barY + 66, width: cardW, opacity: Math.min(1, p * 1.6), transform: `translateY(${(1 - p) * (above ? -30 : 30)}px)` } as React.CSSProperties}>{body}</div>
      </React.Fragment>
    );
  };

  const endLabel = (t: string, i: 0 | 1, style: React.CSSProperties) => (
    <div style={{ position: 'absolute', ...style, display: 'inline-flex', alignItems: 'center', gap: 8, borderRadius: 999, padding: '6px 18px', fontSize: R ? 28 : 28, fontWeight: 800, letterSpacing: '0.04em', textTransform: 'uppercase', background: i === 0 ? RED : C.lime, color: i === 0 ? C.surface : C.ink, border: `3px solid ${i === 0 ? RED : C.ink}`, opacity: barP }}>{t}</div>
  );

  return (
    <div style={{ position: 'relative', width: W, height: titleH + H, fontFamily: FONT }}>
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: 0, textAlign: R ? 'left' : 'center', fontSize: R ? 56 : 60, fontWeight: 740, letterSpacing: '-0.035em', opacity: title }}>{scene.title}</div> : null}
      {R ? (
        <>
          <div style={{ position: 'absolute', left: 36, top: titleH, width: 16, height: H * barP, borderRadius: 8, background: grad }} />
          {endLabel(scene.ends[0], 0, { left: 0, top: titleH - 56 })}
          {endLabel(scene.ends[1], 1, { left: 0, top: titleH + H + 14 })}
        </>
      ) : (
        <>
          <div style={{ position: 'absolute', left: 0, top: titleH + H / 2 - 10, width: W * barP, height: 20, borderRadius: 10, background: grad }} />
          {endLabel(scene.ends[0], 0, { left: 0, top: titleH + H / 2 + 26 })}
          {endLabel(scene.ends[1], 1, { right: 0, top: titleH + H / 2 - 74 })}
        </>
      )}
      {scene.items.map(card)}
    </div>
  );
};
