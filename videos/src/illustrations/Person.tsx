import React from 'react';
import { staticFile } from 'remotion';
import { P } from './palette';
import { STORE_BRANDING } from './branding';

// A person drawn around their feet at (0, 0), facing the viewer, about 450
// units tall. Poses are plain data so scenes can blend them. Two drawing
// styles share one skeleton:
//   soft — flat colour with gentle shading and expressive faces (no outlines)
//   ink  — slimmer editorial figures with ink outlines and minimal faces

export type Look = 'forward' | 'down' | 'left' | 'right';
export type Mouth = 'neutral' | 'smile' | 'talk';
export type Arms = 'down' | 'fold' | 'wave' | 'open' | 'bag' | 'bill' | 'explain' | 'emphasis' | 'clasp' | 'box' | 'phone' | 'show' | 'coupon';
export type Variant = 'soft' | 'ink';
export type Outfit = 'polo' | 'shirt' | 'tee' | 'kurta' | 'kurti' | 'jacket';
export type Hair = 'bun' | 'long' | 'short' | 'ponytail' | 'curly' | 'side' | 'bob' | 'braid' | 'grey' | 'turban';

export type PersonPose = {
  look?: Look;
  mouth?: Mouth;
  arms?: Arms;
  walk?: number; // walk-cycle phase in radians; undefined = standing
  talkPhase?: number; // drives the mouth while talking
};

export type PersonStyle = {
  role: 'associate' | 'customer';
  skin: string;
  top: string;
  bottom: string;
  hair: Hair;
  hairColor?: string;
  female?: boolean; // narrower shoulders, smaller shoes
  outfit?: Outfit; // default: polo for associates, tee for customers
  accent?: string; // second colour: tee under a jacket, kurti embroidery
  turban?: string; // colour, with hair: 'turban'
  dupatta?: string; // colour of a dupatta draped over the shoulder
  beard?: boolean | 'full' | 'stubble';
  mustache?: boolean;
  glasses?: boolean;
  bindi?: boolean;
  earrings?: boolean;
  watch?: boolean;
  shoes?: string;
  necklace?: string; // premium clients: necklace colour (gold, pearl)
  pocketSquare?: string; // premium clients: pocket square colour, on a jacket
  handbag?: string; // premium clients: handbag colour (gold clasp) when arms: 'bag'
  premium?: boolean; // premium / luxury client (own character sheet; cast in luxury lessons)
  kurta?: boolean; // legacy: same as outfit 'kurta'
  collar?: boolean; // legacy: same as outfit 'shirt'
  retired?: boolean; // kept only so older lessons still render; never cast again
};

const INK = '#15171C';
const MOUTH_IN = '#3A1F1A';

function mix(hex: string, to: string, t: number) {
  const h = (s: string) => {
    const v = s.replace('#', '');
    const f = v.length === 3 ? v.split('').map((c) => c + c).join('') : v;
    return [0, 2, 4].map((i) => parseInt(f.slice(i, i + 2), 16));
  };
  const a = h(hex), b = h(to);
  return `rgb(${a.map((c, i) => Math.round(c + (b[i] - c) * t)).join(',')})`;
}
const shade = (hex: string, t = 0.16) => mix(hex, '#000000', t);
const tint = (hex: string, t = 0.2) => mix(hex, '#FFFFFF', t);

type Pt = { x: number; y: number; ex: number; ey: number; hx: number; hy: number };
const limb = (x: number, y: number, angle: number, len: number, elbow: number): Pt => {
  const a1 = (angle * Math.PI) / 180, half = len / 2;
  const ex = x + Math.sin(a1) * half, ey = y + Math.cos(a1) * half;
  const a2 = a1 + (elbow * Math.PI) / 180;
  return { x, y, ex, ey, hx: ex + Math.sin(a2) * half, hy: ey + Math.cos(a2) * half };
};
// point at t (0 = root, 0.5 = joint, 1 = end) along a two-segment limb
const along = (p: Pt, t: number) => (t <= 0.5
  ? { x: p.x + (p.ex - p.x) * t * 2, y: p.y + (p.ey - p.y) * t * 2 }
  : { x: p.ex + (p.hx - p.ex) * (t - 0.5) * 2, y: p.ey + (p.hy - p.ey) * (t - 0.5) * 2 });
const seg = (p: Pt, t0: number, t1: number) => {
  const pts = [t0, ...(t0 < 0.5 && t1 > 0.5 ? [0.5] : []), t1].map((t) => along(p, t));
  return pts.map((q, i) => `${i ? 'L' : 'M'}${q.x.toFixed(1)} ${q.y.toFixed(1)}`).join(' ');
};

