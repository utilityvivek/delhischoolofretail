import React from 'react';
import { Easing, interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, FONT, SPRING } from '../brand';

// Words rise in one after another on a spring. An optional highlight phrase
// gets a lime marker that wipes in behind it once the words have landed.
export const KineticText: React.FC<{
  text: string;
  highlight?: string;
  size: number;
  delay?: number; // frames
  stagger?: number; // frames between words
  weight?: number;
  color?: string;
  align?: 'left' | 'center';
  lineHeight?: number;
  maxWidth?: number | string;
  hlColor?: string; // text colour on the marker, for dark backgrounds
}> = ({ text, highlight, size, delay = 0, stagger = 3, weight = 720, color = C.ink, align = 'left', lineHeight = 1.06, maxWidth, hlColor }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const words = text.split(/\s+/).filter(Boolean);

  // which word indices belong to the highlight phrase
  const hl = new Set<number>();
  if (highlight) {
    const h = highlight.toLowerCase().split(/\s+/);
    const lw = words.map((w) => w.toLowerCase().replace(/[.,!?:;"'’]/g, ''));
    for (let i = 0; i + h.length <= lw.length; i++) {
      if (h.every((x, j) => lw[i + j] === x.replace(/[.,!?:;"'’]/g, ''))) {
        for (let j = 0; j < h.length; j++) hl.add(i + j);
        break;
      }
    }
  }
  const markerStart = delay + words.length * stagger + 4;
  // one continuous sweep across the whole phrase, word by word
  const sweep = interpolate(frame - markerStart, [0, 6 + hl.size * 4], [0, 1], {
    extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic),
  });
  const hlIdx = [...hl].sort((a, b) => a - b);
  const markerFor = (i: number) => {
    const k = hlIdx.indexOf(i);
    return Math.max(0, Math.min(1, sweep * hlIdx.length - k));
  };

  return (
    <div
      style={{
        fontFamily: FONT, fontSize: size, fontWeight: weight, color, lineHeight,
        letterSpacing: '-0.035em', textAlign: align, maxWidth,
        display: 'flex', flexWrap: 'wrap', justifyContent: align === 'center' ? 'center' : 'flex-start',
        columnGap: size * 0.24, fontVariationSettings: '"opsz" 96',
      }}
    >
      {words.map((w, i) => {
        const p = spring({ frame: frame - delay - i * stagger, fps, config: SPRING.snappy });
        const isHl = hl.has(i);
        return (
          <span key={i} style={{ position: 'relative', display: 'inline-block', paddingBottom: size * 0.06 }}>
            {isHl ? (
              <span
                style={{
                  position: 'absolute', top: '18%', bottom: '4%',
                  // join neighbouring highlighted words into one marker
                  left: hl.has(i - 1) ? 0 : -size * 0.1,
                  right: hl.has(i + 1) ? -size * 0.25 : -size * 0.1,
                  background: C.lime,
                  borderRadius: `${hl.has(i - 1) ? 0 : size * 0.12}px ${hl.has(i + 1) ? 0 : size * 0.12}px ${hl.has(i + 1) ? 0 : size * 0.12}px ${hl.has(i - 1) ? 0 : size * 0.12}px`,
                  transform: `scaleX(${markerFor(i)})`, transformOrigin: 'left center',
                }}
              />
            ) : null}
            <span
              style={{
                position: 'relative', display: 'inline-block', color: isHl && hlColor ? hlColor : undefined,
                transform: `translateY(${interpolate(p, [0, 1], [size * 0.55, 0])}px)`,
                opacity: interpolate(p, [0, 0.6], [0, 1], { extrapolateRight: 'clamp' }),
              }}
            >
              {w}
            </span>
          </span>
        );
      })}
    </div>
  );
};
