import React from 'react';
import { C, FONT } from '../brand';
import { FLOOR } from '../illustrations/Fixtures';
import { P } from '../illustrations/palette';
import { Bottle, Pack } from './ShelfSets';

// The billing counter on a busy evening: the long counter on the shop floor, close-ups of what
// happens on it (packing, MRP, UPI, cash, bill, login, two bags), and the road outside.
// Close-ups are drawn on a 1920×1080 board.

type Fx = (name: string, start?: number) => number;
const RED = '#C2412B', GREEN = '#2F8F4E', WOOD = '#D8CDB9';
const T: React.FC<{ x: number; y: number; s: number; w?: number; a?: 'start' | 'middle' | 'end'; f?: string; ls?: number; children: React.ReactNode }> = ({ x, y, s, w = 760, a = 'start', f = P.ink, ls = -0.03, children }) => <text x={x} y={y} textAnchor={a} fontFamily={FONT} fontWeight={w} fontSize={s} letterSpacing={s * ls} fill={f}>{children}</text>;
const Tick: React.FC<{ x: number; y: number; r?: number; p: number; no?: boolean }> = ({ x, y, r = 44, p, no }) => (p > 0.01 ? <g transform={`translate(${x} ${y}) scale(${0.5 + 0.5 * Math.min(1, p)})`} opacity={Math.min(1, p * 2)}><circle r={r} fill={no ? RED : GREEN} /><path d={no ? `M${-r * 0.36} ${-r * 0.36} L${r * 0.36} ${r * 0.36} M${r * 0.36} ${-r * 0.36} L${-r * 0.36} ${r * 0.36}` : `M${-r * 0.42} 0 L${-r * 0.1} ${r * 0.34} L${r * 0.46} ${-r * 0.34}`} stroke="#fff" strokeWidth={r * 0.2} strokeLinecap="round" strokeLinejoin="round" fill="none" /></g> : null);

/** The store's paper bag, standing on (0,0). Every bag looks exactly the same. */
export const StoreBag: React.FC<{ w?: number; open?: number }> = ({ w = 120, open = 0 }) => {
  const h = w * 1.22, s = w / 120;
  return (
    <g><path d={`M${-w * 0.2} ${-h} q0 ${-34 * s} ${w * 0.2} ${-34 * s} t${w * 0.2} ${34 * s}`} stroke="#8C6A4F" strokeWidth={6 * s} fill="none" /><path d={`M${-w / 2} ${-h} H${w / 2} L${w / 2 + 4 * s} 0 H${-w / 2 - 4 * s} Z`} fill="#E3D3B5" stroke="rgba(21,23,28,0.16)" strokeWidth={2} /><path d={`M${w * 0.26} ${-h} H${w / 2} L${w / 2 + 4 * s} 0 H${w * 0.36} Z`} fill="#CDB98F" opacity={0.6} /><rect x={-w * 0.24} y={-h * 0.66} width={w * 0.42} height={w * 0.42} rx={w * 0.09} fill={P.ink} /><path d={`M${-w * 0.12} ${-h * 0.52} h${w * 0.18} l${w * 0.02} ${w * 0.16} h${-w * 0.22} Z`} fill="none" stroke={P.lime} strokeWidth={4 * s} strokeLinejoin="round" /><path d={`M${-w * 0.075} ${-h * 0.52} q${w * 0.045} ${-w * 0.1} ${w * 0.09} 0`} stroke={P.lime} strokeWidth={4 * s} fill="none" />{open > 0 ? <path d={`M${-w / 2} ${-h} L0 ${-h + 16 * s * open} L${w / 2} ${-h} Z`} fill="#8C7650" /> : null}</g>
  );
};

