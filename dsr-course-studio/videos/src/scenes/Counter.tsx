import React from 'react';
import { Easing, interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import type { Scene } from '../types';

// Billing-counter devices (course 4): an overhead counter map, the float
// count, the POS login screen, the receipt printer, the payment devices and
// the hanging OPEN sign.

export const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
export const RED = '#E5484D';
type Cue = { at?: string; delay?: number } | undefined;

export function useCue() {
  const { frame, fps, at } = useScene();
  const cue = (c: Cue, fb = Infinity) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const pop = (f: number, cfg: keyof typeof SPRING = 'pop') => spring({ frame: Number.isFinite(f) ? frame - f : -1, fps, config: SPRING[cfg] });
  return { frame, fps, cue, pop };
}

export const Tick: React.FC<{ size: number; on: number }> = ({ size, on }) => (
  <span style={{ width: size, height: size, borderRadius: '50%', flexShrink: 0, display: 'grid', placeItems: 'center', background: on > 0.01 ? C.lime : 'transparent', border: `3px solid ${on > 0.01 ? C.ink : C.borderStrong}`, transform: `scale(${0.8 + 0.2 * Math.min(1, on)})` }}>
    <svg width={size * 0.6} height={size * 0.6} viewBox="0 0 24 24"><path d="M4 12.5 L10 18 L20 6" fill="none" stroke={C.ink} strokeWidth={3.4} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={30} strokeDashoffset={30 * (1 - Math.min(1, on))} /></svg>
  </span>
);

export const Kicker: React.FC<{ text: string; p: number; size?: number }> = ({ text, p, size = 32 }) => (
  <div style={{ alignSelf: 'flex-start', fontFamily: FONT, fontSize: size, fontWeight: 650, background: C.ink, color: C.surface, borderRadius: 999, padding: '10px 26px', opacity: p, transform: `translateX(${(1 - p) * -24}px)` }}>{text}</div>
);

// ---------- countertop: overhead map with numbered pins

const ZONES = {
  drawer: { x: 46, y: 46, w: 388, h: 466 },
  pos: { x: 458, y: 46, w: 316, h: 262 },
  printer: { x: 796, y: 46, w: 172, h: 262 },
  payment: { x: 458, y: 332, w: 510, h: 180 },
} as const;

const CounterMap: React.FC<{ lit: Record<string, number> }> = ({ lit }) => (
  <svg viewBox="0 0 1000 560" style={{ width: '100%', height: '100%', display: 'block' }}>
    <rect x={14} y={14} width={972} height={532} rx={30} fill="#ECE7DD" stroke="#CFC6B5" strokeWidth={4} />
    <text x={500} y={536} textAnchor="middle" fontFamily={FONT} fontSize={18} fontWeight={700} letterSpacing={3} fill={C.mutedSoft}>CUSTOMER KI TARAF</text>
    {/* cash tray, open */}
    <rect x={70} y={70} width={340} height={230} rx={16} fill="#3A3D45" />
    {['#E9B949', '#A99BD3', '#7CC4D6', '#C9D46A', '#B07D56'].map((c, i) => (
      <g key={i}>
        <rect x={84 + i * 64} y={84} width={56} height={120} rx={8} fill="#2B2E35" />
        <rect x={90 + i * 64} y={96} width={44} height={96} rx={4} fill={c} />
        <rect x={84 + i * 64} y={150} width={56} height={8} rx={3} fill="#9A9CA3" />
      </g>
    ))}
    {[0, 1, 2, 3].map((i) => (
      <g key={i}>
        <circle cx={112 + i * 80} cy={252} r={30} fill="#2B2E35" />
        <circle cx={112 + i * 80} cy={252} r={20} fill={i % 2 ? '#C9B27A' : '#C9CBD1'} />
      </g>
    ))}
    {/* float sheet on a clipboard */}
    <rect x={92} y={330} width={296} height={176} rx={12} fill="#C9B79A" />
    <rect x={106} y={352} width={268} height={144} rx={4} fill={C.surface} />
    <rect x={200} y={322} width={80} height={22} rx={6} fill="#9A9CA3" />
    {[0, 1, 2, 3, 4].map((i) => <rect key={i} x={120} y={372 + i * 22} width={i === 4 ? 120 : 220} height={7} rx={3} fill={i === 4 ? C.inkSoft : C.borderStrong} />)}
    {/* POS: monitor (top-down) and keyboard */}
    <rect x={500} y={74} width={232} height={30} rx={10} fill={C.ink} />
    <rect x={590} y={104} width={52} height={26} rx={6} fill="#9A9CA3" />
    <rect x={480} y={156} width={272} height={118} rx={14} fill="#D6D6CF" stroke="#B9BBC2" strokeWidth={3} />
    {Array.from({ length: 4 }, (_, r) => Array.from({ length: 10 }, (_, c) => <rect key={`${r}${c}`} x={494 + c * 25.5} y={170 + r * 24} width={20} height={18} rx={4} fill={C.surface} />))}
    {/* receipt printer (top view) with a paper tongue */}
    <rect x={846} y={56} width={72} height={46} fill={C.surface} stroke={C.borderStrong} strokeWidth={2} />
    <rect x={814} y={96} width={136} height={170} rx={20} fill="#2F3238" />
    <rect x={836} y={100} width={92} height={8} rx={3} fill="#15171C" />
    <circle cx={924} cy={240} r={7} fill={C.lime} />
    {/* payment: card machine, QR plate, soundbox */}
    <rect x={486} y={350} width={96} height={156} rx={18} fill="#3A3D45" />
    <rect x={498} y={362} width={72} height={48} rx={6} fill="#9DB4CF" />
    {Array.from({ length: 4 }, (_, r) => Array.from({ length: 3 }, (_, c) => <rect key={`${r}${c}`} x={503 + c * 22} y={420 + r * 20} width={16} height={13} rx={3} fill="#D6D6CF" />))}
    <rect x={620} y={352} width={150} height={150} rx={10} fill={C.surface} stroke={C.ink} strokeWidth={4} />
    {Array.from({ length: 7 }, (_, r) => Array.from({ length: 7 }, (_, c) => ((r * 5 + c * 3) % 7 < 4 || (r < 2 && c < 2) || (r > 4 && c < 2) || (r < 2 && c > 4) ? <rect key={`${r}${c}`} x={634 + c * 17.5} y={366 + r * 17.5} width={15} height={15} fill={C.ink} /> : null)))}
    <circle cx={880} cy={428} r={58} fill="#3A3D45" />
    {Array.from({ length: 5 }, (_, r) => Array.from({ length: 5 }, (_, c) => ((r - 2) ** 2 + (c - 2) ** 2 <= 5 ? <circle key={`${r}${c}`} cx={852 + c * 14} cy={400 + r * 14} r={4} fill="#8E9098" /> : null)))}
    <circle cx={920} cy={386} r={6} fill={C.lime} />
    {/* zone rings */}
    {(Object.keys(ZONES) as (keyof typeof ZONES)[]).map((k) => {
      const z = ZONES[k], p = lit[k] ?? 0;
      return p > 0 ? <rect key={k} x={z.x} y={z.y} width={z.w} height={z.h} rx={20} fill="rgba(197,248,42,0.16)" stroke={C.ink} strokeWidth={5} strokeDasharray="16 10" opacity={Math.min(1, p)} /> : null;
    })}
  </svg>
);

export const CounterTop: React.FC<{ scene: Extract<Scene, { type: 'countertop' }> }> = ({ scene }) => {
  const { frame, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const fs = scene.zones.map((z, i) => cue(z, 40 + i * 30));
  const lit: Record<string, number> = {};
  scene.zones.forEach((z, i) => { lit[z.zone] = pop(fs[i], 'snappy'); });
  const k = pop(4, 'snappy');
  const mapW = R ? 940 : 980, mapH = mapW * 0.56;
  const pins = scene.zones.map((z, i) => {
    const zb = ZONES[z.zone], p = pop(fs[i]);
    if (frame < fs[i]) return null;
    const s = mapW / 1000;
    return (
      <div key={i} style={{ position: 'absolute', left: (zb.x + zb.w - 18) * s - 34, top: (zb.y + 18) * s - 34 - (1 - p) * 60, width: 68, height: 68, borderRadius: '50%', background: C.ink, color: C.lime, display: 'grid', placeItems: 'center', fontFamily: FONT, fontWeight: 820, fontSize: 38, border: `4px solid ${C.lime}`, opacity: Math.min(1, p * 2), boxShadow: '0 12px 24px -12px rgba(21,23,28,0.6)' }}>{i + 1}</div>
    );
  });
  const rows = scene.zones.map((z, i) => {
    const p = pop(fs[i], 'snappy');
    const on = frame >= fs[i];
    return (
      <div key={i} style={{ display: 'flex', alignItems: 'center', gap: R ? 16 : 22, background: on ? C.surface : 'transparent', border: `2px solid ${on ? C.borderStrong : C.border}`, borderRadius: 22, padding: R ? '16px 18px' : '18px 24px', opacity: on ? 1 : 0.35, transform: `translateX(${on ? (1 - p) * 30 : 0}px)` }}>
        <span style={{ width: R ? 58 : 64, height: R ? 58 : 64, borderRadius: '50%', background: on ? C.lime : C.sunken, border: `3px solid ${on ? C.ink : C.borderStrong}`, display: 'grid', placeItems: 'center', fontSize: R ? 32 : 36, fontWeight: 820, flexShrink: 0 }}>{i + 1}</span>
        <div>
          <div style={{ fontSize: R ? 36 : 42, fontWeight: 780, letterSpacing: '-0.025em', lineHeight: 1.05 }}>{z.label}</div>
          {z.sub ? <div style={{ fontSize: R ? 24 : 27, fontWeight: 620, color: C.muted, marginTop: 4 }}>{z.sub}</div> : null}
        </div>
      </div>
    );
  });
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: R ? 'stretch' : 'center', gap: R ? 24 : 40 }}>
      {R && scene.title ? <Kicker text={scene.title} p={k} size={34} /> : null}
      <div style={{ position: 'relative', width: mapW, height: mapH, flexShrink: 0 }}>
        <CounterMap lit={lit} />
        {pins}
      </div>
      <div style={{ flex: 1, display: R ? 'grid' : 'flex', gridTemplateColumns: '1fr 1fr', flexDirection: 'column', gap: R ? 14 : 16 }}>
        {!R && scene.title ? <Kicker text={scene.title} p={k} /> : null}
        {rows}
      </div>
    </div>
  );
};

