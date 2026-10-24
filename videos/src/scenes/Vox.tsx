import React from 'react';
import { AbsoluteFill, Easing, interpolate, spring, useVideoConfig } from 'remotion';
import { FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Illustration } from '../illustrations/Illustration';
import type { Scene } from '../types';

// Vox mode: explainer collage on textured paper. Serif headlines with a yellow highlighter sweep, torn paper
// cards held with tape, hand-drawn circles, arrows and notes, film grain. Scenes live under the doc chrome.

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
export const V = { paper: '#EFE7D6', paper2: '#E4D9C2', ink: '#1D1B18', hl: '#FFD83D', red: '#E4472F', blue: '#2F62C8', green: '#2E8B57', card: '#FBF8F1' };
export const SERIF = 'DM Serif Display';
export const HAND = 'Caveat';
type Cue = { at?: string; delay?: number };

// `plain: true` on a vox scene draws it in the house style instead: clean light paper, no grain or vignette,
// Bricolage instead of the serif and the handwriting, lime highlighter
export const VoxLook = React.createContext(false);
const PLAIN_VARS = { '--vox-serif': FONT, '--vox-sw': 800, '--vox-hand': FONT, '--vox-hw': 800, '--vox-hs': 0.8 } as React.CSSProperties;
const VOX_VARS = { '--vox-serif': 'DM Serif Display', '--vox-sw': 400, '--vox-hand': 'Caveat', '--vox-hw': 700, '--vox-hs': 1 } as React.CSSProperties;
const HANDF = { fontFamily: 'var(--vox-hand)', fontWeight: 'var(--vox-hw)' as unknown as number };
const hs = (n: number) => `calc(${n}px * var(--vox-hs))`;

const useVox = () => {
  const s = useScene();
  const { fps } = s;
  const R = useLayout().isReel;
  const cue = (c: Cue | undefined, fb = Infinity) => (c ? s.at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const pop = (f: number) => (s.frame >= f ? spring({ frame: s.frame - f, fps, config: SPRING.pop }) : 0);
  const ease = (f: number, d = 14) => interpolate(s.frame - f, [0, d], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  return { ...s, R, cue, pop, ease };
};

// seeded jitter so torn edges and wobbles stay put between frames
const rnd = (seed: number) => { const x = Math.sin(seed * 9301 + 49297) * 233280; return x - Math.floor(x); };
const hash = (s: string) => [...s].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 100000, 7);
export const torn = (seed: string, jag = 1.6, n = 14) => {
  const h = hash(seed);
  const pts: string[] = [];
  const j = (k: number) => (rnd(h + k) - 0.5) * jag;
  for (let i = 0; i <= n; i++) pts.push(`${(i / n) * 100}% ${Math.max(0, jag / 2 + j(i))}%`);
  for (let i = 1; i <= n; i++) pts.push(`${100 - Math.max(0, jag / 2 + j(50 + i))}% ${(i / n) * 100}%`);
  for (let i = n - 1; i >= 0; i--) pts.push(`${(i / n) * 100}% ${100 - Math.max(0, jag / 2 + j(100 + i))}%`);
  for (let i = n - 1; i >= 1; i--) pts.push(`${Math.max(0, jag / 2 + j(150 + i))}% ${(i / n) * 100}%`);
  return `polygon(${pts.join(', ')})`;
};

// paper, fibres, grain and vignette
export const VoxPaper: React.FC<{ children?: React.ReactNode }> = ({ children }) => {
  const { frame } = useScene();
  const plain = React.useContext(VoxLook);
  const seed = Math.floor(frame / 2) % 7;
  if (plain) return <AbsoluteFill style={{ background: '#F6F6F2', overflow: 'hidden', fontFamily: FONT, ...PLAIN_VARS }}>{children}</AbsoluteFill>;
  return (
    <AbsoluteFill style={{ background: V.paper, overflow: 'hidden', fontFamily: FONT, ...VOX_VARS }}>
      <svg width="100%" height="100%" style={{ position: 'absolute', inset: 0, opacity: 0.5, mixBlendMode: 'multiply' }}>
        <filter id="vfib"><feTurbulence type="fractalNoise" baseFrequency="0.012 0.05" numOctaves={3} seed={3} /><feColorMatrix values="0 0 0 0 0.55  0 0 0 0 0.47  0 0 0 0 0.35  0 0 0 0.28 0" /></filter>
        <rect width="100%" height="100%" filter="url(#vfib)" />
      </svg>
      {children}
      <svg width="100%" height="100%" style={{ position: 'absolute', inset: 0, opacity: 0.22, mixBlendMode: 'multiply', pointerEvents: 'none', zIndex: 20 }}>
        <filter id={`vgr${seed}`}><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={1} seed={seed} /><feColorMatrix values="0 0 0 0 0.2  0 0 0 0 0.18  0 0 0 0 0.15  0 0 0 0.6 0" /></filter>
        <rect width="100%" height="100%" filter={`url(#vgr${seed})`} />
      </svg>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 48%, transparent 55%, rgba(60,45,25,0.32) 100%)', pointerEvents: 'none', zIndex: 21 }} />
    </AbsoluteFill>
  );
};

