import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { C, FONT } from './brand';
import { Logo } from './components/Logo';
import { SceneProvider } from './context';
import { Illustration } from './illustrations/Illustration';
import type { Lesson } from './types';
import type { Visual } from './illustrations/Illustration';

// Square marketing posts (1080×1080) for Instagram, Facebook, LinkedIn and
// WhatsApp. Brand colours, an optional store illustration (`visual`, the lesson
// engine and cast), one CTA with the site QR code. No course
// cost anywhere (owner rule). Styles: 'ink' (bold dark), 'paper' (editorial,
// lime marker) and 'tag' (the shelf price tag on lime).
export type SocialPostProps = {
  variant: 'ink' | 'paper' | 'tag';
  kicker: string; // short label, e.g. "For freshers"
  title: string; // English headline
  hl?: string; // part of the title to highlight
  line: string; // one Hinglish supporting line
  cta?: string;
  n?: number; // post number, shown small on 'paper'
  term?: { formula?: string; example?: string }; // explainer posts: a formula / rule card and a worked example
  visual?: Visual; // store scene from the illustration engine; render late (frame 75) so entrances settle
};

// the illustration reads cues from a lesson context; a post has no script lines
const NO_LESSON = { lines: [], scenes: [] } as unknown as Lesson;
const Pic: React.FC<{ visual: Visual; w: number; h: number }> = ({ visual, w, h }) => (
  <SceneProvider value={{ lesson: NO_LESSON, startF: 0, endF: 90 }}>
    <Illustration visual={visual} width={w} height={h} />
  </SceneProvider>
);

const SITE = 'delhischoolofretail.com';

