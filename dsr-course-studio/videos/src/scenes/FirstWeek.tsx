import React from 'react';
import { Easing, interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { Icon } from '../components/Icon';
import { KineticText } from '../components/KineticText';
import { useLayout, useScene } from '../context';
import { P } from '../illustrations/palette';
import type { FilmCue, Scene } from '../types';

// Teaching devices for "Your First Week in a Store": the 15 minutes before a shift, packing the
// bag, what to wear, and the diary page that carries each lesson's "Aaj ka kaam".

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const io = { ...clamp, easing: Easing.inOut(Easing.cubic) };
const useCue = () => {
  const { frame, fps, at } = useScene();
  const f = (c?: FilmCue) => (c ? at(c.at, 0) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const pop = (c?: FilmCue, cfg: typeof SPRING.pop | typeof SPRING.snappy | typeof SPRING.soft = SPRING.snappy) => (frame < f(c) ? 0 : spring({ frame: frame - f(c), fps, config: cfg }));
  const run = (c: FilmCue | undefined, d: number) => interpolate(frame - f(c), [0, d], [0, 1], io);
  return { frame, fps, f, pop, run };
};
const Card: React.FC<{ children: React.ReactNode; bg?: string }> = ({ children, bg = P.wall }) => {
  const { isReel } = useLayout();
  return <div style={{ position: 'relative', width: isReel ? 940 : 1560, height: isReel ? 940 : 650, overflow: 'hidden', background: bg, borderRadius: 32, border: `2px solid ${C.borderStrong}`, boxShadow: '0 40px 80px -48px rgba(21,23,28,0.35)' }}>{children}</div>;
};

// ---------- diary page: ruled paper, spiral, handwriting that writes itself on
export const DiaryPage: React.FC<{ width: number; height: number; title?: string; rows: { text: string; p: number; done?: number }[]; size?: number; boxes?: boolean }> = ({ width, height, title, rows, size = 46, boxes }) => {
  const top = title ? 136 : 60, gap = (height - top - 34) / Math.max(rows.length, 1), g = Math.min(gap, size * 2.05);
  return (
    <div style={{ position: 'relative', width, height, background: '#7E2D3A', borderRadius: 22, boxShadow: '0 40px 70px -34px rgba(21,23,28,0.6)', padding: 0 }}>
      <div style={{ position: 'absolute', left: 14, right: 10, top: 10, bottom: 12, background: '#FFFDF6', borderRadius: 12, overflow: 'hidden' }}>
        {Array.from({ length: Math.ceil(height / 46) }, (_, i) => <div key={i} style={{ position: 'absolute', left: 0, right: 0, top: 86 + i * 46, height: 2, background: '#DCE3EA' }} />)}
        <div style={{ position: 'absolute', left: 78, top: 0, bottom: 0, width: 3, background: '#E9B7AE' }} />
        {title ? <div style={{ position: 'absolute', left: 104, top: 20, fontFamily: FONT, fontWeight: 760, fontSize: size * 1.02, letterSpacing: '-0.03em', color: C.ink }}><span style={{ background: C.lime, borderRadius: 10, padding: '2px 16px 6px' }}>{title}</span></div> : null}
      </div>
      {Array.from({ length: Math.floor(height / 58) }, (_, i) => <div key={i} style={{ position: 'absolute', left: -14, top: 34 + i * 58, width: 44, height: 15, borderRadius: 10, background: 'linear-gradient(180deg,#F4F4F0,#8F929A)' }} />)}
      {rows.map((r, i) => (
        <div key={i} style={{ position: 'absolute', left: 116, right: 24, top: top + i * g, height: g, display: 'flex', alignItems: 'center', gap: 22 }}>
          {boxes ? (
            <svg width={size * 1.1} height={size * 1.1} viewBox="0 0 44 44" style={{ flexShrink: 0, overflow: 'visible', opacity: Math.min(1, r.p * 4) }}>
              <path d="M4 5 Q22 2 40 5 Q42 22 39 39 Q22 42 5 39 Q2 22 4 5 Z" fill="none" stroke={C.ink} strokeWidth={3.6} strokeLinejoin="round" />
              <path d="M10 22 L19 32 L41 2" fill="none" stroke="#2F8F4E" strokeWidth={6.500} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - (r.done ?? 0)} opacity={r.done ? 1 : 0} />
            </svg>
          ) : null}
          <span style={{ position: 'relative', fontFamily: 'Caveat', fontWeight: 700, fontSize: size * 1.3, lineHeight: 1, color: '#23406E', whiteSpace: 'nowrap', clipPath: `inset(-20% ${(1 - r.p) * 108 - 8}% -30% -4%)` }}>{r.text}</span>
          {r.p > 0.02 && r.p < 0.98 ? <svg width={60} height={90} viewBox="0 0 60 90" style={{ position: 'absolute', left: (boxes ? size * 1.1 + 22 : 0) + r.p * r.text.length * size * 0.5, top: g / 2 - 62, overflow: 'visible' }}><path d="M2 84 L10 64 L44 4 L58 12 L24 72 Z" fill={C.ink} /><path d="M2 84 L10 64 L24 72 Z" fill={C.lime} /></svg> : null}
        </div>
      ))}
    </div>
  );
};

// ---------- the 15 minutes before a shift
export const ShiftClock: React.FC<{ scene: Extract<Scene, { type: 'shiftclock' }> }> = ({ scene }) => {
  const { frame, f, pop, run } = useCue(), { isReel } = useLayout();
  const s = scene, up = run(s.tasksAt, 16), back = run(s.rewind, 30), R = isReel ? 190 : 226, cx = isReel ? 470 : 330, cy = isReel ? 540 : 372;
  const start = 60 - 15 * back, tasks = s.tasks.map((t) => run(t, 14)), got = tasks.reduce((a, b) => a + b, 0) / Math.max(1, tasks.length), full = run(s.total, 12);
  const pt = (m: number, r: number) => { const a = (m / 60) * Math.PI * 2; return [cx + Math.sin(a) * r, cy - Math.cos(a) * r]; };
  const wedge = (a: number, b: number, r: number) => { const [x0, y0] = pt(a, r), [x1, y1] = pt(b, r); return `M${cx} ${cy} L${x0} ${y0} A${r} ${r} 0 0 1 ${x1} ${y1} Z`; };
  const minute = back > 0 ? start : 60 + 15 * got, hour = 9 + minute / 60, hand = (a: number, len: number, w: number, c: string) => <line x1={cx} y1={cy} x2={cx + Math.sin(a) * len} y2={cy - Math.cos(a) * len} stroke={c} strokeWidth={w} strokeLinecap="round" />;
  const cols = [C.ink, '#6A6C75', '#A3A5AC'], ready = run(s.ready, 14);
  const label = `${Math.floor(minute / 60) + 9}:${String(Math.round(minute % 60)).padStart(2, '0')}`;
  return (
    <div style={{ position: 'relative', width: isReel ? 940 : 1640, height: isReel ? 940 : 650 }}>
      {/* the rule, big first, then it moves up to make room */}
      <div style={{ position: 'absolute', left: 0, right: 0, top: `${(1 - up) * (isReel ? 34 : 27)}%`, display: 'flex', flexDirection: isReel ? 'column' : 'row', alignItems: 'center', justifyContent: 'center', gap: 34, transform: `scale(${1 - 0.5 * up})`, transformOrigin: '50% 0%' }}>
        <KineticText text={s.left} size={isReel ? 96 : 124} delay={f(s.leftAt)} stagger={4} />
        <div style={{ width: 108, height: 108, borderRadius: 34, background: C.ink, color: C.lime, display: 'grid', placeItems: 'center', fontFamily: FONT, fontWeight: 800, fontSize: 92, lineHeight: 0.8, paddingBottom: 12, transform: `scale(${pop(s.rightAt, SPRING.pop)})` }}>=</div>
        <KineticText text={s.right} highlight={s.right} size={isReel ? 96 : 124} delay={f(s.rightAt) + 4} stagger={4} />
      </div>
      <div style={{ position: 'absolute', inset: 0, opacity: up, transform: `translateY(${(1 - up) * 60}px)` }}>
        <svg width="100%" height="100%" viewBox={isReel ? '0 0 940 940' : '0 0 1640 650'} style={{ position: 'absolute', inset: 0, overflow: 'visible' }}>
          <circle cx={cx} cy={cy + 14} r={R + 18} fill={C.ink} opacity={0.08} /><circle cx={cx} cy={cy} r={R + 18} fill={C.ink} /><circle cx={cx} cy={cy} r={R} fill={C.surface} />
          {/* the quarter hour the work takes */}
          <path d={wedge(start, start + 15 * Math.max(0.001, back > 0 ? 1 : got), R - 8)} fill={C.lime} />
          {[1, 2].map((k) => (got * 3 >= k ? <line key={k} x1={cx} y1={cy} x2={pt(start + k * 5, R - 8)[0]} y2={pt(start + k * 5, R - 8)[1]} stroke={C.surface} strokeWidth={5} /> : null))}
          {Array.from({ length: 60 }, (_, i) => { const [x0, y0] = pt(i, R - 10), [x1, y1] = pt(i, R - (i % 5 ? 18 : i % 15 ? 30 : 40)); return <line key={i} x1={x0} y1={y0} x2={x1} y2={y1} stroke={i % 5 ? '#B9BBC2' : C.ink} strokeWidth={i % 5 ? 3 : 7} strokeLinecap="round" />; })}
          {hand((hour / 12) * Math.PI * 2, R * 0.5, 15, C.ink)}{hand((minute / 60) * Math.PI * 2, R * 0.78, 10, '#C2412B')}<circle cx={cx} cy={cy} r={14} fill={C.ink} />
        </svg>
        <div style={{ position: 'absolute', left: cx - 150, width: 300, top: cy + R * 0.3, display: 'flex', justifyContent: 'center' }}><span style={{ background: C.surface, border: `3px solid ${C.ink}`, borderRadius: 18, padding: '2px 22px 8px', fontFamily: FONT, fontWeight: 780, fontSize: 56, letterSpacing: '-0.03em', fontVariantNumeric: 'tabular-nums' }}>{label}</span></div>
        {/* three jobs, then the rule they lead to */}
        <div style={{ position: 'absolute', left: isReel ? 40 : 700, right: 20, top: isReel ? 800 : 150, height: 460 }}>
          <div style={{ opacity: 1 - run(s.rewind, 10), transform: `translateX(${-30 * run(s.rewind, 10)}px)` }}>
            {s.tasks.map((t, i) => { const p = pop(t); return (
              <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 30, marginBottom: 26, opacity: p, transform: `translateX(${(1 - p) * 50}px)` }}>
                <div style={{ width: 92, height: 92, borderRadius: 28, background: C.lime, display: 'grid', placeItems: 'center' }}><Icon name={t.icon} size={54} strokeWidth={2} progress={p} /></div>
                <span style={{ fontFamily: FONT, fontSize: 60, fontWeight: 700, letterSpacing: '-0.035em', color: C.ink }}>{t.text}</span><span style={{ flex: 1 }} /><span style={{ width: 26, height: 26, borderRadius: 9, background: cols[i], opacity: 0 }} />
              </div>
            ); })}
            <div style={{ opacity: full, transform: `translateY(${(1 - full) * 20}px)`, fontFamily: FONT, fontSize: 50, fontWeight: 740, letterSpacing: '-0.03em', color: '#C2412B' }}>{s.totalText}</div>
          </div>
          <div style={{ position: 'absolute', left: 0, top: 20, visibility: frame >= f(s.rewind) ? 'visible' : 'hidden' }}>
            <div style={{ fontFamily: FONT, fontSize: 40, fontWeight: 680, color: C.inkSoft, opacity: run(s.rewind, 10), marginBottom: 14 }}>{s.ruleHead}</div>
            <KineticText text={s.rule} highlight={s.ruleHl} size={isReel ? 84 : 108} delay={f(s.ruleAt ?? s.rewind) + 2} stagger={4} />
            <div style={{ marginTop: 34, display: 'inline-flex', alignItems: 'center', gap: 16, background: C.ink, color: C.surface, borderRadius: 22, padding: '14px 30px 18px 22px', fontFamily: FONT, fontSize: 40, fontWeight: 690, letterSpacing: '-0.02em', opacity: ready, transform: `translateY(${(1 - ready) * 24}px)` }}><Icon name="check" size={42} strokeWidth={2.8} color={C.lime} progress={ready} />{s.readyText}</div>
          </div>
        </div>
      </div>
    </div>
  );
};

