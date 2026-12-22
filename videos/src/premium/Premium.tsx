import React from 'react';
import { AbsoluteFill, Easing, Img, staticFile, useCurrentFrame, useVideoConfig } from 'remotion';
import { C, FONT } from '../brand';
import { Person, type Arms, type PersonPose } from '../illustrations/Person';
import { CAST } from '../illustrations/cast';
import { blinkAt, ease, gazeAt, hash, lipsAt, smooth, speaking } from '../illustrations/alive';
import type { Lesson } from '../types';

// A sample of the premium direction: the work is shown in 3D (layers rendered by scripts/three-d), people carry the story in the original drawing style.
export type PremiumProps = { data?: Lesson; from: number; rects?: Record<string, number[]> };
const mix = (a: number, b: number, k: number) => a + (b - a) * k, c01 = (v: number) => Math.max(0, Math.min(1, v)), glide = Easing.inOut(Easing.cubic), out = Easing.out(Easing.cubic);
const Pic: React.FC<{ n: string; style?: React.CSSProperties }> = ({ n, style }) => <Img src={staticFile(`premium/${n}.png`)} style={{ position: 'absolute', inset: 0, width: 1920, height: 1080, ...style }} />;
/** One layer that drifts: `z` from/to is its size, `x`/`y` its slide, `o` the point it grows from. */
const Drift: React.FC<{ k: number; z: [number, number]; x?: [number, number]; y?: [number, number]; o?: string; children: React.ReactNode }> = ({ k, z, x = [0, 0], y = [0, 0], o = '50% 50%', children }) => (
  <div style={{ position: 'absolute', inset: 0, transformOrigin: o, transform: `translate(${mix(...x, k)}px, ${mix(...y, k)}px) scale(${mix(...z, k)})`, willChange: 'transform' }}>{children}</div>
);
/** The marker line is drawn from left to right: the marked picture is uncovered over the plain one. */
const Mark: React.FC<{ n: string; r?: number[]; k: number }> = ({ n, r, k }) => (!r || k <= 0 ? null : <Pic n={n} style={{ clipPath: `inset(${r[1] * 100}% ${(1 - mix(r[0], r[2], k)) * 100}% ${(1 - r[3]) * 100}% ${r[0] * 100}%)` }} />);
export const CUTS = [0, 4.64, 8.45, 10.72, 13.35, 16.2, 21.2];