// highlighter behind text: p = 0..1 sweep
export const Hl: React.FC<{ p: number; color?: string; children: React.ReactNode }> = ({ p, color, children }) => (
  <HlSpan p={p} color={color}>{children}</HlSpan>
);
const HlSpan: React.FC<{ p: number; color?: string; children: React.ReactNode }> = ({ p, color: c0, children }) => { const color = c0 ?? (React.useContext(VoxLook) ? '#C9F73A' : V.hl); return (
  <span style={{ backgroundImage: `linear-gradient(${color}, ${color})`, backgroundRepeat: 'no-repeat', backgroundSize: `${p * 100}% 0.58em`, backgroundPosition: '0 82%', padding: '0 0.08em', boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone' }}>{children}</span>
); };

export const Tape: React.FC<{ x: number; y: number; w?: number; rot?: number }> = ({ x, y, w = 110, rot = -8 }) => (
  <div style={{ position: 'absolute', left: x - w / 2, top: y - 16, width: w, height: 32, background: 'rgba(236,226,196,0.78)', boxShadow: '0 1px 3px rgba(0,0,0,0.18)', transform: `rotate(${rot}deg)`, clipPath: torn(`t${x}${y}`, 8, 6), zIndex: 6 }} />
);

// hand-drawn ellipse that draws on (p 0..1)
export const Scribble: React.FC<{ cx: number; cy: number; rx: number; ry: number; p: number; color?: string; seed?: number }> = ({ cx, cy, rx, ry, p, color = V.red, seed = 1 }) => {
  const pts: string[] = [];
  for (let i = 0; i <= 44; i++) {
    const a = -Math.PI * 0.6 + (i / 40) * Math.PI * 2;
    const k = 1 + (rnd(seed * 7 + i) - 0.5) * 0.06 + i * 0.0015;
    pts.push(`${(cx + Math.cos(a) * rx * k).toFixed(1)},${(cy + Math.sin(a) * ry * k).toFixed(1)}`);
  }
  const len = 2 * Math.PI * Math.max(rx, ry) * 1.25;
  return <polyline points={pts.join(' ')} fill="none" stroke={color} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={len} strokeDashoffset={len * (1 - p)} />;
};

// curved hand-drawn arrow from (x1,y1) to (x2,y2)
export const Arrow: React.FC<{ x1: number; y1: number; x2: number; y2: number; p: number; color?: string; bend?: number }> = ({ x1, y1, x2, y2, p, color = V.ink, bend = 0.25 }) => {
  const mx = (x1 + x2) / 2 - (y2 - y1) * bend, my = (y1 + y2) / 2 + (x2 - x1) * bend;
  const len = Math.hypot(x2 - x1, y2 - y1) * 1.3;
  const ang = Math.atan2(y2 - my, x2 - mx);
  const h = 22;
  const head = `M ${x2 - h * Math.cos(ang - 0.45)} ${y2 - h * Math.sin(ang - 0.45)} L ${x2} ${y2} L ${x2 - h * Math.cos(ang + 0.45)} ${y2 - h * Math.sin(ang + 0.45)}`;
  return (
    <g fill="none" stroke={color} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round">
      <path d={`M ${x1} ${y1} Q ${mx} ${my} ${x2} ${y2}`} strokeDasharray={len} strokeDashoffset={len * (1 - p)} />
      {p > 0.92 ? <path d={head} /> : null}
    </g>
  );
};

// torn paper card
export const Card: React.FC<{ x: number; y: number; w: number; h?: number; rot?: number; seed: string; bg?: string; p?: number; tape?: boolean; children: React.ReactNode; style?: React.CSSProperties }> = ({ x, y, w, h, rot = 0, seed, bg = V.card, p = 1, tape = true, children, style }) => (
  <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, transform: `rotate(${rot}deg) scale(${0.85 + 0.15 * Math.min(1, p)}) translateY(${(1 - Math.min(1, p)) * 20}px)`, opacity: Math.min(1, p * 1.6), zIndex: 4, filter: 'drop-shadow(0 6px 8px rgba(60,40,10,0.28))' }}>
    <div style={{ background: bg, clipPath: torn(seed, 2.2), padding: '20px 26px', height: '100%', boxSizing: 'border-box', ...style }}>{children}</div>
    {tape ? <Tape x={w / 2} y={0} w={Math.min(130, w * 0.4)} rot={(hash(seed) % 9) - 4} /> : null}
  </div>
);

// serif headline with a kicker; `hl` is the part to highlight
export const VoxHead: React.FC<{ kicker?: string; text: string; hl?: string; f: number }> = ({ kicker, text, hl, f }) => {
  const { R, frame, ease } = useVox();
  const a = ease(f, 10);
  const hp = ease(f + 10, 14);
  const i = hl ? text.indexOf(hl) : -1;
  return (
    <div style={{ position: 'absolute', left: R ? 50 : 120, right: R ? 50 : 120, top: R ? 272 : 166, zIndex: 8, opacity: a, transform: `translateY(${(1 - a) * 10}px)` }}>
      {kicker ? <div style={{ fontSize: R ? 24 : 20, fontWeight: 800, letterSpacing: '0.22em', color: V.red, textTransform: 'uppercase', marginBottom: 4 }}>{kicker}</div> : null}
      <div style={{ fontFamily: 'var(--vox-serif)', fontWeight: 'var(--vox-sw)' as unknown as number, fontSize: R ? 58 : 52, lineHeight: 1.05, color: V.ink }}>
        {i >= 0 ? <>{text.slice(0, i)}<Hl p={frame >= f ? hp : 0}>{hl}</Hl>{text.slice(i + (hl?.length ?? 0))}</> : text}
      </div>
    </div>
  );
};

const HandNote: React.FC<{ x: number; y: number; text: string; p: number; color?: string; size?: number; rot?: number; align?: 'left' | 'center' | 'right' }> = ({ x, y, text, p, color = V.ink, size = 46, rot = -3, align = 'center' }) => (
  <div style={{ position: 'absolute', left: x, top: y, transform: `translate(${align === 'center' ? '-50%' : align === 'right' ? '-100%' : '0'}, -50%) rotate(${rot}deg)`, ...HANDF, fontSize: hs(size), color, whiteSpace: 'nowrap', opacity: Math.min(1, p * 2), zIndex: 9, lineHeight: 1 }}>{text}</div>
);

type Note = Cue & { x: number; y: number; r?: number; tx: number; ty: number; text: string; tone?: 'red' | 'ink' | 'green'; reel?: { x: number; y: number; tx: number; ty: number } };
// circles, arrows and labels over a box of size w x h at (ox, oy)
const Notes: React.FC<{ notes: Note[]; ox: number; oy: number; w: number; h: number }> = ({ notes, ox, oy, w, h }) => {
  const { R, cue, ease, frame } = useVox();
  const { width, height } = useVideoConfig();
  return (
    <>
      <svg width={width} height={height} style={{ position: 'absolute', left: 0, top: 0, zIndex: 9, overflow: 'visible', pointerEvents: 'none' }}>
        {notes.map((n, k) => {
          const f = cue(n, Infinity);
          if (frame < f) return null;
          const g = R && n.reel ? n.reel : n;
          const cx = ox + g.x * w, cy = oy + g.y * h, tx = ox + g.tx * w, ty = oy + g.ty * h;
          const r = (n.r ?? 0.08) * Math.min(w, h);
          const col = n.tone === 'green' ? V.green : n.tone === 'ink' ? V.ink : V.red;
          const ang = Math.atan2(cy - ty, cx - tx);
          return (
            <g key={k}>
              <Scribble cx={cx} cy={cy} rx={r * 1.15} ry={r} p={ease(f, 12)} color={col} seed={k + 1} />
              <Arrow x1={tx + Math.cos(ang) * 40} y1={ty + Math.sin(ang) * 30} x2={cx - Math.cos(ang) * (r * 1.2 + 8)} y2={cy - Math.sin(ang) * (r + 8)} p={ease(f + 6, 12)} color={col} />
            </g>
          );
        })}
      </svg>
      {notes.map((n, k) => {
        const f = cue(n, Infinity);
        const g = R && n.reel ? n.reel : n;
        const col = n.tone === 'green' ? V.green : n.tone === 'ink' ? V.ink : V.red;
        return frame >= f ? (
          <div key={k} style={{ position: 'absolute', left: ox + g.tx * w, top: oy + g.ty * h, transform: 'translate(-50%, -50%)', zIndex: 10 }}>
            <div style={{ background: V.card, padding: '4px 16px 8px', clipPath: torn(`n${k}${n.text}`, 5, 8), ...HANDF, fontSize: hs(R ? 46 : 44), color: col, whiteSpace: 'nowrap', opacity: ease(f + 4, 8), boxShadow: '0 3px 6px rgba(0,0,0,0.2)' }}>{n.text}</div>
          </div>
        ) : null;
      })}
    </>
  );
};

