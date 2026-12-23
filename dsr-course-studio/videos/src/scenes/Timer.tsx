import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// A short pitch against the clock: a countdown ring starts when the pitch is
// spoken, the pitch's words light up as they are said, and the clock stops
// when the pitch ends, with a tick showing how few seconds it took.
export const Timer: React.FC<{ scene: Extract<Scene, { type: 'timer' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const startF = at(scene.pitchAt, 30);
  const endF = scene.pitchEnd ? at(scene.pitchEnd, duration) - 6 : startF + scene.seconds * fps;
  const total = scene.seconds * fps;
  const elapsed = Math.max(0, Math.min(frame, endF) - startF);
  const left = Math.max(0, total - elapsed);
  const done = frame >= endF;
  const used = Math.max(1, scene.seconds - Math.ceil(Math.max(0, total - (endF - startF)) / fps));
  const dp = spring({ frame: frame - endF, fps, config: SPRING.pop });
  const appear = spring({ frame, fps, config: SPRING.soft });
  const words = scene.pitch.split(' ');
  const revealed = interpolate(frame, [startF, Math.max(startF + 1, endF - 4)], [0, words.length], clamp);
  const chipF = (scene.chips ?? []).map((c, i) => at(c.at, endF + 10 + i * 12) + Math.round((c.delay ?? 0) * fps));

  const size = R ? 330 : 380, sw = R ? 26 : 30, r = (size - sw) / 2, circ = 2 * Math.PI * r;
  const ring = (
    <div style={{ position: 'relative', width: size, height: size, flexShrink: 0, opacity: appear, transform: `scale(${0.85 + 0.15 * appear})` }}>
      <svg width={size} height={size} style={{ position: 'absolute', inset: 0, transform: 'rotate(-90deg)' }}>
        <circle cx={size / 2} cy={size / 2} r={r} stroke={C.sunken} strokeWidth={sw} fill="none" />
        <circle cx={size / 2} cy={size / 2} r={r} stroke={done ? C.lime : C.ink} strokeWidth={sw} fill="none" strokeLinecap="round" strokeDasharray={circ} strokeDashoffset={circ * (1 - left / total)} />
      </svg>
      <div style={{ position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ fontSize: R ? 120 : 140, fontWeight: 800, letterSpacing: '-0.05em', lineHeight: 1, fontVariantNumeric: 'tabular-nums' }}>{Math.ceil(left / fps)}</div>
        <div style={{ fontSize: R ? 28 : 30, fontWeight: 680, color: C.muted, marginTop: 4 }}>second</div>
      </div>
      {done ? (
        <div style={{ position: 'absolute', right: R ? -10 : -20, top: R ? 0 : 10, display: 'flex', alignItems: 'center', gap: 8, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '8px 18px 8px 10px', fontSize: R ? 28 : 30, fontWeight: 800, transform: `scale(${dp}) rotate(${(1 - dp) * -20 + 4}deg)` }}>
          <Icon name="check" size={30} strokeWidth={3} progress={dp} />
          {used} sec
        </div>
      ) : null}
    </div>
  );

  const bubble = (
    <div style={{ position: 'relative', background: C.surface, border: `3px solid ${C.ink}`, borderRadius: '34px 34px 34px 8px', padding: R ? '28px 32px' : '34px 42px', opacity: appear, transform: `translateY(${(1 - appear) * 20}px)` }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 10, fontSize: R ? 26 : 26, fontWeight: 760, letterSpacing: '0.08em', textTransform: 'uppercase', color: C.muted, marginBottom: 10 }}>
        <Icon name="chat" size={30} strokeWidth={2.2} color={C.muted} /> Pitch
      </div>
      <div style={{ fontSize: R ? 44 : 50, fontWeight: 740, letterSpacing: '-0.03em', lineHeight: 1.22 }}>
        {words.map((w, i) => (
          <span key={i} style={{ color: i < revealed ? C.ink : C.borderStrong }}>{w}{i < words.length - 1 ? ' ' : ''}</span>
        ))}
      </div>
    </div>
  );

  const chips = scene.chips ? (
    <div style={{ display: 'flex', flexWrap: 'wrap', gap: 14, marginTop: R ? 0 : 26 }}>
      {scene.chips.map((c, i) => {
        if (frame < chipF[i]) return null;
        const p = spring({ frame: frame - chipF[i], fps, config: SPRING.pop });
        return (
          <span key={i} style={{ display: 'inline-flex', alignItems: 'center', gap: 10, background: C.ink, color: C.surface, borderRadius: 999, padding: '10px 24px 10px 14px', fontSize: R ? 30 : 32, fontWeight: 740, transform: `scale(${interpolate(p, [0, 1], [0.6, 1])})`, opacity: Math.min(1, p * 2) }}>
            <Icon name={c.icon ?? 'check'} size={30} strokeWidth={2.6} color={C.lime} progress={p} />
            {c.text}
          </span>
        );
      })}
    </div>
  ) : null;

  return R ? (
    <div style={{ width: 940, fontFamily: FONT, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 30 }}>
      {scene.title ? <div style={{ alignSelf: 'flex-start', fontSize: 56, fontWeight: 740, letterSpacing: '-0.035em' }}>{scene.title}</div> : null}
      {ring}
      {bubble}
      {chips}
    </div>
  ) : (
    <div style={{ width: 1600, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: 30 }}>
      {scene.title ? <div style={{ fontSize: 62, fontWeight: 740, letterSpacing: '-0.035em', textAlign: 'center' }}>{scene.title}</div> : null}
      <div style={{ display: 'flex', alignItems: 'center', gap: 70 }}>
        {ring}
        <div style={{ flex: 1 }}>{bubble}{chips}</div>
      </div>
    </div>
  );
};
