import React from 'react';
import { FONT } from '../brand';
import { BrandPoster, Cubbies, FLOOR, FoldTable, Rack, Room, TrialRooms } from '../illustrations/Fixtures';
import { P } from '../illustrations/palette';

// More places for acted lessons: the shop floor with the stock room on the left and the trial
// rooms on the right, the stock room itself, and the corridor with the fire exit.

type Fx = (name: string, start?: number) => number;

/** A pressed white shirt lying folded, its pocket holding a small paper slip. */
export const FoldedShirt: React.FC<{ x: number; y: number; s?: number; slip?: number }> = ({ x, y, s = 1, slip = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={4} cy={92} rx={104} ry={9} fill={P.ink} opacity={0.18} />
    <path d="M-96 -62 Q-96 -76 -80 -76 H80 Q96 -76 96 -62 L100 82 Q100 92 88 92 H-88 Q-100 92 -100 82 Z" fill="#FFFFFF" stroke="#C9CDD3" strokeWidth={2.5} />
    <path d="M58 -76 H80 Q96 -76 96 -62 L100 82 Q100 92 88 92 H66 Q74 10 58 -76 Z" fill="#EEF1F4" />
    <path d="M-46 -76 L0 -34 L-26 -18 L-66 -62 Z M46 -76 L0 -34 L26 -18 L66 -62 Z" fill="#F7F9FB" stroke="#C3C8D0" strokeWidth={2.5} strokeLinejoin="round" />
    <path d="M0 -32 V90" stroke="#D6DAE0" strokeWidth={3} />{[-6, 26, 58].map((q) => <circle key={q} cx={0} cy={q} r={3.6} fill="#A9AEB6" />)}
    {slip > 0 ? <g transform="translate(50 -12) rotate(7)" opacity={slip}><rect x={-15} y={-20} width={31} height={38} rx={2} fill="#F8EBBE" stroke="#DCC98C" strokeWidth={2} /><path d="M-8 -11 H8" stroke="#B99F55" strokeWidth={2.5} strokeLinecap="round" /></g> : null}
    <path d="M26 2 H76 V42 Q51 54 26 42 Z" fill="#FFFFFF" stroke="#C3C8D0" strokeWidth={2.5} /><path d="M26 11 H76" stroke="#D6DAE0" strokeWidth={2} />
  </g>
);

const Carton: React.FC<{ x: number; y: number; w: number; h: number; k?: number }> = ({ x, y, w, h, k = 0 }) => (
  <g>
    <rect x={x} y={y - h} width={w} height={h} rx={4} fill={['#C99F6F', '#D3AC7E', '#BF9465'][k % 3]} />
    <rect x={x + w * 0.44} y={y - h} width={w * 0.12} height={h * 0.42} fill="#A97F52" opacity={0.6} /><rect x={x} y={y - h} width={w} height={6} fill="#A97F52" opacity={0.35} />
    <rect x={x + w * 0.08} y={y - h * 0.46} width={w * 0.3} height={h * 0.28} rx={3} fill="#F7F2E8" /><path d={`M${x + w * 0.12} ${y - h * 0.36} h${w * 0.2} M${x + w * 0.12} ${y - h * 0.27} h${w * 0.12}`} stroke="#8A8C93" strokeWidth={3} strokeLinecap="round" />
  </g>
);

export const ShopBack: React.FC<{ fx: Fx }> = ({ fx }) => {
  const o = fx('stockdoor');
  return (
    <g>
      <Room width={2900} />
      <rect x={-400} y={FLOOR - 640} width={3700} height={10} fill={P.floorLine} opacity={0.55} />
      {/* left: the stock room door, which swings in */}
      <rect x={108} y={FLOOR - 462} width={224} height={456} rx={6} fill="#CFC8BB" /><rect x={120} y={FLOOR - 450} width={200} height={444} fill="#5B564C" />
      <g opacity={o}><rect x={134} y={FLOOR - 300} width={172} height={10} fill="#8C8474" /><rect x={150} y={FLOOR - 372} width={60} height={72} fill="#A9804F" /><rect x={226} y={FLOOR - 356} width={66} height={56} fill="#B98F5F" /><rect x={146} y={FLOOR - 92} width={84} height={86} fill="#A9804F" /></g>
      <path d={`M120 ${FLOOR - 450} L${120 + 200 * (1 - 0.82 * o)} ${FLOOR - 450 + 26 * o} L${120 + 200 * (1 - 0.82 * o)} ${FLOOR - 6 - 18 * o} L120 ${FLOOR - 6} Z`} fill="#9AA3AE" stroke="#7C8590" strokeWidth={3} />
      {o < 0.5 ? <g opacity={1 - o * 2}><circle cx={220} cy={FLOOR - 340} r={32} fill={P.glass} stroke={P.inkSoft} strokeWidth={6} /><rect x={276} y={FLOOR - 250} width={22} height={70} rx={6} fill={P.steel} /></g> : null}
      <rect x={112} y={FLOOR - 556} width={216} height={76} rx={10} fill={P.ink} /><text x={220} y={FLOOR - 512} textAnchor="middle" fontFamily={FONT} fontWeight={740} fontSize={29} letterSpacing={2} fill={P.surface}>STOCK ROOM</text><text x={220} y={FLOOR - 490} textAnchor="middle" fontFamily={FONT} fontWeight={620} fontSize={17} fill={P.lime}>Staff only</text>
      <BrandPoster x={430} y={FLOOR - 580} w={156} />
      <Cubbies x={690} y={FLOOR - 556} width={552} rows={3} />
      <Rack x={1390} width={390} />
      {/* right: the trial rooms */}
      <TrialRooms x={1920} count={3} open={1} />
    </g>
  );
};
export const ShopTable: React.FC<{ fx: Fx; frame: number }> = ({ fx, frame }) => <FoldTable x={930} width={360} folding={fx('folding') > 0.5 ? frame * 0.16 : 0} />;

export const StockRoom: React.FC<{ fx: Fx }> = ({ fx }) => {
  const shirt = fx('shirt', 1), o = fx('stockdoor', 1);
  return (
    <g>
      <Room width={1900} wall="#E9E5DB" floor="#CFC9BC" />
      <BrandPoster x={800} y={FLOOR - 610} w={140} />
      {/* racking */}
      {[[60, 640]].map(([x, w]) => <g key={x}><rect x={x} y={FLOOR - 640} width={w} height={630} fill={P.ink} opacity={0.06} />{[0, 1, 2, 3].map((r) => { const y = FLOOR - 470 + r * 152; return <g key={r}>{[0, 1, 2, 3, 4].map((i) => <Carton key={i} x={x + 18 + i * 122} y={y} w={106} h={[92, 116, 78, 104, 88][(i + r * 2) % 5]} k={i + r} />)}<rect x={x - 4} y={y} width={w + 8} height={13} fill="#8A96A3" /></g>; })}{[x - 8, x + w - 8].map((px) => <rect key={px} x={px} y={FLOOR - 660} width={16} height={664} rx={4} fill="#6E7A86" />)}</g>)}
      <g><rect x={1300} y={FLOOR - 600} width={240} height={590} rx={6} fill="#CFC8BB" /><rect x={1314} y={FLOOR - 586} width={212} height={576} fill="#FBF6EA" /><path d={`M1526 ${FLOOR - 586} L${1526 - 212 * (1 - 0.8 * o)} ${FLOOR - 586 + 24 * o} L${1526 - 212 * (1 - 0.8 * o)} ${FLOOR - 10 - 16 * o} L1526 ${FLOOR - 10} Z`} fill="#9AA3AE" stroke="#7C8590" strokeWidth={3} /></g>
      {/* the carton everyone walks past */}
      <ellipse cx={1010} cy={FLOOR + 34} rx={150} ry={12} fill={P.ink} opacity={0.14} />
      <Carton x={890} y={FLOOR + 30} w={240} h={176} k={0} /><path d={`M890 ${FLOOR - 146} L920 ${FLOOR - 184} H1100 L1130 ${FLOOR - 146} Z`} fill="#DDB98C" /><path d={`M1000 ${FLOOR - 146} L1002 ${FLOOR - 184} H1020 L1022 ${FLOOR - 146} Z`} fill="#A97F52" opacity={0.5} />
      {shirt > 0.02 ? <g opacity={shirt}><FoldedShirt x={1010} y={FLOOR - 232} s={0.82} /></g> : null}
    </g>
  );
};

export const ExitWay: React.FC<{ fx: Fx; frame: number }> = ({ fx, frame }) => {
  const clear = fx('clear'), glow = 0.85 + 0.15 * Math.sin(frame / 9);
  return (
    <g>
      <Room width={1700} wall="#ECEDE7" floor="#D6D5CC" />
      <BrandPoster x={250} y={FLOOR - 590} w={150} />
      <rect x={596} y={FLOOR - 520} width={408} height={514} rx={6} fill="#B9BDB6" /><rect x={612} y={FLOOR - 504} width={184} height={498} fill="#DDE1DB" /><rect x={804} y={FLOOR - 504} width={184} height={498} fill="#DDE1DB" />
      {[628, 820].map((x) => <g key={x}><rect x={x} y={FLOOR - 270} width={152} height={18} rx={9} fill="#C2412B" /><rect x={x + 40} y={FLOOR - 452} width={72} height={110} rx={6} fill="#C9D6D3" stroke="#8D958F" strokeWidth={4} /></g>)}
      {/* sign */}
      <ellipse cx={800} cy={FLOOR - 584} rx={260} ry={100} fill="#4FC46F" opacity={0.18 * glow} /><rect x={664} y={FLOOR - 630} width={272} height={88} rx={10} fill="#1F8A46" />
      <g transform={`translate(712 ${FLOOR - 586})`} fill="none" stroke="#fff" strokeWidth={7} strokeLinecap="round" strokeLinejoin="round"><circle cx={6} cy={-24} r={6} fill="#fff" stroke="none" /><path d="M2 -12 L-6 6 L8 14 L4 30 M-6 6 L-20 20 M2 -10 L18 -4 M0 -8 L-14 -4" /></g>
      <text x={844} y={FLOOR - 571} textAnchor="middle" fontFamily={FONT} fontWeight={780} fontSize={44} letterSpacing={2} fill="#fff">EXIT</text>
      {/* extinguisher */}
      <rect x={1096} y={FLOOR - 470} width={86} height={58} rx={6} fill="#C2412B" /><text x={1139} y={FLOOR - 434} textAnchor="middle" fontFamily={FONT} fontWeight={740} fontSize={20} fill="#fff">FIRE</text><rect x={1118} y={FLOOR - 380} width={42} height={130} rx={18} fill="#D14A34" /><rect x={1130} y={FLOOR - 398} width={18} height={20} rx={4} fill={P.inkSoft} /><path d={`M1148 ${FLOOR - 390} q26 10 20 60`} stroke={P.inkSoft} strokeWidth={6} fill="none" strokeLinecap="round" /><rect x={1122} y={FLOOR - 330} width={34} height={36} rx={4} fill="#F7F2E8" />
      {/* cartons in the way; they slide off once the supervisor has them moved */}
      <g transform={`translate(${clear * 900} 0)`}><ellipse cx={800} cy={FLOOR + 36} rx={230} ry={13} fill={P.ink} opacity={0.14} /><Carton x={616} y={FLOOR + 32} w={196} h={160} k={0} /><Carton x={818} y={FLOOR + 32} w={176} h={140} k={1} /><Carton x={680} y={FLOOR - 128} w={180} h={136} k={2} /></g>
    </g>
  );
};
