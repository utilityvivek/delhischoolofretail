import React from 'react';
import { FONT } from '../brand';
import { FLOOR } from '../illustrations/Fixtures';
import { P } from '../illustrations/palette';

// The daily-needs shelf: one bay on the shop floor, and close-ups of its packets, dates, tags
// and the crate for expired or damaged items. Close-ups are drawn on a 1920×1080 board.

type Fx = (name: string, start?: number) => number;
const RED = '#C2412B';
const KIND = [
  { n: 'Butter', c: '#D9A441', d: '#B98629' },
  { n: 'Nariyal', c: '#7F9C8C', d: '#5F7D6D' },
  { n: 'Jeera', c: '#C9785B', d: '#A95C41' },
  { n: 'Choco', c: '#7A5442', d: '#5C3D2F' },
];

/** A biscuit packet, front on, standing on (0,0). */
export const Pack: React.FC<{ kind: number; w?: number; h?: number; date?: string; name?: boolean; dull?: number }> = ({ kind, w = 200, h = 272, date, name = true, dull = 0 }) => {
  const k = KIND[kind], s = w / 200, teeth = (y: number, up: number) => Array.from({ length: 11 }, (_, i) => `L${(-w / 2 + (w * (i + 0.5)) / 11).toFixed(1)} ${y + up * 7 * s} L${(-w / 2 + (w * (i + 1)) / 11).toFixed(1)} ${y}`).join(' ');
  return (
    <g>
      <path d={`M${-w / 2} ${-h} ${teeth(-h, -1)} L${w / 2} 0 ${Array.from({ length: 11 }, (_, i) => `L${(w / 2 - (w * (i + 0.5)) / 11).toFixed(1)} ${7 * s} L${(w / 2 - (w * (i + 1)) / 11).toFixed(1)} 0`).join(' ')} Z`} fill={k.c} stroke="rgba(21,23,28,0.18)" strokeWidth={2} strokeLinejoin="round" />
      <rect x={-w / 2} y={-h} width={w} height={20 * s} fill={k.d} opacity={0.55} /><rect x={-w / 2} y={-20 * s} width={w} height={20 * s} fill={k.d} opacity={0.55} />
      <path d={`M${w * 0.22} ${-h + 20 * s} H${w / 2} V${-20 * s} H${w * 0.34} Q${w * 0.2} ${-h * 0.5} ${w * 0.22} ${-h + 20 * s} Z`} fill={k.d} opacity={0.35} />
      <circle cx={0} cy={-h * 0.4} r={52 * s} fill="#E9C58A" stroke="#C99A55" strokeWidth={5 * s} />{[[-18, -14], [16, -18], [0, 6], [-22, 18], [22, 16]].map(([a, b], i) => <circle key={i} cx={a * s} cy={-h * 0.4 + b * s} r={5 * s} fill="#B98348" />)}
      {name ? <text y={-h * 0.72} textAnchor="middle" fontFamily={FONT} fontWeight={820} fontSize={40 * s} letterSpacing={-1.2 * s} fill="#fff">{k.n}</text> : <rect x={-w * 0.3} y={-h * 0.82} width={w * 0.6} height={h * 0.1} rx={4 * s} fill="#fff" opacity={0.9} />}
      {date ? <g><rect x={-w * 0.43} y={-h * 0.185} width={w * 0.86} height={h * 0.105} rx={5 * s} fill="#fff" /><text y={-h * 0.108} textAnchor="middle" fontFamily={FONT} fontWeight={720} fontSize={17.5 * s} fill={P.ink}>Best before {date}</text></g> : null}
      {dull > 0 ? <path d={`M${-w / 2} ${-h} ${teeth(-h, -1)} L${w / 2} 0 H${-w / 2} Z`} fill="#8C8A84" opacity={0.34 * dull} /> : null}
    </g>
  );
};
/** A shampoo bottle standing on (0,0). */
export const Bottle: React.FC<{ s?: number; label?: boolean }> = ({ s = 1, label = true }) => (
  <g transform={`scale(${s})`}><rect x={-26} y={-272} width={52} height={46} rx={9} fill="#3A4862" /><path d="M-70 -200 Q-70 -230 -40 -232 H40 Q70 -230 70 -200 V-16 Q70 0 54 0 H-54 Q-70 0 -70 -16 Z" fill="#8FB3CF" stroke="rgba(21,23,28,0.18)" strokeWidth={2} /><path d="M34 -232 H40 Q70 -230 70 -200 V-16 Q70 0 54 0 H38 Q52 -110 34 -232 Z" fill="#6F97B7" opacity={0.7} />{label ? <g><rect x={-54} y={-176} width={96} height={118} rx={10} fill="#fff" /><text x={-6} y={-126} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={18.5} letterSpacing={-0.6} fill={P.ink}>Shampoo</text><path d="M-36 -106 H24 M-36 -90 H8" stroke="#8FB3CF" strokeWidth={6} strokeLinecap="round" /></g> : null}</g>
);

