import React from 'react';
import { AbsoluteFill, Easing, interpolate, spring } from 'remotion';
import { SPRING } from '../brand';
import { useLayout, useScene } from '../context';

// Positions a scene inside the stage area and handles the shared
// enter (spring up) and exit (lift and fade) transitions.
export const Shell: React.FC<{ children: React.ReactNode; align?: 'center' | 'start' }> = ({ children, align = 'center' }) => {
  const { frame, fps, duration } = useScene();
  const L = useLayout();
  const enter = spring({ frame, fps, config: SPRING.soft });
  const exit = interpolate(frame, [duration - 9, duration], [0, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.in(Easing.cubic),
  });
  return (
    <AbsoluteFill>
      <div
        style={{
          position: 'absolute', left: L.stage.x, top: L.stage.y, width: L.stage.w, height: L.stage.h,
          display: 'flex', flexDirection: 'column', justifyContent: 'center',
          alignItems: align === 'center' ? 'center' : 'flex-start',
          transform: `translateY(${interpolate(enter, [0, 1], [70, 0]) - exit * 70}px)`,
          opacity: Math.min(interpolate(enter, [0, 0.5], [0, 1], { extrapolateRight: 'clamp' }), 1 - exit),
        }}
      >
        {children}
      </div>
    </AbsoluteFill>
  );
};
