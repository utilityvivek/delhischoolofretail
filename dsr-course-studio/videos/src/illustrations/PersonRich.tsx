import React from 'react';
import { staticFile } from 'remotion';
import { P } from './palette';
import { LiveMouth, type Arms, type PersonPose, type PersonStyle } from './Person';

// The same people as Person.tsx, drawn with more detail: real hands, their own hairstyles, cloth with
// folds, prints and borders, and a walk where the feet stay planted. Same size, feet at (0, 0), same poses.
// Switched on by "people": "detailed" in lesson.json; older lessons keep the simple drawing.

const INK = '#15171C', GOLD = '#D9A441', TAU = Math.PI * 2;
const hexs = (s: string) => { const m = s.match(/^rgb\((\d+),(\d+),(\d+)\)/); if (m) return [+m[1], +m[2], +m[3]]; const v = s.replace('#', ''), f = v.length === 3 ? v.split('').map((c) => c + c).join('') : v; return [0, 2, 4].map((i) => parseInt(f.slice(i, i + 2), 16)); };
const mix = (a: string, b: string, t: number) => { const p = hexs(a), q = hexs(b); return `rgb(${p.map((c, i) => Math.round(c + (q[i] - c) * t)).join(',')})`; };
const shade = (h: string, t = 0.16) => mix(h, '#000000', t), tint = (h: string, t = 0.2) => mix(h, '#FFFFFF', t);
const lum = (h: string) => { const [r, g, b] = hexs(h); return (0.3 * r + 0.59 * g + 0.11 * b) / 255; };
const c01 = (v: number) => Math.max(0, Math.min(1, v)), lerp = (a: number, b: number, t: number) => a + (b - a) * t;

type V = { x: number; y: number };
type Pt = { x: number; y: number; ex: number; ey: number; hx: number; hy: number };
const limb = (x: number, y: number, angle: number, len: number, elbow: number): Pt => { const a = (angle * Math.PI) / 180, h = len / 2, ex = x + Math.sin(a) * h, ey = y + Math.cos(a) * h, b = a + (elbow * Math.PI) / 180; return { x, y, ex, ey, hx: ex + Math.sin(b) * h, hy: ey + Math.cos(b) * h }; };
const at = (a: V, b: V, t: number): V => ({ x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t });
const n1 = (v: number) => v.toFixed(1);
/** a limb segment that narrows, with round ends */
const taper = (a: V, b: V, ra: number, rb: number) => { const d = Math.hypot(b.x - a.x, b.y - a.y) || 1, nx = -(b.y - a.y) / d, ny = (b.x - a.x) / d; return `M${n1(a.x + nx * ra)} ${n1(a.y + ny * ra)} L${n1(b.x + nx * rb)} ${n1(b.y + ny * rb)} A${n1(rb)} ${n1(rb)} 0 0 0 ${n1(b.x - nx * rb)} ${n1(b.y - ny * rb)} L${n1(a.x - nx * ra)} ${n1(a.y - ny * ra)} A${n1(ra)} ${n1(ra)} 0 0 0 ${n1(a.x + nx * ra)} ${n1(a.y + ny * ra)} Z`; };
/** a band across a segment, for cuffs and borders */
const band = (a: V, b: V, t0: number, t1: number, r0: number, r1: number) => { const p = at(a, b, t0), q = at(a, b, t1), d = Math.hypot(b.x - a.x, b.y - a.y) || 1, nx = -(b.y - a.y) / d, ny = (b.x - a.x) / d; return `M${n1(p.x + nx * r0)} ${n1(p.y + ny * r0)} L${n1(q.x + nx * r1)} ${n1(q.y + ny * r1)} L${n1(q.x - nx * r1)} ${n1(q.y - ny * r1)} L${n1(p.x - nx * r0)} ${n1(p.y - ny * r0)} Z`; };
const Ln: React.FC<{ d: string; c: string; w?: number; o?: number; dash?: string }> = ({ d, c, w = 2.4, o = 1, dash }) => <path d={d} stroke={c} strokeWidth={w} fill="none" strokeLinecap="round" strokeLinejoin="round" opacity={o} strokeDasharray={dash} />;

// ---------- hands
export type HandShape = 'relax' | 'open' | 'stop' | 'point' | 'grip' | 'fist' | 'pinch' | 'flat' | 'thumb' | 'one' | 'two' | 'three';
/** A hand at the end of a forearm. +x is the way the forearm points; `th` is the thumb's side (-1 or 1). */
const HandR: React.FC<{ x: number; y: number; ang: number; skin: string; shape: HandShape; r: number; th: number; flex?: number; nails?: string }> = ({ x, y, ang, skin, shape, r, th, flex = 0, nails }) => {
  const line = shade(skin, 0.26), soft = shade(skin, 0.13), pale = nails ?? tint(skin, 0.26), palmUp = shape === 'open' || shape === 'stop';
  const Y = (i: number) => th * r * (0.63 - i * 0.42); // 0 index … 3 little finger
  const len = [1.12, 1.32, 1.22, 0.95], fw = r * 0.42;
  const straight = shape === 'open' || shape === 'stop' ? [1, 1, 1, 1] : shape === 'flat' ? [1, 1, 1, 1] : shape === 'point' || shape === 'one' ? [1, 0, 0, 0] : shape === 'two' ? [1, 1, 0, 0] : shape === 'three' ? [1, 1, 1, 0] : [0, 0, 0, 0];
  const spread = shape === 'open' ? 0.36 : shape === 'stop' ? 0.2 : shape === 'two' ? 0.34 : shape === 'three' ? 0.28 : 0.04;
  const fingers = [3, 2, 1, 0].map((i) => {
    const y0 = Y(i), bx = r * 0.62;
    if (shape === 'relax') { // loosely curved, side by side
      const l = r * len[i] * 1.12, bend = th * r * (0.2 + 0.12 * flex), mx = bx + l * 0.55, my = y0 + bend * 0.4, tx = bx + l, ty = y0 + bend * 1.5;
      return { i, d: `M${n1(bx - r * 0.3)} ${n1(y0)} Q${n1(mx)} ${n1(my)} ${n1(tx)} ${n1(ty)}`, tx, ty, nail: true };
    }
    if (straight[i]) {
      const l = r * len[i] * (shape === 'flat' ? 0.95 : 1.12) * (1 - 0.1 * flex), a = -th * (i - 1.4) * spread, tx = bx + Math.cos(a) * l, ty = y0 + Math.sin(a) * l + (shape === 'open' ? th * flex * 2 : 0);
      return { i, d: `M${n1(bx - r * 0.3)} ${n1(y0)} Q${n1(bx + l * 0.5)} ${n1(y0 + Math.sin(a) * l * 0.42)} ${n1(tx)} ${n1(ty)}`, tx, ty, nail: !palmUp };
    }
    return null;
  }).filter(Boolean) as { i: number; d: string; tx: number; ty: number; nail: boolean }[];
  const curled = [0, 1, 2, 3].filter((i) => shape === 'grip' || shape === 'fist' || shape === 'thumb' || shape === 'pinch' || ((shape === 'point' || shape === 'one' || shape === 'two' || shape === 'three') && !straight[i]));
  const thumb = shape === 'thumb' ? `M${n1(r * 0.05)} ${n1(th * r * 0.55)} Q${n1(r * 0.1)} ${n1(th * r * 1.2)} ${n1(r * 0.02)} ${n1(th * r * 1.95)}`
    : shape === 'open' ? `M${n1(-r * 0.05)} ${n1(th * r * 0.55)} Q${n1(r * 0.3)} ${n1(th * r * 1.3)} ${n1(r * 0.86)} ${n1(th * r * 1.58)}`
    : shape === 'stop' ? `M${n1(-r * 0.05)} ${n1(th * r * 0.55)} Q${n1(r * 0.3)} ${n1(th * r * 1.25)} ${n1(r * 0.95)} ${n1(th * r * 1.36)}`
    : shape === 'flat' ? `M${n1(-r * 0.05)} ${n1(th * r * 0.6)} Q${n1(r * 0.5)} ${n1(th * r * 1.08)} ${n1(r * 1.1)} ${n1(th * r * 1.04)}`
    : shape === 'relax' ? `M${n1(-r * 0.1)} ${n1(th * r * 0.62)} Q${n1(r * 0.5)} ${n1(th * r * 1.12)} ${n1(r * 1.16)} ${n1(th * r * 1.0)}`
    : `M${n1(-r * 0.05)} ${n1(th * r * 0.62)} Q${n1(r * 0.6)} ${n1(th * r * 0.95)} ${n1(r * 0.98)} ${n1(th * r * (shape === 'pinch' ? 0.62 : 0.24))}`;
  const Thumb = <g><path d={thumb} stroke={line} strokeWidth={r * 0.5 + 2.2} strokeLinecap="round" fill="none" opacity={0.55} /><path d={thumb} stroke={skin} strokeWidth={r * 0.5} strokeLinecap="round" fill="none" /></g>;
  const palm = `M${n1(-r * 0.55)} ${n1(-r * 0.5)} Q${n1(r * 0.1)} ${n1(-r * 0.98)} ${n1(r * 0.86)} ${n1(-r * 0.86)} Q${n1(r * 1.12)} 0 ${n1(r * 0.86)} ${n1(r * 0.86)} Q${n1(r * 0.1)} ${n1(r * 0.98)} ${n1(-r * 0.55)} ${n1(r * 0.5)} Z`;
  const early = shape === 'relax' || shape === 'flat' ? null : shape === 'open' || shape === 'stop' ? Thumb : null;
  return (
    <g transform={`translate(${n1(x)} ${n1(y)}) rotate(${n1(ang)})`}>
      {early}
      {fingers.map((q) => <g key={q.i}><path d={q.d} stroke={line} strokeWidth={fw + 2.2} strokeLinecap="round" fill="none" opacity={0.6} /><path d={q.d} stroke={skin} strokeWidth={fw} strokeLinecap="round" fill="none" /></g>)}
      <path d={palm} fill={skin} />
      {curled.map((i) => <g key={i}><rect x={r * 0.42} y={Y(i) - r * 0.215} width={r * (0.86 - 0.05 * Math.abs(i - 1))} height={r * 0.43} rx={r * 0.21} fill={skin} stroke={line} strokeWidth={1.3} strokeOpacity={0.6} /><path d={`M${n1(r * 0.86)} ${n1(Y(i) - r * 0.1)} v${n1(r * 0.2)}`} stroke={line} strokeWidth={1.3} opacity={0.45} /></g>)}
      {fingers.filter((q) => q.nail).map((q) => <ellipse key={q.i} cx={q.tx - r * 0.02} cy={q.ty} rx={r * 0.13} ry={r * 0.1} fill={pale} />)}
      {palmUp ? <g><Ln d={`M${n1(r * 0.7)} ${n1(-r * 0.5)} Q${n1(r * 0.28)} ${n1(-r * 0.1)} ${n1(r * 0.62)} ${n1(r * 0.52)}`} c={line} w={1.4} o={0.5} /><Ln d={`M${n1(r * 0.16)} ${n1(th * r * 0.6)} Q${n1(r * 0.4)} ${n1(th * r * 0.05)} ${n1(-r * 0.14)} ${n1(-th * r * 0.34)}`} c={line} w={1.4} o={0.5} /></g> : shape === 'relax' || shape === 'flat' ? <g>{[0.42, 0, -0.42].map((k) => <Ln key={k} d={`M${n1(r * 0.6)} ${n1(k * r)} h${n1(r * 0.18)}`} c={line} w={1.3} o={0.35} />)}</g> : null}
      {early ? null : <g>{Thumb}{shape === 'open' ? null : <ellipse cx={shape === 'thumb' ? r * 0.02 : r * (shape === 'relax' ? 1.13 : shape === 'flat' ? 1.08 : 0.95)} cy={th * r * (shape === 'thumb' ? 2.0 : shape === 'relax' ? 1.0 : shape === 'flat' ? 1.04 : shape === 'pinch' ? 0.62 : 0.26)} rx={r * 0.14} ry={r * 0.13} fill={pale} />}</g>}
      <path d={`M${n1(-r * 0.5)} ${n1(-r * 0.46)} Q${n1(-r * 0.3)} 0 ${n1(-r * 0.5)} ${n1(r * 0.46)}`} stroke={soft} strokeWidth={2} fill="none" opacity={0.6} />
    </g>
  );
};

