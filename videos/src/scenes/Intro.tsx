import React from 'react';
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig, Easing } from 'remotion';
import { C, FONT, INTRO_S } from '../brand';
import { useLayout } from '../context';
import { HangingTag } from '../components/HangingTag';
import { KineticText } from '../components/KineticText';
import { Price, TagFoot } from '../components/PriceTag';
import { BrandMark } from '../components/Chrome';
import type { Lesson } from '../types';

// Branded intro, 2.5 s: rail draws in, the lesson's price tag drops and
// swings to rest, title types on, then everything lifts away.
export const Intro: React.FC<{ lesson: Lesson; minutes: string }> = ({ lesson, minutes }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const L = useLayout();
  const end = Math.round(INTRO_S * fps);
  const exit = interpolate(frame, [end - 12, end], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.in(Easing.cubic) });
  const tagW = L.isReel ? 900 : 980;
  const s = L.isReel ? 1.15 : 1.1;
  const railY = L.isReel ? 470 : 150;
  const brandO = interpolate(frame, [10, 20], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });

  return (
    <AbsoluteFill style={{ transform: `translateY(${-exit * 120}px)`, opacity: 1 - exit }}>
      <HangingTag head={lesson.course} width={tagW} railY={railY} stringLen={L.isReel ? 110 : 70} scale={s}>
        <div style={{ padding: `${30 * s}px ${36 * s}px ${30 * s}px`, fontFamily: FONT }}>
          {lesson.lessonLabel ? (
            <div style={{ fontSize: 28 * s, color: C.muted, fontWeight: 550, marginBottom: 12 * s }}>{lesson.lessonLabel}</div>
          ) : null}
          <KineticText text={lesson.title} size={(L.isReel ? 74 : 72) * s} delay={14} stagger={2} />
          <TagFoot scale={s}>
            <Price value="0" size={64 * s} />
            <span style={{ fontSize: 26 * s, color: C.muted, textAlign: 'right', lineHeight: 1.3 }}>
              Free · {minutes}
            </span>
          </TagFoot>
        </div>
      </HangingTag>
      <div
        style={{
          position: 'absolute', left: 0, right: 0, bottom: L.isReel ? 420 : 70, display: 'flex',
          justifyContent: 'center', alignItems: 'center', gap: 16, opacity: brandO,
          fontFamily: FONT, fontSize: 30, fontWeight: 700, letterSpacing: '-0.02em', color: C.ink,
        }}
      >
        <BrandMark size={50} />
        Delhi School of Retail
      </div>
    </AbsoluteFill>
  );
};