// ---------- voxphoto: a store shot as a taped print with hand-drawn notes ----------
export const VoxPhoto: React.FC<{ scene: Extract<Scene, { type: 'voxphoto' }> }> = ({ scene }) => {
  const { R, frame, duration, cue } = useVox();
  const B = R ? { x: 60, y: 360, w: 960, h: 1120, rot: -1.2 } : { x: 300, y: scene.head ? 240 : 190, w: 1220, h: scene.head ? 620 : 660, rot: -1.2 };
  const push = interpolate(frame, [0, duration], [1, 1.06], clamp);
  const vis = R && scene.reel ? { ...scene.visual, zoom: scene.reel.zoom ?? scene.visual.zoom, focusY: scene.reel.focusY ?? scene.visual.focusY, beats: scene.visual.beats.map((b, i) => (i === 0 && scene.reel?.camera !== undefined ? { ...b, camera: scene.reel.camera } : b)) } : scene.visual;
  return (
    <VoxPaper>
      {scene.head ? <VoxHead kicker={scene.kicker} text={scene.head} hl={scene.hl} f={scene.headOn ? cue(scene.headOn, 0) : 0} /> : null}
      <div style={{ position: 'absolute', left: B.x, top: B.y, width: B.w, height: B.h, transform: `rotate(${B.rot}deg)`, background: '#FFFFFF', padding: 16, boxSizing: 'border-box', boxShadow: '0 22px 40px -14px rgba(50,35,10,0.55)', zIndex: 3 }}>
        <div style={{ position: 'relative', width: '100%', height: '100%', overflow: 'hidden', filter: 'saturate(0.88) contrast(1.03)' }}>
          <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: '50% 45%' }}>
            <Illustration visual={vis} width={B.w - 32} height={B.h - 32} bare />
          </div>
          <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(180deg, rgba(255,240,200,0.10), rgba(80,50,10,0.12))' }} />
        </div>
        {scene.stamp ? <div style={{ position: 'absolute', left: 30, bottom: -26, background: V.ink, color: V.paper, fontSize: R ? 24 : 22, fontWeight: 800, letterSpacing: '0.12em', padding: '6px 16px', textTransform: 'uppercase', zIndex: 5 }}>{scene.stamp}</div> : null}
      </div>
      <Tape x={B.x + 60} y={B.y + 6} rot={-30} />
      <Tape x={B.x + B.w - 60} y={B.y + 6} rot={28} />
      <Notes notes={scene.notes ?? []} ox={B.x} oy={B.y} w={B.w} h={B.h} />
    </VoxPaper>
  );
};

// ---------- voxtitle: big serif statement, highlighter, torn chips ----------
export const VoxTitle: React.FC<{ scene: Extract<Scene, { type: 'voxtitle' }> }> = ({ scene }) => {
  const { R, frame, cue, ease, pop } = useVox();
  const top = R ? 420 : 250;
  return (
    <VoxPaper>
      {scene.kicker ? <div style={{ position: 'absolute', left: 0, right: 0, top: top - (R ? 70 : 60), textAlign: 'center', fontSize: R ? 26 : 22, fontWeight: 800, letterSpacing: '0.24em', color: V.red, opacity: ease(0, 10) }}>{scene.kicker.toUpperCase()}</div> : null}
      <div style={{ position: 'absolute', left: R ? 50 : 140, right: R ? 50 : 140, top, textAlign: 'center', fontFamily: 'var(--vox-serif)', fontWeight: 'var(--vox-sw)' as unknown as number, fontSize: R ? 84 : 92, lineHeight: 1.08, color: V.ink, zIndex: 5 }}>
        {scene.lines.map((l, k) => {
          const f = cue(l, k * 8);
          const a = ease(f, 10);
          const i = l.hl ? l.text.indexOf(l.hl) : -1;
          const hp = ease(f + 8, 14);
          return (
            <div key={k} style={{ opacity: a, transform: `translateY(${(1 - a) * 24}px)` }}>
              {i >= 0 ? <>{l.text.slice(0, i)}<Hl p={frame >= f ? hp : 0}>{l.hl}</Hl>{l.text.slice(i + (l.hl?.length ?? 0))}</> : l.text}
            </div>
          );
        })}
      </div>
      {(scene.chips ?? []).map((c, k) => {
        const n = scene.chips!.length;
        const w = R ? 300 : 400;
        const x = R ? 540 - w / 2 + ((k % 2) - 0.5) * 340 * (n > 2 ? 1 : 0) : 960 + (k - (n - 1) / 2) * (w + 60) - w / 2;
        const y = R ? 960 + Math.floor(k / (n > 2 ? 2 : 1)) * 200 + (n > 2 ? 0 : k * 0) : 640 + (k % 2) * 30;
        const yy = R && n <= 2 ? 960 + k * 200 : y;
        const xx = R && n === 3 && k === 2 ? 540 - w / 2 : x;
        return (
          <Card key={k} x={xx} y={yy} w={w} rot={[-3, 2.5, -1.5, 3][k % 4]} seed={`c${k}${c.text}`} p={pop(cue(c, 20 + k * 10))} bg={k % 2 ? '#FFF6C9' : V.card}>
            <div style={{ fontSize: R ? 38 : 38, fontWeight: 800, color: V.ink, textAlign: 'center', lineHeight: 1.1 }}>{c.text}</div>
          </Card>
        );
      })}
    </VoxPaper>
  );
};

// ---------- garments ----------
const shade = (hex: string, k: number) => {
  const n = parseInt(hex.slice(1), 16);
  const f = (c: number) => Math.max(0, Math.min(255, Math.round(c * k)));
  return `rgb(${f(n >> 16)}, ${f((n >> 8) & 255)}, ${f(n & 255)})`;
};

