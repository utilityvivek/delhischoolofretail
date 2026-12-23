import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// A sign-up screen that only fills in with permission: locked fields wait
// behind a padlock, the purpose of the data shows first, the optional choice
// is marked as the customer's, and only when consent ticks do the locked
// fields type in and the button turns on.
export const Form: React.FC<{ scene: Extract<Scene, { type: 'form' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const cue = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const consentF = cue(scene.consent, 200);
  const fieldF = scene.fields.map((f, i) => (f.locked ? consentF + 8 + i * 4 : cue(f, 20 + i * 20)));
  const purposeF = cue(scene.purpose, 80);
  const choiceF = cue(scene.choice, 140);
  const appear = spring({ frame, fps, config: SPRING.soft });
  const cp = spring({ frame: Number.isFinite(consentF) ? frame - consentF : -1, fps, config: SPRING.pop });
  const on = frame >= consentF;
  const W = R ? 900 : 1040;
  const fs = R ? 34 : 34;

  const pop = (f: number) => spring({ frame: Number.isFinite(f) ? frame - f : -1, fps, config: SPRING.snappy });

  return (
    <div style={{ width: W, fontFamily: FONT, background: C.surface, borderRadius: 40, border: `3px solid ${C.ink}`, overflow: 'hidden', boxShadow: '0 50px 80px -50px rgba(21,23,28,0.55)', opacity: appear, transform: `translateY(${(1 - appear) * 40}px)` }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 14, background: C.ink, color: C.surface, padding: R ? '20px 30px' : '20px 34px', fontSize: R ? 36 : 36, fontWeight: 760 }}>
        <span style={{ width: 18, height: 18, borderRadius: '50%', background: C.lime }} />
        {scene.title}
      </div>
      <div style={{ padding: R ? '24px 30px 30px' : '22px 34px 28px', display: 'flex', flexDirection: 'column', gap: R ? 18 : 14 }}>
        {scene.fields.map((f, i) => {
          const tf = fieldF[i];
          const chars = Math.floor(interpolate(frame, [tf, tf + 18], [0, f.value.length], clamp));
          const locked = f.locked && !on;
          return (
            <div key={i}>
              <div style={{ fontSize: R ? 26 : 24, fontWeight: 700, color: C.muted, marginBottom: 6 }}>{f.label}</div>
              <div style={{ position: 'relative', height: R ? 74 : 66, borderRadius: 16, border: `2px solid ${locked ? C.borderStrong : C.ink}`, background: locked ? C.sunken : C.surface, display: 'flex', alignItems: 'center', padding: '0 20px', fontSize: fs, fontWeight: 700, fontVariantNumeric: 'tabular-nums' }}>
                {frame >= tf ? f.value.slice(0, chars) : ''}
                {frame >= tf && chars < f.value.length ? <span style={{ width: 3, height: fs, background: C.ink, marginLeft: 2 }} /> : null}
                {locked ? (
                  <span style={{ display: 'inline-flex', alignItems: 'center', gap: 10, color: C.inkSoft, fontSize: R ? 28 : 28, fontWeight: 720 }}>
                    <Icon name="lock" size={30} strokeWidth={2.4} color={C.inkSoft} /> {scene.lockText ?? 'Pehle ijaazat'}
                  </span>
                ) : null}
              </div>
            </div>
          );
        })}
        {scene.purpose && frame >= purposeF ? (() => {
          const p = pop(purposeF);
          return (
            <div style={{ display: 'flex', alignItems: 'center', gap: 14, background: 'rgba(197,248,42,0.35)', border: `2px solid ${C.ink}`, borderRadius: 18, padding: R ? '14px 20px' : '12px 20px', fontSize: R ? 30 : 30, fontWeight: 700, opacity: Math.min(1, p * 1.6), transform: `translateY(${(1 - p) * 14}px)` }}>
              <Icon name="search" size={32} strokeWidth={2.4} progress={p} />
              {scene.purpose.text}
            </div>
          );
        })() : null}
        {scene.choice && frame >= choiceF ? (() => {
          const p = pop(choiceF);
          return (
            <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 14, border: `2px solid ${C.borderStrong}`, borderRadius: 18, padding: R ? '14px 20px' : '12px 20px', opacity: Math.min(1, p * 1.6), transform: `translateY(${(1 - p) * 14}px)` }}>
              <span style={{ fontSize: R ? 30 : 30, fontWeight: 700 }}>{scene.choice.label}</span>
              <span style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
                <span style={{ background: C.ink, color: C.lime, borderRadius: 999, padding: '4px 14px', fontSize: R ? 24 : 24, fontWeight: 760, whiteSpace: 'nowrap' }}>{scene.choice.tag}</span>
                <span style={{ width: 76, height: 40, borderRadius: 20, background: C.sunken, border: `2px solid ${C.borderStrong}`, position: 'relative', flexShrink: 0 }}>
                  <span style={{ position: 'absolute', left: 18, top: 4, width: 28, height: 28, borderRadius: '50%', background: C.surface, border: `2px solid ${C.mutedSoft}` }} />
                </span>
              </span>
            </div>
          );
        })() : null}
        <div style={{ display: 'flex', alignItems: 'center', gap: 16, fontSize: R ? 31 : 31, fontWeight: 720, opacity: frame >= consentF - 30 ? 1 : 0.35 }}>
          <span style={{ width: 46, height: 46, borderRadius: 12, border: `3px solid ${C.ink}`, background: on ? C.lime : C.surface, display: 'grid', placeItems: 'center', flexShrink: 0, transform: on ? `scale(${interpolate(cp, [0, 1], [0.7, 1])})` : 'none' }}>
            {on ? <Icon name="check" size={32} strokeWidth={3.2} progress={cp} /> : null}
          </span>
          {scene.consent.text}
        </div>
        <div style={{ alignSelf: 'stretch', textAlign: 'center', borderRadius: 18, padding: R ? '16px' : '14px', fontSize: R ? 34 : 34, fontWeight: 800, background: on ? C.lime : C.sunken, color: on ? C.ink : C.mutedSoft, border: `3px solid ${on ? C.ink : C.borderStrong}` }}>{scene.button}</div>
      </div>
    </div>
  );
};
