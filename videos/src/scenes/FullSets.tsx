import React from 'react';
import { Easing, interpolate } from 'remotion';
import { C, FONT } from '../brand';
import { BillingCounter, BrandPoster, FLOOR, FoldTable, Rack, TrialRooms } from '../illustrations/Fixtures';
import { P } from '../illustrations/palette';

// Sets that fill the whole frame. `Mart` is one long shop floor (door, till, shelf, table, rack,
// mirror, trial rooms); the rest are close-ups drawn on a 1920×1080 board.

type Fx = (name: string, start?: number) => number;
const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const BLUE = '#5B7FB4', BLUE2 = '#4A6A9A';

/** A folded shirt seen from the front, as it sits on a shelf. `label` 0..1 turns its label to the front. */
const Stack: React.FC<{ x: number; y: number; w: number; n: number; c?: string; tilt?: number }> = ({ x, y, w, n, c = BLUE, tilt = 0 }) => (
  <g transform={`rotate(${tilt} ${x + w / 2} ${y})`}>{Array.from({ length: n }, (_, i) => <g key={i}><rect x={x + (i % 2) * 2} y={y - (i + 1) * 19} width={w} height={18} rx={6} fill={i % 2 ? c : c === BLUE ? BLUE2 : c} stroke="rgba(21,23,28,0.14)" strokeWidth={1.5} /><path d={`M${x + 14} ${y - (i + 1) * 19 + 10} h${w * 0.42}`} stroke="rgba(255,255,255,0.35)" strokeWidth={2} /></g>)}</g>
);
const Plant: React.FC<{ x: number }> = ({ x }) => <g>{[[-34, -150, -22], [0, -196, 0], [36, -146, 24]].map(([lx, ly, r], i) => <g key={i} transform={`translate(${x + lx} ${FLOOR + ly}) rotate(${r})`}><path d="M0 62 C-34 24 -26 -30 0 -56 C26 -30 34 24 0 62 Z" fill={i === 1 ? '#8FA89A' : '#6E8B7A'} /><path d="M0 54 V-32" stroke="#A9BFB2" strokeWidth={3} /></g>)}<path d={`M${x - 46} ${FLOOR - 92} h92 l-12 98 h-68 Z`} fill="#C9785B" /></g>;
export const Dummy: React.FC<{ x: number; top?: string; low?: string }> = ({ x, top = '#D9A441', low = '#3A4862' }) => (
  <g transform={`translate(${x} ${FLOOR + 6})`}><ellipse cx={0} cy={2} rx={64} ry={10} fill={P.ink} opacity={0.14} /><rect x={-46} y={-12} width={92} height={13} rx={6} fill="#9A9CA3" /><path d="M0 -12 V-200" stroke="#B9BBC2" strokeWidth={9} /><path d="M-46 -214 L-40 -26 L-8 -26 L0 -180 L8 -26 L40 -26 L46 -214 Z" fill={low} /><path d="M-58 -356 L-74 -226 L-54 -222 L-44 -310 Z M58 -356 L74 -226 L54 -222 L44 -310 Z" fill={top} opacity={0.88} /><path d="M-58 -366 Q-22 -388 0 -374 Q22 -388 58 -366 L48 -280 L50 -204 Q0 -194 -50 -204 L-48 -280 Z" fill={top} /><path d="M-13 -412 h26 l3 40 q-16 12 -32 0 Z" fill="#E4DACA" /><ellipse cx={0} cy={-438} rx={35} ry={42} fill="#EFE7DA" /><path d="M-22 -462 Q-8 -474 8 -470" stroke="#fff" strokeWidth={6} fill="none" strokeLinecap="round" opacity={0.8} /></g>
);

