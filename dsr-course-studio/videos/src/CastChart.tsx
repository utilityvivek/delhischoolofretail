import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { C, FONT } from './brand';
import { Person, type PersonPose, type Variant } from './illustrations/Person';
import { CAST, CAST_META } from './illustrations/cast';

// The character chart: every castable person in one drawing style, plus the
// expression and pose range, so the owner can pick a style and casting is
// easy to check. Rendered as a still (2400×2380).
export type CastChartProps = { variant: Variant; label: string };

const ASSOC = Object.keys(CAST_META).filter((k) => CAST[k].role === 'associate' && !CAST[k].retired);
const CUST = Object.keys(CAST_META).filter((k) => CAST[k].role === 'customer' && !CAST[k].retired && !CAST[k].premium);
const PREMIUM = Object.keys(CAST_META).filter((k) => CAST[k].premium && !CAST[k].retired);

const Figure: React.FC<{ id: string; variant: Variant; pose?: PersonPose; w: number; h: number; floor?: boolean }> = ({ id, variant, pose = {}, w, h, floor = true }) => (
  <svg width={w} height={h} viewBox="-150 -500 300 528" style={{ display: 'block' }}>
    {floor ? <rect x={-150} y={0} width={300} height={28} fill="#ECECE5" /> : null}
    <Person style={CAST[id]} pose={pose} x={0} y={0} variant={variant} />
  </svg>
);

const Card: React.FC<{ id: string; variant: Variant }> = ({ id, variant }) => {
  const m = CAST_META[id];
  return (
    <div style={{ width: 300, background: C.surface, borderRadius: 26, border: `2px solid ${C.border}`, overflow: 'hidden', display: 'flex', flexDirection: 'column' }}>
      <div style={{ background: '#F3F3EE', paddingTop: 18 }}>
        <Figure id={id} variant={variant} pose={{ mouth: 'smile' }} w={300} h={528} />
      </div>
      <div style={{ padding: '16px 20px 20px' }}>
        <div style={{ fontSize: 36, fontWeight: 780, letterSpacing: '-0.03em' }}>{m.name}</div>
        <div style={{ fontSize: 20, fontWeight: 620, color: C.inkSoft, marginTop: 4 }}>{m.note}</div>
      </div>
    </div>
  );
};

const Row: React.FC<{ title: string; ids: string[]; variant: Variant }> = ({ title, ids, variant }) => (
  <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
    <div style={{ display: 'flex', alignItems: 'center', gap: 14, fontSize: 26, fontWeight: 760, letterSpacing: '0.14em', textTransform: 'uppercase', color: C.inkSoft }}>
      <span style={{ width: 16, height: 16, borderRadius: 5, background: C.lime, border: `2px solid ${C.ink}` }} />
      {title}
      <span style={{ fontSize: 22, letterSpacing: 0, textTransform: 'none', fontWeight: 600, color: C.muted }}>· {ids.length}</span>
    </div>
    <div style={{ display: 'flex', gap: 20 }}>{ids.map((id) => <Card key={id} id={id} variant={variant} />)}</div>
  </div>
);

const RANGE: { label: string; id: string; pose: PersonPose }[] = [
  { label: 'Neutral', id: 'priya', pose: {} },
  { label: 'Smile', id: 'priya', pose: { mouth: 'smile' } },
  { label: 'Talking', id: 'priya', pose: { mouth: 'talk', arms: 'open', talkPhase: 1.3 } },
  { label: 'Looking down', id: 'priya', pose: { look: 'down', arms: 'fold' } },
  { label: 'Arms folded', id: 'rohit', pose: { arms: 'fold', look: 'right' } },
  { label: 'Waving', id: 'rohit', pose: { arms: 'wave', mouth: 'smile', talkPhase: 2 } },
  { label: 'Walking', id: 'sneha', pose: { walk: 1.2, look: 'right', arms: 'bag' } },
  { label: 'Holding a bill', id: 'nikhil', pose: { arms: 'bill', look: 'left', mouth: 'talk', talkPhase: 0.8 } },
  { label: 'Listening', id: 'sharmaji', pose: { look: 'left' } },
];

export const CastChart: React.FC<CastChartProps> = ({ variant, label }) => (
  <AbsoluteFill style={{ background: C.paper, fontFamily: FONT, color: C.ink, padding: '64px 80px' }}>
    <div style={{ display: 'flex', alignItems: 'flex-end', justifyContent: 'space-between', marginBottom: 44 }}>
      <div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 14, fontSize: 26, fontWeight: 720 }}>
          <Img src={staticFile('brand/logo.png')} style={{ width: 52, height: 52 }} />
          Delhi School of Retail
        </div>
        <div style={{ fontSize: 88, fontWeight: 800, letterSpacing: '-0.045em', lineHeight: 1, marginTop: 18 }}>Character chart</div>
      </div>
      <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 12 }}>
        <span style={{ background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '10px 28px', fontSize: 38, fontWeight: 800, letterSpacing: '-0.02em' }}>{label}</span>
        <span style={{ fontSize: 22, fontWeight: 600, color: C.inkSoft }}>Associates wear the lime lanyard and name badge · uniform colour varies by store</span>
      </div>
    </div>
    <div style={{ display: 'flex', flexDirection: 'column', gap: 40 }}>
      <Row title="Store associates" ids={ASSOC} variant={variant} />
      <Row title="Customers" ids={CUST} variant={variant} />
      <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 14, fontSize: 26, fontWeight: 760, letterSpacing: '0.14em', textTransform: 'uppercase', color: C.inkSoft }}>
          <span style={{ width: 16, height: 16, borderRadius: 5, background: C.lime, border: `2px solid ${C.ink}` }} />
          Expressions and poses
        </div>
        <div style={{ display: 'flex', gap: 20, background: C.surface, borderRadius: 26, border: `2px solid ${C.border}`, padding: '18px 22px 14px' }}>
          {RANGE.map((r, i) => (
            <div key={i} style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', width: 222 }}>
              <Figure id={r.id} variant={variant} pose={r.pose} w={222} h={390} floor={false} />
              <div style={{ fontSize: 22, fontWeight: 700, marginTop: 6 }}>{r.label}</div>
            </div>
          ))}
        </div>
      </div>
    </div>
  </AbsoluteFill>
);

