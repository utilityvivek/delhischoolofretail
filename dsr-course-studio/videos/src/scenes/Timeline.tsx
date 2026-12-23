import React from 'react';
import { Easing, interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

export const timelineDelay = (i: number) => 10 + i * 20;
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// A shift laid out on a track (morning → day → evening). A progress line
// runs to each stop as it's said; the current stop's card turns lime.
// Horizontal on landscape, vertical on reels.
export const Timeline: React.FC<{ scene: Extract<Scene, { type: 'timeline' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const n = scene.items.length;
  const starts = scene.items.map((it, i) => at(it.at, timelineDelay(i)) + Math.round((it.delay ?? 0) * fps));
  const active = starts.reduce((acc, s, i) => (frame >= s ? i : acc), -1);
  // progress along the track, 0..n-1, easing from stop to stop
  const prog = starts.reduce((acc, s, i) => acc + (i === 0 ? 0 : interpolate(frame - s, [0, 18], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) })), 0);
  const title = spring({ frame, fps, config: SPRING.snappy });
  const track = spring({ frame, fps, config: SPRING.soft });

  const card = (it: Extract<Scene, { type: 'timeline' }>['items'][number], i: number) => {
    const p = spring({ frame: frame - starts[i], fps, config: SPRING.pop });
    const on = i === active;
    return (
      <div
        style={{
          background: on ? C.lime : C.surface, border: `2px solid ${on ? C.ink : C.borderStrong}`, borderRadius: 26,
          padding: R ? '20px 26px' : '24px 26px', display: 'flex', flexDirection: 'column', gap: 8,
          opacity: frame >= starts[i] ? Math.min(1, p * 2) : 0, transform: `translateY(${(1 - p) * 24}px)`,
          boxShadow: on ? '0 30px 60px -30px rgba(21,23,28,0.45)' : 'none',
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', gap: 14 }}>
          {it.icon ? <Icon name={it.icon} size={R ? 44 : 52} progress={p} strokeWidth={2} /> : null}
          <div style={{ fontSize: R ? 44 : 52, fontWeight: 760, letterSpacing: '-0.03em', lineHeight: 1.05 }}>{it.title}</div>
        </div>
        {it.text ? <div style={{ fontSize: R ? 32 : 36, fontWeight: 560, lineHeight: 1.22, color: on ? C.ink : C.inkSoft }}>{it.text}</div> : null}
      </div>
    );
  };
  const pill = (it: Extract<Scene, { type: 'timeline' }>['items'][number], i: number) => (
    <div style={{ alignSelf: R ? 'flex-start' : 'center', background: i <= active ? C.ink : C.sunken, color: i <= active ? C.lime : C.muted, borderRadius: 999, padding: '8px 22px', fontSize: R ? 30 : 36, fontWeight: 740, whiteSpace: 'nowrap' }}>
      {it.time}
    </div>
  );
  const dot = (i: number) => (
    <div style={{ width: 40, height: 40, borderRadius: '50%', background: i <= active ? C.lime : C.surface, border: `5px solid ${i <= active ? C.ink : C.borderStrong}`, flexShrink: 0, zIndex: 1 }} />
  );

  if (R) {
    const gap = 30;
    return (
      <div style={{ width: 940, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: 34 }}>
        {scene.title ? <div style={{ fontSize: 62, fontWeight: 740, letterSpacing: '-0.035em', lineHeight: 1.05, opacity: title }}>{scene.title}</div> : null}
        <div style={{ position: 'relative', display: 'flex', flexDirection: 'column', gap }}>
          <div style={{ position: 'absolute', left: 18, top: 20, bottom: 20, width: 5, background: C.sunken, opacity: track }} />
          <div style={{ position: 'absolute', left: 18, top: 20, width: 5, height: `calc((100% - 40px) * ${n > 1 ? prog / (n - 1) : 0})`, background: C.ink }} />
          {scene.items.map((it, i) => (
            <div key={i} style={{ display: 'flex', gap: 24, alignItems: 'flex-start' }}>
              <div style={{ paddingTop: 4 }}>{dot(i)}</div>
              <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: 10 }}>
                {pill(it, i)}
                {card(it, i)}
              </div>
            </div>
          ))}
        </div>
      </div>
    );
  }
  const W = 1560;
  const col = W / n;
  return (
    <div style={{ width: W, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: 40 }}>
      {scene.title ? <div style={{ fontSize: 70, fontWeight: 740, letterSpacing: '-0.035em', lineHeight: 1.05, textAlign: 'center', opacity: title }}>{scene.title}</div> : null}
      <div style={{ position: 'relative', display: 'grid', gridTemplateColumns: `repeat(${n}, 1fr)`, rowGap: 18 }}>
        <div style={{ position: 'absolute', left: col / 2, right: col / 2, top: 82, height: 6, background: C.sunken, transform: `scaleX(${track})`, transformOrigin: 'left' }} />
        <div style={{ position: 'absolute', left: col / 2, top: 82, height: 6, width: n > 1 ? (col * (n - 1) * prog) / (n - 1) : 0, background: C.ink }} />
        {scene.items.map((it, i) => (
          <div key={`p${i}`} style={{ gridRow: 1, gridColumn: i + 1, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14 }}>
            {pill(it, i)}
            {dot(i)}
          </div>
        ))}
        {scene.items.map((it, i) => (
          <div key={`c${i}`} style={{ gridRow: 2, gridColumn: i + 1, padding: '0 16px' }}>{card(it, i)}</div>
        ))}
      </div>
    </div>
  );
};
