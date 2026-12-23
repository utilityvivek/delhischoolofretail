import React from 'react';
import { Easing, interpolate } from 'remotion';
import { C, FONT } from '../brand';
import { useLayout } from '../context';
import type { Scene } from '../types';
import { Icon } from '../components/Icon';
import { RED, Tick, clamp, useCue } from './Counter';

// A schematic for teaching banknote security checks. Deliberately a diagram,
// not a note: line drawing on a neutral 3:2-ish card, no portrait, no bank
// text, no emblem, no serial numbers, no note colours or proportions; only
// labelled zones where each feature sits.

export type Zone = 'bleed' | 'portrait' | 'see' | 'thread' | 'water' | 'numeral' | 'emblem' | 'idmark' | 'panel';

export const GREEN_SHIFT = '#2F8F4E';
export const BLUE_SHIFT = '#2F5FA8';
const mix = (a: string, b: string, t: number) => {
  const h = (s: string) => [1, 3, 5].map((i) => parseInt(s.slice(i, i + 2), 16));
  const [x, y] = [h(a), h(b)];
  return `rgb(${x.map((v, i) => Math.round(v + (y[i] - v) * t)).join(',')})`;
};

// Zone geometry on a 1000 x 640 diagram card (deliberately not a note's shape).
export const ZONES: Record<Zone, { x: number; y: number; w: number; h: number }> = {
  bleed: { x: 24, y: 170, w: 64, h: 300 },
  see: { x: 120, y: 450, w: 130, h: 130 },
  portrait: { x: 290, y: 120, w: 240, h: 330 },
  thread: { x: 566, y: 0, w: 28, h: 640 },
  water: { x: 640, y: 120, w: 170, h: 210 },
  emblem: { x: 830, y: 330, w: 80, h: 160 },
  idmark: { x: 900, y: 170, w: 76, h: 76 },
  numeral: { x: 800, y: 540, w: 180, h: 76 },
  panel: { x: 40, y: 24, w: 260, h: 50 },
};