/** The long counter, drawn in front of whoever stands behind it (x 60..880). */
export const TillCounter: React.FC<{ fx: Fx; frame: number }> = ({ fx, frame }) => {
  const top = FLOOR - 250, a = fx('bagA'), b = fx('bagB'), box = fx('box'), scan = fx('scanon');
  return (
    <g><ellipse cx={470} cy={FLOOR + 6} rx={460} ry={14} fill={P.ink} opacity={0.12} />
      <rect x={60} y={top} width={820} height={250} rx={14} fill={P.surface} stroke={P.borderStrong} strokeWidth={3} /><rect x={46} y={top - 16} width={848} height={26} rx={9} fill="#E3E1DA" stroke={P.borderStrong} strokeWidth={2} /><rect x={92} y={top + 44} width={756} height={66} rx={12} fill={P.ink} /><rect x={114} y={top + 68} width={34} height={18} rx={6} fill={P.lime} /><text x={166} y={top + 88} fontFamily={FONT} fontWeight={700} fontSize={32} letterSpacing={-0.6} fill="#fff">Billing Counter</text>
      <g transform={`translate(180 ${top - 16})`}><rect x={-9} y={-60} width={18} height={60} fill={P.steel} /><rect x={-104} y={-186} width={208} height={134} rx={12} fill={P.ink} /><rect x={-92} y={-174} width={184} height={110} rx={6} fill="#2F3A4A" /><rect x={-78} y={-158} width={84} height={12} rx={4} fill={P.lime} />{[0, 1, 2].map((i) => <rect key={i} x={-78} y={-136 + i * 21} width={(140 - i * 26) * (scan > 0 ? 0.6 + 0.4 * Math.abs(Math.sin(frame / 7 + i)) : 1)} height={9} rx={4} fill="rgba(255,255,255,0.35)" />)}</g>
      {/* sound box, card machine */}
      <g transform={`translate(536 ${top - 16})`}><rect x={-34} y={-62} width={68} height={62} rx={14} fill="#23406E" /><circle cx={0} cy={-34} r={17} fill="#fff" opacity={0.9} /><circle cx={0} cy={-34} r={8} fill="#23406E" />{box > 0.01 && box < 0.99 ? [0, 1, 2].map((i) => <path key={i} d={`M${42 + i * 15} ${-56 - i * 7} q${12 + i * 4} ${22 + i * 7} 0 ${44 + i * 14}`} stroke={P.lime} strokeWidth={6} fill="none" strokeLinecap="round" opacity={Math.abs(Math.sin(frame / 5 - i))} />) : null}</g>
      {a > 0.01 ? <g transform={`translate(${800 + (1 - a) * 240} ${top - 16 - Math.sin(a * Math.PI) * 24})`} opacity={Math.min(1, a * 2)}><StoreBag w={86} /></g> : null}{b > 0.01 ? <g transform={`translate(706 ${top - 16})`} opacity={b}><StoreBag w={86} /></g> : null}
    </g>
  );
};

const Top: React.FC<{ y?: number }> = ({ y = 760 }) => <g><rect x={-400} y={-300} width={2800} height={1800} fill="#EFE8DB" /><rect x={-400} y={y} width={2800} height={900} fill={WOOD} /><rect x={-400} y={y} width={2800} height={14} fill="#BFB193" /></g>;

