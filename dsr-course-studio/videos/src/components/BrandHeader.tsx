import React from 'react';
import { Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, FONT, OUTRO_S, SPRING } from '../brand';
import { useLayout } from '../context';
import { bodyStartFrame } from '../timeline';

// Lesson header: the logo plus the topic category. Shown during the lesson
// body only (the intro and outro carry their own branding).
export type HeaderVariant = 'brand' | 'chip' | 'rail' | 'minimal';

const Logo: React.FC<{ size: number }> = ({ size }) => (
  <Img src={staticFile('brand/logo.png')} style={{ width: size, height: size, display: 'block', flexShrink: 0 }} />
);

export const BrandHeader: React.FC<{ variant: HeaderVariant; category: string; label?: string }> = ({ variant, category, label }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const L = useLayout();
  const body0 = bodyStartFrame(fps);
  const outro0 = durationInFrames - Math.round(OUTRO_S * fps);
  const o = interpolate(frame, [body0, body0 + 10, outro0 - 6, outro0], [0, 1, 1, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const inP = spring({ frame: frame - body0, fps, config: SPRING.snappy });
  const s = L.isReel ? 1.15 : 1;
  const x = L.header.x, y = L.header.y;
  const logo = 62 * s;
  const progress = interpolate(frame, [body0, outro0], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });

  if (variant === 'rail') {
    // the shelf rail runs along the top; the category hangs from it as a price tag
    const swing = spring({ frame: frame - body0 - 4, fps, config: SPRING.swing });
    const railY = y + logo / 2 - 4;
    return (
      <div style={{ position: 'absolute', inset: 0, opacity: o, pointerEvents: 'none' }}>
        {/* the rail doubles as the progress bar: lime fills it as the lesson plays */}
        <div style={{ position: 'absolute', left: x + logo - 6, right: L.isReel ? 80 : x, top: railY, height: 10 * s, borderRadius: 8, background: C.ink, transformOrigin: 'left', transform: `scaleX(${inP})`, overflow: 'hidden' }}>
          <div style={{ position: 'absolute', left: 0, top: 0, bottom: 0, width: `${progress * 100}%`, background: C.lime }} />
        </div>
        <div style={{ position: 'absolute', left: x, top: y }}><Logo size={logo} /></div>
        <div style={{ position: 'absolute', left: x + logo + 40 * s, top: railY + 4, transformOrigin: `${22 * s}px 0px`, transform: `rotate(${interpolate(swing, [0, 1], [14, 0])}deg)`, opacity: Math.min(1, swing * 2) }}>
          <div style={{ marginLeft: 20 * s, width: 3, height: 14 * s, background: C.mutedSoft }} />
          <div style={{ display: 'flex', alignItems: 'center', gap: 12 * s, background: C.lime, borderRadius: 12 * s, padding: `${10 * s}px ${20 * s}px ${10 * s}px ${12 * s}px`, fontFamily: FONT, fontWeight: 650, fontSize: 26 * s, color: C.ink, boxShadow: '0 10px 24px -14px rgba(21,23,28,0.5)' }}>
            <span style={{ width: 14 * s, height: 14 * s, borderRadius: '50%', background: C.paper, boxShadow: 'inset 0 0 0 2px rgba(21,23,28,0.2)' }} />
            {category}
          </div>
        </div>
      </div>
    );
  }

  if (variant === 'brand') {
    // default: logo, "Delhi School of Retail", and the category as a small lime tag
    return (
      <div style={{ position: 'absolute', left: x, top: y, display: 'flex', alignItems: 'center', gap: 18 * s, opacity: o, transform: `translateY(${(1 - inP) * -12}px)` }}>
        <Logo size={logo + 6 * s} />
        <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 6 * s, fontFamily: FONT }}>
          <span style={{ fontSize: 28 * s, fontWeight: 720, letterSpacing: '-0.02em', color: C.ink, lineHeight: 1.05 }}>Delhi School of Retail</span>
          <span
            style={{
              display: 'inline-flex', alignItems: 'center', gap: 8 * s, background: C.lime, borderRadius: 8 * s,
              padding: `${3 * s}px ${12 * s}px ${3 * s}px ${8 * s}px`, fontSize: 20 * s, fontWeight: 650, color: C.ink,
            }}
          >
            <span style={{ width: 9 * s, height: 9 * s, borderRadius: '50%', background: C.paper, boxShadow: 'inset 0 0 0 1.5px rgba(21,23,28,0.2)' }} />
            {category}
          </span>
        </div>
      </div>
    );
  }

  if (variant === 'minimal') {
    return (
      <div style={{ position: 'absolute', left: x, top: y, display: 'flex', alignItems: 'center', gap: 20 * s, opacity: o, transform: `translateY(${(1 - inP) * -12}px)` }}>
        <Logo size={logo} />
        <div style={{ display: 'flex', flexDirection: 'column', gap: 4 * s, fontFamily: FONT }}>
          <span style={{ fontSize: 20 * s, fontWeight: 650, letterSpacing: '0.14em', textTransform: 'uppercase', color: C.muted }}>{category}</span>
          {label ? <span style={{ fontSize: 26 * s, fontWeight: 650, color: C.ink, letterSpacing: '-0.01em' }}>{label}</span> : null}
        </div>
      </div>
    );
  }

  // 'chip': logo + the category as a small shelf price tag (lime head, punched hole)
  return (
    <div style={{ position: 'absolute', left: x, top: y, display: 'flex', alignItems: 'center', gap: 16 * s, opacity: o }}>
      <Logo size={logo} />
      <div
        style={{
          display: 'flex', alignItems: 'center', gap: 12 * s, height: 52 * s, padding: `0 ${22 * s}px 0 ${16 * s}px`,
          background: C.lime, borderRadius: 14 * s, fontFamily: FONT, fontWeight: 650, fontSize: 26 * s, color: C.ink,
          transform: `translateX(${(1 - inP) * -24}px)`, opacity: inP,
        }}
      >
        <span style={{ width: 14 * s, height: 14 * s, borderRadius: '50%', background: C.paper, boxShadow: 'inset 0 0 0 2px rgba(21,23,28,0.2)' }} />
        {category}
      </div>
      {label ? (
        <span style={{ fontFamily: FONT, fontSize: 24 * s, fontWeight: 550, color: C.muted, opacity: inP }}>{label}</span>
      ) : null}
    </div>
  );
};