export const MIRROR = { x: 1858, y: FLOOR - 500, w: 190, h: 486 };
export const Mart: React.FC<{ fx: Fx; frame: number }> = ({ fx, frame }) => {
  const door = fx('door'), open = fx('open'), X = -700, dw = 440, tidy = fx('tidy');
  return (
    <g>
      <rect x={-1500} y={-500} width={5400} height={FLOOR + 500} fill="#F6F1E8" /><rect x={-1500} y={-500} width={5400} height={640} fill="#EFE8DB" /><rect x={-1500} y={134} width={5400} height={10} fill="#DDD3C1" />
      <rect x={-1500} y={FLOOR - 150} width={5400} height={150} fill="#EDE5D7" /><rect x={-1500} y={FLOOR - 154} width={5400} height={6} fill="#DDD3C1" />
      <rect x={-1500} y={FLOOR - 14} width={5400} height={14} fill="#CDBFA7" /><rect x={-1500} y={FLOOR} width={5400} height={700} fill="#E2D6C2" />
      {Array.from({ length: 34 }, (_, i) => <path key={i} d={`M${-1400 + i * 160} ${FLOOR} l-190 700`} stroke="#D3C5AD" strokeWidth={3} />)}{[60, 150, 290, 470].map((y) => <path key={y} d={`M-1500 ${FLOOR + y} H3900`} stroke="#D3C5AD" strokeWidth={3} />)}
      {/* lights */}
      {Array.from({ length: 10 }, (_, i) => { const x = -420 + i * 420; return <g key={i}><path d={`M${x} -500 V26`} stroke="#4A4741" strokeWidth={4} /><path d={`M${x - 48} 74 Q${x - 44} 22 ${x} 22 Q${x + 44} 22 ${x + 48} 74 Z`} fill="#C9785B" /><ellipse cx={x} cy={76} rx={46} ry={8} fill="#FFF3C9" /><path d={`M${x - 46} 78 L${x + 46} 78 L${x + 230} ${FLOOR} L${x - 230} ${FLOOR} Z`} fill="#FFF7DC" opacity={0.2} /></g>; })}
      {/* the door to the mall, with the open / closed sign */}
      <rect x={X - 24} y={FLOOR - 610} width={dw + 48} height={604} rx={8} fill="#4A4741" /><rect x={X} y={FLOOR - 540} width={dw} height={530} fill="#DCEBF1" /><path d={`M${X + 40} ${FLOOR - 160} v-210 h70 v210 Z M${X + 160} ${FLOOR - 160} v-280 h90 v280 Z M${X + 310} ${FLOOR - 160} v-190 h80 v190 Z`} fill="#fff" opacity={0.6} /><rect x={X} y={FLOOR - 160} width={dw} height={150} fill="#CFDDE2" />
      {[0, 1].map((i) => { const w = dw / 2, x = i ? X + w + door * (w - 26) : X - door * (w - 26); return <g key={i}><rect x={x} y={FLOOR - 540} width={w} height={530} fill="#E9F2F5" opacity={0.66} /><path d={`M${x + 40} ${FLOOR - 500} h44 l-34 250 h-40 Z`} fill="#fff" opacity={0.55} /><rect x={x} y={FLOOR - 540} width={w} height={530} fill="none" stroke="#4A4741" strokeWidth={9} /><rect x={i ? x + 18 : x + w - 28} y={FLOOR - 300} width={10} height={96} rx={5} fill="#4A4741" /></g>; })}
      <text x={X + dw / 2} y={FLOOR - 562} textAnchor="middle" fontFamily={FONT} fontWeight={760} fontSize={34} letterSpacing={3} fill={P.lime}>WELCOME</text>
      <g transform={`translate(${X + dw / 2 - 98 - door * 190} ${FLOOR - 400}) scale(${Math.abs(Math.cos(open * Math.PI))} 1)`}><path d="M-46 -46 L0 -84 L46 -46" stroke="#4A4741" strokeWidth={4} fill="none" /><rect x={-66} y={-46} width={132} height={62} rx={9} fill={open > 0.5 ? P.lime : '#C2412B'} /><text y={-3} textAnchor="middle" fontFamily={FONT} fontWeight={780} fontSize={34} fill={open > 0.5 ? P.ink : '#fff'}>{open > 0.5 ? 'OPEN' : 'CLOSED'}</text></g>
      <Plant x={-160} />
      <BillingCounter x={20} width={470} />
      <BrandPoster x={590} y={FLOOR - 600} w={170} />
      {/* the blue-shirt shelf */}
      <rect x={826} y={FLOOR - 610} width={452} height={420} rx={10} fill="#D9CBB4" />{[0, 1, 2].map((r) => [0, 1, 2, 3].map((c) => { const x = 838 + c * 108, y = FLOOR - 598 + r * 134, col = r === 0 ? '#E9E2D2' : r === 1 ? BLUE : '#C9785B', gap = r === 1 && c === 2 && tidy < 0.5; return <g key={`${r}${c}`}><rect x={x} y={y} width={104} height={122} fill="#F4EDE0" />{gap ? null : <Stack x={x + 11} y={y + 120} w={82} n={[4, 5, 3, 4][(c + r) % 4]} c={col} tilt={r === 1 ? (1 - tidy) * [-7, 5, 0, -5][c] : 0} />}</g>; }))}
      <Rack x={1390} width={390} />
      {/* long mirror */}
      <rect x={MIRROR.x - 14} y={MIRROR.y - 14} width={MIRROR.w + 28} height={MIRROR.h + 28} rx={16} fill="#A98660" /><rect x={MIRROR.x} y={MIRROR.y} width={MIRROR.w} height={MIRROR.h} rx={8} fill="#DDE7EA" /><path d={`M${MIRROR.x + 20} ${MIRROR.y + 300} L${MIRROR.x + 130} ${MIRROR.y + 20} h34 L${MIRROR.x + 54} ${MIRROR.y + 300} Z`} fill="#fff" opacity={0.45} />
      <Dummy x={2210} />
      <TrialRooms x={2420} count={3} open={1} />
      <g opacity={0}>{frame}</g>
    </g>
  );
};
/** The table in front of the shelf, and the old diary lying on it. */
export const MartTable: React.FC<{ fx: Fx }> = ({ fx }) => { const d = fx('diary'); return <g><ellipse cx={1110} cy={FLOOR + 8} rx={210} ry={12} fill={P.ink} opacity={0.1} /><FoldTable x={930} width={360} />{d > 0.02 ? <g transform={`translate(1240 ${FLOOR - 236 - (1 - d) * 26})`} opacity={d}><path d="M-52 4 L-40 -20 H46 L58 4 Z" fill="#6E3A2A" /><path d="M-46 0 L-36 -17 H42 L52 0 Z" fill="#8A4B36" /><rect x={-52} y={3} width={110} height={9} rx={2} fill="#F4EDE0" /><rect x={-52} y={11} width={110} height={5} rx={2} fill="#6E3A2A" /><path d="M20 -18 L28 4" stroke="#C5A55A" strokeWidth={4} /></g> : null}</g>; };