export const Person: React.FC<{ style: PersonStyle; pose: PersonPose; x: number; y: number; scale?: number; flip?: boolean; variant?: Variant }> = ({
  style, pose, x, y, scale = 1, flip = false, variant = 'soft',
}) => {
  const ink = variant === 'ink';
  const { look = 'forward', mouth = 'neutral', walk, talkPhase = 0 } = pose;
  // owner's pick: while talking, relaxed or open arms become the calm clasp
  // gesture (hands together at the waist, lifting a little on the beat)
  const arms: Arms = mouth === 'talk' && walk === undefined && (!pose.arms || pose.arms === 'down' || pose.arms === 'open') ? 'clasp' : pose.arms ?? 'down';
  const f = !!style.female;
  const outfit: Outfit = style.outfit ?? (style.kurta ? 'kurta' : style.collar ? 'shirt' : style.role === 'associate' ? 'polo' : 'tee');
  const hc = style.hairColor ?? (style.hair === 'grey' ? '#B9BBC2' : P.hair);
  const skinSh = shade(style.skin, 0.14);
  const ol = ink ? { stroke: INK, strokeWidth: 3.5, strokeLinejoin: 'round' as const } : {};

  // skeleton
  const G = ink
    ? { hipY: -182, shY: -340, headY: -404, R: 40, Ry: 46, sw: f ? 46 : 52, ww: f ? 38 : 45, armW: 22, legW: f ? 26 : 30, armLen: 170, legLen: 182, handR: 12 }
    : { hipY: -175, shY: -330, headY: -392, R: 47, Ry: 51, sw: f ? 56 : 64, ww: f ? 46 : 56, armW: 28, legW: f ? 34 : 40, armLen: 165, legLen: 175, handR: 15 };
  const { hipY, shY, sw, ww } = G;
  const topY = shY - 14;

  const walking = walk !== undefined;
  const swing = walking ? Math.sin(walk!) : 0;
  const bob = walking ? Math.abs(Math.cos(walk!)) * 6 : 0;
  const legA = swing * 20;

  let lArm = { angle: 8, elbow: -4 }, rArm = { angle: -8, elbow: 4 };
  if (walking) { lArm = { angle: 8 - swing * 16, elbow: -8 }; rArm = { angle: -8 + swing * 16, elbow: 8 }; }
  if (arms === 'fold') { lArm = { angle: 12, elbow: 78 }; rArm = { angle: -12, elbow: -72 }; }
  if (arms === 'open') { lArm = { angle: 30, elbow: 40 }; rArm = { angle: -40, elbow: -30 }; }
  if (arms === 'wave') { rArm = { angle: 140, elbow: 20 + Math.sin(talkPhase * 0.7) * 14 }; }
  if (arms === 'bag') { lArm = { angle: 4, elbow: 0 }; }
  if (arms === 'bill' || arms === 'show' || arms === 'coupon') { rArm = { angle: 30, elbow: 130 }; }

  const ax = sw - 8, ay = shY + 16;
  let L = limb(-ax, ay, lArm.angle, G.armLen, lArm.elbow);
  let Rt = limb(ax, ay, rArm.angle, G.armLen, rArm.elbow);

  // talking gestures: elbow and hand are placed directly, so a forearm held
  // toward the viewer reads short (foreshortened) instead of crossing the body
  const talking = mouth === 'talk';
  const g = talkPhase * 0.17; // beat phase, about 1.2 s per beat at 30 fps
  const beat = (o: number) => (talking ? Math.sin(g + o) : 0);
  const k = G.armLen / 165;
  const place = (sx: number, ex: number, ey: number, hx: number, hy: number): Pt =>
    ({ x: sx, y: ay, ex: sx + ex * k, ey: ay + ey * k, hx: sx + hx * k, hy: ay + hy * k });
  if (arms === 'explain') {
    // both hands open in front, palms up, rising and falling in turn
    const bl = beat(0), br = beat(Math.PI);
    L = place(-ax, -12, 78, 22 - 8 * bl, 92 - 14 * bl);
    Rt = place(ax, 12, 78, -22 + 8 * br, 92 - 14 * br);
  } else if (arms === 'emphasis') {
    // one hand marks the beats; every few seconds it opens out in a sweep
    const b = beat(0), sweep = talking ? Math.max(0, Math.sin(g * 0.35)) : 0;
    Rt = place(ax, 14, 78, 26 + 6 * b + 34 * sweep, 60 - 14 * Math.abs(b) - 10 * sweep);
  } else if (arms === 'phone') {
    // right hand up at the ear holding a phone
    Rt = place(ax, 40, 34, -10, (G.headY + 4 - ay) / k);
  } else if (arms === 'box') {
    // carrying a shoebox in front at the waist, a hand on each end
    L = place(-ax, -14, 80, 22, 120);
    Rt = place(ax, 14, 80, -22, 120);
  } else if (arms === 'clasp') {
    // hands held together at the waist; they part and lift a little on the beat
    const b = Math.max(0, beat(0));
    L = place(-ax, -6, 82, 46 - 14 * b, 118 - 12 * b);
    Rt = place(ax, 6, 82, -46 + 14 * b, 118 - 12 * b);
  }
  const sleeve = outfit === 'polo' || outfit === 'tee' ? 0.32 : outfit === 'kurti' ? 0.78 : 1; // share of the arm in sleeve

  const arm = (p: Pt, key: string, withWatch = false, palm = false) => {
    const w = G.armW;
    const full = seg(p, 0, 1);
    const cov = sleeve < 1 ? seg(p, 0, sleeve) : full;
    const wp = along(p, 0.86);
    return (
      <g key={key}>
        {ink ? <path d={full} stroke={INK} strokeWidth={(sleeve < 1 ? w - 6 : w) + 7} strokeLinecap="round" strokeLinejoin="round" fill="none" /> : null}
        <path d={full} stroke={sleeve < 1 ? style.skin : style.top} strokeWidth={sleeve < 1 ? w - 6 : w} strokeLinecap="round" strokeLinejoin="round" fill="none" />
        {sleeve < 1 ? (
          <>
            {ink ? <path d={cov} stroke={INK} strokeWidth={w + 11} strokeLinecap="round" strokeLinejoin="round" fill="none" /> : null}
            <path d={cov} stroke={style.top} strokeWidth={w + 4} strokeLinecap="round" strokeLinejoin="round" fill="none" />
          </>
        ) : !ink ? (
          <path d={seg(p, 0.86, 0.93)} stroke={shade(style.top, 0.2)} strokeWidth={w + 2} strokeLinecap="butt" fill="none" />
        ) : null}
        {withWatch && style.watch ? <rect x={wp.x - 9} y={wp.y - 7} width={18} height={14} rx={4} fill={INK} stroke={ink ? INK : '#D9A441'} strokeWidth={2} /> : null}
        {palm ? (
          // open hand, palm up
          <g>
            <ellipse cx={p.hx} cy={p.hy} rx={G.handR * 1.25} ry={G.handR * 0.8} fill={style.skin} {...ol} />
            {!ink ? <ellipse cx={p.hx} cy={p.hy - 2} rx={G.handR * 0.8} ry={G.handR * 0.42} fill={tint(style.skin, 0.22)} /> : null}
          </g>
        ) : (
          <>
            <circle cx={p.hx} cy={p.hy} r={G.handR} fill={style.skin} {...ol} />
            {!ink ? <path d={`M${p.hx - 8} ${p.hy - 6} q 6 -6 12 0`} stroke={skinSh} strokeWidth={3} fill="none" strokeLinecap="round" /> : null}
          </>
        )}
      </g>
    );
  };

  // legs and shoes
  const legL = limb(-(ww * 0.42), hipY, legA, G.legLen, walking ? Math.max(0, -swing) * 18 : 0);
  const legR = limb(ww * 0.42, hipY, -legA, G.legLen, walking ? Math.max(0, swing) * 18 : 0);
  const shoeCol = style.shoes ?? (f ? '#6E4A3A' : INK);
  const leg = (p: Pt, k: string) => (
    <g key={k}>
      {ink ? <path d={seg(p, 0, 1)} stroke={INK} strokeWidth={G.legW + 7} strokeLinecap="round" strokeLinejoin="round" fill="none" /> : null}
      <path d={seg(p, 0, 1)} stroke={style.bottom} strokeWidth={G.legW} strokeLinecap="round" strokeLinejoin="round" fill="none" />
      {!ink ? <path d={seg(p, 0.08, 0.92)} stroke={shade(style.bottom, 0.12)} strokeWidth={2.5} fill="none" strokeLinecap="round" /> : null}
    </g>
  );
  const shoe = (p: Pt, k: string) => {
    const sx = p.hx, sy = p.hy + 2, hw = f ? 21 : 27;
    return (
      <g key={k}>
        <path d={`M${sx - hw} ${sy} Q${sx - hw} ${sy - 18} ${sx - hw * 0.4} ${sy - 20} L${sx + hw * 0.4} ${sy - 20} Q${sx + hw} ${sy - 18} ${sx + hw} ${sy} Q${sx + hw} ${sy + 6} ${sx + hw - 6} ${sy + 6} L${sx - hw + 6} ${sy + 6} Q${sx - hw} ${sy + 6} ${sx - hw} ${sy} Z`} fill={shoeCol} {...ol} />
        {!ink ? <path d={`M${sx - hw + 4} ${sy + 2} L${sx + hw - 4} ${sy + 2}`} stroke={tint(shoeCol, 0.25)} strokeWidth={3} strokeLinecap="round" /> : null}
      </g>
    );
  };

  // torso
  const len = outfit === 'kurta' ? 96 : outfit === 'kurti' ? 84 : outfit === 'tee' || outfit === 'jacket' ? 22 : 14;
  const flare = outfit === 'kurta' || outfit === 'kurti' ? 14 : 0;
  const hemY = hipY + len;
  const torso = `M${-sw} ${shY + 8} Q${-sw} ${topY} ${-sw + 24} ${topY} L${sw - 24} ${topY} Q${sw} ${topY} ${sw} ${shY + 8} L${ww + flare} ${hemY} Q0 ${hemY + 10} ${-ww - flare} ${hemY} Z`;
  const torsoShade = `M${sw * 0.32} ${topY} L${sw - 24} ${topY} Q${sw} ${topY} ${sw} ${shY + 8} L${ww + flare} ${hemY} Q${(ww + flare) * 0.6} ${hemY + 7} ${sw * 0.3} ${hemY + 8} Q${sw * 0.5} ${(topY + hemY) / 2} ${sw * 0.32} ${topY} Z`;

  const outfitDetail = (() => {
    const t = style.top;
    const det = tint(t, 0.16);
    switch (outfit) {
      case 'polo':
        return (
          <g>
            <rect x={-5} y={topY + 6} width={10} height={54} rx={3} fill={shade(t, 0.12)} />
            {[22, 42].map((dy) => <circle key={dy} cx={0} cy={topY + dy} r={2.8} fill={tint(t, 0.4)} />)}
            <path d={`M-24 ${topY} L-3 ${topY + 28} L-26 ${topY + 24} Z`} fill={det} {...ol} />
            <path d={`M24 ${topY} L3 ${topY + 28} L26 ${topY + 24} Z`} fill={det} {...ol} />
          </g>
        );
      case 'shirt':
        return (
          <g>
            <path d={`M0 ${topY + 26} L0 ${hemY - 4}`} stroke={shade(t, 0.18)} strokeWidth={3} />
            {[44, 74, 104, 134].map((dy) => <circle key={dy} cx={0} cy={topY + dy} r={2.6} fill={tint(t, 0.45)} />)}
            <path d={`M-42 ${topY + 46} L-16 ${topY + 46} L-16 ${topY + 70} Q-29 ${topY + 76} -42 ${topY + 70} Z`} fill="none" stroke={shade(t, 0.18)} strokeWidth={2.5} />
            <path d={`M-26 ${topY - 2} L0 ${topY + 26} L-30 ${topY + 22} Z`} fill={tint(t, 0.5)} {...ol} />
            <path d={`M26 ${topY - 2} L0 ${topY + 26} L30 ${topY + 22} Z`} fill={tint(t, 0.5)} {...ol} />
            <rect x={-ww + 2} y={hipY + 2} width={(ww - 2) * 2} height={10} rx={3} fill={shade(style.bottom, 0.35)} />
          </g>
        );
      case 'tee':
        return <path d={`M-20 ${topY + 1} Q0 ${topY + 20} 20 ${topY + 1}`} stroke={ink ? INK : shade(t, 0.22)} strokeWidth={ink ? 3.5 : 6} fill="none" strokeLinecap="round" />;
      case 'jacket': {
        const a = style.accent ?? P.surface;
        return (
          <g>
            <path d={`M-18 ${topY} L18 ${topY} L16 ${hemY + 4} L-16 ${hemY + 4} Z`} fill={a} {...ol} />
            <path d={`M-18 ${topY} Q0 ${topY + 16} 18 ${topY}`} stroke={shade(a, 0.2)} strokeWidth={4} fill="none" />
            <path d={`M-18 ${topY} L-30 ${topY + 60} L-18 ${topY + 90}`} stroke={shade(t, 0.25)} strokeWidth={4} fill="none" strokeLinejoin="round" />
            <path d={`M18 ${topY} L30 ${topY + 60} L18 ${topY + 90}`} stroke={shade(t, 0.25)} strokeWidth={4} fill="none" strokeLinejoin="round" />
          </g>
        );
      }
      case 'kurta':
        return (
          <g>
            <rect x={-22} y={topY - 8} width={44} height={14} rx={6} fill={shade(t, 0.1)} {...ol} />
            <rect x={-6} y={topY + 4} width={12} height={70} rx={4} fill={shade(t, 0.08)} />
            {[18, 38, 58].map((dy) => <circle key={dy} cx={0} cy={topY + dy} r={3} fill="#C9A24B" />)}
            <path d={`M${-ww - 10} ${hemY - 2} L${-ww - 4} ${hemY - 40} M${ww + 10} ${hemY - 2} L${ww + 4} ${hemY - 40}`} stroke={shade(t, 0.2)} strokeWidth={3} />
          </g>
        );
      case 'kurti': {
        const a = style.accent ?? '#D9A441';
        return (
          <g>
            <path d={`M-22 ${topY} Q-22 ${topY + 44} 0 ${topY + 48} Q22 ${topY + 44} 22 ${topY}`} fill={shade(t, 0.1)} stroke={a} strokeWidth={5} />
            {[-14, 0, 14].map((dx, i) => <circle key={i} cx={dx} cy={topY + (dx === 0 ? 60 : 56)} r={3.2} fill={a} />)}
            <path d={`M${-ww - 10} ${hemY - 2} L${-ww - 4} ${hemY - 36} M${ww + 10} ${hemY - 2} L${ww + 4} ${hemY - 36}`} stroke={shade(t, 0.2)} strokeWidth={3} />
          </g>
        );
      }
    }
  })();

  const isAssoc = style.role === 'associate';
  const lanyard = isAssoc ? (
    <g>
      <path d={`M-24 ${topY + 6} L-6 ${shY + 80} M24 ${topY + 6} L6 ${shY + 80}`} stroke={P.lime} strokeWidth={ink ? 5 : 6} strokeLinecap="round" />
      <rect x={-6} y={shY + 74} width={12} height={10} rx={2} fill={P.steel} />
      <rect x={-25} y={shY + 82} width={50} height={62} rx={8} fill={P.surface} {...ol} />
      {STORE_BRANDING === 'uniform' ? (
        // store ID card: the school's logo printed on the badge
        <g>
          <rect x={-25} y={shY + 82} width={50} height={6} rx={3} fill={P.lime} />
          <image href={staticFile('brand/logo.png')} x={-17} y={shY + 90} width={34} height={34} />
          <rect x={-14} y={shY + 129} width={28} height={5} rx={2} fill={P.inkSoft} />
        </g>
      ) : (
        <>
          <rect x={-25} y={shY + 82} width={50} height={15} rx={6} fill={P.lime} />
          <rect x={-15} y={shY + 106} width={30} height={5} rx={2} fill={P.inkSoft} />
          <rect x={-15} y={shY + 118} width={22} height={5} rx={2} fill={P.mutedSoft} />
        </>
      )}
    </g>
  ) : null;

  const dupatta = style.dupatta ? (
    <g>
      <path d={`M${-sw + 4} ${shY - 4} L${-sw + 40} ${topY - 2} L${ww + 6} ${hipY + 46} L${ww - 30} ${hipY + 60} Z`} fill={style.dupatta} {...ol} />
      {!ink ? <path d={`M${-sw + 40} ${topY + 2} L${ww + 2} ${hipY + 44}`} stroke={tint(style.dupatta, 0.35)} strokeWidth={4} /> : null}
    </g>
  ) : null;

  // ---------- head: local coords centred on the face, drawn for R=47, Ry=51 and scaled for ink
  const kx = G.R / 47, ky = G.Ry / 51;
  // while talking the head nods and tilts a little with the beat
  const headTilt = (look === 'down' ? 10 : look === 'left' ? -5 : look === 'right' ? 5 : 0) + (talking ? 2.5 * Math.sin(g * 2 + 0.5) : 0);
  const nod = talking ? 1.8 * Math.sin(g * 2) : 0;
  const eyeDX = look === 'left' ? -8 : look === 'right' ? 8 : 0;
  const eyeDY = look === 'down' ? 8 : 0;
  const nss = { vectorEffect: 'non-scaling-stroke' as const };
  const hol = ink ? { ...ol, ...nss } : {};
  const brow = mouth === 'smile' ? -3 : talking ? -2 - 2 * Math.max(0, Math.sin(g * 2)) : 0;
  const browCol = ink ? INK : style.hair === 'grey' ? '#8E9098' : hc;
  const beard = style.beard === true ? 'full' : style.beard || null;

  const hairBack = (() => {
    switch (style.hair) {
      case 'long': return <path d="M-52 -14 Q-60 60 -48 100 L48 100 Q60 60 52 -14 Z" fill={hc} {...hol} />;
      case 'ponytail': return <path d="M28 -44 Q74 -36 68 28 Q64 72 44 86 Q52 40 36 -8 Z" fill={hc} {...hol} />;
      case 'bun': return <circle cx={0} cy={-64} r={23} fill={hc} {...hol} />;
      case 'curly': return <g fill={hc}>{[[-50, -6], [-46, 26], [50, -6], [46, 26], [-38, -42], [38, -42], [0, -58]].map(([cx, cy], i) => <circle key={i} cx={cx} cy={cy} r={26} {...hol} />)}</g>;
      case 'bob': return <path d="M-56 -12 Q-60 40 -42 50 L42 50 Q60 40 56 -12 Z" fill={hc} {...hol} />;
      default: return null;
    }
  })();
  const hairFront = (() => {
    switch (style.hair) {
      case 'short': return (
        <g fill={hc}>
          <path d="M-49 -2 Q-52 -62 0 -62 Q52 -62 49 -2 Q46 -28 30 -36 Q8 -30 -14 -38 Q-38 -32 -49 -2 Z" {...hol} />
          <path d="M-47 -10 L-41 -10 L-42 12 L-47 8 Z M47 -10 L41 -10 L42 12 L47 8 Z" />
        </g>
      );
      case 'side': return (
        <g>
          <path d="M-49 2 Q-54 -60 4 -63 Q52 -60 50 -4 Q44 -34 6 -38 Q-26 -36 -49 2 Z" fill={hc} {...hol} />
          {!ink ? <path d="M6 -38 Q-6 -46 -10 -53" stroke={tint(hc, 0.18)} strokeWidth={3} fill="none" strokeLinecap="round" /> : null}
        </g>
      );
      case 'grey': return (
        <g fill={hc}>
          <path d="M-49 6 Q-51 -32 -34 -46 Q-41 -20 -44 8 Z M49 6 Q51 -32 34 -46 Q41 -20 44 8 Z" {...hol} />
          <path d="M-32 -46 Q0 -58 32 -46 Q0 -51 -32 -46 Z" />
        </g>
      );
      case 'turban': {
        const tc = style.turban ?? '#7E2D3A';
        return (
          <g>
            <path d="M-53 -2 Q-62 -66 -4 -86 Q0 -87 4 -86 Q62 -66 53 -2 Q42 -26 0 -31 Q-42 -26 -53 -2 Z" fill={tc} {...hol} />
            <g stroke={ink ? INK : shade(tc, 0.25)} strokeWidth={ink ? 2.5 : 3.5} fill="none" strokeLinecap="round" {...nss}>
              <path d="M-46 -18 Q-6 -44 42 -62" />
              {!ink ? <path d="M-48 -36 Q-4 -60 30 -78" /> : null}
              <path d="M-30 -27 Q0 -40 46 -30" />
            </g>
          </g>
        );
      }
      case 'long':
      case 'bun':
      case 'braid':
        return (
          <g>
            <path d="M-50 4 Q-52 -60 0 -61 Q52 -60 50 4 Q44 -26 6 -34 L0 -40 L-6 -34 Q-44 -26 -50 4 Z" fill={hc} {...hol} />
            {style.hair === 'long' ? <path d="M-50 0 Q-58 52 -44 92 Q-34 70 -38 20 Z M50 0 Q58 52 44 92 Q34 70 38 20 Z" fill={hc} {...hol} /> : null}
          </g>
        );
      case 'ponytail': return <path d="M-50 2 Q-52 -60 0 -61 Q52 -60 50 2 Q40 -30 0 -36 Q-40 -30 -50 2 Z" fill={hc} {...hol} />;
      case 'bob': return <path d="M-51 -2 Q-52 -63 0 -63 Q52 -63 51 -2 Q34 -22 4 -26 Q-24 -26 -51 -2 Z" fill={hc} {...hol} />;
      case 'curly': return <g fill={hc}>{[[-40, -30], [-20, -46], [2, -50], [24, -46], [42, -30]].map(([cx, cy], i) => <circle key={i} cx={cx} cy={cy} r={18} {...hol} />)}</g>;
      default: return null;
    }
  })();
  const braid = style.hair === 'braid' ? (
    <g fill={hc}>{[0, 1, 2, 3, 4, 5].map((i) => <ellipse key={i} cx={44 + i * 2} cy={34 + i * 22} rx={12 - i * 0.6} ry={14} {...hol} />)}</g>
  ) : null;

  const face = (
    <g transform={`translate(${eyeDX * 0.5} ${eyeDY * 0.5})`}>
      <path d={`M-28 ${-20 + brow} Q-18 ${-25 + brow} -8 ${-20 + brow} M8 ${-20 + brow} Q18 ${-25 + brow} 28 ${-20 + brow}`} stroke={browCol} strokeWidth={ink ? 3 : 4.5} fill="none" strokeLinecap="round" {...nss} />
      {style.bindi ? <circle cx={0} cy={-26} r={3.6} fill="#C2362F" /> : null}
      {look === 'down' ? (
        <path d="M-23 0 Q-17 4 -11 0 M11 0 Q17 4 23 0" stroke={INK} strokeWidth={ink ? 3 : 3.5} fill="none" strokeLinecap="round" {...nss} />
      ) : ink ? (
        <g fill={INK}><circle cx={-17 + eyeDX * 0.5} cy={-3} r={4.4} /><circle cx={17 + eyeDX * 0.5} cy={-3} r={4.4} /></g>
      ) : (
        <g>
          <ellipse cx={-17 + eyeDX * 0.5} cy={-3} rx={5.8} ry={7} fill={INK} />
          <ellipse cx={17 + eyeDX * 0.5} cy={-3} rx={5.8} ry={7} fill={INK} />
          <circle cx={-15 + eyeDX * 0.5} cy={-6} r={1.9} fill="#fff" />
          <circle cx={19 + eyeDX * 0.5} cy={-6} r={1.9} fill="#fff" />
        </g>
      )}
      {ink
        ? <path d="M2 -1 L-4 13 L3 13" stroke={INK} strokeWidth={3} fill="none" strokeLinecap="round" strokeLinejoin="round" {...nss} />
        : <path d="M-1 4 Q6 12 0 15" stroke={skinSh} strokeWidth={3.5} fill="none" strokeLinecap="round" />}
      {!ink ? <g fill="#E07A6A" opacity={0.2}><ellipse cx={-28} cy={14} rx={9} ry={5} /><ellipse cx={28} cy={14} rx={9} ry={5} /></g> : null}
    </g>
  );

  const facialHair = (
    <g>
      {beard === 'full' ? <path d="M-46 4 Q-48 74 0 80 Q48 74 46 4 Q40 30 22 32 Q8 26 0 30 Q-8 26 -22 32 Q-40 30 -46 4 Z" fill={hc} {...hol} /> : null}
      {beard === 'stubble' ? <path d="M-45 6 Q-46 58 0 62 Q46 58 45 6 Q38 30 0 32 Q-38 30 -45 6 Z" fill={hc} opacity={0.22} /> : null}
      {beard === 'full' ? <ellipse cx={0} cy={28} rx={14} ry={7} fill={style.skin} /> : null}
    </g>
  );
  const talkOpen = 3 + Math.abs(Math.sin(talkPhase)) * 7;
  const mouthEl = (
    <g transform={`translate(${eyeDX * 0.5} ${eyeDY * 0.5})`}>
      {mouth === 'talk' ? (
        ink
          ? <ellipse cx={0} cy={27} rx={9} ry={talkOpen * 0.8} fill={INK} />
          : <g><ellipse cx={0} cy={27} rx={10.5} ry={talkOpen} fill={MOUTH_IN} /><ellipse cx={0} cy={27 + talkOpen * 0.5} rx={6} ry={talkOpen * 0.35} fill="#D9776B" /></g>
      ) : mouth === 'smile' ? (
        ink
          ? <path d="M-13 22 Q0 35 13 22" stroke={INK} strokeWidth={3} fill="none" strokeLinecap="round" {...nss} />
          : <g><path d="M-15 22 Q0 25 15 22 Q12 38 0 38 Q-12 38 -15 22 Z" fill={MOUTH_IN} /><path d="M-12 23 Q0 25.5 12 23 L11 27 Q0 29 -11 27 Z" fill="#fff" /></g>
      ) : (
        <path d={look === 'down' ? 'M-9 27 L9 27' : 'M-10 25 Q0 29 10 25'} stroke={INK} strokeWidth={ink ? 3 : 4.5} strokeLinecap="round" fill="none" {...nss} />
      )}
      {style.mustache || beard === 'full'
        ? <path d="M-22 19 Q-10 11 0 16 Q10 11 22 19 Q12 23 0 20 Q-12 23 -22 19 Z" fill={hc} {...hol} />
        : null}
    </g>
  );

  // long hair falls behind the shoulders, so it is drawn before the body
  const backBehind = style.hair === 'long';
  const headT = `translate(0 ${G.headY + nod}) rotate(${headTilt}) scale(${kx} ${ky})`;
  const head = (
    <g transform={headT}>
      {!backBehind ? hairBack : null}
      <ellipse cx={-46} cy={4} rx={8} ry={12} fill={style.skin} {...hol} />
      <ellipse cx={46} cy={4} rx={8} ry={12} fill={style.skin} {...hol} />
      {!ink ? <><ellipse cx={-46} cy={5} rx={3.5} ry={6} fill={skinSh} /><ellipse cx={46} cy={5} rx={3.5} ry={6} fill={skinSh} /></> : null}
      {style.earrings ? <><circle cx={-46} cy={19} r={4.5} fill="#D9A441" /><circle cx={46} cy={19} r={4.5} fill="#D9A441" /></> : null}
      <ellipse cx={0} cy={0} rx={47} ry={51} fill={style.skin} {...hol} />
      {face}
      {facialHair}
      {mouthEl}
      {hairFront}
      {style.glasses ? (
        <g stroke={INK} strokeWidth={ink ? 3 : 3.5} fill="rgba(255,255,255,0.14)" {...nss}>
          <circle cx={-17} cy={-3} r={14} />
          <circle cx={17} cy={-3} r={14} />
          <path d="M-3 -4 Q0 -7 3 -4 M-31 -5 L-45 -8 M31 -5 L45 -8" fill="none" />
        </g>
      ) : null}
    </g>
  );

  const foldFront = arms === 'fold' || arms === 'explain' || arms === 'clasp' || arms === 'box'; // left arm drawn in front of the body
  const boxY = ay + 120 * (G.armLen / 165);
  const shoebox = arms === 'box' ? (
    <g transform={`translate(0 ${boxY})`}>
      <rect x={-78} y={-44} width={156} height={66} rx={6} fill="#C9785B" {...ol} />
      <rect x={-82} y={-50} width={164} height={20} rx={5} fill={shade('#C9785B', 0.18)} {...ol} />
      <rect x={-34} y={-6} width={68} height={18} rx={3} fill={P.surface} />
    </g>
  ) : null;
  const bill = arms === 'bill' ? (
    <g transform={`translate(${Rt.hx - 4} ${Rt.hy - 6}) rotate(8)`}>
      <rect x={-8} y={-88} width={58} height={92} rx={4} fill={P.surface} stroke={ink ? INK : P.borderStrong} strokeWidth={ink ? 3 : 2} />
      {[0, 1, 2, 3, 4].map((i) => <rect key={i} x={0} y={-76 + i * 14} width={i === 3 ? 40 : 30 - (i % 2) * 8} height={5} rx={2} fill={i === 3 ? '#D9534F' : P.mutedSoft} />)}
      <circle cx={4} cy={0} r={G.handR + 1} fill={style.skin} {...ol} />
    </g>
  ) : arms === 'show' ? (
    // holding a phone up with the screen turned out (a payment screen)
    <g transform={`translate(${Rt.hx - 2} ${Rt.hy - 8}) rotate(6)`}>
      <rect x={-6} y={-96} width={52} height={96} rx={9} fill={P.ink} />
      <rect x={-1} y={-89} width={42} height={80} rx={5} fill="#E6F4E8" />
      <circle cx={20} cy={-58} r={11} fill="#2F8F4E" />
      <path d="M14 -58 L18.5 -53.5 L26 -62" stroke="#fff" strokeWidth={3} fill="none" strokeLinecap="round" strokeLinejoin="round" />
      <rect x={6} y={-38} width={28} height={6} rx={3} fill="#2F8F4E" opacity={0.7} />
      <rect x={10} y={-26} width={20} height={5} rx={2.5} fill={P.mutedSoft} />
      <circle cx={4} cy={0} r={G.handR + 1} fill={style.skin} {...ol} />
    </g>
  ) : arms === 'coupon' ? (
    // holding a phone up with a coupon ticket on the screen
    <g transform={`translate(${Rt.hx - 2} ${Rt.hy - 8}) rotate(6)`}>
      <rect x={-6} y={-96} width={52} height={96} rx={9} fill={P.ink} />
      <rect x={-1} y={-89} width={42} height={80} rx={5} fill="#F1F2F4" />
      <rect x={3} y={-80} width={34} height={44} rx={4} fill={P.surface} stroke={P.ink} strokeWidth={2} />
      <rect x={8} y={-72} width={20} height={7} rx={2} fill={P.ink} />
      <rect x={8} y={-60} width={24} height={4} rx={2} fill={P.lime} />
      {[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={8 + i * 4} y={-50} width={i % 2 ? 1.5 : 2.5} height={9} fill={P.ink} />)}
      <rect x={6} y={-28} width={28} height={6} rx={3} fill={P.mutedSoft} />
      <circle cx={4} cy={0} r={G.handR + 1} fill={style.skin} {...ol} />
    </g>
  ) : null;

  return (
    <g transform={`translate(${x} ${y - bob}) scale(${flip ? -scale : scale} ${scale})`}>
      <ellipse cx={0} cy={bob + 4} rx={80} ry={12} fill="rgba(21,23,28,0.08)" />
      {leg(legL, 'll')}
      {leg(legR, 'lr')}
      {shoe(legL, 'sl')}
      {shoe(legR, 'sr')}
      {!foldFront ? arm(L, 'al', true) : null}
      {arms === 'bag' ? (
        <g transform={`translate(${L.hx} ${L.hy - 20})`}>
          <path d="M-18 0 Q0 -40 18 0" stroke={style.handbag ?? P.bag} strokeWidth={6} fill="none" />
          <rect x={-34} y={-2} width={68} height={56} rx={12} fill={style.handbag ?? P.bag} {...ol} />
          {!ink ? <rect x={-34} y={14} width={68} height={6} fill={shade(style.handbag ?? P.bag, 0.2)} /> : null}
          {style.handbag ? <rect x={-8} y={10} width={16} height={10} rx={3} fill="#C9A24B" /> : null}
        </g>
      ) : null}
      {backBehind ? <g transform={headT}>{hairBack}</g> : null}
      <rect x={-13} y={G.headY + G.Ry - 14} width={26} height={shY - (G.headY + G.Ry) + 4} rx={8} fill={style.skin} {...ol} />
      {!ink ? <rect x={-13} y={G.headY + G.Ry - 4} width={26} height={10} fill={skinSh} /> : null}
      <path d={torso} fill={style.top} {...ol} />
      {!ink ? <path d={torsoShade} fill={shade(style.top, 0.1)} /> : null}
      {outfitDetail}
      {style.necklace ? (
        <g>
          <path d={`M-19 ${topY + 1} Q0 ${topY + 30} 19 ${topY + 1}`} stroke={style.necklace} strokeWidth={4} fill="none" strokeLinecap="round" />
          <circle cx={0} cy={topY + 18} r={5.5} fill={style.necklace} {...ol} />
        </g>
      ) : null}
      {style.pocketSquare && outfit === 'jacket' ? (
        <path d={`M${-sw * 0.62} ${topY + 52} L${-sw * 0.62 + 26} ${topY + 52} L${-sw * 0.62 + 20} ${topY + 40} L${-sw * 0.62 + 12} ${topY + 47} L${-sw * 0.62 + 6} ${topY + 40} Z`} fill={style.pocketSquare} {...ol} />
      ) : null}
      {dupatta}
      {lanyard}
      {shoebox}
      {foldFront ? arm(L, 'al', true, arms === 'explain') : null}
      {arm(Rt, 'ar', false, arms === 'explain' || arms === 'emphasis')}
      {bill}
      {head}
      {arms === 'phone' ? (
        <g transform={`translate(${Rt.hx + 2} ${Rt.hy - 4}) rotate(-12)`}>
          <rect x={-11} y={-34} width={22} height={52} rx={6} fill={P.ink} />
          <rect x={-7} y={-28} width={14} height={36} rx={3} fill="#2F3A4A" />
          <circle cx={0} cy={6} r={G.handR} fill={style.skin} {...ol} />
        </g>
      ) : null}
      {braid ? <g transform={`translate(0 ${G.headY + nod}) scale(${kx} ${ky})`}>{braid}</g> : null}
    </g>
  );
};