// ---------- voxfold: folding a T-shirt on a board, stage by stage ----------
export const VoxFold: React.FC<{ scene: Extract<Scene, { type: 'voxfold' }> }> = ({ scene }) => {
  const { R, cue, ease, frame } = useVox();
  const col = scene.color ?? '#3F7FBF';
  const inside = shade(col, 0.78);
  const fs = scene.steps.map((s) => cue(s, Infinity));
  const st = (k: number) => (k < fs.length ? ease(fs[k], 16) : 0);
  // stages: 0 lay face-down, 1 board, 2 sides in, 3 bottom up, 4 flip, 5 logo
  const board = st(1), sides = st(2), up = st(3), flip = st(4), logo = st(5);
  const fl = Math.abs(Math.cos(flip * Math.PI));
  const front = flip > 0.5;
  const S = R ? { x: 140, y: 420, s: 1.35 } : { x: 230, y: 200, s: 1.15 };
  const sideL = 1 - 2 * sides;
  return (
    <VoxPaper>
      <VoxHead kicker={scene.kicker} text={scene.head} hl={scene.hl} f={0} />
      <div style={{ position: 'absolute', left: S.x, top: S.y, width: 600, height: 600, transform: `scale(${S.s})`, transformOrigin: '0 0', zIndex: 3 }}>
        <svg width={600} height={600} style={{ overflow: 'visible', opacity: ease(fs[0] ?? 0, 10) }}>
          <defs><clipPath id="vf-top"><rect x={0} y={0} width={600} height={325} /></clipPath><clipPath id="vf-bot"><rect x={0} y={325} width={600} height={300} /></clipPath></defs>
          <ellipse cx={300} cy={540} rx={240} ry={26} fill="rgba(60,40,10,0.12)" />
          <g transform={`translate(300 0) scale(${fl} 1) translate(-300 0)`}>
            {(['top', 'bot'] as const).map((part) => (
              <g key={part} clipPath={`url(#vf-${part})`} transform={part === 'bot' ? `translate(0 325) scale(1 ${1 - 2 * up}) translate(0 -325)` : undefined}>
                <rect x={230} y={150} width={140} height={350} fill={part === 'bot' && up > 0.5 ? inside : col} stroke={shade(col, 0.6)} strokeWidth={3} />
                <g transform={`translate(230 0) scale(${sideL} 1) translate(-230 0)`}>
                  <path d="M 230 150 L 180 150 L 90 230 L 130 280 L 180 240 L 180 500 L 230 500 Z" fill={(sides > 0.5) !== (part === 'bot' && up > 0.5) ? inside : col} stroke={shade(col, 0.6)} strokeWidth={3} />
                </g>
                <g transform={`translate(370 0) scale(${sideL} 1) translate(-370 0)`}>
                  <path d="M 370 150 L 420 150 L 510 230 L 470 280 L 420 240 L 420 500 L 370 500 Z" fill={(sides > 0.5) !== (part === 'bot' && up > 0.5) ? inside : col} stroke={shade(col, 0.6)} strokeWidth={3} />
                </g>
              </g>
            ))}
            {/* neck */}
            {!front ? <path d="M 270 150 Q 300 175 330 150" fill="none" stroke={shade(col, 0.55)} strokeWidth={5} /> : <path d="M 268 150 Q 300 190 332 150" fill={shade(col, 0.6)} stroke={shade(col, 0.5)} strokeWidth={3} />}
            {/* folding board */}
            {board > 0 && flip < 0.5 ? <rect x={232} y={170} width={136} height={280} rx={6} fill="rgba(240,240,236,0.82)" stroke="#9A9486" strokeWidth={3} strokeDasharray="10 6" opacity={board * (1 - up * 0.9)} /> : null}
            {front ? (
              <g opacity={logo}>
                <rect x={262} y={205} width={76} height={50} rx={6} fill={V.card} />
                <text x={300} y={239} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={26} fill={V.ink}>DSR</text>
              </g>
            ) : null}
          </g>
          {logo > 0 ? <Scribble cx={300} cy={230} rx={78} ry={56} p={logo} color={V.red} seed={4} /> : null}
        </svg>
      </div>
      {/* step list */}
      <div style={{ position: 'absolute', ...(R ? { left: 70, right: 70, top: 1200 } : { left: 1020, width: 780, top: 280 }), zIndex: 5 }}>
        {scene.steps.map((s, k) => {
          const on = frame >= fs[k];
          const cur = on && (k === fs.length - 1 || frame < fs[k + 1]);
          return (
            <div key={k} style={{ display: 'flex', alignItems: 'baseline', gap: 18, marginBottom: R ? 10 : 16, opacity: on ? 1 : 0.28, fontSize: R ? 42 : 44, fontWeight: 760, color: V.ink, ...(R && k % 2 ? { marginLeft: 0 } : {}) }}>
              <span style={{ ...HANDF, fontSize: hs(R ? 54 : 56), color: V.red, width: 36 }}>{k + 1}</span>
              <span><Hl p={cur ? ease(fs[k], 12) : 0}>{s.label}</Hl></span>
            </div>
          );
        })}
      </div>
    </VoxPaper>
  );
};