// ---------- walking: where a foot is at `ph` (0..1) of its cycle, forward positive
const footAt = (ph: number, range: number, stance: number, lift: number) => {
  const p = ((ph % 1) + 1) % 1, OFF = 40;
  if (p < stance) { const u = p / stance, off = c01((u - 0.7) / 0.3) ** 2; return { x: range * (0.5 - u), y: 18 * off, a: u < 0.14 ? 20 * (1 - u / 0.14) : -OFF * off, down: true }; }
  const u = (p - stance) / (1 - stance), e = u * u * (3 - 2 * u); return { x: range * (e - 0.5), y: 18 * (1 - u) ** 2 + lift * Math.sin(Math.PI * u), a: lerp(-OFF, 20, e), down: false };
};
const knee = (h: V, f: V, l1: number, l2: number, dir: number): V => { const dx = f.x - h.x, dy = f.y - h.y, d = Math.min(l1 + l2 - 0.2, Math.hypot(dx, dy)), a = Math.atan2(dy, dx), b = Math.acos(Math.max(-1, Math.min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))); return { x: h.x + Math.cos(a - dir * b) * l1, y: h.y + Math.sin(a - dir * b) * l1 }; };

export const PersonRich: React.FC<{ style: PersonStyle; pose: PersonPose; x: number; y: number; scale?: number; flip?: boolean }> = ({ style: base0, pose, x, y, scale = 1, flip = false }) => {
  const style: PersonStyle = base0.rich ? { ...base0, ...base0.rich } : base0;
  const uid = React.useId().replace(/[^a-zA-Z0-9]/g, ''), url = (s: string) => `url(#${s}${uid})`;
  const { look = 'forward', mouth = 'neutral', walk, talkPhase = 0 } = pose;
  const talking = mouth === 'talk', walking = walk !== undefined;
  const calm = (a?: Arms): Arms => (talking && !walking && (!a || a === 'down' || a === 'open') ? 'clasp' : a ?? 'down');
  const armsTo = calm(pose.arms), armT = pose.from !== undefined ? pose.t ?? 1 : 1, arms: Arms = armT < 0.5 ? calm(pose.from) : armsTo;
  const f = !!style.female, assoc = style.role === 'associate', skin = style.skin, skinSh = shade(skin, 0.14), top = style.top, bot = style.bottom;
  const outfit = style.outfit ?? (style.kurta ? 'kurta' : style.collar ? 'shirt' : assoc ? 'polo' : 'tee'), hc = style.hairColor ?? (style.hair === 'grey' ? '#B9BBC2' : P.hair);
  const hipY = -175, shY = -330, headY = -392, topY = shY - 14, sw = f ? 55 : 64, ww = f ? 43 : 55, armLen = 165, handR = f ? 13 : 14.500;

  // ---------- which way the body faces, and the gait
  const turn = pose.turn ?? (look === 'left' ? -1 : look === 'right' ? 1 : 0), amt = walking ? pose.walkAmt ?? 1 : 0, gait = pose.gait ?? 0, dir = pose.dir || (turn < 0 ? -1 : 1);
  const sq = 1 - 0.1 * Math.abs(turn) - 0.1 * amt, cx = turn * 8 + dir * amt * 5; // narrower and shifted as they turn
  const ph = (walk ?? 0) / TAU, stance = lerp(0.6, 0.36, gait), range = (pose.stride ?? 205) * stance, lift = lerp(16, 46, gait);
  const LEG = 171.5, over = (fx: number) => 171 - Math.sqrt(Math.max(1, (LEG * 0.998) ** 2 - fx * fx)), half = (((ph * 2) % 1) + 1) % 1, late = c01((half - 0.62) / 0.38), bobW = lerp(over(range * (0.5 - (half * 0.5) / stance)), over(range / 2), late * late * (3 - 2 * late)), bobR = 11 - 22 * Math.abs(Math.sin(TAU * (ph + 0.18)));
  const drop = amt * (walking && !pose.dir ? 5 * Math.abs(Math.cos(TAU * ph)) : lerp(bobW, bobR, gait)), cy1 = Math.cos(TAU * ph), swingH = walking ? Math.sin(TAU * ph) * amt : 0; // swingH moves hair, cloth and bags
  const lean = (pose.lean ?? 0) + dir * amt * lerp(1.6, 9, gait);

  // ---------- arms: the same poses as the simple figure, plus a few new gestures
  const ax = (sw - (f ? 12 : 13)) * sq, ay = shY + 20, g = talkPhase * 0.17, beat = (o: number) => (talking ? Math.sin(g + o) : 0);
  const place = (sx: number, ex: number, ey: number, hx: number, hy: number): Pt => ({ x: sx, y: ay, ex: sx + ex, ey: ay + ey, hx: sx + hx, hy: ay + hy });
  const joints = (a: Arms): { L: Pt; Rt: Pt } => {
    const w = 0.7 * Math.sin((pose.breathe ?? 0) * 0.7);
    let L = limb(-ax, ay, 9 + w, armLen, -9), Rt = limb(ax, ay, -9 - w, armLen, 9);
    if (walking) { // opposite to the leg on the same side; the near arm belongs to the near leg
      const s = lerp(19, 40, gait) * amt, el = lerp(lerp(8, 13, amt), 84, gait * amt), near = dir > 0 ? 1 : -1, l = -cy1 * near, r = cy1 * near;
      L = limb(-ax, ay, lerp(9, 0, amt) + dir * s * l, armLen, lerp(-9, dir * (el + 7 * Math.max(0, l)), amt)); Rt = limb(ax, ay, lerp(-9, 0, amt) + dir * s * r, armLen, lerp(9, dir * (el + 7 * Math.max(0, r)), amt));
    }
    if (a === 'fold') { L = place(-ax, -10, 76, 62, 62); Rt = place(ax, 10, 76, -58, 74); }
    else if (a === 'open' || a === 'welcome') { const b = 4 * beat(0); L = place(-ax, -34, 62, -78 - b, 50 - b); Rt = place(ax, 34, 62, 78 + b, 50 - b); }
    else if (a === 'wave') Rt = place(ax, 44, 8, 52 + 16 * Math.sin(talkPhase * 0.5), -72);
    else if (a === 'bag') { if (!walking) L = limb(-ax, ay, 5, armLen, -3); }
    else if (a === 'bill' || a === 'show' || a === 'coupon') Rt = place(ax, 40, 66, 26, -14);
    else if (a === 'explain') { const l = beat(0), r = beat(Math.PI); L = place(-ax, -16, 76, 14 - 10 * l, 86 - 18 * l); Rt = place(ax, 16, 76, -14 + 10 * r, 86 - 18 * r); }
    else if (a === 'emphasis') { const b = beat(0), s = talking ? Math.max(0, Math.sin(g * 0.35)) : 0; Rt = place(ax, 16, 76, 28 + 6 * b + 34 * s, 52 - 16 * Math.abs(b) - 10 * s); }
    else if (a === 'phone') Rt = place(ax, 46, 32, 2, headY + 12 - ay);
    else if (a === 'box') { L = place(-ax, -14, 80, 22, 120); Rt = place(ax, 14, 80, -22, 120); }
    else if (a === 'clasp') { const b = Math.max(0, beat(0)); L = place(-ax, -8, 82, 42 - 16 * b, 116 - 16 * b); Rt = place(ax, 8, 82, -38 + 16 * b, 112 - 16 * b); }
    else if (a === 'raise') Rt = place(ax, 36, 20, 30 + 3 * Math.sin(talkPhase * 0.16), -70 + 2 * Math.sin(talkPhase * 0.23));
    else if (a === 'chest') { const b = beat(0); Rt = place(ax, 20, 74, -40 + 3 * b, 46 - 5 * Math.max(0, b)); }
    else if (a === 'invite') { const b = beat(0); Rt = place(ax, 34, 60, 84 + 5 * b, 38 - 6 * b); }
    else if (a === 'text') { L = place(-ax, -10, 76, 40, 68); Rt = place(ax, 10, 76, -33, 64); }
    else if (a === 'write') { const q = talkPhase * 0.55; L = place(-ax, -12, 78, 34, 104); Rt = place(ax, 14, 76, -44 + 7 * Math.sin(q * 0.31), 84 + 3 * Math.sin(q)); }
    else if (a === 'reach') Rt = place(ax, 56, -46, 96, -142);
    else if (a === 'watch') { L = place(-ax, -22, 70, 40, 56); Rt = place(ax, 14, 80, -26, 112); }
    else if (a === 'hair') Rt = place(ax, 44, -22, -4 + 9 * Math.sin(talkPhase * 0.2), -128 + 5 * Math.cos(talkPhase * 0.2));
    else if (a === 'carry') { L = place(-ax, -14, 80, 26, 116); Rt = place(ax, 14, 80, -26, 116); }
    else if (a === 'point') { L = place(-ax, -52, 30, -108, 4); Rt = place(ax, 12, 78, -30, 104); }
    else if (a === 'namaste') { L = place(-ax, -14, 72, 47, 34); Rt = place(ax, 14, 72, -47, 34); }
    else if (a === 'count1' || a === 'count2' || a === 'count3') { const b = beat(0); Rt = place(ax, 34, 60, 46, -28 - 5 * Math.max(0, b)); }
    else if (a === 'thumb') { const b = beat(0); Rt = place(ax, 26, 70, -26, 42 - 4 * b); }
    else if (a === 'stop') Rt = place(ax, 34, 62, 44, -20);
    else if (a === 'think') { L = place(-ax, -8, 80, 62, 88); Rt = place(ax, 6, 80, -40, -4); }
    else if (a === 'hips') { L = place(-ax, -44, 66, 6, 122); Rt = place(ax, 44, 66, -6, 122); }
    return { L, Rt };
  };
  let { L, Rt } = joints(armsTo);
  if (armT < 1) { const A = joints(calm(pose.from)), lp = (p: Pt, q: Pt): Pt => { const m = (k: keyof Pt) => p[k] + (q[k] - p[k]) * armT; return { x: m('x'), y: m('y'), ex: m('ex'), ey: m('ey'), hx: m('hx'), hy: m('hy') }; }; L = lp(A.L, L); Rt = lp(A.Rt, Rt); }
  if (pose.shake) { const s = pose.shake, w = (q: number) => s * (1.7 * Math.sin(talkPhase * 2.3 + q) + 0.9 * Math.sin(talkPhase * 3.7 + q * 2)); L = { ...L, hx: L.hx + w(0) * 0.5, hy: L.hy + w(0) }; Rt = { ...Rt, hx: Rt.hx + w(1) * 0.5, hy: Rt.hy + w(1) }; }

  const holds = pose.item, two = arms === 'text' || arms === 'carry' || arms === 'box';
  const SH: Partial<Record<Arms, [HandShape, HandShape]>> = { fold: ['flat', 'flat'], open: ['open', 'open'], welcome: ['open', 'open'], wave: ['relax', 'stop'], bag: ['fist', 'relax'], bill: ['relax', 'grip'], show: ['relax', 'grip'], coupon: ['relax', 'grip'], explain: ['open', 'open'], emphasis: ['relax', 'open'], phone: ['relax', 'grip'], box: ['grip', 'grip'], clasp: ['flat', 'flat'], raise: ['relax', 'stop'], chest: ['relax', 'flat'], invite: ['relax', 'open'], text: ['grip', 'grip'], write: ['grip', 'pinch'], reach: ['relax', 'open'], watch: ['fist', 'relax'], hair: ['relax', 'flat'], carry: ['grip', 'grip'], point: ['point', 'relax'], count1: ['relax', 'one'], count2: ['relax', 'two'], count3: ['relax', 'three'], thumb: ['relax', 'thumb'], stop: ['relax', 'stop'], think: ['flat', 'one'], hips: ['flat', 'flat'] };
  const [shL, shR] = SH[arms] ?? [holds === 'carrybag' && !two ? 'relax' : 'relax', holds === 'carrybag' && !two ? 'fist' : 'relax'];
  const flex = talking ? 0.5 + 0.5 * Math.sin(g * 2.1) : 0.3;

  // ---------- one arm: skin, sleeve, cuff, folds, bangles or watch, hand
  const kurtaS = outfit === 'kurti', shortS = outfit === 'polo' || outfit === 'tee', far = shade(top, 0.09);
  const arm = (p: Pt, side: 'l' | 'r', isFar = false) => {
    const S = { x: p.x, y: p.y }, E = { x: p.ex, y: p.ey }, H = { x: p.hx, y: p.hy }, ang = (Math.atan2(p.hy - p.ey, p.hx - p.ex) * 180) / Math.PI;
    const down = ang > 55 && ang < 125, up = ang < -50 && ang > -130, th = down ? (walking ? dir * -1 : side === 'l' ? -1 : 1) : up ? (side === 'r' ? -1 : 1) : p.hx > p.ex ? -1 : 1;
    const U = f ? 11 : 12.5, Eb = f ? 9.6 : 11, Wr = f ? 6.8 : 8, body = isFar ? far : top, sk = isFar ? shade(skin, 0.06) : skin, d = shade(top, lum(top) < 0.2 ? 0.35 : 0.17), hi = tint(top, 0.14);
    const wristAt = at(E, H, 0.8), shp = side === 'l' ? shL : shR, bx = (t: number, r: number) => band(E, H, t, t + 0.045, r, r);
    return (
      <g key={side}>
        {isFar ? null : <g transform={`scale(${sq.toFixed(3)} 1)`}><g clipPath={url('t')}><g transform={`scale(${(1 / sq).toFixed(3)} 1)`} fill="none" stroke="#000000" strokeWidth={shortS ? 4.5 : kurtaS ? 4.5 : 9} opacity={0.2} strokeLinejoin="round"><path d={taper(at(S, E, 0.12), E, U, Eb)} /><path d={taper(E, at(E, H, 0.9), Eb, Wr)} />{shortS ? <path d={taper(at(S, E, 0.1), at(S, E, 0.7), f ? 14.5 : 16.5, f ? 14.5 : 16.5)} /> : kurtaS ? <path d={taper(at(S, E, 0.12), E, 13.5, 12.5)} /> : null}</g></g></g>}
        <path d={taper(S, E, U, Eb)} fill={shortS ? sk : body} /><path d={taper(E, H, Eb, Wr)} fill={shortS || kurtaS ? sk : body} />
        {shortS || kurtaS ? <Ln d={`M${n1(at(E, H, 0.1).x)} ${n1(at(E, H, 0.1).y)} L${n1(at(E, H, 0.62).x)} ${n1(at(E, H, 0.62).y)}`} c={skinSh} w={3} o={0.35} /> : null}
        {shortS ? (() => { const C = at(S, E, 0.66), r0 = f ? 14.500 : 16.500, r1 = f ? 14.5 : 16.500; return <g><path d={taper(S, C, r0, r1 * 0.98)} fill={body} /><path d={band(S, C, 0.8, 1.16, r1 + 0.4, r1 + 1)} fill={outfit === 'polo' ? shade(top, 0.24) : body} />{outfit === 'polo' ? <path d={band(S, C, 1.0, 1.07, r1 + 1, r1 + 1)} fill={style.tipping ?? P.lime} /> : <path d={band(S, C, 0.98, 1.02, r1 + 0.6, r1 + 0.6)} fill={d} />}<Ln d={`M${n1(at(S, C, 0.2).x)} ${n1(at(S, C, 0.2).y)} L${n1(at(S, C, 0.72).x)} ${n1(at(S, C, 0.72).y)}`} c={hi} w={3} o={0.6} /></g>; })() : null}
        {kurtaS ? (() => { const C = at(E, H, 0.5); return <g><path d={taper(S, E, 13.5, 12.500)} fill={body} /><path d={taper(E, C, 12.500, 12)} fill={body} /><path d={band(E, H, 0.4, 0.56, 12.6, 12.6)} fill={style.accent ?? GOLD} /><path d={band(E, H, 0.45, 0.48, 12.6, 12.6)} fill={shade(style.accent ?? GOLD, 0.3)} /><path d={band(E, H, 0.52, 0.535, 12.6, 12.6)} fill={shade(style.accent ?? GOLD, 0.3)} /></g>; })() : null}
        {!shortS && !kurtaS ? <g><path d={taper(S, E, f ? 14 : 16, 14)} fill={body} /><path d={taper(E, at(E, H, 0.9), 14, 11.500)} fill={body} /><path d={band(E, H, 0.76, 0.93, 12.4, 12)} fill={outfit === 'kurta' ? shade(top, 0.08) : tint(top, 0.22)} /><path d={band(E, H, 0.75, 0.77, 12.6, 12.6)} fill={d} /><circle cx={at(E, H, 0.85).x} cy={at(E, H, 0.85).y} r={1.8} fill={outfit === 'kurta' ? '#C9A24B' : d} /></g> : null}
        {!shortS ? <g>{[[0.86, 0.3], [0.98, 0.7]].map(([t, q], i) => { const m = at(S, E, t), n = at(E, H, 0.05 + q * 0.16); return <Ln key={i} d={`M${n1(m.x - 7)} ${n1(m.y + 2)} Q${n1((m.x + n.x) / 2)} ${n1((m.y + n.y) / 2 + 3)} ${n1(n.x + 6)} ${n1(n.y)}`} c={d} w={2} o={0.55} />; })}<Ln d={`M${n1(at(S, E, 0.16).x)} ${n1(at(S, E, 0.16).y)} L${n1(at(S, E, 0.7).x)} ${n1(at(S, E, 0.7).y)}`} c={hi} w={3} o={0.5} /></g> : null}
        <HandR x={p.hx} y={p.hy} ang={ang} skin={sk} shape={shp} r={handR} th={th} flex={flex} nails={style.nails} />
        {style.watch && side === 'l' ? <g transform={`translate(${n1(at(E, H, outfit === 'shirt' || outfit === 'kurta' || outfit === 'jacket' ? 0.95 : 0.84).x)} ${n1(at(E, H, outfit === 'shirt' || outfit === 'kurta' || outfit === 'jacket' ? 0.95 : 0.84).y)}) rotate(${n1(ang)})`}><rect x={-3.6} y={-Wr - 2} width={7.2} height={Wr * 2 + 4} rx={2} fill={style.watchStrap ?? '#3A2A22'} /><circle r={7} fill="#F7F7F2" stroke={GOLD} strokeWidth={2} /><path d="M0 0 V-4 M0 0 L3 1.5" stroke={INK} strokeWidth={1.3} strokeLinecap="round" /></g> : null}
        {(style.bangles ?? []).map((c, i) => <path key={i} d={bx(0.7 + i * 0.055, Wr + 3.4)} fill={c} />)}
        {style.kada && side === 'r' ? <path d={band(E, H, 0.8, 0.86, Wr + 2.6, Wr + 2.6)} fill="#C9CED6" stroke="#8E959F" strokeWidth={1} /> : null}
        {isFar ? null : <circle cx={wristAt.x} cy={wristAt.y} r={0} />}
      </g>
    );
  };

  // ---------- legs
  const legW = f ? 15.5 : 18.5, near = dir > 0 ? 'l' : 'r', denim = P.denim.includes(bot) || style.jeans, bd = shade(bot, lum(bot) < 0.2 ? 0.4 : 0.15), bl = tint(bot, 0.12), slim = outfit === 'kurti';
  const shoeCol = style.shoes ?? (f ? '#6E4A3A' : assoc ? '#22242A' : '#EDEBE4'), sneaker = !assoc && !style.shoes && !f && outfit !== 'kurta';
  const front = walking && !pose.dir; // straight at the camera
  const legOf = (side: 'l' | 'r') => {
    if (front) { const s2 = side === 'l' ? -1 : 1, up = Math.max(0, Math.sin(TAU * ph + (s2 < 0 ? 0 : Math.PI))) * amt, hip2: V = { x: s2 * ww * 0.42, y: hipY + 4 }, foot2: V = { x: s2 * ww * (0.44 - 0.12 * up), y: -20 * up }; return { hip: hip2, foot: foot2, K: { x: lerp(hip2.x, foot2.x, 0.5) + s2 * 4 * up, y: lerp(hip2.y, foot2.y, 0.5) - 6 * up }, a: 0, isNear: true }; }
    const sgn = side === 'l' ? -1 : 1, isNear = side === near, stand: V = { x: sgn * ww * 0.44, y: 0 }, F = footAt(ph + (isNear ? 0 : 0.5), range, stance, lift);
    const hip: V = { x: lerp(sgn * ww * 0.42, sgn * ww * 0.16, amt), y: hipY + 4 }, foot: V = { x: lerp(stand.x, dir * F.x + sgn * 4, amt), y: lerp(0, -drop - F.y, amt) }, K = amt > 0.02 ? knee(hip, foot, LEG / 2, LEG / 2, dir) : at(hip, foot, 0.5);
    return { hip, foot, K, a: F.a * amt, isNear };
  };
  const leg = (side: 'l' | 'r') => {
    const { hip, foot, K, a, isNear } = legOf(side), dim = walking && !isNear, col = dim ? shade(bot, 0.12) : bot, kn = slim ? 12 : f ? 13 : 15.5, hem = slim ? 9.5 : f ? 11.5 : 14, ankle = { x: foot.x, y: foot.y - 14 }, sideOn = amt > 0.35 && !front;
    const sc = dim ? shade(shoeCol, 0.1) : shoeCol, hw = f ? 20 : 25;
    return (
      <g key={side}>
        {/* foot */}
        {sideOn ? (
          <g transform={`translate(${n1(foot.x)} ${n1(foot.y)}) scale(${dir} 1) rotate(${n1(-a)})`}>
            <rect x={-8} y={-26} width={15} height={14} fill={f && !sneaker ? skin : tint(bot, 0.4)} />
            <path d={f ? 'M-13 3 Q-15 -15 -9 -17 Q0 -10 10 -13 Q22 -10 33 -3 Q36 3 32 5 L-10 5 Z' : 'M-14 3 Q-17 -19 -10 -21 L9 -21 Q14 -13 26 -10 Q40 -6 39 3 Q38 6 33 6 L-11 6 Z'} fill={sc} /><path d={f ? 'M-13 2 H34 Q35 6 31 6 H-10 Z' : 'M-14 2 H39 Q39 7 33 7 H-10 Q-14 7 -14 2 Z'} fill={sneaker ? '#FFFFFF' : shade(shoeCol, 0.35)} />
            {f ? <Ln d="M10 -12 Q15 -5 24 -7" c={tint(shoeCol, 0.35)} w={2} /> : <Ln d="M8 -19 l6 5 M12 -14 l7 4 M17 -11 l6 3" c={sneaker ? '#B9BBC2' : tint(shoeCol, 0.4)} w={2} />}
          </g>
        ) : (
          <g transform={`translate(${n1(foot.x)} ${n1(foot.y + 2)}) scale(${side === 'l' ? -1 : 1} 1)`}>
            <path d={f ? 'M-9 -22 h18 v10 h-18 Z' : 'M-11 -24 h22 v10 h-22 Z'} fill={f ? skin : tint(bot, 0.35)} />
            <path d={f ? `M${-hw + 4} 4 Q${-hw} -10 -10 -14 Q0 -8 10 -14 Q${hw + 2} -9 ${hw + 2} 4 Z` : `M${-hw + 4} 4 Q${-hw} -14 -11 -20 L11 -20 Q${hw + 4} -13 ${hw + 4} 4 Z`} fill={sc} />
            <path d={`M${-hw + 3} 2 H${hw + 4} Q${hw + 5} 7 ${hw - 1} 7 H${-hw + 8} Q${-hw + 2} 7 ${-hw + 3} 2 Z`} fill={sneaker ? '#FFFFFF' : shade(shoeCol, 0.35)} />
            {f ? <g><Ln d="M-8 -11 Q1 -4 10 -11" c={tint(shoeCol, 0.35)} w={2} /><circle cx={1} cy={-6} r={2.2} fill={GOLD} /></g> : <Ln d="M-6 -17 L7 -12 M7 -17 L-6 -12 M-6 -11 L8 -7" c={sneaker ? '#A9ACB4' : tint(shoeCol, 0.4)} w={1.9} />}
          </g>
        )}
        {/* cloth */}
        <path d={taper(hip, K, legW, kn)} fill={col} />{slim ? <path d={taper(K, ankle, kn, hem)} fill={col} /> : <g><circle cx={K.x} cy={K.y} r={kn} fill={col} /><path d={band(K, ankle, 0, 1.13, kn, hem + 1.500)} fill={col} /></g>}
        {slim ? [0, 1, 2].map((i) => { const q = at(K, ankle, 0.84 + i * 0.07); return <Ln key={i} d={`M${n1(q.x - 8)} ${n1(q.y)} q8 4 16 0`} c={bd} w={1.9} o={0.75} />; }) : <g><Ln d={`M${n1(at(hip, K, 0.2).x)} ${n1(at(hip, K, 0.2).y)} L${n1(K.x)} ${n1(K.y)} L${n1(at(K, ankle, 0.86).x)} ${n1(at(K, ankle, 0.86).y)}`} c={denim ? '#C9A24B' : bd} w={denim ? 1.5 : 2.2} o={denim ? 0.75 : 0.85} dash={denim ? '5 4' : undefined} />{denim ? <path d={band(K, ankle, 0.93, 1.1, hem + 1, hem + 1)} fill={bl} /> : <Ln d={`M${n1(ankle.x - hem + 3)} ${n1(ankle.y + 7)} Q${n1(ankle.x)} ${n1(ankle.y + 11)} ${n1(ankle.x + hem - 3)} ${n1(ankle.y + 7)}`} c={bd} w={2} />}</g>}
        <Ln d={`M${n1(K.x - 9)} ${n1(K.y - 5)} q8 5 17 1 M${n1(K.x - 7)} ${n1(K.y + 7)} q7 4 13 0`} c={bd} w={1.9} o={0.5} />
      </g>
    );
  };

  // ---------- torso
  const len = outfit === 'kurta' ? 100 : outfit === 'kurti' ? 92 : outfit === 'tee' || outfit === 'jacket' ? 22 : outfit === 'shirt' ? 8 : 16, longCloth = len > 50, flare = longCloth ? 15 + 8 * amt : 0, hemY = hipY + len, hs = longCloth ? 7 * swingH : 0, wst = hipY - 34;
  const nk = 17, sl = f ? 21 : 19, SX = sw + (f ? 1 : 2), Shoulder = `M${-nk} ${topY - 7} C${-nk - 9} ${topY + 1} ${-SX + 24} ${topY + 2} ${-SX + 9} ${topY + sl - 7} Q${-SX} ${topY + sl} ${-SX + 1} ${shY + 34}`, ShoulderR = `${SX - 1} ${shY + 34} Q${SX} ${topY + sl} ${SX - 9} ${topY + sl - 7} C${SX - 24} ${topY + 2} ${nk + 9} ${topY + 1} ${nk} ${topY - 7} Z`;
  const torso = f ? `${Shoulder} Q${-ww + 1} ${wst - 40} ${-ww + 3} ${wst} Q${-ww - 1} ${hipY} ${-ww - 4 - flare + hs} ${hemY} Q${hs} ${hemY + 11} ${ww + 4 + flare + hs} ${hemY} Q${ww + 1} ${hipY} ${ww - 3} ${wst} Q${ww - 1} ${wst - 40} ${ShoulderR}`
    : `${Shoulder} L${-ww - flare + hs} ${hemY} Q${hs} ${hemY + 10} ${ww + flare + hs} ${hemY} L${ShoulderR}`;
  const td = shade(top, lum(top) < 0.2 ? 0.4 : 0.15), tl = tint(top, 0.16), acc = style.accent ?? GOLD, C = (n: number) => cx + n;
  const print = style.print === 'stripe' ? <g>{Array.from({ length: 15 }, (_, i) => <path key={i} d={`M${-70 + i * 10} ${topY} V${hemY + 10}`} stroke={style.printColor ?? tint(top, 0.4)} strokeWidth={2.4} />)}</g>
    : style.print === 'check' ? <g opacity={0.75}>{Array.from({ length: 9 }, (_, i) => <path key={i} d={`M${-70 + i * 18} ${topY} V${hemY + 10}`} stroke={style.printColor ?? td} strokeWidth={3} />)}{Array.from({ length: 11 }, (_, i) => <path key={i} d={`M-80 ${topY + 12 + i * 18} H80`} stroke={style.printColor ?? td} strokeWidth={2.4} />)}</g>
    : style.print === 'buti' ? <g fill={style.printColor ?? acc}>{Array.from({ length: 60 }, (_, i) => { const r = Math.floor(i / 6), c = i % 6, px = -72 + c * 29 + (r % 2) * 14, py = topY + 26 + r * 25; return <g key={i} transform={`translate(${px} ${py})`} opacity={0.85}><path d="M0 -6 Q4.500 -1.5 0 4 Q-4.5 -1.500 0 -6 Z" /><circle cx={-4} cy={4.500} r={1.4} /><circle cx={4} cy={4.5} r={1.4} /></g>; })}</g>
    : style.print === 'melange' ? <g stroke={tl} strokeWidth={1.500} opacity={0.4}>{Array.from({ length: 40 }, (_, i) => <path key={i} d={`M${-60 + ((i * 37) % 120)} ${topY + 14 + ((i * 53) % 190)} v6`} />)}</g> : null;
  const Collar: React.FC<{ c: string; e?: string }> = ({ c, e }) => <g><path d={`M${C(-22)} ${topY - 7} Q${C(0)} ${topY + 6} ${C(22)} ${topY - 7} L${C(24)} ${topY + 3} Q${C(0)} ${topY + 15} ${C(-24)} ${topY + 3} Z`} fill={shade(c, 0.22)} />{[-1, 1].map((s) => <g key={s}><path d={`M${C(s * 23)} ${topY - 8} L${C(s * 1.5)} ${topY + 20} L${C(s * 17)} ${topY + 33} L${C(s * 33)} ${topY + 6} Z`} fill={c} stroke={shade(c, 0.24)} strokeWidth={1.6} strokeLinejoin="round" />{e ? <Ln d={`M${C(s * 4)} ${topY + 20.500} L${C(s * 16.8)} ${topY + 30} L${C(s * 30)} ${topY + 8}`} c={e} w={2} /> : null}</g>)}</g>;
  const Folds = <g>{[-1, 1].map((s) => <g key={s}><Ln d={`M${s * (sw - 7)} ${shY + 34} Q${s * (sw - 21)} ${shY + 47} ${s * (sw - 34)} ${shY + 46}`} c={td} w={2.3} o={0.7} /><Ln d={`M${s * (sw - 9)} ${shY + 47} Q${s * (sw - 18)} ${shY + 60} ${s * (sw - 27)} ${shY + 62}`} c={td} w={2.1} o={0.55} /><Ln d={`M${s * (ww - 2)} ${wst + 2} Q${s * (ww - 15)} ${wst + 11} ${s * (ww - 29)} ${wst + 7}`} c={td} w={2.2} o={0.6} /><Ln d={`M${s * (ww - 1)} ${wst + 15} Q${s * (ww - 12)} ${wst + 23} ${s * (ww - 21)} ${wst + 21}`} c={td} w={2} o={0.5} /></g>)}</g>;
  const Btn: React.FC<{ y: number; c?: string; r?: number }> = ({ y: by, c = tint(top, 0.5), r = 2.9 }) => <g><circle cx={C(0)} cy={by} r={r} fill={c} /><circle cx={C(-0.8)} cy={by} r={0.6} fill={td} /><circle cx={C(0.8)} cy={by} r={0.6} fill={td} /></g>;
  const cloth = (() => {
    switch (outfit) {
      case 'polo': return <g><rect x={C(-7)} y={topY + 12} width={14} height={58} rx={3} fill={shade(top, 0.14)} /><Ln d={`M${C(-7)} ${topY + 22} V${topY + 68} H${C(7)} V${topY + 22}`} c={tl} w={1.3} o={0.7} />{[34, 52].map((d) => <Btn key={d} y={topY + d} />)}<Collar c={tint(top, 0.12)} e={style.tipping ?? P.lime} /><g transform={`translate(${C(sw * 0.4)} ${shY + 42})`}><rect x={-7} y={-7} width={14} height={14} rx={3.4} fill={P.lime} /><path d="M-3.4 -1.2 h6.8 l0.8 5 h-8.4 Z M-1.8 -1.200 q1.8 -4 3.6 0" stroke={INK} strokeWidth={1.2} fill="none" strokeLinejoin="round" /></g><Ln d={`M${-ww + 2} ${hemY - 7} Q0 ${hemY + 1} ${ww - 2} ${hemY - 7}`} c={tl} w={1.4} o={0.8} dash="4 3" /></g>;
      case 'shirt': return <g><rect x={C(-6)} y={topY + 16} width={12} height={hemY - topY - 16} fill={tint(top, 0.14)} /><Ln d={`M${C(6)} ${topY + 18} V${hemY}`} c={td} w={1.7} />{[44, 72, 100, 128, 154].map((d) => <Btn key={d} y={topY + d} c={shade(top, 0.25)} />)}<g><path d={`M${C(20)} ${topY + 46} h27 v24 l-13.500 9 l-13.5 -9 Z`} fill={tint(top, 0.1)} stroke={td} strokeWidth={1.8} strokeLinejoin="round" /><path d={`M${C(20)} ${topY + 53} h27`} stroke={td} strokeWidth={1.5} />{style.pen ? <g><rect x={C(39)} y={topY + 36} width={4} height={17} rx={1.500} fill="#23406E" /><rect x={C(40)} y={topY + 40} width={1.8} height={9} fill={GOLD} /></g> : null}</g><Collar c={tint(top, 0.34)} />{style.tie ? <g><path d={`M${C(-8)} ${topY + 15} h16 l-3 17 h-10 Z`} fill={shade(style.tie, 0.16)} /><path d={`M${C(-5)} ${topY + 32} h10 l8 92 l-13 20 l-13 -20 Z`} fill={style.tie} />{[0, 1, 2, 3, 4].map((i) => <Ln key={i} d={`M${C(-6 - i * 0.9)} ${topY + 58 + i * 17} l${12 + i * 1.8} -10`} c={tint(style.tie ?? INK, 0.45)} w={2.4} />)}</g> : null}<rect x={-ww - 1} y={hipY - 6} width={(ww + 1) * 2} height={12} rx={3} fill={style.belt ?? '#3A2A22'} /><rect x={C(-9)} y={hipY - 7} width={18} height={14} rx={3} fill="none" stroke="#C9CED6" strokeWidth={2.6} /></g>;
      case 'tee': return <Ln d={`M${C(-21)} ${topY + 1} Q${C(0)} ${topY + 21} ${C(21)} ${topY + 1}`} c={td} w={6} />;
      case 'jacket': { const a = style.accent ?? P.surface; if (assoc) return <g><path d={`M${C(-22)} ${topY - 4} L${C(22)} ${topY - 4} L${C(5)} ${topY + 104} L${C(-5)} ${topY + 104} Z`} fill={a} /><Ln d={`M${C(0)} ${topY + 18} V${topY + 98}`} c={shade(a, 0.16)} w={1.8} />{[40, 60, 80].map((d) => <circle key={d} cx={C(0)} cy={topY + d} r={2.2} fill={shade(a, 0.3)} />)}<Collar c={a} />{[-1, 1].map((s) => <g key={s}><path d={`M${C(s * 23)} ${topY - 8} L${C(s * 42)} ${topY + 8} L${C(s * 37)} ${topY + 34} L${C(s * 45)} ${topY + 40} L${C(s * 5)} ${topY + 106} Z`} fill={tint(top, 0.1)} stroke={td} strokeWidth={1.8} strokeLinejoin="round" /><Ln d={`M${s * (ww - 9)} ${wst + 14} h${-s * 27}`} c={td} w={3} /></g>)}<Ln d={`M${C(2)} ${topY + 106} L${C(6)} ${hemY + 8}`} c={td} w={2.6} />{[112, 138].map((d) => <circle key={d} cx={C(-5)} cy={topY + d} r={4} fill={shade(top, 0.35)} stroke={tl} strokeWidth={1.2} />)}</g>; return <g><path d={`M${C(-19)} ${topY - 4} L${C(19)} ${topY - 4} L${C(17)} ${hemY + 8} L${C(-17)} ${hemY + 8} Z`} fill={a} /><Ln d={`M${C(-17)} ${topY} Q${C(0)} ${topY + 18} ${C(17)} ${topY}`} c={shade(a, 0.18)} w={4} />{[-1, 1].map((s) => <g key={s}><path d={`M${C(s * 19)} ${topY - 7} L${C(s * 36)} ${topY + 6} L${C(s * 34)} ${topY + 40} L${C(s * 18)} ${topY + 62} Z`} fill={tint(top, 0.12)} stroke={td} strokeWidth={1.6} strokeLinejoin="round" /><Ln d={`M${C(s * 18)} ${topY + 62} L${C(s * 17)} ${hemY + 6}`} c="#C9CED6" w={2.4} dash="2 3" /><Ln d={`M${s * (ww - 9)} ${wst + 4} L${s * (ww - 25)} ${wst + 28}`} c={td} w={3} /></g>)}<path d={`M${-ww - 1} ${hemY - 12} Q0 ${hemY - 2} ${ww + 1} ${hemY - 12} L${ww + 1} ${hemY + 2} Q0 ${hemY + 11} ${-ww - 1} ${hemY + 2} Z`} fill={shade(top, 0.2)} opacity={0.7} /></g>; }
      case 'kurta': return <g><path d={`M${C(-20)} ${topY - 10} Q${C(0)} ${topY + 2} ${C(20)} ${topY - 10} L${C(21)} ${topY + 5} Q${C(0)} ${topY + 16} ${C(-21)} ${topY + 5} Z`} fill={tint(top, 0.2)} stroke={td} strokeWidth={1.6} /><rect x={C(-9)} y={topY + 9} width={18} height={84} rx={3} fill={tint(top, 0.14)} stroke={td} strokeWidth={1.4} />{[24, 44, 64, 84].map((d) => <Btn key={d} y={topY + d} c="#C9A24B" r={3.2} />)}{[-1, 1].map((s) => <g key={s}>{[0, 1, 2, 3, 4, 5].map((i) => <circle key={i} cx={C(s * 14)} cy={topY + 18 + i * 13} r={1.7} fill="#C9A24B" opacity={0.8} />)}<Ln d={`M${s * (ww + 9)} ${hemY - 1} L${s * (ww + 4)} ${hemY - 46}`} c={td} w={3} /></g>)}<path d={`M${-ww - flare} ${hemY - 9} Q0 ${hemY + 1} ${ww + flare} ${hemY - 9}`} stroke="#C9A24B" strokeWidth={2.4} fill="none" strokeDasharray="1 5" strokeLinecap="round" /></g>;
      case 'kurti': return <g><path d={`M${C(-23)} ${topY - 3} Q${C(-24)} ${topY + 34} ${C(0)} ${topY + 56} Q${C(24)} ${topY + 34} ${C(23)} ${topY - 3} L${C(15)} ${topY - 5} Q${C(14)} ${topY + 20} ${C(0)} ${topY + 30} Q${C(-14)} ${topY + 20} ${C(-15)} ${topY - 5} Z`} fill={acc} /><path d={`M${C(-15)} ${topY - 6} Q${C(-14)} ${topY + 20} ${C(0)} ${topY + 30} Q${C(14)} ${topY + 20} ${C(15)} ${topY - 6} Z`} fill={skin} />{[-18, -12, -5, 5, 12, 18].map((d, i) => <circle key={i} cx={C(d)} cy={topY + 40 - Math.abs(d) * 1.35} r={2} fill={shade(acc, 0.32)} />)}<Ln d={`M${C(0)} ${topY + 57} V${topY + 92}`} c={acc} w={2.6} />{[66, 78, 90].map((d) => <circle key={d} cx={C(0)} cy={topY + d} r={2.6} fill={acc} />)}<path d={`M${-ww - flare - 6 + hs} ${hemY - 16} Q${hs} ${hemY - 5} ${ww + flare + 6 + hs} ${hemY - 16} L${ww + flare + 8 + hs} ${hemY + 2} Q${hs} ${hemY + 14} ${-ww - flare - 8 + hs} ${hemY + 2} Z`} fill={acc} /><path d={`M${-ww - flare - 4 + hs} ${hemY - 7} Q${hs} ${hemY + 4} ${ww + flare + 4 + hs} ${hemY - 7}`} stroke={shade(acc, 0.32)} strokeWidth={2.4} fill="none" strokeDasharray="5 5" />{[-1, 1].map((s) => <Ln key={s} d={`M${s * (ww + 12)} ${hemY - 18} Q${s * (ww + 3)} ${hemY - 46} ${s * (ww - 2)} ${hemY - 66}`} c={td} w={2.6} o={0.8} />)}</g>;
      default: return null;
    }
  })();
  const badge = assoc ? (
    <g transform={`translate(${n1(cx * 1.15 + swingH * 5)} 0)`}>
      <path d={`M-25 ${topY + 4} Q-20 ${shY + 40} -5 ${shY + 79} M25 ${topY + 4} Q20 ${shY + 40} 5 ${shY + 79}`} stroke={shade(P.lime, 0.2)} strokeWidth={7} strokeLinecap="round" fill="none" /><path d={`M-25 ${topY + 3} Q-20 ${shY + 40} -5 ${shY + 78} M25 ${topY + 3} Q20 ${shY + 40} 5 ${shY + 78}`} stroke={P.lime} strokeWidth={5.4} strokeLinecap="round" fill="none" />
      <circle cx={0} cy={shY + 79} r={4} fill="#C9CED6" stroke="#8E959F" strokeWidth={1.4} /><rect x={-3} y={shY + 79} width={6} height={10} rx={2} fill="#8E959F" />
      <rect x={-26} y={shY + 87} width={52} height={64} rx={8} fill={shade('#FFFFFF', 0.12)} /><rect x={-26} y={shY + 85} width={52} height={64} rx={8} fill={P.surface} /><path d={`M-26 ${shY + 97} V${shY + 93} Q-26 ${shY + 85} -18 ${shY + 85} H18 Q26 ${shY + 85} 26 ${shY + 93} V${shY + 97} Z`} fill={P.lime} />
      <image href={staticFile('brand/logo.png')} x={-14} y={shY + 101} width={28} height={28} /><text x={0} y={shY + 143} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={760} fontSize={style.name && style.name.length > 7 ? 9.5 : 11.5} fill={INK}>{style.name ?? 'Team'}</text>
    </g>
  ) : null;
  const dup = style.dupatta, dupatta = dup ? (
    <g><path d={`M${-sw + 3} ${shY - 2} Q${-sw + 18} ${topY - 6} ${-sw + 42} ${topY - 3} Q${-6} ${shY + 74} ${ww + 6 + swingH * 6} ${hipY + 38} L${ww - 26 + swingH * 9} ${hipY + 62} Q${-26} ${shY + 104} ${-sw + 3} ${shY - 2} Z`} fill={dup} /><Ln d={`M${-sw + 42} ${topY} Q${-4} ${shY + 74} ${ww + 5 + swingH * 6} ${hipY + 38}`} c={acc} w={5} /><Ln d={`M${-sw + 20} ${topY + 6} Q${-22} ${shY + 82} ${ww - 12 + swingH * 8} ${hipY + 48} M${-sw + 31} ${topY + 3} Q${-14} ${shY + 78} ${ww - 3 + swingH * 7} ${hipY + 42}`} c={shade(dup, 0.15)} w={2} o={0.8} />{[0, 1, 2, 3, 4].map((i) => <Ln key={i} d={`M${ww + 4 - i * 7 + swingH * 7} ${hipY + 40 + i * 5.200} l${2 + swingH * 3} 13`} c={acc} w={2.6} />)}</g>
  ) : null;

  // ---------- head: the original face and hair seen from the front; turning shows the ear, jaw, nose and the back of the hair
  const t1 = Math.max(-1, Math.min(1, turn)), a1 = Math.abs(t1), nr = t1 < 0 ? 1 : -1, sd = t1 < -0.2 ? -1 : 1, phi = (t1 * 29 * Math.PI) / 180; // nr: the side of the ear we see
  const X = (x0: number, r = 47) => r * Math.sin(Math.asin(x0 / r) + phi), Wd = (x0: number) => Math.max(0.05, Math.cos(Math.asin(x0 / 47) + phi) / Math.cos(Math.asin(x0 / 47)));
  const warp = (x0: number) => x0 + 13 * t1 * (1 - (x0 / 52) ** 2), H = (d: string) => d.replace(/\{(-?[\d.]+)\}/g, (_, v) => n1(warp(+v))); // {x}: a point on the hairline, carried round with the face
  const down = pose.down ?? 0, gz = (pose.gaze ?? 0) * 0.8, eyeDX = turn * 15 + (pose.gaze ?? 0), eyeDY = (look === 'down' ? 8 : 0) + 9 * down, happy = pose.happy ?? (mouth === 'smile' ? 1 : 0.3), shut = Math.min(1, Math.max(0, pose.blink ?? 0, 0.5 * down)), sad = Math.max(0, -happy);
  const tk = pose.talkAmt ?? (talking ? 1 : 0); // the head stays calm while talking: small, slow, from the neck
  const brow = -(pose.brow ?? 0) - 2 * Math.max(0, happy) - tk * 0.7 * (0.5 + 0.5 * Math.sin(g * 0.8)), nod = tk * 0.4 * Math.sin(g * 0.8) + (pose.nod ?? 0), tilt = (pose.tilt ?? 0) * (1 - 0.4 * tk) + (look === 'down' ? 10 : 0) + tk * 0.7 * Math.sin(g * 0.55 + 0.5) - dir * amt * 1.2;
  const sway = swingH * 9 + 1.2 * Math.sin((pose.breathe ?? 0) * 0.6), beard = style.beard === true ? 'full' : style.beard || null, tc = style.turban ?? '#7E2D3A', side = c01((a1 - 0.1) / 0.25), xe = nr * (46 - 17 * a1), hl = tint(hc, 0.2);
  const hairBack = (() => {
    switch (style.hair) {
      case 'long': return <path transform={`rotate(${n1(sway * 0.3)})`} d="M-52 -14 Q-60 60 -48 100 L48 100 Q60 60 52 -14 Z" fill={hc} />;
      case 'ponytail': return <g transform={`scale(${(1 - 2 * c01((turn - 0.12) / 0.4)).toFixed(3)} 1) rotate(${n1(-sway * 0.9)} 34 -34)`}><path d="M28 -44 Q74 -36 68 28 Q64 72 44 86 Q52 40 36 -8 Z" fill={hc} /><Ln d="M44 -30 Q64 -12 61 28 Q58 56 48 74" c={hl} w={2.4} o={0.7 * side} /></g>;
      case 'bun': return <g transform={`translate(${n1(-15 * t1)} ${n1(5 * a1)})`}><circle cx={0} cy={-64} r={23} fill={hc} /><Ln d="M-14 -70 Q-2 -84 12 -72 Q17 -60 4 -54" c={hl} w={2.4} o={0.7 * side} /></g>;
      case 'curly': return <g fill={hc}>{[[-50, -6], [-46, 26], [50, -6], [46, 26], [-38, -42], [38, -42], [0, -58]].map(([a, b], i) => <circle key={i} cx={a - 7 * t1} cy={b} r={26} />)}</g>;
      case 'bob': return <path d="M-56 -12 Q-60 40 -42 50 L42 50 Q60 40 56 -12 Z" fill={hc} />;
      default: return null;
    }
  })();
  // the side of the head, behind the ear: only there once the head turns
  const sideHair0 = side < 0.01 ? null : (() => {
    const e = xe, k = nr, top0 = style.hair === 'grey' ? -34 : -20;
    if (style.hair === 'turban') return <g><path d={`M${k * 53} -4 Q${k * 54} 10 ${k * 44} 20 L${n1(e + k * 3)} 14 L${n1(e - k * 4)} -20 Z`} fill={shade(tc, 0.12)} /><Ln d={`M${k * 50} 6 L${n1(e + k * 2)} -6`} c={shade(tc, 0.3)} w={2.4} /></g>;
    if (style.hair === 'curly') return <g fill={hc}>{[[0, -14, 19], [4, 8, 19], [2, 30, 19]].map(([dx, cy, r], i) => <g key={i}><circle cx={e + k * (dx + 9)} cy={cy} r={r * side} /><Ln d={`M${n1(e + k * (dx + 9) - 6)} ${cy + 3} q1 -9 9 -7`} c={hl} w={2.4} o={0.7 * side} /></g>)}</g>;
    if (style.hair === 'long') return <g><path d={`M${k * 50} -10 Q${k * 59} 52 ${k * 45} 96 Q${n1(k * (34 - 15 * a1))} 78 ${n1(k * (36 - 14 * a1))} 28 Q${n1(k * (36 - 14 * a1))} 0 ${n1(k * (40 - 14 * a1))} -26 Z`} fill={hc} /><Ln d={`M${k * 48} 4 Q${k * 52} 50 ${k * 43} 84 M${n1(k * (43 - 9 * a1))} -4 Q${n1(k * (42 - 9 * a1))} 44 ${k * 38} 76`} c={hl} w={2.4} o={0.75 * side} /></g>;
    if (style.hair === 'bob') return <g><path d={`M${k * 51} -10 Q${k * 58} 40 ${k * 42} 50 L${n1(k * (40 - 19 * a1))} 49 Q${n1(k * (33 - 12 * a1))} 16 ${n1(k * (42 - 14 * a1))} -22 Z`} fill={hc} /><Ln d={`M${k * 48} 2 Q${k * 51} 30 ${k * 43} 44 M${n1(k * (43 - 10 * a1))} -8 Q${n1(k * (40 - 11 * a1))} 22 ${n1(k * (38 - 10 * a1))} 42`} c={hl} w={2.4} o={0.75 * side} /></g>;
    const back = style.hair === 'ponytail' || style.hair === 'bun' || style.hair === 'braid';
    const ny = lerp(13, back ? 23 : 27, c01((a1 - 0.3) / 0.5)); // how far down the nape the hair goes
    return <g><path d={`M${n1(e - k * 7)} ${top0} Q${k * 44} -44 ${k * 49} -10 Q${k * 49} 6 ${n1(k * Math.sqrt(1 - (ny / 51) ** 2) * 46.5)} ${n1(ny)} Q${n1(e + k * (3 + 5 * a1))} ${n1(ny + 4 * a1)} ${n1(e + k * 1)} ${n1(ny - 5)} L${n1(e - k * 2)} -8 Z`} fill={hc} />{style.hair === 'grey' ? null : <path d={`M${n1(e - k * 13)} -22 L${n1(e - k * 1)} -22 L${n1(e - k * 2)} 6 Q${n1(e - k * 7)} 15 ${n1(e - k * 9)} 4 Z`} fill={hc} opacity={back ? 0 : 0.92} />}
      <Ln d={back ? `M${n1(e - k * 6)} -18 Q${n1(e + k * 8)} -30 ${k * 46} -20 M${n1(e + k * 1)} -8 Q${n1(e + k * 9)} -14 ${k * 48} -6 M${n1(e + k * 4)} 10 Q${n1(e + k * 9)} 6 ${k * 47} 8` : `M${n1(e + k * 2)} -20 Q${n1(e + k * 11)} -12 ${n1(e + k * 11)} 6 M${n1(e + k * 7)} -26 Q${k * 46} -12 ${k * 45} 8 M${n1(e + k * 5)} 8 Q${n1(e + k * 8)} 18 ${n1(e + k * 7)} 26`} c={style.hair === 'grey' ? '#8E9098' : hl} w={2.3} o={0.75 * side} /></g>;
  })();
  const sideHair = sideHair0 ? <g opacity={c01(side * 1.6)}>{sideHair0}</g> : null;
  const hairFront = (() => {
    switch (style.hair) {
      case 'short': return <g fill={hc}><path d={H('M-49 -2 Q-52 -62 0 -62 Q52 -62 49 -2 Q46 -28 {30} -36 Q{8} -30 {-14} -38 Q{-38} -32 -49 -2 Z')} />{[-1, 1].map((k) => <path key={k} d={`M${k * 47} -10 L${k * 41} -10 L${k * 42} 12 L${k * 47} 8 Z`} opacity={k === nr ? 1 - side : 1} />)}<Ln d={H('M{-20} -44 Q{4} -50 {30} -44')} c={hl} w={2.4} o={0.6 * side} /></g>;
      case 'side': return <g><path d={H('M-49 2 Q-54 -60 4 -63 Q52 -60 50 -4 Q44 -34 {6} -38 Q{-26} -36 -49 2 Z')} fill={hc} /><Ln d={H('M{6} -38 Q{-6} -46 {-10} -53')} c={tint(hc, 0.18)} w={3} /></g>;
      case 'grey': return <g fill={hc}><path d="M-49 6 Q-51 -32 -34 -46 Q-41 -20 -44 8 Z M49 6 Q51 -32 34 -46 Q41 -20 44 8 Z" /><path d="M-32 -46 Q0 -58 32 -46 Q0 -51 -32 -46 Z" /></g>;
      case 'turban': return <g><path d={H('M-53 -2 Q-62 -66 -4 -86 Q0 -87 4 -86 Q62 -66 53 -2 Q42 -26 {0} -31 Q-42 -26 -53 -2 Z')} fill={tc} /><g stroke={shade(tc, 0.25)} strokeWidth={3.5} fill="none" strokeLinecap="round" vectorEffect="non-scaling-stroke"><path d={H('M-46 -18 Q{-6} -44 42 -62')} /><path d={H('M-48 -36 Q{-4} -60 30 -78')} /><path d={H('M{-30} -27 Q{0} -40 46 -30')} /></g></g>;
      case 'long': case 'bun': case 'braid': return <g><path d={H('M-50 4 Q-52 -60 0 -61 Q52 -60 50 4 Q44 -26 {6} -34 L{0} -40 L{-6} -34 Q-44 -26 -50 4 Z')} fill={hc} />{style.hair === 'long' ? <path d="M-50 0 Q-58 52 -44 92 Q-34 70 -38 20 Z M50 0 Q58 52 44 92 Q34 70 38 20 Z" fill={hc} /> : null}<Ln d={H('M{0} -42 Q{-3} -52 {-6} -58')} c={tint(hc, 0.24)} w={2.4} o={0.7 * side} /></g>;
      case 'ponytail': return <path d={H('M-50 2 Q-52 -60 0 -61 Q52 -60 50 2 Q{40} -30 {0} -36 Q{-40} -30 -50 2 Z')} fill={hc} />;
      case 'bob': return <path d={H('M-51 -2 Q-52 -63 0 -63 Q52 -63 51 -2 Q{34} -22 {4} -26 Q{-24} -26 -51 -2 Z')} fill={hc} />;
      case 'curly': return <g fill={hc}>{[[-40, -30], [-20, -46], [2, -50], [24, -46], [42, -30]].map(([a, b], i) => <circle key={i} cx={warp(a)} cy={b} r={18} />)}</g>;
      default: return null;
    }
  })();
  const braid = style.hair === 'braid' ? <g fill={hc} transform={`rotate(${n1(-sway * 0.8)} 44 20)`}>{[0, 1, 2, 3, 4, 5].map((i) => <ellipse key={i} cx={44 + i * 2} cy={34 + i * 22} rx={12 - i * 0.6} ry={14} />)}</g> : null;
  const face = (
    <g transform={`translate(0 ${n1(eyeDY * 0.5)})`}>
      {[-1, 1].map((k) => <path key={k} d={`M${n1(X(k * 28) + gz)} ${-20 + brow + 4 * sad} Q${n1(X(k * 18) + gz)} ${-25 + brow + 1.5 * sad} ${n1(X(k * 8) + gz)} ${-20 + brow - 6 * sad}`} stroke={style.hair === 'grey' ? '#8E9098' : hc} strokeWidth={4.5} fill="none" strokeLinecap="round" vectorEffect="non-scaling-stroke" />)}
      {style.bindi ? <ellipse cx={X(0)} cy={-26} rx={3.6 * Wd(0)} ry={3.6} fill="#C2362F" /> : null}
      {[-17, 17].map((x0) => {
        const ex = X(x0) + gz, w = Math.min(1, 0.25 + 0.75 * Wd(x0)), sqz = 1 - 0.16 * happy;
        return shut > 0.75 || look === 'down' ? <path key={x0} d={`M${n1(ex - 7 * w)} -2 Q${n1(ex)} 3 ${n1(ex + 7 * w)} -2`} stroke={INK} strokeWidth={3.4} fill="none" strokeLinecap="round" /> : (
          <g key={x0}><ellipse cx={ex} cy={-3 + shut * 3} rx={6 * w} ry={7.4 * sqz * (1 - shut)} fill={INK} />{shut < 0.4 ? <circle cx={ex + 2 * w} cy={-6} r={2.1} fill="#fff" /> : null}
            {f ? <path d={`M${n1(ex - 8 * w)} ${-8 + shut * 6} Q${n1(ex)} ${-14 + shut * 9} ${n1(ex + 8 * w)} ${-8 + shut * 6}`} stroke={INK} strokeWidth={2.6} fill="none" strokeLinecap="round" /> : null}</g>
        );
      })}
      <path d={`M${n1(X(0, 50) - sd * (1 + 3 * a1))} ${n1(4 - 9 * a1)} Q${n1(X(0, 50) + sd * (6 + 8 * a1))} ${n1(12 - a1)} ${n1(X(0, 50) + sd * 2 * a1)} ${n1(15 - 0.5 * a1)}`} stroke={skinSh} strokeWidth={3.5} fill="none" strokeLinecap="round" />
      <g fill="#E07A6A" opacity={0.2}>{[-28, 28].map((x0) => <ellipse key={x0} cx={X(x0)} cy={14} rx={9 * Wd(x0)} ry={5} />)}</g>
    </g>
  );
  const mx = X(0) * 0.94, bn = nr * (46 - 12 * a1), bf = -nr * 46, bt = 9 * t1; // beard: from the ear we see to the far cheek
  const facial = <g>{beard === 'full' ? <g><path d={H(`M${n1(bn)} 4 Q${n1(nr * 48)} 74 ${n1(bt)} 80 Q${n1(-nr * 48)} 74 ${n1(bf)} 4 Q${n1(-nr * 41)} 30 {${-nr * 22}} 32 Q{${-nr * 8}} 26 {0} 30 Q{${nr * 8}} 26 {${nr * 22}} 32 Q${n1(nr * (40 - 8 * a1))} 30 ${n1(bn)} 4 Z`)} fill={hc} /><Ln d={`M${n1(bn * 0.9)} 34 Q${n1(nr * 36)} 58 ${n1(nr * 16 + bt)} 72 M${n1(bn * 0.6)} 40 Q${n1(nr * 20)} 60 ${n1(nr * 6 + bt)} 74`} c={hl} w={2.4} o={0.6 * side} /><ellipse cx={mx} cy={28} rx={14} ry={7} fill={skin} /></g> : null}{beard === 'stubble' ? <path d="M-45 6 Q-46 58 0 62 Q46 58 45 6 Q38 30 0 32 Q-38 30 -45 6 Z" fill={hc} opacity={0.22} /> : null}</g>;
  const mouthEl = <g transform={`translate(${n1(mx)} ${n1(eyeDY * 0.5)}) scale(${(0.35 + 0.65 * Math.cos(phi)).toFixed(3)} 1)`}><LiveMouth open={talking ? pose.open ?? 0 : 0} wide={pose.wide ?? 0} happy={happy} down={look === 'down'} />{style.mustache || beard === 'full' ? <path d="M-22 19 Q-10 11 0 16 Q10 11 22 19 Q12 23 0 20 Q-12 23 -22 19 Z" fill={hc} /> : null}</g>;
  const headT = `translate(${n1(turn * 2 + dir * amt * 4)} ${(headY + nod).toFixed(2)}) rotate(${tilt.toFixed(2)} 0 46)`, behind = style.hair === 'long', hidesEar = ['long', 'bob', 'curly'].includes(style.hair);
  const skull = (() => { // the round head; turned, it gets a brow, a cheekbone, a chin and a tighter jaw
    const b = (th: number, m: number, w: number) => Math.exp(-(((th - m) / w) ** 2)), pts = Array.from({ length: 72 }, (_, i) => { const th = -180 + i * 5, r = (th * Math.PI) / 180, d = a1 * (6.5 * b(th, 60, 21) - 2.6 * b(th, -5, 10) + 1.3 * b(th, 17, 12) + 1.2 * b(th, -24, 13) - 1.4 * b(th, 36, 8) - 4 * b(th, 126, 28)); return `${n1(-nr * Math.cos(r) * (47 + d))} ${n1(Math.sin(r) * (51 + d * 0.8))}`; });
    return `M${pts.join(' L')} Z`;
  })();
  const earAt = (k: number) => (k === nr ? k * 46 : k * (46 - 13 * a1));
  const head = (
    <g transform={headT}>
      {!behind ? hairBack : null}
      {[-1, 1].map((k) => <g key={k} opacity={k === nr ? 1 - side : 1}><ellipse cx={earAt(k)} cy={4} rx={8} ry={12} fill={skin} /><ellipse cx={earAt(k)} cy={5} rx={3.5} ry={6} fill={skinSh} />{style.earrings ? <circle cx={earAt(k)} cy={19} r={4.5} fill={GOLD} /> : null}</g>)}
      {['turban', 'grey', 'curly'].includes(style.hair) ? null : <path d="M-49 -2 Q-51 -58 0 -60 Q51 -58 49 -2 Z" fill={hc} />}
      {a1 < 0.02 ? <ellipse cx={0} cy={0} rx={47} ry={51} fill={skin} /> : <path d={skull} fill={skin} stroke={skin} strokeWidth={0.6} strokeLinejoin="round" />}
      {side > 0.01 ? <Ln d={`M${n1(xe - nr * 3)} 23 Q${n1(xe - nr * 5)} 34 ${n1(xe - nr * 17)} 41`} c={skinSh} w={2.6} o={0.7 * side} /> : null}
      {face}{facial}{mouthEl}
      {style.cap ? null : hairFront}{style.cap ? null : sideHair}
      {side > 0.01 && !hidesEar ? <g opacity={side}><path d={`M${n1(xe - nr * 6)} -8 Q${n1(xe + nr * 7)} -15 ${n1(xe + nr * 8)} 0 Q${n1(xe + nr * 7)} 13 ${n1(xe - nr * 2)} 18 Q${n1(xe - nr * 8)} 14 ${n1(xe - nr * 6)} -8 Z`} fill={skin} /><Ln d={`M${n1(xe - nr * 1)} -5 Q${n1(xe + nr * 5)} -7 ${n1(xe + nr * 4)} 2 Q${n1(xe + nr * 2)} 7 ${n1(xe - nr * 1)} 10 M${n1(xe - nr * 2)} 1 q${nr * 3} 0 ${nr * 2} 4`} c={shade(skin, 0.24)} w={2.2} />{style.earrings ? <circle cx={xe - nr * 2} cy={21} r={4.5} fill={GOLD} /> : null}</g> : null}
      {style.cap ? <g>{side > 0.01 ? <path d={`M${n1(xe - nr * 12)} -22 L${nr * 48} -22 Q${nr * 50} 14 ${nr * 42} 30 Q${n1(xe + nr * 8)} 34 ${n1(xe + nr * 1)} 20 L${n1(xe - nr * 2)} -6 Z`} fill={hc} /> : null}<path d="M-51 -20 Q-60 -70 0 -76 Q60 -70 51 -20 Q0 -38 -51 -20 Z" fill={style.cap} /><path d="M-51 -20 Q0 -38 51 -20 L50 -32 Q0 -50 -50 -32 Z" fill={shade(style.cap, 0.35)} /><path d={`M${-40 + eyeDX * 0.6} -22 Q${eyeDX * 0.6} -40 ${40 + eyeDX * 0.6} -22 Q${28 + eyeDX * 0.8} -9 ${eyeDX * 0.8} -11 Q${-28 + eyeDX * 0.8} -9 ${-40 + eyeDX * 0.6} -22 Z`} fill={shade(style.cap, 0.5)} /><circle cx={eyeDX * 0.7} cy={-54} r={8} fill={GOLD} /></g> : null}
      {!style.cap && style.hair !== 'turban' && style.hair !== 'grey' ? <path transform={`translate(${n1(4 * t1)} 0)`} d="M-30 -46 Q-12 -57 8 -55" stroke={tint(hc, 0.24)} strokeWidth={4} fill="none" strokeLinecap="round" opacity={0.75} /> : null}
      {style.glasses ? (() => { const n0 = X(nr * 17) + gz, f0 = X(-nr * 17) + gz, rn = 14 * Math.min(1.02, 0.2 + 0.8 * Wd(nr * 17)), rf = 14 * Math.min(1, 0.2 + 0.8 * Wd(-nr * 17)); return <g stroke={INK} strokeWidth={3.5} fill="rgba(255,255,255,0.14)"><ellipse cx={n0} cy={-3} rx={rn} ry={14} /><ellipse cx={f0} cy={-3} rx={rf} ry={14} /><path d={`M${n1(n0 - nr * rn)} -4 Q${n1((n0 - nr * rn + f0 + nr * rf) / 2)} -7 ${n1(f0 + nr * rf)} -4 M${n1(n0 + nr * rn)} -5 L${n1(lerp(nr * 45, xe - nr * 1, side))} ${n1(lerp(-7, -6, side))} M${n1(f0 - nr * rf)} -5 L${n1(-nr * Math.max(45, Math.abs(f0) + rf))} -7`} fill="none" strokeLinecap="round" /></g>; })() : null}
    </g>
  );

  // ---------- things in the hands
  const mid = { x: (L.hx + Rt.hx) / 2, y: (L.hy + Rt.hy) / 2 };
  const held = (
    <g>
      {holds === 'shirt' ? <g transform={`translate(0 ${ay + 92})`}><rect x={-52} y={-58} width={104} height={90} rx={10} fill="#FFFFFF" stroke="#C9CDD3" strokeWidth={2.5} /><path d="M-26 -58 L0 -34 L-14 -26 L-36 -50 Z M26 -58 L0 -34 L14 -26 L36 -50 Z" fill="#EEF1F4" stroke="#C9CDD3" strokeWidth={2} strokeLinejoin="round" /><path d="M0 -32 V30" stroke="#D6DAE0" strokeWidth={2.5} /></g> : null}
      {holds === 'file' ? <g transform={`translate(6 ${ay + 92})`}><rect x={-44} y={-62} width={88} height={92} rx={6} fill="#4B5D7C" /><rect x={-36} y={-68} width={76} height={20} rx={3} fill="#FFFFFF" /><rect x={-44} y={-56} width={88} height={86} rx={6} fill="#5F7397" /><rect x={-24} y={-34} width={48} height={16} rx={4} fill="#FFFFFF" /></g> : null}
      {holds === 'shirts' ? <g transform={`translate(0 ${ay + 104})`}>{[0, 1, 2, 3].map((q) => <g key={q}><rect x={-54 + (q % 2) * 3} y={-14 - q * 21} width={106} height={20} rx={7} fill={q % 2 ? '#4A6A9A' : '#5B7FB4'} stroke="rgba(21,23,28,0.16)" strokeWidth={2} /><Ln d={`M${-44 + (q % 2) * 3} ${-5 - q * 21} h70`} c="rgba(255,255,255,0.35)" w={2} /></g>)}</g> : null}
      {holds === 'carton' ? <g transform={`translate(${n1(mid.x)} ${n1(mid.y + 6)})`}><rect x={-46} y={-62} width={92} height={62} rx={4} fill="#D3AC7E" stroke="rgba(21,23,28,0.2)" strokeWidth={2} /><path d="M-46 -48 H46" stroke="#BB9263" strokeWidth={2} /><rect x={-7} y={-62} width={14} height={26} fill="#A97F52" opacity={0.6} /><rect x={-36} y={-34} width={38} height={22} rx={2} fill="#FBF7EE" /><path d="M-31 -28 h24 M-31 -22 h16" stroke="#8E8878" strokeWidth={2} /></g> : null}
      {holds === 'carrybag' ? <g transform={`translate(${n1(arms === 'text' ? mid.x : Rt.hx)} ${n1(arms === 'text' ? mid.y - 6 : Rt.hy + 4)}) rotate(${n1(swingH * 9)})`}><path d="M-16 26 q0 -26 16 -26 t16 26" stroke="#8C6A4F" strokeWidth={5} fill="none" /><path d="M-40 24 H40 L43 122 H-43 Z" fill="#E3D3B5" stroke="rgba(21,23,28,0.18)" strokeWidth={2} /><path d="M28 24 L40 24 L43 122 H31 Z" fill="#D3C09C" /><rect x={-17} y={52} width={34} height={34} rx={9} fill={INK} /><path d="M-8 66 h16 l2 13 h-20 Z M-4 66 q4 -9 8 0" stroke={P.lime} strokeWidth={3} fill="none" strokeLinejoin="round" /></g> : null}
      {holds === 'packet' ? <g transform={`translate(${n1(arms === 'text' ? mid.x : Rt.hx)} ${n1(arms === 'text' ? mid.y - 14 : Rt.hy - 10)}) rotate(-4)`}><rect x={-30} y={-46} width={60} height={82} rx={4} fill={GOLD} stroke="rgba(21,23,28,0.2)" strokeWidth={2} /><rect x={-30} y={-46} width={60} height={8} fill="#B98629" /><rect x={-30} y={28} width={60} height={8} fill="#B98629" /><circle cy={-4} r={16} fill="#E9C58A" /><rect x={-20} y={16} width={40} height={9} rx={2} fill="#fff" /></g> : null}
      {holds === 'kurta' ? <g transform={`translate(${n1(mid.x)} ${n1(mid.y - 16)})`}><path d="M-34 -30 L-13 -40 Q0 -28 13 -40 L34 -30 L62 4 L46 16 L31 -4 L38 118 H-38 L-31 -4 L-46 16 L-62 4 Z" fill="#C9785B" stroke="rgba(21,23,28,0.16)" strokeWidth={2} strokeLinejoin="round" /><path d="M0 -31 V26" stroke="#F2DFC6" strokeWidth={6} strokeLinecap="round" /><path d="M-37 108 H37" stroke="#F2DFC6" strokeWidth={4} /></g> : null}
      {arms === 'text' && holds === 'diary' ? <g transform={`translate(${n1(mid.x)} ${n1(mid.y - 20)}) rotate(-3)`}><rect x={-46} y={-34} width={92} height={62} rx={6} fill="#6E3A2A" /><path d="M-40 -30 H0 V22 H-40 Z M0 -30 H40 V22 H0 Z" fill="#FBF3DD" /><path d="M0 -30 V22" stroke="#C9AE7E" strokeWidth={3} /></g> : null}
      {arms === 'text' && holds === 'slip' ? <g transform={`translate(${n1(mid.x)} ${n1(mid.y - 18)}) rotate(-3)`}><rect x={-24} y={-26} width={48} height={50} rx={2} fill="#F8EBBE" stroke="#DCC98C" strokeWidth={2} /><path d="M-15 -12 H14 M-15 0 H8" stroke="#23406E" strokeWidth={3} strokeLinecap="round" /></g> : null}
      {arms === 'write' ? <g transform={`translate(${n1(L.hx + 34)} ${n1(L.hy - 8)}) rotate(-5)`}><rect x={-40} y={-30} width={80} height={54} rx={6} fill="#7E2D3A" /><rect x={-35} y={-33} width={70} height={52} rx={4} fill="#FFFFFF" /><path d="M-26 -20 H20 M-26 -9 H26 M-26 2 H10" stroke="#B9BBC2" strokeWidth={3} strokeLinecap="round" />{[-28, -14, 0, 14, 28].map((q) => <path key={q} d={`M${q} -37 v7`} stroke="#8E959F" strokeWidth={2.4} strokeLinecap="round" />)}</g> : null}
      {arms === 'text' && holds === 'phone' ? <g transform={`translate(${n1(mid.x)} ${n1(mid.y - 16)}) rotate(-4)`}><rect x={-18} y={-34} width={36} height={64} rx={7} fill={INK} /><rect x={-14.5} y={-29} width={29} height={54} rx={4} fill="#BFD6E6" /><path d="M-9 -18 h18 M-9 -10 h12" stroke="#fff" strokeWidth={3} strokeLinecap="round" /></g> : null}
      {holds === 'water' ? <g transform={`translate(${n1(Rt.hx)} ${n1(Rt.hy - 14)})`}><rect x={-11} y={-34} width={22} height={52} rx={7} fill="#BFE0EC" stroke="#8FB9C9" strokeWidth={2} /><rect x={-11} y={-16} width={22} height={15} fill="#5F9DB8" opacity={0.6} /><rect x={-7} y={-46} width={14} height={13} rx={3} fill="#23406E" /></g> : null}
      {arms !== 'text' && holds === 'phone' ? <g transform={`translate(${n1(Rt.hx + 8)} ${n1(Rt.hy - 12)}) rotate(12)`}><rect x={-13} y={-28} width={27} height={50} rx={6} fill={INK} /></g> : null}
      {arms === 'box' ? <g transform={`translate(0 ${ay + 120})`}><rect x={-78} y={-44} width={156} height={66} rx={6} fill="#C9785B" /><rect x={-82} y={-50} width={164} height={20} rx={5} fill={shade('#C9785B', 0.18)} /><rect x={-34} y={-6} width={68} height={18} rx={3} fill={P.surface} /></g> : null}
      {arms === 'bill' ? <g transform={`translate(${n1(Rt.hx - 6)} ${n1(Rt.hy - 6)}) rotate(8)`}><path d="M-8 -90 H50 V2 l-6 -5 l-6 5 l-6 -5 l-6 5 l-6 -5 l-6 5 l-6 -5 l-6 5 l-6 -5 l-4 4 Z" fill={P.surface} stroke={P.borderStrong} strokeWidth={2} />{[0, 1, 2, 3, 4].map((i) => <rect key={i} x={0} y={-78 + i * 14} width={i === 3 ? 40 : 30 - (i % 2) * 8} height={5} rx={2} fill={i === 3 ? '#D9534F' : P.mutedSoft} />)}</g> : null}
      {arms === 'show' || arms === 'coupon' ? <g transform={`translate(${n1(Rt.hx - 6)} ${n1(Rt.hy - 8)}) rotate(6)`}><rect x={-6} y={-96} width={52} height={100} rx={9} fill={INK} /><rect x={-1} y={-90} width={42} height={86} rx={5} fill="#E6F4E8" /><circle cx={20} cy={-58} r={11} fill="#2F8F4E" /><path d="M14 -58 L18.5 -53.5 L26 -62" stroke="#fff" strokeWidth={3} fill="none" strokeLinecap="round" strokeLinejoin="round" /><rect x={6} y={-38} width={28} height={6} rx={3} fill="#2F8F4E" opacity={0.7} /><rect x={10} y={-26} width={20} height={5} rx={2.5} fill={P.mutedSoft} /></g> : null}
    </g>
  );
  const bagEl = arms === 'bag' ? <g transform={`translate(${n1(L.hx)} ${n1(L.hy - 14)}) rotate(${n1(swingH * 8)})`}><path d="M-19 14 Q-17 -26 0 -26 Q17 -26 19 14" stroke={shade(style.handbag ?? P.bag, 0.2)} strokeWidth={5.5} fill="none" /><path d="M-33 10 Q-36 60 -28 64 H28 Q36 60 33 10 Z" fill={style.handbag ?? P.bag} /><path d="M-34 10 H34 L30 34 Q0 44 -30 34 Z" fill={shade(style.handbag ?? P.bag, 0.16)} /><Ln d="M-28 32 Q0 41 28 32" c={tint(style.handbag ?? P.bag, 0.3)} w={1.6} dash="4 3" /><rect x={-7} y={31} width={14} height={12} rx={3} fill={GOLD} /></g> : null;
  const pack = style.backpack, W1 = walking && amt > 0.35 && (arms === 'down' || arms === 'bag'), farSide = near === 'l' ? 'r' : 'l';
  const foldFront = ['chest', 'fold', 'explain', 'clasp', 'box', 'text', 'write', 'namaste', 'watch', 'carry', 'point', 'think', 'open', 'welcome', 'hips'].includes(arms), headLast = ['phone', 'think', 'hair', 'count1', 'count2', 'count3', 'stop', 'raise', 'wave'].includes(arms);
  const A = (s: 'l' | 'r', isFar = false) => (arms === 'namaste' ? <g key={s}>{armNoHand(s)}</g> : arm(s === 'l' ? L : Rt, s, isFar));
  function armNoHand(s: 'l' | 'r') { const p = s === 'l' ? L : Rt; const q = at({ x: p.ex, y: p.ey }, { x: p.hx, y: p.hy }, 0.86); return arm({ ...p, hx: q.x, hy: q.y }, s); }

  return (
    <g transform={`translate(${n1(x)} ${n1(y)}) scale(${flip ? -scale : scale} ${scale})`}>
      <clipPath id={`t${uid}`}><path d={torso} /></clipPath><ellipse cx={0} cy={4} rx={78} ry={11} fill="rgba(21,23,28,0.09)" />
      <g transform={`translate(0 ${n1(drop)}) rotate(0)`}>
        {/* legs are planted on the floor, so they are drawn before the body leans */}
        <g transform={`translate(0 ${n1(-0)})`}>{leg(farSide)}{leg(near as 'l' | 'r')}</g>
        <g transform={`rotate(${n1(lean)} 0 ${hipY}) translate(0 ${(0.7 * Math.sin((pose.breathe ?? 0) * 0.8)).toFixed(2)})`}>
          {W1 ? A(farSide, true) : !foldFront ? A('l') : null}
          {arms === 'bag' && !(W1 && near === 'l') ? bagEl : null}
          {behind ? <g transform={headT}>{hairBack}</g> : null}
          {pack ? <path d={`M${-sw - 6} ${shY + 20} Q${-sw - 8} ${topY - 8} ${-sw + 30} ${topY - 8} L${sw - 30} ${topY - 8} Q${sw + 8} ${topY - 8} ${sw + 6} ${shY + 20} L${sw + 2} ${hipY - 6} L${-sw - 2} ${hipY - 6} Z`} fill={shade(pack, 0.12)} /> : null}
          <path d={`M${n1(cx * 0.4 - 14)} ${headY + 34} L${n1(cx * 0.4 + 14)} ${headY + 34} L${n1(cx * 0.4 + 16)} ${topY + 6} Q${n1(cx * 0.4)} ${topY + 16} ${n1(cx * 0.4 - 16)} ${topY + 6} Z`} fill={skin} /><path d={`M${n1(cx * 0.4 - 14)} ${headY + 46} Q${n1(cx * 0.4)} ${headY + 62} ${n1(cx * 0.4 + 14)} ${headY + 46} L${n1(cx * 0.4 + 14)} ${headY + 40} H${n1(cx * 0.4 - 14)} Z`} fill={shade(skin, 0.2)} opacity={0.7} />
          <g transform={`scale(${n1(sq * 100) as unknown as number / 100} 1)`}>
            <path d={torso} fill={top} />
            <g clipPath={url('t')}>{print}<path d={turn < -0.2 ? `M${-sw - 4} ${topY - 4} L${-sw * 0.44} ${topY - 4} Q${-sw * 0.72} ${wst} ${-ww * 0.46} ${hemY + 12} L${-ww - 30} ${hemY + 12} Z` : `M${sw + 4} ${topY - 4} L${sw * 0.44} ${topY - 4} Q${sw * 0.72} ${wst} ${ww * 0.46} ${hemY + 12} L${ww + 30} ${hemY + 12} Z`} fill="#000" opacity={0.1} /><path d={turn < -0.2 ? `M${sw - 16} ${topY + 8} Q${sw - 6} ${shY + 30} ${ww - 8} ${wst}` : `M${-sw + 16} ${topY + 8} Q${-sw + 6} ${shY + 30} ${-ww + 8} ${wst}`} stroke={tint(top, 0.2)} strokeWidth={5} fill="none" opacity={0.35} strokeLinecap="round" />{Folds}{cloth}</g>
          </g>
          {style.necklace ? <g><Ln d={`M${C(-19)} ${topY + 1} Q${C(0)} ${topY + 32} ${C(19)} ${topY + 1}`} c={style.necklace} w={3.6} /><circle cx={C(0)} cy={topY + 19} r={5.5} fill={style.necklace} /></g> : null}
          {style.pocketSquare && outfit === 'jacket' ? <path d={`M${-sw * 0.62} ${topY + 52} l26 0 l-6 -12 l-8 7 l-6 -7 Z`} fill={style.pocketSquare} /> : null}
          {pack ? <g fill="none" strokeLinecap="round"><path d={`M-36 ${topY + 3} C-44 ${shY + 34} -48 ${shY + 70} -${ww + 1} ${shY + 104} M36 ${topY + 3} C44 ${shY + 34} 48 ${shY + 70} ${ww + 1} ${shY + 104}`} stroke={pack} strokeWidth={15} /><path d={`M-38 ${topY + 12} C-44 ${shY + 38} -47 ${shY + 60} -${ww - 3} ${shY + 86} M38 ${topY + 12} C44 ${shY + 38} 47 ${shY + 60} ${ww - 3} ${shY + 86}`} stroke={tint(pack, 0.28)} strokeWidth={3} /></g> : null}
          {dupatta}{badge}
          {W1 ? null : foldFront && arms !== 'text' && arms !== 'carry' && arms !== 'write' && arms !== 'box' ? A('l') : null}
          {held}
          {foldFront && (arms === 'text' || arms === 'carry' || arms === 'write' || arms === 'box') ? A('l') : null}
          {headLast ? head : null}
          {W1 ? <g>{near === 'l' && arms === 'bag' ? bagEl : null}{A(near as 'l' | 'r')}</g> : A('r')}
          {arms === 'namaste' ? <g transform={`translate(${n1(mid.x)} ${n1(mid.y - 8)})`}><path d="M-19 22 C-20 4 -15 -10 -9 -24 Q-6 -42 -2 -46 Q0 -48 2 -46 Q6 -42 9 -24 C15 -10 20 4 19 22 Q0 32 -19 22 Z" fill={skin} /><Ln d="M0 -45 V24" c={shade(skin, 0.26)} w={2.2} /><Ln d="M-9 -24 Q-7 -8 -7 2 M9 -24 Q7 -8 7 2 M-13 -10 Q-11 0 -11 8 M13 -10 Q11 0 11 8" c={shade(skin, 0.24)} w={1.600} o={0.7} /><Ln d="M-17 6 Q-12 -6 -4 -4 M17 6 Q12 -6 4 -4" c={shade(skin, 0.24)} w={2} /></g> : null}
          {arms === 'write' ? <path d={`M${n1(Rt.hx - 6)} ${n1(Rt.hy + 14)} L${n1(Rt.hx + 14)} ${n1(Rt.hy - 26)}`} stroke={P.lime} strokeWidth={5.5} strokeLinecap="round" /> : null}
          {arms === 'phone' ? <g transform={`translate(${n1(Rt.hx + 2)} ${n1(Rt.hy - 4)}) rotate(-12)`}><rect x={-10} y={-32} width={20} height={50} rx={6} fill={INK} /><HandR x={0} y={8} ang={-100} skin={skin} shape="grip" r={handR * 0.95} th={-1} /></g> : null}
          {headLast ? null : head}
          {braid ? <g transform={headT}>{braid}</g> : null}
        </g>
      </g>
    </g>
  );
};