// ---------- the bay on the shop floor (x 780..1310)
const GAP = [[1, 2, 4, 6, 7], [0, 3, 4, 6], [1, 2, 5, 7], [0, 2, 3, 6, 7]];
export const DailyBay: React.FC<{ fx: Fx }> = ({ fx }) => {
  const fill = fx('fill'), tidy = fx('front'), crook = fx('crook'), cart = fx('cart'), X = 780, W = 530, top = FLOOR - 620;
  return (
    <g>
      <ellipse cx={X + W / 2} cy={FLOOR + 4} rx={W / 2 + 30} ry={12} fill={P.ink} opacity={0.12} />
      <rect x={X} y={top} width={W} height={616} rx={10} fill="#D9CBB4" /><rect x={X + 14} y={top + 14} width={W - 28} height={590} fill="#F1E9DA" />
      <rect x={X + W / 2 - 150} y={top - 88} width={300} height={72} rx={14} fill={P.ink} /><path d={`M${X + 150} ${top - 18} V${top + 4} M${X + W - 150} ${top - 18} V${top + 4}`} stroke={P.steel} strokeWidth={6} /><text x={X + W / 2} y={top - 39} textAnchor="middle" fontFamily={FONT} fontWeight={780} fontSize={36} letterSpacing={-0.5} fill="#fff">Daily Needs</text>
      {[0, 1, 2, 3].map((r) => { const y = top + 150 + r * 146; return (
        <g key={r}><rect x={X + 14} y={y - 132} width={W - 28} height={26} fill="#000" opacity={0.05} />
          {Array.from({ length: 8 }, (_, c) => {
            const gap = GAP[r].includes(c), i = GAP[r].indexOf(c), on = gap ? Math.max(0, Math.min(1, fill * 18 - (r * 4.4 + i))) : 1; if (on <= 0.01) return null;
            const j = r * 8 + c, rot = (1 - tidy) * [5, -4, 0, 7, -6, 3, -3, 6][(j * 3) % 8] + (r === 1 && c === 5 ? crook * 15 : 0);
            return <g key={c} opacity={on} transform={`translate(${X + 48 + c * 62} ${y - (1 - on) * 30 - (1 - tidy) * (j % 3) * 3}) rotate(${rot})`}>{r === 3 ? <Bottle s={0.37} label={false} /> : <Pack kind={[0, 2, 1][r] === 0 ? (c < 5 ? 0 : 3) : [0, 2, 1][r]} w={52} h={92} name={false} />}</g>;
          })}
          <rect x={X + 6} y={y} width={W - 12} height={20} rx={3} fill="#C9B08A" />{[0, 1, 2, 3].map((q) => <rect key={q} x={X + 52 + q * 124} y={y + 2} width={54} height={16} rx={3} fill="#fff" />)}</g>); })}
      {cart > 0.01 ? <g opacity={cart} transform={`translate(${620 - (1 - cart) * 160} 0)`}><ellipse cx={70} cy={FLOOR + 40} rx={110} ry={10} fill={P.ink} opacity={0.13} /><path d={`M-26 ${FLOOR + 14} H166 M-26 ${FLOOR + 14} V${FLOOR - 250} H-46`} stroke={P.inkSoft} strokeWidth={11} fill="none" strokeLinecap="round" strokeLinejoin="round" />{[0, 140].map((q) => <circle key={q} cx={q} cy={FLOOR + 28} r={14} fill={P.ink} />)}{[[0, 0, 150, 104], [10, 108, 128, 84]].map(([x, b, w, h], i) => <g key={i}><rect x={x} y={FLOOR + 4 - b - h} width={w} height={h} rx={4} fill={i ? '#D7B184' : '#C99F6F'} /><rect x={x + w / 2 - 12} y={FLOOR + 4 - b - h} width={24} height={h * 0.42} fill="#A97F52" opacity={0.5} /><rect x={x + 14} y={FLOOR - 32 - b} width={62} height={24} rx={3} fill="#FBF7EE" /></g>)}</g> : null}
    </g>
  );
};