export const CartonRoom: React.FC<{ fx: Fx }> = ({ fx }) => {
  const pick = fx('pick'), box = (x: number, col: string, day: string, old: boolean) => { const g = old ? pick : 0; return (
    <g><ellipse cx={x + 170} cy={FLOOR + 40} rx={200} ry={15} fill={P.ink} opacity={0.14} />{old && pick > 0 ? <rect x={x - 16} y={FLOOR - 244} width={372} height={300} rx={18} fill="none" stroke={P.lime} strokeWidth={12} opacity={pick} /> : null}
      {g > 0.02 ? <g opacity={Math.min(1, g * 2)}><Stack x={x + 46} y={FLOOR - 216} w={112} n={3} /><Stack x={x + 184} y={FLOOR - 216} w={112} n={2} /></g> : null}
      <rect x={x} y={FLOOR - 226} width={340} height={264} rx={6} fill={col} /><path d={`M${x} ${FLOOR - 226} l${-34 * g} ${-70 * g} h${150 + 20 * g} l${20 - 20 * g} ${70 * g} Z M${x + 340} ${FLOOR - 226} l${34 * g} ${-70 * g} h${-150 - 20 * g} l${-20 + 20 * g} ${70 * g} Z`} fill="#DDB98C" />
      <rect x={x + 150} y={FLOOR - 226} width={40} height={90} fill="#A97F52" opacity={0.5 * (1 - g)} /><rect x={x + 34} y={FLOOR - 120} width={272} height={118} rx={8} fill="#FBF7EE" /><text x={x + 54} y={FLOOR - 76} fontFamily={FONT} fontWeight={760} fontSize={34} fill={P.ink}>Blue shirt · L</text><text x={x + 54} y={FLOOR - 28} fontFamily={FONT} fontWeight={640} fontSize={28} fill={P.inkSoft}>Aaya: {day}</text></g>); };
  return (
    <g>
      <rect x={-900} y={-500} width={3800} height={FLOOR + 500} fill="#E7E2D6" /><rect x={-900} y={FLOOR - 14} width={3800} height={14} fill="#B9B09D" /><rect x={-900} y={FLOOR} width={3800} height={700} fill="#CBC3B2" />
      {[-700, 60, 820, 1580].map((x) => <g key={x}><rect x={x} y={FLOOR - 680} width={620} height={666} fill={P.ink} opacity={0.06} />{[0, 1, 2, 3].map((r) => <g key={r}>{[0, 1, 2, 3].map((i) => { const h = [104, 84, 118, 96][(i + r + (x > 0 ? 1 : 0)) % 4]; return <g key={i}><rect x={x + 22 + i * 148} y={FLOOR - 516 + r * 166 - h} width={128} height={h} rx={4} fill={['#C99F6F', '#D3AC7E', '#BF9465'][(i + r) % 3]} /><rect x={x + 34 + i * 148} y={FLOOR - 516 + r * 166 - h * 0.44} width={50} height={h * 0.28} rx={3} fill="#F7F2E8" /></g>; })}<rect x={x - 4} y={FLOOR - 516 + r * 166} width={628} height={14} fill="#8A96A3" /></g>)}{[x - 8, x + 612].map((q) => <rect key={q} x={q} y={FLOOR - 700} width={16} height={704} rx={4} fill="#6E7A86" />)}</g>)}
      {[-200, 560, 1320].map((x) => <g key={x}><rect x={x} y={34} width={420} height={26} rx={13} fill="#FFFDF0" /><ellipse cx={x + 210} cy={90} rx={330} ry={70} fill="#FFF9E0" opacity={0.5} /></g>)}
      <BrandPoster x={700} y={FLOOR - 640} w={104} />
      {box(180, '#C99F6F', '3 November', true)}{box(1010, '#D7B184', '12 December', false)}
    </g>
  );
};

