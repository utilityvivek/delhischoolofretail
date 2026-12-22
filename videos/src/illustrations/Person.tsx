import React from 'react';
import { staticFile } from 'remotion';
import { P } from './palette';
import { STORE_BRANDING } from './branding';
import { PersonRich } from './PersonRich';

/** true: people are drawn by PersonRich ("people": "detailed" in lesson.json) */
export const RichPeople = React.createContext(false);

// A person drawn around their feet at (0, 0), facing the viewer, about 450
// units tall. Poses are plain data so scenes can blend them. Two drawing
// styles share one skeleton:
//   soft — flat colour with gentle shading and expressive faces (no outlines)
//   ink  — slimmer editorial figures with ink outlines and minimal faces

export type Look = 'forward' | 'down' | 'left' | 'right';
export type Mouth = 'neutral' | 'smile' | 'talk';
export type Arms = 'down' | 'fold' | 'wave' | 'open' | 'bag' | 'bill' | 'explain' | 'emphasis' | 'clasp' | 'box' | 'phone' | 'show' | 'coupon' | 'raise' | 'chest' | 'invite' | 'text' | 'write' | 'reach' | 'namaste' | 'watch' | 'point' | 'carry' | 'hair'
  | 'count1' | 'count2' | 'count3' | 'thumb' | 'stop' | 'think' | 'welcome' | 'hips'; // detailed people only
export type Variant = 'soft' | 'ink';
export type Outfit = 'polo' | 'shirt' | 'tee' | 'kurta' | 'kurti' | 'jacket';
export type Hair = 'bun' | 'long' | 'short' | 'ponytail' | 'curly' | 'side' | 'bob' | 'braid' | 'grey' | 'turban';

