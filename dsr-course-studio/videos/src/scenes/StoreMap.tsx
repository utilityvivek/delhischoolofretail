import React from 'react';
import { Easing, interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { KineticText } from '../components/KineticText';
import { useLayout, useScene } from '../context';
import { P } from '../illustrations/palette';
import type { FilmCue, Scene } from '../types';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const INKB = '#23406E';
type Pl = Extract<Scene, { type: 'storemap' }>['stops'][number]['place'];
// where each place sits on the page, its room outline, and where the walking line stops
const ROOMS: Record<Pl, { x: number; y: number; w: number; h: number }> = {
  entrance: { x: 106, y: 486, w: 236, h: 98 },
  sections: { x: 440, y: 246, w: 330, h: 150 },
  trial: { x: 1136, y: 66, w: 300, h: 120 },
  billing: { x: 836, y: 462, w: 300, h: 126 },
  display: { x: 440, y: 462, w: 326, h: 126 },
  stock: { x: 106, y: 66, w: 296, h: 136 },
  washroom: { x: 540, y: 66, w: 330, h: 96 },
  exit: { x: 1200, y: 470, w: 232, h: 112 },
};
const mid = (r: { x: number; y: number; w: number; h: number }) => ({ px: r.x + r.w / 2, py: r.y + r.h / 2, up: r.y < 120 ? -(r.h / 2 + 16) : r.h / 2 + 6, side: r.w / 2 - 6 }); // where Rohit waits: a corner of the room, always on the page
const wob = (x: number, y: number, w: number, h: number, k: number) => { const j = (n: number) => 4 * Math.sin(k * 7.3 + n * 2.1); return `M${x + j(1)} ${y + j(2)} Q${x + w / 2} ${y + j(3) * 1.4} ${x + w + j(4)} ${y + j(5)} Q${x + w + j(6)} ${y + h / 2} ${x + w + j(7)} ${y + h + j(8)} Q${x + w / 2} ${y + h + j(9) * 1.4} ${x + j(10)} ${y + h + j(11)} Q${x + j(12)} ${y + h / 2} ${x + j(1)} ${y + j(2)} Z`; };

export const StoreMap: React.FC<{ scene: Extract<Scene, { type: 'storemap' }> }> = ({ scene: s }) => {
  const { frame, fps, at, duration } = useScene(), { isReel } = useLayout();
  const f = (c?: FilmCue) => (c ? (s.still && !c.at ? -999 : at(c.at, 0) + Math.round((c.delay ?? 0) * fps)) : Infinity);
  const run = (a: number, d: number) => interpolate(frame - a, [0, d], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const pop = (a: number) => (frame < a ? 0 : spring({ frame: frame - a, fps, config: SPRING.snappy }));
  const T = s.stops.map((q) => f(q));
  // the line walks between stops, arriving as each place is named
  const pts = s.stops.map((q) => mid(ROOMS[q.place])), leg = pts.map((q, i) => (i ? Math.min(26, Math.max(10, T[i] - T[i - 1] - 6)) : 1));
  let cur = { x: pts[0].px + pts[0].side, y: pts[0].py - pts[0].up }; const segs: { d: string; p: number }[] = [];
  for (let i = 1; i < pts.length; i++) {
    const a = pts[i - 1], b = pts[i], p = s.still ? 1 : run(T[i] - leg[i], leg[i]), mx = (a.px + b.px) / 2 + (i % 2 ? 30 : -30), my = (a.py + b.py) / 2 + (i % 2 ? 26 : -22);
    const soft = (q: number) => { const c = Math.max(0, Math.min(1, q)); return c * c * (3 - 2 * c); }, leave = 1 - soft(p / 0.3), come = soft((p - 0.72) / 0.28); // on the line between rooms
    if (p > 0) { segs.push({ d: `M${a.px} ${a.py} Q${mx} ${my} ${b.px} ${b.py}`, p }); const u = 1 - p; cur = { x: u * u * a.px + 2 * u * p * mx + p * p * b.px + a.side * leave + b.side * come, y: u * u * a.py + 2 * u * p * my + p * p * b.py - a.up * leave - b.up * come + 30 * (1 - leave - come) }; }
  }
  const alert = run(f(s.alert), 14), slip = s.slip ? pop(f(s.slip)) : 0, zoom = s.alert ? run(f(s.alert) - 2, 22) : 0, drift = interpolate(frame, [0, duration], [0, 1], clamp);
  const cam = isReel ? 'scale(0.62)' : `translate(${-zoom * 212}px, ${-zoom * 78}px) scale(${1 + zoom * 0.3 + (s.still ? 0.05 * drift : 0)})`;
  const steps = segs.length && !s.still && segs[segs.length - 1].p < 1 ? Math.abs(Math.sin(frame / 2.6)) * 7 : 0;
  return (
    <div style={{ position: 'relative', width: isReel ? 940 : 1560, height: isReel ? 940 : 650, overflow: 'hidden', borderRadius: 32, border: `2px solid ${C.borderStrong}`, background: '#7E2D3A', boxShadow: '0 40px 80px -48px rgba(21,23,28,0.35)' }}>
      <div style={{ position: 'absolute', inset: 0, transform: cam, transformOrigin: isReel ? '0 0' : '50% 50%' }}>
        <svg width={1560} height={650} viewBox="0 0 1560 650" style={{ overflow: 'visible' }}>
          <rect x={16} y={14} width={1528} height={622} rx={14} fill="#FFFDF6" />{Array.from({ length: 13 }, (_, i) => <path key={i} d={`M24 ${58 + i * 46} H1536`} stroke="#E3E8ED" strokeWidth={2} />)}
          <path d="M780 14 V636" stroke="#D9CFB8" strokeWidth={3} /><rect x={752} y={14} width={56} height={622} fill="url(#fold)" /><defs><linearGradient id="fold"><stop offset="0" stopColor="#000" stopOpacity={0} /><stop offset="0.5" stopColor="#000" stopOpacity={0.08} /><stop offset="1" stopColor="#000" stopOpacity={0} /></linearGradient></defs>
          <path d={wob(70, 44, 1400, 562, 3)} fill="none" stroke={INKB} strokeWidth={6} strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - (s.still ? 1 : run(2, 26))} />
          {segs.map((g, i) => <g key={i}><path d={g.d} stroke={C.ink} strokeWidth={17} fill="none" strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - g.p} opacity={0.9} /><path d={g.d} stroke={C.lime} strokeWidth={10} fill="none" strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - g.p} /></g>)}
          {s.stops.map((q, i) => {
            const r = ROOMS[q.place], p = s.still ? 1 : run(T[i] - 6, 14), t = s.still ? 1 : pop(T[i]), ex = q.place === 'exit';
            return (
              <g key={q.place} opacity={p > 0 ? 1 : 0}>
                <path d={wob(r.x, r.y, r.w, r.h, i + 1)} fill={ex ? '#E4F3E6' : '#FFFFFF'} stroke={ex ? '#1F8A46' : INKB} strokeWidth={5} strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} fillOpacity={p} />
                <text x={r.x + r.w / 2} y={r.y + (q.who ? r.h * 0.4 : r.h * 0.6) + 6} textAnchor="middle" fontFamily="Caveat" fontWeight={700} fontSize={50} fill={ex ? '#1F6E3B' : INKB} opacity={t}>{q.label}</text>
                {q.who ? <g transform={`translate(${r.x + r.w / 2} ${r.y + r.h - 32}) scale(${t})`}><rect x={-q.who.length * 6.7 - 18} y={-19} width={q.who.length * 13.4 + 36} height={39} rx={19} fill={C.ink} /><text textAnchor="middle" y={8} fontFamily={FONT} fontWeight={680} fontSize={24} fill={C.surface}>{q.who}</text></g> : null}
              </g>
            );
          })}
          {alert > 0 ? <path d="M1168 452 Q1300 410 1432 456 Q1470 530 1420 598 Q1290 630 1176 594 Q1130 520 1196 446" fill="none" stroke="#C2412B" strokeWidth={11} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - alert} /> : null}
          {/* Rohit, small, walking the line */}
          {!s.still ? <g transform={`translate(${cur.x} ${cur.y - 30 - steps}) scale(0.72)`}><ellipse cx={0} cy={44 + steps} rx={24} ry={6} fill={C.ink} opacity={0.2} /><circle r={42} fill={C.surface} stroke={C.ink} strokeWidth={6} /><circle r={27} cy={3} fill={P.skin[1]} /><path d="M-28 2 Q-30 -33 0 -33 Q30 -33 28 2 Q24 -14 12 -18 Q-10 -12 -28 2 Z" fill={P.hair} /><g stroke={C.ink} strokeWidth={3} fill="none"><circle cx={-10} cy={4} r={8} /><circle cx={10} cy={4} r={8} /><path d="M-2 3 H2" /></g><path d="M-7 18 Q0 23 7 18" stroke={C.ink} strokeWidth={3.500} fill="none" strokeLinecap="round" /></g> : null}
          {s.manager ? <g transform={`translate(1290 300) scale(${pop(f(s.manager))})`}><rect x={-s.manager.text.length * 7 - 24} y={-26} width={s.manager.text.length * 14 + 48} height={54} rx={27} fill={C.lime} /><text textAnchor="middle" y={10} fontFamily={FONT} fontWeight={700} fontSize={26} fill={C.ink}>{s.manager.text}</text></g> : null}
          {/* the slip, taped beside the map */}
          {s.slip ? <g transform={`translate(970 ${316 - (1 - slip) * 120}) rotate(${-5 + (1 - slip) * 14}) scale(${0.7 + 0.42 * slip})`} opacity={Math.min(1, slip * 1.6)}><rect x={-136} y={-74} width={272} height={150} rx={4} fill={C.ink} opacity={0.12} transform="translate(6 9)" /><rect x={-136} y={-74} width={272} height={150} rx={4} fill="#FBF1CD" /><path d="M-136 1 H136" stroke="#E2CF93" strokeWidth={2.500} />{s.slip.lines.map((l, i) => <text key={i} x={0} y={-16 + i * 66} textAnchor="middle" fontFamily="Caveat" fontWeight={700} fontSize={50} fill={INKB}>{l}</text>)}<rect x={-44} y={-94} width={88} height={34} fill="#D9E6EE" opacity={0.85} transform="rotate(-4)" /></g> : null}
        </svg>
      </div>
    </div>
  );
};

