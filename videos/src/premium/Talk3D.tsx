import React from 'react';
import { AbsoluteFill, Easing, Img, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, FONT } from '../brand';
import { blinkAt, hash, lipsAt, smooth, speaking } from '../illustrations/alive';
import type { Lesson } from '../types';

// Everything in 3D: the hand with the bottle, then Rohit and Neha talking in the store. A talking shot is a set of rendered parts
// (body, head, every mouth, eyes with brows, gesture frames; scripts/three-d/talk3d.py); the voice picks the mouth, so length costs no rendering.
type Rects = Record<string, number[]>;
export type Talk3DProps = { data?: Lesson; from: number; r?: { two: Rects; neha: Rects; tag: Rects } };
const mix = (a: number, b: number, k: number) => a + (b - a) * k, c01 = (v: number) => Math.max(0, Math.min(1, v)), glide = Easing.inOut(Easing.cubic), out = Easing.out(Easing.cubic);
const full: React.CSSProperties = { position: 'absolute', left: 0, top: 0, width: 1920, height: 1080 };
const Pic: React.FC<{ n: string; style?: React.CSSProperties }> = ({ n, style }) => <Img src={staticFile(`premium/${n}.png`)} style={{ ...full, ...style }} />;
const Part: React.FC<{ n: string; q?: number[] }> = ({ n, q }) => (!q ? null : <Img src={staticFile(`premium/${n}.png`)} style={{ position: 'absolute', left: q[0] * 1920, top: q[1] * 1920, width: (q[2] - q[0]) * 1920, height: (q[3] - q[1]) * 1920 }} />);
const Drift: React.FC<{ k: number; z: [number, number]; x?: [number, number]; o?: string; children: React.ReactNode }> = ({ k, z, x = [0, 0], o = '50% 50%', children }) => <div style={{ position: 'absolute', inset: 0, transformOrigin: o, transform: `translateX(${mix(...x, k)}px) scale(${mix(...z, k)})` }}>{children}</div>;
/** The picture without one rectangle, which a gesture frame fills. */
const hole = (q?: number[]) => { if (!q) return undefined; const [x, y, x2, y2] = q.map((v) => v * 1920); return `path(evenodd, "M0 0H1920V1080H0Z M${x + 1} ${y + 1}H${x2 - 1}V${y2 - 1}H${x + 1}Z")`; };
const OPS = [0.14, 0.28, 0.45, 0.66, 0.92];
const CUTS = [0, 2.63, 5.42, 7.72, 10.2];