export const NoteSchematic: React.FC<{
  denom: string; // e.g. "500"
  feel?: number; // 0..1 texture ripples on raised zones
  light?: number; // 0..1 backlight: watermark, continuous thread and see-through numeral appear
  tilt?: number; // -1..1 tilt; thread and numeral shift green -> blue as tilt goes to 1
  ring?: Partial<Record<Zone, number>>; // 0..1 lime rings on zones
  labels?: Partial<Record<Zone, number>>; // number badges on zones
}> = ({ denom, feel = 0, light = 0, tilt = 0, ring = {}, labels = {} }) => {
  const shift = Math.max(0, Math.min(1, (tilt + 1) / 2));
  const shiftCol = mix(GREEN_SHIFT, BLUE_SHIFT, shift);
  const card = mix('#F7F6F1', '#FFF6D8', light * 0.6);
  const raised: Zone[] = ['bleed', 'portrait', 'emblem', 'idmark'];
  return (
    <svg viewBox="0 0 1000 640" style={{ width: '100%', height: '100%', display: 'block', overflow: 'visible' }}>
      <rect x={0} y={0} width={1000} height={640} rx={30} fill={card} stroke={C.ink} strokeWidth={5} strokeDasharray="2 0" />
      <text x={36} y={60} fontFamily={FONT} fontWeight={800} fontSize={30} fill={C.ink}>₹{denom}</text>
      <text x={36} y={92} fontFamily={FONT} fontWeight={700} fontSize={19} letterSpacing={3} fill={C.muted}>DIAGRAM · ASLI NOTE NAHI</text>
      {/* bleed lines on both edges (raised) */}
      {[0, 1, 2, 3, 4].map((i) => <line key={i} x1={34} y1={214 + i * 46} x2={74} y2={194 + i * 46} stroke={C.ink} strokeWidth={6} strokeLinecap="round" />)}
      {[0, 1, 2, 3, 4].map((i) => <line key={`r${i}`} x1={966} y1={294 + i * 40} x2={986} y2={280 + i * 40} stroke={C.ink} strokeWidth={6} strokeLinecap="round" />)}
      {/* see-through register, bottom left: half shape, completes against light */}
      <g transform="translate(140 470)">
        <path d="M0 45 Q45 0 90 45" fill="none" stroke={C.inkSoft} strokeWidth={6} />
        <path d="M0 45 Q45 90 90 45" fill="none" stroke={C.inkSoft} strokeWidth={6} opacity={light} />
        <text x={45} y={58} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={30} fill={C.ink} opacity={light}>{denom}</text>
      </g>
      {/* portrait zone: an empty frame, labelled (no likeness) */}
      <rect x={290} y={120} width={240} height={330} rx={120} fill="none" stroke={C.inkSoft} strokeWidth={5} strokeDasharray="14 10" />
      <text x={410} y={293} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={26} fill={C.muted}>CHITRA</text>
      {/* security thread: windowed dashes; continuous against light; colour shifts on tilt */}
      <rect x={576} y={8} width={8} height={624} rx={3} fill={shiftCol} opacity={0.85 * light} />
      {Array.from({ length: 11 }, (_, i) => <rect key={i} x={568} y={18 + i * 56} width={24} height={34} rx={5} fill={shiftCol} />)}
      {/* watermark window: blank until backlit */}
      <rect x={640} y={120} width={170} height={210} rx={80} fill={mix('#ECEAE3', '#FFFDF2', light)} stroke={C.borderStrong} strokeWidth={3} />
      <g opacity={light}>
        <text x={725} y={212} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={22} fill="rgba(21,23,28,0.45)">CHITRA</text>
        <text x={725} y={258} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={36} fill="rgba(21,23,28,0.38)">{denom}</text>
      </g>
      {/* emblem zone (raised): a labelled box only, the emblem itself is not drawn */}
      <rect x={840} y={345} width={60} height={130} rx={10} fill="none" stroke={C.inkSoft} strokeWidth={4} strokeDasharray="8 6" />
      <text x={870} y={415} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={16} fill={C.muted} transform="rotate(-90 870 410)">STAMBH</text>
      {/* identification mark (raised) */}
      <circle cx={938} cy={208} r={30} fill="none" stroke={C.ink} strokeWidth={5} />
      {/* colour-changing numeral, bottom right */}
      <text x={890} y={604} textAnchor="middle" fontFamily={FONT} fontWeight={850} fontSize={62} fill={shiftCol}>₹{denom}</text>
      {/* feel: ripples over raised zones */}
      {feel > 0 ? raised.map((z) => {
        const g = ZONES[z];
        return (
          <g key={z} opacity={feel}>
            {[0, 1, 2].map((k) => <rect key={k} x={g.x - 6 - k * 8} y={g.y - 6 - k * 8} width={g.w + 12 + k * 16} height={g.h + 12 + k * 16} rx={22 + k * 8} fill="none" stroke={C.ink} strokeWidth={2.5} opacity={0.5 - k * 0.15} />)}
          </g>
        );
      }) : null}
      {/* lime rings */}
      {(Object.keys(ring) as Zone[]).map((z) => {
        const p = ring[z] ?? 0;
        if (p <= 0) return null;
        const g = ZONES[z];
        return <rect key={z} x={g.x - 10} y={g.y - 10} width={g.w + 20} height={g.h + 20} rx={18} fill="rgba(197,248,42,0.18)" stroke={C.ink} strokeWidth={6} strokeDasharray="16 10" opacity={Math.min(1, p)} />;
      })}
      {/* number badges */}
      {(Object.keys(labels) as Zone[]).map((z) => {
        const n = labels[z];
        if (!n) return null;
        const g = ZONES[z];
        const bx = Math.min(970, g.x + g.w), by = Math.max(26, g.y);
        return (
          <g key={z} transform={`translate(${bx} ${by})`}>
            <circle r={28} fill={C.ink} stroke={C.lime} strokeWidth={4} />
            <text y={10} textAnchor="middle" fontFamily={FONT} fontWeight={820} fontSize={30} fill={C.lime}>{n}</text>
          </g>
        );
      })}
    </svg>
  );
};