/** Heavy below, fragile above; five on the bill, five in the bag. */
export const PackingCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const heavy = fx('heavy'), light = fx('light'), n = fx('count') * 5, drop = (p: number) => -(1 - p) * 760;
  const item = (i: number, p: number, x: number, y: number, el: React.ReactNode) => (p > 0.01 ? <g key={i} transform={`translate(${x} ${y + drop(p)})`} opacity={Math.min(1, p * 2)}>{el}{n >= i + 0.6 ? <g><circle cy={-60} r={38} fill={P.ink} /><T x={0} y={-43} s={48} a="middle" f={P.lime}>{i + 1}</T></g> : null}</g> : null);
  const step = (p: number, i: number, k: number) => Math.max(0, Math.min(1, p * k - i));
  return (
    <g><Top y={900} /><ellipse cx={700} cy={932} rx={370} ry={22} fill={P.ink} opacity={0.16} />
      <path d="M520 204 q0 -140 180 -140 t180 140" stroke="#8C6A4F" strokeWidth={16} fill="none" /><path d="M360 200 H1040 L1064 930 H336 Z" fill="#E3D3B5" opacity={0.42} />
      {item(0, step(heavy, 0, 2), 500, 916, <g><rect x={-120} y={-230} width={240} height={230} rx={16} fill="#4B5D7C" /><rect x={-88} y={-170} width={176} height={76} rx={12} fill="#fff" /><T x={0} y={-120} s={33} a="middle">Detergent</T></g>)}
      {item(1, step(heavy, 1, 2), 760, 916, <Bottle s={0.92} />)}
      {item(2, step(light, 0, 3), 900, 916 - 4, <g transform="scale(.86)"><Pack kind={2} /></g>)}
      {item(3, step(light, 1, 3), 505, 676, <g><path d="M-104 -84 Q-104 -104 -84 -104 H84 Q104 -104 104 -84 L112 0 H-112 Z" fill="#C9CBD1" /><path d="M-112 0 H112" stroke="#9A9CA3" strokeWidth={8} />{[-72, -24, 24, 72].map((q) => <ellipse key={q} cx={q} cy={-104} rx={24} ry={28} fill="#F6E7D0" stroke="#E0C9A5" strokeWidth={3} />)}</g>)}
      {item(4, step(light, 2, 3), 770, 660, <g transform="scale(.8)"><path d="M-56 -170 H56 L44 -20 Q42 0 22 0 H-22 Q-42 0 -44 -20 Z" fill="#DCEBF1" stroke="#A9C3CF" strokeWidth={5} /><path d="M-30 -150 L-22 -30" stroke="#fff" strokeWidth={9} strokeLinecap="round" /></g>)}
      <path d="M360 200 H1040 L1064 930 H336 Z" fill="none" stroke="#C9B385" strokeWidth={10} strokeLinejoin="round" />
      <g transform="translate(1220 150)"><rect x={12} y={14} width={520} height={760} fill={P.ink} opacity={0.12} /><path d="M0 0 H520 V760 l-26 -20 -26 20 -26 -20 -26 20 -26 -20 -26 20 -26 -20 -26 20 -26 -20 -26 20 -26 -20 -26 20 -26 -20 -26 20 -26 -20 -26 20 -26 -20 -26 20 -26 -20 -26 20 Z" fill="#fff" /><T x={40} y={86} s={56}>Bill</T><T x={480} y={84} s={40} a="end" w={660} f={P.muted}>5 items</T><path d="M40 116 H480" stroke="#DADBD5" strokeWidth={4} />
        {['Detergent', 'Shampoo', 'Biscuit', 'Eggs', 'Glass'].map((t, i) => <g key={t}><T x={40} y={194 + i * 104} s={48} w={680}>{t}</T><Tick x={448} y={178 + i * 104} r={30} p={n - i - 0.3} /></g>)}</g>
    </g>
  );
};

export const MrpCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const ok = fx('ok'), no = fx('no'), st = fx('strike');
  return (
    <g><Top y={860} /><ellipse cx={560} cy={872} rx={330} ry={18} fill={P.ink} opacity={0.15} /><rect x={270} y={300} width={580} height={566} rx={40} fill="#7F9C8C" /><rect x={270} y={300} width={580} height={110} rx={40} fill="#5F7D6D" /><T x={560} y={376} s={64} a="middle" f="#fff">Soap</T>
      <rect x={320} y={450} width={480} height={360} rx={24} fill="#fff" /><T x={360} y={540} s={64}>MRP</T><T x={352} y={700} s={150} w={830} ls={-0.045}>₹<tspan dx={14}>49.50</tspan></T><T x={360} y={766} s={36} w={600} f={P.muted}>Incl. of all taxes</T>
      {ok > 0.01 ? <g transform={`translate(${1390} ${(1 - ok) * 60})`} opacity={ok}><rect x={-330} y={250} width={660} height={220} rx={40} fill={P.lime} /><T x={-280} y={412} s={132} w={830} ls={-0.045}>₹<tspan dx={12}>49.50</tspan></T><Tick x={250} y={360} r={50} p={ok} /></g> : null}
      {no > 0.01 ? <g transform={`translate(${1390} ${(1 - no) * 60})`} opacity={no}><rect x={-330} y={540} width={660} height={220} rx={40} fill="#fff" stroke="#E4DDD0" strokeWidth={5} /><T x={-280} y={702} s={132} w={830} ls={-0.045} f={st > 0.5 ? P.muted : P.ink}>₹<tspan dx={12}>50</tspan></T><Tick x={250} y={650} r={50} p={st} no /><path d={`M-300 ${668} L${-300 + 330 * st} ${668 - 22 * st}`} stroke={RED} strokeWidth={16} strokeLinecap="round" opacity={st > 0.01 ? 1 : 0} /></g> : null}
    </g>
  );
};

