import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import { Illustration } from '../illustrations/Illustration';
import type { Scene } from '../types';

export const pointDelay = (i: number) => 8 + i * 14;

// A short list. Each item lands on its script line (`at`) and the newest
// one carries the lime accent.
export const Points: React.FC<{ scene: Extract<Scene, { type: 'points' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const starts = scene.items.map((it, i) => at(it.at, pointDelay(i)) + Math.round((it.delay ?? 0) * fps));
  const activeIdx = starts.reduce((acc, s, i) => (frame >= s ? i : acc), -1);
  const v = scene.visual;
  const many = scene.items.length > 3;
  const size = v ? (L.isReel ? (many ? 44 : 50) : 56) : L.isReel ? 56 : 68;
  const list = (
    <div style={{ width: v && !L.isReel ? 820 : '100%', maxWidth: L.isReel ? 940 : 1400, display: 'flex', flexDirection: 'column', gap: L.isReel ? (many ? 18 : 26) : 30, fontFamily: FONT, flexShrink: 0 }}>
      {scene.title ? (
        <div style={{ fontSize: L.isReel ? (v && many ? 62 : 76) : 80, fontWeight: 740, letterSpacing: '-0.035em', lineHeight: 1.05, marginBottom: 10 }}>{scene.title}</div>
      ) : null}
      {scene.items.map((it, i) => {
        const p = spring({ frame: frame - starts[i], fps, config: SPRING.snappy });
        const draw = interpolate(frame - starts[i], [2, 22], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
        const active = i === activeIdx;
        return (
          <div
            key={i}
            style={{
              display: 'flex', alignItems: 'center', gap: 30, opacity: Math.min(1, p * 1.5),
              transform: `translateX(${interpolate(p, [0, 1], [-50, 0])}px)`,
            }}
          >
            <div
              style={{
                width: size * 1.9, height: size * 1.9, borderRadius: size * 0.5, flexShrink: 0,
                background: active ? C.lime : C.surface, border: `2px solid ${active ? C.lime : C.borderStrong}`,
                display: 'grid', placeItems: 'center',
              }}
            >
              <Icon name={it.icon} size={size * 1.05} progress={draw} />
            </div>
            <div style={{ fontSize: size, fontWeight: active ? 700 : 600, letterSpacing: '-0.025em', lineHeight: 1.12, color: active || activeIdx < 0 ? C.ink : C.inkSoft }}>
              {it.text}
            </div>
          </div>
        );
      })}
    </div>
  );
  if (!v) return list;
  return (
    <div style={{ width: '100%', display: 'flex', flexDirection: L.isReel ? 'column-reverse' : 'row', alignItems: 'center', gap: L.isReel ? 40 : 60 }}>
      {list}
      <Illustration visual={v} width={L.isReel ? 940 : 760} height={L.isReel ? (many ? 380 : 470) : 620} delay={4} />
    </div>
  );
};
