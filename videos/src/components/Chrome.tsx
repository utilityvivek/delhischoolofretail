import React from 'react';
import { Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, FONT, OUTRO_S } from '../brand';
import { useLayout } from '../context';
import { bodyStartFrame } from '../timeline';

// The site's wordmark: ink rounded square with a lime "D".
export const BrandMark: React.FC<{ size?: number }> = ({ size = 48 }) => (
  <div
    style={{
      width: size, height: size, borderRadius: size * 0.28, background: C.ink, color: C.lime,
      display: 'grid', placeItems: 'center', fontFamily: FONT, fontWeight: 800, fontSize: size * 0.5, flexShrink: 0,
    }}
  >
    D
  </div>
);

// Persistent header during the lesson body: wordmark + course · lesson.
export const Header: React.FC<{ course: string; label?: string }> = ({ course, label }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const L = useLayout();
  const body0 = bodyStartFrame(fps);
  const outro0 = durationInFrames - Math.round(OUTRO_S * fps);
  const o = interpolate(frame, [body0, body0 + 10, outro0 - 6, outro0], [0, 1, 1, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const size = L.isReel ? 30 : 28;
  return (
    <div
      style={{
        position: 'absolute', left: L.header.x, top: L.header.y, opacity: o,
        display: 'flex', alignItems: 'center', gap: 16, fontFamily: FONT, fontSize: size, color: C.ink,
      }}
    >
      <BrandMark size={size * 1.7} />
      <div style={{ display: 'flex', flexDirection: 'column', lineHeight: 1.15 }}>
        <span style={{ fontWeight: 700, letterSpacing: '-0.02em' }}>Delhi School of Retail</span>
        <span style={{ color: C.muted, fontSize: size * 0.82, fontWeight: 500 }}>
          {course}{label ? ` · ${label}` : ''}
        </span>
      </div>
    </div>
  );
};

// Thin progress bar for the lesson body (lime, as on the site).
export const ProgressBar: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames, width } = useVideoConfig();
  const L = useLayout();
  const body0 = bodyStartFrame(fps);
  const outro0 = durationInFrames - Math.round(OUTRO_S * fps);
  const p = interpolate(frame, [body0, outro0], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const o = interpolate(frame, [body0 - 4, body0 + 6, outro0 - 4, outro0 + 4], [0, 1, 1, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const inset = L.isReel ? 80 : 0;
  const h = L.isReel ? 10 : 10;
  const top = L.isReel ? L.progressY : L.height - h;
  return (
    <div style={{ position: 'absolute', left: inset, width: width - inset * 2, top, height: h, opacity: o }}>
      <div style={{ position: 'absolute', inset: 0, background: 'rgba(21,23,28,0.08)', borderRadius: L.isReel ? h : 0 }} />
      <div
        style={{
          position: 'absolute', left: 0, top: 0, bottom: 0, width: `${p * 100}%`,
          background: C.lime, borderRadius: L.isReel ? h : 0,
          boxShadow: `inset -${L.isReel ? 0 : 3}px 0 0 ${C.ink}`,
        }}
      />
    </div>
  );
};

// Shelf rail + hanging string, the site's ".rail" and ".hang" motif.
export const Rail: React.FC<{ progress: number; y: number; color?: string }> = ({ progress, y, color = C.ink }) => {
  const { width } = useVideoConfig();
  return (
    <div
      style={{
        position: 'absolute', left: 0, top: y, height: 16, width: width * progress,
        background: color, borderRadius: '0 8px 8px 0',
      }}
    />
  );
};

// Copyright line: text only, small, bottom-centre on every frame.
/** Full-frame lessons: just the logo and name, small, on a soft pill so it reads on any picture. */
export const FullHeader: React.FC = () => {
  const frame = useCurrentFrame(), { fps, durationInFrames } = useVideoConfig(), a = bodyStartFrame(fps), b = durationInFrames - Math.round(OUTRO_S * fps);
  const o = interpolate(frame, [a, a + 10, b - 6, b], [0, 1, 1, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return (
    <div style={{ position: 'absolute', left: 40, top: 34, display: 'flex', alignItems: 'center', gap: 14, opacity: o, background: 'rgba(255,255,255,0.86)', borderRadius: 20, padding: '8px 22px 8px 8px', boxShadow: '0 12px 28px -18px rgba(21,23,28,0.5)' }}>
      <Img src={staticFile('brand/logo.png')} style={{ width: 50, height: 50, display: 'block' }} />
      <span style={{ fontFamily: FONT, fontSize: 25, fontWeight: 720, letterSpacing: '-0.02em', color: C.ink }}>Delhi School of Retail</span>
    </div>
  );
};

export const Copyright: React.FC<{ light?: boolean }> = ({ light }) => {
  const L = useLayout(), frame = useCurrentFrame(), { fps, durationInFrames } = useVideoConfig();
  const onPicture = light && frame >= bodyStartFrame(fps) && frame < durationInFrames - Math.round(OUTRO_S * fps);
  if (onPicture) return <div style={{ position: 'absolute', left: 0, right: 0, bottom: 24, display: 'flex', justifyContent: 'center' }}><span style={{ background: 'rgba(255,255,255,0.72)', borderRadius: 999, padding: '3px 16px 5px', fontFamily: FONT, fontSize: 21, fontWeight: 560, color: C.ink }}>© Delhi School of Retail</span></div>;
  return (
    <div
      style={{
        position: 'absolute', left: 0, right: 0, bottom: L.isReel ? 64 : 26,
        textAlign: 'center', fontFamily: FONT, fontSize: L.isReel ? 26 : 22, fontWeight: 500,
        color: C.muted, letterSpacing: '0.01em',
      }}
    >
      © Delhi School of Retail
    </div>
  );
};