// A note tilting in 3D: 0 = flat, 1 = tilted the other way.
export const tiltFor = (frame: number, start: number) => {
  if (frame < start) return -1;
  const t = (frame - start) / 30;
  return interpolate(Math.sin(t * Math.PI * 0.9 - Math.PI / 2), [-1, 1], [-1, 1], { ...clamp, easing: Easing.inOut(Easing.quad) });
};

// ---------- scenes

const CheckIcon: React.FC<{ kind: 'feel' | 'light' | 'tilt'; size: number; color?: string }> = ({ kind, size, color = C.ink }) => (
  <svg width={size} height={size} viewBox="0 0 48 48" fill="none" stroke={color} strokeWidth={3.2} strokeLinecap="round" strokeLinejoin="round">
    {kind === 'feel' ? (
      <g><path d="M18 26 V10 a3 3 0 0 1 6 0 v13" /><path d="M24 22 v-3 a3 3 0 0 1 6 0 v5" /><path d="M30 23 a3 3 0 0 1 6 0 v7 c0 8 -5 13 -12 13 c-6 0 -9 -3 -12 -8 l-4 -7 a3 3 0 0 1 5 -3 l3 4" /><path d="M8 8 q4 -4 8 0 M6 14 q-2 -3 0 -6" /></g>
    ) : kind === 'light' ? (
      <g><circle cx={24} cy={20} r={10} /><path d="M20 34 h8 M21 39 h6 M24 4 v-0 M10 8 l3 3 M38 8 l-3 3 M4 20 h4 M40 20 h4" /><path d="M20 30 v-4 M28 30 v-4" /></g>
    ) : (
      <g><rect x={8} y={14} width={26} height={16} rx={3} transform="rotate(-18 21 22)" /><path d="M36 10 a14 14 0 0 1 4 18" /><path d="M40 28 l-5 -1 M40 28 l1 -5" /></g>
    )}
  </svg>
);

// ---------- wrongways: two wrong reactions struck, then the right way as three checks