// ---------- close-ups on a 1920×1080 board
const Bars: React.FC<{ x: number; y: number; w: number; h: number }> = ({ x, y, w, h }) => { const s = [3, 1, 2, 1, 4, 1, 1, 2, 3, 1, 2, 2, 1, 1, 3, 2, 1, 4, 1, 2, 1, 3, 1, 1, 2, 3, 1, 2, 4, 1, 1, 2, 3, 1, 2, 1, 1, 3, 2, 1], t = s.reduce((a, b) => a + b, 0); let q = x; return <g>{s.map((n, i) => { const k = (n / t) * w, r = i % 2 ? null : <rect key={i} x={q} y={y} width={k} height={h} fill={P.ink} />; q += k; return r; })}</g>; };
const BigTag: React.FC<{ x: number; y: number; size: string; hot: number; code: string; swing: number }> = ({ x, y, size, hot, code, swing }) => (
  <g transform={`translate(${x} ${y}) rotate(${swing})`}>
    <path d="M0 -10 Q-16 -80 -50 -130" stroke="#C5A55A" strokeWidth={7} fill="none" strokeLinecap="round" /><rect x={-176} y={4} width={360} height={500} rx={26} fill={P.ink} opacity={0.16} />
    <rect x={-180} y={-14} width={360} height={500} rx={26} fill="#fff" stroke={hot > 0.05 ? P.lime : '#E4DDD0'} strokeWidth={4 + 12 * hot} /><circle cx={0} cy={22} r={15} fill="#EDE5D7" stroke="#C5A55A" strokeWidth={6} />
    <text x={-150} y={86} fontFamily={FONT} fontWeight={640} fontSize={27} fill={P.inkSoft}>Blue shirt</text><text x={150} y={96} textAnchor="end" fontFamily={FONT} fontWeight={800} fontSize={72} fill={P.ink}>{size}</text>
    <rect x={-152} y={116} width={304} height={66} rx={14} fill={hot > 0.05 ? P.lime : '#F4EFE6'} /><text x={-134} y={160} fontFamily={FONT} fontWeight={620} fontSize={24} fill={P.inkSoft}>SKU</text><text x={136} y={162} textAnchor="end" fontFamily={FONT} fontWeight={780} fontSize={34} fill={P.ink}>{code}</text>
    <Bars x={-140} y={204} w={280} h={116} /><text y={348} textAnchor="middle" fontFamily={FONT} fontWeight={600} fontSize={22} letterSpacing={6} fill={P.ink}>8 90123 45678</text>
    <path d="M-150 368 H150" stroke="#E4DDD0" strokeWidth={3} strokeDasharray="8 8" /><text x={-150} y={418} fontFamily={FONT} fontWeight={740} fontSize={30} fill={P.ink}>MRP</text><text x={150} y={426} textAnchor="end" fontFamily={FONT} fontWeight={800} fontSize={54} fill={P.ink}>₹999</text><text x={150} y={458} textAnchor="end" fontFamily={FONT} fontWeight={560} fontSize={19} fill={P.muted}>Incl. of all taxes</text>
  </g>
);
export const TagCU: React.FC<{ fx: Fx; frame: number }> = ({ fx, frame }) => {
  const m = fx('m'), l = fx('l'), scan = fx('scan'), mrp = fx('mrp'), Shirt = (x: number) => (
    <g transform={`translate(${x} 540)`}><path d="M-420 -640 L-150 -560 Q0 -470 150 -560 L420 -640 L560 -420 L470 900 H-470 L-560 -420 Z" fill={BLUE} /><path d="M160 -556 L420 -640 L560 -420 L470 900 H300 Q250 100 160 -556 Z" fill={BLUE2} /><path d="M-160 -560 L0 -400 L-110 -300 L-250 -520 Z M160 -560 L0 -400 L110 -300 L250 -520 Z" fill="#7C9BC8" /><path d="M0 -396 V900" stroke={BLUE2} strokeWidth={10} />{[-250, -60, 130, 320].map((y) => <circle key={y} cx={0} cy={y} r={15} fill="#E9EFF7" />)}</g>);
  return (
    <g><rect x={-400} y={-300} width={2800} height={1800} fill="#E6DCCB" />{Shirt(480)}{Shirt(1440)}
      <BigTag x={560} y={400} size="M" code="BLU-SH-M" hot={m} swing={3 * Math.sin(frame / 26)} /><BigTag x={1520} y={400} size="L" code="BLU-SH-L" hot={l} swing={3 * Math.sin(frame / 26 + 1)} />
      {scan > 0 && scan < 1 ? <g><rect x={1330} y={600 + scan * 126} width={380} height={9} rx={4} fill="#E5392B" /><rect x={1330} y={570 + scan * 126} width={380} height={70} fill="#E5392B" opacity={0.16} /></g> : null}
      {mrp > 0.02 ? <path d="M1346 806 Q1520 740 1700 800 Q1740 850 1690 888 Q1520 920 1352 880 Q1310 840 1380 790" fill="none" stroke="#C2412B" strokeWidth={10} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - mrp} /> : null}</g>
  );
};