/** What the customer's phone says, and what the store's own screen says. */
export const UpiCU: React.FC<{ fx: Fx; frame: number }> = ({ fx, frame }) => {
  const pend = fx('pend'), ok = fx('okay');
  return (
    <g><Top y={880} />
      <g transform="translate(520 60)"><rect x={-232} y={12} width={480} height={940} rx={70} fill={P.ink} opacity={0.18} /><rect x={-240} y={0} width={480} height={940} rx={70} fill="#1B1D23" /><rect x={-218} y={22} width={436} height={896} rx={52} fill={ok > 0.5 ? '#E3F3E6' : pend > 0.5 ? '#FFF1D6' : '#EAF1FB'} /><rect x={-60} y={40} width={120} height={26} rx={13} fill="#0E1014" />
        <circle cy={300} r={108} fill={ok > 0.5 ? GREEN : pend > 0.5 ? '#D9962B' : '#3E6FC4'} />{pend > 0.5 && ok < 0.5 ? <path d="M0 244 V304 L38 332" stroke="#fff" strokeWidth={18} strokeLinecap="round" strokeLinejoin="round" fill="none" /> : <path d="M-46 302 L-12 336 L50 266" stroke="#fff" strokeWidth={20} strokeLinecap="round" strokeLinejoin="round" fill="none" />}
        <T x={0} y={520} s={104} a="middle" w={830}>₹640</T><T x={0} y={604} s={54} a="middle" w={740} f={ok > 0.5 ? GREEN : pend > 0.5 ? '#9A6412' : '#2B4E8F'}>{ok > 0.5 ? 'Paid' : pend > 0.5 ? 'Pending' : 'Paid'}</T><rect x={-150} y={690} width={300} height={18} rx={9} fill="#000" opacity={0.08} /><rect x={-150} y={730} width={210} height={18} rx={9} fill="#000" opacity={0.08} /></g>
      <g transform="translate(1310 190)"><rect x={-430} y={0} width={860} height={560} rx={34} fill="#23262D" /><rect x={-402} y={28} width={804} height={504} rx={16} fill={ok > 0.5 ? '#E3F3E6' : '#F8F9F6'} /><rect x={-402} y={28} width={804} height={92} rx={16} fill={P.ink} /><rect x={-370} y={54} width={40} height={40} rx={11} fill={P.lime} /><T x={-312} y={88} s={40} f="#fff" w={740}>Store screen</T>
        <T x={0} y={290} s={130} a="middle" w={830}>₹640</T>{ok > 0.5 ? <g><T x={34} y={410} s={64} a="middle" f={GREEN}>Received</T><Tick x={-170} y={390} r={38} p={ok} /></g> : <g><T x={0} y={398} s={56} a="middle" w={700} f={P.muted}>Confirmation</T>{[0, 1, 2].map((i) => <circle key={i} cx={-44 + i * 44} cy={456} r={12} fill={P.ink} opacity={0.2 + 0.7 * Math.max(0, Math.sin(frame / 7 - i * 0.9))} />)}</g>}
        <path d="M-70 560 h140 l24 130 h-188 Z" fill="#3A3D45" /></g>
      <g transform="translate(1700 884)"><rect x={-100} y={-170} width={200} height={170} rx={36} fill="#23406E" /><circle cy={-90} r={50} fill="#fff" opacity={0.92} /><circle cy={-90} r={24} fill="#23406E" />{ok > 0.3 ? [0, 1, 2].map((i) => <path key={i} d={`M${-124 - i * 30} ${-140 - i * 14} q${-24 - i * 6} ${50 + i * 14} 0 ${100 + i * 28}`} stroke={GREEN} strokeWidth={13} fill="none" strokeLinecap="round" opacity={0.3 + 0.7 * Math.abs(Math.sin(frame / 6 - i * 0.7))} />) : null}</g>
    </g>
  );
};