export const WrongWays: React.FC<{ scene: Extract<Scene, { type: 'wrongways' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const wf = scene.wrong.map((w, i) => cue(w, 10 + i * 40));
  const sf = scene.wrong.map((w) => cue(w.strike));
  const rightF = cue(scene.right), cf = scene.right.checks.map((c, i) => cue(c, 40 + i * 14));
  const card = (w: (typeof scene.wrong)[number], i: number) => {
    const p = pop(wf[i], 'soft');
    const st = interpolate(frame - sf[i], [0, 12], [0, 1], clamp);
    return (
      <div key={i} style={{ flex: 1, position: 'relative', background: '#FFF8F7', border: `3px solid ${RED}`, borderRadius: 24, padding: R ? '16px 20px' : '22px 26px', opacity: frame >= wf[i] ? Math.min(1, p * 1.5) : 0, transform: `translateY(${(1 - p) * 30}px)` }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, fontSize: R ? 22 : 24, fontWeight: 760, letterSpacing: '0.06em', color: '#8A2B2E' }}>
          <span style={{ width: 40, height: 40, borderRadius: '50%', background: RED, display: 'grid', placeItems: 'center' }}><Icon name="cross" size={22} strokeWidth={3} color={C.surface} /></span>GALTI {i + 1}
        </div>
        <div style={{ fontSize: R ? 42 : 40, fontWeight: 800, letterSpacing: '-0.02em', marginTop: 12, lineHeight: 1.15 }}>{w.text}</div>
        {w.sub ? <div style={{ fontSize: R ? 28 : 26, fontWeight: 620, color: C.muted, marginTop: 8 }}>{w.sub}</div> : null}
        {frame >= sf[i] ? <div style={{ position: 'absolute', left: 16, right: 16, top: '55%', height: 6, borderRadius: 3, background: RED, transform: `scaleX(${st})`, transformOrigin: 'left' }} /> : null}
      </div>
    );
  };
  const rp = pop(rightF, 'soft');
  const right = frame >= rightF ? (
    <div style={{ background: C.surface, border: `4px solid ${C.ink}`, borderRadius: 26, padding: R ? '18px 20px' : '22px 28px', opacity: Math.min(1, rp * 1.5), transform: `translateY(${(1 - rp) * 30}px)` }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 12, fontSize: R ? 24 : 26, fontWeight: 780, letterSpacing: '0.06em' }}><Tick size={40} on={rp} />{scene.right.text.toUpperCase()}</div>
      <div style={{ display: 'flex', gap: R ? 12 : 22, marginTop: 14 }}>
        {scene.right.checks.map((c, i) => {
          const p = frame >= cf[i] ? pop(cf[i], 'pop') : 0;
          return (
            <div key={i} style={{ flex: 1, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: 'center', gap: R ? 8 : 14, background: frame >= cf[i] ? C.lime : C.sunken, border: `3px solid ${frame >= cf[i] ? C.ink : C.border}`, borderRadius: 20, padding: R ? '20px 8px' : '14px 18px', transform: `scale(${0.85 + 0.15 * p})` }}>
              <CheckIcon kind={c.kind} size={R ? 76 : 60} />
              <span style={{ fontSize: R ? 32 : 34, fontWeight: 820, textAlign: 'center' }}>{c.text}</span>
            </div>
          );
        })}
      </div>
    </div>
  ) : null;
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: R ? 18 : 26 }}>
      <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 14 : 26, opacity: frame >= rightF ? 0.55 : 1 }}>{scene.wrong.map(card)}</div>
      {right}
    </div>
  );
};

// ---------- notecheck: one schematic note, three checks in turn

