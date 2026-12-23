import React from 'react';
import { staticFile } from 'remotion';
import { FONT } from '../brand';
import { FLOOR } from '../illustrations/Fixtures';
import { P } from '../illustrations/palette';

// A first salary: the message, a worried sum in a diary, the slip line by line, where PF goes,
// the ESI hospital, and the course certificate. Close-ups are drawn on a 1920×1080 board.

type Fx = (name: string, start?: number) => number;
const RED = '#C2412B', GREEN = '#2F8F4E', BLUE = '#23406E', c01 = (v: number) => Math.max(0, Math.min(1, v));
const T: React.FC<{ x: number; y: number; s: number; w?: number; a?: 'start' | 'middle' | 'end'; f?: string; children: React.ReactNode }> = ({ x, y, s, w = 760, a = 'start', f = P.ink, children }) => <text x={x} y={y} textAnchor={a} fontFamily={FONT} fontWeight={w} fontSize={s} letterSpacing={s * -0.03} fill={f}>{children}</text>;
const Hand: React.FC<{ x: number; y: number; s: number; p: number; a?: 'start' | 'end'; f?: string; children: React.ReactNode }> = ({ x, y, s, p, a = 'start', f = BLUE, children }) => (p > 0.005 ? <text x={x} y={y} textAnchor={a} fontFamily="Caveat" fontWeight={700} fontSize={s} fill={f} style={{ clipPath: `inset(-40% ${(1 - c01(p)) * 104 - 4}% -40% -4%)` }}>{children}</text> : null);
const Desk: React.FC<{ c?: string; l?: string }> = ({ c = '#C8A67A', l = '#B9966A' }) => <g><rect x={-400} y={-300} width={2800} height={1800} fill={c} />{Array.from({ length: 12 }, (_, q) => <path key={q} d={`M-400 ${-240 + q * 150} Q700 ${-220 + q * 150 + (q % 3) * 12} 2400 ${-244 + q * 150}`} stroke={l} strokeWidth={4} fill="none" opacity={0.7} />)}</g>;

/** The diary at night: what he was told, what came, and the mistakes he blames. `clear` strikes them out. */
export const SumCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const rows: [string, string][] = [['Galat raasta', 'm1'], ['Expired packet', 'm2'], ['Galat bag', 'm3']], ring = fx('ring'), clear = fx('clear'), tot = fx('total', 1);
  return (
    <g><Desk /><g transform="rotate(-1.2 960 540)"><rect x={262} y={36} width={1420} height={1180} rx={22} fill={P.ink} opacity={0.18} /><rect x={240} y={14} width={1420} height={1180} rx={22} fill="#8A4B36" /><rect x={258} y={30} width={1384} height={1150} rx={12} fill="#FBF3DD" />
      {Array.from({ length: 13 }, (_, k) => <path key={k} d={`M290 ${150 + k * 84} H1610`} stroke="#E5D9BC" strokeWidth={3} />)}<path d="M400 30 V1180" stroke="#E3B9A8" strokeWidth={4} />
      <Hand x={1500} y={222} s={104} a="end" p={fx('told', 1)}>18,000</Hand><Hand x={1500} y={332} s={104} a="end" p={fx('came', 1)}>− 16,665</Hand><path d="M1090 372 H1530" stroke={BLUE} strokeWidth={7} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - c01(tot * 3)} />
      <Hand x={1510} y={512} s={150} a="end" p={tot}>1,335</Hand>{ring > 0.01 ? <ellipse cx={1390} cy={468} rx={190} ry={86} fill="none" stroke={RED} strokeWidth={10} strokeLinecap="round" transform="rotate(-4 1390 468)" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - ring} opacity={1 - c01(clear * 2)} /> : null}
      {rows.map(([t, k], i) => { const y = 602 + i * 126, p = fx(k, 0), s = c01(clear * 3 - i); return <g key={k}><Hand x={448} y={y} s={104} p={p} f={s > 0.5 ? '#9A9384' : BLUE}>{t}</Hand>{s > 0.01 ? <path d={`M436 ${y - 26} q${t.length * 18} -16 ${t.length * 41} 2`} stroke={GREEN} strokeWidth={11} fill="none" strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - s} /> : null}</g>; })}
    </g></g>
  );
};