// ---------- packing the bag the night before
const Doc: React.FC<{ kind: string }> = ({ kind }) => {
  const line = (x: number, y: number, w: number, c = '#B9BBC2', h = 8) => <rect x={x} y={y} width={w} height={h} rx={h / 2} fill={c} />;
  if (kind === 'photo') return <g>{[[-52, -4], [30, 4]].map(([x, r], i) => <g key={i} transform={`translate(${x} 0) rotate(${r})`}><rect x={-44} y={-58} width={88} height={112} rx={5} fill="#fff" stroke="#D6D6CF" strokeWidth={2} /><rect x={-36} y={-50} width={72} height={96} fill="#DCE8F0" /><circle cx={0} cy={-14} r={18} fill={P.skin[1]} /><path d="M-19 -18 Q-20 -38 0 -38 Q20 -38 19 -18 Q0 -28 -19 -18 Z" fill={P.hair} /><path d="M-32 46 Q-30 8 0 8 Q30 8 32 46 Z" fill="#A9C3DB" /></g>)}</g>;
  if (kind === 'passbook') return <g><rect x={-84} y={-60} width={168} height={120} rx={8} fill="#3A4862" /><rect x={-84} y={-60} width={18} height={120} rx={6} fill="#2B3445" /><path d="M8 -36 l44 22 h-88 Z" fill="#D9CBB4" />{[-22, 2, 26].map((x) => <rect key={x} x={x} y={-10} width={11} height={30} fill="#D9CBB4" />)}<rect x={-34} y={24} width={82} height={9} fill="#D9CBB4" /><text x={10} y={52} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={16} fill="#D9CBB4">PASSBOOK · COPY</text></g>;
  if (kind === 'letter') return <g><rect x={-62} y={-82} width={124} height={164} rx={6} fill="#fff" stroke="#D6D6CF" strokeWidth={2} /><rect x={-62} y={-82} width={124} height={30} rx={6} fill={C.lime} /><text x={0} y={-61} textAnchor="middle" fontFamily={FONT} fontWeight={760} fontSize={17} fill={C.ink}>OFFER LETTER</text>{[-34, -16, 2, 20].map((y, i) => <g key={y}>{line(-46, y, i === 3 ? 56 : 92)}</g>)}<path d="M-44 58 q14 -20 22 0 q10 -16 30 -4" stroke="#23406E" strokeWidth={4} fill="none" strokeLinecap="round" /></g>;
  const pan = kind === 'pan';
  return <g><rect x={-88} y={-56} width={176} height={112} rx={9} fill={pan ? '#DCE8F0' : '#FFFFFF'} stroke="#C9CDD3" strokeWidth={2} /><rect x={-88} y={-56} width={176} height={22} rx={8} fill={pan ? '#6B7E9E' : '#D9A441'} /><text x={0} y={-40} textAnchor="middle" fontFamily={FONT} fontWeight={740} fontSize={15} fill="#fff">{pan ? 'PAN · COPY' : 'AADHAAR · COPY'}</text><rect x={-76} y={-24} width={46} height={56} rx={4} fill="#B9C7D3" /><circle cx={-53} cy={-6} r={11} fill={P.skin[1]} /><path d="M-72 32 q3 -24 19 -24 q16 0 19 24 Z" fill="#A9C3DB" />{line(-18, -20, 82)}{line(-18, -4, 58)}{line(-18, 14, 92, C.ink, 9)}</g>;
};
export const PackBag: React.FC<{ scene: Extract<Scene, { type: 'packbag' }> }> = ({ scene: s }) => {
  const { frame, fps, f, pop, run } = useCue(), { isReel } = useLayout();
  const bagX = isReel ? 300 : 470, bagY = 470, phone = pop(s.phone, SPRING.soft), list = pop(s.listAt, SPRING.soft), typed = s.ask ? interpolate(frame - f(s.typing), [0, Math.max(6, f(s.ask) - f(s.typing) - 4)], [0, s.askText.length], clamp) : 0, sent = pop(s.ask, SPRING.pop);
  const last = f(s.items[s.items.length - 1]) + 26, zip = interpolate(frame - last, [0, 14], [0, 1], io);
  return (
    <Card bg="#E8E9EF">
      <svg width="100%" height="100%" viewBox={isReel ? '0 0 940 940' : '0 0 1560 650'} style={{ position: 'absolute', inset: 0 }}>
        {/* evening window, lamp and table */}
        <g><rect x={78} y={56} width={236} height={262} rx={12} fill="#FBFBF8" /><rect x={92} y={70} width={208} height={234} rx={5} fill="#232C43" /><circle cx={232} cy={130} r={27} fill="#F6EFD2" /><circle cx={220} cy={122} r={25} fill="#232C43" />{[[124, 104], [150, 170], [270, 210], [186, 236], [118, 262]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={2.5 + 1.2 * Math.sin(frame / 11 + i * 2)} fill="#F6EFD2" />)}<path d="M196 70 V304 M92 186 H300" stroke="#FBFBF8" strokeWidth={8} /></g>
        <g><ellipse cx={bagX + 20} cy={430} rx={330} ry={210} fill="#FFF3CF" opacity={0.55} /><path d="M690 560 V330 L640 270" stroke="#6A6C75" strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" /><path d="M596 262 L664 222 L696 286 L616 318 Z" fill="#C9785B" /><rect x={650} y={548} width={82} height={16} rx={8} fill="#6A6C75" /></g>
        <rect x={0} y={560} width={1560} height={400} fill="#D9CBB4" /><rect x={0} y={560} width={1560} height={12} fill="#C7B596" />
        {/* open backpack */}
        <g transform={`translate(${bagX} ${bagY})`}>
          <ellipse cx={0} cy={118} rx={190} ry={16} fill={C.ink} opacity={0.12} />
          <path d="M-52 -150 q0 -44 52 -44 q52 0 52 44" stroke="#5E1F2A" strokeWidth={16} fill="none" strokeLinecap="round" />
          <path d="M-138 -96 Q-138 -156 -70 -156 H70 Q138 -156 138 -96 L138 -60 H-138 Z" fill="#5E1F2A" />
          <ellipse cx={0} cy={-76} rx={124} ry={34} fill="#3E141C" />
          {/* what has gone in peeks out */}
          {s.items.map((it, i) => { const t = run(it, 24), done = t >= 1; return done && zip < 1 ? <g key={i} transform={`translate(${-78 + i * 39} ${-86 - (i % 2) * 14 + zip * 40}) rotate(${-10 + i * 5}) scale(0.5)`}><Doc kind={it.kind} /></g> : null; })}
          <path d="M-150 -74 Q0 -34 150 -74 L158 84 Q158 118 122 118 H-122 Q-158 118 -158 84 Z" fill="#7E2D3A" />
          <path d="M-150 -74 Q0 -34 150 -74" stroke="#D9A441" strokeWidth={6} fill="none" strokeDasharray="7 6" />
          <rect x={-92} y={14} width={184} height={82} rx={18} fill="#8F3A48" /><path d="M-92 36 Q0 56 92 36" stroke="#5E1F2A" strokeWidth={5} fill="none" /><rect x={-13} y={34} width={26} height={16} rx={5} fill={C.lime} />
          {zip > 0 ? <path d="M-138 -96 Q-138 -156 -70 -156 H70 Q138 -156 138 -96 L150 -70 Q0 -30 -150 -70 Z" fill="#7E2D3A" opacity={zip} /> : null}
        </g>
        {/* each paper lifts up, then drops into the bag */}
        {s.items.map((it, i) => { const t = frame - f(it); if (t < 0 || t >= 24) return null; const a = interpolate(t, [0, 9], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.5)) }), b = interpolate(t, [13, 24], [0, 1], { ...clamp, easing: Easing.in(Easing.quad) }); return <g key={i} transform={`translate(${bagX + (1 - b) * 150 - 20} ${210 + b * 190}) rotate(${(1 - a) * 16 + b * -12}) scale(${(0.5 + a * 0.62) * (1 - b * 0.5)})`} opacity={Math.min(1, a * 2)}><Doc kind={it.kind} /></g>; })}
      </svg>
      {/* checklist */}
      <div style={{ position: 'absolute', ...(isReel ? { left: 560, top: 60, width: 350 } : { left: 850, top: 48, width: 640 }), height: 554, background: C.surface, borderRadius: 26, border: `2px solid ${C.border}`, boxShadow: '0 30px 60px -36px rgba(21,23,28,0.45)', padding: '28px 36px', opacity: list, transform: `translateX(${(1 - list) * 80 - phone * 0}px) scale(${1 - 0.04 * phone})`, filter: phone > 0.5 ? `blur(${(phone - 0.5) * 5}px)` : undefined }}>
        <div style={{ fontFamily: FONT, fontSize: 46, fontWeight: 760, letterSpacing: '-0.035em', marginBottom: 20 }}>{s.title}</div>
        {s.vary ? <div style={{ position: 'absolute', right: -14, bottom: 26, background: C.ink, color: C.lime, borderRadius: 18, padding: '10px 24px 14px', fontFamily: FONT, fontSize: 32, fontWeight: 690, letterSpacing: '-0.02em', transform: `rotate(3deg) scale(${pop(s.vary, SPRING.pop)})` }}>{s.vary.text}</div> : null}
        {s.items.map((it, i) => { const d = run({ ...it, delay: (it.delay ?? 0) + 0.62 }, 9); return (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 22, padding: '15px 0', borderTop: `2px solid ${C.border}` }}>
            <div style={{ width: 50, height: 50, borderRadius: 15, background: d > 0 ? C.lime : C.sunken, display: 'grid', placeItems: 'center', transform: `scale(${1 + 0.18 * Math.sin(Math.min(1, d) * Math.PI)})` }}>{d > 0 ? <Icon name="check" size={34} strokeWidth={3} progress={d} /> : null}</div>
            <span style={{ fontFamily: FONT, fontSize: 38, fontWeight: 660, letterSpacing: '-0.025em', color: d > 0 ? C.ink : C.muted }}>{it.text}</span>
          </div>
        ); })}
      </div>
      {/* ask the store the day before */}
      {phone > 0.01 ? (
        <div style={{ position: 'absolute', left: isReel ? 250 : 950, top: 26, width: 440, height: 720, background: C.ink, borderRadius: 58, padding: 14, transform: `translateY(${(1 - phone) * 720}px) rotate(${(1 - phone) * 6}deg)`, boxShadow: '0 50px 80px -30px rgba(21,23,28,0.6)' }}>
          <div style={{ width: '100%', height: '100%', background: '#EEF1EA', borderRadius: 46, overflow: 'hidden', position: 'relative', fontFamily: FONT }}>
            <div style={{ background: C.surface, height: 108, display: 'flex', alignItems: 'center', gap: 18, padding: '14px 26px 0', borderBottom: `2px solid ${C.border}` }}><div style={{ width: 62, height: 62, borderRadius: 31, background: C.lime, display: 'grid', placeItems: 'center', fontWeight: 760, fontSize: 30 }}>N</div><div><div style={{ fontWeight: 740, fontSize: 33, letterSpacing: '-0.02em' }}>{s.contact}</div><div style={{ fontWeight: 560, fontSize: 22, color: C.muted }}>{s.contactSub}</div></div></div>
            <div style={{ position: 'absolute', top: 128, left: 0, right: 0, display: 'flex', justifyContent: 'center' }}><span style={{ background: 'rgba(21,23,28,0.08)', borderRadius: 14, padding: '6px 18px 8px', fontSize: 22, fontWeight: 620, color: C.inkSoft }}>{s.day}</span></div>
            {sent > 0 ? <div style={{ position: 'absolute', right: 20, top: 196, maxWidth: 340, background: '#DDF6A0', borderRadius: '26px 26px 6px 26px', padding: '18px 24px 14px', fontSize: 36, fontWeight: 660, letterSpacing: '-0.02em', lineHeight: 1.16, transform: `scale(${sent})`, transformOrigin: '100% 100%' }}>{s.askText}<div style={{ textAlign: 'right', fontSize: 20, color: C.muted, fontWeight: 600, marginTop: 4 }}>8:30 PM</div></div> : null}
            {frame > f(s.ask) + 0.9 * fps ? <div style={{ position: 'absolute', left: 20, top: 366, background: C.surface, borderRadius: '24px 24px 24px 6px', padding: '22px 26px', display: 'flex', gap: 10 }}>{[0, 1, 2].map((i) => <span key={i} style={{ width: 15, height: 15, borderRadius: 8, background: C.muted, transform: `translateY(${-7 * Math.max(0, Math.sin(frame / 4.5 - i * 0.9))}px)` }} />)}</div> : null}
            <div style={{ position: 'absolute', left: 18, right: 18, bottom: 124, minHeight: 70, background: C.surface, borderRadius: 34, display: 'flex', alignItems: 'center', padding: '10px 24px', fontSize: 30, fontWeight: 600, color: sent > 0 || !typed ? C.mutedSoft : C.ink }}>{sent > 0 || !typed ? 'Message' : s.askText.slice(0, Math.round(typed))}{!sent && typed && frame % 20 < 11 ? <span style={{ width: 3, height: 34, background: C.ink, marginLeft: 4 }} /> : null}</div>
          </div>
        </div>
      ) : null}
    </Card>
  );
};