export const Talk3D: React.FC<Talk3DProps> = ({ data, from, r }) => {
  const frame = useCurrentFrame(), { fps } = useVideoConfig(), t = frame / fps, T = from + t, shot = CUTS.filter((c) => t >= c - 0.001).length - 1, a = CUTS[shot], k = (t - a) / (CUTS[shot + 1] - a);
  if (!data || !r) return null;
  const mouth = (id: string, warm: boolean) => { const lip = lipsAt(speaking(data, id, T), id, T); if (!lip || (lip.open ?? 0) < 0.07) return warm ? 'm0b' : 'm0a'; let i = 0; OPS.forEach((o, j) => { if (Math.abs(o - lip.open!) < Math.abs(OPS[i] - lip.open!)) i = j; }); return `m${i + 1}${(lip.wide ?? 0) < -0.12 ? 'o' : 'e'}`; };
  const eyes = (id: string, brow: boolean) => { const b = blinkAt(T, hash(id)), q = b > 0.75 ? 2 : b > 0.25 ? 1 : 0; return `e${brow ? 1 : 0}${q}`; };
  // a head turns a little around its neck: calm, never bouncing
  const head = (id: string, x: number, y: number, amt = 1) => { const s = hash(id), talk = smooth((u) => (speaking(data, id, u) ? 1 : 0), T, 0.7), rot = amt * (0.55 * Math.sin(T * 0.62 + s * 9) + 0.45 * talk * Math.sin(T * 2.1 + s * 5)), dy = amt * (1.2 * Math.sin(T * 1.3 + s * 6) + 1.6 * talk * Math.sin(T * 2.7 + s * 3)); return { transformOrigin: `${x}px ${y}px`, transform: `translateY(${dy.toFixed(2)}px) rotate(${rot.toFixed(3)}deg)` } as React.CSSProperties; };
  const Head: React.FC<{ s: 'two' | 'neha'; id: string; clip?: string; x: number; y: number; brow?: boolean; warm?: boolean }> = ({ s, id, clip, x, y, brow = false, warm = false }) => {
    const e = eyes(id, brow), m = mouth(id, warm);
    return <div style={{ position: 'absolute', inset: 0, ...head(id, x, y) }}><div style={{ position: 'absolute', inset: 0, clipPath: clip }}><Pic n={`talk/${s}/head`} />{e !== 'e00' && <Part n={`talk/${s}/${id}-${e}`} q={r[s][`${id}-${e}`]} />}{<Part n={`talk/${s}/${id}-${m}`} q={r[s][`${id}-${m}`]} />}</div></div>;
  };
  const breathe = (s: number) => ({ transformOrigin: '50% 100%', transform: `scaleY(${(1 + 0.0022 * Math.sin(T * 1.7 + s)).toFixed(5)})` });
  const g = shot === 3 ? Math.max(0, Math.min(13, Math.round((t - 8.24) * 25))) : 0, gn = `g${String(g).padStart(2, '0')}`;
  const wipe = out(c01((t - 1.18) / 0.5)), lab = r.tag['D.lab'];
  return (
    <AbsoluteFill style={{ background: C.ink, fontFamily: FONT, overflow: 'hidden' }}>
      {shot === 0 && <><Drift k={k} z={[1.04, 1.07]} x={[-14, 10]}><Pic n="D.bg" /></Drift><Drift k={k} z={[1.02, 1.09]} x={[18, -6]} o="50% 45%"><Pic n="D.fg" />{lab && wipe > 0 && <Pic n="D.lab" style={{ clipPath: `inset(${lab[1] * 100}% ${(1 - mix(lab[0], lab[2], wipe)) * 100}% ${(1 - lab[3]) * 100}% ${lab[0] * 100}%)` }} />}</Drift></>}
      {(shot === 1 || shot === 3) && <><Drift k={glide(k)} z={shot === 1 ? [1.02, 1.045] : [1.045, 1.07]}><Pic n="talk/two/bg" /></Drift>
        <Drift k={glide(k)} z={shot === 1 ? [1.0, 1.045] : [1.045, 1.09]} o="50% 42%">
          <div style={{ position: 'absolute', inset: 0, ...breathe(0) }}>{g === 0 ? <Pic n="talk/two/body" /> : <><Pic n="talk/two/body" style={{ clipPath: hole(r.two[gn]) }} /><Part n={`talk/two/${gn}`} q={r.two[gn]} /></>}</div>
          <Head s="two" id="rohit" clip="inset(0 49% 0 0)" x={548} y={610} brow={shot === 1 && t > 3.55 && t < 4.7} warm={t > 9.6} />
          <Head s="two" id="neha" clip="inset(0 0 0 51%)" x={1352} y={620} warm={t > 9.0} />
        </Drift></>}
      {shot === 2 && <><Drift k={glide(k)} z={[1.03, 1.05]}><Pic n="talk/neha/bg" /></Drift><Drift k={glide(k)} z={[1.0, 1.04]} o="54% 45%"><div style={{ position: 'absolute', inset: 0, ...breathe(2) }}><Pic n="talk/neha/body" /></div><Head s="neha" id="neha" x={1050} y={930} brow={t > 6.6} /></Drift></>}
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(120% 105% at 50% 46%, transparent 64%, rgba(20,14,8,.26) 100%)' }} />
      <div style={{ position: 'absolute', left: 40, top: 34, display: 'flex', alignItems: 'center', gap: 14, background: 'rgba(255,255,255,0.88)', borderRadius: 20, padding: '8px 22px 8px 8px', boxShadow: '0 12px 28px -18px rgba(21,23,28,0.5)' }}><Img src={staticFile('brand/logo.png')} style={{ width: 50, height: 50, display: 'block' }} /><span style={{ fontSize: 25, fontWeight: 720, letterSpacing: '-0.02em', color: C.ink }}>Delhi School of Retail</span></div>
      <div style={{ position: 'absolute', left: 0, right: 0, bottom: 24, display: 'flex', justifyContent: 'center' }}><span style={{ background: 'rgba(255,255,255,0.74)', borderRadius: 999, padding: '3px 16px 5px', fontSize: 21, fontWeight: 560, color: C.ink }}>© Delhi School of Retail</span></div>
    </AbsoluteFill>
  );
};
