import React from 'react';
import { FONT } from '../brand';
import { Icon } from '../components/Icon';
import { FLOOR } from '../illustrations/Fixtures';
import { P } from '../illustrations/palette';

// Safety day: how to lift, what to climb on, a wet floor, a fire drill, the stock room door.
// Close-ups are drawn on a 1920×1080 board; the rest are props on the shop floor.

type Fx = (name: string, start?: number) => number;
const RED = '#C2412B', GREEN = '#2F8F4E';
const T: React.FC<{ x: number; y: number; s: number; w?: number; a?: 'start' | 'middle' | 'end'; f?: string; children: React.ReactNode }> = ({ x, y, s, w = 760, a = 'start', f = P.ink, children }) => <text x={x} y={y} textAnchor={a} fontFamily={FONT} fontWeight={w} fontSize={s} letterSpacing={s * -0.03} fill={f}>{children}</text>;
export const Mark: React.FC<{ x: number; y: number; r?: number; p: number; no?: boolean }> = ({ x, y, r = 62, p, no }) => (p > 0.01 ? <g transform={`translate(${x} ${y}) scale(${0.5 + 0.5 * Math.min(1, p)})`} opacity={Math.min(1, p * 2)}><circle r={r} fill={no ? RED : GREEN} /><path d={no ? `M${-r * 0.36} ${-r * 0.36} L${r * 0.36} ${r * 0.36} M${r * 0.36} ${-r * 0.36} L${-r * 0.36} ${r * 0.36}` : `M${-r * 0.42} 0 L${-r * 0.1} ${r * 0.34} L${r * 0.46} ${-r * 0.34}`} stroke="#fff" strokeWidth={r * 0.2} strokeLinecap="round" strokeLinejoin="round" fill="none" /></g> : null);

const Carton: React.FC<{ w?: number; h?: number; label?: string }> = ({ w = 240, h = 180, label }) => <g><rect x={-w / 2} y={-h} width={w} height={h} rx={5} fill="#C99F6F" stroke="rgba(21,23,28,0.18)" strokeWidth={3} /><rect x={-w * 0.06} y={-h} width={w * 0.12} height={h * 0.38} fill="#A97F52" opacity={0.55} /><path d={`M${w * 0.3} ${-h} H${w / 2} V0 H${w * 0.36} Z`} fill="#A97F52" opacity={0.22} />{label ? <g><rect x={-w * 0.4} y={-h * 0.46} width={w * 0.5} height={h * 0.32} rx={4} fill="#FBF7EE" /><T x={-w * 0.35} y={-h * 0.24} s={h * 0.17}>{label}</T></g> : null}</g>;

