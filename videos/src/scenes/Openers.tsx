import React from 'react';
import { AbsoluteFill, Easing, interpolate, spring, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, FONT, INTRO_S, SPRING } from '../brand';
import { useLayout } from '../context';
import { KineticText } from '../components/KineticText';
import { Icon } from '../components/Icon';
import { Logo } from '../components/Logo';
import type { Lesson } from '../types';

// Alternative intro/outro styles. "reveal": the logo on ink, a bold brand
// moment. "minimal": paper, big type, a lime wipe. (The "tag" style, the
// hanging price tag, lives in Intro.tsx / Outro.tsx.)

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;

const CategoryChip: React.FC<{ text: string; size: number; dark?: boolean }> = ({ text, size, dark }) => (
  <span
    style={{
      display: 'inline-flex', alignItems: 'center', gap: size * 0.4, background: C.lime, color: C.ink,
      borderRadius: size * 0.4, padding: `${size * 0.18}px ${size * 0.6}px ${size * 0.18}px ${size * 0.4}px`,
      fontFamily: FONT, fontWeight: 650, fontSize: size,
    }}
  >
    <span style={{ width: size * 0.45, height: size * 0.45, borderRadius: '50%', background: dark ? C.ink : C.paper, boxShadow: 'inset 0 0 0 2px rgba(21,23,28,0.2)' }} />
    {text}
  </span>
);

// ---------- Reveal: logo on ink