/** What he was told, and what the phone says. */
export const SalaryMsgCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const told = fx('told'), msg = fx('msg');
  return (
    <g><rect x={-400} y={-300} width={2800} height={1800} fill="#E9E3D6" /><rect x={-400} y={930} width={2800} height={600} fill="#D8CDB9" /><rect x={-400} y={926} width={2800} height={8} fill="#BDB29C" />
      <g opacity={c01(told * 1.6)} transform={`translate(0 ${(1 - told) * 50})`}><rect x={250} y={350} width={600} height={300} rx={46} fill="#fff" /><T x={300} y={436} s={46} w={660} f={P.muted}>Bataai gayi salary</T><T x={296} y={580} s={138} w={820}>₹18,000</T></g>
      <path d="M1010 900 Q1010 820 1070 800 H1540 Q1640 820 1640 930 L1650 1300 H1060 Q1010 1100 1010 900 Z" fill="#8A5539" />
      <rect x={1056} y={92} width={496} height={950} rx={72} fill="#1B1D23" /><rect x={1078} y={114} width={452} height={906} rx={54} fill="#DCE4EC" /><rect x={1234} y={132} width={140} height={28} rx={14} fill="#0E1014" /><T x={1304} y={312} s={104} a="middle" w={640} f="#3A4862">8:10</T>
      <g opacity={c01(msg * 1.6)} transform={`translate(0 ${(1 - msg) * -70})`}><rect x={1098} y={392} width={412} height={270} rx={34} fill="#fff" /><rect x={1122} y={418} width={48} height={48} rx={14} fill={GREEN} /><T x={1146} y={455} s={34} a="middle" f="#fff">₹</T><T x={1186} y={454} s={32} w={680}>Salary credited</T><T x={1122} y={586} s={98} w={820}>₹16,665</T><T x={1122} y={634} s={26} w={600} f={P.muted}>Aapke account mein</T></g>
      {[640, 724, 808, 892].map((y, i) => <rect key={y} x={1516 - (i === 0 ? 0 : 6)} y={y} width={118} height={70} rx={35} fill={P.skin[1]} stroke="#8A5539" strokeWidth={4} />)}<path d="M1004 1000 Q960 900 1000 800 Q1026 720 1058 716 Q1096 716 1092 764 L1078 1010 Z" fill={P.skin[1]} stroke="#8A5539" strokeWidth={4} />
    </g>
  );
};

/** The salary slip, one line at a time. */
export const SlipCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const Row: React.FC<{ y: number; k: string; a: string; b: string; big?: boolean; red?: boolean; note?: string; nk?: string }> = ({ y, k, a, b, big, red, note, nk }) => { const v = fx(k), n = nk ? fx(nk) : 0; return <g><rect x={850} y={y - 74} width={860 * v} height={note ? 150 : 108} rx={20} fill={P.lime} opacity={0.85} /><T x={884} y={y} s={big ? 70 : 58} w={big ? 830 : 740}>{a}</T><T x={1680} y={y} s={big ? 78 : 62} w={820} a="end" f={red ? RED : P.ink}>{b}</T>{note ? <T x={884} y={y + 50} s={34} w={640} f={n > 0.5 ? P.ink : P.muted}>{note}</T> : null}</g>; };
  return (
    <g><Desk c="#D8CDB9" l="#CBBFA7" /><g transform="rotate(0.6 1280 560)"><rect x={828} y={46} width={932} height={1030} rx={10} fill={P.ink} opacity={0.14} /><rect x={812} y={30} width={932} height={1030} rx={10} fill="#fff" />
      <image href={staticFile('brand/logo.png')} x={852} y={64} width={84} height={84} /><T x={956} y={122} s={44}>Salary slip</T><T x={1680} y={122} s={34} w={640} a="end" f={P.muted}>Rohit · Store Associate</T><path d="M852 172 H1704" stroke="#DADBD5" strokeWidth={4} />
      <Row y={276} k="gross" a="Gross" b="₹18,000" big /><T x={884} y={386} s={34} w={680} f={P.muted}>Katauti</T><path d="M1010 376 H1704" stroke="#E6E7E1" strokeWidth={3} />
      <Row y={480} k="pf" a="PF" b="− ₹1,200" red note="Basic 10,000 ka 12%" nk="pfn" /><Row y={650} k="esi" a="ESI" b="− ₹135" red note="Gross 18,000 ka 0.75%" nk="esin" /><path d="M852 764 H1704" stroke={P.ink} strokeWidth={5} />
      <Row y={870} k="net" a="In hand" b="₹16,665" big /></g>
    </g>
  );
};