const Note: React.FC<{ x: number; y: number; v: number; c: string; d: string; r?: number; s?: number }> = ({ x, y, v, c, d, r = 0, s = 1 }) => <g transform={`translate(${x} ${y}) rotate(${r}) scale(${s})`}><rect x={-250} y={-112} width={500} height={236} rx={12} fill={P.ink} opacity={0.14} /><rect x={-256} y={-120} width={512} height={236} rx={12} fill={c} /><rect x={-238} y={-102} width={476} height={200} rx={8} fill="none" stroke={d} strokeWidth={4} opacity={0.6} /><circle cx={0} cy={-2} r={74} fill={d} opacity={0.28} /><T x={-216} y={-34} s={56} f={d} w={820}>₹{v}</T><T x={216} y={84} s={84} a="end" f={d} w={830}>{v}</T></g>;
/** Cash called out loud: what came in, the bill, what goes back. */
export const CashCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const give = fx('give'), bill = fx('bill'), back = fx('return');
  return (
    <g><rect x={-400} y={-300} width={2800} height={1800} fill={WOOD} />{[0, 1, 2, 3, 4, 5, 6].map((i) => <path key={i} d={`M-400 ${40 + i * 170} H2400`} stroke="#CBBFA7" strokeWidth={5} />)}
      <Note x={560 + (1 - give) * 1700} y={330} v={500} c="#B9BBA6" d="#55574A" r={-4} s={1.35} />
      {bill > 0.01 ? <g transform={`translate(1400 ${330 - (1 - bill) * 60}) rotate(3)`} opacity={bill}><rect x={-260} y={-150} width={540} height={310} fill={P.ink} opacity={0.12} /><rect x={-270} y={-160} width={540} height={310} fill="#fff" /><T x={-226} y={-78} s={54} w={660} f={P.muted}>Bill</T><T x={-232} y={86} s={150} w={830} ls={-0.045}>₹<tspan dx={12}>420</tspan></T></g> : null}
      {back > 0.01 ? <g transform={`translate(${(1 - back) * -900} 0)`} opacity={Math.min(1, back * 2)}><Note x={480} y={800} v={50} c="#8FC3CF" d="#1F5F70" r={3} s={1.02} /><Note x={960} y={810} v={20} c="#D6D98A" d="#666B1C" r={-2} s={0.98} /><Note x={1420} y={800} v={10} c="#C9A183" d="#6B442A" r={2} s={0.95} /></g> : null}
    </g>
  );
};

/** A bill with a number. `two` 0 → Nikhil's bill, 1 → Anjali's. */
export const BillCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const two = fx('two') > 0.5, num = fx('num'), it = fx('items'), rows = two ? [['Pink frock', '1', '899']] : [['White shirt', '1', '1,299'], ['Tie', '1', '399']];
  return (
    <g><rect x={-400} y={-300} width={2800} height={1800} fill={WOOD} />{[0, 1, 2, 3, 4, 5, 6].map((i) => <path key={i} d={`M-400 ${40 + i * 170} H2400`} stroke="#CBBFA7" strokeWidth={5} />)}
      <g transform="translate(560 40) rotate(-1.5)"><rect x={16} y={18} width={800} height={1100} fill={P.ink} opacity={0.14} /><rect width={800} height={1100} fill="#fff" /><rect x={56} y={56} width={64} height={64} rx={16} fill={P.ink} /><path d="M74 82 h28 l4 24 h-36 Z" stroke={P.lime} strokeWidth={5} fill="none" strokeLinejoin="round" /><T x={142} y={104} s={42} w={740}>Delhi School of Retail</T><path d="M56 156 H744" stroke="#DADBD5" strokeWidth={4} strokeDasharray="12 10" />
        <rect x={40} y={186} width={(two ? 520 : 520) * num} height={112} rx={18} fill={P.lime} /><T x={60} y={264} s={72} w={830}>Bill No. {two ? '2048' : '2047'}</T><T x={60} y={356} s={48} w={680}>{two ? 'Anjali' : 'Nikhil'}</T><T x={744} y={356} s={40} w={620} a="end" f={P.muted}>98xxx xx{two ? '316' : '721'}</T><path d="M56 400 H744" stroke="#DADBD5" strokeWidth={4} strokeDasharray="12 10" />
        {it > 0.01 ? <rect x={40} y={428} width={720 * it} height={rows.length * 104 + 10} rx={18} fill={P.lime} opacity={0.75} /> : null}{rows.map(([a, b, c], i) => <g key={a}><T x={60} y={500 + i * 104} s={54}>{a}</T><T x={500} y={500 + i * 104} s={50} w={680} a="middle">{b}</T><T x={740} y={500 + i * 104} s={50} w={700} a="end">₹{c}</T></g>)}
        <path d={`M56 ${680} H744`} stroke="#DADBD5" strokeWidth={4} strokeDasharray="12 10" /><T x={60} y={760} s={60} w={820}>Total</T><T x={740} y={760} s={66} w={830} a="end">₹{two ? '899' : '1,698'}</T>
        {Array.from({ length: 34 }, (_, i) => <rect key={i} x={120 + i * 16.5} y={830} width={[5, 9, 4, 11][(i * 7) % 4]} height={110} fill={P.ink} />)}</g>
    </g>
  );
};

