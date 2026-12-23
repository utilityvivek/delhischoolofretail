import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// One customer phrase, decoded: a big quote bubble, then the possible
// meanings branch out of it one by one (a fan of cards on landscape, a spine
// with branches on reels). A "?" badge marks the bubble once decoding starts.
export const Decode: React.FC<{ scene: Extract<Scene, { type: 'decode' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const n = scene.items.length;
  const starts = scene.items.map((it, i) => at(it.at, 40 + i * 24) + Math.round((it.delay ?? 0) * fps));
  const bp = spring({ frame: frame - 2, fps, config: SPRING.pop });
  const qp = spring({ frame: frame - starts[0] + 8, fps, config: SPRING.pop });
  const shake = frame < 30 ? Math.sin(frame * 1.4) * (1 - frame / 30) * 3 : 0;
  const latest = starts.reduce((acc, s, i) => (frame >= s ? i : acc), -1);

  const W = R ? 940 : 1640;
  const bubbleW = R ? 860 : 1040;
  const bubbleH = R ? 190 : 170;
  const gapY = R ? 70 : 110;

  const bubble = (
    <div style={{ position: 'absolute', left: (W - bubbleW) / 2, top: 0, width: bubbleW, height: bubbleH, transform: `scale(${interpolate(bp, [0, 1], [0.6, 1])}) rotate(${shake}deg)`, opacity: Math.min(1, bp * 2) }}>
      <div style={{ width: '100%', height: '100%', background: C.ink, borderRadius: 40, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 18, padding: '0 40px' }}>
        <span style={{ fontSize: R ? 120 : 130, lineHeight: 0.6, color: C.lime, fontWeight: 800, marginTop: R ? 40 : 46 }}>“</span>
        <span style={{ fontSize: R ? 66 : 76, fontWeight: 760, letterSpacing: '-0.035em', color: C.surface, lineHeight: 1.05 }}>{scene.quote}</span>
        <span style={{ fontSize: R ? 120 : 130, lineHeight: 0.6, color: C.lime, fontWeight: 800, marginTop: R ? 40 : 46 }}>”</span>
      </div>
      <svg width={60} height={40} style={{ position: 'absolute', left: bubbleW * 0.18, bottom: -34 }}>
        <path d="M0 0 L60 0 L8 38 Z" fill={C.ink} />
      </svg>
      {frame >= starts[0] - 8 ? (
        <div style={{ position: 'absolute', right: -26, top: -26, width: 78, height: 78, borderRadius: '50%', background: C.lime, border: `4px solid ${C.ink}`, display: 'grid', placeItems: 'center', fontSize: 50, fontWeight: 800, transform: `scale(${qp}) rotate(${(1 - qp) * -30}deg)` }}>?</div>
      ) : null}
    </div>
  );

  const card = (it: Extract<Scene, { type: 'decode' }>['items'][number], i: number, style: React.CSSProperties) => {
    const p = spring({ frame: frame - starts[i], fps, config: SPRING.snappy });
    const on = i === latest;
    return (
      <div key={i} style={{ position: 'absolute', ...style, background: C.surface, border: `${on ? 3 : 2}px solid ${on ? C.ink : C.borderStrong}`, borderRadius: 28, padding: R ? '20px 24px' : '26px 26px', display: 'flex', flexDirection: R ? 'row' : 'column', alignItems: R ? 'center' : 'flex-start', gap: R ? 22 : 14, opacity: frame >= starts[i] ? Math.min(1, p * 1.6) : 0, transform: `translateY(${(1 - p) * 30}px)`, boxShadow: on ? '0 30px 60px -36px rgba(21,23,28,0.45)' : 'none' }}>
        <div style={{ width: R ? 84 : 76, height: R ? 84 : 76, borderRadius: 20, background: on ? C.lime : C.paper, border: `2px solid ${on ? C.ink : C.borderStrong}`, display: 'grid', placeItems: 'center', flexShrink: 0 }}>
          <Icon name={it.icon ?? 'search'} size={R ? 46 : 42} strokeWidth={2.2} progress={interpolate(frame - starts[i], [4, 20], [0, 1], clamp)} />
        </div>
        <div>
          <div style={{ fontSize: R ? 40 : 38, fontWeight: 780, letterSpacing: '-0.03em', lineHeight: 1.1 }}>{it.title}</div>
          {it.text ? <div style={{ fontSize: R ? 29 : 28, fontWeight: 580, color: C.inkSoft, lineHeight: 1.25, marginTop: 6 }}>{it.text}</div> : null}
        </div>
      </div>
    );
  };

  if (R) {
    // spine down the left, a branch to each card
    const top0 = bubbleH + gapY;
    const cardH = 150, gap = 22, spineX = 40;
    const rowY = (i: number) => top0 + i * (cardH + gap);
    const spineEnd = latest >= 0 ? rowY(latest) + cardH / 2 : top0;
    const sp = interpolate(frame - starts[0], [-10, 0], [0, 1], clamp);
    return (
      <div style={{ position: 'relative', width: W, height: rowY(n - 1) + cardH, fontFamily: FONT }}>
        <svg width={W} height={rowY(n - 1) + cardH} style={{ position: 'absolute', inset: 0 }}>
          {latest >= 0 || sp > 0 ? <line x1={spineX} y1={bubbleH + 10} x2={spineX} y2={bubbleH + 10 + (spineEnd - bubbleH - 10) * sp} stroke={C.ink} strokeWidth={6} strokeLinecap="round" /> : null}
          {scene.items.map((_, i) => {
            const bpI = interpolate(frame - starts[i], [0, 8], [0, 1], clamp);
            return bpI > 0 ? <line key={i} x1={spineX} y1={rowY(i) + cardH / 2} x2={spineX + 50 * bpI} y2={rowY(i) + cardH / 2} stroke={C.ink} strokeWidth={6} strokeLinecap="round" /> : null;
          })}
        </svg>
        {bubble}
        {scene.items.map((it, i) => card(it, i, { left: 90, top: rowY(i), width: W - 90, height: cardH }))}
      </div>
    );
  }

  // landscape: fan of cards under the bubble
  const gap = 24;
  const cardW = (W - (n - 1) * gap) / n;
  const top0 = bubbleH + gapY;
  const cardH = 250;
  const ox = W / 2, oy = bubbleH + 6;
  return (
    <div style={{ position: 'relative', width: W, height: top0 + cardH, fontFamily: FONT }}>
      <svg width={W} height={top0 + cardH} style={{ position: 'absolute', inset: 0, overflow: 'visible' }}>
        {scene.items.map((_, i) => {
          const cx = i * (cardW + gap) + cardW / 2;
          const lp = interpolate(frame - starts[i], [-6, 8], [0, 1], clamp);
          if (lp <= 0) return null;
          const my = oy + (top0 - oy) / 2;
          return <path key={i} d={`M${ox} ${oy} C ${ox} ${my}, ${cx} ${my}, ${cx} ${top0 - 4}`} stroke={C.ink} strokeWidth={5} fill="none" strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - lp} />;
        })}
      </svg>
      {bubble}
      {scene.items.map((it, i) => card(it, i, { left: i * (cardW + gap), top: top0, width: cardW, height: cardH }))}
    </div>
  );
};
