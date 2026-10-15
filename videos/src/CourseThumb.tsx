import React from 'react';
import { AbsoluteFill } from 'remotion';
import { C, FONT } from './brand';
import { Logo } from './components/Logo';

// Simple course thumbnail, 283×160 (16:9) rendered at 4× (1132×640).
// Text only. Three styles: 'ink', 'lime', 'tag'.
export type CourseThumbProps = { title: string; category: string; variant: 'ink' | 'lime' | 'tag' };

const CatTag: React.FC<{ text: string; dark?: boolean }> = ({ text, dark }) => (
  <span style={{
    position: 'relative', display: 'inline-flex', alignItems: 'center', background: dark ? C.ink : C.lime, color: dark ? C.lime : C.ink,
    borderRadius: 14, padding: '10px 22px 10px 46px', fontFamily: FONT, fontWeight: 700, fontSize: 30,
  }}>
    <span style={{ position: 'absolute', left: 18, top: '50%', marginTop: -8, width: 16, height: 16, borderRadius: '50%', background: dark ? C.lime : C.ink }} />
    {text}
  </span>
);

const Title: React.FC<{ text: string; color: string; size?: number }> = ({ text, color, size = 104 }) => (
  <div style={{ fontFamily: FONT, fontWeight: 780, fontSize: size, lineHeight: 0.98, letterSpacing: '-0.045em', color, fontVariationSettings: '"opsz" 96' }}>{text}</div>
);

export const CourseThumb: React.FC<CourseThumbProps> = ({ title, category, variant }) => {
  if (variant === 'lime') {
    return (
      <AbsoluteFill style={{ background: C.lime, padding: 72, justifyContent: 'space-between' }}>
        <div style={{ alignSelf: 'flex-start' }}><CatTag text={category} dark /></div>
        <div style={{ maxWidth: 900 }}><Title text={title} color={C.ink} size={112} /></div>
        <div style={{ position: 'absolute', right: 64, top: 60 }}><Logo size={96} /></div>
      </AbsoluteFill>
    );
  }
  if (variant === 'tag') {
    // the site's shelf price tag, big, on paper
    return (
      <AbsoluteFill style={{ background: C.paper, alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ position: 'absolute', left: 0, right: 0, top: 70, height: 14, background: C.ink }} />
        <div style={{ position: 'absolute', left: 169, top: 84, width: 4, height: 120, background: C.mutedSoft, zIndex: 1 }} />
        <div style={{ position: 'relative', marginTop: 70, width: 880, background: C.surface, border: `3px solid ${C.borderStrong}`, borderRadius: 34, overflow: 'hidden', boxShadow: '0 40px 80px -40px rgba(21,23,28,0.35)' }}>
          <span style={{ position: 'absolute', left: 30, top: 30, width: 30, height: 30, borderRadius: '50%', background: C.paper, boxShadow: 'inset 0 0 0 3px rgba(21,23,28,0.2)' }} />
          <div style={{ background: C.lime, padding: '22px 30px 22px 84px', fontFamily: FONT, fontWeight: 700, fontSize: 34, color: C.ink }}>{category}</div>
          <div style={{ padding: '34px 40px 40px', display: 'flex', alignItems: 'flex-end', justifyContent: 'space-between', gap: 30 }}>
            <Title text={title} color={C.ink} size={92} />
            <Logo size={88} />
          </div>
        </div>
      </AbsoluteFill>
    );
  }
  // 'ink'
  return (
    <AbsoluteFill style={{ background: C.ink, padding: 72, justifyContent: 'space-between', overflow: 'hidden' }}>
      <div style={{ position: 'absolute', right: -150, top: -150, width: 420, height: 420, borderRadius: '50%', border: `28px solid ${C.lime}` }} />
      <div style={{ position: 'absolute', inset: 0, backgroundImage: 'radial-gradient(rgba(255,255,255,0.07) 2px, transparent 2px)', backgroundSize: '32px 32px' }} />
      <div style={{ position: 'relative' }}><CatTag text={category} /></div>
      <div style={{ position: 'relative', display: 'flex', alignItems: 'flex-end', justifyContent: 'space-between', gap: 30 }}>
        <Title text={title} color={C.surface} />
        <Logo size={96} />
      </div>
    </AbsoluteFill>
  );
};