const Headline: React.FC<{ title: string; hl?: string; size: number; color: string; mark: 'text' | 'marker'; hlColor?: string }> = ({ title, hl, size, color, mark, hlColor = C.lime }) => {
  const i = hl ? title.indexOf(hl) : -1;
  const parts = i < 0 ? [title, '', ''] : [title.slice(0, i), hl!, title.slice(i + hl!.length)];
  return (
    <div style={{ fontFamily: FONT, fontWeight: 780, fontSize: size, lineHeight: 1.02, letterSpacing: '-0.045em', color, fontVariationSettings: '"opsz" 96', textWrap: 'balance' }}>
      {parts[0]}
      {parts[1] ? (mark === 'text'
        ? <span style={{ color: hlColor }}>{parts[1]}</span>
        : <span style={{ background: `linear-gradient(transparent 52%, ${C.lime} 52%, ${C.lime} 94%, transparent 94%)`, padding: '0 6px', margin: '0 -6px', boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone' }}>{parts[1]}</span>) : null}
      {parts[2]}
    </div>
  );
};

// formula (or rule) and a worked example, for the KPI / term explainer posts
const TermCard: React.FC<{ term: { formula?: string; example?: string }; dark?: boolean }> = ({ term, dark }) => (
  <div style={{ display: 'flex', flexDirection: 'column', gap: 14, background: dark ? '#232730' : C.surface, border: `3px solid ${dark ? '#3A4050' : C.ink}`, borderRadius: 22, padding: '20px 26px' }}>
    {term.formula ? (
      <div style={{ display: 'flex', alignItems: 'baseline', gap: 16 }}>
        <span style={{ flexShrink: 0, background: C.lime, color: C.ink, borderRadius: 8, padding: '3px 12px', fontSize: 20, fontWeight: 820, letterSpacing: '0.1em' }}>FORMULA</span>
        <span style={{ fontSize: 37, fontWeight: 760, lineHeight: 1.22, color: dark ? C.surface : C.ink, textWrap: 'balance' }}>{term.formula}</span>
      </div>
    ) : null}
    {term.example ? (
      <div style={{ display: 'flex', alignItems: 'baseline', gap: 16 }}>
        <span style={{ flexShrink: 0, background: dark ? C.surface : C.ink, color: dark ? C.ink : C.surface, borderRadius: 8, padding: '3px 12px', fontSize: 20, fontWeight: 820, letterSpacing: '0.1em' }}>EXAMPLE</span>
        <span style={{ fontSize: 31, fontWeight: 620, lineHeight: 1.3, color: dark ? '#C9CFD9' : C.inkSoft }}>{term.example}</span>
      </div>
    ) : null}
  </div>
);

const Qr: React.FC<{ size: number; pad?: number }> = ({ size, pad = 14 }) => (
  <div style={{ background: C.surface, borderRadius: 18, padding: pad, flexShrink: 0 }}>
    <Img src={staticFile('brand/qr-site.svg')} style={{ width: size, height: size, display: 'block' }} />
  </div>
);

const Arrow: React.FC<{ color: string; size: number }> = ({ color, size }) => (
  <svg width={size} height={size} viewBox="0 0 24 24"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke={color} strokeWidth={2.8} strokeLinecap="round" strokeLinejoin="round" /></svg>
);

const Brand: React.FC<{ dark?: boolean }> = ({ dark }) => (
  <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
    <Logo size={76} />
    <span style={{ fontFamily: FONT, fontWeight: 760, fontSize: 32, letterSpacing: '-0.02em', color: dark ? C.surface : C.ink }}>Delhi School of Retail</span>
  </div>
);

export const SocialPost: React.FC<SocialPostProps> = ({ variant, kicker, title, hl, line, cta = 'Start learning', n, visual, term }) => {
  const V = !!visual;
  const T = !!term; // explainer: smaller picture, formula card under the definition
  const ph = T ? 270 : 0;
  if (variant === 'ink') {
    return (
      <AbsoluteFill style={{ background: C.ink, padding: V ? '64px 80px' : 80, fontFamily: FONT, justifyContent: 'space-between' }}>
        <div style={{ position: 'absolute', inset: 0, backgroundImage: 'radial-gradient(rgba(255,255,255,0.06) 2px, transparent 2px)', backgroundSize: '54px 54px' }} />
        <div style={{ position: 'absolute', right: -220, top: -220, width: 640, height: 640, borderRadius: '50%', border: `56px solid ${C.lime}`, opacity: 0.9 }} />
        <div style={{ position: 'relative' }}><Brand dark /></div>
        {V ? <div style={{ position: 'relative', alignSelf: 'center' }}><Pic visual={visual!} w={920} h={ph || 400} /></div> : null}
        <div style={{ position: 'relative', display: 'flex', flexDirection: 'column', gap: T ? 14 : V ? 18 : 30 }}>
          <span style={{ display: V ? 'none' : undefined, alignSelf: 'flex-start', fontSize: 30, fontWeight: 720, color: C.lime, border: `3px solid ${C.lime}`, borderRadius: 999, padding: '8px 24px' }}>{kicker}</span>
          <Headline title={title} hl={hl} size={T ? 80 : V ? 76 : 112} color={C.surface} mark="text" />
          <div style={{ fontSize: T ? 32 : V ? 32 : 40, fontWeight: 560, lineHeight: 1.3, color: '#B9C0CC', maxWidth: 860 }}>{line}</div>
          {T ? <TermCard term={term!} dark /> : null}
        </div>
        <div style={{ position: 'relative', display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
            <span style={{ display: 'inline-flex', alignItems: 'center', gap: 14, alignSelf: 'flex-start', background: C.lime, color: C.ink, borderRadius: 999, padding: V ? '16px 30px' : '20px 36px', fontSize: V ? 36 : 42, fontWeight: 800 }}>{cta}<Arrow color={C.ink} size={V ? 34 : 40} /></span>
            <span style={{ fontSize: 30, fontWeight: 650, color: C.surface, paddingLeft: 8 }}>{SITE}</span>
          </div>
          <Qr size={V ? 112 : 150} pad={V ? 10 : 14} />
        </div>
      </AbsoluteFill>
    );
  }
  if (variant === 'paper') {
    return (
      <AbsoluteFill style={{ background: C.paper, fontFamily: FONT }}>
        <div style={{ flex: 1, padding: V ? '60px 80px 44px' : '80px 80px 60px', display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
            <Brand />
            {n ? <span style={{ fontSize: 28, fontWeight: 700, color: C.muted, fontVariantNumeric: 'tabular-nums' }}>{String(n).padStart(2, '0')}</span> : null}
          </div>
          {V ? <div style={{ alignSelf: 'center' }}><Pic visual={visual!} w={920} h={ph || 380} /></div> : null}
          <div style={{ display: 'flex', flexDirection: 'column', gap: T ? 14 : V ? 16 : 34 }}>
            <span style={{ display: V ? 'none' : undefined, fontSize: 30, fontWeight: 760, letterSpacing: '0.12em', textTransform: 'uppercase', color: C.inkSoft }}>{kicker}</span>
            <Headline title={title} hl={hl} size={T ? 80 : V ? 78 : 116} color={C.ink} mark="marker" />
            <div style={{ display: V ? 'none' : undefined, height: 4, width: 120, background: C.ink, borderRadius: 2 }} />
            <div style={{ fontSize: T ? 32 : V ? 32 : 40, fontWeight: 560, lineHeight: 1.3, color: C.inkSoft, maxWidth: 880 }}>{line}</div>
            {T ? <TermCard term={term!} /> : null}
          </div>
        </div>
        <div style={{ background: C.ink, padding: V ? '24px 80px' : '34px 80px', display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
          <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
            <span style={{ display: 'flex', alignItems: 'center', gap: 14, fontSize: V ? 40 : 46, fontWeight: 800, color: C.lime }}>{cta}<Arrow color={C.lime} size={44} /></span>
            <span style={{ fontSize: 30, fontWeight: 620, color: C.surface }}>{SITE}</span>
          </div>
          <Qr size={V ? 104 : 124} pad={10} />
        </div>
      </AbsoluteFill>
    );
  }
  // 'tag': the shelf price tag hanging from a rail, on lime (with a visual: scene above, a smaller tag below)
  return (
    <AbsoluteFill style={{ background: C.lime, fontFamily: FONT, alignItems: 'center' }}>
      {V ? <div style={{ position: 'absolute', left: 80, top: 56 }}><Pic visual={visual!} w={920} h={420} /></div> : null}
      <div style={{ position: 'absolute', left: 0, right: 0, top: V ? 500 : 96, height: 16, background: C.ink }} />
      <div style={{ position: 'absolute', left: 150, top: V ? 516 : 112, width: 4, height: V ? 26 : 86, background: C.ink }} />
      <div style={{ position: 'relative', marginTop: V ? 540 : 190, width: 920, background: C.surface, border: `4px solid ${C.ink}`, borderRadius: 40, overflow: 'hidden', boxShadow: '0 40px 60px -40px rgba(21,23,28,0.5)' }}>
        <span style={{ position: 'absolute', left: 38, top: V ? 24 : 34, width: 34, height: 34, borderRadius: '50%', background: C.lime, boxShadow: `inset 0 0 0 4px ${C.ink}` }} />
        <div style={{ background: C.ink, color: C.lime, padding: V ? '16px 40px 16px 100px' : '26px 40px 26px 100px', fontSize: V ? 30 : 34, fontWeight: 760, display: 'flex', justifyContent: 'space-between' }}>
          <span>{kicker}</span><span style={{ color: C.surface, fontWeight: 650, fontSize: V ? 26 : 28, alignSelf: 'center' }}>Delhi School of Retail</span>
        </div>
        <div style={{ padding: V ? '24px 44px 30px' : '44px 50px 50px', display: 'flex', flexDirection: 'column', gap: V ? 12 : 26 }}>
          <Headline title={title} hl={hl} size={V ? 66 : 96} color={C.ink} mark="marker" />
          <div style={{ fontSize: V ? 29 : 36, fontWeight: 560, lineHeight: 1.3, color: C.inkSoft }}>{line}</div>
        </div>
      </div>
      <div style={{ position: 'absolute', left: 80, right: 80, bottom: V ? 44 : 72, display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
        <div style={{ display: 'flex', flexDirection: V ? 'row' : 'column', alignItems: V ? 'center' : undefined, gap: V ? 24 : 10 }}>
          <span style={{ display: 'inline-flex', alignItems: 'center', gap: 14, alignSelf: 'flex-start', background: C.ink, color: C.lime, borderRadius: 999, padding: V ? '14px 28px' : '18px 34px', fontSize: V ? 34 : 40, fontWeight: 800 }}>{cta}<Arrow color={C.lime} size={V ? 32 : 38} /></span>
          <span style={{ fontSize: V ? 28 : 30, fontWeight: 700, color: C.ink, paddingLeft: 8 }}>{SITE}</span>
        </div>
        <Qr size={V ? 92 : 130} pad={10} />
      </div>
    </AbsoluteFill>
  );
};