/** A real ten-second count: the viewer answers before it runs out. */
export const TenSeconds: React.FC<{ scene: Extract<Scene, { type: 'tenseconds' }> }> = ({ scene: s }) => {
  const { frame, fps, at } = useScene(), { isReel } = useLayout();
  const f = (c: FilmCue) => at(c.at, 0) + Math.round((c.delay ?? 0) * fps), total = s.seconds ?? 10, t = Math.max(0, Math.min(total, (frame - f(s.start)) / fps)), left = Math.ceil(total - t);
  let k = 0; while (k + 1 < s.asks.length && f(s.asks[k + 1]) <= frame) k++;
  const R = 190, tick = t > 0 && t < total ? 1 + 0.05 * Math.max(0, 1 - ((t % 1) * fps) / 6) : 1, low = left <= 3 && t > 0, inn = spring({ frame, fps, config: SPRING.soft });
  return (
    <div style={{ display: 'flex', flexDirection: isReel ? 'column' : 'row', alignItems: 'center', justifyContent: 'space-between', gap: 60, width: '100%', padding: '0 40px' }}>
      <div style={{ width: isReel ? 840 : 960, minHeight: 320 }}>
        <div style={{ display: 'inline-block', background: C.ink, color: C.lime, borderRadius: 999, padding: '10px 28px 14px', fontFamily: FONT, fontSize: 36, fontWeight: 690, marginBottom: 28 }}>{s.kicker}</div>
        <KineticText key={k} text={s.asks[k].text} highlight={s.asks[k].hl} size={isReel ? 100 : 124} delay={f(s.asks[k])} stagger={3} />
      </div>
      <svg width={R * 2 + 60} height={R * 2 + 60} viewBox={`${-R - 30} ${-R - 30} ${R * 2 + 60} ${R * 2 + 60}`} style={{ transform: `scale(${inn * tick})`, flexShrink: 0 }}>
        <circle r={R} fill={C.surface} stroke={C.border} strokeWidth={30} /><circle r={R} fill="none" stroke={low ? '#C2412B' : C.lime} strokeWidth={30} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={t / total} transform="rotate(-90) scale(1 -1)" />
        <text textAnchor="middle" y={66} fontFamily={FONT} fontWeight={800} fontSize={190} letterSpacing={-8} fill={low ? '#C2412B' : C.ink}>{left}</text>
      </svg>
    </div>
  );
};