const ShelfBack: React.FC<{ y: number }> = ({ y }) => <g><rect x={-400} y={-300} width={2800} height={1800} fill="#EFE6D6" /><rect x={-400} y={-300} width={2800} height={420} fill="#000" opacity={0.05} /><rect x={-400} y={y} width={2800} height={58} fill="#C9B08A" /><rect x={-400} y={y + 58} width={2800} height={14} fill="#A98F66" /><rect x={-400} y={y + 72} width={2800} height={900} fill="#E2D6C0" /></g>;

/** Somebody's hand closing on the edge of a packet. side 1: from the right. */
const Grip: React.FC<{ side: 1 | -1; skin: string; dark: string; sleeve?: string; watch?: boolean; part: 'back' | 'front' }> = ({ side, skin, dark, sleeve, watch, part }) => (
  <g transform={`scale(${side} 1)`}>
    {part === 'back' ? <g><path d="M330 -300 Q620 -180 1180 60" stroke={skin} strokeWidth={150} strokeLinecap="round" fill="none" /><path d="M250 -420 Q360 -430 410 -330 Q430 -230 350 -190 Q270 -190 240 -260 Z" fill={skin} />{sleeve ? <path d="M640 -178 Q860 -96 1300 104" stroke={sleeve} strokeWidth={196} strokeLinecap="butt" fill="none" /> : null}{watch ? <path d="M560 -246 L500 -120" stroke="#23262D" strokeWidth={40} /> : null}</g>
      : <g>{[0, 1, 2, 3].map((i) => <g key={i}><path d={`M330 ${-388 + i * 58} Q270 ${-398 + i * 58} ${196 + (i === 0 ? 14 : i === 3 ? 24 : 0)} ${-386 + i * 58}`} stroke={dark} strokeWidth={58} strokeLinecap="round" fill="none" opacity={0.35} transform="translate(0 7)" /><path d={`M330 ${-388 + i * 58} Q270 ${-398 + i * 58} ${196 + (i === 0 ? 14 : i === 3 ? 24 : 0)} ${-386 + i * 58}`} stroke={skin} strokeWidth={54} strokeLinecap="round" fill="none" /></g>)}</g>}
  </g>
);

export const PackCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const hand = fx('hand'), hold = fx('hold'), ring = fx('ring'), lift = fx('lift'), hx = (1 - hand) * 900, ox = -(1 - hold) * 1000;
  return (
    <g><ShelfBack y={930} />
      {[[-160, 0], [190, 0], [1730, 3], [2080, 3]].map(([x, k]) => <g key={x} transform={`translate(${x} 930) scale(1.62)`} opacity={0.75}><Pack kind={k} date="15 JAN" /></g>)}
      <g transform={`translate(960 ${934 - lift * 60})`}><ellipse cx={0} cy={4 + lift * 60} rx={280} ry={16} fill={P.ink} opacity={0.16} />
        <g transform={`translate(${hx} ${-120 + (1 - hand) * 120})`}><Grip side={1} skin={P.skin[0]} dark="#8F5E3F" sleeve="#E2D6C3" part="back" /></g>
        <g transform={`translate(${ox} ${-20 + (1 - hold) * 140})`}><Grip side={-1} skin={P.skin[1]} dark="#5F3B26" watch part="back" /></g>
        <Pack kind={0} w={560} h={790} date="12 DEC" />
        {ring > 0.01 ? <path d="M-262 -100 Q-40 -190 250 -128 Q300 -84 240 -50 Q20 -10 -236 -40 Q-300 -84 -226 -126" fill="none" stroke={RED} strokeWidth={14} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - ring} /> : null}
        <g transform={`translate(${hx} ${-120 + (1 - hand) * 120})`}><Grip side={1} skin={P.skin[0]} dark="#8F5E3F" part="front" /></g>
        <g transform={`translate(${ox} ${-20 + (1 - hold) * 140})`}><Grip side={-1} skin={P.skin[1]} dark="#5F3B26" part="front" /></g>
      </g></g>
  );
};

