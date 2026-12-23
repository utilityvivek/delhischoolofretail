import React from 'react';
import { interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, SPRING } from '../brand';
import { PriceTag, type TagVariant } from './PriceTag';
import { Rail } from './Chrome';

// A price tag that drops from a shelf rail on a string and swings to rest,
// pivoting on its punched hole. Used by the intro and outro.
export const HangingTag: React.FC<{
  head: React.ReactNode;
  variant?: TagVariant;
  width: number;
  railY: number;
  stringLen?: number;
  delay?: number;
  scale?: number;
  children: React.ReactNode;
}> = ({ head, variant = 'lime', width, railY, stringLen = 90, delay = 4, scale = 1, children }) => {
  const frame = useCurrentFrame();
  const { fps, width: W } = useVideoConfig();
  const rail = spring({ frame, fps, config: SPRING.soft, durationInFrames: 14 });
  const drop = spring({ frame: frame - delay, fps, config: SPRING.soft });
  const swing = spring({ frame: frame - delay - 2, fps, config: SPRING.swing });
  const head2 = spring({ frame: frame - delay - 8, fps, config: SPRING.snappy });

  const holeX = 40 * scale, holeY = 38 * scale;
  const left = (W - width) / 2;
  const top = railY + 16 + stringLen - holeY;
  const y = interpolate(drop, [0, 1], [-(top + 900), 0]);
  const rot = interpolate(swing, [0, 1], [16, 0]);

  return (
    <>
      <Rail progress={rail} y={railY} />
      <div
        style={{
          position: 'absolute', left, top: top + y, width,
          transform: `rotate(${rot}deg)`, transformOrigin: `${holeX}px ${holeY}px`,
        }}
      >
        <PriceTag head={head} variant={variant} width={width} scale={scale} headProgress={head2}>
          {children}
        </PriceTag>
      </div>
      {/* string sits above the tag so it visibly threads into the hole */}
      <div
        style={{
          position: 'absolute', left: left + holeX - 1.5, top: railY + 8, width: 3,
          height: Math.max(0, 8 + stringLen + y), background: C.mutedSoft, opacity: drop > 0.02 ? 1 : 0,
        }}
      />
    </>
  );
};
