import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';
import { RED } from './Report';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// Reflex replies to avoid: each quote lands as the associate's line, then a
// red pen strikes through it, the card fades back, and the reason pops in.
export const STRIKE_AFTER = 1.2; // seconds after the quote when no strike cue is given

export const Strike: React.FC<{ scene: Extract<Scene, { type: 'strike' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const cue = (c: { at?: string; delay?: number } | undefined, fb: number) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : fb);
  const starts = scene.items.map((it, i) => cue(it, 10 + i * 60));
  const strikes = scene.items.map((it, i) => (it.strike ? cue(it.strike, starts[i] + STRIKE_AFTER * fps) : starts[i] + Math.round(STRIKE_AFTER * fps)));
  const title = spring({ frame, fps, config: SPRING.snappy });

  return (
    <div style={{ width: R ? 940 : 1500, fontFamily: FONT, display: 'flex', flexDirection: 'column', gap: R ? 34 : 34 }}>
      {scene.title ? <div style={{ fontSize: R ? 58 : 64, fontWeight: 740, letterSpacing: '-0.035em', opacity: title, transform: `translateY(${(1 - title) * 20}px)` }}>{scene.title}</div> : null}
      {scene.items.map((it, i) => {
        if (frame < starts[i]) return <div key={i} style={{ height: R ? 250 : 170 }} />;
        const p = spring({ frame: frame - starts[i], fps, config: SPRING.snappy });
        const sp = interpolate(frame - strikes[i], [0, 12], [0, 1], clamp);
        const rp = spring({ frame: frame - strikes[i] - 6, fps, config: SPRING.pop });
        return (
          <div key={i} style={{ display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: R ? 'flex-start' : 'center', gap: R ? 16 : 30, opacity: Math.min(1, p * 1.6), transform: `translateX(${(1 - p) * -40}px)` }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 22, flex: R ? undefined : 1, width: R ? '100%' : undefined }}>
              <div style={{ width: 84, height: 84, borderRadius: '50%', background: C.ink, display: 'grid', placeItems: 'center', flexShrink: 0 }}>
                <Icon name="user" size={46} color={C.lime} strokeWidth={2.2} />
              </div>
              <div style={{ position: 'relative', flex: 1, background: C.surface, border: `2px solid ${C.borderStrong}`, borderRadius: '30px 30px 30px 8px', padding: R ? '22px 28px' : '26px 34px', opacity: interpolate(sp, [0, 1], [1, 0.72]) }}>
                <span
                  style={{
                    fontSize: R ? 42 : 50, fontWeight: 720, letterSpacing: '-0.03em', lineHeight: 1.25,
                    backgroundImage: `linear-gradient(${RED}, ${RED})`, backgroundRepeat: 'no-repeat', backgroundPosition: '0 58%',
                    backgroundSize: `${sp * 100}% 7px`, boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone',
                  }}
                >
                  “{it.quote}”
                </span>
              </div>
            </div>
            <div style={{ width: R ? undefined : 400, flexShrink: 0, display: 'flex' }}>
            {frame >= strikes[i] + 6 ? (
              <div style={{ display: 'flex', alignItems: 'center', gap: 12, flexShrink: 0, marginLeft: R ? 106 : 0, border: `4px solid ${RED}`, color: RED, background: C.surface, borderRadius: 999, padding: '10px 26px 10px 16px', fontSize: R ? 34 : 36, fontWeight: 780, whiteSpace: 'nowrap', transform: `scale(${interpolate(rp, [0, 1], [0.6, 1])}) rotate(${interpolate(rp, [0, 1], [-8, -2])}deg)` }}>
                <Icon name="cross" size={34} color={RED} strokeWidth={3} progress={rp} />
                {it.reason}
              </div>
            ) : null}
            </div>
          </div>
        );
      })}
    </div>
  );
};
