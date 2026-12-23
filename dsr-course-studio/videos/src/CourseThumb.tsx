import React from 'react';
import { AbsoluteFill } from 'remotion';
import { C, FONT } from './brand';
import { Logo } from './components/Logo';

// Simple course thumbnail, 283×160 (16:9) rendered at 4× (1132×640).
// Text only. Styles: 'ink', 'lime', 'tag', 'split', 'paper', 'outline', 'bars', 'stamp', 'frame'.
export type CourseThumbProps = { title: string; category: string; variant: 'ink' | 'lime' | 'tag' | 'split' | 'paper' | 'outline' | 'bars' | 'stamp' | 'frame' };

// split a title into two balanced lines by word count
const twoLines = (t: string): [string, string] => {
  // a subtitle after a colon becomes the second line
  const c = t.indexOf(': ');
  if (c > 0) return [t.slice(0, c + 1), t.slice(c + 2)];
  const w = t.split(' ');
  if (w.length < 2) return [t, ''];
  const k = Math.ceil(w.length / 2);
  return [w.slice(0, k).join(' '), w.slice(k).join(' ')];
};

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
  if (variant === 'split') {
    // lime band on the left with the logo, ink panel with the title
    return (
      <AbsoluteFill style={{ background: C.ink, flexDirection: 'row' }}>
        <div style={{ width: 230, background: C.lime, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'space-between', padding: '64px 0' }}>
          <Logo size={110} />
          <div style={{ width: 70, height: 8, borderRadius: 4, background: C.ink }} />
        </div>
        <div style={{ flex: 1, padding: '72px 72px 72px 70px', display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
          <div style={{ fontFamily: FONT, fontWeight: 700, fontSize: 30, color: C.lime, letterSpacing: '0.08em', textTransform: 'uppercase' }}>{category}</div>
          <Title text={title} color={C.surface} size={100} />
        </div>
      </AbsoluteFill>
    );
  }
  if (variant === 'paper') {
    // editorial: paper, ink title, lime marker behind the second line
    const [a, b] = twoLines(title);
    const fs = Math.min(112, Math.floor(2050 / Math.max(a.length, b.length)));
    return (
      <AbsoluteFill style={{ background: C.paper, padding: 72, justifyContent: 'space-between' }}>
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
          <CatTag text={category} dark />
          <Logo size={88} />
        </div>
        <div>
          <Title text={a} color={C.ink} size={fs} />
          <div style={{ display: 'inline-block', position: 'relative', marginTop: 8 }}>
            <div style={{ position: 'absolute', left: -10, right: -14, top: '38%', bottom: -6, background: C.lime, borderRadius: 8 }} />
            <div style={{ position: 'relative', whiteSpace: 'nowrap' }}><Title text={b} color={C.ink} size={fs} /></div>
          </div>
        </div>
        <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, height: 16, background: C.ink }} />
      </AbsoluteFill>
    );
  }
  if (variant === 'outline') {
    // ink, first line solid white, second line outlined, lime footer strip
    const [a, b] = twoLines(title);
    const fs = Math.min(116, Math.floor(2050 / Math.max(a.length, b.length)));
    return (
      <AbsoluteFill style={{ background: C.ink, overflow: 'hidden' }}>
        <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(circle at 85% 20%, rgba(197,248,42,0.16), transparent 55%)' }} />
        <div style={{ position: 'absolute', left: 72, top: 70 }}><Logo size={84} /></div>
        <div style={{ position: 'absolute', left: 72, right: 72, top: 200 }}>
          <Title text={a} color={C.surface} size={fs} />
          <div style={{ whiteSpace: 'nowrap', fontFamily: FONT, fontWeight: 780, fontSize: fs, lineHeight: 0.98, letterSpacing: '-0.045em', color: 'transparent', WebkitTextStroke: `3px ${C.lime}`, marginTop: 6 }}>{b}</div>
        </div>
        <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, height: 92, background: C.lime, display: 'flex', alignItems: 'center', padding: '0 72px', justifyContent: 'space-between' }}>
          <span style={{ fontFamily: FONT, fontWeight: 750, fontSize: 34, color: C.ink }}>{category}</span>
          <span style={{ fontFamily: FONT, fontWeight: 600, fontSize: 26, color: C.ink, opacity: 0.7 }}>Delhi School of Retail</span>
        </div>
      </AbsoluteFill>
    );
  }
  if (variant === 'bars') {
    // lime field; each title line printed on its own ink strip, like stacked shelf labels
    const [a, b] = twoLines(title);
    const fs = Math.min(100, Math.floor(1900 / Math.max(a.length, b.length)));
    const strip = (t: string, k: number) => (
      <div style={{ alignSelf: 'flex-start', background: C.ink, borderRadius: 10, padding: '10px 26px 14px', transform: `rotate(${k ? 0.6 : -0.8}deg)`, marginLeft: k * 40 }}>
        <span style={{ fontFamily: FONT, fontWeight: 780, fontSize: fs, lineHeight: 1, letterSpacing: '-0.045em', color: k ? C.lime : C.surface, whiteSpace: 'nowrap' }}>{t}</span>
      </div>
    );
    return (
      <AbsoluteFill style={{ background: C.lime, padding: 72, justifyContent: 'space-between' }}>
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
          <span style={{ fontFamily: FONT, fontWeight: 750, fontSize: 30, color: C.ink, letterSpacing: '0.1em', textTransform: 'uppercase' }}>{category}</span>
          <Logo size={88} />
        </div>
        <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>{strip(a, 0)}{b ? strip(b, 1) : null}</div>
      </AbsoluteFill>
    );
  }
  if (variant === 'stamp') {
    // paper, ink title on the left, a big lime round badge with the category on the right
    return (
      <AbsoluteFill style={{ background: C.paper, padding: 72, justifyContent: 'center', overflow: 'hidden' }}>
        <div style={{ position: 'absolute', right: -40, top: '50%', marginTop: -230, width: 460, height: 460, borderRadius: '50%', background: C.lime, display: 'flex', alignItems: 'center', justifyContent: 'center', flexDirection: 'column', gap: 18, transform: 'rotate(-10deg)' }}>
          <div style={{ position: 'absolute', inset: 22, borderRadius: '50%', border: `4px dashed ${C.ink}` }} />
          <Logo size={110} />
          <span style={{ fontFamily: FONT, fontWeight: 800, fontSize: 34, color: C.ink, letterSpacing: '0.08em', textTransform: 'uppercase' }}>{category}</span>
        </div>
        {(() => {
          const [a, b] = title.includes(': ') ? twoLines(title) : ['', title];
          return (
            <div style={{ maxWidth: 640, position: 'relative' }}>
              {a ? <div style={{ fontFamily: FONT, fontWeight: 720, fontSize: 46, lineHeight: 1.05, letterSpacing: '-0.03em', color: C.inkSoft, marginBottom: 14 }}>{a}</div> : null}
              <Title text={b} color={C.ink} size={104} />
            </div>
          );
        })()}
        <div style={{ position: 'absolute', left: 72, bottom: 64, width: 120, height: 10, borderRadius: 5, background: C.ink }} />
      </AbsoluteFill>
    );
  }
  if (variant === 'frame') {
    // paper inside a thick ink frame, lime corner, category set vertically down the left edge
    return (
      <AbsoluteFill style={{ background: C.ink, padding: 28 }}>
        <div style={{ position: 'relative', flex: 1, background: C.paper, borderRadius: 18, overflow: 'hidden', padding: '60px 64px 60px 130px', display: 'flex', flexDirection: 'column', justifyContent: 'flex-end' }}>
          <div style={{ position: 'absolute', right: 0, top: 0, width: 0, height: 0, borderTop: `200px solid ${C.lime}`, borderLeft: '200px solid transparent' }} />
          <div style={{ position: 'absolute', right: 30, top: 30 }}><Logo size={78} /></div>
          <div style={{ position: 'absolute', left: 0, top: 0, bottom: 0, width: 86, background: C.lime, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <span style={{ transform: 'rotate(-90deg)', whiteSpace: 'nowrap', fontFamily: FONT, fontWeight: 800, fontSize: 28, color: C.ink, letterSpacing: '0.14em', textTransform: 'uppercase' }}>{category}</span>
          </div>
          <Title text={title} color={C.ink} size={100} />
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
