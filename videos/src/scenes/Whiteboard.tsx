import React from 'react';
import { AbsoluteFill, Easing, Img, interpolate, spring, staticFile } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import type { Scene } from '../types';

// The recap whiteboard (owner rule: every lesson ends on this): a real whiteboard on a wall, aluminium frame with
// corner caps, a soft sheen and ghost marks, a marker tray with markers and an eraser, a branded magnet card. The
// title is written in marker and underlined; each row is written left to right as the voice says it, a marker
// pen riding the writing edge, then its hand-drawn box gets a green tick. A `star` row is circled in red.

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const INK = '#1F2A44', BLUE = '#1D4FB8', GREEN = '#1E8E4E', RED = '#D63B2F';
const HAND = 'Caveat';
type Cue = { at?: string; delay?: number };
const rnd = (seed: number) => { const x = Math.sin(seed * 9301 + 49297) * 233280; return x - Math.floor(x); };

const Marker: React.FC<{ x: number; y: number; color: string; rot?: number; s?: number }> = ({ x, y, color, rot = -32, s = 1 }) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <rect x={-6} y={-8} width={16} height={16} rx={3} fill="#2B2B2B" />
    <path d="M -6 -6 L -16 -3 L -16 3 L -6 6 Z" fill={color} />
    <rect x={10} y={-12} width={120} height={24} rx={8} fill="#F4F4F2" stroke="#C9CCD2" strokeWidth={2} />
    <rect x={98} y={-13} width={40} height={26} rx={8} fill={color} />
    <rect x={30} y={-12} width={50} height={24} fill={color} opacity={0.18} />
  </g>
);

