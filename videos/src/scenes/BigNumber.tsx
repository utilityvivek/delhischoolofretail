import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

// One big number. With `countdown`, it ticks down to 0 across the scene,
// and a lime ring empties around it.
export const BigNumber: React.FC<{ scene: Extract<Scene, { type: 'bigNumber' }> }> = ({ scene }) => {
  const { frame, fps, duration } = useScene();
  const L = useLayout();
  const p = spring({ frame: frame - 2, fps, config: SPRING.pop });
  const n = parseInt(scene.value, 10);
  const countFrames = Math.max(fps * 1.5, duration - 20);
  const t = scene.countdown ? interpolate(frame, [8, 8 + countFrames], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }) : 0;
  const shown = scene.countdown && Number.isFinite(n) ? String(Math.ceil(n * (1 - t))) : scene.value;
  const R = L.isReel ? 300 : 250;
  const circ = 2 * Math.PI * (R - 14);
  const icon = spring({ frame: frame - 6, fps, config: { damping: 30, stiffness: 60 } });
  const cap = spring({ frame: frame - 12, fps, config: SPRING.snappy });

  const ring = (
    <div style={{ position: 'relative', width: R * 2, height: R * 2, transform: `scale(${interpolate(p, [0, 1], [0.6, 1])})`, opacity: Math.min(1, p * 2), flexShrink: 0 }}>
      <svg width={R * 2} height={R * 2} style={{ position: 'absolute', inset: 0 }}>
        <circle cx={R} cy={R} r={R - 14} fill={C.surface} stroke={C.border} strokeWidth={4} />
        <circle
          cx={R} cy={R} r={R - 14} fill="none" stroke={C.lime} strokeWidth={22} strokeLinecap="round"
          strokeDasharray={circ} strokeDashoffset={circ * t} transform={`rotate(-90 ${R} ${R})`}
        />
      </svg>
      <div style={{ position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', fontFamily: FONT }}>
        <div style={{ fontSize: R * 0.95, fontWeight: 760, letterSpacing: '-0.05em', lineHeight: 0.9, fontVariantNumeric: 'tabular-nums' }}>{shown}</div>
        <div style={{ fontSize: R * 0.17, fontWeight: 600, color: C.inkSoft, marginTop: R * 0.04 }}>{scene.unit}</div>
      </div>
    </div>
  );

  return (
    <div style={{ display: 'flex', flexDirection: L.isReel ? 'column' : 'row', alignItems: 'center', gap: L.isReel ? 50 : 90 }}>
      {ring}
      {scene.caption || scene.icon ? (
        <div style={{ display: 'flex', flexDirection: 'column', alignItems: L.isReel ? 'center' : 'flex-start', gap: 24, maxWidth: L.isReel ? 860 : 720 }}>
          {scene.icon ? <Icon name={scene.icon} size={L.isReel ? 110 : 120} progress={icon} strokeWidth={1.6} /> : null}
          {scene.caption ? (
            <div
              style={{
                fontFamily: FONT, fontSize: L.isReel ? 66 : 70, fontWeight: 700, letterSpacing: '-0.03em', lineHeight: 1.08,
                textAlign: L.isReel ? 'center' : 'left', opacity: cap, transform: `translateY(${(1 - cap) * 24}px)`,
              }}
            >
              {scene.caption}
            </div>
          ) : null}
        </div>
      ) : null}
    </div>
  );
};