export const PosCU: React.FC<{ fx: Fx; frame: number }> = ({ fx, frame }) => {
  const row = fx('row'), stock = fx('stock'), beam = fx('beam'), num = (v: number) => Math.round(v);
  return (
    <g>
      <rect x={-400} y={-300} width={2800} height={1800} fill="#EDE5D7" /><rect x={-400} y={880} width={2800} height={700} fill="#C9AE86" /><rect x={-400} y={880} width={2800} height={16} fill="#B3966C" />
      {[-200, 420, 1040, 1660].map((x, i) => <rect key={x} x={x} y={60} width={480} height={560} rx={14} fill={['#E2D8C6', '#E8DFCF'][i % 2]} opacity={0.7} />)}
      <path d="M880 800 h160 l30 100 h-220 Z" fill="#3A3D45" /><rect x={760} y={892} width={400} height={26} rx={12} fill="#2B2F38" />
      <rect x={330} y={86} width={1260} height={730} rx={34} fill="#23262D" /><rect x={360} y={116} width={1200} height={670} rx={14} fill="#F8F9F6" />
      <rect x={360} y={116} width={1200} height={92} rx={14} fill={P.ink} /><rect x={392} y={142} width={40} height={40} rx={11} fill={P.lime} /><text x={452} y={176} fontFamily={FONT} fontWeight={740} fontSize={38} fill="#fff">POS · Billing</text><text x={1528} y={176} textAnchor="end" fontFamily={FONT} fontWeight={600} fontSize={30} fill="#B9BBC2">Counter 1</text>
      <text x={400} y={262} fontFamily={FONT} fontWeight={640} fontSize={28} fill={P.muted}>Item</text><text x={1110} y={262} fontFamily={FONT} fontWeight={640} fontSize={28} fill={P.muted}>SKU</text><text x={1520} y={262} textAnchor="end" fontFamily={FONT} fontWeight={640} fontSize={28} fill={P.muted}>MRP</text><path d="M400 284 H1520" stroke="#DADBD5" strokeWidth={3} />
      <g opacity={row} transform={`translate(0 ${(1 - row) * 26})`}><rect x={384} y={300} width={1152} height={96} rx={16} fill={P.lime} opacity={0.55 * (1 - stock * 0.6)} /><text x={410} y={362} fontFamily={FONT} fontWeight={720} fontSize={46} fill={P.ink}>Blue shirt, size L</text><text x={1110} y={360} fontFamily={FONT} fontWeight={640} fontSize={34} fill={P.ink}>BLU-SH-L</text><text x={1516} y={362} textAnchor="end" fontFamily={FONT} fontWeight={760} fontSize={46} fill={P.ink}>₹999</text></g>
      <g opacity={stock} transform={`translate(0 ${(1 - stock) * 40})`}><text x={410} y={474} fontFamily={FONT} fontWeight={660} fontSize={32} fill={P.inkSoft}>Stock, size L</text>
        <rect x={400} y={500} width={540} height={236} rx={26} fill="#F8DAD3" /><text x={436} y={562} fontFamily={FONT} fontWeight={700} fontSize={38} fill="#8E2B1B">Shelf</text><text x={906} y={702} textAnchor="end" fontFamily={FONT} fontWeight={820} fontSize={170} fill="#C2412B">0</text>
        <rect x={980} y={500} width={540} height={236} rx={26} fill="#E3F3E6" /><text x={1016} y={562} fontFamily={FONT} fontWeight={700} fontSize={38} fill="#1F6E3B">Back</text><text x={1486} y={702} textAnchor="end" fontFamily={FONT} fontWeight={820} fontSize={170} fill="#2F8F4E">{num(8 * stock)}</text></g>
      {/* scanner and the shirt's tag */}
      <g transform="translate(330 960) rotate(-8)"><rect x={-110} y={-120} width={220} height={250} rx={18} fill="#fff" stroke="#D6D0C2" strokeWidth={4} /><Bars x={-82} y={-50} w={164} h={96} /><text y={90} textAnchor="middle" fontFamily={FONT} fontWeight={760} fontSize={34} fill={P.ink}>Size L</text></g>
      {beam > 0.02 && beam < 0.98 ? <path d={`M700 ${930 + 4 * Math.sin(frame)} L430 890 L430 1010 Z`} fill="#E5392B" opacity={0.32} /> : null}
      <g transform="translate(790 950) rotate(6)"><path d="M-100 -62 H60 Q120 -62 124 -10 L96 26 H-60 Z" fill="#2B2F38" /><path d="M40 10 L96 26 L70 210 H-6 Z" fill="#3A3D45" /><rect x={-112} y={-54} width={22} height={62} rx={6} fill="#E5392B" /><rect x={-30} y={-46} width={64} height={16} rx={8} fill={P.lime} /></g>
    </g>
  );
};