// ---------- Rohit from the side, moved by joint angles (degrees from upright, forward is +)
type Pose = { shin: number; thigh: number; torso: number; hx: number; hy: number; bx: number; by: number };
const POSE: Record<string, Pose> = {
  stand: { shin: 0, thigh: 0, torso: 2, hx: 30, hy: -300, bx: 330, by: 0 },
  bad: { shin: 4, thigh: -14, torso: 94, hx: 238, hy: -140, bx: 330, by: 0 },
  squat: { shin: 28, thigh: -76, torso: 24, hx: 116, hy: -128, bx: 214, by: 0 },
  hold: { shin: 0, thigh: 0, torso: 0, hx: 84, hy: -282, bx: 150, by: -230 },
  sit: { shin: 0, thigh: -90, torso: -3, hx: -66, hy: -418, bx: 900, by: 0 },
};
const mix = (a: Pose, b: Pose, k: number) => Object.fromEntries(Object.keys(a).map((q) => [q, a[q as keyof Pose] + (b[q as keyof Pose] - a[q as keyof Pose]) * k])) as Pose;
const rad = (d: number) => (d * Math.PI) / 180;
const SideMan: React.FC<{ p: Pose; spine?: 'red' | 'lime'; heat?: number; talk?: number; bottle?: boolean }> = ({ p, spine, heat = 0, bottle }) => {
  const kx = 150 * Math.sin(rad(p.shin)), ky = -150 * Math.cos(rad(p.shin)), ix = kx + 155 * Math.sin(rad(p.thigh)), iy = ky - 155 * Math.cos(rad(p.thigh)), sx = ix + 215 * Math.sin(rad(p.torso)), sy = iy - 215 * Math.cos(rad(p.torso));
  const ha = p.torso * 0.72, cx = sx + 92 * Math.sin(rad(ha)) + 8, cy = sy - 92 * Math.cos(rad(ha));
  const dx = p.hx - sx, dy = p.hy - sy, D = Math.min(258, Math.hypot(dx, dy)), a = Math.atan2(dy, dx), b = Math.acos(Math.min(1, D / 260)), ex = sx + 130 * Math.cos(a + b), ey = sy + 130 * Math.sin(a + b), wx = sx + D * Math.cos(a), wy = sy + D * Math.sin(a);
  return (
    <g strokeLinecap="round" strokeLinejoin="round" fill="none">
      <ellipse cx={20} cy={16} rx={130} ry={12} fill={P.ink} opacity={0.14} /><path d="M-26 -2 H46" stroke={P.ink} strokeWidth={34} />
      <path d={`M0 -16 L${kx} ${ky} L${ix} ${iy}`} stroke={P.inkSoft} strokeWidth={68} /><path d={`M${ix} ${iy} L${sx} ${sy}`} stroke={P.ink} strokeWidth={116} />
      <g transform={`translate(${cx} ${cy}) rotate(${ha * 0.9})`}><rect x={-22} y={34} width={42} height={48} rx={14} fill={P.skin[1]} /><circle r={64} fill={P.skin[1]} /><path d="M-64 6 Q-74 -72 4 -72 Q66 -70 62 -22 Q30 -42 -14 -30 Q-24 -4 -40 10 Z" fill="#231A17" /><circle cx={-18} cy={10} r={12} fill={P.skin[1]} stroke="#7A4A31" strokeWidth={3} /><circle cx={36} cy={2} r={19} stroke={P.ink} strokeWidth={6} /><path d="M17 0 L-16 -4" stroke={P.ink} strokeWidth={6} /><circle cx={42} cy={3} r={5.500} fill={P.ink} /><path d={heat > 0.3 ? 'M34 38 Q44 30 54 36' : 'M34 32 Q44 42 54 32'} stroke={P.ink} strokeWidth={5} /></g>
      <path d={`M${sx - 4} ${sy + 24} L${ix + 0.35 * (sx - ix) + 30} ${iy + 0.35 * (sy - iy)}`} stroke={P.lime} strokeWidth={9} />
      {spine ? <path d={`M${ix - 34 * Math.cos(rad(p.torso))} ${iy - 34 * Math.sin(rad(p.torso))} L${sx - 34 * Math.cos(rad(p.torso))} ${sy - 34 * Math.sin(rad(p.torso))}`} stroke={spine === 'red' ? '#FF6B52' : P.lime} strokeWidth={18} /> : null}
      {heat > 0.02 ? <g opacity={heat}>{[1, 2, 3].map((q) => <circle key={q} cx={ix - 40} cy={iy - 46} r={26 + q * 26} stroke={RED} strokeWidth={9} opacity={1 - q * 0.26} />)}<circle cx={ix - 40} cy={iy - 46} r={24} fill={RED} /></g> : null}
      <path d={`M${sx} ${sy + 10} L${ex} ${ey} L${wx} ${wy}`} stroke={P.skin[1]} strokeWidth={42} /><path d={`M${sx} ${sy + 10} L${sx + 0.55 * (ex - sx)} ${sy + 10 + 0.55 * (ey - sy - 10)}`} stroke={P.ink} strokeWidth={56} />
      {bottle ? <g transform={`translate(${wx + 12} ${wy - 8}) rotate(62)`}><rect x={-20} y={-34} width={40} height={96} rx={12} fill="#BFE0EC" stroke="#8FB9C9" strokeWidth={3} /><rect x={-12} y={-54} width={24} height={22} rx={5} fill="#23406E" /></g> : null}<circle cx={wx} cy={wy} r={23} fill={P.skin[1]} />
    </g>
  );
};
const Room: React.FC = () => <g><rect x={-400} y={-300} width={2800} height={1800} fill="#E9E3D6" /><rect x={-400} y={900} width={2800} height={700} fill="#CBC3B2" /><rect x={-400} y={900} width={2800} height={12} fill="#B3AA97" />{[60, 1330].map((x) => <g key={x} opacity={0.5}><rect x={x} y={150} width={540} height={750} fill="#DDD5C4" />{[0, 1, 2].map((r) => <g key={r}><rect x={x} y={380 + r * 240} width={540} height={14} fill="#9AA5B0" />{[0, 1, 2].map((c) => <rect key={c} x={x + 24 + c * 172} y={380 + r * 240 - [120, 150, 104][(c + r) % 3]} width={148} height={[120, 150, 104][(c + r) % 3]} rx={4} fill={['#D3AC7E', '#C99F6F'][(c + r) % 2]} />)}</g>)}</g>)}</g>;

