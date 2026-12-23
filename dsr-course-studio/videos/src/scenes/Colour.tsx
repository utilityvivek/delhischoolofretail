import React from 'react';
import { AbsoluteFill, Easing, interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import type { Scene } from '../types';

// A colour-blocked apparel wall, drawn in detail: a lit wall bay with two shelves of folded polo stacks over a
// chrome rail of side-hung polos. Every garment has its own slot; `mixed` starts the wall jumbled and `sort` flies
// each piece to its colour column. Blocks, groups, a light-to-dark bar, an eye path, size tags, a wrong piece and
// an empty column that refills are layered on cue.

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const RED = '#E5483B';
type Cue = { at?: string; delay?: number };

const rgb = (hex: string) => { const n = parseInt(hex.slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255]; };
export const tone = (hex: string, k: number) => {
  const [r, g, b] = rgb(hex);
  const f = (c: number) => Math.max(0, Math.min(255, Math.round(k >= 1 ? c + (255 - c) * (k - 1) : c * k)));
  return `rgb(${f(r)}, ${f(g)}, ${f(b)})`;
};
const rnd = (seed: number) => { const x = Math.sin(seed * 9301 + 49297) * 233280; return x - Math.floor(x); };

// a folded polo seen from the front of the stack (w x h), with the collar on the top piece
const Folded: React.FC<{ x: number; y: number; w: number; h: number; hex: string; check?: boolean; top?: boolean; id: string }> = ({ x, y, w, h, hex, check, top, id }) => (
  <g transform={`translate(${x} ${y})`}>
    <defs>
      <linearGradient id={`fg${id}`} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={tone(hex, 1.14)} />
        <stop offset="0.55" stopColor={hex} />
        <stop offset="1" stopColor={tone(hex, 0.8)} />
      </linearGradient>
    </defs>
    <rect x={0} y={0} width={w} height={h} rx={Math.min(7, h / 3)} fill={`url(#fg${id})`} />
    {check ? <rect x={0} y={0} width={w} height={h} rx={Math.min(7, h / 3)} fill="url(#vcheck)" opacity={0.55} /> : null}
    <path d={`M 4 ${h * 0.34} Q ${w / 2} ${h * 0.26} ${w - 4} ${h * 0.34}`} fill="none" stroke={tone(hex, 1.25)} strokeWidth={1.4} opacity={0.7} />
    <rect x={0} y={h - 3} width={w} height={3} rx={1.5} fill={tone(hex, 0.62)} opacity={0.7} />
    {top ? (
      <g>
        <path d={`M ${w / 2 - w * 0.17} ${0.5} L ${w / 2} ${h * 0.95} L ${w / 2 + w * 0.17} ${0.5} Z`} fill={tone(hex, 0.72)} />
        <path d={`M ${w / 2 - w * 0.2} 0 L ${w / 2 - 2} ${h * 0.8} L ${w / 2 - w * 0.04} 0 Z`} fill={tone(hex, 1.2)} />
        <path d={`M ${w / 2 + w * 0.2} 0 L ${w / 2 + 2} ${h * 0.8} L ${w / 2 + w * 0.04} 0 Z`} fill={tone(hex, 1.12)} />
        <circle cx={w / 2} cy={h * 0.62} r={1.8} fill={tone(hex, 1.45)} />
      </g>
    ) : null}
  </g>
);

// a polo on a hanger, side view: hook, collar, shoulder, sleeve towards the viewer's left, body and hem
const Hung: React.FC<{ x: number; y: number; s: number; hex: string; check?: boolean; id: string }> = ({ x, y, s, hex, check, id }) => {
  const body = `M -16 22 Q -19 14 -10 8 L 12 8 Q 19 12 18 24 L 21 168 Q 2 173 -19 168 Z`;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <defs>
        <linearGradient id={`hg${id}`} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor={tone(hex, 0.78)} />
          <stop offset="0.45" stopColor={tone(hex, 1.1)} />
          <stop offset="1" stopColor={tone(hex, 0.72)} />
        </linearGradient>
      </defs>
      <path d="M 0 -26 Q -9 -26 -9 -18 Q -9 -12 -3 -11 L 0 2" fill="none" stroke="#9AA0A8" strokeWidth={2.6} strokeLinecap="round" />
      <path d="M -14 6 L 14 6" stroke="#5C4A36" strokeWidth={5} strokeLinecap="round" />
      <path d={body} fill={`url(#hg${id})`} />
      {check ? <path d={body} fill="url(#vcheck)" opacity={0.5} /> : null}
      <path d="M -12 9 Q -2 2 12 9 L 9 19 Q 0 14 -9 19 Z" fill={tone(hex, 1.18)} />
      <path d="M -17 26 Q -30 34 -34 60 L -20 64 Q -18 48 -14 40 Z" fill={tone(hex, 0.92)} />
      <path d="M -34 60 L -20 64" stroke={tone(hex, 1.3)} strokeWidth={3} />
      <path d="M -19 162 Q 1 167 21 162" fill="none" stroke={tone(hex, 0.6)} strokeWidth={2} opacity={0.8} />
      <line x1={-2} y1={20} x2={-1} y2={166} stroke={tone(hex, 0.7)} strokeWidth={1} opacity={0.5} />
    </g>
  );
};