/** Two things to look at before calling the supervisor: the bill and the product. */
export const ReturnCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const a = fx('t1'), b = fx('t2');
  return (
    <g><Top y={860} /><g transform="translate(560 170) rotate(-3)"><rect x={12} y={14} width={440} height={620} fill={P.ink} opacity={0.14} /><rect width={440} height={620} fill="#fff" /><T x={44} y={92} s={62}>Bill</T><path d="M44 124 H396 M44 440 H396" stroke="#DADBD5" strokeWidth={4} strokeDasharray="12 10" />{[0, 1, 2].map((i) => <path key={i} d={`M44 ${190 + i * 76} h${[220, 180, 240][i]} M330 ${190 + i * 76} h66`} stroke="#C9CBD1" strokeWidth={18} strokeLinecap="round" />)}<T x={44} y={520} s={54}>Total</T></g><Tick x={960} y={210} r={62} p={a} />
      <g transform="translate(1390 860)"><ellipse cy={6} rx={260} ry={18} fill={P.ink} opacity={0.15} /><path d="M-86 -560 L-230 -500 L-290 -330 L-196 -300 L-176 -360 V0 H176 V-360 L196 -300 L290 -330 L230 -500 L86 -560 Q0 -500 -86 -560 Z" fill="#5B7FB4" /><path d="M-86 -560 L0 -470 L86 -560 L60 -574 Q0 -530 -60 -574 Z" fill="#7C9BC8" /><path d="M0 -470 V0" stroke="#4A6A9A" strokeWidth={6} />{[-400, -290, -180, -70].map((y) => <circle key={y} cy={y} r={9} fill="#E9EFF7" />)}<path d="M150 -330 L210 -250" stroke="#C5A55A" strokeWidth={5} /><rect x={182} y={-262} width={76} height={110} rx={8} fill="#fff" stroke="#E4DDD0" strokeWidth={3} transform="rotate(8 220 -200)" /></g><Tick x={1640} y={300} r={62} p={b} />
    </g>
  );
};

export const LoginCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const lock = fx('lock'), who = fx('who');
  return (
    <g><Top y={880} /><rect x={860} y={780} width={200} height={110} fill="#3A3D45" /><rect x={760} y={880} width={400} height={24} rx={12} fill="#2B2F38" /><rect x={360} y={70} width={1200} height={730} rx={36} fill="#23262D" /><rect x={392} y={102} width={1136} height={666} rx={14} fill="#F8F9F6" /><rect x={392} y={102} width={1136} height={96} rx={14} fill={P.ink} /><rect x={426} y={130} width={42} height={42} rx={12} fill={P.lime} /><T x={490} y={166} s={42} f="#fff" w={740}>Billing · Login</T>
      <T x={470} y={300} s={40} w={640} f={P.muted}>User</T><rect x={470} y={320} width={620} height={110} rx={24} fill={who > 0.05 ? P.lime : '#fff'} stroke={who > 0.05 ? P.ink : '#D6D6CF'} strokeWidth={5} /><T x={508} y={396} s={62}>Neha</T><T x={470} y={510} s={40} w={640} f={P.muted}>Password</T><rect x={470} y={530} width={620} height={110} rx={24} fill="#fff" stroke="#D6D6CF" strokeWidth={5} />{Array.from({ length: 8 }, (_, i) => <circle key={i} cx={528 + i * 52} cy={585} r={14} fill={P.ink} />)}
      <g transform={`translate(1310 480) scale(${1 + 0.12 * Math.sin(lock * Math.PI)})`}><path d={`M-62 -50 V-110 Q-62 -178 0 -178 Q62 -178 62 -110 V${-50 - (1 - lock) * 50}`} stroke={P.ink} strokeWidth={26} fill="none" strokeLinecap="round" /><rect x={-108} y={-56} width={216} height={186} rx={34} fill={lock > 0.5 ? RED : P.ink} /><circle cy={24} r={22} fill="#fff" /><path d="M0 30 V74" stroke="#fff" strokeWidth={16} strokeLinecap="round" /></g>
    </g>
  );
};