export const NoteCheck: React.FC<{ scene: Extract<Scene, { type: 'notecheck' }> }> = ({ scene }) => {
  const { frame, fps, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const stepF = scene.steps.map((s, i) => cue(s, 10 + i * 150));
  const active = stepF.filter((f) => frame >= f).length - 1;
  const zoneF = scene.steps.map((s) => s.zones.map((z) => cue(z)));
  const ring: Partial<Record<Zone, number>> = {};
  const labels: Partial<Record<Zone, number>> = {};
  let n = 0;
  scene.steps.forEach((s, i) => s.zones.forEach((z, j) => {
    n += 1;
    if (i === active && frame >= zoneF[i][j]) { ring[z.zone] = pop(zoneF[i][j], 'snappy'); labels[z.zone] = n; }
  }));
  const kind = active >= 0 ? scene.steps[active].kind : undefined;
  const sinceStep = active >= 0 ? frame - stepF[active] : 0;
  const feel = kind === 'feel' ? interpolate(sinceStep, [0, 12], [0, 1], clamp) * (0.6 + 0.4 * Math.sin(frame / 5)) : 0;
  const light = kind === 'light' ? interpolate(sinceStep, [0, 16], [0, 1], clamp) : 0;
  const tilt = kind === 'tilt' ? tiltFor(frame, stepF[active] + 10) : -1;
  const rotY = kind === 'tilt' ? tilt * 16 : 0;
  // fingertip glides along the raised zones while feeling
  const path: Zone[] = ['bleed', 'portrait', 'emblem', 'idmark'];
  const fx = kind === 'feel' ? interpolate((sinceStep % (fps * 4)) / (fps * 4), [0, 0.33, 0.66, 1], [0, 1, 2, 3]) : 0;
  const fi = Math.min(path.length - 2, Math.floor(fx)), ft = fx - fi;
  const g0 = ZONES[path[fi]], g1 = ZONES[path[fi + 1]];
  const fingerX = (g0.x + g0.w / 2) + ((g1.x + g1.w / 2) - (g0.x + g0.w / 2)) * ft;
  const fingerY = (g0.y + g0.h / 2) + ((g1.y + g1.h / 2) - (g0.y + g0.h / 2)) * ft;
  const W = R ? 880 : 760;
  const note = (
    <div style={{ position: 'relative', width: W, height: W * 0.64, perspective: 1400, flexShrink: 0 }}>
      {kind === 'light' ? <div style={{ position: 'absolute', inset: -40, borderRadius: 40, background: `radial-gradient(circle at 70% 40%, rgba(255,236,170,${0.9 * light}), rgba(255,236,170,0) 70%)` }} /> : null}
      <div style={{ position: 'absolute', inset: 0, transform: `rotateY(${rotY}deg) rotateX(${kind === 'tilt' ? 6 : 0}deg)`, transformStyle: 'preserve-3d', boxShadow: '0 30px 60px -36px rgba(21,23,28,0.6)', borderRadius: 26 }}>
        <NoteSchematic denom={scene.denom} feel={feel} light={light} tilt={kind === 'tilt' ? tilt : -1} ring={ring} labels={labels} />
        {kind === 'feel' ? (
          <div style={{ position: 'absolute', left: `${(fingerX / 1000) * 100}%`, top: `${(fingerY / 640) * 100}%`, transform: 'translate(-30%, -20%)', opacity: interpolate(sinceStep, [0, 10], [0, 1], clamp) }}>
            <CheckIcon kind="feel" size={R ? 90 : 100} />
          </div>
        ) : null}
      </div>
    </div>
  );
  const tabs = (
    <div style={{ display: 'flex', gap: R ? 10 : 14 }}>
      {scene.steps.map((s, i) => {
        const on = i === active, done = i < active;
        return (
          <div key={i} style={{ flex: 1, display: 'flex', alignItems: 'center', gap: 10, background: on ? C.lime : done ? C.surface : C.sunken, border: `3px solid ${on || done ? C.ink : C.border}`, borderRadius: 18, padding: R ? '8px 12px' : '10px 16px', opacity: on || done ? 1 : 0.55 }}>
            <CheckIcon kind={s.kind} size={R ? 40 : 44} />
            <span style={{ fontSize: R ? 28 : 30, fontWeight: 820 }}>{i + 1}. {s.title}</span>
          </div>
        );
      })}
    </div>
  );
  const list = active >= 0 ? (
    <div style={{ display: 'flex', flexDirection: 'column', gap: R ? 14 : 14 }}>
      {scene.steps[active].zones.map((z, j) => {
        const f = zoneF[active][j];
        const p = frame >= f ? pop(f, 'snappy') : 0;
        const num = scene.steps.slice(0, active).reduce((a, s) => a + s.zones.length, 0) + j + 1;
        return (
          <div key={`${active}-${j}`} style={{ display: 'flex', alignItems: 'center', gap: 12, opacity: frame >= f ? 1 : 0.3, transform: `translateX(${(1 - p) * 20}px)` }}>
            <span style={{ width: R ? 50 : 44, height: R ? 50 : 44, borderRadius: '50%', background: frame >= f ? C.ink : C.sunken, color: C.lime, display: 'grid', placeItems: 'center', fontSize: R ? 26 : 24, fontWeight: 820, flexShrink: 0 }}>{num}</span>
            <span style={{ fontSize: R ? 36 : 32, fontWeight: 760, lineHeight: 1.2 }}>{z.text}</span>
          </div>
        );
      })}
    </div>
  ) : null;
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: R ? 16 : 20 }}>
      {tabs}
      <div style={{ display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 18 : 40, alignItems: R ? 'center' : 'center' }}>
        {note}
        <div style={{ flex: 1, alignSelf: R ? 'stretch' : 'center' }}>{list}</div>
      </div>
    </div>
  );
};

// ---------- mythflip: one feature is not enough; things that are NOT signs of a fake