// ---------- voxstack: a folded stack that goes from messy to standard ----------
export const VoxStack: React.FC<{ scene: Extract<Scene, { type: 'voxstack' }> }> = ({ scene }) => {
  const { R, cue, ease, frame } = useVox();
  const items = scene.items; // final order, top to bottom
  const extra = scene.extra ?? 0;
  const n = items.length + extra;
  const fx = ease(cue(scene.fix, Infinity), 20);
  const G = R ? { cx: 330, base: 1500, w: 360, h: 48 } : { cx: 640, base: 880, w: 380, h: 44 };
  // messy order: a fixed shuffle
  const order = items.map((_, i) => i).sort((a, b) => rnd(a * 13 + 5) - rnd(b * 13 + 5));
  const notes = (scene.notes ?? []).map((x) => ({ ...x, f: cue(x, Infinity) }));
  const has = (k: string) => notes.find((x) => x.kind === k && frame >= x.f);
  const topY = G.base - items.length * G.h;
  const slab = (color: string, label: string | null, x: number, y: number, w: number, rot: number, o: number, key: string, sleeve: boolean) => (
    <div key={key} style={{ position: 'absolute', left: x - w / 2, top: y, width: w, height: G.h - 4, transform: `rotate(${rot}deg)`, opacity: o, zIndex: 3 }}>
      <div style={{ position: 'absolute', inset: 0, background: color, borderRadius: 8, boxShadow: 'inset 0 -6px 0 rgba(0,0,0,0.16), 0 2px 3px rgba(0,0,0,0.2)' }} />
      <div style={{ position: 'absolute', left: 8, right: 8, top: 6, height: 3, background: 'rgba(255,255,255,0.35)', borderRadius: 2 }} />
      {sleeve ? <div style={{ position: 'absolute', right: -46, top: 10, width: 60, height: 26, background: color, borderRadius: '4px 14px 14px 4px', transform: 'rotate(14deg)' }} /> : null}
      {label ? <span style={{ position: 'absolute', right: -64, top: 4, minWidth: 48, textAlign: 'center', background: V.ink, color: V.paper, borderRadius: 8, fontSize: 24, fontWeight: 900, padding: '2px 6px', opacity: has('sizes') ? ease(has('sizes')!.f, 8) : 0 }}>{label}</span> : null}
    </div>
  );
  const labX = R ? 60 : G.cx + G.w / 2 + 120;
  return (
    <VoxPaper>
      <VoxHead kicker={scene.kicker} text={scene.head} hl={scene.hl} f={0} />
      {/* table top */}
      <div style={{ position: 'absolute', left: G.cx - G.w / 2 - 120, width: G.w + 240, top: G.base, height: 26, background: '#B98E5E', borderRadius: 4, boxShadow: '0 10px 18px -8px rgba(60,40,10,0.5)', zIndex: 2 }} />
      {items.map((it, i) => {
        const mi = order.indexOf(i);
        const yM = G.base - (mi + 1) * G.h, yF = G.base - (i + 1 + 0) * G.h;
        const y = yM + (yF - yM) * fx;
        const xm = G.cx + (rnd(i * 3 + 1) - 0.5) * 90, x = xm + (G.cx - xm) * fx;
        const w = G.w * (1 + (rnd(i * 5 + 2) - 0.5) * 0.3 * (1 - fx));
        const rot = (rnd(i * 7 + 3) - 0.5) * 8 * (1 - fx);
        // final: items[0] at the top, so it sits highest
        const yTop = G.base - (items.length - i) * G.h;
        const yy = yM + (yTop - yM) * fx;
        return slab(it.color, it.size, x, fx > 0 ? yy : y, w, rot, 1, `i${i}`, i % 3 === 1 && fx < 0.5);
      })}
      {Array.from({ length: extra }, (_, k) => {
        const y = G.base - (k + 1) * G.h - items.length * G.h * 0 ;
        const yy = G.base - (items.length + k + 1) * G.h;
        const x = G.cx + (rnd(k + 40) - 0.5) * 100 + fx * 700;
        return slab(scene.items[k % items.length].color, null, x, yy + 0 * y, G.w * 0.95, (rnd(k + 50) - 0.5) * 10 + fx * 20, 1 - fx, `e${k}`, false);
      })}
      <svg width={1920} height={1920} style={{ position: 'absolute', left: 0, top: 0, zIndex: 6, overflow: 'visible', pointerEvents: 'none' }}>
        {has('height') ? (
          <g opacity={ease(has('height')!.f, 8)}>
            <line x1={G.cx - G.w / 2 - 80} x2={G.cx + G.w / 2 + 80} y1={topY - 6} y2={topY - 6} stroke={V.red} strokeWidth={5} strokeDasharray="16 10" />
          </g>
        ) : null}
        {has('align') ? <line x1={G.cx - G.w / 2 - 2} x2={G.cx - G.w / 2 - 2} y1={topY - 30} y2={G.base + 10} stroke={V.blue} strokeWidth={5} strokeDasharray="12 8" opacity={ease(has('align')!.f, 8)} /> : null}
        {has('edge') ? <Arrow x1={R ? 200 : 260} y1={R ? topY - 200 : topY - 60} x2={G.cx - G.w / 2 + 40} y2={topY + G.h * 1.5} p={ease(has('edge')!.f, 14)} color={V.red} bend={-0.25} /> : null}
      </svg>
      {notes.map((x, k) => {
        if (frame < x.f) return null;
        const pos = R
          ? { edge: { x: 50, y: topY - 250 }, height: { x: 600, y: topY - 40 }, sizes: { x: 600, y: topY + 80 }, align: { x: 600, y: topY + 200 } }[x.kind]
          : { edge: { x: 90, y: topY - 100 }, height: { x: labX, y: topY - 40 }, sizes: { x: labX, y: topY + 90 }, align: { x: labX, y: topY + 220 } }[x.kind];
        const col = x.kind === 'align' ? V.blue : V.red;
        return <HandNote key={k} x={pos.x} y={pos.y} text={x.text} p={ease(x.f, 10)} color={col} size={R ? 42 : 48} align="left" rot={-2} />;
      })}
      {scene.stamp ? (() => { const f = cue(scene.stamp, Infinity); const p = ease(f, 8); return frame >= f ? <div style={{ position: 'absolute', left: R ? 560 : G.cx + G.w / 2 + 140, top: R ? 1500 : 760, transform: `rotate(-8deg) scale(${1.4 - 0.4 * p})`, opacity: p, border: `6px solid ${V.green}`, color: V.green, fontSize: R ? 44 : 46, fontWeight: 900, letterSpacing: '0.08em', padding: '4px 18px', borderRadius: 10, zIndex: 8 }}>{scene.stamp.text}</div> : null; })() : null}
    </VoxPaper>
  );
};

// front-on shirt for close-ups: 0..200 x 0..250 in local units
const Shirt: React.FC<{ color: string; open?: number; crooked?: number; tag?: number; kind?: 'shirt' | 'tee' }> = ({ color, open = 0, crooked = 0, tag = 0, kind = 'shirt' }) => {
  const d = shade(color, 0.7);
  return (
    <g>
      <path d="M 50 20 L 0 70 L 25 110 L 45 95 L 45 250 L 155 250 L 155 95 L 175 110 L 200 70 L 150 20 Z" fill={color} stroke={d} strokeWidth={3} strokeLinejoin="round" />
      {kind === 'shirt' ? (
        <>
          {open > 0 ? <path d={`M 100 32 L ${100 - 16 * open} 250 L ${100 + 16 * open} 250 Z`} fill={shade(color, 0.55)} /> : null}
          <line x1={100} y1={34} x2={100} y2={250} stroke={d} strokeWidth={3} />
          {[60, 100, 140, 180, 220].map((y, k) => <circle key={k} cx={100 + (open > 0 ? -10 * open : 0)} cy={y} r={5} fill={V.card} stroke={d} strokeWidth={2} />)}
          <g transform={`rotate(${-24 * crooked} 75 30)`}><path d="M 100 34 L 62 18 L 70 44 Z" fill={shade(color, 1.12)} stroke={d} strokeWidth={3} strokeLinejoin="round" /></g>
          <path d="M 100 34 L 138 18 L 130 44 Z" fill={shade(color, 1.12)} stroke={d} strokeWidth={3} strokeLinejoin="round" />
        </>
      ) : <path d="M 78 20 Q 100 44 122 20" fill="none" stroke={d} strokeWidth={4} />}
      {tag > 0 ? (
        <g opacity={tag}>
          <line x1={128} y1={30} x2={160} y2={80} stroke="#777" strokeWidth={2} />
          <rect x={150} y={78} width={34} height={50} rx={4} fill="#FFFFFF" stroke="#999" strokeWidth={2} transform="rotate(-12 167 103)" />
          <text x={167} y={108} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={13} fill={V.ink} transform="rotate(-12 167 103)">₹</text>
        </g>
      ) : null}
    </g>
  );
};