/** One lane of the shelf seen from the side: customers on the left, new stock pushed in from the back. */
export const FifoCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const add = fx('new'), hot = fx('old'), sell = fx('sell'), box = (x: number, date: string, fresh: boolean, on = 1, up = 0) => (
    <g transform={`translate(${x} ${760 - up})`} opacity={on}><ellipse cx={0} cy={2 + up} rx={92} ry={9} fill={P.ink} opacity={0.14} /><path d="M-78 0 V-420 Q-78 -440 -58 -440 H58 Q78 -440 78 -420 V0 Z" fill={fresh ? '#E7C277' : '#D9A441'} stroke="rgba(21,23,28,0.2)" strokeWidth={3} /><path d="M34 -440 H58 Q78 -440 78 -420 V0 H46 Z" fill="#B98629" opacity={0.4} /><rect x={-70} y={-292} width={140} height={132} rx={14} fill={!fresh && hot > 0.05 ? P.lime : '#fff'} /><text y={-240} textAnchor="middle" fontFamily={FONT} fontWeight={820} fontSize={54} letterSpacing={-2} fill={P.ink}>{date.split(' ')[0]}</text><text y={-186} textAnchor="middle" fontFamily={FONT} fontWeight={740} fontSize={42} fill={P.ink}>{date.split(' ')[1]}</text></g>);
  return (
    <g><rect x={-400} y={-300} width={2800} height={1800} fill="#EFE6D6" /><rect x={-400} y={-300} width={2800} height={470} fill="#E4D8C2" /><rect x={300} y={170} width={1500} height={26} fill="#C9B08A" />
      <rect x={300} y={760} width={1500} height={46} rx={6} fill="#C9B08A" /><rect x={300} y={806} width={1500} height={12} fill="#A98F66" /><rect x={1760} y={170} width={40} height={660} fill="#B59A72" /><rect x={292} y={752} width={22} height={74} rx={6} fill="#fff" />
      {box(430 - sell * 250, '15 JAN', false, 1 - sell * sell, sell * 40)}{box(610 - sell * 180, '15 JAN', false)}
      {[0, 1, 2, 3].map((i) => { const q = Math.max(0, Math.min(1, add * 4 - i)); return <g key={i}>{box(790 + i * 180 - sell * 180 + (1 - q) * 520, '20 MAR', true, Math.min(1, q * 2))}</g>; })}
      <g><circle cx={150} cy={520} r={74} fill={P.ink} /><path d="M104 520 Q150 474 196 520 Q150 566 104 520 Z" fill="none" stroke="#fff" strokeWidth={9} strokeLinejoin="round" /><circle cx={150} cy={520} r={15} fill={P.lime} /><text x={150} y={652} textAnchor="middle" fontFamily={FONT} fontWeight={740} fontSize={42} fill={P.ink}>Customer</text></g>
      <text x={1740} y={912} textAnchor="end" fontFamily={FONT} fontWeight={740} fontSize={46} fill={P.ink}>Naya, peeche</text><text x={330} y={912} fontFamily={FONT} fontWeight={740} fontSize={46} fill={P.ink}>Purana, aage</text>
    </g>
  );
};

