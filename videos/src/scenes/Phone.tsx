import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { AirFryer } from '../components/AirFryer';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// The customer's phone with an online listing. Each check highlights the
// listing row it is about (with a "?" marker) and ticks into the list beside
// the phone; then the store's own advantages pop in as chips, and a policy
// note lands last.
export const Phone: React.FC<{ scene: Extract<Scene, { type: 'phone' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const cue = (c: { at?: string; delay?: number }, fb: number) => at(c.at, fb) + Math.round((c.delay ?? 0) * fps);
  const checkF = scene.checks.map((c, i) => cue(c, 40 + i * 24));
  const perkF = scene.perks.map((p, i) => cue(p, 140 + i * 16));
  const noteF = scene.note ? cue(scene.note, 220) : Infinity;
  const np = spring({ frame: Number.isFinite(noteF) ? frame - noteF : -1, fps, config: SPRING.pop });
  const ph = spring({ frame, fps, config: SPRING.soft });
  const activeCheck = checkF.reduce((acc, f, i) => (frame >= f ? i : acc), -1);
  const activeRow = activeCheck >= 0 && frame < (perkF[0] ?? Infinity) ? scene.checks[activeCheck].row : undefined;

  const pw = R ? 360 : 400, phh = R ? 560 : 610;
  const phone = (
    <div style={{ width: pw, height: phh, flexShrink: 0, background: C.ink, borderRadius: 54, padding: 14, transform: `translateY(${(1 - ph) * 60}px) rotate(${interpolate(ph, [0, 1], [-8, -3])}deg)`, opacity: Math.min(1, ph * 1.5), boxShadow: '0 50px 80px -50px rgba(21,23,28,0.7)' }}>
      <div style={{ width: '100%', height: '100%', background: C.surface, borderRadius: 42, overflow: 'hidden', display: 'flex', flexDirection: 'column' }}>
        <div style={{ height: 50, display: 'flex', alignItems: 'center', justifyContent: 'center' }}><div style={{ width: 110, height: 26, borderRadius: 999, background: C.ink }} /></div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 10, padding: '6px 22px', fontSize: 22, fontWeight: 700, color: C.muted }}>
          <Icon name="search" size={24} strokeWidth={2.4} color={C.muted} /> Online listing
        </div>
        <div style={{ margin: '6px 18px', height: R ? 130 : 150, borderRadius: 22, background: C.paper, display: 'grid', placeItems: 'center' }}>
          <AirFryer size={R ? 100 : 118} color="#5A5C66" />
        </div>
        <div style={{ padding: '6px 22px 4px', fontSize: R ? 26 : 28, fontWeight: 720, lineHeight: 1.15 }}>{scene.listing.title}</div>
        <div style={{ padding: '0 22px 8px', fontSize: R ? 40 : 46, fontWeight: 800, letterSpacing: '-0.03em' }}>{scene.listing.price}</div>
        {scene.listing.rows.map((r, i) => {
          const on = activeRow === i;
          const asked = scene.checks.some((c, j) => c.row === i && frame >= checkF[j]);
          return (
            <div key={i} style={{ position: 'relative', margin: '0 12px', padding: R ? '8px 12px' : '10px 12px', borderTop: `1px solid ${C.border}`, display: 'flex', justifyContent: 'space-between', gap: 10, fontSize: R ? 22 : 24, background: on ? 'rgba(197,248,42,0.6)' : 'transparent', borderRadius: on ? 10 : 0 }}>
              <span style={{ color: C.muted, fontWeight: 600 }}>{r.k}</span>
              <span style={{ fontWeight: 700, paddingRight: asked ? 34 : 0 }}>{r.v}</span>
              {asked ? <span style={{ position: 'absolute', right: 8, top: '50%', transform: 'translateY(-50%)', width: 28, height: 28, borderRadius: '50%', background: C.ink, color: C.lime, display: 'grid', placeItems: 'center', fontSize: 18, fontWeight: 800 }}>?</span> : null}
            </div>
          );
        })}
      </div>
    </div>
  );

  const checks = (
    <div style={{ display: 'flex', flexDirection: 'column', gap: R ? 12 : 14 }}>
      {scene.checks.map((c, i) => {
        if (frame < checkF[i]) return null;
        const p = spring({ frame: frame - checkF[i], fps, config: SPRING.snappy });
        const on = i === activeCheck && activeRow !== undefined;
        return (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 14, background: C.surface, border: `${on ? 3 : 2}px solid ${on ? C.ink : C.borderStrong}`, borderRadius: 20, padding: R ? '12px 16px' : '14px 22px', fontSize: R ? 30 : 34, fontWeight: 700, lineHeight: 1.2, opacity: Math.min(1, p * 1.6), transform: `translateX(${(1 - p) * 30}px)` }}>
            <div style={{ width: R ? 40 : 46, height: R ? 40 : 46, borderRadius: 12, background: C.ink, display: 'grid', placeItems: 'center', flexShrink: 0 }}>
              <Icon name="check" size={R ? 26 : 30} strokeWidth={3} color={C.lime} progress={interpolate(frame - checkF[i], [6, 16], [0, 1], clamp)} />
            </div>
            {c.text}
          </div>
        );
      })}
    </div>
  );

  const perks = (
    <div style={{ display: 'flex', flexWrap: 'wrap', gap: R ? 12 : 14 }}>
      {scene.perks.map((pk, i) => {
        if (frame < perkF[i]) return null;
        const p = spring({ frame: frame - perkF[i], fps, config: SPRING.pop });
        return (
          <span key={i} style={{ display: 'inline-flex', alignItems: 'center', gap: 10, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: R ? '10px 22px 10px 14px' : '12px 26px 12px 16px', fontSize: R ? 30 : 32, fontWeight: 760, transform: `scale(${interpolate(p, [0, 1], [0.6, 1])})`, opacity: Math.min(1, p * 2) }}>
            <Icon name={pk.icon ?? 'store'} size={32} strokeWidth={2.4} progress={p} />
            {pk.text}
          </span>
        );
      })}
    </div>
  );

  const label = (t: string, f: number) => (frame >= f ? <div style={{ fontSize: R ? 26 : 28, fontWeight: 760, letterSpacing: '0.08em', textTransform: 'uppercase', color: C.muted, marginBottom: R ? 10 : 12 }}>{t}</div> : null);
  const note = scene.note && frame >= noteF ? (
    <div style={{ alignSelf: R ? 'stretch' : 'flex-start', marginTop: R ? 6 : 10, display: 'flex', alignItems: 'center', gap: 12, background: C.ink, color: C.surface, borderRadius: 22, padding: '14px 24px', fontSize: R ? 29 : 32, fontWeight: 700, lineHeight: 1.25, opacity: Math.min(1, np * 2), transform: `scale(${interpolate(np, [0, 1], [0.8, 1])})` }}>
      <Icon name="tag" size={32} strokeWidth={2.4} color={C.lime} progress={np} />
      {scene.note.text}
    </div>
  ) : null;

  if (R) {
    return (
      <div style={{ width: 940, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: 26 }}>
        <div style={{ display: 'flex', gap: 26, alignItems: 'flex-start' }}>
          {phone}
          <div style={{ flex: 1, paddingTop: 20 }}>{label('Pehle jaanchiye', checkF[0])}{checks}</div>
        </div>
        <div>{label('Store ke fayde', perkF[0])}{perks}</div>
        {note}
      </div>
    );
  }
  return (
    <div style={{ width: 1600, fontFamily: FONT, display: 'flex', gap: 70, alignItems: 'flex-start' }}>
      <div style={{ paddingLeft: 30 }}>{phone}</div>
      <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: 26, paddingTop: 10 }}>
        <div>{label('Pehle jaanchiye', checkF[0])}{checks}</div>
        <div>{label('Store ke fayde', perkF[0])}{perks}</div>
        {note}
      </div>
    </div>
  );
};