// ---------- drawer: the float count

const NOTE: Record<string, string> = { '₹500': '#B9B4A7', '₹200': '#E9B949', '₹100': '#A99BD3', '₹50': '#7CC4D6', '₹20': '#C9D46A', '₹10': '#B07D56' };
const inr = (n: number) => `₹${n.toLocaleString('en-IN')}`;

export const Drawer: React.FC<{ scene: Extract<Scene, { type: 'drawer' }> }> = ({ scene }) => {
  const { frame, fps, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const slotF = scene.slots.map((s, i) => cue(s, 30 + i * 14));
  const smallF = cue(scene.small), shortF = cue(scene.short), fixF = cue(scene.fix), signF = cue(scene.sign), defF = cue(scene.def);
  const fixed = frame >= fixF;
  const shown = (i: number) => (scene.short && scene.short.slot === i && !fixed ? scene.slots[i].count - 1 : scene.slots[i].count);
  const total = scene.slots.reduce((a, s, i) => a + (frame >= slotF[i] ? shown(i) * s.value : 0), 0);
  const allIn = slotF.every((f) => frame >= f + 10);
  const shortOn = frame >= shortF && !fixed;
  const notes = scene.slots.map((s, i) => ({ s, i })).filter((x) => !x.s.coin);
  const coins = scene.slots.map((s, i) => ({ s, i })).filter((x) => x.s.coin);
  const smallP = pop(smallF, 'snappy');
  const k = pop(2, 'snappy');
  const VBW = 880, VBH = 540;
  const cw = (VBW - 40 - (notes.length - 1) * 14) / notes.length;

  const tray = (
    <svg viewBox={`0 0 ${VBW} ${VBH}`} style={{ width: '100%', height: '100%', display: 'block' }}>
      <rect x={6} y={6} width={VBW - 12} height={VBH - 12} rx={28} fill="#3A3D45" />
      {notes.map(({ s, i }, j) => {
        const x = 20 + j * (cw + 14), y = 24, h = 300;
        const p = interpolate(frame - slotF[i], [0, 14], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
        const n = shown(i);
        const bad = shortOn && scene.short?.slot === i;
        const ring = (s.small && frame >= smallF) || (fixed && scene.short?.slot === i && frame < fixF + 40);
        const extra = fixed && scene.short?.slot === i ? interpolate(frame - fixF, [0, 14], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) }) : 0;
        return (
          <g key={i}>
            <rect x={x} y={y} width={cw} height={h} rx={12} fill="#2B2E35" />
            {p > 0 ? Array.from({ length: Math.min(n, 6) }, (_, q) => (
              <rect key={q} x={x + 10 + q * 2} y={y + 16 + q * 3 - (1 - p) * 260} width={cw - 26} height={h - 60} rx={6} fill={NOTE[s.d] ?? '#C9CBD1'} stroke="rgba(21,23,28,0.25)" strokeWidth={2} opacity={p} />
            )) : null}
            {extra > 0 && extra < 1 ? <rect x={x + 22} y={y + 30 - (1 - extra) * 260} width={cw - 26} height={h - 60} rx={6} fill={NOTE[s.d]} stroke="rgba(21,23,28,0.25)" strokeWidth={2} /> : null}
            {p > 0 ? <text x={x + cw / 2} y={y + 72} textAnchor="middle" fontFamily={FONT} fontWeight={820} fontSize={34} fill={C.ink} opacity={p}>{s.d}</text> : null}
            <rect x={x} y={y + 196} width={cw} height={12} rx={4} fill="#9A9CA3" />
            {p > 0 ? (
              <g opacity={p}>
                <rect x={x + cw / 2 - 46} y={y + h - 64} width={92} height={46} rx={23} fill={bad ? RED : C.surface} />
                <text x={x + cw / 2} y={y + h - 31} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={28} fill={bad ? C.surface : C.ink}>×{n}</text>
              </g>
            ) : null}
            {bad ? <rect x={x - 6} y={y - 6} width={cw + 12} height={h + 12} rx={16} fill="none" stroke={RED} strokeWidth={7} /> : null}
            {ring ? <rect x={x - 6} y={y - 6} width={cw + 12} height={h + 12} rx={16} fill="none" stroke={C.lime} strokeWidth={7} opacity={s.small ? smallP : 1} /> : null}
          </g>
        );
      })}
      {coins.map(({ s, i }, j) => {
        const cx = 100 + j * 175, cy = 430;
        const p = pop(slotF[i]);
        return (
          <g key={i}>
            <circle cx={cx} cy={cy} r={74} fill="#2B2E35" />
            {frame >= slotF[i] ? (
              <g transform={`translate(${cx} ${cy}) scale(${0.6 + 0.4 * Math.min(1, p)})`}>
                {[0, 1, 2].map((q) => <circle key={q} cx={-8 + q * 8} cy={-q * 6} r={50} fill={s.d === '₹5' ? '#C9B27A' : '#C9CBD1'} stroke="rgba(21,23,28,0.3)" strokeWidth={2} />)}
                <text x={8} y={-2} textAnchor="middle" fontFamily={FONT} fontWeight={820} fontSize={30} fill={C.ink}>{s.d}</text>
                <text x={8} y={30} textAnchor="middle" fontFamily={FONT} fontWeight={760} fontSize={24} fill={C.inkSoft}>×{s.count}</text>
              </g>
            ) : null}
            {s.small && frame >= smallF ? <circle cx={cx} cy={cy} r={80} fill="none" stroke={C.lime} strokeWidth={7} opacity={smallP} /> : null}
          </g>
        );
      })}
      {scene.small && frame >= smallF ? (
        <g opacity={smallP} transform={`translate(${VBW - 160} 430)`}>
          <rect x={-130} y={-36} width={260} height={72} rx={36} fill={C.lime} />
          <text x={0} y={-4} textAnchor="middle" fontFamily={FONT} fontWeight={780} fontSize={25} fill={C.ink}>{scene.small.text.split(' + ')[0]}</text>
          <text x={0} y={24} textAnchor="middle" fontFamily={FONT} fontWeight={780} fontSize={25} fill={C.ink}>{scene.small.text.includes(' + ') ? `+ ${scene.small.text.split(' + ')[1]}` : ''}</text>
        </g>
      ) : null}
    </svg>
  );

  const sp = pop(shortF), fp = pop(fixF), sg = interpolate(frame - signF, [0, 24], [0, 1], clamp);
  const scribble = (w: number, p: number, seed: number) => (
    <svg width={w} height={40} viewBox={`0 0 ${w} 40`}><path d={`M6 26 C ${w * 0.15} ${4 + seed} ${w * 0.22} 38 ${w * 0.32} 18 S ${w * 0.5} ${8 + seed} ${w * 0.58} 26 S ${w * 0.78} 10 ${w - 8} 20`} fill="none" stroke="#2F4FA8" strokeWidth={3.4} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} /></svg>
  );
  const totalRow = (
    <div style={{ display: 'flex', alignItems: 'center', gap: 16, padding: R ? '12px 0' : '14px 0', borderTop: `3px solid ${C.ink}` }}>
      <span style={{ fontSize: R ? 30 : 30, fontWeight: 760, flex: 1 }}>Total <span style={{ color: C.muted, fontWeight: 620, fontSize: R ? 24 : 24 }}>/ sheet {inr(scene.expected)}</span></span>
      {shortOn ? <span style={{ background: RED, color: C.surface, borderRadius: 999, padding: '6px 16px', fontSize: R ? 24 : 24, fontWeight: 780, transform: `scale(${0.7 + 0.3 * sp})` }}>{scene.short?.text}</span> : null}
      {fixed && total === scene.expected ? <Tick size={R ? 40 : 42} on={fp} /> : null}
      <span style={{ fontSize: R ? 40 : 42, fontWeight: 820, letterSpacing: '-0.02em', color: shortOn ? RED : C.ink, minWidth: R ? 150 : 160, textAlign: 'right' }}>{inr(total)}</span>
    </div>
  );
  const signRow = scene.sign ? (
    <div style={{ display: 'flex', gap: 18, marginTop: R ? 8 : 10, opacity: frame >= signF - 30 ? 1 : 0.3 }}>
      {scene.sign.names.map((n, j) => (
        <div key={j} style={{ flex: 1, borderBottom: `2px solid ${C.inkSoft}`, paddingBottom: 2 }}>
          <div style={{ height: 40 }}>{frame >= signF ? scribble(R ? 200 : 220, Math.min(1, sg * 2 - j), j * 6) : null}</div>
          <div style={{ fontSize: R ? 21 : 21, fontWeight: 700, color: C.muted, letterSpacing: '0.04em' }}>{scene.sign!.roles[j].toUpperCase()} · {n}</div>
        </div>
      ))}
    </div>
  ) : null;
  const fixNote = scene.fix && fixed ? (
    <div style={{ fontSize: R ? 24 : 24, fontWeight: 700, color: C.inkSoft, marginTop: 6, opacity: fp }}>✓ {scene.fix.text}</div>
  ) : null;

  const sheet = (
    <div style={{ background: '#FFFDF7', border: `2px solid ${C.borderStrong}`, borderRadius: 18, padding: R ? '18px 26px 16px' : '22px 30px 18px', boxShadow: '0 30px 60px -40px rgba(21,23,28,0.5)', display: 'flex', flexDirection: 'column' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', fontSize: R ? 22 : 22, fontWeight: 760, letterSpacing: '0.12em', color: C.muted, paddingBottom: 8 }}>
        <span>FLOAT SHEET</span><span>COUNTER 02</span>
      </div>
      {!R ? scene.slots.map((s, i) => {
        const on = frame >= slotF[i];
        const bad = shortOn && scene.short?.slot === i;
        return (
          <div key={i} style={{ display: 'flex', alignItems: 'baseline', fontSize: 26, fontWeight: 680, padding: '4px 8px', borderRadius: 8, borderBottom: `1.5px dashed ${C.borderStrong}`, opacity: on ? 1 : 0.3, background: bad ? 'rgba(229,72,77,0.12)' : 'transparent', color: bad ? RED : C.ink }}>
            <span style={{ width: 80 }}>{s.d}</span>
            <span style={{ flex: 1, color: bad ? RED : C.muted }}>× {on ? shown(i) : '–'}</span>
            <span style={{ fontWeight: 760 }}>{on ? inr(shown(i) * s.value) : ''}</span>
          </div>
        );
      }) : null}
      {totalRow}
      {fixNote}
      {signRow}
    </div>
  );

  const head = (
    <div style={{ display: 'flex', alignItems: 'center', gap: 20, flexWrap: 'wrap' }}>
      <span style={{ fontSize: R ? 60 : 64, fontWeight: 800, letterSpacing: '-0.04em', opacity: k }}>{scene.title}</span>
      {scene.badge ? <span style={{ background: C.sunken, borderRadius: 999, padding: '8px 20px', fontSize: R ? 28 : 28, fontWeight: 680, opacity: k }}>{scene.badge}</span> : null}
      {scene.def && !R && frame >= defF ? <span style={{ fontSize: 32, fontWeight: 650, color: C.inkSoft, opacity: interpolate(frame - defF, [0, 12], [0, 1], clamp) }}>= {scene.def.text}</span> : null}
    </div>
  );

  return R ? (
    <div style={{ width: 940, fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: 18 }}>
      {head}
      <div style={{ width: 940, height: 940 * (VBH / VBW) }}>{tray}</div>
      {allIn || frame >= shortF ? sheet : <div style={{ height: 1 }} />}
    </div>
  ) : (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', gap: 18 }}>
      {head}
      <div style={{ display: 'flex', gap: 36, alignItems: 'flex-start' }}>
        <div style={{ width: 920, height: 920 * (VBH / VBW), flexShrink: 0 }}>{tray}</div>
        <div style={{ flex: 1 }}>{sheet}</div>
      </div>
    </div>
  );
};

// ---------- posscreen: own-ID login

export const PosScreen: React.FC<{ scene: Extract<Scene, { type: 'posscreen' }> }> = ({ scene }) => {
  const { frame, fps, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const loginF = cue(scene.login, 60), homeF = cue(scene.home, 140), wrongF = cue(scene.wrong), tagF = cue(scene.tag);
  const typeEnd = Math.max(20, loginF - 16);
  const chars = Math.floor(interpolate(frame, [8, Math.min(typeEnd, 8 + scene.user.length * 3)], [0, scene.user.length], clamp));
  const dots = Math.floor(interpolate(frame, [typeEnd - 10, typeEnd], [0, 6], clamp));
  const press = frame >= loginF && frame < loginF + 8;
  const home = frame >= homeF;
  const hp = interpolate(frame - homeF, [0, 12], [0, 1], clamp);
  const W = R ? 940 : 1020, H = R ? 560 : 600;
  const sc = R ? 0.9 : 1;
  const screen = (
    <div style={{ width: W, flexShrink: 0 }}>
      <div style={{ width: W, height: H, background: C.ink, borderRadius: 28, padding: 18, boxShadow: '0 40px 70px -40px rgba(21,23,28,0.6)' }}>
        <div style={{ position: 'relative', width: '100%', height: '100%', background: '#1F2633', borderRadius: 14, overflow: 'hidden', color: C.surface }}>
          <div style={{ height: 64 * sc, display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 26px', background: '#2B3445', fontSize: 28 * sc, fontWeight: 720 }}>
            <span style={{ display: 'flex', alignItems: 'center', gap: 12 }}><span style={{ width: 26, height: 26, borderRadius: 7, background: C.lime }} />POS</span>
            <span style={{ color: '#B9C3D3' }}>{scene.counter}</span>
          </div>
          {!home || hp < 1 ? (
            <div style={{ position: 'absolute', left: '50%', top: '55%', transform: `translate(-50%, -50%) scale(${sc})`, width: 560, background: C.surface, color: C.ink, borderRadius: 20, padding: '30px 34px', opacity: 1 - hp }}>
              <div style={{ fontSize: 34, fontWeight: 790, marginBottom: 18 }}>Cashier login</div>
              <div style={{ fontSize: 20, fontWeight: 720, color: C.muted, letterSpacing: '0.08em' }}>CASHIER ID</div>
              <div style={{ border: `3px solid ${frame < typeEnd ? C.ink : C.borderStrong}`, borderRadius: 12, padding: '10px 16px', fontSize: 32, fontWeight: 760, marginTop: 6, minHeight: 58, letterSpacing: '0.04em' }}>
                {scene.user.slice(0, chars)}{frame < typeEnd && Math.floor(frame / 8) % 2 ? '|' : ''}
              </div>
              <div style={{ fontSize: 20, fontWeight: 720, color: C.muted, letterSpacing: '0.08em', marginTop: 16 }}>PASSWORD</div>
              <div style={{ border: `3px solid ${C.borderStrong}`, borderRadius: 12, padding: '10px 16px', fontSize: 32, fontWeight: 800, marginTop: 6, minHeight: 58, letterSpacing: '0.2em' }}>{'•'.repeat(dots)}</div>
              <div style={{ marginTop: 22, background: C.lime, border: `3px solid ${C.ink}`, borderRadius: 14, padding: '12px 0', textAlign: 'center', fontSize: 30, fontWeight: 800, transform: `scale(${press ? 0.95 : 1})` }}>
                {frame >= loginF + 8 ? 'Shift open…' : 'Login'}
              </div>
            </div>
          ) : null}
          {home ? (
            <div style={{ position: 'absolute', left: 0, right: 0, top: 64 * sc, bottom: 0, padding: R ? '22px 34px' : '28px 44px', opacity: hp }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 16, marginBottom: R ? 14 : 20 }}>
                <span style={{ background: C.lime, color: C.ink, borderRadius: 999, padding: '6px 18px', fontSize: 26 * sc, fontWeight: 800 }}>Shift open</span>
                <span style={{ fontSize: 26 * sc, fontWeight: 650, color: '#B9C3D3' }}>Ready to bill</span>
              </div>
              {scene.home.rows.map((r, i) => {
                const f = cue(r, homeF + 10 + i * 20);
                const p = pop(f, 'snappy');
                return (
                  <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 18, padding: R ? '12px 0' : '14px 0', borderBottom: '2px solid rgba(255,255,255,0.12)', opacity: frame >= f ? 1 : 0.35 }}>
                    <span style={{ width: R ? 170 : 190, fontSize: 26 * sc, fontWeight: 700, color: '#B9C3D3', letterSpacing: '0.04em' }}>{r.k}</span>
                    <span style={{ flex: 1, fontSize: 38 * sc, fontWeight: 760 }}>{r.v}</span>
                    {frame >= f ? <Tick size={R ? 42 : 46} on={p} /> : null}
                  </div>
                );
              })}
            </div>
          ) : null}
        </div>
      </div>
      {!R ? <div style={{ width: 120, height: 34, background: '#9A9CA3', margin: '0 auto', borderRadius: '0 0 12px 12px' }} /> : null}
    </div>
  );
  const wp = pop(wrongF), tp = pop(tagF);
  const strike = interpolate(frame - wrongF, [10, 22], [0, 1], clamp);
  const wrong = scene.wrong && frame >= wrongF ? (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-start', gap: 14, opacity: Math.min(1, wp * 2), transform: `scale(${0.8 + 0.2 * wp})` }}>
      <div style={{ position: 'relative', background: '#F4E27E', borderRadius: 6, padding: R ? '18px 26px' : '22px 30px', transform: 'rotate(-3deg)', boxShadow: '0 20px 30px -20px rgba(21,23,28,0.5)' }}>
        <div style={{ fontSize: R ? 22 : 24, fontWeight: 720, color: C.inkSoft, letterSpacing: '0.06em' }}>CASHIER ID</div>
        <div style={{ position: 'relative', fontSize: R ? 44 : 50, fontWeight: 820, letterSpacing: '0.02em' }}>
          {scene.wrong.text}
          <div style={{ position: 'absolute', left: -6, top: '52%', height: 7, width: `${strike * 106}%`, background: RED, borderRadius: 4, transform: 'rotate(-4deg)' }} />
        </div>
      </div>
      <div style={{ display: 'flex', alignItems: 'center', gap: 12, fontSize: R ? 30 : 34, fontWeight: 760, color: RED }}>
        <span style={{ width: 40, height: 40, borderRadius: '50%', background: RED, color: C.surface, display: 'grid', placeItems: 'center', fontSize: 28, fontWeight: 850 }}>✕</span>
        {scene.wrong.note}
      </div>
    </div>
  ) : null;
  const tag = scene.tag && frame >= tagF ? (
    <div style={{ display: 'flex', alignItems: 'center', gap: 18, background: C.ink, color: C.surface, borderRadius: 22, padding: R ? '16px 22px' : '18px 26px', opacity: Math.min(1, tp * 2), transform: `translateY(${(1 - tp) * 20}px)` }}>
      <div style={{ width: R ? 92 : 100, background: C.surface, color: C.ink, borderRadius: 6, padding: '10px 8px 8px', fontSize: 13, fontWeight: 700, lineHeight: 1.3, flexShrink: 0 }}>
        <div style={{ height: 6, background: C.borderStrong, borderRadius: 3, marginBottom: 6 }} />
        <div style={{ height: 6, width: '70%', background: C.borderStrong, borderRadius: 3, marginBottom: 8 }} />
        <div style={{ background: C.lime, borderRadius: 3, padding: '2px 4px' }}>Cashier: {scene.user.split('-')[0].charAt(0) + scene.user.split('-')[0].slice(1).toLowerCase()}</div>
      </div>
      <span style={{ fontSize: R ? 32 : 34, fontWeight: 760, lineHeight: 1.15 }}>{scene.tag.text}</span>
    </div>
  ) : null;
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: R ? 'column' : 'row', alignItems: R ? 'stretch' : 'center', gap: R ? 30 : 50 }}>
      {screen}
      <div style={{ flex: 1, display: 'flex', flexDirection: 'column', gap: R ? 22 : 40, minHeight: R ? 300 : undefined }}>
        {wrong}
        {tag}
      </div>
    </div>
  );
};