export const DocColour: React.FC<{ scene: Extract<Scene, { type: 'doccolour' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const R = useLayout().isReel;
  const cue = (c: Cue | undefined, fb = Infinity) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const pop = (f: number) => (frame >= f ? spring({ frame: frame - f, fps, config: SPRING.pop }) : 0);
  const ease = (f: number, d = 14) => interpolate(frame - f, [0, d], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const push = interpolate(frame, [0, duration], [1, 1.025], clamp);
  const cols = scene.cols;
  const n = cols.length;
  const W = R ? { x: 24, y: 400, w: 1032, h: 1100 } : { x: 190, y: 200, w: 1540, h: 640 };
  const cw = (W.w - 40) / n;
  const colX = (j: number) => W.x + 20 + j * cw;
  const sh1 = W.y + W.h * (R ? 0.24 : 0.25), sh2 = W.y + W.h * (R ? 0.44 : 0.47), railY = W.y + W.h * (R ? 0.5 : 0.55);
  const per = scene.stack ?? 5;
  const ph = R ? 30 : 21; // folded piece height
  const pw = cw * 0.72;
  const hs = R ? 1.62 : 1.32; // hung scale
  const rail = scene.rail ?? 3;
  // slots: stack slots (shelf, col, level) and rail slots (col, k)
  type Slot = { kind: 'stack' | 'rail'; col: number; shelf?: number; lvl?: number; k?: number };
  const slots: Slot[] = [];
  for (let j = 0; j < n; j++) for (const shelf of [0, 1]) for (let l = 0; l < per; l++) slots.push({ kind: 'stack', col: j, shelf, lvl: l });
  for (let j = 0; j < n; j++) for (let k = 0; k < rail; k++) slots.push({ kind: 'rail', col: j, k });
  const pos = (s: Slot) => s.kind === 'stack'
    ? { x: colX(s.col) + (cw - pw) / 2 + (rnd(s.col * 31 + (s.lvl ?? 0) * 7 + (s.shelf ?? 0)) - 0.5) * 3, y: (s.shelf ? sh2 : sh1) - (s.lvl! + 1) * ph }
    : { x: colX(s.col) + cw * (R ? 0.42 + s.k! * (0.36 / Math.max(1, rail - 1)) : 0.3 + s.k! * (0.4 / Math.max(1, rail - 1))), y: railY + 10 };
  // mixed: each piece starts in a shuffled slot of the same kind
  const mixed = !!scene.mixed;
  const sortF = cue(scene.sort);
  const shuffle = (kind: 'stack' | 'rail') => {
    const idx = slots.map((s, i) => (s.kind === kind ? i : -1)).filter((i) => i >= 0);
    const perm = [...idx].sort((a, b) => rnd(a * 17 + 3) - rnd(b * 17 + 3));
    return Object.fromEntries(idx.map((i, k) => [i, perm[k]]));
  };
  const mixMap = { ...shuffle('stack'), ...shuffle('rail') } as Record<number, number>;
  const emptyCol = scene.empty ? scene.empty.col : -1;
  const refillF = scene.empty ? cue(scene.empty.refill) : Infinity;
  const wrong = scene.wrong;
  const wrongF = wrong ? cue(wrong) : Infinity, wrongFix = wrong ? cue(wrong.fix) : Infinity;
  const spots = (scene.spot ?? []).map((s) => ({ ...s, f: cue(s) })).filter((s) => frame >= s.f);
  const spot = spots.length ? spots[spots.length - 1] : null;
  const spotP = spot ? ease(spot.f, 10) : 0;
  const lit = (j: number) => !spot || spot.cols.length === 0 || spot.cols.includes(j);
  const sizesF = scene.sizes ? cue(scene.sizes) : Infinity;
  const SZ = ['S', 'M', 'M', 'L', 'XL'];
  const RZ = ['M', 'L', 'XL'];
  const flags = (scene.flags ?? []).map((f) => ({ ...f, f: cue(f) })).filter((f) => frame >= f.f);
  const grad = scene.gradient ? cue(scene.gradient) : Infinity;
  const eyeF = scene.eye ? cue(scene.eye) : Infinity;
  const blocksF = scene.blocks ? cue(scene.blocks) : Infinity;
  const pieces = slots.map((s, i) => {
    const home = pos(s);
    let p = home;
    if (mixed) {
      const from = pos(slots[mixMap[i]]);
      const d = Math.min(18, Math.round(rnd(i * 5 + 1) * 18));
      const t = interpolate(frame - sortF - d, [0, 16], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
      const lift = Math.sin(t * Math.PI) * (R ? 70 : 50);
      p = { x: from.x + (home.x - from.x) * t, y: from.y + (home.y - from.y) * t - lift };
    }
    let o = 1;
    if (s.col === emptyCol) {
      const d = s.kind === 'stack' ? (s.shelf! * per + s.lvl!) * 2 : 20 + s.k! * 4;
      o = interpolate(frame - refillF - d, [0, 6], [0, 1], clamp);
      if (o < 1) p = { x: p.x, y: p.y - (1 - o) * 40 };
    }
    return { s, i, p, o };
  });
  // the wrong piece: a rail slot of `wrong.inCol`, coloured like `wrong.col`, that flies home on `fix`
  const wrongPiece = wrong ? (() => {
    const from = pos({ kind: 'rail', col: wrong.inCol, k: 1 });
    const to = pos({ kind: 'rail', col: wrong.col, k: 1 });
    const t = ease(wrongFix, 22);
    return { x: from.x + (to.x - from.x) * t, y: from.y + (to.y - from.y) * t - Math.sin(t * Math.PI) * 80 };
  })() : null;
  const dim = (j: number) => (lit(j) ? 1 : 1 - 0.6 * spotP);
  return (
    <AbsoluteFill style={{ background: '#22201C', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 40%, #4A453D 0%, #17150F 100%)' }} />
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 154, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime, zIndex: 3 }}>{scene.title.toUpperCase()}</div> : null}
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: '50% 50%' }}>
        <svg width={R ? 1080 : 1920} height={R ? 1920 : 1080} style={{ position: 'absolute', left: 0, top: 0 }}>
          <defs>
            <pattern id="vcheck" width={8} height={8} patternUnits="userSpaceOnUse">
              <rect width={8} height={8} fill="none" />
              <rect width={8} height={3} fill="rgba(255,255,255,0.55)" />
              <rect width={3} height={8} fill="rgba(20,30,60,0.35)" />
            </pattern>
            <linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#F4F1EA" /><stop offset="1" stopColor="#DCD6CA" /></linearGradient>
            <linearGradient id="shelfg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#D9B48A" /><stop offset="0.4" stopColor="#B88A5C" /><stop offset="1" stopColor="#7E5B3A" /></linearGradient>
            <linearGradient id="railg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#F2F4F7" /><stop offset="0.5" stopColor="#A9AEB6" /><stop offset="1" stopColor="#6B7078" /></linearGradient>
            <radialGradient id="spotg" cx="0.5" cy="0" r="1"><stop offset="0" stopColor="rgba(255,248,225,0.55)" /><stop offset="1" stopColor="rgba(255,248,225,0)" /></radialGradient>
            <linearGradient id="lightdark" x1="0" y1="0" x2="1" y2="0">{cols.filter((c) => !c.group).map((c, k, a) => <stop key={k} offset={a.length > 1 ? k / (a.length - 1) : 0} stopColor={c.hex} />)}</linearGradient>
            <filter id="soft" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="3" stdDeviation="3" floodColor="#000" floodOpacity="0.28" /></filter>
          </defs>
          {/* wall bay */}
          <rect x={W.x - 14} y={W.y - 14} width={W.w + 28} height={W.h + 28} rx={10} fill="#3A3027" />
          <rect x={W.x} y={W.y} width={W.w} height={W.h} rx={4} fill="url(#wallg)" />
          {Array.from({ length: n + 1 }, (_, j) => <line key={j} x1={colX(j)} x2={colX(j)} y1={W.y + 46} y2={W.y + W.h} stroke="rgba(120,100,70,0.12)" strokeWidth={2} />)}
          <rect x={W.x} y={W.y} width={W.w} height={R ? 54 : 40} fill="#2A2621" />
          <text x={W.x + W.w / 2} y={W.y + (R ? 36 : 27)} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={R ? 26 : 19} letterSpacing="0.3em" fill="#E8E2D4">{scene.header ?? 'POLO T-SHIRTS'}</text>
          {Array.from({ length: R ? 3 : 4 }, (_, k) => {
            const cx = W.x + W.w * ((k + 0.5) / (R ? 3 : 4));
            return (
              <g key={k}>
                <rect x={cx - 22} y={W.y + (R ? 54 : 40)} width={44} height={8} rx={3} fill="#1B1814" />
                <path d={`M ${cx - 20} ${W.y + 50} L ${cx - W.w / 6} ${W.y + W.h} L ${cx + W.w / 6} ${W.y + W.h} L ${cx + 20} ${W.y + 50} Z`} fill="url(#spotg)" opacity={0.55} />
              </g>
            );
          })}
          {/* column blocks behind the goods */}
          {cols.map((c, j) => {
            const b = ease(blocksF + j * 3, 10);
            return b > 0 ? <rect key={j} x={colX(j) + 4} y={W.y + (R ? 66 : 50)} width={cw - 8} height={W.h - (R ? 78 : 62)} rx={10} fill={c.hex} opacity={0.13 * b * dim(j)} stroke={tone(c.hex, 0.8)} strokeOpacity={0.5 * b} strokeWidth={3} /> : null;
          })}
          {/* shelves and rail */}
          {[sh1, sh2].map((y, k) => (
            <g key={k}>
              <rect x={W.x + 6} y={y} width={W.w - 12} height={R ? 16 : 12} fill="url(#shelfg)" />
              <rect x={W.x + 6} y={y + (R ? 16 : 12)} width={W.w - 12} height={R ? 12 : 9} fill="rgba(0,0,0,0.12)" />
            </g>
          ))}
          <rect x={W.x + 10} y={railY - 5} width={W.w - 20} height={R ? 12 : 10} rx={5} fill="url(#railg)" />
          {[W.x + 24, W.x + W.w - 24].map((x, k) => <rect key={k} x={x - 5} y={railY - 22} width={10} height={24} rx={3} fill="#8E939B" />)}
          {/* goods */}
          {pieces.map(({ s, i, p, o }) => {
            if (o <= 0) return null;
            const c = cols[s.col];
            if (wrong && s.kind === 'rail' && s.col === wrong.col && s.k === 1 && frame < wrongFix + 22) return null; // its slot is the gap the wrong piece returns to
            if (wrong && s.kind === 'rail' && s.col === wrong.inCol && s.k === 1) return null;
            const op = o * dim(s.col);
            return s.kind === 'stack'
              ? <g key={i} opacity={op} filter={s.lvl === 0 ? 'url(#soft)' : undefined}><Folded x={p.x} y={p.y} w={pw} h={ph - 1} hex={c.hex} check={c.pattern === 'check'} top={s.lvl === per - 1} id={`${i}`} /></g>
              : <g key={i} opacity={op}><Hung x={p.x} y={p.y} s={hs} hex={c.hex} check={c.pattern === 'check'} id={`${i}`} /></g>;
          })}
          {wrong && wrongPiece ? (
            <g>
              <Hung x={wrongPiece.x} y={wrongPiece.y} s={hs} hex={cols[wrong.col].hex} check={cols[wrong.col].pattern === 'check'} id="wrong" />
              {frame >= wrongF && frame < wrongFix + 4 ? <ellipse cx={wrongPiece.x} cy={wrongPiece.y + 95 * hs / 1.32 * (R ? 0.6 : 1)} rx={34 * hs} ry={110 * hs} fill="none" stroke={RED} strokeWidth={6} opacity={ease(wrongF, 8)} /> : null}
            </g>
          ) : null}
          {/* empty column outline */}
          {emptyCol >= 0 && frame < refillF + 30 ? (
            <rect x={colX(emptyCol) + 8} y={W.y + (R ? 70 : 54)} width={cw - 16} height={W.h - (R ? 86 : 70)} rx={10} fill="none" stroke={RED} strokeWidth={4} strokeDasharray="14 10" opacity={1 - ease(refillF + 10, 20)} />
          ) : null}
          {/* size tags in one column */}
          {scene.sizes && frame >= sizesF ? (() => {
            const j = scene.sizes.col;
            const tags: { x: number; y: number; t: string }[] = [];
            for (const shelf of [0, 1]) for (let l = 0; l < per; l++) { const q = pos({ kind: 'stack', col: j, shelf, lvl: l }); tags.push({ x: q.x + pw + (R ? 14 : 12), y: q.y + ph / 2, t: SZ[(per - 1 - l) % SZ.length] }); }
            for (let k = 0; k < rail; k++) { const q = pos({ kind: 'rail', col: j, k }); tags.push({ x: q.x, y: q.y - (R ? 54 : 34), t: RZ[k % RZ.length] }); }
            return tags.map((g, k) => (
              <g key={k} transform={`translate(${g.x} ${g.y}) scale(${Math.min(1, pop(sizesF + k * 2))})`}>
                <rect x={-(R ? 20 : 15)} y={-(R ? 14 : 11)} width={R ? 40 : 30} height={R ? 28 : 22} rx={6} fill={C.ink} />
                <text y={R ? 7 : 5} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={R ? 17 : 13} fill="#FFFFFF">{g.t}</text>
              </g>
            ));
          })() : null}
          {/* column labels */}
          {cols.map((c, j) => {
            const b = ease(blocksF + 6 + j * 3, 10);
            const y = W.y + W.h - (R ? 40 : 30);
            return b > 0 ? (
              <g key={j} opacity={b * dim(j)}>
                <rect x={colX(j) + cw / 2 - (R ? 56 : 52)} y={y - (R ? 20 : 16)} width={R ? 112 : 104} height={R ? 40 : 32} rx={R ? 20 : 16} fill={C.ink} />
                <circle cx={colX(j) + cw / 2 - (R ? 36 : 34)} cy={y} r={R ? 9 : 8} fill={c.hex} stroke="#FFFFFF" strokeWidth={2} />
                <text x={colX(j) + cw / 2 + (R ? 8 : 8)} y={y + (R ? 7 : 6)} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={R ? 19 : 16} fill="#FFFFFF">{c.name}</text>
              </g>
            ) : null;
          })}
          {/* groups: brackets over a run of columns */}
          {(scene.groups ?? []).map((g, k) => {
            const f = cue(g);
            if (frame < f) return null;
            const p = ease(f, 12);
            const x1 = colX(g.first) + 6, x2 = colX(g.last + 1) - 6, y = W.y + W.h + (R ? 40 : 24);
            return (
              <g key={k} opacity={p}>
                <path d={`M ${x1} ${y - 18} L ${x1} ${y} L ${x2} ${y} L ${x2} ${y - 18}`} fill="none" stroke={C.lime} strokeWidth={5} strokeLinejoin="round" />
                <rect x={(x1 + x2) / 2 - (R ? 100 : 90)} y={y - (R ? 20 : 16)} width={R ? 200 : 180} height={R ? 40 : 32} rx={R ? 20 : 16} fill={C.lime} stroke={C.ink} strokeWidth={3} />
                <text x={(x1 + x2) / 2} y={y + (R ? 7 : 6)} textAnchor="middle" fontFamily={FONT} fontWeight={850} fontSize={R ? 20 : 17} fill={C.ink}>{g.label}</text>
              </g>
            );
          })}
          {/* light to dark bar */}
          {frame >= grad ? (() => {
            const p = ease(grad, 18);
            const last = cols.filter((c) => !c.group).length;
            const x1 = colX(0) + 6, x2 = colX(last) - 6, y = W.y + W.h + (R ? 40 : 30);
            return (
              <g>
                <rect x={x1} y={y - 9} width={(x2 - x1) * p} height={18} rx={9} fill="url(#lightdark)" stroke="rgba(255,255,255,0.6)" strokeWidth={2} />
                <path d={`M ${x1 + (x2 - x1) * p - 2} ${y - 16} l 18 16 l -18 16 Z`} fill="#FFFFFF" opacity={p} />
                <text x={x1} y={y + (R ? 46 : 38)} fontFamily={FONT} fontWeight={800} fontSize={R ? 26 : 22} fill="#FFFFFF" opacity={p}>Halka</text>
                <text x={x2} y={y + (R ? 46 : 38)} textAnchor="end" fontFamily={FONT} fontWeight={800} fontSize={R ? 26 : 22} fill="#FFFFFF" opacity={p}>Gehra</text>
              </g>
            );
          })() : null}
          {/* the customer's eye path, left to right across the blocks */}
          {frame >= eyeF ? (() => {
            const p = ease(eyeF, 40);
            const y = (sh1 + railY) / 2;
            const x1 = colX(0) + cw / 2, x2 = colX(n - 1) + cw / 2;
            const xe = x1 + (x2 - x1) * p;
            return (
              <g>
                <line x1={x1} y1={y} x2={xe} y2={y} stroke={C.lime} strokeWidth={6} strokeDasharray="4 14" strokeLinecap="round" />
                {cols.map((_, j) => (colX(j) + cw / 2 <= xe + 1 ? <circle key={j} cx={colX(j) + cw / 2} cy={y} r={R ? 12 : 10} fill={C.lime} stroke={C.ink} strokeWidth={3} /> : null))}
                <g transform={`translate(${xe} ${y})`}>
                  <ellipse rx={R ? 34 : 28} ry={R ? 20 : 17} fill="#FFFFFF" stroke={C.ink} strokeWidth={4} />
                  <circle r={R ? 10 : 8} fill={C.ink} />
                </g>
              </g>
            );
          })() : null}
        </svg>
      </div>
      <div style={{ position: 'absolute', ...(R ? { left: 40, right: 40, top: 1620 } : { left: 0, right: 0, top: 896 }), display: 'flex', justifyContent: 'center', gap: 12, flexWrap: 'wrap', zIndex: 6 }}>
        {flags.slice(R ? -2 : -3).map((f, k) => { const p = pop(f.f); return <span key={k} style={{ background: f.tone === 'red' ? RED : f.tone === 'amber' ? '#F2B84B' : C.lime, color: f.tone === 'red' ? '#FFFFFF' : C.ink, border: `3px solid ${C.ink}`, borderRadius: 20, padding: '5px 16px', fontSize: R ? 26 : 22, fontWeight: 860, opacity: Math.min(1, p * 1.5), transform: `scale(${0.6 + 0.4 * Math.min(1, p)})`, whiteSpace: 'nowrap' }}>{f.text}</span>; })}
      </div>
    </AbsoluteFill>
  );
};