export const Premium: React.FC<PremiumProps> = ({ data, from, rects = {} }) => {
  const frame = useCurrentFrame(), { fps } = useVideoConfig(), t = frame / fps, T = from + t, shot = CUTS.filter((c) => t >= c - 0.001).length - 1, a = CUTS[shot], k = (t - a) / (CUTS[shot + 1] - a);
  if (!data) return null;
  const wipe = (s: number, d = 0.5) => out(c01((t - s) / d)), f = Math.round(t * 25);
  const who = (id: 'rohit' | 'neha', x: number, turn: number, arms: Arms, from_: Arms, at: number, happy: number) => {
    const seed = hash(id), lip = lipsAt(speaking(data, id, T), id, T);
    const pose: PersonPose = { alive: true, mouth: lip ? 'talk' : 'neutral', open: lip?.open, wide: lip?.wide, happy, turn, arms, from: from_, t: ease(c01((t - at) / 0.5)), gaze: gazeAt(T, seed), blink: blinkAt(T, seed), breathe: T * 1.7 + seed * 6, tilt: 0.6 * Math.sin(T * 0.5 + seed * 9), nod: 0.35 * Math.sin(T * 1.1 + seed * 7), talkPhase: frame * 0.9 };
    return <Person style={CAST[id]} x={x} y={0} pose={pose} />;
  };
  const people = <g transform="translate(960 1560) scale(3.05)">
    {who('rohit', -118, 0.62, t > 19.3 ? 'chest' : 'down', t > 19.3 ? 'down' : 'down', 19.3, t > 19 ? 0.5 : 0.1)}
    {who('neha', 112, -0.62, 'down', 'down', 0, smooth((u) => (u - from > 19.9 ? 1 : 0.2), T, 0.5))}
  </g>;
  return (
    <AbsoluteFill style={{ background: C.ink, fontFamily: FONT, overflow: 'hidden' }}>
      {shot === 0 && <Drift k={glide(c01((t + 0.4) / 5.4))} z={[1.0, 1.085]} o="47% 62%"><Pic n="A" />{f >= 57 && <Pic n={`pick/${String(Math.min(116, f)).padStart(3, '0')}`} style={{ maskImage: 'linear-gradient(90deg, transparent 36.4%, #000 39%)', opacity: c01((f - 56) / 5) }} />}</Drift>}
      {shot === 1 && <><Drift k={k} z={[1.0, 1.035]} o="38% 60%"><Pic n="B.bg" /><Mark n="B.tag" r={rects['B.tag']} k={wipe(5.03)} /></Drift>
        <Drift k={k} z={[1.02, 1.09]} x={[26, 0]} y={[14 * (1 - wipe(4.64, 0.7)), 0]} o="85% 60%"><Pic n="B.fg" /><Mark n="B.lab" r={rects['B.lab']} k={wipe(5.4)} /></Drift></>}
      {shot === 2 && <Drift k={k} z={[1.0, 1.06]} o="42% 55%"><Pic n="C.bg" /><Mark n="C.tag" r={rects['C.tag']} k={wipe(9.6)} /></Drift>}
      {shot === 3 && <><Drift k={k} z={[1.04, 1.07]} x={[-14, 10]}><Pic n="D.bg" /></Drift><Drift k={k} z={[1.02, 1.09]} x={[18, -6]} o="50% 45%"><Pic n="D.fg" /><Mark n="D.lab" r={rects['D.lab']} k={wipe(11.9)} /></Drift></>}
      {shot === 4 && <><Drift k={k} z={[1.0, 1.03]} o="38% 60%"><Pic n="E.bg" /></Drift><Drift k={k} z={[1.02, 1.075]} x={[14, 0]} o="85% 60%"><Pic n="E.fg" /></Drift>
        <Drift k={glide(c01((t - 13.75) / 0.75))} z={[1.03, 1.03]} x={[-620, 0]} y={[420, 0]}><Drift k={k} z={[1, 1.035]} o="38% 60%"><Pic n="E.pt" /></Drift></Drift></>}
      {shot === 5 && <><Drift k={k} z={[1.03, 1.07]} x={[-10, 12]}><Pic n="F.bg" /></Drift>
        <Drift k={k} z={[1.0, 1.035]} o="50% 40%"><svg viewBox="0 0 1920 1080" style={{ position: 'absolute', inset: 0 }}>
          <defs><mask id="who" style={{ maskType: 'alpha' }}>{people}</mask><linearGradient id="lit" x1="0" y1="0" x2="1" y2="0.55"><stop offset="0" stopColor="#FFE9C8" stopOpacity={0.26} /><stop offset="0.42" stopColor="#FFE9C8" stopOpacity={0} /><stop offset="0.6" stopColor="#1A120C" stopOpacity={0} /><stop offset="1" stopColor="#1A120C" stopOpacity={0.34} /></linearGradient></defs>
          <g style={{ filter: 'drop-shadow(0 18px 40px rgba(28,18,10,.35))' }}>{people}</g><rect width={1920} height={1080} fill="url(#lit)" mask="url(#who)" />
        </svg></Drift></>}
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(120% 105% at 50% 46%, transparent 62%, rgba(20,14,8,.30) 100%)' }} />
      <div style={{ position: 'absolute', left: 40, top: 34, display: 'flex', alignItems: 'center', gap: 14, background: 'rgba(255,255,255,0.88)', borderRadius: 20, padding: '8px 22px 8px 8px', boxShadow: '0 12px 28px -18px rgba(21,23,28,0.5)' }}><Img src={staticFile('brand/logo.png')} style={{ width: 50, height: 50, display: 'block' }} /><span style={{ fontSize: 25, fontWeight: 720, letterSpacing: '-0.02em', color: C.ink }}>Delhi School of Retail</span></div>
      <div style={{ position: 'absolute', ...(shot === 0 ? { left: 330 } : { left: 0, right: 0 }), bottom: 24, display: 'flex', justifyContent: 'center' }}><span style={{ background: 'rgba(255,255,255,0.74)', borderRadius: 999, padding: '3px 16px 5px', fontSize: 21, fontWeight: 560, color: C.ink }}>© Delhi School of Retail</span></div>
    </AbsoluteFill>
  );
};