/** Two rows of the bay up close: filled, pulled forward, straightened; one packet that should not be there. */
export const BayCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const fill = fx('fill'), front = fx('front'), odd = fx('odd'), back = fx('back', 0), glow = fx('glow'), gaps = [[1, 3, 4], [0, 2, 6]];
  return (
    <g><rect x={-400} y={-300} width={2800} height={1800} fill="#EFE6D6" />
      {[0, 1].map((r) => { const y = 480 + r * 480; return (
        <g key={r}><rect x={-400} y={y - 408} width={2800} height={60} fill="#000" opacity={0.05} />
          {Array.from({ length: 7 }, (_, c) => {
            const bad = r === 0 && c === 2, isOdd = r === 0 && c === 5, g = gaps[r].indexOf(c), j = r * 7 + c; let on = g < 0 ? 1 : Math.max(0, Math.min(1, fill * 7 - (r * 3 + g))); if (bad) on = back; if (on <= 0.01) return null;
            const b = 1 - front, tw = [0.5, 1, 0.72, 1, 0.6, 1, 0.8][(j * 3) % 7], sx = bad ? 1 - 0.3 * b : tw + (1 - tw) * front, rot = b * [6, -5, 3, -7, 5, -3, 7][(j * 2) % 7], x = 90 + c * 290;
            if (isOdd) return <g key={c}><g transform={`translate(${x} ${y - 6 - odd * 700}) rotate(${odd * 10})`} opacity={1 - odd * 0.9}><ellipse cx={0} cy={2} rx={80} ry={8} fill={P.ink} opacity={0.14 * (1 - odd)} /><Bottle s={1.18} /></g>{odd > 0.55 ? <g transform={`translate(${x} ${y - (1 - odd) * 90}) scale(1.2)`} opacity={(odd - 0.55) / 0.45}><Pack kind={0} date="15 JAN" /></g> : null}</g>;
            return <g key={c} opacity={Math.min(1, on * 1.6)} transform={`translate(${x} ${y - b * 26 - (1 - on) * 80}) scale(${(1.2 - 0.14 * b) * sx} ${1.2 - 0.14 * b}) rotate(${rot})`}><ellipse cx={0} cy={2} rx={100} ry={8} fill={P.ink} opacity={0.14} /><Pack kind={r === 0 ? 0 : 2} date={bad ? '12 DEC' : g >= 0 ? '20 MAR' : '15 JAN'} dull={0} />{bad && glow > 0.01 ? <rect x={-112} y={-292} width={224} height={308} rx={18} fill="none" stroke={RED} strokeWidth={11} opacity={glow} /> : null}</g>;
          })}
          <rect x={-400} y={y} width={2800} height={50} fill="#C9B08A" /><rect x={-400} y={y + 50} width={2800} height={12} fill="#A98F66" />{[0, 1, 2, 3].map((q) => <g key={q}><rect x={120 + q * 470} y={y + 6} width={190} height={40} rx={6} fill="#fff" /><text x={136 + q * 470} y={y + 36} fontFamily={FONT} fontWeight={740} fontSize={26} fill={P.ink}>{r === 0 ? 'Butter' : 'Jeera'}  ₹30</text></g>)}</g>); })}
    </g>
  );
};