// Premium clients sheet (luxury lessons): the six clients, their poses, and the styling rules.
const PREMIUM_RANGE: { label: string; id: string; pose: PersonPose }[] = [
  { label: 'Arriving', id: 'malini', pose: { walk: 1.2, look: 'right', arms: 'bag', mouth: 'smile' } },
  { label: 'Listening', id: 'aditya', pose: { look: 'left' } },
  { label: 'Asking', id: 'tanvi', pose: { mouth: 'talk', arms: 'open', talkPhase: 1.1, look: 'left' } },
  { label: 'Delighted', id: 'devika', pose: { mouth: 'smile', arms: 'clasp' } },
  { label: 'Considering', id: 'mehraji', pose: { arms: 'fold', look: 'down' } },
  { label: 'On a call', id: 'varun', pose: { arms: 'phone', look: 'right' } },
  { label: 'Handbag', id: 'tanvi', pose: { arms: 'bag', look: 'right', mouth: 'smile' } },
  { label: 'Waving', id: 'aditya', pose: { arms: 'wave', mouth: 'smile', talkPhase: 2 } },
];
const SWATCHES = ['#1F5C4A', '#B0284F', '#1E2A44', '#B98E62', '#F1ECE2', '#3A3D45', '#C9A24B', '#F2EEE6'];

export const PremiumChart: React.FC<CastChartProps> = ({ variant, label }) => (
  <AbsoluteFill style={{ background: '#F4EFE7', fontFamily: FONT, color: C.ink, padding: '64px 80px' }}>
    <div style={{ display: 'flex', alignItems: 'flex-end', justifyContent: 'space-between', marginBottom: 44 }}>
      <div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 14, fontSize: 26, fontWeight: 720 }}>
          <Img src={staticFile('brand/logo.png')} style={{ width: 52, height: 52 }} />
          Delhi School of Retail
        </div>
        <div style={{ fontSize: 88, fontWeight: 800, letterSpacing: '-0.045em', lineHeight: 1, marginTop: 18 }}>Premium clients</div>
      </div>
      <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 12 }}>
        <span style={{ background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 999, padding: '10px 28px', fontSize: 38, fontWeight: 800, letterSpacing: '-0.02em' }}>{label}</span>
        <span style={{ fontSize: 22, fontWeight: 600, color: C.inkSoft }}>For luxury and premium formats · same drawing style as the main cast</span>
      </div>
    </div>
    <div style={{ display: 'flex', flexDirection: 'column', gap: 40 }}>
      <Row title="Clients" ids={PREMIUM} variant={variant} />
      <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 14, fontSize: 26, fontWeight: 760, letterSpacing: '0.14em', textTransform: 'uppercase', color: C.inkSoft }}>
          <span style={{ width: 16, height: 16, borderRadius: 5, background: C.lime, border: `2px solid ${C.ink}` }} />
          Poses
        </div>
        <div style={{ display: 'flex', gap: 14, background: C.surface, borderRadius: 26, border: `2px solid ${C.border}`, padding: '18px 22px 14px' }}>
          {PREMIUM_RANGE.map((r, i) => (
            <div key={i} style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', width: 262 }}>
              <Figure id={r.id} variant={variant} pose={r.pose} w={240} h={422} floor={false} />
              <div style={{ fontSize: 22, fontWeight: 700, marginTop: 6 }}>{r.label}</div>
              <div style={{ fontSize: 18, fontWeight: 600, color: C.muted }}>{CAST_META[r.id].name}</div>
            </div>
          ))}
        </div>
      </div>
      <div style={{ display: 'flex', gap: 30, alignItems: 'stretch' }}>
        <div style={{ flex: 1, background: C.surface, borderRadius: 26, border: `2px solid ${C.border}`, padding: '22px 28px' }}>
          <div style={{ fontSize: 26, fontWeight: 760, letterSpacing: '0.14em', textTransform: 'uppercase', color: C.inkSoft, marginBottom: 14 }}>Palette</div>
          <div style={{ display: 'flex', gap: 14 }}>{SWATCHES.map((c) => <span key={c} style={{ width: 70, height: 70, borderRadius: 18, background: c, border: `2px solid ${C.border}` }} />)}</div>
          <div style={{ fontSize: 22, fontWeight: 600, color: C.inkSoft, marginTop: 14 }}>Jewel tones, ivory, camel and navy; gold for jewellery, clasps and trims</div>
        </div>
        <div style={{ flex: 1.2, background: C.ink, color: C.surface, borderRadius: 26, padding: '22px 28px', display: 'flex', flexDirection: 'column', gap: 10 }}>
          <div style={{ fontSize: 26, fontWeight: 760, letterSpacing: '0.14em', textTransform: 'uppercase', color: C.lime }}>Styling rules</div>
          {['No logos, monograms or real brands on clothes or bags', 'Premium through fabric colour, cut and fine jewellery, not bling', 'Every client is drawn with the same respect: no stereotypes of wealth', 'Non-Muslim names and characters only (owner rule)'].map((t) => (
            <div key={t} style={{ fontSize: 24, fontWeight: 640, display: 'flex', gap: 12 }}><span style={{ color: C.lime }}>●</span>{t}</div>
          ))}
        </div>
      </div>
    </div>
  </AbsoluteFill>
);