// ---------- printer: roll, stripe, swap, test print, spare

export const Printer: React.FC<{ scene: Extract<Scene, { type: 'printer' }> }> = ({ scene }) => {
  const { frame, fps, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const checkF = cue(scene.check, 20), lowF = cue(scene.low, 60), swapF = cue(scene.swap, 120), testF = cue(scene.test, 160), spareF = cue(scene.spare);
  const swapP = interpolate(frame - swapF, [0, 20], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const d = interpolate(frame, [checkF, checkF + 30], [70, 44], clamp) * (1 - swapP) + 150 * swapP;
  const lowOn = frame >= lowF && frame < swapF + 6;
  const tail = lowOn ? interpolate(frame - lowF, [0, 16], [0, 70], clamp) : 0;
  const printH = interpolate(frame - testF, [0, 50], [0, 210], clamp);
  const lp = pop(lowF), sw = pop(swapF), tp = pop(testF + 50), spp = pop(spareF, 'soft');
  const ring = frame >= checkF && frame < swapF ? pop(checkF, 'snappy') : 0;
  const VX = 150, VW = 820, VH = 660;
  const cy = 330; // roll centre inside the lid window
  const roll = (x: number, w: number, dia: number, y = cy) => (
    <g>
      <rect x={x} y={y - dia / 2} width={w} height={dia} fill="#FBFAF6" stroke="#CFC6B5" strokeWidth={2} />
      {dia > 60 ? [0.3, 0.6].map((q) => <line key={q} x1={x} y1={y - dia / 2 + dia * q} x2={x + w} y2={y - dia / 2 + dia * q} stroke="#ECE7DD" strokeWidth={2} />) : null}
      <ellipse cx={x} cy={y} rx={dia * 0.16} ry={dia / 2} fill="#F1EEE6" stroke="#CFC6B5" strokeWidth={2} />
      <ellipse cx={x} cy={y} rx={6} ry={Math.min(dia / 2 - 2, 20)} fill="#9A9CA3" />
      <ellipse cx={x + w} cy={y} rx={dia * 0.16} ry={dia / 2} fill="#F7F5EF" stroke="#CFC6B5" strokeWidth={2} />
      <ellipse cx={x + w} cy={y} rx={6} ry={Math.min(dia / 2 - 2, 20)} fill="#9A9CA3" />
      {dia < 60 ? <rect x={x} y={y - dia / 2} width={w} height={6} fill="#E86A8A" /> : null}
    </g>
  );
  const svg = (
    <svg viewBox={`${VX} 0 ${VW} ${VH}`} style={{ width: '100%', height: '100%', display: 'block' }}>
      <rect x={VX} y={600} width={VW} height={60} fill="#ECE7DD" />
      <rect x={VX} y={596} width={VW} height={6} fill="#CFC6B5" />
      {/* printed slip / tail rising from the slot */}
      {printH > 0 ? (
        <g>
          <rect x={300} y={232 - printH} width={300} height={printH + 4} fill={C.surface} stroke={C.borderStrong} strokeWidth={2} />
          {scene.test.lines.map((t, i) => {
            const y = 232 - printH + 40 + i * 44;
            return y < 222 ? <text key={i} x={450} y={y} textAnchor="middle" fontFamily="ui-monospace, Menlo, monospace" fontWeight={i === 0 ? 800 : 600} fontSize={i === 0 ? 30 : 26} fill={C.ink}>{t}</text> : null;
          })}
        </g>
      ) : null}
      {tail > 0 ? (
        <g>
          <rect x={300} y={232 - tail} width={300} height={tail + 4} fill={C.surface} stroke={C.borderStrong} strokeWidth={2} />
          <rect x={300} y={232 - tail} width={22} height={tail + 4} fill="#E86A8A" />
          <rect x={578} y={232 - tail} width={22} height={tail + 4} fill="#E86A8A" />
        </g>
      ) : null}
      {/* lid with a window onto the roll */}
      <rect x={230} y={224} width={440} height={200} rx={44} fill="#3A3D45" />
      <rect x={290} y={228} width={320} height={8} rx={4} fill="#15171C" />
      <rect x={268} y={252} width={364} height={156} rx={22} fill="#9DB4CF" opacity={0.28} />
      <g opacity={swapP > 0 && swapP < 1 ? 0.4 + 0.6 * Math.abs(swapP - 0.5) * 2 : 1}>{roll(300, 300, d)}</g>
      <rect x={268} y={252} width={364} height={156} rx={22} fill="none" stroke="#5A5C66" strokeWidth={4} />
      {/* body */}
      <rect x={210} y={410} width={480} height={192} rx={30} fill="#2F3238" />
      <rect x={250} y={440} width={150} height={16} rx={8} fill="#4A4D55" />
      <circle cx={630} cy={460} r={11} fill={C.lime} />
      <rect x={560} y={520} width={100} height={40} rx={12} fill="#4A4D55" />
      <text x={610} y={547} textAnchor="middle" fontFamily={FONT} fontWeight={760} fontSize={20} fill="#C9CBD1">FEED</text>
      {/* magnifier on the roll */}
      {ring > 0 ? (
        <g opacity={Math.min(1, ring)} transform={`translate(450 ${cy})`}>
          <circle r={118 * (0.8 + 0.2 * ring)} fill="none" stroke={C.ink} strokeWidth={8} />
          <line x1={84} y1={84} x2={140} y2={140} stroke={C.ink} strokeWidth={16} strokeLinecap="round" />
        </g>
      ) : null}
      {/* spare roll on the counter */}
      {frame >= spareF ? <g transform={`translate(${(1 - spp) * 260} 0)`} opacity={Math.min(1, spp * 2)}>{roll(760, 170, 120, 538)}</g> : null}
      {/* test print check stamp */}
      {frame >= testF + 50 ? (
        <g transform={`translate(660 ${120}) scale(${0.7 + 0.3 * tp})`} opacity={Math.min(1, tp * 2)}>
          <circle r={44} fill={C.lime} stroke={C.ink} strokeWidth={4} />
          <path d="M-18 2 L-5 15 L20 -12" fill="none" stroke={C.ink} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />
        </g>
      ) : null}
    </svg>
  );
  const steps: { text: string; f: number; tone?: 'red' }[] = [
    { text: 'Roll mein kaafi paper?', f: checkF },
    { text: scene.low.text, f: lowF, tone: 'red' },
    { text: scene.swap.text, f: swapF },
    { text: 'Test print: saaf', f: testF + 40 },
    ...(scene.spare ? [{ text: scene.spare.text, f: spareF }] : []),
  ];
  const list = steps.map((s, i) => {
    const on = frame >= s.f;
    const p = pop(s.f, 'snappy');
    const red = s.tone === 'red' && frame < swapF;
    return (
      <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 16, padding: R ? '10px 0' : '14px 0', borderBottom: `2px solid ${C.border}`, opacity: on ? 1 : 0.28, transform: `translateX(${on ? (1 - p) * 24 : 0}px)` }}>
        {red && on ? <span style={{ width: R ? 40 : 44, height: R ? 40 : 44, borderRadius: '50%', background: RED, color: C.surface, display: 'grid', placeItems: 'center', fontWeight: 850, fontSize: 26, flexShrink: 0 }}>!</span> : <Tick size={R ? 40 : 44} on={on ? p : 0} />}
        <span style={{ fontSize: R ? 30 : 34, fontWeight: 720, lineHeight: 1.15, color: red && on ? RED : C.ink }}>{s.text}</span>
      </div>
    );
  });
  return R ? (
    <div style={{ width: 940, fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10 }}>
      <div style={{ width: 800, height: 800 * (VH / VW) }}>{svg}</div>
      <div style={{ width: 940, display: 'flex', flexDirection: 'column' }}>{list}</div>
    </div>
  ) : (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', alignItems: 'center', gap: 60 }}>
      <div style={{ width: 790, height: 790 * (VH / VW), flexShrink: 0 }}>{svg}</div>
      <div style={{ flex: 1, display: 'flex', flexDirection: 'column' }}>{list}</div>
    </div>
  );
};