// ---------- voxrail: a hanging rail; hooks, size order, size markers, spacing, a close-up circle ----------
export const VoxRail: React.FC<{ scene: Extract<Scene, { type: 'voxrail' }> }> = ({ scene }) => {
  const { R, cue, ease, frame, pop } = useVox();
  const items = scene.items;
  const SZ = ['XS', 'S', 'M', 'L', 'XL', 'XXL'];
  const sorted = items.map((_, i) => i).sort((a, b) => SZ.indexOf(items[a].size) - SZ.indexOf(items[b].size) || a - b);
  const sortP = ease(cue(scene.sort, Infinity), 22);
  const hookP = ease(cue(scene.hooks, Infinity), 12);
  const spaceP = scene.spacing ? ease(cue(scene.spacing, Infinity), 18) : 1;
  const mkF = cue(scene.markers, Infinity);
  const zoom = scene.zoom;
  const L = R ? { x0: 80, x1: 1000, y: 470 } : { x0: 150, x1: zoom ? 1180 : 1770, y: 360 };
  const stepWide = Math.min(90, (L.x1 - L.x0 - 80) / items.length);
  const step = 40 + (stepWide - 40) * spaceP;
  const span = step * (items.length - 1);
  const start = (L.x0 + L.x1) / 2 - span / 2;
  const xs = items.map((_, i) => {
    const a = start + i * step, b = start + sorted.indexOf(i) * step;
    return a + (b - a) * sortP;
  });
  const len = (k: string) => (k === 'dress' ? 440 : k === 'jacket' ? 320 : 340) * (R ? 1.05 : 1);
  const notes = (scene.notes ?? []).map((n) => ({ ...n, f: cue(n, Infinity) }));
  const Z = R ? { cx: 540, cy: 1150, r: 220 } : { cx: 1540, cy: 520, r: 210 };
  const zf = zoom ? cue(zoom, Infinity) : Infinity;
  const zp = pop(zf);
  const fixP = (k: number) => (zoom?.fixes?.[k] ? ease(cue(zoom.fixes[k], Infinity), 12) : 0);
  const zi = zoom ? zoom.item : -1;
  return (
    <VoxPaper>
      <VoxHead kicker={scene.kicker} text={scene.head} hl={scene.hl} f={0} />
      <svg width={1920} height={1920} style={{ position: 'absolute', left: 0, top: 0, zIndex: 3, overflow: 'visible' }}>
        {/* rail */}
        <line x1={L.x0 - 30} x2={L.x1 + 30} y1={L.y} y2={L.y} stroke="#8D8F95" strokeWidth={14} strokeLinecap="round" />
        <line x1={L.x0 - 30} x2={L.x1 + 30} y1={L.y - 4} y2={L.y - 4} stroke="#C9CBD0" strokeWidth={4} strokeLinecap="round" />
        {items.map((it, i) => {
          const x = xs[i];
          const wrong = (scene.wrong ?? []).includes(i);
          const dir = wrong ? 1 - 2 * hookP : 1; // 1 = hook opens to the left (standard)
          const h = len(it.kind);
          const col = it.color;
          const bodyW = 40 * (R ? 1.2 : 1);
          return (
            <g key={i}>
              {/* hook */}
              <g transform={`translate(${x} ${L.y}) scale(${dir} 1)`}>
                <path d="M 0 34 L 0 8 Q 0 -14 -16 -12 Q -26 -10 -24 2" fill="none" stroke={wrong && hookP < 1 ? V.red : '#555'} strokeWidth={4} strokeLinecap="round" />
              </g>
              {/* hanger + garment seen from the side */}
              <path d={`M ${x - 46} ${L.y + 56} L ${x} ${L.y + 34} L ${x + 46} ${L.y + 56}`} fill="none" stroke="#6B5A45" strokeWidth={6} strokeLinecap="round" />
              <path d={`M ${x - bodyW / 2 - 6} ${L.y + 56} Q ${x} ${L.y + 40} ${x + bodyW / 2 + 6} ${L.y + 56} L ${x + bodyW / 2 + (it.kind === 'dress' ? 16 : 4)} ${L.y + 56 + h} L ${x - bodyW / 2 - (it.kind === 'dress' ? 16 : 4)} ${L.y + 56 + h} Z`} fill={col} stroke={shade(col, 0.65)} strokeWidth={3} strokeLinejoin="round" />
              <line x1={x} y1={L.y + 60} x2={x} y2={L.y + 56 + h} stroke={shade(col, 0.8)} strokeWidth={2} />
              {/* size cube */}
              <circle cx={x} cy={L.y + 30} r={15} fill={V.ink} />
              <text x={x} y={L.y + 36} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={it.size.length > 1 ? 12 : 16} fill={V.paper}>{it.size}</text>
              {wrong && hookP < 1 && frame >= cue(scene.hooks, Infinity) - 30 ? <Scribble cx={x - 6} cy={L.y - 4} rx={30} ry={30} p={ease(cue(scene.hooks, Infinity) - 30, 10)} color={V.red} seed={i + 2} /> : null}
            </g>
          );
        })}
        {/* size markers between groups */}
        {frame >= mkF ? SZ.filter((s) => items.some((it) => it.size === s)).map((s, k) => {
          const idx = sorted.filter((i) => items[i].size === s);
          const x = xs[idx[0]] - step / 2;
          const p = pop(mkF + k * 4);
          return (
            <g key={s} transform={`translate(${x} ${L.y}) scale(${Math.min(1, p)})`}>
              <circle r={30} fill={V.hl} stroke={V.ink} strokeWidth={4} />
              <text y={9} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={s.length > 1 ? 20 : 26} fill={V.ink}>{s}</text>
            </g>
          );
        }) : null}
        {/* spacing gauge */}
        {scene.spacing && spaceP > 0.9 ? (
          <g opacity={ease(cue(scene.spacing, Infinity) + 18, 8)}>
            <line x1={xs[sorted[1]] ?? xs[1]} x2={xs[sorted[2]] ?? xs[2]} y1={L.y + 120} y2={L.y + 120} stroke={V.blue} strokeWidth={4} />
            <line x1={xs[sorted[1]] ?? xs[1]} x2={xs[sorted[1]] ?? xs[1]} y1={L.y + 104} y2={L.y + 136} stroke={V.blue} strokeWidth={4} />
            <line x1={xs[sorted[2]] ?? xs[2]} x2={xs[sorted[2]] ?? xs[2]} y1={L.y + 104} y2={L.y + 136} stroke={V.blue} strokeWidth={4} />
          </g>
        ) : null}
        {/* notes: arrow from a label down to an item */}
        {notes.map((n, k) => {
          if (frame < n.f) return null;
          const x = n.item !== undefined ? xs[n.item] : (L.x0 + L.x1) / 2;
          const y = L.y + (n.low ? 300 : 60);
          const lx = (R ? undefined : n.lx) ?? x, ly = n.low ? L.y + (R ? 520 : 480) : L.y - 50;
          return <Arrow key={k} x1={lx} y1={ly + (n.low ? -30 : 30)} x2={x} y2={y + (n.low ? 40 : -10)} p={ease(n.f, 12)} color={n.tone === 'blue' ? V.blue : V.red} bend={0.2} />;
        })}
        {/* close-up circle */}
        {zoom && zp > 0 ? (
          <g>
            <line x1={xs[zi]} y1={L.y + 200} x2={Z.cx - Z.r * (R ? 0 : 0.95)} y2={Z.cy - Z.r * (R ? 1 : 0.2)} stroke={V.ink} strokeWidth={3} strokeDasharray="8 8" opacity={Math.min(1, zp)} />
            <circle cx={xs[zi]} cy={L.y + 200} r={34} fill="none" stroke={V.ink} strokeWidth={4} opacity={Math.min(1, zp)} />
            <g transform={`translate(${Z.cx} ${Z.cy}) scale(${Math.min(1, zp)})`}>
              <circle r={Z.r + 10} fill={V.ink} />
              <circle r={Z.r} fill="#F7F1E4" />
              <clipPath id="vzc"><circle r={Z.r} /></clipPath>
              <g clipPath="url(#vzc)">
                <g transform={`translate(${-Z.r * 0.6} ${-Z.r * 0.72}) scale(${Z.r / 168})`}>
                  <Shirt color={items[zi].color} open={1 - fixP(0)} crooked={1 - fixP(1)} tag={1 - fixP(2)} />
                </g>
              </g>
            </g>
          </g>
        ) : null}
      </svg>
      {notes.map((n, k) => {
        if (frame < n.f) return null;
        const x = (R ? undefined : n.lx) ?? (n.item !== undefined ? xs[n.item] : (L.x0 + L.x1) / 2);
        const y = n.low ? L.y + (R ? 540 : 500) : L.y - 70;
        return <HandNote key={k} x={x} y={y} text={n.text} p={ease(n.f, 10)} color={n.tone === 'blue' ? V.blue : V.red} size={R ? 48 : 48} />;
      })}
      {zoom ? (zoom.fixes ?? []).map((fx, k) => {
        const f = cue(fx, Infinity);
        if (frame < f) return null;
        const pos = R ? { left: 120 + k * 0, top: Z.cy + Z.r + 40 + k * 58 } : { left: Z.cx - Z.r, top: Z.cy + Z.r + 30 + k * 54 };
        return (
          <div key={k} style={{ position: 'absolute', ...pos, ...(R ? { left: Z.cx - 220 } : {}), display: 'flex', gap: 12, alignItems: 'center', fontSize: R ? 40 : 36, fontWeight: 800, color: V.ink, zIndex: 6, opacity: ease(f, 8) }}>
            <span style={{ ...HANDF, fontSize: hs(R ? 52 : 48), color: V.green }}>✓</span><Hl p={ease(f + 4, 10)}>{fx.label}</Hl>
          </div>
        );
      }) : null}
    </VoxPaper>
  );
};

