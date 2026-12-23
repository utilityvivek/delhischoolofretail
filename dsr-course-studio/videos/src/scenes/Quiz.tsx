import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { KineticText } from '../components/KineticText';
import type { Scene } from '../types';

export const QUIZ_COUNT = 3; // seconds of countdown before the answer
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

// "Your turn": a question card, a short countdown ring while the viewer
// thinks, then the card flips to the answer on `answerAt`.
export const Quiz: React.FC<{ scene: Extract<Scene, { type: 'quiz' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const ansF = at(scene.answerAt, 120);
  const countF = ansF - QUIZ_COUNT * fps;
  const card = spring({ frame, fps, config: SPRING.soft });
  const flip = interpolate(frame - ansF, [0, 12], [0, 1], clamp);
  const showAnswer = flip >= 0.5;
  const t = interpolate(frame, [countF, ansF], [0, 1], clamp);
  const left = Math.max(1, Math.ceil(QUIZ_COUNT * (1 - t)));
  const ring = 64;
  const circ = 2 * Math.PI * (ring - 8);
  const W = R ? 900 : 1300;

  return (
    <div style={{ width: W, fontFamily: FONT, perspective: 1600, opacity: Math.min(1, card * 2), transform: `translateY(${(1 - card) * 40}px)` }}>
      <div
        style={{
          position: 'relative', borderRadius: 40, padding: R ? '54px 50px' : '60px 70px', minHeight: R ? 520 : 440,
          background: showAnswer ? C.lime : C.ink, color: showAnswer ? C.ink : C.surface, border: `4px solid ${C.ink}`,
          transform: `rotateY(${flip < 0.5 ? flip * 180 : (flip - 1) * 180}deg)`, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 26,
        }}
      >
        <div style={{ alignSelf: 'flex-start', borderRadius: 999, padding: '8px 22px', fontSize: R ? 32 : 30, fontWeight: 760, letterSpacing: '0.06em', textTransform: 'uppercase', background: showAnswer ? C.ink : C.lime, color: showAnswer ? C.lime : C.ink }}>
          {showAnswer ? scene.answerLabel ?? 'Benefit' : scene.kicker ?? 'Aap bataaiye'}
        </div>
        {showAnswer ? (
          <div style={{ fontSize: R ? 64 : 72, fontWeight: 760, letterSpacing: '-0.035em', lineHeight: 1.08 }}>{scene.answer}</div>
        ) : (
          <KineticText text={scene.question} highlight={scene.highlight} size={R ? 66 : 76} delay={8} stagger={2} color={C.surface} hlColor={C.ink} lineHeight={1.08} />
        )}
        {!showAnswer && frame >= countF ? (
          <div style={{ position: 'absolute', right: R ? 36 : 50, bottom: R ? 36 : 44, width: ring * 2, height: ring * 2 }}>
            <svg width={ring * 2} height={ring * 2}>
              <circle cx={ring} cy={ring} r={ring - 8} fill="none" stroke="rgba(255,255,255,0.18)" strokeWidth={10} />
              <circle cx={ring} cy={ring} r={ring - 8} fill="none" stroke={C.lime} strokeWidth={10} strokeLinecap="round" strokeDasharray={circ} strokeDashoffset={circ * t} transform={`rotate(-90 ${ring} ${ring})`} />
            </svg>
            <div style={{ position: 'absolute', inset: 0, display: 'grid', placeItems: 'center', fontSize: 58, fontWeight: 800, color: C.surface }}>{left}</div>
          </div>
        ) : null}
      </div>
    </div>
  );
};