export const MythFlip: React.FC<{ scene: Extract<Scene, { type: 'mythflip' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const ruleF = cue(scene.rule, 6), toolF = cue(scene.tool);
  const cf = scene.cards.map((c, i) => cue(c, 60 + i * 30));
  const rp = pop(ruleF, 'soft'), tp = pop(toolF, 'snappy');
  const meter = (
    <div style={{ display: 'flex', alignItems: 'center', gap: 18, background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 24, padding: R ? '14px 18px' : '16px 24px', opacity: Math.min(1, rp * 1.5) }}>
      <div style={{ display: 'flex', gap: 8 }}>{[0, 1, 2].map((i) => <Tick key={i} size={R ? 44 : 48} on={frame >= ruleF + 8 + i * 8 ? pop(ruleF + 8 + i * 8, 'pop') : 0} />)}</div>
      <span style={{ fontSize: R ? 36 : 38, fontWeight: 820, letterSpacing: '-0.02em', flex: 1 }}>{scene.rule.text}</span>
      {scene.tool && frame >= toolF ? <span style={{ display: 'flex', alignItems: 'center', gap: 10, background: C.ink, color: C.surface, borderRadius: 999, padding: '8px 20px 8px 10px', fontSize: R ? 24 : 28, fontWeight: 760, transform: `scale(${0.85 + 0.15 * tp})`, whiteSpace: 'nowrap' }}><span style={{ width: 34, height: 34, borderRadius: '50%', background: C.lime, display: 'grid', placeItems: 'center' }}><Icon name="search" size={20} strokeWidth={2.6} /></span>{scene.tool.text}</span> : null}
    </div>
  );
  const cards = (
    <div style={{ display: 'grid', gridTemplateColumns: R ? '1fr' : `repeat(${scene.cards.length}, 1fr)`, gap: R ? 12 : 18 }}>
      {scene.cards.map((c, i) => {
        const on = frame >= cf[i];
        const flip = interpolate(frame - cf[i], [0, 14], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
        const back = flip >= 0.5;
        return (
          <div key={i} style={{ perspective: 1000, opacity: on ? 1 : 0.35 }}>
            <div style={{ transform: `rotateY(${flip * 180}deg)`, transformStyle: 'preserve-3d', position: 'relative', minHeight: R ? 190 : 200 }}>
              <div style={{ position: 'absolute', inset: 0, backfaceVisibility: 'hidden', background: C.sunken, border: `3px dashed ${C.borderStrong}`, borderRadius: 22, padding: R ? '14px 18px' : '20px 22px', display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 8 }}>
                <span style={{ fontSize: R ? 24 : 24, fontWeight: 760, color: C.muted, letterSpacing: '0.06em' }}>{scene.front ?? 'NAKLI HAI?'}</span>
                <span style={{ fontSize: R ? 38 : 34, fontWeight: 800, lineHeight: 1.15 }}>{c.text}</span>
              </div>
              <div style={{ position: 'absolute', inset: 0, backfaceVisibility: 'hidden', transform: 'rotateY(180deg)', background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 22, padding: R ? '14px 18px' : '20px 22px', display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 8 }}>
                <span style={{ alignSelf: 'flex-start', display: 'flex', alignItems: 'center', gap: 8, background: C.lime, border: `2px solid ${C.ink}`, borderRadius: 999, padding: '4px 14px 4px 6px', fontSize: R ? 26 : 24, fontWeight: 850 }}><Tick size={28} on={back ? 1 : 0} />{scene.back ?? 'ASLI'}</span>
                <span style={{ fontSize: R ? 38 : 34, fontWeight: 800, lineHeight: 1.15 }}>{c.text}</span>
                {c.sub ? <span style={{ fontSize: R ? 28 : 24, fontWeight: 650, color: C.muted }}>{c.sub}</span> : null}
              </div>
            </div>
          </div>
        );
      })}
    </div>
  );
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: R ? 18 : 30 }}>
      {meter}
      {cards}
    </div>
  );
};