// ---------- voxfaceout: a face-out arm, the full look in front and the same product behind in size order ----------
export const VoxFaceout: React.FC<{ scene: Extract<Scene, { type: 'voxfaceout' }> }> = ({ scene }) => {
  const { R, cue, pop, ease, frame } = useVox();
  const lookF = cue(scene.look, Infinity);
  const backF = cue(scene.backs, Infinity);
  const sizes = scene.sizes;
  const O = R ? { x: 300, y: 560, s: 2.2 } : { x: 760, y: 250, s: 1.75 };
  const notes = (scene.notes ?? []).map((n) => ({ ...n, f: cue(n, Infinity) }));
  return (
    <VoxPaper>
      <VoxHead kicker={scene.kicker} text={scene.head} hl={scene.hl} f={0} />
      {/* wall and arm */}
      <svg width={1920} height={1920} style={{ position: 'absolute', left: 0, top: 0, zIndex: 3, overflow: 'visible' }}>
        <rect x={O.x - 40} y={O.y - 30} width={R ? 620 : 520} height={18} rx={9} fill="#8D8F95" />
        {sizes.map((s, k) => {
          const j = sizes.length - 1 - k; // draw the back ones first
          const p = Math.min(1, pop(backF + j * 5));
          const dx = (j + 1) * (R ? 70 : 60), dy = -(j + 1) * 6;
          const sc = 1 - (j + 1) * 0.04;
          return p > 0 ? (
            <g key={k} transform={`translate(${O.x + dx} ${O.y + dy}) scale(${O.s * sc})`} opacity={p}>
              <path d="M 60 -14 L 100 4 L 140 -14" fill="none" stroke="#6B5A45" strokeWidth={4} />
              <Shirt color={scene.color} kind="tee" />
              <circle cx={100} cy={-24} r={12} fill={V.ink} />
              <text x={100} y={-19} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={sizes[j].length > 1 ? 9 : 13} fill={V.paper}>{sizes[j]}</text>
            </g>
          ) : null;
        })}
        {frame >= lookF ? (
          <g transform={`translate(${O.x} ${O.y}) scale(${O.s})`} opacity={Math.min(1, pop(lookF))}>
            <path d="M 60 -14 L 100 4 L 140 -14" fill="none" stroke="#6B5A45" strokeWidth={4} />
            {/* jeans folded over the hanger bar, then the tee and an open overshirt */}
            <path d="M 55 150 L 145 150 L 150 330 L 108 330 L 100 210 L 92 330 L 50 330 Z" fill="#3E5C8A" stroke="#2B4064" strokeWidth={3} strokeLinejoin="round" />
            <Shirt color={scene.color} kind="tee" />
            <path d="M 50 20 L 0 70 L 25 110 L 45 95 L 45 250 L 85 250 L 85 40 Z" fill={scene.layer ?? '#C8A26B'} stroke={shade(scene.layer ?? '#C8A26B', 0.7)} strokeWidth={3} strokeLinejoin="round" />
            <path d="M 150 20 L 200 70 L 175 110 L 155 95 L 155 250 L 115 250 L 115 40 Z" fill={scene.layer ?? '#C8A26B'} stroke={shade(scene.layer ?? '#C8A26B', 0.7)} strokeWidth={3} strokeLinejoin="round" />
          </g>
        ) : null}
        {notes.map((n, k) => frame >= n.f ? (
          <Arrow key={k} x1={(R ? n.reel?.tx ?? n.tx : n.tx)} y1={(R ? n.reel?.ty ?? n.ty : n.ty) + 26} x2={R ? n.reel?.x ?? n.x : n.x} y2={R ? n.reel?.y ?? n.y : n.y} p={ease(n.f, 12)} color={V.red} bend={0.2} />
        ) : null)}
      </svg>
      {notes.map((n, k) => frame >= n.f ? <HandNote key={k} x={R ? n.reel?.tx ?? n.tx : n.tx} y={R ? n.reel?.ty ?? n.ty : n.ty} text={n.text} p={ease(n.f, 10)} color={V.red} size={R ? 50 : 50} /> : null)}
    </VoxPaper>
  );
};