// ---------- what to wear
const Shoe: React.FC<{ fresh?: boolean; s?: number }> = ({ fresh, s = 1 }) => (
  <g transform={`scale(${s})`}>
    <ellipse cx={20} cy={98} rx={210} ry={15} fill={C.ink} opacity={0.12} />
    <path d="M-168 68 L-162 -58 Q-158 -78 -132 -76 L-70 -72 Q-52 -70 -44 -52 Q-14 -8 58 6 L128 20 Q196 36 200 74 Z" fill={fresh ? '#8C6A4F' : '#23262D'} />
    <path d="M-162 -58 Q-158 -78 -132 -76 L-70 -72 Q-52 -70 -48 -58 Q-104 -46 -162 -52 Z" fill={fresh ? '#5F4634' : '#101216'} />
    <path d="M58 6 L128 20 Q196 36 200 74 L112 74 Q96 34 58 6 Z" fill={fresh ? '#A07D5F' : '#343842'} />
    {[[-34, -40], [-14, -20], [10, -6]].map(([x, y], i) => <path key={i} d={`M${x - 16} ${y + 14} L${x + 18} ${y - 8}`} stroke={fresh ? '#F3E4CE' : '#C9CDD3'} strokeWidth={7} strokeLinecap="round" />)}
    <path d="M-172 66 H202 Q208 96 184 96 H-160 Q-176 96 -172 66 Z" fill={fresh ? '#F3E4CE' : '#F6F6F2'} /><path d="M-172 78 H203" stroke={fresh ? '#D9C2A0' : '#C9CDD3'} strokeWidth={4} />
    {fresh ? <path d="M96 22 Q132 26 156 44" stroke="#fff" strokeWidth={8} fill="none" strokeLinecap="round" opacity={0.8} /> : null}
  </g>
);
export const DressCode: React.FC<{ scene: Extract<Scene, { type: 'dresscode' }> }> = ({ scene: s }) => {
  const { frame, f, pop, run } = useCue(), { isReel } = useLayout();
  const slide = 1 - run({ ...s.items[0], delay: (s.items[0].delay ?? 0) - 0.55 }, 16), tick = pop(s.tickAt, SPRING.pop);
  const zoom = run(s.shoesAt, 20), note = pop(s.noteAt, SPRING.snappy), q = run(s.unknownAt, 10), swing = (c: FilmCue, i: number) => 7 * Math.exp(-Math.max(0, frame - f(c)) / 16) * Math.sin((frame - f(c)) / 4 + i);
  const good = pop(s.stand), bad = pop(s.fresh), cross = run(s.crossAt, 9), spin = Math.max(0, frame - f(s.stand)) * 9;
  const [shirt, pant, shoe] = s.items, ps = pop(shirt, SPRING.pop), pp = pop(pant, SPRING.pop), ph = pop(shoe, SPRING.pop);
  const tag = (x: number, y: number, t: string, p: number) => <g transform={`translate(${x} ${y}) scale(${p})`}><rect x={-t.length * 11 - 28} y={-32} width={t.length * 22 + 56} height={64} rx={32} fill={C.ink} /><text textAnchor="middle" y={12} fontFamily={FONT} fontWeight={700} fontSize={36} letterSpacing={-0.6} fill={C.surface}>{t}</text></g>;
  return (
    <Card bg="#F5F2EC">
      <svg width="100%" height="100%" viewBox={isReel ? '340 0 940 940' : '0 0 1560 650'} style={{ position: 'absolute', inset: 0 }}>
        <g opacity={1 - zoom} transform={`translate(${-zoom * 300} ${-zoom * 160}) scale(${1 + zoom * 0.35})`}>
          <rect x={0} y={560} width={1560} height={100} fill="#E6DFD2" />
          {/* dress-code notice */}
          <g transform={`translate(${270 + slide * 510} ${300 + slide * 28}) scale(${1 + slide * 0.32}) rotate(${-2 + swing(s.noteAt, 0) * 0.3}) scale(${0.6 + 0.4 * note})`} opacity={note}>
            <rect x={-150} y={-190} width={300} height={360} rx={12} fill="#fff" stroke="#D6D6CF" strokeWidth={3} /><circle cx={0} cy={-190} r={13} fill="#C2412B" />
            <rect x={-150} y={-160} width={300} height={62} fill={C.lime} /><text y={-116} textAnchor="middle" fontFamily={FONT} fontWeight={760} fontSize={38} letterSpacing={-1} fill={C.ink}>Dress code</text>
            <g opacity={1 - q}>{[-60, -14, 32, 78].map((y, i) => <g key={y}><path d={`M-118 ${y} l8 9 l15 -19`} stroke="#2F8F4E" strokeWidth={6} fill="none" strokeLinecap="round" strokeLinejoin="round" /><rect x={-76} y={y - 9} width={[170, 130, 180, 110][i]} height={15} rx={7} fill="#C9CDD3" /></g>)}</g>
            <text y={76} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={190} fill={C.ink} opacity={q}>?</text>
          </g>
          {/* rail with a clean shirt and dark trousers, shoes below */}
          <path d="M560 110 H1480" stroke="#9A9CA3" strokeWidth={13} strokeLinecap="round" opacity={1 - slide} />
          {ps > 0 ? <g transform={`translate(720 ${112 - (1 - ps) * 120}) rotate(${swing(shirt, 0)})`} opacity={Math.min(1, ps * 2)}><path d="M0 -4 q22 -18 18 6 q-4 16 -18 22 v16" stroke="#6A6C75" strokeWidth={7} fill="none" strokeLinecap="round" /><path d="M-96 74 L0 38 L96 74" stroke="#8C6A4F" strokeWidth={11} fill="none" strokeLinecap="round" /><path d="M-34 52 L-104 78 L-150 240 L-104 254 L-92 170 L-92 372 Q0 384 92 372 L92 170 L104 254 L150 240 L104 78 L34 52 Q0 82 -34 52 Z" fill="#A9C3DB" /><path d="M40 60 L104 78 L150 240 L104 254 L92 170 L92 372 Q66 378 44 378 Q64 200 40 60 Z" fill="#94B1CC" /><path d="M-36 50 L0 88 L-30 104 L-50 62 Z M36 50 L0 88 L30 104 L50 62 Z" fill="#D9E6F1" /><path d="M0 92 V376" stroke="#8CA9C4" strokeWidth={4} />{[130, 180, 230, 280, 330].map((y) => <circle key={y} cx={0} cy={y} r={5} fill="#fff" />)}<rect x={-74} y={150} width={48} height={52} rx={6} fill="none" stroke="#8CA9C4" strokeWidth={4} /></g> : null}
          {pp > 0 ? <g transform={`translate(1050 ${112 - (1 - pp) * 120}) rotate(${swing(pant, 1)})`} opacity={Math.min(1, pp * 2)}><path d="M0 -4 q22 -18 18 6 q-4 16 -18 22 v16" stroke="#6A6C75" strokeWidth={7} fill="none" strokeLinecap="round" /><path d="M-66 44 H66" stroke="#6A6C75" strokeWidth={10} strokeLinecap="round" /><path d="M-66 50 H66 L82 386 H16 L0 170 L-16 386 H-82 Z" fill="#2B3445" /><path d="M20 50 H66 L82 386 H52 Z" fill="#222A38" /><path d="M-66 50 H66 V72 H-66 Z" fill="#1B212D" /><rect x={-11} y={53} width={22} height={16} rx={3} fill="#D9A441" /></g> : null}
          {ph > 0 ? <g transform={`translate(1370 ${500 - (1 - ph) * 80})`} opacity={Math.min(1, ph * 2)}><g transform="translate(20 -26)"><Shoe s={0.5} /></g><g transform="translate(-24 12)"><Shoe s={0.5} /></g></g> : null}
          {tag(720, 560, shirt.text, ps)}{tag(1050, 560, pant.text, pp)}{tag(1362, 606, shoe.text, ph)}
        </g>
        {/* close-up on the shoes */}
        <g opacity={zoom} transform={`translate(0 ${(1 - zoom) * 120})`}>
          <rect x={0} y={470} width={1560} height={500} fill="#E6DFD2" /><path d="M780 90 V560" stroke="#D6CFC0" strokeWidth={5} strokeDasharray="2 18" strokeLinecap="round" />
          <g transform="translate(380 390)"><Shoe s={1.32} /></g>
          <g transform={`translate(180 250) scale(${tick})`}><circle r={46} fill={C.lime} /><path d="M-20 2 L-6 17 L22 -16" stroke={C.ink} strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" /></g>
          <g transform={`translate(660 130) scale(${good})`}><circle r={58} fill={C.ink} /><circle r={50} fill="#fff" /><path d={`M0 0 L${Math.sin((spin / 12) * 0.0174) * 24} ${-Math.cos((spin / 12) * 0.0174) * 24}`} stroke={C.ink} strokeWidth={8} strokeLinecap="round" /><path d={`M0 0 L${Math.sin(spin * 0.0174) * 38} ${-Math.cos(spin * 0.0174) * 38}`} stroke="#C2412B" strokeWidth={6} strokeLinecap="round" /></g>
          <g transform={`translate(1190 ${390 - (1 - bad) * 60})`} opacity={bad}><Shoe fresh s={1.32} /><g transform="translate(-206 -36) rotate(-10)"><path d="M0 0 L36 -26 H120 V26 H36 Z" fill={C.lime} /><circle cx={26} cy={0} r={6} fill={C.ink} /><text x={78} y={12} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={34} fill={C.ink}>NEW</text></g></g>
          <path d="M1040 230 L1370 500" stroke="#C2412B" strokeWidth={24} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - Math.min(1, cross * 2)} opacity={cross ? 0.92 : 0} /><path d="M1370 230 L1040 500" stroke="#C2412B" strokeWidth={24} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - Math.max(0, cross * 2 - 1)} opacity={cross > 0.5 ? 0.92 : 0} />
        </g>
      </svg>
      <div style={{ position: 'absolute', left: 60, top: 40, opacity: good, fontFamily: FONT, fontSize: 50, fontWeight: 740, letterSpacing: '-0.035em' }}>{s.standText}</div>
      <div style={{ position: 'absolute', left: 860, top: 40, opacity: bad, fontFamily: FONT, fontSize: 50, fontWeight: 740, letterSpacing: '-0.035em' }}>{s.freshText}</div>
    </Card>
  );
};