export const ShelfCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const plan = fx('plan'), fill = fx('fill'), a = fx('fwd'), b = fx('straight'), c = fx('label'), rows = ['White', 'Blue', 'Rust'], sizes = ['S', 'M', 'L', 'XL'], col = ['#F1ECE0', BLUE, '#C9785B'];
  const item = (r: number, k: number) => {
    const x = 760 + k * 280, y = 372 + r * 306, gap = r === 1 && k === 2, on = gap ? fill : 1, t = r * 4 + k, mess = r === 1 ? 1 : 0.7, rot = (1 - b) * mess * [9, -12, 7, -8, 11, -6, 13, -9, 6, -11, 8, -7][t], back = (1 - a) * mess, w = 196 * (1 - 0.2 * back), face = c > (k + r * 0.6) / 6 ? 1 : 0;
    return <g key={t} opacity={Math.min(1, on * 1.6)} transform={`translate(${x + 132} ${y - (1 - on) * 90 - 26 * back}) rotate(${rot})`}><ellipse cx={0} cy={-4} rx={w * 0.52} ry={9} fill={P.ink} opacity={0.15} />{[0, 1, 2, 3].map((i) => <rect key={i} x={-w / 2} y={-46 * (i + 1) * (1 - 0.1 * back)} width={w} height={44 * (1 - 0.1 * back)} rx={12} fill={r === 0 ? ['#F1ECE0', '#E6DFD0'][i % 2] : r === 1 ? [BLUE, BLUE2][i % 2] : ['#C9785B', '#B8694D'][i % 2]} stroke="rgba(21,23,28,0.12)" strokeWidth={2} />)}
      {face ? <g><rect x={-40} y={-126} width={80} height={54} rx={9} fill="#fff" stroke="#D6D0C2" strokeWidth={2.500} /><text y={-86} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={36} fill={P.ink}>{sizes[k]}</text></g> : <rect x={w / 2 - 20} y={-120} width={16} height={46} rx={4} fill="#fff" opacity={0.8} />}</g>;
  };
  return (
    <g>
      <rect x={-400} y={-300} width={2800} height={1800} fill="#EFE8DB" /><rect x={700} y={40} width={1230} height={1010} rx={16} fill="#C9B08A" />
      {[0, 1, 2].map((r) => <g key={r}><rect x={726} y={78 + r * 306} width={1178} height={288} fill="#F6EFE2" /><rect x={726} y={78 + r * 306} width={1178} height={34} fill="#000" opacity={0.05} /><rect x={712} y={366 + r * 306} width={1206} height={20} fill="#B59A72" />{[0, 1, 2].map((k) => <rect key={k} x={1030 + k * 280} y={78 + r * 306} width={10} height={288} fill="#D9C6A5" />)}</g>)}
      {fill < 0.99 ? <rect x={1326} y={400} width={262} height={266} rx={14} fill={P.lime} opacity={0.35 + 0.35 * plan} stroke={P.ink} strokeWidth={plan * 6} strokeDasharray="16 12" /> : null}
      {[0, 1, 2].map((r) => sizes.map((_, k) => item(r, k)))}
      {/* the planogram, pinned beside the shelf */}
      <g transform="translate(110 150) rotate(-2)"><rect x={10} y={14} width={500} height={700} rx={8} fill={P.ink} opacity={0.14} /><rect width={500} height={700} rx={8} fill="#fff" /><circle cx={250} cy={18} r={13} fill="#C2412B" /><text x={36} y={92} fontFamily={FONT} fontWeight={780} fontSize={50} letterSpacing={-1.500} fill={P.ink}>Planogram</text><text x={36} y={130} fontFamily={FONT} fontWeight={600} fontSize={26} fill={P.muted}>Shirt wall, bay 2</text>
        {rows.map((n, r) => sizes.map((s, k) => { const hot = r === 1 && k === 2; return <g key={`${r}${k}`}><rect x={36 + k * 108} y={168 + r * 168} width={100} height={150} rx={10} fill={hot ? P.lime : col[r]} fillOpacity={hot ? plan : 0.32} stroke={P.ink} strokeWidth={hot ? 3 + 5 * plan : 3} /><text x={86 + k * 108} y={236 + r * 168} textAnchor="middle" fontFamily={FONT} fontWeight={680} fontSize={25} fill={P.ink}>{n}</text><text x={86 + k * 108} y={286 + r * 168} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={40} fill={P.ink}>{s}</text></g>; }))}</g>
      {plan > 0.05 && fill < 0.9 ? <path d="M470 540 C760 380 1060 420 1300 500" fill="none" stroke={P.ink} strokeWidth={9} strokeLinecap="round" strokeDasharray="4 22" opacity={plan * (1 - fill)} /> : null}
    </g>
  );
};