// ---------- suspectflow: a doubtful note, what never happens, the polite line, the supervisor

export const SuspectFlow: React.FC<{ scene: Extract<Scene, { type: 'suspectflow' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const nf = scene.never.map((x, i) => cue(x, 20 + i * 20));
  const lawF = cue(scene.law), sayF = cue(scene.say), supF = cue(scene.supervisor), holdF = cue(scene.hold), sopF = cue(scene.sop);
  const lp = pop(lawF, 'snappy'), sp = pop(sayF, 'soft'), up = pop(supF, 'snappy'), hp = pop(holdF, 'snappy'), op = pop(sopF, 'snappy');
  const never = (
    <div style={{ display: 'flex', flexDirection: 'column', gap: R ? 10 : 14 }}>
      <span style={{ fontSize: R ? 26 : 24, fontWeight: 760, letterSpacing: '0.08em', color: C.muted }}>SHAK HO, TOH KABHI NAHI</span>
      {scene.never.map((x, i) => {
        const p = frame >= nf[i] ? pop(nf[i], 'pop') : 0;
        return (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 14, background: frame >= nf[i] ? '#FFF8F7' : C.sunken, border: `3px solid ${frame >= nf[i] ? RED : C.border}`, borderRadius: 18, padding: R ? '14px 18px' : '12px 18px', fontSize: R ? 38 : 34, fontWeight: 800, opacity: frame >= nf[i] ? 1 : 0.35, transform: `scale(${0.9 + 0.1 * p})`, transformOrigin: 'left center' }}>
            <span style={{ width: 42, height: 42, borderRadius: '50%', background: frame >= nf[i] ? RED : C.border, display: 'grid', placeItems: 'center', flexShrink: 0 }}><Icon name="cross" size={24} strokeWidth={3} color={C.surface} /></span>{x.text}
          </div>
        );
      })}
      {scene.law && frame >= lawF ? <div style={{ fontSize: R ? 28 : 26, fontWeight: 700, color: '#8A2B2E', opacity: Math.min(1, lp * 1.5) }}>{scene.law.text}</div> : null}
    </div>
  );
  const right = (
    <div style={{ display: 'flex', flexDirection: 'column', gap: R ? 12 : 16 }}>
      {frame >= sayF ? (
        <div style={{ opacity: Math.min(1, sp * 1.5), transform: `translateY(${(1 - sp) * 20}px)` }}>
          <div style={{ fontSize: R ? 22 : 24, fontWeight: 760, letterSpacing: '0.08em', color: C.muted, marginBottom: 6 }}>VINAMRATA SE</div>
          <div style={{ background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 24, borderTopLeftRadius: 6, padding: R ? '16px 22px' : '18px 24px', fontSize: R ? 36 : 34, fontWeight: 760, lineHeight: 1.25 }}>“{scene.say.text}”</div>
        </div>
      ) : null}
      {frame >= supF ? (
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, alignSelf: 'flex-start', background: C.ink, color: C.surface, borderRadius: 999, padding: '10px 26px 10px 12px', fontSize: R ? 34 : 32, fontWeight: 780, transform: `scale(${0.85 + 0.15 * up})`, transformOrigin: 'left center' }}>
          <span style={{ width: 42, height: 42, borderRadius: '50%', background: C.lime, display: 'grid', placeItems: 'center' }}><Icon name="user" size={26} strokeWidth={2.6} /></span>{scene.supervisor.text}
        </div>
      ) : null}
      {scene.hold && frame >= holdF ? (
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, background: '#FFF4E0', border: '3px solid #E9A23B', borderRadius: 16, padding: '8px 20px 8px 10px', fontSize: R ? 30 : 28, fontWeight: 760, transform: `scale(${0.85 + 0.15 * hp})`, transformOrigin: 'left center' }}>
          <Icon name="eye" size={30} strokeWidth={2.4} />{scene.hold.text}
        </div>
      ) : null}
      {scene.sop && frame >= sopF ? (
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, alignSelf: 'flex-start', background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 16, padding: '8px 20px 8px 10px', fontSize: R ? 32 : 30, fontWeight: 800, transform: `scale(${0.85 + 0.15 * op})`, transformOrigin: 'left center' }}>
          <Icon name="store" size={30} strokeWidth={2.4} />{scene.sop.text}
        </div>
      ) : null}
    </div>
  );
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 22 : 50, alignItems: R ? 'stretch' : 'center' }}>
      <div style={{ flex: 1 }}>{never}</div>
      <div style={{ flex: 1.1 }}>{right}</div>
    </div>
  );
};