// ---------- end card: today's task, written in the diary
export const Homework: React.FC<{ scene: Extract<Scene, { type: 'homework' }> }> = ({ scene: s }) => {
  const { frame, f, run, pop } = useCue(), { isReel } = useLayout();
  const h = pop({ at: s.from, delay: 0 }, SPRING.snappy);
  return (
    <div style={{ display: 'flex', flexDirection: isReel ? 'column' : 'row', alignItems: 'center', gap: isReel ? 40 : 76, width: '100%', justifyContent: 'center' }}>
      <div style={{ width: isReel ? 820 : 560 }}>
        <div style={{ display: 'inline-flex', alignItems: 'center', gap: 14, background: C.ink, color: C.lime, borderRadius: 999, padding: '10px 28px 14px 20px', fontFamily: FONT, fontSize: 34, fontWeight: 680, opacity: h, marginBottom: 26 }}><Icon name="book" size={36} color={C.lime} strokeWidth={2.2} />{s.kicker}</div>
        <KineticText text={s.title} highlight={s.hl} size={isReel ? 104 : 128} delay={f({ at: s.from }) + 3} stagger={5} />
        <div style={{ marginTop: 30, fontFamily: FONT, fontSize: 42, lineHeight: 1.2, fontWeight: 620, letterSpacing: '-0.02em', color: C.inkSoft, opacity: run(s.noteAt, 12), transform: `translateY(${(1 - run(s.noteAt, 12)) * 18}px)` }}>{s.note}</div>
      </div>
      <div style={{ transform: `rotate(${1.6 + 0.4 * Math.sin(frame / 40)}deg) translateY(${(1 - h) * 80}px)`, opacity: h }}><DiaryPage width={isReel ? 820 : 860} height={isReel ? 520 : 590} size={54} boxes rows={s.rows.map((r) => ({ text: r.text, p: run(r, 18), done: run({ ...r, delay: (r.delay ?? 0) + 0.7 }, 8) }))} /></div>
    </div>
  );
};
