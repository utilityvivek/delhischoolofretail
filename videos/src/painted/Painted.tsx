import React from 'react';
import { AbsoluteFill, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { blinkAt, ease, lipsAt, smooth, speaking } from '../illustrations/alive';
import type { Lesson } from '../types';

// A test of a painted look: slimmer people, angular faces, big eyes, brushed hair, hard-edged shadows and paint texture.
// Everything is drawn here, so it can talk, blink, look and breathe like the other characters.

const hex = (s: string) => [1, 3, 5].map((i) => parseInt(s.slice(i, i + 2), 16));
const mix = (a: string, b: string, t: number) => { const p = hex(a), q = hex(b); return '#' + p.map((c, i) => Math.round(c + (q[i] - c) * t).toString(16).padStart(2, '0')).join(''); };
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const S: React.FC<{ d: string; f?: string; o?: number; s?: string; w?: number }> = ({ d, f = 'none', o = 1, s, w = 3 }) => <path d={d} fill={f} opacity={o} stroke={s} strokeWidth={s ? w : 0} strokeLinecap="round" strokeLinejoin="round" />;

export type Face = { open: number; wide: number; talk: boolean; blink: number; gx: number; gy: number; brow: number; worry: number; smile: number; turn: number; tilt: number; breath: number; sway: number };
const LIME = '#B9E33A', INK = '#1C1B20';

// ---------- eyes: a white, a big dark iris that looks around, a heavy lid
const Eye: React.FC<{ x: number; y: number; rx: number; ry: number; f: Face; k: number; skin: string; lash?: boolean; id: string }> = ({ x, y, rx, ry, f, k, skin, lash, id }) => {
  const shut = f.blink, top = lerp(-ry * 0.84, ry * 0.72, shut) + f.worry * 1.5 - Math.max(0, f.brow) * ry * 0.14, ix = f.gx * rx * 0.4, iy = f.gy * ry * 0.36, lid = `M${-rx - 3} ${ry * 0.12 + shut * ry * 0.5} C${-rx * 0.72} ${top - ry * 0.28} ${rx * 0.5} ${top - ry * 0.34} ${rx + 3} ${-ry * 0.1 + shut * ry * 0.6}`;
  return (
    <g transform={`translate(${x} ${y})`}>
      <clipPath id={id}><path d={`${lid} C${rx * 0.8} ${ry * 0.98} ${-rx * 0.62} ${ry * 1.08} ${-rx - 3} ${ry * 0.12 + shut * ry * 0.5} Z`} /></clipPath>
      <S d={`M${-rx - 8} ${ry * 0.05} C${-rx * 0.8} ${-ry * 1.75} ${rx * 0.7} ${-ry * 1.8} ${rx + 8} ${-ry * 0.1} C${rx} ${ry * 1.5} ${-rx} ${ry * 1.5} ${-rx - 8} ${ry * 0.05} Z`} f={mix(skin, '#5A1F12', 0.24)} o={0.35} />
      <g clipPath={`url(#${id})`}><rect x={-rx - 6} y={-ry - 6} width={rx * 2 + 12} height={ry * 2 + 14} fill="#FBF6EA" /><ellipse cx={ix} cy={iy} rx={rx * 0.62} ry={ry * 0.74} fill="#2A1710" /><ellipse cx={ix + 1} cy={iy + ry * 0.2} rx={rx * 0.42} ry={ry * 0.42} fill="#5B3421" opacity={0.75} /><ellipse cx={ix} cy={iy} rx={rx * 0.3} ry={ry * 0.37} fill="#0F0807" /><circle cx={ix + rx * 0.2} cy={iy - ry * 0.3} r={rx * 0.16} fill="#fff" /><path d={`M${-rx - 6} ${-ry - 8} H${rx + 6} V${top + ry * 0.24} Q0 ${top + ry * 0.02} ${-rx - 6} ${top + ry * 0.4} Z`} fill="#6E4A3A" opacity={0.28} /></g>
      <S d={lid} s={INK} w={lash ? 7.5 : 6} />{lash ? <S d={`M${k * rx * 0.94} ${-ry * 0.14 + shut * ry * 0.6} l${k * 12} -9 M${k * rx * 0.7} ${-ry * 0.52 + shut * ry * 0.8} l${k * 10} -11`} s={INK} w={4.5} /> : null}
      <S d={`M${-rx * 0.7} ${ry * 1.02} Q0 ${ry * 1.26} ${rx * 0.74} ${ry * 0.92}`} s={mix(skin, '#4A1A10', 0.45)} w={2.6} o={0.7} />
    </g>
  );
};
const Mouth: React.FC<{ f: Face; skin: string; lip: string; w: number }> = ({ f, skin, lip, w }) => {
  const o = f.talk ? f.open : 0, hw = w * (1 + 0.16 * f.wide + 0.14 * f.smile + 0.05 * o), c = 9 * f.smile - 7 * f.worry, dk = mix(skin, '#3A120C', 0.6);
  if (o < 0.08) return <g><S d={`M${-hw} ${-c * 0.5} Q${-hw * 0.2} ${c * 0.9 + 1} ${hw} ${-c * 0.7}`} s={dk} w={5} /><S d={`M${-hw * 0.72} ${2 + c * 0.2} Q0 ${17 + c * 0.7} ${hw * 0.7} ${1 + c * 0.1} Q0 ${7 + c * 0.8} ${-hw * 0.72} ${2 + c * 0.2} Z`} f={lip} o={0.85} /><S d={`M${-hw * 0.62} ${-3 + c * 0.1} Q${-hw * 0.2} ${-10 + c * 0.3} 0 ${-6 + c * 0.5} Q${hw * 0.2} ${-10 + c * 0.3} ${hw * 0.6} ${-4 + c * 0.1} Q0 ${2 + c * 0.7} ${-hw * 0.62} ${-3 + c * 0.1} Z`} f={mix(lip, '#3A120C', 0.25)} o={0.8} /><S d={`M${-hw * 0.4} 25 Q0 31 ${hw * 0.42} 24`} s={mix(skin, '#4A1A10', 0.4)} w={3} o={0.6} /></g>;
  const d = 9 + 31 * o * (1 - 0.25 * Math.max(0, f.wide)), id = `m${lip.slice(1)}${w}`;
  const inn = `M${-hw} ${-c * 0.5} Q${-hw * 0.3} ${-9 + c * 0.2} 0 ${-6 + c * 0.2} Q${hw * 0.3} ${-10 + c * 0.2} ${hw} ${-c * 0.6} Q${hw * 0.78} ${d} 0 ${d + 3} Q${-hw * 0.8} ${d} ${-hw} ${-c * 0.5} Z`;
  return <g><clipPath id={id}><path d={inn} /></clipPath><S d={inn} f="#3B1512" s={lip} w={8} /><g clipPath={`url(#${id})`}><path d={`M${-hw} -14 H${hw} V${3 + 5 * o} Q0 ${8 + 5 * o} ${-hw} ${3 + 5 * o} Z`} fill="#F7F1E4" /><ellipse cx={3} cy={d + 5} rx={hw * 0.62} ry={d * 0.36} fill="#C4574A" /></g><S d={`M${-hw * 0.4} ${d + 17} Q0 ${d + 23} ${hw * 0.42} ${d + 16}`} s={mix(skin, '#4A1A10', 0.4)} w={3} o={0.6} /></g>;
};
const Badge: React.FC<{ name: string; x: number; y: number }> = ({ name, x, y }) => <g transform={`translate(${x} ${y}) rotate(-2)`}><path d="M-7 -22 h14 v20 h-14 Z" fill="#8D8F92" /><path d="M-44 0 L42 -3 L46 104 L-41 108 Z" fill="#EFE9DB" /><path d="M-44 0 L42 -3 L43 15 L-43 18 Z" fill={LIME} /><path d="M20 14 L43 14 L46 104 L30 105 Z" fill="#CFC7B4" opacity={0.55} /><image href={staticFile('brand/logo.png')} x={-23} y={24} width={46} height={46} /><text x={0} y={95} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={760} fontSize={21} fill={INK}>{name}</text></g>;

// ---------- Rohit
export const PaintedRohit: React.FC<{ f: Face }> = ({ f }) => {
  const sk = '#A86B47', sh = '#7F4A30', hi = '#C98A60', hr = '#231814', h1 = '#3C2A21', h2 = '#523B2E', cl = '#2A2D34', cs = '#17191E', ch = '#3F444E', t = f.turn * 13, up = -2.4 * f.breath;
  const hand = (x: number, y: number, r: number, flip = 1) => <g transform={`translate(${x} ${y}) rotate(${r}) scale(${flip} 1)`}><S d="M-34 -30 C-10 -44 22 -40 40 -28 L48 26 C24 40 -14 40 -36 28 Z" f={sk} />{[[30, -26, 78, -30], [36, -8, 90, -8], [36, 10, 86, 15], [28, 26, 70, 36]].map(([a, b, c, d], i) => <g key={i}><path d={`M${a} ${b} L${c} ${d}`} stroke={sh} strokeWidth={25} strokeLinecap="round" /><path d={`M${a} ${b - 1.5} L${c - 1} ${d - 2}`} stroke={sk} strokeWidth={20} strokeLinecap="round" /><path d={`M${c - 8} ${d - 5} l9 0.500`} stroke={hi} strokeWidth={8} strokeLinecap="round" opacity={0.8} /></g>)}<S d="M-10 -32 C6 -58 34 -62 46 -54 C38 -42 24 -34 16 -24 Z" f={sk} s={sh} w={3} /></g>;
  return (
    <g>
      {/* body */}
      <g transform={`translate(0 ${up})`}>
        <S d="M-46 150 L-58 252 C-20 288 28 288 62 250 L48 150 Z" f={sk} /><S d="M-47 158 C-20 206 26 206 49 156 L56 214 C20 250 -24 236 -53 206 Z" f={sh} />
        <S d="M-62 232 C-120 250 -196 262 -230 322 C-262 384 -276 520 -280 700 L284 700 C280 520 268 388 236 324 C204 262 126 250 64 230 C40 262 -34 268 -62 232 Z" f={cl} />
        <S d="M96 244 C170 262 220 292 240 344 C268 420 280 540 284 700 L170 700 C196 560 190 400 96 244 Z" f={cs} o={0.75} /><S d="M-196 288 C-172 330 -168 400 -178 470 L-206 470 C-222 400 -216 330 -196 288 Z" f={cs} o={0.65} /><S d="M-150 268 C-120 262 -92 256 -70 246 L-84 268 C-108 282 -130 284 -150 268 Z" f={ch} o={0.8} />
        <S d="M-64 226 L-90 252 L-40 326 L4 288 Z" f={ch} /><S d="M66 224 L94 250 L52 326 L4 288 Z" f="#343942" /><S d="M-86 254 L-41 318 L-3 288" s={LIME} w={5} /><S d="M90 252 L52 318 L10 289" s={LIME} w={5} />
        <S d="M-12 300 L18 300 L22 420 L-12 420 Z" f={cs} /><circle cx={4} cy={336} r={5.5} fill="#8D8F92" /><circle cx={6} cy={382} r={5.5} fill="#8D8F92" />
        <S d="M-70 240 C-60 330 -34 396 -2 440 L10 432 C-20 384 -44 316 -52 242 Z" f={LIME} /><S d="M72 238 C64 326 44 392 14 440 L2 432 C28 384 48 316 54 240 Z" f={mix(LIME, '#3A4A10', 0.24)} /><Badge name="Rohit" x={7} y={452} />
        {/* folded arms */}
        <S d="M-232 330 C-262 380 -280 450 -276 520 L-176 520 C-170 450 -178 390 -194 340 Z" f={cl} /><S d="M-276 500 C-240 512 -206 512 -174 502 L-173 522 C-206 534 -244 534 -277 521 Z" f={LIME} o={0.9} />
        <S d="M238 334 C268 384 288 450 286 520 L186 522 C184 456 190 398 202 346 Z" f={cs} /><S d="M186 504 C220 514 252 512 286 502 L286 522 C252 534 218 534 186 524 Z" f={mix(LIME, '#3A4A10', 0.2)} o={0.9} />
        <S d="M-270 526 C-282 566 -266 606 -232 612 C-130 616 -20 604 70 584 L40 556 C-20 552 -110 540 -178 518 Z" f={sh} />
        <S d="M280 528 C294 572 276 616 240 620 C130 622 10 598 -112 556 L-98 486 C0 520 110 526 188 522 Z" f={sk} /><S d="M280 528 C294 572 276 616 240 620 C130 622 40 606 -40 582 C70 600 190 596 262 560 Z" f={sh} o={0.8} />
        <S d="M-60 500 C30 524 110 532 186 530 L188 540 C100 544 20 532 -62 514 Z" f={hi} o={0.55} />{hand(-128, 520, 186 + 1.2 * f.breath, 1)}
        <g transform="translate(-52 526) rotate(9)"><path d="M-13 -36 L14 -36 L15 34 L-14 34 Z" fill="#1F1B1B" /><circle r={21} fill="#EFE9DB" stroke="#C99A3C" strokeWidth={6} /><path d="M0 0 V-11 M0 0 L8 4" stroke={INK} strokeWidth={3.5} strokeLinecap="round" /></g>
      </g>
      {/* head */}
      <g transform={`translate(${t * 0.5} ${up * 1.1}) rotate(${f.tilt} 0 170)`}>
        <S d={`M${-88 - t * 0.2} -22 C-122 -44 -136 -8 -120 26 C-112 48 -98 52 -86 40 Z`} f={sk} /><S d="M-92 -12 C-112 -22 -118 2 -108 20 M-94 8 C-104 6 -104 20 -96 28" s={sh} w={5} /><S d={`M${88 - t * 0.2} -22 C120 -44 134 -10 118 26 C110 46 98 50 86 40 Z`} f={sh} /><S d="M94 -10 C110 -18 114 2 106 18" s="#5E3321" w={5} />
        <S d={`M-94 -80 C-99 -24 -97 34 -86 76 C-78 112 -56 142 ${-30 + t * 0.3} 164 Q${2 + t * 0.4} 176 ${34 + t * 0.3} 162 C60 138 80 108 87 72 C97 30 99 -26 94 -80 L70 -150 L-70 -150 Z`} f={sk} />
        <S d={`M94 -80 C99 -26 97 30 87 72 C80 108 60 138 ${34 + t * 0.3} 162 C50 130 ${54 + t * 0.5} 102 ${58 + t * 0.6} 70 C${66 + t * 0.6} 30 ${56 + t * 0.6} -20 72 -80 Z`} f={sh} o={0.72} /><S d="M-92 -84 C-60 -64 -10 -76 30 -70 C60 -68 80 -74 94 -84 L92 -56 C64 -46 30 -50 -4 -50 C-44 -50 -74 -46 -95 -52 Z" f={sh} o={0.55} />
        <S d={`M${-52 + t} 122 C${-30 + t} 146 ${20 + t} 148 ${44 + t} 122 C${40 + t} 152 ${20 + t * 0.4} 166 2 168 C-22 168 -44 150 ${-52 + t} 122 Z`} f={sh} o={0.3} />
        <g transform={`translate(${t} ${f.gy * 3})`}>
          <S d="M-72 34 Q-46 48 -22 34 Q-40 62 -66 52 Z" f="#C0563F" o={0.25} /><S d="M30 34 Q54 48 76 32 Q70 58 46 58 Z" f="#C0563F" o={0.25} />
          <Eye x={-43} y={-4} rx={25} ry={23} f={f} k={-1} skin={sk} id="re1" /><Eye x={43} y={-4} rx={24} ry={23} f={f} k={1} skin={sk} id="re2" />
          <S d={`M-80 ${-48 - f.brow * 13 + f.worry * 8} C-64 ${-64 - f.brow * 15 - f.worry * 2} -40 ${-66 - f.brow * 13 - f.worry * 10} -15 ${-54 - f.brow * 9 - f.worry * 15} L-17 ${-38 - f.brow * 9 - f.worry * 13} C-40 ${-49 - f.brow * 13 - f.worry * 8} -60 ${-46 - f.brow * 14} -78 ${-34 - f.brow * 12 + f.worry * 8} Z`} f={hr} /><S d={`M80 ${-50 - f.brow * 13 + f.worry * 8} C64 ${-66 - f.brow * 15 - f.worry * 2} 40 ${-68 - f.brow * 13 - f.worry * 10} 15 ${-55 - f.brow * 9 - f.worry * 15} L17 ${-39 - f.brow * 9 - f.worry * 13} C40 ${-50 - f.brow * 13 - f.worry * 8} 60 ${-48 - f.brow * 14} 78 ${-36 - f.brow * 12 + f.worry * 8} Z`} f={hr} />
          <S d="M8 6 L25 52 Q30 68 14 74 L-12 72 Q-22 64 -12 56 Q4 60 8 48 Z" f={sh} o={0.8} /><S d="M-2 12 L6 50" s={hi} w={7} o={0.7} /><S d="M-9 70 q5 -5 10 0 M12 71 q5 -4 9 -1" s="#4A2418" w={4} /><ellipse cx={6} cy={58} rx={8} ry={5} fill={hi} opacity={0.7} />
          <g fill="rgba(240,248,255,0.10)" stroke="#14171F" strokeWidth={11}><path d="M-78 -26 Q-76 -40 -58 -41 L-26 -41 Q-8 -40 -8 -24 L-10 10 Q-13 30 -34 31 L-54 31 Q-74 30 -77 8 Z" /><path d="M78 -26 Q76 -40 58 -41 L26 -41 Q8 -40 8 -24 L10 10 Q13 30 34 31 L54 31 Q74 30 77 8 Z" /></g><S d="M-9 -14 Q0 -22 9 -14" s="#14171F" w={10} /><S d="M-66 -30 l16 -2 M20 -30 l18 -2" s="#5C6675" w={4} />
          <g transform="translate(3 108)"><Mouth f={f} skin={sk} lip="#8E4A38" w={33} /></g>
        </g>
        <S d={`M${-79 + t} -18 L-100 -14 M${79 + t} -18 L100 -16`} s="#14171F" w={9} />
        {/* hair */}
        <g transform={`rotate(${f.sway * 0.5} 0 -60)`}>
          <S d="M-100 -34 C-114 -66 -118 -98 -104 -126 C-124 -130 -128 -140 -122 -146 C-104 -148 -98 -152 -92 -160 C-92 -178 -80 -192 -60 -196 C-52 -210 -30 -220 -6 -214 C10 -226 34 -226 50 -214 C74 -218 96 -206 102 -188 C120 -182 126 -166 122 -150 C134 -140 132 -128 120 -124 C122 -92 116 -62 101 -34 L90 -40 C94 -66 90 -88 78 -104 C60 -92 40 -96 24 -108 C6 -92 -18 -94 -34 -108 C-46 -92 -66 -92 -78 -98 C-88 -82 -92 -62 -90 -40 Z" f={hr} />
          <S d="M-92 -120 C-84 -160 -46 -188 -4 -190 C-36 -172 -58 -148 -64 -116 Z" f={h1} /><S d="M-30 -122 C-22 -160 12 -190 56 -190 C28 -172 8 -150 4 -118 Z" f={h1} /><S d="M34 -118 C44 -150 70 -174 100 -174 C84 -158 72 -138 72 -110 Z" f={h1} />
          <S d="M-76 -134 C-62 -160 -38 -178 -14 -184 M-12 -138 C0 -162 22 -178 44 -184 M50 -130 C60 -148 76 -160 92 -166" s={h2} w={6} o={0.9} /><S d="M-60 -196 C-70 -214 -66 -222 -58 -226 M50 -214 C62 -230 74 -232 82 -228 M-104 -126 C-116 -112 -120 -104 -118 -94 M120 -124 C128 -112 130 -102 126 -92" s={hr} w={5} />
          <S d="M-98 -50 L-94 -4 C-86 -8 -84 -30 -86 -52 Z M98 -50 L94 -4 C86 -8 84 -30 86 -52 Z" f={hr} o={0.85} />
        </g>
      </g>
    </g>
  );
};

// ---------- Neha
export const PaintedNeha: React.FC<{ f: Face }> = ({ f }) => {
  const sk = '#B0714C', sh = '#864F35', hi = '#D3956A', hr = '#261A16', h1 = '#412C23', h2 = '#5B4031', cl = '#3D4E63', cs = '#27333F', ch = '#566B84', t = f.turn * 13, up = -2.2 * f.breath;
  return (
    <g>
      {/* ponytail behind */}
      <g transform={`translate(${t * 0.4} ${up}) rotate(${f.tilt + f.sway * 1.6} 60 -120)`}><S d="M64 -150 C130 -176 178 -120 176 -40 C176 40 186 90 158 168 C150 150 146 142 140 134 C136 156 124 176 108 186 C116 120 118 40 96 -20 C88 -60 74 -100 64 -150 Z" f={hr} /><S d="M96 -136 C142 -128 156 -70 152 -10 C150 50 154 90 142 126 C132 70 134 10 122 -40 C116 -80 106 -110 96 -136 Z" f={h1} /><S d="M118 -118 C146 -86 148 -30 144 30 C144 64 146 86 140 108 M104 -96 C124 -50 128 10 126 60" s={h2} w={6} /><S d="M176 -30 C190 20 196 70 184 128 M158 166 C164 180 172 186 182 188" s={hr} w={5} /></g>
      {/* body */}
      <g transform={`translate(0 ${up})`}>
        <S d="M-31 140 C-32 184 -40 212 -58 236 C-24 276 30 276 62 234 C44 212 36 184 34 140 Z" f={sk} /><S d="M-31 150 C-10 190 18 190 34 146 C36 184 44 210 60 232 C30 226 -4 214 -34 184 Z" f={sh} />
        <S d="M-60 226 C-108 242 -152 250 -176 298 C-196 350 -200 470 -196 700 L200 700 C204 470 200 352 180 300 C156 250 112 242 62 224 C40 268 -30 270 -60 226 Z" f={cl} /><S d="M92 238 C150 252 176 282 188 336 C200 420 202 560 200 700 L112 700 C136 560 146 400 92 238 Z" f={cs} o={0.7} /><S d="M-70 420 C-30 446 40 446 92 414 C60 470 -30 476 -70 420 Z" f={cs} o={0.5} />
        <S d="M-62 222 L-86 246 L-44 312 L2 276 Z" f={ch} /><S d="M64 220 L88 244 L50 312 L2 276 Z" f="#495C73" /><S d="M-82 248 L-44 304 L-4 276" s={LIME} w={5} /><S d="M84 246 L49 304 L8 276" s={LIME} w={5} /><S d="M-10 290 L14 290 L18 392 L-10 392 Z" f={cs} /><circle cx={3} cy={322} r={5} fill="#A7A9AB" /><circle cx={5} cy={362} r={5} fill="#A7A9AB" />
        <S d="M-66 236 C-58 316 -34 376 -4 416 L8 408 C-20 364 -42 304 -48 238 Z" f={LIME} /><S d="M68 234 C62 312 42 372 12 416 L0 408 C26 364 46 304 50 236 Z" f={mix(LIME, '#3A4A10', 0.24)} /><Badge name="Neha" x={5} y={430} />
        {/* arms, hands together on the counter */}
        <S d="M-178 304 C-206 356 -220 420 -216 486 L-138 494 C-134 430 -142 366 -152 318 Z" f={cl} /><S d="M-217 466 C-188 478 -162 480 -137 474 L-138 494 C-164 500 -190 498 -216 486 Z" f={LIME} o={0.9} /><S d="M182 306 C208 356 222 420 220 486 L142 494 C140 430 146 368 156 320 Z" f={cs} /><S d="M141 474 C168 480 194 478 220 466 L220 486 C194 498 168 500 142 494 Z" f={mix(LIME, '#3A4A10', 0.2)} o={0.9} />
        <S d="M-212 490 C-218 540 -196 588 -152 604 C-110 612 -60 610 -14 604 L-16 556 C-62 552 -110 540 -138 496 Z" f={sk} /><S d="M-212 490 C-218 540 -196 588 -152 604 C-120 610 -80 610 -44 607 C-110 590 -160 556 -176 494 Z" f={sh} o={0.6} />
        <S d="M216 490 C222 540 200 588 156 604 C112 612 62 610 16 604 L18 556 C64 552 114 540 142 496 Z" f={sh} />
        <g transform={`translate(0 ${578 + f.breath})`}><S d="M-62 -30 C-24 -46 26 -44 58 -26 L56 26 C20 42 -30 42 -62 26 Z" f={sk} />{[[-18, -24, 38, -32], [-22, -7, 48, -11], [-22, 10, 46, 10], [-18, 25, 34, 29]].map(([a, b, c, d], i) => <g key={i}><path d={`M${a} ${b} L${c} ${d}`} stroke={sh} strokeWidth={21} strokeLinecap="round" /><path d={`M${a} ${b - 1.5} L${c - 1} ${d - 1.5}`} stroke={sk} strokeWidth={16.500} strokeLinecap="round" /><path d={`M${c - 6} ${d - 4} l8 0.5`} stroke={hi} strokeWidth={6.500} strokeLinecap="round" /></g>)}<S d="M-46 -30 C-30 -58 0 -62 16 -52 C4 -42 -10 -34 -20 -22 Z" f={sk} s={sh} w={3} /></g>
        <S d="M-122 548 C-112 566 -112 584 -118 606" s="#D9A441" w={8} />
      </g>
      {/* head */}
      <g transform={`translate(${t * 0.5} ${up * 1.1}) rotate(${f.tilt} 0 150)`}>
        <S d="M-78 -8 C-104 -30 -116 2 -102 32 C-94 50 -84 52 -74 40 Z" f={sk} /><S d="M78 -8 C104 -30 118 0 104 32 C96 50 86 52 76 40 Z" f={sh} /><circle cx={-92} cy={54} r={8} fill="#D9A441" /><circle cx={95} cy={54} r={8} fill="#B98427" />
        <S d={`M-84 -72 C-90 -20 -88 26 -76 62 C-66 96 -44 126 ${-20 + t * 0.4} 146 Q${2 + t * 0.5} 158 ${24 + t * 0.4} 145 C48 124 68 94 77 60 C89 24 91 -22 85 -72 L62 -136 L-62 -136 Z`} f={sk} /><S d={`M85 -72 C91 -22 89 24 77 60 C68 94 48 124 ${24 + t * 0.4} 145 C42 112 ${48 + t * 0.5} 84 ${52 + t * 0.6} 56 C${60 + t * 0.6} 20 ${52 + t * 0.6} -24 66 -72 Z`} f={sh} o={0.62} /><S d="M-84 -76 C-60 -48 -24 -58 10 -76 C40 -62 66 -62 85 -76 L83 -50 C56 -40 34 -46 10 -52 C-20 -36 -56 -32 -86 -48 Z" f={sh} o={0.5} />
        <g transform={`translate(${t} ${f.gy * 3})`}>
          <ellipse cx={-48} cy={40} rx={24} ry={15} fill="#CC4A35" opacity={0.3} /><ellipse cx={50} cy={40} rx={22} ry={15} fill="#CC4A35" opacity={0.3} />
          <Eye x={-39} y={2} rx={27} ry={27} f={f} k={-1} skin={sk} lash id="ne1" /><Eye x={40} y={2} rx={26} ry={27} f={f} k={1} skin={sk} lash id="ne2" />
          <S d={`M-72 ${-38 - f.brow * 12 + f.worry * 9} C-56 ${-56 - f.brow * 14} -36 ${-58 - f.brow * 12 - f.worry * 9} -13 ${-48 - f.brow * 8 - f.worry * 15} L-14 ${-39 - f.brow * 8 - f.worry * 13} C-36 ${-47 - f.brow * 12 - f.worry * 7} -56 ${-45 - f.brow * 13} -72 ${-38 - f.brow * 12 + f.worry * 9} Z`} f={hr} /><S d={`M74 ${-40 - f.brow * 12 + f.worry * 9} C58 ${-58 - f.brow * 14} 38 ${-60 - f.brow * 12 - f.worry * 9} 14 ${-49 - f.brow * 8 - f.worry * 15} L15 ${-40 - f.brow * 8 - f.worry * 13} C38 ${-49 - f.brow * 12 - f.worry * 7} 58 ${-47 - f.brow * 13} 74 ${-40 - f.brow * 12 + f.worry * 9} Z`} f={hr} />
          <S d="M4 14 L15 48 Q18 60 6 64 L-10 62 Q-17 56 -9 50 Q3 52 5 42 Z" f={sh} o={0.65} /><ellipse cx={2} cy={52} rx={7} ry={4.500} fill={hi} opacity={0.85} /><S d="M-7 60 q4 -4 7 0 M7 61 q4 -3 7 -1" s="#532A1C" w={3.5} />
          <g transform="translate(2 95)"><Mouth f={f} skin={sk} lip="#A83E36" w={27} /></g>
        </g>
        <S d="M-86 -58 C-100 -112 -84 -170 -28 -186 C40 -204 104 -170 104 -104 C104 -82 98 -66 90 -48 C90 -74 78 -96 56 -110 C34 -118 14 -122 -6 -132 C-14 -104 -42 -84 -70 -78 C-78 -72 -84 -66 -86 -58 Z" f={hr} />
        <S d="M-74 -98 C-70 -146 -34 -170 -2 -172 C-26 -152 -36 -128 -34 -98 C-46 -90 -62 -86 -74 -98 Z" f={h1} /><S d="M2 -140 C20 -170 58 -170 82 -138 C90 -122 92 -104 90 -88 C74 -116 38 -124 2 -140 Z" f={h1} /><S d="M-58 -108 C-54 -138 -34 -156 -14 -162 M16 -146 C40 -158 64 -146 80 -120 M4 -158 C30 -178 66 -168 88 -136" s={h2} w={5.500} o={0.95} />
        <g transform={`rotate(${f.sway} -78 -60)`}><S d="M-84 -66 C-98 -30 -100 10 -92 58 C-88 74 -92 84 -98 92 C-84 88 -78 74 -80 56 C-86 14 -82 -24 -70 -72 Z" f={hr} /><S d="M-88 -40 C-108 0 -108 40 -102 72" s={hr} w={3.500} /></g><g transform={`rotate(${f.sway * 0.8} 88 -60)`}><S d="M88 -60 C98 -20 98 14 92 44 C90 56 94 64 100 70 C86 68 80 56 82 42 C88 8 84 -30 76 -66 Z" f={hr} /></g>
        <S d="M-20 -186 C-30 -204 -46 -206 -56 -200 M60 -180 C80 -196 98 -192 108 -182 M-86 -120 C-100 -128 -108 -120 -112 -110" s={hr} w={4} /><g transform="translate(92 -122) rotate(34)"><rect x={-12} y={-26} width={24} height={50} rx={11} fill={LIME} /><path d="M-10 -12 h20 M-11 0 h22 M-10 12 h20" stroke="#7FA31C" strokeWidth={4} strokeLinecap="round" /></g>
      </g>
    </g>
  );
};

// ---------- the staff room, painted
const Back: React.FC = () => {
  const strokes = Array.from({ length: 46 }, (_, i) => { const x = (i * 353) % 1980 - 40, y = (i * 197) % 760, w = 90 + ((i * 71) % 210), h = 22 + ((i * 37) % 40); return <path key={i} d={`M${x} ${y + 4} L${x + w * 0.5} ${y - 2} L${x + w} ${y + 5} L${x + w - 6} ${y + h} L${x + w * 0.4} ${y + h - 5} L${x + 5} ${y + h - 1} Z`} fill={i % 3 ? '#D9CDB4' : '#EFE6D2'} opacity={0.34} />; });
  return (
    <g><rect width={1920} height={1080} fill="#E4DAC4" /><rect width={1920} height={86} fill="#C9B998" /><S d="M0 86 L1920 78 L1920 96 L0 100 Z" f="#B4A27F" o={0.7} />{strokes}
      {/* notice board */}
      <S d="M70 190 L520 184 L526 560 L66 566 Z" f="#B79868" /><S d="M88 208 L504 202 L508 542 L86 548 Z" f="#8FA9A6" />{[[116, 236, 150, 120, -3, '#F1EAD8'], [292, 228, 180, 140, 2, '#F6F0E0'], [128, 392, 170, 122, 2, '#EFE6CF'], [330, 402, 146, 108, -4, LIME]].map(([x, y, w, h, r, c], i) => <g key={i} transform={`translate(${x} ${y}) rotate(${r})`}><path d={`M0 0 L${w} 3 L${+w - 3} ${h} L4 ${+h - 3} Z`} fill={c as string} /><path d={`M18 28 h${+w * 0.6} M18 50 h${+w * 0.7} M18 72 h${+w * 0.42}`} stroke="#8C7F68" strokeWidth={5} strokeLinecap="round" opacity={0.6} /><circle cx={+w / 2} cy={7} r={7} fill="#B5452F" /></g>)}
      {/* clock */}
      <g transform="translate(1466 196) scale(0.84)"><circle cx={4} cy={4} r={82} fill="#8B7B5C" /><circle r={72} fill="#F4EDDC" /><S d="M0 0 L-34 -18 M0 0 L-52 4" s="#3B332A" w={9} /><circle r={7} fill="#3B332A" /><S d="M-56 -40 C-36 -64 -6 -72 20 -68" s="#fff" w={9} o={0.7} /></g>
      <S d="M816 142 L1012 138 L1016 386 L814 390 Z" f="#A48D66" />
      {/* lockers */}
      {[0, 1, 2].map((i) => <g key={i} transform={`translate(${1556 + i * 142} 130)`}><path d="M0 4 L132 0 L134 760 L2 764 Z" fill={i === 0 ? '#A9CF35' : '#7E9698'} /><path d="M96 2 L132 0 L134 760 L104 762 Z" fill="#3D4F55" opacity={0.22} /><path d="M28 60 h72 M28 82 h72 M28 104 h72" stroke="#42545A" strokeWidth={7} strokeLinecap="round" opacity={0.6} /><path d="M20 160 h20 v64 h-20 Z" fill="#42545A" opacity={0.7} /></g>)}
    </g>
  );
};
/** The school's poster: painted frame behind it, but the name itself stays sharp. */
const Poster: React.FC = () => <g transform="translate(828 154)"><path d="M0 2 L172 -2 L176 220 L-2 224 Z" fill="#1B1C21" /><image href={staticFile('brand/logo.png')} x={31} y={16} width={112} height={112} /><text x={87} y={164} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={760} fontSize={23.5} fill="#F1EAD8">Delhi School</text><text x={87} y={193} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={760} fontSize={23.5} fill="#F1EAD8">of Retail</text></g>;
const Desk: React.FC = () => <g><S d="M-20 930 L1940 918 L1940 1100 L-20 1100 Z" f="#4F7F80" /><S d="M-20 930 L1940 918 L1940 944 L-20 958 Z" f="#76A5A1" /><S d="M200 1000 L900 988 L880 1020 L240 1034 Z M1200 1010 L1800 1000 L1780 1030 L1230 1040 Z" f="#3F6A6C" o={0.6} /><g transform="translate(150 846) rotate(-2)"><path d="M0 44 L300 36 L304 66 L2 74 Z" fill="#7E2D3A" /><path d="M10 48 L300 40 L300 52 L10 60 Z" fill="#EDE3CB" /><path d="M-12 14 L284 8 L288 38 L-10 46 Z" fill="#C06A3E" /><path d="M0 18 L284 12 L284 24 L0 31 Z" fill="#F3EBD6" /></g><g transform="translate(1640 806)"><path d="M0 0 L92 -4 L84 116 L10 120 Z" fill="#EDE3CB" /><path d="M58 -2 L92 -4 L84 116 L64 117 Z" fill="#C9BB9A" /><path d="M90 20 C130 18 128 78 86 80" stroke="#EDE3CB" strokeWidth={13} fill="none" /><path d="M8 44 L88 41 L87 62 L10 65 Z" fill={LIME} /></g></g>;

/** Rohit and Neha talk, with voices from an existing lesson. */
/** The parts that never move are painted once (`layer`) and kept in public/painted; painting them on every frame is slow. */
export type PaintedProps = { lesson: string; from: number; data?: Lesson; layer?: 'back' | 'desk' | 'grain' };
const Defs: React.FC = () => (
  <defs>
    <filter id="brush" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency="0.013 0.02" numOctaves={3} seed={4} result="n" /><feDisplacementMap in="SourceGraphic" in2="n" scale={6.5} xChannelSelector="R" yChannelSelector="G" /></filter>
    <filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.006 0.09" numOctaves={3} seed={9} /><feColorMatrix values="0 0 0 0 0.32  0 0 0 0 0.22  0 0 0 0 0.12  0 0 0 1.7 -0.86" /></filter>
    <filter id="paper" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves={2} seed={2} /><feColorMatrix values="0 0 0 0 0.25  0 0 0 0 0.18  0 0 0 0 0.10  0 0 0 0.9 -0.42" /></filter>
  </defs>
);
const Layer: React.FC<{ layer: string }> = ({ layer }) => <svg width={1920} height={1080} viewBox="0 0 1920 1080"><Defs />{layer === 'back' ? <g><g filter="url(#brush)"><Back /></g><Poster /></g> : layer === 'desk' ? <g transform="translate(0 52)" filter="url(#brush)"><Desk /></g> : <g><rect width={1920} height={1080} filter="url(#grain)" opacity={0.3} transform="rotate(-9 960 540) scale(1.3) translate(-220 -120)" /><rect width={1920} height={1080} filter="url(#paper)" opacity={0.24} /></g>}</svg>;
export const PaintedScene: React.FC<PaintedProps> = (p) => (p.layer ? <Layer layer={p.layer} /> : <Talk {...p} />);

const Talk: React.FC<PaintedProps> = ({ from, data }) => {
  const frame = useCurrentFrame(), { fps } = useVideoConfig(), T = from + frame / fps, L = data!;
  const at = (id: string, end = false) => { const l = L.lines.find((q) => q.id === id)!; return end ? l.end : l.start; };
  const key = (ks: [number, number][], w = 0.5) => smooth((u) => { let v = ks[0][1]; for (const [t, x] of ks) if (u >= t) v = x; return v; }, T, w);
  const m1 = at('m1'), m1e = at('m1', true), r2 = at('r2'), r2e = at('r2', true), m2 = at('m2'), m2e = at('m2', true);
  const face = (who: string, s: number, o: Partial<Face>): Face => { const ln = speaking(L, who, T), lip = lipsAt(ln, who, T); return { open: lip?.open ?? 0, wide: lip?.wide ?? 0, talk: !!lip, blink: blinkAt(T, s), gx: 0, gy: 0, brow: 0, worry: 0, smile: 0, turn: 0, tilt: 0.6 * Math.sin(T * 0.7 + s * 9), breath: Math.sin(T * 1.5 + s * 5), sway: 1.3 * Math.sin(T * 1.1 + s * 4) + 0.5 * Math.sin(T * 2.3 + s), ...o }; };
  const R = face('rohit', 0.31, { gx: key([[0, -0.75], [m1 + 0.9, -0.2], [m1e + 0.35, 0.85], [r2 + 1.7, 0.2], [r2 + 2.4, 0.85]], 0.16), gy: key([[0, 0.5], [m1 + 0.9, 0.2], [m1e + 0.35, 0], [r2 + 1.7, 0.6], [r2 + 2.4, -0.05]], 0.2), brow: key([[0, -0.05], [m1e + 0.35, 0.35], [m2 + 1.3, 1.1], [m2e + 0.3, 0.6]], 0.35), worry: key([[0, 0.7], [r2, 1], [m2 + 1.4, 0.3], [m2e - 0.1, 0]], 0.5), smile: key([[0, -0.2], [m2 + 1.9, 0.35], [m2e - 0.1, 1]], 0.6), turn: key([[0, -0.75], [m1e + 0.25, 0.9]], 0.55), tilt: key([[0, -4], [m1e + 0.3, 2.5], [m2 + 1.4, 0]], 0.7) + 0.5 * Math.sin(T * 0.7) });
  const N = face('neha', 0.77, { gx: key([[0, -0.85], [r2e + 0.25, -0.5], [r2e + 0.7, -0.85]], 0.16), gy: key([[0, 0.05]], 0.2), brow: key([[0, 0.25], [r2 + 1.6, 0.9], [m2, 0.35]], 0.35), worry: key([[0, 0.5], [r2 + 1.2, 0.85], [m2 + 0.6, 0.15]], 0.5), smile: key([[0, 0.15], [m2 + 0.8, 0.75], [m2e, 1]], 0.5), turn: key([[0, -0.85]], 0.5), tilt: key([[0, 4], [r2, 1.5], [r2e + 0.2, 5], [m2e, 3]], 0.7) + 0.5 * Math.sin(T * 0.6 + 2) });
  const z = 1.17 + 0.07 * ease(frame / 400), px = 6 * Math.sin(T * 0.25);
  return (
    <AbsoluteFill style={{ background: '#E4DAC4' }}>
      <svg width={1920} height={1080} viewBox="0 0 1920 1080">
        <Defs />
        <g transform={`translate(${960 + px * 0.4} 540) scale(${z}) translate(-918 -578)`}><image href={staticFile('painted/back.png')} width={1920} height={1080} /></g>
        <g transform={`translate(${960 + px} 540) scale(${z * 1.01}) translate(-918 -578)`}>
          <g transform="translate(590 392) scale(0.93)"><g filter="url(#brush)"><PaintedRohit f={R} /></g></g>
          <g transform="translate(1240 432) scale(0.92)"><g filter="url(#brush)"><PaintedNeha f={N} /></g></g>
          <image href={staticFile('painted/desk.png')} width={1920} height={1080} />
        </g>
        <image href={staticFile('painted/grain.png')} width={1920} height={1080} style={{ mixBlendMode: 'multiply' }} />
        <text x={960} y={1060} textAnchor="middle" fontFamily="Bricolage Grotesque" fontWeight={640} fontSize={22} fill="#EFE9DB" opacity={0.85}>© Delhi School of Retail</text>
      </svg>
    </AbsoluteFill>
  );
};