/** Two bags that look exactly the same; later one of them is opened. */
export const BagsCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const take = fx('take'), open = fx('open'), frock = fx('frock') > 0.5;
  return (
    <g><Top y={880} /><g transform={`translate(${620 - (1 - 1) * 0} 890)`}><ellipse cy={4} rx={230} ry={16} fill={P.ink} opacity={take > 0.02 ? 0 : 0.16} /><g opacity={take > 0.98 ? 0 : 1} transform={`translate(${take * 1700} ${-Math.sin(Math.min(1, take) * Math.PI) * 120}) rotate(${take * 6})`}><StoreBag w={430} /></g></g>
      <g transform={`translate(${1290 - open * 330} 890)`}><ellipse cy={4} rx={230} ry={16} fill={P.ink} opacity={0.16} />
        {open > 0.02 ? <g transform={`translate(0 ${-430 - open * 250})`} opacity={Math.min(1, open * 1.6)}>{frock ? <g><path d="M-54 -96 Q0 -66 54 -96 L74 -10 L150 210 H-150 L-74 -10 Z" fill="#E79AB2" /><path d="M-74 -10 H74" stroke="#fff" strokeWidth={12} /><path d="M-54 -96 L-108 -40 L-78 -14 M54 -96 L108 -40 L78 -14" fill="none" stroke="#E79AB2" strokeWidth={34} strokeLinecap="round" />{[[-60, 90], [0, 120], [62, 84], [-30, 170], [40, 172]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={11} fill="#fff" opacity={0.85} />)}</g> : <g><path d="M-150 -90 H150 V230 H-150 Z" fill="#fff" stroke="#D6D6CF" strokeWidth={5} /><path d="M-70 -92 L0 -20 L70 -92 L46 -108 H-46 Z" fill="#F1F1EC" stroke="#D6D6CF" strokeWidth={5} strokeLinejoin="round" /><path d="M0 -20 V230" stroke="#E4E4DE" strokeWidth={5} /><path d="M-18 -26 H18 L12 6 L30 170 L0 204 L-30 170 L-12 6 Z" fill="#23406E" /><path d="M-24 60 L26 90 M-28 120 L30 152" stroke="#C5A55A" strokeWidth={9} /></g>}</g> : null}
        <StoreBag w={430} open={open} /></g>
    </g>
  );
};

