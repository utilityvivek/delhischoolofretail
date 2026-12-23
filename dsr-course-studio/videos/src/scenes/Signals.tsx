import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import type { Scene } from '../types';
import { RED } from './Report';

const LAMP: Record<'green' | 'yellow' | 'red', string> = { green: '#3FAE5A', yellow: '#E6B422', red: RED };

// A traffic light for a judgement call: each lamp lights on its line and
// its card (title + guidance) slides in beside it; earlier cards stay,
// dimmed. Vertical light on landscape, horizontal on reels.
export const Signals: React.FC<{ scene: Extract<Scene, { type: 'signals' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const starts = scene.items.map((it, i) => at(it.at, 10 + i * 40) + Math.round((it.delay ?? 0) * fps));
  const active = starts.reduce((acc, s, i) => (frame >= s ? i : acc), -1);
  const noteF = scene.note ? at(scene.note.at, 0) + Math.round((scene.note.delay ?? 0) * fps) : Infinity;
  const np = spring({ frame: Number.isFinite(noteF) ? frame - noteF : -1, fps, config: SPRING.pop });
  const title = spring({ frame, fps, config: SPRING.snappy });
  const lamp = R ? 90 : 110;

  const light = (
    <div style={{ display: 'flex', flexDirection: R ? 'row' : 'column', gap: R ? 22 : 26, background: C.ink, borderRadius: 48, padding: R ? '18px 30px' : '30px 22px', flexShrink: 0 }}>
      {scene.items.map((it, i) => {
        const on = i === active;
        const p = spring({ frame: frame - starts[i], fps, config: SPRING.pop });
        return (
          <div key={i} style={{ width: lamp, height: lamp, borderRadius: '50%', background: on ? LAMP[it.color] : 'rgba(255,255,255,0.12)', boxShadow: on ? `0 0 ${50 * p}px ${LAMP[it.color]}` : 'none', transform: `scale(${on ? 1 + 0.05 * Math.sin(frame / 6) : 1})` }} />
        );
      })}
    </div>
  );

  return (
    <div style={{ width: R ? 940 : 1500, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: R ? 26 : 30 }}>
      {scene.title ? <div style={{ fontSize: R ? 56 : 64, fontWeight: 740, letterSpacing: '-0.035em', textAlign: R ? 'left' : 'center', opacity: title }}>{scene.title}</div> : null}
      <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 24 : 50, alignItems: R ? 'center' : 'stretch' }}>
        {light}
        <div style={{ flex: 1, width: R ? '100%' : undefined, display: 'flex', flexDirection: 'column', gap: R ? 14 : 18, justifyContent: 'center' }}>
          {scene.items.map((it, i) => {
            if (frame < starts[i]) return null;
            const p = spring({ frame: frame - starts[i], fps, config: SPRING.snappy });
            const on = i === active;
            return (
              <div key={i} style={{ display: 'flex', gap: 18, alignItems: 'flex-start', background: C.surface, border: `${on ? 3 : 2}px solid ${on ? C.ink : C.borderStrong}`, borderLeft: `14px solid ${LAMP[it.color]}`, borderRadius: 22, padding: R ? '16px 22px' : '20px 26px', opacity: Math.min(1, p * 1.6) * (on ? 1 : 0.55), transform: `translateX(${(1 - p) * 40}px)` }}>
                <div>
                  <div style={{ fontSize: R ? 38 : 42, fontWeight: 780, letterSpacing: '-0.03em' }}>{it.title}</div>
                  <div style={{ fontSize: R ? 30 : 32, fontWeight: 580, color: C.inkSoft, lineHeight: 1.25, marginTop: 4 }}>{it.text}</div>
                </div>
              </div>
            );
          })}
        </div>
      </div>
      {scene.note && frame >= noteF ? (
        <div style={{ alignSelf: 'center', background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '10px 28px', fontSize: R ? 32 : 36, fontWeight: 760, opacity: Math.min(1, np * 2), transform: `scale(${interpolate(np, [0, 1], [0.7, 1])})` }}>{scene.note.text}</div>
      ) : null}
    </div>
  );
};