export const RosterCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const hot = fx('today'), days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], rows: [string, string[]][] = [['Floor', ['Neha, Ritu', 'Neha, Rohit', 'Rohit', 'Neha, Ritu', 'Ritu, Rohit', 'Sab', 'Sab']], ['Billing', ['Ritu', 'Ritu', 'Neha', 'Rohit', 'Neha', 'Ritu', 'Neha']], ['Back', ['Rohit', 'Harpreet', 'Ritu', 'Harpreet', 'Harpreet', 'Neha', 'Ritu']]];
  return (
    <g><rect x={-400} y={-300} width={2800} height={1800} fill="#E3DCCD" /><rect x={118} y={122} width={1700} height={860} rx={26} fill={P.ink} opacity={0.14} /><rect x={104} y={100} width={1700} height={860} rx={26} fill="#C9A97A" /><rect x={132} y={128} width={1644} height={804} rx={10} fill="#FFFDF8" />
      <text x={184} y={226} fontFamily={FONT} fontWeight={790} fontSize={76} letterSpacing={-3} fill={P.ink}>Roster</text><text x={446} y={222} fontFamily={FONT} fontWeight={600} fontSize={38} fill={P.muted}>Is hafte, subah ki shift</text>
      <rect x={392 + 2 * 194} y={262} width={194} height={640} rx={16} fill={P.lime} opacity={0.24 + 0.5 * hot} />
      {days.map((d, i) => <text key={d} x={392 + i * 194 + 97} y={322} textAnchor="middle" fontFamily={FONT} fontWeight={i === 2 ? 800 : 660} fontSize={38} fill={i === 2 ? P.ink : P.inkSoft}>{d}</text>)}
      {rows.map(([n, v], r) => <g key={n}><path d={`M160 ${356 + r * 182} H1750`} stroke="#DDD5C4" strokeWidth={3} /><text x={184} y={462 + r * 182} fontFamily={FONT} fontWeight={740} fontSize={44} fill={P.ink}>{n}</text>{v.map((t, i) => { const me = r === 0 && i === 2, q = t.split(', '); return <g key={i} opacity={me ? 1 : 1 - 0.55 * hot}>{q.map((w, j) => <text key={j} x={392 + i * 194 + 97} y={462 + r * 182 + (j - (q.length - 1) / 2) * 46} textAnchor="middle" fontFamily="Caveat" fontWeight={700} fontSize={me ? 58 + 22 * hot : 48} fill="#23406E">{w}</text>)}</g>; })}</g>)}
      {hot > 0.02 ? <path d="M786 400 Q870 356 970 398 Q1004 456 956 502 Q860 530 790 494 Q756 446 812 392" fill="none" stroke="#C2412B" strokeWidth={9} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - hot} /> : null}
    </g>
  );
};