/** The road outside the store on a busy evening. An auto waits at x≈1500; `go` drives it off. */
export const Road: React.FC<{ fx: Fx; frame: number }> = ({ fx, frame }) => {
  const noon = fx('noon') > 0.5, go = fx('go'), ax = 1520 + go * go * 1900, tw = (i: number) => 0.55 + 0.45 * Math.abs(Math.sin(i * 12.9));
  return (
    <g><defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={noon ? '#A9D3EA' : '#1E2748'} /><stop offset="0.62" stopColor={noon ? '#D6EAF3' : '#5A4A6E'} /><stop offset="1" stopColor={noon ? '#F6EFDF' : '#D98A5B'} /></linearGradient></defs><rect x={-1600} y={-600} width={6200} height={1400} fill="url(#dusk)" />
      {Array.from({ length: 26 }, (_, i) => { const w = 150 + ((i * 53) % 110), h = 260 + ((i * 97) % 330), x = -1500 + i * 225; return <g key={i}><rect x={x} y={FLOOR - 80 - h} width={w} height={h} fill={noon ? (i % 2 ? '#B9C7D3' : '#C9D4DD') : i % 2 ? '#232C4C' : '#2C355A'} />{Array.from({ length: Math.floor(h / 62) }, (_, r) => [0, 1, 2].map((c) => <rect key={`${r}${c}`} x={x + 22 + c * (w / 3.4)} y={FLOOR - 50 - h + r * 58} width={20} height={26} fill={noon ? '#8FA3B5' : '#FFD98A'} opacity={(i * 7 + r * 3 + c * 5) % 4 === 0 ? 0.12 : 0.8 * tw(i + r + c)} />))}</g>; })}
      {/* the store's lit front */}
      <rect x={-900} y={FLOOR - 640} width={1180} height={640} fill="#3A3D45" /><rect x={-860} y={FLOOR - 520} width={1100} height={510} fill="#FFF1CF" />{[-820, -560, 40].map((x, i) => <g key={x}><rect x={x} y={FLOOR - 470} width={200} height={440} fill="#F6E3B8" /><path d={`M${x + 60} ${FLOOR - 330} l40 -26 40 26 14 150 h-108 Z`} fill={['#C9785B', '#4B5D7C', '#7F9C8C'][i]} /></g>)}<rect x={-300} y={FLOOR - 500} width={290} height={490} fill="#FFF8E6" /><path d={`M-155 ${FLOOR - 500} V${FLOOR - 10}`} stroke="#3A3D45" strokeWidth={10} /><rect x={-900} y={FLOOR - 640} width={1180} height={104} fill={P.ink} /><rect x={-860} y={FLOOR - 616} width={56} height={56} rx={14} fill={P.lime} /><T x={-784} y={FLOOR - 570} s={52} f="#fff">Delhi School of Retail</T><path d={`M-300 ${FLOOR} L-420 ${FLOOR + 210} H140 L-10 ${FLOOR} Z`} fill="#FFE9B0" opacity={0.28} />
      <rect x={-1600} y={FLOOR - 14} width={6200} height={120} fill={noon ? '#CFC9BE' : '#8D8796'} /><rect x={-1600} y={FLOOR + 92} width={6200} height={18} fill={noon ? '#A9A295' : '#5F5B6B'} /><rect x={-1600} y={FLOOR + 110} width={6200} height={700} fill={noon ? '#6F6F78' : '#3B3A4A'} />{Array.from({ length: 24 }, (_, i) => <rect key={i} x={-1500 + i * 260} y={FLOOR + 250} width={130} height={14} fill="#D9D3C0" opacity={0.7} />)}
      {[-1100, 560, 2180, 3400].map((x) => <g key={x}><path d={`M${x} ${FLOOR + 6} V${FLOOR - 560} q0 -40 60 -40 h70`} stroke="#23262D" strokeWidth={14} fill="none" /><ellipse cx={x + 140} cy={FLOOR - 596} rx={46} ry={12} fill="#FFE9B0" /><path d={`M${x + 100} ${FLOOR - 590} L${x - 60} ${FLOOR + 60} H${x + 350} L${x + 180} ${FLOOR - 590} Z`} fill="#FFE9B0" opacity={0.13} /></g>)}
      {[0, 1, 2].map((i) => { const x = 4200 - ((frame * (17 + i * 4) + i * 1900) % 6000); return <g key={i} transform={`translate(${x} ${FLOOR + 200 + i * 6})`}><path d="M-190 0 V-66 Q-180 -84 -120 -90 L-80 -140 H70 L122 -88 Q190 -84 196 -56 V0 Z" fill={['#4B5D7C', '#8E2B1B', '#5F6B78'][i]} /><path d="M-66 -128 H-6 V-92 H-98 Z M8 -128 H62 L98 -92 H8 Z" fill="#BFD6E6" opacity={0.8} />{[-108, 112].map((q) => <circle key={q} cx={q} cy={0} r={32} fill="#15171C" />)}<circle cx={-186} cy={-46} r={12} fill="#FFF3C9" /><path d="M-190 -50 L-430 -90 V6 Z" fill="#FFF3C9" opacity={0.2} /></g>; })}
      {/* the auto */}
      <g opacity={noon ? 0 : 1} transform={`translate(${ax} ${FLOOR + 74 + (go > 0 && go < 1 ? 2 * Math.sin(frame) : 0)})`}><ellipse cy={8} rx={250} ry={14} fill="#000" opacity={0.25} /><path d="M-210 -40 V-250 Q-206 -330 -120 -336 H70 Q132 -334 160 -262 L206 -150 Q222 -120 222 -84 V-40 Z" fill="#2F7D4A" /><path d="M-216 -246 Q-206 -336 -118 -342 H72 Q136 -338 164 -262 L150 -250 H-216 Z" fill="#E8B93A" /><path d="M-176 -232 H-20 V-60 H-176 Z" fill="#1B2433" /><path d="M10 -232 H140 L184 -128 H10 Z" fill="#BFD6E6" opacity={0.75} /><path d="M-176 -110 H-24" stroke="#8E2B1B" strokeWidth={34} /><rect x={-214} y={-60} width={436} height={24} fill="#E8B93A" />{[-140, 160].map((q) => <g key={q}><circle cx={q} cy={-20} r={42} fill="#15171C" /><circle cx={q} cy={-20} r={17} fill="#9A9CA3" /></g>)}<circle cx={214} cy={-104} r={16} fill="#FFF3C9" /><path d="M220 -108 L460 -150 V-40 Z" fill="#FFF3C9" opacity={0.22} /><rect x={-220} y={-100} width={14} height={30} rx={4} fill="#E5533B" /></g>
    </g>
  );
};
void C;