// ---------- devices: card machine, QR standee, soundbox

const DeviceArt: React.FC<{ kind: 'card' | 'qr' | 'soundbox'; on: number[]; frame: number; fps: number }> = ({ kind, on, frame, fps }) => {
  if (kind === 'card') {
    const lit = on[0] > 0, bat = on[1] ?? 0, net = on[2] ?? 0;
    return (
      <svg viewBox="0 0 240 240" style={{ width: '100%', height: '100%' }}>
        <rect x={62} y={8} width={116} height={224} rx={22} fill="#3A3D45" />
        <rect x={74} y={22} width={92} height={74} rx={8} fill={lit ? '#CFE0F2' : '#24262B'} />
        {lit ? (
          <g>
            <rect x={84} y={34} width={30} height={16} rx={3} fill="none" stroke={C.ink} strokeWidth={2.5} />
            <rect x={114} y={39} width={3} height={6} fill={C.ink} />
            <rect x={87} y={37} width={24 * Math.min(1, bat)} height={10} rx={2} fill={bat > 0 ? '#3AA35B' : C.ink} />
            {[0, 1, 2, 3].map((i) => <rect key={i} x={130 + i * 7} y={48 - i * 4} width={5} height={4 + i * 4} rx={1} fill={net > i / 4 ? C.ink : 'rgba(21,23,28,0.2)'} />)}
            <rect x={84} y={64} width={72} height={8} rx={3} fill="rgba(21,23,28,0.35)" />
            <rect x={84} y={78} width={46} height={8} rx={3} fill="rgba(21,23,28,0.25)" />
          </g>
        ) : null}
        {Array.from({ length: 4 }, (_, r) => Array.from({ length: 3 }, (_, c) => <rect key={`${r}${c}`} x={80 + c * 28} y={110 + r * 24} width={22} height={17} rx={4} fill={r === 3 ? ['#E5484D', '#E9B949', '#3AA35B'][c] : '#D6D6CF'} />))}
        <rect x={86} y={214} width={68} height={6} rx={3} fill="#15171C" />
      </svg>
    );
  }
  if (kind === 'qr') {
    const place = on[0] ?? 0, mine = on[1] ?? 0;
    return (
      <svg viewBox="0 0 240 240" style={{ width: '100%', height: '100%' }}>
        <ellipse cx={120} cy={226} rx={90} ry={10} fill="none" stroke={C.inkSoft} strokeWidth={3} strokeDasharray="8 6" opacity={0.6} />
        <g transform={`translate(0 ${(1 - Math.min(1, place)) * -26})`}>
          <path d="M44 226 L196 226 L184 210 L56 210 Z" fill="#9A9CA3" />
          <rect x={58} y={8} width={124} height={204} rx={10} fill={C.surface} stroke={C.ink} strokeWidth={4} />
          <rect x={58} y={8} width={124} height={32} rx={10} fill={C.ink} />
          <text x={120} y={32} textAnchor="middle" fontFamily={FONT} fontWeight={820} fontSize={20} fill={C.lime}>UPI</text>
          {Array.from({ length: 7 }, (_, r) => Array.from({ length: 7 }, (_, c) => ((r * 5 + c * 3) % 7 < 4 || (r < 2 && c < 2) || (r > 4 && c < 2) || (r < 2 && c > 4) ? <rect key={`${r}${c}`} x={74 + c * 13.4} y={52 + r * 13.4} width={11.6} height={11.6} fill={C.ink} /> : null)))}
          <rect x={70} y={160} width={100} height={36} rx={6} fill={mine > 0 ? C.lime : C.sunken} stroke={mine > 0 ? C.ink : 'none'} strokeWidth={2.5} />
          <text x={120} y={184} textAnchor="middle" fontFamily={FONT} fontWeight={780} fontSize={16} fill={C.ink}>{mine > 0 ? 'Aapka store ✓' : 'Store ka naam'}</text>
        </g>
      </svg>
    );
  }
  const lit = (on[0] ?? 0) > 0, loud = (on[1] ?? 0) > 0;
  const ph = (frame / fps) * 2.4;
  return (
    <svg viewBox="0 0 240 240" style={{ width: '100%', height: '100%' }}>
      <rect x={28} y={64} width={150} height={140} rx={34} fill="#3A3D45" />
      {Array.from({ length: 4 }, (_, r) => Array.from({ length: 5 }, (_, c) => <circle key={`${r}${c}`} cx={58 + c * 22} cy={96 + r * 22} r={5} fill="#8E9098" />))}
      <circle cx={156} cy={82} r={8} fill={lit ? C.lime : '#24262B'} />
      {loud ? [0, 1, 2].map((i) => {
        const a = 0.35 + 0.65 * Math.max(0, Math.sin(ph - i * 0.9));
        return <path key={i} d={`M${192 + i * 14} ${110 - 16 - i * 10} Q ${206 + i * 18} 134 ${192 + i * 14} ${158 + 16 + i * 10}`} fill="none" stroke={C.ink} strokeWidth={6} strokeLinecap="round" opacity={a} />;
      }) : null}
    </svg>
  );
};

