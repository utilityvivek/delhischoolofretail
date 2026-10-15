import React from 'react';
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout } from '../context';
import { HangingTag } from '../components/HangingTag';
import { Price, TagFoot } from '../components/PriceTag';
import { BrandMark } from '../components/Chrome';

// Branded outro, 2.8 s: an ink tag with the site address, then a soft fade.
export const Outro: React.FC<{ cta?: string }> = ({ cta = 'Aur seekhiye, bilkul free' }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const L = useLayout();
  const s = L.isReel ? 1.15 : 1.1;
  const tagW = L.isReel ? 900 : 900;
  const railY = L.isReel ? 520 : 170;
  const url = spring({ frame: frame - 14, fps, config: SPRING.snappy });
  const fadeOut = interpolate(frame, [durationInFrames - 10, durationInFrames], [1, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return (
    <AbsoluteFill style={{ opacity: fadeOut }}>
      <HangingTag head={cta} variant="ink" width={tagW} railY={railY} stringLen={L.isReel ? 110 : 70} scale={s}>
        <div style={{ padding: `${34 * s}px ${36 * s}px ${30 * s}px`, fontFamily: FONT }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 22 * s, opacity: url, transform: `translateY(${(1 - url) * 30}px)` }}>
            <BrandMark size={72 * s} />
            <div style={{ fontSize: 58 * s, fontWeight: 740, letterSpacing: '-0.035em', lineHeight: 1.05 }}>
              delhischoolofretail<span style={{ color: C.muted }}>.com</span>
            </div>
          </div>
          <TagFoot scale={s}>
            <Price value="0" size={64 * s} />
            <span style={{ fontSize: 26 * s, color: C.muted, textAlign: 'right', lineHeight: 1.3 }}>
              Free courses for<br />retail teams
            </span>
          </TagFoot>
        </div>
      </HangingTag>
    </AbsoluteFill>
  );
};
