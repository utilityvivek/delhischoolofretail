import React from 'react';
import { AbsoluteFill } from 'remotion';
import { C, FONT } from './brand';
import { SceneProvider } from './context';
import { Icon, type IconName } from './components/Icon';
import { Logo } from './components/Logo';
import { Illustration, type Visual } from './illustrations/Illustration';
import type { Lesson } from './types';

// Course hero image (a still, 1600×600). The site shows it two ways: as the
// course page header under a 55–85% dark gradient with the title on the left,
// and as the course card, centre-cropped to 16:9. So: ink base (survives the
// overlay), the left 45% kept quiet for the title, and everything that matters
// between x≈700 and x≈1330 so the card crop keeps it.
export type CourseHeroProps = {
  visual: Visual;
  category?: string;
  chips?: { icon: IconName; text: string }[];
};

const EMPTY: Lesson = { slug: 'hero', title: '', course: '', voiceover: null, lines: [], scenes: [] };

const Chip: React.FC<{ icon: IconName; text: string; style: React.CSSProperties; accent?: boolean }> = ({ icon, text, style, accent }) => (
  <div
    style={{
      position: 'absolute', display: 'flex', alignItems: 'center', gap: 12, padding: '12px 20px 12px 12px',
      background: accent ? C.lime : C.surface, borderRadius: 18, fontFamily: FONT, fontWeight: 650, fontSize: 22,
      color: C.ink, boxShadow: '0 24px 48px -20px rgba(0,0,0,0.55), 0 2px 6px rgba(0,0,0,0.12)', whiteSpace: 'nowrap', ...style,
    }}
  >
    <span style={{ width: 40, height: 40, borderRadius: 12, background: accent ? C.ink : C.sunken, display: 'grid', placeItems: 'center' }}>
      <Icon name={icon} size={24} color={accent ? C.lime : C.ink} strokeWidth={2} />
    </span>
    {text}
  </div>
);

export const CourseHero: React.FC<CourseHeroProps> = ({ visual, category, chips = [] }) => {
  const winX = 720, winY = 80, winW = 600, winH = 450;
  return (
    <AbsoluteFill style={{ background: C.ink, overflow: 'hidden' }}>
      {/* soft light from the right, a faint dot grid, and the lime arc */}
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(900px 520px at 1080px 300px, #2A2E38 0%, rgba(21,23,28,0) 70%)' }} />
      <div style={{ position: 'absolute', inset: 0, backgroundImage: 'radial-gradient(rgba(255,255,255,0.07) 1.5px, transparent 1.5px)', backgroundSize: '28px 28px', maskImage: 'linear-gradient(90deg, transparent 30%, black 75%)', WebkitMaskImage: 'linear-gradient(90deg, transparent 30%, black 75%)' }} />
      <div style={{ position: 'absolute', left: winX + winW - 190, top: winY - 150, width: 420, height: 420, borderRadius: '50%', border: `26px solid ${C.lime}`, opacity: 0.95 }} />
      <div style={{ position: 'absolute', left: winX - 110, top: winY + winH - 90, width: 160, height: 160, borderRadius: '50%', background: '#2A2E38' }} />

      {/* the store, in a rounded window, framed waist-up */}
      <div style={{ position: 'absolute', left: winX, top: winY, width: winW, height: winH, borderRadius: 36, overflow: 'hidden', boxShadow: '0 50px 100px -40px rgba(0,0,0,0.7)', border: '2px solid rgba(255,255,255,0.08)' }}>
        <SceneProvider value={{ lesson: EMPTY, startF: 0, endF: 1 }}>
          <Illustration visual={visual} width={winW} height={winH} bare />
        </SceneProvider>
      </div>

      {/* category as a shelf price tag hanging over the window */}
      {category ? (
        <div style={{ position: 'absolute', left: winX + winW - 300, top: winY - 44, transform: 'rotate(4deg)', transformOrigin: '30px 0' }}>
          <div style={{ background: C.surface, borderRadius: 16, overflow: 'hidden', boxShadow: '0 24px 48px -18px rgba(0,0,0,0.6)', fontFamily: FONT }}>
            <div style={{ position: 'relative', background: C.lime, padding: '12px 22px 12px 46px', fontWeight: 700, fontSize: 24, color: C.ink }}>
              <span style={{ position: 'absolute', left: 16, top: 15, width: 16, height: 16, borderRadius: '50%', background: C.ink }} />
              {category}
            </div>
            <div style={{ padding: '10px 22px 12px', display: 'flex', alignItems: 'center', gap: 10 }}>
              <Logo size={30} />
              <span style={{ fontWeight: 700, fontSize: 18, color: C.ink, letterSpacing: '-0.01em' }}>Delhi School of Retail</span>
            </div>
          </div>
        </div>
      ) : null}

      {/* lesson chips floating off the window's right edge */}
      {chips.slice(0, 3).map((c, i) => (
        <Chip key={i} icon={c.icon} text={c.text} accent={i === 0}
          style={{ left: winX + 330 + (i % 2) * 18, top: winY + 150 + i * 88 }} />
      ))}
    </AbsoluteFill>
  );
};