export const DocRecap: React.FC<{ scene: Extract<Scene, { type: 'docrecap' }> }> = ({ scene }) => {
  const { frame, fps, at, duration } = useScene();
  const R = useLayout().isReel;
  const cue = (c: Cue | undefined, fb = Infinity) => (c ? at(c.at, fb) + Math.round((c.delay ?? 0) * fps) : Infinity);
  const pop = (f: number) => (frame >= f ? spring({ frame: frame - f, fps, config: SPRING.pop }) : 0);
  const ease = (f: number, d = 14) => interpolate(frame - f, [0, d], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const B = R ? { x: 44, y: 330, w: 992, h: 1200 } : { x: 210, y: 168, w: 1500, h: 690 };
  const rows = scene.rows;
  const n = rows.length;
  const titleY = R ? 110 : 92;
  const top = R ? 210 : 168;
  const rowH = Math.min(R ? 150 : 84, (B.h - top - (R ? 90 : 70)) / n);
  const fs = R ? Math.min(62, rowH * 0.5) : Math.min(54, rowH * 0.66);
  const cols = !R && n > 6 ? 2 : 1;
  const perCol = Math.ceil(n / cols);
  const colW = (B.w - 140) / cols;
  const push = interpolate(frame, [0, duration], [1, 1.02], clamp);
  const titleP = ease(4, 22);
  // the active writing edge, for the marker that follows the hand
  let pen: { x: number; y: number; c: string } | null = null;
  const rowsF = rows.map((r, k) => cue(r, 18 + k * 24));
  return (
    <AbsoluteFill style={{ background: '#CFC8BC', overflow: 'hidden', fontFamily: FONT }}>
      <div style={{ position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 30%, #EDE8DF 0%, #CFC8BC 60%, #A79F92 100%)' }} />
      <div style={{ position: 'absolute', inset: 0, transform: `scale(${push})`, transformOrigin: '50% 50%' }}>
        {/* board */}
        <div style={{ position: 'absolute', left: B.x, top: B.y, width: B.w, height: B.h, borderRadius: 14, background: 'linear-gradient(180deg, #E9ECEF, #B9BEC6 40%, #DADDE2 60%, #A9AEB6)', boxShadow: '0 40px 60px -26px rgba(40,30,15,0.65), 0 6px 14px rgba(0,0,0,0.18)' }}>
          <div style={{ position: 'absolute', inset: 16, borderRadius: 6, background: 'linear-gradient(160deg, #FFFFFF 0%, #F7F8FA 45%, #FDFDFE 55%, #F1F3F6 100%)', overflow: 'hidden', boxShadow: 'inset 0 2px 6px rgba(0,0,0,0.12)' }}>
            {/* sheen and ghost marks of earlier writing */}
            <div style={{ position: 'absolute', left: '-20%', top: '-40%', width: '45%', height: '180%', transform: 'rotate(24deg)', background: 'linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,0.75), rgba(255,255,255,0))' }} />
            {[0, 1, 2].map((k) => <div key={k} style={{ position: 'absolute', left: `${18 + k * 27}%`, top: `${68 + (k % 2) * 12}%`, width: 200, height: 26, borderRadius: 13, background: 'rgba(120,130,150,0.06)', transform: `rotate(${(rnd(k) - 0.5) * 6}deg)` }} />)}
          </div>
          {/* corner caps */}
          {[[0, 0], [1, 0], [0, 1], [1, 1]].map(([cx, cy], k) => <div key={k} style={{ position: 'absolute', left: cx ? B.w - 34 : -6, top: cy ? B.h - 34 : -6, width: 40, height: 40, borderRadius: 10, background: '#3A3F47' }} />)}
        </div>
        {/* tray with markers and eraser */}
        <div style={{ position: 'absolute', left: B.x + B.w * 0.12, top: B.y + B.h - 6, width: B.w * 0.76, height: 26, borderRadius: '4px 4px 10px 10px', background: 'linear-gradient(180deg, #D9DCE1, #9DA3AC)', boxShadow: '0 10px 14px -8px rgba(0,0,0,0.5)' }} />
        <svg width={R ? 1080 : 1920} height={R ? 1920 : 1080} style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible' }}>
          <Marker x={B.x + B.w * 0.2} y={B.y + B.h + 2} color={BLUE} rot={-4} s={R ? 0.9 : 1} />
          <Marker x={B.x + B.w * 0.36} y={B.y + B.h + 4} color={RED} rot={3} s={R ? 0.9 : 1} />
          <Marker x={B.x + B.w * 0.52} y={B.y + B.h + 2} color={GREEN} rot={-2} s={R ? 0.9 : 1} />
          <g transform={`translate(${B.x + B.w * 0.72} ${B.y + B.h - 22})`}>
            <rect width={120} height={34} rx={6} fill="#2E3440" />
            <rect y={24} width={120} height={14} rx={4} fill="#8E8E8E" />
          </g>
        </svg>
        {/* magnet card with the logo */}
        <div style={{ position: 'absolute', left: B.x + B.w - (R ? 190 : 210), top: B.y + (R ? B.h - 200 : 30), width: R ? 140 : 160, height: R ? 110 : 116, background: '#FFFDF6', borderRadius: 6, boxShadow: '0 6px 12px rgba(0,0,0,0.18)', transform: 'rotate(3deg)', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 4 }}>
          <span style={{ position: 'absolute', top: -10, left: '50%', marginLeft: -12, width: 24, height: 24, borderRadius: 12, background: RED, boxShadow: '0 2px 4px rgba(0,0,0,0.35)' }} />
          <Img src={staticFile('brand/logo.png')} style={{ width: R ? 50 : 54, height: R ? 50 : 54, objectFit: 'contain' }} />
          <span style={{ fontSize: R ? 13 : 14, fontWeight: 800, color: INK, textAlign: 'center', lineHeight: 1.05 }}>Delhi School<br />of Retail</span>
        </div>
        {/* title written in marker, then underlined */}
        <div style={{ position: 'absolute', left: B.x + (R ? 60 : 80), top: B.y + titleY - (R ? 70 : 60), fontFamily: HAND, fontWeight: 700, fontSize: R ? 92 : 84, color: BLUE, whiteSpace: 'nowrap', clipPath: `inset(-20px ${100 - titleP * 100}% -20px -20px)`, lineHeight: 1 }}>{scene.title}</div>
        {scene.sub ? <div style={{ position: 'absolute', left: B.x + (R ? 64 : 84), top: B.y + titleY + (R ? 30 : 30), fontFamily: HAND, fontWeight: 700, fontSize: R ? 48 : 40, color: RED, opacity: ease(20, 10) }}>{scene.sub}</div> : null}
        <svg width={R ? 1080 : 1920} height={R ? 1920 : 1080} style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible', pointerEvents: 'none' }}>
          {(() => {
            const x1 = B.x + (R ? 60 : 80), x2 = x1 + (R ? 560 : 640), y = B.y + titleY + (R ? 20 : 14) + (scene.sub ? (R ? 64 : 54) : 0);
            const len = x2 - x1 + 40;
            const p = ease(18, 16);
            return <path d={`M ${x1} ${y} Q ${(x1 + x2) / 2} ${y + 10} ${x2} ${y - 4}`} fill="none" stroke={BLUE} strokeWidth={7} strokeLinecap="round" strokeDasharray={len} strokeDashoffset={len * (1 - p)} opacity={0.85} />;
          })()}
          {rows.map((r, k) => {
            const col = Math.floor(k / perCol), kk = k % perCol;
            const x = B.x + 70 + col * colW;
            const y = B.y + top + (scene.sub ? (R ? 40 : 34) : 0) + kk * rowH;
            const f = rowsF[k];
            const box = R ? 56 : 48;
            const boxP = ease(f - 6, 8);
            const tickP = ease(f + 22, 10);
            const j = (q: number) => (rnd(k * 11 + q) - 0.5) * 4;
            return (
              <g key={k}>
                <path d={`M ${x + j(1)} ${y + j(2)} L ${x + box + j(3)} ${y + j(4)} L ${x + box + j(5)} ${y + box + j(6)} L ${x + j(7)} ${y + box + j(8)} Z`} fill="none" stroke={INK} strokeWidth={5} strokeLinejoin="round" strokeDasharray={box * 4.2} strokeDashoffset={box * 4.2 * (1 - boxP)} opacity={0.85} />
                {tickP > 0 ? <path d={`M ${x + box * 0.18} ${y + box * 0.52} L ${x + box * 0.42} ${y + box * 0.8} L ${x + box * 1.05} ${y - box * 0.2}`} fill="none" stroke={GREEN} strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={box * 2} strokeDashoffset={box * 2 * (1 - tickP)} /> : null}
                {r.star && frame >= f + 26 ? (() => { const p = ease(f + 26, 14); const w = Math.min(colW - box - 110, r.text.length * fs * 0.5 + 60), cx = x + box + 30 + w / 2, cy = y + box / 2; const L = Math.PI * (w + 50); return <ellipse cx={cx} cy={cy} rx={w / 2 + 26} ry={box * 0.85} fill="none" stroke={RED} strokeWidth={6} strokeDasharray={L} strokeDashoffset={L * (1 - p)} transform={`rotate(-2 ${cx} ${cy})`} />; })() : null}
              </g>
            );
          })}
        </svg>
        {rows.map((r, k) => {
          const col = Math.floor(k / perCol), kk = k % perCol;
          const x = B.x + 70 + col * colW;
          const y = B.y + top + (scene.sub ? (R ? 40 : 34) : 0) + kk * rowH;
          const f = rowsF[k];
          const box = R ? 56 : 48;
          const p = interpolate(frame - f, [0, 18], [0, 1], clamp);
          const w = Math.min(colW - box - 60, r.text.length * fs * 0.48 + 20);
          if (p > 0 && p < 1) pen = { x: x + box + 28 + w * p, y: y + box / 2, c: r.color === 'red' ? RED : INK };
          return (
            <div key={k} style={{ position: 'absolute', left: x + box + 28, top: y + box / 2 - fs * 0.62, fontFamily: HAND, fontWeight: 700, fontSize: fs * 1.18, lineHeight: 1.05, color: r.color === 'red' ? RED : r.color === 'blue' ? BLUE : INK, whiteSpace: 'nowrap', clipPath: `inset(-20px ${100 - p * 100}% -20px -20px)` }}>{r.text}</div>
          );
        })}
        {pen ? (
          <svg width={R ? 1080 : 1920} height={R ? 1920 : 1080} style={{ position: 'absolute', left: 0, top: 0, overflow: 'visible', pointerEvents: 'none' }}>
            <Marker x={(pen as { x: number }).x} y={(pen as { y: number }).y + 6} color={(pen as { c: string }).c === RED ? RED : BLUE} rot={-38} s={R ? 1.1 : 1} />
          </svg>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};