// ---------- the old diary, from above
export type DiaryPageT = { f: number; n?: string; word: string; hand: 'a' | 'b' | 'neha' | 'rohit'; wrong?: string; right?: string[]; mark?: number; strike?: number; live?: number[]; title?: boolean };
const HAND = { a: { font: 'Kalam', c: '#23406E', s: 1, k: 0 }, b: { font: 'Patrick Hand', c: '#2B6B4A', s: 1.12, k: -7 }, neha: { font: 'Gochi Hand', c: '#8A2D3B', s: 1.08, k: 0 }, rohit: { font: 'Caveat', c: '#15171C', s: 1.22, k: -3 } } as const;
export const DiaryCU: React.FC<{ frame: number; pages: DiaryPageT[] }> = ({ frame, pages }) => {
  let i = 0; while (i + 1 < pages.length && pages[i + 1].f <= frame) i++;
  const turn = i > 0 ? interpolate(frame - pages[i].f, [0, 13], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) }) : 1;
  const run = (f: number | undefined, d: number) => (f === undefined ? 1 : interpolate(frame - f, [0, d], [0, 1], clamp));
  const Page = (p: DiaryPageT) => {
    const h = HAND[p.hand], L = p.live ?? [], w = run(L[0], 16), wr = run(L[1], 16), st = p.strike === undefined ? 1 : run(p.strike, 9), mk = p.mark === undefined ? 0 : run(p.mark, 16), rl = p.right ?? [];
    const text = (t: string, x: number, y: number, size: number, pr: number, op = 1) => <text x={x} y={y} fontFamily={h.font} fontWeight={h.font === 'Caveat' || h.font === 'Kalam' ? 700 : 400} fontSize={size * h.s} fill={h.c} opacity={op} transform={`skewX(${h.k})`} style={{ clipPath: `inset(-40% ${(1 - pr) * 104 - 4}% -40% -4%)` }}>{t}</text>;
    const sk = Math.tan((h.k * Math.PI) / 180);
    return (
      <g>
        <rect x={0} y={0} width={700} height={860} fill="#FBF3DD" />{Array.from({ length: 14 }, (_, k) => <path key={k} d={`M36 ${150 + k * 52} H668`} stroke="#E5D9BC" strokeWidth={2.500} />)}<path d="M96 0 V860" stroke="#E3B9A8" strokeWidth={3} /><ellipse cx={560} cy={760} rx={70} ry={62} fill="none" stroke="#D9C08E" strokeWidth={9} opacity={0.5} />
        {p.n ? <text x={34} y={118} fontFamily={h.font} fontSize={46} fill={h.c} opacity={0.8 * w}>{p.n}</text> : null}
        {p.title ? <rect x={112} y={52} width={500 * w} height={92} rx={14} fill={P.lime} /> : null}
        {p.word ? text(p.word, 124 - 120 * sk, 126, p.title ? 74 : 92, w) : null}
        {p.wrong ? <g>{text(p.wrong, 124 - 250 * sk, 262, 60, wr, 0.75)}<path d={`M112 ${246} q${p.wrong.length * 13} -16 ${p.wrong.length * 27 * h.s} 4`} stroke="#C2412B" strokeWidth={8} fill="none" strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - st} opacity={wr > 0 ? 1 : 0} /></g> : null}
        {rl.map((t, k) => { const y = (p.title ? 270 : 392) + k * (p.title ? 126 : 88), on = p.live ? run(L[2 + k], 18) : 1, tw = Math.min(560, t.length * 25 * h.s); return <g key={k}>{!p.title && mk > 0 ? <rect x={112} y={y - 50} width={tw * Math.max(0, Math.min(1, mk * rl.length - k))} height={66} rx={10} fill={P.lime} opacity={0.75} /> : null}{p.title ? <path d={`M118 ${y - 38} h38 v38 h-38 Z`} fill="none" stroke={h.c} strokeWidth={5} opacity={on} /> : null}{text(t, (p.title ? 184 : 124) - y * sk, y, p.title ? 54 : 58, on)}</g>; })}
      </g>
    );
  };
  const cur = pages[i], prev = pages[Math.max(0, i - 1)], k = Math.cos(turn * Math.PI);
  return (
    <g>
      <rect x={-400} y={-300} width={2800} height={1800} fill="#C8A67A" />{Array.from({ length: 12 }, (_, q) => <path key={q} d={`M-400 ${-240 + q * 150} Q700 ${-220 + q * 150 + (q % 3) * 12} 2400 ${-244 + q * 150}`} stroke="#B9966A" strokeWidth={4} fill="none" opacity={0.7} />)}
      <rect x={232} y={122} width={1486} height={914} rx={26} fill={P.ink} opacity={0.22} /><rect x={214} y={92} width={1492} height={906} rx={26} fill="#6E3A2A" /><rect x={226} y={102} width={1468} height={886} rx={20} fill="#8A4B36" />
      {/* left page: what earlier readers left behind */}
      <g transform="translate(254 116)"><rect width={702} height={860} fill="#F6EBD0" />{Array.from({ length: 14 }, (_, q) => <path key={q} d={`M36 ${150 + q * 52} H668`} stroke="#E2D4B4" strokeWidth={2.500} />)}<g opacity={0.35} transform="translate(90 150) rotate(-4)"><path d="M0 60 q60 -70 120 0 t120 0 t120 0" stroke="#23406E" strokeWidth={6} fill="none" /><path d="M40 300 h200 v130 h-200 Z M40 300 l100 -70 l100 70" stroke="#2B6B4A" strokeWidth={6} fill="none" /><path d="M330 420 l24 50 54 8 -40 38 10 54 -48 -26 -48 26 10 -54 -40 -38 54 -8 Z" stroke="#8A2D3B" strokeWidth={6} fill="none" /></g></g>
      <g transform="translate(960 116)">{Page(turn < 1 ? cur : cur)}</g>
      {turn < 1 && prev !== cur ? (k > 0 ? <g transform={`translate(960 116) scale(${k} 1)`}>{Page(prev)}<rect width={700} height={860} fill="#000" opacity={0.14 * turn} /></g> : <g transform={`translate(960 116) scale(${k} 1)`}><rect width={700} height={860} fill="#F1E5C6" /></g>) : null}
      <rect x={938} y={116} width={44} height={860} fill="url(#gut)" /><defs><linearGradient id="gut"><stop offset="0" stopColor="#5B3A20" stopOpacity={0} /><stop offset="0.5" stopColor="#5B3A20" stopOpacity={0.34} /><stop offset="1" stopColor="#5B3A20" stopOpacity={0} /></linearGradient></defs>
    </g>
  );
};
void C;
