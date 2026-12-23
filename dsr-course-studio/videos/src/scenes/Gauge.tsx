import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { Icon } from '../components/Icon';
import type { Scene } from '../types';

const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
const BOUNDS = [0, 0.4, 0.72, 1];
const ZONE = [C.sunken, '#DDE9B4', C.lime];

// A readiness meter: each signal lands in the list and nudges the needle
// further round, until it sits in the last ("ready") zone, which lights up.
export const Gauge: React.FC<{ scene: Extract<Scene, { type: 'gauge' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const cue = (c: { at?: string; delay?: number }, fb: number) => at(c.at, fb) + Math.round((c.delay ?? 0) * fps);
  const sigF = scene.signals.map((s, i) => cue(s, 30 + i * 40));
  const noteF = scene.note ? cue(scene.note, 200) : Infinity;
  const np = spring({ frame: Number.isFinite(noteF) ? frame - noteF : -1, fps, config: SPRING.pop });
  const start = scene.start ?? 0.1;
  let v = start, prev = start;
  scene.signals.forEach((s, i) => {
    v += (s.value - prev) * spring({ frame: frame - sigF[i], fps, config: { damping: 14, stiffness: 90, mass: 1 } });
    prev = s.value;
  });
  const zone = v >= BOUNDS[2] ? 2 : v >= BOUNDS[1] ? 1 : 0;
  const latest = sigF.reduce((acc, f, i) => (frame >= f ? i : acc), -1);
  const appear = spring({ frame, fps, config: SPRING.soft });

  const gw = R ? 760 : 620, r = R ? 290 : 240, sw = R ? 70 : 60;
  const cx = gw / 2, cy = r + sw / 2 + 50;
  const gh = cy + 110;
  const pt = (t: number, rad: number) => ({ x: cx + rad * Math.cos(Math.PI * (1 - t)), y: cy - rad * Math.sin(Math.PI * (1 - t)) });
  const arc = (a: number, b: number) => {
    const p1 = pt(a, r), p2 = pt(b, r);
    return `M${p1.x} ${p1.y} A ${r} ${r} 0 0 1 ${p2.x} ${p2.y}`;
  };
  const tip = pt(v, r - sw / 2 - 18);

  const gauge = (
    <svg width={gw} height={gh} style={{ display: 'block', overflow: 'visible', opacity: appear, transform: `scale(${0.9 + 0.1 * appear})` }}>
      {[0, 1, 2].map((z) => (
        <path key={z} d={arc(BOUNDS[z] + 0.006, BOUNDS[z + 1] - 0.006)} stroke={ZONE[z]} strokeWidth={sw} fill="none" strokeLinecap="butt" opacity={z === 2 && zone === 2 ? 1 : z === 2 ? 0.5 : 1} />
      ))}
      {[0, 1, 2].map((z) => {
        const m = pt((BOUNDS[z] + BOUNDS[z + 1]) / 2, r + sw / 2 + 34);
        return (
          <text key={z} x={m.x} y={m.y} textAnchor="middle" dominantBaseline="middle" fontFamily={FONT} fontSize={R ? 30 : 26} fontWeight={z === zone ? 800 : 620} fill={z === zone ? C.ink : C.muted}>{scene.zones[z]}</text>
        );
      })}
      <line x1={cx} y1={cy} x2={tip.x} y2={tip.y} stroke={C.ink} strokeWidth={R ? 12 : 10} strokeLinecap="round" />
      <circle cx={cx} cy={cy} r={R ? 30 : 26} fill={C.ink} />
      <circle cx={cx} cy={cy} r={R ? 11 : 9} fill={C.lime} />
      <g transform={`translate(${cx} ${cy + (R ? 74 : 66)})`}>
        <rect x={R ? -150 : -130} y={-30} width={R ? 300 : 260} height={60} rx={30} fill={zone === 2 ? C.lime : C.ink} stroke={C.ink} strokeWidth={3} />
        <text x={0} y={2} textAnchor="middle" dominantBaseline="middle" fontFamily={FONT} fontSize={R ? 32 : 28} fontWeight={780} fill={zone === 2 ? C.ink : C.surface}>{scene.zones[zone]}</text>
      </g>
    </svg>
  );

  const list = (
    <div style={{ display: 'flex', flexDirection: 'column', gap: R ? 14 : 16, width: R ? 940 : 860 }}>
      {scene.title ? <div style={{ fontSize: R ? 52 : 56, fontWeight: 740, letterSpacing: '-0.035em', marginBottom: 4, opacity: appear }}>{scene.title}</div> : null}
      {scene.signals.map((s, i) => {
        if (frame < sigF[i]) return null;
        const p = spring({ frame: frame - sigF[i], fps, config: SPRING.snappy });
        const on = i === latest;
        return (
          <div key={i} style={{ display: 'flex', alignItems: 'center', gap: 18, background: C.surface, border: `${on ? 3 : 2}px solid ${on ? C.ink : C.borderStrong}`, borderRadius: 22, padding: R ? '14px 20px' : '16px 24px', opacity: Math.min(1, p * 1.6), transform: `translateX(${(1 - p) * 40}px)` }}>
            <div style={{ width: R ? 60 : 62, height: R ? 60 : 62, borderRadius: 18, background: on ? C.lime : C.paper, border: `2px solid ${on ? C.ink : C.borderStrong}`, display: 'grid', placeItems: 'center', flexShrink: 0 }}>
              <Icon name={s.icon ?? 'eye'} size={R ? 34 : 36} strokeWidth={2.2} progress={interpolate(frame - sigF[i], [2, 16], [0, 1], clamp)} />
            </div>
            <div style={{ fontSize: R ? 33 : 34, fontWeight: 680, lineHeight: 1.25 }}>{s.text}</div>
          </div>
        );
      })}
      {scene.note && frame >= noteF ? (
        <div style={{ alignSelf: 'flex-start', display: 'flex', alignItems: 'center', gap: 12, background: C.ink, color: C.lime, borderRadius: 999, padding: '12px 28px', fontSize: R ? 32 : 34, fontWeight: 780, marginTop: 4, transform: `scale(${interpolate(np, [0, 1], [0.7, 1])})`, opacity: Math.min(1, np * 2) }}>
          <Icon name="arrow" size={32} strokeWidth={2.6} color={C.lime} progress={np} />
          {scene.note.text}
        </div>
      ) : null}
    </div>
  );

  return R ? (
    <div style={{ width: 940, fontFamily: FONT, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 20 }}>
      {gauge}
      {list}
    </div>
  ) : (
    <div style={{ width: 1600, fontFamily: FONT, display: 'flex', alignItems: 'center', gap: 80 }}>
      {gauge}
      {list}
    </div>
  );
};