/** One lift, wrong and then right. bend: wrong pose; knees, up: the right one. */
export const LiftCU: React.FC<{ fx: Fx; frame: number }> = ({ fx, frame }) => {
  const bend = fx('bend'), knees = fx('knees'), up = fx('up'), hurt = fx('hurt'), shake = fx('shake'), trolley = fx('trolley'), spine = fx('spine');
  const p = up > 0 ? mix(POSE.squat, POSE.hold, up) : knees > 0 ? mix(POSE.stand, POSE.squat, knees) : mix(POSE.stand, POSE.bad, bend), wob = shake > 0 && shake < 1 ? 5 * Math.sin(frame * 0.9) : 0;
  return (
    <g><Room /><g transform="translate(820 926) scale(1.15)"><g transform={`translate(${p.bx} ${p.by + 6}) rotate(${wob} 0 0)`}><Carton label="18 kg" /></g><SideMan p={p} spine={hurt > 0.05 ? 'red' : spine > 0.05 ? 'lime' : undefined} heat={hurt} /></g>
      {trolley > 0.01 ? <g transform={`translate(${1560 + (1 - trolley) * 700} 930)`} opacity={Math.min(1, trolley * 2)}><path d="M-150 -22 H190 M190 -22 V-330 H226" stroke={P.inkSoft} strokeWidth={20} strokeLinecap="round" strokeLinejoin="round" fill="none" />{[-110, 150].map((x) => <circle key={x} cx={x} cy={2} r={26} fill={P.ink} />)}<g transform="translate(10 -32)"><Carton w={250} h={170} /></g></g> : null}
      <Mark x={1190} y={250} r={80} p={hurt} no /><Mark x={1190} y={250} r={80} p={spine} /></g>
  );
};
/** Two minutes on the stool, with water: what a stool is for. */
export const RestCU: React.FC<{ fx: Fx }> = ({ fx }) => <g><Room /><g transform="translate(980 926) scale(1.34)"><path d="M-206 -118 L-232 6 M-104 -118 L-78 6 M-222 -46 H-88" stroke="#8C6A4F" strokeWidth={16} strokeLinecap="round" /><rect x={-236} y={-136} width={162} height={26} rx={11} fill="#A98660" /><SideMan p={mix({ ...POSE.sit, hx: -20, hy: -190 }, POSE.sit, fx('sip'))} bottle /></g></g>;

/** In the stock room: a stool that should not be climbed on, then a step ladder. People stand on them. */
export const LadderProps: React.FC<{ fx: Fx; frame: number }> = ({ fx, frame }) => {
  const stool = fx('stool'), lad = fx('ladder'), no = fx('no'), yes = fx('yes'), w = 2.4 * Math.sin(frame / 4) * stool;
  return (
    <g>{stool > 0.02 ? <g opacity={stool} transform={`translate(760 ${FLOOR + 44}) rotate(${w * 0.6})`}><path d="M-52 -112 L-74 0 M52 -112 L74 0 M-62 -44 H62" stroke="#8C6A4F" strokeWidth={13} strokeLinecap="round" /><rect x={-74} y={-126} width={148} height={20} rx={9} fill="#A98660" /></g> : null}
      {lad > 0.02 ? <g opacity={lad} transform={`translate(760 ${FLOOR + 44})`}><path d="M-58 -300 L-104 0 M58 -300 L104 0" stroke="#9AA5B0" strokeWidth={15} strokeLinecap="round" />{[0, 1, 2, 3].map((i) => <rect key={i} x={-66 - (3 - i) * 11} y={-262 + i * 68} width={132 + (3 - i) * -22 + 66} height={14} rx={4} fill="#7C8894" />)}<rect x={-70} y={-314} width={140} height={20} rx={7} fill={RED} /></g> : null}
      <Mark x={990} y={250} r={52} p={no} no /><Mark x={990} y={250} r={52} p={yes} /></g>
  );
};

