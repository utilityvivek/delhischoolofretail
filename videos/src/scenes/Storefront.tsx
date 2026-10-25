import React from 'react';
import { AbsoluteFill, Easing, interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import type { Scene } from '../types';
import { tone } from './Colour';

// A mall storefront drawn in detail: lit fascia, a window with a track of spotlights and an entrance doorway that
// looks into the store. The window is `messy` (crowded rail, crooked old sale posters, smudged glass, a dead spot)
// until `fix`, then a festive three-mannequin set on a backdrop with one clean offer card. Overlays on cue: the
// triangle, the focal spotlight, the eye-level line, a glass wipe, the lights coming on; the doorway is blocked with
// cartons until `clear`, then shows the empty `zone` just inside and a display `table` a few steps in; shoppers
// walk past and, after `stop`, pause at the window and one walks in. The facade is drawn in a 1600 x 700 space.

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const RED = '#E5483B';
type Cue = { at?: string; delay?: number };
const FW = 1600, FH = 700;
const WIN = { x: 40, y: 120, w: 930, h: 520 };
const DOOR = { x: 1060, y: 120, w: 500, h: 520 };
const FLOOR_Y = WIN.y + WIN.h; // window sill / mall floor line
const rnd = (seed: number) => { const x = Math.sin(seed * 9301 + 49297) * 233280; return x - Math.floor(x); };

// an abstract mannequin; h is the total height in px, standing on (x, base)
const Mannequin: React.FC<{ x: number; base: number; h: number; kind: 'kurta' | 'dress' | 'jacket' | 'shirt'; main: string; second?: string; o?: number; pose?: number }> = ({ x, base, h, kind, main, second = '#E9C46A', o = 1, pose = 0 }) => {
  const s = h / 300;
  const skin = 'url(#mskin)';
  const gid = `mg-${main.slice(1)}`;
  return (
    <g transform={`translate(${x} ${base}) scale(${s})`} opacity={o}>
      <defs><linearGradient id={gid} x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor={tone(main, 0.78)} /><stop offset="0.5" stopColor={tone(main, 1.12)} /><stop offset="1" stopColor={tone(main, 0.74)} /></linearGradient></defs>
      <ellipse cx={0} cy={0} rx={46} ry={8} fill="rgba(0,0,0,0.22)" />
      <rect x={-26} y={-8} width={52} height={8} rx={4} fill="#3A3D44" />
      <rect x={-2.5} y={-40} width={5} height={34} fill="#8C9099" />
      {/* legs */}
      {kind !== 'dress' ? (
        <g>
          <path d="M -15 -150 L -2 -150 L -5 -42 L -16 -42 Z" fill={kind === 'kurta' ? tone(main, 1.25) : '#2E3440'} />
          <path d="M 2 -150 L 15 -150 L 16 -42 L 5 -42 Z" fill={kind === 'kurta' ? tone(main, 1.15) : '#272C36'} />
        </g>
      ) : <g><rect x={-11} y={-110} width={7} height={70} fill={skin} /><rect x={4} y={-110} width={7} height={70} fill={skin} /></g>}
      {/* torso garment */}
      {kind === 'kurta' ? (
        <g>
          <path d="M -30 -248 Q 0 -256 30 -248 L 36 -205 L 40 -112 Q 0 -104 -40 -112 L -36 -205 Z" fill={`url(#${gid})`} />
          <path d="M -3 -250 L 3 -250 L 2 -150 L -2 -150 Z" fill={tone(main, 0.7)} />
          {[-232, -218, -204].map((y) => <circle key={y} cx={0} cy={y} r={2.2} fill={second} />)}
          <path d="M -40 -114 Q 0 -106 40 -114 L 40 -120 Q 0 -112 -40 -120 Z" fill={second} />
          {/* dupatta */}
          <path d="M 22 -250 Q 48 -200 34 -120 L 46 -118 Q 60 -205 30 -254 Z" fill={second} opacity={0.92} />
        </g>
      ) : kind === 'dress' ? (
        <g>
          <path d="M -24 -248 Q 0 -256 24 -248 L 28 -200 L 52 -108 Q 0 -98 -52 -108 L -28 -200 Z" fill={`url(#${gid})`} />
          <path d="M -28 -200 Q 0 -192 28 -200 L 28 -192 Q 0 -184 -28 -192 Z" fill={second} />
        </g>
      ) : (
        <g>
          <path d="M -30 -248 Q 0 -256 30 -248 L 34 -150 L -34 -150 Z" fill={kind === 'jacket' ? '#F1EADB' : `url(#${gid})`} />
          {kind === 'jacket' ? (
            <g>
              <path d="M -32 -246 L -6 -250 L -2 -150 L -34 -150 Z" fill={`url(#${gid})`} />
              <path d="M 32 -246 L 6 -250 L 2 -150 L 34 -150 Z" fill={`url(#${gid})`} />
              <path d="M -6 -250 L 0 -238 L 6 -250" fill="none" stroke={second} strokeWidth={3} />
              {[-226, -206, -186, -166].map((y) => <circle key={y} cx={-4} cy={y} r={2.4} fill={second} />)}
            </g>
          ) : <line x1={0} y1={-248} x2={0} y2={-150} stroke={tone(main, 0.7)} strokeWidth={2} />}
        </g>
      )}
      {/* arms */}
      <path d={`M -30 -244 Q -44 -210 ${-40 - pose * 6} -160`} fill="none" stroke={kind === 'dress' ? '#E7E2DA' : tone(main, 0.92)} strokeWidth={11} strokeLinecap="round" />
      <path d={`M 30 -244 Q 46 -214 ${36 + pose * 10} ${-168 - pose * 20}`} fill="none" stroke={kind === 'dress' ? '#E7E2DA' : tone(main, 0.92)} strokeWidth={11} strokeLinecap="round" />
      {/* neck and head */}
      <rect x={-6} y={-266} width={12} height={18} fill={skin} />
      <ellipse cx={0} cy={-286} rx={15} ry={20} fill={skin} />
      <ellipse cx={-5} cy={-292} rx={5} ry={7} fill="rgba(255,255,255,0.55)" />
    </g>
  );
};

// a shopper walking (side view), p = walk phase
const Shopper: React.FC<{ x: number; y: number; s: number; col: string; dir: number; p: number; bag?: string }> = ({ x, y, s, col, dir, p, bag }) => {
  const sw = Math.sin(p) * 14;
  return (
    <g transform={`translate(${x} ${y}) scale(${s * dir} ${s})`}>
      <line x1={-4} y1={-60} x2={-4 + sw} y2={0} stroke="#2E3440" strokeWidth={10} strokeLinecap="round" />
      <line x1={4} y1={-60} x2={4 - sw} y2={0} stroke="#3B4252" strokeWidth={10} strokeLinecap="round" />
      <rect x={-16} y={-128} width={32} height={74} rx={14} fill={col} />
      <line x1={0} y1={-118} x2={-sw * 0.8} y2={-70} stroke={tone(col, 0.8)} strokeWidth={9} strokeLinecap="round" />
      {bag ? <rect x={-sw * 0.8 - 12} y={-72} width={24} height={26} rx={3} fill={bag} /> : null}
      <circle cx={0} cy={-146} r={15} fill="#C98B62" />
      <path d="M -15 -150 Q 0 -168 15 -150 Q 6 -158 -15 -150 Z" fill="#2A2522" />
    </g>
  );
};

export const DocStorefront: React.FC<{ scene: Extract<Scene, { type: 'docstorefront' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const R = useLayout().isReel;
  const cue = (c: Cue | undefined, fb = Infinity) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const pop = (f: number) => (frame >= f ? spring({ frame: frame - f, fps, config: SPRING.pop }) : 0);
  const ease = (f: number, d = 14) => interpolate(frame - f, [0, d], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const fixP = scene.window === 'messy' ? ease(cue(scene.fix), 24) : 1;
  const lightsP = scene.lights ? ease(cue(scene.lights), 10) : scene.window === 'messy' ? fixP : 1;
  const clearP = scene.door === 'blocked' ? ease(cue(scene.clear), 20) : 1;
  const zoneP = scene.zone ? ease(cue(scene.zone), 14) : 0;
  const tableP = scene.table ? ease(cue(scene.table), 14) : 0;
  const triP = scene.triangle ? ease(cue(scene.triangle), 20) : 0;
  const focalP = scene.focal ? ease(cue(scene.focal), 14) : 0;
  const eyeP = scene.eyeline ? ease(cue(scene.eyeline), 16) : 0;
  const wipeF = scene.wipe ? cue(scene.wipe) : Infinity;
  const wipeP = ease(wipeF, 26);
  const smudge = scene.window === 'messy' ? Math.max(1 - fixP, scene.wipe ? 1 - wipeP : 0) : (scene.wipe ? 1 - wipeP : 0);
  // camera: frame the whole facade, the window or the door
  const shots = [{ target: scene.focus ?? (R ? 'window' : 'all'), f: -100 }, ...(scene.camera ?? []).map((c) => ({ target: c.target, f: cue(c) }))];
  const view = (t: string) => {
    if (!R) return t === 'window' ? { cx: WIN.x + WIN.w / 2, cy: FH / 2 - 8, s: 1.3 } : t === 'door' ? { cx: DOOR.x + DOOR.w / 2, cy: FH / 2 + 4, s: 1.45 } : { cx: FW / 2, cy: FH / 2 - 26, s: 0.88 };
    return t === 'door' ? { cx: DOOR.x + DOOR.w / 2, cy: FH / 2 + 30, s: 1.75 } : t === 'all' ? { cx: FW / 2, cy: FH / 2, s: 0.66 } : { cx: WIN.x + WIN.w / 2, cy: FH / 2 + 20, s: 1.12 };
  };
  let cam = view(shots[0].target);
  for (let k = 1; k < shots.length; k++) {
    if (frame < shots[k].f) break;
    const t = ease(shots[k].f, 24);
    const a = cam, b = view(shots[k].target);
    cam = { cx: a.cx + (b.cx - a.cx) * t, cy: a.cy + (b.cy - a.cy) * t, s: a.s + (b.s - a.s) * t };
  }
  const drift = interpolate(frame, [0, duration], [1, 1.02], clamp);
  const VP = R ? { x: 0, y: 330, w: 1080, h: 1240 } : { x: 0, y: 140, w: 1920, h: 760 };
  const sc = cam.s * drift * (R ? 1 : 1.1);
  const tx = VP.x + VP.w / 2 - cam.cx * sc, ty = VP.y + VP.h / 2 - cam.cy * sc;
  // window set
  const theme = scene.theme ?? { main: '#7A1F2B', second: '#E0A93B', third: '#1F3B63', name: 'FESTIVE EDIT' };
  const M = [
    { x: WIN.x + 230, base: FLOOR_Y - 26, h: 300, kind: 'dress' as const, main: '#C8553D', second: theme.second },
    { x: WIN.x + 465, base: FLOOR_Y - 92, h: 330, kind: 'kurta' as const, main: theme.main, second: theme.second },
    { x: WIN.x + 700, base: FLOOR_Y - 52, h: 312, kind: 'jacket' as const, main: theme.third, second: theme.second },
  ];
  const heads = M.map((m) => ({ x: m.x, y: m.base - m.h * (286 / 300) }));
  const spots = [WIN.x + 230, WIN.x + 465, WIN.x + 700];
  const deadSpot = scene.window === 'messy' ? 1 : -1;
  // shoppers
  const walkers = scene.walkers ?? 0;
  const stopF = cue(scene.stop);
  const shoppers = Array.from({ length: walkers }, (_, k) => {
    const speed = 2.2 + rnd(k + 3) * 1.2;
    const dir = k % 2 ? -1 : 1;
    const start = (rnd(k * 7 + 1) * 1.4 - 0.2) * FW;
    let x = start + dir * frame * speed;
    const span = FW + 400;
    x = ((x + 200) % span + span) % span - 200;
    const cols = ['#4F7CAC', '#C8553D', '#6A8E5A', '#8C6BB1', '#D9A441', '#3E5C76'];
    let walking = true;
    let y = FH + 40 + (k % 3) * 12;
    // after `stop`, the first two stop in front of the window, the third walks into the door
    if (frame >= stopF && k < 3) {
      const t = ease(stopF + k * 6, 40);
      const tgt = k === 2 ? DOOR.x + DOOR.w / 2 : WIN.x + 300 + k * 320;
      const xs = x;
      x = xs + (tgt - xs) * t;
      if (k === 2) y = y - ease(stopF + 46, 30) * 110;
      walking = t < 1 || k === 2;
    }
    return { x, y, col: cols[k % cols.length], dir: k < 2 && frame >= stopF ? -1 : dir, p: walking ? frame * 0.35 + k : 0, s: k === 2 && frame >= stopF + 46 ? 1 - ease(stopF + 46, 30) * 0.35 : 1, o: k === 2 && frame >= stopF + 46 ? 1 - ease(stopF + 70, 12) : 1, bag: k % 2 ? '#E9C46A' : undefined };
  });
  const callouts = (scene.callouts ?? []).map((c) => ({ ...c, f: cue(c) })).filter((c) => frame >= c.f);
  const flags = (scene.flags ?? []).map((f) => ({ ...f, f: cue(f) })).filter((f) => frame >= f.f);
  return (
    <AbsoluteFill style={{ background: '#1C1A17', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 35%, #4B463E 0%, #15130F 100%)' }} />
      {scene.title ? <div style={{ position: 'absolute', left: 0, right: 0, top: R ? 250 : 152, textAlign: 'center', fontSize: R ? 28 : 24, fontWeight: 800, letterSpacing: '0.2em', color: C.lime, zIndex: 3 }}>{scene.title.toUpperCase()}</div> : null}
      <svg width={R ? 1080 : 1920} height={R ? 1920 : 1080} style={{ position: 'absolute', left: 0, top: 0 }}>
        <defs>
          <linearGradient id="mskin" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#D7D2CA" /><stop offset="0.5" stopColor="#F4F1EC" /><stop offset="1" stopColor="#C9C3B9" /></linearGradient>
          <linearGradient id="mg1" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor={tone(theme.main, 0.78)} /><stop offset="0.5" stopColor={tone(theme.main, 1.12)} /><stop offset="1" stopColor={tone(theme.main, 0.74)} /></linearGradient>
          <linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="rgba(255,255,255,0.18)" /><stop offset="0.35" stopColor="rgba(255,255,255,0.02)" /><stop offset="0.5" stopColor="rgba(255,255,255,0.12)" /><stop offset="0.65" stopColor="rgba(255,255,255,0.0)" /></linearGradient>
          <radialGradient id="beam" cx="0.5" cy="0" r="1"><stop offset="0" stopColor="rgba(255,244,214,0.75)" /><stop offset="1" stopColor="rgba(255,244,214,0)" /></radialGradient>
          <linearGradient id="fascia" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#24272D" /><stop offset="1" stopColor="#15171B" /></linearGradient>
          <linearGradient id="interior" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#F3EFE6" /><stop offset="1" stopColor="#D8D0C0" /></linearGradient>
          <linearGradient id="backdrop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={tone(theme.main, 0.9)} /><stop offset="1" stopColor={tone(theme.main, 0.55)} /></linearGradient>
          <pattern id="motif" width={46} height={46} patternUnits="userSpaceOnUse"><circle cx={23} cy={23} r={4} fill={theme.second} opacity={0.35} /><path d="M 23 8 L 27 23 L 23 38 L 19 23 Z" fill={theme.second} opacity={0.18} /></pattern>
          <clipPath id="winclip"><rect x={WIN.x} y={WIN.y} width={WIN.w} height={WIN.h} /></clipPath>
          <clipPath id="doorclip"><rect x={DOOR.x} y={DOOR.y} width={DOOR.w} height={DOOR.h} /></clipPath>
        </defs>
        <g transform={`translate(${tx} ${ty}) scale(${sc})`}>
          {/* mall floor and facade */}
          <rect x={-600} y={FLOOR_Y} width={FW + 1200} height={400} fill="#BDB6A8" />
          {Array.from({ length: 14 }, (_, k) => <line key={k} x1={-600 + k * 220} y1={FLOOR_Y} x2={-800 + k * 260} y2={FLOOR_Y + 400} stroke="rgba(255,255,255,0.25)" strokeWidth={2} />)}
          <rect x={-600} y={-300} width={FW + 1200} height={FLOOR_Y + 300} fill="#3B372F" />
          <rect x={0} y={0} width={FW} height={FLOOR_Y} fill="#E9E4DA" />
          <rect x={0} y={0} width={FW} height={96} fill="url(#fascia)" />
          <text x={FW / 2} y={64} textAnchor="middle" fontFamily={FONT} fontWeight={850} fontSize={46} letterSpacing="0.32em" fill="#F7E7B6" style={{ filter: 'drop-shadow(0 0 8px rgba(255,214,120,0.6))' }}>{scene.store ?? 'DSR FASHION'}</text>
          <rect x={0} y={96} width={FW} height={8} fill="#C9A36A" />
          {/* window box */}
          <g clipPath="url(#winclip)">
            <rect x={WIN.x} y={WIN.y} width={WIN.w} height={WIN.h} fill={fixP > 0.5 ? 'url(#backdrop)' : '#CFC8BA'} />
            <rect x={WIN.x} y={WIN.y} width={WIN.w} height={WIN.h} fill="url(#motif)" opacity={fixP} />
            {/* marigold strings */}
            {fixP > 0 ? [0.12, 0.3, 0.7, 0.88].map((fx, k) => (
              <g key={k} opacity={fixP}>
                {Array.from({ length: 9 }, (_, j) => <circle key={j} cx={WIN.x + WIN.w * fx} cy={WIN.y + 40 + j * 24} r={11} fill={j % 2 ? '#F2A33A' : '#E8862A'} />)}
                <circle cx={WIN.x + WIN.w * fx} cy={WIN.y + 40 + 9 * 24} r={7} fill="#C0392B" />
              </g>
            )) : null}
            {/* window floor and plinths */}
            <rect x={WIN.x} y={FLOOR_Y - 30} width={WIN.w} height={30} fill={fixP > 0.5 ? '#2B1A14' : '#9C9384'} />
            <g opacity={fixP}>
              <rect x={WIN.x + 395} y={FLOOR_Y - 92} width={140} height={64} rx={4} fill={theme.second} />
              <rect x={WIN.x + 395} y={FLOOR_Y - 92} width={140} height={10} fill={tone(theme.second, 1.2)} />
              <rect x={WIN.x + 640} y={FLOOR_Y - 52} width={120} height={24} rx={3} fill={tone(theme.second, 0.8)} />
              <rect x={WIN.x + 120} y={FLOOR_Y - 26} width={230} height={14} rx={7} fill="#E8D9B8" opacity={0.6} />
            </g>
            {/* neat set */}
            {M.map((m, k) => <Mannequin key={k} {...m} o={fixP} pose={k === 1 ? 1 : 0} />)}
            {/* offer card */}
            <g opacity={fixP} transform={`translate(${WIN.x + WIN.w - 190} ${FLOOR_Y - 150})`}>
              <rect width={150} height={110} rx={6} fill="#FBF6EA" stroke={theme.second} strokeWidth={4} />
              <text x={75} y={36} textAnchor="middle" fontFamily={FONT} fontWeight={850} fontSize={17} fill={theme.main} letterSpacing="0.1em">{theme.name}</text>
              <line x1={20} x2={130} y1={48} y2={48} stroke={theme.second} strokeWidth={2} />
              <text x={75} y={74} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={16} fill="#3B3B3B">Upto 30% off</text>
              <text x={75} y={96} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={13} fill="#6B6B6B">{scene.offerDate ?? '1 – 15 Nov'}</text>
            </g>
            {/* messy set */}
            {fixP < 1 ? (
              <g opacity={1 - fixP}>
                <line x1={WIN.x + 60} x2={WIN.x + WIN.w - 60} y1={WIN.y + 70} y2={WIN.y + 70} stroke="#8E939B" strokeWidth={6} />
                {Array.from({ length: 13 }, (_, k) => {
                  const x = WIN.x + 90 + k * 60 + (rnd(k) - 0.5) * 20;
                  const cols = ['#C8553D', '#4F7CAC', '#E9C46A', '#6A8E5A', '#8C6BB1', '#2E3440', '#D98C5F'];
                  const c = cols[k % cols.length];
                  return <g key={k} transform={`rotate(${(rnd(k + 9) - 0.5) * 16} ${x} ${WIN.y + 70})`}><path d={`M ${x - 26} ${WIN.y + 86} L ${x} ${WIN.y + 74} L ${x + 26} ${WIN.y + 86} L ${x + 22} ${WIN.y + 250 + rnd(k) * 60} L ${x - 22} ${WIN.y + 250 + rnd(k) * 60} Z`} fill={c} stroke={tone(c, 0.7)} strokeWidth={2} /></g>;
                })}
                <Mannequin x={WIN.x + 160} base={FLOOR_Y - 30} h={280} kind="shirt" main="#6A8E5A" />
                <Mannequin x={WIN.x + 780} base={FLOOR_Y - 30} h={270} kind="dress" main="#4F7CAC" />
                {Array.from({ length: 7 }, (_, k) => <rect key={k} x={WIN.x + 330 + (rnd(k + 4) - 0.5) * 60} y={FLOOR_Y - 46 - k * 16} width={130} height={16} rx={4} fill={['#C8553D', '#E9C46A', '#4F7CAC', '#2E3440'][k % 4]} transform={`rotate(${(rnd(k + 2) - 0.5) * 10} ${WIN.x + 395} ${FLOOR_Y - 40 - k * 16})`} />)}
                {[{ x: 520, y: 140, r: -9, t: 'SALE 50%' }, { x: 640, y: 300, r: 7, t: 'END OF SEASON' }, { x: 90, y: 330, r: -5, t: 'FLAT 40%' }].map((p, k) => (
                  <g key={k} transform={`translate(${WIN.x + p.x} ${WIN.y + p.y}) rotate(${p.r})`}>
                    <rect width={210} height={84} fill="#F3E9C9" opacity={0.9} />
                    <rect x={6} y={6} width={198} height={72} fill="none" stroke="#C0392B" strokeWidth={3} opacity={0.6} />
                    <text x={105} y={54} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={26} fill="#C0392B" opacity={0.65}>{p.t}</text>
                    <rect x={80} y={-8} width={50} height={16} fill="rgba(230,220,190,0.8)" />
                  </g>
                ))}
              </g>
            ) : null}
            {/* light beams */}
            {spots.map((x, k) => {
              const on = k === deadSpot ? Math.min(lightsP, fixP) : lightsP * 0.4 + 0.6 * (scene.window === 'messy' ? Math.max(fixP, 0.6) : 1);
              const hot = focalP > 0 && k === 1 ? 1 + focalP * 0.6 : 1;
              return <path key={k} d={`M ${x - 14} ${WIN.y + 8} L ${x - 140} ${FLOOR_Y} L ${x + 140} ${FLOOR_Y} L ${x + 14} ${WIN.y + 8} Z`} fill="url(#beam)" opacity={Math.min(1, 0.55 * on * hot)} />;
            })}
            {focalP > 0 ? <ellipse cx={M[1].x} cy={FLOOR_Y - 92} rx={110} ry={16} fill="rgba(255,240,200,0.7)" opacity={focalP} /> : null}
            {/* glass: reflections and smudges */}
            <rect x={WIN.x} y={WIN.y} width={WIN.w} height={WIN.h} fill="url(#glass)" />
            {smudge > 0 ? [0, 1, 2, 3, 4].map((k) => <ellipse key={k} cx={WIN.x + 120 + k * 170} cy={WIN.y + 200 + (k % 2) * 160} rx={70} ry={40} fill="rgba(150,140,120,0.35)" opacity={smudge} />) : null}
            {frame >= wipeF && wipeP < 1 ? <rect x={WIN.x - 200 + wipeP * (WIN.w + 400)} y={WIN.y} width={120} height={WIN.h} fill="rgba(255,255,255,0.45)" transform={`skewX(-18)`} /> : null}
          </g>
          {/* window frame and light track */}
          <rect x={WIN.x - 8} y={WIN.y - 8} width={WIN.w + 16} height={WIN.h + 16} fill="none" stroke="#2A2D33" strokeWidth={16} />
          <rect x={WIN.x} y={WIN.y + 2} width={WIN.w} height={10} fill="#1E2025" />
          {spots.map((x, k) => <g key={k}><rect x={x - 14} y={WIN.y + 6} width={28} height={18} rx={4} fill="#2B2E35" /><circle cx={x} cy={WIN.y + 24} r={6} fill={k === deadSpot && Math.min(lightsP, fixP) < 0.5 ? '#555' : '#FFF4CF'} /></g>)}
          {/* door */}
          <g clipPath="url(#doorclip)">
            <rect x={DOOR.x} y={DOOR.y} width={DOOR.w} height={DOOR.h} fill="url(#interior)" />
            <rect x={DOOR.x} y={DOOR.y} width={DOOR.w} height={170} fill="#EDE7DB" />
            {/* back racks inside */}
            {[0, 1, 2, 3].map((k) => <g key={k}>{Array.from({ length: 6 }, (_, j) => <rect key={j} x={DOOR.x + 40 + k * 115 + j * 14} y={DOOR.y + 150} width={12} height={90} rx={3} fill={['#7A1F2B', '#E0A93B', '#1F3B63', '#C8553D'][k]} opacity={0.85} />)}<rect x={DOOR.x + 34 + k * 115} y={DOOR.y + 146} width={96} height={5} fill="#8E939B" /></g>)}
            {/* floor perspective */}
            <path d={`M ${DOOR.x} ${DOOR.y + 250} L ${DOOR.x + DOOR.w} ${DOOR.y + 250} L ${DOOR.x + DOOR.w} ${FLOOR_Y} L ${DOOR.x} ${FLOOR_Y} Z`} fill="#D9D1C2" />
            {Array.from({ length: 7 }, (_, k) => <line key={k} x1={DOOR.x + DOOR.w / 2 + (k - 3) * 40} y1={DOOR.y + 250} x2={DOOR.x + DOOR.w / 2 + (k - 3) * 130} y2={FLOOR_Y} stroke="rgba(0,0,0,0.08)" strokeWidth={2} />)}
            {[0.3, 0.55, 0.8].map((t, k) => <line key={k} x1={DOOR.x} x2={DOOR.x + DOOR.w} y1={DOOR.y + 250 + t * (FLOOR_Y - DOOR.y - 250)} y2={DOOR.y + 250 + t * (FLOOR_Y - DOOR.y - 250)} stroke="rgba(0,0,0,0.07)" strokeWidth={2} />)}
            {/* display table a few steps in */}
            {tableP > 0 ? (
              <g opacity={tableP} transform={`translate(${DOOR.x + DOOR.w / 2} ${DOOR.y + 300})`}>
                <rect x={-120} y={-6} width={240} height={14} rx={3} fill="#B88A5C" />
                <rect x={-110} y={8} width={10} height={60} fill="#7E5B3A" /><rect x={100} y={8} width={10} height={60} fill="#7E5B3A" />
                {[-80, -20, 40].map((x, k) => <g key={k}>{[0, 1, 2, 3].map((j) => <rect key={j} x={x} y={-18 - j * 12} width={50} height={11} rx={3} fill={[theme.main, theme.second, theme.third][k]} opacity={1 - j * 0.04} />)}</g>)}
                <rect x={-50} y={-92} width={100} height={30} rx={4} fill="#FBF6EA" stroke={theme.second} strokeWidth={3} />
                <text y={-71} textAnchor="middle" fontFamily={FONT} fontWeight={850} fontSize={14} fill={theme.main}>NEW ARRIVALS</text>
              </g>
            ) : null}
            {/* the empty zone just inside */}
            {zoneP > 0 ? (
              <g opacity={zoneP}>
                <path d={`M ${DOOR.x + 30} ${FLOOR_Y - 120} L ${DOOR.x + DOOR.w - 30} ${FLOOR_Y - 120} L ${DOOR.x + DOOR.w} ${FLOOR_Y} L ${DOOR.x} ${FLOOR_Y} Z`} fill="rgba(201,247,58,0.28)" stroke={C.lime} strokeWidth={5} strokeDasharray="16 10" />
              </g>
            ) : null}
            {/* cartons and a trolley blocking the doorway */}
            {clearP < 1 ? (
              <g opacity={1 - clearP} transform={`translate(${clearP * 300} 0)`}>
                {[{ x: 40, y: 0, w: 150, h: 110 }, { x: 60, y: -96, w: 120, h: 96 }, { x: 210, y: 0, w: 130, h: 90 }].map((b, k) => (
                  <g key={k} transform={`translate(${DOOR.x + b.x} ${FLOOR_Y - b.h + b.y})`}>
                    <rect width={b.w} height={b.h} fill="#C79B66" stroke="#8E6A43" strokeWidth={3} />
                    <rect x={b.w / 2 - 14} width={28} height={b.h} fill="rgba(240,220,170,0.7)" />
                  </g>
                ))}
                <g transform={`translate(${DOOR.x + 370} ${FLOOR_Y - 150})`}>
                  <rect width={100} height={110} fill="none" stroke="#6B7078" strokeWidth={6} />
                  <line x1={0} y1={55} x2={100} y2={55} stroke="#6B7078" strokeWidth={4} />
                  <circle cx={15} cy={130} r={12} fill="#2E3440" /><circle cx={85} cy={130} r={12} fill="#2E3440" />
                </g>
              </g>
            ) : null}
          </g>
          {/* door frame and open glass doors */}
          <rect x={DOOR.x - 8} y={DOOR.y - 8} width={DOOR.w + 16} height={DOOR.h + 8} fill="none" stroke="#2A2D33" strokeWidth={16} />
          <rect x={DOOR.x + 4} y={DOOR.y + 4} width={56} height={DOOR.h - 4} fill="rgba(200,225,235,0.35)" stroke="#9AA0A8" strokeWidth={4} />
          <rect x={DOOR.x + DOOR.w - 60} y={DOOR.y + 4} width={56} height={DOOR.h - 4} fill="rgba(200,225,235,0.35)" stroke="#9AA0A8" strokeWidth={4} />
          <rect x={DOOR.x + 40} y={FLOOR_Y - 8} width={DOOR.w - 80} height={10} rx={4} fill="#4A4038" />
          {/* overlays: eye line, triangle, focal ring */}
          {eyeP > 0 ? (
            <g opacity={eyeP}>
              <line x1={WIN.x - 30} x2={WIN.x + (WIN.w + 60) * eyeP - 30} y1={heads[1].y + 4} y2={heads[1].y + 4} stroke={C.lime} strokeWidth={5} strokeDasharray="14 10" />
            </g>
          ) : null}
          {triP > 0 ? (() => {
            const pts = [heads[0], heads[1], heads[2], heads[0]];
            const len = pts.slice(1).reduce((a, p, k) => a + Math.hypot(p.x - pts[k].x, p.y - pts[k].y), 0);
            return <polyline points={pts.map((p) => `${p.x},${p.y}`).join(' ')} fill="rgba(201,247,58,0.12)" stroke={C.lime} strokeWidth={6} strokeLinejoin="round" strokeDasharray={len} strokeDashoffset={len * (1 - triP)} />;
          })() : null}
          {focalP > 0 ? <circle cx={heads[1].x} cy={heads[1].y + 110} r={150} fill="none" stroke={C.lime} strokeWidth={7} strokeDasharray={`${2 * Math.PI * 150 * focalP} 2000`} transform={`rotate(-90 ${heads[1].x} ${heads[1].y + 110})`} /> : null}
          {/* shoppers */}
          {shoppers.map((p, k) => <g key={k} opacity={p.o}><Shopper x={p.x} y={p.y} s={p.s} col={p.col} dir={p.dir} p={p.p} bag={p.bag} /></g>)}
          {/* callouts */}
          {callouts.map((c, k) => {
            const p = Math.min(1, pop(c.f));
            const x = c.x * FW, y = c.y * FH;
            const tx2 = (c.tx ?? c.x) * FW, ty2 = (c.ty ?? c.y - 0.12) * FH;
            const col = c.tone === 'red' ? RED : C.lime;
            const w = c.text.length * 15 + 40;
            return (
              <g key={k} opacity={p}>
                <line x1={x} y1={y} x2={tx2} y2={ty2} stroke={col} strokeWidth={4} />
                <circle cx={x} cy={y} r={10} fill={col} stroke={C.ink} strokeWidth={3} />
                <g transform={`translate(${tx2} ${ty2}) scale(${0.7 + 0.3 * p})`}>
                  <rect x={-w / 2} y={-24} width={w} height={48} rx={24} fill={col} stroke={C.ink} strokeWidth={4} />
                  <text y={10} textAnchor="middle" fontFamily={FONT} fontWeight={860} fontSize={27} fill={c.tone === 'red' ? '#FFFFFF' : C.ink}>{c.text}</text>
                </g>
              </g>
            );
          })}
        </g>
      </svg>
      <div style={{ position: 'absolute', ...(R ? { left: 40, right: 40, top: 1600 } : { left: 0, right: 0, top: 892 }), display: 'flex', justifyContent: 'center', gap: 12, flexWrap: 'wrap', zIndex: 6 }}>
        {flags.slice(R ? -2 : -3).map((f, k) => { const p = pop(f.f); return <span key={k} style={{ background: f.tone === 'red' ? RED : f.tone === 'amber' ? '#F2B84B' : C.lime, color: f.tone === 'red' ? '#FFFFFF' : C.ink, border: `3px solid ${C.ink}`, borderRadius: 20, padding: '5px 16px', fontSize: R ? 26 : 22, fontWeight: 860, opacity: Math.min(1, p * 1.5), transform: `scale(${0.6 + 0.4 * Math.min(1, p)})`, whiteSpace: 'nowrap' }}>{f.text}</span>; })}
      </div>
    </AbsoluteFill>
  );
};
