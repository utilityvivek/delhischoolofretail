import React from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame } from 'remotion';
import { C, FONT } from './brand';
import { Person, type Arms } from './illustrations/Person';
import { CAST } from './illustrations/cast';

// Three talking-gesture styles side by side, same character, same speech
// rhythm, so the owner can pick one. 1920×1080.
const OPTIONS: { key: string; arms: Arms; title: string; note: string }[] = [
  { key: 'A', arms: 'explain', title: 'Explaining hands', note: 'Both hands open in front, palms up, rising in turn' },
  { key: 'B', arms: 'emphasis', title: 'One-hand emphasis', note: 'One hand marks the beats, opens out now and then' },
  { key: 'C', arms: 'clasp', title: 'Calm clasp', note: 'Hands together at the waist, lift and part on the beat' },
];

export const GestureOptions: React.FC<{ who?: string }> = ({ who = 'neha' }) => {
  const frame = useCurrentFrame();
  // speech comes in phrases: talk for ~2.6 s, pause ~0.7 s
  const cycle = frame % 100;
  const talking = cycle < 78;
  return (
    <AbsoluteFill style={{ background: C.paper, fontFamily: FONT, color: C.ink, padding: '48px 64px' }}>
      <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 14, fontSize: 24, fontWeight: 720 }}>
          <Img src={staticFile('brand/logo.png')} style={{ width: 44, height: 44 }} />
          Delhi School of Retail
        </div>
        <div style={{ fontSize: 22, fontWeight: 650, color: C.inkSoft }}>Talking gesture · pick one</div>
      </div>
      <div style={{ display: 'flex', gap: 28, marginTop: 30, flex: 1 }}>
        {OPTIONS.map((o) => (
          <div key={o.key} style={{ flex: 1, background: C.surface, border: `2px solid ${C.border}`, borderRadius: 28, overflow: 'hidden', display: 'flex', flexDirection: 'column' }}>
            <div style={{ flex: 1, background: '#F3F1EC', position: 'relative' }}>
              <svg width="100%" height="100%" viewBox="-190 -540 380 470" preserveAspectRatio="xMidYMax meet" style={{ position: 'absolute', inset: 0 }}>
                <Person style={CAST[who]} x={0} y={0} pose={{ mouth: talking ? 'talk' : 'neutral', arms: o.arms, look: 'right', talkPhase: frame * 0.9 }} />
              </svg>
              <div style={{ position: 'absolute', left: 24, top: 22, width: 64, height: 64, borderRadius: 18, background: C.lime, border: `3px solid ${C.ink}`, display: 'grid', placeItems: 'center', fontSize: 38, fontWeight: 800 }}>{o.key}</div>
            </div>
            <div style={{ padding: '18px 26px 22px', minHeight: 132 }}>
              <div style={{ fontSize: 38, fontWeight: 790, letterSpacing: '-0.03em' }}>{o.title}</div>
              <div style={{ fontSize: 22, fontWeight: 600, color: C.inkSoft, marginTop: 6 }}>{o.note}</div>
            </div>
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};