export const PriceCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const name = fx('name'), p1 = fx('p1'), p2 = fx('p2'), fix = fx('fix'), flip = Math.abs(Math.cos(fix * Math.PI)), price = fix > 0.5 ? 189 : 199;
  const circle = (d: string, v: number) => (v > 0.01 ? <path d={d} fill="none" stroke={RED} strokeWidth={13} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - v} /> : null);
  return (
    <g><ShelfBack y={640} />
      {[260, 560, 860].map((x) => <g key={x} transform={`translate(${x} 640) scale(1.75)`} opacity={0.9}><Bottle /></g>)}
      {/* the tag on the shelf edge */}
      <g transform={`translate(560 820) scale(1 ${Math.max(0.03, flip)})`}><rect x={-330} y={-116} width={672} height={256} rx={22} fill={P.ink} opacity={0.16} /><rect x={-336} y={-128} width={672} height={256} rx={22} fill="#fff" stroke="#E4DDD0" strokeWidth={4} /><rect x={-336} y={-128} width={24} height={256} rx={10} fill={P.lime} />
        <rect x={-292} y={-100} width={400 * name} height={66} rx={12} fill={P.lime} opacity={0.8} /><text x={-280} y={-50} fontFamily={FONT} fontWeight={760} fontSize={48} letterSpacing={-1.5} fill={P.ink}>Shampoo 340 ml</text><text x={-280} y={82} fontFamily={FONT} fontWeight={830} fontSize={132} letterSpacing={-6} fill={P.ink}>₹<tspan dx={16}>{price}</tspan></text><path d="M120 60 h180 M120 84 h120" stroke="#D6D0C2" strokeWidth={10} strokeLinecap="round" />{fix > 0.5 ? null : circle('M-300 30 Q-150 -50 60 -14 Q110 40 40 92 Q-130 130 -286 88 Q-334 40 -270 0', p1)}</g>
      {/* the back of the bottle, held up beside it */}
      <g transform="translate(1440 960) rotate(4)"><rect x={-230} y={-880} width={460} height={880} rx={74} fill={P.ink} opacity={0.14} transform="translate(12 14)" /><rect x={-82} y={-980} width={164} height={120} rx={22} fill="#3A4862" /><rect x={-230} y={-880} width={460} height={890} rx={74} fill="#8FB3CF" /><path d="M150 -876 Q230 -860 230 -800 V-64 Q230 8 150 10 Q200 -400 150 -876 Z" fill="#6F97B7" opacity={0.7} />
        <rect x={-184} y={-770} width={350} height={660} rx={24} fill="#fff" /><rect x={-164} y={-742} width={310 * name} height={62} rx={12} fill={P.lime} opacity={0.8} /><text x={-152} y={-696} fontFamily={FONT} fontWeight={760} fontSize={40} letterSpacing={-1.2} fill={P.ink}>Shampoo 340 ml</text>
        {[0, 1, 2, 3].map((i) => <path key={i} d={`M-152 ${-640 + i * 34} h${[290, 260, 284, 180][i]}`} stroke="#DDE4E8" strokeWidth={12} strokeLinecap="round" />)}
        <text x={-152} y={-404} fontFamily={FONT} fontWeight={780} fontSize={46} fill={P.ink}>MRP</text><text x={-156} y={-290} fontFamily={FONT} fontWeight={830} fontSize={118} letterSpacing={-5} fill={P.ink}>₹<tspan dx={14}>189</tspan></text><text x={-152} y={-240} fontFamily={FONT} fontWeight={600} fontSize={26} fill={P.muted}>Incl. of all taxes</text><rect x={-152} y={-206} width={290} height={70} rx={6} fill="#EEF1F2" />{circle('M-176 -330 Q-60 -430 120 -394 Q176 -340 118 -280 Q-20 -246 -160 -276 Q-206 -324 -150 -366', p2)}</g>
    </g>
  );
};

/** Where an expired or torn packet goes: off the shelf, to the supervisor. */
export const CrateCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const drop = fx('drop'), torn = fx('torn');
  return (
    <g><rect x={-400} y={-300} width={2800} height={1800} fill="#EDE5D7" /><rect x={-400} y={800} width={2800} height={700} fill="#D3C5AD" /><rect x={-400} y={800} width={2800} height={14} fill="#BBAA8C" />
      <ellipse cx={960} cy={934} rx={560} ry={26} fill={P.ink} opacity={0.14} /><path d="M470 470 H1450 L1400 560 H520 Z" fill="#8E2B1B" />
      <g transform="translate(1160 700) rotate(9)" opacity={torn}><Pack kind={2} w={210} h={286} /><path d="M60 -296 L112 -296 L112 -190 L86 -214 L78 -236 L58 -250 Z" fill="#8E2B1B" /></g>
      <g transform={`translate(${800 - (1 - drop) * 0} ${700 - (1 - drop) * 560}) rotate(${-8 + (1 - drop) * 14})`} opacity={Math.min(1, drop * 3)}><Pack kind={0} w={230} h={316} date="12 DEC" /></g>
      <path d="M440 540 H1480 L1420 930 Q1416 946 1398 946 H522 Q504 946 500 930 Z" fill="#C2412B" /><path d="M440 540 H1480 L1474 584 H446 Z" fill="#A5341F" />{[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={560 + i * 140} y={850} width={92} height={44} rx={12} fill="#A5341F" opacity={0.6} />)}
      <rect x={640} y={630} width={640} height={176} rx={18} fill="#fff" /><text x={960} y={706} textAnchor="middle" fontFamily={FONT} fontWeight={820} fontSize={68} letterSpacing={-2} fill={P.ink}>Expired / Damaged</text><text x={960} y={770} textAnchor="middle" fontFamily={FONT} fontWeight={640} fontSize={42} fill={P.muted}>Supervisor ko dijiye</text>
    </g>
  );
};
