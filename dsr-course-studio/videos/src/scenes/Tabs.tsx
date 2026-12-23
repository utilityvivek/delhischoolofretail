import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// A tab bar of cases (one per reason) over a single panel. Each cue switches
// the active tab and the panel swaps to that case's answer; visited tabs keep
// a small tick. An optional rule note lands under the panel.
export const Tabs: React.FC<{ scene: Extract<Scene, { type: 'tabs' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const n = scene.tabs.length;
  const starts = scene.tabs.map((t, i) => at(t.at, 30 + i * 60) + Math.round((t.delay ?? 0) * fps));
  const active = starts.reduce((acc, s, i) => (frame >= s ? i : acc), -1);
  const noteF = scene.note ? at(scene.note.at, 0) + Math.round((scene.note.delay ?? 0) * fps) : Infinity;
  const np = spring({ frame: Number.isFinite(noteF) ? frame - noteF : -1, fps, config: SPRING.pop });
  const title = spring({ frame, fps, config: SPRING.snappy });
  const W = R ? 940 : 1560;
  const bar = spring({ frame: frame - 4, fps, config: SPRING.snappy });

  const tab = (t: Extract<Scene, { type: 'tabs' }>['tabs'][number], i: number) => {
    const on = i === active;
    const seen = active >= 0 && i < active;
    const p = spring({ frame: frame - starts[i], fps, config: SPRING.pop });
    return (
      <div key={i} style={{ flex: R ? undefined : 1, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 12, padding: R ? '16px 18px' : '18px 20px', borderRadius: 999, background: on ? C.ink : 'transparent', color: on ? C.surface : C.inkSoft, transform: on ? `scale(${interpolate(p, [0, 1], [0.9, 1])})` : 'none', fontSize: R ? 32 : 32, fontWeight: on ? 760 : 640, whiteSpace: 'nowrap' }}>
        {seen ? <Icon name="check" size={28} strokeWidth={3} color={C.ink} /> : <Icon name={t.icon ?? 'chat'} size={30} strokeWidth={2.2} color={on ? C.lime : C.muted} />}
        {t.label}
      </div>
    );
  };

  const cur = active >= 0 ? scene.tabs[active] : null;
  const pp = active >= 0 ? spring({ frame: frame - starts[active], fps, config: SPRING.snappy }) : 0;
  const sayP = active >= 0 ? interpolate(frame - starts[active], [16, 30], [0, 1], clamp) : 0;

  return (
    <div style={{ width: W, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: R ? 24 : 26 }}>
      {scene.title ? <div style={{ fontSize: R ? 58 : 62, fontWeight: 740, letterSpacing: '-0.035em', opacity: title, textAlign: R ? 'left' : 'center' }}>{scene.title}</div> : null}
      <div style={{ display: R ? 'grid' : 'flex', gridTemplateColumns: R ? '1fr 1fr' : undefined, gap: R ? 8 : 6, background: C.sunken, border: `2px solid ${C.border}`, borderRadius: R ? 40 : 999, padding: 8, opacity: bar, transform: `translateY(${(1 - bar) * 16}px)` }}>
        {scene.tabs.map(tab)}
      </div>
      <div style={{ position: 'relative', minHeight: R ? 470 : 330 }}>
        {cur ? (
          <div key={active} style={{ background: C.surface, border: `2px solid ${C.ink}`, borderRadius: 34, padding: R ? '34px 34px' : '38px 46px', display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 22 : 40, alignItems: 'flex-start', opacity: Math.min(1, pp * 1.5), transform: `translateY(${(1 - pp) * 24}px)`, boxShadow: '0 40px 70px -46px rgba(21,23,28,0.5)' }}>
            <div style={{ width: R ? 100 : 128, height: R ? 100 : 128, borderRadius: 30, background: C.lime, border: `3px solid ${C.ink}`, display: 'grid', placeItems: 'center', flexShrink: 0 }}>
              <Icon name={cur.icon ?? 'chat'} size={R ? 56 : 70} strokeWidth={2.2} progress={interpolate(frame - starts[active], [2, 20], [0, 1], clamp)} />
            </div>
            <div style={{ flex: 1 }}>
              <div style={{ fontSize: R ? 46 : 54, fontWeight: 780, letterSpacing: '-0.035em', lineHeight: 1.08 }}>{cur.title}</div>
              <div style={{ fontSize: R ? 33 : 36, fontWeight: 560, color: C.inkSoft, lineHeight: 1.3, marginTop: 10 }}>{cur.text}</div>
              {cur.say ? (
                <div style={{ display: 'inline-flex', gap: 12, alignItems: 'flex-start', marginTop: 20, background: C.ink, color: C.surface, borderRadius: '24px 24px 24px 6px', padding: R ? '16px 24px' : '16px 28px', fontSize: R ? 31 : 33, fontWeight: 640, lineHeight: 1.3, opacity: sayP, transform: `translateY(${(1 - sayP) * 12}px)` }}>
                  <span style={{ color: C.lime, fontSize: 52, lineHeight: 0.8, fontWeight: 800 }}>“</span>
                  <span>{cur.say}</span>
                </div>
              ) : null}
            </div>
          </div>
        ) : null}
      </div>
      {scene.note && frame >= noteF ? (
        <div style={{ alignSelf: 'center', display: 'flex', alignItems: 'center', gap: 12, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: R ? 28 : 999, padding: R ? '14px 26px' : '12px 30px', fontSize: R ? 31 : 34, fontWeight: 740, lineHeight: 1.25, opacity: Math.min(1, np * 2), transform: `scale(${interpolate(np, [0, 1], [0.7, 1])})` }}>
          <Icon name="tag" size={34} strokeWidth={2.4} progress={np} />
          {scene.note.text}
        </div>
      ) : null}
    </div>
  );
};
