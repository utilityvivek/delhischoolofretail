import React from 'react';
import { AbsoluteFill, Easing, interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import type { Scene } from '../types';
import { tone } from './Colour';

// A styling studio: one large mannequin dressed layer by layer (churidar, kurta, dupatta, juttis, potli bag), with
// the usual faults on it (creases, a loose fit, a hanging price tag, missing pieces) that are fixed on cue: a steamer
// sweeps the creases out, a close-up shows the back clip, the tag tucks in. A side card lists the look with stock per
// piece, or a checklist that ticks; `handle` marks where to hold a mannequin and where never to.

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const RED = '#E5483B';
type Cue = { at?: string; delay?: number };
type Part = 'bottom' | 'top' | 'layer' | 'shoes' | 'bag';

export const DocMannequin: React.FC<{ scene: Extract<Scene, { type: 'docmannequin' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const R = useLayout().isReel;
  const cue = (c: Cue | undefined, fb = Infinity) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const pop = (f: number) => (frame >= f ? spring({ frame: frame - f, fps, config: SPRING.pop }) : 0);
  const ease = (f: number, d = 14) => interpolate(frame - f, [0, d], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const look = scene.look;
  const parts: Part[] = ['bottom', 'top', 'layer', 'shoes', 'bag'];
  // a part is shown from the start if it is in `has`, or drops in on its `wear` cue
  const wearF = Object.fromEntries(parts.map((p) => [p, (scene.has ?? []).includes(p) ? -Infinity : cue((scene.wear ?? []).find((w) => w.part === p))])) as Record<Part, number>;
  const on = (p: Part) => (look[p] ? (wearF[p] === -Infinity ? 1 : ease(wearF[p], 12)) : 0);
  const drop = (p: Part) => (1 - on(p)) * -60;
  const issue = (k: 'creases' | 'baggy' | 'tag') => ((scene.issues ?? []).includes(k) ? 1 - ease(cue((scene.fixes ?? []).find((f) => f.issue === k)), 18) : 0);
  const creases = issue('creases'), baggy = issue('baggy'), tag = issue('tag');
  const steamF = cue((scene.fixes ?? []).find((f) => f.issue === 'creases'));
  const clipF = scene.clip ? cue(scene.clip) : Infinity;
  const handleF = scene.handle ? cue(scene.handle) : Infinity;
  const push = interpolate(frame, [0, duration], [1, 1.025], clamp);
  const M = R ? { x: 540, base: 1230, s: 1.3 } : { x: 600, base: 880, s: 1.02 };
  const k = 1 + 0.22 * baggy; // loose fit widens the kurta
  const top = look.top ?? '#7A1F2B';
  const trim = look.trim ?? '#E0A93B';
  const bottom = look.bottom ?? '#F1E6D2';
  const layer = look.layer ?? '#E0A93B';
  const shoes = look.shoes ?? '#B8862F';
  const bag = look.bag ?? '#C0392B';
  const flags = (scene.flags ?? []).map((f) => ({ ...f, f: cue(f) })).filter((f) => frame >= f.f);
  const P = R ? { x: 60, y: 1290, w: 960, h: 290 } : { x: 1080, y: 230, w: 680, h: 600 };
  const cards = scene.cards ?? [];
  const checks = scene.checks ?? [];
  return (
    <AbsoluteFill style={{ background: '#2A2621', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 38% 40%, #6B6153 0%, #2A2621 55%, #15130F 100%)' }} />
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 152, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime, zIndex: 3 }}>{scene.title.toUpperCase()}</div> : null}
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: R ? '50% 40%' : '35% 55%' }}>
        <svg width={R ? 1080 : 1920} height={R ? 1920 : 1080} style={{ position: 'absolute', left: 0, top: 0 }}>
          <defs>
            <linearGradient id="mbody" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#CFC9BF" /><stop offset="0.45" stopColor="#F6F3EE" /><stop offset="1" stopColor="#C7C0B4" /></linearGradient>
            <linearGradient id="mtop" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor={tone(top, 0.72)} /><stop offset="0.5" stopColor={tone(top, 1.1)} /><stop offset="1" stopColor={tone(top, 0.7)} /></linearGradient>
            <linearGradient id="mbot" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor={tone(bottom, 0.82)} /><stop offset="0.5" stopColor={tone(bottom, 1.05)} /><stop offset="1" stopColor={tone(bottom, 0.8)} /></linearGradient>
            <linearGradient id="mlay" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor={tone(layer, 1.12)} /><stop offset="1" stopColor={tone(layer, 0.8)} /></linearGradient>
            <radialGradient id="spotlight" cx="0.5" cy="0.2" r="0.7"><stop offset="0" stopColor="rgba(255,244,220,0.35)" /><stop offset="1" stopColor="rgba(255,244,220,0)" /></radialGradient>
            <pattern id="kmotif" width={22} height={22} patternUnits="userSpaceOnUse"><circle cx={11} cy={11} r={2.2} fill={trim} opacity={0.55} /></pattern>
            <clipPath id="clipcircle"><circle r={150} /></clipPath>
          </defs>
          {/* studio: backdrop, floor and light pool */}
          <ellipse cx={M.x} cy={M.base - 330 * M.s} rx={330 * M.s} ry={420 * M.s} fill="url(#spotlight)" />
          <ellipse cx={M.x} cy={M.base + 4} rx={170 * M.s} ry={22 * M.s} fill="rgba(0,0,0,0.35)" />
          <g transform={`translate(${M.x} ${M.base}) scale(${M.s})`}>
            {/* stand */}
            <ellipse cx={0} cy={-4} rx={92} ry={14} fill="#2F3238" />
            <ellipse cx={0} cy={-8} rx={86} ry={11} fill="#4A4E57" />
            <rect x={-4} y={-150} width={8} height={142} fill="#9AA0A8" />
            {/* body: legs, torso, arms, neck, head */}
            <path d="M -40 -350 L -8 -350 L -14 -24 L -34 -24 Z" fill="url(#mbody)" />
            <path d="M 8 -350 L 40 -350 L 34 -24 L 14 -24 Z" fill="url(#mbody)" />
            <path d="M -70 -525 Q 0 -540 70 -525 L 58 -470 L 48 -400 L 62 -345 Q 0 -330 -62 -345 L -48 -400 L -58 -470 Z" fill="url(#mbody)" />
            <path d="M -70 -522 Q -92 -470 -90 -400 L -86 -300" fill="none" stroke="url(#mbody)" strokeWidth={22} strokeLinecap="round" />
            <path d="M 70 -522 Q 96 -470 94 -410 L 104 -322" fill="none" stroke="url(#mbody)" strokeWidth={22} strokeLinecap="round" />
            <line x1={-86} y1={-492} x2={-62} y2={-500} stroke="rgba(0,0,0,0.15)" strokeWidth={2} />
            <rect x={-12} y={-560} width={24} height={36} rx={6} fill="url(#mbody)" />
            <ellipse cx={0} cy={-592} rx={27} ry={35} fill="url(#mbody)" />
            <ellipse cx={-8} cy={-604} rx={8} ry={12} fill="rgba(255,255,255,0.6)" />
            {/* churidar */}
            {on('bottom') > 0 ? (
              <g opacity={on('bottom')} transform={`translate(0 ${drop('bottom')})`}>
                <path d="M -44 -352 L -6 -352 L -12 -22 L -38 -22 Z" fill="url(#mbot)" />
                <path d="M 6 -352 L 44 -352 L 38 -22 L 12 -22 Z" fill="url(#mbot)" />
                {[0, 1, 2, 3, 4].map((j) => <g key={j}><path d={`M -38 ${-30 - j * 9} Q -25 ${-36 - j * 9} -12 ${-30 - j * 9}`} fill="none" stroke={tone(bottom, 0.7)} strokeWidth={2} /><path d={`M 12 ${-30 - j * 9} Q 25 ${-36 - j * 9} 38 ${-30 - j * 9}`} fill="none" stroke={tone(bottom, 0.7)} strokeWidth={2} /></g>)}
              </g>
            ) : null}
            {/* juttis */}
            {on('shoes') > 0 ? (
              <g opacity={on('shoes')} transform={`translate(0 ${drop('shoes') * 0.3})`}>
                {[-1, 1].map((d) => (
                  <g key={d}>
                    <path d={`M ${d * 25 - 22} -6 Q ${d * 25} -34 ${d * 25 + 22} -6 Q ${d * 25 + 30} 2 ${d * 25 + 34} -10 L ${d * 25 + 30} 2 L ${d * 25 - 24} 2 Z`} fill={shoes} stroke={tone(shoes, 0.6)} strokeWidth={2} />
                    {[0, 1, 2].map((j) => <circle key={j} cx={d * 25 - 8 + j * 8} cy={-12} r={2.2} fill="#F7E7B6" />)}
                  </g>
                ))}
              </g>
            ) : null}
            {/* kurta */}
            {on('top') > 0 ? (
              <g opacity={on('top')} transform={`translate(0 ${drop('top')}) scale(${k} 1)`}>
                <path d={`M -74 -528 Q 0 -544 74 -528 L 104 -470 L 92 -${400 + 30 * baggy} L 70 -462 L 62 -400 L 90 -180 L 6 -170 L 4 -260 L -4 -260 L -6 -170 L -90 -180 L -62 -400 L -70 -462 L -92 -${400 + 30 * baggy} L -104 -470 Z`} fill="url(#mtop)" />
                <path d={`M -74 -528 Q 0 -544 74 -528 L 104 -470 L 92 -${400 + 30 * baggy} L 70 -462 L 62 -400 L 90 -180 L 6 -170 L 4 -260 L -4 -260 L -6 -170 L -90 -180 L -62 -400 L -70 -462 L -92 -${400 + 30 * baggy} L -104 -470 Z`} fill="url(#kmotif)" />
                <path d="M -26 -536 Q 0 -490 26 -536" fill="none" stroke={trim} strokeWidth={8} />
                <line x1={0} y1={-510} x2={0} y2={-430} stroke={trim} strokeWidth={4} />
                <path d="M -90 -184 L -6 -174 L -6 -186 L -89 -196 Z" fill={trim} />
                <path d="M 90 -184 L 6 -174 L 6 -186 L 89 -196 Z" fill={trim} />
                <path d={`M -92 -${404 + 30 * baggy} L -104 -470 L -96 -472 L -84 -${406 + 30 * baggy} Z`} fill={trim} />
                <path d={`M 92 -${404 + 30 * baggy} L 104 -470 L 96 -472 L 84 -${406 + 30 * baggy} Z`} fill={trim} />
                {/* creases */}
                {creases > 0 ? [0, 1, 2, 3, 4, 5].map((j) => <path key={j} d={`M ${-50 + (j % 2) * 20} ${-440 + j * 40} q 12 -8 24 0 t 24 0 t 24 0`} fill="none" stroke={tone(top, 0.5)} strokeWidth={3} opacity={creases * 0.9} />) : null}
                {/* loose fit: extra folds at the sides */}
                {baggy > 0 ? [-1, 1].map((d) => <path key={d} d={`M ${d * 60} -440 q ${d * 10} 40 0 80 q ${-d * 10} 40 0 80`} fill="none" stroke={tone(top, 0.55)} strokeWidth={3} opacity={baggy} />) : null}
              </g>
            ) : null}
            {/* dupatta */}
            {on('layer') > 0 ? (
              <g opacity={on('layer')} transform={`translate(0 ${drop('layer')})`}>
                <path d="M -70 -528 Q -40 -540 -20 -530 L 70 -330 L 64 -300 L 44 -306 Z" fill="url(#mlay)" />
                <path d="M -70 -528 L -96 -470 L -110 -300 L -84 -296 L -72 -460 Z" fill={tone(layer, 0.82)} />
                <path d="M -20 -530 L 70 -330" stroke={tone(layer, 0.6)} strokeWidth={3} />
                <path d="M -110 -300 L -84 -296" stroke={top} strokeWidth={5} />
                {[0, 1, 2, 3].map((j) => <circle key={j} cx={-98 + j * 4} cy={-286 + j * 2} r={2.5} fill={top} />)}
              </g>
            ) : null}
            {/* potli bag in the left hand */}
            {on('bag') > 0 ? (
              <g opacity={on('bag')} transform={`translate(-86 ${-300 + drop('bag') * 0.5})`}>
                <path d="M 0 0 L -10 30 M 0 0 L 10 30" stroke="#C9A36A" strokeWidth={2} />
                <path d="M -14 30 Q -30 70 -10 82 L 10 82 Q 30 70 14 30 Q 0 24 -14 30 Z" fill={bag} />
                <path d="M -14 34 Q 0 42 14 34" fill="none" stroke="#F7E7B6" strokeWidth={3} />
                {[0, 1, 2].map((j) => <circle key={j} cx={-8 + j * 8} cy={60} r={2.4} fill="#F7E7B6" />)}
              </g>
            ) : null}
            {/* hanging price tag */}
            {tag > 0 && on('top') > 0.5 ? (
              <g opacity={tag} transform={`translate(${96 * k} ${-430 + (1 - tag) * 40})`}>
                <line x1={0} y1={0} x2={12} y2={40} stroke="#888" strokeWidth={2} />
                <rect x={0} y={40} width={30} height={46} rx={4} fill="#FFFFFF" stroke="#999" strokeWidth={2} transform="rotate(-8 15 63)" />
                <text x={15} y={68} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={13} fill={C.ink} transform="rotate(-8 15 63)">₹</text>
              </g>
            ) : null}
            {/* steamer sweep */}
            {frame >= steamF && frame < steamF + 40 ? (() => {
              const t = interpolate(frame - steamF, [0, 36], [0, 1], clamp);
              const y = -500 + t * 300;
              return (
                <g>
                  <rect x={110} y={y - 18} width={50} height={36} rx={10} fill="#E9ECEF" stroke="#8E939B" strokeWidth={3} />
                  <rect x={156} y={y - 6} width={60} height={12} rx={6} fill="#5B6270" />
                  {[0, 1, 2, 3, 4].map((j) => <circle key={j} cx={96 - j * 18 - (frame % 6)} cy={y - 10 + (j % 2) * 18} r={10 + j * 3} fill="rgba(255,255,255,0.55)" opacity={1 - j * 0.15} />)}
                </g>
              );
            })() : null}
            {/* where to hold, and where never to */}
            {frame >= handleF ? (() => {
              const p = ease(handleF, 12);
              return (
                <g opacity={p}>
                  <ellipse cx={0} cy={-430} rx={86} ry={110} fill="none" stroke={C.lime} strokeWidth={7} />
                  <ellipse cx={0} cy={-80} rx={40} ry={74} fill="none" stroke={C.lime} strokeWidth={7} />
                  {[{ x: 0, y: -592 }, { x: -88, y: -330 }, { x: 102, y: -340 }].map((q, j) => (
                    <g key={j} transform={`translate(${q.x} ${q.y})`}>
                      <circle r={34} fill="rgba(229,72,59,0.18)" stroke={RED} strokeWidth={6} />
                      <path d="M -14 -14 L 14 14 M 14 -14 L -14 14" stroke={RED} strokeWidth={7} strokeLinecap="round" />
                    </g>
                  ))}
                </g>
              );
            })() : null}
          </g>
          {/* back-clip close-up */}
          {frame >= clipF ? (() => {
            const p = Math.min(1, pop(clipF));
            const t = ease(clipF + 10, 18);
            const cx = R ? 860 : 900, cy = R ? 560 : 360;
            return (
              <g transform={`translate(${cx} ${cy}) scale(${p})`}>
                <line x1={-150} y1={60} x2={-(cx - M.x) + 40} y2={60 + (M.base - 430 * M.s - cy) * 0.5} stroke="#FFFFFF" strokeWidth={3} strokeDasharray="8 8" />
                <circle r={158} fill="#15130F" />
                <g clipPath="url(#clipcircle)">
                  <rect x={-160} y={-160} width={320} height={320} fill="#3A342C" />
                  <path d={`M ${-120 + 30 * t} -160 L ${120 - 30 * t} -160 L ${120 - 30 * t} 160 L ${-120 + 30 * t} 160 Z`} fill="url(#mtop)" />
                  <path d={`M -10 -160 L -10 160`} stroke={tone(top, 0.6)} strokeWidth={4} />
                  {/* the gathered fold and the clip */}
                  <path d={`M -30 -40 Q 0 ${-10 - 20 * t} 30 -40 L 26 60 Q 0 ${40 - 10 * t} -26 60 Z`} fill={tone(top, 0.8)} opacity={t} />
                  <g opacity={t} transform="translate(0 -8)">
                    <rect x={-26} y={-20} width={52} height={40} rx={6} fill="#20232A" />
                    <path d="M -18 -20 L -26 -52 M 18 -20 L 26 -52" stroke="#B8BEC6" strokeWidth={5} strokeLinecap="round" />
                  </g>
                  {[-1, 1].map((d) => <path key={d} d={`M ${d * 110} 100 L ${d * 50} 100`} stroke={C.lime} strokeWidth={6} markerEnd="" opacity={t} />)}
                </g>
                <circle r={158} fill="none" stroke={C.lime} strokeWidth={6} />
                <rect x={-96} y={130} width={192} height={40} rx={20} fill={C.lime} stroke={C.ink} strokeWidth={3} />
                <text y={157} textAnchor="middle" fontFamily={FONT} fontWeight={850} fontSize={20} fill={C.ink}>{scene.clipLabel ?? 'Peeche clip'}</text>
              </g>
            );
          })() : null}
        </svg>
        {/* side card: the look with stock per piece, or a checklist */}
        {cards.length || checks.length ? (
          <div style={{ position: 'absolute', left: P.x, top: P.y, width: P.w, minHeight: R ? undefined : 200, background: '#FBF8F1', borderRadius: 16, boxShadow: '0 30px 50px -24px rgba(0,0,0,0.8)', padding: R ? '18px 22px' : '24px 28px', boxSizing: 'border-box', opacity: Math.min(1, ease(0, 10)) }}>
            <div style={{ fontSize: R ? 24 : 22, fontWeight: 850, letterSpacing: '0.14em', color: '#7A6A55', marginBottom: R ? 10 : 14 }}>{(scene.cardTitle ?? 'THE LOOK').toUpperCase()}</div>
            <div style={{ display: R ? 'grid' : 'block', gridTemplateColumns: R ? '1fr 1fr' : undefined, columnGap: 18 }}>
              {cards.map((cd, j) => {
                const f = cue(cd, 6 + j * 6);
                const p = Math.min(1, pop(f));
                const sw = cd.part ? ({ bottom, top, layer, shoes, bag } as Record<string, string>)[cd.part] : cd.color ?? '#999';
                return (
                  <div key={j} style={{ display: 'flex', alignItems: 'center', gap: 14, padding: R ? '6px 0' : '9px 0', borderBottom: '2px solid #ECE4D6', opacity: p, transform: `translateX(${(1 - p) * 20}px)` }}>
                    <span style={{ width: R ? 38 : 44, height: R ? 38 : 44, borderRadius: 10, background: sw, border: '3px solid rgba(0,0,0,0.15)', flexShrink: 0 }} />
                    <span style={{ flex: 1, fontSize: R ? 25 : 26, fontWeight: 800, color: C.ink }}>{cd.label}</span>
                    {cd.stock ? <span style={{ background: cd.stock === 'none' ? RED : '#2E8B57', color: '#FFFFFF', borderRadius: 14, padding: '3px 12px', fontSize: R ? 18 : 18, fontWeight: 850, whiteSpace: 'nowrap', opacity: frame >= (cd.stockOn ? cue(cd.stockOn) : f) ? 1 : 0 }}>{cd.stock === 'none' ? 'Stock nahi' : `Stock ✓ ${cd.stock}`}</span> : null}
                  </div>
                );
              })}
              {checks.map((ck, j) => {
                const f = cue(ck);
                const done = frame >= f;
                return (
                  <div key={j} style={{ display: 'flex', alignItems: 'center', gap: 14, padding: R ? '6px 0' : '10px 0', borderBottom: '2px solid #ECE4D6' }}>
                    <span style={{ width: R ? 34 : 38, height: R ? 34 : 38, borderRadius: 8, border: `3px solid ${done ? '#2E8B57' : '#B9AE9C'}`, background: done ? '#2E8B57' : 'transparent', color: '#FFFFFF', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 24, fontWeight: 900, flexShrink: 0, transform: `scale(${done ? 0.8 + 0.2 * Math.min(1, pop(f)) : 1})` }}>{done ? '✓' : ''}</span>
                    <span style={{ fontSize: R ? 25 : 27, fontWeight: 800, color: done ? C.ink : '#9B917F' }}>{ck.text}</span>
                  </div>
                );
              })}
            </div>
          </div>
        ) : null}
        {/* hold labels */}
        {frame >= handleF ? (
          <>
            <div style={{ position: 'absolute', left: M.x + 120 * M.s, top: M.base - 470 * M.s, background: C.lime, color: C.ink, border: `3px solid ${C.ink}`, borderRadius: 20, padding: '5px 16px', fontSize: R ? 26 : 24, fontWeight: 860, whiteSpace: 'nowrap', opacity: ease(handleF + 6, 8) }}>Body + stand se pakdiye</div>
            <div style={{ position: 'absolute', left: M.x + 60 * M.s, top: M.base - 650 * M.s, background: RED, color: '#FFFFFF', border: `3px solid ${C.ink}`, borderRadius: 20, padding: '5px 16px', fontSize: R ? 26 : 24, fontWeight: 860, whiteSpace: 'nowrap', opacity: ease(handleF + 12, 8) }}>Haath / sar se nahi</div>
          </>
        ) : null}
      </div>
      <div style={{ position: 'absolute', ...(R ? { left: 40, right: 40, top: 1612 } : { left: 0, right: 0, top: 892 }), display: 'flex', justifyContent: 'center', gap: 12, flexWrap: 'wrap', zIndex: 6 }}>
        {flags.slice(R ? -2 : -3).map((f, j) => { const p = pop(f.f); return <span key={j} style={{ background: f.tone === 'red' ? RED : f.tone === 'amber' ? '#F2B84B' : C.lime, color: f.tone === 'red' ? '#FFFFFF' : C.ink, border: `3px solid ${C.ink}`, borderRadius: 20, padding: '5px 16px', fontSize: R ? 26 : 22, fontWeight: 860, opacity: Math.min(1, p * 1.5), transform: `scale(${0.6 + 0.4 * Math.min(1, p)})`, whiteSpace: 'nowrap' }}>{f.text}</span>; })}
      </div>
    </AbsoluteFill>
  );
};