export type PersonPose = {
  look?: Look;
  mouth?: Mouth;
  arms?: Arms;
  walk?: number; // walk-cycle phase in radians; undefined = standing
  talkPhase?: number; // drives the mouth while talking
  // Living characters (all optional; leaving `alive` off draws exactly as before).
  alive?: boolean; // voice-driven mouth, blinks, head turn, blended arms, drawn hands
  open?: number; // 0..1 how open the mouth is, from the voice
  wide?: number; // -1 rounded (o, u) … +1 wide (e, i)
  blink?: number; // 0 open … 1 shut
  turn?: number; // -1 facing left … +1 facing right
  tilt?: number; // extra head tilt, degrees
  gaze?: number; // small sideways eye drift
  brow?: number; // brows up (positive) or down
  happy?: number; // -1 sad or worried … 0 neutral … 1 smile, also while talking
  breathe?: number; // breathing phase, radians
  lean?: number; // whole-body lean, degrees
  from?: Arms; // arms are moving from this pose …
  t?: number; // … and are this far (0..1) to `arms`
  dir?: number; // detailed people: walking left (-1) or right (1) …
  walkAmt?: number; // … how far into the walk (0 standing, 1 full stride) …
  gait?: number; // … 0 walking, 1 running …
  stride?: number; // … and the ground covered in one full cycle
  talkAmt?: number; // detailed people: eases in and out around a spoken line, so the head never jumps
  shake?: number; // 0..1: hands that tremble around what they hold
  nod?: number; // head down (positive) a few units, for nodding along
  down?: number; // 0..1 eyes lowered: reading, folding, or not looking up
  item?: 'phone' | 'shirt' | 'file' | 'slip' | 'diary' | 'shirts' | 'kurta' | 'packet' | 'carrybag' | 'carton' | 'water'; // held: phone or slip with 'text' / 'reach', shirt or file with 'carry' / 'watch'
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
  tie?: string; // over a shirt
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
  backpack?: string; // colour of a backpack worn on both shoulders
  cap?: string; // colour of a peaked security cap
  rich?: Partial<PersonStyle>; // extra or changed details, used only by the detailed drawing
  name?: string; // on the ID card
  print?: 'stripe' | 'check' | 'buti' | 'melange'; printColor?: string; tipping?: string; pen?: boolean; belt?: string; jeans?: boolean;
  bangles?: string[]; kada?: boolean; watchStrap?: string; nails?: string;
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

// The speaking mouth. `open` follows the loudness of the voice and `wide` the vowel, so
// it closes on m / b / p, rounds on o / u and stretches on e / i.
export const LiveMouth: React.FC<{ open: number; wide: number; happy: number; down: boolean }> = ({ open, wide, happy, down }) => {
  const y = 25 - 1.5 * happy;
  if (open < 0.07) {
    // closed: a soft line that curls into a smile; a big smile shows teeth
    if (happy > 0.85 && !down) {
      return <g><path d={`M-15 ${y - 3} Q0 ${y} 15 ${y - 3} Q12 ${y + 13} 0 ${y + 13} Q-12 ${y + 13} -15 ${y - 3} Z`} fill={MOUTH_IN} /><path d={`M-12.5 ${y - 2} Q0 ${y + 0.6} 12.500 ${y - 2} L11 ${y + 3} Q0 ${y + 5} -11 ${y + 3} Z`} fill="#fff" /></g>;
    }
    const hw = 10 + 4 * happy + 2 * wide;
    return <path d={`M${-hw} ${y - 2.5 * happy} Q0 ${y + 3 + 6 * happy} ${hw} ${y - 2.5 * happy}`} stroke={INK} strokeWidth={4.2} strokeLinecap="round" fill="none" />;
  }
  const hw = 10.5 + 4 * wide + 2.5 * happy + 1.5 * open, d = 4 + 17 * open * (wide > 0 ? 1 - 0.3 * wide : 1), c = 2.5 * happy;
  return (
    <g>
      <path d={`M${-hw} ${y - c} Q0 ${y - 3 + c * 0.6} ${hw} ${y - c} Q${hw * 0.9} ${y + d} 0 ${y + d} Q${-hw * 0.9} ${y + d} ${-hw} ${y - c} Z`} fill={MOUTH_IN} stroke={MOUTH_IN} strokeWidth={2} strokeLinejoin="round" />
      {open > 0.18 && wide > -0.55 ? <path d={`M${-hw * 0.78} ${y - c * 0.7} Q0 ${y - 1.6 + c * 0.6} ${hw * 0.78} ${y - c * 0.7} L${hw * 0.68} ${y + 3.2} Q0 ${y + 4.6} ${-hw * 0.68} ${y + 3.2} Z`} fill="#fff" /> : null}
      {open > 0.4 ? <ellipse cx={0} cy={y + d * 0.76} rx={hw * 0.52} ry={d * 0.2} fill="#D9776B" /> : null}
    </g>
  );
};

// A simple drawn hand: relaxed fist, or an open palm with four fingers and a thumb,
// pointing the way the forearm points.
const Hand: React.FC<{ p: Pt; skin: string; open: boolean; r: number }> = ({ p, skin, open, r }) => {
  const a = (Math.atan2(p.hy - p.ey, p.hx - p.ex) * 180) / Math.PI;
  const line = shade(skin, 0.16);
  const side = p.hx > p.ex ? -1 : 1; // thumb on the upper side
  return (
    <g transform={`translate(${p.hx} ${p.hy}) rotate(${a})`}>
      {open ? (
        <g>
          {[-0.62, -0.22, 0.2, 0.6].map((k, i) => (
            <line key={i} x1={r * 0.4} y1={k * r} x2={r * (1.55 + (i === 1 || i === 2 ? 0.28 : 0))} y2={k * r * 1.75} stroke={skin} strokeWidth={r * 0.52} strokeLinecap="round" />
          ))}
          <path d={`M${-r * 0.1} ${side * r * 0.6} Q${r * 0.5} ${side * r * 1.25} ${r * 0.95} ${side * r * 1.35}`} stroke={skin} strokeWidth={r * 0.52} strokeLinecap="round" fill="none" />
          <ellipse cx={r * 0.12} cy={0} rx={r * 0.98} ry={r * 0.9} fill={skin} />
          <path d={`M${r * 0.1} ${-r * 0.35} Q${r * 0.5} 0 ${r * 0.15} ${r * 0.45}`} stroke={line} strokeWidth={2} fill="none" strokeLinecap="round" />
        </g>
      ) : (
        <g>
          <ellipse cx={r * 0.18} cy={0} rx={r * 1.08} ry={r * 0.92} fill={skin} />
          <path d={`M${r * 0.75} ${-r * 0.42} L${r * 1.05} ${-r * 0.36} M${r * 0.82} ${0} L${r * 1.16} ${0} M${r * 0.75} ${r * 0.42} L${r * 1.05} ${r * 0.36}`} stroke={line} strokeWidth={2.2} strokeLinecap="round" />
        </g>
      )}
    </g>
  );
};

type PersonProps = { style: PersonStyle; pose: PersonPose; x: number; y: number; scale?: number; flip?: boolean; variant?: Variant };
export const Person: React.FC<PersonProps> = (p) => (React.useContext(RichPeople) && p.variant !== 'ink' ? <PersonRich {...p} /> : <PersonSimple {...p} />);

const PersonSimple: React.FC<PersonProps> = ({
  style, pose, x, y, scale = 1, flip = false, variant = 'soft',
}) => {
  const ink = variant === 'ink';
  const { look = 'forward', mouth = 'neutral', walk, talkPhase = 0 } = pose;
  // owner's pick: while talking, relaxed or open arms become the calm clasp
  // gesture (hands together at the waist, lifting a little on the beat)
  const calm = (a?: Arms): Arms => (mouth === 'talk' && walk === undefined && (!a || a === 'down' || a === 'open') ? 'clasp' : a ?? 'down');
  const alive = !!pose.alive;
  const armsTo = calm(pose.arms);
  const armT = alive && pose.from !== undefined ? pose.t ?? 1 : 1;
  const arms: Arms = armT < 0.5 ? calm(pose.from) : armsTo; // which pose the hands and draw order follow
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

  const ax = sw - 8, ay = shY + 16;
  // talking gestures: elbow and hand are placed directly, so a forearm held
  // toward the viewer reads short (foreshortened) instead of crossing the body
  const talking = mouth === 'talk';
  const g = talkPhase * 0.17; // beat phase, about 1.2 s per beat at 30 fps
  const beat = (o: number) => (talking ? Math.sin(g + o) : 0);
  const k = G.armLen / 165;
  const place = (sx: number, ex: number, ey: number, hx: number, hy: number): Pt =>
    ({ x: sx, y: ay, ex: sx + ex * k, ey: ay + ey * k, hx: sx + hx * k, hy: ay + hy * k });
  const joints = (arms: Arms): { L: Pt; Rt: Pt } => {
    let lArm = { angle: 8, elbow: -4 }, rArm = { angle: -8, elbow: 4 };
    if (walking) { lArm = { angle: 8 - swing * 16, elbow: -8 }; rArm = { angle: -8 + swing * 16, elbow: 8 }; }
    if (arms === 'fold') { lArm = { angle: 12, elbow: 78 }; rArm = { angle: -12, elbow: -72 }; }
    if (arms === 'open') { lArm = { angle: 30, elbow: 40 }; rArm = { angle: -40, elbow: -30 }; }
    if (arms === 'wave') { rArm = { angle: 140, elbow: 20 + Math.sin(talkPhase * 0.7) * 14 }; }
    if (arms === 'bag') { lArm = { angle: 4, elbow: 0 }; }
    if (arms === 'bill' || arms === 'show' || arms === 'coupon') { rArm = { angle: 30, elbow: 130 }; }

    let L = limb(-ax, ay, lArm.angle, G.armLen, lArm.elbow);
    let Rt = limb(ax, ay, rArm.angle, G.armLen, rArm.elbow);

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
    if (arms === 'raise') {
      // hand up to ask, palm out, with a small eager sway
      Rt = place(ax, 34, 20, 30 + 3 * Math.sin(talkPhase * 0.16), -74 + 2 * Math.sin(talkPhase * 0.23));
    } else if (arms === 'chest') {
      // an open hand resting on the chest: "honestly, this happens to me"
      const b = beat(0);
      Rt = place(ax, 20, 74, -46 + 3 * b, 52 - 5 * Math.max(0, b));
    } else if (arms === 'invite') {
      // an open hand held out towards the group: "yes, please ask"
      const b = beat(0);
      Rt = place(ax, 34, 60, 84 + 5 * b, 38 - 6 * b);
    }
    if (arms === 'text') {
      // both hands around a phone at the chest
      L = place(-ax, -10, 76, 42, 66); Rt = place(ax, 10, 76, -34, 62);
    } else if (arms === 'write') {
      // a small diary in one hand, the pen moving across it in the other
      const q = talkPhase * 0.55;
      L = place(-ax, -12, 78, 34, 104); Rt = place(ax, 14, 76, -44 + 7 * Math.sin(q * 0.31), 84 + 3 * Math.sin(q));
    } else if (arms === 'reach') {
      Rt = place(ax, 56, -46, 96, -142);
    } else if (arms === 'watch') {
      // left wrist up to read the time, the other arm still holding on
      L = place(-ax, -22, 70, 40, 56); Rt = place(ax, 14, 80, -26, 112);
    } else if (arms === 'hair') {
      // smoothing the hair, hand travelling over the head
      Rt = place(ax, 44, -22, -4 + 9 * Math.sin(talkPhase * 0.2), -128 + 5 * Math.cos(talkPhase * 0.2));
    } else if (arms === 'carry') {
      L = place(-ax, -14, 80, 26, 116); Rt = place(ax, 14, 80, -26, 116);
    } else if (arms === 'point') {
      // an arm thrown out to one side while the other keeps working
      L = place(-ax, -52, 30, -112, 4); Rt = place(ax, 12, 78, -30, 104);
    } else if (arms === 'namaste') {
      L = place(-ax, -14, 72, 47, 34); Rt = place(ax, 14, 72, -47, 34);
    }
    return { L, Rt };
  };
  let { L, Rt } = joints(armsTo);
  if (armT < 1) {
    const A = joints(calm(pose.from)), lerp = (p: Pt, q: Pt): Pt => {
      const m = (k: keyof Pt) => p[k] + (q[k] - p[k]) * armT;
      return { x: m('x'), y: m('y'), ex: m('ex'), ey: m('ey'), hx: m('hx'), hy: m('hy') };
    };
    L = lerp(A.L, L); Rt = lerp(A.Rt, Rt);
  }
  if (pose.shake) { const s = pose.shake, w = (q: number) => s * (1.7 * Math.sin(talkPhase * 2.3 + q) + 0.9 * Math.sin(talkPhase * 3.7 + q * 2)); L = { ...L, hx: L.hx + w(0) * 0.5, hy: L.hy + w(0) }; Rt = { ...Rt, hx: Rt.hx + w(1) * 0.5, hy: Rt.hy + w(1) }; } // trembling hands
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
        {alive && arms === 'namaste' ? null : alive && !ink ? (
          <Hand p={p} skin={style.skin} open={palm || key === 'ar' && (arms === 'raise' || arms === 'chest' || arms === 'invite')} r={G.handR} />
        ) : palm ? (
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
            {style.tie ? <path d={`M-9 ${topY + 20} L9 ${topY + 20} L6 ${topY + 36} L15 ${topY + 122} L0 ${topY + 142} L-15 ${topY + 122} L-6 ${topY + 36} Z`} fill={style.tie} /> : null}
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
  const turn = alive ? pose.turn ?? (look === 'left' ? -1 : look === 'right' ? 1 : 0) : 0;
  const headTilt = (pose.tilt ?? 0) + (look === 'down' ? 10 : look === 'left' ? -5 : look === 'right' ? 5 : 0) + (talking ? 2.5 * Math.sin(g * 2 + 0.5) : 0);
  const nod = (talking ? 1.8 * Math.sin(g * 2) : 0) + (alive ? pose.nod ?? 0 : 0);
  const eyeDX = alive ? turn * 15 + (pose.gaze ?? 0) : look === 'left' ? -8 : look === 'right' ? 8 : 0;
  const eyeDY = (look === 'down' ? 8 : 0) + (alive ? 9 * (pose.down ?? 0) : 0);
  const nss = { vectorEffect: 'non-scaling-stroke' as const };
  const hol = ink ? { ...ol, ...nss } : {};
  const happy = alive ? pose.happy ?? (mouth === 'smile' ? 1 : 0.3) : 0;
  const shut = alive ? Math.min(1, Math.max(0, pose.blink ?? 0, 0.5 * (pose.down ?? 0))) : 0;
  const sad = alive ? Math.max(0, -happy) : 0; // worried brows: inner ends up, outer ends down
  const brow = alive ? -(pose.brow ?? 0) - 2 * Math.max(0, happy) - (talking ? 1.5 * Math.max(0, Math.sin(g * 2)) : 0) : mouth === 'smile' ? -3 : talking ? -2 - 2 * Math.max(0, Math.sin(g * 2)) : 0;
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
      <path d={`M-28 ${-20 + brow + 4 * sad} Q-18 ${-25 + brow + 1.5 * sad} -8 ${-20 + brow - 6 * sad} M8 ${-20 + brow - 6 * sad} Q18 ${-25 + brow + 1.5 * sad} 28 ${-20 + brow + 4 * sad}`} stroke={browCol} strokeWidth={ink ? 3 : 4.5} fill="none" strokeLinecap="round" {...nss} />
      {style.bindi ? <circle cx={0} cy={-26} r={3.6} fill="#C2362F" /> : null}
      {look === 'down' ? (
        <path d="M-23 0 Q-17 4 -11 0 M11 0 Q17 4 23 0" stroke={INK} strokeWidth={ink ? 3 : 3.5} fill="none" strokeLinecap="round" {...nss} />
      ) : ink ? (
        <g fill={INK}><circle cx={-17 + eyeDX * 0.5} cy={-3} r={4.4} /><circle cx={17 + eyeDX * 0.5} cy={-3} r={4.4} /></g>
      ) : (
        alive ? (
          <g>
            {[-17, 17].map((ex0) => {
              const ex = ex0 + eyeDX * 0.35, squint = 1 - 0.16 * happy;
              return shut > 0.75 ? (
                <path key={ex0} d={`M${ex - 7} -2 Q${ex} ${3} ${ex + 7} -2`} stroke={INK} strokeWidth={3.4} fill="none" strokeLinecap="round" />
              ) : (
                <g key={ex0}>
                  <ellipse cx={ex} cy={-3 + shut * 3} rx={6} ry={7.4 * squint * (1 - shut)} fill={INK} />
                  {shut < 0.4 ? <circle cx={ex + 2} cy={-6} r={2.1} fill="#fff" /> : null}
                  {f ? <path d={`M${ex - 8} ${-8 + shut * 6} Q${ex} ${-14 + shut * 9} ${ex + 8} ${-8 + shut * 6}`} stroke={INK} strokeWidth={2.6} fill="none" strokeLinecap="round" /> : null}
                </g>
              );
            })}
          </g>
        ) : <g>
          <ellipse cx={-17 + eyeDX * 0.5} cy={-3} rx={5.8} ry={7} fill={INK} />
          <ellipse cx={17 + eyeDX * 0.5} cy={-3} rx={5.8} ry={7} fill={INK} />
          <circle cx={-15 + eyeDX * 0.5} cy={-6} r={1.9} fill="#fff" />
          <circle cx={19 + eyeDX * 0.5} cy={-6} r={1.9} fill="#fff" />
        </g>
      )}
      {ink
        ? <path d="M2 -1 L-4 13 L3 13" stroke={INK} strokeWidth={3} fill="none" strokeLinecap="round" strokeLinejoin="round" {...nss} />
        : <path transform={alive ? `translate(${turn * 3} 0)` : undefined} d={alive && turn < -0.2 ? 'M1 4 Q-6 12 0 15' : 'M-1 4 Q6 12 0 15'} stroke={skinSh} strokeWidth={3.5} fill="none" strokeLinecap="round" />}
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
      {alive ? <LiveMouth open={mouth === 'talk' ? pose.open ?? 0 : 0} wide={pose.wide ?? 0} happy={happy} down={look === 'down'} /> : mouth === 'talk' ? (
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
      <ellipse cx={-46 - Math.min(0, turn) * 6} cy={4} rx={8} ry={12} fill={style.skin} {...hol} />
      <ellipse cx={46 - Math.max(0, turn) * 6} cy={4} rx={8} ry={12} fill={style.skin} {...hol} />
      {!ink ? <><ellipse cx={-46 - Math.min(0, turn) * 6} cy={5} rx={3.5} ry={6} fill={skinSh} /><ellipse cx={46 - Math.max(0, turn) * 6} cy={5} rx={3.5} ry={6} fill={skinSh} /></> : null}
      {style.earrings ? <><circle cx={-46} cy={19} r={4.5} fill="#D9A441" /><circle cx={46} cy={19} r={4.5} fill="#D9A441" /></> : null}
      {alive && !['turban', 'grey', 'curly'].includes(style.hair) ? <path d="M-49 -2 Q-51 -58 0 -60 Q51 -58 49 -2 Z" fill={hc} /> : null}
      <ellipse cx={0} cy={0} rx={47} ry={51} fill={style.skin} {...hol} />
      {face}
      {facialHair}
      {mouthEl}
      {hairFront}
      {style.cap ? (
        <g>
          <path d="M-51 -20 Q-60 -70 0 -76 Q60 -70 51 -20 Q0 -38 -51 -20 Z" fill={style.cap} />
          <path d="M-51 -20 Q0 -38 51 -20 L50 -32 Q0 -50 -50 -32 Z" fill={shade(style.cap, 0.35)} />
          <path d={`M${-40 + eyeDX * 0.6} -22 Q${eyeDX * 0.6} -40 ${40 + eyeDX * 0.6} -22 Q${28 + eyeDX * 0.8} -9 ${eyeDX * 0.8} -11 Q${-28 + eyeDX * 0.8} -9 ${-40 + eyeDX * 0.6} -22 Z`} fill={shade(style.cap, 0.5)} />
          <circle cx={eyeDX * 0.7} cy={-54} r={8} fill="#D9A441" />
        </g>
      ) : null}
      {alive && !style.cap && style.hair !== 'turban' && style.hair !== 'grey' ? <path d="M-30 -46 Q-12 -57 8 -55" stroke={tint(hc, 0.24)} strokeWidth={4} fill="none" strokeLinecap="round" opacity={0.75} /> : null}
      {style.glasses ? (
        <g transform={alive ? `translate(${eyeDX * 0.8} 0)` : undefined} stroke={INK} strokeWidth={ink ? 3 : 3.5} fill="rgba(255,255,255,0.14)" {...nss}>
          <circle cx={-17} cy={-3} r={14} />
          <circle cx={17} cy={-3} r={14} />
          <path d={alive ? `M-3 -4 Q0 -7 3 -4 M-31 -5 L${-45 - eyeDX * 0.8} -7 M31 -5 L${45 - eyeDX * 0.8} -7` : 'M-3 -4 Q0 -7 3 -4 M-31 -5 L-45 -8 M31 -5 L45 -8'} fill="none" />
        </g>
      ) : null}
    </g>
  );

  const foldFront = arms === 'chest' || arms === 'fold' || arms === 'explain' || arms === 'clasp' || arms === 'box' || arms === 'text' || arms === 'write' || arms === 'namaste' || arms === 'watch' || arms === 'carry' || arms === 'point'; // left arm drawn in front of the body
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
    <g transform={`translate(${x} ${y - bob}) scale(${flip ? -scale : scale} ${scale})${alive && pose.lean ? ` rotate(${pose.lean})` : ''}`}>
      <ellipse cx={0} cy={bob + 4} rx={80} ry={12} fill="rgba(21,23,28,0.08)" />
      {leg(legL, 'll')}
      {leg(legR, 'lr')}
      {shoe(legL, 'sl')}
      {shoe(legR, 'sr')}
      <g transform={alive ? `translate(0 ${(1.6 * Math.sin(pose.breathe ?? 0)).toFixed(2)})` : undefined}>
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
      {style.backpack ? <path d={`M${-sw - 6} ${shY + 20} Q${-sw - 8} ${topY - 8} ${-sw + 30} ${topY - 8} L${sw - 30} ${topY - 8} Q${sw + 8} ${topY - 8} ${sw + 6} ${shY + 20} L${sw + 2} ${hipY - 6} L${-sw - 2} ${hipY - 6} Z`} fill={shade(style.backpack, 0.12)} /> : null}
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
      {style.backpack ? (
        <g fill="none" strokeLinecap="round">
          <path d={`M-36 ${topY + 3} C-44 ${shY + 34} -48 ${shY + 70} -${ww + 1} ${shY + 104} M36 ${topY + 3} C44 ${shY + 34} 48 ${shY + 70} ${ww + 1} ${shY + 104}`} stroke={style.backpack} strokeWidth={15} />
          <path d={`M-38 ${topY + 12} C-44 ${shY + 38} -47 ${shY + 60} -${ww - 3} ${shY + 86} M38 ${topY + 12} C44 ${shY + 38} 47 ${shY + 60} ${ww - 3} ${shY + 86}`} stroke={tint(style.backpack, 0.28)} strokeWidth={3} />
        </g>
      ) : null}
      {dupatta}
      {lanyard}
      {shoebox}
      {pose.item === 'shirt' || pose.item === 'file' ? (
        <g transform={`translate(${pose.item === 'file' ? 6 : 0} ${ay + 92})`}>
          {pose.item === 'file' ? (
            <g><rect x={-44} y={-62} width={88} height={92} rx={6} fill="#4B5D7C" /><rect x={-36} y={-68} width={76} height={20} rx={3} fill="#FFFFFF" /><rect x={-44} y={-56} width={88} height={86} rx={6} fill="#5F7397" /><rect x={-24} y={-34} width={48} height={16} rx={4} fill="#FFFFFF" /></g>
          ) : (
            <g><rect x={-52} y={-58} width={104} height={90} rx={10} fill="#FFFFFF" stroke="#C9CDD3" strokeWidth={2.5} /><path d="M-26 -58 L0 -34 L-14 -26 L-36 -50 Z M26 -58 L0 -34 L14 -26 L36 -50 Z" fill="#EEF1F4" stroke="#C9CDD3" strokeWidth={2} strokeLinejoin="round" /><path d="M0 -32 V30" stroke="#D6DAE0" strokeWidth={2.5} />{[-16, 4, 22].map((q) => <circle key={q} cx={0} cy={q} r={2.6} fill="#A9AEB6" />)}<rect x={16} y={-16} width={24} height={24} rx={3} fill="none" stroke="#C9CDD3" strokeWidth={2.5} /><rect x={20} y={-24} width={13} height={12} rx={1.500} fill="#F3E3A8" transform="rotate(6 26 -18)" /></g>
          )}
        </g>
      ) : null}
      {foldFront ? arm(L, 'al', true, arms === 'explain') : null}
      {arms === 'point' && alive ? <path d={`M${L.hx - 6} ${L.hy} L${L.hx - 32} ${L.hy - 3}`} stroke={style.skin} strokeWidth={G.handR * 0.62} strokeLinecap="round" /> : null}
      {pose.item === 'shirts' ? <g transform={`translate(0 ${ay + 104})`}>{[0, 1, 2, 3].map((q) => <rect key={q} x={-54 + (q % 2) * 3} y={-14 - q * 21} width={106} height={20} rx={7} fill={q % 2 ? '#4A6A9A' : '#5B7FB4'} stroke="rgba(21,23,28,0.16)" strokeWidth={2} />)}</g> : null}
      {pose.item === 'carton' ? <g transform={`translate(${(L.hx + Rt.hx) / 2} ${(L.hy + Rt.hy) / 2 + 6})`}><rect x={-46} y={-62} width={92} height={62} rx={4} fill="#D3AC7E" stroke="rgba(21,23,28,0.2)" strokeWidth={2} /><rect x={-7} y={-62} width={14} height={24} fill="#A97F52" opacity={0.6} /><rect x={-34} y={-32} width={36} height={18} rx={2} fill="#FBF7EE" /></g> : null}
      {pose.item === 'water' ? <g transform={`translate(${Rt.hx} ${Rt.hy - 14})`}><rect x={-11} y={-34} width={22} height={52} rx={7} fill="#BFE0EC" stroke="#8FB9C9" strokeWidth={2} /><rect x={-7} y={-46} width={14} height={13} rx={3} fill="#23406E" /></g> : null}
      {pose.item === 'carrybag' ? <g transform={`translate(${arms === 'text' ? (L.hx + Rt.hx) / 2 : Rt.hx} ${arms === 'text' ? (L.hy + Rt.hy) / 2 - 6 : Rt.hy + 4})${walking ? ` rotate(${swing * 9})` : ''}`}><path d="M-16 26 q0 -26 16 -26 t16 26" stroke="#8C6A4F" strokeWidth={5} fill="none" /><path d="M-40 24 H40 L43 122 H-43 Z" fill="#E3D3B5" stroke="rgba(21,23,28,0.18)" strokeWidth={2} /><path d="M22 24 H40 L43 122 H30 Z" fill="#CDB98F" opacity={0.6} /><rect x={-20} y={52} width={34} height={34} rx={8} fill={INK} /><path d="M-11 66 h16 l2 13 h-20 Z" fill="none" stroke="#C5F82A" strokeWidth={3} strokeLinejoin="round" /></g> : null}
      {pose.item === 'packet' ? <g transform={`translate(${arms === 'text' ? (L.hx + Rt.hx) / 2 : Rt.hx} ${arms === 'text' ? (L.hy + Rt.hy) / 2 - 14 : Rt.hy - 10}) rotate(-4)`}><rect x={-30} y={-46} width={60} height={82} rx={4} fill="#D9A441" stroke="rgba(21,23,28,0.2)" strokeWidth={2} /><rect x={-30} y={-46} width={60} height={8} fill="#B98629" /><rect x={-30} y={28} width={60} height={8} fill="#B98629" /><rect x={-20} y={-32} width={40} height={9} rx={3} fill="#fff" /><circle cx={0} cy={0} r={15} fill="#E9C58A" stroke="#C99A55" strokeWidth={2} /><rect x={-24} y={19} width={48} height={7} fill="#fff" /></g> : null}
      {pose.item === 'kurta' ? <g transform={`translate(${(L.hx + Rt.hx) / 2} ${(L.hy + Rt.hy) / 2 - 16})`}><path d="M-34 -30 L-13 -40 Q0 -28 13 -40 L34 -30 L62 4 L46 16 L31 -4 L38 118 H-38 L-31 -4 L-46 16 L-62 4 Z" fill="#C9785B" stroke="rgba(21,23,28,0.16)" strokeWidth={2} strokeLinejoin="round" /><path d="M0 -31 V26" stroke="#F2DFC6" strokeWidth={6} strokeLinecap="round" /><path d="M-37 104 H37" stroke="#F2DFC6" strokeWidth={5} opacity={0.7} /></g> : null}
      {arms === 'text' && pose.item === 'diary' ? <g transform={`translate(${(L.hx + Rt.hx) / 2} ${(L.hy + Rt.hy) / 2 - 20}) rotate(-3)`}><rect x={-46} y={-34} width={92} height={62} rx={6} fill="#6E3A2A" /><path d="M-40 -30 H0 V22 H-40 Z M0 -30 H40 V22 H0 Z" fill="#FBF3DD" /><path d="M0 -30 V22" stroke="#C9AE7E" strokeWidth={3} /></g> : null}
      {arms === 'text' && pose.item === 'slip' ? <g transform={`translate(${(L.hx + Rt.hx) / 2} ${(L.hy + Rt.hy) / 2 - 18}) rotate(-3)`}><rect x={-24} y={-26} width={48} height={50} rx={2} fill="#F8EBBE" stroke="#DCC98C" strokeWidth={2} /><path d="M-15 -12 H14 M-15 0 H8" stroke="#23406E" strokeWidth={3} strokeLinecap="round" /></g> : null}
      {arms === 'write' ? (
        <g transform={`translate(${L.hx + 34} ${L.hy - 8}) rotate(-5)`}>
          <rect x={-40} y={-30} width={80} height={54} rx={6} fill="#7E2D3A" />
          <rect x={-35} y={-33} width={70} height={52} rx={4} fill="#FFFFFF" />
          <path d="M-26 -20 H20 M-26 -9 H26 M-26 2 H10" stroke="#B9BBC2" strokeWidth={3} strokeLinecap="round" />
        </g>
      ) : null}
      {arms === 'text' && pose.item === 'phone' ? <g transform={`translate(${(L.hx + Rt.hx) / 2} ${(L.hy + Rt.hy) / 2 - 16}) rotate(-4)`}><rect x={-18} y={-34} width={36} height={64} rx={7} fill={INK} /><rect x={-14} y={-28} width={28} height={50} rx={3} fill="#BFD6E6" /></g> : null}
      {arms !== 'text' && pose.item === 'phone' ? <g transform={`translate(${Rt.hx + 8} ${Rt.hy - 12}) rotate(12)`}><rect x={-13} y={-28} width={27} height={50} rx={6} fill={INK} /></g> : null}
      {arm(Rt, 'ar', false, arms === 'explain' || arms === 'emphasis')}
      {alive && arms === 'namaste' ? (
        <g transform={`translate(${(L.hx + Rt.hx) / 2} ${(L.hy + Rt.hy) / 2 - 8})`}>
          <path d="M-19 22 C-20 4 -15 -12 -8 -26 Q-3 -40 0 -40 Q3 -40 8 -26 C15 -12 20 4 19 22 Q0 32 -19 22 Z" fill={style.skin} />
          <path d="M0 -38 V24" stroke={skinSh} strokeWidth={2.6} strokeLinecap="round" />
          <path d="M-16 4 Q-9 -4 -3 2 M16 4 Q9 -4 3 2" stroke={skinSh} strokeWidth={2.4} strokeLinecap="round" fill="none" />
        </g>
      ) : null}
      {arms === 'write' ? <path d={`M${Rt.hx - 4} ${Rt.hy + 14} L${Rt.hx + 16} ${Rt.hy - 26}`} stroke={P.lime} strokeWidth={6} strokeLinecap="round" /> : null}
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
    </g>
  );
};
