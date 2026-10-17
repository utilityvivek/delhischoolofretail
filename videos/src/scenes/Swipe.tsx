import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';
import { RED } from './Report';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// Right or wrong? One statement card at a time: it lands in the middle, gets
// a SAHI / GALAT stamp with a one-line reason, then flies to its bin when
// the next card arrives. Bin counters tick up as cards are judged.
export const Swipe: React.FC<{ scene: Extract<Scene, { type: 'swipe' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const cue = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : fb);
  const inF = scene.cards.map((c, i) => cue(c, 20 + i * 90));
  const stampF = scene.cards.map((c, i) => cue(c.stamp, inF[i] + 40));
  const outF = scene.cards.map((_, i) => (i < scene.cards.length - 1 ? inF[i + 1] - 4 : Infinity));
  const title = spring({ frame, fps, config: SPRING.snappy });
  const W = R ? 940 : 1600;
  const cw = R ? 860 : 820, chh = R ? 380 : 340;
  const H = R ? 820 : 520;
  const cx = W / 2, cy = R ? 30 + chh / 2 : H / 2;
  const count = (v: 'wrong' | 'right') => scene.cards.filter((c, i) => c.verdict === v && frame >= stampF[i]).length;

  const bin = (v: 'wrong' | 'right') => {
    const wrong = v === 'wrong';
    const accent = wrong ? RED : C.ink;
    const n = count(v);
    const bump = Math.max(0, ...scene.cards.map((c, i) => (c.verdict === v && frame >= stampF[i] ? 1 - interpolate(frame - stampF[i], [0, 10], [0, 1], clamp) : 0)));
    const style: React.CSSProperties = R
      ? { position: 'absolute', top: H - 150, [wrong ? 'left' : 'right']: 20, width: 400 }
      : { position: 'absolute', top: H / 2 - 110, [wrong ? 'left' : 'right']: 0, width: 300 };
    return (
      <div style={{ ...style, height: R ? 140 : 220, borderRadius: 30, border: `4px dashed ${accent}`, background: wrong ? 'rgba(180,73,47,0.06)' : 'rgba(197,248,42,0.25)', display: 'flex', flexDirection: R ? 'row' : 'column', alignItems: 'center', justifyContent: 'center', gap: R ? 20 : 12, opacity: title }}>
        <div style={{ width: 70, height: 70, borderRadius: '50%', background: wrong ? RED : C.lime, border: `3px solid ${accent}`, display: 'grid', placeItems: 'center', transform: `scale(${1 + 0.15 * bump})` }}>
          <Icon name={wrong ? 'cross' : 'check'} size={40} strokeWidth={3.4} color={wrong ? C.surface : C.ink} />
        </div>
        <div style={{ textAlign: 'center' }}>
          <div style={{ fontSize: R ? 36 : 38, fontWeight: 800, color: accent, letterSpacing: '0.04em', textTransform: 'uppercase' }}>{wrong ? scene.bins[0] : scene.bins[1]}</div>
          <div style={{ fontSize: R ? 28 : 30, fontWeight: 700, color: C.inkSoft, fontVariantNumeric: 'tabular-nums' }}>{n}</div>
        </div>
      </div>
    );
  };

  return (
    <div style={{ width: W, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: R ? 20 : 20 }}>
      {scene.title ? <div style={{ fontSize: R ? 56 : 60, fontWeight: 740, letterSpacing: '-0.035em', textAlign: R ? 'left' : 'center', opacity: title }}>{scene.title}</div> : null}
      <div style={{ position: 'relative', width: W, height: H }}>
        {bin('wrong')}
        {bin('right')}
        {scene.cards.map((c, i) => {
          if (frame < inF[i]) return null;
          const wrong = c.verdict === 'wrong';
          const accent = wrong ? RED : C.ink;
          const ip = spring({ frame: frame - inF[i], fps, config: SPRING.soft });
          const sp = spring({ frame: frame - stampF[i], fps, config: SPRING.pop });
          const op = Number.isFinite(outF[i]) ? interpolate(frame - outF[i], [0, 14], [0, 1], { ...clamp, easing: (t) => t * t }) : 0;
          if (op >= 1) return null;
          const dx = (wrong ? -1 : 1) * (R ? 260 : 560) * op;
          const dy = (R ? 420 : 40) * op + (1 - ip) * 80;
          const stamped = frame >= stampF[i];
          return (
            <div key={i} style={{ position: 'absolute', left: cx - cw / 2, top: cy - chh / 2, width: cw, height: chh, transform: `translate(${dx}px, ${dy}px) rotate(${(wrong ? -1 : 1) * 18 * op}deg) scale(${1 - 0.55 * op})`, opacity: Math.min(1, ip * 1.5) * (1 - op), zIndex: 2 + i }}>
              <div style={{ width: '100%', height: '100%', background: C.surface, border: `${stamped ? 4 : 2}px solid ${stamped ? accent : C.borderStrong}`, borderRadius: 34, boxShadow: '0 40px 70px -40px rgba(21,23,28,0.5)', padding: R ? '34px 36px' : '36px 44px', display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 18 }}>
                <div style={{ fontSize: R ? 46 : 48, fontWeight: 760, letterSpacing: '-0.03em', lineHeight: 1.18, paddingRight: R ? 120 : 150 }}>“{c.text}”</div>
                {stamped ? (
                  <div style={{ display: 'flex', alignItems: 'center', gap: 12, fontSize: R ? 32 : 34, fontWeight: 720, color: wrong ? RED : C.ink, opacity: Math.min(1, sp * 1.5) }}>
                    <Icon name={wrong ? 'cross' : 'check'} size={34} strokeWidth={3} color={wrong ? RED : C.ink} progress={sp} />
                    {c.note}
                  </div>
                ) : null}
              </div>
              {stamped ? (
                <div style={{ position: 'absolute', right: R ? 22 : 30, top: R ? 22 : 26, border: `5px solid ${accent}`, color: accent, background: wrong ? C.surface : C.lime, borderRadius: 14, padding: '6px 18px', fontSize: R ? 38 : 42, fontWeight: 800, letterSpacing: '0.08em', transform: `rotate(${wrong ? 10 : -8}deg) scale(${interpolate(sp, [0, 1], [1.8, 1])})`, opacity: Math.min(1, sp * 2) }}>
                  {wrong ? scene.bins[0] : scene.bins[1]}
                </div>
              ) : null}
            </div>
          );
        })}
      </div>
    </div>
  );
};
