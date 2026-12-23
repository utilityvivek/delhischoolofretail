import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

export const tileDelay = (i: number) => 10 + i * 16;

// A few big tiles (icon, title, line) that drop in one by one, e.g. where
// product knowledge comes from. Row on landscape, stack on reels.
export const Tiles: React.FC<{ scene: Extract<Scene, { type: 'tiles' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const starts = scene.items.map((it, i) => at(it.at, tileDelay(i)) + Math.round((it.delay ?? 0) * fps));
  const active = starts.reduce((acc, s, i) => (frame >= s ? i : acc), -1);
  const title = spring({ frame, fps, config: SPRING.snappy });

  return (
    <div style={{ width: R ? 940 : 1560, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: R ? 34 : 44 }}>
      {scene.title ? (
        <div style={{ fontSize: R ? 62 : 70, fontWeight: 740, letterSpacing: '-0.035em', lineHeight: 1.05, textAlign: R ? 'left' : 'center', opacity: title, transform: `translateY(${(1 - title) * 20}px)` }}>{scene.title}</div>
      ) : null}
      <div style={{ display: 'grid', gridTemplateColumns: R ? '1fr' : `repeat(${scene.items.length}, 1fr)`, gap: R ? 20 : 30 }}>
        {scene.items.map((it, i) => {
          const p = spring({ frame: frame - starts[i], fps, config: SPRING.pop });
          const on = i === active;
          return (
            <div
              key={i}
              style={{
                background: on ? C.ink : C.surface, color: on ? C.surface : C.ink, border: `2px solid ${on ? C.ink : C.borderStrong}`,
                borderRadius: 32, padding: R ? '24px 28px' : '40px 34px', display: 'flex', flexDirection: R ? 'row' : 'column',
                alignItems: R ? 'center' : 'flex-start', gap: R ? 24 : 22,
                opacity: frame >= starts[i] ? Math.min(1, p * 2) : 0,
                transform: `translateY(${(1 - p) * -40}px) rotate(${interpolate(p, [0, 1], [i % 2 ? 3 : -3, 0])}deg)`,
              }}
            >
              <div style={{ width: R ? 96 : 110, height: R ? 96 : 110, borderRadius: '50%', background: C.lime, display: 'grid', placeItems: 'center', flexShrink: 0 }}>
                <Icon name={it.icon} size={R ? 56 : 64} progress={p} strokeWidth={1.8} />
              </div>
              <div>
                <div style={{ fontSize: R ? 44 : 50, fontWeight: 760, letterSpacing: '-0.03em', lineHeight: 1.05 }}>{it.title}</div>
                {it.text ? <div style={{ fontSize: R ? 31 : 32, fontWeight: 560, lineHeight: 1.25, marginTop: 10, color: on ? C.mutedSoft : C.inkSoft }}>{it.text}</div> : null}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};