/** Props on the shop floor: the stock room door, exit sign, extinguisher, first aid box. */
export const StockDoor: React.FC<{ fx: Fx }> = ({ fx }) => {
  const o = fx('sdoor'), sh = fx('shadow'), x = 2140, w = 220, k = Math.cos(o * 1.35);
  return (
    <g><rect x={x - 20} y={FLOOR - 560} width={w + 40} height={556} rx={6} fill="#8A96A3" /><rect x={x} y={FLOOR - 540} width={w} height={536} fill="#2A3038" />{[0, 1, 2].map((r) => <g key={r} opacity={0.55}><rect x={x + 16} y={FLOOR - 400 + r * 130} width={w - 32} height={8} fill="#5F6B78" /><rect x={x + 30} y={FLOOR - 460 + r * 130} width={62} height={60} fill="#8F7048" /><rect x={x + 110} y={FLOOR - 448 + r * 130} width={70} height={48} fill="#7C6140" /></g>)}
      <g transform={`translate(${x} 0) scale(${k} 1)`}><rect x={0} y={FLOOR - 540} width={w} height={536} fill="#C5CCD3" stroke="#8A96A3" strokeWidth={4} /><rect x={22} y={FLOOR - 510} width={w - 44} height={200} rx={6} fill="#B4BDC6" /><rect x={22} y={FLOOR - 290} width={w - 44} height={260} rx={6} fill="#B4BDC6" /><rect x={w - 46} y={FLOOR - 300} width={16} height={64} rx={8} fill="#3A424C" /></g>
      <rect x={x - 24} y={FLOOR - 652} width={w + 48} height={74} rx={14} fill={P.ink} /><T x={x + w / 2} y={FLOOR - 602} s={38} a="middle" f="#fff">Stock Room</T>
      <g transform={`translate(${x - 56} ${FLOOR - 430}) scale(0.74)`}><rect x={-40} y={-40} width={84} height={76} rx={10} fill="#fff" stroke="#D6D6CF" strokeWidth={3} /><path d="M2 -24 V20 M-20 -2 H24" stroke={GREEN} strokeWidth={15} strokeLinecap="round" /></g>
      <g transform={`translate(${x - 58} ${FLOOR - 170})`}><rect x={-22} y={-70} width={44} height={118} rx={18} fill={RED} /><rect x={-10} y={-92} width={20} height={26} rx={4} fill={P.ink} /><path d="M10 -84 Q40 -80 36 -34" stroke={P.ink} strokeWidth={8} fill="none" /><rect x={-15} y={-30} width={30} height={34} rx={4} fill="#fff" opacity={0.9} /></g>
      {sh > 0.01 ? <g opacity={0.34 * sh} fill="#15171C"><path d={`M${x + 20} ${FLOOR + 4} L${x + 160} ${FLOOR + 4} L${x + 60 - 420 * sh} ${FLOOR + 190} L${x - 110 - 420 * sh} ${FLOOR + 190} Z`} /><ellipse cx={x - 120 - 440 * sh} cy={FLOOR + 206} rx={92} ry={30} /></g> : null}</g>
  );
};
export const ExitSign: React.FC = () => <g transform={`translate(-170 ${FLOOR - 640})`}><rect x={-84} y={-44} width={190} height={78} rx={10} fill={GREEN} /><path d="M-56 -5 H-14 M-56 -5 L-38 -23 M-56 -5 L-38 13" stroke="#fff" strokeWidth={10} strokeLinecap="round" strokeLinejoin="round" fill="none" /><T x={46} y={11} s={44} a="middle" f="#fff">EXIT</T></g>;
/** Water on the floor and the yellow sign, in front of everything else. */
export const WetFloor: React.FC<{ fx: Fx }> = ({ fx }) => { const w = fx('wet'), s = fx('sign'); return <g>{w > 0.01 ? <g opacity={w}><path d={`M1420 ${FLOOR + 96} q60 -46 170 -38 q90 -34 190 4 q110 2 96 44 q-30 44 -150 34 q-110 26 -190 -2 q-120 4 -116 -42 Z`} fill="#A9CDDD" opacity={0.85} /><path d={`M1500 ${FLOOR + 90} q70 -22 140 -8 M1690 ${FLOOR + 100} q50 -14 90 0`} stroke="#fff" strokeWidth={7} strokeLinecap="round" fill="none" opacity={0.8} /></g> : null}{s > 0.01 ? <g opacity={s} transform={`translate(1850 ${FLOOR + 132 - (1 - s) * 60})`}><path d="M-56 0 L-24 -190 H24 L56 0 Z" fill="#F0C53A" stroke="#B98F16" strokeWidth={4} strokeLinejoin="round" /><T x={0} y={-104} s={26} a="middle">WET</T><T x={0} y={-74} s={26} a="middle">FLOOR</T><path d="M0 -58 L22 -20 H-22 Z" fill="none" stroke={P.ink} strokeWidth={6} strokeLinejoin="round" /></g> : null}</g>; };
/** Somebody at the shelf, on purpose without a face. */
export const Somebody: React.FC<{ fx: Fx }> = ({ fx }) => { const o = fx('someone'), s = fx('slip'); return o > 0.01 ? <g opacity={o} transform={`translate(960 ${FLOOR + 30})`}><ellipse cy={2} rx={76} ry={10} fill={P.ink} opacity={0.12} /><rect x={-42} y={-186} width={36} height={184} rx={14} fill="#8B8F98" /><rect x={6} y={-186} width={36} height={184} rx={14} fill="#8B8F98" /><path d="M-60 -372 Q0 -400 60 -372 L66 -168 H-66 Z" fill="#A4A8B0" /><circle cy={-438} r={56} fill="#B4B7BE" /><path d="M-56 -446 Q-58 -500 0 -500 Q58 -500 56 -446 Q20 -470 -56 -446 Z" fill="#8B8F98" /><path d={`M52 -352 Q${118 - 40 * s} ${-330 + 60 * s} ${120 - 46 * s} ${-376 + 150 * s}`} stroke="#A4A8B0" strokeWidth={36} strokeLinecap="round" fill="none" /><g transform={`translate(${122 - 36 * s} ${-400 + 190 * s})`} opacity={s > 0.96 ? 0 : 1}><rect x={-26} y={-42} width={52} height={78} rx={4} fill="#D9A441" /><circle r={14} fill="#E9C58A" /></g><path d="M44 -210 q0 -34 32 -34 t32 34" stroke="#6F737C" strokeWidth={8} fill="none" /><path d="M34 -212 H118 L124 -92 H28 Z" fill="#6F737C" /></g> : null; };

