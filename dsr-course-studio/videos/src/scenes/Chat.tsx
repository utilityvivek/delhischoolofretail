import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

export const chatDelay = (i: number) => 10 + i * 22;

// A tiny store moment: customer on the left, staff on the right.
export const Chat: React.FC<{ scene: Extract<Scene, { type: 'chat' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const size = L.isReel ? 48 : 54;
  const label = spring({ frame, fps, config: SPRING.snappy });
  return (
    <div style={{ width: '100%', maxWidth: L.isReel ? 940 : 1400, display: 'flex', flexDirection: 'column', gap: L.isReel ? 34 : 26, fontFamily: FONT }}>
      <div
        style={{
          alignSelf: 'flex-start', display: 'flex', alignItems: 'center', gap: 14, fontSize: L.isReel ? 34 : 32,
          fontWeight: 600, background: C.sunken, borderRadius: 999, padding: '10px 26px 10px 18px', opacity: label,
        }}
      >
        <Icon name="store" size={L.isReel ? 44 : 42} progress={label} />
        {scene.setting}
      </div>
      {scene.messages.map((m, i) => {
        const s = at(m.at, chatDelay(i)) + Math.round((m.delay ?? 0) * fps);
        const p = spring({ frame: frame - s, fps, config: SPRING.pop });
        const staff = m.who === 'staff';
        return (
          <div
            key={i}
            style={{
              display: 'flex', flexDirection: staff ? 'row-reverse' : 'row', alignItems: 'flex-end', gap: 18,
              opacity: Math.min(1, p * 2),
              transform: `translateY(${interpolate(p, [0, 1], [30, 0])}px) scale(${interpolate(p, [0, 1], [0.9, 1])})`,
              transformOrigin: staff ? 'right bottom' : 'left bottom',
            }}
          >
            <div
              style={{
                width: size * 1.7, height: size * 1.7, borderRadius: '50%', flexShrink: 0, display: 'grid', placeItems: 'center',
                background: staff ? C.lime : C.surface, border: `2px solid ${staff ? C.lime : C.borderStrong}`,
              }}
            >
              <Icon name="user" size={size} progress={1} />
            </div>
            <div style={{ display: 'flex', flexDirection: 'column', alignItems: staff ? 'flex-end' : 'flex-start', gap: 6, maxWidth: '78%' }}>
              <div style={{ fontSize: size * 0.55, color: C.muted, fontWeight: 600, padding: '0 8px' }}>{m.name ?? (staff ? 'Aap' : 'Customer')}</div>
              <div
                style={{
                  fontSize: size, fontWeight: 620, letterSpacing: '-0.02em', lineHeight: 1.18,
                  padding: `${size * 0.42}px ${size * 0.6}px`,
                  borderRadius: size * 0.6,
                  [staff ? 'borderBottomRightRadius' : 'borderBottomLeftRadius']: size * 0.15,
                  background: staff ? C.ink : C.surface, color: staff ? C.surface : C.ink,
                  border: staff ? 'none' : `2px solid ${C.borderStrong}`,
                }}
              >
                {m.text}
              </div>
            </div>
          </div>
        );
      })}
    </div>
  );
};