export const Devices: React.FC<{ scene: Extract<Scene, { type: 'devices' }> }> = ({ scene }) => {
  const { frame, fps, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const fsAll = scene.items.map((it, i) => it.checks.map((c, j) => cue(c, 20 + i * 60 + j * 16)));
  const first = fsAll.map((fs) => fs[0]);
  const activeIdx = first.reduce((a, f, i) => (frame >= f ? i : a), -1);
  return (
    <div style={{ width: '100%', fontFamily: FONT, color: C.ink, display: 'flex', flexDirection: R ? 'column' : 'row', gap: R ? 20 : 36 }}>
      {scene.items.map((it, i) => {
        const fs = fsAll[i];
        const ins = pop(4 + i * 6, 'soft');
        const on = fs.map((f) => (frame >= f ? pop(f, 'snappy') : 0));
        const active = activeIdx === i;
        const done = fs.every((f) => frame >= f);
        return (
          <div key={i} style={{ flex: 1, display: 'flex', flexDirection: R ? 'row' : 'column', alignItems: R ? 'center' : 'stretch', gap: R ? 24 : 18, background: C.surface, border: `3px solid ${active ? C.ink : C.borderStrong}`, borderRadius: 28, padding: R ? '18px 26px' : '28px 30px', boxShadow: active ? '0 30px 60px -36px rgba(21,23,28,0.55)' : 'none', opacity: Math.min(1, ins * 1.5), transform: `translateY(${(1 - ins) * 40}px) scale(${active ? 1.02 : 1})` }}>
            <div style={{ width: R ? 230 : '100%', height: R ? 230 : 250, flexShrink: 0, background: done ? 'rgba(197,248,42,0.18)' : C.sunken, borderRadius: 20, padding: 10 }}>
              <DeviceArt kind={it.device} on={on} frame={frame} fps={fps} />
            </div>
            <div style={{ flex: 1 }}>
              <div style={{ fontSize: R ? 40 : 42, fontWeight: 790, letterSpacing: '-0.025em', marginBottom: 8 }}>{it.title}</div>
              {it.checks.map((c, j) => (
                <div key={j} style={{ display: 'flex', alignItems: 'center', gap: 14, padding: '8px 0', opacity: frame >= fs[j] ? 1 : 0.32 }}>
                  <Tick size={R ? 40 : 42} on={on[j]} />
                  <span style={{ fontSize: R ? 31 : 32, fontWeight: 700 }}>{c.text}</span>
                </div>
              ))}
            </div>
          </div>
        );
      })}
    </div>
  );
};

// ---------- opensign: checks on the closed side, then it flips open

export const OpenSign: React.FC<{ scene: Extract<Scene, { type: 'opensign' }> }> = ({ scene }) => {
  const { frame, fps, cue, pop } = useCue();
  const L = useLayout();
  const R = L.isReel;
  const fs = scene.items.map((it, i) => cue(it, 20 + i * 20));
  const flipF = cue(scene.flip, 150);
  const fl = spring({ frame: Number.isFinite(flipF) ? frame - flipF : -1, fps, config: { damping: 14, stiffness: 90, mass: 1 } });
  const drop = spring({ frame, fps, config: SPRING.swing });
  const sway = Math.sin(frame / 14) * 1.2 * Math.exp(-frame / 60) + (frame >= flipF ? Math.sin((frame - flipF) / 6) * 3 * Math.exp(-(frame - flipF) / 18) : 0);
  const W = R ? 880 : 1080, H = R ? 640 : 480;
  const face: React.CSSProperties = { position: 'absolute', inset: 0, borderRadius: 30, backfaceVisibility: 'hidden', WebkitBackfaceVisibility: 'hidden', display: 'flex', flexDirection: 'column', justifyContent: 'center', padding: R ? '40px 50px' : '40px 64px', boxShadow: '0 40px 70px -40px rgba(21,23,28,0.6)' };
  return (
    <div style={{ position: 'relative', width: W, height: H + 150, fontFamily: FONT }}>
      <div style={{ position: 'absolute', left: -60, right: -60, top: 0, height: 14, borderRadius: 7, background: C.inkSoft }} />
      <div style={{ position: 'absolute', left: 0, top: 0, width: W, height: H + 150, transformOrigin: '50% 0', transform: `translateY(${(1 - drop) * -120}px) rotate(${sway}deg)` }}>
        {[0.2, 0.8].map((x) => <div key={x} style={{ position: 'absolute', left: W * x - 3, top: 10, width: 6, height: 140, background: '#9A9CA3', borderRadius: 3 }} />)}
        <div style={{ position: 'absolute', left: 0, top: 150, width: W, height: H, perspective: 1600 }}>
          <div style={{ position: 'absolute', inset: 0, transformStyle: 'preserve-3d', transform: `rotateY(${fl * 180}deg)` }}>
            <div style={{ ...face, background: C.ink, color: C.surface }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 18 }}>
                <span style={{ width: 26, height: 26, borderRadius: '50%', background: frame >= fs[fs.length - 1] ? C.lime : RED }} />
                <span style={{ fontSize: R ? 72 : 80, fontWeight: 820, letterSpacing: '-0.04em' }}>{scene.closed}</span>
              </div>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: R ? '18px 30px' : '16px 40px', marginTop: R ? 40 : 34 }}>
                {scene.items.map((it, i) => {
                  const p = frame >= fs[i] ? pop(fs[i], 'snappy') : 0;
                  return (
                    <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 16, fontSize: R ? 44 : 46, fontWeight: 740, opacity: frame >= fs[i] ? 1 : 0.4 }}>
                      <span style={{ width: R ? 52 : 54, height: R ? 52 : 54, borderRadius: 12, border: `4px solid ${p > 0 ? C.lime : '#5A5C66'}`, background: p > 0 ? C.lime : 'transparent', display: 'grid', placeItems: 'center', flexShrink: 0 }}>
                        <svg width={34} height={34} viewBox="0 0 24 24"><path d="M4 12.5 L10 18 L20 6" fill="none" stroke={C.ink} strokeWidth={3.6} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={30} strokeDashoffset={30 * (1 - Math.min(1, p))} /></svg>
                      </span>
                      {it.text}
                    </div>
                  );
                })}
              </div>
            </div>
            <div style={{ ...face, background: C.lime, color: C.ink, transform: 'rotateY(180deg)', alignItems: 'center', textAlign: 'center' }}>
              <div style={{ fontSize: R ? 28 : 30, fontWeight: 760, letterSpacing: '0.16em', color: C.inkSoft }}>CHAARON READY</div>
              <div style={{ fontSize: R ? 96 : 108, fontWeight: 840, letterSpacing: '-0.045em', lineHeight: 1, marginTop: 14 }}>{scene.open}</div>
              <div style={{ fontSize: R ? 32 : 34, fontWeight: 700, marginTop: 24 }}>{scene.items.map((x) => x.text).join(' · ')}</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
