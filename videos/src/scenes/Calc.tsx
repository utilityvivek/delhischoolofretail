import React from 'react';
import { interpolate, spring } from 'remotion';
import { C, FONT, SPRING } from '../brand';
import { useLayout, useScene } from '../context';
import { countUp } from '../components/num';
import type { Scene } from '../types';

// A worked sum as big tiles: term, operator, term … = result. Terms pop in on
// their cues; the result counts up in a lime tile. A small note can sit below.
export const Calc: React.FC<{ scene: Extract<Scene, { type: 'calc' }> }> = ({ scene }) => {
  const { frame, fps, at } = useScene();
  const L = useLayout();
  const R = L.isReel;
  const cue = (c: { at?: string; delay?: number }, fb: number) => at(c.at, fb) + Math.round((c.delay ?? 0) * fps);
  const tF = scene.terms.map((t, i) => cue(t, 10 + i * 20));
  const resF = cue(scene.result, 10 + scene.terms.length * 20);
  const rp = spring({ frame: frame - resF, fps, config: SPRING.pop });
  const count = interpolate(frame - resF, [0, 18], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const noteF = scene.note ? cue(scene.note, resF + 30) : Infinity;
  const np = spring({ frame: Number.isFinite(noteF) ? frame - noteF : -1, fps, config: SPRING.snappy });
  const tile = R ? 250 : 330;
  const fs = R ? 66 : 84;

  const box = (value: string, label: string | undefined, f: number, res: boolean) => {
    const p = res ? rp : spring({ frame: frame - f, fps, config: SPRING.pop });
    return (
      <div style={{ width: tile, minHeight: tile * 0.8, borderRadius: 32, background: res ? C.lime : C.surface, border: `${res ? 4 : 2}px solid ${res ? C.ink : C.borderStrong}`, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 6, opacity: frame >= f ? Math.min(1, p * 2) : 0, transform: `scale(${interpolate(p, [0, 1], [0.7, 1])})`, boxShadow: res ? '0 40px 70px -40px rgba(21,23,28,0.5)' : 'none' }}>
        <div style={{ fontSize: fs, fontWeight: 800, letterSpacing: '-0.04em', fontVariantNumeric: 'tabular-nums', lineHeight: 1 }}>{res ? countUp(value, count) : value}</div>
        {label ? <div style={{ fontSize: R ? 28 : 32, fontWeight: 650, color: C.inkSoft }}>{label}</div> : null}
      </div>
    );
  };
  const op = (o: string, f: number) => (
    <div style={{ fontSize: R ? 70 : 90, fontWeight: 700, color: C.muted, opacity: frame >= f ? 1 : 0, lineHeight: 1 }}>{o}</div>
  );

  const parts: React.ReactNode[] = [];
  scene.terms.forEach((t, i) => {
    if (i > 0) parts.push(<React.Fragment key={`o${i}`}>{op(scene.ops[i - 1] ?? '×', tF[i])}</React.Fragment>);
    parts.push(<React.Fragment key={`t${i}`}>{box(t.value, t.label, tF[i], false)}</React.Fragment>);
  });
  parts.push(<React.Fragment key="eq">{op('=', resF)}</React.Fragment>);
  parts.push(<React.Fragment key="res">{box(scene.result.value, scene.result.label, resF, true)}</React.Fragment>);

  return (
    <div style={{ width: R ? 940 : 1600, fontFamily: FONT, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: R ? 30 : 40 }}>
      {scene.title ? <div style={{ fontSize: R ? 56 : 62, fontWeight: 740, letterSpacing: '-0.035em', textAlign: 'center' }}>{scene.title}</div> : null}
      <div style={{ display: 'flex', flexWrap: R ? 'wrap' : 'nowrap', alignItems: 'center', justifyContent: 'center', gap: R ? 18 : 28, rowGap: 24 }}>{parts}</div>
      {scene.note ? (
        <div style={{ fontSize: R ? 32 : 34, fontWeight: 600, color: C.inkSoft, textAlign: 'center', maxWidth: R ? 900 : 1200, opacity: np, transform: `translateY(${(1 - np) * 16}px)` }}>{scene.note.text}</div>
      ) : null}
    </div>
  );
};
