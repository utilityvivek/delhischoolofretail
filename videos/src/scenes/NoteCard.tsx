import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// A clipped customer card: initials avatar and name, then the useful facts
// written in one by one with a pen underline, a consent line that switches
// on, and a reminder tag at the bottom.
export const NoteCard: React.FC<{ scene: Extract<Scene, { type: 'notecard' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const cue = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const rowF = scene.rows.map((r, i) => cue(r, 30 + i * 30));
  const consentF = cue(scene.consent, 160);
  const tipF = cue(scene.tip, 200);
  const appear = spring({ frame, fps, config: SPRING.soft });
  const cp = spring({ frame: Number.isFinite(consentF) ? frame - consentF : -1, fps, config: SPRING.pop });
  const tp = spring({ frame: Number.isFinite(tipF) ? frame - tipF : -1, fps, config: SPRING.pop });
  const W = R ? 900 : 1100;
  const initials = scene.name.split(' ').map((w) => w[0]).join('').slice(0, 2).toUpperCase();

  return (
    <div style={{ width: W, fontFamily: FONT, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 26 }}>
      <div style={{ position: 'relative', width: W, background: '#FFFDF7', borderRadius: 24, border: `2px solid ${C.borderStrong}`, boxShadow: '0 40px 70px -46px rgba(21,23,28,0.55)', padding: R ? '40px 40px 34px' : '42px 52px 36px', transform: `translateY(${(1 - appear) * 50}px) rotate(${interpolate(appear, [0, 1], [3, 1])}deg)`, opacity: Math.min(1, appear * 1.5) }}>
        {/* clip */}
        <div style={{ position: 'absolute', left: '50%', top: -28, transform: 'translateX(-50%)', width: 120, height: 46, borderRadius: 12, background: C.mutedSoft, border: `3px solid ${C.inkSoft}` }} />
        <div style={{ display: 'flex', alignItems: 'center', gap: 24, paddingBottom: 22, borderBottom: `3px solid ${C.ink}` }}>
          <div style={{ width: R ? 104 : 110, height: R ? 104 : 110, borderRadius: '50%', background: C.lime, border: `3px solid ${C.ink}`, display: 'grid', placeItems: 'center', fontSize: R ? 44 : 46, fontWeight: 800, flexShrink: 0 }}>{initials}</div>
          <div>
            <div style={{ fontSize: R ? 52 : 56, fontWeight: 790, letterSpacing: '-0.035em', lineHeight: 1 }}>{scene.name}</div>
            {scene.sub ? <div style={{ fontSize: R ? 30 : 30, fontWeight: 620, color: C.inkSoft, marginTop: 6 }}>{scene.sub}</div> : null}
          </div>
        </div>
        <div style={{ display: 'flex', flexDirection: 'column' }}>
          {scene.rows.map((r, i) => {
            const shown = frame >= rowF[i];
            const ink = interpolate(frame - rowF[i], [0, 14], [0, 1], clamp);
            const chars = Math.floor(ink * r.v.length);
            return (
              <div key={i} style={{ display: R ? 'block' : 'flex', alignItems: 'baseline', gap: 20, padding: R ? '14px 0' : '16px 0', borderBottom: `2px dashed ${C.borderStrong}` }}>
                <div style={{ width: R ? undefined : 260, flexShrink: 0, fontSize: R ? 26 : 28, fontWeight: 740, letterSpacing: '0.06em', textTransform: 'uppercase', color: C.muted }}>{r.k}</div>
                <div style={{ position: 'relative', display: 'inline-block', fontSize: R ? 38 : 40, fontWeight: 720, letterSpacing: '-0.02em', minHeight: R ? 46 : 48, marginTop: R ? 4 : 0 }}>
                  {shown ? r.v.slice(0, chars) : ''}
                  {shown ? <div style={{ position: 'absolute', left: 0, bottom: -4, height: 5, width: `${ink * 100}%`, background: C.lime, borderRadius: 3 }} /> : null}
                </div>
              </div>
            );
          })}
        </div>
        {scene.consent ? (
          <div style={{ display: 'flex', alignItems: 'center', gap: 18, marginTop: 22, fontSize: R ? 32 : 34, fontWeight: 720, opacity: frame >= consentF - 20 ? 1 : 0.3 }}>
            <span style={{ width: 84, height: 44, borderRadius: 22, background: frame >= consentF ? C.lime : C.sunken, border: `3px solid ${frame >= consentF ? C.ink : C.borderStrong}`, position: 'relative', flexShrink: 0 }}>
              <span style={{ position: 'absolute', top: 4, left: 4 + 38 * Math.min(1, cp), width: 30, height: 30, borderRadius: '50%', background: frame >= consentF ? C.ink : C.mutedSoft }} />
            </span>
            {scene.consent.text}
          </div>
        ) : null}
      </div>
      {scene.tip && frame >= tipF ? (
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, background: C.ink, color: C.surface, borderRadius: R ? 24 : 999, padding: '14px 28px', fontSize: R ? 31 : 34, fontWeight: 720, transform: `scale(${interpolate(tp, [0, 1], [0.7, 1])})`, opacity: Math.min(1, tp * 2) }}>
          <Icon name="lock" size={32} strokeWidth={2.4} color={C.lime} progress={tp} />
          {scene.tip.text}
        </div>
      ) : null}
    </div>
  );
};