// ---------- posterrecap: a printed counter poster pinned up, items appear

export const PosterRecap: React.FC<{ scene: Extract<Scene, { type: 'posterrecap' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const k = pop(0, 'soft');
  const cf = scene.checks.map((c, i) => cue(c, 20 + i * 20));
  const rf = scene.rules.map((c, i) => cue(c, 90 + i * 20));
  const W = R ? 880 : 1180;
  return (
    <div style={{ width: '100%', display: 'flex', justifyContent: 'center', fontFamily: FONT, color: C.ink }}>
      <div style={{ position: 'relative', width: W, background: '#FFFDF7', border: `2px solid ${C.borderStrong}`, borderRadius: 10, padding: R ? '40px 34px 30px' : '40px 46px 32px', boxShadow: '0 40px 80px -46px rgba(21,23,28,0.55)', transform: `rotate(${(1 - k) * -3 - 0.6}deg) translateY(${(1 - k) * 40}px)`, opacity: Math.min(1, k * 1.5) }}>
        {[[-1, -1], [1, -1]].map(([sx], i) => <div key={i} style={{ position: 'absolute', top: -14, [sx < 0 ? 'left' : 'right']: 40, width: 90, height: 30, background: 'rgba(197,248,42,0.75)', transform: `rotate(${sx * 6}deg)` }} />)}
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', borderBottom: `4px solid ${C.ink}`, paddingBottom: 12 }}>
          <span style={{ fontSize: R ? 44 : 52, fontWeight: 850, letterSpacing: '-0.03em' }}>{scene.title}</span>
          <span style={{ fontSize: R ? 20 : 22, fontWeight: 760, letterSpacing: '0.1em', color: C.muted }}>{scene.tag}</span>
        </div>
        <div style={{ display: 'flex', gap: R ? 12 : 20, marginTop: 20 }}>
          {scene.checks.map((c, i) => {
            const on = frame >= cf[i], p = on ? pop(cf[i], 'pop') : 0;
            return (
              <div key={i} style={{ flex: 1, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10, background: on ? C.lime : C.sunken, border: `3px solid ${on ? C.ink : C.border}`, borderRadius: 20, padding: R ? '26px 8px' : '18px 12px', transform: `scale(${0.88 + 0.12 * p})`, opacity: on ? 1 : 0.45 }}>
                <CheckIcon kind={c.kind} size={R ? 84 : 72} />
                <span style={{ fontSize: R ? 36 : 36, fontWeight: 840, textAlign: 'center' }}>{c.text}</span>
              </div>
            );
          })}
        </div>
        <div style={{ marginTop: 22, display: 'flex', flexDirection: 'column', gap: R ? 10 : 12 }}>
          <span style={{ fontSize: R ? 22 : 24, fontWeight: 780, letterSpacing: '0.08em', color: C.muted }}>{scene.rulesTitle.toUpperCase()}</span>
          {scene.rules.map((r, i) => {
            const on = frame >= rf[i], p = on ? pop(rf[i], 'snappy') : 0;
            return (
              <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 14, fontSize: R ? 40 : 38, fontWeight: 800, opacity: on ? 1 : 0.25, transform: `translateX(${(1 - p) * 20}px)` }}>
                <Tick size={R ? 42 : 46} on={p} />{r.text}
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
};