/** Four things to do in a fire, one at a time; 112 last and largest. */
export const FireCU: React.FC<{ fx: Fx; frame: number }> = ({ fx, frame }) => {
  const n = [fx('f1'), fx('f2'), fx('f3'), fx('f4')], pulse = 0.5 + 0.5 * Math.sin(frame / 6), X = [306, 742, 1178, 1614];
  return (
    <g><rect x={-400} y={-300} width={2800} height={1800} fill="#2A1614" /><rect x={-400} y={-300} width={2800} height={1800} fill={RED} opacity={0.16 + 0.12 * pulse} />
      {X.map((x, i) => <g key={x} transform={`translate(${x} ${(1 - n[i]) * 70})`} opacity={n[i]}><rect x={-196} y={270} width={392} height={540} rx={44} fill="#FFFDF7" /><T x={-164} y={352} s={58} f={RED}>{i + 1}</T>
        {i === 0 ? <g><path d="M-86 500 L20 440 V620 L-86 560 H-126 V500 Z" fill={P.ink} />{[0, 1, 2].map((q) => <path key={q} d={`M${52 + q * 30} ${492 - q * 22} q${20 + q * 8} ${38 + q * 22} 0 ${76 + q * 44}`} stroke={RED} strokeWidth={14} strokeLinecap="round" fill="none" opacity={0.35 + 0.65 * Math.abs(Math.sin(frame / 6 - q))} />)}</g>
          : i === 1 ? <g><rect x={-130} y={420} width={260} height={230} rx={22} fill={GREEN} /><path d="M66 454 H98 V616 H66" stroke="#fff" strokeWidth={14} fill="none" strokeLinejoin="round" /><path d="M-92 536 H34 M34 536 L-6 496 M34 536 L-6 576" stroke="#fff" strokeWidth={20} strokeLinecap="round" strokeLinejoin="round" fill="none" /></g>
          : i === 2 ? <g><rect x={-96} y={414} width={192} height={244} rx={14} fill="#C5CCD3" /><path d="M0 414 V658" stroke="#8A96A3" strokeWidth={7} /><path d="M-48 512 L-26 482 L-4 512 Z M4 560 L26 590 L48 560 Z" fill={P.ink} /><path d="M-128 400 L128 672" stroke={RED} strokeWidth={26} strokeLinecap="round" /></g>
          : <g><rect x={-104} y={400} width={208} height={270} rx={34} fill={P.ink} /><rect x={-86} y={424} width={172} height={222} rx={16} fill="#F8F9F6" /><T x={0} y={564} s={86} a="middle" w={840} f={RED}>112</T></g>}
        <T x={0} y={752} s={50} a="middle">{['Sabko bataiye', 'Exit ki taraf', 'Lift nahi', 'Call 112'][i]}</T></g>)}
    </g>
  );
};
void Icon;