/** PF: two people filling one jar, and the jar is his. */
export const JarCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const a = fx('mine'), b = fx('company'), lv = 0.24 * a + 0.24 * b, name = fx('name'), H = 520;
  const Side: React.FC<{ x: number; p: number; t: string; dir: number }> = ({ x, p, t, dir }) => <g opacity={c01(p * 2)}><rect x={x - 190} y={330} width={380} height={210} rx={44} fill="#fff" /><T x={x} y={408} s={48} w={660} a="middle" f={P.muted}>{t}</T><T x={x} y={504} s={92} w={830} a="middle">12%</T>{[0, 1, 2].map((i) => { const q = c01(p * 1.6 - i * 0.2), cx = x + dir * (210 + 330 * q), cy = 420 - Math.sin(q * Math.PI) * 190 + q * 60; return q > 0.02 && q < 0.98 ? <g key={i} transform={`translate(${cx} ${cy})`}><circle r={34} fill="#D9A441" /><T x={0} y={14} s={38} a="middle" f="#7A5310">₹</T></g> : null; })}</g>;
  return (
    <g><rect x={-400} y={-300} width={2800} height={1800} fill="#F1ECE1" /><rect x={-400} y={940} width={2800} height={600} fill="#D8CDB9" /><Side x={360} p={a} t="Aap" dir={1} /><Side x={1560} p={b} t="Company" dir={-1} />
      <ellipse cx={960} cy={952} rx={280} ry={20} fill={P.ink} opacity={0.14} /><clipPath id="jar"><path d="M730 440 Q700 460 700 520 V890 Q700 950 760 950 H1160 Q1220 950 1220 890 V520 Q1220 460 1190 440 Z" /></clipPath><g clipPath="url(#jar)"><rect x={690} y={420} width={540} height={540} fill="#DCE9EE" /><rect x={690} y={950 - H * (0.12 + lv)} width={540} height={600} fill="#E3B24F" />{Array.from({ length: 26 }, (_, i) => { const y = 930 - Math.floor(i / 7) * 62, on = 950 - H * (0.12 + lv) < y - 10; return on ? <circle key={i} cx={736 + (i % 7) * 76 + (Math.floor(i / 7) % 2) * 26} cy={y} r={32} fill="#D9A441" stroke="#B98527" strokeWidth={4} /> : null; })}</g>
      <path d="M730 440 Q700 460 700 520 V890 Q700 950 760 950 H1160 Q1220 950 1220 890 V520 Q1220 460 1190 440 Z" fill="none" stroke="#9FB6BF" strokeWidth={10} /><rect x={722} y={392} width={476} height={56} rx={16} fill="#9FB6BF" /><rect x={770} y={600} width={380} height={170} rx={20} fill="#FFFDF7" /><T x={960} y={680} s={72} a="middle" w={830}>PF</T><g opacity={name}><T x={960} y={742} s={46} a="middle" w={680}>Aapki bachat</T></g>
    </g>
  );
};

