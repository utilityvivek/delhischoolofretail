import React from 'react';
import { AbsoluteFill, Easing, interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import type { Scene } from '../types';
import { tone } from './Colour';

// Offer signage on a personal-care bay, drawn in detail: a gondola with a lit header board and three shelves of
// products (shampoo bottles, soap boxes, face-wash tubes) with shelf-edge price strips. Signs (`talker` at the shelf
// edge, `wobbler` on a stalk, the `header` board) each sit at a shelf / slot; a sign's `problem` (far from its
// product, covering the product, expired, handwritten, torn, extra clutter) shows until its `fix`, when it moves to
// `fixTo`, is reprinted, straightened or removed. A `pos` card compares the sign price with the billing price.
// The bay is drawn in a 1000 x 640 space.

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const RED = '#E5483B';
type Cue = { at?: string; delay?: number };
const BW = 1000, BH = 640;
const SHELF_Y = [250, 420, 590];
const PRODUCTS = [
  { kind: 'bottle', color: '#3E7CC9', name: 'SHAMPOO', n: 7 },
  { kind: 'box', color: '#3FA36B', name: 'SOAP', n: 9 },
  { kind: 'tube', color: '#F0A58A', name: 'FACE WASH', n: 8 },
] as const;
const rnd = (seed: number) => { const x = Math.sin(seed * 9301 + 49297) * 233280; return x - Math.floor(x); };

const Product: React.FC<{ kind: 'bottle' | 'box' | 'tube'; x: number; base: number; color: string; name: string }> = ({ kind, x, base, color, name }) => {
  const g = `pg-${kind}`;
  if (kind === 'bottle') return (
    <g transform={`translate(${x} ${base})`}>
      <rect x={-22} y={-118} width={44} height={110} rx={14} fill={`url(#${g})`} />
      <rect x={-10} y={-136} width={20} height={20} rx={4} fill="#F4F6F8" />
      <rect x={-14} y={-142} width={28} height={10} rx={3} fill="#1F3E73" />
      <rect x={-18} y={-84} width={36} height={40} rx={4} fill="#FFFFFF" opacity={0.92} />
      <text x={0} y={-60} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={7.5} fill={tone(color, 0.6)}>{name}</text>
      <rect x={-18} y={-54} width={36} height={4} fill={color} opacity={0.6} />
    </g>
  );
  if (kind === 'box') return (
    <g transform={`translate(${x} ${base})`}>
      <rect x={-20} y={-80} width={40} height={72} rx={4} fill={`url(#${g})`} />
      <rect x={-20} y={-80} width={40} height={14} fill={tone(color, 1.25)} />
      <ellipse cx={0} cy={-40} rx={13} ry={9} fill="#FFFFFF" opacity={0.9} />
      <text x={0} y={-37} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={7} fill={tone(color, 0.6)}>{name}</text>
    </g>
  );
  return (
    <g transform={`translate(${x} ${base})`}>
      <path d="M -16 -100 L 16 -100 L 20 -20 L -20 -20 Z" fill={`url(#${g})`} />
      <rect x={-12} y={-20} width={24} height={14} rx={3} fill="#F4F6F8" />
      <rect x={-12} y={-84} width={24} height={44} rx={3} fill="#FFFFFF" opacity={0.9} />
      <text x={0} y={-68} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={6} fill={tone(color, 0.55)} transform={`rotate(-90 0 -72)`}>{name}</text>
    </g>
  );
};

export const DocSigns: React.FC<{ scene: Extract<Scene, { type: 'docsigns' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const R = useLayout().isReel;
  const cue = (c: Cue | undefined, fb = Infinity) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const pop = (f: number) => (frame >= f ? spring({ frame: frame - f, fps, config: SPRING.pop }) : 0);
  const ease = (f: number, d = 14) => interpolate(frame - f, [0, d], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const push = interpolate(frame, [0, duration], [1, 1.025], clamp);
  const hasPos = !!scene.pos;
  const O = R ? { x: 40, y: 360, s: 1.0 } : { x: hasPos ? 130 : 420, y: 196, s: 1.06 };
  const slotX = (slot: number) => 40 + slot * (BW - 80);
  const flags = (scene.flags ?? []).map((f) => ({ ...f, f: cue(f) })).filter((f) => frame >= f.f);
  const posP = scene.pos ? Math.min(1, pop(cue(scene.pos))) : 0;
  const matchP = scene.pos?.match ? ease(cue(scene.pos.match), 16) : 0;
  const spot = scene.spot ? ease(cue(scene.spot), 12) : 0;
  return (
    <AbsoluteFill style={{ background: '#22201C', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 45% 40%, #59524A 0%, #1C1A16 100%)' }} />
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 152, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime, zIndex: 3 }}>{scene.title.toUpperCase()}</div> : null}
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: '45% 55%' }}>
        <svg width={R ? 1080 : 1920} height={R ? 1920 : 1080} style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }}>
          <defs>
            {PRODUCTS.map((p) => (
              <linearGradient key={p.kind} id={`pg-${p.kind}`} x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor={tone(p.color, 0.78)} /><stop offset="0.45" stopColor={tone(p.color, 1.15)} /><stop offset="1" stopColor={tone(p.color, 0.72)} /></linearGradient>
            ))}
            <linearGradient id="gond" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#F3F1EC" /><stop offset="1" stopColor="#DAD5CB" /></linearGradient>
            <linearGradient id="shelfedge" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#E8EBEF" /><stop offset="1" stopColor="#A9AEB6" /></linearGradient>
            <filter id="sshadow" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="4" stdDeviation="4" floodColor="#000" floodOpacity="0.3" /></filter>
          </defs>
          <g transform={`translate(${O.x} ${O.y}) scale(${O.s})`}>
            {/* gondola */}
            <rect x={-10} y={0} width={BW + 20} height={BH + 20} rx={8} fill="#5A5F68" />
            <rect x={0} y={70} width={BW} height={BH - 60} fill="url(#gond)" />
            {Array.from({ length: 22 }, (_, k) => <circle key={k} cx={20 + k * 46} cy={90} r={3} fill="rgba(0,0,0,0.12)" />)}
            {/* header board */}
            <rect x={0} y={0} width={BW} height={66} fill="#1F3E73" />
            <text x={BW / 2} y={44} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={30} letterSpacing="0.2em" fill="#FFFFFF">{scene.bay ?? 'PERSONAL CARE'}</text>
            {/* shelves and products */}
            {SHELF_Y.map((y, si) => {
              const p = PRODUCTS[si];
              const step = (BW - 80) / p.n;
              return (
                <g key={si}>
                  {Array.from({ length: p.n }, (_, j) => <Product key={j} kind={p.kind} x={40 + step * (j + 0.5)} base={y} color={p.color} name={p.name} />)}
                  <rect x={0} y={y} width={BW} height={22} fill="url(#shelfedge)" />
                  <rect x={0} y={y + 22} width={BW} height={8} fill="rgba(0,0,0,0.15)" />
                  {[0.2, 0.55, 0.85].map((t, j) => <g key={j}><rect x={slotX(t) - 34} y={y + 3} width={68} height={16} rx={2} fill="#FFFFFF" /><text x={slotX(t)} y={y + 15} textAnchor="middle" fontFamily={FONT} fontWeight={850} fontSize={11} fill={C.ink}>{['₹349', '₹45', '₹199'][si]}</text></g>)}
                </g>
              );
            })}
            {spot > 0 ? <rect x={-10} y={0} width={BW + 20} height={BH + 20} fill="rgba(0,0,0,0.35)" opacity={spot} /> : null}
            {/* signs */}
            {(scene.signs ?? []).map((sg, k) => {
              const onF = cue(sg.on, -100);
              const ap = sg.on ? Math.min(1, pop(onF)) : 1;
              if (ap <= 0) return null;
              const fixF = cue(sg.fix);
              const fx = ease(fixF, 20);
              const markF = cue(sg.mark, sg.problem ? -100 : Infinity);
              const markP = sg.problem ? ease(markF, 8) * (1 - fx) : 0;
              const shelf = sg.shelf ?? 0, slot = sg.slot ?? 0.5;
              const to = sg.fixTo ?? { shelf, slot };
              const removing = !!sg.remove;
              const y0 = (sg.problem === 'cover' ? SHELF_Y[shelf] - 80 : SHELF_Y[shelf] + 24);
              const y1 = SHELF_Y[to.shelf] + 24;
              const x0 = slotX(slot), x1 = slotX(to.slot);
              const x = removing ? x0 + fx * 160 : x0 + (x1 - x0) * fx;
              const y = removing ? y0 - fx * 40 : y0 + (y1 - y0) * fx;
              const o = (removing ? 1 - fx : 1) * ap;
              const rot = sg.problem === 'torn' ? -12 * (1 - fx) : (sg.problem === 'extra' ? (rnd(k) - 0.5) * 18 : 0);
              const hand = sg.problem === 'handwritten' && fx < 0.5;
              const expired = sg.problem === 'expired' && fx < 0.5;
              const col = sg.color ?? '#FFD23F';
              if (sg.kind === 'header') {
                return (
                  <g key={k} opacity={o} filter="url(#sshadow)">
                    <rect x={BW * 0.18} y={6} width={BW * 0.64} height={54} rx={8} fill={RED} stroke="#FFFFFF" strokeWidth={3} />
                    <text x={BW / 2} y={43} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={30} fill="#FFFFFF">{sg.text}</text>
                    
                  </g>
                );
              }
              const isWob = sg.kind === 'wobbler';
              return (
                <g key={k} opacity={o} transform={`translate(${x} ${y}) rotate(${rot}) scale(${0.7 + 0.3 * ap})`} filter="url(#sshadow)">
                  {isWob ? (
                    <g>
                      <line x1={0} y1={-6} x2={0} y2={30} stroke="#9AA0A8" strokeWidth={3} />
                      <circle cx={0} cy={56} r={48} fill={col} stroke="#FFFFFF" strokeWidth={4} />
                      <text x={0} y={52} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={17} fill={C.ink}>{sg.text}</text>
                      {sg.sub ? <text x={0} y={74} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={12} fill={C.ink}>{sg.sub}</text> : null}
                    </g>
                  ) : (
                    <g>
                      <path d={sg.problem === 'torn' && fx < 0.5 ? 'M -76 0 L 76 0 L 76 40 L 54 54 L -76 54 Z' : 'M -76 0 L 76 0 L 76 54 L -76 54 Z'} fill={hand ? '#FFF7D6' : col} stroke={hand ? '#C9B98A' : tone(col, 0.7)} strokeWidth={2} />
                      {!hand ? <rect x={-76} y={0} width={152} height={14} fill={RED} /> : null}
                      {!hand ? <text x={0} y={11} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={10} fill="#FFFFFF" letterSpacing="0.12em">OFFER</text> : null}
                      <text x={0} y={hand ? 30 : 33} textAnchor="middle" fontFamily={hand ? 'Caveat' : FONT} fontWeight={900} fontSize={hand ? 22 : 17} fill={hand ? '#3B5BA9' : C.ink}>{fx >= 0.5 && sg.fixText ? sg.fixText : sg.text}</text>
                      {sg.sub ? <text x={0} y={hand ? 48 : 48} textAnchor="middle" fontFamily={hand ? 'Caveat' : FONT} fontWeight={800} fontSize={hand ? 16 : 11} fill={expired ? RED : '#4A4A4A'}>{fx >= 0.5 && sg.fixSub ? sg.fixSub : sg.sub}</text> : null}
                      {hand ? <line x1={-40} y1={30} x2={40} y2={22} stroke="#3B5BA9" strokeWidth={3} /> : null}
                      {expired ? <g transform="rotate(-14)"><rect x={-58} y={14} width={116} height={30} rx={4} fill="none" stroke={RED} strokeWidth={4} /><text x={0} y={36} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={18} fill={RED}>EXPIRED</text></g> : null}
                      {sg.problem === 'torn' && fx < 0.5 ? <rect x={-30} y={-6} width={40} height={12} fill="rgba(230,220,190,0.85)" transform="rotate(8)" /> : null}
                    </g>
                  )}
                  {markP > 0 ? <ellipse cx={0} cy={isWob ? 56 : 27} rx={isWob ? 66 : 96} ry={isWob ? 66 : 46} fill="none" stroke={RED} strokeWidth={6} opacity={markP} /> : null}
                </g>
              );
            })}
            {/* arrows from a far sign to its product */}
            {(scene.signs ?? []).filter((sg) => sg.problem === 'far' && sg.fixTo).map((sg, k) => {
              const f = cue(sg.mark, -100), fx = ease(cue(sg.fix), 20);
              if (frame < f || fx >= 1) return null;
              const x0 = slotX(sg.slot ?? 0.5), y0 = SHELF_Y[sg.shelf ?? 0] + 70;
              const x1 = slotX(sg.fixTo!.slot), y1 = SHELF_Y[sg.fixTo!.shelf] - 60;
              return <path key={k} d={`M ${x0 + 90} ${y0} Q ${x0 + 260} ${(y0 + y1) / 2} ${x1 + 30} ${y1}`} fill="none" stroke={RED} strokeWidth={5} strokeDasharray="12 9" opacity={(1 - fx) * ease(f, 10)} />;
            })}
          </g>
        </svg>
        {/* POS card: sign price vs billing price */}
        {scene.pos ? (() => {
          const P = R ? { x: 140, y: 1060, w: 800 } : { x: 1270, y: 300, w: 520 };
          const ok = matchP > 0.5;
          return (
            <div style={{ position: 'absolute', left: P.x, top: P.y, width: P.w, opacity: posP, transform: `translateY(${(1 - posP) * 30}px)`, background: '#1B1E24', borderRadius: 18, padding: R ? '20px 26px' : '22px 26px', boxShadow: '0 30px 50px -20px rgba(0,0,0,0.8)', border: '3px solid #3A3F48', color: '#FFFFFF' }}>
              <div style={{ fontSize: R ? 22 : 20, fontWeight: 800, letterSpacing: '0.16em', color: '#9AA3B2' }}>BILLING CHECK · SCAN</div>
              <div style={{ fontSize: R ? 34 : 30, fontWeight: 850, margin: '10px 0 14px' }}>{scene.pos.item}</div>
              <div style={{ display: 'flex', gap: 16 }}>
                {[{ k: 'Sign par', v: scene.pos.sign, c: '#FFD23F' }, { k: 'Billing par', v: ok ? scene.pos.sign : scene.pos.bill, c: ok ? '#4CD08A' : RED }].map((b, j) => (
                  <div key={j} style={{ flex: 1, background: '#262A32', borderRadius: 14, padding: '12px 14px', border: `3px solid ${b.c}` }}>
                    <div style={{ fontSize: R ? 20 : 18, fontWeight: 700, color: '#AAB2C0' }}>{b.k}</div>
                    <div style={{ fontSize: R ? 48 : 42, fontWeight: 900, color: b.c }}>{b.v}</div>
                  </div>
                ))}
              </div>
              <div style={{ marginTop: 14, fontSize: R ? 26 : 22, fontWeight: 850, color: ok ? '#4CD08A' : RED }}>{ok ? '✓ Price match' : '✕ Mismatch: manager ko bulaiye'}</div>
            </div>
          );
        })() : null}
      </div>
      <div style={{ position: 'absolute', ...(R ? { left: 40, right: 40, top: 1600 } : { left: 0, right: 0, top: 892 }), display: 'flex', justifyContent: 'center', gap: 12, flexWrap: 'wrap', zIndex: 6 }}>
        {flags.slice(R ? -2 : -3).map((f, j) => { const p = pop(f.f); return <span key={j} style={{ background: f.tone === 'red' ? RED : f.tone === 'amber' ? '#F2B84B' : C.lime, color: f.tone === 'red' ? '#FFFFFF' : C.ink, border: `3px solid ${C.ink}`, borderRadius: 20, padding: '5px 16px', fontSize: R ? 26 : 22, fontWeight: 860, opacity: Math.min(1, p * 1.5), transform: `scale(${0.6 + 0.4 * Math.min(1, p)})`, whiteSpace: 'nowrap' }}>{f.text}</span>; })}
      </div>
    </AbsoluteFill>
  );
};
