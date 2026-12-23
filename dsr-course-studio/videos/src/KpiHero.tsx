import React from 'react';
import { AbsoluteFill } from 'remotion';
import { C, FONT } from './brand';
import { Logo } from './components/Logo';
import { CourseHero } from './CourseHero';

// Six hero options for the KPI course (1600×600, text and graphics only).
// Same rules as CourseHero: ink base, left side quiet for the site title,
// everything important between x≈800 and x≈1320 so the 16:9 card crop keeps it.
export type KpiHeroProps = { variant: 'type' | 'tiles' | 'formula' | 'bars' | 'tag' | 'gauge'; category?: string };

const X = 820, R = 1320;

const Base: React.FC<{ children: React.ReactNode; category?: string; ring?: boolean }> = ({ children, category, ring = true }) => (
  <AbsoluteFill style={{ background: C.ink, overflow: 'hidden', fontFamily: FONT }}>
    <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(900px 520px at 1080px 300px, #2A2E38 0%, rgba(21,23,28,0) 70%)' }} />
    <div style={{ position: 'absolute', inset: 0, backgroundImage: 'radial-gradient(rgba(255,255,255,0.07) 1.5px, transparent 1.5px)', backgroundSize: '28px 28px', maskImage: 'linear-gradient(90deg, transparent 30%, black 75%)', WebkitMaskImage: 'linear-gradient(90deg, transparent 30%, black 75%)' }} />
    {ring ? <div style={{ position: 'absolute', left: 1380, top: -260, width: 440, height: 440, borderRadius: '50%', border: `26px solid ${C.lime}` }} /> : null}
    {category ? (
      <div style={{ position: 'absolute', left: X, top: 52, display: 'flex', alignItems: 'center', gap: 14 }}>
        <div style={{ position: 'relative', background: C.lime, borderRadius: 12, padding: '9px 18px 9px 38px', fontWeight: 700, fontSize: 22, color: C.ink }}>
          <span style={{ position: 'absolute', left: 14, top: 15, width: 12, height: 12, borderRadius: '50%', background: C.ink }} />
          {category}
        </div>
        <Logo size={44} />
      </div>
    ) : null}
    {children}
  </AbsoluteFill>
);

const big = { fontWeight: 760, letterSpacing: '-0.04em', fontVariationSettings: '"opsz" 96' } as const;

const Tiles: React.FC = () => {
  const T = [['Footfall', '1,240', 'visitors today'], ['Conversion', '22%', 'visitors who bought'], ['ABV', '₹2,450', 'average bill value'], ['UPT', '2.3', 'items per bill']];
  return (
    <div style={{ position: 'absolute', left: X, top: 140, width: R - X, display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 18 }}>
      {T.map(([k, v, d], i) => (
        <div key={k} style={{ background: i === 1 ? C.lime : '#22252D', borderRadius: 22, padding: '20px 24px', border: i === 1 ? 'none' : '1.5px solid rgba(255,255,255,0.08)', color: i === 1 ? C.ink : C.surface }}>
          <div style={{ fontSize: 18, fontWeight: 700, letterSpacing: '0.1em', textTransform: 'uppercase', opacity: 0.7 }}>{k}</div>
          <div style={{ ...big, fontSize: 64, lineHeight: 1.05, marginTop: 6 }}>{v}</div>
          <div style={{ fontSize: 18, fontWeight: 550, opacity: 0.65, marginTop: 2 }}>{d}</div>
        </div>
      ))}
    </div>
  );
};

const Formula: React.FC = () => {
  const row = (t: string, op?: string, lime?: boolean) => (
    <div style={{ display: 'flex', alignItems: 'baseline', gap: 20 }}>
      <span style={{ width: 40, fontSize: 44, fontWeight: 700, color: '#7E818C', textAlign: 'center' }}>{op ?? ''}</span>
      <span style={{ ...big, fontSize: 70, lineHeight: 1.04, color: lime ? C.ink : C.surface, background: lime ? C.lime : 'transparent', borderRadius: 14, padding: lime ? '0 18px' : 0 }}>{t}</span>
    </div>
  );
  return (
    <div style={{ position: 'absolute', left: X - 40, top: 140, display: 'flex', flexDirection: 'column', gap: 10 }}>
      {row('Footfall')}{row('Conversion', '×')}{row('ABV', '×')}{row('Sales', '=', true)}
    </div>
  );
};

const Bars: React.FC = () => {
  const v = [52, 60, 48, 70, 66, 84, 96];
  const days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
  const H = 280, top = 190, w = 50, gap = 18;
  return (
    <>
      <div style={{ position: 'absolute', left: X, top: 128, color: C.surface, ...big, fontSize: 40 }}>Sales vs target</div>
      <div style={{ position: 'absolute', left: X, top: top, width: R - X, height: H }}>
        <div style={{ position: 'absolute', left: 0, right: 0, top: H * 0.25, borderTop: `3px dashed ${C.lime}` }} />
        <div style={{ position: 'absolute', left: 0, top: H * 0.25 - 34, color: C.lime, fontSize: 20, fontWeight: 700 }}>Target</div>
        {v.map((h, i) => (
          <div key={i} style={{ position: 'absolute', left: i * (w + gap), bottom: 0, width: w, height: (h / 100) * H, borderRadius: '12px 12px 4px 4px', background: i === v.length - 1 ? C.lime : '#3A3E4A' }} />
        ))}
      </div>
      <div style={{ position: 'absolute', left: X, top: top + H + 12, width: R - X, display: 'flex' }}>
        {days.map((d, i) => <span key={d} style={{ position: 'absolute', left: i * (w + gap), width: w, textAlign: 'center', color: '#9A9CA3', fontSize: 18, fontWeight: 600 }}>{d}</span>)}
      </div>
    </>
  );
};

const Tag: React.FC = () => (
  <div style={{ position: 'absolute', left: X + 10, top: 150, width: 480, transform: 'rotate(-4deg)', transformOrigin: '40px 0' }}>
    <div style={{ position: 'absolute', left: 38, top: -70, width: 3, height: 80, background: '#7E818C' }} />
    <div style={{ background: C.surface, borderRadius: 28, overflow: 'hidden', boxShadow: '0 40px 80px -30px rgba(0,0,0,0.7)' }}>
      <div style={{ position: 'relative', background: C.lime, padding: '18px 28px 18px 74px', fontWeight: 760, fontSize: 30, color: C.ink, letterSpacing: '0.04em' }}>
        <span style={{ position: 'absolute', left: 26, top: 22, width: 26, height: 26, borderRadius: '50%', background: C.ink }} />KPI
      </div>
      <div style={{ padding: '22px 28px 26px' }}>
        <div style={{ ...big, fontSize: 62, lineHeight: 1, color: C.ink }}>Know your numbers.</div>
        <div style={{ marginTop: 16, fontSize: 22, fontWeight: 650, color: '#464852' }}>Footfall · Conversion · ABV · UPT</div>
      </div>
    </div>
  </div>
);

const Gauge: React.FC = () => {
  const r = 200, cx = X + 250, cy = 440, p = 0.82;
  const arc = (a0: number, a1: number) => {
    const pt = (a: number) => [cx + r * Math.cos(Math.PI * (1 - a)), cy - r * Math.sin(Math.PI * (1 - a))];
    const [x0, y0] = pt(a0), [x1, y1] = pt(a1);
    return `M${x0} ${y0} A${r} ${r} 0 0 1 ${x1} ${y1}`;
  };
  return (
    <>
      <svg width={1600} height={600} style={{ position: 'absolute', inset: 0 }}>
        <path d={arc(0, 1)} stroke="#2E323C" strokeWidth={44} fill="none" strokeLinecap="round" />
        <path d={arc(0, p)} stroke={C.lime} strokeWidth={44} fill="none" strokeLinecap="round" />
      </svg>
      <div style={{ position: 'absolute', left: cx - 200, width: 400, top: cy - 130, textAlign: 'center', color: C.surface }}>
        <div style={{ ...big, fontSize: 96, lineHeight: 1 }}>82%</div>
        <div style={{ fontSize: 22, fontWeight: 650, color: '#9A9CA3', marginTop: 8 }}>of today's target achieved</div>
      </div>
      <div style={{ position: 'absolute', left: cx - r - 22, top: cy + 34, color: '#7E818C', fontSize: 18, fontWeight: 600 }}>0%</div>
      <div style={{ position: 'absolute', left: cx + r - 30, top: cy + 34, color: '#7E818C', fontSize: 18, fontWeight: 600 }}>100%</div>
    </>
  );
};

export const KpiHero: React.FC<KpiHeroProps> = ({ variant, category = 'Management' }) => {
  if (variant === 'type') return <CourseHero visual={null} lines={['Count footfall.', 'Convert visits.', 'Grow the bill.']} category={category} />;
  return (
    <Base category={category} ring={variant !== 'gauge'}>
      {variant === 'tiles' ? <Tiles /> : variant === 'formula' ? <Formula /> : variant === 'bars' ? <Bars /> : variant === 'tag' ? <Tag /> : <Gauge />}
    </Base>
  );
};