/** The front of an ESI hospital, wide enough for two people to walk in. */
export const Hospital: React.FC<{ fx: Fx }> = ({ fx }) => {
  const o = fx('hdoor'), X = 420, W = 1260, dx = 900, dw = 300;
  return (
    <g><rect x={-900} y={-500} width={3800} height={FLOOR + 500} fill="#DCEBF1" />{[-620, -260, 1840, 2200].map((x, i) => <rect key={x} x={x} y={FLOOR - 520 - (i % 2) * 120} width={280} height={700} fill={i % 2 ? '#C6D3DB' : '#CFDAE1'} />)}
      <rect x={X} y={FLOOR - 660} width={W} height={660} fill="#FBF8F1" /><rect x={X} y={FLOOR - 660} width={W} height={30} fill={GREEN} />{[0, 1, 2, 3, 4, 5].map((i) => { const x = X + 60 + i * 200; return <rect key={i} x={x} y={FLOOR - 460} width={130} height={110} rx={6} fill="#BFD6E0" stroke="#A9BFC9" strokeWidth={5} opacity={x > dx - 160 && x < dx + dw + 10 ? 0 : 1} />; })}{[0, 1, 4, 5].map((i) => <rect key={i} x={X + 60 + i * 200} y={FLOOR - 270} width={130} height={130} rx={6} fill="#BFD6E0" stroke="#A9BFC9" strokeWidth={5} />)}
      <rect x={dx - 170} y={FLOOR - 610} width={dw + 340} height={112} rx={18} fill={GREEN} /><path d={`M${dx - 104} ${FLOOR - 586} v64 M${dx - 136} ${FLOOR - 554} h64`} stroke="#fff" strokeWidth={20} strokeLinecap="round" /><T x={dx - 40} y={FLOOR - 530} s={70} w={800} f="#fff">ESI Hospital</T>
      <rect x={dx - 60} y={FLOOR - 440} width={dw + 120} height={22} rx={6} fill="#8A96A3" /><rect x={dx} y={FLOOR - 414} width={dw} height={414} fill="#FFF6DE" />{[0, 1].map((i) => { const w = dw / 2, x = i ? dx + w + o * (w - 20) : dx - o * (w - 20); return <g key={i}><rect x={x} y={FLOOR - 414} width={w} height={414} fill="#DCE9EE" opacity={0.86} stroke="#8A96A3" strokeWidth={7} /><path d={`M${x + 34} ${FLOOR - 390} l34 0 l-26 170 l-30 0 Z`} fill="#fff" opacity={0.6} /></g>; })}
      <rect x={-900} y={FLOOR - 8} width={3800} height={900} fill="#D9D3C6" /><rect x={-900} y={FLOOR - 8} width={3800} height={12} fill="#BDB5A6" /><path d={`M${dx - 40} ${FLOOR + 4} H${dx + dw + 40} L${dx + dw + 150} ${FLOOR + 260} H${dx - 150} Z`} fill="#E6E1D5" />
      {[X + 60, X + W - 120].map((x) => <g key={x}>{[[-30, -110, -22], [0, -146, 0], [32, -106, 24]].map(([a, b, r], i) => <path key={i} transform={`translate(${x + 30 + a} ${FLOOR + b}) rotate(${r})`} d="M0 56 C-30 20 -24 -26 0 -50 C24 -26 30 20 0 56 Z" fill={i === 1 ? '#8FA89A' : '#6E8B7A'} />)}<path d={`M${x - 10} ${FLOOR - 66} h80 l-10 76 h-60 Z`} fill="#C9785B" /></g>)}
    </g>
  );
};

/** The end of the course. The name is the viewer's. */
export const CertCU: React.FC<{ fx: Fx }> = ({ fx }) => {
  const s = fx('seal'), n = fx('line');
  return (
    <g><Desk /><g transform="rotate(-1 960 540)"><rect x={262} y={104} width={1430} height={900} rx={16} fill={P.ink} opacity={0.2} /><rect x={240} y={82} width={1430} height={900} rx={16} fill="#FFFEFA" /><rect x={272} y={114} width={1366} height={836} rx={8} fill="none" stroke={P.ink} strokeWidth={5} /><rect x={272} y={114} width={1366} height={26} fill={P.lime} />
      <rect x={890} y={176} width={130} height={130} rx={32} fill={P.ink} /><image href={staticFile('brand/logo.png')} x={904} y={190} width={102} height={102} /><T x={955} y={384} s={50} w={680} a="middle" f={P.muted}>Certificate</T><T x={955} y={488} s={92} w={830} a="middle">Your First Week in a Store</T>
      <path d="M560 668 H1350" stroke="#CFC8B8" strokeWidth={5} strokeDasharray="2 14" strokeLinecap="round" />{n > 0.005 ? <text x={955} y={650} textAnchor="middle" fontFamily="Caveat" fontWeight={700} fontSize={112} fill={BLUE} style={{ clipPath: `inset(-40% ${(1 - n) * 104 - 4}% -40% -4%)` }}>Aapka naam</text> : null}
      <T x={400} y={860} s={42} w={680}>Delhi School of Retail</T>
      {s > 0.01 ? <g transform={`translate(1420 800) rotate(-10) scale(${1 + (1 - c01(s)) * 1.1})`} opacity={c01(s * 2)}><circle r={116} fill="none" stroke={GREEN} strokeWidth={11} /><circle r={94} fill="none" stroke={GREEN} strokeWidth={4} /><path d="M-40 -22 L-10 8 L44 -46" stroke={GREEN} strokeWidth={15} strokeLinecap="round" strokeLinejoin="round" fill="none" /><T x={0} y={50} s={27} a="middle" w={820} f={GREEN}>COMPLETE</T></g> : null}
    </g></g>
  );
};
