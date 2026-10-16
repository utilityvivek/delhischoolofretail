import React from 'react';
import { Easing, interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { countUp } from '../components/num';
import type { Scene } from '../types';
import { RED } from './Report';

export const paceDelay = (i: number) => 10 + i * 24;
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// Progress bars measured against the first bar (the pace line), e.g.
// "month elapsed" vs "month-to-date target achieved". A shortfall on a later
// bar shows as a hatched gap once the note lands.
export const Pace: React.FC<{ scene: Extract<Scene, { type: 'pace' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const starts = scene.bars.map((b, i) => at(b.at, paceDelay(i)));
  const fill = (i: number) =>
    interpolate(frame - starts[i], [0, 26], [0, scene.bars[i].value], { ...clamp, easing: Easing.out(Easing.cubic) });
  const bench = scene.bars[0].value;
  const mark = interpolate(frame - starts[0], [24, 34], [0, 1], clamp);
  const noteAt = scene.note ? at(scene.note.at, starts[starts.length - 1] + 40) : Infinity;
  const np = spring({ frame: Number.isFinite(noteAt) ? frame - noteAt : -1, fps, config: SPRING.pop });
  const title = spring({ frame, fps, config: SPRING.snappy });
  const trackH = R ? 72 : 62;

  return (
    <div style={{ width: R ? 940 : 1300, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: R ? 46 : 32 }}>
      {scene.title ? (
        <div style={{ fontSize: R ? 68 : 70, fontWeight: 740, letterSpacing: '-0.035em', lineHeight: 1.05, opacity: title, transform: `translateY(${(1 - title) * 20}px)` }}>
          {scene.title}
        </div>
      ) : null}
      {scene.bars.map((b, i) => {
        const p = spring({ frame: frame - starts[i], fps, config: SPRING.snappy });
        const f = fill(i);
        const short = i > 0 && b.value < bench;
        return (
          <div key={i} style={{ opacity: frame >= starts[i] ? Math.min(1, p * 1.6) : 0 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', marginBottom: 12, gap: 20 }}>
              <span style={{ fontSize: R ? 40 : 38, fontWeight: 650, color: C.inkSoft }}>{b.label}</span>
              <span style={{ fontSize: R ? 66 : 60, fontWeight: 760, fontVariantNumeric: 'tabular-nums', letterSpacing: '-0.03em' }}>
                {countUp(b.display ?? `${b.value}%`, b.value ? f / b.value : 1)}
              </span>
            </div>
            <div style={{ position: 'relative', height: trackH, borderRadius: trackH / 2, background: C.sunken }}>
              <div style={{ position: 'absolute', left: 0, top: 0, bottom: 0, width: `${f}%`, background: i === 0 ? C.ink : C.lime, borderRadius: trackH / 2 }} />
              {short ? (
                <div
                  style={{
                    position: 'absolute', top: 0, bottom: 0, left: `${b.value}%`, width: `${bench - b.value}%`, opacity: np,
                    background: `repeating-linear-gradient(45deg, ${RED}AA 0 8px, ${RED}26 8px 16px)`,
                  }}
                />
              ) : null}
              {i > 0 ? (
                <div style={{ position: 'absolute', top: -12, bottom: -12, left: `${bench}%`, width: 0, borderLeft: `4px dashed ${C.ink}`, opacity: mark }} />
              ) : null}
            </div>
          </div>
        );
      })}
      {scene.note ? (
        <div
          style={{
            alignSelf: 'flex-start', display: 'flex', alignItems: 'center', gap: 16, background: C.ink, color: C.surface,
            borderRadius: 22, padding: R ? '20px 30px' : '16px 28px', fontSize: R ? 40 : 38, fontWeight: 680, letterSpacing: '-0.02em',
            opacity: Math.min(1, np * 2), transform: `scale(${interpolate(np, [0, 1], [0.85, 1])})`, transformOrigin: 'left center',
          }}
        >
          <span style={{ width: 18, height: 18, borderRadius: '50%', background: C.lime, flexShrink: 0 }} />
          {scene.note.text}
        </div>
      ) : null}
    </div>
  );
};