export const IntroReveal: React.FC<{ lesson: Lesson; minutes: string }> = ({ lesson, minutes }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const L = useLayout();
  const end = Math.round(INTRO_S * fps);
  const logoIn = spring({ frame, fps, config: SPRING.pop });
  const lift = spring({ frame: frame - 14, fps, config: SPRING.soft });
  const word = spring({ frame: frame - 18, fps, config: SPRING.snappy });
  // ink panel wipes up off the screen to reveal the lesson
  const wipe = interpolate(frame, [end - 12, end], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  const logo = L.isReel ? 260 : 220;
  return (
    <AbsoluteFill style={{ background: C.ink, clipPath: `inset(0 0 ${wipe * 100}% 0)` }}>
      <div style={{ position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: L.isReel ? 40 : 28,
        transform: `translateY(${interpolate(lift, [0, 1], [L.isReel ? 120 : 90, 0])}px)` }}>
        <Logo size={logo} style={{ transform: `scale(${interpolate(logoIn, [0, 1], [0.6, 1])}) rotate(${interpolate(logoIn, [0, 1], [-8, 0])}deg)`, opacity: Math.min(1, logoIn * 2), borderRadius: logo * 0.22, boxShadow: '0 0 0 2px rgba(197,248,42,0.25)' }} />
        <div style={{ opacity: word, transform: `translateY(${(1 - word) * 20}px)`, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 18 }}>
          <div style={{ fontFamily: FONT, fontWeight: 720, fontSize: L.isReel ? 52 : 44, color: C.surface, letterSpacing: '-0.02em' }}>Delhi School of Retail</div>
          <CategoryChip text={lesson.course} size={L.isReel ? 34 : 28} />
        </div>
        <div style={{ maxWidth: L.isReel ? 900 : 1400, marginTop: L.isReel ? 20 : 8 }}>
          <KineticText text={lesson.title} size={L.isReel ? 76 : 70} delay={24} stagger={2} color={C.surface} align="center" />
        </div>
        <div style={{ opacity: interpolate(frame, [40, 50], [0, 1], clamp), display: 'flex', alignItems: 'center', gap: 12, fontFamily: FONT, fontSize: L.isReel ? 32 : 26, color: '#B9BBC2', fontWeight: 600 }}>
          <Icon name="clock" size={L.isReel ? 36 : 30} color="#B9BBC2" />
          {lesson.lessonLabel ? `${lesson.lessonLabel} · ` : ''}{minutes}
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const OutroReveal: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const L = useLayout();
  const wipe = interpolate(frame, [0, 12], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const logoIn = spring({ frame: frame - 8, fps, config: SPRING.pop });
  const url = spring({ frame: frame - 18, fps, config: SPRING.snappy });
  const fadeOut = interpolate(frame, [durationInFrames - 10, durationInFrames], [1, 0], clamp);
  const logo = L.isReel ? 240 : 190;
  return (
    <AbsoluteFill style={{ background: C.ink, clipPath: `inset(${(1 - wipe) * 100}% 0 0 0)`, opacity: fadeOut }}>
      <div style={{ position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: L.isReel ? 36 : 26 }}>
        <Logo size={logo} style={{ transform: `scale(${interpolate(logoIn, [0, 1], [0.7, 1])})`, opacity: Math.min(1, logoIn * 2) }} />
        <div style={{ fontFamily: FONT, fontWeight: 720, fontSize: L.isReel ? 54 : 46, color: C.surface, letterSpacing: '-0.02em', opacity: logoIn }}>Delhi School of Retail</div>
        <div style={{ opacity: url, transform: `translateY(${(1 - url) * 24}px)`, fontFamily: FONT, fontWeight: 740, fontSize: L.isReel ? 64 : 56, letterSpacing: '-0.03em', color: C.ink, background: C.lime, borderRadius: 18, padding: '6px 22px' }}>
          delhischoolofretail.com
        </div>
        <div style={{ opacity: url, fontFamily: FONT, fontSize: L.isReel ? 34 : 28, color: '#B9BBC2', fontWeight: 600 }}>Building India's retail professionals.</div>
      </div>
    </AbsoluteFill>
  );
};

// ---------- Minimal: paper, big type, lime wipe

export const IntroMinimal: React.FC<{ lesson: Lesson; minutes: string }> = ({ lesson, minutes }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const L = useLayout();
  const end = Math.round(INTRO_S * fps);
  // a lime band sweeps across, then the content settles
  const sweep = interpolate(frame, [0, 14], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const brand = spring({ frame: frame - 8, fps, config: SPRING.snappy });
  const rule = interpolate(frame, [26, 44], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const exit = interpolate(frame, [end - 10, end], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  const x = L.isReel ? 80 : 160;
  return (
    <AbsoluteFill style={{ opacity: 1 - exit, transform: `translateY(${-exit * 80}px)` }}>
      <div style={{ position: 'absolute', top: 0, bottom: 0, left: `${interpolate(sweep, [0, 1], [-45, 150])}%`, width: '30%', background: C.lime, transform: 'skewX(-12deg)' }} />
      <div style={{ position: 'absolute', left: x, right: x, top: L.isReel ? 520 : 0, bottom: L.isReel ? undefined : 0, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: L.isReel ? 36 : 30 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 20, opacity: brand, transform: `translateX(${(1 - brand) * -30}px)` }}>
          <Logo size={L.isReel ? 96 : 84} />
          <div style={{ display: 'flex', flexDirection: 'column', gap: 8, alignItems: 'flex-start' }}>
            <span style={{ fontFamily: FONT, fontWeight: 720, fontSize: L.isReel ? 38 : 34, letterSpacing: '-0.02em', color: C.ink }}>Delhi School of Retail</span>
            <CategoryChip text={lesson.course} size={L.isReel ? 28 : 24} />
          </div>
        </div>
        <KineticText text={lesson.title} size={L.isReel ? 104 : 116} delay={16} stagger={2} />
        <div style={{ height: 6, width: `${rule * (L.isReel ? 100 : 60)}%`, background: C.ink, borderRadius: 3 }} />
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, fontFamily: FONT, fontSize: L.isReel ? 34 : 30, color: C.inkSoft, fontWeight: 600, opacity: rule }}>
          <Icon name="clock" size={L.isReel ? 38 : 34} color={C.inkSoft} />
          {lesson.lessonLabel ? `${lesson.lessonLabel} · ` : ''}{minutes}
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const OutroMinimal: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const L = useLayout();
  const url = spring({ frame: frame - 16, fps, config: SPRING.snappy });
  const marker = interpolate(frame, [26, 40], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const brand = spring({ frame: frame - 24, fps, config: SPRING.snappy });
  const fadeOut = interpolate(frame, [durationInFrames - 10, durationInFrames], [1, 0], clamp);
  const x = L.isReel ? 80 : 160;
  return (
    <AbsoluteFill style={{ opacity: fadeOut }}>
      <div style={{ position: 'absolute', left: x, right: x, top: L.isReel ? 560 : 0, bottom: L.isReel ? undefined : 0, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: L.isReel ? 34 : 28 }}>
        <KineticText text="Aur seekhiye." size={L.isReel ? 120 : 130} delay={2} stagger={3} />
        <div style={{ position: 'relative', alignSelf: 'flex-start', opacity: url, transform: `translateY(${(1 - url) * 24}px)` }}>
          <div style={{ position: 'absolute', left: -10, right: -10, top: '20%', bottom: '2%', background: C.lime, borderRadius: 12, transform: `scaleX(${marker})`, transformOrigin: 'left' }} />
          <span style={{ position: 'relative', fontFamily: FONT, fontWeight: 740, fontSize: L.isReel ? 64 : 72, letterSpacing: '-0.03em', color: C.ink }}>delhischoolofretail.com</span>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 18, opacity: brand, marginTop: 10 }}>
          <Logo size={L.isReel ? 80 : 72} />
          <div style={{ display: 'flex', flexDirection: 'column', gap: 4 }}>
            <span style={{ fontFamily: FONT, fontWeight: 720, fontSize: L.isReel ? 36 : 32, letterSpacing: '-0.02em', color: C.ink }}>Delhi School of Retail</span>
            <span style={{ fontFamily: FONT, fontWeight: 550, fontSize: L.isReel ? 28 : 24, color: C.muted }}>Building India's retail professionals.</span>
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