// ---------- voxifthen: "agar" cards with an arrow to what to do ----------
export const VoxIfThen: React.FC<{ scene: Extract<Scene, { type: 'voxifthen' }> }> = ({ scene }) => {
  const { R, cue, pop, ease, frame } = useVox();
  const rows = scene.rows;
  return (
    <VoxPaper>
      <VoxHead kicker={scene.kicker} text={scene.head} hl={scene.hl} f={0} />
      {rows.map((r, k) => {
        const f = cue(r, 10 + k * 20), g = cue(r.then, f + 15);
        const y = R ? 440 + k * (rows.length > 2 ? 380 : 450) : 300 + k * (rows.length > 2 ? 190 : 250);
        return (
          <React.Fragment key={k}>
            <Card x={R ? 60 : 150} y={y} w={R ? 620 : 640} rot={k % 2 ? 1.5 : -1.5} seed={`if${k}${r.text}`} p={pop(f)}>
              <div style={{ ...HANDF, fontSize: hs(R ? 40 : 36), color: V.red, lineHeight: 1 }}>Agar…</div>
              <div style={{ fontSize: R ? 40 : 38, fontWeight: 800, color: V.ink, lineHeight: 1.12 }}>{r.text}</div>
            </Card>
            <svg width={1920} height={1920} style={{ position: 'absolute', left: 0, top: 0, zIndex: 5, overflow: 'visible', pointerEvents: 'none' }}>
              {frame >= g ? (R ? <Arrow x1={140} y1={y + 120} x2={300} y2={y + 215} p={ease(g, 10)} color={V.ink} bend={-0.3} /> : <Arrow x1={820} y1={y + 60} x2={960} y2={y + 60} p={ease(g, 10)} color={V.ink} bend={-0.15} />) : null}
            </svg>
            <Card x={R ? 320 : 990} y={R ? y + 170 : y - 6} w={R ? 700 : 780} rot={k % 2 ? -2 : 2} seed={`do${k}${r.then.text}`} p={pop(g)} bg={r.then.tone === 'red' ? '#FFD9D2' : '#FFF3B0'} tape={false}>
              <div style={{ fontSize: R ? 40 : 38, fontWeight: 800, color: V.ink, lineHeight: 1.12 }}>{r.then.text}</div>
            </Card>
          </React.Fragment>
        );
      })}
    </VoxPaper>
  );
};

// ---------- voxlist: recap on a ruled notebook page ----------
export const VoxList: React.FC<{ scene: Extract<Scene, { type: 'voxlist' }> }> = ({ scene }) => {
  const { R, cue, ease, frame } = useVox();
  const P = R ? { x: 60, y: 300, w: 960, h: 1240, row: 150 } : { x: 330, y: 160, w: 1260, h: 720, row: 92 };
  return (
    <VoxPaper>
      <div style={{ position: 'absolute', left: P.x, top: P.y, width: P.w, height: P.h, transform: 'rotate(-0.8deg)', background: `repeating-linear-gradient(180deg, transparent 0 ${P.row - 3}px, rgba(47,98,200,0.22) ${P.row - 3}px ${P.row}px), #FCFAF4`, backgroundPosition: `0 ${R ? 150 : 108}px`, boxShadow: '0 24px 40px -16px rgba(50,35,10,0.5)', clipPath: torn('page', 0.8, 20), zIndex: 3 }}>
        <div style={{ position: 'absolute', left: R ? 110 : 120, top: 0, bottom: 0, width: 3, background: 'rgba(228,71,47,0.45)' }} />
        <div style={{ position: 'absolute', left: R ? 140 : 150, top: R ? 40 : 26, fontFamily: 'var(--vox-serif)', fontWeight: 'var(--vox-sw)' as unknown as number, fontSize: R ? 62 : 54, color: V.ink }}>{scene.head}</div>
        {scene.rows.map((r, k) => {
          const f = cue(r, 10 + k * 20);
          const on = frame >= f;
          return (
            <div key={k} style={{ position: 'absolute', left: R ? 140 : 150, right: 40, top: (R ? 150 : 108) + k * P.row + P.row * 0.18, height: P.row * 0.8, display: 'flex', alignItems: 'center', fontSize: R ? 44 : 40, fontWeight: 780, color: V.ink, opacity: on ? 1 : 0.18 }}>
              <span style={{ position: 'absolute', left: R ? -100 : -110, ...HANDF, fontSize: hs(R ? 70 : 62), color: V.green, opacity: on ? ease(f + 6, 6) : 0 }}>✓</span>
              <Hl p={on ? ease(f, 14) : 0}>{r.text}</Hl>
            </div>
          );
        })}
      </div>
    </VoxPaper>
  );
};
