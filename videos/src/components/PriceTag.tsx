import React from 'react';
import { C, FONT } from '../brand';

// The site's signature: a shelf price tag (.ptag in assets/style.css),
// drawn at video scale. Rounded card, coloured header strip, punched hole.
export type TagVariant = 'lime' | 'ink' | 'sand';

export const PriceTag: React.FC<{
  head: React.ReactNode;
  variant?: TagVariant;
  width?: number | string;
  scale?: number; // 1 = sized for 1080p
  children?: React.ReactNode;
  style?: React.CSSProperties;
  headProgress?: number; // 0..1 wipes the header colour in from the hole side
}> = ({ head, variant = 'lime', width = 720, scale = 1, children, style, headProgress = 1 }) => {
  const s = scale;
  const headBg = variant === 'lime' ? C.lime : variant === 'ink' ? C.ink : C.sunken;
  const headFg = variant === 'ink' ? C.surface : C.ink;
  return (
    <div
      style={{
        position: 'relative',
        width,
        background: C.surface,
        border: `${2 * s}px solid ${C.borderStrong}`,
        borderRadius: 30 * s,
        overflow: 'hidden',
        fontFamily: FONT,
        color: C.ink,
        boxShadow: `0 ${4 * s}px ${8 * s}px rgba(21,23,28,0.04), 0 ${40 * s}px ${80 * s}px -${40 * s}px rgba(21,23,28,0.30)`,
        ...style,
      }}
    >
      <div style={{ position: 'relative', height: 76 * s, background: C.surface }}>
        <div
          style={{
            position: 'absolute', inset: 0, background: headBg,
            clipPath: `inset(0 ${(1 - headProgress) * 100}% 0 0)`,
          }}
        />
        <div
          style={{
            position: 'relative', height: '100%', display: 'flex', alignItems: 'center',
            padding: `0 ${32 * s}px 0 ${78 * s}px`, fontSize: 30 * s, fontWeight: 650,
            letterSpacing: '-0.01em', color: headFg, whiteSpace: 'nowrap', overflow: 'hidden',
          }}
        >
          {head}
        </div>
      </div>
      <span
        style={{
          position: 'absolute', left: 26 * s, top: 24 * s, width: 28 * s, height: 28 * s, borderRadius: '50%',
          background: C.paper,
          boxShadow: variant === 'ink' ? `inset 0 0 0 ${2 * s}px rgba(255,255,255,0.35)` : `inset 0 0 0 ${2 * s}px rgba(21,23,28,0.2)`,
        }}
      />
      {children}
    </div>
  );
};

// "₹0" in the site's .price style
export const Price: React.FC<{ value: string; size?: number; currency?: string }> = ({ value, size = 72, currency = '₹' }) => (
  <span style={{ fontSize: size, fontWeight: 750, letterSpacing: '-0.03em', lineHeight: 1, display: 'inline-flex' }}>
    {currency ? (
      <sup style={{ fontSize: size * 0.5, fontWeight: 600, lineHeight: 1, marginTop: size * 0.08, marginRight: size * 0.03 }}>{currency}</sup>
    ) : null}
    {value}
  </span>
);

// Dashed divider used in the tag foot
export const TagFoot: React.FC<{ children: React.ReactNode; scale?: number }> = ({ children, scale = 1 }) => (
  <div
    style={{
      display: 'flex', alignItems: 'flex-end', justifyContent: 'space-between', gap: 24 * scale,
      borderTop: `${2 * scale}px dashed ${C.borderStrong}`, paddingTop: 22 * scale, marginTop: 26 * scale,
    }}
  >
    {children}
  </div>
);
